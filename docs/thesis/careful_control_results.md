# Careful-operator control: what does the carelessness cost?

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Careful-operator control, harder campaign (3 demonstrations):** 36 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything vs careless operator, keep everything (+4.9 pp, 5/3/4); careful operator, keep everything vs careless operator, perfect filter (+3.7 pp, 5/4/3). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful-operator control, standard campaign (6 demonstrations):** 36 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything vs careless operator, perfect filter (+4.9 pp, 4/2/6). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careful operator, keep everything (first run) (-4.9 pp, 4/4/4). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careless operator, keep everything (+3.1 pp, 2/3/7). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Careful-operator control, harder campaign](figures/curves/CH.png)

*Careful-operator control, harder campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Careful-operator control, standard campaign](figures/curves/CS.png)

*Careful-operator control, standard campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
<!-- RUNS-SUMMARY END -->

*Phase 0 of the extension study. Second training machine, 19–20 Nov 2026, 24 runs. Received
`hil-serl_aqi_final_careful_results_2026-11-20_101642.zip` (SHA-256 `d4ead547…33fc1c`). Data in
`results/second_machine/2026-11_careful_control/`; analysis by `results/analysis/scripts/careful_control_analysis.py` →
`results/second_machine/2026-11_careful_control/analysis/careful_control_analysis.md`.*

> **Replication of 22 Nov 2026.** The whole control was run a second time with the same configuration, operators and
> seeds (extension study phase 0; [extension_0_2_results.md](extension_0_2_results.md)). The null in success
> replicates (careful − careless +1.5 points, 8 / 7 / 9). The early-start hint below does not (+10 points after
> 4 000 steps, 9 / 5 / 10, p 0.42). A small effort cost of carelessness appears in both runs: operator share −3.9
> points (Wilcoxon p 0.027) and operator steps −390 (p 0.068) in the rerun, −2.9 points and −340 here. The two runs
> differ per pair by about 7 points of evaluation success, 29 points after 4 000 steps and 1 200 steps until the stop,
> which is the noise floor for single pairs.

## 1. The outcome in five points

1. **The comparison is clean.**
   - All 24 runs finished; none crashed or needed a retry.
   - The operators, demonstrations and ruler were byte-identical to the final study's (55 files per campaign, checked
     by hash).
   - The training commands of all 24 pairs differ only in the three careless-operator flags (checked on every
     manifest).
2. **The careless operator cost nothing measurable without imitation.** Pooled over 24 pairs, careful − careless
   (both keep everything):
   - **Evaluation success:** 96.8 against 93.5 %, +3.2 points (7 up, 4 down, 13 the same; sign p 0.55). The per-run
     check shows the harder campaign's +4.9 points come from one pair (expert 0, seed 0: +33 points); without it,
     +2.4 points.
   - **Environment steps until the stop:** −401 on average, +70 median (12 / 12; p 1.00).
   - **Operator steps:** −344 on average, −417 median (11 / 13; sign p 0.84, Wilcoxon p 0.095).
   - Both primary measures, fixed in advance, show no difference.
3. **At most a slower start.**
   - After 4 000 environment steps the careful operator's runs were 15 points ahead (14 / 5 / 5; sign p 0.064, Wilcoxon
     p 0.11).
   - The lead comes mostly from the harder campaign (+24 points, 9 / 3, p 0.15). The standard campaign shows +6.5 points.
   - By 6 000 steps the lead was gone (−2.3 points).
4. **The perfect filter had nothing left to win.**
   - Careful − perfect filter: no difference in success, speed or operator steps (operator steps −269, 8 / 16,
     Wilcoxon p 0.065).
   - The careless takeovers still happen under the filter; it only removes their data afterwards.
5. **Careful operators leave no operator dependency either.** ICC 0.00 in both campaigns, with tier means of 91–100 %.
   The six-pair hint from the comprehensive study (careless HIL-SERL runs stopped 1 483 steps later, 5 / 6) did not
   replicate for the ensemble: training length is the same (12 / 12).

**What it means.** The thesis said grading had nothing to recover because careless corrections did not lower success.
That was inferred from the perfect filter; now it is measured. On this task, a learner that does not imitate
corrections loses nothing measurable to an operator who is careless in 40 % of its takeovers:
- not in success;
- not in training length;
- not in operator effort.

There is only a hint of a slower start. A careless takeover does lower the success of its own episode (44–47 % against
67–69 % in the final study). But a dropped correction stays in the online buffer, and an off-policy learner without an
imitation loss treats it as valid data about a bad action. The cost therefore arises while the takeover happens; the
learner recovers from it, and filtering the data afterwards cannot undo it.

**Next.** Phase 1 tests the case where carelessness should cost something: imitation of the corrections
(`F5_bc_standard`, `F6_bc_careful_standard`). It has not run yet.

## 2. Design

| | |
|---|---|
| campaigns | `F3_careful_hard` (3 demonstrations), `F4_careful_standard` (6 demonstrations) |
| arm | `keepall`: the critic ensemble with warm start, the operator decides, every correction kept, no imitation |
| difference to the final study | the operator is never careless (`synthetic_inconsistent: false`) |
| same as the final study | operators (2 experts, 2 intermediates, 2 novices at s = 0.3), seeds 0–1, demonstrations, ruler, budget, platform, code (commit d2679fb = a290c12 cherry-picked; the training code had no local changes) |
| pairs | campaign × operator × seed with `F1_hard` / `F2_standard`: keepall (careless) and perfect filter |
| primary measures (fixed in advance) | environment steps until the stop; operator steps |
| run time | 19 Nov 22:28 – 20 Nov 08:59, two runs side by side |

## 3. Results

### 3.1 Arms, both campaigns (24 runs each)

| arm | success | last checkpoint | after 4 000 | 6 000 | 8 000 | steps to stop (median) | operator share | operator steps (median) |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything | 96.8 % | 100 % | 54 % | 88 % | 99 % | 6 784 | 41 % | 2 655 |
| careless operator, keep everything | 93.5 % | 98 % | 39 % | 90 % | 95 % | 7 200 | 43 % | 3 002 |
| careless operator, perfect filter | 92.4 % | 96 % | 50 % | 88 % | 99 % | 7 066 | 44 % | 2 984 |
| careless operator, discard lowest 40 % | 94.6 % | 100 % | 53 % | 91 % | 99 % | 6 928 | 46 % | 3 110 |
| HIL-SERL, careless operator | 93.2 % | 94 % | 14 % | 51 % | 81 % | 9 248 | 44 % | 4 098 |

### 3.2 Careful − careless, keep everything (24 pairs; up / down / same, sign p, Wilcoxon p)

| measure | both campaigns | harder (12) | standard (12) |
|---|---|---|---|
| **steps until the stop** (primary) | −401 (12 / 12, 1.00, 0.53) | −706 (5 / 7, 0.77) | −96 (7 / 5, 0.77) |
| **operator steps** (primary) | −344 (11 / 13, 0.84, 0.095) | −487 (5 / 7, 0.77) | −201 (6 / 6, 1.00) |
| evaluation success | +3.2 pp (7 / 4 / 13, 0.55) | +4.9 pp (5 / 3 / 4) | +1.5 pp (2 / 1 / 9) |
| success after 4 000 steps | +15.3 pp (14 / 5 / 5, 0.064, 0.11) | +24.1 pp (9 / 3 / 0, 0.15) | +6.5 pp (5 / 2 / 5) |
| success after 6 000 steps | −2.3 pp (4 / 5 / 15) | +5.6 pp (4 / 2 / 6) | −10.2 pp (0 / 3 / 9) |
| operator share | −2.9 pp (10 / 14, 0.54, 0.089) | −3.8 pp (5 / 7) | −1.9 pp (5 / 7) |

### 3.3 Careful − perfect filter (24 pairs)

- Success +4.3 points (9 / 6 / 9, p 0.61).
- After 4 000 steps +4.6 points (8 / 7 / 9).
- Steps until the stop −144 (11 / 13).
- Operator steps −269 (8 / 16, sign p 0.15, Wilcoxon p 0.065).

The filter closes most of the small early gap (+10.6 points after 4 000 steps against keeping everything, not
significant) but not the operator effort, because the careless takeovers still take place.

### 3.4 Operator dependency (ICC(1,1), permutation p; tier means of evaluation success)

| arm | harder | standard |
|---|---|---|
| careful operator, keep everything | 0.00 (99 / 98 / 91 %) | 0.00 (97 / 100 / 95 %) |
| careless operator, keep everything | 0.32, p 0.23 (81 / 100 / 93 %) | 0.17, p 0.08 (100 / 100 / 88 %) |
| careless operator, perfect filter | 0.82, p 0.02 (100 / 84 / 93 %) | 0.00 (94 / 98 / 85 %) |

## 4. For the thesis

- **RQ4 / H4:** the null result of grading now has its baseline. Careless corrections cost nothing measurable here,
  neither in success, training length nor operator effort; there is only a hint of a slower start. This replaces the
  inference from the perfect filter.
- **The reason**, as a sentence in Chapter 6: the dropped correction stays in the online buffer, there is no imitation,
  and the cost arises during the takeover.
- **RQ1:** careful operators leave no dependency either (ICC 0.00).
- **Threats:** the missing careful control is no longer a threat. One task and no imitation remain; phase 1 addresses
  imitation.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:CH START -->
### Every run: Careful-operator control, harder campaign (3 demonstrations)

*36 runs, 36 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 7 (range 5–11) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 91 % | 67 %–100 % | 96 % | 9 % | 45 % | 3 590 |
| careful operator, keep everything (`keepall-careful`) | 12 | 96 % | 74 %–100 % | 100 % | 6 % | 41 % | 3 401 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 92 % | 70 %–100 % | 94 % | 4 % | 44 % | 4 169 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 5 / 3 / 4 | +4.9 pp | 0.727 | 0.320 | +2.4 pp (dropped exp00 s0: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 5 / 4 / 3 | +3.7 pp | 1.000 | 0.453 | +1.3 pp (dropped int00 s0: +29.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 5 / 2 | +1.2 pp | 1.000 | 0.826 | -1.7 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 7 / 5 / 0 | +470 | 0.774 |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 8 / 4 / 0 | +788 | 0.388 |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 7 / 0 | −317 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything vs careless operator, keep everything | exp00 s0: 100/67, exp00 s1: 96/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 93/100, int01 s1: 100/100, nov00 s0: 100/74, nov00 s1: 74/96, nov01 s0: 100/100, nov01 s1: 89/100 |
| careful operator, keep everything vs careless operator, perfect filter | exp00 s0: 100/100, exp00 s1: 96/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/70, int00 s1: 100/78, int01 s0: 93/100, int01 s1: 100/89, nov00 s0: 100/96, nov00 s1: 74/96, nov01 s0: 100/85, nov01 s1: 89/93 |
| careless operator, perfect filter vs careless operator, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 70/100, int00 s1: 78/100, int01 s0: 100/100, int01 s1: 89/100, nov00 s0: 96/74, nov00 s1: 96/96, nov01 s0: 85/100, nov01 s1: 93/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 5 | 6 720 | 5 061–12 666 | 7 268 | expert 5 160 (4/4), intermediate 8 560 (4/4), novice 6 773 (4/4) |
| careful operator, keep everything (`keepall-careful`) | 12 | 12 | 4 | 6 421 | 5 066–9 320 | 6 562 | expert 6 224 (4/4), intermediate 6 180 (4/4), novice 7 466 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 7 244 | 5 076–9 709 | 7 237 | expert 6 648 (4/4), intermediate 8 152 (4/4), novice 7 435 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 5 / 3 / 4 | 0 / 0 | +706 | 0.727 | 0.461 | +261, p 1.000 (dropped nov00 s1: +5 601) | not distinguishable |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 6 / 2 / 4 | 0 / 0 | +675 | 0.289 | 0.250 | +1 097, p 0.125 (dropped nov01 s0: −3 965) | not distinguishable |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 3 / 4 / 5 | 0 / 0 | +30 | 1.000 | 0.812 | −240, p 0.688 (dropped int00 s0: +3 007) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 67 % | 100 % | `000099` (6 000–10 751) | converged at 5 758 (mini-eval) | 5 758 | 5 759 | 47 % | 93 | 3 719 | best window and last checkpoint differ by 33 pp; 93 takeovers logged; 47 % careless |
| `keepall_exp00_s1` | expert | 1 | 85 % | 100 % | `002599` (6 000–10 120) | converged at 5 113 (mini-eval) | 5 113 | 5 114 | 34 % | 59 | 3 077 | 59 takeovers logged; 46 % careless |
| `keepall_exp01_s0` | expert | 0 | 74 % | 67 % | `04776` (6 000–9 996) | converged at 5 061 (mini-eval) | 5 061 | 5 062 | 55 % | 94 | 2 277 | 94 takeovers logged; 29 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `000899` (6 000–10 265) | converged at 5 207 (mini-eval) | 5 207 | 5 208 | 48 % | 87 | 1 770 | 87 takeovers logged; 30 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `073997999` (6 000–14 349) | converged at 9 145 (mini-eval) | 9 145 | 9 146 | 39 % | 90 | 2 954 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 41 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000155999` (6 000–13 110) | converged at 7 975 (mini-eval) | 7 975 | 7 976 | 31 % | 67 | 3 944 | 67 takeovers logged; 40 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `008899999` (6 000–14 788) | converged at 9 572 (mini-eval) | 9 572 | 9 573 | 36 % | 86 | 2 381 | 86 takeovers logged; 36 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00004999` (6 000–12 363) | converged at 7 378 (mini-eval) | 7 378 | 7 379 | 46 % | 80 | 5 312 | 80 takeovers logged; 24 % careless |
| `keepall_nov00_s0` | novice | 0 | 74 % | 89 % | `000758` (6 000–10 760) | converged at 5 790 (mini-eval) | 5 790 | 5 791 | 58 % | 62 | 3 730 | 62 takeovers logged; 18 % careless |
| `keepall_nov00_s1` | novice | 1 | 96 % | 100 % | `00000308899` (6 000–17 722) | converged at 12 666 (mini-eval) | 12 666 | 12 667 | 48 % | 110 | 10 623 | 110 takeovers logged; 58 % careless |
| `keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0155999` (6 000–11 121) | converged at 6 061 (mini-eval) | 6 061 | 6 062 | 46 % | 56 | 4 050 | 56 takeovers logged; 34 % careless |
| `keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `02029999` (6 000–12 643) | converged at 7 485 (mini-eval) | 7 485 | 7 486 | 52 % | 75 | 3 461 | 75 takeovers logged; 41 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `01099999` (6 000–12 470) | converged at 7 219 (mini-eval) | 7 219 | 7 220 | 37 % | 109 | 1 436 | 109 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 96 % | 100 % | `007989` (6 000–10 080) | converged at 5 066 (mini-eval) | 5 066 | 5 067 | 40 % | 79 | 3 029 | 79 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `219999` (6 000–10 394) | converged at 5 248 (mini-eval) | 5 248 | 5 249 | 43 % | 90 | 1 571 | 90 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `01399999` (6 000–12 469) | converged at 7 200 (mini-eval) | 7 200 | 7 201 | 38 % | 107 | 3 141 | 107 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `005999` (6 000–10 723) | converged at 5 645 (mini-eval) | 5 645 | 5 646 | 43 % | 57 | 3 640 | 57 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0105999` (6 000–11 034) | converged at 6 018 (mini-eval) | 6 018 | 6 019 | 30 % | 50 | 3 977 | 50 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 93 % | 100 % | `0102799` (6 000–11 581) | converged at 6 501 (mini-eval) | 6 501 | 6 502 | 37 % | 64 | 4 496 | 64 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `0018999` (6 000–11 461) | converged at 6 341 (mini-eval) | 6 341 | 6 342 | 28 % | 47 | 4 341 | 47 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `008999` (6 000–10 264) | converged at 5 254 (mini-eval) | 5 254 | 5 255 | 49 % | 61 | 3 163 | 61 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 74 % | 100 % | `0003749` (6 000–11 955) | converged at 7 065 (mini-eval) | 7 065 | 7 066 | 42 % | 59 | 5 024 | 59 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `000552999` (6 000–14 336) | converged at 9 320 (mini-eval) | 9 320 | 9 321 | 52 % | 95 | 1 969 | 95 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 89 % | 100 % | `00000789` (6 000–12 950) | converged at 7 866 (mini-eval) | 7 866 | 7 867 | 54 % | 83 | 5 867 | 83 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 100 % | 100 % | `0419999` (6 000–11 280) | converged at 6 210 (mini-eval) | 6 210 | 6 211 | 49 % | 99 | 4 211 | 99 takeovers logged; 44 % careless; 33 dropped (100 % of them careless); by oracle_filter 33 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `04199999` (6 000–12 191) | converged at 7 086 (mini-eval) | 7 086 | 7 087 | 40 % | 105 | 1 894 | 105 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `068999` (6 000–10 209) | converged at 5 076 (mini-eval) | 5 076 | 5 077 | 52 % | 96 | 2 274 | 96 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `00699999` (6 000–12 579) | converged at 7 260 (mini-eval) | 7 260 | 7 261 | 32 % | 89 | 971 | 89 takeovers logged; 31 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_int00_s0` | intermediate | 0 | 70 % | 100 % | `0028199` (6 000–11 187) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 44 % | 63 | 4 127 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 63 takeovers logged; 52 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `perfect-filter_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000399` (6 000–13 397) | converged at 8 333 (mini-eval) | 8 333 | 8 334 | 34 % | 76 | 6 326 | 76 takeovers logged; 37 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `000799999` (6 000–13 156) | converged at 7 971 (mini-eval) | 7 971 | 7 972 | 37 % | 73 | 3 929 | 73 takeovers logged; 38 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s1` | intermediate | 1 | 89 % | 100 % | `001006789` (6 000–13 898) | converged at 8 840 (mini-eval) | 8 840 | 8 841 | 34 % | 79 | 6 822 | 79 takeovers logged; 24 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_nov00_s0` | novice | 0 | 96 % | 100 % | `00129899` (6 000–12 318) | converged at 7 227 (mini-eval) | 7 227 | 7 228 | 46 % | 68 | 5 226 | 68 takeovers logged; 16 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 96 % | 44 % | `000069984` (6 000–14 473) | converged at 9 709 (mini-eval) | 9 709 | 9 710 | 50 % | 98 | 7 577 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 98 takeovers logged; 55 % careless; 45 dropped (100 % of them careless); by oracle_filter 45 |
| `perfect-filter_nov01_s0` | novice | 0 | 85 % | 100 % | `082599` (6 000–10 168) | converged at 5 355 (mini-eval) | 5 355 | 5 356 | 57 % | 59 | 2 216 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_nov01_s1` | novice | 1 | 93 % | 89 % | `00006898` (6 000–12 494) | converged at 7 643 (mini-eval) | 7 643 | 7 644 | 51 % | 78 | 5 537 | 78 takeovers logged; 40 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |

<!-- RUNS:CH END -->

<!-- RUNS:CS START -->
### Every run: Careful-operator control, standard campaign (6 demonstrations)

*36 runs, 36 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 8 (range 6–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| careful operator, keep everything (`keepall-careful`) | 12 | 98 % | 81 %–100 % | 99 % | 0 % | 40 % | 4 015 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 2 / 1 / 9 | +1.5 pp | 1.000 | 0.750 | -0.7 pp (dropped nov01 s0: +25.9 pp) | no difference: under 3 pp on average |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 4 / 2 / 6 | +4.9 pp | 0.688 | 0.312 | +2.4 pp (dropped nov00 s1: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 1 / 4 / 7 | -3.4 pp | 0.375 | 0.625 | -7.7 pp (dropped nov01 s0: +44.4 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 3 / 9 / 0 | −144 | 0.146 |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 7 / 5 / 0 | +115 | 0.774 |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 7 / 0 | −259 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything vs careless operator, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 89/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 81/56, nov01 s1: 100/96 |
| careful operator, keep everything vs careless operator, perfect filter | exp00 s0: 100/78, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 89/100, int00 s0: 100/93, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/67, nov01 s0: 81/100, nov01 s1: 100/74 |
| careless operator, perfect filter vs careless operator, keep everything | exp00 s0: 78/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 93/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 67/100, nov01 s0: 100/56, nov01 s1: 74/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| careful operator, keep everything (`keepall-careful`) | 12 | 12 | 4 | 7 354 | 5 004–10 456 | 7 379 | expert 5 618 (4/4), intermediate 6 910 (4/4), novice 9 084 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 5 / 3 / 4 | 0 / 0 | +96 | 0.727 | 0.844 | +308, p 0.453 (dropped nov01 s1: −2 237) | not distinguishable |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 3 / 5 / 4 | 0 / 0 | −388 | 0.727 | 0.641 | −77, p 1.000 (dropped nov01 s1: −3 805) | not distinguishable |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 2 / 5 | 0 / 0 | +484 | 0.453 | 0.469 | +843, p 0.219 (dropped int00 s1: −3 458) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `000499999` (6 000–14 453) | converged at 9 259 (mini-eval) | 9 259 | 9 260 | 47 % | 153 | 2 538 | 153 takeovers logged; 35 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02999999` (6 000–12 471) | converged at 7 254 (mini-eval) | 7 254 | 7 255 | 37 % | 99 | 2 972 | 99 takeovers logged; 41 % careless |
| `keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `00186999` (6 000–12 022) | converged at 6 897 (mini-eval) | 6 897 | 6 898 | 42 % | 107 | 4 894 | 107 takeovers logged; 25 % careless |
| `keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 297) | converged at 5 489 (mini-eval) | 5 489 | 5 490 | 46 % | 92 | 3 353 | 92 takeovers logged; 34 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 89 % | `00109998` (6 000–12 211) | converged at 7 144 (mini-eval) | 7 144 | 7 145 | 44 % | 72 | 5 140 | 72 takeovers logged; 50 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0060999` (6 000–11 073) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 40 % | 55 | 4 010 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 55 takeovers logged; 42 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 600) | converged at 7 450 (mini-eval) | 7 450 | 7 451 | 43 % | 76 | 3 441 | 76 takeovers logged; 37 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00048999` (6 000–12 340) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 23 % | 47 | 2 421 | 47 takeovers logged; 17 % careless |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `000799999` (6 000–14 590) | converged at 9 381 (mini-eval) | 9 381 | 9 382 | 40 % | 82 | 5 369 | 82 takeovers logged; 13 % careless |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `020147999` (6 000–14 661) | converged at 9 533 (mini-eval) | 9 533 | 9 534 | 50 % | 91 | 3 424 | 91 takeovers logged; 52 % careless |
| `keepall_nov01_s0` | novice | 0 | 56 % | 100 % | `000069` (6 000–10 996) | converged at 5 947 (mini-eval) | 5 947 | 5 948 | 48 % | 54 | 3 944 | best window and last checkpoint differ by 44 pp; 54 takeovers logged; 35 % careless |
| `keepall_nov01_s1` | novice | 1 | 96 % | 100 % | `011019899` (6 000–13 283) | converged at 8 219 (mini-eval) | 8 219 | 8 220 | 45 % | 78 | 6 205 | 78 takeovers logged; 40 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `02959999` (6 000–12 139) | converged at 7 104 (mini-eval) | 7 104 | 7 105 | 48 % | 132 | 1 545 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 132 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `026999` (6 000–10 452) | converged at 5 344 (mini-eval) | 5 344 | 5 345 | 32 % | 74 | 3 340 | 74 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `027999` (6 000–10 120) | converged at 5 004 (mini-eval) | 5 004 | 5 005 | 40 % | 81 | 1 889 | 81 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 89 % | 100 % | `000789` (6 000–11 000) | converged at 5 892 (mini-eval) | 5 892 | 5 893 | 37 % | 94 | 3 887 | 94 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000999` (6 000–12 670) | converged at 7 603 (mini-eval) | 7 603 | 7 604 | 42 % | 90 | 5 601 | 90 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0003999` (6 000–11 314) | converged at 6 217 (mini-eval) | 6 217 | 6 218 | 42 % | 68 | 4 216 | 68 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `000899999` (6 000–14 650) | converged at 9 352 (mini-eval) | 9 352 | 9 353 | 35 % | 84 | 5 314 | 84 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000999` (6 000–10 728) | converged at 5 686 (mini-eval) | 5 686 | 5 687 | 37 % | 57 | 3 676 | 57 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00036999` (6 000–12 850) | converged at 7 719 (mini-eval) | 7 719 | 7 720 | 40 % | 70 | 3 677 | 70 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `0000088999` (6 000–15 505) | converged at 10 433 (mini-eval) | 10 433 | 10 434 | 36 % | 85 | 4 143 | 85 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 81 % | 89 % | `00000688` (6 000–12 812) | converged at 7 735 (mini-eval) | 7 735 | 7 736 | 53 % | 84 | 5 725 | 84 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `0000539999` (6 000–15 666) | converged at 10 456 (mini-eval) | 10 456 | 10 457 | 37 % | 75 | 6 434 | 75 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 78 % | 100 % | `046489` (6 000–11 000) | converged at 6 011 (mini-eval) | 6 011 | 6 012 | 57 % | 107 | 3 954 | 107 takeovers logged; 41 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `0109999` (6 000–11 077) | converged at 5 948 (mini-eval) | 5 948 | 5 949 | 48 % | 95 | 3 949 | 95 takeovers logged; 43 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `02469999` (6 000–12 264) | converged at 7 044 (mini-eval) | 7 044 | 7 045 | 35 % | 108 | 2 800 | 108 takeovers logged; 25 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 229) | converged at 5 166 (mini-eval) | 5 166 | 5 167 | 46 % | 88 | 3 132 | 88 takeovers logged; 31 % careless; 19 dropped (100 % of them careless); by oracle_filter 19 |
| `perfect-filter_int00_s0` | intermediate | 0 | 93 % | 89 % | `000008898` (6 000–13 170) | converged at 8 102 (mini-eval) | 8 102 | 8 103 | 40 % | 87 | 6 103 | 87 takeovers logged; 43 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_int00_s1` | intermediate | 1 | 100 % | 100 % | `007889999` (6 000–14 586) | converged at 9 471 (mini-eval) | 9 471 | 9 472 | 28 % | 69 | 5 436 | 69 takeovers logged; 39 % careless; 27 dropped (100 % of them careless); by oracle_filter 27 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `0030999` (6 000–11 395) | converged at 6 585 (mini-eval) | 6 585 | 6 586 | 40 % | 62 | 4 542 | 62 takeovers logged; 39 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (6 000–12 027) | converged at 6 963 (mini-eval) | 6 963 | 6 964 | 29 % | 53 | 4 961 | 53 takeovers logged; 17 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_nov00_s0` | novice | 0 | 100 % | 100 % | `0015999` (6 000–11 492) | converged at 6 660 (mini-eval) | 6 660 | 6 661 | 45 % | 58 | 4 589 | 58 takeovers logged; 19 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 67 % | 89 % | `00004198` (6 000–12 760) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 60 % | 86 | 3 757 | 86 takeovers logged; 53 % careless; 39 dropped (100 % of them careless); by oracle_filter 39 |
| `perfect-filter_nov01_s0` | novice | 0 | 100 % | 100 % | `01189999` (6 000–12 115) | converged at 7 299 (mini-eval) | 7 299 | 7 300 | 52 % | 75 | 2 968 | 75 takeovers logged; 29 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_nov01_s1` | novice | 1 | 74 % | 100 % | `0001299` (6 000–11 687) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 59 % | 73 | 4 638 | 73 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |

<!-- RUNS:CS END -->

<!-- RUNS:TH START -->
### Every run: Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study

*48 runs, 48 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful = never careless, final study = careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Careful-operator control and its rerun, harder campaign](figures/curves/TH.png)

*Careful-operator control and its rerun, harder campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, keepall-careful-1, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 7 (range 5–11) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 91 % | 67 %–100 % | 96 % | 9 % | 45 % | 3 590 |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 91 % | 33 %–100 % | 100 % | 7 % | 39 % | 2 920 |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 96 % | 74 %–100 % | 100 % | 6 % | 41 % | 3 401 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 92 % | 70 %–100 % | 94 % | 4 % | 44 % | 4 169 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 6 / 4 / 2 | +0.0 pp | 0.754 | 0.682 | +6.1 pp (dropped int00 s0: -66.7 pp) | no difference: under 3 pp on average |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 4 / 4 / 4 | -4.9 pp | 1.000 | 0.750 | +0.7 pp (dropped int00 s0: -66.7 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 3 / 3 / 6 | -1.2 pp | 1.000 | 1.000 | +2.0 pp (dropped int00 s0: -37.0 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 7 / 5 / 0 | +570 | 0.774 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 7 / 5 / 0 | +99 | 0.774 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 7 / 5 / 0 | +887 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 33/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 81/100, nov00 s0: 89/74, nov00 s1: 100/96, nov01 s0: 96/100, nov01 s1: 93/100 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | exp00 s0: 100/100, exp00 s1: 100/96, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 33/100, int00 s1: 100/100, int01 s0: 100/93, int01 s1: 81/100, nov00 s0: 89/100, nov00 s1: 100/74, nov01 s0: 96/100, nov01 s1: 93/89 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 33/70, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 81/89, nov00 s0: 89/96, nov00 s1: 100/96, nov01 s0: 96/85, nov01 s1: 93/93 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 5 | 6 720 | 5 061–12 666 | 7 268 | expert 5 160 (4/4), intermediate 8 560 (4/4), novice 6 773 (4/4) |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 12 | 4 | 6 846 | 5 005–8 398 | 6 557 | expert 5 038 (4/4), intermediate 6 720 (4/4), novice 7 678 (4/4) |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 12 | 4 | 6 421 | 5 066–9 320 | 6 562 | expert 6 224 (4/4), intermediate 6 180 (4/4), novice 7 466 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 7 244 | 5 076–9 709 | 7 237 | expert 6 648 (4/4), intermediate 8 152 (4/4), novice 7 435 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 3 / 2 / 7 | 0 / 0 | +711 | 1.000 | 0.312 | +271, p 1.000 (dropped nov00 s1: +5 551) | not distinguishable |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 3 / 3 / 6 | 0 / 0 | +5 | 1.000 | 0.844 | −196, p 1.000 (dropped exp00 s0: +2 214) | not distinguishable |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 6 / 2 / 4 | 0 / 0 | +681 | 0.289 | 0.547 | +1 005, p 0.125 (dropped nov01 s0: −2 887) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 67 % | 100 % | `000099` (6 000–10 751) | converged at 5 758 (mini-eval) | 5 758 | 5 759 | 47 % | 93 | 3 719 | best window and last checkpoint differ by 33 pp; 93 takeovers logged; 47 % careless |
| `keepall_exp00_s1` | expert | 1 | 85 % | 100 % | `002599` (6 000–10 120) | converged at 5 113 (mini-eval) | 5 113 | 5 114 | 34 % | 59 | 3 077 | 59 takeovers logged; 46 % careless |
| `keepall_exp01_s0` | expert | 0 | 74 % | 67 % | `04776` (6 000–9 996) | converged at 5 061 (mini-eval) | 5 061 | 5 062 | 55 % | 94 | 2 277 | 94 takeovers logged; 29 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `000899` (6 000–10 265) | converged at 5 207 (mini-eval) | 5 207 | 5 208 | 48 % | 87 | 1 770 | 87 takeovers logged; 30 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `073997999` (6 000–14 349) | converged at 9 145 (mini-eval) | 9 145 | 9 146 | 39 % | 90 | 2 954 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 41 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000155999` (6 000–13 110) | converged at 7 975 (mini-eval) | 7 975 | 7 976 | 31 % | 67 | 3 944 | 67 takeovers logged; 40 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `008899999` (6 000–14 788) | converged at 9 572 (mini-eval) | 9 572 | 9 573 | 36 % | 86 | 2 381 | 86 takeovers logged; 36 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00004999` (6 000–12 363) | converged at 7 378 (mini-eval) | 7 378 | 7 379 | 46 % | 80 | 5 312 | 80 takeovers logged; 24 % careless |
| `keepall_nov00_s0` | novice | 0 | 74 % | 89 % | `000758` (6 000–10 760) | converged at 5 790 (mini-eval) | 5 790 | 5 791 | 58 % | 62 | 3 730 | 62 takeovers logged; 18 % careless |
| `keepall_nov00_s1` | novice | 1 | 96 % | 100 % | `00000308899` (6 000–17 722) | converged at 12 666 (mini-eval) | 12 666 | 12 667 | 48 % | 110 | 10 623 | 110 takeovers logged; 58 % careless |
| `keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0155999` (6 000–11 121) | converged at 6 061 (mini-eval) | 6 061 | 6 062 | 46 % | 56 | 4 050 | 56 takeovers logged; 34 % careless |
| `keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `02029999` (6 000–12 643) | converged at 7 485 (mini-eval) | 7 485 | 7 486 | 52 % | 75 | 3 461 | 75 takeovers logged; 41 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `029999` (6 000–10 130) | converged at 5 005 (mini-eval) | 5 005 | 5 006 | 39 % | 78 | 2 574 | 78 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 133) | converged at 5 044 (mini-eval) | 5 044 | 5 045 | 30 % | 67 | 2 965 | 67 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `02699999` (6 000–12 365) | converged at 7 210 (mini-eval) | 7 210 | 7 211 | 35 % | 109 | 1 826 | 109 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `019999` (6 000–10 104) | converged at 5 031 (mini-eval) | 5 031 | 5 032 | 33 % | 70 | 2 945 | 70 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 33 % | 100 % | `00009` (6 000–9 980) | converged at 5 232 (mini-eval) | 5 232 | 5 233 | 38 % | 51 | 2 305 | best window and last checkpoint differ by 67 pp; 51 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `13989999` (6 000–12 600) | converged at 7 385 (mini-eval) | 7 385 | 7 386 | 34 % | 70 | 1 046 | 70 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `0007999` (6 000–11 092) | converged at 6 175 (mini-eval) | 6 175 | 6 176 | 35 % | 57 | 4 102 | 57 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 81 % | 100 % | `10006499` (6 000–12 350) | converged at 7 266 (mini-eval) | 7 266 | 7 267 | 31 % | 58 | 2 895 | 58 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 89 % | 100 % | `0012699` (6 000–11 541) | converged at 6 577 (mini-eval) | 6 577 | 6 578 | 44 % | 61 | 4 532 | 61 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `00014999` (6 000–12 197) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 43 % | 59 | 2 705 | 59 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 96 % | 100 % | `000085899` (6 000–13 336) | converged at 8 242 (mini-eval) | 8 242 | 8 243 | 47 % | 77 | 6 235 | 77 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 93 % | 100 % | `000009799` (6 000–13 200) | converged at 8 398 (mini-eval) | 8 398 | 8 399 | 53 % | 89 | 6 327 | 89 takeovers logged |
| `keepall-careful-1/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `01099999` (6 000–12 470) | converged at 7 219 (mini-eval) | 7 219 | 7 220 | 37 % | 109 | 1 436 | 109 takeovers logged |
| `keepall-careful-1/keepall_exp00_s1` | expert | 1 | 96 % | 100 % | `007989` (6 000–10 080) | converged at 5 066 (mini-eval) | 5 066 | 5 067 | 40 % | 79 | 3 029 | 79 takeovers logged |
| `keepall-careful-1/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `219999` (6 000–10 394) | converged at 5 248 (mini-eval) | 5 248 | 5 249 | 43 % | 90 | 1 571 | 90 takeovers logged |
| `keepall-careful-1/keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `01399999` (6 000–12 469) | converged at 7 200 (mini-eval) | 7 200 | 7 201 | 38 % | 107 | 3 141 | 107 takeovers logged |
| `keepall-careful-1/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `005999` (6 000–10 723) | converged at 5 645 (mini-eval) | 5 645 | 5 646 | 43 % | 57 | 3 640 | 57 takeovers logged |
| `keepall-careful-1/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0105999` (6 000–11 034) | converged at 6 018 (mini-eval) | 6 018 | 6 019 | 30 % | 50 | 3 977 | 50 takeovers logged |
| `keepall-careful-1/keepall_int01_s0` | intermediate | 0 | 93 % | 100 % | `0102799` (6 000–11 581) | converged at 6 501 (mini-eval) | 6 501 | 6 502 | 37 % | 64 | 4 496 | 64 takeovers logged |
| `keepall-careful-1/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `0018999` (6 000–11 461) | converged at 6 341 (mini-eval) | 6 341 | 6 342 | 28 % | 47 | 4 341 | 47 takeovers logged |
| `keepall-careful-1/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `008999` (6 000–10 264) | converged at 5 254 (mini-eval) | 5 254 | 5 255 | 49 % | 61 | 3 163 | 61 takeovers logged |
| `keepall-careful-1/keepall_nov00_s1` | novice | 1 | 74 % | 100 % | `0003749` (6 000–11 955) | converged at 7 065 (mini-eval) | 7 065 | 7 066 | 42 % | 59 | 5 024 | 59 takeovers logged |
| `keepall-careful-1/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `000552999` (6 000–14 336) | converged at 9 320 (mini-eval) | 9 320 | 9 321 | 52 % | 95 | 1 969 | 95 takeovers logged |
| `keepall-careful-1/keepall_nov01_s1` | novice | 1 | 89 % | 100 % | `00000789` (6 000–12 950) | converged at 7 866 (mini-eval) | 7 866 | 7 867 | 54 % | 83 | 5 867 | 83 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 100 % | 100 % | `0419999` (6 000–11 280) | converged at 6 210 (mini-eval) | 6 210 | 6 211 | 49 % | 99 | 4 211 | 99 takeovers logged; 44 % careless; 33 dropped (100 % of them careless); by oracle_filter 33 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `04199999` (6 000–12 191) | converged at 7 086 (mini-eval) | 7 086 | 7 087 | 40 % | 105 | 1 894 | 105 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `068999` (6 000–10 209) | converged at 5 076 (mini-eval) | 5 076 | 5 077 | 52 % | 96 | 2 274 | 96 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `00699999` (6 000–12 579) | converged at 7 260 (mini-eval) | 7 260 | 7 261 | 32 % | 89 | 971 | 89 takeovers logged; 31 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_int00_s0` | intermediate | 0 | 70 % | 100 % | `0028199` (6 000–11 187) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 44 % | 63 | 4 127 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 63 takeovers logged; 52 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `perfect-filter_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000399` (6 000–13 397) | converged at 8 333 (mini-eval) | 8 333 | 8 334 | 34 % | 76 | 6 326 | 76 takeovers logged; 37 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `000799999` (6 000–13 156) | converged at 7 971 (mini-eval) | 7 971 | 7 972 | 37 % | 73 | 3 929 | 73 takeovers logged; 38 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s1` | intermediate | 1 | 89 % | 100 % | `001006789` (6 000–13 898) | converged at 8 840 (mini-eval) | 8 840 | 8 841 | 34 % | 79 | 6 822 | 79 takeovers logged; 24 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_nov00_s0` | novice | 0 | 96 % | 100 % | `00129899` (6 000–12 318) | converged at 7 227 (mini-eval) | 7 227 | 7 228 | 46 % | 68 | 5 226 | 68 takeovers logged; 16 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 96 % | 44 % | `000069984` (6 000–14 473) | converged at 9 709 (mini-eval) | 9 709 | 9 710 | 50 % | 98 | 7 577 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 98 takeovers logged; 55 % careless; 45 dropped (100 % of them careless); by oracle_filter 45 |
| `perfect-filter_nov01_s0` | novice | 0 | 85 % | 100 % | `082599` (6 000–10 168) | converged at 5 355 (mini-eval) | 5 355 | 5 356 | 57 % | 59 | 2 216 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_nov01_s1` | novice | 1 | 93 % | 89 % | `00006898` (6 000–12 494) | converged at 7 643 (mini-eval) | 7 643 | 7 644 | 51 % | 78 | 5 537 | 78 takeovers logged; 40 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |

<!-- RUNS:TH END -->

<!-- RUNS:TS START -->
### Every run: Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study

*48 runs, 48 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful = never careless, final study = careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Careful-operator control and its rerun, standard campaign](figures/curves/TS.png)

*Careful-operator control and its rerun, standard campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, keepall-careful-1, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 8 (range 5–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 99 % | 96 %–100 % | 99 % | 0 % | 41 % | 4 828 |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 98 % | 81 %–100 % | 99 % | 0 % | 40 % | 4 015 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 2 / 3 / 7 | +3.1 pp | 1.000 | 1.000 | -0.7 pp (dropped nov01 s0: +44.4 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 2 / 2 / 8 | +1.5 pp | 1.000 | 0.625 | -0.0 pp (dropped nov01 s0: +18.5 pp) | no difference: under 3 pp on average |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 4 / 3 / 5 | +6.5 pp | 1.000 | 0.219 | +4.0 pp (dropped nov00 s1: +33.3 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 6 / 6 / 0 | −308 | 1.000 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 5 / 7 / 0 | −163 | 0.774 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 6 / 6 / 0 | −48 | 1.000 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 96/100, exp01 s1: 96/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 96/100, nov00 s1: 100/100, nov01 s0: 100/56, nov01 s1: 100/96 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 96/100, exp01 s1: 96/89, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 96/100, nov00 s1: 100/100, nov01 s0: 100/81, nov01 s1: 100/100 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | exp00 s0: 100/78, exp00 s1: 100/100, exp01 s0: 96/100, exp01 s1: 96/100, int00 s0: 100/93, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 96/100, nov00 s1: 100/67, nov01 s0: 100/100, nov01 s1: 100/74 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 12 | 2 | 7 108 | 5 001–10 030 | 7 472 | expert 5 649 (4/4), intermediate 7 663 (4/4), novice 9 054 (4/4) |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 12 | 4 | 7 354 | 5 004–10 456 | 7 379 | expert 5 618 (4/4), intermediate 6 910 (4/4), novice 9 084 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 4 / 5 / 3 | 0 / 0 | +3 | 1.000 | 0.910 | +375, p 1.000 (dropped nov01 s0: −4 083) | not distinguishable |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 2 / 3 / 7 | 0 / 0 | −93 | 1.000 | 0.625 | +165, p 1.000 (dropped int01 s1: −2 927) | not distinguishable |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 2 / 4 / 6 | 0 / 0 | −481 | 0.688 | 0.562 | −236, p 1.000 (dropped nov01 s1: −3 174) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `000499999` (6 000–14 453) | converged at 9 259 (mini-eval) | 9 259 | 9 260 | 47 % | 153 | 2 538 | 153 takeovers logged; 35 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02999999` (6 000–12 471) | converged at 7 254 (mini-eval) | 7 254 | 7 255 | 37 % | 99 | 2 972 | 99 takeovers logged; 41 % careless |
| `keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `00186999` (6 000–12 022) | converged at 6 897 (mini-eval) | 6 897 | 6 898 | 42 % | 107 | 4 894 | 107 takeovers logged; 25 % careless |
| `keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 297) | converged at 5 489 (mini-eval) | 5 489 | 5 490 | 46 % | 92 | 3 353 | 92 takeovers logged; 34 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 89 % | `00109998` (6 000–12 211) | converged at 7 144 (mini-eval) | 7 144 | 7 145 | 44 % | 72 | 5 140 | 72 takeovers logged; 50 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0060999` (6 000–11 073) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 40 % | 55 | 4 010 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 55 takeovers logged; 42 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 600) | converged at 7 450 (mini-eval) | 7 450 | 7 451 | 43 % | 76 | 3 441 | 76 takeovers logged; 37 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00048999` (6 000–12 340) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 23 % | 47 | 2 421 | 47 takeovers logged; 17 % careless |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `000799999` (6 000–14 590) | converged at 9 381 (mini-eval) | 9 381 | 9 382 | 40 % | 82 | 5 369 | 82 takeovers logged; 13 % careless |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `020147999` (6 000–14 661) | converged at 9 533 (mini-eval) | 9 533 | 9 534 | 50 % | 91 | 3 424 | 91 takeovers logged; 52 % careless |
| `keepall_nov01_s0` | novice | 0 | 56 % | 100 % | `000069` (6 000–10 996) | converged at 5 947 (mini-eval) | 5 947 | 5 948 | 48 % | 54 | 3 944 | best window and last checkpoint differ by 44 pp; 54 takeovers logged; 35 % careless |
| `keepall_nov01_s1` | novice | 1 | 96 % | 100 % | `011019899` (6 000–13 283) | converged at 8 219 (mini-eval) | 8 219 | 8 220 | 45 % | 78 | 6 205 | 78 takeovers logged; 40 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `0008999` (6 000–11 369) | converged at 6 260 (mini-eval) | 6 260 | 6 261 | 40 % | 86 | 4 256 | 86 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02799999` (6 000–12 251) | converged at 7 108 (mini-eval) | 7 108 | 7 109 | 39 % | 118 | 2 392 | 118 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 96 % | 100 % | `359899` (6 000–10 121) | converged at 5 001 (mini-eval) | 5 001 | 5 002 | 49 % | 92 | 1 078 | 92 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `02899` (6 000–9 847) | converged at 5 038 (mini-eval) | 5 038 | 5 039 | 39 % | 80 | 2 421 | 80 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `300439999` (6 000–13 389) | converged at 8 245 (mini-eval) | 8 245 | 8 246 | 39 % | 92 | 6 233 | 92 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `00002999` (6 000–12 167) | converged at 7 067 (mini-eval) | 7 067 | 7 068 | 29 % | 54 | 5 061 | 54 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 154) | converged at 7 081 (mini-eval) | 7 081 | 7 082 | 41 % | 74 | 2 276 | 74 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000519999` (6 000–13 829) | converged at 8 613 (mini-eval) | 8 613 | 8 614 | 27 % | 68 | 4 595 | 68 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 96 % | 89 % | `02000998` (6 000–12 196) | converged at 7 109 (mini-eval) | 7 109 | 7 110 | 54 % | 75 | 5 097 | 75 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `000019999` (6 000–13 374) | converged at 8 284 (mini-eval) | 8 284 | 8 285 | 42 % | 68 | 6 281 | 68 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0007889999` (6 000–15 142) | converged at 10 030 (mini-eval) | 10 030 | 10 031 | 41 % | 84 | 6 011 | 84 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `040079999` (6 000–14 970) | converged at 9 825 (mini-eval) | 9 825 | 9 826 | 46 % | 92 | 5 711 | 92 takeovers logged |
| `keepall-careful-1/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `02959999` (6 000–12 139) | converged at 7 104 (mini-eval) | 7 104 | 7 105 | 48 % | 132 | 1 545 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 132 takeovers logged |
| `keepall-careful-1/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `026999` (6 000–10 452) | converged at 5 344 (mini-eval) | 5 344 | 5 345 | 32 % | 74 | 3 340 | 74 takeovers logged |
| `keepall-careful-1/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `027999` (6 000–10 120) | converged at 5 004 (mini-eval) | 5 004 | 5 005 | 40 % | 81 | 1 889 | 81 takeovers logged |
| `keepall-careful-1/keepall_exp01_s1` | expert | 1 | 89 % | 100 % | `000789` (6 000–11 000) | converged at 5 892 (mini-eval) | 5 892 | 5 893 | 37 % | 94 | 3 887 | 94 takeovers logged |
| `keepall-careful-1/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000999` (6 000–12 670) | converged at 7 603 (mini-eval) | 7 603 | 7 604 | 42 % | 90 | 5 601 | 90 takeovers logged |
| `keepall-careful-1/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0003999` (6 000–11 314) | converged at 6 217 (mini-eval) | 6 217 | 6 218 | 42 % | 68 | 4 216 | 68 takeovers logged |
| `keepall-careful-1/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `000899999` (6 000–14 650) | converged at 9 352 (mini-eval) | 9 352 | 9 353 | 35 % | 84 | 5 314 | 84 takeovers logged |
| `keepall-careful-1/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000999` (6 000–10 728) | converged at 5 686 (mini-eval) | 5 686 | 5 687 | 37 % | 57 | 3 676 | 57 takeovers logged |
| `keepall-careful-1/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00036999` (6 000–12 850) | converged at 7 719 (mini-eval) | 7 719 | 7 720 | 40 % | 70 | 3 677 | 70 takeovers logged |
| `keepall-careful-1/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `0000088999` (6 000–15 505) | converged at 10 433 (mini-eval) | 10 433 | 10 434 | 36 % | 85 | 4 143 | 85 takeovers logged |
| `keepall-careful-1/keepall_nov01_s0` | novice | 0 | 81 % | 89 % | `00000688` (6 000–12 812) | converged at 7 735 (mini-eval) | 7 735 | 7 736 | 53 % | 84 | 5 725 | 84 takeovers logged |
| `keepall-careful-1/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `0000539999` (6 000–15 666) | converged at 10 456 (mini-eval) | 10 456 | 10 457 | 37 % | 75 | 6 434 | 75 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 78 % | 100 % | `046489` (6 000–11 000) | converged at 6 011 (mini-eval) | 6 011 | 6 012 | 57 % | 107 | 3 954 | 107 takeovers logged; 41 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `0109999` (6 000–11 077) | converged at 5 948 (mini-eval) | 5 948 | 5 949 | 48 % | 95 | 3 949 | 95 takeovers logged; 43 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `02469999` (6 000–12 264) | converged at 7 044 (mini-eval) | 7 044 | 7 045 | 35 % | 108 | 2 800 | 108 takeovers logged; 25 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 229) | converged at 5 166 (mini-eval) | 5 166 | 5 167 | 46 % | 88 | 3 132 | 88 takeovers logged; 31 % careless; 19 dropped (100 % of them careless); by oracle_filter 19 |
| `perfect-filter_int00_s0` | intermediate | 0 | 93 % | 89 % | `000008898` (6 000–13 170) | converged at 8 102 (mini-eval) | 8 102 | 8 103 | 40 % | 87 | 6 103 | 87 takeovers logged; 43 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_int00_s1` | intermediate | 1 | 100 % | 100 % | `007889999` (6 000–14 586) | converged at 9 471 (mini-eval) | 9 471 | 9 472 | 28 % | 69 | 5 436 | 69 takeovers logged; 39 % careless; 27 dropped (100 % of them careless); by oracle_filter 27 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `0030999` (6 000–11 395) | converged at 6 585 (mini-eval) | 6 585 | 6 586 | 40 % | 62 | 4 542 | 62 takeovers logged; 39 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (6 000–12 027) | converged at 6 963 (mini-eval) | 6 963 | 6 964 | 29 % | 53 | 4 961 | 53 takeovers logged; 17 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_nov00_s0` | novice | 0 | 100 % | 100 % | `0015999` (6 000–11 492) | converged at 6 660 (mini-eval) | 6 660 | 6 661 | 45 % | 58 | 4 589 | 58 takeovers logged; 19 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 67 % | 89 % | `00004198` (6 000–12 760) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 60 % | 86 | 3 757 | 86 takeovers logged; 53 % careless; 39 dropped (100 % of them careless); by oracle_filter 39 |
| `perfect-filter_nov01_s0` | novice | 0 | 100 % | 100 % | `01189999` (6 000–12 115) | converged at 7 299 (mini-eval) | 7 299 | 7 300 | 52 % | 75 | 2 968 | 75 takeovers logged; 29 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_nov01_s1` | novice | 1 | 74 % | 100 % | `0001299` (6 000–11 687) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 59 % | 73 | 4 638 | 73 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |

<!-- RUNS:TS END -->
