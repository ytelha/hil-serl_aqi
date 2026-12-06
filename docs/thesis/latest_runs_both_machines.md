# The latest runs on both training machines (November 2026) — what they show and how to go further

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Ensemble-fix ablation (new stack):** 96 runs, all with a result. Driven by a single pair (shrinks or reverses without it): warm start + LR/2 vs first ensemble (K 10, M 2) (-4.0 pp, 3/5/4); fixed ensemble (all four) vs first ensemble (K 10, M 2) (-4.0 pp, 2/5/5); with warm start vs HIL-SERL (+3.1 pp, 4/2/6); HIL-SERL with warm start vs HIL-SERL (-3.7 pp, 4/3/5). The other 5 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: with warm start vs first ensemble (K 10, M 2): first success without help sooner in 12 of 12 pairs (p < 0.001); with warm start vs HIL-SERL: first success without help sooner in 10 of 12 pairs (p 0.039); HIL-SERL with warm start vs HIL-SERL: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 96 of 96 valid runs converged; first ensemble (K 10, M 2) vs HIL-SERL sooner in 6 of 12 pairs (p 0.031); with warm start vs HIL-SERL sooner in 9 of 12 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novice test: score, filters and imitation one at a time:** 36 runs, 1 without a result (1 crashed, no result). Success differences that hold pair by pair and without the most extreme pair: score + imitation vs keep everything (-57.4 pp, 0/6/0); imitation only vs keep everything (-52.5 pp, 0/6/0). Driven by a single pair (shrinks or reverses without it): hard filters only vs keep everything (+13.3 pp, 3/2/0). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 12 of 35 valid runs converged; 5 of 5 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Ladder: HIL-SERL from the original platform to the new stack:** 27 runs, all with a result. Driven by a single pair (shrinks or reverses without it): + one update per step (new stack) vs + mini-evaluation (+34.6 pp, 3/0/0); new stack without channel vs + one update per step (new stack) (-9.9 pp, 0/1/2); new stack with rolling stop vs + one update per step (new stack) (-3.7 pp, 1/1/1). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 26 of 27 valid runs converged; 4 of 4 comparisons show no clear difference; 2 not compared (different stop rules or caps). *Budget and measurement:* cap 30 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Comprehensive study A: ensembles and asking (consistent experts and intermediates):** 96 runs, all with a result. Driven by a single pair (shrinks or reverses without it): ensemble K 8 (operator decides) vs HIL-SERL (+4.9 pp, 5/1/6). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 96 of 96 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL:** 72 runs, 1 without a result (1 crashed after 193 steps, no result). Success differences that hold pair by pair and without the most extreme pair: HiRIL vs ensemble, keep everything (-21.4 pp, 0/8/1). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 67 of 71 valid runs converged; HiRIL vs ensemble, keep everything later in 9 of 9 pairs (p 0.004); HiRIL vs HIL-SERL later in 9 of 9 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

<!-- status-2026-11-27 -->
> **Written 10 Nov 2026.** Since then: the summary of everything since 10 Nov is `presentation_bundle/output/results_since_10_november.md` (local); the results documents are `docs/thesis/final_study_results.md`, `docs/thesis/careful_control_results.md` and `docs/thesis/extension_0_2_results.md`; phase 3 is specified in `docs/extension_phase3.md`.

*Written 2026-11-10.*

| machine | latest campaign | details |
|---|---|---|
| first machine | the ensemble-fix ablation (96 runs) | [ensemble_fix_ablation_results.md](ensemble_fix_ablation_results.md) |
| second machine | the comprehensive study (168 runs) | [comprehensive_study_results.md](comprehensive_study_results.md) |

All data is in `results/`; see [data_inventory.md](data_inventory.md).

## 1. What ran

| | first machine | second machine |
|---|---|---|
| campaign | ensemble-fix ablation | comprehensive study: A (critics, asking) and B (grading) |
| runs | 96: 8 arms × 6 operators × 2 seeds | 168: A 8 arms × 12; B 8 arms × 9 |
| operators | 3 experts + 3 intermediates, consistent | A: 3 experts + 3 intermediates, consistent; B: 3 experts, 20 % careless |
| stack | new: rotation control, twist channel, mini-eval stop, one update per step | the same |
| ruler | standard (all checkpoints) | shorter (newest 8 checkpoints) |
| what came back | the report (9 Nov), then the slim run folder (13 Nov) | the full export (reports, ruler per checkpoint, training records, takeover logs) |

## 2. What both show

1. **On the new stack, experts and intermediates make the task easy.**
   - Every method reaches about 90–99 % on the ruler within about 6 000–9 000 steps.
   - Final success no longer separates methods, and there is no teacher dependency left (ICC ≈ 0).
2. **The two machines now agree.**
   - HIL-SERL: 93.5 % on both, operator share 39 % on both, about 8 400 and 7 600 steps to converge.
   - The full ensemble fix: 91 and 98.5 %.
   - With one learner update per step the machines give the same level, which the old stack did not (finding F3).
     Still, run each comparison on one machine.
3. **Ensembles learn as well as HIL-SERL and faster.**
   - Any number of critics (4, 8, 10, 16) reaches the same success: 96–100 % at the last checkpoint on the first
     machine.
   - Ensembles converge sooner and, on the first machine, with slightly less help.
   - **The warm start on the demonstrations is what makes them faster:**
     - first unaided success earlier than the first version in all 12 pairs;
     - 78 against 23 % (HIL-SERL) on the ruler after 4 000 steps.
   - It slows plain HIL-SERL down (30 against 71 % at 6 000 steps).
4. **The first ensemble version no longer fails, and de-pessimisation isn't needed.**
   - Its old loss was mainly slower convergence, which is gone; even on the old stack it was not significant on
     success.
   - Of the four changes of the fix, only the warm start matters on the new stack. De-pessimisation alone slows the
     early phase, and the warm start alone is at least as fast as the full fix.
   - What removed the old problem is open: the operator, the update ratio, the stop rule or the budget.
   - On both machines the low ruler scores are mostly policies still unstable at the stop (11 of 13 on the first
     machine): the best-of-3 window meets the early stop badly.
5. **Asking does not replicate.** With 40–70 % requests the robot gets more help than when the operator decides (38 %),
   for the same success; random requests do as well.
6. **Grading.**
   - Detection works with the careless operator: the behavioural score reaches 0.76 within a run.
   - The critics' comparison fails again. It is inverted in the arms with the de-pessimised target or the warm start,
     at chance with the pessimistic target: a hint that the critics' optimism about the robot's own move causes it.
   - Using a score in training shows no gain, because there is nothing left to improve.

## 3. What this means for the thesis story

| question | old stack (first machine, Sept–Oct) | new stack (both machines, Nov) |
|---|---|---|
| Does the robot inherit its teacher? | yes, clearly, with novices and policy-oracle demonstrations | not with experts and intermediates: ICC ≈ 0 |
| Can many critics learn? | the fixed version matches HIL-SERL | every version matches HIL-SERL, and faster |
| Does asking help? | asking more often beat the operator's own judgement within one campaign | no gain at the ceiling; it costs more help |
| Can a score grade corrections? | the critics' comparison fails | behavioural score valid; no measurable training gain at the ceiling |

How to tell it: the new stack fixed the operator (it can now turn the peg) and the learning rhythm, and that made the
task easy. The open questions — whether asking saves human effort, and whether grading helps learning — must be
asked on a harder task with a measure that isn't at the ceiling.

## 4. How to go further — one plan for both machines

In order. Each step says where it runs and roughly how long it takes.

1. ~~Finish the ablation analysis.~~ **Done 14 Nov** with the slim run folder:
   - settings confirmed;
   - low runs explained;
   - learning speed at fixed budgets ([ensemble_fix_ablation_results.md](ensemble_fix_ablation_results.md)).

   One consequence for the next campaigns: use the warm-started ensemble with the pessimistic target (`ens-wu`) as the
   ensemble base, after a check on the second machine.
2. **Change the endpoint, then pre-register it (code, here).**
   - Score each run at fixed budgets of 2 000, 4 000, 6 000 and 8 000 steps on the ruler.
   - Keep training a fixed 3 000 steps after the mini-eval stop, or use fixed budgets without the stop.
   - Score the final policy with 3 tries per pose.
   - Human effort to a stable policy as the second measure.
   - This is a small change to the ruler selection and the campaign settings, with tests, as one patch.
3. **Find a harder task (a pilot, about 1 day on one machine, 10–20 runs of HIL-SERL and the fixed ensemble).**
   - Try in order: the hex peg, a tighter clearance, a wider start range (±25 mm, ±0.2 rad), 2–3 demonstrations, no
     warm start.
   - Pick the first setting where both reach about 50–70 % at 8 000 steps.
4. **On the harder task, with the new endpoint, one study per machine:**
   - **Second machine, asking (about 2 days):**
     - asking in 10 / 20 / 30 % of the steps, below the operator's own 38 %;
     - the OR arm (the operator may still step in), with random requests at the same rates;
     - HIL-SERL and the fixed ensemble as references.
   - **First machine, grading (about 2–3 days):**
     - a careless share of 40 %, or a careless intermediate, so that keeping everything actually loses;
     - keep-all, behavioural discard, behavioural re-weight, perfect filter and HIL-SERL.
5. **Repair the baselines, then compare (second machine, about 1 day).**
   - HiRIL with held requests (`--synthetic_request_hold_steps 10`), so the operator can answer.
   - Fix the simulator's zero-norm-quaternion crash and make the driver mark crashed runs as failed.
   - Then E2HiL and HiRIL against the best AQI arm on the harder task.
6. ~~Optional: a ladder that switches the stack changes on one at a time.~~ **It already ran** on the first machine
   (5–6 Nov, HIL-SERL only): rotation control removes most of the slow start, one update per step the rest
   ([first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md)). Still open: the same
   ladder for the first ensemble, if the thesis must explain why it was slow on the old stack.
7. **Real robot.** The UR5 lab port waits for the lab's repository. That stage tests what simulation can't: real
   operators, their timing and their carelessness.

**What to update now, without new runs:**
- deck page 20 ("lost … four changes fix it"): narrow it to the old stack, and say that the success gap was not
  significant there;
- ~~deck page 23 and the summary: add that asking did not replicate on the new stack~~ **done 14 Nov:** the Siemens
  deck has a new result slide on the comprehensive study (page 27), its numbers per arm (backup 50), a rewritten summary
  (page 28) and pointers in the notes of pages 21 and 23;
- the thesis results chapter: split it into the old stack (teacher dependency, asking rate) and the new stack
  (ceiling, scores, ablation).

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:ABL START -->
### Every run: Ensemble-fix ablation (new stack)

*96 runs, 96 with a ruler result; first machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Ensemble-fix ablation: main arms](figures/curves/ABL-a.png)

*Ensemble-fix ablation: main arms (first machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Ensemble-fix ablation: the other changes](figures/curves/ABL-b.png)

*Ensemble-fix ablation: the other changes (first machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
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

<!-- RUNS:NT START -->
### Every run: Novice test: score, filters and imitation one at a time

*36 runs, 35 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Novice test: filters and score without imitation](figures/curves/NT-a.png)

*Novice test: filters and score without imitation (first machine, original platform; runs per line: keep everything 6, hard filters only 5, score as replay priority only 6). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Novice test: the arms with imitation](figures/curves/NT-b.png)

*Novice test: the arms with imitation (first machine, original platform; 6 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.62 learner updates per environment step (checkpoint steps are learner steps, not environment steps); bc-only, filter-only, logged, oracle-nobc, oracle-nofilter, quality-oracle start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 20 (range 10–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| keep everything (`logged`) | 6 | 65 % | 33 %–89 % | 87 % | 41 % | 45 % | 20 702 |
| as in the campaign (score + filters + imitation) (`quality-oracle`) | 6 | 31 % | 4 %–78 % | 20 % | 19 % | 45 % | 17 831 |
| score + imitation (`oracle-nofilter`) | 6 | 8 % | 0 %–22 % | 2 % | 4 % | 38 % | 11 657 |
| score as replay priority only (`oracle-nobc`) | 6 | 68 % | 7 %–100 % | 70 % | 44 % | 47 % | 20 970 |
| hard filters only (`filter-only`) | 6 | 80 % | 67 %–89 % | 100 % | 4 % | 44 % | 17 405 |
| imitation only (`bc-only`) | 6 | 13 % | 0 %–26 % | 9 % | 15 % | 41 % | 15 675 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| as in the campaign (score + filters + imitation) vs keep everything | 6 | 2 / 4 / 0 | -34.0 pp | 0.688 | 0.156 | -23.7 pp (dropped nov01 s0: -85.2 pp) | within noise: smaller than the seed-to-seed spread |
| score + imitation vs keep everything | 6 | 0 / 6 / 0 | -57.4 pp | 0.031 | 0.031 | -51.1 pp (dropped nov01 s0: -88.9 pp) | consistent: holds pair by pair and without the most extreme pair |
| score as replay priority only vs keep everything | 6 | 2 / 3 / 1 | +2.5 pp | 1.000 | 0.875 | -8.1 pp (dropped nov00 s1: +55.6 pp) | no difference: under 3 pp on average |
| hard filters only vs keep everything | 5 | 3 / 2 / 0 | +13.3 pp | 1.000 | 0.625 | +2.8 pp (dropped nov00 s1: +55.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| imitation only vs keep everything | 6 | 0 / 6 / 0 | -52.5 pp | 0.031 | 0.031 | -48.1 pp (dropped nov00 s0: -74.1 pp) | consistent: holds pair by pair and without the most extreme pair |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| as in the campaign (score + filters + imitation) vs keep everything | nov00 s0: 19/85, nov00 s1: 37/33, nov01 s0: 4/89, nov01 s1: 78/48, nov02 s0: 26/78, nov02 s1: 26/59 |
| score + imitation vs keep everything | nov00 s0: 4/85, nov00 s1: 4/33, nov01 s0: 0/89, nov01 s1: 4/48, nov02 s0: 15/78, nov02 s1: 22/59 |
| score as replay priority only vs keep everything | nov00 s0: 85/85, nov00 s1: 89/33, nov01 s0: 56/89, nov01 s1: 100/48, nov02 s0: 70/78, nov02 s1: 7/59 |
| hard filters only vs keep everything | nov00 s0: 89/85, nov00 s1: 89/33, nov01 s0: 81/89, nov01 s1: 74/48, nov02 s0: 67/78 |
| imitation only vs keep everything | nov00 s0: 11/85, nov00 s1: 19/33, nov01 s0: 26/89, nov01 s1: 0/48, nov02 s0: 19/78, nov02 s1: 4/59 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: 1 crashed.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| keep everything (`logged`) | 6 | 4 | 33 637 | 30 114–34 196 | ≥ 34 884 | novice 33 637 (4/6) |
| as in the campaign (score + filters + imitation) (`quality-oracle`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |
| score + imitation (`oracle-nofilter`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |
| score as replay priority only (`oracle-nobc`) | 6 | 3 | > 39 518 | 21 732–39 037 | ≥ 34 905 | novice > 39 518 (3/6) |
| hard filters only (`filter-only`) | 5 | 5 | 29 089 | 21 954–38 852 | 30 201 | novice 29 089 (5/5) |
| imitation only (`bc-only`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| as in the campaign (score + filters + imitation) vs keep everything | 6 | 0 / 4 / 2 | 6 / 2 | −5 116 | 0.125 | 0.125 | −4 161, p 0.250 (dropped nov02 s0: −9 886) | suggestive, not significant |
| score + imitation vs keep everything | 6 | 0 / 4 / 2 | 6 / 2 | −5 116 | 0.125 | 0.125 | −4 161, p 0.250 (dropped nov02 s0: −9 886) | suggestive, not significant |
| score as replay priority only vs keep everything | 6 | 2 / 3 / 1 | 3 / 2 | −20 | 1.000 | 0.812 | −2 292, p 0.625 (dropped nov00 s1: +11 341) | not distinguishable |
| hard filters only vs keep everything | 5 | 3 / 2 / 0 | 0 / 1 | +3 660 | 1.000 | 0.438 | +1 514, p 1.000 (dropped nov01 s1: +12 242) | not distinguishable |
| imitation only vs keep everything | 6 | 0 / 4 / 2 | 6 / 2 | −5 116 | 0.125 | 0.125 | −4 161, p 0.250 (dropped nov02 s0: −9 886) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_nov00_s0` | novice | 0 | 85 % | 100 % | `0000083599` (12 000–20 250) | converged at 33 078 (mini-eval) | 33 078 | 33 079 | 44 % | 222 | 21 642 | copied from the perfect-score campaign (same runs); falls back after learning (1 checkpoint at least 4 poses below the best so far); 222 takeovers logged; 209 flagged by the filters but kept (this mode only logs them); by outcome_filter 175, safety_veto 34 |
| `logged_nov00_s1` | novice | 1 | 33 % | 100 % | `0300510009` (15 000–23 133) | budget reached, not converged | not converged (> 40 000) | 39 785 | 30 % | 199 | 31 153 | copied from the perfect-score campaign (same runs); best window and last checkpoint differ by 67 pp; 199 takeovers logged; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 155, safety_veto 37 |
| `logged_nov01_s0` | novice | 0 | 89 % | 100 % | `0010050789` (11 000–19 850) | converged at 31 919 (mini-eval) | 31 919 | 31 920 | 48 % | 233 | 16 620 | copied from the perfect-score campaign (same runs); 233 takeovers logged; 229 flagged by the filters but kept (this mode only logs them); by safety_veto 56, outcome_filter 173 |
| `logged_nov01_s1` | novice | 1 | 48 % | 56 % | `0000203175` (12 000–20 869) | converged at 34 196 (mini-eval) | 34 196 | 34 197 | 49 % | 263 | 13 818 | copied from the perfect-score campaign (same runs); 263 takeovers logged; 261 flagged by the filters but kept (this mode only logs them); by outcome_filter 216, safety_veto 45 |
| `logged_nov02_s0` | novice | 0 | 78 % | 100 % | `0001212669` (11 000–19 276) | converged at 30 114 (mini-eval) | 30 114 | 30 115 | 52 % | 231 | 19 762 | copied from the perfect-score campaign (same runs); 231 takeovers logged; 223 flagged by the filters but kept (this mode only logs them); by outcome_filter 178, safety_veto 45 |
| `logged_nov02_s1` | novice | 1 | 59 % | 67 % | `0001020376` (15 000–23 470) | budget reached, not converged | not converged (> 40 000) | 39 995 | 48 % | 289 | 33 195 | copied from the perfect-score campaign (same runs); 289 takeovers logged; 284 flagged by the filters but kept (this mode only logs them); by outcome_filter 236, safety_veto 48 |
| `quality-oracle_nov00_s0` | novice | 0 | 19 % | 56 % | `0000002005` (15 000–23 343) | budget reached, not converged | not converged (> 40 000) | 39 734 | 46 % | 282 | 7 163 | copied from the perfect-score campaign (same runs); best window and last checkpoint differ by 37 pp; 282 takeovers logged; 274 dropped; by outcome_filter 222, safety_veto 52 |
| `quality-oracle_nov00_s1` | novice | 1 | 37 % | 11 % | `5320001121` (15 000–23 338) | budget reached, not converged | not converged (> 40 000) | 39 713 | 47 % | 292 | 21 434 | copied from the perfect-score campaign (same runs); 292 takeovers logged; 283 dropped; by outcome_filter 223, safety_veto 60 |
| `quality-oracle_nov01_s0` | novice | 0 | 4 % | 0 % | `0010000000` (15 000–23 344) | budget reached, not converged | not converged (> 40 000) | 39 815 | 45 % | 277 | 23 874 | copied from the perfect-score campaign (same runs); 277 takeovers logged; 274 dropped; by safety_veto 40, outcome_filter 234 |
| `quality-oracle_nov01_s1` | novice | 1 | 78 % | 0 % | `6782002310` (15 000–23 290) | budget reached, not converged | not converged (> 40 000) | 39 832 | 40 % | 269 | 15 729 | copied from the perfect-score campaign (same runs); best window and last checkpoint differ by 78 pp; falls back after learning (7 checkpoints at least 4 poses below the best so far); 269 takeovers logged; 258 dropped; by outcome_filter 223, safety_veto 35 |
| `quality-oracle_nov02_s0` | novice | 0 | 26 % | 33 % | `0000030223` (15 000–23 290) | budget reached, not converged | not converged (> 40 000) | 39 976 | 41 % | 280 | 17 634 | copied from the perfect-score campaign (same runs); 280 takeovers logged; 272 dropped; by outcome_filter 233, safety_veto 39 |
| `quality-oracle_nov02_s1` | novice | 1 | 26 % | 22 % | `0211010232` (15 000–23 383) | budget reached, not converged | not converged (> 40 000) | 39 820 | 48 % | 300 | 18 029 | copied from the perfect-score campaign (same runs); 300 takeovers logged; 298 dropped; by outcome_filter 260, safety_veto 38 |
| `oracle-nofilter_nov00_s0` | novice | 0 | 4 % | 0 % | `000000000000000000001000` (1 000–23 161) | budget reached, not converged | not converged (> 40 000) | 39 945 | 40 % | 249 | – | no success without help in training; 249 takeovers logged |
| `oracle-nofilter_nov00_s1` | novice | 1 | 4 % | 0 % | `010000000000000000000000` (1 000–23 054) | budget reached, not converged | not converged (> 40 000) | 39 795 | 39 % | 255 | – | no success without help in training; 255 takeovers logged |
| `oracle-nofilter_nov01_s0` | novice | 0 | 0 % | 0 % | `000000000000000000000000` (1 000–23 036) | budget reached, not converged | not converged (> 40 000) | 39 907 | 39 % | 251 | 3 317 | never solved a ruler pose; 251 takeovers logged |
| `oracle-nofilter_nov01_s1` | novice | 1 | 4 % | 0 % | `00000001000000000000000` (1 000–22 905) | budget reached, not converged | not converged (> 40 000) | 39 765 | 34 % | 226 | – | no success without help in training; 226 takeovers logged |
| `oracle-nofilter_nov02_s0` | novice | 0 | 15 % | 11 % | `000000001100300000013001` (1 000–23 006) | budget reached, not converged | not converged (> 40 000) | 39 836 | 38 % | 252 | 11 657 | 252 takeovers logged |
| `oracle-nofilter_nov02_s1` | novice | 1 | 22 % | 0 % | `000000000001000000501000` (1 000–23 029) | budget reached, not converged | not converged (> 40 000) | 39 716 | 38 % | 251 | 37 916 | 251 takeovers logged |
| `oracle-nobc_nov00_s0` | novice | 0 | 85 % | 44 % | `000001000000000162368784` (1 000–23 377) | budget reached, not converged | not converged (> 40 000) | 39 872 | 48 % | 284 | 10 306 | best window and last checkpoint differ by 41 pp; falls back after learning (2 checkpoints at least 4 poses below the best so far); 284 takeovers logged |
| `oracle-nobc_nov00_s1` | novice | 1 | 89 % | 100 % | `0000000000010029789` (1 000–18 305) | converged at 28 659 (mini-eval) | 28 659 | 28 660 | 41 % | 184 | 20 970 | 184 takeovers logged |
| `oracle-nobc_nov01_s0` | novice | 0 | 56 % | 78 % | `000310000000000000000087` (1 000–23 340) | budget reached, not converged | not converged (> 40 000) | 39 801 | 46 % | 284 | 33 070 | 583 takeovers logged |
| `oracle-nobc_nov01_s1` | novice | 1 | 100 % | 100 % | `000000000000021003384999` (1 000–23 152) | converged at 39 037 (mini-eval) | 39 037 | 39 038 | 52 % | 297 | 29 481 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 297 takeovers logged |
| `oracle-nobc_nov02_s0` | novice | 0 | 70 % | 100 % | `0000000000000199` (1 000–15 010) | converged at 21 732 (mini-eval) | 21 732 | 21 733 | 44 % | 154 | 19 961 | 154 takeovers logged |
| `oracle-nobc_nov02_s1` | novice | 1 | 7 % | 0 % | `001000000000020000001000` (1 000–23 420) | budget reached, not converged | not converged (> 40 000) | 39 900 | 52 % | 326 | – | no success without help in training; 326 takeovers logged |
| `filter-only_nov00_s0` | novice | 0 | 89 % | 100 % | `0000000000010022699` (1 000–18 080) | converged at 28 877 (mini-eval) | 28 877 | 28 878 | 37 % | 173 | 15 641 | 173 takeovers logged; 168 dropped; by outcome_filter 137, safety_veto 31 |
| `filter-only_nov00_s1` | novice | 1 | 89 % | 100 % | `0000000100000001969` (1 000–18 370) | converged at 29 089 (mini-eval) | 29 089 | 29 090 | 41 % | 180 | 25 441 | 180 takeovers logged; 174 dropped; by outcome_filter 148, safety_veto 26 |
| `filter-only_nov01_s0` | novice | 0 | 81 % | 100 % | `000000000000000014515499` (1 000–23 048) | converged at 38 852 (mini-eval) | 38 852 | 38 853 | 47 % | 278 | 19 098 | 278 takeovers logged; 263 dropped; by safety_veto 39, outcome_filter 224 |
| `filter-only_nov01_s1` | novice | 1 | 74 % | 100 % | `1000000000011299` (1 000–15 070) | converged at 21 954 (mini-eval) | 21 954 | 21 955 | 45 % | 147 | 17 405 | 147 takeovers logged; 134 dropped; by outcome_filter 110, safety_veto 24 |
| `filter-only_nov02_s0` | novice | 0 | 67 % | 100 % | `00001000000001247459` (1 000–19 890) | converged at 32 235 (mini-eval) | 32 235 | 32 236 | 49 % | 241 | 1 553 | best window and last checkpoint differ by 33 pp; 241 takeovers logged; 223 dropped; by outcome_filter 174, safety_veto 49 |
| `filter-only_nov02_s1` | novice | 1 | – | – | – | crashed, no result | – (crashed) | – | – | – | – | crashed before training (zero-norm quaternion) |
| `bc-only_nov00_s0` | novice | 0 | 11 % | 0 % | `000300000000010000002100` (1 000–23 312) | budget reached, not converged | not converged (> 40 000) | 39 780 | 40 % | 254 | 8 537 | 254 takeovers logged |
| `bc-only_nov00_s1` | novice | 1 | 19 % | 0 % | `000000022100001001000000` (1 000–23 300) | budget reached, not converged | not converged (> 40 000) | 39 964 | 40 % | 262 | – | no success without help in training; 262 takeovers logged |
| `bc-only_nov01_s0` | novice | 0 | 26 % | 56 % | `000000012000002310000205` (1 000–23 318) | budget reached, not converged | not converged (> 40 000) | 39 923 | 40 % | 265 | 39 023 | 265 takeovers logged |
| `bc-only_nov01_s1` | novice | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 319) | budget reached, not converged | not converged (> 40 000) | 39 814 | 39 % | 255 | – | never solved a ruler pose; no success without help in training; 255 takeovers logged |
| `bc-only_nov02_s0` | novice | 0 | 19 % | 0 % | `000000200000111000203000` (1 000–23 386) | budget reached, not converged | not converged (> 40 000) | 39 873 | 44 % | 286 | 15 675 | 286 takeovers logged |
| `bc-only_nov02_s1` | novice | 1 | 4 % | 0 % | `000100000000000000000000` (1 000–23 390) | budget reached, not converged | not converged (> 40 000) | 39 900 | 44 % | 281 | – | no success without help in training; 281 takeovers logged |

<!-- RUNS:NT END -->

<!-- RUNS:LAD START -->
### Every run: Ladder: HIL-SERL from the original platform to the new stack

*27 runs, 27 with a ruler result; first machine; L0-L4 asynchronous learner, L5 and X_* one update per step. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Ladder: HIL-SERL from the original to the revised platform](figures/curves/LAD-a.png)

*Ladder: HIL-SERL from the original to the revised platform (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Ladder: the revised platform without one change](figures/curves/LAD-b.png)

*Ladder: the revised platform without one change (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; one learner update per environment step (synchronous, fixed update ratio); no warm start. Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints: 8 (range 5–14) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on. **The settings differ between the campaign's folders** (the paragraph above gives the most common): `L0_original`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 12 scored; `L1_rotation`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 6 scored; `L2_box`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 7 scored; `L3_channel`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 6 scored; `L4_evalconv`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, asynchronous learner, newest 25 checkpoints kept, 5 scored; `L5_full`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, one update per step, newest 25 checkpoints kept, 10 scored; `X_nobox`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, one update per step, newest 25 checkpoints kept, 7 scored; `X_nochannel`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, one update per step, newest 25 checkpoints kept, 10 scored; `X_noeval`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, one update per step, newest 25 checkpoints kept, 11 scored.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| original (`L0_original`) | 3 | 72 % | 56 %–93 % | 81 % | – | 55 % | 18 276 |
| + rotation control (`L1_rotation`) | 3 | 73 % | 52 %–89 % | 93 % | – | 47 % | 7 119 |
| + one update per step (new stack) (`L5_full`) | 3 | 98 % | 93 %–100 % | 96 % | – | 38 % | 4 465 |
| + mini-evaluation (`L4_evalconv`) | 3 | 63 % | 30 %–93 % | 63 % | – | 41 % | 7 595 |
| new stack without box (`X_nobox`) | 3 | 95 % | 85 %–100 % | 89 % | – | 41 % | 4 643 |
| new stack without channel (`X_nochannel`) | 3 | 88 % | 63 %–100 % | 100 % | – | 38 % | 7 247 |
| new stack with rolling stop (`X_noeval`) | 3 | 94 % | 85 %–100 % | 100 % | – | 44 % | 3 867 |
| + box (`L2_box`) | 3 | 75 % | 63 %–93 % | 100 % | – | 38 % | 9 210 |
| + channel (`L3_channel`) | 3 | 94 % | 89 %–96 % | 100 % | – | 39 % | 6 812 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| + rotation control vs original | 3 | 1 / 2 / 0 | +1.2 pp | 1.000 | 1.000 | -9.3 pp (dropped exp00 s0: +22.2 pp) | no difference: under 3 pp on average |
| + one update per step (new stack) vs original | 3 | 3 / 0 / 0 | +25.9 pp | 0.250 | 0.250 | +20.4 pp (dropped nov00 s0: +37.0 pp) | not distinguishable |
| + one update per step (new stack) vs + mini-evaluation | 3 | 3 / 0 / 0 | +34.6 pp | 0.250 | 0.250 | +16.7 pp (dropped int00 s0: +70.4 pp) | driven by one pair: without it the difference shrinks or reverses |
| new stack without box vs + one update per step (new stack) | 3 | 0 / 1 / 2 | -2.5 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s0: -7.4 pp) | no difference: under 3 pp on average |
| new stack without channel vs + one update per step (new stack) | 3 | 0 / 1 / 2 | -9.9 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s0: -29.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| new stack with rolling stop vs + one update per step (new stack) | 3 | 1 / 1 / 1 | -3.7 pp | 1.000 | 1.000 | +1.9 pp (dropped int00 s0: -14.8 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| + rotation control vs original | 3 | 3 / 0 / 0 | +10 752 | 0.250 |
| + one update per step (new stack) vs original | 3 | 3 / 0 / 0 | +12 560 | 0.250 |
| + one update per step (new stack) vs + mini-evaluation | 3 | 3 / 0 / 0 | +6 172 | 0.250 |
| new stack without box vs + one update per step (new stack) | 3 | 1 / 2 / 0 | −646 | 1.000 |
| new stack without channel vs + one update per step (new stack) | 3 | 1 / 2 / 0 | −1 650 | 1.000 |
| new stack with rolling stop vs + one update per step (new stack) | 3 | 2 / 1 / 0 | −277 | 1.000 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| + rotation control vs original | exp00 s0: 89/67, int00 s0: 78/93, nov00 s0: 52/56 |
| + one update per step (new stack) vs original | exp00 s0: 100/67, int00 s0: 100/93, nov00 s0: 93/56 |
| + one update per step (new stack) vs + mini-evaluation | exp00 s0: 100/93, int00 s0: 100/30, nov00 s0: 93/67 |
| new stack without box vs + one update per step (new stack) | exp00 s0: 100/100, int00 s0: 100/100, nov00 s0: 85/93 |
| new stack without channel vs + one update per step (new stack) | exp00 s0: 100/100, int00 s0: 100/100, nov00 s0: 63/93 |
| new stack with rolling stop vs + one update per step (new stack) | exp00 s0: 100/100, int00 s0: 85/100, nov00 s0: 96/93 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %; or, in other folders, mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| original (`L0_original`) | 3 | 2 | 0 | 26 795 | 23 189–26 795 | ≥ 26 661 | expert 23 189 (1/1), intermediate 26 795 (1/1), novice > 30 000 (0/1) |
| + rotation control (`L1_rotation`) | 3 | 3 | 0 | 11 875 | 10 945–17 305 | 13 375 | expert 10 945 (1/1), intermediate 11 875 (1/1), novice 17 305 (1/1) |
| + one update per step (new stack) (`L5_full`) | 3 | 3 | 0 | 9 189 | 8 525–10 492 | 9 402 | expert 9 189 (1/1), intermediate 8 525 (1/1), novice 10 492 (1/1) |
| + mini-evaluation (`L4_evalconv`) | 3 | 3 | 0 | 10 798 | 9 689–22 425 | 14 304 | expert 10 798 (1/1), intermediate 9 689 (1/1), novice 22 425 (1/1) |
| new stack without box (`X_nobox`) | 3 | 3 | 1 | 6 642 | 5 544–10 029 | 7 405 | expert 5 544 (1/1), intermediate 6 642 (1/1), novice 10 029 (1/1) |
| new stack without channel (`X_nochannel`) | 3 | 3 | 0 | 9 278 | 7 660–10 100 | 9 013 | expert 7 660 (1/1), intermediate 9 278 (1/1), novice 10 100 (1/1) |
| new stack with rolling stop (`X_noeval`) | 3 | 3 | 0 | 10 314 | 7 961–12 014 | 10 096 | expert 7 961 (1/1), intermediate 12 014 (1/1), novice 10 314 (1/1) |
| + box (`L2_box`) | 3 | 3 | 0 | 14 394 | 11 878–16 246 | 14 173 | expert 11 878 (1/1), intermediate 14 394 (1/1), novice 16 246 (1/1) |
| + channel (`L3_channel`) | 3 | 3 | 0 | 13 346 | 12 466–13 609 | 13 140 | expert 12 466 (1/1), intermediate 13 609 (1/1), novice 13 346 (1/1) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 or 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| + rotation control vs original | 3 | 3 / 0 / 0 | 0 / 1 | +13 286 | 0.250 | 0.250 | +12 470, p 0.500 (dropped int00 s0: +14 920) | not distinguishable |
| + one update per step (new stack) vs original | 3 | – | – | – | – | – | – | not compared: different stop rules |
| + one update per step (new stack) vs + mini-evaluation | 3 | 3 / 0 / 0 | 0 / 0 | +4 902 | 0.250 | 0.250 | +1 386, p 0.500 (dropped nov00 s0: +11 933) | not distinguishable |
| new stack without box vs + one update per step (new stack) | 3 | 2 / 0 / 1 | 0 / 0 | +1 997 | 0.500 | 0.500 | +1 173, p 1.000 (dropped exp00 s0: +3 645) | not distinguishable |
| new stack without channel vs + one update per step (new stack) | 3 | 1 / 0 / 2 | 0 / 0 | +389 | 1.000 | 1.000 | −180, p 1.000 (dropped exp00 s0: +1 529) | not distinguishable |
| new stack with rolling stop vs + one update per step (new stack) | 3 | – | – | – | – | – | – | not compared: different stop rules |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `L0_original/hilserl_exp00_s0` | expert | 0 | 67 % | 100 % | `00000015279` (1 000–10 149) | converged at 23 189 (mini-eval) | 23 189 | 23 190 | 65 % | 470 | 18 276 | best window and last checkpoint differ by 33 pp |
| `L0_original/hilserl_int00_s0` | intermediate | 0 | 93 % | 100 % | `000000200889` (1 000–11 753) | converged at 26 795 (mini-eval) | 26 795 | 26 796 | 49 % | 301 | 21 535 |  |
| `L0_original/hilserl_nov00_s0` | novice | 0 | 56 % | 44 % | `00000001000474` (1 000–13 155) | budget reached, not converged | not converged (> 30 000) | 29 887 | 51 % | 235 | 11 728 |  |
| `L1_rotation/hilserl_exp00_s0` | expert | 0 | 89 % | 100 % | `00699` (1 000–4 694) | converged at 10 945 (mini-eval) | 10 945 | 10 946 | 50 % | 208 | 7 119 |  |
| `L1_rotation/hilserl_int00_s0` | intermediate | 0 | 78 % | 100 % | `009399` (1 000–5 049) | converged at 11 875 (mini-eval) | 11 875 | 11 876 | 46 % | 136 | 4 977 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `L1_rotation/hilserl_nov00_s0` | novice | 0 | 52 % | 78 % | `00071167` (1 000–7 472) | converged at 17 305 (mini-eval) | 17 305 | 17 306 | 46 % | 127 | 7 187 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `L5_full/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `0000499999` (1 000–9 180) | converged at 9 189 (mini-eval) | 9 189 | 9 190 | 37 % | 148 | 5 173 |  |
| `L5_full/hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `001299999` (1 000–8 518) | converged at 8 525 (mini-eval) | 8 525 | 8 526 | 30 % | 74 | 4 465 |  |
| `L5_full/hilserl_nov00_s0` | novice | 0 | 93 % | 89 % | `00020037988` (1 000–10 216) | converged at 10 492 (mini-eval) | 10 492 | 10 493 | 46 % | 74 | 4 220 |  |
| `L4_evalconv/hilserl_exp00_s0` | expert | 0 | 93 % | 100 % | `01799` (1 000–4 738) | converged at 10 798 (mini-eval) | 10 798 | 10 799 | 32 % | 158 | 6 669 |  |
| `L4_evalconv/hilserl_int00_s0` | intermediate | 0 | 30 % | 0 % | `00800` (1 000–4 130) | converged at 9 689 (mini-eval) | 9 689 | 9 690 | 48 % | 106 | 7 595 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `L4_evalconv/hilserl_nov00_s0` | novice | 0 | 67 % | 89 % | `0000000198` (1 000–9 835) | converged at 22 425 (mini-eval) | 22 425 | 22 426 | 42 % | 152 | 18 112 |  |
| `X_nobox/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `009999` (1 000–5 268) | converged at 5 544 (mini-eval) | 5 544 | 5 545 | 41 % | 91 | 3 315 |  |
| `X_nobox/hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `0004999` (1 000–6 625) | converged at 6 642 (mini-eval) | 6 642 | 6 643 | 40 % | 68 | 4 643 |  |
| `X_nobox/hilserl_nov00_s0` | novice | 0 | 85 % | 67 % | `0000000896` (1 000–9 804) | converged at 10 029 (mini-eval) | 10 029 | 10 030 | 42 % | 68 | 7 839 |  |
| `X_nochannel/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `00099969` (1 000–7 530) | converged at 7 660 (mini-eval) | 7 660 | 7 661 | 45 % | 143 | 3 581 |  |
| `X_nochannel/hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000001999` (1 000–9 169) | converged at 9 278 (mini-eval) | 9 278 | 9 279 | 32 % | 94 | 7 247 |  |
| `X_nochannel/hilserl_nov00_s0` | novice | 0 | 63 % | 100 % | `0000000089` (1 000–9 868) | converged at 10 100 (mini-eval) | 10 100 | 10 101 | 37 % | 59 | 7 980 | best window and last checkpoint differ by 37 pp |
| `X_noeval/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `03089999` (1 000–7 949) | converged at 7 961 (mini-eval) | 7 961 | 7 962 | 40 % | 144 | 3 556 |  |
| `X_noeval/hilserl_int00_s0` | intermediate | 0 | 85 % | 100 % | `0000000686599` (1 000–12 005) | converged at 12 014 (mini-eval) | 12 014 | 12 015 | 47 % | 141 | 7 267 |  |
| `X_noeval/hilserl_nov00_s0` | novice | 0 | 96 % | 100 % | `00010007899` (1 000–10 297) | converged at 10 314 (mini-eval) | 10 314 | 10 315 | 44 % | 70 | 3 867 |  |
| `L2_box/hilserl_exp00_s0` | expert | 0 | 93 % | 100 % | `000799` (1 000–5 116) | converged at 11 878 (mini-eval) | 11 878 | 11 879 | 34 % | 175 | 8 384 |  |
| `L2_box/hilserl_int00_s0` | intermediate | 0 | 70 % | 100 % | `1000199` (1 000–6 229) | converged at 14 394 (mini-eval) | 14 394 | 14 395 | 39 % | 150 | 9 210 |  |
| `L2_box/hilserl_nov00_s0` | novice | 0 | 63 % | 100 % | `0010359` (1 000–6 993) | converged at 16 246 (mini-eval) | 16 246 | 16 247 | 42 % | 117 | 10 437 | best window and last checkpoint differ by 37 pp |
| `L3_channel/hilserl_exp00_s0` | expert | 0 | 89 % | 100 % | `000699` (1 000–5 383) | converged at 12 466 (mini-eval) | 12 466 | 12 467 | 38 % | 205 | 6 812 |  |
| `L3_channel/hilserl_int00_s0` | intermediate | 0 | 96 % | 100 % | `010899` (1 000–5 884) | converged at 13 609 (mini-eval) | 13 609 | 13 610 | 33 % | 132 | 5 074 |  |
| `L3_channel/hilserl_nov00_s0` | novice | 0 | 96 % | 100 % | `000899` (1 000–5 694) | converged at 13 346 (mini-eval) | 13 346 | 13 347 | 46 % | 99 | 10 463 |  |

<!-- RUNS:LAD END -->

<!-- RUNS:CSA START -->
### Every run: Comprehensive study A: ensembles and asking (consistent experts and intermediates)

*96 runs, 96 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Comprehensive study: ensemble size](figures/curves/CSA-a.png)

*Comprehensive study: ensemble size (second machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: asking](figures/curves/CSA-b.png)

*Comprehensive study: asking (second machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); asks-40, asks-55, asks-70, ens-k16, ens-k4, ens-k8, random-55 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 12 are kept. The ruler scores the newest 8 kept checkpoints after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 8 (range 5–8) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 12 | 94 % | 67 %–100 % | 100 % | 6 % | 39 % | 5 460 |
| ensemble K 4 (`ens-k4`) | 12 | 97 % | 63 %–100 % | 98 % | 0 % | 38 % | 4 016 |
| ensemble K 8 (operator decides) (`ens-k8`) | 12 | 98 % | 81 %–100 % | 100 % | 0 % | 38 % | 4 751 |
| ensemble K 16 (`ens-k16`) | 12 | 95 % | 48 %–100 % | 99 % | 0 % | 37 % | 4 247 |
| asks 40 % (`asks-40`) | 12 | 97 % | 89 %–100 % | 98 % | 2 % | 45 % | 4 458 |
| asks 55 % (`asks-55`) | 12 | 93 % | 67 %–100 % | 99 % | 11 % | 52 % | 3 745 |
| asks 70 % (`asks-70`) | 12 | 98 % | 89 %–100 % | 100 % | 2 % | 56 % | 4 533 |
| random, as asks 55 % (`random-55`) | 12 | 98 % | 89 %–100 % | 97 % | 2 % | 47 % | 4 624 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble K 4 vs HIL-SERL | 12 | 5 / 1 / 6 | +3.4 pp | 0.219 | 0.406 | +7.1 pp (dropped int01 s1: -37.0 pp) | within noise: smaller than the seed-to-seed spread |
| ensemble K 8 (operator decides) vs HIL-SERL | 12 | 5 / 1 / 6 | +4.9 pp | 0.219 | 0.250 | +2.4 pp (dropped int02 s1: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| ensemble K 16 vs HIL-SERL | 12 | 5 / 2 / 5 | +1.5 pp | 0.453 | 0.438 | +6.4 pp (dropped int01 s0: -51.9 pp) | no difference: under 3 pp on average |
| asks 40 % vs ensemble K 8 (operator decides) | 12 | 1 / 6 / 5 | -1.5 pp | 0.125 | 0.219 | -3.4 pp (dropped int01 s0: +18.5 pp) | no difference: under 3 pp on average |
| asks 55 % vs ensemble K 8 (operator decides) | 12 | 0 / 5 / 7 | -5.9 pp | 0.062 | 0.062 | -3.4 pp (dropped int00 s0: -33.3 pp) | within noise: smaller than the seed-to-seed spread |
| asks 70 % vs ensemble K 8 (operator decides) | 12 | 1 / 3 / 8 | -0.3 pp | 0.625 | 0.875 | -2.0 pp (dropped int01 s0: +18.5 pp) | no difference: under 3 pp on average |
| random, as asks 55 % vs ensemble K 8 (operator decides) | 12 | 1 / 3 / 8 | -0.3 pp | 0.625 | 0.875 | -2.0 pp (dropped int01 s0: +18.5 pp) | no difference: under 3 pp on average |
| asks 55 % vs random, as asks 55 % | 12 | 1 / 6 / 5 | -5.6 pp | 0.125 | 0.094 | -3.4 pp (dropped int00 s0: -29.6 pp) | within noise: smaller than the seed-to-seed spread |
| asks 55 % vs HIL-SERL | 12 | 4 / 4 / 4 | -0.9 pp | 1.000 | 0.969 | +2.0 pp (dropped int00 s0: -33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| ensemble K 4 vs HIL-SERL | 12 | 9 / 3 / 0 | +1 293 | 0.146 |
| ensemble K 8 (operator decides) vs HIL-SERL | 12 | 9 / 3 / 0 | +835 | 0.146 |
| ensemble K 16 vs HIL-SERL | 12 | 7 / 5 / 0 | +1 065 | 0.774 |
| asks 40 % vs ensemble K 8 (operator decides) | 12 | 6 / 6 / 0 | −378 | 1.000 |
| asks 55 % vs ensemble K 8 (operator decides) | 12 | 7 / 5 / 0 | +204 | 0.774 |
| asks 70 % vs ensemble K 8 (operator decides) | 12 | 7 / 5 / 0 | −286 | 0.774 |
| random, as asks 55 % vs ensemble K 8 (operator decides) | 12 | 7 / 5 / 0 | −132 | 0.774 |
| asks 55 % vs random, as asks 55 % | 12 | 7 / 5 / 0 | +337 | 0.774 |
| asks 55 % vs HIL-SERL | 12 | 8 / 4 / 0 | +1 039 | 0.388 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble K 4 vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/81, exp02 s0: 100/89, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 63/100, int02 s0: 100/100, int02 s1: 100/67 |
| ensemble K 8 (operator decides) vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/81, exp02 s0: 100/89, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 81/100, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 100/67 |
| ensemble K 16 vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/81, exp02 s0: 100/89, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 48/100, int01 s1: 93/100, int02 s0: 100/100, int02 s1: 100/67 |
| asks 40 % vs ensemble K 8 (operator decides) | exp00 s0: 96/100, exp00 s1: 89/100, exp01 s0: 89/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/81, int01 s1: 96/100, int02 s0: 96/100, int02 s1: 96/100 |
| asks 55 % vs ensemble K 8 (operator decides) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 85/100, exp01 s1: 96/100, exp02 s0: 100/100, exp02 s1: 93/100, int00 s0: 67/100, int00 s1: 100/100, int01 s0: 81/81, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 89/100 |
| asks 70 % vs ensemble K 8 (operator decides) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 96/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 89/100, int01 s0: 100/81, int01 s1: 93/100, int02 s0: 100/100, int02 s1: 100/100 |
| random, as asks 55 % vs ensemble K 8 (operator decides) | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 96/100, int00 s1: 100/100, int01 s0: 100/81, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 93/100 |
| asks 55 % vs random, as asks 55 % | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 85/100, exp01 s1: 96/100, exp02 s0: 100/100, exp02 s1: 93/100, int00 s0: 67/96, int00 s1: 100/100, int01 s0: 81/100, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 89/93 |
| asks 55 % vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 85/89, exp01 s1: 96/81, exp02 s0: 100/89, exp02 s1: 93/100, int00 s0: 67/100, int00 s1: 100/100, int01 s0: 81/100, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 89/67 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 12 | 12 | 1 | 7 640 | 5 148–11 103 | 7 804 | expert 6 972 (6/6), intermediate 8 228 (6/6) |
| ensemble K 4 (`ens-k4`) | 12 | 12 | 4 | 7 688 | 5 004–10 383 | 7 463 | expert 6 482 (6/6), intermediate 8 654 (6/6) |
| ensemble K 8 (operator decides) (`ens-k8`) | 12 | 12 | 2 | 7 440 | 5 016–12 717 | 8 125 | expert 7 096 (6/6), intermediate 8 049 (6/6) |
| ensemble K 16 (`ens-k16`) | 12 | 12 | 5 | 7 866 | 5 088–9 303 | 7 157 | expert 5 321 (6/6), intermediate 8 632 (6/6) |
| asks 40 % (`asks-40`) | 12 | 12 | 1 | 6 834 | 5 118–10 334 | 7 618 | expert 6 614 (6/6), intermediate 7 994 (6/6) |
| asks 55 % (`asks-55`) | 12 | 12 | 7 | 5 828 | 5 003–12 061 | 6 924 | expert 5 636 (6/6), intermediate 6 912 (6/6) |
| asks 70 % (`asks-70`) | 12 | 12 | 4 | 6 558 | 5 046–10 581 | 7 073 | expert 5 735 (6/6), intermediate 7 230 (6/6) |
| random, as asks 55 % (`random-55`) | 12 | 12 | 5 | 7 316 | 5 143–10 559 | 7 286 | expert 5 559 (6/6), intermediate 8 125 (6/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble K 4 vs HIL-SERL | 12 | 4 / 3 / 5 | 0 / 0 | +341 | 1.000 | 0.375 | −43, p 1.000 (dropped int00 s1: +4 565) | not distinguishable |
| ensemble K 8 (operator decides) vs HIL-SERL | 12 | 3 / 4 / 5 | 0 / 0 | −321 | 1.000 | 0.812 | +125, p 1.000 (dropped int02 s1: −5 227) | not distinguishable |
| ensemble K 16 vs HIL-SERL | 12 | 4 / 2 / 6 | 0 / 0 | +647 | 0.688 | 0.219 | +380, p 1.000 (dropped exp02 s1: +3 578) | not distinguishable |
| asks 40 % vs ensemble K 8 (operator decides) | 12 | 5 / 3 / 4 | 0 / 0 | +508 | 0.727 | 0.461 | +844, p 0.453 (dropped int00 s1: −3 197) | not distinguishable |
| asks 55 % vs ensemble K 8 (operator decides) | 12 | 7 / 1 / 4 | 0 / 0 | +1 201 | 0.070 | 0.055 | +871, p 0.125 (dropped exp00 s1: +4 832) | suggestive, not significant |
| asks 70 % vs ensemble K 8 (operator decides) | 12 | 5 / 0 / 7 | 0 / 0 | +1 052 | 0.062 | 0.062 | +669, p 0.125 (dropped exp00 s1: +5 267) | suggestive, not significant |
| random, as asks 55 % vs ensemble K 8 (operator decides) | 12 | 5 / 1 / 6 | 0 / 0 | +839 | 0.219 | 0.156 | +449, p 0.375 (dropped exp00 s1: +5 135) | not distinguishable |
| asks 55 % vs random, as asks 55 % | 12 | 3 / 2 / 7 | 0 / 0 | +362 | 1.000 | 0.625 | +99, p 1.000 (dropped int00 s1: +3 251) | not distinguishable |
| asks 55 % vs HIL-SERL | 12 | 5 / 2 / 5 | 0 / 0 | +880 | 0.453 | 0.688 | +472, p 0.688 (dropped int00 s1: +5 359) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_exp00_s0` | expert | 0 | 96 % | 100 % | `00100899` (1 000–7 561) | converged at 7 451 (mini-eval) | 7 451 | 7 452 | 37 % | 105 | 5 448 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `0001999` (1 000–6 589) | converged at 6 493 (mini-eval) | 6 493 | 6 494 | 42 % | 118 | 4 493 |  |
| `hilserl_exp01_s0` | expert | 0 | 89 % | 100 % | `0000879` (1 000–6 232) | converged at 6 197 (mini-eval) | 6 197 | 6 198 | 41 % | 106 | 4 164 |  |
| `hilserl_exp01_s1` | expert | 1 | 81 % | 100 % | `00002949` (1 000–7 871) | converged at 7 790 (mini-eval) | 7 790 | 7 791 | 42 % | 139 | 5 788 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp02_s0` | expert | 0 | 89 % | 100 % | `009699` (1 000–5 065) | converged at 5 148 (mini-eval) | 5 148 | 5 149 | 45 % | 91 | 2 273 |  |
| `hilserl_exp02_s1` | expert | 1 | 100 % | 100 % | `00000999` (2 000–8 953) | converged at 8 890 (mini-eval) | 8 890 | 8 891 | 40 % | 157 | 6 866 |  |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `00003999` (2 000–8 016) | converged at 7 957 (mini-eval) | 7 957 | 7 958 | 38 % | 87 | 5 927 |  |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `00249999` (5 000–11 380) | converged at 11 103 (mini-eval) | 11 103 | 11 104 | 32 % | 108 | 7 102 |  |
| `hilserl_int01_s0` | intermediate | 0 | 100 % | 100 % | `20589999` (2 000–8 600) | converged at 8 498 (mini-eval) | 8 498 | 8 499 | 35 % | 77 | 4 441 |  |
| `hilserl_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (4 000–10 028) | converged at 9 954 (mini-eval) | 9 954 | 9 955 | 39 % | 101 | 7 946 |  |
| `hilserl_int02_s0` | intermediate | 0 | 100 % | 100 % | `0001999` (1 000–6 667) | converged at 6 677 (mini-eval) | 6 677 | 6 678 | 32 % | 60 | 4 645 |  |
| `hilserl_int02_s1` | intermediate | 1 | 67 % | 100 % | `06104909` (1 000–7 548) | converged at 7 490 (mini-eval) | 7 490 | 7 491 | 45 % | 86 | 5 472 | best window and last checkpoint differ by 33 pp; falls back after learning (3 checkpoints at least 4 poses below the best so far) |
| `ens-k4_exp00_s0` | expert | 0 | 100 % | 100 % | `00348999` (7 000–13 330) | converged at 8 266 (mini-eval) | 8 266 | 8 267 | 32 % | 120 | 6 256 | 120 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by outcome_filter 8, safety_veto 9 |
| `ens-k4_exp00_s1` | expert | 1 | 100 % | 78 % | `05599997` (6 000–12 320) | converged at 7 134 (mini-eval) | 7 134 | 7 135 | 43 % | 127 | 1 947 | 127 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 2, safety_veto 19 |
| `ens-k4_exp01_s0` | expert | 0 | 100 % | 100 % | `694999` (6 000–10 103) | converged at 5 004 (mini-eval) | 5 004 | 5 005 | 49 % | 96 | 1 109 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 96 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by safety_veto 14 |
| `ens-k4_exp01_s1` | expert | 1 | 100 % | 100 % | `00799999` (7 000–13 799) | converged at 8 596 (mini-eval) | 8 596 | 8 597 | 29 % | 123 | 4 574 | 123 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 16 |
| `ens-k4_exp02_s0` | expert | 0 | 100 % | 100 % | `129999` (6 000–10 130) | converged at 5 009 (mini-eval) | 5 009 | 5 010 | 43 % | 82 | 2 517 | 82 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 1 |
| `ens-k4_exp02_s1` | expert | 1 | 100 % | 100 % | `010999` (6 000–10 894) | converged at 5 829 (mini-eval) | 5 829 | 5 830 | 42 % | 99 | 3 807 | 99 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 15 |
| `ens-k4_int00_s0` | intermediate | 0 | 100 % | 100 % | `10009999` (8 000–14 222) | converged at 9 067 (mini-eval) | 9 067 | 9 068 | 38 % | 98 | 5 035 | 98 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 6 |
| `ens-k4_int00_s1` | intermediate | 1 | 100 % | 100 % | `0001999` (6 000–11 520) | converged at 6 538 (mini-eval) | 6 538 | 6 539 | 24 % | 50 | 4 447 | 50 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 8, safety_veto 5 |
| `ens-k4_int01_s0` | intermediate | 0 | 100 % | 100 % | `10379999` (7 000–13 358) | converged at 8 241 (mini-eval) | 8 241 | 8 242 | 41 % | 86 | 4 226 | 86 takeovers logged; 29 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 11 |
| `ens-k4_int01_s1` | intermediate | 1 | 63 % | 100 % | `003269` (6 000–10 681) | converged at 5 939 (mini-eval) | 5 939 | 5 940 | 40 % | 65 | 3 664 | best window and last checkpoint differ by 37 pp; 65 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 10 |
| `ens-k4_int02_s0` | intermediate | 0 | 100 % | 100 % | `59999999` (8 000–14 831) | converged at 9 545 (mini-eval) | 9 545 | 9 546 | 34 % | 90 | 3 332 | 90 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 11, safety_veto 9 |
| `ens-k4_int02_s1` | intermediate | 1 | 100 % | 100 % | `01008999` (9 000–15 158) | converged at 10 383 (mini-eval) | 10 383 | 10 384 | 43 % | 114 | 8 135 | 114 takeovers logged; 52 flagged by the filters but kept (this mode only logs them); by outcome_filter 40, safety_veto 12 |
| `ens-k8_exp00_s0` | expert | 0 | 100 % | 100 % | `00379999` (9 000–15 470) | converged at 10 248 (mini-eval) | 10 248 | 10 249 | 42 % | 187 | 6 243 | 187 takeovers logged; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 18 |
| `ens-k8_exp00_s1` | expert | 1 | 100 % | 100 % | `63113999` (9 000–15 551) | converged at 10 332 (mini-eval) | 10 332 | 10 333 | 33 % | 140 | 4 206 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 140 takeovers logged; 34 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 27 |
| `ens-k8_exp01_s0` | expert | 0 | 100 % | 100 % | `01899999` (6 000–12 421) | converged at 7 287 (mini-eval) | 7 287 | 7 288 | 38 % | 113 | 1 727 | 113 takeovers logged; 30 flagged by the filters but kept (this mode only logs them); by safety_veto 15, outcome_filter 15 |
| `ens-k8_exp01_s1` | expert | 1 | 100 % | 100 % | `0020999` (6 000–11 972) | converged at 6 905 (mini-eval) | 6 905 | 6 906 | 44 % | 122 | 4 894 | 122 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 11 |
| `ens-k8_exp02_s0` | expert | 0 | 100 % | 100 % | `079999` (6 000–10 159) | converged at 5 016 (mini-eval) | 5 016 | 5 017 | 46 % | 91 | 2 017 | 91 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 1 |
| `ens-k8_exp02_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 550) | converged at 5 520 (mini-eval) | 5 520 | 5 521 | 40 % | 97 | 3 485 | 97 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 20, safety_veto 5 |
| `ens-k8_int00_s0` | intermediate | 0 | 100 % | 100 % | `00006999` (6 000–12 575) | converged at 7 453 (mini-eval) | 7 453 | 7 454 | 29 % | 68 | 5 454 | 68 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by safety_veto 9, outcome_filter 11 |
| `ens-k8_int00_s1` | intermediate | 1 | 100 % | 100 % | `00049999` (6 000–12 224) | converged at 7 137 (mini-eval) | 7 137 | 7 138 | 23 % | 47 | 5 128 | 47 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 5, safety_veto 9 |
| `ens-k8_int01_s0` | intermediate | 0 | 81 % | 100 % | `00000499` (7 000–13 879) | converged at 8 815 (mini-eval) | 8 815 | 8 816 | 34 % | 81 | 6 809 | 81 takeovers logged; 45 flagged by the filters but kept (this mode only logs them); by safety_veto 9, outcome_filter 36 |
| `ens-k8_int01_s1` | intermediate | 1 | 100 % | 100 % | `00066999` (7 000–13 750) | converged at 8 645 (mini-eval) | 8 645 | 8 646 | 45 % | 105 | 4 609 | 105 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 13 |
| `ens-k8_int02_s0` | intermediate | 0 | 100 % | 100 % | `00299999` (6 000–12 593) | converged at 7 428 (mini-eval) | 7 428 | 7 429 | 39 % | 76 | 3 409 | 76 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by safety_veto 7, outcome_filter 7 |
| `ens-k8_int02_s1` | intermediate | 1 | 100 % | 100 % | `06087999` (11 000–17 842) | converged at 12 717 (mini-eval) | 12 717 | 12 718 | 43 % | 145 | 6 562 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 145 takeovers logged; 64 flagged by the filters but kept (this mode only logs them); by safety_veto 26, outcome_filter 38 |
| `ens-k16_exp00_s0` | expert | 0 | 100 % | 100 % | `00199999` (7 000–13 137) | converged at 7 995 (mini-eval) | 7 995 | 7 996 | 41 % | 140 | 5 993 | 140 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 15 |
| `ens-k16_exp00_s1` | expert | 1 | 100 % | 100 % | `019999` (6 000–10 612) | converged at 5 569 (mini-eval) | 5 569 | 5 570 | 49 % | 122 | 3 513 | 122 takeovers logged; 35 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 17 |
| `ens-k16_exp01_s0` | expert | 0 | 100 % | 100 % | `009999` (6 000–10 200) | converged at 5 088 (mini-eval) | 5 088 | 5 089 | 30 % | 66 | 2 591 | 66 takeovers logged; 10 flagged by the filters but kept (this mode only logs them); by outcome_filter 3, safety_veto 7 |
| `ens-k16_exp01_s1` | expert | 1 | 100 % | 100 % | `005999` (6 000–10 236) | converged at 5 132 (mini-eval) | 5 132 | 5 133 | 41 % | 85 | 2 612 | 85 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 4, safety_veto 11 |
| `ens-k16_exp02_s0` | expert | 0 | 100 % | 100 % | `000999` (6 000–10 385) | converged at 5 330 (mini-eval) | 5 330 | 5 331 | 35 % | 85 | 3 268 | 85 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 12, safety_veto 7 |
| `ens-k16_exp02_s1` | expert | 1 | 100 % | 100 % | `100999` (6 000–10 412) | converged at 5 312 (mini-eval) | 5 312 | 5 313 | 36 % | 74 | 3 304 | 74 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 10 |
| `ens-k16_int00_s0` | intermediate | 0 | 100 % | 100 % | `34099999` (8 000–14 468) | converged at 9 303 (mini-eval) | 9 303 | 9 304 | 39 % | 96 | 2 803 | 96 takeovers logged; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 15 |
| `ens-k16_int00_s1` | intermediate | 1 | 100 % | 100 % | `00679999` (8 000–14 150) | converged at 8 991 (mini-eval) | 8 991 | 8 992 | 29 % | 77 | 4 981 | 77 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 11, safety_veto 7 |
| `ens-k16_int01_s0` | intermediate | 0 | 48 % | 89 % | `00000328` (6 000–12 913) | converged at 8 004 (mini-eval) | 8 004 | 8 005 | 30 % | 68 | 5 959 | best window and last checkpoint differ by 41 pp; 68 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 4 |
| `ens-k16_int01_s1` | intermediate | 1 | 93 % | 100 % | `00754889` (8 000–14 298) | converged at 9 152 (mini-eval) | 9 152 | 9 153 | 39 % | 93 | 5 129 | 93 takeovers logged; 40 flagged by the filters but kept (this mode only logs them); by outcome_filter 20, safety_veto 20 |
| `ens-k16_int02_s0` | intermediate | 0 | 100 % | 100 % | `00004999` (6 000–12 538) | converged at 7 738 (mini-eval) | 7 738 | 7 739 | 36 % | 73 | 5 532 | 73 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 27, safety_veto 11 |
| `ens-k16_int02_s1` | intermediate | 1 | 100 % | 100 % | `00006999` (7 000–13 077) | converged at 8 273 (mini-eval) | 8 273 | 8 274 | 37 % | 74 | 6 096 | 74 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 27, safety_veto 11 |
| `asks-40_exp00_s0` | expert | 0 | 96 % | 100 % | `00008989` (8 000–14 434) | converged at 9 376 (mini-eval) | 9 376 | 9 377 | 53 % | 262 | 7 357 | 262 takeovers logged; 97 % requested; 114 flagged by the filters but kept (this mode only logs them); by outcome_filter 96, safety_veto 18 |
| `asks-40_exp00_s1` | expert | 1 | 89 % | 100 % | `04095699` (7 000–13 150) | converged at 8 051 (mini-eval) | 8 051 | 8 052 | 51 % | 227 | 4 035 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 227 takeovers logged; 98 % requested; 66 flagged by the filters but kept (this mode only logs them); by outcome_filter 36, safety_veto 30 |
| `asks-40_exp01_s0` | expert | 0 | 89 % | 78 % | `00897` (6 000–9 975) | converged at 5 118 (mini-eval) | 5 118 | 5 119 | 52 % | 136 | 1 281 | 136 takeovers logged; 98 % requested; 26 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 13 |
| `asks-40_exp01_s1` | expert | 1 | 100 % | 100 % | `0106999` (6 000–11 696) | converged at 6 641 (mini-eval) | 6 641 | 6 642 | 50 % | 186 | 4 641 | 186 takeovers logged; 98 % requested; 56 flagged by the filters but kept (this mode only logs them); by outcome_filter 45, safety_veto 11 |
| `asks-40_exp02_s0` | expert | 0 | 100 % | 100 % | `3029999` (6 000–11 440) | converged at 6 421 (mini-eval) | 6 421 | 6 422 | 53 % | 165 | 4 332 | 165 takeovers logged; 96 % requested; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 12, safety_veto 16 |
| `asks-40_exp02_s1` | expert | 1 | 100 % | 100 % | `0018999` (6 000–11 681) | converged at 6 587 (mini-eval) | 6 587 | 6 588 | 50 % | 178 | 4 584 | 178 takeovers logged; 98 % requested; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 32, safety_veto 9 |
| `asks-40_int00_s0` | intermediate | 0 | 100 % | 100 % | `0006999` (6 000–11 367) | converged at 6 361 (mini-eval) | 6 361 | 6 362 | 37 % | 87 | 4 317 | 87 takeovers logged; 93 % requested; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 7 |
| `asks-40_int00_s1` | intermediate | 1 | 100 % | 100 % | `10399999` (9 000–15 480) | converged at 10 334 (mini-eval) | 10 334 | 10 335 | 38 % | 154 | 6 317 | 154 takeovers logged; 92 % requested; 74 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 62 |
| `asks-40_int01_s0` | intermediate | 0 | 100 % | 100 % | `40018999` (8 000–14 067) | converged at 8 963 (mini-eval) | 8 963 | 8 964 | 37 % | 130 | 6 955 | 130 takeovers logged; 89 % requested; 62 flagged by the filters but kept (this mode only logs them); by outcome_filter 50, safety_veto 12 |
| `asks-40_int01_s1` | intermediate | 1 | 96 % | 100 % | `0013899` (6 000–11 175) | converged at 6 219 (mini-eval) | 6 219 | 6 220 | 42 % | 87 | 4 155 | 87 takeovers logged; 93 % requested; 50 flagged by the filters but kept (this mode only logs them); by safety_veto 9, outcome_filter 41 |
| `asks-40_int02_s0` | intermediate | 0 | 96 % | 100 % | `00949899` (6 000–12 160) | converged at 7 026 (mini-eval) | 7 026 | 7 027 | 37 % | 81 | 2 800 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 81 takeovers logged; 90 % requested; 29 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 14 |
| `asks-40_int02_s1` | intermediate | 1 | 96 % | 100 % | `00209899` (9 000–15 447) | converged at 10 314 (mini-eval) | 10 314 | 10 315 | 37 % | 134 | 8 310 | 134 takeovers logged; 85 % requested; 54 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 43 |
| `asks-55_exp00_s0` | expert | 0 | 100 % | 100 % | `10399999` (11 000–17 135) | converged at 12 061 (mini-eval) | 12 061 | 12 062 | 60 % | 342 | 8 003 | 342 takeovers logged; 97 % requested; 160 flagged by the filters but kept (this mode only logs them); by outcome_filter 124, safety_veto 36 |
| `asks-55_exp00_s1` | expert | 1 | 100 % | 100 % | `009999` (6 000–10 563) | converged at 5 500 (mini-eval) | 5 500 | 5 501 | 56 % | 146 | 3 467 | 146 takeovers logged; 100 % requested; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 14, safety_veto 14 |
| `asks-55_exp01_s0` | expert | 0 | 85 % | 89 % | `009688` (6 000–10 863) | converged at 5 771 (mini-eval) | 5 771 | 5 772 | 60 % | 166 | 3 755 | 166 takeovers logged; 94 % requested; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 5, safety_veto 15 |
| `asks-55_exp01_s1` | expert | 1 | 96 % | 100 % | `019989` (6 000–10 012) | converged at 5 046 (mini-eval) | 5 046 | 5 047 | 53 % | 137 | 2 221 | 137 takeovers logged; 99 % requested; 38 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 26 |
| `asks-55_exp02_s0` | expert | 0 | 100 % | 100 % | `008999` (6 000–10 093) | converged at 5 003 (mini-eval) | 5 003 | 5 004 | 56 % | 133 | 1 175 | 133 takeovers logged; 92 % requested; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 9 |
| `asks-55_exp02_s1` | expert | 1 | 93 % | 100 % | `008799` (6 000–10 914) | converged at 5 886 (mini-eval) | 5 886 | 5 887 | 59 % | 151 | 3 833 | 151 takeovers logged; 99 % requested; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 15 |
| `asks-55_int00_s0` | intermediate | 0 | 67 % | 100 % | `001099` (6 000–10 336) | converged at 5 287 (mini-eval) | 5 287 | 5 288 | 49 % | 78 | 3 284 | best window and last checkpoint differ by 33 pp; 78 takeovers logged; 83 % requested; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 6 |
| `asks-55_int00_s1` | intermediate | 1 | 100 % | 100 % | `000999` (6 000–10 818) | converged at 5 744 (mini-eval) | 5 744 | 5 745 | 45 % | 89 | 3 736 | 89 takeovers logged; 92 % requested; 35 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 21 |
| `asks-55_int01_s0` | intermediate | 0 | 81 % | 100 % | `00004499` (7 000–13 066) | converged at 8 284 (mini-eval) | 8 284 | 8 285 | 44 % | 126 | 6 181 | 126 takeovers logged; 90 % requested; 52 flagged by the filters but kept (this mode only logs them); by outcome_filter 38, safety_veto 14 |
| `asks-55_int01_s1` | intermediate | 1 | 100 % | 100 % | `00006999` (6 000–12 070) | converged at 7 069 (mini-eval) | 7 069 | 7 070 | 47 % | 115 | 3 065 | 115 takeovers logged; 91 % requested; 27 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 19 |
| `asks-55_int02_s0` | intermediate | 0 | 100 % | 100 % | `0029999` (6 000–11 700) | converged at 6 755 (mini-eval) | 6 755 | 6 756 | 48 % | 90 | 4 704 | 90 takeovers logged; 86 % requested; 39 flagged by the filters but kept (this mode only logs them); by outcome_filter 29, safety_veto 10 |
| `asks-55_int02_s1` | intermediate | 1 | 89 % | 100 % | `00093699` (9 000–15 725) | converged at 10 686 (mini-eval) | 10 686 | 10 687 | 48 % | 147 | 8 667 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 147 takeovers logged; 88 % requested; 75 flagged by the filters but kept (this mode only logs them); by safety_veto 28, outcome_filter 47 |
| `asks-70_exp00_s0` | expert | 0 | 100 % | 100 % | `01001999` (8 000–14 581) | converged at 9 451 (mini-eval) | 9 451 | 9 452 | 66 % | 264 | 7 447 | 264 takeovers logged; 97 % requested; 55 flagged by the filters but kept (this mode only logs them); by outcome_filter 37, safety_veto 18 |
| `asks-70_exp00_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 125) | converged at 5 065 (mini-eval) | 5 065 | 5 066 | 62 % | 134 | 2 981 | 134 takeovers logged; 94 % requested; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 8 |
| `asks-70_exp01_s0` | expert | 0 | 100 % | 100 % | `0108999` (6 000–11 244) | converged at 6 146 (mini-eval) | 6 146 | 6 147 | 63 % | 175 | 4 143 | 175 takeovers logged; 97 % requested; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 2, safety_veto 16 |
| `asks-70_exp01_s1` | expert | 1 | 100 % | 100 % | `0040999` (6 000–11 574) | converged at 6 487 (mini-eval) | 6 487 | 6 488 | 62 % | 171 | 4 486 | 171 takeovers logged; 96 % requested; 43 flagged by the filters but kept (this mode only logs them); by outcome_filter 21, safety_veto 22 |
| `asks-70_exp02_s0` | expert | 0 | 96 % | 100 % | `207989` (6 000–10 113) | converged at 5 046 (mini-eval) | 5 046 | 5 047 | 63 % | 129 | 2 612 | 129 takeovers logged; 97 % requested; 26 flagged by the filters but kept (this mode only logs them); by outcome_filter 14, safety_veto 12 |
| `asks-70_exp02_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 360) | converged at 5 324 (mini-eval) | 5 324 | 5 325 | 63 % | 135 | 3 322 | 135 takeovers logged; 97 % requested; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 22 |
| `asks-70_int00_s0` | intermediate | 0 | 100 % | 100 % | `0062999` (6 000–11 845) | converged at 6 768 (mini-eval) | 6 768 | 6 769 | 47 % | 91 | 4 749 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 91 takeovers logged; 92 % requested; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 9 |
| `asks-70_int00_s1` | intermediate | 1 | 89 % | 100 % | `004699` (6 000–10 937) | converged at 5 906 (mini-eval) | 5 906 | 5 907 | 52 % | 81 | 3 890 | 81 takeovers logged; 95 % requested; 29 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 18 |
| `asks-70_int01_s0` | intermediate | 0 | 100 % | 100 % | `00000999` (8 000–14 676) | converged at 9 785 (mini-eval) | 9 785 | 9 786 | 53 % | 143 | 7 782 | 143 takeovers logged; 91 % requested; 57 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 16 |
| `asks-70_int01_s1` | intermediate | 1 | 93 % | 100 % | `0000799` (6 000–11 629) | converged at 6 629 (mini-eval) | 6 629 | 6 630 | 50 % | 102 | 4 581 | 102 takeovers logged; 95 % requested; 36 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 28 |
| `asks-70_int02_s0` | intermediate | 0 | 100 % | 100 % | `05200999` (6 000–12 740) | converged at 7 693 (mini-eval) | 7 693 | 7 694 | 50 % | 102 | 5 662 | 102 takeovers logged; 95 % requested; 37 flagged by the filters but kept (this mode only logs them); by outcome_filter 24, safety_veto 13 |
| `asks-70_int02_s1` | intermediate | 1 | 100 % | 100 % | `00799999` (9 000–15 794) | converged at 10 581 (mini-eval) | 10 581 | 10 582 | 44 % | 132 | 6 324 | 132 takeovers logged; 92 % requested; 50 flagged by the filters but kept (this mode only logs them); by safety_veto 21, outcome_filter 29 |
| `random-55_exp00_s0` | expert | 0 | 89 % | 78 % | `00014987` (9 000–15 202) | converged at 10 125 (mini-eval) | 10 125 | 10 126 | 54 % | 328 | 4 055 | 328 takeovers logged; 98 % requested; 82 flagged by the filters but kept (this mode only logs them); by outcome_filter 57, safety_veto 25 |
| `random-55_exp00_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 248) | converged at 5 197 (mini-eval) | 5 197 | 5 198 | 55 % | 159 | 3 185 | 159 takeovers logged; 99 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 56, safety_veto 14 |
| `random-55_exp01_s0` | expert | 0 | 100 % | 100 % | `03699999` (6 000–12 238) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 55 % | 224 | 5 193 | 224 takeovers logged; 96 % requested; 53 flagged by the filters but kept (this mode only logs them); by outcome_filter 39, safety_veto 14 |
| `random-55_exp01_s1` | expert | 1 | 100 % | 100 % | `006999` (6 000–10 725) | converged at 5 666 (mini-eval) | 5 666 | 5 667 | 52 % | 187 | 3 643 | 187 takeovers logged; 97 % requested; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 34, safety_veto 8 |
| `random-55_exp02_s0` | expert | 0 | 100 % | 100 % | `002999` (6 000–10 500) | converged at 5 452 (mini-eval) | 5 452 | 5 453 | 52 % | 171 | 3 415 | 171 takeovers logged; 96 % requested; 52 flagged by the filters but kept (this mode only logs them); by outcome_filter 42, safety_veto 10 |
| `random-55_exp02_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 444) | converged at 5 411 (mini-eval) | 5 411 | 5 412 | 54 % | 167 | 3 374 | 167 takeovers logged; 99 % requested; 43 flagged by the filters but kept (this mode only logs them); by outcome_filter 28, safety_veto 15 |
| `random-55_int00_s0` | intermediate | 0 | 96 % | 89 % | `00202998` (6 000–12 778) | converged at 7 686 (mini-eval) | 7 686 | 7 687 | 39 % | 119 | 5 673 | 119 takeovers logged; 91 % requested; 35 flagged by the filters but kept (this mode only logs them); by outcome_filter 26, safety_veto 9 |
| `random-55_int00_s1` | intermediate | 1 | 100 % | 100 % | `00029999` (8 000–14 123) | converged at 8 995 (mini-eval) | 8 995 | 8 996 | 42 % | 152 | 6 996 | 152 takeovers logged; 90 % requested; 85 flagged by the filters but kept (this mode only logs them); by safety_veto 17, outcome_filter 68 |
| `random-55_int01_s0` | intermediate | 0 | 100 % | 100 % | `00004999` (7 000–13 556) | converged at 8 564 (mini-eval) | 8 564 | 8 565 | 44 % | 152 | 6 559 | 152 takeovers logged; 93 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 56, safety_veto 14 |
| `random-55_int01_s1` | intermediate | 1 | 100 % | 100 % | `00069999` (6 000–12 532) | converged at 7 426 (mini-eval) | 7 426 | 7 427 | 38 % | 127 | 5 420 | 127 takeovers logged; 94 % requested; 50 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 42 |
| `random-55_int02_s0` | intermediate | 0 | 100 % | 100 % | `007999` (6 000–10 175) | converged at 5 143 (mini-eval) | 5 143 | 5 144 | 34 % | 66 | 2 124 | 66 takeovers logged; 89 % requested; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 22, safety_veto 3 |
| `random-55_int02_s1` | intermediate | 1 | 93 % | 100 % | `00316889` (9 000–15 678) | converged at 10 559 (mini-eval) | 10 559 | 10 560 | 42 % | 159 | 6 499 | 159 takeovers logged; 91 % requested; 74 flagged by the filters but kept (this mode only logs them); by safety_veto 20, outcome_filter 54 |

<!-- RUNS:CSA END -->

<!-- RUNS:CSB START -->
### Every run: Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL

*72 runs, 71 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Comprehensive study: grading corrections](figures/curves/CSB-a.png)

*Comprehensive study: grading corrections (second machine, new stack; 9 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: published methods](figures/curves/CSB-b.png)

*Comprehensive study: published methods (second machine, new stack; runs per line: ensemble, keep everything 9, HIL-SERL 9, E2HiL 8, HiRIL 9). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); beh-discard, beh-reweight, keepall, oracle-reweight, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 12 are kept. The ruler scores the newest 8 kept checkpoints after the warm start (learner step > 5 000); for arms without a warm start (e2hil, hilserl, hiril) every kept checkpoint: 8 (range 5–8) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 9 | 98 % | 93 %–100 % | 98 % | 4 % | 43 % | 3 570 |
| discard (behavioural) (`beh-discard`) | 9 | 99 % | 96 %–100 % | 100 % | 0 % | 44 % | 2 789 |
| re-weight (behavioural) (`beh-reweight`) | 9 | 99 % | 96 %–100 % | 99 % | 0 % | 39 % | 3 294 |
| re-weight (perfect score) (`oracle-reweight`) | 9 | 98 % | 89 %–100 % | 99 % | 7 % | 41 % | 2 547 |
| perfect filter (`perfect-filter`) | 9 | 95 % | 85 %–100 % | 99 % | 11 % | 41 % | 2 993 |
| HIL-SERL (`hilserl`) | 9 | 88 % | 59 %–100 % | 99 % | 37 % | 46 % | 3 730 |
| E2HiL (`e2hil`) | 9 | 99 % | 93 %–100 % | 100 % | 4 % | 45 % | 6 248 |
| HiRIL (`hiril`) | 9 | 77 % | 52 %–96 % | 67 % | 33 % | 8 % | 19 266 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| discard (behavioural) vs ensemble, keep everything | 9 | 1 / 0 / 8 | +0.8 pp | 1.000 | 1.000 | +0.0 pp (dropped exp02 s1: +7.4 pp) | no difference: under 3 pp on average |
| re-weight (behavioural) vs ensemble, keep everything | 9 | 3 / 2 / 4 | +0.8 pp | 1.000 | 0.750 | +0.0 pp (dropped exp02 s1: +7.4 pp) | no difference: under 3 pp on average |
| re-weight (perfect score) vs ensemble, keep everything | 9 | 3 / 3 / 3 | -0.8 pp | 1.000 | 0.812 | +0.5 pp (dropped exp02 s0: -11.1 pp) | no difference: under 3 pp on average |
| perfect filter vs ensemble, keep everything | 9 | 1 / 3 / 5 | -2.9 pp | 0.625 | 0.375 | -1.4 pp (dropped exp02 s2: -14.8 pp) | no difference: under 3 pp on average |
| ensemble, keep everything vs HIL-SERL | 9 | 4 / 3 / 2 | +9.9 pp | 1.000 | 0.375 | +6.0 pp (dropped exp01 s2: +40.7 pp) | within noise: smaller than the seed-to-seed spread |
| E2HiL vs ensemble, keep everything | 8 | 2 / 1 / 5 | +0.5 pp | 1.000 | 1.000 | +1.6 pp (dropped exp02 s0: -7.4 pp) | no difference: under 3 pp on average |
| E2HiL vs HIL-SERL | 8 | 3 / 2 / 3 | +11.1 pp | 1.000 | 0.312 | +6.9 pp (dropped exp01 s2: +40.7 pp) | within noise: smaller than the seed-to-seed spread |
| HiRIL vs ensemble, keep everything | 9 | 0 / 8 / 1 | -21.4 pp | 0.008 | 0.008 | -19.0 pp (dropped exp02 s1: -40.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| HiRIL vs HIL-SERL | 9 | 2 / 7 / 0 | -11.5 pp | 0.180 | 0.234 | -6.9 pp (dropped exp02 s1: -48.1 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| discard (behavioural) vs ensemble, keep everything | 9 | 5 / 4 / 0 | +579 | 1.000 |
| re-weight (behavioural) vs ensemble, keep everything | 9 | 5 / 4 / 0 | +184 | 1.000 |
| re-weight (perfect score) vs ensemble, keep everything | 9 | 6 / 3 / 0 | +484 | 0.508 |
| perfect filter vs ensemble, keep everything | 9 | 4 / 5 / 0 | +121 | 1.000 |
| ensemble, keep everything vs HIL-SERL | 9 | 5 / 4 / 0 | +1 421 | 1.000 |
| E2HiL vs ensemble, keep everything | 8 | 2 / 6 / 0 | −1 583 | 0.289 |
| E2HiL vs HIL-SERL | 8 | 5 / 3 / 0 | −223 | 0.727 |
| HiRIL vs ensemble, keep everything | 7 | 1 / 6 / 0 | −13 632 | 0.125 |
| HiRIL vs HIL-SERL | 7 | 1 / 6 / 0 | −12 937 | 0.125 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| discard (behavioural) vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp00 s2: 100/100, exp01 s0: 96/96, exp01 s1: 96/96, exp01 s2: 100/100, exp02 s0: 100/100, exp02 s1: 100/93, exp02 s2: 100/100 |
| re-weight (behavioural) vs ensemble, keep everything | exp00 s0: 96/100, exp00 s1: 100/100, exp00 s2: 96/100, exp01 s0: 100/96, exp01 s1: 100/96, exp01 s2: 100/100, exp02 s0: 100/100, exp02 s1: 100/93, exp02 s2: 100/100 |
| re-weight (perfect score) vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 93/100, exp00 s2: 100/100, exp01 s0: 100/96, exp01 s1: 100/96, exp01 s2: 96/100, exp02 s0: 89/100, exp02 s1: 100/93, exp02 s2: 100/100 |
| perfect filter vs ensemble, keep everything | exp00 s0: 89/100, exp00 s1: 100/100, exp00 s2: 100/100, exp01 s0: 96/96, exp01 s1: 100/96, exp01 s2: 96/100, exp02 s0: 100/100, exp02 s1: 93/93, exp02 s2: 85/100 |
| ensemble, keep everything vs HIL-SERL | exp00 s0: 100/78, exp00 s1: 100/100, exp00 s2: 100/63, exp01 s0: 96/100, exp01 s1: 96/100, exp01 s2: 100/59, exp02 s0: 100/100, exp02 s1: 93/100, exp02 s2: 100/96 |
| E2HiL vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp00 s2: 100/100, exp01 s0: 100/96, exp01 s1: 96/96, exp01 s2: 100/100, exp02 s0: 93/100, exp02 s1: 100/93 |
| E2HiL vs HIL-SERL | exp00 s0: 100/78, exp00 s1: 100/100, exp00 s2: 100/63, exp01 s0: 100/100, exp01 s1: 96/100, exp01 s2: 100/59, exp02 s0: 93/100, exp02 s1: 100/100 |
| HiRIL vs ensemble, keep everything | exp00 s0: 67/100, exp00 s1: 93/100, exp00 s2: 85/100, exp01 s0: 96/96, exp01 s1: 59/96, exp01 s2: 74/100, exp02 s0: 81/100, exp02 s1: 52/93, exp02 s2: 85/100 |
| HiRIL vs HIL-SERL | exp00 s0: 67/78, exp00 s1: 93/100, exp00 s2: 85/63, exp01 s0: 96/100, exp01 s1: 59/100, exp01 s2: 74/59, exp02 s0: 81/100, exp02 s1: 52/100, exp02 s2: 85/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 1 crashed.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 9 | 9 | 6 | 5 699 | 5 019–11 696 | 6 443 | expert 5 699 (9/9) |
| discard (behavioural) (`beh-discard`) | 9 | 9 | 5 | 5 122 | 5 010–7 308 | 6 021 | expert 5 122 (9/9) |
| re-weight (behavioural) (`beh-reweight`) | 9 | 9 | 2 | 7 065 | 5 055–8 157 | 6 874 | expert 7 065 (9/9) |
| re-weight (perfect score) (`oracle-reweight`) | 9 | 9 | 5 | 5 115 | 5 003–9 521 | 6 230 | expert 5 115 (9/9) |
| perfect filter (`perfect-filter`) | 9 | 9 | 6 | 5 357 | 5 013–7 145 | 5 795 | expert 5 357 (9/9) |
| HIL-SERL (`hilserl`) | 9 | 9 | 3 | 7 793 | 5 034–11 063 | 7 651 | expert 7 793 (9/9) |
| E2HiL (`e2hil`) | 8 | 8 | 1 | 8 472 | 5 290–14 920 | 9 238 | expert 8 472 (8/8) |
| HiRIL (`hiril`) | 9 | 5 | 0 | 28 801 | 17 522–28 801 | ≥ 26 160 | expert 28 801 (5/9) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| discard (behavioural) vs ensemble, keep everything | 9 | 1 / 1 / 7 | 0 / 0 | +422 | 1.000 | 1.000 | −80, p 1.000 (dropped exp00 s0: +4 438) | not distinguishable |
| re-weight (behavioural) vs ensemble, keep everything | 9 | 2 / 5 / 2 | 0 / 0 | −430 | 0.453 | 0.375 | −926, p 0.219 (dropped exp00 s0: +3 539) | not distinguishable |
| re-weight (perfect score) vs ensemble, keep everything | 9 | 2 / 2 / 5 | 0 / 0 | +213 | 1.000 | 0.875 | +533, p 1.000 (dropped exp02 s1: −2 342) | not distinguishable |
| perfect filter vs ensemble, keep everything | 9 | 1 / 0 / 8 | 0 / 0 | +648 | 1.000 | 1.000 | +154, p 1.000 (dropped exp00 s0: +4 597) | not distinguishable |
| ensemble, keep everything vs HIL-SERL | 9 | 5 / 2 / 2 | 0 / 0 | +1 208 | 0.453 | 0.297 | +617, p 0.688 (dropped exp02 s1: +5 938) | not distinguishable |
| E2HiL vs ensemble, keep everything | 8 | 1 / 6 / 1 | 0 / 0 | −2 631 | 0.125 | 0.156 | −1 639, p 0.219 (dropped exp00 s1: −9 576) | suggestive, not significant |
| E2HiL vs HIL-SERL | 8 | 1 / 5 / 2 | 0 / 0 | −1 597 | 0.219 | 0.156 | −946, p 0.375 (dropped exp00 s1: −6 155) | not distinguishable |
| HiRIL vs ensemble, keep everything | 9 | 0 / 9 / 0 | 4 / 0 | −19 716 | 0.004 | 0.004 | −19 072, p 0.008 (dropped exp02 s1: −24 875) | consistent: holds pair by pair and without the most extreme pair |
| HiRIL vs HIL-SERL | 9 | 0 / 9 / 0 | 4 / 0 | −18 509 | 0.004 | 0.004 | −17 872, p 0.008 (dropped exp00 s2: −23 603) | consistent: holds pair by pair and without the most extreme pair |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `32099999` (10 000–16 948) | converged at 11 696 (mini-eval) | 11 696 | 11 697 | 44 % | 200 | 7 679 | 200 takeovers logged; 22 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `109999` (6 000–10 150) | converged at 5 344 (mini-eval) | 5 344 | 5 345 | 45 % | 95 | 2 117 | 95 takeovers logged; 9 % careless |
| `keepall_exp00_s2` | expert | 2 | 100 % | 100 % | `00029999` (6 000–12 749) | converged at 7 617 (mini-eval) | 7 617 | 7 618 | 36 % | 107 | 3 570 | 107 takeovers logged; 15 % careless |
| `keepall_exp01_s0` | expert | 0 | 96 % | 100 % | `029989` (6 000–10 022) | converged at 5 019 (mini-eval) | 5 019 | 5 020 | 53 % | 94 | 1 312 | 94 takeovers logged; 19 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 89 % | `0001998` (6 000–11 716) | converged at 6 604 (mini-eval) | 6 604 | 6 605 | 31 % | 87 | 4 604 | 87 takeovers logged; 5 % careless |
| `keepall_exp01_s2` | expert | 2 | 100 % | 100 % | `003999` (6 000–10 774) | converged at 5 699 (mini-eval) | 5 699 | 5 700 | 44 % | 92 | 3 673 | 92 takeovers logged; 29 % careless |
| `keepall_exp02_s0` | expert | 0 | 100 % | 100 % | `002999` (6 000–10 735) | converged at 5 751 (mini-eval) | 5 751 | 5 752 | 43 % | 101 | 3 682 | 101 takeovers logged; 20 % careless |
| `keepall_exp02_s1` | expert | 1 | 93 % | 89 % | `008898` (6 000–10 173) | converged at 5 125 (mini-eval) | 5 125 | 5 126 | 37 % | 74 | 2 588 | 74 takeovers logged; 30 % careless |
| `keepall_exp02_s2` | expert | 2 | 100 % | 100 % | `83999` (6 000–9 946) | converged at 5 136 (mini-eval) | 5 136 | 5 137 | 52 % | 100 | 1 765 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 100 takeovers logged; 11 % careless |
| `beh-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `00018999` (6 000–12 340) | converged at 7 258 (mini-eval) | 7 258 | 7 259 | 48 % | 122 | 5 252 | 122 takeovers logged; 28 % careless; 15 dropped (27 % of them careless); by score_filter 15 |
| `beh-discard_exp00_s1` | expert | 1 | 100 % | 100 % | `039999` (6 000–10 116) | converged at 5 025 (mini-eval) | 5 025 | 5 026 | 42 % | 87 | 2 691 | 87 takeovers logged; 10 % careless; 19 dropped (16 % of them careless); by score_filter 19 |
| `beh-discard_exp00_s2` | expert | 2 | 100 % | 100 % | `25039999` (6 000–12 449) | converged at 7 308 (mini-eval) | 7 308 | 7 309 | 38 % | 103 | 2 159 | 103 takeovers logged; 16 % careless; 19 dropped (21 % of them careless); by score_filter 19 |
| `beh-discard_exp01_s0` | expert | 0 | 96 % | 100 % | `049899` (6 000–10 100) | converged at 5 037 (mini-eval) | 5 037 | 5 038 | 46 % | 91 | 2 893 | 91 takeovers logged; 20 % careless; 8 dropped (0 % of them careless); by score_filter 8 |
| `beh-discard_exp01_s1` | expert | 1 | 96 % | 100 % | `00179989` (6 000–12 187) | converged at 7 300 (mini-eval) | 7 300 | 7 301 | 39 % | 113 | 2 654 | 113 takeovers logged; 15 % careless; 27 dropped (44 % of them careless); by score_filter 27 |
| `beh-discard_exp01_s2` | expert | 2 | 100 % | 100 % | `00799999` (6 000–12 252) | converged at 7 032 (mini-eval) | 7 032 | 7 033 | 42 % | 124 | 2 904 | 124 takeovers logged; 27 % careless; 17 dropped (71 % of them careless); by score_filter 17 |
| `beh-discard_exp02_s0` | expert | 0 | 100 % | 100 % | `07999` (6 000–9 878) | converged at 5 101 (mini-eval) | 5 101 | 5 102 | 54 % | 106 | 1 333 | 106 takeovers logged; 24 % careless; 15 dropped (53 % of them careless); by score_filter 15 |
| `beh-discard_exp02_s1` | expert | 1 | 100 % | 100 % | `009999` (6 000–10 192) | converged at 5 122 (mini-eval) | 5 122 | 5 123 | 46 % | 97 | 3 099 | 97 takeovers logged; 27 % careless; 10 dropped (80 % of them careless); by score_filter 10 |
| `beh-discard_exp02_s2` | expert | 2 | 100 % | 100 % | `008999` (6 000–10 100) | converged at 5 010 (mini-eval) | 5 010 | 5 011 | 42 % | 85 | 2 789 | 85 takeovers logged; 13 % careless; 11 dropped (64 % of them careless); by score_filter 11 |
| `beh-reweight_exp00_s0` | expert | 0 | 96 % | 100 % | `00688989` (7 000–13 193) | converged at 8 157 (mini-eval) | 8 157 | 8 158 | 48 % | 151 | 4 066 | 151 takeovers logged; 29 % careless |
| `beh-reweight_exp00_s1` | expert | 1 | 100 % | 100 % | `007999` (6 000–10 152) | converged at 5 055 (mini-eval) | 5 055 | 5 056 | 49 % | 102 | 2 079 | 102 takeovers logged; 9 % careless |
| `beh-reweight_exp00_s2` | expert | 2 | 96 % | 100 % | `2000899` (6 000–11 665) | converged at 6 539 (mini-eval) | 6 539 | 6 540 | 41 % | 101 | 4 533 | 101 takeovers logged; 16 % careless |
| `beh-reweight_exp01_s0` | expert | 0 | 100 % | 100 % | `02199999` (6 000–12 447) | converged at 7 282 (mini-eval) | 7 282 | 7 283 | 36 % | 106 | 3 243 | 106 takeovers logged; 17 % careless |
| `beh-reweight_exp01_s1` | expert | 1 | 100 % | 100 % | `04399999` (7 000–13 150) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 28 % | 101 | 3 963 | 101 takeovers logged; 10 % careless |
| `beh-reweight_exp01_s2` | expert | 2 | 100 % | 100 % | `00599999` (6 000–12 461) | converged at 7 304 (mini-eval) | 7 304 | 7 305 | 34 % | 96 | 3 294 | 96 takeovers logged; 28 % careless |
| `beh-reweight_exp02_s0` | expert | 0 | 100 % | 89 % | `00689998` (6 000–12 211) | converged at 7 031 (mini-eval) | 7 031 | 7 032 | 38 % | 111 | 1 808 | 111 takeovers logged; 24 % careless |
| `beh-reweight_exp02_s1` | expert | 1 | 100 % | 100 % | `0059999` (6 000–11 976) | converged at 7 065 (mini-eval) | 7 065 | 7 066 | 39 % | 112 | 2 974 | 112 takeovers logged; 24 % careless |
| `beh-reweight_exp02_s2` | expert | 2 | 100 % | 100 % | `000999` (6 000–10 490) | converged at 5 438 (mini-eval) | 5 438 | 5 439 | 35 % | 75 | 3 367 | 75 takeovers logged; 12 % careless |
| `oracle-reweight_exp00_s0` | expert | 0 | 100 % | 100 % | `02629999` (8 000–14 700) | converged at 9 521 (mini-eval) | 9 521 | 9 522 | 46 % | 153 | 5 516 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 153 takeovers logged; 29 % careless |
| `oracle-reweight_exp00_s1` | expert | 1 | 93 % | 100 % | `079889` (6 000–10 183) | converged at 5 115 (mini-eval) | 5 115 | 5 116 | 47 % | 87 | 2 032 | 87 takeovers logged; 10 % careless |
| `oracle-reweight_exp00_s2` | expert | 2 | 100 % | 100 % | `0120999` (6 000–11 538) | converged at 6 710 (mini-eval) | 6 710 | 6 711 | 39 % | 107 | 4 486 | 107 takeovers logged; 15 % careless |
| `oracle-reweight_exp01_s0` | expert | 0 | 100 % | 100 % | `009999` (6 000–10 073) | converged at 5 003 (mini-eval) | 5 003 | 5 004 | 43 % | 84 | 2 881 | 84 takeovers logged; 21 % careless |
| `oracle-reweight_exp01_s1` | expert | 1 | 100 % | 100 % | `119999` (6 000–10 140) | converged at 5 014 (mini-eval) | 5 014 | 5 015 | 41 % | 85 | 1 746 | 85 takeovers logged; 5 % careless |
| `oracle-reweight_exp01_s2` | expert | 2 | 96 % | 89 % | `028998` (6 000–10 166) | converged at 5 082 (mini-eval) | 5 082 | 5 083 | 41 % | 81 | 2 547 | 81 takeovers logged; 33 % careless |
| `oracle-reweight_exp02_s0` | expert | 0 | 89 % | 100 % | `009699` (6 000–10 171) | converged at 5 090 (mini-eval) | 5 090 | 5 091 | 42 % | 89 | 2 124 | 89 takeovers logged; 15 % careless |
| `oracle-reweight_exp02_s1` | expert | 1 | 100 % | 100 % | `01189999` (6 000–12 454) | converged at 7 467 (mini-eval) | 7 467 | 7 468 | 38 % | 113 | 2 262 | 113 takeovers logged; 25 % careless |
| `oracle-reweight_exp02_s2` | expert | 2 | 100 % | 100 % | `00399999` (6 000–12 236) | converged at 7 069 (mini-eval) | 7 069 | 7 070 | 35 % | 101 | 3 032 | 101 takeovers logged; 11 % careless |
| `perfect-filter_exp00_s0` | expert | 0 | 89 % | 100 % | `0000699` (6 000–11 877) | converged at 7 099 (mini-eval) | 7 099 | 7 100 | 56 % | 146 | 5 047 | 146 takeovers logged; 30 % careless; 34 dropped (100 % of them careless); by oracle_filter 34 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `059999` (6 000–10 116) | converged at 5 042 (mini-eval) | 5 042 | 5 043 | 39 % | 81 | 2 588 | 81 takeovers logged; 11 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_exp00_s2` | expert | 2 | 100 % | 100 % | `00309999` (6 000–12 232) | converged at 7 145 (mini-eval) | 7 145 | 7 146 | 37 % | 109 | 2 801 | 109 takeovers logged; 15 % careless; 12 dropped (100 % of them careless); by oracle_filter 12 |
| `perfect-filter_exp01_s0` | expert | 0 | 96 % | 100 % | `009899` (6 000–10 396) | converged at 5 357 (mini-eval) | 5 357 | 5 358 | 33 % | 71 | 3 323 | 71 takeovers logged; 24 % careless; 8 dropped (100 % of them careless); by oracle_filter 8 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `006999` (6 000–10 697) | converged at 5 637 (mini-eval) | 5 637 | 5 638 | 35 % | 87 | 3 626 | 87 takeovers logged; 5 % careless; 2 dropped (100 % of them careless); by oracle_filter 2 |
| `perfect-filter_exp01_s2` | expert | 2 | 96 % | 100 % | `3023899` (6 000–11 470) | converged at 6 653 (mini-eval) | 6 653 | 6 654 | 37 % | 93 | 4 608 | 93 takeovers logged; 29 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_exp02_s0` | expert | 0 | 100 % | 100 % | `008999` (6 000–10 050) | converged at 5 013 (mini-eval) | 5 013 | 5 014 | 44 % | 93 | 2 993 | 93 takeovers logged; 14 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_exp02_s1` | expert | 1 | 93 % | 89 % | `009798` (6 000–10 234) | converged at 5 171 (mini-eval) | 5 171 | 5 172 | 40 % | 80 | 2 735 | 80 takeovers logged; 31 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_exp02_s2` | expert | 2 | 85 % | 100 % | `009599` (6 000–10 142) | converged at 5 042 (mini-eval) | 5 042 | 5 043 | 44 % | 90 | 2 178 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 12 % careless; 11 dropped (100 % of them careless); by oracle_filter 11 |
| `hilserl_exp00_s0` | expert | 0 | 78 % | 100 % | `00000489` (1 000–7 910) | converged at 7 943 (mini-eval) | 7 943 | 7 944 | 47 % | 133 | 5 839 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `00001999` (2 000–8 885) | converged at 8 765 (mini-eval) | 8 765 | 8 766 | 47 % | 169 | 6 757 |  |
| `hilserl_exp00_s2` | expert | 2 | 63 % | 89 % | `002098` (1 000–5 044) | converged at 5 198 (mini-eval) | 5 198 | 5 199 | 48 % | 98 | 3 087 |  |
| `hilserl_exp01_s0` | expert | 0 | 100 % | 100 % | `00509999` (1 000–7 903) | converged at 7 793 (mini-eval) | 7 793 | 7 794 | 45 % | 150 | 3 730 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 100 % | `00008999` (4 000–10 093) | converged at 10 269 (mini-eval) | 10 269 | 10 270 | 31 % | 135 | 8 071 |  |
| `hilserl_exp01_s2` | expert | 2 | 59 % | 100 % | `026079` (1 000–5 050) | converged at 5 058 (mini-eval) | 5 058 | 5 059 | 58 % | 106 | 3 053 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp02_s0` | expert | 0 | 100 % | 100 % | `100999` (1 000–5 084) | converged at 5 034 (mini-eval) | 5 034 | 5 035 | 49 % | 92 | 2 512 |  |
| `hilserl_exp02_s1` | expert | 1 | 100 % | 100 % | `00999999` (5 000–11 237) | converged at 11 063 (mini-eval) | 11 063 | 11 064 | 45 % | 198 | 7 049 |  |
| `hilserl_exp02_s2` | expert | 2 | 96 % | 100 % | `00899899` (1 000–7 844) | converged at 7 739 (mini-eval) | 7 739 | 7 740 | 42 % | 135 | 3 687 |  |
| `e2hil_exp00_s0` | expert | 0 | 100 % | 100 % | `009999` (1 000–5 325) | converged at 5 290 (mini-eval) | 5 290 | 5 291 | 49 % | 94 | 3 286 |  |
| `e2hil_exp00_s1` | expert | 1 | 100 % | 100 % | `00006999` (8 000–14 863) | converged at 14 920 (mini-eval) | 14 920 | 14 921 | 44 % | 268 | 6 450 |  |
| `e2hil_exp00_s2` | expert | 2 | 100 % | 100 % | `00002999` (2 000–8 573) | converged at 8 490 (mini-eval) | 8 490 | 8 491 | 38 % | 128 | 6 479 |  |
| `e2hil_exp01_s0` | expert | 0 | 100 % | 100 % | `00199999` (1 000–7 170) | converged at 7 135 (mini-eval) | 7 135 | 7 136 | 48 % | 137 | 2 063 |  |
| `e2hil_exp01_s1` | expert | 1 | 96 % | 100 % | `00599899` (4 000–10 070) | converged at 10 055 (mini-eval) | 10 055 | 10 056 | 45 % | 185 | 6 047 |  |
| `e2hil_exp01_s2` | expert | 2 | 100 % | 100 % | `00049999` (1 000–7 203) | converged at 7 091 (mini-eval) | 7 091 | 7 092 | 36 % | 99 | 2 765 |  |
| `e2hil_exp02_s0` | expert | 0 | 93 % | 100 % | `13415979` (2 000–8 492) | converged at 8 453 (mini-eval) | 8 453 | 8 454 | 55 % | 160 | 6 449 |  |
| `e2hil_exp02_s1` | expert | 1 | 100 % | 100 % | `00309999` (6 000–12 500) | converged at 12 468 (mini-eval) | 12 468 | 12 469 | 43 % | 209 | 8 350 |  |
| `e2hil_exp02_s2` | expert | 2 | – | – | – | crashed after 193 steps, no result | – (crashed) | 193 | 44 % | 4 | – | no success without help in training |
| `hiril_exp00_s0` | expert | 0 | 67 % | 44 % | `23125764` (24 000–30 048) | budget reached, not converged | not converged (> 30 000) | 29 970 | 8 % | 140 | 3 928 | 140 takeovers logged; 84 % requested; 31 % careless |
| `hiril_exp00_s1` | expert | 1 | 93 % | 100 % | `08589889` (15 000–21 082) | converged at 21 248 (mini-eval) | 21 248 | 21 249 | 7 % | 90 | 19 175 | 90 takeovers logged; 81 % requested; 10 % careless |
| `hiril_exp00_s2` | expert | 2 | 85 % | 67 % | `55887766` (22 000–28 717) | converged at 28 801 (mini-eval) | 28 801 | 28 802 | 11 % | 161 | 19 962 | 161 takeovers logged; 86 % requested; 27 % careless |
| `hiril_exp01_s0` | expert | 0 | 96 % | 56 % | `00448995` (16 000–22 881) | converged at 22 976 (mini-eval) | 22 976 | 22 977 | 5 % | 78 | 20 804 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 78 takeovers logged; 77 % requested; 22 % careless |
| `hiril_exp01_s1` | expert | 1 | 59 % | 56 % | `31504565` (24 000–30 010) | budget reached, not converged | not converged (> 30 000) | 29 889 | 8 % | 152 | – | no success without help in training; 152 takeovers logged; 88 % requested; 17 % careless |
| `hiril_exp01_s2` | expert | 2 | 74 % | 89 % | `00018578` (11 000–17 300) | converged at 17 522 (mini-eval) | 17 522 | 17 523 | 5 % | 37 | 13 300 | 37 takeovers logged; 70 % requested; 38 % careless |
| `hiril_exp02_s0` | expert | 0 | 81 % | 67 % | `32377876` (18 000–24 718) | converged at 24 892 (mini-eval) | 24 892 | 24 893 | 6 % | 89 | 22 791 | 89 takeovers logged; 70 % requested; 15 % careless |
| `hiril_exp02_s1` | expert | 1 | 52 % | 67 % | `11444446` (23 000–29 984) | budget reached, not converged | not converged (> 30 000) | 29 909 | 8 % | 140 | – | no success without help in training; 140 takeovers logged; 81 % requested; 26 % careless |
| `hiril_exp02_s2` | expert | 2 | 85 % | 56 % | `53968565` (23 000–29 957) | budget reached, not converged | not converged (> 30 000) | 29 941 | 10 % | 155 | 19 266 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 155 takeovers logged; 83 % requested; 12 % careless |

<!-- RUNS:CSB END -->
