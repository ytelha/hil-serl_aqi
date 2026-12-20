"""Tests for the sampled-action ruler test (examples/sampled_ruler.py, docs/sampled_ruler.md).

- a ruler trial with reset_seed uses the simulator's own random reset; a trial without it is scored as before;
- the recorded offsets of a training start are the ones the simulator's reset draws from that seed;
- the source is checked (config hash), only finished runs with their end checkpoint on disk are scored, and the order
  keeps complete comparisons together;
- the whole run on a fixture with a fake ruler: preflight, commands, resume, one retry, source untouched, report;
- a preflight that does not repeat the recorded score stops before anything else is scored;
- the paired statistics and the reading rules.

    python tests/test_sampled_ruler.py        (numpy only; no GPU, no simulator)
"""
import argparse
import ast
import contextlib
import io
import json
import sys
import tempfile
import types
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
for _p in ("serl_launcher", "examples", "franka_sim"):
    sys.path.insert(0, str(REPO / _p))

import numpy as np                # noqa: E402

import sampled_ruler as sr        # noqa: E402

OPS = ("exp00", "exp01", "exp02", "int00", "int01", "int02")
POSES = [{"dx_mm": float(x), "dyaw_rad": 0.0, "rep": 0} for x in range(-24, 25, 6)]


# ---------------------------------------------------------------- fixture: a finished phase-3 root and a fake ruler
def make_source(root, arms=("keepall", "aqi"), ops=("exp00", "int00"), seeds=(0, 1), recorded=9):
    """arms: the same arms in every campaign, or {campaign: arms}."""
    for name in sr.CAMPAIGNS:
        camp = root / name
        (camp / "checkpoints").mkdir(parents=True)
        (camp / "eval_grid.json").write_text(json.dumps({"trials": POSES, "peg_shape": "hex"}))
        (camp / "suite_setting.json").write_text(json.dumps({"config_sha256": sr.sha256(sr.CONFIGS / f"{name}.yaml")}))
        for arm in (arms.get(name, ()) if isinstance(arms, dict) else arms):
            for op in ops:
                for seed in seeds:
                    cell = f"{arm}_{op}_s{seed}"
                    ck = camp / "checkpoints" / cell
                    ck.mkdir()
                    (ck / ".done").write_text("{}")
                    rows = [{"learner_step": 18000, "env_steps": 18000, "final": False},
                            {"learner_step": 20050, "env_steps": 20000, "final": False},
                            {"learner_step": 20310, "env_steps": 20260, "final": True}]
                    if seed == 1:                       # no checkpoint exactly at the budget: the final one counts
                        rows = [rows[0], rows[2]]
                    (ck / "env_checkpoints.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
                    for r in rows:
                        (ck / f"checkpoint_{r['learner_step']}").mkdir()
                        (ck / f"checkpoint_{r['learner_step']}" / "weights").write_bytes(b"w")
                    ev = camp / "eval_runs" / cell
                    ev.mkdir(parents=True)
                    with open(ev / "trials.jsonl", "w") as f:
                        for r in rows:
                            for i, p in enumerate(POSES):
                                f.write(json.dumps(dict(p, trial=i, checkpoint_step=r["learner_step"],
                                                        success=i < recorded, steps=20 if i < recorded else 300)) + "\n")


class FakeRuler:
    """Writes what eval_ruler.py writes. outcome(arm, sampled, seeded, i) -> success; fail(out) -> crash this call."""

    def __init__(self, outcome, fail=lambda out: False):
        self.outcome, self.fail, self.calls, self.envs = outcome, fail, [], []

    def __call__(self, cmd, log_path, extra_env=None, background=False):
        a = {cmd[i]: cmd[i + 1] for i in range(1, len(cmd) - 1) if cmd[i].startswith("--")}
        self.calls.append(cmd)
        self.envs.append(extra_env)
        out, sampled = Path(a["--out"]), "--noargmax" in cmd
        if self.fail(out):
            return 1
        cell = Path(a["--checkpoint_path"]).name
        step = int(a["--eval_checkpoint_step"])
        assert (Path(a["--checkpoint_path"]) / f"checkpoint_{step}").is_dir()
        grid = json.loads(Path(a["--grid_file"]).read_text())
        out.mkdir(parents=True, exist_ok=True)
        with open(out / "trials.jsonl", "w") as f:
            for i, t in enumerate(grid["trials"]):
                seeded = t.get("reset_seed") is not None
                ok = bool(self.outcome(cell.split("_")[0], sampled, seeded, i))
                rec = {"trial": i, "checkpoint_step": step, "dx_mm": t["dx_mm"], "dyaw_rad": t["dyaw_rad"],
                       "success": ok, "steps": (30 if seeded or i else 25) if ok else 300}
                if seeded:
                    rec.update(reset_seed=t["reset_seed"], dy_mm=t["dy_mm"])
                f.write(json.dumps(rec) + "\n")
        (out / "cell.json").write_text(json.dumps({"checkpoint_step": step, "argmax": not sampled}))
        return 0


def run(source, root, fake, *extra):
    argv = ["run", "--source", str(source), "--root", str(root), "--parallel", "2", "--arms", "keepall,aqi", *extra]
    real = sr.cmd_run
    sr.cmd_run = lambda a: real(a, launch=fake)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return sr.main(argv)
    finally:
        sr.cmd_run = real


def good(arm, sampled, seeded, i):
    """keepall solves everything; aqi solves everything except sampled actions from the training starts (one in six)."""
    return True if arm == "keepall" or not (sampled and seeded) else i % 6 == 0


# ---------------------------------------------------------------- the ruler itself
def _score_grid():
    """_score_grid of eval_ruler.py with fakes for jax and the flags (the module itself needs jax and a simulator)."""
    src = (REPO / "examples" / "eval_ruler.py").read_text(encoding="utf-8")
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "_score_grid")
    jax = types.SimpleNamespace(random=types.SimpleNamespace(split=lambda k: (k, k)), device_put=lambda x: x,
                                device_get=lambda x: x)
    ns = {"jax": jax, "np": np, "json": json, "_state_vec": lambda obs: np.zeros(3), "print": lambda *a, **k: None,
          "FLAGS": types.SimpleNamespace(argmax=True, max_steps=300, control_hz=10.0)}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "eval_ruler", "exec"), ns)
    return ns["_score_grid"]


class _Env:
    def __init__(self):
        self.resets = []

    def reset(self, **kw):
        self.resets.append(kw)
        return {}, {}

    def step(self, action):
        return {}, 1, True, False, {}


class _Target:
    def __init__(self):
        self.poses = []

    def set_eval_reset_pose(self, dx, dyaw):
        self.poses.append((dx, dyaw))


def test_reset_seed_in_the_ruler():
    score = _score_grid()
    agent = types.SimpleNamespace(sample_actions=lambda observations, argmax, seed: np.zeros(6))
    spec = [{"dx_mm": -24.0, "dyaw_rad": 0.0, "rep": 0},
            {"dx_mm": 5.0, "dy_mm": -3.0, "dyaw_rad": 0.1, "rep": 0, "reset_seed": 1003}]
    env, target, tf = _Env(), _Target(), io.StringIO()
    trials, _ = score(agent, env, spec, "hook", target, None, None, None, 10.0, 0, tf, 5)
    assert env.resets == [{}, {"seed": 1003}]                 # a plain trial resets without any argument, as before
    assert target.poses == [(-0.024, 0.0), (None, None)]      # (None, None) = the env's own randomisation
    assert "reset_seed" not in trials[0] and "dy_mm" not in trials[0]
    assert trials[1]["reset_seed"] == 1003 and trials[1]["dy_mm"] == -3.0
    assert [json.loads(x)["trial"] for x in tf.getvalue().splitlines()] == [0, 1]
    for kind in ("env_random", "franka"):                     # cannot place a training start there: refuse
        drv = types.SimpleNamespace(apply=lambda dx, dyaw: None)
        try:
            score(agent, _Env(), spec[1:], kind, _Target(), drv, None, None, 10.0, 0, io.StringIO(), 5)
        except SystemExit as exc:
            assert "reset_seed" in str(exc)
        else:
            raise AssertionError(f"reset_seed accepted with pose control {kind}")


def test_training_starts_are_the_simulators_own_draws():
    # the draws of PandaPegInsertGymEnv.reset, in its own order: xy together, then the yaw
    src = (REPO / "franka_sim/franka_sim/envs/panda_peg_insert_gym_env.py").read_text(encoding="utf-8")
    body = src[src.index("def reset(self, seed=None"):src.index("def step(self")]
    order = ["self._random = np.random.RandomState(seed)", "elif self.randomize_reset:",
             "-self.random_xy_range, self.random_xy_range, size=2",
             "self._random.uniform(-self.random_rz_range, self.random_rz_range)"]
    at = [body.index(x) for x in order]
    assert at == sorted(at) and body.count("self._random.uniform(") == 2
    r = np.random.RandomState(1004)
    xy = r.uniform(-0.025, 0.025, size=2)
    rz = r.uniform(-0.2, 0.2)
    assert sr.training_start(1004, 0.025, 0.2) == (float(xy[0]), float(xy[1]), float(rz))
    # the grid: the campaign's own poses unchanged, then the starts; its hash is the one eval_ruler.py checks
    g = sr.make_grid({"trials": POSES, "peg_shape": "hex"}, 0.025, 0.2, 12, 1000)
    assert g["trials"][:9] == POSES and len(g["trials"]) == 21
    assert [t["reset_seed"] for t in g["trials"][9:]] == list(range(1000, 1012))
    assert all(abs(t["dx_mm"]) <= 25 and abs(t["dy_mm"]) <= 25 and abs(t["dyaw_rad"]) <= 0.2 for t in g["trials"][9:])
    ruler = (REPO / "examples" / "eval_ruler.py").read_text(encoding="utf-8")
    fn = next(n for n in ast.parse(ruler).body if isinstance(n, ast.FunctionDef) and n.name == "_sha256_of_grid")
    import hashlib
    ns = {"json": json, "hashlib": hashlib}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "eval_ruler", "exec"), ns)
    assert ns["_sha256_of_grid"](json.loads(json.dumps(g))) == g["sha256"]
    for name in sr.CAMPAIGNS:                                 # both campaigns train from the wider start range
        knobs = sr.rc._sim_task(sr.campaign_args(name))
        assert (knobs["random_xy"], knobs["random_rz"]) == (0.025, 0.2), knobs


# ---------------------------------------------------------------- choosing what to score
def test_jobs_and_source_checks():
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "phase3"
        make_source(src, arms=("keepall", "aqi", "bc-random"))
        assert all(sr.check_source(src, n) is None for n in sr.CAMPAIGNS)
        (src / "X1_careless" / "checkpoints" / "aqi_exp00_s0" / ".done").unlink()      # not finished
        gone = src / "X2_careful" / "checkpoints" / "keepall_int00_s0" / "checkpoint_20050"
        (gone / "weights").unlink()
        gone.rmdir()                                                                  # its end checkpoint was pruned
        jobs, skipped = sr.find_jobs(src)
        assert len(jobs) == 14 and len(skipped) == 2, (len(jobs), skipped)
        assert any("not finished" in s for s in skipped) and any("not on disk" in s for s in skipped)
        assert {j["arm"] for j in jobs} == {"keepall", "aqi"}                          # bc-random is not in the test
        assert {(j["seed"], j["step"]) for j in jobs} == {(0, 20050), (1, 20310)}
        # one operator and seed is complete (both campaigns, all arms) before the next one starts
        groups = []
        for j in jobs:
            if not groups or groups[-1] != (j["seed"], j["operator"]):
                groups.append((j["seed"], j["operator"]))
        assert len(groups) == len(set(groups)) == 4 and groups[0] == (0, "exp00"), groups
        assert jobs[0]["arm"] == "keepall"
        # a source trained with another config is refused, before anything is scored
        (src / "X1_careless" / "suite_setting.json").write_text(json.dumps({"config_sha256": "0" * 64}))
        assert "config" in sr.check_source(src, "X1_careless")
        fake = FakeRuler(good)
        assert run(src, Path(td) / "out", fake) == 2 and not fake.calls
        assert sr._json(Path(td) / "out" / "STATUS.json")["state"].startswith("stopped")
        assert run(src, src / "inside", fake) == 2 and not (src / "inside").exists()


# ---------------------------------------------------------------- the whole run
def test_full_run_resume_retry_and_report():
    with tempfile.TemporaryDirectory() as td:
        src, root, res = Path(td) / "phase3", Path(td) / "out", Path(td) / "res"
        make_source(src)
        before = sr.fingerprint(src)
        dry = FakeRuler(good)
        assert run(src, root, dry, "--dry") == 0 and not dry.calls
        broke = []

        def fail(out):                                        # this scoring crashes once, then works
            if out.parts[-2:] == ("aqi_int00_s1", "sampled") and "X2_careful" in out.parts and not broke:
                broke.append(out)
                return True
            return False
        fake = FakeRuler(good, fail)
        assert run(src, root, fake) == 0
        assert len(broke) == 1 and len(fake.calls) == 2 * 16 + 1       # 16 runs x 2 modes, one of them tried twice
        st = sr._json(root / "STATUS.json")
        assert st["state"] == "finished" and st["done"] == st["total"] == 32 and not st["failed"], st
        assert any("unchanged" in n for n in st["notes"]) and st["eta_h"] is None
        # the fixture recorded 20 steps per solved pose; the fake ruler needs 25 at the first pose and 30 at the others
        assert any("9 of 9 poses; of the 9 solved both times, 0 took the same" in n and "difference 9.4" in n
                   for n in st["notes"]), st["notes"]
        assert sr.fingerprint(src) == before
        # the commands: the campaign's own settings, one checkpoint, no operator, no campaign certificate, both modes
        first = [str(x) for x in fake.calls[0]]
        for k, v in (("--exp_name", "sim_peg_insertion"), ("--peg_shape", "hex"), ("--max_steps", "300"),
                     ("--eval_last_k", "1"), ("--select", "pooled"), ("--eval_checkpoint_step", "20050")):
            assert first[first.index(k) + 1] == v, (k, first)
        assert "--noprefer_certified" in first and "--no_realtime" in first
        assert "--argmax" in first and "--noargmax" in [str(x) for x in fake.calls[1]]
        e = fake.envs[0]
        assert e["SIM_RPY_BOX"] == "0.1,0.1,0.4" and e["SIM_RANDOM_XY"] == "0.025" and e["SIM_RANDOM_RZ"] == "0.2"
        assert e["SIM_DISABLE_SPACEMOUSE"] == "1" and float(e["XLA_PYTHON_CLIENT_MEM_FRACTION"]) <= 0.3
        # a restart scores nothing again, except what is missing or incomplete
        again = FakeRuler(good)
        assert run(src, root, again) == 0 and not again.calls
        broken = root / "scores" / "X1_careless" / "keepall_exp00_s1" / "sampled" / "trials.jsonl"
        broken.write_text("\n".join(broken.read_text().splitlines()[:5]) + "\n")
        assert run(src, root, again) == 0 and len(again.calls) == 1
        # another number of starts or another source needs another folder
        assert run(src, root, again, "--starts", "3") == 2
        # the report
        with contextlib.redirect_stdout(io.StringIO()):
            assert sr.main(["report", "--root", str(root), "--results", str(res)]) == 0
        out = sr._json(res / "sampled_ruler.json")["campaigns"]
        for camp in sr.CAMPAIGNS:
            c = out[camp]
            assert c["check"] == [72, 72] and c["reading"] == "sampling", c
            aqi = c["arms"]["aqi"]
            assert abs(aqi["sampling"]["mean"] + 100 * 10 / 12) < 1e-6 and aqi["sampling"]["down"] == 4
            assert aqi["sampling_ruler"]["mean"] == 0 and aqi["starts"]["mean"] == 0
            assert c["arms"]["keepall"]["sampling"]["mean"] == 0
            assert c["arms"]["keepall"]["sampling_vs_keepall"] is None
        text = (res / "SAMPLED_RULER_REPORT.md").read_text(encoding="utf-8")
        assert "Reading: sampling." in text and text.count("| X1_careless | ") == 8
        assert len(sr._json(res / "sampled_ruler_runs.json")) == 16


def test_preflight_stops_the_test():
    with tempfile.TemporaryDirectory() as td:
        src, root = Path(td) / "phase3", Path(td) / "out"
        make_source(src)
        # the repeated deterministic score differs from the recorded 9/9 in three poses: other settings
        fake = FakeRuler(lambda arm, sampled, seeded, i: i >= 3)
        assert run(src, root, fake) == 3 and len(fake.calls) == 2
        st = sr._json(root / "STATUS.json")
        assert "preflight" in st["state"] and any("6 of 9" in n for n in st["notes"]), st
        # it crashes: stopped as well, with the failure named
        root2, crash = Path(td) / "out2", FakeRuler(good, lambda out: True)
        assert run(src, root2, crash) == 3 and sr._json(root2 / "STATUS.json")["failed"]


# ---------------------------------------------------------------- statistics and reading rules
def _runs(values, camp="X1_careless"):
    """values: {arm: [(det, sampled) in % per run]} on the training starts; the ruler poses all at 100 %."""
    out = []
    for arm, v in values.items():
        for k, (det, smp) in enumerate(v):
            out.append({"campaign": camp, "arm": arm, "operator": OPS[k % 6], "seed": k // 6, "cell": "c", "step": 1,
                        "match": [9, 9], "step_diffs": [0, 3], "cond": {key: {"n": 12, "success": x / 100, "steps": 30.0} for key, x in
                                                  (("training/deterministic", det), ("training/sampled", smp),
                                                   ("ruler/deterministic", 100), ("ruler/sampled", 100))}})
    return out


def test_step_counts_and_logs():
    rec = [{"success": True, "steps": 20}, {"success": True, "steps": 40}, {"success": False, "steps": 300}]
    new = [{"success": True, "steps": 21}, {"success": False, "steps": 300}, {"success": False, "steps": 300},
           {"success": True, "steps": 5, "reset_seed": 1000}]         # training starts are not part of the check
    assert sr.compare(rec, new) == (2, 3, [1])
    assert "1 took the same" in sr._steps_note([1]) and "cannot be compared" in sr._steps_note([])
    assert sr._p(0.0004) == "p < 0.001" and sr._p(0.03) == "p 0.030"
    with tempfile.TemporaryDirectory() as td:                         # a second attempt keeps the first one's log
        job = {"campaign": "X1_careless", "cell": "aqi_exp00_s0", "step": 5, "checkpoint_path": td}
        args = sr.campaign_args("X1_careless")

        def crash(cmd, log, extra_env=None):
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(f"attempt {len(list(log.parent.iterdir()))}")
            return 1
        assert not sr.score(td, args, job, "sampled", 0.1, crash) and not sr.score(td, args, job, "sampled", 0.1, crash)
        logs = {p.name: p.read_text() for p in (Path(td) / "logs").iterdir()}
        assert logs == {"X1_careless__aqi_exp00_s0__sampled.previous.log": "attempt 0",
                        "X1_careless__aqi_exp00_s0__sampled.log": "attempt 1"}, logs


def test_paired_statistics():
    runs = _runs({"keepall": [(100, 90)] * 12, "aqi": [(100, 50)] * 10 + [(100, 100)] * 2})
    x = sr.paired(runs, "X1_careless", "aqi", "training/sampled", "training/deterministic")
    assert x["n"] == 12 and x["down"] == 10 and x["same"] == 2 and abs(x["mean"] + 500 / 12) < 1e-6
    assert abs(x["sign_p"] - 2 / 2 ** 10) < 1e-12 and x["operators_down"] == 6
    assert abs(x["operator_p"] - 2 / 64) < 1e-12                       # all six operator means below zero: 2 of 64
    y = sr.paired(runs, "X1_careless", "aqi", "training/sampled", "training/deterministic", ref="keepall")
    assert abs(y["mean"] - (x["mean"] + 10)) < 1e-6 and y["up"] == 2 and y["down"] == 10
    assert sr.paired(runs, "X1_careless", "bc", "training/sampled", "training/deterministic") is None
    assert sr.flip_p([1.0, -1.0]) == 1.0 and sr.flip_p([]) is None


def _reading(values, ruler_sampled=None):
    runs = _runs(values)
    for r in runs:
        if ruler_sampled and r["arm"] in ruler_sampled:
            r["cond"]["ruler/sampled"]["success"] = ruler_sampled[r["arm"]] / 100
    _text, out = sr.render(runs, {})
    return out["campaigns"]["X1_careless"]


def test_reading_rules():
    flat = [(100, 98)] * 12
    drop = [(100, 40)] * 9 + [(100, 100)] * 3                  # mean -45, 9 of 12 down: a drop
    assert _reading({"keepall": flat, "bc": drop})["reading"] == "sampling"
    assert _reading({"keepall": drop, "bc": drop})["reading"] == "sampling affects other arms too"
    assert _reading({"keepall": flat, "bc": flat})["reading"] == "not sampling"
    rare = [(100, 0)] * 8 + [(100, 100)] * 4                   # large mean, but only 8 of 12 down: no drop
    assert _reading({"keepall": flat, "bc": rare})["reading"] == "not sampling"
    small = [(100, 81)] * 12                                   # 12 of 12 down, but by 19 points: no drop
    assert _reading({"keepall": flat, "bc": small})["reading"] == "not sampling"
    assert _reading({"keepall": flat, "bc": [(100, 80)] * 12})["reading"] == "sampling"      # exactly 20 points
    assert _reading({"bc": drop})["reading"] == "incomplete"
    # the starts alone are named next to the verdict on sampling
    hard = _reading({"keepall": flat, "bc": [(60, 58)] * 12})
    assert hard["reading"] == "not sampling" and "leaves hard starts out" in hard["why"] and "bc" in hard["why"]
    # below 40 % on the training starts, the ruler poses decide the effect of sampling
    low = {"keepall": flat, "bc": [(20, 15)] * 12}
    assert _reading(low)["reading"] == "not sampling"
    r = _reading(low, {"bc": 30})
    assert r["reading"] == "sampling" and "ruler poses for bc" in r["why"], r


# ---------------------------------------------------------------- every arm of phase 4, after the pipeline's own test
def test_phase4_all_covers_every_arm_of_the_configs():
    try:
        sr.configure("phase4-all")
        assert sr.CAMPAIGNS == ("Y1_careless", "Y2_careful", "Y3_no_imitation", "Y4_mask", "Y5_update_rate")
        seen, imitating = [], set()
        for name in sr.CAMPAIGNS:
            cfg = sr.rc.load_config(str(sr.CONFIGS / f"{name}.yaml"))
            seen += list(cfg["methods"])
            for a in cfg["methods"]:                      # the arm's own weight, else an override, else the campaign's
                w = next((d["bc_loss_weight"] for d in ((cfg.get("arms") or {}).get(a) or {},
                                                         (cfg.get("method_overrides") or {}).get(a) or {},
                                                         cfg.get("aqi") or {}) if "bc_loss_weight" in d), 0.0)
                imitating |= {a} if float(w) > 0 else set()
        assert set(seen) == set(sr.ARMS) and len(sr.ARMS) == len(set(sr.ARMS)), sorted(set(seen) ^ set(sr.ARMS))
        assert imitating == set(sr.IMITATION), imitating
        # a campaign without keepall borrows Y1's only if its operator is Y1's (careless in the same share)
        y1 = sr.rc.load_config(str(sr.CONFIGS / "Y1_careless.yaml"))
        assert "keepall" in y1["methods"] and set(sr.KEEPALL_FROM.values()) == {"Y1_careless"}
        assert set(sr.KEEPALL_FROM) == {"Y3_no_imitation", "Y4_mask", "Y5_update_rate"}
        for name in sr.CAMPAIGNS:
            cfg = sr.rc.load_config(str(sr.CONFIGS / f"{name}.yaml"))
            same = all((cfg.get("aqi") or {}).get(k) == y1["aqi"].get(k)
                       for k in ("synthetic_inconsistent", "synthetic_bad_share"))
            assert ("keepall" in cfg["methods"] or name in sr.KEEPALL_FROM) == same, name
        # the pipeline's own test keeps its campaigns and arms; its arms are a part of the new study's
        p4 = sr.STUDIES["phase4"]
        assert p4["campaigns"] == ("Y1_careless", "Y2_careful") and p4["reference"] == ("keepall",)
        assert p4["imitation"] == ("bc-cap", "bc-discard-cap", "aqi-ctrl-cap") and "ref_campaign" not in p4
        assert set(p4["imitation"]) <= set(sr.IMITATION) and set(p4["reference"]) <= set(sr.REFERENCE)
        sr.configure("phase4-all", ["Y5_update_rate", "Y1_careless"])
        assert sr.CAMPAIGNS == ("Y1_careless", "Y5_update_rate")
        try:
            sr.configure("phase4-all", ["Y9_none"])
            raise AssertionError("an unknown campaign was accepted")
        except ValueError as exc:
            assert "Y9_none" in str(exc)
    finally:
        sr.configure("phase3")


def _bc_fails_sampled(arm, sampled, seeded, i):
    """Imitating arms fail sampled actions from the training starts (one in six solved); every other arm solves all."""
    return True if arm not in sr.STUDIES["phase4-all"]["imitation"] or not (sampled and seeded) else i % 6 == 0


def _main(fake, argv):
    real = sr.cmd_run
    sr.cmd_run = lambda a: real(a, launch=fake)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return sr.main(argv)
    finally:
        sr.cmd_run = real


def test_phase4_all_extends_the_pipelines_own_test():
    arms = {"Y1_careless": ("keepall", "asks-ctrl", "bc-cap"), "Y2_careful": ("bc-cap",),
            "Y3_no_imitation": ("discard",), "Y4_mask": ("ens-nomask",), "Y5_update_rate": ("hilserl-g20",)}
    try:
        with tempfile.TemporaryDirectory() as td:
            src, own, root, res = (Path(td) / x for x in ("phase4", "phase4_sampled", "phase4_sampled_all", "res"))
            sr.configure("phase4-all")
            make_source(src, arms=arms)                   # 7 arms x 2 operators x 2 seeds = 28 finished runs
            before = {n: sr.fingerprint(src, [n]) for n in sr.CAMPAIGNS}
            # 1) the pipeline's own test: keepall and bc-cap of Y1, bc-cap of Y2 (12 runs)
            first = FakeRuler(_bc_fails_sampled)
            assert _main(first, ["run", "--study", "phase4", "--source", str(src), "--root", str(own),
                                 "--parallel", "2"]) == 0
            assert len(first.calls) == 2 * 12 and sr._json(own / "STATUS.json")["state"] == "finished"
            # 2) every arm, in a copy of that folder: only the 16 new runs are scored, the preflight on one of them
            import shutil
            shutil.copytree(own, root)
            second = FakeRuler(_bc_fails_sampled)
            assert _main(second, ["run", "--study", "phase4-all", "--source", str(src), "--root", str(root),
                                  "--parallel", "2"]) == 0
            scored_now = {Path(dict(zip(c, c[1:]))["--checkpoint_path"]).parent.parent.name + "/"
                          + Path(dict(zip(c, c[1:]))["--checkpoint_path"]).name for c in second.calls}
            assert len(second.calls) == 2 * 16 and len(scored_now) == 16, len(second.calls)
            assert not any(s.split("/")[1].split("_")[0] in ("keepall", "bc-cap") and s.startswith(("Y1", "Y2"))
                           for s in scored_now), scored_now
            st = sr._json(root / "STATUS.json")
            assert st["state"] == "finished" and st["done"] == st["total"] == 56 and not st["failed"], st
            assert any("unchanged" in n for n in st["notes"]) and any("preflight:" in n for n in st["notes"])
            pre = next(n for n in st["notes"] if n.startswith("preflight on"))
            assert not any(x in pre for x in ("Y1_careless/keepall", "Y1_careless/bc-cap", "Y2_careful/")), pre
            assert len(st["earlier"]) == 1 and "(finished)" in st["earlier"][0] and "preflight" in st["earlier"][0]
            assert set(sr._json(root / "source.json")["fingerprints"]) == set(sr.CAMPAIGNS)
            assert {n: sr.fingerprint(src, [n]) for n in sr.CAMPAIGNS} == before
            assert len(sr._json(root / "jobs.json")) == 28
            assert sr._json(own / "STATUS.json")["state"] == "finished" and len(sr._json(own / "jobs.json")) == 12
            # 3) one campaign again: nothing to score, and the other campaigns stay in the folder's list
            third = FakeRuler(_bc_fails_sampled)
            assert _main(third, ["run", "--study", "phase4-all", "--campaigns", "Y5_update_rate", "--source", str(src),
                                 "--root", str(root)]) == 0 and not third.calls
            assert len(sr._json(root / "jobs.json")) == 28 and len(sr._json(root / "STATUS.json")["earlier"]) == 2
            try:
                _main(third, ["run", "--study", "phase4-all", "--campaigns", "Y9_none", "--source", str(src),
                              "--root", str(root)])
                raise AssertionError("an unknown campaign was accepted")
            except SystemExit as exc:
                assert exc.code == 2
            # 4) the report: every campaign, Y1's keepall as the reference where a campaign has none
            with contextlib.redirect_stdout(io.StringIO()):
                assert sr.main(["report", "--study", "phase4-all", "--root", str(root), "--results", str(res)]) == 0
            out = sr._json(res / "sampled_ruler.json")["campaigns"]
            assert set(out) == set(sr.CAMPAIGNS)
            assert out["Y1_careless"]["reading"] == "sampling" and "keepall_from" not in out["Y1_careless"]
            assert out["Y2_careful"]["reading"] == "incomplete"
            for camp in ("Y3_no_imitation", "Y4_mask", "Y5_update_rate"):
                c = out[camp]
                assert c["reading"] == "no drop without imitation" and c["keepall_from"] == "Y1_careless", c
                (arm,) = c["arms"]
                assert c["arms"][arm]["sampling"]["mean"] == 0 and c["arms"][arm]["sampling_vs_keepall"]["n"] == 4
            bc = out["Y1_careless"]["arms"]["bc-cap"]
            assert abs(bc["sampling"]["mean"] + 100 * 10 / 12) < 1e-6 and bc["sampling_vs_keepall"]["n"] == 4
            assert out["Y2_careful"]["arms"]["bc-cap"]["sampling_vs_keepall"] is None      # as in the pipeline's test
            text = (res / "SAMPLED_RULER_REPORT.md").read_text(encoding="utf-8")
            assert "minus keepall's in Y1_careless (same operators and seeds)" in text
            assert "Earlier sessions in this folder" in text and "Reading: no drop without imitation." in text
            assert len(sr._json(res / "sampled_ruler_runs.json")) == 28
            # the pipeline's own report of its folder is as before: its arms only, no reference from another campaign
            with contextlib.redirect_stdout(io.StringIO()):
                assert sr.main(["report", "--study", "phase4", "--root", str(own), "--results", str(Path(td) / "r4")]) == 0
            o4 = sr._json(Path(td) / "r4" / "sampled_ruler.json")["campaigns"]
            assert set(o4) == {"Y1_careless", "Y2_careful"} and set(o4["Y1_careless"]["arms"]) == {"keepall", "bc-cap"}
            assert "minus keepall's |" in (Path(td) / "r4" / "SAMPLED_RULER_REPORT.md").read_text(encoding="utf-8")
    finally:
        sr.configure("phase3")


def test_reading_without_imitation():
    try:
        sr.configure("phase4-all")
        flat, drop = [(100, 98)] * 12, [(100, 40)] * 9 + [(100, 100)] * 3

        def reading(values):
            _t, out = sr.render(_runs(values, camp="Y5_update_rate"), {})
            return out["campaigns"]["Y5_update_rate"]
        assert reading({"hilserl": flat, "ens-g20": flat})["reading"] == "no drop without imitation"
        r = reading({"hilserl": flat, "ens-g20": drop})
        assert r["reading"] == "sampling affects arms without imitation" and "ens-g20" in r["why"], r
        assert "hilserl," not in r["why"]
    finally:
        sr.configure("phase3")


def test_launcher_and_docs():
    sh = (REPO / "tools" / "run_sampled_ruler_unattended.sh").read_bytes()
    assert b"\r\n" not in sh and sh.startswith(b"#!/usr/bin/env bash")
    text = sh.decode("utf-8")
    assert "git push" not in text and 'PYTHONPATH="${PYTHONPATH:-}"' in text
    for f in ("tools/run_utd_pilot_unattended.sh", "tools/utd_pilot_watchdog.sh", "tests/test_phase3.py"):
        assert f in text and (REPO / f).exists(), f
    doc = (REPO / "docs" / "sampled_ruler.md").read_text(encoding="utf-8")
    ap = argparse.Namespace(starts=sr.N_STARTS)
    assert f"({ap.starts})" in doc and "120 runs" in doc and "5 040 trials" in doc
    assert 5 * 2 * 12 == 120 and 120 * 2 * (len(POSES) + sr.N_STARTS) == 5040
    assert f"{sr.SEED0} to {sr.SEED0 + sr.N_STARTS - 1}" in doc and "at least 8" in doc.lower() and sr.MATCH_MIN == 8
    assert "−20 points" in doc and "9 of 12" in doc and "less than 40 %" in doc
    assert (sr.DROP_PP, sr.DROP_PAIRS, sr.FLOOR_PP) == (20.0, 0.75, 40.0)
    for arm in sr.ARMS:
        assert f"`{arm}`" in doc, arm


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} tests passed")
