# Ensemble-fix ablation — results (first training machine, November 2026)

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Ensemble-fix ablation (new stack):** 96 runs, all with a result. Driven by a single pair (shrinks or reverses without it): warm start + LR/2 vs first ensemble (K 10, M 2) (-4.0 pp, 3/5/4); fixed ensemble (all four) vs first ensemble (K 10, M 2) (-4.0 pp, 2/5/5); with warm start vs HIL-SERL (+3.1 pp, 4/2/6); HIL-SERL with warm start vs HIL-SERL (-3.7 pp, 4/3/5). The other 5 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: with warm start vs first ensemble (K 10, M 2): first success without help sooner in 12 of 12 pairs (p < 0.001); with warm start vs HIL-SERL: first success without help sooner in 10 of 12 pairs (p 0.039); HIL-SERL with warm start vs HIL-SERL: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 96 of 96 valid runs converged; first ensemble (K 10, M 2) vs HIL-SERL sooner in 6 of 12 pairs (p 0.031); with warm start vs HIL-SERL sooner in 9 of 12 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Ensemble-fix ablation: main arms](figures/curves/ABL-a.png)

*Ensemble-fix ablation: main arms (first machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Ensemble-fix ablation: the other changes](figures/curves/ABL-b.png)

*Ensemble-fix ablation: the other changes (first machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
<!-- RUNS-SUMMARY END -->

*Analysed 2026-11-10 from the campaign report, and **completed 2026-11-14 from the full run folder** (the user's slim
export, `ensemble_fix_ablation_slim_2026-11-13.tgz`).*

- Data: `results/first_machine/2026-11_ensemble_fix_ablation/` (campaign layout: `campaign.json`, `checkpoints/`,
  `eval_runs/`, `aqi_logs/`, `logs/`, `report/`); the originals are in `results/_received/`.
- Analysis: `results/analysis/scripts/ablation_full_analysis.py` (output `results/analysis/outputs/ablation_full_analysis.txt`)
  and `ablation_analysis.py` (from the report).
- Plan and arms: [`../ensemble_fix_ablation.md`](../ensemble_fix_ablation.md).

## 1. What ran

| | |
|---|---|
| campaign | 8 arms × 6 operators (3 experts, 3 intermediates) × 2 seeds = **96 runs**, all finished and converged |
| setting | cuboid peg, budget 30 000 steps, the new stack (rotation control, twist channel, mini-eval stop, one learner update per step), the standard ruler (9 poses, best window of 3 over the kept checkpoints) |

| arm | critics K | target M | warm start | learning rate | question |
|---|---|---|---|---|---|
| `ens` | 10 | min of 2 | – | 3e-4 | the first version |
| `ens-m1` | 10 | 1 | – | 3e-4 | de-pessimisation alone |
| `ens-k8` | 8 | min of 2 | – | 3e-4 | fewer critics alone |
| `ens-wu` | 10 | min of 2 | 5 000 | 3e-4 | warm start alone |
| `ens-wu-lr` | 10 | min of 2 | 5 000 | 1.5e-4 | warm start + halved learning rate |
| `ens-fix` | 8 | 1 | 5 000 | 1.5e-4 | the full fix |
| `hilserl` | 2 | – | – | 3e-4 | plain HIL-SERL |
| `hilserl-wu` | 2 | – | 5 000 | 3e-4 | HIL-SERL with warm start |

**Checked against the run folder:**
- The settings match `campaign.json` and every run's own learner command line.
- All runs ran at one update per step.
- None of the 300 logs contains an error.

## 2. Results

| arm | ruler (best window) | last checkpoint | stable (lowest of last 3) | first unaided success (median steps) | converged at (median) | operator share |
|---|---|---|---|---|---|---|
| first version `ens` | 95.4 % | 96.3 % | 88 % | 4 838 | 7 064 | 34.9 % |
| de-pessimisation `ens-m1` | 96.6 % | 100 % | 92 % | 4 698 | 8 038 | 36.3 % |
| fewer critics `ens-k8` | 96.0 % | 99.1 % | 89 % | 4 502 | 6 750 | 35.1 % |
| **warm start `ens-wu`** | 96.6 % | 97.2 % | 89 % | **3 411** | 6 289 | 38.2 % |
| warm start + LR `ens-wu-lr` | 91.4 % | 98.1 % | 75 % | 3 817 | 6 130 | 35.4 % |
| full fix `ens-fix` | 91.4 % | 99.1 % | 75 % | 4 414 | 6 421 | 37.5 % |
| HIL-SERL | 93.5 % | 100 % | 82 % | 5 272 | 8 612 | 39.1 % |
| HIL-SERL + warm start | 89.8 % | 96.3 % | 79 % | 6 268 | 9 538 | 38.4 % |

**Learning speed on the ruler.** Success of the policy alone at fixed training budgets (environment steps; for the
warm-started arms, checkpoint step minus the 5 000 warm-start steps). After a run stopped, its last score is carried
forward.

| arm | 2 000 | 4 000 | 6 000 | 8 000 | 10 000 |
|---|---|---|---|---|---|
| first version | 11 % | 42 % | 84 % | 96 % | 96 % |
| de-pessimisation | 6 % | 28 % | 69 % | 92 % | 99 % |
| fewer critics | 1 % | 49 % | 99 % | 99 % | 99 % |
| **warm start** | 13 % | **78 %** | **95 %** | 97 % | 97 % |
| warm start + LR | 7 % | 69 % | 90 % | 98 % | 98 % |
| full fix | 28 % | 50 % | 79 % | 90 % | 99 % |
| HIL-SERL | 5 % | 23 % | 71 % | 90 % | 93 % |
| HIL-SERL + warm start | 4 % | 18 % | 30 % | 77 % | 88 % |

### Paired comparisons (12 pairs, sign test)

**The final policy:** at the last checkpoint every arm scores 96–100 %, and no arm differs from any other (all p ≥ 0.5).
The same holds for the ruler's best window and for stability.

**Speed: the warm start is what helps an ensemble.**
- First unaided success: the warm-started ensemble got there before the first version in **all 12 pairs**
  (p < 0.001), and before HIL-SERL in 10 of 12 (p = 0.039).
- Ruler at 4 000 steps:
  - warm start ahead of HIL-SERL in 11 of 12 pairs (p = 0.006);
  - warm start + LR ahead of HIL-SERL in 10 of 11 (p = 0.012);
  - full fix ahead of HIL-SERL in 7 of 7 (p = 0.016).
- **De-pessimisation does not help.** Alone it learns more slowly than the warm start: behind at 4 000 steps in 10 of
  11 pairs, p = 0.012. Added to the warm start (in the full fix) it does not make learning faster. Against the warm
  start alone, the full fix is behind more often than ahead at 4 000 and 6 000 steps (7 / 3 and 5 / 1 of the pairs
  that differ), but not significantly.
- Fewer critics (8 instead of 10) and the halved learning rate show no clear effect.
- Steps to converge, from the report: every warm-started ensemble converges sooner than HIL-SERL (10–11 of 12 pairs,
  p ≤ 0.039).

**The warm start slows plain HIL-SERL down.**
- Its first unaided success came later than without it in 10 of 12 pairs (p = 0.039).
- On the ruler at 6 000 steps it reaches 30 against 71 %, and it is behind the first ensemble version in 10 of 11
  pairs (p = 0.012).
- Why is open. A guess: two critics pre-trained only on successful demonstrations start overconfident and must first
  unlearn that online. The learner logs (critic loss after the warm start) can check this.

**Human effort:** the first version and the 8-critic version need less help than HIL-SERL (−5 and −3 points, both
10 / 2, p = 0.039).

**Teacher dependency:** none (ICC 0 for most arms; 0.65 for warm start + LR comes from one intermediate's two runs).

### The low runs

13 runs scored below 80 % on the ruler. With the scores per checkpoint now available:
- **11 were still unstable when training stopped.** Their last checkpoint scored 88–100 %, but the 3-checkpoint window
  also caught earlier, bad checkpoints. Examples (score at environment step):
  - HIL-SERL, expert 2, seed 0: 55 % at 2 000, 0 % at 3 000, 88 % at 4 000, 0 % at 5 000, 100 % at 6 000;
  - full fix, intermediate 2, seed 1: 88 % at 7 000, 0 % at 8 000, 100 % at 9 000.
- **2 were genuinely weak at the stop:**
  - the first version, intermediate 0, seed 1, ended at 78 %;
  - HIL-SERL + warm start, intermediate 1, seed 0, ended at 67 %.

So the ruler's best-of-3 window mostly measures whether a run stopped right after it learned. That is the same finding
as on the second machine.

### The score audit

The label here is episode success: the operator is consistent, so there is no careless label.

| arm | target | critics' comparison | with timing controls | behavioural score | time-only yardstick |
|---|---|---|---|---|---|
| first version | min of 2 | 0.56 | 0.53–0.56 | 0.67 | 0.72 |
| fewer critics | min of 2 | 0.53 | 0.49–0.55 | 0.69 | 0.69 |
| de-pessimisation | 1 | 0.37 | 0.34–0.40 | 0.65 | 0.73 |
| warm start | min of 2 | 0.35 | 0.35–0.39 | 0.71 | 0.76 |
| warm start + LR | min of 2 | 0.40 | 0.40–0.43 | 0.67 | 0.70 |
| full fix | 1 | 0.34 | 0.31–0.35 | 0.63 | 0.73 |

- The **critics' comparison** sits at chance in the two arms without a warm start and with the pessimistic target. It
  points the wrong way (0.31–0.43) in the de-pessimised arms and the warm-started arms, under every timing and
  difficulty control.
- That fits the explanation on page 24 of the deck: when the critics are optimistic about the robot's own actions
  (single-critic target, or trained early on the demonstrations), the robot's move is over-rated and the correction
  loses. **A hint, not a proof:** 12 runs per arm, label = episode success.
- The **behavioural score** against episode success is again no better than a clock that only knows when the takeover
  happened (findings F4/F7). The clean test is the careless operator on the second machine, where it reaches 0.76.

## 3. What it means

1. **The first version no longer fails, so the ablation can't say which change "fixed" the old problem.**
   - On the new stack the first ensemble (10 critics, pessimistic target, no warm start) reaches 96 % at its last
     checkpoint and learns faster than HIL-SERL.
   - On the old stack its loss was small: for experts and intermediates, 79 against 92 %, but 3 wins and 3 losses,
     p = 1.0. Its clearest symptom was slower convergence (later in 7 of 8 pairs, p = 0.07), and that has reversed.
2. **Ruled out: less learning per step.** On the old stack the 10-critic ensemble and HIL-SERL both got 0.45 learner
   updates per step (W&B export).
3. **What changed between the stacks** is several things at once:
   - the operator turns the peg;
   - one update per step;
   - the mini-eval stop;
   - a 30 000-step budget.

   Which of these removed the problem is open; a ladder adding one change at a time would answer it.
4. **What the ablation shows on the new stack:**
   - **For the final policy, none of the four changes is needed:** every arm ends at 96–100 %.
   - **For speed, the warm start is the one change that matters.** The warm start alone is at least as fast as the
     full fix.
   - **De-pessimisation, once thought to be the main fix, does not help;** alone it slows the early phase.
   - The fastest ensemble here is the **pessimistic target with the warm start** (`ens-wu`): 78 % already at 4 000
     steps, and the only arm with no run below 89 % on the ruler.
   - The warm start helps ensembles but slows plain HIL-SERL.
   - Ensembles need slightly less help than HIL-SERL.
5. **The two machines agree on the new stack.**

   | | first machine | second machine (comprehensive study) |
   |---|---|---|
   | HIL-SERL, ruler success | 93.5 % | 93.5 % |
   | HIL-SERL, steps to converge | about 8 600 | about 7 600 |
   | HIL-SERL, operator share | 39 % | 39 % |
   | full fix, ruler success | 91.4 % | 98.5 % |
   | full fix, steps to converge | about 6 400 | about 7 400 |

   With one update per step the two machines give the same level, unlike the old stack (finding F3).

## 4. Consequences for the deck and the thesis

- **Page 20** ("the first ensemble extension lost to HIL-SERL – four changes fix it"): true only for the old stack, and
  even there the success gap was not significant for experts and intermediates. Suggested wording: "slower convergence
  on the old stack, gone on the new stack; there, the warm start is what speeds an ensemble up".
- **Page 21** (the fixed ensemble matches HIL-SERL): confirmed on both machines on the new stack.
- **Thesis:**
  - report that no part of the fix is needed for final success on the new stack;
  - the warm start alone makes ensembles learn faster, and de-pessimisation adds nothing;
  - the warm start slows plain HIL-SERL;
  - the counterfactual result above supports the bias explanation of page 24.
- **For later campaigns:** the warm-started ensemble with the pessimistic target (`ens-wu`) is a sound default for the
  ensemble base on the new stack. It would be worth confirming on the second machine before switching.

## 5. Measurement

- **Everything is at the ceiling for the final policy.** Speed and effort separate the methods.
- **The best-of-3 window clashes with the early stop** (11 of the 13 low runs).
- Ruler success at fixed budgets, as in the table above, is the measure that showed the effects here.
- For future campaigns:
  - keep the budget checkpoints (2 000 / 4 000 / 6 000 / 8 000 environment steps), which `checkpoint_keep 12` can
    delete;
  - map learner to environment steps;
  - score the final policy with more attempts.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:ABL START -->
### Every run: Ensemble-fix ablation (new stack)

*96 runs, 96 with a ruler result; first machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); ens-fix, ens-wu, ens-wu-lr, hilserl-wu start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 12 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 10 (range 6–12) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| first ensemble (K 10, M 2) (`ens`) | 12 | 95 % | 74 %–100 % | 96 % | 4 % | 35 % | 4 838 |
| with M 1 (`ens-m1`) | 12 | 97 % | 81 %–100 % | 100 % | 4 % | 36 % | 4 699 |
| with K 8 (`ens-k8`) | 12 | 96 % | 63 %–100 % | 99 % | 2 % | 35 % | 4 502 |
| with warm start (`ens-wu`) | 12 | 97 % | 89 %–100 % | 97 % | 7 % | 38 % | 3 412 |
| warm start + LR/2 (`ens-wu-lr`) | 12 | 91 % | 67 %–100 % | 98 % | 2 % | 35 % | 3 818 |
| fixed ensemble (all four) (`ens-fix`) | 12 | 91 % | 67 %–100 % | 99 % | 13 % | 38 % | 4 415 |
| HIL-SERL (`hilserl`) | 12 | 94 % | 67 %–100 % | 100 % | 13 % | 39 % | 5 273 |
| HIL-SERL with warm start (`hilserl-wu`) | 12 | 90 % | 44 %–100 % | 96 % | 15 % | 38 % | 6 269 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| with M 1 vs first ensemble (K 10, M 2) | 12 | 2 / 3 / 7 | +1.2 pp | 1.000 | 0.812 | -1.0 pp (dropped exp00 s1: +25.9 pp) | no difference: under 3 pp on average |
| with K 8 vs first ensemble (K 10, M 2) | 12 | 3 / 4 / 5 | +0.6 pp | 1.000 | 0.953 | +4.0 pp (dropped int02 s1: -37.0 pp) | no difference: under 3 pp on average |
| with warm start vs first ensemble (K 10, M 2) | 12 | 2 / 4 / 6 | +1.2 pp | 0.688 | 0.938 | -1.0 pp (dropped exp00 s1: +25.9 pp) | no difference: under 3 pp on average |
| warm start + LR/2 vs first ensemble (K 10, M 2) | 12 | 3 / 5 / 4 | -4.0 pp | 0.727 | 0.445 | -1.3 pp (dropped int02 s0: -33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | 12 | 2 / 5 / 5 | -4.0 pp | 0.453 | 0.375 | -1.3 pp (dropped int02 s1: -33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 4 / 2 / 6 | +1.9 pp | 0.688 | 0.844 | -1.0 pp (dropped exp02 s0: +33.3 pp) | no difference: under 3 pp on average |
| with warm start vs HIL-SERL | 12 | 4 / 2 / 6 | +3.1 pp | 0.688 | 0.562 | +0.3 pp (dropped exp02 s0: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| fixed ensemble (all four) vs HIL-SERL | 12 | 4 / 4 / 4 | -2.2 pp | 1.000 | 0.711 | +0.7 pp (dropped int02 s1: -33.3 pp) | no difference: under 3 pp on average |
| HIL-SERL with warm start vs HIL-SERL | 12 | 4 / 3 / 5 | -3.7 pp | 1.000 | 1.000 | +1.0 pp (dropped int01 s0: -55.6 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| with M 1 vs first ensemble (K 10, M 2) | 12 | 6 / 6 / 0 | −105 | 1.000 |
| with K 8 vs first ensemble (K 10, M 2) | 12 | 7 / 5 / 0 | +158 | 0.774 |
| with warm start vs first ensemble (K 10, M 2) | 12 | 12 / 0 / 0 | +1 597 | < 0.001 |
| warm start + LR/2 vs first ensemble (K 10, M 2) | 12 | 8 / 4 / 0 | +871 | 0.388 |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | 12 | 6 / 6 / 0 | +398 | 1.000 |
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 6 / 6 / 0 | +472 | 1.000 |
| with warm start vs HIL-SERL | 12 | 10 / 2 / 0 | +2 069 | 0.039 |
| fixed ensemble (all four) vs HIL-SERL | 12 | 9 / 3 / 0 | +870 | 0.146 |
| HIL-SERL with warm start vs HIL-SERL | 12 | 2 / 10 / 0 | −1 075 | 0.039 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| with M 1 vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 81/100, exp02 s1: 96/100, int00 s0: 89/100, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 93/93, int02 s0: 100/100, int02 s1: 100/100 |
| with K 8 vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 96/100, int00 s0: 96/100, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 100/93, int02 s0: 96/100, int02 s1: 63/100 |
| with warm start vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 89/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 93/93, int02 s0: 96/100, int02 s1: 89/100 |
| warm start + LR/2 vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 96/100, exp02 s1: 100/100, int00 s0: 70/100, int00 s1: 100/78, int01 s0: 96/100, int01 s1: 100/93, int02 s0: 67/100, int02 s1: 67/100 |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 74/100, exp02 s0: 89/100, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 78/78, int01 s0: 100/100, int01 s1: 100/93, int02 s0: 96/100, int02 s1: 67/100 |
| first ensemble (K 10, M 2) vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 74/100, exp01 s0: 100/89, exp01 s1: 100/100, exp02 s0: 100/67, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 78/96, int01 s0: 100/100, int01 s1: 93/85, int02 s0: 100/85, int02 s1: 100/100 |
| with warm start vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 89/89, exp01 s1: 100/100, exp02 s0: 100/67, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 100/96, int01 s0: 100/100, int01 s1: 93/85, int02 s0: 96/85, int02 s1: 89/100 |
| fixed ensemble (all four) vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 74/100, exp02 s0: 89/67, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 78/96, int01 s0: 100/100, int01 s1: 100/85, int02 s0: 96/85, int02 s1: 67/100 |
| HIL-SERL with warm start vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/100, exp02 s0: 63/67, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/96, int01 s0: 44/100, int01 s1: 100/85, int02 s0: 100/85, int02 s1: 70/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| first ensemble (K 10, M 2) (`ens`) | 12 | 12 | 1 | 7 064 | 5 519–9 025 | 7 214 | expert 7 176 (6/6), intermediate 6 613 (6/6) |
| with M 1 (`ens-m1`) | 12 | 12 | 1 | 8 038 | 5 873–11 696 | 8 341 | expert 6 710 (6/6), intermediate 9 752 (6/6) |
| with K 8 (`ens-k8`) | 12 | 12 | 3 | 6 750 | 5 294–8 160 | 6 825 | expert 6 168 (6/6), intermediate 7 364 (6/6) |
| with warm start (`ens-wu`) | 12 | 12 | 4 | 6 289 | 5 007–8 670 | 6 466 | expert 6 289 (6/6), intermediate 6 586 (6/6) |
| warm start + LR/2 (`ens-wu-lr`) | 12 | 12 | 6 | 6 130 | 5 009–8 932 | 6 224 | expert 5 464 (6/6), intermediate 6 474 (6/6) |
| fixed ensemble (all four) (`ens-fix`) | 12 | 12 | 5 | 6 421 | 5 009–10 470 | 6 953 | expert 5 382 (6/6), intermediate 7 382 (6/6) |
| HIL-SERL (`hilserl`) | 12 | 12 | 1 | 8 612 | 5 736–12 586 | 8 435 | expert 7 276 (6/6), intermediate 9 476 (6/6) |
| HIL-SERL with warm start (`hilserl-wu`) | 12 | 12 | 0 | 9 538 | 7 389–12 693 | 9 771 | expert 9 112 (6/6), intermediate 9 538 (6/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| with M 1 vs first ensemble (K 10, M 2) | 12 | 1 / 6 / 5 | 0 / 0 | −1 127 | 0.125 | 0.109 | −778, p 0.219 (dropped int00 s0: −4 963) | suggestive, not significant |
| with K 8 vs first ensemble (K 10, M 2) | 12 | 5 / 2 / 5 | 0 / 0 | +389 | 0.453 | 0.297 | +181, p 0.688 (dropped exp01 s1: +2 677) | not distinguishable |
| with warm start vs first ensemble (K 10, M 2) | 12 | 5 / 2 / 5 | 0 / 0 | +749 | 0.453 | 0.156 | +577, p 0.688 (dropped exp02 s1: +2 639) | not distinguishable |
| warm start + LR/2 vs first ensemble (K 10, M 2) | 12 | 6 / 1 / 5 | 0 / 0 | +990 | 0.125 | 0.078 | +736, p 0.219 (dropped exp02 s1: +3 787) | suggestive, not significant |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | 12 | 3 / 4 / 5 | 0 / 0 | +262 | 1.000 | 0.578 | +28, p 0.688 (dropped exp01 s1: +2 827) | not distinguishable |
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 6 / 0 / 6 | 0 / 0 | +1 220 | 0.031 | 0.031 | +778, p 0.062 (dropped int00 s1: +6 093) | consistent: holds pair by pair and without the most extreme pair |
| with warm start vs HIL-SERL | 12 | 9 / 0 / 3 | 0 / 0 | +1 969 | 0.004 | 0.004 | +1 792, p 0.008 (dropped int00 s1: +3 916) | consistent: holds pair by pair and without the most extreme pair |
| fixed ensemble (all four) vs HIL-SERL | 12 | 6 / 1 / 5 | 0 / 0 | +1 482 | 0.125 | 0.078 | +1 095, p 0.219 (dropped int00 s1: +5 745) | suggestive, not significant |
| HIL-SERL with warm start vs HIL-SERL | 12 | 2 / 8 / 2 | 0 / 0 | −1 336 | 0.109 | 0.131 | −867, p 0.180 (dropped exp01 s0: −6 497) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ens_exp00_s0` | expert | 0 | 100 % | 100 % | `05099999` (1 000–7 093) | converged at 7 145 (mini-eval) | 7 145 | 7 146 | 33 % | 104 | 2 156 | 104 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 14 |
| `ens_exp00_s1` | expert | 1 | 74 % | 100 % | `0202389` (1 000–6 985) | converged at 6 984 (mini-eval) | 6 984 | 6 985 | 28 % | 81 | 4 973 | 81 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 9 |
| `ens_exp01_s0` | expert | 0 | 100 % | 78 % | `009997` (1 000–5 508) | converged at 5 519 (mini-eval) | 5 519 | 5 520 | 38 % | 84 | 3 516 | 84 takeovers logged; 9 flagged by the filters but kept (this mode only logs them); by safety_veto 9 |
| `ens_exp01_s1` | expert | 1 | 100 % | 100 % | `000036999` (1 000–8 540) | converged at 8 555 (mini-eval) | 8 555 | 8 556 | 36 % | 138 | 6 555 | 138 takeovers logged; 31 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 16 |
| `ens_exp02_s0` | expert | 0 | 100 % | 100 % | `00009999` (1 000–7 199) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 36 % | 114 | 5 205 | 114 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 5 |
| `ens_exp02_s1` | expert | 1 | 100 % | 100 % | `0016999999` (1 000–9 020) | converged at 9 025 (mini-eval) | 9 025 | 9 026 | 35 % | 131 | 5 011 | 131 takeovers logged; 39 flagged by the filters but kept (this mode only logs them); by outcome_filter 24, safety_veto 15 |
| `ens_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000999` (1 000–6 659) | converged at 6 733 (mini-eval) | 6 733 | 6 734 | 22 % | 46 | 4 704 | 46 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 7 |
| `ens_int00_s1` | intermediate | 1 | 78 % | 78 % | `0103867` (1 000–6 181) | converged at 6 493 (mini-eval) | 6 493 | 6 494 | 37 % | 67 | 4 485 | 67 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 20, safety_veto 7 |
| `ens_int01_s0` | intermediate | 0 | 100 % | 100 % | `030031999` (1 000–8 624) | converged at 8 633 (mini-eval) | 8 633 | 8 634 | 34 % | 75 | 6 633 | 75 takeovers logged; 40 flagged by the filters but kept (this mode only logs them); by outcome_filter 27, safety_veto 13 |
| `ens_int01_s1` | intermediate | 1 | 93 % | 100 % | `0017799` (1 000–6 050) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 39 % | 65 | 4 093 | 65 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 9 |
| `ens_int02_s0` | intermediate | 0 | 100 % | 100 % | `000999` (1 000–5 874) | converged at 6 066 (mini-eval) | 6 066 | 6 067 | 44 % | 61 | 3 897 | 61 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 12 |
| `ens_int02_s1` | intermediate | 1 | 100 % | 100 % | `011009999` (1 000–8 067) | converged at 8 076 (mini-eval) | 8 076 | 8 077 | 38 % | 88 | 6 070 | 88 takeovers logged; 34 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 18 |
| `ens-m1_exp00_s0` | expert | 0 | 100 % | 100 % | `050088999` (1 000–8 817) | converged at 8 831 (mini-eval) | 8 831 | 8 832 | 27 % | 114 | 4 827 | 114 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 13 |
| `ens-m1_exp00_s1` | expert | 1 | 100 % | 100 % | `0102999` (1 000–6 800) | converged at 6 825 (mini-eval) | 6 825 | 6 826 | 35 % | 108 | 4 803 | 108 takeovers logged; 36 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 19 |
| `ens-m1_exp01_s0` | expert | 0 | 100 % | 100 % | `004999` (1 000–5 760) | converged at 5 873 (mini-eval) | 5 873 | 5 874 | 49 % | 120 | 3 746 | 120 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by safety_veto 10, outcome_filter 7 |
| `ens-m1_exp01_s1` | expert | 1 | 100 % | 100 % | `0000059999` (1 000–9 737) | converged at 9 743 (mini-eval) | 9 743 | 9 744 | 28 % | 131 | 5 742 | 131 takeovers logged; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 14, safety_veto 14 |
| `ens-m1_exp02_s0` | expert | 0 | 81 % | 100 % | `0003499` (1 000–6 325) | converged at 6 390 (mini-eval) | 6 390 | 6 391 | 45 % | 112 | 4 353 | 112 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 2 |
| `ens-m1_exp02_s1` | expert | 1 | 96 % | 100 % | `0000989` (1 000–6 586) | converged at 6 595 (mini-eval) | 6 595 | 6 596 | 39 % | 108 | 4 595 | 108 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 11 |
| `ens-m1_int00_s0` | intermediate | 0 | 89 % | 100 % | `003000809879` (1 000–11 433) | converged at 11 696 (mini-eval) | 11 696 | 11 697 | 28 % | 87 | 7 476 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 87 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 31, safety_veto 11 |
| `ens-m1_int00_s1` | intermediate | 1 | 100 % | 100 % | `00300099999` (1 000–10 131) | converged at 10 131 (mini-eval) | 10 131 | 10 132 | 33 % | 90 | 6 086 | 90 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 28, safety_veto 14 |
| `ens-m1_int01_s0` | intermediate | 0 | 100 % | 100 % | `00000099999` (1 000–10 746) | converged at 10 978 (mini-eval) | 10 978 | 10 979 | 37 % | 108 | 6 826 | 108 takeovers logged; 51 flagged by the filters but kept (this mode only logs them); by outcome_filter 30, safety_veto 21 |
| `ens-m1_int01_s1` | intermediate | 1 | 93 % | 100 % | `0009889` (1 000–6 407) | converged at 6 414 (mini-eval) | 6 414 | 6 415 | 38 % | 66 | 4 412 | 66 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 8 |
| `ens-m1_int02_s0` | intermediate | 0 | 100 % | 100 % | `0030099999` (1 000–9 210) | converged at 9 372 (mini-eval) | 9 372 | 9 373 | 45 % | 107 | 3 304 | 107 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 19 |
| `ens-m1_int02_s1` | intermediate | 1 | 100 % | 100 % | `00279999` (1 000–7 197) | converged at 7 244 (mini-eval) | 7 244 | 7 245 | 33 % | 67 | 2 393 | 67 takeovers logged; 34 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 11 |
| `ens-k8_exp00_s0` | expert | 0 | 100 % | 100 % | `008999` (1 000–5 276) | converged at 5 294 (mini-eval) | 5 294 | 5 295 | 37 % | 84 | 3 287 | 84 takeovers logged; 37 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 14 |
| `ens-k8_exp00_s1` | expert | 1 | 100 % | 100 % | `01069999` (1 000–7 737) | converged at 7 744 (mini-eval) | 7 744 | 7 745 | 30 % | 107 | 3 728 | 107 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 4, safety_veto 11 |
| `ens-k8_exp01_s0` | expert | 0 | 100 % | 100 % | `1009999` (1 000–6 408) | converged at 6 459 (mini-eval) | 6 459 | 6 460 | 38 % | 104 | 4 436 | 104 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 9 |
| `ens-k8_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (1 000–5 853) | converged at 5 878 (mini-eval) | 5 878 | 5 879 | 33 % | 89 | 3 873 | 89 takeovers logged; 16 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 7 |
| `ens-k8_exp02_s0` | expert | 0 | 100 % | 100 % | `009999` (1 000–5 493) | converged at 5 525 (mini-eval) | 5 525 | 5 526 | 44 % | 95 | 3 526 | 95 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 5 |
| `ens-k8_exp02_s1` | expert | 1 | 96 % | 100 % | `0001899` (1 000–6 704) | converged at 7 156 (mini-eval) | 7 156 | 7 157 | 30 % | 90 | 4 938 | 90 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 7 |
| `ens-k8_int00_s0` | intermediate | 0 | 96 % | 100 % | `00000899` (1 000–7 898) | converged at 8 160 (mini-eval) | 8 160 | 8 161 | 35 % | 85 | 5 955 | 85 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 4 |
| `ens-k8_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000999` (1 000–6 333) | converged at 6 336 (mini-eval) | 6 336 | 6 337 | 27 % | 53 | 4 329 | 53 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 4 |
| `ens-k8_int01_s0` | intermediate | 0 | 100 % | 100 % | `00002999` (1 000–7 774) | converged at 7 799 (mini-eval) | 7 799 | 7 800 | 28 % | 64 | 5 791 | 64 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 11 |
| `ens-k8_int01_s1` | intermediate | 1 | 100 % | 100 % | `000009999` (1 000–8 040) | converged at 8 048 (mini-eval) | 8 048 | 8 049 | 35 % | 75 | 6 046 | 75 takeovers logged; 31 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 13 |
| `ens-k8_int02_s0` | intermediate | 0 | 96 % | 100 % | `0005899` (1 000–6 920) | converged at 6 928 (mini-eval) | 6 928 | 6 929 | 46 % | 79 | 4 923 | 79 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 13 |
| `ens-k8_int02_s1` | intermediate | 1 | 63 % | 89 % | `0005098` (1 000–6 509) | converged at 6 573 (mini-eval) | 6 573 | 6 574 | 40 % | 70 | 4 569 | 70 takeovers logged; 32 flagged by the filters but kept (this mode only logs them); by outcome_filter 24, safety_veto 8 |
| `ens-wu_exp00_s0` | expert | 0 | 100 % | 100 % | `000000299989` (2 000–12 024) | converged at 7 019 (mini-eval) | 7 019 | 7 020 | 39 % | 105 | 1 789 | 105 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 2 |
| `ens-wu_exp00_s1` | expert | 1 | 100 % | 100 % | `00000001999` (1 000–10 094) | converged at 5 105 (mini-eval) | 5 105 | 5 106 | 34 % | 69 | 3 103 | 69 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 11, safety_veto 10 |
| `ens-wu_exp01_s0` | expert | 0 | 89 % | 100 % | `0000007699` (1 000–9 999) | converged at 5 007 (mini-eval) | 5 007 | 5 008 | 36 % | 76 | 1 660 | 76 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 8 |
| `ens-wu_exp01_s1` | expert | 1 | 100 % | 100 % | `000000004999` (1 000–11 153) | converged at 6 192 (mini-eval) | 6 192 | 6 193 | 29 % | 80 | 4 192 | 80 takeovers logged; 12 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 5 |
| `ens-wu_exp02_s0` | expert | 0 | 100 % | 100 % | `000004899999` (2 000–12 177) | converged at 7 208 (mini-eval) | 7 208 | 7 209 | 33 % | 101 | 2 367 | 101 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 9 |
| `ens-wu_exp02_s1` | expert | 1 | 100 % | 100 % | `000000006999` (1 000–11 338) | converged at 6 386 (mini-eval) | 6 386 | 6 387 | 35 % | 94 | 4 351 | 94 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 11 |
| `ens-wu_int00_s0` | intermediate | 0 | 93 % | 100 % | `000002077799` (1 000–11 044) | converged at 6 055 (mini-eval) | 6 055 | 6 056 | 37 % | 62 | 4 054 | 62 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 8 |
| `ens-wu_int00_s1` | intermediate | 1 | 100 % | 100 % | `000000209999` (3 000–13 660) | converged at 8 670 (mini-eval) | 8 670 | 8 671 | 38 % | 82 | 4 448 | 82 takeovers logged; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 16 |
| `ens-wu_int01_s0` | intermediate | 0 | 100 % | 100 % | `000000069999` (2 000–12 110) | converged at 7 118 (mini-eval) | 7 118 | 7 119 | 34 % | 63 | 2 180 | 63 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 13 |
| `ens-wu_int01_s1` | intermediate | 1 | 93 % | 100 % | `000000267799` (2 000–12 200) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 45 % | 78 | 2 415 | 78 takeovers logged; 49 flagged by the filters but kept (this mode only logs them); by outcome_filter 37, safety_veto 12 |
| `ens-wu_int02_s0` | intermediate | 0 | 96 % | 100 % | `00000003899` (1 000–10 718) | converged at 5 730 (mini-eval) | 5 730 | 5 731 | 38 % | 61 | 3 721 | 61 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 4 |
| `ens-wu_int02_s1` | intermediate | 1 | 89 % | 67 % | `00000031996` (1 000–10 819) | converged at 5 890 (mini-eval) | 5 890 | 5 891 | 60 % | 79 | 3 847 | 79 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by safety_veto 13, outcome_filter 29 |
| `ens-wu-lr_exp00_s0` | expert | 0 | 100 % | 100 % | `00000007999` (1 000–10 673) | converged at 5 690 (mini-eval) | 5 690 | 5 691 | 44 % | 95 | 3 690 | 95 takeovers logged; 44 flagged by the filters but kept (this mode only logs them); by outcome_filter 36, safety_veto 8 |
| `ens-wu-lr_exp00_s1` | expert | 1 | 100 % | 100 % | `0000000999` (1 000–9 988) | converged at 5 009 (mini-eval) | 5 009 | 5 010 | 40 % | 82 | 2 860 | 82 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 9 |
| `ens-wu-lr_exp01_s0` | expert | 0 | 100 % | 100 % | `000005899999` (2 000–12 050) | converged at 7 097 (mini-eval) | 7 097 | 7 098 | 39 % | 126 | 2 067 | 126 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 18 |
| `ens-wu-lr_exp01_s1` | expert | 1 | 100 % | 100 % | `010000329999` (1 000–11 258) | converged at 6 267 (mini-eval) | 6 267 | 6 268 | 31 % | 87 | 4 264 | 87 takeovers logged; 12 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 5 |
| `ens-wu-lr_exp02_s0` | expert | 0 | 96 % | 89 % | `00000108998` (1 000–10 160) | converged at 5 185 (mini-eval) | 5 185 | 5 186 | 35 % | 72 | 3 161 | 72 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 5 |
| `ens-wu-lr_exp02_s1` | expert | 1 | 100 % | 100 % | `00000006999` (1 000–10 233) | converged at 5 238 (mini-eval) | 5 238 | 5 239 | 32 % | 71 | 2 965 | 71 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 8 |
| `ens-wu-lr_int00_s0` | intermediate | 0 | 70 % | 89 % | `00000001298` (1 000–10 934) | converged at 5 992 (mini-eval) | 5 992 | 5 993 | 23 % | 43 | 3 946 | 43 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 13 |
| `ens-wu-lr_int00_s1` | intermediate | 1 | 100 % | 100 % | `000000008999` (1 000–11 637) | converged at 6 648 (mini-eval) | 6 648 | 6 649 | 30 % | 58 | 4 627 | 58 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by safety_veto 6, outcome_filter 11 |
| `ens-wu-lr_int01_s0` | intermediate | 0 | 96 % | 100 % | `000000000899` (3 000–13 699) | converged at 8 932 (mini-eval) | 8 932 | 8 933 | 36 % | 86 | 6 746 | 86 takeovers logged; 53 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 37 |
| `ens-wu-lr_int01_s1` | intermediate | 1 | 100 % | 100 % | `000000029999` (1 000–11 147) | converged at 6 300 (mini-eval) | 6 300 | 6 301 | 38 % | 62 | 4 227 | 62 takeovers logged; 26 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 11 |
| `ens-wu-lr_int02_s0` | intermediate | 0 | 67 % | 100 % | `00000000099` (1 000–10 337) | converged at 5 376 (mini-eval) | 5 376 | 5 377 | 38 % | 57 | 3 352 | best window and last checkpoint differ by 33 pp; 57 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 5 |
| `ens-wu-lr_int02_s1` | intermediate | 1 | 67 % | 100 % | `000000001099` (1 000–11 848) | converged at 6 953 (mini-eval) | 6 953 | 6 954 | 39 % | 67 | 4 940 | best window and last checkpoint differ by 33 pp; 67 takeovers logged; 26 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 12 |
| `ens-fix_exp00_s0` | expert | 0 | 100 % | 100 % | `000000001999` (1 000–11 407) | converged at 6 423 (mini-eval) | 6 423 | 6 424 | 42 % | 114 | 4 419 | 114 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 14 |
| `ens-fix_exp00_s1` | expert | 1 | 100 % | 100 % | `0000005999` (1 000–9 974) | converged at 5 009 (mini-eval) | 5 009 | 5 010 | 37 % | 77 | 2 401 | 77 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 5, safety_veto 15 |
| `ens-fix_exp01_s0` | expert | 0 | 100 % | 100 % | `00000099999` (1 000–10 028) | converged at 5 037 (mini-eval) | 5 037 | 5 038 | 44 % | 92 | 1 632 | 92 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 9 |
| `ens-fix_exp01_s1` | expert | 1 | 74 % | 100 % | `00000023299` (1 000–10 685) | converged at 5 728 (mini-eval) | 5 728 | 5 729 | 38 % | 88 | 3 718 | 88 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 11 |
| `ens-fix_exp02_s0` | expert | 0 | 89 % | 100 % | `0000009789` (1 000–9 990) | converged at 5 020 (mini-eval) | 5 020 | 5 021 | 35 % | 70 | 2 783 | 70 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 2, safety_veto 11 |
| `ens-fix_exp02_s1` | expert | 1 | 100 % | 100 % | `000000038999` (5 000–15 460) | converged at 10 470 (mini-eval) | 10 470 | 10 471 | 30 % | 138 | 6 457 | 138 takeovers logged; 44 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 19 |
| `ens-fix_int00_s0` | intermediate | 0 | 93 % | 100 % | `000000000799` (2 000–12 766) | converged at 7 922 (mini-eval) | 7 922 | 7 923 | 35 % | 80 | 5 803 | 80 takeovers logged; 33 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 19 |
| `ens-fix_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000005399` (1 000–11 816) | converged at 6 841 (mini-eval) | 6 841 | 6 842 | 34 % | 65 | 4 827 | 65 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 14 |
| `ens-fix_int01_s0` | intermediate | 0 | 100 % | 100 % | `000002279999` (4 000–14 799) | converged at 9 891 (mini-eval) | 9 891 | 9 892 | 34 % | 90 | 5 851 | 90 takeovers logged; 33 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 10 |
| `ens-fix_int01_s1` | intermediate | 1 | 100 % | 100 % | `000000509999` (1 000–11 410) | converged at 6 419 (mini-eval) | 6 419 | 6 420 | 24 % | 50 | 4 411 | 50 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 5 |
| `ens-fix_int02_s0` | intermediate | 0 | 96 % | 89 % | `00000008998` (1 000–10 070) | converged at 5 083 (mini-eval) | 5 083 | 5 084 | 48 % | 67 | 2 780 | 67 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 7 |
| `ens-fix_int02_s1` | intermediate | 1 | 67 % | 100 % | `000000008099` (4 000–14 432) | converged at 9 590 (mini-eval) | 9 590 | 9 591 | 49 % | 118 | 7 440 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 118 takeovers logged; 59 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 18 |
| `hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `00006999` (1 000–7 230) | converged at 7 242 (mini-eval) | 7 242 | 7 243 | 39 % | 131 | 5 236 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `00006999` (1 000–7 300) | converged at 7 310 (mini-eval) | 7 310 | 7 311 | 43 % | 140 | 5 311 |  |
| `hilserl_exp01_s0` | expert | 0 | 89 % | 100 % | `0008699` (1 000–6 160) | converged at 6 196 (mini-eval) | 6 196 | 6 197 | 44 % | 114 | 4 194 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 100 % | `0000199999` (1 000–9 757) | converged at 9 775 (mini-eval) | 9 775 | 9 776 | 27 % | 130 | 5 753 |  |
| `hilserl_exp02_s0` | expert | 0 | 67 % | 100 % | `0508099` (1 000–6 230) | converged at 6 246 (mini-eval) | 6 246 | 6 247 | 45 % | 113 | 4 240 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp02_s1` | expert | 1 | 100 % | 100 % | `000006999` (1 000–8 974) | converged at 9 102 (mini-eval) | 9 102 | 9 103 | 36 % | 139 | 1 482 |  |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `000059999` (1 000–8 046) | converged at 8 123 (mini-eval) | 8 123 | 8 124 | 33 % | 76 | 6 058 |  |
| `hilserl_int00_s1` | intermediate | 1 | 96 % | 100 % | `000000001899` (2 000–12 577) | converged at 12 586 (mini-eval) | 12 586 | 12 587 | 39 % | 136 | 10 586 |  |
| `hilserl_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000486999` (1 000–9 724) | converged at 9 951 (mini-eval) | 9 951 | 9 952 | 34 % | 89 | 5 749 |  |
| `hilserl_int01_s1` | intermediate | 1 | 85 % | 100 % | `0000101779` (1 000–9 814) | converged at 9 825 (mini-eval) | 9 825 | 9 826 | 37 % | 96 | 7 821 |  |
| `hilserl_int02_s0` | intermediate | 0 | 85 % | 100 % | `000959` (1 000–5 690) | converged at 5 736 (mini-eval) | 5 736 | 5 737 | 49 % | 71 | 3 728 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int02_s1` | intermediate | 1 | 100 % | 100 % | `0000002999` (1 000–9 106) | converged at 9 127 (mini-eval) | 9 127 | 9 128 | 42 % | 101 | 2 806 |  |
| `hilserl-wu_exp00_s0` | expert | 0 | 100 % | 100 % | `000020699999` (6 000–16 613) | converged at 11 674 (mini-eval) | 11 674 | 11 675 | 35 % | 182 | 5 376 |  |
| `hilserl-wu_exp00_s1` | expert | 1 | 100 % | 100 % | `000000009999` (4 000–14 555) | converged at 9 829 (mini-eval) | 9 829 | 9 830 | 34 % | 139 | 5 797 |  |
| `hilserl-wu_exp01_s0` | expert | 0 | 100 % | 100 % | `000000002999` (7 000–17 466) | converged at 12 693 (mini-eval) | 12 693 | 12 694 | 50 % | 261 | 6 288 |  |
| `hilserl-wu_exp01_s1` | expert | 1 | 100 % | 100 % | `000000005999` (3 000–13 123) | converged at 8 394 (mini-eval) | 8 394 | 8 395 | 42 % | 158 | 6 334 |  |
| `hilserl-wu_exp02_s0` | expert | 0 | 63 % | 89 % | `000000012188` (3 000–13 070) | converged at 8 347 (mini-eval) | 8 347 | 8 348 | 39 % | 139 | 6 250 |  |
| `hilserl-wu_exp02_s1` | expert | 1 | 100 % | 100 % | `000000509999` (3 000–13 277) | converged at 8 311 (mini-eval) | 8 311 | 8 312 | 41 % | 134 | 4 197 |  |
| `hilserl-wu_int00_s0` | intermediate | 0 | 100 % | 100 % | `000000319999` (4 000–14 270) | converged at 9 391 (mini-eval) | 9 391 | 9 392 | 29 % | 75 | 7 376 |  |
| `hilserl-wu_int00_s1` | intermediate | 1 | 100 % | 100 % | `000004088999` (2 000–12 224) | converged at 7 389 (mini-eval) | 7 389 | 7 390 | 48 % | 85 | 3 267 |  |
| `hilserl-wu_int01_s0` | intermediate | 0 | 44 % | 67 % | `000020000066` (5 000–15 986) | converged at 11 217 (mini-eval) | 11 217 | 11 218 | 32 % | 102 | 9 185 |  |
| `hilserl-wu_int01_s1` | intermediate | 1 | 100 % | 100 % | `000000962999` (4 000–14 428) | converged at 9 466 (mini-eval) | 9 466 | 9 467 | 30 % | 85 | 5 427 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-wu_int02_s0` | intermediate | 0 | 100 % | 100 % | `000004208999` (4 000–14 586) | converged at 9 611 (mini-eval) | 9 611 | 9 612 | 37 % | 94 | 7 591 |  |
| `hilserl-wu_int02_s1` | intermediate | 1 | 70 % | 100 % | `000000043379` (5 000–15 696) | converged at 10 927 (mini-eval) | 10 927 | 10 928 | 44 % | 115 | 8 781 |  |

<!-- RUNS:ABL END -->
