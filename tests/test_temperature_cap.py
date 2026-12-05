"""Tests for the upper limit on SAC's temperature (serl_launcher/agents/continuous/sac.py: cap_temperature_params and
config["temperature_max"] in SACAgent.update; train_aqi_rlpd.py --temperature_max; docs/extension_phase4.md).

- the clamp touches only the temperature's raw parameter and keeps the container type;
- with a target entropy the policy cannot reach, the temperature rises without the limit and stays at the limit with
  it; one update with the limit changes nothing but the temperature;
- without the limit the update is unchanged (a limit far above the temperature gives identical parameters).

Needs the training environment (jax, flax, distrax, chex), like tests/test_e2hil.py:
    python tests/test_temperature_cap.py
"""
import math
import os
import sys
from functools import partial

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "serl_launcher"))

import jax                                    # noqa: E402
import jax.numpy as jnp                       # noqa: E402
import flax.linen as nn                       # noqa: E402
from flax.core.frozen_dict import FrozenDict, freeze  # noqa: E402

from serl_launcher.agents.continuous.sac import (SACAgent, cap_temperature_params,  # noqa: E402
                                                 softplus_inverse)
from serl_launcher.common.encoding import EncodingWrapper  # noqa: E402
from serl_launcher.networks.actor_critic_nets import Critic, Policy, ensemblize  # noqa: E402
from serl_launcher.networks.lagrange import GeqLagrangeMultiplier  # noqa: E402
from serl_launcher.networks.mlp import MLP    # noqa: E402

B, A = 16, 3


class _TinyImageEncoder(nn.Module):
    @nn.compact
    def __call__(self, x, train=False, encode=True):
        return nn.Dense(8)(x.reshape(x.shape[0], -1))


def _batch(seed):
    r = np.random.default_rng(seed)

    def obs():
        return {"image": r.uniform(0, 1, (B, 1, 4, 4, 3)).astype(np.float32),
                "state": r.normal(size=(B, 1, 5)).astype(np.float32)}
    return freeze(jax.tree_util.tree_map(jnp.asarray, {
        "observations": obs(), "next_observations": obs(),
        "actions": r.uniform(-1, 1, (B, A)).astype(np.float32),
        "rewards": (r.random(B) < 0.1).astype(np.float32),
        "masks": np.ones(B, np.float32), "dones": np.zeros(B, bool)}))


def _agent(**config):
    """A tiny SACAgent whose temperature wants to rise: the target entropy (+50) lies far above what the policy has,
    and the temperature's learning rate is high, so a few updates move it clearly."""
    enc = EncodingWrapper(encoder={"image": _TinyImageEncoder()}, use_proprio=True, enable_stacking=True,
                          image_keys=("image",))
    critic_def = partial(Critic, encoder=enc, network=ensemblize(partial(MLP, hidden_dims=[32, 32],
                                                                         activate_final=True), 2)(
        name="critic_ensemble"))(name="critic")
    policy_def = Policy(encoder=enc, network=MLP(hidden_dims=[32, 32], activate_final=True), action_dim=A,
                        tanh_squash_distribution=True, std_parameterization="exp", name="actor")
    temp_def = GeqLagrangeMultiplier(init_value=1e-2, constraint_shape=(), constraint_type="geq", name="temperature")
    b = _batch(0)
    return SACAgent.create(jax.random.PRNGKey(0), b["observations"], b["actions"], actor_def=policy_def,
                           critic_def=critic_def, temperature_def=temp_def, discount=0.97, critic_ensemble_size=2,
                           image_keys=("image",), target_entropy=50.0,
                           temperature_optimizer_kwargs={"learning_rate": 3e-2}, **config)


def _alpha(agent):
    return float(agent.forward_temperature())


def test_softplus_inverse():
    for x in (1e-4, 1e-2, 0.5, 3.0, 50.0):
        assert abs(math.log1p(math.exp(softplus_inverse(x))) - x) < 1e-9 * max(1.0, x)
    assert softplus_inverse(1e9) == 1e9                 # stable far above (no overflow)


def test_clamp_touches_only_the_temperature():
    raw = softplus_inverse(0.05)
    params = FrozenDict({"modules_temperature": {"lagrange": jnp.asarray(raw, jnp.float32)},
                         "modules_actor": {"lagrange": jnp.asarray(5.0), "w": jnp.ones(3)},
                         "modules_critic": {"w": jnp.full(2, 9.0)}})
    out = cap_temperature_params(params, 0.01)
    assert isinstance(out, FrozenDict)
    assert abs(float(jax.nn.softplus(out["modules_temperature"]["lagrange"])) - 0.01) < 1e-6
    assert float(out["modules_actor"]["lagrange"]) == 5.0           # a "lagrange" outside the temperature stays
    assert np.array_equal(out["modules_critic"]["w"], params["modules_critic"]["w"])
    low = cap_temperature_params(FrozenDict({"modules_temperature": {"lagrange": jnp.asarray(-8.0)}}), 0.01)
    assert float(low["modules_temperature"]["lagrange"]) == -8.0    # below the limit: unchanged
    plain = cap_temperature_params({"modules_temperature": {"lagrange": jnp.asarray(raw)}}, 0.01)
    assert type(plain) is dict


def test_limit_holds_the_temperature():
    batch = _batch(1)
    free, capped = _agent(), _agent(temperature_max=1e-2)
    assert capped.config["temperature_max"] == 1e-2 and "temperature_max" not in free.config
    for _ in range(20):
        free, _ = free.update(batch)
        capped, info = capped.update(batch)
    assert _alpha(free) > 0.0105, _alpha(free)                       # the temperature rises without the limit ...
    assert _alpha(capped) <= 1e-2 + 1e-6, _alpha(capped)             # ... and stays at the limit with it
    assert float(info["temperature"]["temperature_loss"]) == float(info["temperature"]["temperature_loss"])


def test_one_update_differs_only_in_the_temperature():
    batch = _batch(2)
    free, _ = _agent().update(batch)
    capped, _ = _agent(temperature_max=1e-2).update(batch)
    for name in ("modules_actor", "modules_critic"):
        a = jax.tree_util.tree_leaves(free.state.params[name])
        b = jax.tree_util.tree_leaves(capped.state.params[name])
        assert all(np.array_equal(x, y) for x, y in zip(a, b)), name
    assert _alpha(free) > 1e-2 >= _alpha(capped) - 1e-6


def test_no_limit_is_unchanged():
    batch = _batch(3)
    a, b = _agent(), _agent(temperature_max=1e6)                     # far above: never binds
    for _ in range(5):
        a, _ = a.update(batch)
        b, _ = b.update(batch)
    for x, y in zip(jax.tree_util.tree_leaves(a.state.params), jax.tree_util.tree_leaves(b.state.params)):
        np.testing.assert_allclose(np.asarray(x), np.asarray(y), rtol=1e-6, atol=1e-7)


def test_critic_only_updates_leave_the_temperature():
    batch = _batch(4)
    a = _agent(temperature_max=1e-2)
    before = _alpha(a)
    a, _ = a.update(batch, networks_to_update=frozenset({"critic"}))
    assert _alpha(a) == before


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} tests passed")
