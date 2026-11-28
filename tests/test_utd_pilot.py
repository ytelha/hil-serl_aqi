"""Tests for the update-ratio pilot (examples/campaigns/utd_pilot/, synthetic_suite.py --suite utd,
examples/utd_pilot_analysis.py, serl_launcher/utils/q_bias.py, docs/utd_pilot.md).

- the g20 arms train exactly like their G = 2 twins apart from --cta_ratio 20; no earlier config gets the new flags;
  the ruler gets --q_bias with the checkpoint's number of critics (2 or 10);
- the bias of the critics' estimate against the exact return of a successful ruler trial;
- the analysis (AULC, early success, bias, first-attempt divergences, speed, paired tests) on a fixture;
- the suite's smoke checks and its duration estimate.

    python tests/test_utd_pilot.py        (numpy only; no GPU, no simulator)
"""
import contextlib
import io
import json
import math
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
for _p in ("serl_launcher", "examples", "franka_sim"):
    sys.path.insert(0, str(REPO / _p))

import numpy as np                             # noqa: E402

import run_campaign as rc                      # noqa: E402
import synthetic_suite as ss                   # noqa: E402
import utd_pilot_analysis as ua                # noqa: E402
from serl_launcher.utils import q_bias as qb   # noqa: E402

CAMPS = REPO / "examples" / "campaigns"


def _parse(rel, extra=()):
    cfg_p = str(CAMPS / rel)
    argv = ["--campaign", "unused", "--config", cfg_p, *extra]
    parser = rc.build_arg_parser()
    args = parser.parse_args(argv)
    args.ops_per_tier_map = rc.apply_config(args, rc.load_config(cfg_p), rc._explicit_dests(parser, argv)) or None
    rc.validate_arms(args, args.methods.split(","))
    return args


def _cmds(args, arm, tier="expert", op="exp00", seed=0):
    ck = Path("runs/x/checkpoints/c")
    with contextlib.redirect_stdout(io.StringIO()):
        return ([str(c) for c in rc._learner_cmd(args, ck, Path("d.pkl"), arm, seed, "r")],
                [str(c) for c in rc._actor_cmd(args, ck, arm, tier, op, Path("t.json"), seed, "r")])


def _drop(cmd, flags_with_values):
    out, i = [], 0
    while i < len(cmd):
        if cmd[i] in flags_with_values:
            i += 2
            continue
        out.append(cmd[i])
        i += 1
    return out


# ---------------------------------------------------------------------------- configs and commands
def test_planned_runs():
    ss.configure("utd")
    assert ss.ORDER == ["U0_smoke", "U1_main"]
    assert [ss.planned_cells(n) for n in ss.ORDER] == [4, 24]
    ops = ss.load_yaml(ss.config_path("U1_main"))["operators"]
    assert (ops["expert"], ops["intermediate"], ops["novice"]) == (3, 3, 0)


def test_g20_arms_differ_only_in_the_critic_updates():
    a = _parse("utd_pilot/U1_main.yaml")
    assert a.methods.split(",") == ["hilserl", "ens", "ens-g20", "hilserl-g20"]
    for g20, base in (("ens-g20", "ens"), ("hilserl-g20", "hilserl")):
        for tier, op in (("expert", "exp01"), ("intermediate", "int02")):
            lg, ag = _cmds(a, g20, tier, op)
            lb, ab = _cmds(a, base, tier, op)
            assert lg[lg.index("--cta_ratio") + 1] == "20", g20
            assert "--cta_ratio" not in lb and "--cta_ratio" not in ab and "--cta_ratio" not in ag
            assert _drop(lg, {"--cta_ratio", "--arm"}) == _drop(lb, {"--arm"}), g20
            assert _drop(ag, {"--arm"}) == _drop(ab, {"--arm"}), g20
    le, _ = _cmds(a, "ens")
    assert le[le.index("--aqi_mode") + 1] == "logged" and "--nodemo_pretrain" in le
    assert le[le.index("--critic_ensemble_size") + 1] == "10" and le[le.index("--critic_subsample_size") + 1] == "2"
    lh, ah = _cmds(a, "hilserl-g20")
    assert lh[lh.index("--aqi_mode") + 1] == "hilserl" and "--nodemo_pretrain" in lh
    assert ah[ah.index("--utd_ratio") + 1] == "1" and ah[ah.index("--max_steps") + 1] == "10000"
    assert [lh[lh.index(f) + 1] for f in ("--checkpoint_env_every", "--divergence_guard_every",
                                          "--metrics_log_every")] == ["1000", "100", "100"]


def test_smoke_trains_like_main_but_shorter():
    m, s = _parse("utd_pilot/U1_main.yaml"), _parse("utd_pilot/U0_smoke.yaml")
    assert m.methods == s.methods
    short = {"--max_steps", "--checkpoint_env_every", "--converge_min_steps", "--converge_eval_every",
             "--minutes_per_cell"}
    for arm in m.methods.split(","):
        lm, am = _cmds(m, arm)
        ls, as_ = _cmds(s, arm)
        assert _drop(lm, short) == _drop(ls, short), arm
        assert _drop(am, short) == _drop(as_, short), arm


def test_ruler_gets_q_bias_with_the_number_of_critics():
    a = _parse("utd_pilot/U1_main.yaml")
    assert a.eval_q_bias is True
    assert rc._q_bias_flags(a, "hilserl") == ["--q_bias", "--critic_ensemble_size", "2"]
    assert rc._q_bias_flags(a, "hilserl-g20") == ["--q_bias", "--critic_ensemble_size", "2"]
    assert rc._q_bias_flags(a, "ens") == ["--q_bias", "--critic_ensemble_size", "10"]
    assert rc._q_bias_flags(a, "ens-g20") == ["--q_bias", "--critic_ensemble_size", "10"]


def test_no_earlier_config_gets_the_new_flags():
    for rel in ("final/F2_standard.yaml", "phase3/X1_careless.yaml", "phase3/X2_careful.yaml",
                "ensemble_fix_ablation.yaml", "extension/P4_hexwide.yaml"):
        a = _parse(rel)
        assert not a.eval_q_bias, rel
        for arm in a.methods.split(","):
            if rc._arm_mode(a, arm) in rc.PIPELINES:
                continue
            lc, ac = _cmds(a, arm)
            assert "--cta_ratio" not in lc and "--cta_ratio" not in ac, (rel, arm)
            assert rc._q_bias_flags(a, arm) == [], (rel, arm)


# ---------------------------------------------------------------------------- the bias of the critics
def test_returns_of_a_ruler_trial():
    assert np.allclose(qb.mc_returns(3, True, 0.5), [0.25, 0.5, 1.0])
    assert np.allclose(qb.mc_returns(4, False, 0.97), 0.0)
    assert qb.mc_returns(0, True, 0.97).size == 0


def test_bias_of_exact_and_doubled_estimates():
    g = qb.mc_returns(3, True, 0.5)
    exact = qb.trial_record(np.stack([g, g]), True, 0.5)
    s = qb.summary([exact])
    assert abs(s["normalised_bias_mean"]) < 1e-12 and abs(s["normalised_bias_min"]) < 1e-12
    assert s["share_over_one_mean"] == 0.0 and s["steps"] == 3
    doubled = qb.trial_record(np.stack([2 * g, 2 * g]), True, 0.5)
    s2 = qb.summary([doubled])
    assert abs(s2["normalised_bias_mean"] - 1.0) < 1e-12          # Q = 2 G: over-estimation by the mean return
    assert s2["share_over_one_mean"] == 1 / 3                       # only the last step's 2.0 exceeds 1
    spread = qb.trial_record(np.stack([g - 0.1, g + 0.1]), True, 0.5)
    s3 = qb.summary([spread])
    assert abs(s3["normalised_bias_mean"]) < 1e-12                  # the mean of the critics is exact ...
    assert abs(s3["normalised_bias_min"] + 0.1 / g.mean()) < 1e-12  # ... the minimum under-estimates by 0.1
    assert abs(s3["mean_sigma"] - 0.1) < 1e-12
    pooled = qb.summary([exact, doubled])                           # pooled over steps, not over trials
    assert abs(pooled["normalised_bias_mean"] - 0.5) < 1e-12
    ck = qb.checkpoint_summary([exact, qb.trial_record(np.ones((2, 4)), False, 0.5), None])
    assert ck["success"]["trials"] == 1 and ck["all"]["trials"] == 2
    assert ck["all"]["bias_mean"] == (0.0 * 3 + 1.0 * 4) / 7
    assert qb.summary([]) is None and qb.trial_record(np.zeros((2, 0)), True, 0.5) is None


# ---------------------------------------------------------------------------- analysis
def _write_run(camp, cid, curve_sr, bias=0.0, cta=2, hours=1.0, diverged_first=False, final_env=9980):
    """A U1 run folder: environment-step checkpoints 1 000 ... 9 000 + the final one, their ruler scores with the
    critics' bias, the learner metrics."""
    ck = camp / "checkpoints" / cid
    ev = camp / "eval_runs" / cid
    ck.mkdir(parents=True)
    ev.mkdir(parents=True)
    envs = list(range(1000, 9001, 1000)) + [final_env]
    rows, sr, qrows = [], [], []
    for i, (env, v) in enumerate(zip(envs, curve_sr)):
        rows.append({"learner_step": env, "online_updates": env, "env_steps": env, "final": i == len(envs) - 1})
        sr.append({"step": env, "sr": v})
        qrows.append({"step": env, "success": {"normalised_bias_mean": bias, "normalised_bias_min": bias - 0.2},
                      "all": {"share_over_one_mean": 0.5 if bias > 0.5 else 0.0, "steps": 100}})
    (ck / "env_checkpoints.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (ck / ".done").write_text("{}")
    (ev / "cell.json").write_text(json.dumps({"sr_per_checkpoint": sr, "q_bias_per_checkpoint": qrows,
                                              "q_bias_complete": True, "q_bias_critics": 2}))
    (ck / "episodes.jsonl").write_text(json.dumps({"step": 299, "intervention_count": 1, "intervention_steps": 30,
                                                   "length": 300}) + "\n")
    met = [{"step": s, "phase": "online", "t": 1000.0 + hours * 3600.0 * s / 10000, "online_updates": s,
            "env_received": s, "cta_ratio": cta, "metrics": {"critic/predicted_qs": 0.3 + bias, "critic/critic_loss": 0.01}}
           for s in (100, 5000, 10000)]
    (ck / "learner_metrics.jsonl").write_text("".join(json.dumps(r) + "\n" for r in met))
    if diverged_first:
        (camp / "diverged").mkdir(exist_ok=True)
        (camp / "diverged" / f"{cid}.20261201T000000.json").write_text(json.dumps({"step": 3100}))


def test_analysis_on_fixture():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        u1 = root / "U1_main"
        for op in ("exp00", "exp01", "exp02", "int00", "int01", "int02"):
            _write_run(u1, f"hilserl_{op}_s0", [0.1 * i for i in range(10)], bias=0.1)
            _write_run(u1, f"ens_{op}_s0", [0.1 * i + 0.1 for i in range(10)], bias=0.0)
            _write_run(u1, f"ens-g20_{op}_s0", [0.1 * i + 0.2 for i in range(10)], bias=0.05, cta=20, hours=8.0)
            _write_run(u1, f"hilserl-g20_{op}_s0", [0.05 * i for i in range(10)], bias=0.8, cta=20, hours=6.0,
                       diverged_first=(op == "int01"))
        runs = ua.read_root(root)
        assert len(runs) == 24 and all(r["valid"] for r in runs)
        r = next(x for x in runs if x["cell"] == "ens-g20_exp00_s0")
        assert abs(r["AULC"] - (0.2 + 0.45)) < 1e-9 and abs(r["success_at_4k"] - 0.5) < 1e-9
        assert abs(r["success_at_2k"] - 0.3) < 1e-9 and r["G"] == 20 and r["critics"] == 10
        assert abs(r["bias_mean"] - 0.05) < 1e-12 and abs(r["bias_min"] + 0.15) < 1e-12
        assert r["cta_ratio"] == 20 and abs(r["hours"] - 8.0 * 9900 / 10000) < 1e-9
        assert abs(r["env_steps_per_h"] - 9900 / r["hours"]) < 1e-6 and abs(r["learner_q_max"] - 0.35) < 1e-12
        h = next(x for x in runs if x["cell"] == "hilserl-g20_int01_s0")
        assert h["diverged_first"] and h["valid"] and h["q_over_one"] == 0.5
        assert sum(x["diverged_first"] for x in runs) == 1
        cs = ua.analyse(runs)
        c = next(x for x in cs if x["label"].startswith("ensemble: 20 vs 2"))
        assert c["n"] == 6 and c["better"] == 6 and abs(c["mean_diff"] - 0.1) < 1e-9 and c["holm_p"] is not None
        assert abs(c["secondary"]["success_at_4k"]["mean_diff"] - 0.1) < 1e-9
        t = next(x for x in cs if x["label"].startswith("two critics: 20 vs 2 critic"))
        assert t["worse"] == 6 and abs(t["mean_diff"] - (0.225 - 0.45)) < 1e-9
        i = next(x for x in cs if x["label"].startswith("interaction"))
        assert abs(i["mean_diff"] - (0.1 - (0.225 - 0.45))) < 1e-9
        b = next(x for x in cs if x["label"].startswith("two critics: bias"))
        assert b["measure"] == "bias_mean" and abs(b["mean_diff"] - 0.7) < 1e-12 and "holm_p" not in b
        assert math.isclose(c["sign_p"], 0.03125)
        out = root / "res"
        with contextlib.redirect_stdout(io.StringIO()):
            ua.main(["--root", str(root), "--out", str(out)])
        text = (out / "UTD_REPORT.md").read_text(encoding="utf-8")
        assert "## Every run" in text and "| hilserl-g20 | 2 | 20 | 6 (6) | 1 |" in text
        assert (out / "utd_runs.csv").exists() and (out / "utd_contrasts.json").exists()


# ---------------------------------------------------------------------------- suite
def _smoke_cell(camp, cid, cta, qb_ok=True, final=True):
    ck = camp / "checkpoints" / cid
    ev = camp / "eval_runs" / cid
    ck.mkdir(parents=True)
    ev.mkdir(parents=True)
    (ck / ".done").write_text("{}")
    (ck / "env_checkpoints.jsonl").write_text("".join(json.dumps(
        {"learner_step": s, "env_steps": s, "final": final and s == 1500}) + "\n" for s in (500, 1000, 1500)))
    (ck / "learner_metrics.jsonl").write_text("".join(json.dumps(
        {"step": s, "phase": "online", "t": 100.0 + s * (10.0 if cta == 20 else 1.0), "online_updates": s,
         "env_received": s, "cta_ratio": cta, "metrics": {}}) + "\n" for s in (100, 1500)))
    (ev / "cell.json").write_text(json.dumps({"q_bias_complete": qb_ok, "q_bias_per_checkpoint": [
        {"step": 500, "all": {"steps": 80}, "success": None}] if qb_ok else []}))


def test_smoke_checks_and_duration():
    ss.configure("utd")
    with tempfile.TemporaryDirectory() as d:
        camp = Path(d) / "U0_smoke"
        for arm in ("hilserl", "ens", "ens-g20", "hilserl-g20"):
            _smoke_cell(camp, f"{arm}_exp00_s0", 20 if arm.endswith("g20") else 2)
        checks, rates = ss.utd_smoke_checks(camp)
        assert all(ok for _c, ok, _d in checks), checks
        assert abs(rates["hilserl"] - 3600.0) < 1e-6 and abs(rates["ens-g20"] - 360.0) < 1e-6
        hours = ss.utd_duration(rates)            # 6 runs x 10 000 steps per arm
        assert abs(hours - 6 * 10000 * (2 / 3600.0 + 2 / 360.0)) < 1e-6
        assert abs(ss.utd_duration(rates, parallel=2) - hours / 2) < 1e-9
        assert ss.utd_duration({"hilserl": 1.0}) is None
    with tempfile.TemporaryDirectory() as d:
        camp = Path(d) / "U0_smoke"
        _smoke_cell(camp, "hilserl_exp00_s0", 2)
        _smoke_cell(camp, "ens_exp00_s0", 2, qb_ok=False)
        _smoke_cell(camp, "ens-g20_exp00_s0", 2)                  # the override did not reach the learner
        _smoke_cell(camp, "hilserl-g20_exp00_s0", 20, final=False)
        (camp / "diverged").mkdir()
        (camp / "diverged" / "ens_exp00_s0.x.json").write_text("{}")
        failed = {c for c, ok, _d in ss.utd_smoke_checks(camp)[0] if not ok}
        assert failed == {"environment-step checkpoints with a final one",
                          "learner reports the critic updates per learner step (2, or 20 in the g20 arms)",
                          "critics' bias recorded on the ruler (2 and 10 critics)", "no divergence"}, failed


def test_prune_root_and_suite_entry():
    assert "utd_pilot" in ss.PRUNE_ROOTS
    ss.configure("utd")
    assert ss.SUITE == "utd" and ss.DEFAULT_ROOT == REPO / "runs" / "utd_pilot"
    for t in ss.TESTS:
        assert (REPO / t).exists(), t


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} tests passed")
