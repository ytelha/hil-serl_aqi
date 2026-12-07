# Final study — results (second training machine, 15–19 November 2026)

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Final study, harder campaign (3 demonstrations): asking x grading:** 84 runs, all with a result. All 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: asks 15 % vs ensemble, keep everything: first success without help later in 11 of 12 pairs (p 0.006); AQI (asks + discard) vs ensemble, keep everything: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 84 of 84 valid runs converged; asks 15 % vs ensemble, keep everything later in 10 of 12 pairs (p 0.012); AQI (asks + discard) vs ensemble, keep everything later in 11 of 12 pairs (p 0.006); asks 15 % vs random requests sooner in 8 of 12 pairs (p 0.039); 4 of 7 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Final study, standard campaign (6 demonstrations): asking x grading:** 84 runs, all with a result; 2 diverged numerically (NaN in the learner), left out of every comparison: hilserl_exp00_s1, random-15_nov00_s1. All 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: AQI (asks + discard) vs ensemble, keep everything: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 82 of 82 valid runs converged; asks 15 % vs ensemble, keep everything later in 9 of 12 pairs (p 0.021); asks 15 % vs random requests sooner in 7 of 11 pairs (p 0.016); ensemble, keep everything vs HIL-SERL sooner in 8 of 11 pairs (p 0.039); 4 of 7 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Final study, both campaigns: asking](figures/curves/F-a.png)

*Final study, both campaigns: asking (second machine, revised platform; runs per line: HIL-SERL 23, ensemble, keep everything 24, asks 15 % 24, random requests 23). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Final study, both campaigns: asking and grading](figures/curves/F-b.png)

*Final study, both campaigns: asking and grading (second machine, revised platform; runs per line: HIL-SERL 23, ensemble, keep everything 24, discard lowest 40 % 24, asks 15 % 24, AQI (asks + discard) 24). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
<!-- RUNS-SUMMARY END -->

*Analysed 2026-11-19 from `hil-serl_aqi_final_results_2026-11-19_145847.zip` (original and SHA-256 in
`results/_received/`, unpacked in `results/second_machine/2026-11_final_study/final/`). Numbers are recomputed from
the raw runs by `results/analysis/scripts/final_study_analysis.py` (full output:
`results/second_machine/2026-11_final_study/analysis/final_study_analysis.md`); every run is listed at the end.*

> **Correction of 23 Nov 2026.** Two runs of the standard campaign did not fail to learn: their learner diverged
> numerically (losses became NaN; the policy froze, only the operator's takeovers still solved episodes, and the
> mini-evaluation never passed, so the budget ran out):
> `hilserl_exp00_s1` and `random-15_nov00_s1`. They are technical failures and are now left out of every comparison
> (found with the extension study; [extension_0_2_results.md § 3.4](extension_0_2_results.md)). Without them:
> HIL-SERL reaches 97.3 % (not 93.2 %) and random requests 95.3 %, so every arm ends at 92–97 %; AQI − HIL-SERL
> −4.7 points (5 / 7 / 11, p 0.77) at the same speed, with fewer operator steps in 23 of 23 pairs (2 322 against
> 4 166); keep everything − HIL-SERL +36 points after 6 000 steps (12 / 3, p 0.035) and stops sooner (18 of 23,
> p 0.011); asks 15 % − random requests stops about 1 900 steps sooner (17 of 23, p 0.035), +33 points after 8 000
> steps (13 / 4, p 0.049), fewer operator steps (16 of 23, Wilcoxon p 0.001). The conclusions below are unchanged;
> the thesis uses the corrected numbers. Some numbers in the text below still include the two runs.

## 1. The outcome in six points

The final study asked: on a harder task, with every operator careless in 40 % of its takeovers and a stronger
novice, can asking save operator effort, can grading recover the cost of careless corrections, and do the two add
up? Pooled over both campaigns (24 operator–seed pairs per arm):

1. **Every arm reaches the same final success (91–95 %).** No arm differs from any other in evaluation success or at
   the last checkpoint. With 3 demonstrations the task was not harder than with 6. The ceiling remains.
2. **Asking saves operator effort and costs robot time.** Asking in the 15 % most uncertain steps (held requests)
   lowered the operator share from 43 to 25 % in **all 24 pairs** and the operator steps by about a quarter
   (median −844, 21 of 24 pairs, p < 0.001), at the same final success. The robot needed about 2 300 more
   environment steps until the stop (23 of 24 pairs) and about 7 more minutes of robot time per run.
3. **The timing of the critics' disagreement matters, for the first time significantly.** At the same operator
   share (25 against 26 %), asking beat random requests: it stopped 2 500 environment steps sooner (18 of 24,
   p = 0.023), reached its first success without help 2 000 steps sooner (17 of 23, p = 0.035), used fewer operator
   steps (17 of 24, Wilcoxon p < 0.001) and scored 36 points more after 8 000 steps (14/4, p = 0.031).
4. **Grading had no effect.** Discarding the lowest 40 % by the behavioural score equalled keeping everything on
   every measure, and so did the perfect filter that drops exactly the careless takeovers. Even with 40 % careless
   corrections and the stronger novice, careless corrections cost nothing here, so there was nothing to recover.
   The behavioural score reached 0.70 within a run (0.62 on robot-asked takeovers); the critics' comparison stayed at
   chance (0.46–0.48).
5. **Asking and grading do not interact.** The combination (AQI) behaves like asking alone. Against HIL-SERL, AQI
   reached the same final success at the same learning speed in environment steps with **about half the operator
   steps** (median 2 322 against 4 098; 23 of 24 pairs, p < 0.001; operator share 26 against 44 %). Part of this comes
   from the ensemble itself: keeping everything already needed 27 % fewer operator steps than HIL-SERL (20 of 24,
   p = 0.002) and learned faster early (90 against 51 % after 6 000 steps, 13/3, p = 0.021), the effect of the warm
   start on the demonstrations.
6. **No operator dependency, even with the novice.** The ICC is not significant in 13 of 14 arm × campaign cells
   (12 of them below 0.4; asks 15 % in the harder campaign 0.55, p = 0.18); the novice at s = 0.3 reached 73–100 %.
   The one significant value (perfect filter, harder campaign, 0.82, p = 0.019) comes from one intermediate's two
   runs.

## 2. What ran

| | |
|---|---|
| machine | second training machine (RTX 5090), commit `2bfef7c` = d3d3108 + a setup fix in `sim_env.sh` (unset shell variables; does not touch training) |
| design | two campaigns × 7 arms × 6 operators (2 experts, 2 intermediates, 2 novices at s = 0.3) × 2 seeds = 168 runs, plus a 6-run smoke test |
| campaigns | **harder**: 3 demonstrations per operator; **standard**: 6. Otherwise identical |
| operators | every operator careless in 40 % of its takeovers (persistence 0.7); held requests (up to 30 steps) |
| arms | HIL-SERL; ensemble keeping everything; asks 15 %; discard lowest 40 % (behavioural score); AQI = asks 15 % + discard; perfect filter (drops exactly the careless takeovers); random requests at the rate of asks 15 % |
| platform | revised platform (rotation control, orientation box and channel, mini-evaluation stop, one update per step); warm start of 5 000 updates for every ensemble arm, none for HIL-SERL |
| status | all steps finished (exit 0); the start-up check warned only about free disk, which the runner handled by keeping the early checkpoints; 168 of 168 runs with a result, none crashed; 2 runs never learned (HIL-SERL expert 0 s1 and random requests novice 0 s1, both standard campaign) |
| duration | 15 Nov 03:40 – 19 Nov 02:07, two runs side by side |

## 3. Results

### 3.1 Arms (both campaigns, 24 runs per arm)

Success = evaluation success (best window of three checkpoints); "after N" = evaluation success of the newest
checkpoint after N environment steps (warm-start updates subtracted; a stopped run keeps its last score).

| arm | success | last ckpt | after 4 000 | after 6 000 | after 8 000 | first success without help (median) | steps to stop (median) | operator share | operator steps (median) | robot minutes per run (median, harder / standard) |
|---|---|---|---|---|---|---|---|---|---|---|
| HIL-SERL | 93.2 % | 94 % | 14 % | 51 % | 81 % | 6 064 | 9 248 | 44 % | 4 098 | 27 / 38 |
| ensemble, keep everything | 93.5 % | 98 % | 39 % | 90 % | 95 % | 3 590 | 7 200 | 43 % | 3 002 | 24 / 25 |
| asks 15 % | 94.1 % | 99 % | 4 % | 33 % | 84 % | 6 724 | 9 592 | 25 % | 2 432 | 31 / 32 |
| discard lowest 40 % | 94.6 % | 100 % | 53 % | 91 % | 99 % | 4 172 | 6 928 | 46 % | 3 110 | 23 / 25 |
| AQI (asks + discard) | 92.9 % | 100 % | 9 % | 47 % | 83 % | 6 346 | 9 032 | 26 % | 2 322 | 32 / 28 |
| perfect filter | 92.4 % | 96 % | 50 % | 88 % | 99 % | 4 169 | 7 066 | 44 % | 2 984 | 23 / 23 |
| random requests | 91.4 % | 94 % | 0 % | 7 % | 48 % | 8 307 | 11 277 | 26 % | 2 778 | 39 / 37 |

Per campaign (evaluation success): harder 90.1–96.6 %, standard 88.6–96.0 %; see the analysis file.

### 3.2 The 2 × 2 factorial (keep everything / asks / discard / both), 24 pairs

Per pair: asking effect = mean of (asks − keep) and (AQI − discard); grading effect = mean of (discard − keep) and
(AQI − asks); interaction = (AQI − discard) − (asks − keep).

| measure | asking effect | grading effect | interaction |
|---|---|---|---|
| evaluation success | −0.5 pp (9/11/4, p 0.82) | −0.1 pp (9/11/4, p 0.82) | −2.3 pp (11/10/3, p 1.00) |
| success after 6 000 steps | **−50.5 pp** (1/23/0, p < 0.001) | +7.9 pp (15/8/1, p 0.21) | +13.0 pp (p 1.00) |
| env steps until the stop | **+2 326** (23/1, p < 0.001) | −307 (10/14, p 0.54) | −182 (p 0.15) |
| operator share | **−19.4 pp** (0/24, p < 0.001) | +1.7 pp (14/10, p 0.54) | −2.3 pp (p 0.54) |
| operator steps | **−833** (3/21, p < 0.001) | +28 (9/15, p 0.31) | −182 (p 0.31) |

(up / down / same, sign test p.) Both campaigns show the same pattern: asking −21 / −18 pp operator share and
−786 / −879 operator steps (harder / standard), all success differences n.s.; grading and interaction n.s. in both.

### 3.3 Controls, 24 pairs

| contrast | evaluation success | env steps until the stop | operator steps | other |
|---|---|---|---|---|
| asks 15 % vs random requests | +2.8 pp (3/8/13, p 0.23) | **−2 539** (18 sooner / 6, p 0.023) | **−679** (17/7, Wilcoxon < 0.001) | after 8 000 steps +35.6 pp (14/4, p 0.031) |
| perfect filter vs keep everything | −1.1 pp (6/9/9, p 0.61) | −257 (12/12, p 1.00) | −76 (12/12, p 1.00) | no measure differs |
| discard vs keep everything | +1.1 pp (5/7/12, p 0.77) | −216 (p 0.54) | +119 (p 0.54) | no measure differs |
| keep everything vs HIL-SERL | +0.3 pp (6/6/12, p 1.00) | **−3 333** (19 sooner / 5, p 0.007) | **−1 132** (20/4, p 0.002) | after 6 000 steps +38.9 pp (13/3, p 0.021) |
| AQI vs HIL-SERL | −0.3 pp (6/7/11, p 1.00) | −1 314 (p 0.84) | **−1 936** (23/1, p < 0.001) | operator share −18.2 pp (23/1) |

### 3.4 Do the scores recognise careless takeovers? (within-run AUROC)

| score | harder, operator decides | standard, operator decides | robot-asked takeovers (harder / standard) |
|---|---|---|---|
| behavioural | 0.70 (expert 0.72, intermediate 0.71, novice 0.63) | 0.70 (0.70 / 0.72 / 0.66) | 0.63 / 0.62 |
| hindsight | 0.66 | 0.66 | 0.59 / 0.60 |
| episode outcome | 0.56 | 0.57 | – |
| critics' comparison | 0.48 | 0.46 | 0.51 / 0.51 |
| jerk (smoothness) | 0.82 | 0.85 | 0.80 / 0.78 |

Jerk is circular: the careless state is simulated with the novice's noisier motion, which is exactly what jerk
measures. The discard filter dropped careless takeovers with precision 0.51 / 0.53 against a base rate of 0.35 /
0.37 (lift about 1.4, weaker than the 2.2 of the comprehensive study).

### 3.5 Operator dependency (ICC(1,1), permutation p; tier means of evaluation success)

| arm | harder | standard |
|---|---|---|
| HIL-SERL | 0.00 (98 / 99 / 93 %) | 0.05 (74 / 95 / 100 %) |
| keep everything | 0.32 (81 / 100 / 93 %) | 0.17 (100 / 100 / 88 %) |
| asks 15 % | 0.55, p 0.18 (98 / 98 / 82 %) | 0.00 |
| discard | 0.00 | 0.37, p 0.12 |
| AQI | 0.00 | 0.00 |
| perfect filter | **0.82, p 0.019** (100 / 84 / 93 %) | 0.00 |
| random requests | 0.00 | 0.00 (100 / 93 / 73 %) |

(expert / intermediate / novice.)

## 4. What it means for the thesis

| question | before the final study | after it |
|---|---|---|
| RQ1 operator dependency | shown on the original platform; absent on the revised platform for experts and intermediates | **absent on the revised platform also with the stronger novice** (ICC not significant in 13 of 14 cells) |
| RQ2 ensemble | parity; the warm start makes it faster | confirmed: same success as HIL-SERL, faster early, 27 % fewer operator steps |
| RQ3 asking | original platform: equal success with less help; revised platform at 40–70 %: only moved work to the person; timing never beat random | **at 15 %: −19 pp operator share and about −27 % operator steps at equal final success, for about 30 % more robot steps; the timing of σ_Q beats random requests** (first significant result for timing) |
| RQ4 grading | measurement valid (0.76), use not shown because careless corrections cost nothing | measurement 0.70 (weaker on asked takeovers); **use still not shown, and the perfect filter shows why: there is no loss to recover** |
| RQ5 both | not tested | **no interaction; AQI = asking; against HIL-SERL half the operator steps at the same success and speed** |

Why asking now saves effort, unlike the comprehensive study: there it asked in 40–70 % of the steps, more than the
38 % the operator chose; here it asks in 15 % (25 % operator share with held requests), clearly below the operator's
own 43 %.

## 5. Caveats

- **Ceiling.** Final success cannot separate the arms; the differences are in effort and speed. The harder campaign
  (3 demonstrations) was not harder.
- **Effort against robot time.** Asking lowers operator steps but lengthens training (≈ +2 300 environment steps,
  ≈ +7 robot minutes per run). Whether that trade is worth it depends on the relative cost of operator and robot
  time.
- **HIL-SERL has no warm start.** AQI vs HIL-SERL mixes the ensemble with its warm start and asking; the asking
  effect alone is the factorial contrast against keeping everything (−833 operator steps).
- **Best window.** Several runs score 56–67 % in the best window but 100 % at the last checkpoint (the window
  straddles the moment they learned); two runs never learned (0 %). Medians and paired tests are robust to both.
- **Careless model.** The careless state uses the novice anchor's execution; for the s = 0.3 novice the difference to
  its own execution is small, which may explain the weaker scores for novices.
- **12 pairs per campaign.** Pooling the two campaigns (same machine, code and operators, 3 vs 6 demonstrations) gives
  24 pairs; every main finding also holds in each campaign alone (asking: 12/12 and 12/12 pairs for operator share).
- **Update 20 Nov: the missing careful baseline now exists.**
  - [careful_control_results.md](careful_control_results.md): the keep-everything arm with the same operators, never
    careless, 24 runs.
  - It shows the same success, training length and operator steps as the careless operator, with only a hint of a
    slower start. So "careless corrections cost nothing" is measured, not inferred from the perfect filter.

## 6. How to go forward

1. **Stop experimenting; write.** The final study answers RQ3–RQ5 cleanly. Another campaign would not fit before the
   submission and would not remove the ceiling.
2. **Fill the thesis** (working draft `thesis/`, then rebuild `thesis_supervisor/`): RQ1 row and answer, RQ3
   (asking at 15 %, asking vs random), RQ4 (null result with the perfect-filter control), RQ5 table and answer
   (factorial, AQI vs HIL-SERL), the hypotheses table, the conclusion and both abstracts. The story becomes: *on the
   revised platform no method changes the final success; asking at a rate below the operator's own share saves about
   a quarter of the operator's effort at the cost of robot time, its timing matters, and grading has nothing to
   recover when careless corrections cost nothing.*
3. **Update the decks and the learning course** with the same numbers (the Siemens deck still has the old E2HiL p).
4. **Outlook only:** a task or operator where keeping careless corrections costs success (needed to test grading),
   asking rates tuned to the cost of robot vs operator time, and human operators on the UR5.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:FH START -->
### Every run: Final study, harder campaign (3 demonstrations): asking x grading

*84 runs, 84 with a ruler result; second machine, revised platform; 2 experts, 2 intermediates, 2 novices (s = 0.3), every operator careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Final study, harder campaign: asking](figures/curves/FH-a.png)

*Final study, harder campaign: asking (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Final study, harder campaign: grading and AQI](figures/curves/FH-b.png)

*Final study, harder campaign: grading and AQI (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); aqi-15, asks-15, beh-discard, keepall, perfect-filter, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 9 (range 5–13) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 91 % | 67 %–100 % | 96 % | 9 % | 45 % | 3 590 |
| asks 15 % (`asks-15`) | 12 | 93 % | 67 %–100 % | 100 % | 7 % | 25 % | 6 724 |
| discard lowest 40 % (`beh-discard`) | 12 | 95 % | 70 %–100 % | 100 % | 7 % | 47 % | 4 049 |
| AQI (asks + discard) (`aqi-15`) | 12 | 90 % | 63 %–100 % | 100 % | 20 % | 25 % | 6 346 |
| perfect filter (`perfect-filter`) | 12 | 92 % | 70 %–100 % | 94 % | 4 % | 44 % | 4 169 |
| random requests (`random-15`) | 12 | 94 % | 56 %–100 % | 96 % | 4 % | 26 % | 8 354 |
| HIL-SERL (`hilserl`) | 12 | 97 % | 70 %–100 % | 100 % | 0 % | 48 % | 5 540 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 4 / 5 / 3 | +1.9 pp | 1.000 | 0.797 | -1.0 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |
| discard lowest 40 % vs ensemble, keep everything | 12 | 4 / 2 / 6 | +3.7 pp | 0.688 | 0.656 | +6.7 pp (dropped int00 s0: -29.6 pp) | within noise: smaller than the seed-to-seed spread |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 3 / 5 / 4 | -0.9 pp | 0.727 | 0.789 | +2.4 pp (dropped int00 s1: -37.0 pp) | no difference: under 3 pp on average |
| perfect filter vs ensemble, keep everything | 12 | 5 / 5 / 2 | +1.2 pp | 1.000 | 0.826 | -1.7 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |
| asks 15 % vs random requests | 12 | 1 / 5 / 6 | -1.2 pp | 0.219 | 0.406 | -5.4 pp (dropped exp00 s0: +44.4 pp) | no difference: under 3 pp on average |
| ensemble, keep everything vs HIL-SERL | 12 | 2 / 4 / 6 | -5.6 pp | 0.688 | 0.344 | -3.0 pp (dropped exp00 s0: -33.3 pp) | within noise: smaller than the seed-to-seed spread |
| AQI (asks + discard) vs HIL-SERL | 12 | 3 / 5 / 4 | -6.5 pp | 0.727 | 0.297 | -3.7 pp (dropped int00 s1: -37.0 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 11 / 0 | −2 756 | 0.006 |
| discard lowest 40 % vs ensemble, keep everything | 12 | 6 / 6 / 0 | +213 | 1.000 |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 2 / 10 / 0 | −2 700 | 0.039 |
| perfect filter vs ensemble, keep everything | 12 | 5 / 7 / 0 | −317 | 0.774 |
| asks 15 % vs random requests | 12 | 9 / 3 / 0 | +1 381 | 0.146 |
| ensemble, keep everything vs HIL-SERL | 12 | 8 / 4 / 0 | +1 238 | 0.388 |
| AQI (asks + discard) vs HIL-SERL | 12 | 5 / 7 / 0 | −1 462 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| asks 15 % vs ensemble, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 93/96, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 93/100, nov00 s0: 100/74, nov00 s1: 81/96, nov01 s0: 67/100, nov01 s1: 81/100 |
| discard lowest 40 % vs ensemble, keep everything | exp00 s0: 89/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 96/96, int00 s0: 70/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/74, nov00 s1: 81/96, nov01 s0: 100/100, nov01 s1: 100/100 |
| AQI (asks + discard) vs ensemble, keep everything | exp00 s0: 100/67, exp00 s1: 67/85, exp01 s0: 100/74, exp01 s1: 93/96, int00 s0: 100/100, int00 s1: 63/100, int01 s0: 100/100, int01 s1: 96/100, nov00 s0: 100/74, nov00 s1: 96/96, nov01 s0: 100/100, nov01 s1: 67/100 |
| perfect filter vs ensemble, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 70/100, int00 s1: 78/100, int01 s0: 100/100, int01 s1: 89/100, nov00 s0: 96/74, nov00 s1: 96/96, nov01 s0: 85/100, nov01 s1: 93/100 |
| asks 15 % vs random requests | exp00 s0: 100/56, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 93/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 93/96, nov00 s0: 100/100, nov00 s1: 81/96, nov01 s0: 67/81, nov01 s1: 81/100 |
| ensemble, keep everything vs HIL-SERL | exp00 s0: 67/100, exp00 s1: 85/100, exp01 s0: 74/96, exp01 s1: 96/96, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/96, int01 s1: 100/100, nov00 s0: 74/100, nov00 s1: 96/70, nov01 s0: 100/100, nov01 s1: 100/100 |
| AQI (asks + discard) vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 67/100, exp01 s0: 100/96, exp01 s1: 93/96, int00 s0: 100/100, int00 s1: 63/100, int01 s0: 100/96, int01 s1: 96/100, nov00 s0: 100/100, nov00 s1: 96/70, nov01 s0: 100/100, nov01 s1: 67/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 12 | 5 | 6 720 | 5 061–12 666 | 7 268 | expert 5 160 (4/4), intermediate 8 560 (4/4), novice 6 773 (4/4) |
| asks 15 % (`asks-15`) | 12 | 12 | 0 | 10 045 | 7 424–11 671 | 9 781 | expert 8 783 (4/4), intermediate 10 964 (4/4), novice 10 168 (4/4) |
| discard lowest 40 % (`beh-discard`) | 12 | 12 | 1 | 6 447 | 5 141–9 870 | 6 834 | expert 6 165 (4/4), intermediate 6 447 (4/4), novice 7 298 (4/4) |
| AQI (asks + discard) (`aqi-15`) | 12 | 12 | 0 | 9 182 | 7 857–14 340 | 9 926 | expert 8 182 (4/4), intermediate 10 152 (4/4), novice 10 264 (4/4) |
| perfect filter (`perfect-filter`) | 12 | 12 | 2 | 7 244 | 5 076–9 709 | 7 237 | expert 6 648 (4/4), intermediate 8 152 (4/4), novice 7 435 (4/4) |
| random requests (`random-15`) | 12 | 12 | 0 | 11 473 | 7 478–17 766 | 12 023 | expert 10 377 (4/4), intermediate 11 473 (4/4), novice 13 876 (4/4) |
| HIL-SERL (`hilserl`) | 12 | 12 | 0 | 8 169 | 7 109–12 677 | 8 873 | expert 8 314 (4/4), intermediate 7 746 (4/4), novice 8 499 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 10 / 1 | 0 / 0 | −2 514 | 0.012 | 0.019 | −2 258, p 0.021 (dropped exp01 s0: −5 332) | consistent: holds pair by pair and without the most extreme pair |
| discard lowest 40 % vs ensemble, keep everything | 12 | 5 / 3 / 4 | 0 / 0 | +433 | 0.727 | 0.461 | +38, p 1.000 (dropped nov00 s1: +4 785) | not distinguishable |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 1 / 11 / 0 | 0 / 0 | −2 659 | 0.006 | 0.005 | −2 407, p 0.012 (dropped nov01 s1: −5 428) | consistent: holds pair by pair and without the most extreme pair |
| perfect filter vs ensemble, keep everything | 12 | 3 / 4 / 5 | 0 / 0 | +30 | 1.000 | 0.812 | −240, p 0.688 (dropped int00 s0: +3 007) | not distinguishable |
| asks 15 % vs random requests | 12 | 8 / 1 / 3 | 0 / 0 | +2 242 | 0.039 | 0.012 | +1 798, p 0.070 (dropped nov00 s0: +7 126) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, keep everything vs HIL-SERL | 12 | 8 / 2 / 2 | 0 / 0 | +1 605 | 0.109 | 0.160 | +1 063, p 0.180 (dropped exp00 s1: +7 564) | suggestive, not significant |
| AQI (asks + discard) vs HIL-SERL | 12 | 2 / 8 / 2 | 0 / 0 | −1 054 | 0.109 | 0.322 | −510, p 0.180 (dropped int01 s0: −7 032) | suggestive, not significant |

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
| `asks-15_exp00_s0` | expert | 0 | 100 % | 100 % | `000010999` (6 000–13 725) | converged at 8 657 (mini-eval) | 8 657 | 8 658 | 28 % | 163 | 6 612 | 163 takeovers logged; 82 % requested; 33 % careless |
| `asks-15_exp00_s1` | expert | 1 | 100 % | 100 % | `001090999` (6 000–13 880) | converged at 8 909 (mini-eval) | 8 909 | 8 910 | 26 % | 147 | 6 837 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 147 takeovers logged; 83 % requested; 44 % careless |
| `asks-15_exp01_s0` | expert | 0 | 100 % | 100 % | `0103979999` (6 000–15 554) | converged at 10 393 (mini-eval) | 10 393 | 10 394 | 27 % | 190 | 6 376 | 190 takeovers logged; 87 % requested; 37 % careless |
| `asks-15_exp01_s1` | expert | 1 | 93 % | 100 % | `00108889` (6 000–12 402) | converged at 7 424 (mini-eval) | 7 424 | 7 425 | 31 % | 130 | 3 350 | 130 takeovers logged; 85 % requested; 42 % careless |
| `asks-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `0001059999` (6 000–16 846) | converged at 11 671 (mini-eval) | 11 671 | 11 672 | 23 % | 137 | 7 527 | 137 takeovers logged; 53 % requested; 45 % careless |
| `asks-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000798999` (6 000–16 397) | converged at 11 269 (mini-eval) | 11 269 | 11 270 | 22 % | 139 | 7 165 | 139 takeovers logged; 58 % requested; 43 % careless |
| `asks-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000699989` (6 000–15 567) | converged at 10 658 (mini-eval) | 10 658 | 10 659 | 22 % | 123 | 6 521 | 123 takeovers logged; 54 % requested; 39 % careless |
| `asks-15_int01_s1` | intermediate | 1 | 93 % | 100 % | `01001799` (6 000–12 604) | converged at 7 646 (mini-eval) | 7 646 | 7 647 | 26 % | 88 | 5 560 | 88 takeovers logged; 64 % requested; 22 % careless |
| `asks-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0000068999` (6 000–15 695) | converged at 10 640 (mini-eval) | 10 640 | 10 641 | 27 % | 106 | 8 604 | 106 takeovers logged; 46 % requested; 18 % careless |
| `asks-15_nov00_s1` | novice | 1 | 81 % | 100 % | `000006499` (6 000–14 370) | converged at 9 349 (mini-eval) | 9 349 | 9 350 | 23 % | 81 | 7 319 | 81 takeovers logged; 47 % requested; 52 % careless |
| `asks-15_nov01_s0` | novice | 0 | 67 % | 100 % | `0000000099` (6 000–15 818) | converged at 11 063 (mini-eval) | 11 063 | 11 064 | 21 % | 82 | 8 810 | best window and last checkpoint differ by 33 pp; 82 takeovers logged; 40 % requested; 29 % careless |
| `asks-15_nov01_s1` | novice | 1 | 81 % | 100 % | `000019499` (6 000–14 834) | converged at 9 697 (mini-eval) | 9 697 | 9 698 | 26 % | 108 | 5 691 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 108 takeovers logged; 45 % requested; 39 % careless |
| `beh-discard_exp00_s0` | expert | 0 | 89 % | 100 % | `011699` (6 000–10 194) | converged at 5 141 (mini-eval) | 5 141 | 5 142 | 55 % | 92 | 2 525 | 92 takeovers logged; 48 % careless; 29 dropped (55 % of them careless); by score_filter 29 |
| `beh-discard_exp00_s1` | expert | 1 | 100 % | 100 % | `0008999` (6 000–11 430) | converged at 6 317 (mini-eval) | 6 317 | 6 318 | 48 % | 105 | 4 314 | 105 takeovers logged; 40 % careless; 31 dropped (61 % of them careless); by score_filter 31 |
| `beh-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `0249999` (6 000–11 127) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 49 % | 100 | 4 009 | 100 takeovers logged; 27 % careless; 28 dropped (29 % of them careless); by score_filter 28 |
| `beh-discard_exp01_s1` | expert | 1 | 96 % | 100 % | `01199899` (6 000–12 120) | converged at 7 164 (mini-eval) | 7 164 | 7 165 | 46 % | 122 | 1 043 | 122 takeovers logged; 40 % careless; 40 dropped (52 % of them careless); by score_filter 40 |
| `beh-discard_int00_s0` | intermediate | 0 | 70 % | 100 % | `0001199` (6 000–11 327) | converged at 6 335 (mini-eval) | 6 335 | 6 336 | 42 % | 62 | 4 309 | 62 takeovers logged; 53 % careless; 20 dropped (60 % of them careless); by score_filter 20 |
| `beh-discard_int00_s1` | intermediate | 1 | 100 % | 100 % | `00099999` (6 000–12 817) | converged at 7 641 (mini-eval) | 7 641 | 7 642 | 35 % | 64 | 3 638 | 64 takeovers logged; 42 % careless; 22 dropped (68 % of them careless); by score_filter 22 |
| `beh-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `0007999` (6 000–11 634) | converged at 6 559 (mini-eval) | 6 559 | 6 560 | 35 % | 58 | 4 529 | 58 takeovers logged; 34 % careless; 14 dropped (71 % of them careless); by score_filter 14 |
| `beh-discard_int01_s1` | intermediate | 1 | 100 % | 100 % | `0009999` (6 000–11 172) | converged at 6 095 (mini-eval) | 6 095 | 6 096 | 38 % | 58 | 4 089 | 58 takeovers logged; 22 % careless; 16 dropped (38 % of them careless); by score_filter 16 |
| `beh-discard_nov00_s0` | novice | 0 | 100 % | 100 % | `0110999` (6 000–11 766) | converged at 6 716 (mini-eval) | 6 716 | 6 717 | 56 % | 73 | 4 687 | 73 takeovers logged; 15 % careless; 23 dropped (22 % of them careless); by score_filter 23 |
| `beh-discard_nov00_s1` | novice | 1 | 81 % | 100 % | `00014499` (6 000–12 800) | converged at 7 881 (mini-eval) | 7 881 | 7 882 | 56 % | 85 | 3 697 | 85 takeovers logged; 53 % careless; 31 dropped (58 % of them careless); by score_filter 31 |
| `beh-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `1319999999` (6 000–15 072) | converged at 9 870 (mini-eval) | 9 870 | 9 871 | 49 % | 91 | 3 704 | 91 takeovers logged; 33 % careless; 33 dropped (55 % of them careless); by score_filter 33 |
| `beh-discard_nov01_s1` | novice | 1 | 100 % | 100 % | `0005999` (6 000–11 253) | converged at 6 278 (mini-eval) | 6 278 | 6 279 | 55 % | 63 | 4 187 | 63 takeovers logged; 30 % careless; 17 dropped (47 % of them careless); by score_filter 17 |
| `aqi-15_exp00_s0` | expert | 0 | 100 % | 100 % | `000089999` (6 000–13 087) | converged at 7 985 (mini-eval) | 7 985 | 7 986 | 28 % | 140 | 5 985 | 140 takeovers logged; 82 % requested; 39 % careless; 49 dropped (35 % of them careless); by score_filter 49 |
| `aqi-15_exp00_s1` | expert | 1 | 67 % | 100 % | `000009099` (6 000–13 319) | converged at 8 378 (mini-eval) | 8 378 | 8 379 | 30 % | 149 | 6 278 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 149 takeovers logged; 90 % requested; 43 % careless; 57 dropped (49 % of them careless); by score_filter 57 |
| `aqi-15_exp01_s0` | expert | 0 | 100 % | 100 % | `001147999` (6 000–13 479) | converged at 8 670 (mini-eval) | 8 670 | 8 671 | 27 % | 133 | 6 415 | 133 takeovers logged; 82 % requested; 30 % careless; 37 dropped (35 % of them careless); by score_filter 37 |
| `aqi-15_exp01_s1` | expert | 1 | 93 % | 100 % | `00052799` (6 000–12 885) | converged at 7 857 (mini-eval) | 7 857 | 7 858 | 26 % | 121 | 5 821 | 121 takeovers logged; 87 % requested; 40 % careless; 38 dropped (42 % of them careless); by score_filter 38 |
| `aqi-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `0001308999` (6 000–16 450) | converged at 11 314 (mini-eval) | 11 314 | 11 315 | 24 % | 144 | 9 309 | 144 takeovers logged; 58 % requested; 42 % careless; 40 dropped (48 % of them careless); by score_filter 40 |
| `aqi-15_int00_s1` | intermediate | 1 | 63 % | 100 % | `000000089` (6 000–13 755) | converged at 8 989 (mini-eval) | 8 989 | 8 990 | 25 % | 100 | 6 929 | best window and last checkpoint differ by 37 pp; 100 takeovers logged; 69 % requested; 37 % careless; 25 dropped (52 % of them careless); by score_filter 25 |
| `aqi-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `000018099999` (6 000–19 599) | converged at 14 340 (mini-eval) | 14 340 | 14 341 | 22 % | 169 | 8 053 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 169 takeovers logged; 63 % requested; 30 % careless; 54 dropped (46 % of them careless); by score_filter 54 |
| `aqi-15_int01_s1` | intermediate | 1 | 96 % | 100 % | `003900899` (6 000–13 860) | converged at 8 769 (mini-eval) | 8 769 | 8 770 | 28 % | 103 | 6 762 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 103 takeovers logged; 64 % requested; 32 % careless; 38 dropped (39 % of them careless); by score_filter 38 |
| `aqi-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0000109999` (6 000–15 484) | converged at 10 453 (mini-eval) | 10 453 | 10 454 | 21 % | 102 | 4 105 | 102 takeovers logged; 59 % requested; 18 % careless; 34 dropped (26 % of them careless); by score_filter 34 |
| `aqi-15_nov00_s1` | novice | 1 | 96 % | 100 % | `0002209899` (6 000–15 060) | converged at 10 074 (mini-eval) | 10 074 | 10 075 | 23 % | 101 | 5 997 | 101 takeovers logged; 50 % requested; 56 % careless; 30 dropped (63 % of them careless); by score_filter 30 |
| `aqi-15_nov01_s0` | novice | 0 | 100 % | 100 % | `010589999` (6 000–14 500) | converged at 9 374 (mini-eval) | 9 374 | 9 375 | 24 % | 80 | 3 210 | 80 takeovers logged; 41 % requested; 30 % careless; 19 dropped (63 % of them careless); by score_filter 19 |
| `aqi-15_nov01_s1` | novice | 1 | 67 % | 100 % | `00000240099` (6 000–17 735) | converged at 12 913 (mini-eval) | 12 913 | 12 914 | 21 % | 111 | 10 838 | best window and last checkpoint differ by 33 pp; 111 takeovers logged; 48 % requested; 38 % careless; 37 dropped (57 % of them careless); by score_filter 37 |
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
| `random-15_exp00_s0` | expert | 0 | 56 % | 67 % | `00002546` (6 000–12 468) | converged at 7 478 (mini-eval) | 7 478 | 7 479 | 27 % | 151 | 5 457 | 151 takeovers logged; 93 % requested; 36 % careless |
| `random-15_exp00_s1` | expert | 1 | 100 % | 100 % | `000209999` (6 000–14 644) | converged at 9 750 (mini-eval) | 9 750 | 9 751 | 28 % | 216 | 5 577 | 216 takeovers logged; 94 % requested; 49 % careless |
| `random-15_exp01_s0` | expert | 0 | 100 % | 100 % | `00010109999` (6 000–17 085) | converged at 12 281 (mini-eval) | 12 281 | 12 282 | 29 % | 272 | 10 034 | 272 takeovers logged; 94 % requested; 41 % careless |
| `random-15_exp01_s1` | expert | 1 | 100 % | 100 % | `0033999999` (6 000–16 193) | converged at 11 004 (mini-eval) | 11 004 | 11 005 | 28 % | 247 | 4 752 | 247 takeovers logged; 92 % requested; 40 % careless |
| `random-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000004999` (6 000–16 136) | converged at 11 048 (mini-eval) | 11 048 | 11 049 | 24 % | 189 | 9 049 | 189 takeovers logged; 60 % requested; 39 % careless |
| `random-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `00000999999` (6 000–17 030) | converged at 11 870 (mini-eval) | 11 870 | 11 871 | 22 % | 183 | 7 820 | 183 takeovers logged; 57 % requested; 40 % careless |
| `random-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `00000040999` (6 000–18 940) | converged at 13 844 (mini-eval) | 13 844 | 13 845 | 22 % | 228 | 9 762 | 228 takeovers logged; 70 % requested; 33 % careless |
| `random-15_int01_s1` | intermediate | 1 | 96 % | 100 % | `0000009989` (6 000–16 178) | converged at 11 076 (mini-eval) | 11 076 | 11 077 | 22 % | 177 | 9 053 | 177 takeovers logged; 66 % requested; 34 % careless |
| `random-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0010030217999` (6 000–22 913) | converged at 17 766 (mini-eval) | 17 766 | 17 767 | 24 % | 260 | 13 741 | 260 takeovers logged; 46 % requested; 30 % careless |
| `random-15_nov00_s1` | novice | 1 | 96 % | 100 % | `0000006899` (6 000–15 466) | converged at 10 409 (mini-eval) | 10 409 | 10 410 | 27 % | 166 | 8 401 | 166 takeovers logged; 43 % requested; 54 % careless |
| `random-15_nov01_s0` | novice | 0 | 81 % | 89 % | `00203202778` (6 000–18 050) | converged at 13 225 (mini-eval) | 13 225 | 13 226 | 29 % | 195 | 4 992 | 195 takeovers logged; 37 % requested; 30 % careless |
| `random-15_nov01_s1` | novice | 1 | 100 % | 100 % | `000070999999` (6 000–19 748) | converged at 14 528 (mini-eval) | 14 528 | 14 529 | 26 % | 187 | 8 307 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 187 takeovers logged; 43 % requested; 35 % careless |
| `hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `00699999` (2 000–8 060) | converged at 7 929 (mini-eval) | 7 929 | 7 930 | 38 % | 114 | 3 874 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `0079999999` (2 000–12 724) | converged at 12 677 (mini-eval) | 12 677 | 12 678 | 45 % | 196 | 4 477 |  |
| `hilserl_exp01_s0` | expert | 0 | 96 % | 100 % | `02199899` (1 000–7 150) | converged at 7 319 (mini-eval) | 7 319 | 7 320 | 59 % | 154 | 1 830 |  |
| `hilserl_exp01_s1` | expert | 1 | 96 % | 100 % | `00030899` (2 000–8 791) | converged at 8 699 (mini-eval) | 8 699 | 8 700 | 40 % | 141 | 6 687 |  |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `12009999` (2 000–8 151) | converged at 8 183 (mini-eval) | 8 183 | 8 184 | 44 % | 90 | 6 142 |  |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000189999` (2 000–12 350) | converged at 12 136 (mini-eval) | 12 136 | 12 137 | 33 % | 110 | 8 075 |  |
| `hilserl_int01_s0` | intermediate | 0 | 96 % | 100 % | `00009989` (1 000–7 362) | converged at 7 308 (mini-eval) | 7 308 | 7 309 | 58 % | 98 | 5 301 |  |
| `hilserl_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (1 000–7 178) | converged at 7 109 (mini-eval) | 7 109 | 7 110 | 39 % | 73 | 3 090 |  |
| `hilserl_nov00_s0` | novice | 0 | 100 % | 100 % | `00009999` (1 000–7 880) | converged at 7 832 (mini-eval) | 7 832 | 7 833 | 53 % | 81 | 5 779 |  |
| `hilserl_nov00_s1` | novice | 1 | 70 % | 100 % | `00000199` (2 000–8 893) | converged at 8 843 (mini-eval) | 8 843 | 8 844 | 60 % | 99 | 6 839 |  |
| `hilserl_nov01_s0` | novice | 0 | 100 % | 100 % | `00889999` (2 000–8 240) | converged at 8 155 (mini-eval) | 8 155 | 8 156 | 47 % | 80 | 4 000 |  |
| `hilserl_nov01_s1` | novice | 1 | 100 % | 100 % | `015696999` (2 000–10 393) | converged at 10 281 (mini-eval) | 10 281 | 10 282 | 55 % | 118 | 6 064 |  |

<!-- RUNS:FH END -->

<!-- RUNS:FS START -->
### Every run: Final study, standard campaign (6 demonstrations): asking x grading

*84 runs, 84 with a ruler result; second machine, revised platform; 2 experts, 2 intermediates, 2 novices (s = 0.3), every operator careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Final study, standard campaign: asking](figures/curves/FS-a.png)

*Final study, standard campaign: asking (second machine, revised platform; runs per line: HIL-SERL 11, ensemble, keep everything 12, asks 15 % 12, random requests 11). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Final study, standard campaign: grading and AQI](figures/curves/FS-b.png)

*Final study, standard campaign: grading and AQI (second machine, revised platform; runs per line: HIL-SERL 11, ensemble, keep everything 12, discard lowest 40 % 12, perfect filter 12, AQI (asks + discard) 12). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); aqi-15, asks-15, beh-discard, keepall, perfect-filter, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 9 (range 6–16) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| asks 15 % (`asks-15`) | 12 | 95 % | 63 %–100 % | 97 % | 4 % | 25 % | 6 347 |
| discard lowest 40 % (`beh-discard`) | 12 | 94 % | 67 %–100 % | 100 % | 4 % | 46 % | 4 253 |
| AQI (asks + discard) (`aqi-15`) | 12 | 96 % | 67 %–100 % | 100 % | 0 % | 27 % | 6 246 |
| perfect filter (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |
| random requests (`random-15`) | 12 | 89 % | 0 %–100 % | 92 % | 2 % | 25 % | 8 199 |
| HIL-SERL (`hilserl`) | 12 | 90 % | 0 %–100 % | 89 % | 0 % | 40 % | 6 530 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 3 / 8 | -0.6 pp | 0.625 | 0.875 | -4.7 pp (dropped nov01 s0: +44.4 pp) | no difference: under 3 pp on average |
| discard lowest 40 % vs ensemble, keep everything | 12 | 1 / 5 / 6 | -1.5 pp | 0.219 | 0.406 | -5.7 pp (dropped nov01 s0: +44.4 pp) | no difference: under 3 pp on average |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 2 / 3 / 7 | -0.3 pp | 1.000 | 0.875 | -4.4 pp (dropped nov01 s0: +44.4 pp) | no difference: under 3 pp on average |
| perfect filter vs ensemble, keep everything | 12 | 1 / 4 / 7 | -3.4 pp | 0.375 | 0.625 | -7.7 pp (dropped nov01 s0: +44.4 pp) | within noise: smaller than the seed-to-seed spread |
| asks 15 % vs random requests | 11 | 1 / 3 / 7 | -1.7 pp | 0.625 | 0.375 | -0.7 pp (dropped exp00 s0: -11.1 pp) | no difference: under 3 pp on average |
| ensemble, keep everything vs HIL-SERL | 11 | 3 / 2 / 6 | -2.4 pp | 1.000 | 0.875 | +1.9 pp (dropped nov01 s0: -44.4 pp) | no difference: under 3 pp on average |
| AQI (asks + discard) vs HIL-SERL | 11 | 2 / 2 / 7 | -2.7 pp | 1.000 | 1.000 | +0.4 pp (dropped exp01 s1: -33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 3 / 9 / 0 | −1 968 | 0.146 |
| discard lowest 40 % vs ensemble, keep everything | 12 | 5 / 7 / 0 | −134 | 0.774 |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 2 / 10 / 0 | −2 124 | 0.039 |
| perfect filter vs ensemble, keep everything | 12 | 5 / 7 / 0 | −259 | 0.774 |
| asks 15 % vs random requests | 11 | 8 / 3 / 0 | +2 716 | 0.227 |
| ensemble, keep everything vs HIL-SERL | 11 | 8 / 3 / 0 | +2 252 | 0.227 |
| AQI (asks + discard) vs HIL-SERL | 11 | 6 / 5 / 0 | −87 | 1.000 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| asks 15 % vs ensemble, keep everything | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 63/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 100/56, nov01 s1: 93/96 |
| discard lowest 40 % vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 96/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 67/100, int00 s1: 93/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 89/100, nov00 s1: 93/100, nov01 s0: 100/56, nov01 s1: 96/96 |
| AQI (asks + discard) vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 67/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 85/100, int01 s1: 96/100, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 100/56, nov01 s1: 100/96 |
| perfect filter vs ensemble, keep everything | exp00 s0: 78/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 93/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 67/100, nov01 s0: 100/56, nov01 s1: 74/96 |
| asks 15 % vs random requests | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 63/70, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/96, nov01 s0: 100/100, nov01 s1: 93/96 |
| ensemble, keep everything vs HIL-SERL | exp00 s0: 100/96, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/89, int01 s1: 100/93, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 56/100, nov01 s1: 96/100 |
| AQI (asks + discard) vs HIL-SERL | exp00 s0: 100/96, exp01 s0: 100/100, exp01 s1: 67/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 85/89, int01 s1: 96/93, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 100/100, nov01 s1: 100/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 2 diverged (NaN).

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| asks 15 % (`asks-15`) | 12 | 12 | 0 | 9 575 | 7 646–11 856 | 9 795 | expert 9 237 (4/4), intermediate 10 448 (4/4), novice 10 250 (4/4) |
| discard lowest 40 % (`beh-discard`) | 12 | 12 | 1 | 7 614 | 5 045–9 336 | 7 477 | expert 6 916 (4/4), intermediate 6 850 (4/4), novice 8 362 (4/4) |
| AQI (asks + discard) (`aqi-15`) | 12 | 12 | 0 | 8 772 | 7 535–10 893 | 8 855 | expert 8 576 (4/4), intermediate 8 772 (4/4), novice 8 824 (4/4) |
| perfect filter (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |
| random requests (`random-15`) | 11 | 11 | 0 | 11 118 | 8 780–13 918 | 11 073 | expert 9 787 (4/4), intermediate 11 910 (4/4), novice 11 118 (3/3) |
| HIL-SERL (`hilserl`) | 11 | 11 | 0 | 10 409 | 7 288–20 040 | 10 961 | expert 8 089 (3/3), intermediate 9 976 (4/4), novice 11 424 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 9 / 2 | 0 / 0 | −2 320 | 0.021 | 0.004 | −2 047, p 0.039 (dropped int00 s1: −5 313) | consistent: holds pair by pair and without the most extreme pair |
| discard lowest 40 % vs ensemble, keep everything | 12 | 3 / 3 / 6 | 0 / 0 | −2 | 1.000 | 0.844 | +235, p 1.000 (dropped nov01 s0: −2 605) | not distinguishable |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 1 / 6 / 5 | 0 / 0 | −1 380 | 0.125 | 0.047 | −1 056, p 0.219 (dropped nov01 s0: −4 946) | suggestive, not significant |
| perfect filter vs ensemble, keep everything | 12 | 5 / 2 / 5 | 0 / 0 | +484 | 0.453 | 0.469 | +843, p 0.219 (dropped int00 s1: −3 458) | not distinguishable |
| asks 15 % vs random requests | 11 | 7 / 0 / 4 | 0 / 0 | +1 447 | 0.016 | 0.016 | +1 107, p 0.031 (dropped nov01 s1: +4 847) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, keep everything vs HIL-SERL | 11 | 8 / 1 / 2 | 0 / 0 | +3 465 | 0.039 | 0.008 | +2 409, p 0.070 (dropped int00 s1: +14 027) | consistent: holds pair by pair and without the most extreme pair |
| AQI (asks + discard) vs HIL-SERL | 11 | 6 / 1 / 4 | 0 / 0 | +2 154 | 0.125 | 0.078 | +1 279, p 0.219 (dropped int00 s1: +10 912) | suggestive, not significant |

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
| `asks-15_exp00_s0` | expert | 0 | 89 % | 100 % | `00012969` (6 000–12 423) | converged at 7 646 (mini-eval) | 7 646 | 7 647 | 27 % | 118 | 5 606 | 118 takeovers logged; 86 % requested; 37 % careless |
| `asks-15_exp00_s1` | expert | 1 | 100 % | 100 % | `001109999` (6 000–14 683) | converged at 9 600 (mini-eval) | 9 600 | 9 601 | 30 % | 180 | 7 574 | 180 takeovers logged; 83 % requested; 44 % careless |
| `asks-15_exp01_s0` | expert | 0 | 100 % | 100 % | `002139999` (6 000–14 408) | converged at 9 581 (mini-eval) | 9 581 | 9 582 | 25 % | 153 | 5 286 | 153 takeovers logged; 84 % requested; 35 % careless |
| `asks-15_exp01_s1` | expert | 1 | 100 % | 100 % | `000119999` (6 000–13 994) | converged at 8 893 (mini-eval) | 8 893 | 8 894 | 33 % | 175 | 6 876 | 175 takeovers logged; 78 % requested; 37 % careless |
| `asks-15_int00_s0` | intermediate | 0 | 63 % | 78 % | `000005287` (6 000–14 561) | converged at 9 569 (mini-eval) | 9 569 | 9 570 | 20 % | 96 | 7 546 | 96 takeovers logged; 57 % requested; 44 % careless |
| `asks-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000199989` (6 000–16 480) | converged at 11 326 (mini-eval) | 11 326 | 11 327 | 27 % | 156 | 2 140 | 156 takeovers logged; 51 % requested; 38 % careless |
| `asks-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `00001999` (6 000–12 880) | converged at 7 837 (mini-eval) | 7 837 | 7 838 | 24 % | 78 | 5 819 | 78 takeovers logged; 59 % requested; 36 % careless |
| `asks-15_int01_s1` | intermediate | 1 | 100 % | 100 % | `00410799999` (6 000–17 141) | converged at 11 856 (mini-eval) | 11 856 | 11 857 | 22 % | 146 | 7 842 | 146 takeovers logged; 47 % requested; 33 % careless |
| `asks-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0000188999` (6 000–16 222) | converged at 11 098 (mini-eval) | 11 098 | 11 099 | 25 % | 112 | 7 055 | 112 takeovers logged; 45 % requested; 18 % careless |
| `asks-15_nov00_s1` | novice | 1 | 100 % | 100 % | `0000084999` (6 000–16 797) | converged at 11 656 (mini-eval) | 11 656 | 11 657 | 23 % | 122 | 7 635 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 122 takeovers logged; 46 % requested; 61 % careless |
| `asks-15_nov01_s0` | novice | 0 | 100 % | 100 % | `003287999` (6 000–14 470) | converged at 9 403 (mini-eval) | 9 403 | 9 404 | 23 % | 86 | 2 977 | 86 takeovers logged; 49 % requested; 29 % careless |
| `asks-15_nov01_s1` | novice | 1 | 93 % | 89 % | `000308988` (6 000–14 113) | converged at 9 071 (mini-eval) | 9 071 | 9 072 | 24 % | 75 | 4 972 | 75 takeovers logged; 43 % requested; 41 % careless |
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
| `aqi-15_exp00_s0` | expert | 0 | 100 % | 100 % | `0000060999` (6 000–15 233) | converged at 10 203 (mini-eval) | 10 203 | 10 204 | 26 % | 152 | 8 181 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 152 takeovers logged; 88 % requested; 36 % careless; 43 dropped (37 % of them careless); by score_filter 43 |
| `aqi-15_exp00_s1` | expert | 1 | 100 % | 100 % | `001199999` (6 000–14 520) | converged at 9 389 (mini-eval) | 9 389 | 9 390 | 30 % | 167 | 2 734 | 167 takeovers logged; 92 % requested; 42 % careless; 60 dropped (45 % of them careless); by score_filter 60 |
| `aqi-15_exp01_s0` | expert | 0 | 100 % | 100 % | `00000999` (6 000–12 547) | converged at 7 762 (mini-eval) | 7 762 | 7 763 | 28 % | 120 | 5 741 | 120 takeovers logged; 92 % requested; 30 % careless; 39 dropped (28 % of them careless); by score_filter 39 |
| `aqi-15_exp01_s1` | expert | 1 | 67 % | 100 % | `00313099` (6 000–12 542) | converged at 7 535 (mini-eval) | 7 535 | 7 536 | 29 % | 137 | 5 480 | best window and last checkpoint differ by 33 pp; 137 takeovers logged; 88 % requested; 40 % careless; 42 dropped (60 % of them careless); by score_filter 42 |
| `aqi-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `000007999` (6 000–13 116) | converged at 8 034 (mini-eval) | 8 034 | 8 035 | 28 % | 106 | 6 029 | 106 takeovers logged; 58 % requested; 40 % careless; 27 dropped (37 % of them careless); by score_filter 27 |
| `aqi-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `000069999` (6 000–14 146) | converged at 9 128 (mini-eval) | 9 128 | 9 129 | 26 % | 114 | 7 125 | 114 takeovers logged; 60 % requested; 37 % careless; 37 dropped (41 % of them careless); by score_filter 37 |
| `aqi-15_int01_s0` | intermediate | 0 | 85 % | 100 % | `000100689` (6 000–13 429) | converged at 8 471 (mini-eval) | 8 471 | 8 472 | 22 % | 85 | 6 413 | 85 takeovers logged; 58 % requested; 36 % careless; 24 dropped (42 % of them careless); by score_filter 24 |
| `aqi-15_int01_s1` | intermediate | 1 | 96 % | 100 % | `000008989` (6 000–13 887) | converged at 9 072 (mini-eval) | 9 072 | 9 073 | 26 % | 111 | 6 914 | 111 takeovers logged; 62 % requested; 32 % careless; 40 dropped (38 % of them careless); by score_filter 40 |
| `aqi-15_nov00_s0` | novice | 0 | 100 % | 100 % | `000136999` (6 000–14 475) | converged at 9 426 (mini-eval) | 9 426 | 9 427 | 25 % | 93 | 7 416 | 93 takeovers logged; 56 % requested; 15 % careless; 28 dropped (29 % of them careless); by score_filter 28 |
| `aqi-15_nov00_s1` | novice | 1 | 100 % | 100 % | `000109999` (6 000–13 283) | converged at 8 221 (mini-eval) | 8 221 | 8 222 | 27 % | 82 | 4 209 | 82 takeovers logged; 50 % requested; 51 % careless; 31 dropped (52 % of them careless); by score_filter 31 |
| `aqi-15_nov01_s0` | novice | 0 | 100 % | 100 % | `0100989999` (6 000–16 027) | converged at 10 893 (mini-eval) | 10 893 | 10 894 | 25 % | 107 | 6 888 | 107 takeovers logged; 44 % requested; 36 % careless; 37 dropped (38 % of them careless); by score_filter 37 |
| `aqi-15_nov01_s1` | novice | 1 | 100 % | 100 % | `000007999` (6 000–13 134) | converged at 8 124 (mini-eval) | 8 124 | 8 125 | 28 % | 90 | 6 080 | 90 takeovers logged; 47 % requested; 46 % careless; 30 dropped (57 % of them careless); by score_filter 30 |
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
| `random-15_exp00_s0` | expert | 0 | 100 % | 100 % | `0000199999` (6 000–16 679) | converged at 11 434 (mini-eval) | 11 434 | 11 435 | 28 % | 260 | 7 407 | 260 takeovers logged; 91 % requested; 22 % careless |
| `random-15_exp00_s1` | expert | 1 | 100 % | 100 % | `000000999` (6 000–13 852) | converged at 8 780 (mini-eval) | 8 780 | 8 781 | 27 % | 192 | 6 759 | 192 takeovers logged; 89 % requested; 45 % careless |
| `random-15_exp01_s0` | expert | 0 | 100 % | 100 % | `010009999` (6 000–14 426) | converged at 9 374 (mini-eval) | 9 374 | 9 375 | 29 % | 201 | 7 348 | 201 takeovers logged; 95 % requested; 38 % careless |
| `random-15_exp01_s1` | expert | 1 | 100 % | 100 % | `0000007999` (6 000–15 336) | converged at 10 200 (mini-eval) | 10 200 | 10 201 | 27 % | 219 | 8 199 | 219 takeovers logged; 92 % requested; 42 % careless |
| `random-15_int00_s0` | intermediate | 0 | 70 % | 100 % | `00001111199` (6 000–17 380) | converged at 12 277 (mini-eval) | 12 277 | 12 278 | 22 % | 183 | 10 273 | 183 takeovers logged; 65 % requested; 40 % careless |
| `random-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `00000004999` (6 000–17 496) | converged at 12 421 (mini-eval) | 12 421 | 12 422 | 24 % | 211 | 10 374 | 211 takeovers logged; 56 % requested; 42 % careless |
| `random-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000003999` (6 000–15 570) | converged at 10 462 (mini-eval) | 10 462 | 10 463 | 22 % | 170 | 8 455 | 170 takeovers logged; 62 % requested; 29 % careless |
| `random-15_int01_s1` | intermediate | 1 | 100 % | 100 % | `0000699999` (6 000–16 775) | converged at 11 542 (mini-eval) | 11 542 | 11 543 | 22 % | 195 | 7 535 | 195 takeovers logged; 67 % requested; 34 % careless |
| `random-15_nov00_s0` | novice | 0 | 96 % | 100 % | `0000433899` (6 000–15 250) | converged at 10 274 (mini-eval) | 10 274 | 10 275 | 27 % | 150 | 6 184 | 150 takeovers logged; 53 % requested; 29 % careless |
| `random-15_nov00_s1` | novice | 1 | 0 % | 0 % | `00000000000000` (6 000–34 888) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 768 | 24 % | 437 | – | never solved a ruler pose; no success without help in training; 437 takeovers logged; 45 % requested; 38 % careless |
| `random-15_nov01_s0` | novice | 0 | 100 % | 100 % | `0000046999` (6 000–16 219) | converged at 11 118 (mini-eval) | 11 118 | 11 119 | 26 % | 147 | 9 117 | 147 takeovers logged; 50 % requested; 35 % careless |
| `random-15_nov01_s1` | novice | 1 | 96 % | 100 % | `000000128989` (6 000–19 012) | converged at 13 918 (mini-eval) | 13 918 | 13 919 | 28 % | 185 | 11 919 | 185 takeovers logged; 47 % requested; 36 % careless |
| `hilserl_exp00_s0` | expert | 0 | 96 % | 89 % | `02044998` (2 000–8 151) | converged at 8 089 (mini-eval) | 8 089 | 8 090 | 43 % | 123 | 6 061 |  |
| `hilserl_exp00_s1` | expert | 1 | 0 % | 0 % | `0000000000000000` (2 000–29 977) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 875 | 4 % | 70 | – | never solved a ruler pose; no success without help in training |
| `hilserl_exp01_s0` | expert | 0 | 100 % | 100 % | `00279999` (1 000–7 410) | converged at 7 288 (mini-eval) | 7 288 | 7 289 | 52 % | 139 | 1 736 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 100 % | `006099999` (2 000–10 596) | converged at 10 409 (mini-eval) | 10 409 | 10 410 | 34 % | 128 | 6 381 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `020999999` (2 000–9 197) | converged at 9 081 (mini-eval) | 9 081 | 9 082 | 37 % | 77 | 4 852 |  |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `00000000006999` (2 000–19 918) | converged at 20 040 (mini-eval) | 20 040 | 20 041 | 41 % | 224 | 7 484 |  |
| `hilserl_int01_s0` | intermediate | 0 | 89 % | 100 % | `000019699` (2 000–9 347) | converged at 9 412 (mini-eval) | 9 412 | 9 413 | 41 % | 92 | 7 285 |  |
| `hilserl_int01_s1` | intermediate | 1 | 93 % | 100 % | `000069799` (2 000–10 676) | converged at 10 540 (mini-eval) | 10 540 | 10 541 | 44 % | 110 | 6 530 |  |
| `hilserl_nov00_s0` | novice | 0 | 100 % | 100 % | `000039999` (2 000–9 851) | converged at 9 864 (mini-eval) | 9 864 | 9 865 | 49 % | 101 | 3 563 |  |
| `hilserl_nov00_s1` | novice | 1 | 100 % | 100 % | `0065598999` (2 000–11 827) | converged at 11 683 (mini-eval) | 11 683 | 11 684 | 43 % | 108 | 7 631 |  |
| `hilserl_nov01_s0` | novice | 0 | 100 % | 78 % | `0004989997` (2 000–11 168) | converged at 11 164 (mini-eval) | 11 164 | 11 165 | 47 % | 98 | 7 082 |  |
| `hilserl_nov01_s1` | novice | 1 | 100 % | 100 % | `0000002999` (2 000–12 821) | converged at 12 997 (mini-eval) | 12 997 | 12 998 | 47 % | 117 | 10 908 |  |

<!-- RUNS:FS END -->
