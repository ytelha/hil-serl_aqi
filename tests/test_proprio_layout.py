"""Every lookup in the flattened "state" must find what SERLObsWrapper put there.

The wrapper flattens a gym.spaces.Dict, and gymnasium sorts a plain dict by
key: the state is alphabetical, whatever the order of proprio_keys. The code
before 2026-12-22 added the offsets up in the order of proprio_keys, so its
"force" was one torque and two velocity values, and its "height" was a force.

Needs gymnasium and jax (the training environment). Run from the repo root with
    python -m pytest tests/test_proprio_layout.py -q
    python tests/test_proprio_layout.py
"""

import json
import sys
import tempfile
from pathlib import Path

import gymnasium as gym
import numpy as np

REPO = Path(__file__).resolve().parent.parent
for _p in ("serl_launcher", "examples"):
    sys.path.insert(0, str(REPO / _p))

import quality_signal_audit as qa                                  # noqa: E402
from serl_launcher.aqi import runtime as rt                        # noqa: E402
from serl_launcher.aqi.config import AQIConfig                     # noqa: E402
from serl_launcher.aqi.skill import features_from_aqi_logs         # noqa: E402
from serl_launcher.utils.obs_view import resolve_state_slices      # noqa: E402
from serl_launcher.wrappers.serl_obs_wrappers import SERLObsWrapper  # noqa: E402

# proprio_keys of the insertion experiments, in their order
KEYS = ["tcp_pose", "tcp_vel", "tcp_force", "tcp_torque", "gripper_pose"]
# |force| = 13 N, |torque| = 1.3 Nm, 0.07 m below the reset pose
PARTS = {"tcp_pose": [0.01, 0.02, 0.07, 0.1, 0.2, 0.3],
         "tcp_vel": [1.1, 1.2, 1.3, 1.4, 1.5, 1.6],
         "tcp_force": [3.0, 4.0, 12.0], "tcp_torque": [0.3, 0.4, 1.2],
         "gripper_pose": [0.5]}
# what the old code wrote to meta.json, and what it writes now
OLD = {"tcp_pose": [0, 6], "tcp_vel": [6, 12], "tcp_force": [12, 15],
       "tcp_torque": [15, 18], "gripper_pose": [18, 19]}
NEW = {"gripper_pose": [0, 1], "tcp_force": [1, 4], "tcp_pose": [4, 10],
       "tcp_torque": [10, 13], "tcp_vel": [13, 19]}


class _Robot(gym.Env):
    action_space = gym.spaces.Box(-1.0, 1.0, (6,))
    observation_space = gym.spaces.Dict({
        "state": gym.spaces.Dict({
            k: gym.spaces.Box(-np.inf, np.inf, (len(v),))
            for k, v in PARTS.items()}),
        "images": gym.spaces.Dict({})})


def _env_and_obs(keys):
    env = SERLObsWrapper(_Robot(), proprio_keys=list(keys))
    parts = {k: np.array(v, np.float32) for k, v in PARTS.items()}
    return env, env.observation({"state": parts, "images": {}})


def test_slices_find_what_the_wrapper_flattened():
    for keys in (KEYS, KEYS[::-1], sorted(KEYS), KEYS[:3]):
        env, obs = _env_and_obs(keys)
        slices = rt.make_proprio_slicer(env)
        assert set(slices) == set(keys)
        assert max(end for _, end in slices.values()) == len(obs["state"])
        for k, (a, b) in slices.items():
            assert np.allclose(obs["state"][a:b], PARTS[k]), (keys, k)
        # the labels of the live window
        assert resolve_state_slices(env) == [
            (k, a, b) for k, (a, b) in slices.items()]
    env, _ = _env_and_obs(KEYS)
    assert {k: list(v) for k, v in rt.make_proprio_slicer(env).items()} == NEW
    assert rt.make_proprio_slicer(env, ["tcp_force"]) == {"tcp_force": (1, 4)}


def test_runtime_reads_force_torque_and_depth():
    env, obs = _env_and_obs(KEYS)
    rt.q_stats_single = lambda agent, o, a: (0.0, 0.1)
    with tempfile.TemporaryDirectory() as tmp:
        r = rt.AQIRuntime(AQIConfig(mode="logged", log_dir=tmp), env=env,
                          operator_id="op", run_name="r",
                          max_episode_length=10)
        rec = r.observe_step(None, obs, np.zeros(6), intervening=False)
        assert np.isclose(rec["f_norm"], 13.0)
        assert np.isclose(rec["tau_norm"], 1.3)
        # deeper in the hole = more progress
        assert np.isclose(r._progress_fn(np.asarray(obs["state"])), 0.07)
        r.close()
        meta = json.loads((Path(tmp) / "r" / "meta.json").read_text())
        assert meta["config"]["proprio_slices"] == NEW


# ------------------------------------------------- logs of the old code
def _states(n=40):
    """At step t: 0.001 t deep, |force| = t N."""
    s = np.zeros((n, 19))
    s[:, 3] = np.arange(n)
    s[:, 4:7] = np.outer(np.arange(n), [0.0, 0.002, 0.001])
    s[:, 12:15] = 0.5                         # torque z, velocity x y
    return s


def _write_run(root, layout, with_steps=True):
    d = Path(root) / "run"
    d.mkdir()
    (d / "meta.json").write_text(json.dumps(
        {"mode": "quality", "operator_id": "exp00",
         "config": {"proprio_slices": layout} if layout else {}}))
    segs = [{"episode": 0, "start_step": t0, "length": n,
             "episode_success": True,
             "features": {"f_peak": f, "d_progress": -4.0, "d_value": dv,
                          "d_progress_post": -9.0, "t_int": n}}
            for t0, n, f, dv in ((5, 6, 0.87, 0.1), (20, 4, 0.17, 0.3))]
    (d / "segments.jsonl").write_text("".join(json.dumps(s) + "\n"
                                              for s in segs))
    (d / "episodes.jsonl").write_text(json.dumps(
        {"episode": 0, "length": 40, "success": True}) + "\n")
    if with_steps:
        (d / "steps.jsonl").write_text("".join(json.dumps(
            {"episode": 0, "step": t, "state": s.tolist(), "mu_q": 0.1,
             "f_norm": 0.87}) + "\n" for t, s in enumerate(_states())))
    return d


def test_audit_recomputes_force_and_progress_of_old_runs():
    for layout in (OLD, None):                # None: older than the layout
        with tempfile.TemporaryDirectory() as tmp:
            _write_run(tmp, layout)
            r, r2 = qa.load_segments(tmp, max_episode_steps=40)
            assert np.isclose(r["f_peak"], 10.0)            # steps 5..10
            assert np.isclose(r2["f_peak"], 23.0)           # steps 20..23
            assert np.isclose(r["d_progress"], 0.005)
            assert np.isclose(r["d_progress_post"], 0.016)  # 10 steps on
            # the score as the run used it: less value, longer, higher
            # recorded "force" (with the real force it would be -1)
            assert np.isclose(r["B"], -3.0) and np.isclose(r2["B"], 3.0)
    with tempfile.TemporaryDirectory() as tmp:   # nothing to recompute from
        _write_run(tmp, OLD, with_steps=False)
        r, _ = qa.load_segments(tmp, max_episode_steps=40)
        assert r["f_peak"] is r["d_progress"] is r["d_progress_post"] is None
        assert r["d_value"] == 0.1 and np.isclose(r["B"], -3.0)


def test_audit_keeps_what_a_new_run_recorded():
    with tempfile.TemporaryDirectory() as tmp:
        _write_run(tmp, NEW)
        r, _ = qa.load_segments(tmp, max_episode_steps=40)
        assert r["f_peak"] == 0.87 and r["d_progress"] == -4.0


def test_skill_tool_reads_the_position():
    with tempfile.TemporaryDirectory() as tmp:
        d = _write_run(tmp, NEW)
        row, = features_from_aqi_logs(str(d))["episode_rows"]
        assert np.allclose(row["positions"], _states()[:, 4:7])


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} tests passed")
