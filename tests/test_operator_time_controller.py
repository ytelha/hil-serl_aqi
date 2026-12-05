"""Tests for the operator-time controller of the asking gate (serl_launcher/aqi/query_gate.py, config fields
query_target_operator_share, query_rate_*; docs/extension_phase4.md).

- off (no target): the rates the gate uses never change and its records are as before;
- on: the update log r += k (target - m) after the warm-up, m the moving average of "the operator drives", r within
  its bounds, for the quantile rate (asking) and for the random request probability (random requests);
- in a closed loop with a stand-in operator who answers requests with long takeovers, the controller holds the
  operator's share of the steps near the target, where the fixed rate does not;
- the configuration checks.

numpy only (no JAX, no gymnasium, no simulator):
    python tests/test_operator_time_controller.py
"""
import importlib
import math
import sys
import types
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "serl_launcher"))


def _load():
    """AQIConfig and ActiveQueryGate. The package's __init__ imports gymnasium and JAX; where they are missing (this
    test needs neither), the two numpy-only modules are loaded on their own."""
    try:
        from serl_launcher.aqi.config import AQIConfig
        from serl_launcher.aqi.query_gate import ActiveQueryGate
        return AQIConfig, ActiveQueryGate
    except ImportError:
        pkg = types.ModuleType("serl_launcher.aqi")
        pkg.__path__ = [str(REPO / "serl_launcher" / "serl_launcher" / "aqi")]
        sys.modules["serl_launcher.aqi"] = pkg
        cfg = importlib.import_module("serl_launcher.aqi.config")
        gate = importlib.import_module("serl_launcher.aqi.query_gate")
        return cfg.AQIConfig, gate.ActiveQueryGate


AQIConfig, ActiveQueryGate = _load()

CTRL = dict(query_target_operator_share=0.25, query_rate_gain=0.005, query_rate_horizon=1000,
            query_rate_min=0.005, query_rate_max=0.5)
ASK = dict(mode="aqi", trigger_terms=("uncertainty",), trigger_combiner="max", query_target_rate=0.10,
           query_warmup_steps=500, query_cooldown_steps=5, query_min_on_steps=10)
RANDOM = dict(mode="aqi", trigger_terms=(), random_request_rate=0.05, query_warmup_steps=500,
              query_cooldown_steps=5, query_min_on_steps=10)


def _cfg(**kw):
    return AQIConfig(**kw)


def _expect_error(**kw):
    try:
        AQIConfig(**kw)
    except AssertionError:
        return
    raise AssertionError(f"no error for {kw}")


# ---------------------------------------------------------------------------- off
def test_off_keeps_the_fixed_rates():
    """Without a target every eligible decision is the fixed rule: request iff the score exceeds the (1 - rate)
    quantile of the window; the rates never move, whatever the operator does."""
    rng = np.random.default_rng(0)
    g = ActiveQueryGate(_cfg(**ASK))
    assert not g.controller_on
    n_eligible = 0
    for t in range(3000):
        eligible = (g.total_steps + 1 > g.cfg.query_warmup_steps and g._on_steps_left == 0
                    and g._cooldown_left == 0)
        score = float(rng.normal())
        rec = g.step({"uncertainty": score}, hard_violation=False)
        g.update_cost(t % 3 == 0)
        assert "query_rate" not in rec and "op_share_ema" not in rec
        if eligible:
            n_eligible += 1
            tau = float(np.quantile(g._score_window, 1.0 - 0.10))
            assert rec["tau_eff"] == tau and rec["request"] == (rec["a_score"] > tau)
    assert n_eligible > 500 and g.request_rate == 0.10 and g._random_rate == 0.0
    r = ActiveQueryGate(_cfg(**RANDOM))
    for _ in range(3000):
        r.step({}, hard_violation=False)
        r.update_cost(True)
    assert r.request_rate == 0.05 and r._quantile_rate is None
    assert ActiveQueryGate(_cfg(**ASK)).state_dict()["op_share_target"] is None


# ---------------------------------------------------------------------------- the update rule
def _replay(base, inds, k=0.005, H=1000, T=0.25, lo=0.005, hi=0.5, warm=500):
    """The rule written out: every step the moving average, after the warm-up the log-rate step."""
    r = base["query_target_rate"] if "query_target_rate" in base else base["random_request_rate"]
    m, out = 0.0, []
    for t, x in enumerate(inds, start=1):
        m += (float(x) - m) / H
        if t > warm:
            r = min(hi, max(lo, r * math.exp(k * (T - m))))
        out.append((r, m))
    return out


def test_update_rule_matches_the_written_rule():
    rng = np.random.default_rng(1)
    inds = (rng.random(6000) < np.linspace(0.6, 0.1, 6000)).tolist()
    for base in (ASK, RANDOM):
        g = ActiveQueryGate(_cfg(**base, **CTRL))
        assert g.controller_on
        want = _replay(base, inds)
        for x, (r, m) in zip(inds, want):
            g.step({"uncertainty": float(rng.normal())} if base is ASK else {}, hard_violation=False)
            g.update_cost(x)
            assert abs(g.request_rate - r) < 1e-12 and abs(g.op_share_ema - m) < 1e-12
        sd = g.state_dict()
        assert abs(sd["query_rate"] - want[-1][0]) < 1e-12 and sd["op_share_target"] == 0.25


def test_no_change_during_the_warm_up():
    g = ActiveQueryGate(_cfg(**ASK, **CTRL))
    for _ in range(500):
        g.step({"uncertainty": 0.0}, hard_violation=False)
        g.update_cost(True)
    assert g.request_rate == 0.10
    g.step({"uncertainty": 0.0}, hard_violation=False)
    g.update_cost(True)
    assert g.request_rate < 0.10


def test_direction_and_bounds():
    for base in (ASK, RANDOM):
        busy, idle = ActiveQueryGate(_cfg(**base, **CTRL)), ActiveQueryGate(_cfg(**base, **CTRL))
        for _ in range(20000):
            busy.step({"uncertainty": 0.0} if base is ASK else {}, hard_violation=False)
            busy.update_cost(True)
            idle.step({"uncertainty": 0.0} if base is ASK else {}, hard_violation=False)
            idle.update_cost(False)
        assert busy.request_rate == 0.005 and idle.request_rate == 0.5


def test_each_arm_adapts_only_its_own_rate():
    a = ActiveQueryGate(_cfg(**ASK, **CTRL))
    r = ActiveQueryGate(_cfg(**RANDOM, **CTRL))
    for _ in range(3000):
        a.step({"uncertainty": 0.0}, hard_violation=False)
        a.update_cost(False)
        r.step({}, hard_violation=False)
        r.update_cost(False)
    assert a._random_rate == 0.0 and a._quantile_rate > 0.10
    assert r._quantile_rate is None and r._random_rate > 0.05


def test_record_carries_the_rate():
    g = ActiveQueryGate(_cfg(**ASK, **CTRL))
    rec = g.step({"uncertainty": 0.3}, hard_violation=False)
    assert rec["query_rate"] == 0.10 and rec["op_share_ema"] == 0.0


def test_random_requests_follow_the_adapted_probability():
    """Random requests start as often as the adapted probability says: with an idle operator the controller raises
    it to its bound, and requests start far more often than at the fixed start value."""
    starts = {}
    for name, cfg in (("fixed", _cfg(**RANDOM, random_request_seed=3)),
                      ("controlled", _cfg(**RANDOM, **CTRL, random_request_seed=3))):
        g = ActiveQueryGate(cfg)
        n = 0
        for t in range(12000):
            rec = g.step({}, hard_violation=False)
            g.update_cost(False)
            n += t >= 10000 and rec["reason"] == "random"          # "random" marks the first step of a request
        starts[name] = n
        if name == "controlled":
            assert g.request_rate == 0.5
    assert starts["controlled"] > 1.5 * starts["fixed"], starts


# ---------------------------------------------------------------------------- closed loop
def _closed_loop(cfg, steps=20000, seed=0, answer_p=0.6, answer_len=30, own_p=0.002, own_len=40):
    """A stand-in operator: a request that starts while the robot acts alone is answered with probability answer_p
    by a takeover of answer_len steps; the operator also takes over on its own (own_p per step, own_len steps). The
    gate learns whether the operator drove one step later, as in the actor loop. Returns the operator's share of the
    steps, overall and over the second half."""
    rng = np.random.default_rng(seed)
    g = ActiveQueryGate(cfg)
    left, drove, ind = 0, False, []
    for _ in range(steps):
        before = g.n_requests
        g.step({"uncertainty": float(rng.normal())} if cfg.query_target_rate else {}, hard_violation=False)
        g.update_cost(drove)
        started = g.n_requests > before
        if left > 0:
            left -= 1
            drove = True
        elif started and rng.random() < answer_p:
            left, drove = answer_len - 1, True
        elif rng.random() < own_p:
            left, drove = own_len - 1, True
        else:
            drove = False
        ind.append(drove)
    ind = np.asarray(ind, float)
    return ind.mean(), ind[steps // 2:].mean()


def test_closed_loop_holds_the_target():
    fixed_all, fixed_late = _closed_loop(_cfg(**{**ASK, "query_target_rate": 0.15}))
    ctrl = [_closed_loop(_cfg(**ASK, **CTRL), seed=s) for s in range(3)]
    rnd = [_closed_loop(_cfg(**RANDOM, **CTRL), seed=s) for s in range(3)]
    assert fixed_late > 0.40, fixed_late                      # the fixed 15 % lets the operator drive far more
    for _all, late in ctrl + rnd:
        assert abs(late - 0.25) < 0.04, late                  # the controller holds the target ...
    a, r = np.mean([x[0] for x in ctrl]), np.mean([x[0] for x in rnd])
    assert abs(a - r) < 0.03, (a, r)                          # ... and both arms get about the same operator time


# ---------------------------------------------------------------------------- configuration
def test_configuration_checks():
    _cfg(**ASK, **CTRL)
    _cfg(**RANDOM, **CTRL)
    _expect_error(**{**ASK, "random_request_rate": 0.05}, **CTRL)           # both rates
    _expect_error(**{**ASK, "query_target_rate": None}, **CTRL)             # neither (the gate keeps its term)
    _expect_error(**{**ASK, "query_target_rate": 0.8}, **CTRL)              # start above the upper bound
    _expect_error(**ASK, **{**CTRL, "query_target_operator_share": 1.0})
    _expect_error(**ASK, **{**CTRL, "query_rate_gain": 0.0})
    _expect_error(**ASK, **{**CTRL, "query_rate_min": 0.6})
    _expect_error(**ASK, **{**CTRL, "query_rate_horizon": 0})
    _cfg(mode="quality", **CTRL)        # inert outside the active modes: no rate needed there


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} tests passed")
