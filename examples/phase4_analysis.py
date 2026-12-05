"""Phase 4 of the extension study: per-run measures, the fixed contrasts and the reading rules (docs/extension_phase4.md).

    python examples/phase4_analysis.py --root runs/phase4 --ref <phase 3's runs/phase3> \\
        [--sampled runs/phase4_sampled] --out results/phase4

Reads the raw run folders only (no JAX). Phase 4's runs (Y1_careless, Y2_careful, Y3_no_imitation, Y4_mask, Y5_update_rate) and phase 3's reference runs
(X1_careless, X2_careful, read from --ref) pair by operator and seed: phase 4 trains on phase 3's operators,
demonstrations and ruler (copied and checked by hash). Per run, phase 3's measures (examples/phase3_analysis.py: AULC,
success at B, operator steps, ...) and:
  unaided_last6k   share of the training episodes that started in the last 6 000 environment steps and ended in
                   success without any takeover: how well the robot acts alone with its SAMPLED actions in training
  operator share   operator steps / environment steps, over the budget and per 2 000 steps
  temperature      SAC's temperature from the learner metrics: largest value online, and the share of the logged online
                   steps at the limit (>= 0.0099) in the arms with the limit
  entropy          the policy's entropy estimate from the learner metrics, mean over the last 6 000 steps (SAC's
                   target is -3 here): with the limit, an imitating policy should stay narrower than the target
  request rate     the rate the controller set, per 2 000 steps (the actor's AQI episode log), controlled arms only
  sampled drop     success on training's own starts with sampled minus with the most likely action, end checkpoint
                   (examples/sampled_ruler.py --study phase4; only with --sampled)
  filters          from the actor's takeover log (aqi_logs/<run>_actor/segments.jsonl): takeovers, the careless share
                   (hidden label), the share dropped (and by which filter), the careless share among the dropped
                   (precision), the share of the careless ones dropped (recall), and the mean score-based replay
                   priority of careful and careless takeovers (re-weighting)
  the ensemble     critic updates per environment step (online, from the learner metrics), the share of the batch
                   each critic trains on (the Bernoulli mask; 1.0 without it), the critics' disagreement sigma_Q at the
                   operator's own takeovers (first 6 000 steps, last 6 000, all), the learner's Q estimate, and on the
                   ruler the critics' normalised estimation bias pooled over the last three checkpoints and the share
                   of steps whose estimate exceeds 1 (eval.q_bias; examples/utd_pilot_analysis.py)
Contrasts are paired by operator and seed; exact two-sided sign and Wilcoxon signed-rank tests; Holm within each
question; a trend ("slope") is a pair's least-squares slope of the measure on log2(critic updates per step), i.e. the
change per doubling of the update rate, over all four rates (2, 5, 10, 20) of a ladder; the mean difference with a 95 % percentile bootstrap interval over the pairs (10 000 resamples, seed 0).
The checks and reading rules are those of docs/extension_phase4.md, fixed before the runs.
"""

import argparse
import csv
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import phase3_analysis as p3  # noqa: E402
import utd_pilot_analysis as up  # noqa: E402  (the critics' bias on the ruler, the learner's update rate)

CAMPS = ("Y1_careless", "Y2_careful", "Y3_no_imitation", "Y4_mask", "Y5_update_rate")   # phase 4
REF_CAMPS = ("X1_careless", "X2_careful")        # phase 3 (--ref)
BUDGET, BIN, LAST = 20000, 2000, 6000
CAPPED = ("bc-cap", "bc-discard-cap", "bc-random-cap", "aqi-ctrl-cap")
CONTROLLED = ("asks-ctrl", "random-ctrl", "aqi-ctrl-cap", "aqi-ctrl", "asks-ctrl-p07", "asks-ctrl-nomask")
UPDATES = {"hilserl-g5": 5, "ens-g5": 5, "hilserl-g10": 10, "ens-g10": 10,   # critic updates per environment step
           "hilserl-g20": 20, "ens-g20": 20}                                 # online (every other arm: 2)
MASK_P = {"ens-p07": 0.7, "asks-ctrl-p07": 0.7,                   # the Bernoulli mask's keep probability
          "ens-nomask": 1.0, "asks-ctrl-nomask": 1.0}             # (1.0 = no mask; every other ensemble: 0.8)
TWO_CRITICS = ("hilserl", "hilserl-g5", "hilserl-g10", "hilserl-g20", "e2hil", "e2hil-mean")
MASK_TOL = 0.05                                   # a masked run's mean share of the batch per critic: within 0.05 of p
RATES = (2, 5, 10, 20)                            # the update-rate ladder (Y5_update_rate; 2 = Y1's keepall)
LADDER_ENS = [("Y1_careless", "keepall"), ("Y5_update_rate", "ens-g5"), ("Y5_update_rate", "ens-g10"),
              ("Y5_update_rate", "ens-g20")]
LADDER_TWO = [("Y5_update_rate", "hilserl"), ("Y5_update_rate", "hilserl-g5"), ("Y5_update_rate", "hilserl-g10"),
              ("Y5_update_rate", "hilserl-g20")]
MASK_LEVELS = {0.7: (("Y4_mask", "ens-p07"), ("Y4_mask", "asks-ctrl-p07")),   # p: (the ensemble alone, asking)
               0.8: (("Y1_careless", "keepall"), ("Y1_careless", "asks-ctrl")),
               1.0: (("Y4_mask", "ens-nomask"), ("Y4_mask", "asks-ctrl-nomask"))}
T_LIMIT = 0.01
T_TOL = 0.0101                                    # the limit plus float tolerance: a capped run never exceeds this
T_AT = 0.0099                                     # "at the limit"
TARGET = 0.25                                     # the controller's target share of operator steps
MATCH_PP, TARGET_PP = 3.0, 5.0                    # matching: asking and random within 3 points (target: reported)
DRIFT_PP = 5.0                                    # drift check: phase 4's keepall within 5 AULC points of phase 3's
MARGIN_PP = 10.0                                  # "no loss larger than": the bootstrap interval's lower end above -10
DROP_PP, DROP_PAIRS = 20.0, 0.75                  # a sampled "drop" as in docs/sampled_ruler.md
ALPHA = 0.05
SECONDARY = ("AULC", "success_at_B", "unaided_last6k", "op_steps_total", "op_steps_to_stop")
PCT = ("AULC", "success_at_B", "success_at_8k", "unaided_last6k", "operator_share", "q_over_one")
FINE = ("bias_mean_last", "sigma_own")            # small measures: three decimals
HIGHER_LOWER = FINE + ("q_over_one",)            # measures without a better side: higher / lower / same

# (question, key, label, measure, kind, spec, direction) -- kind "diff": A - B; direction: the side the reading
# rule looks for ("up": A higher, "down": A lower)
CONTRASTS = [
    ("Q1 temperature limit", "T1", "imitate all: limited vs phase 3's unlimited", "unaided_last6k", "diff",
     [("Y1_careless", "bc-cap"), ("X1_careless", "bc")], "up"),
    ("Q1 temperature limit", "T2", "imitate, score discards: limited vs phase 3's unlimited", "unaided_last6k", "diff",
     [("Y1_careless", "bc-discard-cap"), ("X1_careless", "bc-discard")], "up"),
    ("Q1 temperature limit", "T3", "imitate all: limited vs phase 3's unlimited", "AULC", "diff",
     [("Y1_careless", "bc-cap"), ("X1_careless", "bc")], "either"),
    ("Q1 temperature limit", "T4", "imitate, score discards: limited vs phase 3's unlimited", "AULC", "diff",
     [("Y1_careless", "bc-discard-cap"), ("X1_careless", "bc-discard")], "either"),
    ("Q2 grading under the limit", "G1", "score discards 40 % vs imitate all", "AULC", "diff",
     [("Y1_careless", "bc-discard-cap"), ("Y1_careless", "bc-cap")], "up"),
    ("Q2 grading under the limit", "G2", "score discards 40 % vs a random 40 % discarded", "AULC", "diff",
     [("Y1_careless", "bc-discard-cap"), ("Y1_careless", "bc-random-cap")], "up"),
    ("Q2 grading under the limit", "G3", "imitate all: careless vs careful operator (what carelessness costs)",
     "AULC", "diff", [("Y1_careless", "bc-cap"), ("Y2_careful", "bc-cap")], "down"),
    ("Q3 asking at a controlled operator time", "A1", "asking vs random requests (same controller)", "AULC", "diff",
     [("Y1_careless", "asks-ctrl"), ("Y1_careless", "random-ctrl")], "up"),
    ("Q3 asking at a controlled operator time", "A2", "asking vs operator decides", "op_steps_total", "diff",
     [("Y1_careless", "asks-ctrl"), ("Y1_careless", "keepall")], "down"),
    ("Q3 asking at a controlled operator time", "A3", "asking vs operator decides", "AULC", "diff",
     [("Y1_careless", "asks-ctrl"), ("Y1_careless", "keepall")], "margin"),
    ("Q4 the full method", "F1", "AQI (controlled asking + graded imitation, limit) vs operator decides",
     "op_steps_total", "diff", [("Y1_careless", "aqi-ctrl-cap"), ("Y1_careless", "keepall")], "down"),
    ("Q4 the full method", "F2", "AQI vs operator decides", "AULC", "diff",
     [("Y1_careless", "aqi-ctrl-cap"), ("Y1_careless", "keepall")], "margin"),
    ("Q4 the full method", "F3", "AQI vs graded imitation without asking", "AULC", "diff",
     [("Y1_careless", "aqi-ctrl-cap"), ("Y1_careless", "bc-discard-cap")], "either"),
]
Q5, Q5X = "Q5 grading without imitation", "Q5 exploratory"
CONTRASTS += [
    (Q5, "N1", "score discards 40 % vs keep everything (no imitation)", "AULC", "diff",
     [("Y3_no_imitation", "discard"), ("Y1_careless", "keepall")], "up"),
    (Q5, "N2", "score discards 40 % vs a random 40 % discarded (no imitation)", "AULC", "diff",
     [("Y3_no_imitation", "discard"), ("Y3_no_imitation", "discard-random")], "up"),
    (Q5, "N3", "re-weighting by the score vs keep everything (no imitation)", "AULC", "diff",
     [("Y3_no_imitation", "reweight"), ("Y1_careless", "keepall")], "up"),
    (Q5, "N4", "outcome filter vs keep everything (no imitation)", "AULC", "diff",
     [("Y3_no_imitation", "outcome"), ("Y1_careless", "keepall")], "up"),
    (Q5, "N5", "perfect filter vs keep everything (no imitation; the ceiling)", "AULC", "diff",
     [("Y3_no_imitation", "perfect"), ("Y1_careless", "keepall")], "up"),
    (Q5X, "E1", "score discards vs perfect filter (distance to the ceiling)", "AULC", "diff",
     [("Y3_no_imitation", "discard"), ("Y3_no_imitation", "perfect")], "either"),
    (Q5X, "E2", "score discards vs re-weighting by the score", "AULC", "diff",
     [("Y3_no_imitation", "discard"), ("Y3_no_imitation", "reweight")], "either"),
    (Q5X, "E3", "keep everything: careless operator (phase 4) vs careful operator (phase 3)", "AULC", "diff",
     [("Y1_careless", "keepall"), ("X2_careful", "keepall")], "down"),
]
# Q6: the full method without imitation (controlled asking + the score's discard), read like Q4; with Y1's keepall and
# asks-ctrl and Y3's discard it completes asking x grading as a 2 x 2 (the interaction W5, kind "interaction":
# (A - B) - (C - D) per operator and seed)
Q6, Q6X = "Q6 the full method without imitation", "Q6 exploratory"
CONTRASTS += [
    (Q6, "W1", "AQI without imitation (controlled asking + score discards) vs operator decides", "op_steps_total",
     "diff", [("Y3_no_imitation", "aqi-ctrl"), ("Y1_careless", "keepall")], "down"),
    (Q6, "W2", "AQI without imitation vs operator decides", "AULC", "diff",
     [("Y3_no_imitation", "aqi-ctrl"), ("Y1_careless", "keepall")], "margin"),
    (Q6, "W3", "AQI without imitation vs score discards without asking (what asking adds)", "AULC", "diff",
     [("Y3_no_imitation", "aqi-ctrl"), ("Y3_no_imitation", "discard")], "either"),
    (Q6, "W4", "AQI without imitation vs asking without grading (what grading adds)", "AULC", "diff",
     [("Y3_no_imitation", "aqi-ctrl"), ("Y1_careless", "asks-ctrl")], "either"),
    (Q6X, "W5", "interaction: (AQI - asking alone) - (score discards - keep everything)", "AULC", "interaction",
     [("Y3_no_imitation", "aqi-ctrl"), ("Y1_careless", "asks-ctrl"), ("Y3_no_imitation", "discard"),
      ("Y1_careless", "keepall")], "either"),
    (Q6X, "W6", "AQI with imitation and the limit vs without imitation", "AULC", "diff",
     [("Y1_careless", "aqi-ctrl-cap"), ("Y3_no_imitation", "aqi-ctrl")], "either"),
]
# Q7: the update rate, a ladder of 2, 5, 10 and 20 critic updates per environment step for HIL-SERL's two critics
# (Y5_update_rate) and for the ensemble (Y1's keepall at 2, Y5_update_rate above); a "slope" is the change per doubling
# of the update rate. Q8: the Bernoulli mask at 0.7 and 1.0 (Y4_mask) against 0.8 (Y1's keepall and asks-ctrl), for
# the ensemble alone and for asking
Q7, Q7X, Q8, Q8X = "Q7 the update rate", "Q7 exploratory", "Q8 the Bernoulli mask", "Q8 exploratory"
_Y5, _Y4 = "Y5_update_rate", "Y4_mask"
CONTRASTS += [
    (Q7, "U1", "ensemble: per doubling of the update rate (2, 5, 10, 20)", "AULC", "slope", LADDER_ENS, "up"),
    (Q7, "U2", "two critics: per doubling of the update rate (2, 5, 10, 20)", "AULC", "slope", LADDER_TWO, "up"),
    (Q7, "U3", "per doubling: ensemble minus two critics (which design gains more)", "AULC", "slope_diff",
     LADDER_ENS + LADDER_TWO, "either"),
    (Q7, "U4", "at 20 updates: ensemble vs two critics", "AULC", "diff", [(_Y5, "ens-g20"), (_Y5, "hilserl-g20")],
     "either"),
    (Q7, "U5", "at 20 updates: the critics' bias, ensemble vs two critics (REDQ: two critics over-estimate)",
     "bias_mean_last", "diff", [(_Y5, "ens-g20"), (_Y5, "hilserl-g20")], "down"),
    (Q7X, "U6", "ensemble: 20 vs 2 updates", "AULC", "diff", [(_Y5, "ens-g20"), ("Y1_careless", "keepall")], "up"),
    (Q7X, "U7", "two critics: 20 vs 2 updates", "AULC", "diff", [(_Y5, "hilserl-g20"), (_Y5, "hilserl")], "up"),
    (Q7X, "U8", "at 2 updates: ensemble vs two critics", "AULC", "diff", [("Y1_careless", "keepall"), (_Y5, "hilserl")],
     "either"),
    (Q7X, "U9", "at 5 updates: ensemble vs two critics", "AULC", "diff", [(_Y5, "ens-g5"), (_Y5, "hilserl-g5")],
     "either"),
    (Q7X, "U10", "at 10 updates: ensemble vs two critics", "AULC", "diff", [(_Y5, "ens-g10"), (_Y5, "hilserl-g10")],
     "either"),
    (Q7X, "U11", "ensemble: the critics' bias per doubling of the update rate", "bias_mean_last", "slope", LADDER_ENS,
     "either"),
    (Q7X, "U12", "two critics: the critics' bias per doubling of the update rate", "bias_mean_last", "slope",
     LADDER_TWO, "either"),
    (Q7X, "U13", "at 20 updates: estimates above 1, ensemble vs two critics", "q_over_one", "diff",
     [(_Y5, "ens-g20"), (_Y5, "hilserl-g20")], "down"),
    (Q7X, "U14", "two critics at 2 updates: phase 4 vs phase 3 (reproducibility)", "AULC", "diff",
     [(_Y5, "hilserl"), ("X1_careless", "hilserl")], "either"),
    (Q8, "M1", "ensemble: without the mask vs 0.8", "AULC", "diff", [(_Y4, "ens-nomask"), ("Y1_careless", "keepall")],
     "either"),
    (Q8, "M2", "ensemble: 0.7 vs 0.8", "AULC", "diff", [(_Y4, "ens-p07"), ("Y1_careless", "keepall")], "either"),
    (Q8, "M3", "asking: without the mask vs 0.8", "AULC", "diff",
     [(_Y4, "asks-ctrl-nomask"), ("Y1_careless", "asks-ctrl")], "either"),
    (Q8, "M4", "asking: 0.7 vs 0.8", "AULC", "diff", [(_Y4, "asks-ctrl-p07"), ("Y1_careless", "asks-ctrl")], "either"),
    (Q8, "M5", "asking without the mask vs random requests (same controller)", "AULC", "diff",
     [(_Y4, "asks-ctrl-nomask"), ("Y1_careless", "random-ctrl")], "up"),
    (Q8, "M6", "asking at 0.7 vs random requests (same controller)", "AULC", "diff",
     [(_Y4, "asks-ctrl-p07"), ("Y1_careless", "random-ctrl")], "up"),
    (Q8X, "M7", "the critics' disagreement at the operator's takeovers: without the mask vs 0.8", "sigma_own",
     "diff", [(_Y4, "ens-nomask"), ("Y1_careless", "keepall")], "down"),
    (Q8X, "M8", "the critics' disagreement at the operator's takeovers: 0.7 vs 0.8", "sigma_own", "diff",
     [(_Y4, "ens-p07"), ("Y1_careless", "keepall")], "up"),
    (Q8X, "M9", "the critics' bias: without the mask vs 0.8", "bias_mean_last", "diff",
     [(_Y4, "ens-nomask"), ("Y1_careless", "keepall")], "either"),
    (Q8X, "M10", "the critics' bias: 0.7 vs 0.8", "bias_mean_last", "diff",
     [(_Y4, "ens-p07"), ("Y1_careless", "keepall")], "either"),
]
DRIFT = ("drift check", "D1", "operator decides: phase 4 vs phase 3", "AULC", "diff",
         [("Y1_careless", "keepall"), ("X1_careless", "keepall")], "either")


# ---------------------------------------------------------------------------- reading
def _cum_bins(episodes, budget=BUDGET, bin_=BIN):
    """[[episode, ...] per bin] by the episode's start (cumulative lengths)."""
    n = max(1, int(math.ceil(budget / bin_)))
    bins, t = [[] for _ in range(n)], 0
    for e in episodes:
        bins[min(t // bin_, n - 1)].append(e)
        t += int(e.get("length", 0))
    return bins


def unaided(episodes, start=BUDGET - LAST):
    """Share of the episodes that started at or after `start` and ended in success without a takeover."""
    t, n, k = 0, 0, 0
    for e in episodes:
        if t >= start:
            n += 1
            k += bool(e.get("success")) and not int(e.get("intervention_count", 0) or 0)
        t += int(e.get("length", 0))
    return (k / n) if n else None


def share_curve(episodes):
    out = []
    for b in _cum_bins(episodes):
        env = sum(int(e.get("length", 0)) for e in b)
        out.append(round(sum(int(e.get("intervention_steps", 0)) for e in b) / env, 4) if env else None)
    return out


def unaided_curve(episodes):
    out = []
    for b in _cum_bins(episodes):
        out.append(round(sum(bool(e.get("success")) and not int(e.get("intervention_count", 0) or 0) for e in b)
                         / len(b), 4) if b else None)
    return out


def temperature(metrics_rows, last_from=BUDGET - LAST):
    """(largest online temperature, share of logged online rows at the limit, limits the learner reported, mean
    policy entropy over the online rows from `last_from` learner updates on)."""
    vals, lim, ent = [], set(), []
    for r in metrics_rows:
        if r.get("phase") != "online":
            continue
        m = r.get("metrics") or {}
        v = p3._num(p3._suffix(m, "temperature"))
        if v is not None:
            vals.append(v)
        e = p3._num(p3._suffix(m, "entropy"))
        if e is not None and (r.get("online_updates") or 0) >= last_from:
            ent.append(e)
        if r.get("temperature_max") is not None:
            lim.add(float(r["temperature_max"]))
    return ((max(vals) if vals else None), (sum(v >= T_AT for v in vals) / len(vals) if vals else None),
            sorted(lim), (sum(ent) / len(ent) if ent else None))


def rate_curve(aqi_episodes):
    """Mean request rate per 2 000 steps from the actor's AQI episode log (controlled arms), and the last value."""
    out, last = [], None
    for b in _cum_bins(aqi_episodes):
        v = [float(e["query_rate"]) for e in b if e.get("query_rate") is not None]
        out.append(round(sum(v) / len(v), 5) if v else None)
        if v:
            last = v[-1]
    return out, last


def filter_stats(segments):
    """Takeovers of one run (the actor's segments.jsonl): counts, what was dropped and why, how the drops and the
    score-based replay priority line up with the hidden careless label (only where the operator has one)."""
    lab = [s for s in segments if s.get("condition") in ("attentive", "inattentive")]
    bad = [s for s in lab if s["condition"] == "inattentive"]
    drop = [s for s in segments if s.get("excluded")]
    lab_ids = {id(s) for s in lab}
    drop_lab = [s for s in drop if id(s) in lab_ids]
    why = {}
    for s in drop:
        why[s.get("exclusion_reason") or "?"] = why.get(s.get("exclusion_reason") or "?", 0) + 1

    def prio(rows):
        v = [float(s.get("q_int_mean") or 0.0) for s in rows]
        return (sum(v) / len(v)) if v else None
    return {"takeovers_logged": len(segments) if segments else None,
            "careless_share_logged": (len(bad) / len(lab)) if lab else None,
            "dropped_share": (len(drop) / len(segments)) if segments else None,
            "dropped_by": why,
            "drop_precision": (sum(s["condition"] == "inattentive" for s in drop_lab) / len(drop_lab)) if drop_lab
            else None,
            "drop_recall": (sum(bool(s.get("excluded")) for s in bad) / len(bad)) if bad else None,
            "priority_careful": prio([s for s in lab if s["condition"] == "attentive"]),
            "priority_careless": prio(bad),
            "priority_share": (sum((s.get("q_int_mean") or 0) > 0 for s in segments) / len(segments)) if segments
            else None}


def sigma_own(segments, aqi_episodes, first=LAST, last_from=BUDGET - LAST):
    """The critics' disagreement sigma_Q at the first step of the operator's own takeovers (answers to requests left
    out: the gate chose those by sigma_Q): mean over the takeovers that started in the first 6 000 environment steps,
    in the last 6 000, and over all (episode starts from the actor's AQI episode log)."""
    start, t = {}, 0
    for e in aqi_episodes:
        start[e.get("episode")] = t
        t += int(e.get("length", 0) or 0)
    every, early, late = [], [], []
    for s in segments:
        v = p3._num(s.get("sigma_at_trigger"))
        if s.get("requested") or v is None:
            continue
        every.append(v)
        if s.get("episode") in start:
            step = start[s["episode"]] + int(s.get("start_step", 0) or 0)
            if step < first:
                early.append(v)
            elif step >= last_from:
                late.append(v)
    m = lambda xs: (sum(xs) / len(xs)) if xs else None
    return {"sigma_own": m(every), "sigma_own_first6k": m(early), "sigma_own_last6k": m(late)}


def ensemble_stats(metrics_rows):
    """From the learner metrics: critic updates per learner step online, the mean share of the batch each critic
    trains on (the Bernoulli mask; 1.0 without it), the learner's Q estimate (last, largest) and its online hours."""
    lm = up.learner_measures(metrics_rows)
    fr = [p3._num(p3._suffix(r.get("metrics") or {}, "critic_bootstrap_frac")) for r in metrics_rows
          if r.get("phase") == "online"]
    fr = [v for v in fr if v is not None]
    return {"cta_online": lm["cta_ratio"], "mask_share": (sum(fr) / len(fr)) if fr else None,
            "learner_q_last": lm["learner_q_last"], "learner_q_max": lm["learner_q_max"],
            "learner_hours": lm["hours"]}


def read_run(camp, cid):
    r = p3.read_run(camp, cid)
    if r is None:
        return None
    camp = Path(camp)
    ck = camp / "checkpoints" / cid
    eps = p3._jsonl(ck / "episodes.jsonl")
    rows = p3._jsonl(ck / "learner_metrics.jsonl")
    tmax, at, lim, ent = temperature(rows)
    aqi_eps = p3._jsonl(camp / "aqi_logs" / f"{cid}_actor" / "episodes.jsonl")
    segs = p3._jsonl(camp / "aqi_logs" / f"{cid}_actor" / "segments.jsonl")
    rates, last = rate_curve(aqi_eps)
    capped = r["arm"] in CAPPED and camp.name in CAMPS
    qb = up.q_bias_measures(p3._json(camp / "eval_runs" / cid / "cell.json"))
    r.update(unaided_last6k=unaided(eps) if r["valid"] else None, unaided_curve=unaided_curve(eps),
             share_curve=share_curve(eps), temperature_max_logged=tmax,
             temperature_at_limit=at if capped else None, temperature_limit_reported=lim, entropy_last6k=ent,
             rate_curve=rates, rate_last=last, capped=capped, controlled=r["arm"] in CONTROLLED,
             critics=2 if r["arm"] in TWO_CRITICS else 10, **filter_stats(segs), **ensemble_stats(rows),
             **{k: (v if r["valid"] else None) for k, v in sigma_own(segs, aqi_eps).items()},
             **{k: (v if r["valid"] or not k.startswith("bias") else None) for k, v in qb.items()})
    return r


def read_all(root, ref):
    runs = []
    for base, names in ((root, CAMPS), (ref, REF_CAMPS)):
        if base is None:
            continue
        for name in names:
            ck = Path(base) / name / "checkpoints"
            for d in sorted(ck.iterdir()) if ck.is_dir() else []:
                if d.is_dir():
                    r = read_run(Path(base) / name, d.name)
                    if r:
                        runs.append(r)
    return runs


# ---------------------------------------------------------------------------- statistics
def bootstrap_ci(diffs, n=10000, seed=0):
    if len(diffs) < 2:
        return None, None
    rng = random.Random(seed)
    k = len(diffs)
    means = sorted(sum(rng.choice(diffs) for _ in range(k)) / k for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n) - 1]


def updates_of(arm):
    """Critic updates per environment step online of an arm (2 unless it sets more)."""
    return UPDATES.get(arm, 2)


def _slope(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def contrast(runs, kind, arms, measure):
    """phase3_analysis.contrast, plus two trend kinds over update-rate ladders (every rate of a ladder must be valid):
    "slope" = a pair's least-squares slope of the measure on log2(updates per step); "slope_diff" = the slope of the
    first half of `arms` minus the slope of the second half."""
    if kind not in ("slope", "slope_diff"):
        return p3.contrast(runs, kind, arms, measure)
    idx = p3._index(runs)
    ladders = [arms] if kind == "slope" else [arms[:len(arms) // 2], arms[len(arms) // 2:]]
    keys = sorted({(r["operator"], r["seed"]) for r in runs if (r["campaign"], r["arm"]) == arms[0]})
    diffs, pairs, left_out = [], [], []
    for op, seed in keys:
        rs = [[idx.get((c, a, op, seed)) for c, a in lad] for lad in ladders]
        if any(r is None or not r["valid"] or r.get(measure) is None for lad in rs for r in lad):
            left_out.append(f"{op} s{seed}")
            continue
        sl = [_slope([math.log2(updates_of(r["arm"])) for r in lad], [r[measure] for r in lad]) for lad in rs]
        d = round(sl[0] if kind == "slope" else sl[0] - sl[1], 9)
        diffs.append(d)
        pairs.append({"pair": f"{op} s{seed}", "values": [[r[measure] for r in lad] for lad in rs], "diff": d})
    n = len(diffs)
    up, down = sum(d > 0 for d in diffs), sum(d < 0 for d in diffs)
    better, worse = (down, up) if measure in p3.LOWER_IS_BETTER else (up, down)
    return {"n": n, "mean_diff": (sum(diffs) / n) if n else None, "better": better, "worse": worse,
            "same": sum(d == 0 for d in diffs), "sign_p": p3.sign_test(diffs), "wilcoxon_p": p3.wilcoxon_exact(diffs),
            "pairs": pairs, "left_out": left_out}


def run_contrast(runs, spec):
    q, key, label, measure, kind, arms, direction = spec
    c = contrast(runs, kind, arms, measure)
    lo, hi = bootstrap_ci([p["diff"] for p in c["pairs"]])
    c.update(question=q, key=key, label=label, measure=measure, direction=direction, ci=[lo, hi],
             spec=[f"{a} ({camp})" for camp, a in arms])
    c["secondary"] = {m: contrast(runs, kind, arms, m) for m in SECONDARY if m != measure}
    for m in c["secondary"].values():
        m.pop("pairs", None)
    return c


def analyse(runs):
    cs, by_q = [], {}
    for spec in CONTRASTS:
        c = run_contrast(runs, spec)
        cs.append(c)
        by_q.setdefault(c["question"], []).append(c)
    for group in by_q.values():
        for c, p in zip(group, p3.holm([c["wilcoxon_p"] for c in group])):
            c["holm_p"] = p
    drift = run_contrast(runs, DRIFT)
    return cs, drift


def _scale(measure):
    return 100.0 if measure in PCT else 1.0


def significant(c, side):
    """Holm p < 0.05 and the mean difference on `side` ("up" / "down")."""
    if c is None or c.get("holm_p") is None or c["mean_diff"] is None or c["n"] == 0:
        return False
    return c["holm_p"] < ALPHA and ((c["mean_diff"] > 0) if side == "up" else (c["mean_diff"] < 0))


def no_loss(c, margin=MARGIN_PP):
    """The bootstrap interval's lower end lies above -margin (points of the measure)."""
    lo = c["ci"][0] if c and c.get("ci") else None
    return lo is not None and _scale(c["measure"]) * lo > -margin


# ---------------------------------------------------------------------------- checks
def manipulation_check(runs):
    """The limit: every valid capped run reported the limit and never exceeded it."""
    capped = [r for r in runs if r["capped"]]
    bad = [r["cell"] for r in capped if r["temperature_max_logged"] is None or r["temperature_max_logged"] > T_TOL
           or not r["temperature_limit_reported"] or abs(r["temperature_limit_reported"][-1] - T_LIMIT) > 1e-9]
    at = [r["temperature_at_limit"] for r in capped if r["temperature_at_limit"] is not None]
    return {"runs": len(capped), "violations": bad, "holds": bool(capped) and not bad,
            "mean_share_at_limit": (sum(at) / len(at)) if at else None,
            "runs_reaching_limit": sum(x > 0 for x in at)}


def matching_check(runs):
    """The controller: the operator shares of asking and random requests over the budget (valid runs, Y1)."""
    out = {}
    for camp, arm in (("Y1_careless", "asks-ctrl"), ("Y1_careless", "random-ctrl"), ("Y1_careless", "aqi-ctrl-cap"),
                      ("Y1_careless", "keepall"), ("Y3_no_imitation", "aqi-ctrl"), ("Y4_mask", "asks-ctrl-p07"),
                      ("Y4_mask", "asks-ctrl-nomask")):
        v = [r["operator_share"] for r in runs if r["campaign"] == camp and r["arm"] == arm
             and r["valid"] and r["operator_share"] is not None]
        out[arm] = (sum(v) / len(v)) if v else None
    a, b = out.get("asks-ctrl"), out.get("random-ctrl")
    diff = None if a is None or b is None else 100 * (a - b)
    holds = diff is not None and abs(diff) <= MATCH_PP
    on_target = [arm for arm in ("asks-ctrl", "random-ctrl")
                 if out.get(arm) is not None and 100 * abs(out[arm] - TARGET) <= TARGET_PP]
    n, q = out.get("asks-ctrl-nomask"), out.get("asks-ctrl-p07")
    diff_n = None if n is None or b is None else 100 * (n - b)
    diff_q = None if q is None or b is None else 100 * (q - b)
    return {"shares": out, "holds": holds, "difference_pp": diff, "on_target": on_target,
            "nomask_holds": diff_n is not None and abs(diff_n) <= MATCH_PP, "nomask_difference_pp": diff_n,
            "p07_holds": diff_q is not None and abs(diff_q) <= MATCH_PP, "p07_difference_pp": diff_q}


def update_rate_check(runs):
    """Every valid phase-4 run made the critic updates per learner step online that its arm sets (UPDATES; 2 for every
    other arm)."""
    rs = [r for r in runs if r["campaign"] in CAMPS and r["valid"]]
    bad = [r["cell"] for r in rs if r["cta_online"] != updates_of(r["arm"])]
    more = sum(r["arm"] in UPDATES for r in rs)
    p4 = [r for r in runs if r["campaign"] in CAMPS]
    div = {a: sum(1 for r in p4 if r["arm"] == a
                  and (r["retried_after_divergence"] or (not r["valid"] and r["why_not"] == "diverged")))
           for a in ("keepall", "hilserl") + tuple(UPDATES) if any(r["arm"] == a for r in p4)}
    return {"runs_more": more, "violations": bad, "holds": more > 0 and not bad, "diverged_first": div}


def mask_check(runs):
    """Every valid phase-4 ensemble run's critics trained on the share of the batch its mask sets: 1.0 without the
    mask (>= 0.999), within MASK_TOL of 0.7 or 0.8 with it (MASK_P; every other ensemble 0.8)."""
    rs = [r for r in runs if r["campaign"] in CAMPS and r["valid"] and r["critics"] > 2]
    bad, by = [], {}
    for r in rs:
        p, v = MASK_P.get(r["arm"], 0.8), r["mask_share"]
        if v is None:
            if r["arm"] in MASK_P:
                bad.append(r["cell"])
            continue
        by.setdefault(p, []).append(v)
        if (v < 0.999) if p == 1.0 else abs(v - p) > MASK_TOL:
            bad.append(r["cell"])
    n = sum(r["arm"] in MASK_P for r in rs)
    return {"runs_set": n, "violations": bad, "means": {p: sum(v) / len(v) for p, v in sorted(by.items())},
            "holds": n > 0 and not bad}


def drift_check(d):
    md = None if d["mean_diff"] is None else 100 * d["mean_diff"]
    holds = d["n"] > 0 and md is not None and abs(md) < DRIFT_PP and d["wilcoxon_p"] >= ALPHA
    return {"holds": holds, "mean_diff_pp": md, "wilcoxon_p": d["wilcoxon_p"], "n": d["n"]}


def sampled_drops(sampled_root):
    """{arm: summary of (sampled - deterministic) on the training starts, in points, Y campaigns} from
    examples/sampled_ruler.py's scores folder, or {} without one."""
    if not sampled_root:
        return {}
    p = Path(sampled_root)
    runs_file = p if p.is_file() else next((q for q in (p / "results" / "sampled_ruler_runs.json",
                                                      p / "sampled_ruler_runs.json") if q.exists()), None)
    if runs_file is None:
        return {}
    data = json.loads(runs_file.read_text(encoding="utf-8"))
    by = {}
    for r in data:
        s, d = (r.get("cond") or {}).get("training/sampled"), (r.get("cond") or {}).get("training/deterministic")
        if r.get("campaign") in CAMPS and s and d:
            by.setdefault((r["campaign"], r["arm"]), []).append(round(100 * (s["success"] - d["success"]), 9))
    out = {}
    for (camp, arm), d in sorted(by.items()):
        down = sum(x < 0 for x in d)
        mean = sum(d) / len(d)
        out[f"{arm} ({camp})"] = {"n": len(d), "mean": mean, "down": down, "up": sum(x > 0 for x in d),
                                  "wilcoxon_p": p3.wilcoxon_exact(d),
                                  "drop": mean <= -DROP_PP and down >= math.ceil(DROP_PAIRS * len(d))}
    return out


# ---------------------------------------------------------------------------- reading rules
def readings(cs, man, match, drift, drops, rate=None, mask=None):
    c = {x["key"]: x for x in cs}
    empty = {q for q, key in (("Q1", "T1"), ("Q2", "G1"), ("Q3", "A1"), ("Q4", "F1"), ("Q5", "N1"), ("Q6", "W1"),
                              ("Q7", "U1"), ("Q8", "M1"))
             if c[key]["n"] == 0}
    R = {}
    # Q1
    if not man["holds"]:
        R["Q1"] = ("not tested", "the limit was not applied as configured in every run: " +
                   ", ".join(man["violations"][:6]))
    else:
        nodrop = [a for a in ("bc-cap", "bc-discard-cap") if f"{a} (Y1_careless)" in drops
                  and not drops[f"{a} (Y1_careless)"]["drop"]]
        have = [a for a in ("bc-cap", "bc-discard-cap") if f"{a} (Y1_careless)" in drops]
        parts = [significant(c["T1"], "up"), significant(c["T2"], "up")] + [a in nodrop for a in have]
        verdict = ("the limit works" if all(parts) and len(have) == 2 else
                   "the limit works in part" if any(parts) else "the limit does not change imitation")
        why = (f"unaided success in training, limited vs unlimited: imitate all {_md(c['T1'])}, score discards "
               f"{_md(c['T2'])}; sampled-action drop on training's starts: "
               + (", ".join(f"{a} {'none' if a in nodrop else 'still a drop'}" for a in have) if have else
                  "not scored (no --sampled)"))
        ruler = [k for k in ("T3", "T4") if c[k]["holm_p"] is not None and c[k]["holm_p"] < ALPHA]
        why += ("; the ruler result changes with the limit (" + ", ".join(f"{k} {_md(c[k])}" for k in ruler) + ")"
                if ruler else "; the ruler result does not change significantly")
        if not drift["holds"]:
            why += ("; CAUTION: the drift check failed (phase 4's keepall differs from phase 3's), so the comparisons "
                    "with phase 3 are not the limit's effect alone")
        R["Q1"] = (verdict, why)
    # Q2
    g1, g2, g3 = significant(c["G1"], "up"), significant(c["G2"], "up"), significant(c["G3"], "down")
    verdict = ("grading helps and beats blind discarding" if g1 and g2 else
               "grading helps, but not more than blind discarding" if g1 else
               "grading beats blind discarding only" if g2 else "grading shows no effect")
    why = (f"discard vs imitate all {_md(c['G1'])}, vs random discard {_md(c['G2'])}; careless vs careful operator "
           f"{_md(c['G3'])}" + ("" if g3 else ": careless corrections did not cost imitation significantly, so there "
                                              "was little for grading to win back"))
    R["Q2"] = (verdict, why)
    # Q3: the timing verdict stands when the operator times match; otherwise a result in favour of the arm that got
    # MORE operator time is confounded by that help, while a null result or one against it stands
    timing, worse = significant(c["A1"], "up"), significant(c["A1"], "down")
    d = match["difference_pp"]
    if timing:
        t = "asking's timing beats chance"
        if not match["holds"] and d is not None and d > 0:
            t += " (CONFOUNDED: asking also had more operator time)"
    elif worse:
        t = "random requests did better than asking"
        if not match["holds"] and d is not None and d < 0:
            t += " (CONFOUNDED: random requests also had more operator time)"
    else:
        t = "asking's timing does not beat chance"
        if not match["holds"] and d is not None and d > 0:
            t += ", although asking had more operator time"
    saves, free = significant(c["A2"], "down"), no_loss(c["A3"])
    verdict = t + "; " + (("asking saves operator time against the operator deciding"
                           + (" without a loss beyond the margin" if free else
                              " but a loss beyond the margin cannot be excluded")) if saves
                          else "no significant saving of operator time against the operator deciding")
    R["Q3"] = (verdict, f"asking vs random {_md(c['A1'])}, operator shares {_pct(match['shares'].get('asks-ctrl'))} "
                        f"and {_pct(match['shares'].get('random-ctrl'))} ("
                        f"{'matched' if match['holds'] else 'NOT matched'}, target {100 * TARGET:.0f} %); vs operator "
                        f"decides: operator steps {_md(c['A2'])}, AULC {_md(c['A3'])} (margin {MARGIN_PP:.0f} points)")
    # Q4
    saves, free = significant(c["F1"], "down"), no_loss(c["F2"])
    R["Q4"] = ((("the full method saves operator time" + (" without a loss beyond the margin" if free else
                                                          " but a loss beyond the margin cannot be excluded"))
                if saves else "the full method shows no significant saving of operator time"),
               f"AQI vs operator decides: operator steps {_md(c['F1'])}, AULC {_md(c['F2'])}; vs graded imitation "
               f"without asking {_md(c['F3'])}")
    # Q5: grading without imitation. The perfect filter says whether removing the careless corrections can help at
    # all; each use of the corrections is read against keeping everything, the score's discard also against a blind one
    def eff(k):
        return "helps" if significant(c[k], "up") else "hurts" if significant(c[k], "down") else "shows no effect"
    n1, n2, ceil_ = significant(c["N1"], "up"), significant(c["N2"], "up"), significant(c["N5"], "up")
    score = ("the score's discard helps and beats blind discarding" if n1 and n2 else
             "the score's discard helps, but not more than blind discarding" if n1 else
             "the score's discard beats blind discarding only" if n2 else
             f"the score's discard {eff('N1')}")
    verdict = (("removing exactly the careless corrections helps learning without imitation" if ceil_ else
                "even removing exactly the careless corrections does not help learning without imitation"
                if eff("N5") == "shows no effect" else "removing exactly the careless corrections hurts")
               + f"; {score}; re-weighting {eff('N3')}; the outcome filter {eff('N4')}")
    why = (f"vs keep everything: perfect filter {_md(c['N5'])}, score discards {_md(c['N1'])}, re-weighting "
           f"{_md(c['N3'])}, outcome filter {_md(c['N4'])}; score discards vs random discard {_md(c['N2'])}; "
           f"exploratory: score discards vs perfect filter {_md(c['E1'])}, vs re-weighting {_md(c['E2'])}; what "
           f"carelessness costs keep-everything (careless here vs careful in phase 3) {_md(c['E3'])}")
    if not drift["holds"]:
        why += "; CAUTION: the drift check failed, so the comparison with phase 3's careful operator is uncertain"
    R["Q5"] = (verdict, why)
    # Q6: the full method without imitation, read like Q4 (operator time down, no AULC loss beyond the margin), plus
    # what each half adds and whether they add up (W5 and W6 are exploratory: Holm only between the two)
    saves, free = significant(c["W1"], "down"), no_loss(c["W2"])
    better = significant(c["W2"], "up")
    verdict = (("the full method without imitation saves operator time" + (
                    " and learns better than the operator deciding" if better else
                    " without a loss beyond the margin" if free else " but a loss beyond the margin cannot be excluded"))
               if saves else "the full method without imitation shows no significant saving of operator time"
               + (", but learns better than the operator deciding" if better else ""))
    verdict += f"; adding asking to the score's discard {eff('W3')}; adding grading to asking {eff('W4')}"
    inter = c["W5"]
    why = (f"AQI without imitation vs operator decides: operator steps {_md(c['W1'])}, AULC {_md(c['W2'])} (margin "
           f"{MARGIN_PP:.0f} points); vs score discards alone {_md(c['W3'])}; vs asking alone {_md(c['W4'])}; "
           f"exploratory: asking x grading interaction {_md(inter)}"
           + (" (the two together do better than their separate effects add up)" if significant(inter, "up") else
              " (the two together do worse than their separate effects add up)" if significant(inter, "down") else "")
           + f", with imitation and the limit vs without {_md(c['W6'])}; operator shares: AQI without imitation "
           f"{_pct(match['shares'].get('aqi-ctrl'))}, asking alone {_pct(match['shares'].get('asks-ctrl'))}")
    R["Q6"] = (verdict, why)
    # Q7: the update rate. REDQ: more critic updates per step learn faster, and an ensemble keeps the estimate from
    # rising where two critics over-estimate. The ladder 2, 5, 10, 20, for two critics and for the ensemble
    def improves(k, plural=False):
        return (("improve" if plural else "improves") if significant(c[k], "up") else
                ("get worse" if plural else "gets worse") if significant(c[k], "down") else
                ("do not change significantly" if plural else "does not change significantly"))
    if rate is not None and not rate["holds"]:
        R["Q7"] = ("not tested", "the update rate was not applied as configured in every run: "
                   + (", ".join(rate["violations"][:6]) or "no run with more than 2 updates"))
    else:
        u3 = ("the ensemble gains more from them than two critics" if significant(c["U3"], "up") else
              "two critics gain more from them than the ensemble" if significant(c["U3"], "down") else
              "neither design gains significantly more from them")
        u4 = ("at 20 updates the ensemble learns better than two critics" if significant(c["U4"], "up") else
              "at 20 updates the ensemble learns worse than two critics" if significant(c["U4"], "down") else
              "at 20 updates the ensemble learns neither better nor worse than two critics")
        u5 = ("the ensemble's critics estimate lower than the two critics" if significant(c["U5"], "down") else
              "the ensemble's critics estimate higher than the two critics" if significant(c["U5"], "up") else
              "the critics' bias does not differ")
        verdict = (f"with more critic updates per step, the ensemble {improves('U1')} and two critics "
                   f"{improves('U2', True)}; {u3}; {u4}; {u5}")
        why = (f"per doubling of the update rate (2, 5, 10, 20): ensemble {_md(c['U1'])}, two critics {_md(c['U2'])}, "
               f"ensemble minus two critics {_md(c['U3'])}; at 20 updates ensemble vs two critics: AULC {_md(c['U4'])}, "
               f"bias {_md(c['U5'])}; exploratory: 20 vs 2 updates, ensemble {_md(c['U6'])}, two critics "
               f"{_md(c['U7'])}; ensemble vs two critics at 2 updates {_md(c['U8'])}, at 5 {_md(c['U9'])}, at 10 "
               f"{_md(c['U10'])}; the critics' bias per doubling, ensemble {_md(c['U11'])}, two critics "
               f"{_md(c['U12'])}; estimates above 1 at 20 updates {_md(c['U13'])}; two critics at 2 updates, phase 4 "
               f"vs phase 3 {_md(c['U14'])}")
        if rate is not None:
            why += "; runs retried after a divergence: " + ", ".join(f"{a} {n}" for a, n in rate["diverged_first"].items())
        R["Q7"] = (verdict, why)
    # Q8: the Bernoulli mask at 0.7 and 1.0 (no mask) against 0.8, for learning and for asking (the mask's purpose:
    # the critics' disagreement as missing knowledge)
    if mask is not None and not mask["holds"]:
        R["Q8"] = ("not tested", "the mask was not set as configured: "
                   + (", ".join(mask["violations"][:6]) or "no run with a mask other than 0.8"))
    else:
        def learns(k):
            return ("better" if significant(c[k], "up") else "worse" if significant(c[k], "down")
                    else "neither better nor worse")

        def vs_random(k, holds_key):
            if significant(c[k], "up"):
                d = match.get(holds_key.replace("holds", "difference_pp"))
                return "beats them" + (" (CONFOUNDED: it also had more operator time)"
                                       if not match.get(holds_key) and d is not None and d > 0 else "")
            return "does worse" if significant(c[k], "down") else "does not beat them"

        def disagree(k):
            return ("higher" if significant(c[k], "up") else "lower" if significant(c[k], "down")
                    else "not measurably different")
        verdict = (f"against a mask of 0.8, the ensemble learns {learns('M1')} without the mask and {learns('M2')} at "
                   f"0.7, and asking learns {learns('M3')} without the mask and {learns('M4')} at 0.7; against random "
                   f"requests, asking without the mask {vs_random('M5', 'nomask_holds')} and "
                   f"asking at 0.7 {vs_random('M6', 'p07_holds')}; the critics' disagreement at the "
                   f"operator's takeovers is {disagree('M7')} without the mask and {disagree('M8')} at 0.7")
        sh = match["shares"]
        why = (f"ensemble without the mask vs 0.8 {_md(c['M1'])}, 0.7 vs 0.8 {_md(c['M2'])}; asking without the mask vs "
               f"0.8 {_md(c['M3'])}, 0.7 vs 0.8 {_md(c['M4'])}; against random requests: without the mask "
               f"{_md(c['M5'])}, at 0.7 {_md(c['M6'])} (operator shares: without the mask "
               f"{_pct(sh.get('asks-ctrl-nomask'))}, 0.7 {_pct(sh.get('asks-ctrl-p07'))}, random "
               f"{_pct(sh.get('random-ctrl'))}; {'matched' if match.get('nomask_holds') else 'NOT matched'} and "
               f"{'matched' if match.get('p07_holds') else 'NOT matched'}); exploratory: the critics' disagreement "
               f"without the mask vs 0.8 {_md(c['M7'])}, 0.7 vs 0.8 {_md(c['M8'])}; the critics' bias without the "
               f"mask vs 0.8 {_md(c['M9'])}, 0.7 vs 0.8 {_md(c['M10'])}")
        if mask is not None and mask["means"]:
            why += "; share of the batch per critic: " + ", ".join(
                f"{v:.3f} " + ("without the mask" if p == 1.0 else f"at {p}") for p, v in mask["means"].items())
        R["Q8"] = (verdict, why)
    for q in empty:
        R[q] = ("no runs to compare", "the campaign has no valid pairs for this question yet")
    return R


# ---------------------------------------------------------------------------- report
def _pct(v):
    return "–" if v is None else f"{100 * v:.1f} %"


def _md(c):
    if c is None or c["mean_diff"] is None:
        return "–"
    s = _scale(c["measure"])
    unit = " pp" if s == 100.0 else ""
    nd = 3 if c["measure"] in FINE else 1
    lab = "higher/lower/same" if c["measure"] in HIGHER_LOWER else "better/worse/same"
    lo, hi = c.get("ci") or (None, None)
    ci = "" if lo is None else f", 95 % CI {s * lo:+.{nd}f} to {s * hi:+.{nd}f}"
    p = (f"Holm p {p3._p(c['holm_p'])}" if c.get("holm_p") is not None else f"Wilcoxon p {p3._p(c['wilcoxon_p'])}")
    return f"{s * c['mean_diff']:+.{nd}f}{unit} ({c['better']}/{c['worse']}/{c['same']} {lab}{ci}; {p})"


def _mean(rs, k):
    xs = [r[k] for r in rs if r["valid"] and r.get(k) is not None]
    return sum(xs) / len(xs) if xs else None


def _curve_mean(rs, k):
    cols = [r[k] for r in rs if r["valid"] and r.get(k)]
    if not cols:
        return []
    n = max(len(c) for c in cols)
    out = []
    for i in range(n):
        v = [c[i] for c in cols if i < len(c) and c[i] is not None]
        out.append((sum(v) / len(v)) if v else None)
    return out


def _arm(runs, camp, arm):
    return [r for r in runs if r["campaign"] == camp and r["arm"] == arm]


def _f3(x):
    return "–" if x is None else f"{x:+.3f}"


def _u3(x):
    return "–" if x is None else f"{x:.3f}"


def _hours(rs):
    h = _mean(rs, "learner_hours")
    return "–" if h is None else f"{h:.1f}"


def _rate_table(runs, cs):
    """Q7 at a glance: both designs at every update rate, with the paired difference."""
    c = {x["key"]: x for x in cs}
    if not any(r["campaign"] == "Y5_update_rate" for r in runs):
        return []
    L = ["", "## The update rate (Y5_update_rate; the ensemble at 2 updates is Y1_careless's keepall)", "",
         "Means over valid runs. Difference = ensemble minus two critics, paired by operator and seed. Bias = the "
         "critics' normalised estimation bias on the ruler, last three checkpoints. Per doubling (the slope over all "
         "four rates): ensemble " + _md(c["U1"]) + "; two critics " + _md(c["U2"]) + "; ensemble minus two critics "
         + _md(c["U3"]) + ".", "",
         "| critic updates per step | AULC, two critics | AULC, ensemble | difference | bias, two critics | bias, "
         "ensemble | estimates above 1, two critics / ensemble | learner hours, two critics / ensemble |",
         "|---|---|---|---|---|---|---|---|"]
    for g, (ens, two), key in zip(RATES, zip(LADDER_ENS, LADDER_TWO), ("U8", "U9", "U10", "U4")):
        e, t = _arm(runs, *ens), _arm(runs, *two)
        L.append(f"| {g} | {_pct(_mean(t, 'AULC'))} | {_pct(_mean(e, 'AULC'))} | {_md(c[key])} | "
                 f"{_f3(_mean(t, 'bias_mean_last'))} | {_f3(_mean(e, 'bias_mean_last'))} | "
                 f"{_pct(_mean(t, 'q_over_one'))} / {_pct(_mean(e, 'q_over_one'))} | {_hours(t)} / {_hours(e)} |")
    return L


def _mask_table(runs, cs):
    """Q8 at a glance: the ensemble alone and asking at every mask level, against 0.8."""
    c = {x["key"]: x for x in cs}
    if not any(r["campaign"] == "Y4_mask" for r in runs):
        return []
    rnd = _arm(runs, "Y1_careless", "random-ctrl")
    L = ["", "## The Bernoulli mask (Y4_mask; the 0.8 level is Y1_careless's keepall and asks-ctrl)", "",
         "Means over valid runs; differences against 0.8, paired by operator and seed. sigma_Q = the critics' "
         f"disagreement at the first step of the operator's own takeovers. Random requests (Y1): AULC "
         f"{_pct(_mean(rnd, 'AULC'))}, operator share {_pct(_mean(rnd, 'operator_share'))}.", "",
         "| keep probability | share of the batch per critic | ensemble: AULC | vs 0.8 | asking: AULC | vs 0.8 | "
         "asking: operator share | ensemble: sigma_Q first 6k / last 6k | ensemble: bias |",
         "|---|---|---|---|---|---|---|---|---|"]
    keys = {0.7: ("M2", "M4"), 0.8: (None, None), 1.0: ("M1", "M3")}
    for p_, (ens, ask) in MASK_LEVELS.items():
        e, a = _arm(runs, *ens), _arm(runs, *ask)
        ke, ka = keys[p_]
        ms = _mean(e, "mask_share")
        L.append(f"| {'none (1.0)' if p_ == 1.0 else p_} | {'–' if ms is None else f'{100 * ms:.1f} %'} | "
                 f"{_pct(_mean(e, 'AULC'))} | {'reference' if ke is None else _md(c[ke])} | {_pct(_mean(a, 'AULC'))} | "
                 f"{'reference' if ka is None else _md(c[ka])} | {_pct(_mean(a, 'operator_share'))} | "
                 f"{_u3(_mean(e, 'sigma_own_first6k'))} / {_u3(_mean(e, 'sigma_own_last6k'))} | "
                 f"{_f3(_mean(e, 'bias_mean_last'))} |")
    return L


def render(runs, cs, drift, man, match, dr, drops, R, rate=None, mask=None):
    L = ["# Phase 4 of the extension study: results", "",
         "Generated by `examples/phase4_analysis.py` from the raw runs. Phase 4 (Y1_careless, Y2_careful, "
         "Y3_no_imitation, Y4_mask, Y5_update_rate) trained on "
         "phase 3's operators, demonstrations and ruler, so every run pairs by operator and seed with phase 3's runs "
         "(X1_careless, X2_careful). Budget 20 000 environment steps; AULC = mean ruler success over the ten "
         "checkpoints. Differences: mean (better/worse/same pairs, 95 % bootstrap interval; Holm p within the "
         "question). Checks and reading rules: docs/extension_phase4.md, fixed before the runs.", "",
         "## Answers", ""]
    for q, title in (("Q1", "Q1. Does limiting the temperature keep imitation's policy reliable in training?"),
                     ("Q2", "Q2. Does grading help imitation once the temperature is limited?"),
                     ("Q3", "Q3. Does asking beat random requests at the same operator time, and save time?"),
                     ("Q4", "Q4. The full method against the operator deciding alone"),
                     ("Q5", "Q5. Does grading help learning without imitation, where carelessness costs?"),
                     ("Q6", "Q6. The full method without imitation against the operator deciding alone"),
                     ("Q7", "Q7. How do more critic updates per step (2, 5, 10, 20) change HIL-SERL and the "
                            "ensemble?"),
                     ("Q8", "Q8. What does the Bernoulli mask (0.7, 0.8, none) do, for learning and for asking?")):
        v, why = R[q]
        L += [f"**{title}** {v[0].upper() + v[1:]}. {why[0].upper() + why[1:]}.", ""]
    L += ["## Checks", "",
          f"- **Temperature limit (manipulation check):** {'holds' if man['holds'] else 'FAILS'}: {man['runs']} runs "
          f"with the limit, violations: {', '.join(man['violations']) or 'none'}; at the limit in "
          f"{_pct(man['mean_share_at_limit'])} of the logged online steps on average; "
          f"{man['runs_reaching_limit']} runs reached it.",
          f"- **Operator time (matching check):** {'holds' if match['holds'] else 'FAILS'}: over the budget asking "
          f"{_pct(match['shares'].get('asks-ctrl'))}, random {_pct(match['shares'].get('random-ctrl'))}, the full "
          f"method {_pct(match['shares'].get('aqi-ctrl-cap'))} with imitation and "
          f"{_pct(match['shares'].get('aqi-ctrl'))} without, operator decides {_pct(match['shares'].get('keepall'))}"
          f" (asking and random must lie within {MATCH_PP:.0f} points of each other; within {TARGET_PP:.0f} points "
          f"of the target {100 * TARGET:.0f} %: {', '.join(match['on_target']) or 'neither'}).",
          f"- **Drift (phase 4's keepall vs phase 3's):** {'none' if dr['holds'] else 'DRIFT'}: AULC {_md(drift)}."]
    if rate is not None:
        L.append("- **Update rate (manipulation check):** no run with more than 2 updates yet." if not rate["runs_more"]
                 and not rate["violations"] else
                 f"- **Update rate (manipulation check):** {'holds' if rate['holds'] else 'FAILS'}: "
                 f"{rate['runs_more']} runs with 5, 10 or 20 critic updates per step, every other phase-4 run with 2; "
                 f"violations: {', '.join(rate['violations']) or 'none'}; runs retried after a divergence: "
                 + ", ".join(f"{a} {n}" for a, n in rate["diverged_first"].items()) + ".")
    if mask is not None:
        means = ", ".join(f"{100 * v:.1f} % " + ("without the mask" if p == 1.0 else f"at {p}")
                          for p, v in mask["means"].items())
        L.append("- **Bernoulli mask (manipulation check):** no run with a mask other than 0.8 yet." if not
                 mask["runs_set"] and not mask["violations"] else
                 f"- **Bernoulli mask (manipulation check):** {'holds' if mask['holds'] else 'FAILS'}: "
                 f"{mask['runs_set']} runs at 0.7 or without the mask, violations: "
                 f"{', '.join(mask['violations']) or 'none'}; share of each batch per critic: {means or '–'} "
                 f"(expected: the keep probability within {100 * MASK_TOL:.0f} points, 100 % without the mask).")
    for arm, key, lab in (("asks-ctrl-nomask", "nomask_holds", "without the mask"),
                          ("asks-ctrl-p07", "p07_holds", "at 0.7")):
        if match.get("shares", {}).get(arm) is not None:
            L.append(f"- **Operator time, asking {lab} vs random requests:** "
                     f"{'matched' if match[key] else 'NOT matched'} "
                     f"({_pct(match['shares'].get(arm))} vs {_pct(match['shares'].get('random-ctrl'))}).")
    L.append("")
    L += ["## Contrasts", "", "| question | key | contrast | measure | pairs | better / worse / same | mean difference "
          "| 95 % interval | sign p | Wilcoxon p | Holm p | left out |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in cs + [drift]:
        s = _scale(c["measure"])
        nd = 3 if c["measure"] in FINE else 1
        md = "–" if c["mean_diff"] is None else f"{s * c['mean_diff']:+.{nd}f}"
        lo, hi = c["ci"]
        ci = "–" if lo is None else f"{s * lo:+.{nd}f} to {s * hi:+.{nd}f}"
        L.append(f"| {c['question']} | {c['key']} | {c['label']} | {c['measure']} | {c['n']} | {c['better']} / "
                 f"{c['worse']} / {c['same']} | {md} | {ci} | {p3._p(c['sign_p'])} | {p3._p(c['wilcoxon_p'])} | "
                 f"{p3._p(c.get('holm_p'))} | {', '.join(c['left_out']) or '–'} |")
    L += ["", "## Sampled actions on training's starts (end checkpoint)", ""]
    if drops:
        L += ["| arm | runs | sampled minus most likely (points) | lower / higher | Wilcoxon p | a drop? |",
              "|---|---|---|---|---|---|"]
        for k, d in drops.items():
            L.append(f"| {k} | {d['n']} | {d['mean']:+.1f} | {d['down']} / {d['up']} | {p3._p(d['wilcoxon_p'])} | "
                     f"{'yes' if d['drop'] else 'no'} |")
    else:
        L.append("Not scored (no --sampled given, or the sampled test did not run).")
    L += ["", "## What the filters did (takeover logs, valid runs, means over runs)", "",
          "| campaign | arm | takeovers per run | careless | dropped | dropped by | careless among the dropped | "
          "careless ones dropped | score's positive part, careful / careless (the replay priority in reweight) |", "|---|---|---|---|---|---|---|---|---|"]
    fgroups = {}
    for r in runs:
        if r["valid"] and r.get("takeovers_logged"):
            fgroups.setdefault((r["campaign"], r["arm"]), []).append(r)
    for (camp, arm), rs in sorted(fgroups.items()):
        by = {}
        for r in rs:
            for k, v in (r.get("dropped_by") or {}).items():
                by[k] = by.get(k, 0) + v
        pc, pb = _mean(rs, "priority_careful"), _mean(rs, "priority_careless")
        prio = "–" if not pc and not pb else f"{pc or 0:.2f} / {pb or 0:.2f}"
        L.append(f"| {camp} | {arm} | {p3._f(_mean(rs, 'takeovers_logged'))} | {_pct(_mean(rs, 'careless_share_logged'))} "
                 f"| {_pct(_mean(rs, 'dropped_share'))} | {', '.join(f'{k} {v}' for k, v in sorted(by.items())) or '–'} "
                 f"| {_pct(_mean(rs, 'drop_precision'))} | {_pct(_mean(rs, 'drop_recall'))} | {prio} |")
    L += _rate_table(runs, cs) + _mask_table(runs, cs)
    L += ["", "## The ensemble (critics; means over valid runs)", "",
          "Bias = the critics' normalised estimation bias (Q - G) / mean |G| on the successful ruler trials, pooled "
          "over the last three checkpoints, for the mean of the critics (REDQ's measure; eval.q_bias). sigma_Q = the "
          "critics' disagreement at the first step of the operator's own takeovers (not computed for two critics). "
          "For bias and sigma_Q the contrasts count higher / lower / same instead of better / worse / same.", "",
          "| campaign | arm | critics | critic updates per step | share of the batch per critic | sigma_Q at own "
          "takeovers: first 6k / last 6k / all | learner Q, last / largest | bias, last three checkpoints | "
          "estimates above 1 | retried after a divergence | learner hours |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    egroups = {}
    for r in runs:
        egroups.setdefault((r["campaign"], r["arm"]), []).append(r)
    for (camp, arm), rs in sorted(egroups.items()):
        v = [r for r in rs if r["valid"]]
        if not v:
            continue
        f3 = lambda x: "–" if x is None else f"{x:.3f}"
        cta, ms, hrs = _mean(rs, "cta_online"), _mean(rs, "mask_share"), _mean(rs, "learner_hours")
        L.append(f"| {camp} | {arm} | {v[0]['critics']} | {'–' if cta is None else f'{cta:g}'} | "
                 f"{'–' if ms is None else f'{100 * ms:.1f} %'} | {f3(_mean(rs, 'sigma_own_first6k'))} / "
                 f"{f3(_mean(rs, 'sigma_own_last6k'))} / {f3(_mean(rs, 'sigma_own'))} | "
                 f"{f3(_mean(rs, 'learner_q_last'))} / {f3(_mean(rs, 'learner_q_max'))} | "
                 f"{f3(_mean(rs, 'bias_mean_last'))} | {_pct(_mean(rs, 'q_over_one'))} | "
                 f"{sum(1 for r in rs if r['retried_after_divergence'])} | "
                 f"{'–' if hrs is None else f'{hrs:.1f}'} |")
    L += ["", "## Arms", "", "| campaign | arm | runs (valid) | AULC | success at B | unaided, last 6 000 steps | "
          "operator share | operator steps | largest temperature | at the limit | entropy, last 6 000 steps | "
          "last request rate |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    groups = {}
    for r in runs:
        groups.setdefault((r["campaign"], r["arm"]), []).append(r)
    for (camp, arm), rs in sorted(groups.items()):
        tm, rl, en = _mean(rs, "temperature_max_logged"), _mean(rs, "rate_last"), _mean(rs, "entropy_last6k")
        L.append(f"| {camp} | {arm} | {len(rs)} ({sum(r['valid'] for r in rs)}) | {_pct(_mean(rs, 'AULC'))} | "
                 f"{_pct(_mean(rs, 'success_at_B'))} | {_pct(_mean(rs, 'unaided_last6k'))} | "
                 f"{_pct(_mean(rs, 'operator_share'))} | {p3._f(_mean(rs, 'op_steps_total'))} | "
                 f"{'–' if tm is None else f'{tm:.4f}'} | {_pct(_mean(rs, 'temperature_at_limit'))} | "
                 f"{'–' if en is None else f'{en:.2f}'} | {'–' if rl is None else f'{rl:.3f}'} |")
    L += ["", "## Over training (per 2 000 steps, mean over valid runs)", "",
          "| campaign | arm | measure | " + " | ".join(f"{(i + 1) * 2}k" for i in range(BUDGET // BIN)) + " |",
          "|---|---|---|" + "---|" * (BUDGET // BIN)]
    for (camp, arm), rs in sorted(groups.items()):
        for k, lab in (("share_curve", "operator share %"), ("unaided_curve", "unaided success %"),
                       ("rate_curve", "request rate")):
            cv = _curve_mean(rs, k)
            if not cv or all(v is None for v in cv):
                continue
            fmt = (lambda v: "–" if v is None else f"{v:.3f}") if k == "rate_curve" else \
                (lambda v: "–" if v is None else f"{100 * v:.0f}")
            L.append(f"| {camp} | {arm} | {lab} | " + " | ".join(fmt(v) for v in cv) + " |")
    bad = [r for r in runs if not r["valid"]]
    if bad:
        L += ["", "## Runs without a result", ""] + [f"- {r['campaign']}/{r['cell']}: {r['why_not']}" for r in bad]
    L += ["", "## Every run", "", "| campaign | run | tier | AULC | success at B | unaided, last 6k | operator share | "
          "operator steps | largest temperature | ruler per env checkpoint | retried after divergence |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(runs, key=lambda r: (r["campaign"], r["arm"], r["operator"], r["seed"])):
        curve = " ".join(f"{s // 1000}k:{round(100 * v)}" for s, v in r["curve"])
        tm = r["temperature_max_logged"]
        L.append(f"| {r['campaign']} | {r['cell']} | {r['tier']} | {_pct(r['AULC'])} | {_pct(r['success_at_B'])} | "
                 f"{_pct(r['unaided_last6k'])} | {_pct(r['operator_share'])} | {p3._f(r['op_steps_total'])} | "
                 f"{'–' if tm is None else f'{tm:.4f}'} | {curve or '–'} | {r['retried_after_divergence']} |")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default="runs/phase4")
    ap.add_argument("--ref", default=None, help="phase 3's root (X1_careless, X2_careful): the unlimited references")
    ap.add_argument("--sampled", default=None, help="the sampled-action test of phase 4 (its --root, or its "
                                                    "sampled_ruler_runs.json)")
    ap.add_argument("--out", default="results/phase4")
    a = ap.parse_args(argv)
    runs = read_all(a.root, a.ref)
    cs, drift = analyse(runs)
    man, match, dr = manipulation_check(runs), matching_check(runs), drift_check(drift)
    rate, mask = update_rate_check(runs), mask_check(runs)
    drops = sampled_drops(a.sampled)
    R = readings(cs, man, match, dr, drops, rate=rate, mask=mask)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "PHASE4_REPORT.md").write_text(render(runs, cs, drift, man, match, dr, drops, R, rate=rate, mask=mask),
                                          encoding="utf-8")
    (out / "phase4.json").write_text(json.dumps({"readings": R, "checks": {"temperature": man, "matching": match,
                                                                           "drift": dr, "update_rate": rate,
                                                                           "mask": mask},
                                                 "contrasts": cs, "drift": drift, "sampled": drops,
                                                 "ref": a.ref, "sampled_source": a.sampled}, indent=2),
                                     encoding="utf-8")
    cols = ["campaign", "cell", "arm", "operator", "tier", "seed", "valid", "why_not", "AULC", "success_at_8k",
            "success_at_B", "unaided_last6k", "operator_share", "op_steps_total", "op_steps_to_stop", "env_steps",
            "takeovers", "careless_share", "temperature_max_logged", "temperature_at_limit", "entropy_last6k",
            "rate_last", "retried_after_divergence", "takeovers_logged", "careless_share_logged", "dropped_share",
            "drop_precision", "drop_recall", "priority_careful", "priority_careless", "critics", "cta_online",
            "mask_share", "sigma_own_first6k", "sigma_own_last6k", "sigma_own", "learner_q_last", "learner_q_max",
            "bias_mean_last", "bias_mean", "q_over_one", "q_bias_complete", "learner_hours"]
    with open(out / "phase4_runs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in runs:
            w.writerow(r)
    print(f"[phase4] {len(runs)} runs ({sum(r['campaign'] in CAMPS for r in runs)} of phase 4), "
          f"{sum(r['valid'] for r in runs)} valid -> {out / 'PHASE4_REPORT.md'}")
    for q, (v, _w) in R.items():
        print(f"[phase4] {q}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
