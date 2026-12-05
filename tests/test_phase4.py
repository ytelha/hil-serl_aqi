"""Tests for phase 4 of the extension study (examples/campaigns/phase4/, synthetic_suite.py --suite phase4,
examples/phase4_analysis.py, examples/sampled_ruler.py --study phase4, docs/extension_phase4.md).

- the configs: 8 + 84 + 12 + 72 + 48 + 84 runs; every arm trains exactly like its phase-3 counterpart apart from the new settings
  (temperature limit, operator-time controller, the controlled rate's start); the careful twin differs only in the
  operator; each arm without imitation (Y3_no_imitation) only in how the corrections enter the replay (the full
  method without imitation: Y1's asking arm plus the score's discard); each mask arm (Y4_mask) only in its
  Bernoulli mask and each update-rate arm (Y5_update_rate) only in its critic updates per step; the smoke only in its
  length; no earlier config gets the new flags;
- the analysis on a made-up fixture: the measures, the checks and the reading rules;
- the smoke checks that gate the main campaign;
- the suite entry, the sampled test's study switch.

    python tests/test_phase4.py        (numpy only; no GPU, no simulator)
"""
import contextlib
import io
import json
import math
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
for _p in ("serl_launcher", "examples", "franka_sim"):
    sys.path.insert(0, str(REPO / _p))

import run_campaign as rc                      # noqa: E402
import synthetic_suite as ss                   # noqa: E402
import phase4_analysis as pa                   # noqa: E402
import sampled_ruler as sr                     # noqa: E402

CAMPS = REPO / "examples" / "campaigns"
OPS = ("exp00", "exp01", "exp02", "int00", "int01", "int02")
CTRL_FLAGS = {"--query_target_operator_share", "--query_rate_gain", "--query_rate_horizon", "--query_rate_min",
              "--query_rate_max"}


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


def _drop(cmd, flags_with_values=(), flags=()):
    out, i = [], 0
    while i < len(cmd):
        if cmd[i] in flags_with_values:
            i += 2
            continue
        if cmd[i] not in flags:
            out.append(cmd[i])
        i += 1
    return out


def _val(cmd, flag):
    return cmd[cmd.index(flag) + 1]


# ---------------------------------------------------------------------------- configs and commands
def test_planned_runs():
    ss.configure("phase4")
    assert ss.ORDER == ["Y_smoke", "Y1_careless", "Y2_careful", "Y3_no_imitation", "Y4_mask", "Y5_update_rate"]
    assert [ss.planned_cells(n) for n in ss.ORDER] == [8, 84, 12, 72, 48, 84]
    assert ss.P4_NO_IMITATION == ("Y1_careless", "Y3_no_imitation", ["operators", "demos", "eval_grid.json"])
    assert ss.P4_MASK == ("Y1_careless", "Y4_mask", ["operators", "demos", "eval_grid.json"])
    assert ss.P4_UPDATE_RATE == ("Y1_careless", "Y5_update_rate", ["operators", "demos", "eval_grid.json"])
    assert ss.P4_UPDATES == pa.UPDATES and ss.P4_MASK_P == pa.MASK_P      # the driver and the analysis agree


def _differs_only_in(cfg, base, own):
    """Every arm of `cfg` trains like its reference arm in `base` (config, arm) apart from its own flag."""
    for tier, op in (("expert", "exp01"), ("intermediate", "int02")):
        for arm, (ref_cfg, ref) in base.items():
            ln, an = _cmds(cfg, arm, tier, op)
            lr, ar = _cmds(ref_cfg, ref, tier, op)
            if own[arm] is not None:
                flag, val = own[arm]
                assert float(_val(ln, flag)) == float(val), arm
            for c in (ln, an):
                assert "--temperature_max" not in c, arm
                assert "--bc_loss_weight" not in c or float(_val(c, "--bc_loss_weight")) == 0.0, arm
            skip = {"--arm", "--cta_ratio", "--bootstrap_p"}
            assert _drop(ln, skip) == _drop(lr, skip), arm
            assert _drop(an, skip) == _drop(ar, skip), arm
            assert "--cta_ratio" not in lr and "--bootstrap_p" not in lr      # the references: 2 updates, mask 0.8


def test_mask_arms_differ_only_in_the_mask():
    """Y4_mask: each arm is Y1's keepall or asks-ctrl with the Bernoulli mask at 0.7 or switched off (1.0); 2 critic
    updates per step, no imitation, no limit."""
    y1, y4 = _parse("phase4/Y1_careless.yaml"), _parse("phase4/Y4_mask.yaml")
    assert y4.methods.split(",") == ["ens-p07", "ens-nomask", "asks-ctrl-p07", "asks-ctrl-nomask"]
    base = {"ens-p07": (y1, "keepall"), "ens-nomask": (y1, "keepall"), "asks-ctrl-p07": (y1, "asks-ctrl"),
            "asks-ctrl-nomask": (y1, "asks-ctrl")}
    _differs_only_in(y4, base, {a: ("--bootstrap_p", str(pa.MASK_P[a])) for a in base})
    for arm in base:
        assert "--cta_ratio" not in _cmds(y4, arm)[0], arm


def test_update_rate_arms_differ_only_in_updates():
    """Y5_update_rate: HIL-SERL (phase 3's hilserl) and the ensemble (Y1's keepall) at 5, 10 and 20 critic updates per
    step, HIL-SERL also at 2; no imitation, no limit, the mask untouched; both designs at each rate next to each
    other, the slow rates last."""
    y1, y5, x1 = _parse("phase4/Y1_careless.yaml"), _parse("phase4/Y5_update_rate.yaml"), _parse("phase3/X1_careless.yaml")
    assert y5.methods.split(",") == ["hilserl", "hilserl-g5", "ens-g5", "hilserl-g10", "ens-g10", "hilserl-g20",
                                     "ens-g20"]
    base = {"hilserl": (x1, "hilserl")}
    base.update({a: ((x1, "hilserl") if a.startswith("hilserl") else (y1, "keepall")) for a in pa.UPDATES})
    own = {a: (("--cta_ratio", str(g))) for a, g in pa.UPDATES.items()}
    own["hilserl"] = None
    _differs_only_in(y5, base, own)
    for arm in base:
        ln = _cmds(y5, arm)[0]
        assert "--bootstrap_p" not in ln, arm
        if arm == "hilserl":
            assert "--cta_ratio" not in ln
        if arm.startswith("hilserl"):
            assert "--demo_pretrain" not in ln or "--nodemo_pretrain" in ln    # no warm start, as phase 3's hilserl
    assert [g for g, _ in sorted((pa.updates_of(a), a) for a in y5.methods.split(","))] == [2, 5, 5, 10, 10, 20, 20]


def test_grading_arms_train_like_keepall():
    """Y3_no_imitation: no imitation, no limit; each grading arm is Y1's keepall plus the one setting that defines its
    use; the full method without imitation (aqi-ctrl) is Y1's asking arm plus the score's discard."""
    y1, y3 = _parse("phase4/Y1_careless.yaml"), _parse("phase4/Y3_no_imitation.yaml")
    own = {"discard": {"--quality_filters": "score_filter", "--quality_drop_fraction": "0.4"},
           "discard-random": {"--quality_filters": "random_filter", "--quality_drop_fraction": "0.4"},
           "outcome": {"--quality_filters": "outcome_filter"},
           "perfect": {"--quality_filters": "oracle_filter"},
           "reweight": {"--per_eta": "1.0", "--per_delta_init": "0.1", "--per_eps": "0.05", "--per_is_beta": "0.5",
                        "--per_scale_decay": "0.01", "--per_refresh_period": "2000"}}
    assert y3.methods.split(",") == ["discard", "perfect", "aqi-ctrl", "discard-random", "reweight", "outcome"]
    for tier, op in (("expert", "exp02"), ("intermediate", "int01")):
        # the full method without imitation: the asking arm (controller and all) plus the score's discard
        lq, aq = _cmds(y1, "asks-ctrl", tier, op)
        ln, an = _cmds(y3, "aqi-ctrl", tier, op)
        for c in (ln, an):
            assert "--temperature_max" not in c and CTRL_FLAGS <= set(c)
            assert "--bc_loss_weight" not in c or float(_val(c, "--bc_loss_weight")) == 0.0
            assert _val(c, "--quality_filters") == "score_filter" and _val(c, "--quality_drop_fraction") == "0.4"
        skip = {"--arm", "--quality_filters", "--quality_drop_fraction"}
        assert _drop(ln, skip) == _drop(lq, skip) and _drop(an, skip) == _drop(aq, skip)
        assert _val(ln, "--query_target_rate") == "0.1" and _val(an, "--query_target_operator_share") == "0.25"
        lk, ak = _cmds(y1, "keepall", tier, op)
        for arm, flags in own.items():
            ln, an = _cmds(y3, arm, tier, op)
            for c in (ln, an):
                assert "--temperature_max" not in c and not CTRL_FLAGS & set(c), arm
                assert "--bc_loss_weight" not in c or float(_val(c, "--bc_loss_weight")) == 0.0, arm
                for f, v in flags.items():
                    assert _val(c, f) == v, (arm, f)
            skip = {"--arm", "--quality_filters", *flags}
            bare = {"--per_standardize"} if arm == "reweight" else set()
            assert _drop(ln, skip, bare) == _drop(lk, skip), arm
            assert _drop(an, skip, bare) == _drop(ak, skip), arm
            if arm == "reweight":
                assert "--per_standardize" in ln and "--per_standardize" in an


def test_arms_differ_from_phase_3_only_in_the_new_settings():
    y, x = _parse("phase4/Y1_careless.yaml"), _parse("phase3/X1_careless.yaml")
    pairs = {"keepall": "keepall", "bc-cap": "bc", "bc-discard-cap": "bc-discard", "bc-random-cap": "bc-random",
             "asks-ctrl": "asks-15", "random-ctrl": "random-15", "aqi-ctrl-cap": "aqi"}
    assert set(y.methods.split(",")) == set(pairs)
    for tier, op in (("expert", "exp01"), ("intermediate", "int02")):
        for new, old in pairs.items():
            ln, an = _cmds(y, new, tier, op)
            lo, ao = _cmds(x, old, tier, op)
            if new == "keepall":
                assert ln == lo and an == ao                  # phase 3's arm again, byte for byte
                continue
            capped, ctrl = new.endswith("-cap"), "ctrl" in new
            assert ("--temperature_max" in ln) == capped and "--temperature_max" not in an, new
            if capped:
                assert _val(ln, "--temperature_max") == "0.01"
            for c in (ln, an):
                assert (CTRL_FLAGS <= set(c)) == ctrl, new
            if ctrl:
                assert [_val(ln, f) for f in sorted(CTRL_FLAGS)] == ["0.005", "1000", "0.5", "0.005", "0.25"]
                assert [_val(an, f) for f in sorted(CTRL_FLAGS)] == ["0.005", "1000", "0.5", "0.005", "0.25"]
            skip = {"--temperature_max", "--arm", *CTRL_FLAGS}
            if old in ("asks-15", "aqi"):                     # the controlled quantile rate starts at 0.10
                assert _val(ln, "--query_target_rate") == "0.1" and _val(lo, "--query_target_rate") == "0.15"
                skip.add("--query_target_rate")
            assert _drop(ln, skip) == _drop(lo, skip), new
            assert _drop(an, skip) == _drop(ao, skip), new
    lr, _ar = _cmds(y, "random-ctrl")
    assert _val(lr, "--random_request_rate") == "0.05" and _val(lr, "--trigger_terms") == "none"


def test_careful_twin_and_smoke():
    y1, y2 = _parse("phase4/Y1_careless.yaml"), _parse("phase4/Y2_careful.yaml")
    assert y2.methods == "bc-cap"
    l1, a1 = _cmds(y1, "bc-cap", "intermediate", "int01")
    l2, a2 = _cmds(y2, "bc-cap", "intermediate", "int01")
    assert l1 == l2
    inc = {"--synthetic_inconsistent", "--nosynthetic_inconsistent"}
    assert _drop(a1, {"--synthetic_bad_share", "--synthetic_bad_persistence"}, inc) == _drop(a2, (), inc)
    assert "--nosynthetic_inconsistent" in a2 or "--synthetic_inconsistent" not in a2
    s = _parse("phase4/Y_smoke.yaml")
    assert s.methods.split(",") == ["asks-ctrl", "random-ctrl", "bc-cap", "aqi-ctrl-cap", "reweight", "outcome",
                                    "ens-g20", "ens-nomask"]
    assert set(ss.P4_SMOKE_GATING) | set(ss.P4_SMOKE_GRADING) | set(ss.P4_SMOKE_ENSEMBLE) == set(s.methods.split(","))
    y3, y4, y5 = (_parse(f"phase4/{n}.yaml") for n in ("Y3_no_imitation", "Y4_mask", "Y5_update_rate"))
    short = {"--max_steps", "--converge_min_steps", "--minutes_per_cell"}
    for arm in s.methods.split(","):
        src = y3 if arm in ss.P4_SMOKE_GRADING else y4 if arm in ss.P4_MASK_P else y5 if arm in ss.P4_UPDATES else y1
        lm, am = _cmds(src, arm, "intermediate", "int00")
        ls, as_ = _cmds(s, arm, "intermediate", "int00")
        assert _drop(lm, short) == _drop(ls, short), arm
        assert _drop(am, short) == _drop(as_, short), arm
        assert _val(ls, "--max_steps") == _val(lm, "--max_steps")      # learner steps: the same safety cap


def test_inputs_and_task_match_phase_3():
    import yaml
    x = yaml.safe_load((CAMPS / "phase3" / "X1_careless.yaml").read_text(encoding="utf-8"))
    for name in ("Y1_careless", "Y2_careful", "Y3_no_imitation", "Y4_mask", "Y5_update_rate"):
        y = yaml.safe_load((CAMPS / "phase4" / f"{name}.yaml").read_text(encoding="utf-8"))
        assert y["task"] == x["task"] and y["operators"] == x["operators"] and y["demos"] == x["demos"]
        assert y["eval"].pop("q_bias") is True and "q_bias" not in x["eval"]   # the critics' bias: recorded only
        assert y["eval"] == x["eval"] and y["replicates"] == x["replicates"]
        if name == "Y5_update_rate":                                  # a longer wall-clock safety cap only
            assert y["budget"].pop("minutes_per_cell") == 960 and x["budget"].pop("minutes_per_cell") == 480
        assert y["budget"] == x["budget"]
    assert ss.P4_FROM == ("X1_careless", "Y1_careless", ["operators", "demos", "eval_grid.json"])


def test_no_earlier_config_gets_the_new_flags():
    for rel in sorted(p.relative_to(CAMPS).as_posix() for p in CAMPS.rglob("*.yaml")
                      if "phase4" not in p.parts):
        try:
            a = _parse(rel)
        except SystemExit:
            continue                                          # configs that need other inputs to parse
        for arm in a.methods.split(","):
            if rc._arm_mode(a, arm) in rc.PIPELINES:
                continue
            lc, ac = _cmds(a, arm)
            assert "--temperature_max" not in lc + ac, (rel, arm)
            assert not CTRL_FLAGS & set(lc + ac), (rel, arm)


# ---------------------------------------------------------------------------- analysis on a fixture
def _write(camp, cid, sr_curve, share=0.4, unaided_last=0.5, temps=None, t_max=None, rates=None, final_env=20000,
           segs=None, cta=2, mask=0.8, bias=None, sigma=None):
    """One run folder: env-step checkpoints 2 000 ... 20 000 (the last one final), their ruler scores, 200 episodes of
    100 steps (the operator drives `share` of each; in the last 6 000 steps `unaided_last` of the episodes succeed
    without a takeover), learner metrics (temperature, entropy, the reported limit), the actor's AQI episode log."""
    ck, ev = camp / "checkpoints" / cid, camp / "eval_runs" / cid
    ck.mkdir(parents=True)
    ev.mkdir(parents=True)
    envs = list(range(2000, 20001, 2000))
    (ck / "env_checkpoints.jsonl").write_text("".join(json.dumps(
        {"learner_step": e, "online_updates": e, "env_steps": e, "final": e == final_env}) + "\n" for e in envs))
    cell = {"sr_per_checkpoint": [{"step": e, "sr": v} for e, v in zip(envs, sr_curve)]}
    if bias is not None:                              # the critics' bias on the ruler (eval.q_bias)
        cell.update(q_bias_per_checkpoint=[{"step": e, "success": {"normalised_bias_mean": bias},
                                            "all": {"share_over_one_mean": 0.01}} for e in envs],
                    q_bias_complete=True)
    (ev / "cell.json").write_text(json.dumps(cell))
    eps = []
    for i in range(200):                              # episode i starts at 100 i: the last 6 000 steps are i >= 140
        alone = i >= 140 and (i - 140) < round(unaided_last * 60)
        eps.append({"step": 100 * (i + 1), "length": 100, "success": True, "intervention_count": 0 if alone else 1,
                    "intervention_steps": 0, "careless_takeovers": 0})
    # the exact share over the budget: the operator steps spread evenly over the episodes with a takeover
    total = round(share * 20000)
    k = [e for e in eps if e["intervention_count"]]
    for j, e in enumerate(k):
        e["intervention_steps"] = total // len(k) + (1 if j < total % len(k) else 0)
    (ck / "episodes.jsonl").write_text("".join(json.dumps(e) + "\n" for e in eps))
    rows = []
    for s in range(200, 20001, 200):
        t = (temps or (lambda s: 0.001))(s)
        r = {"step": s, "phase": "online", "online_updates": s, "cta_ratio": cta,
             "metrics": {"actor/temperature": t, "actor/entropy": -6.0 if t_max else -3.0,
                         "critic/critic_bootstrap_frac": mask, "critic/predicted_qs": 0.5}}
        if t_max:
            r["temperature_max"] = t_max
        rows.append(r)
    (ck / "learner_metrics.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    al = camp / "aqi_logs" / f"{cid}_actor"
    if rates or sigma is not None:                    # the actor's AQI episode log (the rate in controlled arms)
        al.mkdir(parents=True)
        al.joinpath("episodes.jsonl").write_text("".join(json.dumps(
            {"episode": i, "length": 100, **({"query_rate": rates(i)} if rates else {})}) + "\n" for i in range(200)))
    if segs is None and sigma is not None:            # 10 own takeovers with the critics' disagreement sigma
        segs = [{"episode": 20 * i, "start_step": 5, "requested": False, "sigma_at_trigger": sigma}
                for i in range(10)]
    if segs:
        al.mkdir(parents=True, exist_ok=True)
        al.joinpath("segments.jsonl").write_text("".join(json.dumps(s) + "\n" for s in segs))
    (ck / ".done").write_text("{}")


def _fixture(root, ref, matched=True):
    base = [0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.9, 0.95, 0.95, 0.95]
    up = lambda d: [min(1.0, v + d) for v in base]
    for k, op in enumerate(OPS):
        for seed in (0, 1):
            j = 0.001 * (k + 3 * seed)                       # a little spread between the pairs
            cid = lambda arm: f"{arm}_{op}_s{seed}"
            x1, x2 = ref / "X1_careless", ref / "X2_careful"
            _write(x1, cid("keepall"), up(j), share=0.40, unaided_last=0.8)
            _write(x1, cid("bc"), up(0.02 + j), share=0.45, unaided_last=0.0, temps=lambda s: 0.002 + 4e-6 * s)
            _write(x1, cid("bc-discard"), up(0.05 + j), share=0.44, unaided_last=0.03,
                   temps=lambda s: 0.002 + 4e-6 * s)
            _write(x2, cid("bc"), up(0.08 + j), share=0.38, unaided_last=0.0)
            y1, y2 = root / "Y1_careless", root / "Y2_careful"
            capped = dict(temps=lambda s: min(0.01, 0.002 + 4e-6 * s), t_max=0.01)
            drift = 0.001 if (k + seed) % 2 else -0.001      # phase 4's keepall: no systematic drift
            _write(y1, cid("keepall"), up(j + drift), share=0.40, unaided_last=0.8, bias=0.0, sigma=0.8)
            _write(y1, cid("bc-cap"), up(0.03 + j), share=0.44, unaided_last=0.6, **capped)
            _write(y1, cid("bc-discard-cap"), up(0.06 + j), share=0.43, unaided_last=0.65, **capped)
            _write(y1, cid("bc-random-cap"), up(0.025 + j), share=0.44, unaided_last=0.6, **capped)
            _write(y1, cid("asks-ctrl"), up(-0.02 + j), share=0.27, unaided_last=0.6,
                   rates=lambda i: max(0.005, 0.1 - 0.0004 * i))
            _write(y1, cid("random-ctrl"), up(-0.08 + j), share=0.26 if matched else 0.20, unaided_last=0.6,
                   rates=lambda i: max(0.005, 0.05 - 0.0002 * i))
            _write(y1, cid("aqi-ctrl-cap"), up(0.01 + j), share=0.27, unaided_last=0.3,
                   rates=lambda i: max(0.005, 0.1 - 0.0004 * i), **capped)
            _write(y2, cid("bc-cap"), up(0.06 + j), share=0.38, unaided_last=0.6, **capped)
            # grading without imitation: keepall gains from removing careless corrections (perfect filter +4, the
            # score's discard +3, random discard +0, re-weighting +1 (not consistent), outcome filter -3)
            _write(x2, cid("keepall"), up(0.06 + j), share=0.38, unaided_last=0.8)
            y3 = root / "Y3_no_imitation"
            alt = 0.02 if (k + seed) % 2 else -0.02              # re-weighting: no consistent sign
            _write(y3, cid("perfect"), up(0.04 + j), share=0.40, unaided_last=0.8, segs=_segs("oracle_filter"))
            _write(y3, cid("discard"), up(0.03 + j), share=0.40, unaided_last=0.8, segs=_segs("score_filter"))
            _write(y3, cid("discard-random"), up(j + drift), share=0.40, unaided_last=0.8,
                   segs=_segs("random_filter"))
            _write(y3, cid("reweight"), up(j + alt), share=0.40, unaided_last=0.8, segs=_segs(None, prio=True))
            _write(y3, cid("outcome"), up(-0.03 + j), share=0.40, unaided_last=0.8, segs=_segs("outcome_filter"))
            # the full method without imitation: asking's operator time, +2 over keepall, 1 below the discard alone,
            # 4 above asking alone (the two together do better than their separate effects add up: +1)
            _write(y3, cid("aqi-ctrl"), up(0.02 + j), share=0.27, unaided_last=0.7,
                   rates=lambda i: max(0.005, 0.1 - 0.0004 * i), segs=_segs("score_filter"))
            # the Bernoulli mask (against Y1's 0.8): without it the ensemble learns worse and its critics disagree
            # less; at 0.7 it learns no differently and its critics disagree more; asking without the mask learns no
            # differently and still beats random requests; asking at 0.7 learns worse and does not beat them
            _write(x1, cid("hilserl"), up(-0.05 + j), share=0.40, unaided_last=0.5)
            y4 = root / "Y4_mask"
            ask = dict(share=0.27, unaided_last=0.6, rates=lambda i: max(0.005, 0.1 - 0.0004 * i))
            _write(y4, cid("ens-nomask"), up(-0.03 + j), share=0.40, unaided_last=0.8, mask=1.0, bias=0.0, sigma=0.3)
            _write(y4, cid("ens-p07"), up(j + alt), share=0.40, unaided_last=0.8, mask=0.7, bias=0.0, sigma=1.1)
            _write(y4, cid("asks-ctrl-nomask"), up(-0.02 + j + alt), mask=1.0, **ask)
            _write(y4, cid("asks-ctrl-p07"), up(-0.08 + j + alt), mask=0.7, **ask)
            # the update rate (2, 5, 10, 20): both designs improve, two critics more steeply; at 20 two critics learn
            # better and over-estimate; the two critics at 2 reproduce phase 3's
            y5 = root / "Y5_update_rate"
            for arm, dd, g, bias in (("hilserl", -0.05 + drift, 2, 0.02), ("hilserl-g5", -0.01, 5, 0.04),
                                     ("hilserl-g10", 0.03, 10, 0.07), ("hilserl-g20", 0.08, 20, 0.10),
                                     ("ens-g5", 0.01, 5, 0.003), ("ens-g10", 0.03, 10, 0.006),
                                     ("ens-g20", 0.05, 20, 0.01)):
                two = arm.startswith("hilserl")
                _write(y5, cid(arm), up(dd + j), share=0.40, unaided_last=0.8, cta=g, bias=bias + (j if two else 0),
                       sigma=None if two else 0.8, mask=1.0 if two else 0.8)


def _segs(reason, prio=False):
    """10 takeovers, 4 careless. Dropped: oracle_filter all 4 careless; score_filter 3 careless + 1 careful; the
    random and outcome filters 2 careless + 2 careful. Re-weighting: careful takeovers get the larger priority."""
    pick = {"oracle_filter": {0, 1, 2, 3}, "score_filter": {0, 1, 2, 4}, "random_filter": {0, 1, 4, 5},
            "outcome_filter": {0, 1, 4, 5}}.get(reason, set())
    return [{"condition": "inattentive" if i < 4 else "attentive", "excluded": i in pick,
             "exclusion_reason": reason if i in pick else "",
             "q_int_mean": (0.2 if i < 4 else 1.0) if prio else 0.0} for i in range(10)]


def _sampled(path, drop=False):
    runs = []
    for op in OPS:
        for seed in (0, 1):
            for arm in ("keepall", "bc-cap", "bc-discard-cap"):
                det, smp = 0.9, (0.2 if drop and arm != "keepall" else 0.88)
                runs.append({"campaign": "Y1_careless", "arm": arm, "operator": op, "seed": seed,
                             "cond": {"training/deterministic": {"success": det},
                                      "training/sampled": {"success": smp}}})
    path.write_text(json.dumps(runs))


def test_measures_on_fixture():
    with tempfile.TemporaryDirectory() as d:
        root, ref = Path(d) / "p4", Path(d) / "p3"
        _fixture(root, ref)
        runs = pa.read_all(root, ref)
        assert len(runs) == 12 * (6 + 8 + 6 + 4 + 7) and all(r["valid"] for r in runs)
        r = next(x for x in runs if x["cell"] == "bc-cap_exp00_s0" and x["campaign"] == "Y1_careless")
        assert abs(r["unaided_last6k"] - 0.6) < 1e-9 and abs(r["operator_share"] - 0.44) < 1e-9
        assert abs(r["temperature_max_logged"] - 0.01) < 1e-12 and r["temperature_limit_reported"] == [0.01]
        assert r["capped"] and 0 < r["temperature_at_limit"] < 1 and r["entropy_last6k"] == -6.0
        a = next(x for x in runs if x["cell"] == "asks-ctrl_exp00_s0")
        assert a["controlled"] and not a["capped"] and a["temperature_at_limit"] is None
        assert a["rate_curve"][0] > a["rate_curve"][-1] and abs(a["rate_last"] - (0.1 - 0.0004 * 199)) < 1e-12
        x = next(x for x in runs if x["cell"] == "bc_exp00_s0" and x["campaign"] == "X1_careless")
        assert x["unaided_last6k"] == 0.0 and x["temperature_at_limit"] is None and not x["capped"]
        g = {x["arm"]: x for x in runs if x["campaign"] == "Y3_no_imitation" and x["operator"] == "int01" and x["seed"] == 1}
        assert g["perfect"]["drop_precision"] == 1.0 and g["perfect"]["drop_recall"] == 1.0
        assert g["discard"]["drop_precision"] == 0.75 and g["discard"]["drop_recall"] == 0.75
        assert g["discard"]["dropped_share"] == 0.4 and g["discard"]["dropped_by"] == {"score_filter": 4}
        assert g["outcome"]["careless_share_logged"] == 0.4 and g["outcome"]["drop_precision"] == 0.5
        assert g["reweight"]["dropped_share"] == 0.0 and g["reweight"]["priority_careful"] == 1.0
        assert abs(g["reweight"]["priority_careless"] - 0.2) < 1e-12 and g["reweight"]["priority_share"] == 1.0
        assert g["aqi-ctrl"]["controlled"] and not g["aqi-ctrl"]["capped"] and g["aqi-ctrl"]["drop_precision"] == 0.75
        e = {x["arm"]: x for x in runs if x["campaign"] in ("Y4_mask", "Y5_update_rate") and x["operator"] == "exp01"
             and x["seed"] == 0}
        assert e["ens-g20"]["cta_online"] == 20 and e["ens-g5"]["cta_online"] == 5 and e["hilserl"]["cta_online"] == 2
        assert e["ens-nomask"]["mask_share"] == 1.0 and abs(e["ens-p07"]["mask_share"] - 0.7) < 1e-12
        assert e["ens-g20"]["critics"] == 10 and e["hilserl-g10"]["critics"] == 2 and e["hilserl"]["critics"] == 2
        assert abs(e["hilserl-g20"]["bias_mean_last"] - 0.101) < 1e-9
        assert all(abs(e["ens-nomask"][k] - 0.3) < 1e-12 for k in ("sigma_own", "sigma_own_first6k", "sigma_own_last6k"))
        assert e["asks-ctrl-nomask"]["controlled"] and e["asks-ctrl-p07"]["controlled"]
        assert e["hilserl-g20"]["sigma_own"] is None


def test_checks_and_readings_on_fixture():
    with tempfile.TemporaryDirectory() as d:
        root, ref = Path(d) / "p4", Path(d) / "p3"
        _fixture(root, ref)
        sp = Path(d) / "sampled_ruler_runs.json"
        _sampled(sp)
        out = Path(d) / "out"
        with contextlib.redirect_stdout(io.StringIO()):
            assert pa.main(["--root", str(root), "--ref", str(ref), "--sampled", str(sp), "--out", str(out)]) == 0
        res = json.loads((out / "phase4.json").read_text(encoding="utf-8"))
        ch = res["checks"]
        assert ch["temperature"]["holds"] and ch["matching"]["holds"] and ch["drift"]["holds"]
        R = {k: v[0] for k, v in res["readings"].items()}
        assert R["Q1"] == "the limit works", R
        assert R["Q2"] == "grading helps and beats blind discarding", R
        assert R["Q3"].startswith("asking's timing beats chance; asking saves operator time"), R
        assert "without a loss beyond the margin" in R["Q3"], R
        assert R["Q4"].startswith("the full method saves operator time"), R
        assert R["Q5"] == ("removing exactly the careless corrections helps learning without imitation; the score's "
                           "discard helps and beats blind discarding; re-weighting shows no effect; the outcome "
                           "filter hurts"), R
        assert R["Q6"] == ("the full method without imitation saves operator time and learns better than the operator "
                           "deciding; adding asking to the score's discard hurts; adding grading to asking helps"), R
        assert "the two together do better than their separate effects add up" in res["readings"]["Q6"][1]
        assert abs(ch["matching"]["shares"]["aqi-ctrl"] - 0.27) < 1e-9
        assert ch["update_rate"]["holds"] and ch["update_rate"]["runs_more"] == 72 and ch["mask"]["holds"]
        assert ch["mask"]["runs_set"] == 48 and ch["matching"]["nomask_holds"] and ch["matching"]["p07_holds"]
        assert {k: round(v, 9) for k, v in ch["mask"]["means"].items()} == {"0.7": 0.7, "0.8": 0.8, "1.0": 1.0}
        assert R["Q7"] == ("with more critic updates per step, the ensemble improves and two critics improve; two "
                           "critics gain more from them than the ensemble; at 20 updates the ensemble learns worse "
                           "than two critics; the ensemble's critics estimate lower than the two critics"), R
        assert R["Q8"] == ("against a mask of 0.8, the ensemble learns worse without the mask and neither better nor "
                           "worse at 0.7, and asking learns neither better nor worse without the mask and worse at "
                           "0.7; against random requests, asking without the mask beats them and asking at 0.7 does "
                           "not beat them; the critics' disagreement at the operator's takeovers is lower without the "
                           "mask and higher at 0.7"), R
        c = {x["key"]: x for x in res["contrasts"]}
        assert c["T1"]["n"] == 12 and c["T1"]["better"] == 12
        assert c["G3"]["worse"] == 12 and c["A2"]["better"] == 12           # fewer operator steps count as better
        assert c["N5"]["n"] == 12 and c["N5"]["better"] == 12 and c["E3"]["worse"] == 12
        assert c["N3"]["better"] == 6 and c["N3"]["worse"] == 6 and c["N4"]["worse"] == 12
        assert c["W1"]["better"] == 12 and c["W3"]["worse"] == 12 and c["W4"]["better"] == 12
        assert c["W5"]["n"] == 12 and c["W5"]["better"] == 12 and c["W6"]["worse"] == 12
        assert c["W5"]["question"] == "Q6 exploratory" and c["W1"]["question"] == "Q6 the full method without imitation"
        assert c["U1"]["better"] == 12 and c["U2"]["better"] == 12 and c["U3"]["worse"] == 12
        assert c["U4"]["worse"] == 12 and c["U5"]["worse"] == 12 and c["U6"]["better"] == 12 and c["U7"]["better"] == 12
        assert c["U8"]["better"] == 12 and c["U11"]["better"] == 12 and c["U13"]["same"] == 12
        assert c["U14"]["better"] == 6 and c["U14"]["worse"] == 6 and c["U14"]["question"] == "Q7 exploratory"
        # the slope per doubling: the ensemble 0, 1, 3, 5 points at log2 1, 2.32, 3.32, 4.32 (pair exp00 s0: drift -0.1)
        pr = next(x for x in c["U1"]["pairs"] if x["pair"] == "exp00 s0")
        xs = [math.log2(g) for g in (2, 5, 10, 20)]
        ys = [0.81 - 0.001, 0.82, 0.84, 0.86]
        mx, my = sum(xs) / 4, sum(ys) / 4
        want = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        assert abs(pr["diff"] - want) < 1e-6 and len(pr["values"]) == 1 and len(pr["values"][0]) == 4
        assert c["M1"]["worse"] == 12 and c["M2"]["better"] == 6 and c["M3"]["better"] == 6 and c["M4"]["worse"] == 12
        assert c["M5"]["better"] == 12 and c["M6"]["better"] == 6 and c["M7"]["worse"] == 12 and c["M8"]["better"] == 12
        assert c["M9"]["same"] == 12 and c["M10"]["same"] == 12
        assert res["drift"]["better"] == 6 and res["drift"]["worse"] == 6
        text = (out / "PHASE4_REPORT.md").read_text(encoding="utf-8")
        assert text.index("## Answers") < text.index("## What the filters did") < text.index("## Every run")
        assert "| Y3_no_imitation | discard | 10.0 | 40.0 % | 40.0 % | score_filter 48 | 75.0 % | 75.0 % | – |" in text
        assert "**Q6. The full method without imitation against the operator deciding alone**" in text
        assert "| Y5_update_rate | hilserl-g20 | 2 | 20 | 100.0 % | – / – / – | 0.500 / 0.500 | 0.104 | 1.0 % | 0 | – |" in text
        assert "| Y4_mask | ens-nomask | 10 | 2 | 100.0 % | 0.300 / 0.300 / 0.300 |" in text
        assert "| Y4_mask | ens-p07 | 10 | 2 | 70.0 % | 1.100 / 1.100 / 1.100 |" in text
        assert "-0.500 (0/12/0 higher/lower/same" in res["readings"]["Q8"][1]
        assert text.index("## The update rate") < text.index("## The Bernoulli mask") < text.index("## The ensemble")
        assert "| 20 | 88.4 % | 86.3 % | -2.1 pp (0/12/0 better/worse/same" in text
        assert "| 2 | 76.4 % | 81.4 % | +5.0 pp (12/0/0 better/worse/same" in text
        assert "| none (1.0) | 100.0 % | 78.4 % | -3.0 pp (0/12/0 better/worse/same" in text
        assert "| 0.8 | 80.0 % | 81.4 % | reference | 79.4 % | reference | 27.0 % | 0.800 / 0.800 | +0.000 |" in text
        # the interim report (before Y3_no_imitation): Q5 and Q6 wait, Q1-Q4 stand
        shutil.rmtree(root / "Y3_no_imitation")
        runs = pa.read_all(root, ref)
        cs, drift = pa.analyse(runs)
        R = pa.readings(cs, pa.manipulation_check(runs), pa.matching_check(runs), pa.drift_check(drift), {})
        assert R["Q5"][0] == R["Q6"][0] == "no runs to compare" and R["Q2"][0] != "no runs to compare"
        assert R["Q7"][0] != "no runs to compare" and R["Q8"][0] != "no runs to compare"
        # the third interim report (before Y5_update_rate): Q8 stands, Q7 waits; the report says the rates did not run
        shutil.rmtree(root / "Y5_update_rate")
        runs = pa.read_all(root, ref)
        cs, drift = pa.analyse(runs)
        rate, mask = pa.update_rate_check(runs), pa.mask_check(runs)
        R = pa.readings(cs, pa.manipulation_check(runs), pa.matching_check(runs), pa.drift_check(drift), {},
                        rate=rate, mask=mask)
        assert R["Q7"][0] == "no runs to compare" and R["Q8"][0].startswith("against a mask of 0.8"), R
        text = pa.render(runs, cs, drift, pa.manipulation_check(runs), pa.matching_check(runs), pa.drift_check(drift),
                         {}, R, rate=rate, mask=mask)
        assert "no run with more than 2 updates yet" in text and "## The update rate" not in text
        assert "## The Bernoulli mask" in text
        shutil.rmtree(root / "Y4_mask")
        runs = pa.read_all(root, ref)
        cs, drift = pa.analyse(runs)
        R = pa.readings(cs, pa.manipulation_check(runs), pa.matching_check(runs), pa.drift_check(drift), {},
                        rate=pa.update_rate_check(runs), mask=pa.mask_check(runs))
        assert R["Q7"][0] == R["Q8"][0] == "no runs to compare", R
        # a sampled drop that remains, and unmatched operator time in favour of asking
        _sampled(sp, drop=True)
        root2, ref2 = Path(d) / "p4b", Path(d) / "p3b"
        _fixture(root2, ref2, matched=False)
        with contextlib.redirect_stdout(io.StringIO()):
            pa.main(["--root", str(root2), "--ref", str(ref2), "--sampled", str(sp), "--out", str(out)])
        res = json.loads((out / "phase4.json").read_text(encoding="utf-8"))
        R = {k: v[0] for k, v in res["readings"].items()}
        assert R["Q1"] == "the limit works in part", R
        assert not res["checks"]["matching"]["holds"]
        assert "CONFOUNDED" in R["Q3"], R


def test_ensemble_settings_not_applied_means_not_tested():
    with tempfile.TemporaryDirectory() as d:
        root, ref = Path(d) / "p4", Path(d) / "p3"
        _fixture(root, ref)
        for camp, cid, key, val in (("Y5_update_rate", "ens-g10_int01_s1", "cta_ratio", 2),
                                    ("Y4_mask", "ens-p07_exp00_s0", "mask", 0.8)):
            f = root / camp / "checkpoints" / cid / "learner_metrics.jsonl"
            rows = [json.loads(x) for x in f.read_text().splitlines()]
            for r in rows:
                if key == "cta_ratio":
                    r["cta_ratio"] = val
                else:
                    r["metrics"]["critic/critic_bootstrap_frac"] = val
            f.write_text("".join(json.dumps(r) + "\n" for r in rows))
        runs = pa.read_all(root, ref)
        rate, mask = pa.update_rate_check(runs), pa.mask_check(runs)
        assert not rate["holds"] and rate["violations"] == ["ens-g10_int01_s1"]
        assert not mask["holds"] and mask["violations"] == ["ens-p07_exp00_s0"]
        cs, drift = pa.analyse(runs)
        R = pa.readings(cs, pa.manipulation_check(runs), pa.matching_check(runs), pa.drift_check(drift), {},
                        rate=rate, mask=mask)
        assert R["Q7"][0] == R["Q8"][0] == "not tested" and R["Q2"][0] == "grading helps and beats blind discarding", R


def test_limit_violation_means_not_tested():
    with tempfile.TemporaryDirectory() as d:
        root, ref = Path(d) / "p4", Path(d) / "p3"
        _fixture(root, ref)
        bad = root / "Y1_careless" / "checkpoints" / "bc-cap_int01_s1" / "learner_metrics.jsonl"
        rows = [json.loads(x) for x in bad.read_text().splitlines()]
        rows[-1]["metrics"]["actor/temperature"] = 0.03
        bad.write_text("".join(json.dumps(r) + "\n" for r in rows))
        runs = pa.read_all(root, ref)
        man = pa.manipulation_check(runs)
        assert not man["holds"] and man["violations"] == ["bc-cap_int01_s1"]
        cs, drift = pa.analyse(runs)
        R = pa.readings(cs, man, pa.matching_check(runs), pa.drift_check(drift), {})
        assert R["Q1"][0] == "not tested"


# ---------------------------------------------------------------------------- smoke checks
_QB = json.dumps({"q_bias_per_checkpoint": [{"step": 6000, "success": {"normalised_bias_mean": 0.01}}],
                  "q_bias_complete": True})


def _smoke(camp, limit_ok=True, rate_moves=True):
    for arm in ("asks-ctrl", "random-ctrl", "bc-cap", "aqi-ctrl-cap"):
        cid = f"{arm}_int00_s0"
        ck = camp / "checkpoints" / cid
        ck.mkdir(parents=True)
        (ck / ".done").write_text("{}")
        (camp / "eval_runs" / cid).mkdir(parents=True)
        (camp / "eval_runs" / cid / "cell.json").write_text(_QB)
        capped = arm in ss.P4_CAPPED
        rows = [{"step": s, "phase": "online", "online_updates": s,
                 "metrics": {"actor/temperature": min(0.01, 0.002 + 2e-6 * s) if (capped and limit_ok) else
                             (0.002 + 4e-6 * s if capped else 0.001)},
                 **({"temperature_max": 0.01} if capped else {})} for s in range(200, 6001, 200)]
        (ck / "learner_metrics.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        if arm in ss.P4_CONTROLLED:
            start = ss.P4_CONTROLLED[arm]
            al = camp / "aqi_logs" / f"{cid}_actor"
            al.mkdir(parents=True)
            al.joinpath("episodes.jsonl").write_text("".join(
                json.dumps({"episode": i, "query_rate": start * (0.9 ** i if rate_moves else 1.0)}) + "\n"
                for i in range(20)))


def _smoke_grading(camp, outcome_drops=True, finished=True):
    for arm in ss.P4_SMOKE_GRADING:
        cid = f"{arm}_int00_s0"
        ck = camp / "checkpoints" / cid
        ck.mkdir(parents=True)
        if finished:
            (ck / ".done").write_text("{}")
            (camp / "eval_runs" / cid).mkdir(parents=True)
            (camp / "eval_runs" / cid / "cell.json").write_text(_QB)
        (ck / "learner_metrics.jsonl").write_text(json.dumps({"step": 200, "phase": "online", "cta_ratio": 2,
                                                              "metrics": {"actor/temperature": 0.001,
                                                                          "critic/critic_bootstrap_frac": 0.8}})
                                                  + "\n")
        al = camp / "aqi_logs" / f"{cid}_actor"
        al.mkdir(parents=True)
        segs = [{"excluded": arm == "outcome" and outcome_drops and i < 2,
                 "exclusion_reason": "outcome_filter" if (arm == "outcome" and outcome_drops and i < 2) else "",
                 "q_int_mean": 0.7 if arm == "reweight" and i % 2 else 0.0} for i in range(6)]
        al.joinpath("segments.jsonl").write_text("".join(json.dumps(s) + "\n" for s in segs))


def _smoke_ensemble(camp, updates_ok=True, mask_ok=True, bias=True):
    for arm in ss.P4_SMOKE_ENSEMBLE:
        cid = f"{arm}_int00_s0"
        ck = camp / "checkpoints" / cid
        ck.mkdir(parents=True)
        (ck / ".done").write_text("{}")
        (camp / "eval_runs" / cid).mkdir(parents=True)
        (camp / "eval_runs" / cid / "cell.json").write_text(_QB if bias else "{}")
        cta = 20 if arm == "ens-g20" and updates_ok else 2
        frac = 1.0 if arm == "ens-nomask" and mask_ok else 0.8
        (ck / "learner_metrics.jsonl").write_text("".join(json.dumps(
            {"step": s, "phase": "online", "cta_ratio": cta, "metrics": {"actor/temperature": 0.001,
                                                                         "critic/critic_bootstrap_frac": frac}}) + "\n"
            for s in range(200, 6001, 200)))


def test_smoke_checks_gate():
    ss.configure("phase4")
    with tempfile.TemporaryDirectory() as d:
        camp = Path(d) / "Y_smoke"
        _smoke(camp)
        checks = ss.p4_smoke_checks(camp)
        assert all(ok for _c, ok, _d in checks[:ss.P4_GATE]), checks
        assert dict((c, ok) for c, ok, _d in checks)["the limit binds in at least one run (temperature reached 0.0099)"]
    with tempfile.TemporaryDirectory() as d:
        camp = Path(d) / "Y_smoke"
        _smoke(camp, limit_ok=False, rate_moves=False)
        failed = {c for c, ok, _d in ss.p4_smoke_checks(camp)[:ss.P4_GATE] if not ok}
        assert failed == {"the temperature never exceeds the limit",
                          "the controller moves the request rate (asking and random), within its bounds"}, failed
    grading = "Y3_no_imitation's re-weighting and outcome filter ran and acted (not gating)"
    ensemble = "the critic settings applied: 20 critic updates per step, no mask (not gating)"
    bias = "the ruler recorded the critics' bias in every scored run (not gating)"
    with tempfile.TemporaryDirectory() as d:                 # the grading and ensemble arms ran and acted
        camp = Path(d) / "Y_smoke"
        _smoke(camp)
        _smoke_grading(camp)
        _smoke_ensemble(camp)
        checks = ss.p4_smoke_checks(camp)
        assert all(ok for _c, ok, _d in checks), checks
        assert [c for c, _ok, _d in checks[-3:]] == [grading, ensemble, bias] and checks[0][2] == "4 of 4"
    with tempfile.TemporaryDirectory() as d:                 # 2 updates, a mask, no bias record: warns, never gates
        camp = Path(d) / "Y_smoke"
        _smoke(camp)
        _smoke_grading(camp)
        _smoke_ensemble(camp, updates_ok=False, mask_ok=False, bias=False)
        checks = ss.p4_smoke_checks(camp)
        assert all(ok for _c, ok, _d in checks[:ss.P4_GATE]), checks
        got = dict((c, (ok, det)) for c, ok, det in checks)
        assert not got[ensemble][0] and "ens-g20: critic updates per step ['2'], expected 20" in got[ensemble][1]
        assert "ens-nomask: mask share 0.8, expected 1.0" in got[ensemble][1]
        assert not got[bias][0] and got[bias][1] == "ens-g20_int00_s0, ens-nomask_int00_s0"
    with tempfile.TemporaryDirectory() as d:                 # one crashed, one did not act: warns, never gates
        camp = Path(d) / "Y_smoke"
        _smoke(camp)
        _smoke_grading(camp, outcome_drops=False)
        _smoke_ensemble(camp)
        shutil.rmtree(camp / "checkpoints" / "reweight_int00_s0")
        (camp / "checkpoints" / "reweight_int00_s0").mkdir()
        checks = ss.p4_smoke_checks(camp)
        assert all(ok for _c, ok, _d in checks[:ss.P4_GATE]), checks
        last = dict((c, (ok, det)) for c, ok, det in checks)[grading]
        assert not last[0] and "reweight: not finished" in last[1] and "outcome: no takeover dropped" in last[1]


# ---------------------------------------------------------------------------- suite and sampled test
def test_suite_entry_and_sampled_study():
    assert "phase4" in ss.PRUNE_ROOTS
    ss.configure("phase4")
    assert ss.SUITE == "phase4" and ss.DEFAULT_ROOT == REPO / "runs" / "phase4"
    for t in ss.TESTS:
        assert (REPO / t).exists(), t
    sr.configure("phase4")
    try:
        assert sr.CAMPAIGNS == ("Y1_careless", "Y2_careful") and "bc-cap" in sr.IMITATION
        assert sr.CONFIGS == REPO / "examples" / "campaigns" / "phase4"
    finally:
        sr.configure("phase3")
    assert sr.CAMPAIGNS == ("X1_careless", "X2_careful")


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print(f"PASS {t.__name__}")
    print(f"{len(tests)} tests passed")
