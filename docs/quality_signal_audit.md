# Quality-signal audit — is the behavioral score real, or timing leakage?

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Critics' score on a healthy critic (one run per tier):** 3 runs, all with a result. Ruler by tier: expert 89 %, intermediate 56 %, novice 70 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 0 of 3 valid runs converged; median by tier: expert > 30 000, intermediate > 30 000, novice > 30 000. *Budget and measurement:* cap 30 000 env steps, stop rule not recorded in the run files, asynchronous learner; ruler 9 trials × 15 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Behavioural score diagnostic (one run per tier):** 3 runs, all with a result. Ruler by tier: expert 93 %, intermediate 93 %, novice 59 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 1 of 3 valid runs converged; median by tier: expert > 30 000, intermediate 27 456, novice > 30 000. *Budget and measurement:* cap 30 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 15 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

Script: [examples/quality_signal_audit.py](../examples/quality_signal_audit.py)
(numpy only; also runs automatically in `run_campaign.py --stages analyze`).
Tests: [tests/test_quality_audit.py](../tests/test_quality_audit.py).

## 1. The claim being audited

RQ4 §11–12 ([rq4 log](thesis/rq4_ensemble_convergence_and_qa_log.md))
scored every intervention segment by **AUROC(score, episode success)**. It
found:
- the counterfactual Q-gap `q_int` is anti-predictive (0.175);
- the critic-free behavioral composite `B = z(d_value) − z(t_int) − z(f_peak)`
  predicts success (0.72 offline, 0.78 live);
- `t_int` (takeover length) carries the skill gradient: expert 31.6 <
  intermediate 45.8 < novice 65.8 steps.

Two gaps motivated this audit:
1. **Not reproducible.** That offline analysis was ad hoc; no script in the
   repo produces it. The script now reproduces it (PART A).
2. **Possible leakage.** The synthetic operator can make `t_int` track the
   outcome mechanically, independently of how good the correction was
   (PART B).

## 2. The leakage mechanism (why the doubt is concrete)

- **A hard takeover cap.** Each synthetic operator hands back after at most
  `d_max` seconds (`SyntheticInterventionGate`, event `handback_dmax`). The
  tier anchors are 3.834 / 5.538 / 8.0 s ([operator_model.py](../serl_launcher/serl_launcher/aqi/operator_model.py)),
  jittered per operator. At 10 Hz that is about **38 / 55 / 80 steps**. The
  RQ4 per-tier mean `t_int` values (31.6 / 45.8 / 65.8) are each about 83% of
  their tier's cap. The "skill gradient" of `t_int` may simply be the
  gradient of `d_max`.
- **Time pressure blocks handback.** The operator's trouble signal
  `z_t = max(…, 0.5·t/budget)` ([operator_gate.py](../serl_launcher/serl_launcher/aqi/operator_gate.py),
  `MonitoringSignal`) grows with episode time. The operator hands back only
  after `z_t` stays below `delta_out ≈ 0.2–0.35` for `k_out` steps. Once
  `t/budget > 2·delta_out` (40–70% of the episode), that cannot happen, so
  late takeovers run to the cap or to the episode end.
- **Late means failing.** Timeouts are failures, and a successful episode
  ends early.

So "short takeover ⇒ success" can mean "**early** takeover ⇒ success" plus
"`t_int` ≈ the operator's `d_max`". Neither is intervention quality. This is
a hypothesis; the audit tests it on existing logs **with no new training**.

## 3. What the script computes

Everything is computed per **arm**: runs are grouped by `meta.json
config.arm`, else by mode. Each row of the AUROC table is one score, and the
columns are:

| column | meaning | why |
|---|---|---|
| **all** | AUROC over all segments + 95% CI from an **episode-cluster bootstrap** | reproduces RQ4; segments of one episode share a label, so episodes are resampled, not segments |
| **clean** | only segments **released by handback**: not capped, not cut by the episode end | removes the two mechanical routes from timing to `t_int` |
| **time-stratified** | pairs compared only within the same quantile bin of start time / episode budget | a score cannot win by encoding *when* the takeover happened |
| **difficulty-stratified** | pairs compared only within the same quantile bin (`--n_diff_bins`, default 3) of V(onset) = μQ at the takeover's first step | a score cannot win by encoding *how easy the state was* (PART C) |
| **window-clean** | only segments whose post-release window (handback + K) closes before the episode ends | the hindsight advantage contains the success reward when the window reaches it (PART C) |
| **post-release** | label = episode succeeded within `--horizon` steps after release (released segments only) | a label closer to "the correction helped" than whole-episode success |
| per tier | AUROC within expert / intermediate / novice | RQ4's within-tier check |

Scores:
- the logged online `q_int` (counterfactual or behavioral, whatever the run
  used);
- `a_hat_mean`, `a_hat_at_trigger`, `d_value`, `d_progress`, `−t_int`,
  `−f_peak`, `−jerk_mean`, `sigma_mean`;
- the offline composites `B` and `B without t_int`;
- two **time-only yardsticks**, `−start_step` and `−end_step`, which know
  nothing about the correction.

The rest of the report:
- **B1/B2 — how takeovers ended.**
  - Each takeover is labelled **cap** (length ≥ cap − `--cap_tolerance`,
    with cap = ⌈`d_max`·10⌉ from the run's `meta.json`), **episode_end**
    (still in control at episode end) or **handback**.
  - Shares are reported per tier, with the success rate of each kind.
  - Mean `t_int` vs mean cap per tier.
  - Per-operator `t_int` vs cap, and their correlation across operators.
- **B4 — logistic fits** of `success ~ −t_int`, `~ time`, and
  `~ −t_int + time`: does `t_int` add anything once start time is known?
- **Observations:** rule-based sentences that quote the numbers. They flag
  what to look at; they do not decide the thesis claim.

## 4. How to run and read it

```bash
# on the existing RQ4 diagnostic logs (no training):
./.venv/bin/python examples/quality_signal_audit.py --campaign runs/quality_behavioral_diag
./.venv/bin/python examples/quality_signal_audit.py --campaign runs/quality_on_rq4_diag
# -> <campaign>/report/quality_audit/{summary.md, audit.json, segments.csv, <arm>_auroc.png}
```

**Reproduction check (PART A).** The `all` column of `q_int (logged)` should
match RQ4:
- ≈ 0.175 on `quality_on_rq4_diag`;
- ≈ 0.78 on `quality_behavioral_diag`.

Offline `B` should be ≈ 0.72 on `quality_on_rq4_diag`, but exact equality is
not expected: offline `B` uses whole-run z-scores, while the online score used
running ones. If the logged `q_int` is far from RQ4, stop and find out why
before interpreting PART B.

**Reading PART B**, rules of thumb:

| pattern | reading |
|---|---|
| `−t_int` high on **all**, near 0.5 on **clean** and **time-stratified**; time-only yardsticks ≥ `−t_int`; B4 `−t_int` coefficient shrinks with time; corr(`t_int`, cap) ≈ 1 | `t_int`'s signal is **timing leakage**. Drop it from the score (`quality_behavioral_terms: [d_value, f_peak]`) and report the leakage in the thesis. |
| `−t_int` stays clearly > 0.5 on clean and stratified, and the CIs exclude 0.5 | `t_int` carries real information beyond timing; the behavioral score stands, with this audit as supporting evidence. |
| `d_value` / `B without t_int` survive the controls | a critic-free-ish signal remains usable either way. |

In a synthetic world with built-in leakage (the unit test), `−t_int` scores
0.83 on all segments but 0.57 on the clean subset, while a genuine quality
feature stays at 0.85–0.98. That is the signature to look for.

## 5. Acting on the result

- **Score terms are a knob now:** `AQIConfig.quality_behavioral_terms`
  (`--quality_behavioral_terms d_value,f_peak`, YAML
  `aqi.quality_behavioral_terms`, or per arm). The default is all three
  terms, i.e. the RQ4 score unchanged.
- **RQ5** ([campaigns/rq5_quality_score.yaml](../examples/campaigns/rq5_quality_score.yaml))
  trains `logged` vs `quality-cf` vs `quality-beh` vs `quality-beh-not`. This
  tests whether any score *improves training* (autonomous SR, convergence,
  ICC, intervention rate), which AUROC alone cannot show.

## 6. Limits of the audit

- **Few runs, correlated segments.** The CI resamples episodes, not runs; with
  1–3 runs per arm, treat it as a lower bound on uncertainty.
- **Cap tolerance.** "At cap" uses ±`--cap_tolerance` steps (default 2) around
  ⌈`d_max`·10⌉ to absorb off-by-one timing between the operator gate and the
  logged `intervening` flag. Widen it if many lengths sit just below the cap.
- **Human operators have no `d_max`.** For humans, B1 reports `released`
  instead of cap/handback, and the clean subset is empty. Use the
  stratified and post-release columns.

## 7. PART C — the quality scores v2

The four scores added from the literature review
([quality_scores_v2.md](quality_scores_v2.md)) get the same treatment,
**before** any of them is trained on:

| score row | source | what to check |
|---|---|---|
| `a_hind (hindsight)` | segments.jsonl if logged with the audit's K and discount; else recomputed from steps.jsonl (μQ, reward, mask per step; pre-v2 logs: sparse reward inferred from the episode outcome) | **window-clean** AUROC. The window of a late takeover contains the success reward, so "all" is inflated by construction |
| `d_progress_post` | same; offline the window ends at the last logged state, online at the true final state | window-clean and difficulty-stratified AUROC |
| `V(onset) (difficulty only)` | μQ at the takeover's first step | a yardstick like the time-only rows: how far does state difficulty alone get? |
| `-sigma_beta (consistency)` | replayed in time order from steps.jsonl with `serl_launcher/aqi/consistency.py` | its **per-tier means** (should rise expert → novice); its success AUROC is secondary, since σβ is an imitation weight, not an outcome predictor |

Runs of the code before 2026-12-22 took `f_peak`, `d_progress` and
`d_progress_post` from the wrong part of the state. The audit recognises them by
the layout in `meta.json` and recomputes the three values from steps.jsonl. For
runs without a step log it leaves them out. Both forms of B keep the recorded
value, because they rate the score that the run used.

Also reported: the correlation of each key score with V(onset) (section
"C2") and per-tier means of V(onset), `a_hind`, `d_progress_post` and σβ.

```bash
# PART C on existing logs, with other window lengths:
./.venv/bin/python examples/quality_signal_audit.py --campaign runs/quality_behavioral_diag --post_release_steps 5 --out /tmp/qa_k5
./.venv/bin/python examples/quality_signal_audit.py --campaign runs/quality_behavioral_diag --post_release_steps 20 --out /tmp/qa_k20
# --no_steps skips steps.jsonl (fast; PART C only from segments.jsonl, no sigma_beta)
```

Reading it:
- **Hindsight / progress arm worth training** (C7b,
  `rq5_quality_score_ext.yaml`) if the **window-clean** AUROC is clearly
  above 0.5 and survives the difficulty stratification. If it is ≈ 0.5
  window-clean, the score only re-labels outcomes: drop the arm (the
  outcome arm `quality-outc` already covers that).
- **Consistency weight worth training** (C8, `rq5_quality_imitation.yaml`)
  if σβ rises from expert to novice. If it does not, it does not measure
  operator skill in this simulator.
- **Difficulty:** a key score whose AUROC falls toward 0.5 within V(onset)
  bins mostly says "the takeover started in an easy state".

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:C4 START -->
### Every run: Critics' score on a healthy critic (one run per tier)

*3 runs, 3 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Critics' score on a healthy critic (one run per tier)](thesis/figures/curves/C4.png)

*Critics' score on a healthy critic (one run per tier) (first machine, original platform; one run per line, so without a band). Mean over the runs. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stop rule not recorded in the run files; asynchronous learner; quality start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps) — set in `examples/campaigns/quality_on_rq4_diag.yaml`, not recorded in this era's run command. Checkpoints are saved every 1 000 learner steps and all of them (no limit in the run command; the trainer keeps up to 100) are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 15 per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| quality (`quality`) | 3 | 72 % | 56 %–89 % | 70 % | – | 58 % | 22 789 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: the stop rule recorded in no run file (no run met it). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| quality (`quality`) | 3 | 0 | > 30 000 | – | ≥ 30 000 | expert > 30 000 (0/1), intermediate > 30 000 (0/1), novice > 30 000 (0/1) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `quality_exp00_s0` | expert | 0 | 89 % | 100 % | `000000000028879` (5 000–18 664) | budget reached, not converged | not converged (> 30 000) | 29 813 | 64 % | 603 | 23 006 | 603 takeovers logged; 134 dropped; by safety_veto 134 |
| `quality_int00_s0` | intermediate | 0 | 56 % | 33 % | `000000100451933` (5 000–18 600) | budget reached, not converged | not converged (> 30 000) | 29 931 | 57 % | 372 | 22 789 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 372 takeovers logged; 108 dropped; by safety_veto 108 |
| `quality_nov00_s0` | novice | 0 | 70 % | 78 % | `100000006540397` (5 000–18 600) | budget reached, not converged | not converged (> 30 000) | 29 842 | 53 % | 240 | 15 328 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 240 takeovers logged; 54 dropped; by safety_veto 54 |

<!-- RUNS:C4 END -->

<!-- RUNS:C5 START -->
### Every run: Behavioural score diagnostic (one run per tier)

*3 runs, 3 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Behavioural score diagnostic (one run per tier)](thesis/figures/curves/C5.png)

*Behavioural score diagnostic (one run per tier) (first machine, original platform; one run per line, so without a band). Mean over the runs. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.64 learner updates per environment step (checkpoint steps are learner steps, not environment steps); quality start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps) — set in `examples/campaigns/quality_behavioral_diag.yaml`, not recorded in this era's run command. Checkpoints are saved every 1 000 learner steps and all of them (no limit in the run command; the trainer keeps up to 100) are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 15 per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| quality (`quality`) | 3 | 81 % | 59 %–93 % | 93 % | – | 52 % | 17 019 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| quality (`quality`) | 3 | 1 | > 30 000 | 27 456–27 456 | ≥ 29 152 | expert > 30 000 (0/1), intermediate 27 456 (1/1), novice > 30 000 (0/1) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `quality_exp00_s0` | expert | 0 | 93 % | 100 % | `000000014979599` (5 000–18 725) | budget reached, not converged | not converged (> 30 000) | 29 997 | 60 % | 580 | 9 343 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 580 takeovers logged; 134 dropped; by safety_veto 134 |
| `quality_int00_s0` | intermediate | 0 | 93 % | 100 % | `000000010496799` (4 000–17 530) | converged at 27 456 (mini-eval) | 27 456 | 27 457 | 51 % | 312 | 17 019 | 312 takeovers logged; 71 dropped; by safety_veto 71 |
| `quality_nov00_s0` | novice | 0 | 59 % | 78 % | `000000000001547` (5 000–18 584) | budget reached, not converged | not converged (> 30 000) | 29 876 | 46 % | 214 | 25 038 | 214 takeovers logged; 41 dropped; by safety_veto 41 |

<!-- RUNS:C5 END -->
