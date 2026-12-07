# Active rate-matched frontier (campaign A) — results & QA log

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Asking: rate sweep:** 108 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: asks 55 % vs operator decides (fixed ensemble) (+13.2 pp, 13/3/2); asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) (+19.1 pp, 9/1/2); asks 55 % vs HIL-SERL (experts and intermediates) (+13.3 pp, 8/1/3). Driven by a single pair (shrinks or reverses without it): asks 10 % vs operator decides (fixed ensemble) (-4.1 pp, 9/7/2); asks 55 % vs HIL-SERL (+8.0 pp, 10/4/4); asks 30 % vs random, as asks 30 % (+4.9 pp, 10/5/3). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 69 of 108 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 35 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Asking: how often the robot asks](figures/curves/D3-a.png)

*Asking: how often the robot asks (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Asking at 30 % against random requests](figures/curves/D3-b.png)

*Asking at 30 % against random requests (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
<!-- RUNS-SUMMARY END -->

Companion to the RQ2–RQ4 logs. This is the **active half** of the thesis: does
timing operator help by the policy's own uncertainty (σ_Q ensemble disagreement)
beat the hand-engineered geometric monitor **at a matched intervention budget**?

- Campaign: `runs/active_ratematch` (108 cells, finished 2026-10-21, no crashes).
- Config: [`examples/campaigns/active_ratematch.yaml`](../../examples/campaigns/active_ratematch.yaml).
- Report: `runs/active_ratematch/report/dependency.md` (logged-baseline, primary),
  `…/dependency_baseline_hilserl.md` (hilserl-baseline), `…/plots/frontier.png`.

---

## 0. Headline

**`active-q55` dominates the SR-vs-cost frontier.** At 42% intervention it reaches
**87.4% autonomous success** — the best of all arms — vs `logged`'s 74.3% at 54%
cost, i.e. **more autonomous success at less human help**, and operator-independent
(ICC 0.01). The paired per-cell test is **significant: +13.2 pp, 13W/3L, sign-p =
0.021**. It **lifts** the weak tiers (intermediate 63.6 → 95.1) rather than leveling.

Two deeper claims are **weaker** (honest): σ_Q's *timing* is only *suggestively*
better than random at matched rate (+4.9 pp, p = 0.30), and no arm significantly
beats the plain `hilserl` baseline on raw SR (though all online-help arms erase
`hilserl`'s operator-dependence).

---

## 1. The question and the confound it fixes

The prior `active_effect` run compared `logged` (~54% intervention) vs `active`
(~9%) and read the SR gap as "trigger quality". That is confounded by **volume**:
6× less help trivially lowers SR for good operators and raises it for bad ones
(level, not lift). The only clean question is **at a matched intervention budget,
does σ_Q-timed help beat engineered-timed help on autonomous SR, and dominate the
SR-vs-cost frontier?**

## 2. New mechanism + code (this session)

- **Quantile trigger** `query_target_rate` (new `AQIConfig` field): request the
  top-`rate` fraction of recent A(s_t) via a running quantile, so the request rate
  is **explicit and scale-free** (robust to σ_Q's drift as the RQ4 ensemble
  converged — a fixed `tau_A` fired at an uncontrolled ~9%). This is why the old
  `active-loud` failed: A(s_t) is z-normalised, so a louder ensemble (`bootstrap_p`)
  **cannot** change the rate, only the ranking.
- **Arm-routable duty cycle** `query_cooldown_steps` / `query_min_on_steps`: the
  realized rate is capped by `min_on/(min_on+cooldown)`, so the quantile only has
  leverage when cooldown is small. `min_on=10` is the floor for the operator to
  react; **cooldown is the rate lever**.
- (Also added this session, parked for later campaigns: an **oracle** quality score
  `quality_score_mode=oracle` for the ceiling study, and a **milder-novice** knob
  `operators.tier_s_exec`. See §9.)

Files touched: `serl_launcher/serl_launcher/aqi/{config.py, query_gate.py}`,
`examples/{train_aqi_rlpd.py, run_campaign.py}`.

## 3. Calibration probe (the "is it worth it" gate)

Offline simulation **cannot** predict the realized rate (it depends on σ_Q's
temporal clustering) and i.i.d. sims mis-estimate it. A worst-case i.i.d. sim showed
the quantile sweep **collapses at the default cooldown=20** (q15/q30/q50 →
0.28/0.31/0.32, indistinguishable) and separates at cooldown=5 — but the absolute
numbers were unreliable. So before committing ~6 days, a **3-hour probe**
(`runs/active_ratematch_probe`, int00, 8k steps) measured the real rates:

| arm | measured intervention rate |
|---|---|
| `active-taua` (tau_A=0.5) | 3.7% |
| `active-q10` (cd=5) | 14.1% |
| `active-q30` (cd=5) | 33.9% |
| `active-q55` (cd=5) | 43.6% |
| `logged` | 59.6% |

Clean separation, no collapse, brackets `logged`. A was then calibrated to
`active-q10/q30/q55 @ cd=5`, `random-q30` at `random_request_rate=0.08` (matched to
q30), `steps_cap=35000`.

## 4. Design

6 arms × 3 tiers × 3 operators × 2 seeds = **108 cells**. RQ4 fixed base
(K=8 critics, M=1 subsample, per-member targets, 5000-step demo warm start,
LR 1.5e-4), cuboid peg, `signal` handback, `quality_cf_diag` on, best-window eval
on the frozen 9-pose ruler.

| arm | timing | role |
|---|---|---|
| `hilserl` | none (plain 2-critic) | floor / baseline |
| `active-q10` | σ_Q quantile, cd=5 | low-rate frontier point |
| `active-q30` | σ_Q quantile, cd=5 | mid-rate point |
| `active-q55` | σ_Q quantile, cd=5 | high-rate point |
| `random-q30` | random, matched to q30 | chance-timing control |
| `logged` | engineered geometric monitor | reference |

## 5. Results

### 5.1 The frontier (autonomous SR vs measured human cost)

Measured intervention rate = operator-controlled steps / all env steps (from
`aqi_logs/*/steps.jsonl`). SR = best-window autonomous SR on the frozen ruler.

| arm | interv. rate | autonomous SR | ICC | SR per interv-pt |
|---|---|---|---|---|
| `hilserl` | 0% | 79.4% | 0.662 | — |
| `active-q10` | 15.9% | 70.2% | 0.000 | 4.42 |
| `random-q30` | 25.7% | 76.3% | 0.000 | 2.97 |
| `active-q30` | 28.5% | 81.3% | 0.421 | 2.85 |
| **`active-q55`** | **41.8%** | **87.4%** | **0.010** | 2.09 |
| `logged` | 53.8% | 74.3% | 0.000 | 1.38 |

Plot: `runs/active_ratematch/report/plots/frontier.png`. The active arms (q30, q55)
sit above-and-left of the `logged` point → active dominates the frontier.

### 5.2 Skill gradient (mean SR per tier — lift vs level)

| arm | expert | intermediate | novice |
|---|---|---|---|
| `hilserl` | 97.5% | 64.2% | 76.5% |
| `active-q10` | 85.8% | 71.0% | 53.7% |
| `active-q30` | 100.0% | 87.0% | 56.8% |
| `active-q55` | 93.2% | 95.1% | 74.1% |
| `random-q30` | 89.5% | 71.6% | 67.9% |
| `logged` | 86.4% | 63.6% | 72.8% |

`active-q55` **lifts** the middle/top without dropping the novice — the thesis's
lift-not-level claim at matched budget.

### 5.3 Operator spread + "operator matters" permutation test

| arm | sigma_op | CV | p(operator matters) |
|---|---|---|---|
| `hilserl` | 0.227 | 0.286 | 0.001 |
| `active-q10` | 0.209 | 0.298 | 0.498 |
| `active-q30` | 0.229 | 0.282 | 0.119 |
| `active-q55` | 0.131 | 0.150 | 0.382 |
| `random-q30` | 0.153 | 0.200 | 0.662 |
| `logged` | 0.134 | 0.181 | 0.610 |

### 5.4 Training effort (converged fraction)

`hilserl` 15/18, `active-q10` 14/18, `active-q30` 8/18, `active-q55` 11/18,
`random-q30` 10/18, `logged` 11/18.

## 6. Paired per-cell tests (shared operator × seed grid)

### vs `logged` (baseline for active-vs-engineered)

| method | W/L/T | mean d | sign-p | rate vs logged |
|---|---|---|---|---|
| `active-q55` | 13/3/2 | **+13.2** | **0.021** | 42% vs 54% |
| `active-q30` | 9/6/3 | +7.0 | 0.607 | 29% vs 54% |
| `random-q30` | 11/5/2 | +2.1 | 0.210 | 26% vs 54% |
| `active-q10` | 9/7/2 | −4.1 | 0.804 | 16% vs 54% |
| `hilserl` | 9/8/1 | +5.1 | 1.000 | 0% vs 54% |

### vs `hilserl` (does any trigger beat no-trigger?)

| method | W/L/T | mean d | sign-p |
|---|---|---|---|
| `active-q55` | 10/4/4 | +8.0 | 0.180 |
| `active-q30` | 9/5/4 | +1.9 | 0.424 |
| `active-q10` | 7/10/1 | −9.3 | 0.629 |
| `random-q30` | 8/9/1 | −3.1 | 1.000 |
| `logged` | 8/9/1 | −5.1 | 1.000 |

### The decisive timing-vs-chance test (matched rate)

**`active-q30` vs `random-q30`: +4.9 pp, 10W/5L/3T, sign-p = 0.302** (rates 28.5%
vs 25.7%). σ_Q times help slightly better than chance, but **not significantly**.

## 7. Verdict (with honest strength ratings)

1. **`active` > `logged` — WELL SUPPORTED.** `active-q55` beats the engineered
   monitor on autonomous SR (+13.2 pp, p=0.021) at lower cost, lifts the weak
   tiers, and is operator-independent. Lead the thesis with this.
2. **σ_Q timing beats chance — WEAK / suggestive.** +4.9 pp, p=0.30 at matched
   rate. Consistent with the `active_validity` audit (σ_Q AUROC ≈ 0.5 vs
   ground-truth trouble). Most of active's win is efficient *volume*, not smart
   *timing*. Report as a transparent near-null.
3. **`logged`/`active` > baseline — on DEPENDENCE, not SR.** No arm significantly
   beats `hilserl` on SR (strong at 79.4%). But `hilserl` is operator-**dependent**
   (ICC 0.662, p=0.001) because demos are per-operator, and **any** online help
   (`logged`, `active-q55`, even `random`) washes that to ICC ≈ 0. Robust, but not
   unique to active.

**Caveats:** `active-q10` is unstable at low help (sigma2_within 0.093, some cells
collapse). `active-q30`'s ICC 0.421 is almost certainly n=9 noise (q10/q55 ≈ 0).
The active-vs-random gap is not perfectly rate-matched. All need **more seeds**
(2→4) to firm up claims 2 and 3.

## 8. Artifacts

| what | path |
|---|---|
| primary report (logged baseline) | `runs/active_ratematch/report/dependency.md` |
| hilserl-baseline report | `runs/active_ratematch/report/dependency_baseline_hilserl.md` |
| logged-baseline backup | `runs/active_ratematch/report/dependency_baseline_logged.md` |
| frontier plot | `runs/active_ratematch/report/plots/frontier.png` |
| standard plots + intervention_rates.csv | `runs/active_ratematch/report/plots/` |
| per-cell eval | `runs/active_ratematch/eval_runs/<cell>/cell.json` |
| per-step logs (rates, σ_Q, gt) | `runs/active_ratematch/aqi_logs/<cell>_actor/steps.jsonl` |
| calibration probe | `runs/active_ratematch_probe/` |
| config | `examples/campaigns/active_ratematch.yaml` |

Reproduce the frontier + paired tests: the script reads `eval_runs/*/cell.json`
(`best_window_sr`) and `aqi_logs/*_actor/steps.jsonl` (`intervening`), pairs by
operator × seed, and writes `report/plots/frontier.png`.

## 9. Next steps + parked campaigns

- **+2-seed extension** of `active-q55`/`active-q30`/`random-q30`/`logged` to settle
  the timing (claim 2) and baseline (claim 3) tests — cheapest high-value follow-up.
- **C `aqi_oracle_quality.yaml`** — the natural next headline: does *selecting which
  corrections to keep* (the simulator-ground-truth quality ceiling) add to *when to
  ask*? Directly addresses why timing alone was only suggestive.
- Parked configs (all calibrated, `--plan`/`--dry_run` verified, not launched):
  `active_trigger_loudness.yaml` (B, σ_Q ranking at matched rate),
  `aqi_oracle_quality.yaml` (C, quality ceiling),
  `active_mild_novice.yaml` (D, weak-but-informative novice),
  `active_demos_sweep.yaml` (E, demo robustness).

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:D3 START -->
### Every run: Asking: rate sweep

*108 runs, 108 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 35 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.62 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active-q10, active-q30, active-q55, logged, random-q30 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 10 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 10 (range 9–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| operator decides (fixed ensemble) (`logged`) | 18 | 74 % | 30 %–100 % | 86 % | 15 % | 54 % | 19 988 |
| asks 10 % (`active-q10`) | 18 | 70 % | 4 %–100 % | 75 % | 30 % | 16 % | 21 180 |
| asks 30 % (`active-q30`) | 18 | 81 % | 11 %–100 % | 86 % | 0 % | 29 % | 18 736 |
| asks 55 % (`active-q55`) | 18 | 87 % | 30 %–100 % | 90 % | 4 % | 42 % | 19 052 |
| HIL-SERL (`hilserl`) | 18 | 79 % | 0 %–100 % | 87 % | 7 % | 52 % | 17 746 |
| random, as asks 30 % (`random-q30`) | 18 | 76 % | 11 %–100 % | 90 % | 22 % | 26 % | 25 371 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| asks 10 % vs operator decides (fixed ensemble) | 18 | 9 / 7 / 2 | -4.1 pp | 0.804 | 0.968 | +0.0 pp (dropped int01 s0: -74.1 pp) | driven by one pair: without it the difference shrinks or reverses |
| asks 30 % vs operator decides (fixed ensemble) | 18 | 9 / 6 / 3 | +7.0 pp | 0.607 | 0.367 | +11.1 pp (dropped nov02 s1: -63.0 pp) | within noise: smaller than the seed-to-seed spread |
| asks 55 % vs operator decides (fixed ensemble) | 18 | 13 / 3 / 2 | +13.2 pp | 0.021 | 0.030 | +17.4 pp (dropped nov00 s1: -59.3 pp) | consistent: holds pair by pair and without the most extreme pair |
| asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) | 12 | 9 / 1 / 2 | +19.1 pp | 0.021 | 0.008 | +16.5 pp (dropped int01 s1: +48.1 pp) | consistent: holds pair by pair and without the most extreme pair |
| asks 55 % vs HIL-SERL (experts and intermediates) | 12 | 8 / 1 / 3 | +13.3 pp | 0.039 | 0.078 | +6.1 pp (dropped int00 s0: +92.6 pp) | consistent: holds pair by pair and without the most extreme pair |
| random, as asks 30 % vs operator decides (fixed ensemble) | 18 | 11 / 5 / 2 | +2.1 pp | 0.210 | 0.381 | +6.8 pp (dropped int01 s0: -77.8 pp) | no difference: under 3 pp on average |
| HIL-SERL vs operator decides (fixed ensemble) | 18 | 9 / 8 / 1 | +5.1 pp | 1.000 | 0.278 | +9.2 pp (dropped int00 s0: -63.0 pp) | within noise: smaller than the seed-to-seed spread |
| asks 55 % vs HIL-SERL | 18 | 10 / 4 / 4 | +8.0 pp | 0.180 | 0.184 | +3.1 pp (dropped int00 s0: +92.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| asks 30 % vs random, as asks 30 % | 18 | 10 / 5 / 3 | +4.9 pp | 0.302 | 0.497 | +0.7 pp (dropped int01 s0: +77.8 pp) | driven by one pair: without it the difference shrinks or reverses |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| asks 10 % vs operator decides (fixed ensemble) | exp00 s0: 100/93, exp00 s1: 70/67, exp01 s0: 100/96, exp01 s1: 48/100, exp02 s0: 96/63, exp02 s1: 100/100, int00 s0: 81/63, int00 s1: 100/70, int01 s0: 15/89, int01 s1: 63/48, int02 s0: 70/48, int02 s1: 96/63, nov00 s0: 30/85, nov00 s1: 74/89, nov01 s0: 4/30, nov01 s1: 93/93, nov02 s0: 63/67, nov02 s1: 59/74 |
| asks 30 % vs operator decides (fixed ensemble) | exp00 s0: 100/93, exp00 s1: 100/67, exp01 s0: 100/96, exp01 s1: 100/100, exp02 s0: 100/63, exp02 s1: 100/100, int00 s0: 96/63, int00 s1: 37/70, int01 s0: 89/89, int01 s1: 100/48, int02 s0: 100/48, int02 s1: 100/63, nov00 s0: 44/85, nov00 s1: 81/89, nov01 s0: 70/30, nov01 s1: 70/93, nov02 s0: 63/67, nov02 s1: 11/74 |
| asks 55 % vs operator decides (fixed ensemble) | exp00 s0: 100/93, exp00 s1: 59/67, exp01 s0: 100/96, exp01 s1: 100/100, exp02 s0: 100/63, exp02 s1: 100/100, int00 s0: 93/63, int00 s1: 96/70, int01 s0: 100/89, int01 s1: 96/48, int02 s0: 89/48, int02 s1: 96/63, nov00 s0: 93/85, nov00 s1: 30/89, nov01 s0: 78/30, nov01 s1: 78/93, nov02 s0: 74/67, nov02 s1: 93/74 |
| asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) | exp00 s0: 100/93, exp00 s1: 59/67, exp01 s0: 100/96, exp01 s1: 100/100, exp02 s0: 100/63, exp02 s1: 100/100, int00 s0: 93/63, int00 s1: 96/70, int01 s0: 100/89, int01 s1: 96/48, int02 s0: 89/48, int02 s1: 96/63 |
| asks 55 % vs HIL-SERL (experts and intermediates) | exp00 s0: 100/100, exp00 s1: 59/100, exp01 s0: 100/93, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/93, int00 s0: 93/0, int00 s1: 96/56, int01 s0: 100/81, int01 s1: 96/74, int02 s0: 89/85, int02 s1: 96/89 |
| random, as asks 30 % vs operator decides (fixed ensemble) | exp00 s0: 100/93, exp00 s1: 96/67, exp01 s0: 100/96, exp01 s1: 63/100, exp02 s0: 78/63, exp02 s1: 100/100, int00 s0: 70/63, int00 s1: 89/70, int01 s0: 11/89, int01 s1: 85/48, int02 s0: 78/48, int02 s1: 96/63, nov00 s0: 81/85, nov00 s1: 41/89, nov01 s0: 52/30, nov01 s1: 93/93, nov02 s0: 74/67, nov02 s1: 67/74 |
| HIL-SERL vs operator decides (fixed ensemble) | exp00 s0: 100/93, exp00 s1: 100/67, exp01 s0: 93/96, exp01 s1: 100/100, exp02 s0: 100/63, exp02 s1: 93/100, int00 s0: 0/63, int00 s1: 56/70, int01 s0: 81/89, int01 s1: 74/48, int02 s0: 85/48, int02 s1: 89/63, nov00 s0: 74/85, nov00 s1: 63/89, nov01 s0: 59/30, nov01 s1: 78/93, nov02 s0: 89/67, nov02 s1: 96/74 |
| asks 55 % vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 59/100, exp01 s0: 100/93, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/93, int00 s0: 93/0, int00 s1: 96/56, int01 s0: 100/81, int01 s1: 96/74, int02 s0: 89/85, int02 s1: 96/89, nov00 s0: 93/74, nov00 s1: 30/63, nov01 s0: 78/59, nov01 s1: 78/78, nov02 s0: 74/89, nov02 s1: 93/96 |
| asks 30 % vs random, as asks 30 % | exp00 s0: 100/100, exp00 s1: 100/96, exp01 s0: 100/100, exp01 s1: 100/63, exp02 s0: 100/78, exp02 s1: 100/100, int00 s0: 96/70, int00 s1: 37/89, int01 s0: 89/11, int01 s1: 100/85, int02 s0: 100/78, int02 s1: 100/96, nov00 s0: 44/81, nov00 s1: 81/41, nov01 s0: 70/52, nov01 s1: 70/93, nov02 s0: 63/74, nov02 s1: 11/67 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| operator decides (fixed ensemble) (`logged`) | 18 | 11 | 29 651 | 18 418–34 709 | ≥ 29 921 | expert > 34 854 (3/6), intermediate 28 363 (4/6), novice 28 655 (4/6) |
| asks 10 % (`active-q10`) | 18 | 14 | 29 754 | 19 407–33 669 | ≥ 29 845 | expert 28 649 (5/6), intermediate 28 788 (5/6), novice 32 576 (4/6) |
| asks 30 % (`active-q30`) | 18 | 8 | > 35 000 | 20 347–33 878 | ≥ 31 284 | expert > 35 000 (0/6), intermediate 25 786 (5/6), novice > 34 439 (3/6) |
| asks 55 % (`active-q55`) | 18 | 11 | 32 266 | 23 939–34 611 | ≥ 31 514 | expert > 35 000 (0/6), intermediate 28 842 (6/6), novice 30 834 (5/6) |
| HIL-SERL (`hilserl`) | 18 | 15 | 29 190 | 20 085–31 566 | ≥ 28 621 | expert 28 484 (6/6), intermediate 30 156 (4/6), novice 31 125 (5/6) |
| random, as asks 30 % (`random-q30`) | 18 | 10 | 34 379 | 23 033–34 784 | ≥ 32 488 | expert > 35 000 (0/6), intermediate 34 379 (4/6), novice 28 795 (6/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| asks 10 % vs operator decides (fixed ensemble) | 18 | 6 / 8 / 4 | 4 / 7 | +76 | 0.791 | 1.000 | +849, p 1.000 (dropped nov00 s0: −13 065) | not distinguishable |
| asks 30 % vs operator decides (fixed ensemble) | 18 | 5 / 9 / 4 | 10 / 7 | −1 363 | 0.424 | 0.358 | −750, p 0.581 (dropped exp00 s1: −11 788) | not distinguishable |
| asks 55 % vs operator decides (fixed ensemble) | 18 | 5 / 10 / 3 | 7 / 7 | −1 593 | 0.302 | 0.169 | −993, p 0.424 (dropped exp00 s1: −11 788) | not distinguishable |
| asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) | 12 | 2 / 7 / 3 | 6 / 5 | −1 477 | 0.180 | 0.250 | −540, p 0.289 (dropped exp00 s1: −11 788) | suggestive, not significant |
| asks 55 % vs HIL-SERL (experts and intermediates) | 12 | 3 / 8 / 1 | 6 / 2 | −4 049 | 0.227 | 0.147 | −3 251, p 0.344 (dropped exp00 s0: −12 825) | not distinguishable |
| random, as asks 30 % vs operator decides (fixed ensemble) | 18 | 4 / 10 / 4 | 8 / 7 | −2 567 | 0.180 | 0.058 | −2 025, p 0.267 (dropped exp00 s1: −11 788) | suggestive, not significant |
| HIL-SERL vs operator decides (fixed ensemble) | 18 | 9 / 8 / 1 | 3 / 7 | +1 300 | 1.000 | 0.378 | +622, p 1.000 (dropped exp00 s0: +12 825) | not distinguishable |
| asks 55 % vs HIL-SERL | 18 | 6 / 10 / 2 | 7 / 3 | −2 892 | 0.454 | 0.083 | −2 308, p 0.607 (dropped exp00 s0: −12 825) | not distinguishable |
| asks 30 % vs random, as asks 30 % | 18 | 6 / 6 / 6 | 10 / 8 | +1 204 | 1.000 | 0.424 | +1 979, p 1.000 (dropped nov02 s0: −11 967) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_exp00_s0` | expert | 0 | 93 % | 100 % | `2386689799` (13 000–21 456) | budget reached, not converged | not converged (> 35 000) | 34 863 | 62 % | 660 | 20 685 | 660 takeovers logged; 533 flagged by the filters but kept (this mode only logs them); by outcome_filter 355, safety_veto 178 |
| `logged_exp00_s1` | expert | 1 | 67 % | 100 % | `0200076099` (8 000–16 050) | converged at 23 212 (mini-eval) | 23 212 | 23 213 | 60 % | 442 | 4 964 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 442 takeovers logged; 357 flagged by the filters but kept (this mode only logs them); by outcome_filter 255, safety_veto 102 |
| `logged_exp01_s0` | expert | 0 | 96 % | 100 % | `0406839989` (10 000–18 380) | converged at 27 992 (mini-eval) | 27 992 | 27 993 | 64 % | 556 | 11 390 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 556 takeovers logged; 393 flagged by the filters but kept (this mode only logs them); by outcome_filter 253, safety_veto 140 |
| `logged_exp01_s1` | expert | 1 | 100 % | 100 % | `0045699999` (13 000–21 503) | budget reached, not converged | not converged (> 35 000) | 34 999 | 60 % | 715 | 21 890 | 715 takeovers logged; 482 flagged by the filters but kept (this mode only logs them); by outcome_filter 332, safety_veto 150 |
| `logged_exp02_s0` | expert | 0 | 63 % | 89 % | `0123642098` (13 000–21 364) | budget reached, not converged | not converged (> 35 000) | 34 971 | 60 % | 643 | 21 353 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 643 takeovers logged; 473 flagged by the filters but kept (this mode only logs them); by outcome_filter 334, safety_veto 139 |
| `logged_exp02_s1` | expert | 1 | 100 % | 100 % | `8989999999` (13 000–21 430) | converged at 34 709 (mini-eval) | 34 709 | 34 710 | 58 % | 674 | 12 764 | 674 takeovers logged; 420 flagged by the filters but kept (this mode only logs them); by outcome_filter 267, safety_veto 153 |
| `logged_int00_s0` | intermediate | 0 | 63 % | 89 % | `0000000188` (7 000–15 774) | converged at 23 326 (mini-eval) | 23 326 | 23 327 | 51 % | 267 | 20 151 | 267 takeovers logged; 221 flagged by the filters but kept (this mode only logs them); by outcome_filter 158, safety_veto 63 |
| `logged_int00_s1` | intermediate | 1 | 70 % | 100 % | `0003059289` (9 000–17 194) | converged at 26 251 (mini-eval) | 26 251 | 26 252 | 51 % | 305 | 20 689 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 305 takeovers logged; 273 flagged by the filters but kept (this mode only logs them); by outcome_filter 202, safety_veto 71 |
| `logged_int01_s0` | intermediate | 0 | 89 % | 89 % | `0134257798` (13 000–21 300) | budget reached, not converged | not converged (> 35 000) | 34 992 | 58 % | 439 | 733 | 439 takeovers logged; 392 flagged by the filters but kept (this mode only logs them); by outcome_filter 273, safety_veto 119 |
| `logged_int01_s1` | intermediate | 1 | 48 % | 100 % | `0000412409` (10 000–18 948) | converged at 30 039 (mini-eval) | 30 039 | 30 040 | 53 % | 343 | 15 530 | best window and last checkpoint differ by 52 pp; 343 takeovers logged; 330 flagged by the filters but kept (this mode only logs them); by outcome_filter 250, safety_veto 80 |
| `logged_int02_s0` | intermediate | 0 | 48 % | 44 % | `0000003544` (13 000–21 245) | budget reached, not converged | not converged (> 35 000) | 34 929 | 57 % | 430 | 23 191 | 430 takeovers logged; 409 flagged by the filters but kept (this mode only logs them); by outcome_filter 299, safety_veto 110 |
| `logged_int02_s1` | intermediate | 1 | 63 % | 100 % | `0000006359` (9 000–17 360) | converged at 26 687 (mini-eval) | 26 687 | 26 688 | 54 % | 316 | 21 238 | best window and last checkpoint differ by 37 pp; 316 takeovers logged; 286 flagged by the filters but kept (this mode only logs them); by outcome_filter 203, safety_veto 83 |
| `logged_nov00_s0` | novice | 0 | 85 % | 78 % | `0000001887` (5 000–13 470) | converged at 18 418 (mini-eval) | 18 418 | 18 419 | 42 % | 122 | 13 663 | 122 takeovers logged; 115 flagged by the filters but kept (this mode only logs them); by outcome_filter 97, safety_veto 18 |
| `logged_nov00_s1` | novice | 1 | 89 % | 100 % | `0100064699` (10 000–18 480) | converged at 29 263 (mini-eval) | 29 263 | 29 264 | 45 % | 200 | 10 824 | 200 takeovers logged; 195 flagged by the filters but kept (this mode only logs them); by outcome_filter 147, safety_veto 48 |
| `logged_nov01_s0` | novice | 0 | 30 % | 33 % | `0000021323` (13 000–21 080) | budget reached, not converged | not converged (> 35 000) | 34 705 | 46 % | 246 | 32 004 | 246 takeovers logged; 241 flagged by the filters but kept (this mode only logs them); by safety_veto 32, outcome_filter 209 |
| `logged_nov01_s1` | novice | 1 | 93 % | 78 % | `0010202997` (10 000–18 064) | converged at 28 047 (mini-eval) | 28 047 | 28 048 | 47 % | 196 | 19 826 | 196 takeovers logged; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 159, safety_veto 33 |
| `logged_nov02_s0` | novice | 0 | 67 % | 44 % | `0000004684` (8 000–16 908) | converged at 25 633 (mini-eval) | 25 633 | 25 634 | 53 % | 205 | 19 024 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 205 takeovers logged; 202 flagged by the filters but kept (this mode only logs them); by outcome_filter 171, safety_veto 31 |
| `logged_nov02_s1` | novice | 1 | 74 % | 100 % | `0003008569` (13 000–21 157) | budget reached, not converged | not converged (> 35 000) | 34 942 | 49 % | 269 | 25 235 | 269 takeovers logged; 266 flagged by the filters but kept (this mode only logs them); by outcome_filter 212, safety_veto 54 |
| `active-q10_exp00_s0` | expert | 0 | 100 % | 100 % | `0007999999` (10 000–18 013) | converged at 28 377 (mini-eval) | 28 377 | 28 378 | 25 % | 476 | 14 788 | 476 takeovers logged; 98 % requested; 255 flagged by the filters but kept (this mode only logs them); by outcome_filter 200, safety_veto 55 |
| `active-q10_exp00_s1` | expert | 1 | 70 % | 100 % | `0200622199` (9 000–17 365) | converged at 26 819 (mini-eval) | 26 819 | 26 820 | 26 % | 394 | 24 578 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 394 takeovers logged; 97 % requested; 317 flagged by the filters but kept (this mode only logs them); by outcome_filter 257, safety_veto 60 |
| `active-q10_exp01_s0` | expert | 0 | 100 % | 100 % | `0211977999` (11 000–19 266) | converged at 31 178 (mini-eval) | 31 178 | 31 179 | 25 % | 457 | 20 268 | 457 takeovers logged; 97 % requested; 301 flagged by the filters but kept (this mode only logs them); by outcome_filter 225, safety_veto 76 |
| `active-q10_exp01_s1` | expert | 1 | 48 % | 22 % | `5000112742` (13 000–21 013) | budget reached, not converged | not converged (> 35 000) | 34 785 | 23 % | 463 | 22 475 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 463 takeovers logged; 97 % requested; 377 flagged by the filters but kept (this mode only logs them); by outcome_filter 302, safety_veto 75 |
| `active-q10_exp02_s0` | expert | 0 | 96 % | 100 % | `0000061899` (7 000–15 900) | converged at 23 872 (mini-eval) | 23 872 | 23 873 | 25 % | 355 | 13 876 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 355 takeovers logged; 96 % requested; 203 flagged by the filters but kept (this mode only logs them); by outcome_filter 145, safety_veto 58 |
| `active-q10_exp02_s1` | expert | 1 | 100 % | 100 % | `0006799999` (10 000–18 409) | converged at 28 921 (mini-eval) | 28 921 | 28 922 | 23 % | 462 | 17 674 | 462 takeovers logged; 94 % requested; 223 flagged by the filters but kept (this mode only logs them); by outcome_filter 175, safety_veto 48 |
| `active-q10_int00_s0` | intermediate | 0 | 81 % | 67 % | `0000306796` (10 000–18 089) | converged at 29 205 (mini-eval) | 29 205 | 29 206 | 14 % | 214 | 21 618 | 214 takeovers logged; 84 % requested; 195 flagged by the filters but kept (this mode only logs them); by outcome_filter 169, safety_veto 26 |
| `active-q10_int00_s1` | intermediate | 1 | 100 % | 100 % | `0001197999` (12 000–20 350) | converged at 33 647 (mini-eval) | 33 647 | 33 648 | 18 % | 345 | 24 189 | 345 takeovers logged; 84 % requested; 267 flagged by the filters but kept (this mode only logs them); by safety_veto 40, outcome_filter 227 |
| `active-q10_int01_s0` | intermediate | 0 | 15 % | 22 % | `0000000202` (12 000–20 655) | budget reached, not converged | not converged (> 35 000) | 34 825 | 18 % | 326 | 23 304 | 326 takeovers logged; 90 % requested; 315 flagged by the filters but kept (this mode only logs them); by outcome_filter 290, safety_veto 25 |
| `active-q10_int01_s1` | intermediate | 1 | 63 % | 89 % | `0000000098` (6 000–14 028) | converged at 19 407 (mini-eval) | 19 407 | 19 408 | 18 % | 184 | 19 099 | 184 takeovers logged; 86 % requested; 162 flagged by the filters but kept (this mode only logs them); by outcome_filter 134, safety_veto 28 |
| `active-q10_int02_s0` | intermediate | 0 | 70 % | 100 % | `0000038199` (9 000–17 025) | converged at 26 745 (mini-eval) | 26 745 | 26 746 | 15 % | 217 | 20 743 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 217 takeovers logged; 83 % requested; 178 flagged by the filters but kept (this mode only logs them); by outcome_filter 155, safety_veto 23 |
| `active-q10_int02_s1` | intermediate | 1 | 96 % | 89 % | `0000238998` (9 000–17 869) | converged at 28 371 (mini-eval) | 28 371 | 28 372 | 16 % | 224 | 19 419 | 224 takeovers logged; 82 % requested; 194 flagged by the filters but kept (this mode only logs them); by safety_veto 28, outcome_filter 166 |
| `active-q10_nov00_s0` | novice | 0 | 30 % | 33 % | `0000000143` (11 000–19 290) | converged at 31 483 (mini-eval) | 31 483 | 31 484 | 5 % | 83 | 27 929 | 83 takeovers logged; 24 % requested; 83 flagged by the filters but kept (this mode only logs them); by outcome_filter 75, safety_veto 8 |
| `active-q10_nov00_s1` | novice | 1 | 74 % | 100 % | `0421029299` (12 000–20 090) | converged at 33 669 (mini-eval) | 33 669 | 33 670 | 11 % | 115 | 17 623 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 115 takeovers logged; 49 % requested; 110 flagged by the filters but kept (this mode only logs them); by outcome_filter 77, safety_veto 33 |
| `active-q10_nov01_s0` | novice | 0 | 4 % | 0 % | `0010000000` (12 000–20 373) | budget reached, not converged | not converged (> 35 000) | 34 719 | 5 % | 82 | 28 719 | 82 takeovers logged; 33 % requested; 82 flagged by the filters but kept (this mode only logs them); by outcome_filter 75, safety_veto 7 |
| `active-q10_nov01_s1` | novice | 1 | 93 % | 100 % | `0101019889` (10 000–18 710) | converged at 30 303 (mini-eval) | 30 303 | 30 304 | 8 % | 74 | 16 899 | 74 takeovers logged; 53 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 42, safety_veto 28 |
| `active-q10_nov02_s0` | novice | 0 | 63 % | 89 % | `0000001278` (8 000–16 132) | converged at 25 210 (mini-eval) | 25 210 | 25 211 | 6 % | 62 | 22 273 | 62 takeovers logged; 34 % requested; 59 flagged by the filters but kept (this mode only logs them); by outcome_filter 47, safety_veto 12 |
| `active-q10_nov02_s1` | novice | 1 | 59 % | 44 % | `0100006644` (12 000–20 510) | budget reached, not converged | not converged (> 35 000) | 34 965 | 5 % | 86 | 21 676 | 86 takeovers logged; 30 % requested; 84 flagged by the filters but kept (this mode only logs them); by outcome_filter 72, safety_veto 12 |
| `active-q30_exp00_s0` | expert | 0 | 100 % | 100 % | `5999999999` (13 000–21 451) | budget reached, not converged | not converged (> 35 000) | 34 978 | 47 % | 872 | 15 476 | 872 takeovers logged; 97 % requested; 436 flagged by the filters but kept (this mode only logs them); by outcome_filter 334, safety_veto 102 |
| `active-q30_exp00_s1` | expert | 1 | 100 % | 100 % | `6999999999` (13 000–21 580) | budget reached, not converged | not converged (> 35 000) | 34 911 | 45 % | 845 | 13 785 | 845 takeovers logged; 93 % requested; 330 flagged by the filters but kept (this mode only logs them); by safety_veto 103, outcome_filter 227 |
| `active-q30_exp01_s0` | expert | 0 | 100 % | 100 % | `9999999999` (13 000–21 444) | budget reached, not converged | not converged (> 35 000) | 34 995 | 47 % | 884 | 14 172 | 884 takeovers logged; 97 % requested; 391 flagged by the filters but kept (this mode only logs them); by outcome_filter 277, safety_veto 114 |
| `active-q30_exp01_s1` | expert | 1 | 100 % | 100 % | `8999999999` (13 000–21 550) | budget reached, not converged | not converged (> 35 000) | 34 962 | 46 % | 851 | 14 557 | 851 takeovers logged; 97 % requested; 397 flagged by the filters but kept (this mode only logs them); by safety_veto 115, outcome_filter 282 |
| `active-q30_exp02_s0` | expert | 0 | 100 % | 100 % | `7919999999` (13 000–21 410) | budget reached, not converged | not converged (> 35 000) | 34 778 | 46 % | 830 | 13 857 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 830 takeovers logged; 97 % requested; 396 flagged by the filters but kept (this mode only logs them); by outcome_filter 275, safety_veto 121 |
| `active-q30_exp02_s1` | expert | 1 | 100 % | 100 % | `0168889999` (13 000–21 556) | budget reached, not converged | not converged (> 35 000) | 34 970 | 48 % | 859 | 18 994 | 859 takeovers logged; 98 % requested; 629 flagged by the filters but kept (this mode only logs them); by outcome_filter 517, safety_veto 112 |
| `active-q30_int00_s0` | intermediate | 0 | 96 % | 100 % | `0000045899` (8 000–16 665) | converged at 25 510 (mini-eval) | 25 510 | 25 511 | 30 % | 303 | 17 793 | 303 takeovers logged; 88 % requested; 238 flagged by the filters but kept (this mode only logs them); by outcome_filter 199, safety_veto 39 |
| `active-q30_int00_s1` | intermediate | 1 | 37 % | 0 % | `0030206400` (13 000–21 049) | budget reached, not converged | not converged (> 35 000) | 34 918 | 32 % | 467 | 26 571 | best window and last checkpoint differ by 37 pp; falls back after learning (2 checkpoints at least 4 poses below the best so far); 467 takeovers logged; 90 % requested; 449 flagged by the filters but kept (this mode only logs them); by outcome_filter 404, safety_veto 45 |
| `active-q30_int01_s0` | intermediate | 0 | 89 % | 100 % | `0000777699` (7 000–15 887) | converged at 23 646 (mini-eval) | 23 646 | 23 647 | 34 % | 306 | 13 926 | 306 takeovers logged; 92 % requested; 213 flagged by the filters but kept (this mode only logs them); by outcome_filter 174, safety_veto 39 |
| `active-q30_int01_s1` | intermediate | 1 | 100 % | 100 % | `2001479999` (10 000–18 769) | converged at 29 722 (mini-eval) | 29 722 | 29 723 | 33 % | 382 | 20 839 | 382 takeovers logged; 92 % requested; 297 flagged by the filters but kept (this mode only logs them); by safety_veto 54, outcome_filter 243 |
| `active-q30_int02_s0` | intermediate | 0 | 100 % | 100 % | `0011623999` (8 000–16 117) | converged at 24 341 (mini-eval) | 24 341 | 24 342 | 30 % | 262 | 18 478 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 262 takeovers logged; 85 % requested; 231 flagged by the filters but kept (this mode only logs them); by outcome_filter 187, safety_veto 44 |
| `active-q30_int02_s1` | intermediate | 1 | 100 % | 100 % | `0000068999` (9 000–17 024) | converged at 26 062 (mini-eval) | 26 062 | 26 063 | 29 % | 292 | 21 025 | 292 takeovers logged; 85 % requested; 236 flagged by the filters but kept (this mode only logs them); by outcome_filter 206, safety_veto 30 |
| `active-q30_nov00_s0` | novice | 0 | 44 % | 78 % | `0000000237` (5 000–14 000) | converged at 20 347 (mini-eval) | 20 347 | 20 348 | 9 % | 52 | 12 581 | best window and last checkpoint differ by 33 pp; 52 takeovers logged; 29 % requested; 45 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 4 |
| `active-q30_nov00_s1` | novice | 1 | 81 % | 100 % | `0000005499` (12 000–20 239) | converged at 33 878 (mini-eval) | 33 878 | 33 879 | 9 % | 79 | 28 385 | 79 takeovers logged; 52 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 53, safety_veto 17 |
| `active-q30_nov01_s0` | novice | 0 | 70 % | 78 % | `0000010397` (10 000–18 095) | converged at 29 607 (mini-eval) | 29 607 | 29 608 | 7 % | 61 | 23 908 | 61 takeovers logged; 46 % requested; 57 flagged by the filters but kept (this mode only logs them); by outcome_filter 48, safety_veto 9 |
| `active-q30_nov01_s1` | novice | 1 | 70 % | 89 % | `0000005928` (12 000–20 634) | budget reached, not converged | not converged (> 35 000) | 34 707 | 10 % | 89 | 21 095 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 89 takeovers logged; 46 % requested; 87 flagged by the filters but kept (this mode only logs them); by outcome_filter 64, safety_veto 23 |
| `active-q30_nov02_s0` | novice | 0 | 63 % | 100 % | `0001021269` (12 000–20 448) | budget reached, not converged | not converged (> 35 000) | 34 824 | 7 % | 77 | 30 225 | best window and last checkpoint differ by 37 pp; 77 takeovers logged; 51 % requested; 73 flagged by the filters but kept (this mode only logs them); by outcome_filter 64, safety_veto 9 |
| `active-q30_nov02_s1` | novice | 1 | 11 % | 0 % | `0300100000` (12 000–20 545) | budget reached, not converged | not converged (> 35 000) | 34 943 | 6 % | 66 | 21 443 | 66 takeovers logged; 44 % requested; 66 flagged by the filters but kept (this mode only logs them); by outcome_filter 55, safety_veto 11 |
| `active-q55_exp00_s0` | expert | 0 | 100 % | 100 % | `5879899999` (13 000–21 707) | budget reached, not converged | not converged (> 35 000) | 34 789 | 63 % | 960 | 10 371 | 960 takeovers logged; 98 % requested; 527 flagged by the filters but kept (this mode only logs them); by outcome_filter 381, safety_veto 146 |
| `active-q55_exp00_s1` | expert | 1 | 59 % | 22 % | `0817700302` (13 000–21 750) | budget reached, not converged | not converged (> 35 000) | 34 703 | 65 % | 909 | 13 947 | best window and last checkpoint differ by 37 pp; falls back after learning (6 checkpoints at least 4 poses below the best so far); 909 takeovers logged; 99 % requested; 793 flagged by the filters but kept (this mode only logs them); by safety_veto 112, outcome_filter 681 |
| `active-q55_exp01_s0` | expert | 0 | 100 % | 100 % | `8999999999` (13 000–21 789) | budget reached, not converged | not converged (> 35 000) | 34 982 | 63 % | 926 | 10 444 | 926 takeovers logged; 96 % requested; 409 flagged by the filters but kept (this mode only logs them); by outcome_filter 268, safety_veto 141 |
| `active-q55_exp01_s1` | expert | 1 | 100 % | 100 % | `6899999999` (13 000–21 845) | budget reached, not converged | not converged (> 35 000) | 35 000 | 63 % | 933 | 11 259 | 933 takeovers logged; 97 % requested; 527 flagged by the filters but kept (this mode only logs them); by outcome_filter 369, safety_veto 158 |
| `active-q55_exp02_s0` | expert | 0 | 100 % | 100 % | `6798999989` (13 000–21 698) | budget reached, not converged | not converged (> 35 000) | 34 954 | 63 % | 942 | 15 404 | 942 takeovers logged; 96 % requested; 535 flagged by the filters but kept (this mode only logs them); by outcome_filter 402, safety_veto 133 |
| `active-q55_exp02_s1` | expert | 1 | 100 % | 100 % | `7869999999` (13 000–21 845) | budget reached, not converged | not converged (> 35 000) | 34 708 | 65 % | 948 | 10 280 | 948 takeovers logged; 98 % requested; 584 flagged by the filters but kept (this mode only logs them); by outcome_filter 417, safety_veto 167 |
| `active-q55_int00_s0` | intermediate | 0 | 93 % | 100 % | `0000002889` (9 000–17 855) | converged at 27 647 (mini-eval) | 27 647 | 27 648 | 49 % | 390 | 19 052 | 390 takeovers logged; 92 % requested; 343 flagged by the filters but kept (this mode only logs them); by outcome_filter 279, safety_veto 64 |
| `active-q55_int00_s1` | intermediate | 1 | 96 % | 100 % | `0000208899` (10 000–18 605) | converged at 29 012 (mini-eval) | 29 012 | 29 013 | 47 % | 392 | 22 429 | 392 takeovers logged; 91 % requested; 327 flagged by the filters but kept (this mode only logs them); by outcome_filter 252, safety_veto 75 |
| `active-q55_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000807999` (8 000–16 179) | converged at 23 939 (mini-eval) | 23 939 | 23 940 | 50 % | 361 | 19 052 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 361 takeovers logged; 93 % requested; 283 flagged by the filters but kept (this mode only logs them); by outcome_filter 232, safety_veto 51 |
| `active-q55_int01_s1` | intermediate | 1 | 96 % | 100 % | `0401779899` (13 000–21 214) | converged at 34 611 (mini-eval) | 34 611 | 34 612 | 50 % | 498 | 21 070 | 498 takeovers logged; 92 % requested; 395 flagged by the filters but kept (this mode only logs them); by outcome_filter 296, safety_veto 99 |
| `active-q55_int02_s0` | intermediate | 0 | 89 % | 100 % | `0044784699` (11 000–19 393) | converged at 31 057 (mini-eval) | 31 057 | 31 058 | 47 % | 403 | 21 679 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 403 takeovers logged; 90 % requested; 351 flagged by the filters but kept (this mode only logs them); by outcome_filter 268, safety_veto 83 |
| `active-q55_int02_s1` | intermediate | 1 | 96 % | 100 % | `0100526989` (10 000–18 600) | converged at 28 673 (mini-eval) | 28 673 | 28 674 | 47 % | 389 | 18 065 | 389 takeovers logged; 89 % requested; 335 flagged by the filters but kept (this mode only logs them); by outcome_filter 272, safety_veto 63 |
| `active-q55_nov00_s0` | novice | 0 | 93 % | 100 % | `0000011889` (9 000–17 001) | converged at 26 586 (mini-eval) | 26 586 | 26 587 | 13 % | 79 | 22 859 | 79 takeovers logged; 58 % requested; 77 flagged by the filters but kept (this mode only logs them); by outcome_filter 62, safety_veto 15 |
| `active-q55_nov00_s1` | novice | 1 | 30 % | 11 % | `0013104131` (12 000–20 806) | budget reached, not converged | not converged (> 35 000) | 34 870 | 18 % | 123 | 17 436 | 123 takeovers logged; 62 % requested; 122 flagged by the filters but kept (this mode only logs them); by outcome_filter 69, safety_veto 53 |
| `active-q55_nov01_s0` | novice | 0 | 78 % | 100 % | `1000006489` (11 000–19 480) | converged at 32 443 (mini-eval) | 32 443 | 32 444 | 11 % | 76 | 22 226 | 76 takeovers logged; 53 % requested; 72 flagged by the filters but kept (this mode only logs them); by outcome_filter 65, safety_veto 7 |
| `active-q55_nov01_s1` | novice | 1 | 78 % | 100 % | `0002100399` (9 000–17 017) | converged at 26 609 (mini-eval) | 26 609 | 26 610 | 12 % | 61 | 22 579 | 61 takeovers logged; 62 % requested; 59 flagged by the filters but kept (this mode only logs them); by outcome_filter 48, safety_veto 11 |
| `active-q55_nov02_s0` | novice | 0 | 74 % | 89 % | `0000207578` (11 000–19 290) | converged at 32 088 (mini-eval) | 32 088 | 32 089 | 11 % | 85 | 21 717 | 85 takeovers logged; 67 % requested; 84 flagged by the filters but kept (this mode only logs them); by outcome_filter 72, safety_veto 12 |
| `active-q55_nov02_s1` | novice | 1 | 93 % | 100 % | `0000004799` (10 000–18 227) | converged at 29 580 (mini-eval) | 29 580 | 29 581 | 15 % | 84 | 24 277 | 84 takeovers logged; 57 % requested; 80 flagged by the filters but kept (this mode only logs them); by outcome_filter 52, safety_veto 28 |
| `hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `0000006999` (1 000–9 720) | converged at 22 175 (mini-eval) | 22 175 | 22 176 | 60 % | 455 | 15 801 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `2000899999` (4 000–12 455) | converged at 28 140 (mini-eval) | 28 140 | 28 141 | 58 % | 526 | 15 989 |  |
| `hilserl_exp01_s0` | expert | 0 | 93 % | 100 % | `0006988889` (4 000–12 757) | converged at 28 963 (mini-eval) | 28 963 | 28 964 | 62 % | 574 | 15 551 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 89 % | `0000049998` (3 000–11 531) | converged at 26 178 (mini-eval) | 26 178 | 26 179 | 63 % | 504 | 17 746 |  |
| `hilserl_exp02_s0` | expert | 0 | 100 % | 100 % | `0004699999` (4 000–12 740) | converged at 28 828 (mini-eval) | 28 828 | 28 829 | 63 % | 598 | 13 374 |  |
| `hilserl_exp02_s1` | expert | 1 | 93 % | 100 % | `0089885699` (5 000–13 017) | converged at 29 417 (mini-eval) | 29 417 | 29 418 | 51 % | 511 | 13 956 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000000000` (7 000–15 397) | budget reached, not converged | not converged (> 35 000) | 34 758 | 62 % | 448 | – | never solved a ruler pose; no success without help in training |
| `hilserl_int00_s1` | intermediate | 1 | 56 % | 89 % | `000000438` (1 000–8 839) | converged at 20 085 (mini-eval) | 20 085 | 20 086 | 49 % | 229 | 17 424 | best window and last checkpoint differ by 33 pp |
| `hilserl_int01_s0` | intermediate | 0 | 81 % | 89 % | `0001014778` (7 000–15 393) | budget reached, not converged | not converged (> 35 000) | 34 729 | 56 % | 411 | 20 366 |  |
| `hilserl_int01_s1` | intermediate | 1 | 74 % | 100 % | `0002003299` (1 000–9 700) | converged at 22 257 (mini-eval) | 22 257 | 22 258 | 49 % | 255 | 12 395 |  |
| `hilserl_int02_s0` | intermediate | 0 | 85 % | 100 % | `0070388769` (5 000–13 610) | converged at 30 864 (mini-eval) | 30 864 | 30 865 | 60 % | 399 | 19 029 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `hilserl_int02_s1` | intermediate | 1 | 89 % | 100 % | `2046524879` (4 000–12 947) | converged at 29 448 (mini-eval) | 29 448 | 29 449 | 55 % | 352 | 22 908 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov00_s0` | novice | 0 | 74 % | 89 % | `0011255578` (5 000–13 808) | converged at 30 858 (mini-eval) | 30 858 | 30 859 | 45 % | 215 | 17 425 |  |
| `hilserl_nov00_s1` | novice | 1 | 63 % | 89 % | `0000001278` (7 000–15 368) | budget reached, not converged | not converged (> 35 000) | 34 877 | 39 % | 216 | 25 606 |  |
| `hilserl_nov01_s0` | novice | 0 | 59 % | 78 % | `0000102187` (2 000–10 558) | converged at 23 877 (mini-eval) | 23 877 | 23 878 | 42 % | 156 | 20 814 |  |
| `hilserl_nov01_s1` | novice | 1 | 78 % | 56 % | `0000039485` (5 000–13 829) | converged at 31 392 (mini-eval) | 31 392 | 31 393 | 43 % | 210 | 23 794 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `hilserl_nov02_s0` | novice | 0 | 89 % | 89 % | `0000000798` (3 000–11 438) | converged at 26 134 (mini-eval) | 26 134 | 26 135 | 45 % | 188 | 21 833 |  |
| `hilserl_nov02_s1` | novice | 1 | 96 % | 100 % | `0100015899` (5 000–13 920) | converged at 31 566 (mini-eval) | 31 566 | 31 567 | 44 % | 213 | 22 549 |  |
| `random-q30_exp00_s0` | expert | 0 | 100 % | 100 % | `0479999999` (13 000–21 364) | budget reached, not converged | not converged (> 35 000) | 34 995 | 42 % | 999 | 21 049 | 999 takeovers logged; 98 % requested; 655 flagged by the filters but kept (this mode only logs them); by outcome_filter 545, safety_veto 110 |
| `random-q30_exp00_s1` | expert | 1 | 96 % | 89 % | `0000187998` (13 000–21 405) | budget reached, not converged | not converged (> 35 000) | 34 844 | 39 % | 994 | 26 023 | 994 takeovers logged; 98 % requested; 809 flagged by the filters but kept (this mode only logs them); by outcome_filter 729, safety_veto 80 |
| `random-q30_exp01_s0` | expert | 0 | 100 % | 100 % | `0100990999` (13 000–21 320) | budget reached, not converged | not converged (> 35 000) | 34 932 | 42 % | 998 | 24 879 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 998 takeovers logged; 99 % requested; 771 flagged by the filters but kept (this mode only logs them); by outcome_filter 645, safety_veto 126 |
| `random-q30_exp01_s1` | expert | 1 | 63 % | 89 % | `0000033728` (13 000–21 364) | budget reached, not converged | not converged (> 35 000) | 34 920 | 42 % | 982 | 32 139 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 982 takeovers logged; 99 % requested; 913 flagged by the filters but kept (this mode only logs them); by outcome_filter 818, safety_veto 95 |
| `random-q30_exp02_s0` | expert | 0 | 78 % | 78 % | `0000013867` (13 000–21 168) | budget reached, not converged | not converged (> 35 000) | 34 908 | 41 % | 992 | 24 673 | 992 takeovers logged; 99 % requested; 977 flagged by the filters but kept (this mode only logs them); by outcome_filter 904, safety_veto 73 |
| `random-q30_exp02_s1` | expert | 1 | 100 % | 100 % | `5988999999` (13 000–21 435) | budget reached, not converged | not converged (> 35 000) | 34 884 | 41 % | 990 | 12 946 | 990 takeovers logged; 96 % requested; 539 flagged by the filters but kept (this mode only logs them); by outcome_filter 423, safety_veto 116 |
| `random-q30_int00_s0` | intermediate | 0 | 70 % | 100 % | `0000000199` (12 000–20 989) | converged at 34 784 (mini-eval) | 34 784 | 34 785 | 30 % | 626 | 31 188 | 626 takeovers logged; 91 % requested; 607 flagged by the filters but kept (this mode only logs them); by outcome_filter 555, safety_veto 52 |
| `random-q30_int00_s1` | intermediate | 1 | 89 % | 100 % | `0000010969` (11 000–19 410) | converged at 31 173 (mini-eval) | 31 173 | 31 174 | 29 % | 534 | 25 185 | 534 takeovers logged; 93 % requested; 496 flagged by the filters but kept (this mode only logs them); by outcome_filter 458, safety_veto 38 |
| `random-q30_int01_s0` | intermediate | 0 | 11 % | 0 % | `0000000300` (12 000–20 930) | budget reached, not converged | not converged (> 35 000) | 34 978 | 28 % | 635 | 32 733 | 635 takeovers logged; 92 % requested; 632 flagged by the filters but kept (this mode only logs them); by outcome_filter 604, safety_veto 28 |
| `random-q30_int01_s1` | intermediate | 1 | 85 % | 100 % | `0000212779` (12 000–20 950) | budget reached, not converged | not converged (> 35 000) | 34 845 | 28 % | 626 | 29 769 | 626 takeovers logged; 91 % requested; 609 flagged by the filters but kept (this mode only logs them); by outcome_filter 574, safety_veto 35 |
| `random-q30_int02_s0` | intermediate | 0 | 78 % | 100 % | `0000003399` (11 000–19 378) | converged at 31 567 (mini-eval) | 31 567 | 31 568 | 27 % | 465 | 25 558 | 465 takeovers logged; 88 % requested; 425 flagged by the filters but kept (this mode only logs them); by outcome_filter 377, safety_veto 48 |
| `random-q30_int02_s1` | intermediate | 1 | 96 % | 100 % | `0000031989` (12 000–20 790) | converged at 33 974 (mini-eval) | 33 974 | 33 975 | 26 % | 507 | 25 995 | 507 takeovers logged; 90 % requested; 439 flagged by the filters but kept (this mode only logs them); by outcome_filter 398, safety_veto 41 |
| `random-q30_nov00_s0` | novice | 0 | 81 % | 100 % | `0000002499` (8 000–16 833) | converged at 26 665 (mini-eval) | 26 665 | 26 666 | 7 % | 66 | 16 250 | 66 takeovers logged; 52 % requested; 61 flagged by the filters but kept (this mode only logs them); by outcome_filter 54, safety_veto 7 |
| `random-q30_nov00_s1` | novice | 1 | 41 % | 67 % | `0000001056` (11 000–19 763) | converged at 32 247 (mini-eval) | 32 247 | 32 248 | 11 % | 105 | 27 957 | 105 takeovers logged; 59 % requested; 103 flagged by the filters but kept (this mode only logs them); by safety_veto 28, outcome_filter 75 |
| `random-q30_nov01_s0` | novice | 0 | 52 % | 100 % | `0000000149` (9 000–17 629) | converged at 28 431 (mini-eval) | 28 431 | 28 432 | 7 % | 65 | 22 585 | best window and last checkpoint differ by 48 pp; 65 takeovers logged; 52 % requested; 62 flagged by the filters but kept (this mode only logs them); by outcome_filter 49, safety_veto 13 |
| `random-q30_nov01_s1` | novice | 1 | 93 % | 100 % | `0001215799` (10 000–18 116) | converged at 29 159 (mini-eval) | 29 159 | 29 160 | 8 % | 80 | 20 131 | 80 takeovers logged; 41 % requested; 77 flagged by the filters but kept (this mode only logs them); by outcome_filter 68, safety_veto 9 |
| `random-q30_nov02_s0` | novice | 0 | 74 % | 100 % | `0000100299` (7 000–15 240) | converged at 23 033 (mini-eval) | 23 033 | 23 034 | 6 % | 48 | 19 635 | 48 takeovers logged; 48 % requested; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 35, safety_veto 7 |
| `random-q30_nov02_s1` | novice | 1 | 67 % | 89 % | `0010000288` (12 000–20 109) | converged at 33 750 (mini-eval) | 33 750 | 33 751 | 7 % | 70 | 32 896 | 70 takeovers logged; 44 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 57, safety_veto 13 |

<!-- RUNS:D3 END -->
