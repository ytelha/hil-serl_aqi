# Phase 4 results: the temperature limit, the operator-time controller, learning without imitation and the critic ensemble

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Phase 4: temperature limit, operator-time controller, learning without imitation, critic ensemble:** 300 runs, all with a result. AULC differences that hold pair by pair and without the most extreme pair: controlled asking vs controlled random requests (+16.5 pp, 11/0/1); AQI with imitation (limit) vs ensemble, keep everything (+10.2 pp, 10/1/1); AQI with imitation (limit) vs AQI without imitation (+13.3 pp, 11/1/0); ensemble, keep everything vs HIL-SERL, UTD 2 (+8.9 pp, 10/2/0); controlled asking, mask 0.7 vs controlled random requests (+18.9 pp, 12/0/0). Driven by a single pair (shrinks or reverses without it): no imitation: perfect filter vs ensemble, keep everything (-4.6 pp, 4/7/1). The other 21 AULC comparisons: within noise or no difference. Speed differences with sign test p < 0.05: imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit: first success without help sooner in 10 of 12 pairs (p 0.039); controlled asking vs controlled random requests: first success without help sooner in 12 of 12 pairs (p < 0.001); AQI with imitation (limit) vs ensemble, keep everything: first success without help sooner in 11 of 12 pairs (p 0.006); AQI with imitation (limit) vs AQI without imitation: first success without help sooner in 12 of 12 pairs (p < 0.001); ensemble, UTD 20 vs ensemble, keep everything: first success without help later in 10 of 12 pairs (p 0.039); ensemble, keep everything vs HIL-SERL, UTD 2: first success without help sooner in 10 of 12 pairs (p 0.039); ensemble, no mask vs ensemble, keep everything: first success without help later in 11 of 12 pairs (p 0.006); controlled asking, mask 0.7 vs controlled random requests: first success without help sooner in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 300 of 300 valid runs converged; imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit sooner in 8 of 12 pairs (p 0.039); controlled asking vs controlled random requests sooner in 10 of 12 pairs (p 0.002); AQI with imitation (limit) vs ensemble, keep everything sooner in 9 of 12 pairs (p 0.004); AQI without imitation vs ensemble, keep everything later in 7 of 12 pairs (p 0.016); AQI with imitation (limit) vs AQI without imitation sooner in 11 of 12 pairs (p < 0.001); ensemble, UTD 20 vs HIL-SERL, UTD 20 later in 9 of 12 pairs (p 0.021); ensemble, UTD 20 vs ensemble, keep everything later in 9 of 12 pairs (p 0.021); ensemble, keep everything vs HIL-SERL, UTD 2 sooner in 8 of 12 pairs (p 0.039); controlled asking, mask 0.7 vs controlled random requests sooner in 11 of 12 pairs (p < 0.001); 18 of 27 comparisons show no clear difference. *Budget and measurement:* fixed budget of 20 000 env steps for every run; ruler 9 trials per checkpoint, every 2 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
> - **Phase 4, smoke test of the new code paths:** 8 runs, all with a result. Ruler by tier: intermediate 19 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 1 of 8 valid runs converged; median by tier: intermediate > 6 000. *Budget and measurement:* fixed budget of 6 000 env steps for every run; ruler 9 trials per checkpoint, every 2 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Phase 4, imitation with the temperature limit: grading](figures/curves/P4-b.png)

*Phase 4, imitation with the temperature limit: grading (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation. Temperature: geometric mean and spread on a log axis.*

![Phase 4: asking and random requests at the same operator time](figures/curves/P4-a.png)

*Phase 4: asking and random requests at the same operator time (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: AQI with and without imitation](figures/curves/P4-c.png)

*Phase 4: AQI with and without imitation (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: two critics and the ensemble at 2 and 20 critic updates per step (REDQ)](figures/curves/P4-i.png)

*Phase 4: two critics and the ensemble at 2 and 20 critic updates per step (REDQ) (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*
<!-- RUNS-SUMMARY END -->

*Analysed 2026-12-20; every arm scored with sampled actions on 2026-12-21 (§ 4, "Every arm with sampled actions").
Specification (fixed before the runs):
[`../extension_phase4.md`](../extension_phase4.md). Data: `results/second_machine/2026-12_phase4/` (read its
`READ_FIRST.md` first; original archive and SHA-256 in `results/_received/`) and
`results/second_machine/2026-12_phase4_sampled_all/`. Independent checks:
`results/analysis/scripts/phase4_full_analysis.py` and `sampled_all_check.py`.*

## In short

Phase 4 ran unattended on the second machine from 7 Dec 20:02 to 20 Dec 02:17 (308 runs: 8 smoke-test runs and 300
main runs, about 12.3 days). **All 300 main runs are valid.** *AULC* is the mean ruler (evaluation) success over the
ten checkpoints of the 20 000-step budget. Differences are paired by operator and seed (12 pairs, given as
better/worse/same), with Holm-corrected p within each question, as fixed before the runs.

1. **The temperature limit works.** The limit holds SAC's temperature at or below 0.01 in the imitation arms. The
   share of late training episodes that the robot solves alone rose from 1.4 to **29.9 %** (imitate all) and from 3.3
   to **43.4 %** (graded imitation), in 12 of 12 pairs each (Holm p 0.002). With sampled actions, as in training, the
   finished policies of all 25 arms now succeed: the five imitation arms keep **80–100 %** of training's starts (phase
   3: 88–100 % fell to 10–26 %), the 20 arms without imitation 99–100 %. No arm drops by the rule fixed in advance; the
   random discard loses the most (−11.1 points, § 4). The ruler's result did not change (+3.3 and −1.4 points, not
   significant).
2. **Even so, the operator still helps in most late episodes when the robot imitates.** The imitation policies are
   slow. They need 33–41 steps for an insertion that the policies without imitation make in 10. Without an operator,
   on training's starts, they need 30–63 steps with the most likely action against 9–12 (§ 4). The geometric
   operator steps in on slow or drifting motion in 57–73 % of late episodes (corridor, hover and off-bore triggers;
   73 % is the random discard). When they act alone, imitate-all and graded imitation succeed in 97–100 % of the episodes.
3. **Asking's timing beats chance at the same operator time.** For the first time, asking and random requests used
   the same operator time: 25.9 and 25.6 % of the steps, set by the new controller. Asking learned faster:
   **+16.5 AULC points, 11 of 12 pairs better and none worse (Holm p 0.002)**. Asking spends a little more of that
   time early (330 more operator steps in the first 6 000, 12 of 12 pairs). Allowing for that leaves about 14 points
   (§ 5).
4. **Asking saves operator time.** Against the operator deciding alone (the ensemble that keeps everything),
   controlled asking used **37 % fewer operator steps** (−2 982, 12 of 12, Holm p 0.001) with the same AULC (+0.6,
   95 % CI −3.6 to +5.9).
5. **The full method saves operator time and learns faster.** The full method is AQI with imitation, the limit and
   the controller. Against the operator deciding alone it needed **37 % fewer operator steps** (−3 038, 12 of 12) and
   reached **+10.2 AULC** (10/1/1, Holm p 0.027). Against HIL-SERL it reached **+19.1 AULC** (12/0/0) with 39 % fewer
   operator steps. Against graded imitation without asking it was as fast (−2.0, not significant) and needed 2 358
   fewer operator steps (12 of 12).
6. **With the limit, grading has no significant effect on AULC.** Discarding the lowest-scored 40 % of corrections
   gave +4.9 points over imitating all and +6.1 over dropping a random 40 % (8/4/0 each, Holm p 0.319). Phase 3, without
   the limit, found +9.6 and +14.1. Carelessness still cost imitation 8.0 points (Holm p 0.041). *Exploratory:*
   grading raised the robot's unaided success in training (43.4 against 29.9 and 26.1 %, 11/1 and 12/0 pairs).
7. **Without imitation, no way of removing or re-weighting corrections helps, not even a perfect filter.**
   Carelessness costs the ensemble 6.8 points (Holm p 0.047, the same as phase 3's 6.9). The perfect filter (−4.6),
   the score's discard (−2.1), re-weighting (−2.2) and the outcome filter (+2.9) are all not significant. So the cost
   is not in the stored corrections.
8. **AQI without imitation also saves 37 % of the operator's steps** (12 of 12, Holm p 0.002), without a loss beyond
   the margin (AULC −3.1, CI −7.5 to +1.1). Imitation adds 13.3 points to it (11/1/0, Holm p 0.005).
9. **More critic updates per step help two critics, not the ensemble.** AULC at 2, 5, 10 and 20 updates per step:
   two critics 69.8, 70.4, 79.0 and 80.7; the ensemble 78.7, 81.9, 85.3 and 71.3. Two critics gain more per doubling
   than the ensemble (a difference of 5.2 points, 2/10/0, Holm p 0.037). Neither slope alone is significant. At 20
   updates the ensemble's critics estimate lower than two critics (bias −0.028, 11 of 12 pairs, Holm p 0.007), as
   REDQ reports. Even so, the ensemble does not learn better there (−9.4, not significant), because it starts more
   slowly.
10. **Masks of 0.7 and 0.8 do the same, and no mask tends to slow learning.** Without the mask the ensemble and asking
   lose about 9 points against 0.8 (not significant), and 11–12 points against 0.7 in 10 of 12 pairs (exploratory).
   The critics' disagreement at the operator's takeovers does not change measurably. Asking at 0.7 beats random
   requests (+18.9, 12/0/0, Holm p 0.003). Without the mask it does not (+7.9, not significant).
11. **The two phases are comparable.** Phase 3's ensemble that keeps everything, run again byte for byte, gave +0.1
   AULC (5/6/1, p 1.0). HIL-SERL differed by −2.1 (not significant).

## 1. What ran

The task, operators, demonstrations and ruler are phase 3's (hex peg from the wider start range, ±25 mm and ±0.2 rad,
6 demonstrations, 3 experts and 3 intermediates, 2 seeds each). Every arm has 12 runs that pair by operator and seed
with each other and with phase 3's runs. The operator is sometimes careless (40 % of takeovers), except in
`Y2_careful`. The fixed budget is 20 000 environment steps. The ruler scores 9 poses with the most likely action every
2 000 steps.

| campaign | arm | what changes | AULC | operator share | operator steps | unaided success, last 6 000 steps | would-be stop (mean step) |
|---|---|---|---|---|---|---|---|
| Y1 careless | `keepall` | ensemble, keeps every correction (the operator decides) | 78.7 | 40.9 % | 8 163 | 76.7 % | 7 937 |
| Y1 | `asks-ctrl` | + asking, operator-time controller (target 25 %) | 79.3 | 25.9 % | 5 181 | 73.7 % | 8 186 |
| Y1 | `random-ctrl` | + random requests, same controller | 62.8 | 25.6 % | 5 126 | 68.1 % | 11 203 |
| Y1 | `bc-cap` | ensemble + imitation of all corrections, temperature limit 0.01 | 86.0 | 40.1 % | 7 995 | 29.9 % | 6 579 |
| Y1 | `bc-discard-cap` | + the score discards its lowest 40 % (graded imitation) | 90.9 | 37.5 % | 7 482 | 43.4 % | 5 672 |
| Y1 | `bc-random-cap` | + a random 40 % dropped | 84.8 | 40.5 % | 8 081 | 26.1 % | 7 607 |
| Y1 | `aqi-ctrl-cap` | AQI with imitation: controlled asking + graded imitation + limit | 88.9 | 25.7 % | 5 124 | 32.6 % | 5 799 |
| Y2 careful | `bc-cap` | `bc-cap` with an operator who is never careless | 94.0 | 28.9 % | 5 779 | 50.6 % | 5 692 |
| Y3 no imitation | `discard` | ensemble, the score discards its lowest 40 % from the replay buffer | 76.6 | 41.1 % | 8 203 | 76.5 % | 8 679 |
| Y3 | `discard-random` | a random 40 % discarded | 76.8 | 40.5 % | 8 100 | 79.6 % | 8 935 |
| Y3 | `reweight` | corrections re-weighted by the score | 76.5 | 39.1 % | 7 824 | 79.5 % | 8 248 |
| Y3 | `outcome` | every takeover of a failed episode discarded | 81.6 | 40.2 % | 8 024 | 79.5 % | 7 766 |
| Y3 | `perfect` | exactly the careless takeovers discarded (perfect filter) | 74.1 | 42.3 % | 8 461 | 77.1 % | 8 627 |
| Y3 | `aqi-ctrl` | AQI without imitation: controlled asking + the score's discard | 75.6 | 25.7 % | 5 135 | 72.7 % | 9 309 |
| Y4 mask | `ens-p07` | ensemble, mask 0.7 (instead of 0.8) | 81.7 | 41.2 % | 8 226 | 76.7 % | 7 730 |
| Y4 | `ens-nomask` | ensemble, no mask | 69.6 | 42.4 % | 8 466 | 74.9 % | 10 852 |
| Y4 | `asks-ctrl-p07` | controlled asking, mask 0.7 | 81.7 | 25.8 % | 5 159 | 71.5 % | 8 078 |
| Y4 | `asks-ctrl-nomask` | controlled asking, no mask | 70.6 | 25.9 % | 5 170 | 72.1 % | 10 222 |
| Y5 update rate | `hilserl` | HIL-SERL (two critics), 2 critic updates per step | 69.8 | 42.3 % | 8 452 | 76.2 % | 9 966 |
| Y5 | `hilserl-g5` / `-g10` / `-g20` | two critics, 5 / 10 / 20 updates | 70.4 / 79.0 / 80.7 | 42.4 / 37.2 / 37.8 % | 8 454 / 7 444 / 7 553 | 78.1 / 85.8 / 83.2 % | 10 298 / 7 849 / 7 850 |
| Y5 | `ens-g5` / `-g10` / `-g20` | ensemble, 5 / 10 / 20 updates (2: Y1's `keepall`) | 81.9 / 85.3 / 71.3 | 36.4 / 35.8 / 40.1 % | 7 285 / 7 153 / 8 017 | 84.4 / 87.7 / 83.4 % | 7 237 / 7 863 / 10 079 |

Every arm reached the ceiling by the end of the budget: success at B (the last three checkpoints) is 96.9–100 % in
every arm. All differences are in the *speed* of learning (AULC), in operator time and in how the robot behaves in
training. The ensemble has a warm start of 5 000 updates on the demonstrations; HIL-SERL's two critics do not, as in
phase 3 and every earlier campaign. The would-be stop is the step at which the mini-evaluation would have stopped the
run (it observes only; every run trained the full budget).

The sampled-action test scored the end checkpoints of Y1's `keepall`, `bc-cap`, `bc-discard-cap` and `aqi-ctrl-cap`
and Y2's `bc-cap` four ways (§ 4).

## 2. How far the data can be trusted

- **Every run counts.** 300 of 300 main runs finished with all ten grid points and 9 trials per checkpoint. Three
  first attempts diverged within their first 100 updates (`Y2_careful/bc-cap_int02_s1`, `Y4_mask/ens-p07_int01_s1`,
  `Y5_update_rate/hilserl-g5_int02_s0`, all NaN before any learning). Each was retrained once from scratch, as
  planned, and its retry is valid.
- **The inputs are phase 3's own.** Operators, ruler grid, the 12 demonstration files and their ground truth are
  byte-identical to phase 3's (SHA-256); only dates and paths in 24 README and manifest files differ.
- **The numbers reproduce.** An independent script (no code shared with `examples/`) recounted every ruler result
  from the single trials (0 mismatches over the 516 runs of phases 3 and 4). It confirmed one grid (`581ae531`) and the
  most likely action in every run. It also reproduced all 48 pre-registered contrasts (same means, counts and
  p-values). Bootstrap intervals differ in the second decimal (another seed).
- **Each arm ran what it should.** The command line of every arm differs from `keepall`'s only by its intended
  settings. Y1's `keepall` equals phase 3's `keepall`, Y5's `hilserl` equals phase 3's `hilserl`, and Y2 differs from
  Y1 only by the careless operator's three flags.
- **Manipulation checks hold.** The temperature limit holds in all 60 limited runs: the highest temperature is
  0.0100026, and 73.8 % of the logged steps sit at the limit. No other arm has a limit. Operator time: asking 25.9 %,
  random requests 25.6 %, AQI with imitation 25.7 % and without 25.7 % (target 25 %), against 40.9 % when the
  operator decides. The update rate is 2 critic updates per learner step everywhere except the 5, 10 and 20 arms. The
  mask keeps 70.0, 80.0 and 100 % of each batch per critic, as set.
- **No drift between the phases.** `keepall` in phase 4 against phase 3: +0.1 AULC (5/6/1, p 1.0).
- **The machine's own report lacks the phase 3 comparisons** (Q1, E3, U14, drift), because its source folder held
  phase 3's inputs but not its runs. The same script, rerun here with phase 3 attached, is in
  `results/second_machine/2026-12_phase4/analysis/official_with_phase3/`. Phase 4's own contrasts are identical in
  both reports.
- **46 runs at 10 or 20 updates per step have no "final" checkpoint row.** Their learner was still busy when the
  actor finished. The grid's end point is then the 20 000-step checkpoint, as for every run.

## 3. Results by question

Reading rules and contrasts: [`../extension_phase4.md`](../extension_phase4.md) § Contrasts and reading rules.
*Significant* means Holm p < 0.05 within the question; "the margin" means that the 95 % interval's lower end lies
above −10 AULC points.

### Q1: does the limit keep an imitating policy reliable on its own in training? — **the limit works**

| contrast | measure | mean | better / worse / same | Holm p |
|---|---|---|---|---|
| T1 imitate all: limit (phase 4) − no limit (phase 3) | unaided success, last 6 000 steps | +28.6 pp (1.4 → 29.9 %) | 12 / 0 / 0 | 0.002 |
| T2 graded imitation: limit − no limit | unaided success, last 6 000 steps | +40.2 pp (3.3 → 43.4 %) | 12 / 0 / 0 | 0.002 |
| T3 imitate all: limit − no limit | AULC | +3.3 | 7 / 4 / 1 | 0.285 |
| T4 graded imitation: limit − no limit | AULC | −1.4 | 6 / 6 / 0 | 0.506 |

Sampled-action test on training's own starts: no drop in any arm (`bc-cap` +0.7, `bc-discard-cap` −0.7,
`aqi-ctrl-cap` −1.4, careful `bc-cap` 0.0, `keepall` +0.7 points). By the pre-registered rule, T1 and T2 are
significantly positive and there is no sampled drop, so **the limit works**. The ruler's result does not change with
the limit. Every operator gained (6 of 6 operators in both T1 and T2). § 4 explains why unaided success stays well
below the 73–77 % of the arms without imitation.

### Q2: does grading still help imitation once the temperature is limited? — **grading shows no significant effect**

| contrast | mean AULC difference | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|
| G1 graded imitation − imitate all | +4.9 | 8 / 4 / 0 | −0.7 to +10.2 | 0.319 |
| G2 graded imitation − random 40 % dropped | +6.1 | 8 / 4 / 0 | −0.4 to +12.9 | 0.319 |
| G3 imitate all: careless − careful operator | −8.0 | 2 / 9 / 1 | −12.4 to −3.6 | 0.041 |

Carelessness cost imitation 8.0 points (G3 significant), so there was something to win back. Grading points the same
way as in phase 3 (+9.6 and +14.1 there), at half the size, and with Holm over three contrasts it is not significant.
Graded imitation with the careless operator stays 3.1 points below imitating a careful operator (4/6/2, exploratory,
not significant).

*Exploratory:* grading changes how the robot behaves in training. With graded imitation it solves 43.4 % of the late
episodes alone, against 29.9 % when it imitates all (11/1/0, Wilcoxon p 0.001) and 26.1 % with a random 40 % dropped
(12/0/0, p < 0.001). The operator steps in less (helped 56.6 against 69.9 and 73.3 % of the late episodes), and
timeouts fall (3.3 against 7.2 and 8.4 %). Over the budget it needs 513 fewer operator steps than imitating all
(10 of 12 pairs, p 0.005).

### Q3: at the same operator time, does asking beat random requests? Does it save operator time? — **asking's timing beats chance; asking saves operator time without a loss beyond the margin**

| contrast | measure | mean | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|---|
| A1 controlled asking − controlled random requests | AULC | +16.5 | 11 / 0 / 1 | +11.9 to +20.6 | 0.002 |
| A2 controlled asking − operator decides (`keepall`) | operator steps | −2 982 (−37 %) | 12 / 0 / 0 | −3 876 to −2 114 | 0.001 |
| A3 controlled asking − operator decides | AULC | +0.6 | 4 / 7 / 1 | −3.6 to +5.9 | 0.597 |

The matching check holds: 25.9 % against 25.6 % of the steps under operator control (they must lie within 3 points).
Asking's lead is in the first half of the budget (+32.2 points over the first five checkpoints). By 12 000 steps both
arms are at the ceiling. Asking reached its first unaided success 3 073 steps sooner (12 of 12 pairs) and its would-be
stop 3 017 steps sooner (12 of 12). Random requests cost learning against the operator deciding alone: −15.9 AULC
(0/12/0, exploratory). Against phase 3's asking at a fixed 15 % rate, controlled asking reached +6.1 AULC
(8/3/1) with 2 514 fewer operator steps (12/0/0, exploratory). § 5 checks whether the timing result could come from
when the operator time was spent.

### Q4: does the full method save operator time without a loss of learning? — **it saves operator time and learns faster**

| contrast | measure | mean | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|---|
| F1 AQI with imitation − operator decides | operator steps | −3 038 (−37 %) | 12 / 0 / 0 | −3 984 to −2 124 | 0.001 |
| F2 AQI with imitation − operator decides | AULC | +10.2 | 10 / 1 / 1 | +4.4 to +15.7 | 0.027 |
| F3 AQI with imitation − graded imitation without asking | AULC | −2.0 | 4 / 8 / 0 | −4.9 to +0.9 | 0.249 |

*Exploratory:* against HIL-SERL (two critics, 2 updates per step), AQI with imitation reaches +19.1 AULC (12/0/0)
with 3 328 fewer operator steps (−39 %, 12/0/0). Against HIL-SERL at 10 or 20 updates per step it still leads by +9.9
(10/2/0) and +8.1 (9/3/0). Against graded imitation without asking it needs 2 358 fewer operator steps (12/0/0). The
price is the robot's behaviour in training: it solves only 32.6 % of the late episodes alone (§ 4). Its success at B
is 97.5 % (0/2/10 against `keepall`). One run (`int02_s1`) stays at 5–7 of 9 poses from 6 000 steps to the end, and
one ends at 8 of 9 at its last checkpoint.

### Q5: without imitation, can removing careless corrections help at all? — **no: even the perfect filter does not help; the score's discard, re-weighting and the outcome filter show no effect**

| contrast | mean AULC difference | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|
| N1 the score's discard − keep everything | −2.1 | 6 / 4 / 2 | −10.5 to +3.9 | 1.000 |
| N2 the score's discard − random discard | −0.2 | 9 / 3 / 0 | −8.7 to +5.9 | 1.000 |
| N3 re-weighting − keep everything | −2.2 | 3 / 6 / 3 | −5.6 to +0.7 | 1.000 |
| N4 outcome filter − keep everything | +2.9 | 7 / 3 / 2 | −0.3 to +6.1 | 0.625 |
| N5 perfect filter − keep everything | −4.6 | 4 / 7 / 1 | −11.0 to +0.4 | 0.684 |
| E3 keep everything: careless (phase 4) − careful (phase 3) | −6.8 | 1 / 10 / 1 | −11.9 to −2.0 | 0.047 |

Carelessness costs the learner without imitation 6.8 points (phase 3: 6.9). Removing exactly the careless corrections
does not win that back: the perfect filter stays 11.4 points below the careful operator (0/11/1, exploratory). The cost
therefore lies in what careless takeovers do *during* training, not in the transitions they leave in the replay
buffer. Careless takeovers lengthen the operator's answers (31.9 against 27.5 steps per takeover) and the episodes
(658 against 857 episodes in the budget). They also raise the operator's share (40.9 against 35.5 %) and send the
robot through states it would not visit with a careful operator. For an off-policy critic, a careless transition is
still a true transition with its true reward. Imitation copies careless *actions*, which is why grading can only help
there. *Exploratory:* the outcome filter beat the perfect filter (+7.5, 10/2/0, 6 of 6 operators). It drops every
takeover of a failed episode.

### Q6: without imitation, does the full method save operator time? — **yes, without a loss beyond the margin; asking and grading each add nothing to AULC**

| contrast | measure | mean | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|---|
| W1 AQI without imitation − operator decides | operator steps | −3 028 (−37 %) | 12 / 0 / 0 | −3 914 to −2 171 | 0.002 |
| W2 AQI without imitation − operator decides | AULC | −3.1 | 3 / 9 / 0 | −7.5 to +1.1 | 0.406 |
| W3 AQI without imitation − the score's discard alone | AULC | −1.0 | 4 / 8 / 0 | −6.6 to +5.1 | 0.608 |
| W4 AQI without imitation − asking alone | AULC | −3.7 | 3 / 6 / 3 | −9.1 to +1.4 | 0.562 |
| W5 asking × grading interaction (exploratory) | AULC | −1.6 | 4 / 5 / 3 | −9.0 to +5.8 | 0.676 |
| W6 AQI with imitation and the limit − without imitation (exploratory) | AULC | +13.3 | 11 / 1 / 0 | +8.1 to +17.5 | 0.005 |

The operator-time saving comes from asking. The score's discard adds nothing without imitation (Q5). Imitation is what
raises AULC (W6). Phases 0–2 found the same. AQI without imitation reaches its would-be stop 1 372 steps later than
the operator deciding alone (10 of 12 pairs, exploratory), so it saves operator steps at the price of a somewhat
later stop.

### Q7: what do 2, 5, 10 and 20 critic updates per step do? — **two critics gain more than the ensemble; neither slope alone is significant; at 20 the ensemble estimates lower but does not learn better**

| contrast | measure | mean | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|---|
| U1 the ensemble, per doubling of the update rate | AULC | −1.5 | 4 / 8 / 0 | −3.0 to +0.1 | 0.113 |
| U2 two critics, per doubling | AULC | +3.7 | 8 / 4 / 0 | +1.6 to +5.7 | 0.063 |
| U3 U1 − U2 | AULC per doubling | −5.2 | 2 / 10 / 0 | −7.9 to −2.3 | 0.037 |
| U4 at 20: ensemble − two critics | AULC | −9.4 | 3 / 8 / 1 | −17.0 to −1.7 | 0.113 |
| U5 at 20: ensemble − two critics | the critics' bias, last 3 checkpoints | −0.028 (lower) | 1 / 11 / 0 higher/lower | −0.061 to −0.007 | 0.007 |

| updates per step | 2 | 5 | 10 | 20 |
|---|---|---|---|---|
| two critics (HIL-SERL), AULC | 69.8 | 70.4 | 79.0 | 80.7 |
| ensemble, AULC | 78.7 | 81.9 | 85.3 | 71.3 |
| two critics: ruler steps whose estimate exceeds 1 | 7.8 % | 14.2 % | 7.4 % | 6.7 % |
| ensemble: ruler steps whose estimate exceeds 1 | 5.3 % | 6.0 % | 5.8 % | 4.0 % |
| two critics: unaided success, last 6 000 steps | 76.2 % | 78.1 % | 85.8 % | 83.2 % |
| ensemble: unaided success, last 6 000 steps | 76.7 % | 84.4 % | 87.7 % | 83.4 % |

The ensemble leads at 2, 5 and 10 updates (+8.9, +11.5 and +6.3, exploratory). At 20 it falls behind, because it
starts slowly: its first unaided success comes 1 926 steps later than at 2 updates (10/2/0), and its would-be stop
2 142 steps later (11/1/0). Three of its 12 runs solve at most 3 of 9 poses up to 8 000–12 000 steps, and a fourth
falls back to 0 at 8 000. Its estimates are
cautious (bias −0.010, estimates above 1 in 4.0 % of the steps). The ensemble's bias falls with every doubling
(−0.006 per doubling, 0/12/0, exploratory). Two critics' estimates exceed 1 in 7–14 % of the ruler's steps, the
ensemble's in 4–6 % (the mean over the critics, all ruler trials, every scored checkpoint; the official measure, corrected
21 Dec from an earlier count of 7–27 and 1–3 %). At 20 updates the ensemble's estimates exceed 1 less often (−2.6
points, 1/11/0, exploratory Holm p 0.027). The true return never exceeds 1 on this task, so these are over-estimates,
more frequent with two critics, as REDQ reports. At 20 updates, one two-critic run over-estimates by 21 %. A caveat on "ensemble against two critics": the ensemble has the 5 000-update warm start on the
demonstrations and two critics do not. The comparison within each design (the slopes, U1–U3) is free of that.

### Q8: what does the Bernoulli mask do? — **0.7 and 0.8 alike; without the mask learning tends to be slower; σ_Q at takeovers does not change measurably**

| contrast | mean AULC difference | better / worse / same | 95 % CI | Holm p |
|---|---|---|---|---|
| M1 ensemble: no mask − 0.8 | −9.1 | 4 / 7 / 1 | −19.6 to −0.0 | 0.737 |
| M2 ensemble: 0.7 − 0.8 | +3.0 | 7 / 4 / 1 | −1.3 to +7.4 | 0.776 |
| M3 asking: no mask − 0.8 | −8.6 | 5 / 7 / 0 | −19.4 to +1.1 | 0.776 |
| M4 asking: 0.7 − 0.8 | +2.4 | 6 / 3 / 3 | −2.0 to +6.5 | 0.776 |
| M5 asking without the mask − random requests | +7.9 | 7 / 4 / 1 | −2.1 to +17.1 | 0.737 |
| M6 asking at 0.7 − random requests | +18.9 | 12 / 0 / 0 | +12.8 to +24.4 | 0.003 |

Without the mask both arms spread widely (AULC from 31 to 83 % for the ensemble, from 46 to 88 % for asking). The
ensemble's two runs below 50 % solve no pose until 12 000 steps. *Exploratory:* against 0.7, no mask costs 12.0
points for the ensemble (1/10/1) and 11.0 for asking (2/10/0). The critics' disagreement at the operator's own
takeovers does not change measurably (M7 −0.001, M8 +0.001, not significant). So the data do not show that the mask
makes σ_Q reflect missing knowledge. They do suggest that the mask speeds up learning.

### Drift and the same arm in two phases

`keepall` phase 4 − phase 3: +0.1 AULC (5/6/1, Wilcoxon p 1.0). `hilserl` phase 4 − phase 3: −2.1 (4/8/0, not
significant). The comparisons across phases (Q1, E3) therefore stand.

## 4. What the limit fixed and what it did not

Phase 3 found that the imitation loss drove SAC's temperature above 0.07. The robot then hardly ever solved a training
episode alone (0–3 %), while the ruler, which uses the most likely action, still showed 93–99 %. The sampled-action
test then showed that randomness explained the gap ([sampled_ruler_results.md](sampled_ruler_results.md)). Phase 4
limits the temperature to 0.01 in the imitation arms. The temperature reaches the limit after about 6 000 steps and
stays there (73.8 % of the logged steps).

| arm (careless operator) | unaided success, last 6 000 steps | episodes with help, late | success when alone | steps per success alone | timeouts, late | sampled − most likely action, training starts |
|---|---|---|---|---|---|---|
| imitate all, no limit (phase 3) | 1.4 % | 97.1 % | 52.8 % | 55 | 28.0 % | (phase 3: imitation 88–100 → 10–26 %) |
| imitate all, limit | 29.9 % | 69.9 % | 99.6 % | 41 | 7.2 % | +0.7 |
| graded imitation, no limit (phase 3) | 3.3 % | 94.4 % | 40.4 % | 72 | 23.6 % | |
| graded imitation, limit | 43.4 % | 56.6 % | 100 % | 33 | 3.3 % | −0.7 |
| imitate, random 40 % out, limit | 26.1 % | 73.3 % | 97.2 % | 38 | 8.4 % | −11.1 |
| AQI with imitation, limit | 32.6 % | 66.3 % | 89.3 % | 34 | 11.3 % | −1.4 |
| careful operator: imitate all, limit | 50.6 % | 49.4 % | 100 % | 31 | 0.0 % | 0.0 |
| ensemble, keep everything (no imitation) | 76.7 % | 23.2 % | 99.9 % | 10 | 0.1 % | +0.7 |

**What it fixed:** the policy's randomness. Sampled actions now succeed about as often as the most likely action:
within 1.4 points in four of the five imitation arms, 11.1 points lower in the random discard (see "Every arm with
sampled actions" below). When the imitation policy acts alone in training, it succeeds (99.6–100 % for imitate-all
and graded imitation). Timeouts fell from 24–28 to 3–7 %.

**What it did not fix:** speed. The imitation policies need 33–41 steps per insertion against 10 without imitation
(means of imitate-all and graded imitation; until 21 Dec this line said 31–41, which mixed in imitate-all's median).
On training's own starts, without an operator and with the most likely action, they need 30–63 steps against 9–12
for every arm without imitation (below). Their entropy is −7.7 to
−9.8 against SAC's target of −3, so they are narrow but slow. The geometric operator takes over on slow or drifting
motion. Per late episode there are 0.46–0.65 corridor, 0.20–0.31 hover and 0.19–0.27 off-bore takeovers, against
0.11, 0.04 and 0.14 without imitation. Phase 3 without the limit had about 1.0 corridor and 1.2–1.3 hover takeovers.
So the operator still steps in on 57–73 % of late episodes. That is the operator model's rule, not a failure of the
policy, but it means imitation keeps the operator busier late in training.

**Side effect on the critics:** with imitation, the critics under-estimate the return of their own successful ruler
trials by 10–25 % (bias −0.10 to −0.25, against about 0 without imitation). The cause is not established. This does
not affect any contrast.

### Every arm with sampled actions (scored 20–21 Dec)

**What ran.** The second machine scored the end checkpoint of all 300 runs (25 arms) with the most likely and with
sampled actions, from the ruler's 9 poses and from 12 of training's own starts (the simulator's reset with seeds
1000–1011: x −23 to +12 mm, y ±21 mm, yaw ±0.20 rad), without an operator and without training (spec:
[../sampled_ruler.md](../sampled_ruler.md), "Every arm of phase 4"). The pipeline had scored 5 arms on 10 Dec (60
runs). This run kept them and scored the other 240 runs on 20–21 Dec (22:59–01:00, four ruler processes side by
side, commit `77f0eb9`). Data: `results/second_machine/2026-12_phase4_sampled_all/`.

**Valid.** Exit 0: 600 of 600 scorings, none failed. The preflight repeated a recorded ruler score (9 of 9 poses), the
source folder was unchanged and the tests passed (12 and 13). The repeated deterministic ruler part equals the
recorded one in 2 688 of 2 700 trials (99.6 %). Of the 2 685 poses solved both times, 2 579 took the same number of
steps (within 2). All 300 recorded scores equal our own copy of phase 4, every run met the same 12 starts, and the 60
runs from 10 Dec are unchanged. An independent recount from the trials (`results/analysis/scripts/sampled_all_check.py`,
output `analysis/sampled_all_check.json` there) reproduces every number of the machine's report. The official analysis,
rerun with this folder (`analysis/official_with_phase3_sampled_all/` in the phase-4 data), lists the same 25 arms and
leaves every contrast unchanged.

| arm (end checkpoint, 12 runs each) | ruler poses: most likely / sampled | training starts: most likely / sampled | sampled − most likely, training starts (better/worse/same; Wilcoxon p) | steps per success, training starts: most likely / sampled |
|---|---|---|---|---|
| imitate all, limit | 97.2 / 91.7 % | 91.0 / 91.7 % | +0.7 (1/3/8; 1.000) | 48 / 72 |
| imitate, discard lowest 40 %, limit | 100 / 100 % | 100 / 99.3 % | −0.7 (0/1/11; 1.000) | 33 / 46 |
| imitate, random 40 % out, limit | 98.1 / 97.2 % | 91.0 / 79.9 % | **−11.1** (0/8/4; 0.008) | 63 / 74 |
| AQI with imitation, limit | 97.2 / 97.2 % | 93.8 / 92.4 % | −1.4 (1/3/8; 0.750) | 40 / 61 |
| careful operator: imitate all, limit | 100 / 100 % | 100 / 100 % | 0.0 (0/0/12; 1.000) | 30 / 46 |
| the 20 arms without imitation (Y1: keep everything, controlled asking and random requests; all of Y3, Y4 and Y5) | 99.1–100 / 100 % | 99.3–100 / 99.3–100 % | 0.0 to +0.7 (at most 2 of 12 runs differ; p 1.000) | 9–12 / 9–12 |

**Reading (rules fixed before the test).** No arm drops (at most −20 points in at least 9 of 12 runs) in any
campaign. The machine's readings: Y1 "not sampling" (no arm loses much with sampled actions); Y3, Y4 and Y5 "no drop
without imitation"; Y2 "incomplete" (it has only an imitation arm, so the rule has nothing to compare).

**The random discard** is the only arm that loses more than 1.4 points: −11.1 on training's starts, lower in 8 of 12
runs and higher in none (Wilcoxon p 0.008; over the six operator means 0 up / 5 down, p 0.062). Holm over the 25 arms
gives p 0.195 (my addition, not part of the fixed rules). The loss comes mostly from the intermediates' runs (83 → 64
%; experts 99 → 96 %). On the ruler poses it loses only 0.9. In training it is also the imitation arm with the least
unaided success (26.1 %) and the most help late (73.3 %). Exploratory.

**Speed without an operator.** With the most likely action, every careless imitation arm needs more steps per success
on training's starts than the ensemble that keeps everything, in 12 of 12 pairs (+23 to +53 steps, sign p 0.0005
each). The experts' imitation policies need 20–47 steps, the intermediates' 40–79. So the slowness above is the
policy's own and not only an effect of the operator's takeovers.

**Against phase 3** (the test of 1 Dec, no limit): with sampled actions the imitation policies fell from 88–100 to
10–26 % on training's starts in 72 of 72 runs, and the policies without imitation stayed at 100 % (48 of 48). With
the limit, the imitation arms keep 80–100 %, and 232 of the 240 runs without imitation solve all 42 of their trials.

**What it means.**
- The limit removed the randomness in every imitation arm. The random discard keeps some of it (−11 points), mainly
  with intermediates.
- For the 20 arms without imitation, at every update rate and mask, the most likely and the sampled action agree: the
  ruler is representative of how these policies act.
- The imitating policies stay slow even without an operator. Why was not tested.
- Only the end checkpoint is covered: no sampled AULC is possible, because the other checkpoints were deleted after
  scoring.

## 5. Asking's timing: does the early operator time explain it?

The controller holds the operator's share over a horizon of 1 000 steps. Asking's answers last longer than random
requests' answers (16.6 against 13.5 operator steps per takeover), because asking calls the operator when the robot
is in trouble. So asking spent more operator time early: 574 and 918 operator steps in the first two 2 000-step bins,
against 506 and 643 for random requests. Over the first 6 000 steps that is +330 (12 of 12 pairs). By 10 000 steps
the difference is +99, and over the budget +55.

Three checks say that this does not explain the +16.5 points:

1. **Across pairs**, the AULC gain does not follow the extra early help (correlation 0.29 with the first 6 000 steps,
   −0.24 with the first 10 000). The pair with the most extra early help (+572) gained 18.9 points. A pair with +297
   gained nothing.
2. **The operator deciding alone** had far more early help than asking (2 902 against 2 004 operator steps in the
   first 6 000) and learned no faster (+0.6 for asking).
3. **A rough dose adjustment:** a linear model of AULC on early operator steps and the arm, over asking, random
   requests and the operator deciding (36 runs), gives asking − random at equal early help of **+14.3 points** (from
   16.5). Within the random arm, more early help goes with a higher AULC (r = 0.52), so early help matters, but it
   accounts for about 2 of the 16.5 points.

The same holds for asking at a mask of 0.7 against random requests (+18.9, 12/0/0, +248 early operator steps). The
timing result stands, with the caveat that "the same operator time" holds over the budget, not within every window.

## 6. Other observations

- **The careful operator.** With an operator who is never careless, imitation with the limit reached 94.0 AULC and
  50.6 % unaided success, with 28 % fewer operator steps than with the careless operator (5 779 against 7 995,
  12/0/0). Careless takeovers cost operator time as well as learning.
- **The outcome filter is the best filter without imitation** (81.6 AULC; +2.9 against keep everything, not
  significant; +7.5 against the perfect filter, 10/2/0). It drops far fewer takeovers than the other filters (14.5 %
  against 35–42 %), and 57 % of what it drops is careless. The filters that drop more do no better than keeping
  everything. This is exploratory.
- **What the filters caught.** Without imitation the score's discard dropped 39.9 % of the takeovers and caught 55.9 %
  of the careless ones (the random discard 42.6 %). With imitation and the limit it caught 62.0 % (random 42.8 %).
  In AQI without imitation it caught only 36.1 %, no better than chance. The perfect filter caught 94.7 %.
- **Divergences.** Three of 300 first attempts diverged, all within the first 100 updates (two in the warm start, one
  in the first online update). None diverged later, even at 20 critic updates per step.
- **Runtime.** At 10 and 20 updates per step the learner was still busy when the actor finished. Its last checkpoint
  came after the actor's last step (§ 2).

## 7. What this means for the thesis

- **RQ3 (asking)** now has the clean test that phase 3 lacked. At the same operator time, asking learns faster than
  random requests (+16.5, 11/0/1). Against the operator deciding alone it saves 37 % of the operator's steps and
  learns as fast. Phase 3's "asking saves nothing" came from a fixed request rate whose operator time was not
  controlled. With the controller the saving is large and consistent (12 of 12 pairs in A2, F1 and W1).
- **RQ5 (AQI)**: the full method with imitation saves 37 % of the operator's steps and learns faster than the operator
  deciding alone (+10.2). Against HIL-SERL it gains 19.1 points with 39 % fewer operator steps. Without imitation it
  saves the same time at no significant loss.
- **RQ4 (grading)**: with the limit, grading's AULC gain is half of phase 3's and not significant. It does make the
  robot act alone more often in training. Without imitation nothing helps, not even a perfect filter. So grading is a
  tool for imitation, and its effect on learning speed is not robust across phases 3 and 4.
- **The imitation problem of phase 3 (§ 4 there)** has a fix: the temperature limit removes the randomness. Scoring
  every arm with sampled actions confirms this (80–100 % for the imitation arms, 99–100 % without imitation). A
  slower, operator-dependent robot in training remains, and the policies are slow even without an operator. The thesis should present the limit as part of the method whenever
  it imitates.
- **RQ2 (the ensemble)**: its advantage over two critics holds at 2 to 10 updates per step (exploratory, with the warm
  start as a confound) and disappears at 20. Two critics improve with more updates. At 20 the ensemble over-estimates
  less, as REDQ says, but learns no better. The mask matters little between 0.7 and 0.8; without it learning tends to
  be slower. State the update rate in every setting.

## 8. What to do next, in this order

1. **Thesis:** phase 4 is in the working copy `thesis/` since 20–21 Dec as "the follow-up study" (§ 6.4, the
   answers to RQ2–RQ5, § 6.8, the abstracts, chapter 7, the appendix). Chapters 1–7 have exactly 80 pages again
   (21 Dec, after cuts listed in `thesis/REVIEW_ISSUES.md`); abstract and Kurzfassung one page each. Number checks:
   `verify_thesis_hex.py` (310 values) and `verify_thesis_phase4.py` (285 values of this study), no difference. Still
   open: the copy in `thesis_supervisor/`, which needs the author's OK.
2. **Summary deck and supervisor doc:** update after the thesis text (back up the user's deck version first).
3. **No further campaign.** Keep `runs/phase4` on the second machine until the thesis is submitted: the weights exist
   only there.
4. **Score every arm with sampled actions: done 21 Dec** (§ 4, "Every arm with sampled actions"; prompt
   `handoff/phase4/PROMPT_sampled_all.md`, tool on GitHub main as `77f0eb9`). No arm drops. The expected
   confirmation without imitation came (99–100 %), and the random discard loses 11 points. In the thesis: § 6.8.
5. **Lab:** analyse the lab snapshot when it arrives.

## 9. Files and how to reproduce

- Data: `results/second_machine/2026-12_phase4/` (read `READ_FIRST.md`). Machine report:
  `PHASE4_REPORT.md` there (lacks phase 3). Use `analysis/official_with_phase3/PHASE4_REPORT.md`.
- Official analysis with phase 3 (about 3 min):
  `python -E -P -X utf8 examples/phase4_analysis.py --root results/second_machine/2026-12_phase4 --ref results/second_machine/2026-11_phase3 --sampled results/second_machine/2026-12_phase4/sampled --out <folder>`
- Independent check (about 2.5 min):
  `python -I -X utf8 results/analysis/scripts/phase4_full_analysis.py results/second_machine/2026-12_phase4 results/second_machine/2026-11_phase3 results/second_machine/2026-12_phase4/analysis`
- Per-run records and learning curves: `results/analysis/scripts/run_tables.py` (campaigns `P4` and `YS`) and
  `results/analysis/scripts/learning_curves.py` (graphs `P4-a` to `P4-i`).
- Every arm with sampled actions: `results/second_machine/2026-12_phase4_sampled_all/` (machine report
  `results/phase4/sampled_all/SAMPLED_RULER_REPORT.md` there). Independent check (seconds):
  `python -I -X utf8 results/analysis/scripts/sampled_all_check.py results/second_machine/2026-12_phase4_sampled_all results/second_machine/2026-12_phase4 <out.json>`.
  The official analysis with every arm's sampled scores: the command above with
  `--sampled results/second_machine/2026-12_phase4_sampled_all/results/phase4/sampled_all` (output in
  `analysis/official_with_phase3_sampled_all/`).

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-20); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:P4 START -->
### Every run: Phase 4: temperature limit, operator-time controller, learning without imitation, critic ensemble

*300 runs, 300 with a ruler result; second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 3 experts and 3 intermediates x 2 seeds per arm; sometimes careless (40 % of takeovers) except Y2 (never careless); phase 3's operators, demonstrations and ruler (copied, checked by hash); 6 demonstrations; temperature limit 0.01 in the arms marked 'limit'; operator-time controller (target 25 %) in the 'controlled' arms; 2 critic updates per step unless stated. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Phase 4, without imitation: what to do with careless corrections](figures/curves/P4-d.png)

*Phase 4, without imitation: what to do with careless corrections (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: the ensemble's Bernoulli mask](figures/curves/P4-e.png)

*Phase 4: the ensemble's Bernoulli mask (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: asking with each mask, and random requests](figures/curves/P4-f.png)

*Phase 4: asking with each mask, and random requests (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: the ensemble at 2, 5, 10 and 20 critic updates per step](figures/curves/P4-g.png)

*Phase 4: the ensemble at 2, 5, 10 and 20 critic updates per step (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: HIL-SERL at 2, 5, 10 and 20 critic updates per step](figures/curves/P4-h.png)

*Phase 4: HIL-SERL at 2, 5, 10 and 20 critic updates per step (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 20 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); aqi-ctrl, aqi-ctrl-cap, asks-ctrl, asks-ctrl-nomask, asks-ctrl-p07, bc-cap, bc-cap-careful, bc-discard-cap, bc-random-cap, discard, discard-random, ens-g10, ens-g20, ens-g5, ens-nomask, ens-p07, keepall, outcome, perfect, random-ctrl, reweight start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). A checkpoint is saved every 2 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy, no operator; grid `581ae531`). *AULC* = mean success over one grid for every run: the checkpoints every 2 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy. The export kept the divergence records of three first attempts that diverged in the first 100 updates (careful bc-cap_int02_s1, ens-p07_int01_s1, hilserl-g5_int02_s0); each was retrained once from scratch and its retry is valid. 46 runs at 10 or 20 critic updates per step have no 'final' checkpoint row (the learner was still busy when the actor finished); their end point is the 20 000-step checkpoint.

**Arms** (means over the runs; AULC and success at the end from the ruler, i.e. the deterministic policy without an operator; *help* = operator share of all training steps; *unaided in training* = last 6 000 steps, stochastic policy)

| arm | runs | AULC | AULC min–max | success at the end | seed spread (AULC) | operator steps until the would-be stop | runs without one | help | unaided in training | final temperature |
|---|---|---|---|---|---|---|---|---|---|---|
| imitate all, limit (`bc-cap`) | 12 | 86.0 % | 70 %–98 % | 98.5 % | 11 % | 2 692 | 0 | 40 % | 30 % | 0.0100 |
| imitate, discard lowest 40 %, limit (`bc-discard-cap`) | 12 | 90.9 % | 78 %–100 % | 100.0 % | 4 % | 2 259 | 0 | 37 % | 43 % | 0.0100 |
| imitate, random 40 % out, limit (`bc-random-cap`) | 12 | 84.8 % | 64 %–98 % | 97.8 % | 11 % | 2 966 | 0 | 41 % | 26 % | 0.0100 |
| careful: imitate all, limit (`bc-cap-careful`) | 12 | 94.0 % | 87 %–100 % | 100.0 % | 4 % | 1 867 | 0 | 29 % | 51 % | 0.0100 |
| controlled random requests (`random-ctrl`) | 12 | 62.8 % | 50 %–80 % | 100.0 % | 8 % | 2 923 | 0 | 26 % | 68 % | 0.0007 |
| controlled asking (`asks-ctrl`) | 12 | 79.3 % | 70 %–94 % | 100.0 % | 8 % | 2 407 | 0 | 26 % | 74 % | 0.0006 |
| ensemble, keep everything (`keepall`) | 12 | 78.7 % | 56 %–90 % | 100.0 % | 6 % | 3 640 | 0 | 41 % | 77 % | 0.0007 |
| AQI with imitation (limit) (`aqi-ctrl-cap`) | 12 | 88.9 % | 68 %–99 % | 97.5 % | 6 % | 1 953 | 0 | 26 % | 33 % | 0.0100 |
| no imitation: discard lowest 40 % (`discard`) | 12 | 76.6 % | 50 %–91 % | 100.0 % | 11 % | 4 095 | 0 | 41 % | 77 % | 0.0007 |
| no imitation: random 40 % out (`discard-random`) | 12 | 76.8 % | 60 %–90 % | 100.0 % | 8 % | 4 177 | 0 | 41 % | 80 % | 0.0007 |
| no imitation: re-weight by the score (`reweight`) | 12 | 76.5 % | 54 %–90 % | 100.0 % | 10 % | 3 596 | 0 | 39 % | 79 % | 0.0007 |
| no imitation: outcome filter (`outcome`) | 12 | 81.6 % | 66 %–90 % | 100.0 % | 4 % | 3 549 | 0 | 40 % | 79 % | 0.0007 |
| no imitation: perfect filter (`perfect`) | 12 | 74.1 % | 48 %–88 % | 99.7 % | 9 % | 4 067 | 0 | 42 % | 77 % | 0.0007 |
| AQI without imitation (`aqi-ctrl`) | 12 | 75.6 % | 66 %–84 % | 100.0 % | 4 % | 2 588 | 0 | 26 % | 73 % | 0.0007 |
| HIL-SERL, UTD 20 (`hilserl-g20`) | 12 | 80.7 % | 69 %–100 % | 100.0 % | 9 % | 3 683 | 0 | 38 % | 83 % | 0.0008 |
| ensemble, UTD 20 (`ens-g20`) | 12 | 71.3 % | 48 %–86 % | 100.0 % | 9 % | 4 782 | 0 | 40 % | 83 % | 0.0007 |
| HIL-SERL, UTD 2 (`hilserl`) | 12 | 69.8 % | 49 %–90 % | 99.7 % | 9 % | 4 294 | 0 | 42 % | 76 % | 0.0007 |
| HIL-SERL, UTD 10 (`hilserl-g10`) | 12 | 79.0 % | 60 %–90 % | 100.0 % | 11 % | 3 741 | 0 | 37 % | 86 % | 0.0008 |
| ensemble, UTD 10 (`ens-g10`) | 12 | 85.3 % | 69 %–97 % | 100.0 % | 9 % | 3 676 | 0 | 36 % | 88 % | 0.0006 |
| ensemble, no mask (`ens-nomask`) | 12 | 69.6 % | 31 %–83 % | 100.0 % | 18 % | 5 223 | 0 | 42 % | 75 % | 0.0007 |
| ensemble, mask 0.7 (`ens-p07`) | 12 | 81.7 % | 64 %–97 % | 99.7 % | 13 % | 3 673 | 0 | 41 % | 77 % | 0.0007 |
| controlled asking, no mask (`asks-ctrl-nomask`) | 12 | 70.6 % | 46 %–88 % | 97.2 % | 18 % | 2 893 | 0 | 26 % | 72 % | 0.0007 |
| controlled asking, mask 0.7 (`asks-ctrl-p07`) | 12 | 81.7 % | 77 %–89 % | 100.0 % | 4 % | 2 354 | 0 | 26 % | 72 % | 0.0006 |
| ensemble, UTD 5 (`ens-g5`) | 12 | 81.9 % | 73 %–90 % | 100.0 % | 9 % | 3 232 | 0 | 36 % | 84 % | 0.0007 |
| HIL-SERL, UTD 5 (`hilserl-g5`) | 12 | 70.4 % | 52 %–89 % | 96.9 % | 7 % | 4 983 | 0 | 42 % | 78 % | 0.0008 |


**Noise check** (pairs = same operator and seed in both arms; mean difference of AULC in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference; two seeds of one operator are not independent operators, see the results document for the test on the six operator means)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 8 / 4 / 0 | +4.9 pp | 0.388 | 0.160 | +3.4 pp (dropped int01 s0: +21.1 pp) | within noise: smaller than the seed-to-seed spread |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 8 / 4 / 0 | +6.1 pp | 0.388 | 0.198 | +4.2 pp (dropped int01 s0: +26.7 pp) | within noise: smaller than the seed-to-seed spread |
| imitate all, limit vs careful: imitate all, limit | 12 | 2 / 9 / 1 | -8.0 pp | 0.065 | 0.014 | -6.8 pp (dropped int01 s0: -21.1 pp) | within noise: smaller than the seed-to-seed spread |
| controlled asking vs controlled random requests | 12 | 11 / 0 / 1 | +16.5 pp | < 0.001 | < 0.001 | +15.6 pp (dropped int01 s1: +26.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| controlled asking vs ensemble, keep everything | 12 | 4 / 7 / 1 | +0.6 pp | 0.549 | 0.597 | -1.6 pp (dropped int01 s1: +24.4 pp) | no difference: under 3 pp on average |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 10 / 1 / 1 | +10.2 pp | 0.012 | 0.014 | +8.4 pp (dropped int01 s1: +30.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 4 / 8 / 0 | -2.0 pp | 0.388 | 0.249 | -1.1 pp (dropped int02 s1: -12.2 pp) | no difference: under 3 pp on average |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 6 / 4 / 2 | -2.1 pp | 0.754 | 0.938 | +1.3 pp (dropped exp01 s1: -40.0 pp) | no difference: under 3 pp on average |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 9 / 3 / 0 | -0.2 pp | 0.146 | 0.368 | +3.3 pp (dropped exp01 s1: -38.9 pp) | no difference: under 3 pp on average |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 3 / 6 / 3 | -2.2 pp | 0.508 | 0.359 | -1.2 pp (dropped int02 s1: -13.3 pp) | no difference: under 3 pp on average |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 7 / 3 / 2 | +2.9 pp | 0.344 | 0.125 | +1.9 pp (dropped int01 s1: +13.3 pp) | no difference: under 3 pp on average |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 4 / 7 / 1 | -4.6 pp | 0.549 | 0.171 | -2.1 pp (dropped int02 s1: -32.2 pp) | driven by one pair: without it the difference shrinks or reverses |
| AQI without imitation vs ensemble, keep everything | 12 | 3 / 9 / 0 | -3.1 pp | 0.146 | 0.135 | -1.8 pp (dropped exp01 s1: -17.8 pp) | within noise: smaller than the seed-to-seed spread |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 4 / 8 / 0 | -1.0 pp | 0.388 | 0.608 | -3.1 pp (dropped exp01 s1: +22.2 pp) | no difference: under 3 pp on average |
| AQI without imitation vs controlled asking | 12 | 3 / 6 / 3 | -3.7 pp | 0.508 | 0.281 | -2.1 pp (dropped exp02 s1: -21.1 pp) | within noise: smaller than the seed-to-seed spread |
| AQI with imitation (limit) vs AQI without imitation | 12 | 11 / 1 / 0 | +13.3 pp | 0.006 | 0.002 | +12.5 pp (dropped int01 s0: +22.2 pp) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 3 / 8 / 1 | -9.4 pp | 0.227 | 0.057 | -7.0 pp (dropped int02 s0: -36.7 pp) | not distinguishable |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 3 / 8 / 1 | -7.4 pp | 0.227 | 0.018 | -6.3 pp (dropped int01 s0: -20.0 pp) | within noise: smaller than the seed-to-seed spread |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 9 / 3 / 0 | +10.9 pp | 0.146 | 0.013 | +9.6 pp (dropped int02 s0: +25.6 pp) | suggestive, not significant |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 10 / 2 / 0 | +8.9 pp | 0.039 | 0.009 | +7.1 pp (dropped int02 s1: +28.9 pp) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 8 / 3 / 1 | +6.3 pp | 0.227 | 0.070 | +4.3 pp (dropped exp01 s1: +27.8 pp) | within noise: smaller than the seed-to-seed spread |
| ensemble, no mask vs ensemble, keep everything | 12 | 4 / 7 / 1 | -9.1 pp | 0.549 | 0.147 | -5.5 pp (dropped int02 s1: -48.9 pp) | within noise: smaller than the seed-to-seed spread |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 7 / 4 / 1 | +3.0 pp | 0.549 | 0.259 | +1.7 pp (dropped int01 s0: +16.7 pp) | no difference: under 3 pp on average |
| controlled asking, no mask vs controlled asking | 12 | 5 / 7 / 0 | -8.6 pp | 0.774 | 0.292 | -5.4 pp (dropped exp02 s1: -44.4 pp) | within noise: smaller than the seed-to-seed spread |
| controlled asking, mask 0.7 vs controlled asking | 12 | 6 / 3 / 3 | +2.4 pp | 0.508 | 0.316 | +3.9 pp (dropped exp02 s1: -14.4 pp) | no difference: under 3 pp on average |
| controlled asking, no mask vs controlled random requests | 12 | 7 / 4 / 1 | +7.9 pp | 0.549 | 0.183 | +5.4 pp (dropped int01 s0: +35.6 pp) | within noise: smaller than the seed-to-seed spread |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 12 / 0 / 0 | +18.9 pp | < 0.001 | < 0.001 | +17.6 pp (dropped exp00 s1: +33.3 pp) | consistent: holds pair by pair and without the most extreme pair |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 9 / 3 / 0 | +1 403 | 0.146 |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 10 / 2 / 0 | +1 431 | 0.039 |
| imitate all, limit vs careful: imitate all, limit | 12 | 4 / 8 / 0 | −1 086 | 0.388 |
| controlled asking vs controlled random requests | 12 | 12 / 0 / 0 | +3 073 | < 0.001 |
| controlled asking vs ensemble, keep everything | 12 | 5 / 7 / 0 | −523 | 0.774 |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 11 / 1 / 0 | +2 244 | 0.006 |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 3 / 9 / 0 | −303 | 0.146 |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 4 / 8 / 0 | −859 | 0.388 |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 7 / 5 / 0 | +104 | 0.774 |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 6 / 6 / 0 | −587 | 1.000 |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 7 / 5 / 0 | +24 | 0.774 |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 4 / 8 / 0 | −1 170 | 0.388 |
| AQI without imitation vs ensemble, keep everything | 12 | 5 / 7 / 0 | −649 | 0.774 |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 6 / 6 / 0 | +210 | 1.000 |
| AQI without imitation vs controlled asking | 12 | 6 / 6 / 0 | −125 | 1.000 |
| AQI with imitation (limit) vs AQI without imitation | 12 | 12 / 0 / 0 | +2 893 | < 0.001 |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 4 / 8 / 0 | −1 574 | 0.388 |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 2 / 10 / 0 | −1 926 | 0.039 |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 7 / 5 / 0 | +1 497 | 0.774 |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 10 / 2 / 0 | +1 848 | 0.039 |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 5 / 7 / 0 | +15 | 0.774 |
| ensemble, no mask vs ensemble, keep everything | 12 | 1 / 11 / 0 | −2 517 | 0.006 |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 6 / 6 / 0 | −399 | 1.000 |
| controlled asking, no mask vs controlled asking | 12 | 6 / 6 / 0 | −537 | 1.000 |
| controlled asking, mask 0.7 vs controlled asking | 12 | 4 / 8 / 0 | −324 | 0.388 |
| controlled asking, no mask vs controlled random requests | 12 | 9 / 3 / 0 | +2 535 | 0.146 |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 10 / 2 / 0 | +2 748 | 0.039 |

**Pair by pair** (AULC in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | exp00 s0: 100/98, exp00 s1: 87/92, exp01 s0: 90/83, exp01 s1: 94/97, exp02 s0: 100/89, exp02 s1: 98/89, int00 s0: 98/87, int00 s1: 94/76, int01 s0: 91/70, int01 s1: 78/90, int02 s0: 81/87, int02 s1: 80/76 |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | exp00 s0: 100/98, exp00 s1: 87/94, exp01 s0: 90/94, exp01 s1: 94/84, exp02 s0: 100/98, exp02 s1: 98/78, int00 s0: 98/73, int00 s1: 94/84, int01 s0: 91/64, int01 s1: 78/86, int02 s0: 81/87, int02 s1: 80/77 |
| imitate all, limit vs careful: imitate all, limit | exp00 s0: 98/97, exp00 s1: 92/93, exp01 s0: 83/99, exp01 s1: 97/94, exp02 s0: 89/99, exp02 s1: 89/100, int00 s0: 87/87, int00 s1: 76/89, int01 s0: 70/91, int01 s1: 90/97, int02 s0: 87/88, int02 s1: 76/94 |
| controlled asking vs controlled random requests | exp00 s0: 79/61, exp00 s1: 72/50, exp01 s0: 77/71, exp01 s1: 88/80, exp02 s0: 80/80, exp02 s1: 94/79, int00 s0: 73/50, int00 s1: 80/64, int01 s0: 70/51, int01 s1: 80/53, int02 s0: 80/60, int02 s1: 78/53 |
| controlled asking vs ensemble, keep everything | exp00 s0: 79/87, exp00 s1: 72/80, exp01 s0: 77/80, exp01 s1: 88/90, exp02 s0: 80/81, exp02 s1: 94/86, int00 s0: 73/79, int00 s1: 80/80, int01 s0: 70/68, int01 s1: 80/56, int02 s0: 80/79, int02 s1: 78/80 |
| AQI with imitation (limit) vs ensemble, keep everything | exp00 s0: 99/87, exp00 s1: 90/80, exp01 s0: 93/80, exp01 s1: 90/90, exp02 s0: 93/81, exp02 s1: 94/86, int00 s0: 96/79, int00 s1: 88/80, int01 s0: 88/68, int01 s1: 86/56, int02 s0: 82/79, int02 s1: 68/80 |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | exp00 s0: 99/100, exp00 s1: 90/87, exp01 s0: 93/90, exp01 s1: 90/94, exp02 s0: 93/100, exp02 s1: 94/98, int00 s0: 96/98, int00 s1: 88/94, int01 s0: 88/91, int01 s1: 86/78, int02 s0: 82/81, int02 s1: 68/80 |
| no imitation: discard lowest 40 % vs ensemble, keep everything | exp00 s0: 88/87, exp00 s1: 91/80, exp01 s0: 80/80, exp01 s1: 50/90, exp02 s0: 73/81, exp02 s1: 88/86, int00 s0: 70/79, int00 s1: 78/80, int01 s0: 79/68, int01 s1: 62/56, int02 s0: 80/79, int02 s1: 80/80 |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | exp00 s0: 88/87, exp00 s1: 91/87, exp01 s0: 80/90, exp01 s1: 50/89, exp02 s0: 73/62, exp02 s1: 88/80, int00 s0: 70/76, int00 s1: 78/68, int01 s0: 79/76, int01 s1: 62/60, int02 s0: 80/78, int02 s1: 80/70 |
| no imitation: re-weight by the score vs ensemble, keep everything | exp00 s0: 90/87, exp00 s1: 80/80, exp01 s0: 83/80, exp01 s1: 82/90, exp02 s0: 70/81, exp02 s1: 86/86, int00 s0: 76/79, int00 s1: 80/80, int01 s0: 73/68, int01 s1: 54/56, int02 s0: 77/79, int02 s1: 67/80 |
| no imitation: outcome filter vs ensemble, keep everything | exp00 s0: 90/87, exp00 s1: 81/80, exp01 s0: 89/80, exp01 s1: 90/90, exp02 s0: 73/81, exp02 s1: 84/86, int00 s0: 81/79, int00 s1: 80/80, int01 s0: 66/68, int01 s1: 69/56, int02 s0: 90/79, int02 s1: 86/80 |
| no imitation: perfect filter vs ensemble, keep everything | exp00 s0: 87/87, exp00 s1: 78/80, exp01 s0: 88/80, exp01 s1: 78/90, exp02 s0: 77/81, exp02 s1: 79/86, int00 s0: 71/79, int00 s1: 72/80, int01 s0: 70/68, int01 s1: 61/56, int02 s0: 81/79, int02 s1: 48/80 |
| AQI without imitation vs ensemble, keep everything | exp00 s0: 84/87, exp00 s1: 83/80, exp01 s0: 77/80, exp01 s1: 72/90, exp02 s0: 80/81, exp02 s1: 73/86, int00 s0: 80/79, int00 s1: 69/80, int01 s0: 66/68, int01 s1: 69/56, int02 s0: 76/79, int02 s1: 78/80 |
| AQI without imitation vs no imitation: discard lowest 40 % | exp00 s0: 84/88, exp00 s1: 83/91, exp01 s0: 77/80, exp01 s1: 72/50, exp02 s0: 80/73, exp02 s1: 73/88, int00 s0: 80/70, int00 s1: 69/78, int01 s0: 66/79, int01 s1: 69/62, int02 s0: 76/80, int02 s1: 78/80 |
| AQI without imitation vs controlled asking | exp00 s0: 84/79, exp00 s1: 83/72, exp01 s0: 77/77, exp01 s1: 72/88, exp02 s0: 80/80, exp02 s1: 73/94, int00 s0: 80/73, int00 s1: 69/80, int01 s0: 66/70, int01 s1: 69/80, int02 s0: 76/80, int02 s1: 78/78 |
| AQI with imitation (limit) vs AQI without imitation | exp00 s0: 99/84, exp00 s1: 90/83, exp01 s0: 93/77, exp01 s1: 90/72, exp02 s0: 93/80, exp02 s1: 94/73, int00 s0: 96/80, int00 s1: 88/69, int01 s0: 88/66, int01 s1: 86/69, int02 s0: 82/76, int02 s1: 68/78 |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | exp00 s0: 81/81, exp00 s1: 86/87, exp01 s0: 83/82, exp01 s1: 74/82, exp02 s0: 84/69, exp02 s1: 73/87, int00 s0: 61/79, int00 s1: 71/92, int01 s0: 48/70, int01 s1: 56/70, int02 s0: 63/100, int02 s1: 74/70 |
| ensemble, UTD 20 vs ensemble, keep everything | exp00 s0: 81/87, exp00 s1: 86/80, exp01 s0: 83/80, exp01 s1: 74/90, exp02 s0: 84/81, exp02 s1: 73/86, int00 s0: 61/79, int00 s1: 71/80, int01 s0: 48/68, int01 s1: 56/56, int02 s0: 63/79, int02 s1: 74/80 |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | exp00 s0: 81/90, exp00 s1: 87/66, exp01 s0: 82/89, exp01 s1: 82/77, exp02 s0: 69/72, exp02 s1: 87/73, int00 s0: 79/70, int00 s1: 92/72, int01 s0: 70/54, int01 s1: 70/49, int02 s0: 100/74, int02 s1: 70/51 |
| ensemble, keep everything vs HIL-SERL, UTD 2 | exp00 s0: 87/90, exp00 s1: 80/66, exp01 s0: 80/89, exp01 s1: 90/77, exp02 s0: 81/72, exp02 s1: 86/73, int00 s0: 79/70, int00 s1: 80/72, int01 s0: 68/54, int01 s1: 56/49, int02 s0: 79/74, int02 s1: 80/51 |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | exp00 s0: 90/90, exp00 s1: 92/81, exp01 s0: 97/86, exp01 s1: 88/60, exp02 s0: 92/69, exp02 s1: 91/90, int00 s0: 80/74, int00 s1: 70/68, int01 s0: 80/81, int01 s1: 93/81, int02 s0: 81/90, int02 s1: 69/78 |
| ensemble, no mask vs ensemble, keep everything | exp00 s0: 80/87, exp00 s1: 78/80, exp01 s0: 80/80, exp01 s1: 80/90, exp02 s0: 40/81, exp02 s1: 80/86, int00 s0: 80/79, int00 s1: 64/80, int01 s0: 80/68, int01 s1: 59/56, int02 s0: 83/79, int02 s1: 31/80 |
| ensemble, mask 0.7 vs ensemble, keep everything | exp00 s0: 90/87, exp00 s1: 78/80, exp01 s0: 97/80, exp01 s1: 82/90, exp02 s0: 72/81, exp02 s1: 89/86, int00 s0: 77/79, int00 s1: 82/80, int01 s0: 84/68, int01 s1: 64/56, int02 s0: 84/79, int02 s1: 80/80 |
| controlled asking, no mask vs controlled asking | exp00 s0: 88/79, exp00 s1: 73/72, exp01 s0: 87/77, exp01 s1: 80/88, exp02 s0: 78/80, exp02 s1: 50/94, int00 s0: 66/73, int00 s1: 81/80, int01 s0: 87/70, int01 s1: 47/80, int02 s0: 67/80, int02 s1: 46/78 |
| controlled asking, mask 0.7 vs controlled asking | exp00 s0: 89/79, exp00 s1: 83/72, exp01 s0: 88/77, exp01 s1: 82/88, exp02 s0: 88/80, exp02 s1: 80/94, int00 s0: 77/73, int00 s1: 80/80, int01 s0: 79/70, int01 s1: 80/80, int02 s0: 77/80, int02 s1: 78/78 |
| controlled asking, no mask vs controlled random requests | exp00 s0: 88/61, exp00 s1: 73/50, exp01 s0: 87/71, exp01 s1: 80/80, exp02 s0: 78/80, exp02 s1: 50/79, int00 s0: 66/50, int00 s1: 81/64, int01 s0: 87/51, int01 s1: 47/53, int02 s0: 67/60, int02 s1: 46/53 |
| controlled asking, mask 0.7 vs controlled random requests | exp00 s0: 89/61, exp00 s1: 83/50, exp01 s0: 88/71, exp01 s1: 82/80, exp02 s0: 88/80, exp02 s1: 80/79, int00 s0: 77/50, int00 s1: 80/64, int01 s0: 79/51, int01 s1: 80/53, int02 s0: 77/60, int02 s1: 78/53 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none. *Ruler check*: the first checkpoint from which the ruler solves at least 8 of its 9 poses twice in a row; it does not depend on the stop rule (the runs train their whole budget), but it uses the deterministic policy.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) | ruler check: reached | ruler check: median |
|---|---|---|---|---|---|---|---|---|---|
| imitate all, limit (`bc-cap`) | 12 | 12 | 7 | 5 324 | 5 033–10 113 | 6 579 | expert 5 196 (6/6), intermediate 8 030 (6/6) | 12 of 12 (1 already at the first checkpoint) | 5 000 |
| imitate, discard lowest 40 %, limit (`bc-discard-cap`) | 12 | 12 | 10 | 5 118 | 5 031–9 162 | 5 672 | expert 5 096 (6/6), intermediate 5 282 (6/6) | 12 of 12 (3 already at the first checkpoint) | 4 000 |
| imitate, random 40 % out, limit (`bc-random-cap`) | 12 | 12 | 4 | 7 052 | 5 035–12 495 | 7 607 | expert 6 057 (6/6), intermediate 7 629 (6/6) | 12 of 12 (2 already at the first checkpoint) | 6 000 |
| careful: imitate all, limit (`bc-cap-careful`) | 12 | 12 | 9 | 5 408 | 5 013–7 287 | 5 692 | expert 5 074 (6/6), intermediate 5 764 (6/6) | 12 of 12 (3 already at the first checkpoint) | 4 000 |
| controlled random requests (`random-ctrl`) | 12 | 12 | 0 | 11 584 | 7 634–14 240 | 11 203 | expert 9 794 (6/6), intermediate 12 495 (6/6) | 12 of 12 | 12 000 |
| controlled asking (`asks-ctrl`) | 12 | 12 | 0 | 7 806 | 6 490–10 870 | 8 186 | expert 7 407 (6/6), intermediate 8 849 (6/6) | 12 of 12 | 7 000 |
| ensemble, keep everything (`keepall`) | 12 | 12 | 1 | 7 784 | 5 641–11 122 | 7 937 | expert 7 113 (6/6), intermediate 8 104 (6/6) | 12 of 12 | 6 000 |
| AQI with imitation (limit) (`aqi-ctrl-cap`) | 12 | 12 | 9 | 5 350 | 5 082–7 226 | 5 799 | expert 5 296 (6/6), intermediate 5 638 (6/6) | 11 of 12 (1 already at the first checkpoint) | 4 000 |
| no imitation: discard lowest 40 % (`discard`) | 12 | 12 | 1 | 7 936 | 5 156–14 174 | 8 679 | expert 7 199 (6/6), intermediate 8 478 (6/6) | 12 of 12 | 6 000 |
| no imitation: random 40 % out (`discard-random`) | 12 | 12 | 2 | 9 340 | 5 182–12 820 | 8 935 | expert 6 678 (6/6), intermediate 10 301 (6/6) | 12 of 12 | 8 000 |
| no imitation: re-weight by the score (`reweight`) | 12 | 12 | 1 | 7 626 | 5 668–12 127 | 8 248 | expert 6 914 (6/6), intermediate 8 514 (6/6) | 12 of 12 | 8 000 |
| no imitation: outcome filter (`outcome`) | 12 | 12 | 2 | 7 748 | 5 141–11 126 | 7 766 | expert 7 748 (6/6), intermediate 7 696 (6/6) | 12 of 12 | 6 000 |
| no imitation: perfect filter (`perfect`) | 12 | 12 | 0 | 7 718 | 6 916–14 768 | 8 627 | expert 7 327 (6/6), intermediate 8 536 (6/6) | 12 of 12 | 8 000 |
| AQI without imitation (`aqi-ctrl`) | 12 | 12 | 0 | 9 379 | 6 392–11 832 | 9 309 | expert 8 500 (6/6), intermediate 9 903 (6/6) | 12 of 12 | 8 000 |
| HIL-SERL, UTD 20 (`hilserl-g20`) | 12 | 12 | 2 | 7 638 | 5 578–9 605 | 7 850 | expert 7 148 (6/6), intermediate 8 712 (6/6) | 12 of 12 (1 already at the first checkpoint) | 6 000 |
| ensemble, UTD 20 (`ens-g20`) | 12 | 12 | 0 | 9 781 | 6 889–13 962 | 10 079 | expert 8 120 (6/6), intermediate 12 080 (6/6) | 12 of 12 | 8 000 |
| HIL-SERL, UTD 2 (`hilserl`) | 12 | 12 | 1 | 9 001 | 5 492–16 871 | 9 966 | expert 8 582 (6/6), intermediate 11 718 (6/6) | 12 of 12 | 8 000 |
| HIL-SERL, UTD 10 (`hilserl-g10`) | 12 | 12 | 2 | 7 466 | 5 116–11 901 | 7 849 | expert 6 340 (6/6), intermediate 7 894 (6/6) | 12 of 12 | 7 000 |
| ensemble, UTD 10 (`ens-g10`) | 12 | 12 | 2 | 7 700 | 5 320–10 644 | 7 863 | expert 6 632 (6/6), intermediate 9 390 (6/6) | 12 of 12 | 5 000 |
| ensemble, no mask (`ens-nomask`) | 12 | 12 | 0 | 9 372 | 7 713–17 425 | 10 852 | expert 9 372 (6/6), intermediate 10 036 (6/6) | 12 of 12 | 7 000 |
| ensemble, mask 0.7 (`ens-p07`) | 12 | 12 | 3 | 7 608 | 5 106–11 000 | 7 730 | expert 6 505 (6/6), intermediate 8 128 (6/6) | 12 of 12 | 6 000 |
| controlled asking, no mask (`asks-ctrl-nomask`) | 12 | 12 | 0 | 9 752 | 6 960–16 111 | 10 222 | expert 8 525 (6/6), intermediate 10 086 (6/6) | 12 of 12 | 7 000 |
| controlled asking, mask 0.7 (`asks-ctrl-p07`) | 12 | 12 | 0 | 8 158 | 6 319–9 472 | 8 078 | expert 7 635 (6/6), intermediate 8 690 (6/6) | 12 of 12 | 6 000 |
| ensemble, UTD 5 (`ens-g5`) | 12 | 12 | 2 | 7 248 | 5 225–9 214 | 7 237 | expert 6 209 (6/6), intermediate 8 280 (6/6) | 12 of 12 | 6 000 |
| HIL-SERL, UTD 5 (`hilserl-g5`) | 12 | 12 | 0 | 10 757 | 6 266–14 267 | 10 298 | expert 12 281 (6/6), intermediate 8 286 (6/6) | 12 of 12 | 9 000 |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 4 / 1 / 7 | 0 / 0 | +906 | 0.375 | 0.312 | +544, p 0.625 (dropped int02 s1: +4 892) | not distinguishable |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 8 / 1 / 3 | 0 / 0 | +1 935 | 0.039 | 0.020 | +1 463, p 0.070 (dropped exp02 s1: +7 128) | consistent: holds pair by pair and without the most extreme pair |
| imitate all, limit vs careful: imitate all, limit | 12 | 0 / 4 / 8 | 0 / 0 | −887 | 0.125 | 0.125 | −524, p 0.250 (dropped int01 s0: −4 880) | suggestive, not significant |
| controlled asking vs controlled random requests | 12 | 10 / 0 / 2 | 0 / 0 | +3 017 | 0.002 | 0.002 | +2 700, p 0.004 (dropped int02 s0: +6 508) | consistent: holds pair by pair and without the most extreme pair |
| controlled asking vs ensemble, keep everything | 12 | 2 / 5 / 5 | 0 / 0 | −249 | 0.453 | 0.469 | −638, p 0.219 (dropped int01 s1: +4 039) | not distinguishable |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 9 / 0 / 3 | 0 / 0 | +2 138 | 0.004 | 0.004 | +1 860, p 0.008 (dropped int01 s1: +5 199) | consistent: holds pair by pair and without the most extreme pair |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 2 / 2 / 8 | 0 / 0 | −127 | 1.000 | 0.875 | +61, p 1.000 (dropped exp01 s0: −2 195) | not distinguishable |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 3 / 3 / 6 | 0 / 0 | −742 | 1.000 | 0.688 | −33, p 1.000 (dropped exp01 s1: −8 533) | not distinguishable |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 7 / 4 / 1 | 0 / 0 | +256 | 0.549 | 0.577 | +923, p 0.344 (dropped exp01 s1: −7 081) | not distinguishable |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 3 / 5 / 4 | 0 / 0 | −311 | 0.727 | 0.461 | −104, p 1.000 (dropped exp02 s1: −2 585) | not distinguishable |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 3 / 2 / 7 | 0 / 0 | +172 | 1.000 | 0.625 | −78, p 1.000 (dropped int02 s0: +2 915) | not distinguishable |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 2 / 4 / 6 | 0 / 0 | −690 | 0.688 | 0.312 | −118, p 1.000 (dropped int02 s1: −6 975) | not distinguishable |
| AQI without imitation vs ensemble, keep everything | 12 | 0 / 7 / 5 | 0 / 0 | −1 372 | 0.016 | 0.016 | −1 121, p 0.031 (dropped exp01 s1: −4 127) | consistent: holds pair by pair and without the most extreme pair |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 2 / 4 / 6 | 0 / 0 | −630 | 0.688 | 0.562 | −213, p 1.000 (dropped exp02 s1: −5 221) | not distinguishable |
| AQI without imitation vs controlled asking | 12 | 2 / 5 / 5 | 0 / 0 | −1 123 | 0.453 | 0.156 | −740, p 0.688 (dropped exp02 s1: −5 342) | not distinguishable |
| AQI with imitation (limit) vs AQI without imitation | 12 | 11 / 0 / 1 | 0 / 0 | +3 510 | < 0.001 | < 0.001 | +3 239, p 0.002 (dropped exp02 s1: +6 487) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 1 / 9 / 2 | 0 / 0 | −2 229 | 0.021 | 0.014 | −1 814, p 0.039 (dropped int02 s0: −6 789) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 1 / 9 / 2 | 0 / 0 | −2 142 | 0.021 | 0.014 | −1 799, p 0.039 (dropped int02 s0: −5 906) | consistent: holds pair by pair and without the most extreme pair |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 7 / 1 / 4 | 0 / 0 | +2 117 | 0.070 | 0.023 | +1 626, p 0.125 (dropped int01 s0: +7 513) | suggestive, not significant |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 8 / 1 / 3 | 0 / 0 | +2 029 | 0.039 | 0.020 | +1 554, p 0.070 (dropped int01 s0: +7 263) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 3 / 3 / 6 | 0 / 0 | −13 | 1.000 | 1.000 | −392, p 1.000 (dropped exp01 s1: +4 148) | not distinguishable |
| ensemble, no mask vs ensemble, keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −2 915 | 0.070 | 0.023 | −2 304, p 0.125 (dropped int02 s1: −9 632) | suggestive, not significant |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 4 / 3 / 5 | 0 / 0 | +208 | 1.000 | 1.000 | +528, p 0.688 (dropped int00 s0: −3 318) | not distinguishable |
| controlled asking, no mask vs controlled asking | 12 | 2 / 7 / 3 | 0 / 0 | −2 037 | 0.180 | 0.098 | −1 401, p 0.289 (dropped int01 s1: −9 028) | suggestive, not significant |
| controlled asking, mask 0.7 vs controlled asking | 12 | 2 / 2 / 8 | 0 / 0 | +108 | 1.000 | 0.875 | +363, p 1.000 (dropped exp02 s1: −2 694) | not distinguishable |
| controlled asking, no mask vs controlled random requests | 12 | 8 / 3 / 1 | 0 / 0 | +980 | 0.227 | 0.465 | +1 524, p 0.109 (dropped exp02 s1: −4 997) | not distinguishable |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 11 / 0 / 1 | 0 / 0 | +3 125 | < 0.001 | < 0.001 | +2 804, p 0.002 (dropped int01 s1: +6 652) | consistent: holds pair by pair and without the most extreme pair |

*The same comparisons with the ruler check* (first of two checkpoints in a row with at least 8 of 9 poses solved; every run has the same checkpoints, so equal values tie; *not converged* = never reached it):

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 6 / 2 / 4 | 0 / 0 | +500 | 0.289 | 0.641 | +182, p 0.453 (dropped int01 s0: +4 000) | not distinguishable |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 6 / 1 / 5 | 0 / 0 | +1 833 | 0.125 | 0.125 | +1 091, p 0.219 (dropped int02 s1: +10 000) | suggestive, not significant |
| imitate all, limit vs careful: imitate all, limit | 12 | 1 / 7 / 4 | 0 / 0 | −1 500 | 0.070 | 0.055 | −1 091, p 0.125 (dropped int01 s0: −6 000) | suggestive, not significant |
| controlled asking vs controlled random requests | 12 | 9 / 2 / 1 | 0 / 0 | +2 833 | 0.065 | 0.021 | +2 545, p 0.109 (dropped exp00 s0: +6 000) | suggestive, not significant |
| controlled asking vs ensemble, keep everything | 12 | 3 / 5 / 4 | 0 / 0 | −333 | 0.727 | 0.812 | +182, p 1.000 (dropped exp01 s0: −6 000) | not distinguishable |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 9 / 2 / 1 | 1 / 0 | +833 | 0.065 | 0.094 | +2 182, p 0.021 (dropped int02 s1: −14 000) | suggestive, not significant |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 1 / 3 / 8 | 1 / 0 | −1 333 | 0.625 | 0.500 | −182, p 1.000 (dropped int02 s1: −14 000) | not distinguishable |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 3 / 4 / 5 | 0 / 0 | −333 | 1.000 | 0.828 | +364, p 1.000 (dropped exp01 s1: −8 000) | not distinguishable |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 5 / 2 / 5 | 0 / 0 | +0 | 0.453 | 0.766 | +727, p 0.219 (dropped exp01 s1: −8 000) | not distinguishable |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 2 / 6 / 4 | 0 / 0 | −833 | 0.289 | 0.344 | −1 273, p 0.125 (dropped int01 s0: +4 000) | not distinguishable |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 4 / 2 / 6 | 0 / 0 | +333 | 0.688 | 0.688 | +182, p 1.000 (dropped exp00 s0: +2 000) | not distinguishable |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 1 / 6 / 5 | 0 / 0 | −1 333 | 0.125 | 0.156 | −909, p 0.219 (dropped int02 s1: −6 000) | suggestive, not significant |
| AQI without imitation vs ensemble, keep everything | 12 | 2 / 5 / 5 | 0 / 0 | −1 000 | 0.453 | 0.328 | −545, p 0.688 (dropped exp01 s1: −6 000) | not distinguishable |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 4 / 6 / 2 | 0 / 0 | −667 | 0.754 | 0.354 | −364, p 1.000 (dropped exp01 s0: −4 000) | not distinguishable |
| AQI without imitation vs controlled asking | 12 | 4 / 6 / 2 | 0 / 0 | −667 | 0.754 | 0.354 | −364, p 1.000 (dropped exp02 s1: −4 000) | not distinguishable |
| AQI with imitation (limit) vs AQI without imitation | 12 | 9 / 1 / 2 | 1 / 0 | +1 833 | 0.021 | 0.088 | +3 273, p 0.004 (dropped int02 s1: −14 000) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 0 / 7 / 5 | 0 / 0 | −2 833 | 0.016 | 0.016 | −2 000, p 0.031 (dropped int02 s0: −12 000) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 0 / 8 / 4 | 0 / 0 | −2 167 | 0.008 | 0.008 | −1 636, p 0.016 (dropped int02 s0: −8 000) | consistent: holds pair by pair and without the most extreme pair |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 9 / 2 / 1 | 0 / 0 | +2 667 | 0.065 | 0.016 | +2 182, p 0.109 (dropped exp00 s1: +8 000) | suggestive, not significant |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 8 / 2 / 2 | 0 / 0 | +2 000 | 0.109 | 0.059 | +1 455, p 0.180 (dropped exp00 s1: +8 000) | suggestive, not significant |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 8 / 2 / 2 | 0 / 0 | +1 833 | 0.109 | 0.043 | +1 455, p 0.180 (dropped exp01 s1: +6 000) | suggestive, not significant |
| ensemble, no mask vs ensemble, keep everything | 12 | 2 / 6 / 4 | 0 / 0 | −2 000 | 0.289 | 0.172 | −1 273, p 0.453 (dropped int02 s1: −10 000) | not distinguishable |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 3 / 5 / 4 | 0 / 0 | −167 | 0.727 | 0.797 | −727, p 0.453 (dropped int01 s0: +6 000) | not distinguishable |
| controlled asking, no mask vs controlled asking | 12 | 4 / 4 / 4 | 0 / 0 | −1 167 | 1.000 | 0.445 | −545, p 1.000 (dropped exp02 s1: −8 000) | not distinguishable |
| controlled asking, mask 0.7 vs controlled asking | 12 | 4 / 2 / 6 | 0 / 0 | +667 | 0.688 | 0.531 | +182, p 1.000 (dropped exp01 s0: +6 000) | not distinguishable |
| controlled asking, no mask vs controlled random requests | 12 | 6 / 3 / 3 | 0 / 0 | +1 667 | 0.508 | 0.207 | +1 091, p 0.727 (dropped exp00 s0: +8 000) | not distinguishable |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 9 / 0 / 3 | 0 / 0 | +3 500 | 0.004 | 0.004 | +3 091, p 0.008 (dropped exp00 s0: +8 000) | consistent: holds pair by pair and without the most extreme pair |

**Individual runs (cells)**, one row per operator and seed (*ruler per grid point*: one digit per checkpoint = poses solved out of 9, from the first environment-step checkpoint to the end; *help* = operator share of all training steps; *unaided in training* = share of the episodes in the last 6 000 steps solved without a takeover by the stochastic policy)

| run | tier | seed | AULC | success at the end | ruler per grid point | how it ended | steps to convergence | ruler check | help | takeovers | first success without help | unaided in training | final temperature | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `bc-cap_exp00_s0` | expert | 0 | 97.8 % | 100.0 % | `9889999999` (2 000–20 000) | whole budget; would-be stop at 5 200 | 5 200 | ≤ 2 000 | 36 % | 360 | 1 571 | 42 % | 0.0100 | 360 takeovers logged; 24 % careless |
| `bc-cap_exp00_s1` | expert | 1 | 92.2 % | 100.0 % | `5699999999` (2 000–20 000) | whole budget; would-be stop at 5 160 | 5 160 | 6 000 | 41 % | 380 | 2 866 | 37 % | 0.0100 | 380 takeovers logged; 39 % careless |
| `bc-cap_exp01_s0` | expert | 0 | 83.3 % | 100.0 % | `0688989999` (2 000–20 000) | whole budget; would-be stop at 5 033 | 5 033 | 6 000 | 41 % | 360 | 2 975 | 31 % | 0.0100 | 360 takeovers logged; 41 % careless |
| `bc-cap_exp01_s1` | expert | 1 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 192 | 5 192 | 4 000 | 41 % | 364 | 3 142 | 35 % | 0.0100 | 364 takeovers logged; 41 % careless |
| `bc-cap_exp02_s0` | expert | 0 | 88.9 % | 100.0 % | `0998999999` (2 000–20 000) | whole budget; would-be stop at 5 244 | 5 244 | 4 000 | 40 % | 376 | 3 217 | 22 % | 0.0100 | 376 takeovers logged; 35 % careless |
| `bc-cap_exp02_s1` | expert | 1 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 6 470 | 6 470 | 4 000 | 40 % | 359 | 4 416 | 41 % | 0.0100 | 359 takeovers logged; 37 % careless |
| `bc-cap_int00_s0` | intermediate | 0 | 86.7 % | 96.3 % | `2788999899` (2 000–20 000) | whole budget; would-be stop at 8 711 | 8 711 | 6 000 | 42 % | 232 | 6 689 | 19 % | 0.0100 | 232 takeovers logged; 42 % careless |
| `bc-cap_int00_s1` | intermediate | 1 | 75.6 % | 100.0 % | `0288887999` (2 000–20 000) | whole budget; would-be stop at 7 349 | 7 349 | 6 000 | 40 % | 226 | 2 446 | 16 % | 0.0100 | 226 takeovers logged; 44 % careless |
| `bc-cap_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0324999999` (2 000–20 000) | whole budget; would-be stop at 10 113 | 10 113 | 10 000 | 40 % | 226 | 6 021 | 25 % | 0.0100 | 226 takeovers logged; 33 % careless |
| `bc-cap_int01_s1` | intermediate | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 133 | 5 133 | 4 000 | 39 % | 228 | 2 454 | 34 % | 0.0100 | 228 takeovers logged; 34 % careless |
| `bc-cap_int02_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0898989999` (2 000–20 000) | whole budget; would-be stop at 5 403 | 5 403 | 4 000 | 36 % | 201 | 3 256 | 39 % | 0.0100 | 201 takeovers logged; 41 % careless |
| `bc-cap_int02_s1` | intermediate | 1 | 75.6 % | 85.2 % | `1688868896` (2 000–20 000) | whole budget; would-be stop at 9 936 | 9 936 | 6 000 | 47 % | 229 | 7 832 | 18 % | 0.0100 | 229 takeovers logged; 56 % careless |
| `bc-discard-cap_exp00_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 093 | 5 093 | ≤ 2 000 | 33 % | 351 | 2 243 | 56 % | 0.0100 | 351 takeovers logged; 24 % careless; 134 dropped (43 % of them careless); by score_filter 134 |
| `bc-discard-cap_exp00_s1` | expert | 1 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 7 253 | 7 253 | 6 000 | 40 % | 358 | 2 580 | 45 % | 0.0100 | 358 takeovers logged; 39 % careless; 112 dropped (70 % of them careless); by score_filter 112 |
| `bc-discard-cap_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 031 | 5 031 | 4 000 | 36 % | 340 | 1 888 | 48 % | 0.0100 | 340 takeovers logged; 41 % careless; 122 dropped (63 % of them careless); by score_filter 122 |
| `bc-discard-cap_exp01_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 100 | 5 100 | 4 000 | 36 % | 342 | 2 622 | 49 % | 0.0100 | 342 takeovers logged; 42 % careless; 129 dropped (68 % of them careless); by score_filter 129 |
| `bc-discard-cap_exp02_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 135 | 5 135 | ≤ 2 000 | 39 % | 372 | 3 064 | 43 % | 0.0100 | 372 takeovers logged; 35 % careless; 139 dropped (72 % of them careless); by score_filter 139 |
| `bc-discard-cap_exp02_s1` | expert | 1 | 97.8 % | 100.0 % | `8989999999` (2 000–20 000) | whole budget; would-be stop at 5 084 | 5 084 | ≤ 2 000 | 31 % | 300 | 2 070 | 57 % | 0.0100 | 300 takeovers logged; 36 % careless; 107 dropped (72 % of them careless); by score_filter 107 |
| `bc-discard-cap_int00_s0` | intermediate | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 067 | 5 067 | 4 000 | 37 % | 230 | 1 319 | 43 % | 0.0100 | 230 takeovers logged; 43 % careless; 91 dropped (73 % of them careless); by score_filter 91 |
| `bc-discard-cap_int00_s1` | intermediate | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 535 | 5 535 | 4 000 | 39 % | 233 | 3 529 | 35 % | 0.0100 | 233 takeovers logged; 43 % careless; 87 dropped (68 % of them careless); by score_filter 87 |
| `bc-discard-cap_int01_s0` | intermediate | 0 | 91.1 % | 100.0 % | `5689999999` (2 000–20 000) | whole budget; would-be stop at 9 162 | 9 162 | 6 000 | 37 % | 216 | 3 058 | 45 % | 0.0100 | 216 takeovers logged; 33 % careless; 69 dropped (58 % of them careless); by score_filter 69 |
| `bc-discard-cap_int01_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 5 343 | 5 343 | 8 000 | 40 % | 237 | 3 268 | 39 % | 0.0100 | 237 takeovers logged; 36 % careless; 94 dropped (51 % of them careless); by score_filter 94 |
| `bc-discard-cap_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0469999999` (2 000–20 000) | whole budget; would-be stop at 5 222 | 5 222 | 8 000 | 37 % | 206 | 1 392 | 45 % | 0.0100 | 206 takeovers logged; 42 % careless; 76 dropped (66 % of them careless); by score_filter 76 |
| `bc-discard-cap_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0189999999` (2 000–20 000) | whole budget; would-be stop at 5 044 | 5 044 | 6 000 | 45 % | 237 | 3 006 | 15 % | 0.0100 | 237 takeovers logged; 56 % careless; 96 dropped (79 % of them careless); by score_filter 96 |
| `bc-random-cap_exp00_s0` | expert | 0 | 97.8 % | 100.0 % | `9889999999` (2 000–20 000) | whole budget; would-be stop at 5 228 | 5 228 | ≤ 2 000 | 41 % | 402 | 2 606 | 37 % | 0.0100 | 402 takeovers logged; 22 % careless; 163 dropped (22 % of them careless); by random_filter 163 |
| `bc-random-cap_exp00_s1` | expert | 1 | 94.4 % | 100.0 % | `7798999999` (2 000–20 000) | whole budget; would-be stop at 5 215 | 5 215 | 6 000 | 44 % | 380 | 2 622 | 15 % | 0.0100 | 380 takeovers logged; 39 % careless; 156 dropped (44 % of them careless); by random_filter 156 |
| `bc-random-cap_exp01_s0` | expert | 0 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 7 103 | 7 103 | 4 000 | 42 % | 383 | 2 670 | 25 % | 0.0100 | 383 takeovers logged; 41 % careless; 164 dropped (37 % of them careless); by random_filter 164 |
| `bc-random-cap_exp01_s1` | expert | 1 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 6 886 | 6 886 | 6 000 | 37 % | 338 | 4 849 | 35 % | 0.0100 | 338 takeovers logged; 42 % careless; 143 dropped (39 % of them careless); by random_filter 143 |
| `bc-random-cap_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `9899899999` (2 000–20 000) | whole budget; would-be stop at 5 035 | 5 035 | ≤ 2 000 | 39 % | 361 | 1 789 | 25 % | 0.0100 | 361 takeovers logged; 37 % careless; 154 dropped (41 % of them careless); by random_filter 154 |
| `bc-random-cap_exp02_s1` | expert | 1 | 77.8 % | 100.0 % | `0089899999` (2 000–20 000) | whole budget; would-be stop at 12 212 | 12 212 | 6 000 | 41 % | 345 | 10 200 | 21 % | 0.0100 | 345 takeovers logged; 38 % careless; 144 dropped (32 % of them careless); by random_filter 144 |
| `bc-random-cap_int00_s0` | intermediate | 0 | 73.3 % | 88.9 % | `5189568789` (2 000–20 000) | whole budget; would-be stop at 7 264 | 7 264 | 6 000 | 43 % | 240 | 2 174 | 39 % | 0.0100 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 240 takeovers logged; 42 % careless; 104 dropped (40 % of them careless); by random_filter 104 |
| `bc-random-cap_int00_s1` | intermediate | 1 | 84.4 % | 100.0 % | `0769999999` (2 000–20 000) | whole budget; would-be stop at 5 475 | 5 475 | 8 000 | 40 % | 228 | 2 424 | 24 % | 0.0100 | 228 takeovers logged; 44 % careless; 99 dropped (47 % of them careless); by random_filter 99 |
| `bc-random-cap_int01_s0` | intermediate | 0 | 64.4 % | 96.3 % | `0016997998` (2 000–20 000) | whole budget; would-be stop at 12 495 | 12 495 | 10 000 | 40 % | 235 | 4 248 | 30 % | 0.0100 | 235 takeovers logged; 32 % careless; 100 dropped (34 % of them careless); by random_filter 100 |
| `bc-random-cap_int01_s1` | intermediate | 1 | 85.6 % | 96.3 % | `2778999899` (2 000–20 000) | whole budget; would-be stop at 9 381 | 9 381 | 8 000 | 41 % | 240 | 5 097 | 25 % | 0.0100 | 240 takeovers logged; 36 % careless; 103 dropped (35 % of them careless); by random_filter 103 |
| `bc-random-cap_int02_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0989898999` (2 000–20 000) | whole budget; would-be stop at 7 994 | 7 994 | 4 000 | 35 % | 202 | 3 796 | 28 % | 0.0100 | 202 takeovers logged; 41 % careless; 87 dropped (49 % of them careless); by random_filter 87 |
| `bc-random-cap_int02_s1` | intermediate | 1 | 76.7 % | 92.6 % | `0797786988` (2 000–20 000) | whole budget; would-be stop at 7 001 | 7 001 | 16 000 | 43 % | 228 | 4 743 | 9 % | 0.0100 | 228 takeovers logged; 56 % careless; 98 dropped (57 % of them careless); by random_filter 98 |
| `careful/bc-cap_exp00_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 085 | 5 085 | 4 000 | 26 % | 333 | 2 040 | 56 % | 0.0100 | 333 takeovers logged |
| `careful/bc-cap_exp00_s1` | expert | 1 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 013 | 5 013 | 4 000 | 29 % | 371 | 1 425 | 48 % | 0.0100 | 371 takeovers logged |
| `careful/bc-cap_exp01_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 063 | 5 063 | ≤ 2 000 | 23 % | 313 | 2 581 | 56 % | 0.0100 | 313 takeovers logged |
| `careful/bc-cap_exp01_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 693 | 5 693 | 4 000 | 25 % | 347 | 3 687 | 46 % | 0.0100 | 347 takeovers logged |
| `careful/bc-cap_exp02_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 062 | 5 062 | ≤ 2 000 | 26 % | 342 | 2 276 | 58 % | 0.0100 | 342 takeovers logged |
| `careful/bc-cap_exp02_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 7 094 | 7 094 | ≤ 2 000 | 29 % | 348 | 2 438 | 51 % | 0.0100 | 348 takeovers logged |
| `careful/bc-cap_int00_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0799899999` (2 000–20 000) | whole budget; would-be stop at 7 287 | 7 287 | 6 000 | 32 % | 237 | 2 806 | 45 % | 0.0100 | 237 takeovers logged |
| `careful/bc-cap_int00_s1` | intermediate | 1 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 6 060 | 6 060 | 4 000 | 33 % | 227 | 4 023 | 52 % | 0.0100 | 227 takeovers logged |
| `careful/bc-cap_int01_s0` | intermediate | 0 | 91.1 % | 100.0 % | `1999999999` (2 000–20 000) | whole budget; would-be stop at 5 233 | 5 233 | 4 000 | 32 % | 225 | 3 147 | 45 % | 0.0100 | 225 takeovers logged |
| `careful/bc-cap_int01_s1` | intermediate | 1 | 96.7 % | 100.0 % | `7899999999` (2 000–20 000) | whole budget; would-be stop at 5 945 | 5 945 | 4 000 | 28 % | 208 | 3 689 | 53 % | 0.0100 | 208 takeovers logged |
| `careful/bc-cap_int02_s0` | intermediate | 0 | 87.8 % | 100.0 % | `0898999999` (2 000–20 000) | whole budget; would-be stop at 5 187 | 5 187 | 4 000 | 32 % | 198 | 2 189 | 47 % | 0.0100 | 198 takeovers logged |
| `careful/bc-cap_int02_s1` | intermediate | 1 | 94.4 % | 100.0 % | `6898999999` (2 000–20 000) | whole budget; would-be stop at 5 583; retried: the first attempt diverged (NaN within 100 learner steps) | 5 583 | 4 000 | 33 % | 223 | 3 549 | 51 % | 0.0100 | 223 takeovers logged |
| `random-ctrl_exp00_s0` | expert | 0 | 61.1 % | 100.0 % | `0102799999` (2 000–20 000) | whole budget; would-be stop at 10 322 | 10 322 | 12 000 | 26 % | 451 | 8 313 | 61 % | 0.0007 | 451 takeovers logged; 90 % requested; 25 % careless |
| `random-ctrl_exp00_s1` | expert | 1 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 13 098 | 13 098 | 12 000 | 26 % | 456 | 11 079 | 62 % | 0.0006 | 456 takeovers logged; 90 % requested; 38 % careless |
| `random-ctrl_exp01_s0` | expert | 0 | 71.1 % | 100.0 % | `0028999999` (2 000–20 000) | whole budget; would-be stop at 9 265 | 9 265 | 8 000 | 26 % | 456 | 7 226 | 61 % | 0.0007 | 456 takeovers logged; 87 % requested; 40 % careless |
| `random-ctrl_exp01_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 634 | 7 634 | 6 000 | 26 % | 474 | 5 611 | 62 % | 0.0008 | 474 takeovers logged; 84 % requested; 44 % careless |
| `random-ctrl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 10 333 | 10 333 | 6 000 | 26 % | 461 | 6 262 | 65 % | 0.0007 | 461 takeovers logged; 87 % requested; 35 % careless |
| `random-ctrl_exp02_s1` | expert | 1 | 78.9 % | 100.0 % | `0099998999` (2 000–20 000) | whole budget; would-be stop at 8 409 | 8 409 | 6 000 | 26 % | 459 | 6 384 | 64 % | 0.0008 | 459 takeovers logged; 85 % requested; 40 % careless |
| `random-ctrl_int00_s0` | intermediate | 0 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 12 903 | 12 903 | 12 000 | 25 % | 328 | 10 894 | 74 % | 0.0007 | 328 takeovers logged; 46 % requested; 47 % careless |
| `random-ctrl_int00_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0009499999` (2 000–20 000) | whole budget; would-be stop at 12 087 | 12 087 | 12 000 | 25 % | 321 | 8 045 | 75 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 321 takeovers logged; 43 % requested; 40 % careless |
| `random-ctrl_int01_s0` | intermediate | 0 | 51.1 % | 100.0 % | `0000298999` (2 000–20 000) | whole budget; would-be stop at 11 465 | 11 465 | 12 000 | 25 % | 346 | 9 462 | 70 % | 0.0007 | 346 takeovers logged; 54 % requested; 42 % careless |
| `random-ctrl_int01_s1` | intermediate | 1 | 53.3 % | 100.0 % | `0000498999` (2 000–20 000) | whole budget; would-be stop at 12 971 | 12 971 | 12 000 | 25 % | 312 | 10 765 | 75 % | 0.0006 | 312 takeovers logged; 52 % requested; 35 % careless |
| `random-ctrl_int02_s0` | intermediate | 0 | 60.0 % | 100.0 % | `0001899999` (2 000–20 000) | whole budget; would-be stop at 14 240 | 14 240 | 10 000 | 25 % | 316 | 10 035 | 74 % | 0.0006 | 316 takeovers logged; 50 % requested; 44 % careless |
| `random-ctrl_int02_s1` | intermediate | 1 | 53.3 % | 100.0 % | `0000489999` (2 000–20 000) | whole budget; would-be stop at 11 704 | 11 704 | 12 000 | 26 % | 315 | 9 689 | 74 % | 0.0006 | 315 takeovers logged; 52 % requested; 47 % careless |
| `asks-ctrl_exp00_s0` | expert | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 8 584 | 8 584 | 6 000 | 26 % | 393 | 6 392 | 70 % | 0.0007 | 393 takeovers logged; 80 % requested; 22 % careless |
| `asks-ctrl_exp00_s1` | expert | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 7 881 | 7 881 | 8 000 | 26 % | 368 | 5 855 | 69 % | 0.0006 | 368 takeovers logged; 82 % requested; 39 % careless |
| `asks-ctrl_exp01_s0` | expert | 0 | 76.7 % | 100.0 % | `0269799999` (2 000–20 000) | whole budget; would-be stop at 7 437 | 7 437 | 12 000 | 27 % | 398 | 5 426 | 65 % | 0.0006 | 398 takeovers logged; 79 % requested; 42 % careless |
| `asks-ctrl_exp01_s1` | expert | 1 | 87.8 % | 100.0 % | `3968899999` (2 000–20 000) | whole budget; would-be stop at 7 377 | 7 377 | 8 000 | 26 % | 369 | 5 098 | 67 % | 0.0007 | 369 takeovers logged; 80 % requested; 41 % careless |
| `asks-ctrl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 190 | 7 190 | 6 000 | 26 % | 383 | 5 160 | 73 % | 0.0005 | 383 takeovers logged; 81 % requested; 35 % careless |
| `asks-ctrl_exp02_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 6 490 | 6 490 | 4 000 | 27 % | 396 | 4 355 | 71 % | 0.0006 | 396 takeovers logged; 82 % requested; 37 % careless |
| `asks-ctrl_int00_s0` | intermediate | 0 | 73.3 % | 100.0 % | `0129999999` (2 000–20 000) | whole budget; would-be stop at 9 661 | 9 661 | 8 000 | 25 % | 285 | 5 357 | 80 % | 0.0007 | 285 takeovers logged; 38 % requested; 47 % careless |
| `asks-ctrl_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 037 | 8 037 | 6 000 | 25 % | 250 | 6 017 | 79 % | 0.0006 | 250 takeovers logged; 39 % requested; 45 % careless |
| `asks-ctrl_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 870 | 10 870 | 8 000 | 26 % | 265 | 6 771 | 73 % | 0.0007 | 265 takeovers logged; 47 % requested; 32 % careless |
| `asks-ctrl_int01_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 083 | 7 083 | 6 000 | 25 % | 267 | 3 077 | 81 % | 0.0007 | 267 takeovers logged; 44 % requested; 34 % careless |
| `asks-ctrl_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 732 | 7 732 | 6 000 | 25 % | 246 | 5 719 | 81 % | 0.0007 | 246 takeovers logged; 30 % requested; 43 % careless |
| `asks-ctrl_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 9 886 | 9 886 | 8 000 | 26 % | 259 | 7 662 | 76 % | 0.0007 | 259 takeovers logged; 36 % requested; 55 % careless |
| `keepall_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 756 | 6 756 | 6 000 | 45 % | 395 | 4 744 | 73 % | 0.0007 | 395 takeovers logged; 22 % careless |
| `keepall_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `1089999999` (2 000–20 000) | whole budget; would-be stop at 8 434 | 8 434 | 6 000 | 51 % | 384 | 6 328 | 53 % | 0.0007 | 384 takeovers logged; 39 % careless |
| `keepall_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 008 | 7 008 | 6 000 | 49 % | 406 | 5 009 | 64 % | 0.0007 | 406 takeovers logged; 42 % careless |
| `keepall_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 641 | 5 641 | 4 000 | 47 % | 392 | 3 579 | 70 % | 0.0007 | 392 takeovers logged; 40 % careless |
| `keepall_exp02_s0` | expert | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 218 | 7 218 | 6 000 | 50 % | 427 | 5 213 | 53 % | 0.0007 | 427 takeovers logged; 34 % careless |
| `keepall_exp02_s1` | expert | 1 | 85.6 % | 100.0 % | `0698999999` (2 000–20 000) | whole budget; would-be stop at 7 776 | 7 776 | 6 000 | 53 % | 424 | 3 737 | 52 % | 0.0008 | 424 takeovers logged; 38 % careless |
| `keepall_int00_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 7 682 | 7 682 | 6 000 | 34 % | 169 | 5 645 | 91 % | 0.0007 | 169 takeovers logged; 39 % careless |
| `keepall_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 151 | 8 151 | 6 000 | 31 % | 153 | 6 095 | 97 % | 0.0007 | 153 takeovers logged; 39 % careless |
| `keepall_int01_s0` | intermediate | 0 | 67.8 % | 100.0 % | `0019789999` (2 000–20 000) | whole budget; would-be stop at 9 608 | 9 608 | 12 000 | 35 % | 176 | 3 343 | 93 % | 0.0007 | 176 takeovers logged; 32 % careless |
| `keepall_int01_s1` | intermediate | 1 | 55.6 % | 100.0 % | `0000698999` (2 000–20 000) | whole budget; would-be stop at 11 122 | 11 122 | 12 000 | 34 % | 173 | 9 121 | 88 % | 0.0007 | 173 takeovers logged; 34 % careless |
| `keepall_int02_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 8 056 | 8 056 | 6 000 | 29 % | 150 | 4 005 | 95 % | 0.0006 | 150 takeovers logged; 43 % careless |
| `keepall_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 793 | 7 793 | 6 000 | 34 % | 168 | 3 793 | 91 % | 0.0007 | 168 takeovers logged; 56 % careless |
| `aqi-ctrl-cap_exp00_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 551 | 5 551 | ≤ 2 000 | 26 % | 335 | 3 538 | 46 % | 0.0100 | 335 takeovers logged; 92 % requested; 23 % careless; 122 dropped (42 % of them careless); by score_filter 122 |
| `aqi-ctrl-cap_exp00_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 082 | 5 082 | 4 000 | 26 % | 351 | 2 910 | 42 % | 0.0100 | 351 takeovers logged; 93 % requested; 38 % careless; 118 dropped (71 % of them careless); by score_filter 118 |
| `aqi-ctrl-cap_exp01_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 7 226 | 7 226 | 4 000 | 25 % | 314 | 2 275 | 62 % | 0.0100 | 314 takeovers logged; 91 % requested; 41 % careless; 113 dropped (73 % of them careless); by score_filter 113 |
| `aqi-ctrl-cap_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 248 | 5 248 | 4 000 | 26 % | 327 | 2 369 | 54 % | 0.0100 | 327 takeovers logged; 94 % requested; 43 % careless; 120 dropped (70 % of them careless); by score_filter 120 |
| `aqi-ctrl-cap_exp02_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 120 | 5 120 | 4 000 | 26 % | 337 | 3 118 | 57 % | 0.0100 | 337 takeovers logged; 94 % requested; 36 % careless; 124 dropped (70 % of them careless); by score_filter 124 |
| `aqi-ctrl-cap_exp02_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 345 | 5 345 | 4 000 | 25 % | 338 | 2 243 | 44 % | 0.0100 | 338 takeovers logged; 92 % requested; 39 % careless; 124 dropped (65 % of them careless); by score_filter 124 |
| `aqi-ctrl-cap_int00_s0` | intermediate | 0 | 95.6 % | 100.0 % | `5999999999` (2 000–20 000) | whole budget; would-be stop at 5 345 | 5 345 | 4 000 | 26 % | 267 | 2 420 | 27 % | 0.0100 | 267 takeovers logged; 60 % requested; 46 % careless; 105 dropped (56 % of them careless); by score_filter 105 |
| `aqi-ctrl-cap_int00_s1` | intermediate | 1 | 87.8 % | 100.0 % | `0898999999` (2 000–20 000) | whole budget; would-be stop at 5 354 | 5 354 | 4 000 | 26 % | 283 | 2 563 | 18 % | 0.0100 | 283 takeovers logged; 62 % requested; 40 % careless; 105 dropped (52 % of them careless); by score_filter 105 |
| `aqi-ctrl-cap_int01_s0` | intermediate | 0 | 87.8 % | 100.0 % | `5698879999` (2 000–20 000) | whole budget; would-be stop at 7 190 | 7 190 | 6 000 | 26 % | 244 | 947 | 20 % | 0.0100 | 244 takeovers logged; 63 % requested; 31 % careless; 77 dropped (30 % of them careless); by score_filter 77 |
| `aqi-ctrl-cap_int01_s1` | intermediate | 1 | 85.6 % | 96.3 % | `0979899998` (2 000–20 000) | whole budget; would-be stop at 5 923 | 5 923 | 8 000 | 26 % | 259 | 3 807 | 13 % | 0.0100 | 259 takeovers logged; 65 % requested; 35 % careless; 91 dropped (47 % of them careless); by score_filter 91 |
| `aqi-ctrl-cap_int02_s0` | intermediate | 0 | 82.2 % | 100.0 % | `0849899999` (2 000–20 000) | whole budget; would-be stop at 5 160 | 5 160 | 8 000 | 26 % | 206 | 2 465 | 10 % | 0.0100 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 206 takeovers logged; 50 % requested; 42 % careless; 71 dropped (51 % of them careless); by score_filter 71 |
| `aqi-ctrl-cap_int02_s1` | intermediate | 1 | 67.8 % | 74.1 % | `0975767677` (2 000–20 000) | whole budget; would-be stop at 7 047 | 7 047 | not reached | 25 % | 207 | 5 021 | 0 % | 0.0100 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 207 takeovers logged; 52 % requested; 54 % careless; 69 dropped (55 % of them careless); by score_filter 69 |
| `discard_exp00_s0` | expert | 0 | 87.8 % | 100.0 % | `2599999999` (2 000–20 000) | whole budget; would-be stop at 6 978 | 6 978 | 6 000 | 46 % | 384 | 4 958 | 69 % | 0.0007 | 384 takeovers logged; 23 % careless; 164 dropped (31 % of them careless); by score_filter 164 |
| `discard_exp00_s1` | expert | 1 | 91.1 % | 100.0 % | `1999999999` (2 000–20 000) | whole budget; would-be stop at 5 156 | 5 156 | 4 000 | 59 % | 467 | 2 234 | 53 % | 0.0007 | 467 takeovers logged; 37 % careless; 190 dropped (43 % of them careless); by score_filter 190 |
| `discard_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `1098999999` (2 000–20 000) | whole budget; would-be stop at 7 420 | 7 420 | 6 000 | 48 % | 380 | 5 408 | 61 % | 0.0007 | 380 takeovers logged; 41 % careless; 158 dropped (54 % of them careless); by score_filter 158 |
| `discard_exp01_s1` | expert | 1 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 14 174 | 14 174 | 12 000 | 54 % | 370 | 12 137 | 51 % | 0.0007 | 370 takeovers logged; 41 % careless; 127 dropped (63 % of them careless); by score_filter 127 |
| `discard_exp02_s0` | expert | 0 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 10 465 | 10 465 | 8 000 | 43 % | 358 | 8 450 | 55 % | 0.0008 | 358 takeovers logged; 37 % careless; 160 dropped (57 % of them careless); by score_filter 160 |
| `discard_exp02_s1` | expert | 1 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 6 611 | 6 611 | 6 000 | 54 % | 411 | 4 548 | 67 % | 0.0007 | 411 takeovers logged; 38 % careless; 165 dropped (59 % of them careless); by score_filter 165 |
| `discard_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 503 | 8 503 | 8 000 | 30 % | 165 | 6 428 | 93 % | 0.0007 | 165 takeovers logged; 40 % careless; 61 dropped (54 % of them careless); by score_filter 61 |
| `discard_int00_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 7 088 | 7 088 | 8 000 | 35 % | 181 | 5 039 | 94 % | 0.0007 | 181 takeovers logged; 41 % careless; 71 dropped (69 % of them careless); by score_filter 71 |
| `discard_int01_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 11 447 | 11 447 | 6 000 | 32 % | 180 | 5 327 | 91 % | 0.0007 | 180 takeovers logged; 33 % careless; 71 dropped (35 % of them careless); by score_filter 71 |
| `discard_int01_s1` | intermediate | 1 | 62.2 % | 100.0 % | `0012989999` (2 000–20 000) | whole budget; would-be stop at 10 604 | 10 604 | 10 000 | 30 % | 148 | 8 596 | 96 % | 0.0008 | 148 takeovers logged; 32 % careless; 45 dropped (60 % of them careless); by score_filter 45 |
| `discard_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 245 | 7 245 | 6 000 | 30 % | 155 | 1 479 | 96 % | 0.0007 | 155 takeovers logged; 42 % careless; 59 dropped (56 % of them careless); by score_filter 59 |
| `discard_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 452 | 8 452 | 6 000 | 32 % | 166 | 6 326 | 92 % | 0.0006 | 166 takeovers logged; 57 % careless; 72 dropped (76 % of them careless); by score_filter 72 |
| `discard-random_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `2499999999` (2 000–20 000) | whole budget; would-be stop at 5 603 | 5 603 | 6 000 | 45 % | 391 | 3 604 | 74 % | 0.0006 | 391 takeovers logged; 23 % careless; 166 dropped (22 % of them careless); by random_filter 166 |
| `discard-random_exp00_s1` | expert | 1 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 263 | 6 263 | 6 000 | 48 % | 411 | 4 247 | 61 % | 0.0006 | 411 takeovers logged; 39 % careless; 174 dropped (42 % of them careless); by random_filter 174 |
| `discard-random_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 182 | 5 182 | 4 000 | 51 % | 406 | 3 172 | 73 % | 0.0007 | 406 takeovers logged; 42 % careless; 166 dropped (37 % of them careless); by random_filter 166 |
| `discard-random_exp01_s1` | expert | 1 | 88.9 % | 100.0 % | `0999899999` (2 000–20 000) | whole budget; would-be stop at 7 093 | 7 093 | 4 000 | 51 % | 404 | 2 630 | 61 % | 0.0007 | 404 takeovers logged; 41 % careless; 168 dropped (38 % of them careless); by random_filter 168 |
| `discard-random_exp02_s0` | expert | 0 | 62.2 % | 100.0 % | `0002999999` (2 000–20 000) | whole budget; would-be stop at 11 867 | 11 867 | 10 000 | 52 % | 396 | 9 857 | 57 % | 0.0007 | 396 takeovers logged; 35 % careless; 168 dropped (39 % of them careless); by random_filter 168 |
| `discard-random_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 619 | 8 619 | 6 000 | 42 % | 363 | 6 614 | 70 % | 0.0007 | 363 takeovers logged; 37 % careless; 151 dropped (32 % of them careless); by random_filter 151 |
| `discard-random_int00_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 10 109 | 10 109 | 8 000 | 33 % | 174 | 6 089 | 93 % | 0.0007 | 174 takeovers logged; 39 % careless; 74 dropped (36 % of them careless); by random_filter 74 |
| `discard-random_int00_s1` | intermediate | 1 | 67.8 % | 100.0 % | `0008989999` (2 000–20 000) | whole budget; would-be stop at 12 820 | 12 820 | 8 000 | 32 % | 167 | 8 756 | 95 % | 0.0007 | 167 takeovers logged; 39 % careless; 74 dropped (39 % of them careless); by random_filter 74 |
| `discard-random_int01_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 10 061 | 10 061 | 8 000 | 32 % | 173 | 5 828 | 90 % | 0.0007 | 173 takeovers logged; 31 % careless; 74 dropped (32 % of them careless); by random_filter 74 |
| `discard-random_int01_s1` | intermediate | 1 | 60.0 % | 100.0 % | `0000999999` (2 000–20 000) | whole budget; would-be stop at 10 493 | 10 493 | 10 000 | 29 % | 145 | 8 485 | 96 % | 0.0007 | 145 takeovers logged; 33 % careless; 66 dropped (36 % of them careless); by random_filter 66 |
| `discard-random_int02_s0` | intermediate | 0 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 8 373 | 8 373 | 8 000 | 37 % | 183 | 6 182 | 90 % | 0.0007 | 183 takeovers logged; 43 % careless; 81 dropped (52 % of them careless); by random_filter 81 |
| `discard-random_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 733 | 10 733 | 8 000 | 34 % | 172 | 6 722 | 95 % | 0.0006 | 172 takeovers logged; 55 % careless; 73 dropped (59 % of them careless); by random_filter 73 |
| `reweight_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 668 | 5 668 | 4 000 | 44 % | 395 | 3 640 | 76 % | 0.0006 | 395 takeovers logged; 22 % careless |
| `reweight_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 079 | 7 079 | 6 000 | 50 % | 416 | 5 071 | 68 % | 0.0007 | 416 takeovers logged; 39 % careless |
| `reweight_exp01_s0` | expert | 0 | 83.3 % | 100.0 % | `1569999999` (2 000–20 000) | whole budget; would-be stop at 6 398 | 6 398 | 8 000 | 46 % | 362 | 4 273 | 77 % | 0.0007 | 362 takeovers logged; 41 % careless |
| `reweight_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 6 749 | 6 749 | 6 000 | 42 % | 337 | 4 727 | 76 % | 0.0007 | 337 takeovers logged; 42 % careless |
| `reweight_exp02_s0` | expert | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 453 | 9 453 | 8 000 | 50 % | 405 | 7 418 | 50 % | 0.0006 | 405 takeovers logged; 34 % careless |
| `reweight_exp02_s1` | expert | 1 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 10 361 | 10 361 | 6 000 | 53 % | 399 | 6 165 | 48 % | 0.0008 | 399 takeovers logged; 38 % careless |
| `reweight_int00_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 7 416 | 7 416 | 8 000 | 33 % | 186 | 5 404 | 94 % | 0.0006 | 186 takeovers logged; 40 % careless |
| `reweight_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 836 | 7 836 | 6 000 | 34 % | 191 | 5 769 | 93 % | 0.0007 | 191 takeovers logged; 40 % careless |
| `reweight_int01_s0` | intermediate | 0 | 73.3 % | 100.0 % | `0049899999` (2 000–20 000) | whole budget; would-be stop at 10 064 | 10 064 | 8 000 | 28 % | 146 | 7 933 | 93 % | 0.0006 | 146 takeovers logged; 34 % careless |
| `reweight_int01_s1` | intermediate | 1 | 54.4 % | 100.0 % | `0000499999` (2 000–20 000) | whole budget; would-be stop at 12 127 | 12 127 | 12 000 | 32 % | 168 | 10 106 | 89 % | 0.0007 | 168 takeovers logged; 32 % careless |
| `reweight_int02_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0087999999` (2 000–20 000) | whole budget; would-be stop at 6 633 | 6 633 | 10 000 | 27 % | 142 | 4 627 | 94 % | 0.0006 | 142 takeovers logged; 41 % careless |
| `reweight_int02_s1` | intermediate | 1 | 66.7 % | 100.0 % | `0015999999` (2 000–20 000) | whole budget; would-be stop at 9 191 | 9 191 | 10 000 | 31 % | 164 | 2 531 | 95 % | 0.0007 | 164 takeovers logged; 56 % careless |
| `outcome_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 8 166 | 8 166 | 4 000 | 48 % | 408 | 4 137 | 70 % | 0.0007 | 408 takeovers logged; 24 % careless; 45 dropped (69 % of them careless); by outcome_filter 45 |
| `outcome_exp00_s1` | expert | 1 | 81.1 % | 100.0 % | `0298999999` (2 000–20 000) | whole budget; would-be stop at 7 573 | 7 573 | 6 000 | 52 % | 385 | 5 550 | 63 % | 0.0007 | 385 takeovers logged; 38 % careless; 85 dropped (65 % of them careless); by outcome_filter 85 |
| `outcome_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `2699999999` (2 000–20 000) | whole budget; would-be stop at 7 924 | 7 924 | 6 000 | 48 % | 394 | 3 725 | 69 % | 0.0007 | 394 takeovers logged; 42 % careless; 23 dropped (65 % of them careless); by outcome_filter 23 |
| `outcome_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 446 | 6 446 | 4 000 | 49 % | 410 | 4 447 | 68 % | 0.0007 | 410 takeovers logged; 42 % careless; 24 dropped (67 % of them careless); by outcome_filter 24 |
| `outcome_exp02_s0` | expert | 0 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 8 825 | 8 825 | 8 000 | 46 % | 375 | 6 796 | 65 % | 0.0006 | 375 takeovers logged; 35 % careless; 35 dropped (60 % of them careless); by outcome_filter 35 |
| `outcome_exp02_s1` | expert | 1 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 6 765 | 6 765 | 6 000 | 52 % | 428 | 4 714 | 61 % | 0.0007 | 428 takeovers logged; 38 % careless; 50 dropped (62 % of them careless); by outcome_filter 50 |
| `outcome_int00_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 5 646 | 5 646 | 6 000 | 27 % | 148 | 3 610 | 94 % | 0.0007 | 148 takeovers logged; 42 % careless; 22 dropped (68 % of them careless); by outcome_filter 22 |
| `outcome_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 299 | 7 299 | 6 000 | 28 % | 148 | 5 208 | 97 % | 0.0006 | 148 takeovers logged; 41 % careless; 37 dropped (51 % of them careless); by outcome_filter 37 |
| `outcome_int01_s0` | intermediate | 0 | 65.6 % | 100.0 % | `0005999999` (2 000–20 000) | whole budget; would-be stop at 10 181 | 10 181 | 10 000 | 35 % | 178 | 7 973 | 89 % | 0.0007 | 178 takeovers logged; 33 % careless; 57 dropped (54 % of them careless); by outcome_filter 57 |
| `outcome_int01_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0026999999` (2 000–20 000) | whole budget; would-be stop at 11 126 | 11 126 | 10 000 | 29 % | 152 | 7 119 | 93 % | 0.0006 | 152 takeovers logged; 33 % careless; 37 dropped (27 % of them careless); by outcome_filter 37 |
| `outcome_int02_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 141 | 5 141 | 4 000 | 28 % | 157 | 3 080 | 93 % | 0.0007 | 157 takeovers logged; 42 % careless; 26 dropped (23 % of them careless); by outcome_filter 26 |
| `outcome_int02_s1` | intermediate | 1 | 85.6 % | 100.0 % | `0779999999` (2 000–20 000) | whole budget; would-be stop at 8 094 | 8 094 | 8 000 | 40 % | 194 | 3 956 | 92 % | 0.0007 | 194 takeovers logged; 53 % careless; 50 dropped (56 % of them careless); by outcome_filter 50 |
| `perfect_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 971 | 6 971 | 6 000 | 51 % | 445 | 4 907 | 62 % | 0.0007 | 445 takeovers logged; 25 % careless; 99 dropped (100 % of them careless); by oracle_filter 99 |
| `perfect_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 7 271 | 7 271 | 8 000 | 50 % | 393 | 5 135 | 70 % | 0.0007 | 393 takeovers logged; 38 % careless; 135 dropped (100 % of them careless); by oracle_filter 135 |
| `perfect_exp01_s0` | expert | 0 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 6 916 | 6 916 | 6 000 | 48 % | 408 | 4 908 | 68 % | 0.0007 | 408 takeovers logged; 41 % careless; 155 dropped (100 % of them careless); by oracle_filter 155 |
| `perfect_exp01_s1` | expert | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 7 383 | 7 383 | 8 000 | 44 % | 368 | 5 334 | 56 % | 0.0007 | 368 takeovers logged; 42 % careless; 145 dropped (100 % of them careless); by oracle_filter 145 |
| `perfect_exp02_s0` | expert | 0 | 76.7 % | 100.0 % | `0339999999` (2 000–20 000) | whole budget; would-be stop at 9 446 | 9 446 | 8 000 | 49 % | 380 | 7 440 | 66 % | 0.0008 | 380 takeovers logged; 35 % careless; 132 dropped (100 % of them careless); by oracle_filter 132 |
| `perfect_exp02_s1` | expert | 1 | 78.9 % | 100.0 % | `0099998999` (2 000–20 000) | whole budget; would-be stop at 7 515 | 7 515 | 6 000 | 52 % | 426 | 5 510 | 55 % | 0.0008 | 426 takeovers logged; 38 % careless; 156 dropped (100 % of them careless); by oracle_filter 156 |
| `perfect_int00_s0` | intermediate | 0 | 71.1 % | 100.0 % | `0056989999` (2 000–20 000) | whole budget; would-be stop at 8 696 | 8 696 | 10 000 | 37 % | 189 | 6 583 | 90 % | 0.0008 | 189 takeovers logged; 39 % careless; 68 dropped (100 % of them careless); by oracle_filter 68 |
| `perfect_int00_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 7 921 | 7 921 | 8 000 | 33 % | 175 | 5 803 | 94 % | 0.0007 | 175 takeovers logged; 40 % careless; 70 dropped (100 % of them careless); by oracle_filter 70 |
| `perfect_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 376 | 8 376 | 8 000 | 37 % | 185 | 6 337 | 90 % | 0.0007 | 185 takeovers logged; 35 % careless; 64 dropped (100 % of them careless); by oracle_filter 64 |
| `perfect_int01_s1` | intermediate | 1 | 61.1 % | 100.0 % | `0003799999` (2 000–20 000) | whole budget; would-be stop at 11 169 | 11 169 | 12 000 | 35 % | 182 | 9 133 | 90 % | 0.0008 | 182 takeovers logged; 36 % careless; 59 dropped (100 % of them careless); by oracle_filter 59 |
| `perfect_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 088 | 7 088 | 6 000 | 34 % | 174 | 2 834 | 92 % | 0.0006 | 174 takeovers logged; 40 % careless; 68 dropped (100 % of them careless); by oracle_filter 68 |
| `perfect_int02_s1` | intermediate | 1 | 47.8 % | 96.3 % | `0000089989` (2 000–20 000) | whole budget; would-be stop at 14 768 | 14 768 | 12 000 | 38 % | 182 | 10 737 | 92 % | 0.0006 | 182 takeovers logged; 52 % careless; 91 dropped (100 % of them careless); by oracle_filter 91 |
| `aqi-ctrl_exp00_s0` | expert | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 6 392 | 6 392 | 6 000 | 27 % | 402 | 4 389 | 68 % | 0.0006 | 402 takeovers logged; 83 % requested; 22 % careless; 148 dropped (14 % of them careless); by score_filter 148 |
| `aqi-ctrl_exp00_s1` | expert | 1 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 8 764 | 8 764 | 6 000 | 27 % | 396 | 6 762 | 66 % | 0.0007 | 396 takeovers logged; 82 % requested; 38 % careless; 157 dropped (32 % of them careless); by score_filter 157 |
| `aqi-ctrl_exp01_s0` | expert | 0 | 76.7 % | 100.0 % | `0097989999` (2 000–20 000) | whole budget; would-be stop at 8 235 | 8 235 | 10 000 | 26 % | 373 | 6 146 | 72 % | 0.0007 | 373 takeovers logged; 86 % requested; 41 % careless; 145 dropped (35 % of them careless); by score_filter 145 |
| `aqi-ctrl_exp01_s1` | expert | 1 | 72.2 % | 100.0 % | `0407999999` (2 000–20 000) | whole budget; would-be stop at 9 768 | 9 768 | 10 000 | 26 % | 378 | 7 766 | 63 % | 0.0006 | 378 takeovers logged; 81 % requested; 41 % careless; 151 dropped (34 % of them careless); by score_filter 151 |
| `aqi-ctrl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 483 | 7 483 | 6 000 | 27 % | 389 | 3 133 | 66 % | 0.0006 | 389 takeovers logged; 83 % requested; 35 % careless; 143 dropped (39 % of them careless); by score_filter 143 |
| `aqi-ctrl_exp02_s1` | expert | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 11 832 | 11 832 | 8 000 | 26 % | 359 | 7 817 | 68 % | 0.0007 | 359 takeovers logged; 83 % requested; 37 % careless; 130 dropped (41 % of them careless); by score_filter 130 |
| `aqi-ctrl_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 298 | 9 298 | 6 000 | 25 % | 273 | 7 293 | 82 % | 0.0007 | 273 takeovers logged; 44 % requested; 45 % careless; 93 dropped (52 % of them careless); by score_filter 93 |
| `aqi-ctrl_int00_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0017999999` (2 000–20 000) | whole budget; would-be stop at 10 346 | 10 346 | 10 000 | 25 % | 277 | 5 924 | 69 % | 0.0007 | 277 takeovers logged; 40 % requested; 40 % careless; 89 dropped (52 % of them careless); by score_filter 89 |
| `aqi-ctrl_int01_s0` | intermediate | 0 | 65.6 % | 100.0 % | `0005999999` (2 000–20 000) | whole budget; would-be stop at 11 315 | 11 315 | 10 000 | 25 % | 259 | 1 018 | 76 % | 0.0007 | 259 takeovers logged; 42 % requested; 31 % careless; 96 dropped (34 % of them careless); by score_filter 96 |
| `aqi-ctrl_int01_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 10 742 | 10 742 | 8 000 | 25 % | 266 | 6 730 | 79 % | 0.0006 | 266 takeovers logged; 36 % requested; 34 % careless; 93 dropped (35 % of them careless); by score_filter 93 |
| `aqi-ctrl_int02_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0239999999` (2 000–20 000) | whole budget; would-be stop at 9 460 | 9 460 | 8 000 | 25 % | 248 | 5 380 | 80 % | 0.0007 | 248 takeovers logged; 40 % requested; 43 % careless; 86 dropped (38 % of them careless); by score_filter 86 |
| `aqi-ctrl_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0098899999` (2 000–20 000) | whole budget; would-be stop at 8 073 | 8 073 | 6 000 | 25 % | 253 | 6 042 | 81 % | 0.0007 | 253 takeovers logged; 42 % requested; 55 % careless; 93 dropped (59 % of them careless); by score_filter 93 |
| `hilserl-g20_exp00_s0` | expert | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 6 694 | 6 694 | 6 000 | 47 % | 399 | 4 676 | 72 % | 0.0007 |  |
| `hilserl-g20_exp00_s1` | expert | 1 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 7 086 | 7 086 | 6 000 | 57 % | 429 | 4 892 | 63 % | 0.0008 |  |
| `hilserl-g20_exp01_s0` | expert | 0 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 7 210 | 7 210 | 6 000 | 46 % | 367 | 5 204 | 68 % | 0.0009 |  |
| `hilserl-g20_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 8 702 | 8 702 | 6 000 | 42 % | 360 | 6 698 | 75 % | 0.0008 |  |
| `hilserl-g20_exp02_s0` | expert | 0 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 9 287 | 9 287 | 8 000 | 45 % | 363 | 7 277 | 73 % | 0.0008 |  |
| `hilserl-g20_exp02_s1` | expert | 1 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 5 928 | 5 928 | 6 000 | 49 % | 379 | 3 823 | 75 % | 0.0008 |  |
| `hilserl-g20_int00_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 8 065 | 8 065 | 6 000 | 27 % | 144 | 6 059 | 96 % | 0.0007 |  |
| `hilserl-g20_int00_s1` | intermediate | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 578 | 5 578 | 4 000 | 18 % | 110 | 3 573 | 97 % | 0.0007 |  |
| `hilserl-g20_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 358 | 9 358 | 8 000 | 38 % | 213 | 7 332 | 91 % | 0.0008 |  |
| `hilserl-g20_int01_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 605 | 9 605 | 8 000 | 33 % | 182 | 7 435 | 94 % | 0.0008 |  |
| `hilserl-g20_int02_s0` | intermediate | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 7 173 | 7 173 | ≤ 2 000 | 25 % | 135 | 2 358 | 97 % | 0.0007 |  |
| `hilserl-g20_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 510 | 9 510 | 8 000 | 26 % | 130 | 5 499 | 97 % | 0.0007 |  |
| `ens-g20_exp00_s0` | expert | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 949 | 7 949 | 6 000 | 43 % | 399 | 5 937 | 77 % | 0.0008 | 399 takeovers logged; 22 % careless |
| `ens-g20_exp00_s1` | expert | 1 | 85.6 % | 100.0 % | `0699989999` (2 000–20 000) | whole budget; would-be stop at 6 889 | 6 889 | 6 000 | 39 % | 330 | 4 844 | 76 % | 0.0007 | 330 takeovers logged; 38 % careless |
| `ens-g20_exp01_s0` | expert | 0 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 8 292 | 8 292 | 6 000 | 37 % | 336 | 4 278 | 80 % | 0.0006 | 336 takeovers logged; 41 % careless |
| `ens-g20_exp01_s1` | expert | 1 | 74.4 % | 100.0 % | `0329899999` (2 000–20 000) | whole budget; would-be stop at 10 250 | 10 250 | 8 000 | 46 % | 380 | 8 173 | 78 % | 0.0008 | 380 takeovers logged; 41 % careless |
| `ens-g20_exp02_s0` | expert | 0 | 84.4 % | 100.0 % | `0679999999` (2 000–20 000) | whole budget; would-be stop at 7 441 | 7 441 | 8 000 | 47 % | 375 | 5 441 | 77 % | 0.0007 | 375 takeovers logged; 35 % careless |
| `ens-g20_exp02_s1` | expert | 1 | 73.3 % | 100.0 % | `0318999999` (2 000–20 000) | whole budget; would-be stop at 10 652 | 10 652 | 8 000 | 53 % | 389 | 4 482 | 64 % | 0.0008 | 389 takeovers logged; 37 % careless |
| `ens-g20_int00_s0` | intermediate | 0 | 61.1 % | 100.0 % | `0001999999` (2 000–20 000) | whole budget; would-be stop at 11 312 | 11 312 | 10 000 | 36 % | 183 | 7 089 | 96 % | 0.0007 | 183 takeovers logged; 40 % careless |
| `ens-g20_int00_s1` | intermediate | 1 | 71.1 % | 100.0 % | `0028999999` (2 000–20 000) | whole budget; would-be stop at 9 119 | 9 119 | 8 000 | 26 % | 142 | 7 112 | 97 % | 0.0006 | 142 takeovers logged; 42 % careless |
| `ens-g20_int01_s0` | intermediate | 0 | 47.8 % | 100.0 % | `0220318999` (2 000–20 000) | whole budget; would-be stop at 12 916 | 12 916 | 14 000 | 40 % | 196 | 6 548 | 83 % | 0.0007 | 196 takeovers logged; 34 % careless |
| `ens-g20_int01_s1` | intermediate | 1 | 55.6 % | 100.0 % | `0000689999` (2 000–20 000) | whole budget; would-be stop at 12 849 | 12 849 | 12 000 | 32 % | 165 | 10 747 | 96 % | 0.0007 | 165 takeovers logged; 32 % careless |
| `ens-g20_int02_s0` | intermediate | 0 | 63.3 % | 100.0 % | `0250779999` (2 000–20 000) | whole budget; would-be stop at 13 962 | 13 962 | 14 000 | 45 % | 215 | 11 890 | 83 % | 0.0006 | 215 takeovers logged; 42 % careless |
| `ens-g20_int02_s1` | intermediate | 1 | 74.4 % | 100.0 % | `0058999999` (2 000–20 000) | whole budget; would-be stop at 9 312 | 9 312 | 8 000 | 38 % | 185 | 7 184 | 95 % | 0.0006 | 185 takeovers logged; 52 % careless |
| `hilserl_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 553 | 6 553 | 4 000 | 47 % | 424 | 4 532 | 71 % | 0.0007 |  |
| `hilserl_exp00_s1` | expert | 1 | 65.6 % | 100.0 % | `0009779999` (2 000–20 000) | whole budget; would-be stop at 8 863 | 8 863 | 14 000 | 47 % | 379 | 6 863 | 67 % | 0.0007 |  |
| `hilserl_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `0999998999` (2 000–20 000) | whole budget; would-be stop at 5 492 | 5 492 | 4 000 | 47 % | 398 | 3 460 | 74 % | 0.0007 |  |
| `hilserl_exp01_s1` | expert | 1 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 8 302 | 8 302 | 8 000 | 51 % | 399 | 6 149 | 46 % | 0.0007 |  |
| `hilserl_exp02_s0` | expert | 0 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 233 | 9 233 | 8 000 | 51 % | 415 | 7 233 | 62 % | 0.0008 |  |
| `hilserl_exp02_s1` | expert | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 9 139 | 9 139 | 8 000 | 46 % | 388 | 7 102 | 59 % | 0.0007 |  |
| `hilserl_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 771 | 8 771 | 8 000 | 34 % | 195 | 6 667 | 87 % | 0.0007 |  |
| `hilserl_int00_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 10 228 | 10 228 | 8 000 | 42 % | 207 | 8 221 | 84 % | 0.0008 |  |
| `hilserl_int01_s0` | intermediate | 0 | 54.4 % | 100.0 % | `0022099999` (2 000–20 000) | whole budget; would-be stop at 16 871 | 16 871 | 12 000 | 40 % | 208 | 6 646 | 86 % | 0.0008 |  |
| `hilserl_int01_s1` | intermediate | 1 | 48.9 % | 96.3 % | `0000189989` (2 000–20 000) | whole budget; would-be stop at 13 207 | 13 207 | 12 000 | 35 % | 183 | 11 203 | 92 % | 0.0007 |  |
| `hilserl_int02_s0` | intermediate | 0 | 74.4 % | 100.0 % | `0079969999` (2 000–20 000) | whole budget; would-be stop at 8 449 | 8 449 | 8 000 | 34 % | 184 | 4 237 | 93 % | 0.0007 |  |
| `hilserl_int02_s1` | intermediate | 1 | 51.1 % | 100.0 % | `0000199999` (2 000–20 000) | whole budget; would-be stop at 14 490 | 14 490 | 12 000 | 34 % | 170 | 10 481 | 94 % | 0.0008 |  |
| `hilserl-g10_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 677 | 5 677 | 4 000 | 47 % | 402 | 3 648 | 72 % | 0.0006 |  |
| `hilserl-g10_exp00_s1` | expert | 1 | 81.1 % | 100.0 % | `0298999999` (2 000–20 000) | whole budget; would-be stop at 6 550 | 6 550 | 6 000 | 44 % | 337 | 4 542 | 80 % | 0.0008 |  |
| `hilserl-g10_exp01_s0` | expert | 0 | 85.6 % | 100.0 % | `0879989999` (2 000–20 000) | whole budget; would-be stop at 6 017 | 6 017 | 8 000 | 43 % | 346 | 3 992 | 75 % | 0.0008 |  |
| `hilserl-g10_exp01_s1` | expert | 1 | 60.0 % | 100.0 % | `0010998999` (2 000–20 000) | whole budget; would-be stop at 11 901 | 11 901 | 10 000 | 41 % | 325 | 9 877 | 75 % | 0.0009 |  |
| `hilserl-g10_exp02_s0` | expert | 0 | 68.9 % | 100.0 % | `1007999999` (2 000–20 000) | whole budget; would-be stop at 9 290 | 9 290 | 10 000 | 47 % | 385 | 2 511 | 72 % | 0.0007 |  |
| `hilserl-g10_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 131 | 6 131 | 4 000 | 38 % | 308 | 4 047 | 86 % | 0.0008 |  |
| `hilserl-g10_int00_s0` | intermediate | 0 | 74.4 % | 100.0 % | `0490999999` (2 000–20 000) | whole budget; would-be stop at 7 049 | 7 049 | 10 000 | 27 % | 149 | 5 032 | 97 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-g10_int00_s1` | intermediate | 1 | 67.8 % | 100.0 % | `0106999999` (2 000–20 000) | whole budget; would-be stop at 9 723 | 9 723 | 10 000 | 33 % | 169 | 7 712 | 91 % | 0.0008 |  |
| `hilserl-g10_int01_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0379999999` (2 000–20 000) | whole budget; would-be stop at 10 950 | 10 950 | 8 000 | 39 % | 190 | 4 771 | 92 % | 0.0008 |  |
| `hilserl-g10_int01_s1` | intermediate | 1 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 882 | 7 882 | 6 000 | 29 % | 163 | 5 854 | 96 % | 0.0007 |  |
| `hilserl-g10_int02_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 116 | 5 116 | 4 000 | 24 % | 124 | 3 084 | 98 % | 0.0007 |  |
| `hilserl-g10_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0089998999` (2 000–20 000) | whole budget; would-be stop at 7 906 | 7 906 | 6 000 | 35 % | 173 | 5 903 | 95 % | 0.0008 |  |
| `ens-g10_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 320 | 5 320 | 4 000 | 42 % | 367 | 3 310 | 83 % | 0.0006 | 367 takeovers logged; 24 % careless |
| `ens-g10_exp00_s1` | expert | 1 | 92.2 % | 100.0 % | `3899999999` (2 000–20 000) | whole budget; would-be stop at 5 660 | 5 660 | 4 000 | 41 % | 352 | 3 656 | 88 % | 0.0006 | 352 takeovers logged; 38 % careless |
| `ens-g10_exp01_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 7 127 | 7 127 | 4 000 | 42 % | 346 | 2 194 | 78 % | 0.0006 | 346 takeovers logged; 40 % careless |
| `ens-g10_exp01_s1` | expert | 1 | 87.8 % | 100.0 % | `0889999999` (2 000–20 000) | whole budget; would-be stop at 7 753 | 7 753 | 4 000 | 51 % | 401 | 5 725 | 67 % | 0.0008 | 401 takeovers logged; 41 % careless |
| `ens-g10_exp02_s0` | expert | 0 | 92.2 % | 100.0 % | `4799999999` (2 000–20 000) | whole budget; would-be stop at 6 338 | 6 338 | 6 000 | 38 % | 341 | 4 182 | 83 % | 0.0006 | 341 takeovers logged; 36 % careless |
| `ens-g10_exp02_s1` | expert | 1 | 91.1 % | 100.0 % | `2899999999` (2 000–20 000) | whole budget; would-be stop at 6 925 | 6 925 | 4 000 | 42 % | 352 | 4 894 | 76 % | 0.0006 | 352 takeovers logged; 37 % careless |
| `ens-g10_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 646 | 7 646 | 6 000 | 25 % | 134 | 5 581 | 97 % | 0.0006 | 134 takeovers logged; 46 % careless |
| `ens-g10_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 133 | 10 133 | 8 000 | 34 % | 178 | 8 124 | 95 % | 0.0007 | 178 takeovers logged; 41 % careless |
| `ens-g10_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 928 | 9 928 | 6 000 | 27 % | 154 | 5 890 | 97 % | 0.0007 | 154 takeovers logged; 32 % careless |
| `ens-g10_int01_s1` | intermediate | 1 | 93.3 % | 100.0 % | `4899999999` (2 000–20 000) | whole budget; would-be stop at 8 027 | 8 027 | 4 000 | 26 % | 146 | 3 981 | 96 % | 0.0006 | 146 takeovers logged; 33 % careless |
| `ens-g10_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0388999999` (2 000–20 000) | whole budget; would-be stop at 8 852 | 8 852 | 6 000 | 28 % | 136 | 4 666 | 96 % | 0.0006 | 136 takeovers logged; 40 % careless |
| `ens-g10_int02_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 10 644 | 10 644 | 8 000 | 33 % | 160 | 8 590 | 97 % | 0.0007 | 160 takeovers logged; 55 % careless |
| `ens-nomask_exp00_s0` | expert | 0 | 80.0 % | 100.0 % | `0369999999` (2 000–20 000) | whole budget; would-be stop at 9 504 | 9 504 | 8 000 | 46 % | 390 | 3 122 | 72 % | 0.0007 | 390 takeovers logged; 23 % careless |
| `ens-nomask_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 9 234 | 9 234 | 8 000 | 54 % | 410 | 7 231 | 54 % | 0.0007 | 410 takeovers logged; 39 % careless |
| `ens-nomask_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 10 316 | 10 316 | 6 000 | 45 % | 376 | 8 317 | 56 % | 0.0008 | 376 takeovers logged; 41 % careless |
| `ens-nomask_exp01_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 947 | 8 947 | 6 000 | 46 % | 386 | 6 939 | 65 % | 0.0007 | 386 takeovers logged; 40 % careless |
| `ens-nomask_exp02_s0` | expert | 0 | 40.0 % | 100.0 % | `0000009999` (2 000–20 000) | whole budget; would-be stop at 15 537 | 15 537 | 14 000 | 51 % | 384 | 11 448 | 44 % | 0.0008 | 384 takeovers logged; 35 % careless |
| `ens-nomask_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 240 | 9 240 | 6 000 | 52 % | 410 | 5 125 | 66 % | 0.0008 | 410 takeovers logged; 38 % careless |
| `ens-nomask_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 606 | 8 606 | 6 000 | 25 % | 143 | 6 435 | 95 % | 0.0007 | 143 takeovers logged; 43 % careless |
| `ens-nomask_int00_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0007879999` (2 000–20 000) | whole budget; would-be stop at 13 676 | 13 676 | 14 000 | 42 % | 205 | 7 362 | 95 % | 0.0008 | 205 takeovers logged; 40 % careless |
| `ens-nomask_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0198999999` (2 000–20 000) | whole budget; would-be stop at 7 713 | 7 713 | 6 000 | 37 % | 196 | 5 711 | 91 % | 0.0006 | 196 takeovers logged; 34 % careless |
| `ens-nomask_int01_s1` | intermediate | 1 | 58.9 % | 100.0 % | `0000989999` (2 000–20 000) | whole budget; would-be stop at 11 465 | 11 465 | 10 000 | 36 % | 192 | 9 394 | 93 % | 0.0007 | 192 takeovers logged; 34 % careless |
| `ens-nomask_int02_s0` | intermediate | 0 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 8 562 | 8 562 | 6 000 | 32 % | 169 | 4 349 | 93 % | 0.0007 | 169 takeovers logged; 39 % careless |
| `ens-nomask_int02_s1` | intermediate | 1 | 31.1 % | 100.0 % | `0000001999` (2 000–20 000) | whole budget; would-be stop at 17 425 | 17 425 | 16 000 | 42 % | 209 | 15 389 | 74 % | 0.0009 | 209 takeovers logged; 54 % careless |
| `ens-p07_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `3699999999` (2 000–20 000) | whole budget; would-be stop at 5 776 | 5 776 | 6 000 | 43 % | 361 | 3 724 | 67 % | 0.0007 | 361 takeovers logged; 24 % careless |
| `ens-p07_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0097999999` (2 000–20 000) | whole budget; would-be stop at 8 036 | 8 036 | 10 000 | 57 % | 449 | 6 018 | 38 % | 0.0008 | 449 takeovers logged; 38 % careless |
| `ens-p07_exp01_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 106 | 5 106 | 4 000 | 52 % | 415 | 2 398 | 71 % | 0.0007 | 415 takeovers logged; 41 % careless |
| `ens-p07_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `2099999999` (2 000–20 000) | whole budget; would-be stop at 7 234 | 7 234 | 6 000 | 52 % | 411 | 5 103 | 52 % | 0.0008 | 411 takeovers logged; 42 % careless |
| `ens-p07_exp02_s0` | expert | 0 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 542 | 9 542 | 8 000 | 55 % | 419 | 7 513 | 58 % | 0.0007 | 419 takeovers logged; 34 % careless |
| `ens-p07_exp02_s1` | expert | 1 | 88.9 % | 96.3 % | `0999999989` (2 000–20 000) | whole budget; would-be stop at 5 508 | 5 508 | 4 000 | 43 % | 367 | 3 482 | 74 % | 0.0007 | 367 takeovers logged; 37 % careless |
| `ens-p07_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 11 000 | 11 000 | 8 000 | 34 % | 183 | 6 888 | 89 % | 0.0006 | 183 takeovers logged; 40 % careless |
| `ens-p07_int00_s1` | intermediate | 1 | 82.2 % | 100.0 % | `0389999999` (2 000–20 000) | whole budget; would-be stop at 7 460 | 7 460 | 6 000 | 28 % | 157 | 5 396 | 95 % | 0.0006 | 157 takeovers logged; 38 % careless |
| `ens-p07_int01_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 120 | 7 120 | 6 000 | 28 % | 162 | 5 109 | 94 % | 0.0006 | 162 takeovers logged; 31 % careless |
| `ens-p07_int01_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0008779999` (2 000–20 000) | whole budget; would-be stop at 9 717; retried: the first attempt diverged (NaN within 100 learner steps) | 9 717 | 14 000 | 39 % | 187 | 7 706 | 92 % | 0.0007 | 187 takeovers logged; 35 % careless |
| `ens-p07_int02_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 756 | 7 756 | 6 000 | 28 % | 148 | 5 750 | 95 % | 0.0006 | 148 takeovers logged; 42 % careless |
| `ens-p07_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 499 | 8 499 | 6 000 | 35 % | 183 | 6 313 | 93 % | 0.0007 | 183 takeovers logged; 52 % careless |
| `asks-ctrl-nomask_exp00_s0` | expert | 0 | 87.8 % | 100.0 % | `0899899999` (2 000–20 000) | whole budget; would-be stop at 6 987 | 6 987 | 4 000 | 26 % | 370 | 4 982 | 72 % | 0.0007 | 370 takeovers logged; 81 % requested; 24 % careless |
| `asks-ctrl-nomask_exp00_s1` | expert | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 9 904 | 9 904 | 8 000 | 26 % | 365 | 7 901 | 62 % | 0.0007 | 365 takeovers logged; 84 % requested; 39 % careless |
| `asks-ctrl-nomask_exp01_s0` | expert | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 7 827 | 7 827 | 6 000 | 25 % | 379 | 3 787 | 75 % | 0.0006 | 379 takeovers logged; 83 % requested; 41 % careless |
| `asks-ctrl-nomask_exp01_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 966 | 6 966 | 6 000 | 26 % | 388 | 4 959 | 68 % | 0.0006 | 388 takeovers logged; 79 % requested; 40 % careless |
| `asks-ctrl-nomask_exp02_s0` | expert | 0 | 77.8 % | 100.0 % | `0088999999` (2 000–20 000) | whole budget; would-be stop at 9 223 | 9 223 | 6 000 | 27 % | 381 | 7 223 | 73 % | 0.0007 | 381 takeovers logged; 83 % requested; 35 % careless |
| `asks-ctrl-nomask_exp02_s1` | expert | 1 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 13 406 | 13 406 | 12 000 | 26 % | 353 | 7 156 | 63 % | 0.0007 | 353 takeovers logged; 82 % requested; 37 % careless |
| `asks-ctrl-nomask_int00_s0` | intermediate | 0 | 65.6 % | 66.7 % | `0079997099` (2 000–20 000) | whole budget; would-be stop at 9 967 | 9 967 | 8 000 | 25 % | 276 | 5 961 | 71 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 276 takeovers logged; 46 % requested; 45 % careless |
| `asks-ctrl-nomask_int00_s1` | intermediate | 1 | 81.1 % | 100.0 % | `0289999999` (2 000–20 000) | whole budget; would-be stop at 9 601 | 9 601 | 6 000 | 25 % | 285 | 5 592 | 75 % | 0.0006 | 285 takeovers logged; 41 % requested; 40 % careless |
| `asks-ctrl-nomask_int01_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 960 | 6 960 | 6 000 | 25 % | 293 | 4 868 | 74 % | 0.0006 | 293 takeovers logged; 39 % requested; 36 % careless |
| `asks-ctrl-nomask_int01_s1` | intermediate | 1 | 46.7 % | 100.0 % | `0000078999` (2 000–20 000) | whole budget; would-be stop at 16 111 | 16 111 | 14 000 | 25 % | 279 | 12 102 | 73 % | 0.0007 | 279 takeovers logged; 52 % requested; 35 % careless |
| `asks-ctrl-nomask_int02_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0006999999` (2 000–20 000) | whole budget; would-be stop at 10 206 | 10 206 | 10 000 | 25 % | 248 | 8 194 | 82 % | 0.0006 | 248 takeovers logged; 38 % requested; 43 % careless |
| `asks-ctrl-nomask_int02_s1` | intermediate | 1 | 45.6 % | 100.0 % | `0000059999` (2 000–20 000) | whole budget; would-be stop at 15 509 | 15 509 | 14 000 | 25 % | 245 | 617 | 77 % | 0.0007 | 245 takeovers logged; 49 % requested; 56 % careless |
| `asks-ctrl-p07_exp00_s0` | expert | 0 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 7 356 | 7 356 | 4 000 | 27 % | 428 | 5 356 | 65 % | 0.0006 | 428 takeovers logged; 85 % requested; 25 % careless |
| `asks-ctrl-p07_exp00_s1` | expert | 1 | 83.3 % | 100.0 % | `0599898999` (2 000–20 000) | whole budget; would-be stop at 7 111 | 7 111 | 6 000 | 26 % | 388 | 5 110 | 66 % | 0.0007 | 388 takeovers logged; 82 % requested; 38 % careless |
| `asks-ctrl-p07_exp01_s0` | expert | 0 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 7 914 | 7 914 | 6 000 | 26 % | 407 | 5 910 | 68 % | 0.0006 | 407 takeovers logged; 81 % requested; 42 % careless |
| `asks-ctrl-p07_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 6 480 | 6 480 | 6 000 | 27 % | 398 | 4 480 | 65 % | 0.0006 | 398 takeovers logged; 83 % requested; 41 % careless |
| `asks-ctrl-p07_exp02_s0` | expert | 0 | 87.8 % | 100.0 % | `3499999999` (2 000–20 000) | whole budget; would-be stop at 8 578 | 8 578 | 6 000 | 27 % | 391 | 6 560 | 69 % | 0.0006 | 391 takeovers logged; 82 % requested; 35 % careless |
| `asks-ctrl-p07_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 184 | 9 184 | 6 000 | 26 % | 373 | 7 184 | 66 % | 0.0007 | 373 takeovers logged; 79 % requested; 36 % careless |
| `asks-ctrl-p07_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0159999999` (2 000–20 000) | whole budget; would-be stop at 9 267 | 9 267 | 8 000 | 25 % | 284 | 7 265 | 76 % | 0.0007 | 284 takeovers logged; 40 % requested; 46 % careless |
| `asks-ctrl-p07_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 401 | 8 401 | 6 000 | 25 % | 274 | 6 402 | 75 % | 0.0006 | 274 takeovers logged; 39 % requested; 41 % careless |
| `asks-ctrl-p07_int01_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0368999999` (2 000–20 000) | whole budget; would-be stop at 9 472 | 9 472 | 8 000 | 25 % | 290 | 7 470 | 75 % | 0.0007 | 290 takeovers logged; 41 % requested; 36 % careless |
| `asks-ctrl-p07_int01_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 319 | 6 319 | 6 000 | 25 % | 278 | 4 301 | 77 % | 0.0006 | 278 takeovers logged; 42 % requested; 36 % careless |
| `asks-ctrl-p07_int02_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 7 872 | 7 872 | 8 000 | 25 % | 262 | 5 849 | 78 % | 0.0006 | 262 takeovers logged; 44 % requested; 42 % careless |
| `asks-ctrl-p07_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0358999999` (2 000–20 000) | whole budget; would-be stop at 8 980 | 8 980 | 8 000 | 25 % | 279 | 4 894 | 78 % | 0.0006 | 279 takeovers logged; 44 % requested; 52 % careless |
| `ens-g5_exp00_s0` | expert | 0 | 87.8 % | 100.0 % | `3994999999` (2 000–20 000) | whole budget; would-be stop at 5 225 | 5 225 | 4 000 | 49 % | 416 | 2 679 | 74 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 416 takeovers logged; 25 % careless |
| `ens-g5_exp00_s1` | expert | 1 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 7 089 | 7 089 | 6 000 | 43 % | 367 | 5 090 | 72 % | 0.0007 | 367 takeovers logged; 39 % careless |
| `ens-g5_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0199899999` (2 000–20 000) | whole budget; would-be stop at 7 408 | 7 408 | 6 000 | 49 % | 405 | 5 248 | 64 % | 0.0007 | 405 takeovers logged; 42 % careless |
| `ens-g5_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 157 | 6 157 | 4 000 | 41 % | 330 | 4 113 | 84 % | 0.0008 | 330 takeovers logged; 43 % careless |
| `ens-g5_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 261 | 6 261 | 6 000 | 43 % | 374 | 4 145 | 76 % | 0.0007 | 374 takeovers logged; 35 % careless |
| `ens-g5_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 231 | 5 231 | 4 000 | 51 % | 412 | 3 182 | 68 % | 0.0008 | 412 takeovers logged; 38 % careless |
| `ens-g5_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 9 214 | 9 214 | 8 000 | 28 % | 153 | 1 786 | 95 % | 0.0007 | 153 takeovers logged; 42 % careless |
| `ens-g5_int00_s1` | intermediate | 1 | 78.9 % | 100.0 % | `0098999999` (2 000–20 000) | whole budget; would-be stop at 8 246 | 8 246 | 6 000 | 25 % | 129 | 6 239 | 97 % | 0.0006 | 129 takeovers logged; 40 % careless |
| `ens-g5_int01_s0` | intermediate | 0 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 9 150 | 9 150 | 8 000 | 28 % | 152 | 7 116 | 95 % | 0.0007 | 152 takeovers logged; 33 % careless |
| `ens-g5_int01_s1` | intermediate | 1 | 84.4 % | 100.0 % | `1399999999` (2 000–20 000) | whole budget; would-be stop at 6 784 | 6 784 | 6 000 | 21 % | 121 | 4 785 | 98 % | 0.0007 | 121 takeovers logged; 38 % careless |
| `ens-g5_int02_s0` | intermediate | 0 | 85.6 % | 100.0 % | `2399999999` (2 000–20 000) | whole budget; would-be stop at 7 763 | 7 763 | 6 000 | 26 % | 129 | 3 698 | 96 % | 0.0007 | 129 takeovers logged; 43 % careless |
| `ens-g5_int02_s1` | intermediate | 1 | 76.7 % | 100.0 % | `0087999999` (2 000–20 000) | whole budget; would-be stop at 8 313 | 8 313 | 10 000 | 33 % | 160 | 6 217 | 93 % | 0.0007 | 160 takeovers logged; 55 % careless |
| `hilserl-g5_exp00_s0` | expert | 0 | 66.7 % | 66.7 % | `0087999099` (2 000–20 000) | whole budget; would-be stop at 13 123 | 13 123 | 10 000 | 51 % | 406 | 5 033 | 65 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-g5_exp00_s1` | expert | 1 | 64.4 % | 100.0 % | `0232699999` (2 000–20 000) | whole budget; would-be stop at 13 589 | 13 589 | 12 000 | 47 % | 370 | 5 191 | 67 % | 0.0009 |  |
| `hilserl-g5_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 11 439 | 11 439 | 4 000 | 47 % | 381 | 2 702 | 74 % | 0.0007 |  |
| `hilserl-g5_exp01_s1` | expert | 1 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 6 443 | 6 443 | 6 000 | 59 % | 448 | 4 335 | 61 % | 0.0008 |  |
| `hilserl-g5_exp02_s0` | expert | 0 | 60.0 % | 100.0 % | `0900099999` (2 000–20 000) | whole budget; would-be stop at 13 802 | 13 802 | 12 000 | 46 % | 394 | 3 172 | 72 % | 0.0007 | falls back after learning (3 checkpoints at least 4 poses below the best so far) |
| `hilserl-g5_exp02_s1` | expert | 1 | 52.2 % | 100.0 % | `0001199999` (2 000–20 000) | whole budget; would-be stop at 11 296 | 11 296 | 12 000 | 47 % | 373 | 7 225 | 51 % | 0.0008 |  |
| `hilserl-g5_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0609999999` (2 000–20 000) | whole budget; would-be stop at 8 797 | 8 797 | 8 000 | 24 % | 131 | 6 732 | 95 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-g5_int00_s1` | intermediate | 1 | 71.1 % | 100.0 % | `0990379999` (2 000–20 000) | whole budget; would-be stop at 6 266 | 6 266 | 4 000 | 39 % | 191 | 4 260 | 92 % | 0.0008 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `hilserl-g5_int01_s0` | intermediate | 0 | 84.4 % | 100.0 % | `3199999999` (2 000–20 000) | whole budget; would-be stop at 6 556 | 6 556 | 6 000 | 34 % | 185 | 4 495 | 94 % | 0.0007 |  |
| `hilserl-g5_int01_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0022999999` (2 000–20 000) | whole budget; would-be stop at 10 218 | 10 218 | 10 000 | 42 % | 204 | 6 016 | 86 % | 0.0008 |  |
| `hilserl-g5_int02_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 7 775; retried: the first attempt diverged (NaN within 100 learner steps) | 7 775 | 8 000 | 30 % | 173 | 5 771 | 92 % | 0.0008 |  |
| `hilserl-g5_int02_s1` | intermediate | 1 | 56.7 % | 96.3 % | `0010789899` (2 000–20 000) | whole budget; would-be stop at 14 267 | 14 267 | 12 000 | 42 % | 202 | 10 171 | 89 % | 0.0007 |  |

<!-- RUNS:P4 END -->

<!-- RUNS:YS START -->
### Every run: Phase 4, smoke test of the new code paths

*8 runs, 8 with a ruler result; second machine, hex peg from the wider start; one sometimes-careless intermediate, seed 0, 6 000 steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

*Note:* smoke test: checks that every new code path runs, not a result.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 6 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); aqi-ctrl-cap, asks-ctrl, bc-cap, ens-g20, ens-nomask, outcome, random-ctrl, reweight start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). A checkpoint is saved every 2 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy, no operator; grid `581ae531`). *AULC* = mean success over one grid for every run: the checkpoints every 2 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| aqi-ctrl-cap (`aqi-ctrl-cap`) | 1 | 59 % | 59 %–59 % | 78 % | – | 33 % | 3 636 |
| asks-ctrl (`asks-ctrl`) | 1 | 7 % | 7 %–7 % | 22 % | – | 27 % | – |
| bc-cap (`bc-cap`) | 1 | 41 % | 41 %–41 % | 89 % | – | 39 % | 4 028 |
| ens-g20 (`ens-g20`) | 1 | 26 % | 26 %–26 % | 67 % | – | 57 % | 3 942 |
| ens-nomask (`ens-nomask`) | 1 | 4 % | 4 %–4 % | 11 % | – | 52 % | 5 453 |
| outcome (`outcome`) | 1 | 0 % | 0 %–0 % | 0 % | – | 44 % | – |
| random-ctrl (`random-ctrl`) | 1 | 0 % | 0 %–0 % | 0 % | – | 28 % | – |
| reweight (`reweight`) | 1 | 15 % | 15 %–15 % | 44 % | – | 42 % | 774 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 1 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 3 000; *at the earliest check* counts the runs that did so there. Left out: none. *Ruler check*: the first checkpoint from which the ruler solves at least 8 of its 9 poses twice in a row; it does not depend on the stop rule (the runs train their whole budget), but it uses the deterministic policy.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) | ruler check: reached | ruler check: median |
|---|---|---|---|---|---|---|---|---|---|
| aqi-ctrl-cap (`aqi-ctrl-cap`) | 1 | 1 | 0 | 5 678 | 5 678–5 678 | 5 678 | intermediate 5 678 (1/1) | 0 of 1 | > 6 000 |
| asks-ctrl (`asks-ctrl`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |
| bc-cap (`bc-cap`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |
| ens-g20 (`ens-g20`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |
| ens-nomask (`ens-nomask`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |
| outcome (`outcome`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |
| random-ctrl (`random-ctrl`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |
| reweight (`reweight`) | 1 | 0 | 0 | > 6 000 | – | ≥ 6 000 | intermediate > 6 000 (0/1) | 0 of 1 | > 6 000 |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `aqi-ctrl-cap_int00_s0` | intermediate | 0 | 59 % | 78 % | `277` (6 999–10 986) | whole budget; would-be stop at 5 678 | 5 678 | 5 958 | 33 % | 63 | 3 636 | 63 takeovers logged; 59 % requested; 52 % careless; 16 dropped (69 % of them careless); by score_filter 16 |
| `asks-ctrl_int00_s0` | intermediate | 0 | 7 % | 22 % | `002` (6 999–10 988) | whole budget; no would-be stop | not converged (> 6 000) | 5 965 | 27 % | 33 | – | no success without help in training; 33 takeovers logged; 48 % requested; 45 % careless |
| `bc-cap_int00_s0` | intermediate | 0 | 41 % | 89 % | `038` (6 999–10 988) | whole budget; no would-be stop | not converged (> 6 000) | 5 963 | 39 % | 57 | 4 028 | best window and last checkpoint differ by 48 pp; 57 takeovers logged; 49 % careless |
| `ens-g20_int00_s0` | intermediate | 0 | 26 % | 67 % | `016` (6 999–10 732) | whole budget; no would-be stop | not converged (> 6 000) | 5 705 | 57 % | 69 | 3 942 | best window and last checkpoint differ by 41 pp; 69 takeovers logged; 51 % careless |
| `ens-nomask_int00_s0` | intermediate | 0 | 4 % | 11 % | `001` (6 999–10 776) | whole budget; no would-be stop | not converged (> 6 000) | 5 753 | 52 % | 71 | 5 453 | 71 takeovers logged; 49 % careless |
| `outcome_int00_s0` | intermediate | 0 | 0 % | 0 % | `000` (6 999–10 872) | whole budget; no would-be stop | not converged (> 6 000) | 5 852 | 44 % | 55 | – | never solved a ruler pose; no success without help in training; 55 takeovers logged; 49 % careless; 42 dropped (55 % of them careless); by outcome_filter 42 |
| `random-ctrl_int00_s0` | intermediate | 0 | 0 % | 0 % | `000` (6 999–10 942) | whole budget; no would-be stop | not converged (> 6 000) | 5 923 | 28 % | 86 | – | never solved a ruler pose; no success without help in training; 86 takeovers logged; 60 % requested; 43 % careless |
| `reweight_int00_s0` | intermediate | 0 | 15 % | 44 % | `004` (6 999–10 867) | whole budget; no would-be stop | not converged (> 6 000) | 5 847 | 42 % | 57 | 774 | 57 takeovers logged; 49 % careless |

<!-- RUNS:YS END -->
