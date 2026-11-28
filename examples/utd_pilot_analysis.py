"""The update-ratio pilot: per-run measures and the fixed contrasts (docs/utd_pilot.md).

    python examples/utd_pilot_analysis.py --root runs/utd_pilot --out results/utd_pilot

Reads the raw run folders only (no JAX). Per run (U1_main; the smoke U0_smoke is listed, never compared):
  AULC              mean ruler success over the ten environment-step checkpoints (1 000 ... 10 000): primary
  success at 2k/4k/6k, success at B (mean of the last three checkpoints)
  bias              the critics' normalised estimation bias on the ruler (REDQ's measure; eval.q_bias): mean over the
                    scored checkpoints of (Q - G) / mean |G| on the successful trials, where the return G is exact;
                    for the mean over the critics (what the actor follows) and the minimum (the pessimistic value)
  Q above 1         share of ruler steps whose mean-over-critics estimate exceeds 1, the largest possible return
  learner Q         the learner's mean predicted Q over its batches (learner_metrics.jsonl): last value and maximum
  diverged          first attempts whose learner losses became NaN (archived in <campaign>/diverged/), and the
                    retry's outcome
  hours             wall-clock training time per run (learner_metrics.jsonl) and env steps per hour
Contrasts are paired by operator and seed: exact two-sided sign and Wilcoxon signed-rank tests, Holm over the
contrasts of the main question on AULC. Six pairs per contrast: the smallest possible p is 0.031, so the pilot is
read as a direction with its consistency, not as a confirmation.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import phase3_analysis as p3  # noqa: E402  (readers and tests of the fixed-budget protocol)

MAIN = "U1_main"
SMOKE = "U0_smoke"
G_OF_ARM = {"hilserl": 2, "ens": 2, "ens-g20": 20, "hilserl-g20": 20}
CRITICS_OF_ARM = {"hilserl": 2, "hilserl-g20": 2, "ens": 10, "ens-g20": 10}
EARLY = (2000, 4000, 6000)

# (question, label, measure, kind, arms); kind "diff": A - B, "inter": (A - B) - (C - D); all in U1_main
CONTRASTS = [
    ("main", "ensemble: 20 vs 2 critic updates per step (REDQ's claim: faster per env step)", "AULC", "diff",
     ["ens-g20", "ens"]),
    ("main", "two critics: 20 vs 2 critic updates per step (REDQ: no gain, or worse)", "AULC", "diff",
     ["hilserl-g20", "hilserl"]),
    ("main", "interaction: the ensemble's gain from G = 20 minus that of two critics", "AULC", "inter",
     ["ens-g20", "ens", "hilserl-g20", "hilserl"]),
    ("main", "at G = 20: ensemble vs two critics", "AULC", "diff", ["ens-g20", "hilserl-g20"]),
    ("reference", "at G = 2: ensemble vs two critics (the ablation's early advantage)", "AULC", "diff",
     ["ens", "hilserl"]),
    ("bias", "two critics: bias at 20 vs 2 updates (REDQ: over-estimation grows)", "bias_mean", "diff",
     ["hilserl-g20", "hilserl"]),
    ("bias", "ensemble: bias at 20 vs 2 updates (REDQ: stays near zero)", "bias_mean", "diff", ["ens-g20", "ens"]),
    ("bias", "at G = 20: bias of two critics minus the ensemble's", "bias_mean", "diff", ["hilserl-g20", "ens-g20"]),
]
SECONDARY = ("AULC", "success_at_2k", "success_at_4k", "success_at_6k", "success_at_B", "bias_mean", "bias_min")


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def q_bias_measures(cell_json):
    """Normalised bias (successful trials) averaged over the scored checkpoints, for the mean and the minimum over
    the critics, and the share of steps whose mean estimate exceeds 1 (all trials)."""
    rows = (cell_json or {}).get("q_bias_per_checkpoint") or []
    succ = [r.get("success") or {} for r in rows]
    alls = [r.get("all") or {} for r in rows]
    return {"bias_mean": _mean([s.get("normalised_bias_mean") for s in succ]),
            "bias_min": _mean([s.get("normalised_bias_min") for s in succ]),
            "bias_mean_last": _mean([s.get("normalised_bias_mean") for s in succ[-3:]]),
            "q_over_one": _mean([a.get("share_over_one_mean") for a in alls]),
            "q_bias_checkpoints": sum(1 for s in succ if s.get("normalised_bias_mean") is not None),
            "q_bias_complete": (cell_json or {}).get("q_bias_complete")}


def learner_measures(rows):
    """Learner Q, critic updates per learner step and training speed from learner_metrics.jsonl."""
    on = [r for r in rows if r.get("phase") == "online"]
    if not on:
        return {"learner_q_last": None, "learner_q_max": None, "cta_ratio": None, "hours": None,
                "env_steps_per_h": None}
    qs = [p3._num(p3._suffix(r.get("metrics") or {}, "predicted_qs")) for r in on]
    qs = [q for q in qs if q is not None]
    t0, t1 = p3._num(on[0].get("t")), p3._num(on[-1].get("t"))
    env0, env1 = on[0].get("env_received"), on[-1].get("env_received")
    hours = (t1 - t0) / 3600.0 if t0 is not None and t1 is not None and t1 > t0 else None
    steps = (env1 - env0) if isinstance(env0, (int, float)) and isinstance(env1, (int, float)) else None
    return {"learner_q_last": qs[-1] if qs else None, "learner_q_max": max(qs) if qs else None,
            "cta_ratio": on[-1].get("cta_ratio"), "hours": hours,
            "env_steps_per_h": (steps / hours) if hours and steps else None}


def read_run(camp, cid):
    r = p3.read_run(camp, cid)
    if r is None:
        return None
    camp = Path(camp)
    ck = camp / "checkpoints" / cid
    cj = p3._json(camp / "eval_runs" / cid / "cell.json")
    by_step = {s: v for s, v in r["curve"]}
    for s in EARLY:
        r[f"success_at_{s // 1000}k"] = by_step.get(s) if r["valid"] else None
    qb = q_bias_measures(cj)
    for k, v in qb.items():
        r[k] = v if (r["valid"] or not k.startswith("bias")) else None
    r.update(learner_measures(p3._jsonl(ck / "learner_metrics.jsonl")))
    r["G"] = G_OF_ARM.get(r["arm"])
    r["critics"] = CRITICS_OF_ARM.get(r["arm"])
    r["diverged_first"] = r["retried_after_divergence"] > 0 or not r["valid"] and r["why_not"] == "diverged"
    return r


def read_root(root):
    runs = []
    for name in (SMOKE, MAIN):
        ck = Path(root) / name / "checkpoints"
        if not ck.is_dir():
            continue
        for d in sorted(ck.iterdir()):
            if d.is_dir():
                r = read_run(Path(root) / name, d.name)
                if r:
                    runs.append(r)
    return runs


def analyse(runs):
    main = [r for r in runs if r["campaign"] == MAIN]
    out = []
    for q, label, measure, kind, arms in CONTRASTS:
        spec = [(MAIN, a) for a in arms]
        c = p3.contrast(main, kind, spec, measure)
        c.update(question=q, label=label, measure=measure, kind=kind, arms=arms)
        c["secondary"] = {m: p3.contrast(main, kind, spec, m) for m in SECONDARY if m != measure}
        for m in c["secondary"].values():
            m.pop("pairs", None)
        out.append(c)
    fam = [c for c in out if c["question"] == "main"]
    for c, p in zip(fam, p3.holm([c["wilcoxon_p"] for c in fam])):
        c["holm_p"] = p
    return out


# ---------------------------------------------------------------------------- report
def _f(v, pct=False, nd=1):
    return p3._f(v, pct, nd)


def _b(v):
    return "–" if v is None else f"{v:+.2f}"


def arm_rows(runs, campaign):
    L = ["| arm | critics | critic updates per env step | runs (valid) | first attempts diverged | AULC | success at "
         "2k / 4k / 6k | success at B | bias, mean of critics | bias, minimum | steps with Q > 1 | learner Q, max | "
         "hours per run |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    order = [a for a in G_OF_ARM if any(r["arm"] == a and r["campaign"] == campaign for r in runs)]
    for arm in order:
        rs = [r for r in runs if r["campaign"] == campaign and r["arm"] == arm]
        v = [r for r in rs if r["valid"]]

        def m(k, src=v):
            return _mean([r.get(k) for r in src])
        early = " / ".join(_f(m(f"success_at_{s // 1000}k"), True, 0) for s in EARLY)
        L.append(f"| {arm} | {CRITICS_OF_ARM.get(arm, '?')} | {G_OF_ARM.get(arm, '?')} | {len(rs)} ({len(v)}) | "
                 f"{sum(bool(r['diverged_first']) for r in rs)} | {_f(m('AULC'), True)} | {early} | "
                 f"{_f(m('success_at_B'), True)} | {_b(m('bias_mean'))} | {_b(m('bias_min'))} | "
                 f"{_f(m('q_over_one', rs), True)} | {_f(m('learner_q_max', rs), nd=2)} | {_f(m('hours', rs), nd=1)} |")
    return L


def render(runs, cs):
    L = ["# Update-ratio pilot: results", "",
         "Generated by `examples/utd_pilot_analysis.py` from the raw runs. Every run trains B = 10 000 environment "
         "steps with one actor update per step; the arms differ in the number of critics (2 or 10) and in the "
         "critic updates per environment step (G = 2 or 20). AULC = mean ruler success over the ten "
         "environment-step checkpoints (primary); bias = the critics' normalised estimation bias on the successful "
         "ruler trials, (Q - G) / mean |G|, averaged over the checkpoints (> 0: over-estimation). Paired by "
         "operator; exact sign and Wilcoxon tests; Holm over the four contrasts of the main question. Six pairs: "
         "read as a direction and its consistency.", "", "## Arms (main campaign)", ""]
    L += arm_rows(runs, MAIN)
    L += ["", "## Contrasts", "",
          "| question | contrast | measure | pairs | better / worse / same | mean difference | sign p | Wilcoxon p | "
          "Holm p | left out |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cs:
        pct = c["measure"] in ("AULC", "success_at_B") or c["measure"].startswith("success_at")
        md = c["mean_diff"]
        mds = "–" if md is None else (f"{100 * md:+.1f} pp" if pct else f"{md:+.3f}")
        L.append(f"| {c['question']} | {c['label']} | {c['measure']} | {c['n']} | {c['better']} / {c['worse']} / "
                 f"{c['same']} | {mds} | {p3._p(c['sign_p'])} | {p3._p(c['wilcoxon_p'])} | "
                 f"{p3._p(c.get('holm_p'))} | {', '.join(c['left_out']) or '–'} |")
    L += ["", "### Secondary measures of each contrast", "",
          "| contrast | " + " | ".join(SECONDARY) + " |", "|---|" + "---|" * len(SECONDARY)]
    for c in cs:
        cells = []
        for m in SECONDARY:
            s = c["secondary"].get(m) if m != c["measure"] else c
            if not s or s.get("mean_diff") is None:
                cells.append("–")
                continue
            d = s["mean_diff"]
            val = f"{100 * d:+.1f} pp" if m.startswith(("AULC", "success")) else f"{d:+.3f}"
            cells.append(f"{val} ({s['better']}/{s['worse']}, p {p3._p(s['wilcoxon_p'])})")
        L.append(f"| {c['label']} | " + " | ".join(cells) + " |")
    smoke = [r for r in runs if r["campaign"] == SMOKE]
    if smoke:
        L += ["", "## Smoke test (U0_smoke, 1 500 steps; not compared)", ""] + arm_rows(runs, SMOKE)
    bad = [r for r in runs if not r["valid"]]
    if bad:
        L += ["", "## Runs without a result", ""] + [f"- {r['campaign']}/{r['cell']}: {r['why_not']}" for r in bad]
    L += ["", "## Every run", "", "| campaign | run | tier | G | AULC | ruler per env checkpoint | success at B | "
          "bias (mean / min) | Q > 1 | learner Q (last / max) | critic updates per learner step | hours | "
          "env steps per hour | diverged first |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in runs:
        curve = " ".join(f"{round(s / 1000)}k:{round(100 * v)}" for s, v in r["curve"])
        L.append(f"| {r['campaign']} | {r['cell']} | {r['tier']} | {r['G']} | {_f(r['AULC'], True)} | "
                 f"{curve or '–'} | {_f(r['success_at_B'], True)} | {_b(r['bias_mean'])} / {_b(r['bias_min'])} | "
                 f"{_f(r['q_over_one'], True)} | {_f(r['learner_q_last'], nd=2)} / {_f(r['learner_q_max'], nd=2)} | "
                 f"{r['cta_ratio'] if r['cta_ratio'] is not None else '–'} | {_f(r['hours'], nd=1)} | "
                 f"{_f(r['env_steps_per_h'])} | {'yes' if r['diverged_first'] else 'no'} |")
    return "\n".join(L) + "\n"


COLS = ["campaign", "cell", "arm", "operator", "tier", "seed", "G", "critics", "valid", "why_not", "AULC",
        "success_at_2k", "success_at_4k", "success_at_6k", "success_at_B", "bias_mean", "bias_min", "bias_mean_last",
        "q_over_one", "q_bias_checkpoints", "q_bias_complete", "learner_q_last", "learner_q_max", "cta_ratio",
        "hours", "env_steps_per_h", "diverged_first", "retried_after_divergence", "would_stop"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default="runs/utd_pilot")
    ap.add_argument("--out", default="results/utd_pilot")
    a = ap.parse_args(argv)
    runs = read_root(a.root)
    cs = analyse(runs)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "UTD_REPORT.md").write_text(render(runs, cs), encoding="utf-8")
    (out / "utd_contrasts.json").write_text(json.dumps({"contrasts": cs}, indent=2), encoding="utf-8")
    with open(out / "utd_runs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        for r in runs:
            w.writerow(r)
    print(f"[utd] {len(runs)} runs, {sum(r['valid'] for r in runs)} valid -> {out / 'UTD_REPORT.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
