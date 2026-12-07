# Extension study, phases 0–2: results

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careful operator, keep everything (first run) (-4.9 pp, 4/4/4). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careless operator, keep everything (+3.1 pp, 2/3/7). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Imitation on the standard task (phase 1): learning from corrections with and without imitating them:** 108 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out (+6.8 pp, 6/1/5). The other 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: careless, imitate all vs careless, keep everything (no imitation): first success without help sooner in 11 of 12 pairs (p 0.006); careful, imitate all vs careful, keep everything (no imitation): first success without help sooner in 11 of 12 pairs (p 0.006); careful, imitate all vs careless, imitate, perfect filter: first success without help sooner in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 108 of 108 valid runs converged; careless, imitate all vs careless, keep everything (no imitation) sooner in 8 of 12 pairs (p 0.039); careful, imitate all vs careful, keep everything (no imitation) sooner in 10 of 12 pairs (p 0.012); 6 of 8 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Harder-task pilot: hex peg (phase 2):** 12 runs, all with a result; 1 diverged numerically (NaN in the learner), left out of every comparison: keepall_int00_s0. Driven by a single pair (shrinks or reverses without it): ensemble, imitate all vs ensemble, keep everything (-25.9 pp, 0/3/0). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 11 of 11 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Harder-task pilot: hex peg from a wider start range (phase 2):** 12 runs, all with a result; 2 diverged numerically (NaN in the learner), left out of every comparison: hilserl_int00_s0, keepall_int00_s0. Driven by a single pair (shrinks or reverses without it): ensemble, keep everything vs HIL-SERL (+22.2 pp, 2/1/0); ensemble, imitate all vs ensemble, keep everything (-21.0 pp, 1/2/0). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 10 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Smoke test of the new arms on the hex peg from a wider start range (phase 2):** 8 runs, all with a result. Ruler by tier: intermediate 72 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 4 of 8 valid runs converged; median by tier: intermediate > 7 571. *Budget and measurement:* cap 8 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Imitation on the cuboid, careless and careful operators](figures/curves/IM-a.png)

*Imitation on the cuboid, careless and careful operators (second machine, revised platform, cuboid, 6 demonstrations; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Imitation on the cuboid: grading with careless operators](figures/curves/IM-b.png)

*Imitation on the cuboid: grading with careless operators (second machine, revised platform, cuboid, 6 demonstrations; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Harder-task pilot: hex peg](figures/curves/PH.png)

*Harder-task pilot: hex peg (second machine, revised platform, hex peg (3 mm clearance, yaw alignment); runs per line: HIL-SERL 4, ensemble, keep everything 3, ensemble, imitate all 4). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Harder-task pilot: hex peg, wider start range](figures/curves/PHW.png)

*Harder-task pilot: hex peg, wider start range (second machine, revised platform, hex peg, start range ±25 mm and ±0.2 rad; runs per line: HIL-SERL 3, ensemble, keep everything 3, ensemble, imitate all 4). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
<!-- RUNS-SUMMARY END -->

*Second training machine, 20–23 Nov 2026. Received `hil-serl_aqi_extension_0-2_results_2026-11-23_012305.zip`
(SHA-256 `e0e09be0…2b5a700`). Data in `results/second_machine/2026-11_extension_0-2/`. Analysis by
`results/analysis/scripts/extension_0_2_analysis.py` →
`results/second_machine/2026-11_extension_0-2/analysis/extension_0_2_analysis.md`. Design:
[../extension_study.md](../extension_study.md); measurement: [training_budget_and_measurement.md](training_budget_and_measurement.md).*

## 1. The outcome in seven points

1. **Imitation is the lever for operator quality, and grading works once it is pulled** (phase 1, standard task,
   12 pairs).
   - **With careful operators, imitating corrections is a clear gain.** Compared with learning without imitation:
     training stops 2 000 steps sooner (11 of 12 pairs, p 0.006); operator share is 16 points lower and operator
     steps are 1 650 fewer (12 of 12, p < 0.001); final success is the same.
   - **With the careless operator, imitating everything** is also faster (−1 430 steps, 11/12; operator steps −1 070,
     11/12) but less reliable: success after 8 000 steps is 14 points lower (1 / 7 / 4, Wilcoxon p 0.039) and the last
     checkpoint reaches 85 against 99 %.
2. **Under imitation, carelessness finally costs something.** Imitate all, careful − careless:
   - success after 8 000 steps +15 points (7 / 0 / 5, p 0.016);
   - operator share −10 points (11/12, p 0.006);
   - operator steps −720 (10/12, p 0.039).
   Without imitation the same comparison shows nothing (phase 0, point 5).
3. **Grading recovers most of that cost, and the score matters, not just the data loss.** Careless operator, imitation:
   - discarding the lowest 40 % by the behavioural score against imitating all: success +4.9 points (7 / 1 / 4,
     p 0.070), after 8 000 steps +13 points (6 / 1 / 5, Wilcoxon p 0.062);
   - against discarding a random 40 %: after 8 000 steps +15 points (6 / 0 / 6, p 0.031), after 6 000 steps
     +20 points (5 / 0 / 7, p 0.062);
   - random discarding gains nothing; the perfect filter behaves like the score.
   - **The best arm overall** is careless + imitation + discard: 97.5 % success, 98 % after 8 000 steps, median 5 540
     steps until the stop and 1 968 operator steps, against 7 200 and 3 002 for keeping everything without imitation
     (35 % fewer operator steps at equal or better success).
4. **Effort lost to carelessness cannot be filtered away.** Careful − perfect filter under imitation: success equal,
   but operator steps −470 (10 / 12, p 0.039). Careless takeovers cost the operator's time while they happen.
5. **Phase 0 replicates, and the rerun measures the noise.**
   - **Without imitation, careful − careless shows no success difference** again (+1.5 points, 8 / 7 / 9).
   - **The early-start hint of the first run (+15 points after 4 000 steps) did not replicate** (+10 points,
     9 / 5 / 10, p 0.42).
   - **A small effort cost of carelessness appears in both runs:** operator share −3.9 points (Wilcoxon p 0.027) and
     operator steps −390 (p 0.068) in the rerun; −2.9 points and −340 in the first run.
   - **Identical configurations, operators and seeds, run twice,** differ per pair by 7 points of evaluation success,
     29 points of success after 4 000 steps and about 1 200 steps until the stop (mean absolute difference over 24
     pairs). Single pairs carry little information; only pooled, paired tests do.
6. **On the hex peg the operators matter** (phase 2).
   - **Screen:** the careful expert succeeds alone in 100 %, a careless expert in 33–37 %, and a novice at skill 0.15
     in 57 % (hex) or 43 % (hex from a wider start).
   - **Pilots:** runs trained by that novice need roughly twice the steps of the intermediate's (median 14 000–18 000
     against 5 000–11 000) and sometimes end lower (52–83 % against 96–100 %).
   - The pre-registered rule found no candidate in its band, because the intermediate learns hex fast. Its fallback
     chose the **hex peg from a wider start range** (novice skill 0.15). The choice is the same with the diverged runs
     left out.
7. **Five runs diverged numerically** (the learner's losses became NaN). They are technical failures, not learning
   results, and are left out of every comparison:
   - the two final-study runs reported as "never learned" (HIL-SERL expert 0 seed 1, random requests novice 0 seed 1);
   - three pilot runs, all intermediate 0 seed 0.
   After the divergence the robot stands still, only the operator's takeovers still solve episodes, the
   mini-evaluation never passes, and the run burns its budget.
   - **When:** in the two hex pilots with episode logs, the robot stopped touching the part on its own from the
     2nd–4th episode on (68 of 104 and 43 of 114 episodes without contact or takeover), so the learner diverged
     during the warm start or the first updates.
   - **Why: open.** The three hex divergences share one operator and seed (intermediate 0, seed 0) but not the arm
     (twice keep everything, once HIL-SERL; imitating all on the same demonstrations did not diverge). Small
     demonstration sets do not explain it: that operator's sets were the smallest in the pilots (267 and 391
     transitions), but in the final study sets of 53 transitions trained fine and the diverged runs had 105 and 325.
   Without its diverged run, HIL-SERL reaches 97.3 % in the final study (not 93.2 %), and AQI − HIL-SERL
   becomes −4.7 points (5 / 7 / 11, p 0.77, still no difference) with 23 of 23 pairs fewer operator steps. Phase 3
   needs a divergence guard.

**What it means for the thesis.**
- **RQ4 / H4 changes from "not supported" to "supported where the learner imitates the corrections".** A valid online
  score recovers most of the cost that careless corrections cause under imitation. Without imitation there is nothing
  to recover.
- **The main question can now be tested.** On a harder task the operator's skill shows in learning speed and
  reliability; phase 3 asks whether asking and graded imitation reduce that dependency.

## 2. What ran

| | |
|---|---|
| machine, commit | second training machine (LSPEM499), commit bde1039 = bbba45f merged into the final study's tree; one pipeline, started 20 Nov 16:01 (a first start failed before training) |
| phases 0 + 1 | `F3_careful_hard`, `F4_careful_standard` (rerun of the careful control), `F5_bc_standard` (careless, imitation: imitate all, discard lowest 40 %, random 40 %, perfect filter), `F6_bc_careful_standard` (careful, imitate all); 84 runs, all finished, none crashed, none diverged; inputs identical to the final study by hash |
| phase 2 screen | four candidates (hex, cuboid with 6 mm tolerance, cuboid from a wider start, hex from a wider start) × tiers × careful/careless × alone/rescue, 30 episodes each; passing: hex, hex-wide |
| phase 2 pilots | `P1_hex`, `P4_hexwide`: HIL-SERL, keep everything, imitate all; one careful intermediate, one careful novice at skill 0.15; 2 seeds; 24 runs |
| interruption | the P4 pilot was interrupted; the machine's Claude resumed two runs from checkpoints in a separate folder (`keepall_nov00_s1` from 20 000, `keepall_int00_s0` from 27 000, whose weights were already NaN) with fresh replay buffers; the original campaign was verified byte-identical; both runs are marked |
| decision | `results/.../extension/DECISION.md`: hex-wide (fallback), novice skill 0.15, B 6 000 environment steps, cap 40 000 |
| smoke test | `S4_hexwide`: every new arm type (discard, re-weight, outcome filter, perfect filter with imitation, asks 15 % with imitation, AQI, asks 30 %, E2HiL), careless intermediate, seed 0, cap 8 000: all ran, none crashed or diverged; behavioural score AUROC 0.76 within the run; careless takeovers' episodes succeeded 32 against 67 % |

## 3. Results

### 3.1 Phase 1: imitation on the standard task (12 runs per arm, pairs by operator and seed)

| arm | success | last | after 4 000 | 6 000 | 8 000 | steps to stop (median) | operator share | operator steps (median) |
|---|---|---|---|---|---|---|---|---|
| careful, keep everything (no imitation) | 99.1 % | 99 % | 47 % | 97 % | 99 % | 7 110 | 41 % | 2 856 |
| careless, keep everything (no imitation) | 96.0 % | 99 % | 35 % | 95 % | 99 % | 7 200 | 42 % | 3 002 |
| careless, discard (no imitation) | 94.4 % | 100 % | 45 % | 88 % | 97 % | 7 616 | 46 % | 3 204 |
| careless, perfect filter (no imitation) | 92.6 % | 98 % | 45 % | 91 % | 99 % | 6 812 | 45 % | 2 931 |
| careful, imitate all | 94.1 % | 100 % | 82 % | 97 % | 100 % | 5 104 | 24 % | 1 258 |
| careless, imitate all | 92.6 % | 85 % | 82 % | 89 % | 85 % | 5 225 | 34 % | 1 972 |
| careless, imitate, discard lowest 40 % | **97.5 %** | 98 % | 88 % | 98 % | 98 % | 5 540 | 32 % | 1 968 |
| careless, imitate, random 40 % out | 90.7 % | 92 % | 77 % | 78 % | 83 % | 6 275 | 34 % | 2 251 |
| careless, imitate, perfect filter | 94.8 % | 97 % | 87 % | 95 % | 97 % | 5 135 | 31 % | 1 782 |

| contrast (12 pairs; up / down / same, sign p) | success | after 8 000 | steps to stop | operator steps |
|---|---|---|---|---|
| careless: imitate all − keep everything | −3.4 pp (1/6/5, 0.13) | −13.9 pp (1/7/4, W 0.039) | **−1 433 (1/11, 0.006)** | **−1 071 (1/11, 0.006)** |
| careful: imitate all − keep everything | −4.9 pp (2/4/6, 0.69) | +0.9 pp | **−1 999 (1/11, 0.006)** | **−1 650 (0/12, < 0.001)** |
| imitate all: careful − careless | +1.5 pp (5/2/5) | **+14.8 pp (7/0/5, 0.016)** | −569 (4/8) | **−724 (2/10, 0.039)** |
| discard − imitate all (careless) | +4.9 pp (7/1/4, 0.070) | +13.0 pp (6/1/5, W 0.062) | −33 | −116 |
| perfect filter − imitate all (careless) | +2.2 pp (5/2/5) | +12.0 pp (6/1/5, W 0.078) | −251 | −256 (3/9, W 0.064) |
| random − imitate all (careless) | −1.9 pp | −1.9 pp | +524 | +177 |
| **discard − random (careless)** | +6.8 pp (6/1/5, 0.13) | **+14.8 pp (6/0/6, 0.031)** | −557 | −293 |
| careful − perfect filter (imitation) | −0.6 pp | +2.8 pp | −318 | **−468 (2/10, 0.039)** |

### 3.2 Phase 0: the careful control again (24 pairs)

| contrast | success | after 4 000 | steps to stop | operator share | operator steps |
|---|---|---|---|---|---|
| careful rerun − careful first run | −1.7 pp (6/6/12) | −5.6 pp | +44 | −1.0 pp | −48 |
| careful rerun − careless | +1.5 pp (8/7/9) | +9.7 pp (9/5/10, 0.42) | −357 (9/15) | −3.9 pp (8/16, W 0.027) | −393 (9/15, W 0.068) |
| careful first run − careless | +3.2 pp (7/4/13) | +15.3 pp (14/5/5, 0.064) | −401 (12/12) | −2.9 pp (W 0.089) | −344 (W 0.095) |

Mean absolute difference between the two careful runs of the same operator and seed:
- 7.3 points of evaluation success;
- 28.7 points of success after 4 000 steps, 11.6 after 6 000;
- 1 176 steps until the stop;
- 488 operator steps.

### 3.3 Phase 2: screen and pilots

**Screen** (`results/.../extension/screen/SCREEN.md`, rotation control on, 30 episodes):

| candidate | careful expert alone / rescue | careless expert alone | novice alone at s = 0.3 / 0.15 / 0 | passes |
|---|---|---|---|---|
| hex | 1.00 / 1.00 | 0.37 | 0.87 / 0.57 / 0.33 | yes (novice 0.15) |
| cuboid, 6 mm tolerance | 1.00 / 1.00 | 0.47 | 0.97 / 0.90 / 0.77 | no: the tiers do not differ |
| cuboid, wider start | 1.00 / 1.00 | 0.67 | 0.97 / 0.90 / 0.67 | no: carelessness costs too little |
| hex, wider start | 1.00 / 0.93 | 0.33 | 0.83 / 0.43 / 0.23 | yes (novice 0.15) |

**Pilots** (valid runs, descriptive: 1–2 runs per cell):

| task | arm | intermediate: steps / success | novice (0.15): steps / success |
|---|---|---|---|
| hex | keep everything | 8 098 / 100 % (1 run) | 16 312 / 100 % |
| hex | imitate all | 5 142 / 96 % | 16 530 / 65 % |
| hex | HIL-SERL | 10 914 / 98 % | 14 301 / 96 % |
| hex-wide | keep everything | 8 844 / 100 % (1 run) | 14 396 / 83 % |
| hex-wide | imitate all | 6 488 / 76 % | 18 175 / 76 % |
| hex-wide | HIL-SERL | 11 487 / 96 % (1 run) | 9 607 / 52 % |

**The stop rule fails visibly on hex.** Several runs stopped on a lucky mini-evaluation although the ruler gives them
only 0.33–0.52:
- HIL-SERL with the novice on hex-wide stopped after 6 700 steps with a ruler score of 0.33;
- imitation with the intermediate stopped after 5 600 steps at 0.52.

This is why phase 3 should train every run for a fixed budget.

### 3.4 The final study without its diverged runs

| contrast (pooled, pairs without the diverged run) | success | steps to stop | operator steps |
|---|---|---|---|
| AQI − HIL-SERL (23 pairs) | −4.7 pp (5/7/11, 0.77) | −481 (11/12, 1.00) | **−2 083 (0/23, < 0.001)** |
| keep everything − HIL-SERL (23) | −4.0 pp (5/6/12, 1.00) | **−2 495 (5/18, 0.011)** | **−1 239 (3/20, < 0.001)** |
| asks 15 % − random requests (23) | −1.4 pp (2/8/13, 0.11) | **−1 862 (6/17, 0.035)** | −511 (7/16, W 0.001) |

HIL-SERL without its diverged run: 97.3 % success, median 4 166 operator steps. Random requests: 95.3 %. The
conclusions of the final study are unchanged; the thesis numbers are corrected.

## 4. Caveats

- **Phase 1 is one task and 12 pairs.** The effects of imitation on speed and effort are large and consistent (11–12 of
  12 pairs). The effects of grading under imitation are of the size of the rerun noise; the strongest one (discard
  against random, 6 / 0 / 6) is significant, the others are trends. Phase 3 tests them again on the hex task.
- **The imitation weight (0.1) and the score's discard share (40 %) were fixed in advance, not tuned.**
- **The pilots are descriptive.** One operator per tier, two seeds, three runs lost to divergence.
- **Two P4 runs were resumed from checkpoints** with fresh replay buffers (marked). One of them had already diverged.

## 5. Next

Phase 3 on the hex peg from the wider start:
- careless operators as the main condition, plus a careful twin;
- a fixed training budget instead of the early stop;
- a divergence guard;
- imitation and grading at the centre.

The plan is in `docs/thesis/extension_study_plan.md` (updated 23 Nov).

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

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

<!-- RUNS:IM START -->
### Every run: Imitation on the standard task (phase 1): learning from corrections with and without imitating them

*108 runs, 108 with a ruler result; second machine, revised platform, cuboid, 6 demonstrations; the final study's operators, seeds and demonstrations; careless = 40 % of takeovers; imitation weight 0.1, every kept correction weighted the same (gamma 0). Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); bc, bc-careful, bc-discard, bc-perfect, bc-random, beh-discard, keepall, keepall-careful, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 7 (range 5–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless, keep everything (no imitation) (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| careless, imitate all (`bc`) | 12 | 93 % | 74 %–100 % | 85 % | 11 % | 34 % | 1 959 |
| careful, keep everything (no imitation) (`keepall-careful`) | 12 | 99 % | 96 %–100 % | 99 % | 0 % | 41 % | 4 828 |
| careful, imitate all (`bc-careful`) | 12 | 94 % | 70 %–100 % | 100 % | 6 % | 24 % | 1 586 |
| careless, imitate, discard lowest 40 % (`bc-discard`) | 12 | 98 % | 85 %–100 % | 98 % | 2 % | 32 % | 2 095 |
| careless, imitate, perfect filter (`bc-perfect`) | 12 | 95 % | 56 %–100 % | 97 % | 6 % | 31 % | 2 304 |
| careless, imitate, random 40 % out (`bc-random`) | 12 | 91 % | 52 %–100 % | 92 % | 6 % | 34 % | 1 834 |
| careless, discard (no imitation) (`beh-discard`) | 12 | 94 % | 67 %–100 % | 100 % | 4 % | 46 % | 4 253 |
| careless, perfect filter (no imitation) (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | 12 | 1 / 6 / 5 | -3.4 pp | 0.125 | 0.281 | -7.1 pp (dropped nov01 s0: +37.0 pp) | within noise: smaller than the seed-to-seed spread |
| careful, imitate all vs careful, keep everything (no imitation) | 12 | 2 / 4 / 6 | -4.9 pp | 0.688 | 0.250 | -2.7 pp (dropped int00 s1: -29.6 pp) | within noise: smaller than the seed-to-seed spread |
| careful, imitate all vs careless, imitate all | 12 | 5 / 2 / 5 | +1.5 pp | 0.453 | 0.812 | +3.4 pp (dropped int00 s1: -18.5 pp) | no difference: under 3 pp on average |
| careless, imitate, discard lowest 40 % vs careless, imitate all | 12 | 7 / 1 / 4 | +4.9 pp | 0.070 | 0.109 | +3.7 pp (dropped int01 s0: +18.5 pp) | within noise: smaller than the seed-to-seed spread |
| careless, imitate, perfect filter vs careless, imitate all | 12 | 5 / 2 / 5 | +2.2 pp | 0.453 | 0.484 | +5.4 pp (dropped int00 s1: -33.3 pp) | no difference: under 3 pp on average |
| careless, imitate, random 40 % out vs careless, imitate all | 12 | 4 / 3 / 5 | -1.9 pp | 1.000 | 1.000 | +1.7 pp (dropped nov00 s1: -40.7 pp) | no difference: under 3 pp on average |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | 12 | 6 / 1 / 5 | +6.8 pp | 0.125 | 0.188 | +3.0 pp (dropped nov00 s1: +48.1 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful, imitate all vs careless, imitate, perfect filter | 12 | 3 / 2 / 7 | -0.6 pp | 1.000 | 1.000 | +1.7 pp (dropped nov00 s0: -25.9 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | 12 | 11 / 1 / 0 | +1 730 | 0.006 |
| careful, imitate all vs careful, keep everything (no imitation) | 12 | 11 / 1 / 0 | +2 541 | 0.006 |
| careful, imitate all vs careless, imitate all | 12 | 8 / 4 / 0 | +501 | 0.388 |
| careless, imitate, discard lowest 40 % vs careless, imitate all | 12 | 3 / 9 / 0 | +99 | 0.146 |
| careless, imitate, perfect filter vs careless, imitate all | 12 | 5 / 7 / 0 | +97 | 0.774 |
| careless, imitate, random 40 % out vs careless, imitate all | 12 | 6 / 6 / 0 | +55 | 1.000 |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | 12 | 5 / 7 / 0 | +44 | 0.774 |
| careful, imitate all vs careless, imitate, perfect filter | 12 | 10 / 2 / 0 | +404 | 0.039 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 89/100, int01 s0: 81/100, int01 s1: 100/100, nov00 s0: 93/100, nov00 s1: 93/100, nov01 s0: 93/56, nov01 s1: 74/96 |
| careful, imitate all vs careful, keep everything (no imitation) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/96, exp01 s1: 100/96, int00 s0: 100/100, int00 s1: 70/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 74/96, nov00 s1: 96/100, nov01 s0: 100/100, nov01 s1: 89/100 |
| careful, imitate all vs careless, imitate all | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 70/89, int01 s0: 100/81, int01 s1: 100/100, nov00 s0: 74/93, nov00 s1: 96/93, nov01 s0: 100/93, nov01 s1: 89/74 |
| careless, imitate, discard lowest 40 % vs careless, imitate all | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 100/89, int01 s0: 100/81, int01 s1: 85/100, nov00 s0: 96/93, nov00 s1: 100/93, nov01 s0: 100/93, nov01 s1: 89/74 |
| careless, imitate, perfect filter vs careless, imitate all | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 93/100, int00 s0: 100/100, int00 s1: 56/89, int01 s0: 100/81, int01 s1: 100/100, nov00 s0: 100/93, nov00 s1: 93/93, nov01 s0: 100/93, nov01 s1: 96/74 |
| careless, imitate, random 40 % out vs careless, imitate all | exp00 s0: 96/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 96/100, int00 s1: 100/89, int01 s0: 67/81, int01 s1: 100/100, nov00 s0: 93/93, nov00 s1: 52/93, nov01 s0: 96/93, nov01 s1: 89/74 |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/96, int00 s1: 100/100, int01 s0: 100/67, int01 s1: 85/100, nov00 s0: 96/93, nov00 s1: 100/52, nov01 s0: 100/96, nov01 s1: 89/89 |
| careful, imitate all vs careless, imitate, perfect filter | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/93, int00 s0: 100/100, int00 s1: 70/56, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 74/100, nov00 s1: 96/93, nov01 s0: 100/100, nov01 s1: 89/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless, keep everything (no imitation) (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| careless, imitate all (`bc`) | 12 | 12 | 8 | 5 224 | 5 032–9 253 | 6 042 | expert 5 128 (4/4), intermediate 5 132 (4/4), novice 7 650 (4/4) |
| careful, keep everything (no imitation) (`keepall-careful`) | 12 | 12 | 2 | 7 108 | 5 001–10 030 | 7 472 | expert 5 649 (4/4), intermediate 7 663 (4/4), novice 9 054 (4/4) |
| careful, imitate all (`bc-careful`) | 12 | 12 | 10 | 5 103 | 5 006–7 385 | 5 472 | expert 5 034 (4/4), intermediate 5 103 (4/4), novice 5 186 (4/4) |
| careless, imitate, discard lowest 40 % (`bc-discard`) | 12 | 12 | 7 | 5 538 | 5 021–7 192 | 6 009 | expert 6 088 (4/4), intermediate 5 339 (4/4), novice 6 294 (4/4) |
| careless, imitate, perfect filter (`bc-perfect`) | 12 | 12 | 8 | 5 134 | 5 018–7 213 | 5 790 | expert 6 074 (4/4), intermediate 5 086 (4/4), novice 6 221 (4/4) |
| careless, imitate, random 40 % out (`bc-random`) | 12 | 12 | 6 | 6 274 | 5 020–9 532 | 6 566 | expert 5 072 (4/4), intermediate 6 274 (4/4), novice 8 200 (4/4) |
| careless, discard (no imitation) (`beh-discard`) | 12 | 12 | 1 | 7 614 | 5 045–9 336 | 7 477 | expert 6 916 (4/4), intermediate 6 850 (4/4), novice 8 362 (4/4) |
| careless, perfect filter (no imitation) (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | 12 | 8 / 1 / 3 | 0 / 0 | +1 433 | 0.039 | 0.012 | +1 200, p 0.070 (dropped exp00 s0: +3 997) | consistent: holds pair by pair and without the most extreme pair |
| careful, imitate all vs careful, keep everything (no imitation) | 12 | 10 / 1 / 1 | 0 / 0 | +1 999 | 0.012 | 0.014 | +1 738, p 0.021 (dropped nov01 s0: +4 877) | consistent: holds pair by pair and without the most extreme pair |
| careful, imitate all vs careless, imitate all | 12 | 3 / 1 / 8 | 0 / 0 | +569 | 0.625 | 0.250 | +243, p 1.000 (dropped nov00 s0: +4 162) | not distinguishable |
| careless, imitate, discard lowest 40 % vs careless, imitate all | 12 | 2 / 3 / 7 | 0 / 0 | +33 | 1.000 | 0.812 | −349, p 0.625 (dropped nov00 s0: +4 232) | not distinguishable |
| careless, imitate, perfect filter vs careless, imitate all | 12 | 2 / 2 / 8 | 0 / 0 | +251 | 1.000 | 0.625 | −87, p 1.000 (dropped nov00 s0: +3 979) | not distinguishable |
| careless, imitate, random 40 % out vs careless, imitate all | 12 | 0 / 3 / 9 | 0 / 0 | −524 | 0.250 | 0.250 | −367, p 0.500 (dropped int00 s0: −2 256) | not distinguishable |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | 12 | 4 / 3 / 5 | 0 / 0 | +557 | 1.000 | 0.219 | +198, p 1.000 (dropped nov00 s0: +4 511) | not distinguishable |
| careful, imitate all vs careless, imitate, perfect filter | 12 | 2 / 0 / 10 | 0 / 0 | +318 | 0.500 | 0.500 | +150, p 1.000 (dropped exp00 s0: +2 166) | not distinguishable |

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
| `bc_exp00_s0` | expert | 0 | 89 % | 89 % | `094798` (6 000–10 027) | converged at 5 262 (mini-eval) | 5 262 | 5 263 | 45 % | 87 | 1 788 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 87 takeovers logged; 51 % careless |
| `bc_exp00_s1` | expert | 1 | 100 % | 100 % | `099999` (6 000–10 150) | converged at 5 130 (mini-eval) | 5 130 | 5 131 | 44 % | 95 | 1 322 | 95 takeovers logged; 43 % careless |
| `bc_exp01_s0` | expert | 0 | 100 % | 100 % | `089999` (6 000–10 100) | converged at 5 032 (mini-eval) | 5 032 | 5 033 | 31 % | 75 | 1 722 | 75 takeovers logged; 33 % careless |
| `bc_exp01_s1` | expert | 1 | 100 % | 100 % | `079999` (6 000–10 172) | converged at 5 127 (mini-eval) | 5 127 | 5 128 | 33 % | 71 | 1 487 | 71 takeovers logged; 34 % careless |
| `bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `029999` (6 000–10 083) | converged at 5 186 (mini-eval) | 5 186 | 5 187 | 27 % | 44 | 1 936 | 44 takeovers logged; 45 % careless |
| `bc_int00_s1` | intermediate | 1 | 89 % | 78 % | `009967` (6 000–10 088) | converged at 5 079 (mini-eval) | 5 079 | 5 080 | 24 % | 39 | 2 340 | 39 takeovers logged; 26 % careless |
| `bc_int01_s0` | intermediate | 0 | 81 % | 33 % | `045893` (6 000–10 033) | converged at 5 283 (mini-eval) | 5 283 | 5 284 | 25 % | 39 | 1 982 | best window and last checkpoint differ by 48 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 39 takeovers logged; 36 % careless |
| `bc_int01_s1` | intermediate | 1 | 100 % | 100 % | `279999` (6 000–10 045) | converged at 5 052 (mini-eval) | 5 052 | 5 053 | 25 % | 41 | 1 220 | 41 takeovers logged; 20 % careless |
| `bc_nov00_s0` | novice | 0 | 93 % | 89 % | `084498898` (6 000–14 250) | converged at 9 253 (mini-eval) | 9 253 | 9 254 | 31 % | 70 | 2 350 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 70 takeovers logged; 16 % careless |
| `bc_nov00_s1` | novice | 1 | 93 % | 78 % | `00389887` (6 000–12 898) | converged at 7 915 (mini-eval) | 7 915 | 7 916 | 40 % | 72 | 3 681 | 72 takeovers logged; 58 % careless |
| `bc_nov01_s0` | novice | 0 | 93 % | 89 % | `00655898` (6 000–12 214) | converged at 7 386 (mini-eval) | 7 386 | 7 387 | 40 % | 67 | 2 429 | 67 takeovers logged; 28 % careless |
| `bc_nov01_s1` | novice | 1 | 74 % | 67 % | `0053686` (6 000–11 642) | converged at 6 796 (mini-eval) | 6 796 | 6 797 | 43 % | 67 | 4 684 | 67 takeovers logged; 34 % careless |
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
| `bc-careful/bc_exp00_s0` | expert | 0 | 100 % | 100 % | `099999` (6 000–10 132) | converged at 5 040 (mini-eval) | 5 040 | 5 041 | 25 % | 67 | 1 524 | 67 takeovers logged |
| `bc-careful/bc_exp00_s1` | expert | 1 | 100 % | 100 % | `049999` (6 000–10 062) | converged at 5 006 (mini-eval) | 5 006 | 5 007 | 19 % | 60 | 1 484 | 60 takeovers logged |
| `bc-careful/bc_exp01_s0` | expert | 0 | 100 % | 100 % | `09399999` (6 000–12 425) | converged at 7 229 (mini-eval) | 7 229 | 7 230 | 18 % | 75 | 1 353 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 75 takeovers logged |
| `bc-careful/bc_exp01_s1` | expert | 1 | 100 % | 100 % | `739999` (6 000–10 065) | converged at 5 027 (mini-eval) | 5 027 | 5 028 | 12 % | 41 | 1 147 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 41 takeovers logged |
| `bc-careful/bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `098999` (6 000–10 152) | converged at 5 105 (mini-eval) | 5 105 | 5 106 | 15 % | 29 | 1 549 | 29 takeovers logged |
| `bc-careful/bc_int00_s1` | intermediate | 1 | 70 % | 100 % | `057649` (6 000–10 251) | converged at 5 259 (mini-eval) | 5 259 | 5 260 | 17 % | 30 | 2 670 | 30 takeovers logged |
| `bc-careful/bc_int01_s0` | intermediate | 0 | 100 % | 100 % | `099999` (6 000–10 077) | converged at 5 055 (mini-eval) | 5 055 | 5 056 | 23 % | 33 | 2 082 | 33 takeovers logged |
| `bc-careful/bc_int01_s1` | intermediate | 1 | 100 % | 100 % | `099999` (6 000–10 099) | converged at 5 101 (mini-eval) | 5 101 | 5 102 | 25 % | 49 | 1 308 | 49 takeovers logged |
| `bc-careful/bc_nov00_s0` | novice | 0 | 74 % | 100 % | `09929` (6 000–9 847) | converged at 5 091 (mini-eval) | 5 091 | 5 092 | 25 % | 36 | 2 075 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 36 takeovers logged |
| `bc-careful/bc_nov00_s1` | novice | 1 | 96 % | 100 % | `717989` (6 000–10 032) | converged at 5 218 (mini-eval) | 5 218 | 5 219 | 40 % | 52 | 1 623 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 52 takeovers logged |
| `bc-careful/bc_nov01_s0` | novice | 0 | 100 % | 100 % | `097999` (6 000–10 103) | converged at 5 153 (mini-eval) | 5 153 | 5 154 | 33 % | 47 | 1 868 | 47 takeovers logged |
| `bc-careful/bc_nov01_s1` | novice | 1 | 89 % | 100 % | `01009699` (6 000–12 381) | converged at 7 385 (mini-eval) | 7 385 | 7 386 | 41 % | 66 | 2 237 | 66 takeovers logged |
| `bc-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `398999` (6 000–10 084) | converged at 5 103 (mini-eval) | 5 103 | 5 104 | 40 % | 74 | 1 960 | 74 takeovers logged; 50 % careless; 16 dropped (88 % of them careless); by score_filter 16 |
| `bc-discard_exp00_s1` | expert | 1 | 100 % | 100 % | `09999999` (6 000–12 336) | converged at 7 192 (mini-eval) | 7 192 | 7 193 | 34 % | 100 | 1 335 | 100 takeovers logged; 41 % careless; 29 dropped (62 % of them careless); by score_filter 29 |
| `bc-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `07399999` (6 000–12 170) | converged at 7 072 (mini-eval) | 7 072 | 7 073 | 27 % | 90 | 2 194 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 29 % careless; 12 dropped (58 % of them careless); by score_filter 12 |
| `bc-discard_exp01_s1` | expert | 1 | 100 % | 100 % | `079999` (6 000–10 083) | converged at 5 055 (mini-eval) | 5 055 | 5 056 | 35 % | 82 | 1 642 | 82 takeovers logged; 29 % careless; 16 dropped (69 % of them careless); by score_filter 16 |
| `bc-discard_int00_s0` | intermediate | 0 | 100 % | 100 % | `069999` (6 000–10 040) | converged at 5 075 (mini-eval) | 5 075 | 5 076 | 28 % | 40 | 2 004 | 40 takeovers logged; 40 % careless; 6 dropped (50 % of them careless); by score_filter 6 |
| `bc-discard_int00_s1` | intermediate | 1 | 100 % | 100 % | `019999` (6 000–10 066) | converged at 5 091 (mini-eval) | 5 091 | 5 092 | 27 % | 47 | 2 890 | 47 takeovers logged; 34 % careless; 14 dropped (71 % of them careless); by score_filter 14 |
| `bc-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `00889999` (6 000–12 200) | converged at 7 166 (mini-eval) | 7 166 | 7 167 | 37 % | 78 | 2 422 | 78 takeovers logged; 36 % careless; 19 dropped (74 % of them careless); by score_filter 19 |
| `bc-discard_int01_s1` | intermediate | 1 | 85 % | 89 % | `089598` (6 000–10 573) | converged at 5 587 (mini-eval) | 5 587 | 5 588 | 18 % | 29 | 3 555 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 29 takeovers logged; 28 % careless; 4 dropped (50 % of them careless); by score_filter 4 |
| `bc-discard_nov00_s0` | novice | 0 | 96 % | 89 % | `064998` (6 000–10 050) | converged at 5 021 (mini-eval) | 5 021 | 5 022 | 29 % | 40 | 2 811 | 40 takeovers logged; 8 % careless; 3 dropped (0 % of them careless); by score_filter 3 |
| `bc-discard_nov00_s1` | novice | 1 | 100 % | 100 % | `00678999` (6 000–12 126) | converged at 7 153 (mini-eval) | 7 153 | 7 154 | 43 % | 73 | 1 356 | 73 takeovers logged; 58 % careless; 20 dropped (70 % of them careless); by score_filter 20 |
| `bc-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `6395999` (6 000–11 920) | converged at 7 099 (mini-eval) | 7 099 | 7 100 | 35 % | 57 | 2 187 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 57 takeovers logged; 33 % careless; 17 dropped (71 % of them careless); by score_filter 17 |
| `bc-discard_nov01_s1` | novice | 1 | 89 % | 100 % | `007789` (6 000–10 244) | converged at 5 490 (mini-eval) | 5 490 | 5 491 | 36 % | 40 | 1 396 | 40 takeovers logged; 40 % careless; 10 dropped (70 % of them careless); by score_filter 10 |
| `bc-perfect_exp00_s0` | expert | 0 | 100 % | 100 % | `39899999` (6 000–12 327) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 29 % | 106 | 1 613 | 106 takeovers logged; 42 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `bc-perfect_exp00_s1` | expert | 1 | 100 % | 100 % | `199999` (6 000–10 139) | converged at 5 091 (mini-eval) | 5 091 | 5 092 | 35 % | 78 | 1 763 | 78 takeovers logged; 49 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `bc-perfect_exp01_s0` | expert | 0 | 100 % | 100 % | `24099999` (6 000–12 160) | converged at 7 056 (mini-eval) | 7 056 | 7 057 | 26 % | 95 | 2 186 | 95 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `bc-perfect_exp01_s1` | expert | 1 | 93 % | 100 % | `569799` (6 000–10 090) | converged at 5 018 (mini-eval) | 5 018 | 5 019 | 28 % | 65 | 1 508 | 65 takeovers logged; 34 % careless; 11 dropped (100 % of them careless); by oracle_filter 11 |
| `bc-perfect_int00_s0` | intermediate | 0 | 100 % | 100 % | `06999` (6 000–10 000) | converged at 5 074 (mini-eval) | 5 074 | 5 075 | 26 % | 36 | 2 423 | 36 takeovers logged; 44 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `bc-perfect_int00_s1` | intermediate | 1 | 56 % | 67 % | `900096` (6 000–10 029) | converged at 5 169 (mini-eval) | 5 169 | 5 170 | 34 % | 47 | 1 689 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 47 takeovers logged; 34 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `bc-perfect_int01_s0` | intermediate | 0 | 100 % | 100 % | `082999` (6 000–10 143) | converged at 5 099 (mini-eval) | 5 099 | 5 100 | 23 % | 37 | 2 446 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 37 takeovers logged; 32 % careless; 12 dropped (100 % of them careless); by oracle_filter 12 |
| `bc-perfect_int01_s1` | intermediate | 1 | 100 % | 100 % | `669999` (6 000–10 116) | converged at 5 072 (mini-eval) | 5 072 | 5 073 | 21 % | 38 | 1 210 | 38 takeovers logged; 21 % careless; 2 dropped (100 % of them careless); by oracle_filter 2 |
| `bc-perfect_nov00_s0` | novice | 0 | 100 % | 100 % | `019999` (6 000–10 243) | converged at 5 274 (mini-eval) | 5 274 | 5 275 | 30 % | 41 | 2 647 | 41 takeovers logged; 10 % careless; 2 dropped (100 % of them careless); by oracle_filter 2 |
| `bc-perfect_nov00_s1` | novice | 1 | 93 % | 100 % | `0236979` (6 000–11 919) | converged at 7 168 (mini-eval) | 7 168 | 7 169 | 37 % | 61 | 2 571 | 61 takeovers logged; 59 % careless; 30 dropped (100 % of them careless); by oracle_filter 30 |
| `bc-perfect_nov01_s0` | novice | 0 | 100 % | 100 % | `00999` (6 000–9 969) | converged at 5 044 (mini-eval) | 5 044 | 5 045 | 45 % | 54 | 2 859 | 54 takeovers logged; 35 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `bc-perfect_nov01_s1` | novice | 1 | 96 % | 100 % | `10998989` (6 000–12 095) | converged at 7 213 (mini-eval) | 7 213 | 7 214 | 41 % | 69 | 2 859 | 69 takeovers logged; 36 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `bc-random_exp00_s0` | expert | 0 | 96 % | 89 % | `039898` (6 000–10 279) | converged at 5 242 (mini-eval) | 5 242 | 5 243 | 41 % | 84 | 2 532 | 84 takeovers logged; 52 % careless; 29 dropped (55 % of them careless); by random_filter 29 |
| `bc-random_exp00_s1` | expert | 1 | 100 % | 100 % | `048999` (6 000–10 062) | converged at 5 046 (mini-eval) | 5 046 | 5 047 | 24 % | 56 | 1 870 | 56 takeovers logged; 45 % careless; 21 dropped (43 % of them careless); by random_filter 21 |
| `bc-random_exp01_s0` | expert | 0 | 100 % | 100 % | `038999` (6 000–10 132) | converged at 5 098 (mini-eval) | 5 098 | 5 099 | 30 % | 66 | 1 980 | 66 takeovers logged; 38 % careless; 27 dropped (22 % of them careless); by random_filter 27 |
| `bc-random_exp01_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 065) | converged at 5 020 (mini-eval) | 5 020 | 5 021 | 39 % | 86 | 2 104 | 86 takeovers logged; 29 % careless; 31 dropped (19 % of them careless); by random_filter 31 |
| `bc-random_int00_s0` | intermediate | 0 | 96 % | 67 % | `09983296` (6 000–12 211) | converged at 7 442 (mini-eval) | 7 442 | 7 443 | 38 % | 74 | 1 788 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 74 takeovers logged; 50 % careless; 31 dropped (42 % of them careless); by random_filter 31 |
| `bc-random_int00_s1` | intermediate | 1 | 100 % | 100 % | `01578999` (6 000–12 248) | converged at 7 248 (mini-eval) | 7 248 | 7 249 | 32 % | 71 | 1 653 | 71 takeovers logged; 38 % careless; 31 dropped (42 % of them careless); by random_filter 31 |
| `bc-random_int01_s0` | intermediate | 0 | 67 % | 100 % | `021549` (6 000–10 268) | converged at 5 300 (mini-eval) | 5 300 | 5 301 | 28 % | 41 | 1 627 | best window and last checkpoint differ by 33 pp; 41 takeovers logged; 37 % careless; 12 dropped (42 % of them careless); by random_filter 12 |
| `bc-random_int01_s1` | intermediate | 1 | 100 % | 89 % | `099998` (6 000–10 097) | converged at 5 189 (mini-eval) | 5 189 | 5 190 | 20 % | 35 | 1 541 | 35 takeovers logged; 23 % careless; 11 dropped (9 % of them careless); by random_filter 11 |
| `bc-random_nov00_s0` | novice | 0 | 93 % | 100 % | `686238799` (6 000–14 319) | converged at 9 532 (mini-eval) | 9 532 | 9 533 | 41 % | 96 | 1 798 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 96 takeovers logged; 17 % careless; 42 dropped (19 % of them careless); by random_filter 42 |
| `bc-random_nov00_s1` | novice | 1 | 52 % | 67 % | `00104356` (6 000–12 910) | converged at 7 920 (mini-eval) | 7 920 | 7 921 | 38 % | 64 | 3 742 | 64 takeovers logged; 58 % careless; 28 dropped (61 % of them careless); by random_filter 28 |
| `bc-random_nov01_s0` | novice | 0 | 96 % | 89 % | `04194998` (6 000–12 150) | converged at 7 273 (mini-eval) | 7 273 | 7 274 | 34 % | 59 | 1 620 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 23 dropped (39 % of them careless); by random_filter 23 |
| `bc-random_nov01_s1` | novice | 1 | 89 % | 100 % | `000496929` (6 000–13 369) | converged at 8 481 (mini-eval) | 8 481 | 8 482 | 38 % | 71 | 4 026 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 71 takeovers logged; 38 % careless; 31 dropped (52 % of them careless); by random_filter 31 |
| `beh-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `00004999` (6 000–12 154) | converged at 7 139 (mini-eval) | 7 139 | 7 140 | 44 % | 118 | 5 096 | 118 takeovers logged; 37 % careless; 28 dropped (68 % of them careless); by score_filter 28 |
| `beh-discard_exp00_s1` | expert | 1 | 96 % | 100 % | `019989` (6 000–10 145) | converged at 5 045 (mini-eval) | 5 045 | 5 046 | 51 % | 87 | 2 358 | 87 takeovers logged; 46 % careless; 23 dropped (57 % of them careless); by score_filter 23 |
| `beh-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `208999999` (6 000–14 404) | converged at 9 150 (mini-eval) | 9 150 | 9 151 | 44 % | 155 | 1 813 | 155 takeovers logged; 36 % careless; 47 dropped (43 % of them careless); by score_filter 47 |
| `beh-discard_exp01_s1` | expert | 1 | 100 % | 100 % | `0008999` (6 000–11 736) | converged at 6 693 (mini-eval) | 6 693 | 6 694 | 49 % | 126 | 4 662 | 126 takeovers logged; 40 % careless; 40 dropped (65 % of them careless); by score_filter 40 |
| `beh-discard_int00_s0` | intermediate | 0 | 67 % | 100 % | `0000099` (6 000–11 233) | converged at 6 231 (mini-eval) | 6 231 | 6 232 | 48 % | 68 | 4 216 | best window and last checkpoint differ by 33 pp; 68 takeovers logged; 51 % careless; 23 dropped (65 % of them careless); by score_filter 23 |
| `beh-discard_int00_s1` | intermediate | 1 | 93 % | 100 % | `0005889` (6 000–11 342) | converged at 6 293 (mini-eval) | 6 293 | 6 294 | 42 % | 66 | 4 291 | 66 takeovers logged; 41 % careless; 25 dropped (68 % of them careless); by score_filter 25 |
| `beh-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `00039999` (6 000–12 476) | converged at 7 406 (mini-eval) | 7 406 | 7 407 | 38 % | 67 | 5 381 | 67 takeovers logged; 42 % careless; 18 dropped (72 % of them careless); by score_filter 18 |
| `beh-discard_int01_s1` | intermediate | 1 | 100 % | 100 % | `01019999` (6 000–13 000) | converged at 7 823 (mini-eval) | 7 823 | 7 824 | 39 % | 78 | 3 751 | 78 takeovers logged; 23 % careless; 33 dropped (27 % of them careless); by score_filter 33 |
| `beh-discard_nov00_s0` | novice | 0 | 89 % | 100 % | `000458699` (6 000–13 012) | converged at 7 884 (mini-eval) | 7 884 | 7 885 | 47 % | 75 | 3 872 | 75 takeovers logged; 15 % careless; 24 dropped (29 % of them careless); by score_filter 24 |
| `beh-discard_nov00_s1` | novice | 1 | 93 % | 100 % | `000477799` (6 000–14 450) | converged at 9 336 (mini-eval) | 9 336 | 9 337 | 48 % | 91 | 5 321 | 91 takeovers logged; 52 % careless; 39 dropped (59 % of them careless); by score_filter 39 |
| `beh-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `000422999` (6 000–13 700) | converged at 8 552 (mini-eval) | 8 552 | 8 553 | 46 % | 75 | 4 407 | 75 takeovers logged; 29 % careless; 23 dropped (43 % of them careless); by score_filter 23 |
| `beh-discard_nov01_s1` | novice | 1 | 96 % | 100 % | `011787989` (6 000–13 320) | converged at 8 171 (mini-eval) | 8 171 | 8 172 | 51 % | 83 | 4 157 | 83 takeovers logged; 43 % careless; 24 dropped (46 % of them careless); by score_filter 24 |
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

<!-- RUNS:IM END -->

<!-- RUNS:PH START -->
### Every run: Harder-task pilot: hex peg (phase 2)

*12 runs, 12 with a ruler result; second machine, revised platform, hex peg (3 mm clearance, yaw alignment); careful operators: one intermediate, one novice at s = 0.15 (chosen by the operator screen); 6 demonstrations. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); bc, keepall start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 9 (range 6–14) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `e4befdc2`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 4 | 97 % | 93 %–100 % | 100 % | 6 % | 40 % | 5 698 |
| ensemble, keep everything (`keepall`) | 4 | 75 % | 0 %–100 % | 75 % | 50 % | 32 % | 6 240 |
| ensemble, imitate all (`bc`) | 4 | 81 % | 44 %–100 % | 72 % | 24 % | 33 % | 3 126 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 1 / 0 / 2 | +2.5 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s1: +7.4 pp) | no difference: under 3 pp on average |
| ensemble, imitate all vs ensemble, keep everything | 3 | 0 / 3 / 0 | -25.9 pp | 0.250 | 0.250 | -11.1 pp (dropped nov00 s1: -55.6 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 1 / 2 / 0 | −2 274 | 1.000 |
| ensemble, imitate all vs ensemble, keep everything | 3 | 3 / 0 / 0 | +6 484 | 0.250 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble, keep everything vs HIL-SERL | int00 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/93 |
| ensemble, imitate all vs ensemble, keep everything | int00 s1: 93/100, nov00 s0: 85/100, nov00 s1: 44/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 1 diverged (NaN).

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 4 | 4 | 0 | 12 018 | 7 804–18 586 | 12 607 | intermediate 10 914 (2/2), novice 14 300 (2/2) |
| ensemble, keep everything (`keepall`) | 3 | 3 | 0 | 10 253 | 8 097–22 369 | 13 573 | intermediate 8 097 (1/1), novice 16 311 (2/2) |
| ensemble, imitate all (`bc`) | 4 | 4 | 2 | 7 617 | 5 130–22 975 | 10 835 | intermediate 5 141 (2/2), novice 16 528 (2/2) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 2 / 1 / 0 | 0 / 0 | +635 | 1.000 | 1.000 | +7 130, p 0.500 (dropped nov00 s0: −12 355) | not distinguishable |
| ensemble, imitate all vs ensemble, keep everything | 3 | 1 / 0 / 2 | 0 / 0 | +837 | 1.000 | 1.000 | −218, p 1.000 (dropped int00 s1: +2 945) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_int00_s0` | intermediate | 0 | 96 % | 100 % | `01700899` (1 000–7 800) | converged at 7 804 (mini-eval) | 7 804 | 7 805 | 37 % | 76 | 5 704 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `00017979999` (2 000–14 263) | converged at 14 023 (mini-eval) | 14 023 | 14 024 | 36 % | 129 | 5 693 |  |
| `hilserl_nov00_s0` | novice | 0 | 100 % | 100 % | `115889999` (2 000–10 100) | converged at 10 014 (mini-eval) | 10 014 | 10 015 | 40 % | 79 | 3 708 |  |
| `hilserl_nov00_s1` | novice | 1 | 93 % | 100 % | `0000000006979` (2 000–18 696) | converged at 18 586 (mini-eval) | 18 586 | 18 587 | 46 % | 156 | 12 344 |  |
| `keepall_int00_s0` | intermediate | 0 | 0 % | 0 % | `00000000000000` (6 000–34 875) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 960 | 3 % | 42 | – | never solved a ruler pose; no success without help in training; 42 takeovers logged |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000006999` (6 000–13 183) | converged at 8 097 (mini-eval) | 8 097 | 8 098 | 41 % | 83 | 6 088 | 83 takeovers logged |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00000392088999` (6 000–27 504) | converged at 22 369 (mini-eval) | 22 369 | 22 370 | 44 % | 179 | 16 241 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 179 takeovers logged |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `0000689999` (6 000–15 420) | converged at 10 253 (mini-eval) | 10 253 | 10 254 | 39 % | 72 | 6 240 | 72 takeovers logged |
| `bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `509999` (6 000–10 122) | converged at 5 130 (mini-eval) | 5 130 | 5 131 | 21 % | 39 | 2 666 | 39 takeovers logged |
| `bc_int00_s1` | intermediate | 1 | 93 % | 100 % | `075979` (6 000–10 070) | converged at 5 152 (mini-eval) | 5 152 | 5 153 | 39 % | 60 | 1 839 | 60 takeovers logged |
| `bc_nov00_s0` | novice | 0 | 85 % | 67 % | `06242043785896` (6 000–27 778) | converged at 22 975 (mini-eval) | 22 975 | 22 976 | 37 % | 178 | 3 587 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 178 takeovers logged |
| `bc_nov00_s1` | novice | 1 | 44 % | 22 % | `010006332` (6 000–14 831) | converged at 10 082 (mini-eval) | 10 082 | 10 083 | 36 % | 77 | 3 691 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 77 takeovers logged |

<!-- RUNS:PH END -->

<!-- RUNS:PHW START -->
### Every run: Harder-task pilot: hex peg from a wider start range (phase 2)

*12 runs, 12 with a ruler result; second machine, revised platform, hex peg, start range ±25 mm and ±0.2 rad; careful operators: one intermediate, one novice at s = 0.15; 6 demonstrations. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); bc, keepall start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 10 (range 6–16) per run, with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `581ae531`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 4 | 50 % | 0 %–96 % | 42 % | 67 % | 28 % | 4 709 |
| ensemble, keep everything (`keepall`) | 4 | 67 % | 0 %–100 % | 72 % | 67 % | 35 % | 8 383 |
| ensemble, imitate all (`bc`) | 4 | 76 % | 52 %–100 % | 81 % | 33 % | 39 % | 3 892 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 2 / 1 / 0 | +22.2 pp | 1.000 | 0.750 | +0.0 pp (dropped nov00 s0: +66.7 pp) | driven by one pair: without it the difference shrinks or reverses |
| ensemble, imitate all vs ensemble, keep everything | 3 | 1 / 2 / 0 | -21.0 pp | 1.000 | 0.500 | -7.4 pp (dropped int00 s1: -48.1 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 0 / 3 / 0 | −3 799 | 0.250 |
| ensemble, imitate all vs ensemble, keep everything | 3 | 3 / 0 / 0 | +4 729 | 0.250 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble, keep everything vs HIL-SERL | int00 s1: 100/96, nov00 s0: 100/33, nov00 s1: 67/70 |
| ensemble, imitate all vs ensemble, keep everything | int00 s1: 52/100, nov00 s0: 67/100, nov00 s1: 85/67 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 2 diverged (NaN).

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 3 | 3 | 0 | 11 486 | 6 722–12 490 | 10 233 | intermediate 11 486 (1/1), novice 9 606 (2/2) |
| ensemble, keep everything (`keepall`) | 3 | 3 | 0 | 12 420 | 8 843–16 370 | 12 544 | intermediate 8 843 (1/1), novice 14 395 (2/2) |
| ensemble, imitate all (`bc`) | 4 | 3 | 1 | 6 986 | 5 558–7 415 | ≥ 12 382 | intermediate 6 486 (2/2), novice > 18 278 (1/2) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 1 / 2 / 0 | 0 / 0 | −2 312 | 1.000 | 0.500 | −618, p 1.000 (dropped nov00 s0: −5 698) | not distinguishable |
| ensemble, imitate all vs ensemble, keep everything | 3 | 2 / 1 / 0 | 1 / 0 | −1 494 | 1.000 | 1.000 | +6 549, p 0.500 (dropped nov00 s0: −17 580) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000000000000000` (2 000–30 003) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 890 | 10 % | 112 | – | never solved a ruler pose; no success without help in training |
| `hilserl_int00_s1` | intermediate | 1 | 96 % | 100 % | `0000089989` (2 000–11 575) | converged at 11 486 (mini-eval) | 11 486 | 11 487 | 33 % | 115 | 2 987 |  |
| `hilserl_nov00_s0` | novice | 0 | 33 % | 0 % | `0000090` (1 000–6 565) | converged at 6 722 (mini-eval) | 6 722 | 6 723 | 37 % | 47 | 4 709 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov00_s1` | novice | 1 | 70 % | 67 % | `0000201586` (2 000–12 454) | converged at 12 490 (mini-eval) | 12 490 | 12 491 | 32 % | 75 | 8 394 |  |
| `keepall_int00_s0` | intermediate | 0 | 0 % | 0 % | `00000000000000` (6 000–33 858) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 952 | 9 % | 106 | – | interrupted and resumed from checkpoint 27 000, which already held NaN weights; never solved a ruler pose; no success without help in training; 106 takeovers logged |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `001099989` (6 000–14 000) | converged at 8 843 (mini-eval) | 8 843 | 8 844 | 40 % | 93 | 4 741 | 93 takeovers logged |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00000689999` (6 000–17 582) | converged at 12 420 (mini-eval) | 12 420 | 12 421 | 42 % | 103 | 8 383 | 103 takeovers logged |
| `keepall_nov00_s1` | novice | 1 | 67 % | 89 % | `000200011198` (6 000–20 735) | converged at 16 370 (mini-eval) | 16 370 | 16 371 | 48 % | 145 | 14 363 | interrupted and resumed from checkpoint 20 000 (fresh replay buffer); 145 takeovers logged |
| `bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `03099989` (6 000–12 211) | converged at 7 415 (mini-eval) | 7 415 | 7 416 | 45 % | 98 | 2 768 | 98 takeovers logged |
| `bc_int00_s1` | intermediate | 1 | 52 % | 56 % | `010365` (6 000–10 294) | converged at 5 558 (mini-eval) | 5 558 | 5 559 | 37 % | 58 | 3 452 | 58 takeovers logged |
| `bc_nov00_s0` | novice | 0 | 67 % | 89 % | `20093345639458` (6 000–34 903) | budget reached, not converged | not converged (> 30 000) | 29 792 | 38 % | 247 | 5 515 | falls back after learning (7 checkpoints at least 4 poses below the best so far); 247 takeovers logged |
| `bc_nov00_s1` | novice | 1 | 85 % | 78 % | `0088757` (6 000–11 354) | converged at 6 557 (mini-eval) | 6 557 | 6 558 | 37 % | 49 | 4 332 | 49 takeovers logged |

<!-- RUNS:PHW END -->

<!-- RUNS:SHW START -->
### Every run: Smoke test of the new arms on the hex peg from a wider start range (phase 2)

*8 runs, 8 with a ruler result; second machine, revised platform; one sometimes-careless intermediate (40 %), seed 0, cap 8 000 steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

*Note:* smoke test: checks that every new arm type runs, not a result.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 8 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); aqi, asks-15-bc, asks-30, bc-discard, bc-outcome, bc-perfect, bc-reweight start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (e2hil) every kept checkpoint: 8 (range 5–8) per run, with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `581ae531`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| aqi (`aqi`) | 1 | 67 % | 67 %–67 % | 89 % | – | 20 % | – |
| asks-15-bc (`asks-15-bc`) | 1 | 63 % | 63 %–63 % | 67 % | – | 15 % | 7 452 |
| asks-30 (`asks-30`) | 1 | 33 % | 33 %–33 % | 100 % | – | 33 % | 7 627 |
| bc-discard (`bc-discard`) | 1 | 93 % | 93 %–93 % | 100 % | – | 50 % | 3 651 |
| bc-outcome (`bc-outcome`) | 1 | 52 % | 52 %–52 % | 33 % | – | 35 % | 2 252 |
| bc-perfect (`bc-perfect`) | 1 | 78 % | 78 %–78 % | 67 % | – | 38 % | 2 670 |
| bc-reweight (`bc-reweight`) | 1 | 96 % | 96 %–96 % | 100 % | – | 50 % | 5 028 |
| e2hil (`e2hil`) | 1 | 93 % | 93 %–93 % | 100 % | – | 50 % | 5 013 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| aqi (`aqi`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| asks-15-bc (`asks-15-bc`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| asks-30 (`asks-30`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| bc-discard (`bc-discard`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| bc-outcome (`bc-outcome`) | 1 | 1 | 1 | 5 203 | 5 203–5 203 | 5 203 | intermediate 5 203 (1/1) |
| bc-perfect (`bc-perfect`) | 1 | 1 | 1 | 5 352 | 5 352–5 352 | 5 352 | intermediate 5 352 (1/1) |
| bc-reweight (`bc-reweight`) | 1 | 1 | 0 | 7 142 | 7 142–7 142 | 7 142 | intermediate 7 142 (1/1) |
| e2hil (`e2hil`) | 1 | 1 | 0 | 7 050 | 7 050–7 050 | 7 050 | intermediate 7 050 (1/1) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `aqi_int00_s0` | intermediate | 0 | 67 % | 89 % | `00006738` (6 000–12 992) | budget reached, not converged | not converged (> 8 000) | 7 958 | 20 % | 76 | – | falls back after learning (1 checkpoint at least 4 poses below the best so far); no success without help in training; 76 takeovers logged; 63 % requested; 49 % careless; 16 dropped (50 % of them careless); by score_filter 16 |
| `asks-15-bc_int00_s0` | intermediate | 0 | 63 % | 67 % | `00003476` (6 000–12 872) | budget reached, not converged | not converged (> 8 000) | 7 842 | 15 % | 65 | 7 452 | 65 takeovers logged; 68 % requested; 51 % careless |
| `asks-30_int00_s0` | intermediate | 0 | 33 % | 100 % | `00000009` (6 000–12 784) | budget reached, not converged | not converged (> 8 000) | 7 974 | 33 % | 97 | 7 627 | best window and last checkpoint differ by 67 pp; 97 takeovers logged; 61 % requested; 43 % careless |
| `bc-discard_int00_s0` | intermediate | 0 | 93 % | 100 % | `08897789` (6 000–12 949) | budget reached, not converged | not converged (> 8 000) | 7 904 | 50 % | 106 | 3 651 | 106 takeovers logged; 40 % careless; 30 dropped (60 % of them careless); by score_filter 30 |
| `bc-outcome_int00_s0` | intermediate | 0 | 52 % | 33 % | `55433` (6 000–9 933) | converged at 5 203 (mini-eval) | 5 203 | 5 204 | 35 % | 48 | 2 252 | 48 takeovers logged; 50 % careless; 27 dropped (67 % of them careless); by outcome_filter 27 |
| `bc-perfect_int00_s0` | intermediate | 0 | 78 % | 67 % | `059666` (6 000–10 283) | converged at 5 352 (mini-eval) | 5 352 | 5 353 | 38 % | 52 | 2 670 | 52 takeovers logged; 50 % careless; 18 dropped (100 % of them careless); by oracle_filter 18 |
| `bc-reweight_int00_s0` | intermediate | 0 | 96 % | 100 % | `0692899` (6 000–11 888) | converged at 7 142 (mini-eval) | 7 142 | 7 143 | 50 % | 82 | 5 028 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 82 takeovers logged; 45 % careless |
| `e2hil_int00_s0` | intermediate | 0 | 93 % | 100 % | `00014799` (1 000–7 068) | converged at 7 050 (mini-eval) | 7 050 | 7 051 | 50 % | 83 | 5 013 |  |

<!-- RUNS:SHW END -->
