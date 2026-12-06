# The comprehensive study — results (second training machine, 5–9 Nov 2026)

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Comprehensive study A: ensembles and asking (consistent experts and intermediates):** 96 runs, all with a result. Driven by a single pair (shrinks or reverses without it): ensemble K 8 (operator decides) vs HIL-SERL (+4.9 pp, 5/1/6). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 96 of 96 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL:** 72 runs, 1 without a result (1 crashed after 193 steps, no result). Success differences that hold pair by pair and without the most extreme pair: HiRIL vs ensemble, keep everything (-21.4 pp, 0/8/1). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 67 of 71 valid runs converged; HiRIL vs ensemble, keep everything later in 9 of 9 pairs (p 0.004); HiRIL vs HIL-SERL later in 9 of 9 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Comprehensive study: ensemble size](figures/curves/CSA-a.png)

*Comprehensive study: ensemble size (second machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: asking](figures/curves/CSA-b.png)

*Comprehensive study: asking (second machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: grading corrections](figures/curves/CSB-a.png)

*Comprehensive study: grading corrections (second machine, new stack; 9 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: published methods](figures/curves/CSB-b.png)

*Comprehensive study: published methods (second machine, new stack; runs per line: ensemble, keep everything 9, HIL-SERL 9, E2HiL 8, HiRIL 9). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
<!-- RUNS-SUMMARY END -->

*Analysed 2026-11-09 from the export `AQI-HIL-SERL-study-results-2026-11-09_065159.zip`. A slim copy is in
`presentation_bundle/results/study/`: reports, run table, audits, plots, ruler scores per run, and the analysis
scripts in `analysis/`. The full export with the takeover logs stays in the zip.*

## 1. What ran

The unattended run finished all steps with no warnings:
- check, stage 0, smoke, Study A, Study B, audit, report;
- 168 study runs plus 8 smoke runs;
- 2 runs side by side on the RTX 5090.

**Setup.**
- **Stack:** the new stack (rotation control, orientation box and twist channel, mini-eval stop rule, exactly one
  learner update per environment step), the shorter ruler (newest 8 checkpoints), budget 30 000 steps, cuboid peg.
- **Local change:** the machine had one, a shell-path fix in `sim_env.sh`
  (`patches/0001-Fix-workstation-setup-with-unset-shell-library-paths.patch`). It doesn't touch training.

| study | operators | arms | runs |
|---|---|---|---|
| **A: critics and asking** | consistent; 3 experts + 3 intermediates × 2 seeds | HIL-SERL; ensemble extended with K = 4 / 8 / 16 critics (operator decides); robot asks in the 40 / 55 / 70 % most uncertain steps; random requests at the 55 % rate | 8 × 12 = 96 |
| **B: grading** | a sometimes-careless expert, 20 % careless; 3 experts × 3 seeds | HIL-SERL, E2HiL, HiRIL; ensemble extended keeping everything (keep-all); behavioural score as discard (lowest 20 %) and as re-weight; quality oracle as re-weight; perfect filter (drops exactly the careless takeovers) | 8 × 9 = 72 |

In B, no arm used the outcome filter or an imitation loss.

## 2. The bottom line

1. **Everything learns the task, fast.**
   - Every arm except HiRIL scores 89–99 % on the ruler, and 97–100 % at the last checkpoint.
   - Runs converge after about 5 000–8 500 steps.
   - **The ruler can't separate the methods any more.** Differences only show in *speed* and *human effort*.
2. **Critics: the number doesn't matter.** K = 4, 8 and 16 and HIL-SERL all end at 94–99 %. The ensemble arms, which
   pre-train on the demos, learn faster early: at 4 000 steps 46–57 % against HIL-SERL's 13 %.
3. **Asking: the first machine's gain does not replicate on the new stack.**
   - Asking reaches the same success as the operator deciding.
   - It costs more help: 45–56 % of the steps against 38 %.
   - Random requests at the same rate do just as well.
4. **Grading: detecting careless takeovers now passes the bar; using the score in training changes nothing visible.**
   - The behavioural score reaches 0.76 within a run, which is "valid".
   - Hindsight reaches 0.74, and the value gained alone 0.73, so the signal is no longer just length.
   - All grading arms equal keep-all at the ceiling.
5. **The baselines.**
   - **E2HiL:** same success, slower.
   - **HiRIL:** worse, but **not a fair result**. Its requests last 2.7 steps on average, too short for the operator
     to answer, so it got 8 % help (§5.3).

## 3. Study A: critics and asking (12 paired runs per arm)

| arm | ruler | last ckpt | first unaided success (median steps) | converged at (median) | operator share | operator steps |
|---|---|---|---|---|---|---|
| HIL-SERL | 93.5 % | 100 % | 5 459 | 7 640 | 39 % | 3 018 |
| ensemble K = 4 | 96.9 % | 98 % | 4 016 | 7 688 | 38 % | 2 806 |
| ensemble K = 8 | 98.5 % | 100 % | 4 750 | 7 440 | 38 % | 3 097 |
| ensemble K = 16 | 95.1 % | 99 % | 4 246 | 7 866 | 37 % | 2 621 |
| asks 40 % | 96.9 % | 98 % | 4 457 | 6 834 | 45 % | 3 372 |
| asks 55 % | 92.6 % | 99 % | 3 744 | 5 828 | 52 % | 3 602 |
| asks 70 % | 98.1 % | 100 % | 4 532 | 6 558 | 56 % | 3 926 |
| random 55 % | 98.1 % | 97 % | 4 623 | 7 316 | 47 % | 3 375 |

### Paired comparisons (sign tests, 12 pairs)

**Success.**
- No arm differs from HIL-SERL or from K = 8 (all p ≥ 0.06).
- Closest: asking 55 % below K = 8, 0 wins, 5 losses, 7 ties, p = 0.06.

**Asking against the operator deciding (K = 8).**
- Asking at 55 % only tended to converge sooner: 7 of 12 pairs sooner, 1 later, 4 within 1 000 steps (sign test
  p = 0.070, Wilcoxon p = 0.055). *Corrected 5 Dec 2026:* the earlier "median −1 450 steps, 10 of 12 pairs,
  p = 0.039" counted differences below 1 000 steps, which the convergence rule of 1 Dec counts as ties
  ([steps_to_convergence.md](steps_to_convergence.md); table under "Steps to convergence" below).
- But with more operator share in all 12 pairs.
- Total operator steps are not lower: median +450, 4 / 8.
- So asking moves work from the robot to the person; it doesn't save the person's time.

**Critics.**
- K = 16 used fewer operator steps than K = 8: 10 of 12 pairs, p = 0.039.
- That is one of many tests; treat it as a hint.

**Dependency.**
- Every ICC is 0.00–0.07, except K = 16 at 0.28, which comes from one intermediate's 70 %.
- Experts and intermediates on the new stack leave no teacher effect to reduce.

### Learning speed on the ruler

From the per-checkpoint scores already in the export. The value after a run's stop is carried forward; a learner
step minus 5 000 pre-training steps gives the environment step.

| arm | 4 000 steps | 6 000 | 8 000 | 10 000 |
|---|---|---|---|---|
| HIL-SERL | 13 % | 67 % | 94 % | 100 % |
| ensemble K = 4 / 8 / 16 | 57 / 47 / 46 % | 82 / 68 / 86 % | 97 / 86 / 98 % | 98 / 98 / 99 % |
| asks 40 / 55 / 70 % | 43 / 59 / 41 % | 66 / 79 / 82 % | 98 / 88 / 100 % | 98 / 99 / 100 % |
| random 55 % | 56 % | 75 % | 92 % | 97 % |

Only the early gap between HIL-SERL and the pre-trained ensembles is clear: K = 4 against HIL-SERL at 4 000 steps,
8 wins, 1 loss, p = 0.039. That gap is the warm start on the demonstrations, not the number of critics.

## 4. Study B: grading with a 20 % careless expert (9 paired runs per arm)

| arm | ruler | last ckpt | first unaided success (median) | converged at (median) | operator share | operator steps |
|---|---|---|---|---|---|---|
| HIL-SERL | 88.5 % | 99 % | 3 729 | 7 793 | 46 % | 3 417 |
| E2HiL (8 runs) | 98.6 % | 100 % | 6 247 | 8 472 | 45 % | 3 666 |
| HiRIL | 77.0 % | 67 % | 19 265 | 22 976 (5 of 9) | 8 % | 2 073 |
| keep-all | 98.4 % | 97 % | 3 569 | 5 699 | 43 % | 2 729 |
| behavioural, discard 20 % | 99.2 % | 100 % | 2 788 | 5 122 | 44 % | 2 637 |
| behavioural, re-weight | 99.2 % | 99 % | 3 293 | 7 065 | 39 % | 2 640 |
| oracle, re-weight | 97.5 % | 99 % | 2 546 | 5 115 | 41 % | 2 569 |
| perfect filter | 95.5 % | 99 % | 2 992 | 5 357 | 41 % | 2 370 |

### Paired comparisons (sign tests, 9 pairs)

**Against keep-all.**
- **Success:** no grading arm differs (all p ≥ 0.62).
- **Speed:** small hints in favour of filtering, none significant on its own.
  - The perfect filter used fewer operator steps in 8 of 9 pairs (p = 0.039).
  - On the ruler at 6 000 steps: discard 100 % and perfect filter 99 %, against keep-all 90 % (2 / 0 / 7 and 1 / 0 / 8).

**Against HIL-SERL.**
- The arms built on the ensemble are faster early. Discard against HIL-SERL on the ruler at 4 000 and 6 000 steps:
  6 wins, 0 losses, p = 0.031.
- Three of the nine HIL-SERL runs scored 59–78 % on the ruler, though 89–100 % at their last checkpoint; no
  ensemble-based run did. With 9 pairs that is a hint, not a result.

**E2HiL.**
- Same success as keep-all, probably slower: converged later in 7 of 8 pairs (sign test p = 0.070, Wilcoxon
  p = 0.109), and 33 against 21 minutes of robot time per run. *Corrected 2026-11-15:* the earlier "8 of 9 pairs,
  p = 0.039" counted the crashed run `e2hil_exp02_s2` (§5.4) as a run that converged later; without it the
  difference is not significant.

**HiRIL.** 19 points below keep-all, 0 wins, 8 losses, p = 0.008. See §5.3 before using this.

### The score audit

4 583 takeovers with a label, from the 45 runs of the ensemble-based arms. Careless share 19 %. Careless takeovers
last 33.5 against 23.5 steps; their episodes succeed in 60 against 90 %.

| score | within a run | overall (95 % CI) | verdict |
|---|---|---|---|
| behavioural | **0.76** | 0.78 (0.76–0.79) | valid |
| hindsight advantage | **0.74** | 0.77 (0.74–0.78) | valid |
| value gained alone | 0.73 | 0.70 | valid |
| behavioural without length | 0.72 | 0.68 | weak |
| behavioural as computed live in training | 0.70 | 0.73 | valid |
| takeover length | 0.69 | 0.76 | valid |
| episode outcome | 0.55 | 0.65 | weak |
| peak force | 0.51 | 0.54 | weak |
| progress to the hole | 0.47 | 0.49 | invalid |
| critics' comparison | 0.47 | 0.42 | invalid |
| smoothness (circular) | 0.83 | 0.82 | not usable |

**The discard filter:**
- 41 % of what it dropped was careless, against a base rate of 19 %, a lift of 2.2;
- it dropped 18 % of the takeovers after its 1 000-step warm-up.

**The audit's automatic warning** ("an onset yardstick is far from 0.5") comes from the *pooled* start time, 0.69:
careful takeovers start earlier in the episode on average. Within a run, phase and onset time, the start time is
0.52 and the critics' value at the onset 0.47. So the within-run numbers above are clean. Quote within-run numbers
only.

Compared with the earlier series (40 % careless operator, experts and intermediates, 0.70 within), the scores
separate better here. Value gained and hindsight now carry signal of their own, not just length.

## 5. Problems found in the data (fix before the next campaign)

### 5.1 The task is at the ceiling

- 110 of 168 runs score 100 % on the ruler.
- With the new operator (rotation control) and the mini-eval stop rule, experts and intermediates teach the cuboid
  in about 7 000 steps.
- **Final success can no longer show a difference between methods.**

### 5.2 The ruler meets the new stop rule badly

The ruler takes the best window of 3 consecutive checkpoints among the newest 8. The mini-eval rule stops a run 2
passes after it first looks good, so a run's last checkpoints often straddle the moment it learned.

Example, HIL-SERL, expert 1, seed 2:

| checkpoint (steps) | 3 000 | 4 000 | 5 000 | 5 050 |
|---|---|---|---|---|
| ruler score | 67 % | 0 % | 78 % | 100 % |

The best window gives **59 %**, though the policy at the stop scored 100 %.

11 runs scored below 80 % on the ruler. The 7 outside HiRIL all scored 89–100 % at their last checkpoint: their
policy was still unstable when training stopped. The 4 HiRIL runs are different; they never stabilised.

### 5.3 HiRIL got almost no help — not a fair comparison

| measure | value |
|---|---|
| requests | 12 611 in 9 runs, about 9 per episode |
| request length | 2.7 steps on average |
| requests answered | 7.5 % |
| operator share | 8 % (others 40–46 %) |
| episodes that timed out in the first 10 000 steps | 98 % |

HiRIL requests help whenever its risk estimate exceeds a threshold, step by step. The synthetic expert needs about 6
steps of a request before it takes over. This is the same mechanism that made the novice miss the 10-step requests
on the first machine. **The 19-point loss is mostly "no help", not HiRIL's idea.**

Check: `analysis/hiril_requests.py` (needs the full export).

### 5.4 One E2HiL run crashed and was counted as finished

`e2hil_exp02_s2` stopped at step 193 with a simulator error: "Found zero norm quaternions" in
`panda_peg_insert_gym_env.py` line 287, during a takeover. The learner then stopped gracefully, and the driver marked
the run *finished* even though it has no ruler result. E2HiL therefore has 8 runs.

## 6. What this means for the thesis and the deck

*In the Siemens deck since 14 Nov:* result slide page 27 (success against help for critics and asking; AUROC against the earlier test for grading), backup page 50 (§3–4 tables, paired tests, problems), summary page 28 rewritten along the table below.

| claim (deck, first machine) | status after this study |
|---|---|
| The teacher matters | Shown on the old stack, with novices and policy-oracle demos. On the new stack, experts and intermediates leave no teacher effect (ICC ≈ 0 for every arm). Keep the claim tied to its setting. |
| Many critics can learn | **Confirmed and extended:** K = 4 / 8 / 16 all match HIL-SERL; the warm-started ensembles learn faster early. |
| Asking works (94 vs 75 / 81 %) | **Not replicated on the new stack.** At the ceiling, asking gives the same success with more operator share; random timing is as good. The first-machine result stands as a within-campaign result on the old stack, where the operator often couldn't help (rescue 10–13 %) and the operator-decides share was 57 %. Here it is 38 %, and the tested rates (40–70 %) are all above it. |
| Grading is promising | **Detection: stronger** (0.76 within, valid). **Training benefit: not shown,** because there is nothing left to improve at the ceiling. |
| Comparison with E2HiL / HiRIL | E2HiL: same success, slower. HiRIL: not interpretable until its requests can be answered. |

## 7. Suggestions — how to go further

In order of priority.

1. **Change the endpoint before running anything new.** On the new stack, compare methods by *speed* and *human
   effort*, not final success.
   - **Primary:** ruler success at fixed budgets (e.g., 2 000 / 4 000 / 6 000 / 8 000 steps), measured on
     checkpoints saved at those steps.
   - **Secondary:** operator steps until a *stable* policy.
   - For that, either train for a fixed budget without the early stop, or keep training a fixed number of steps (e.g.,
     3 000) after the mini-eval stop before scoring.
   - Score the final policy with 3 tries per pose (27 trials) instead of a 3-checkpoint window.
   - Fix this in the campaign config and the ruler settings, and pre-register it.
2. **Make the task harder, to get headroom back.** Pilot a small ladder (about 10–20 runs, HIL-SERL and the
   fixed ensemble) and pick the setting where both reach roughly 50–70 % at a fixed budget. Candidates:
   - the tight hex peg (needs yaw alignment);
   - a smaller clearance;
   - a wider start range (±25 mm, ±0.2 rad);
   - fewer demonstrations (2–3);
   - no warm start for any arm.
3. **Asking: test the efficiency question properly.**
   - Rates *below* the operator-decides share (10 / 20 / 30 %), so asking could save help.
   - The OR arm (the operator can still step in), with random controls at matched rates.
   - On the harder task, with the budget endpoint.
4. **Grading: make careless corrections costly.** Use 40 % careless, or a careless intermediate, on the harder task,
   so keep-all drops and the filters have something to recover. Keep keep-all, behavioural discard and the perfect
   filter. The detection result (§4) can be written up now.
5. **HiRIL: re-run its 9 runs with held requests**, e.g. `--synthetic_request_hold_steps 10`, or a minimum request
   length like the AQI gate's 10 steps. Report the current run as "requests could not be answered".
6. **Fix the two bugs:**
   - guard the simulator against a zero-norm target orientation (renormalise or skip the rotation update);
   - make the driver mark a run *failed* when the actor exits with an error or no ruler result exists.
   - Then re-run `e2hil_exp02_s2`.
7. **Update 10 Nov: the ablation ran anyway, and confirmed this.** The first version doesn't fail on the new stack;
   see [ensemble_fix_ablation_results.md](ensemble_fix_ablation_results.md). The original advice was: **hold the
   ensemble-fix ablation (first machine, 96 runs) until it has headroom.**
   - On the new stack HIL-SERL and the fixed ensemble both reach the ceiling. Its question, "which part of the fix
     matters", needs the first version to fail.
   - Run a 4-run pilot first: first version against fixed version, one expert and one intermediate. Or run the
     ablation on the harder task with the budget endpoint.

## 8. How to reproduce the numbers

```bash
python -I presentation_bundle/results/study/analysis/study_analysis.py presentation_bundle/results/study
```

```bash
python -I presentation_bundle/results/study/analysis/study_budget.py presentation_bundle/results/study
```

The study's own report is `presentation_bundle/results/study/report.md`, the audit
`presentation_bundle/results/study/B_quality/report/inconsistent_audit.md`, and the plots are in
`presentation_bundle/results/study/plots/`.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:CSA START -->
### Every run: Comprehensive study A: ensembles and asking (consistent experts and intermediates)

*96 runs, 96 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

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

**Learning curves:** at the top of this document.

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
