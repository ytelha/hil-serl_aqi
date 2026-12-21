# Extension study plan (deadline moved to end of December 2026)

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Careful-operator control, harder campaign (3 demonstrations):** 36 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything vs careless operator, keep everything (+4.9 pp, 5/3/4); careful operator, keep everything vs careless operator, perfect filter (+3.7 pp, 5/4/3). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful-operator control, standard campaign (6 demonstrations):** 36 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything vs careless operator, perfect filter (+4.9 pp, 4/2/6). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careful operator, keep everything (first run) (-4.9 pp, 4/4/4). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careless operator, keep everything (+3.1 pp, 2/3/7). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Imitation on the standard task (phase 1): learning from corrections with and without imitating them:** 108 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out (+6.8 pp, 6/1/5). The other 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: careless, imitate all vs careless, keep everything (no imitation): first success without help sooner in 11 of 12 pairs (p 0.006); careful, imitate all vs careful, keep everything (no imitation): first success without help sooner in 11 of 12 pairs (p 0.006); careful, imitate all vs careless, imitate, perfect filter: first success without help sooner in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 108 of 108 valid runs converged; careless, imitate all vs careless, keep everything (no imitation) sooner in 8 of 12 pairs (p 0.039); careful, imitate all vs careful, keep everything (no imitation) sooner in 10 of 12 pairs (p 0.012); 6 of 8 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Harder-task pilot: hex peg (phase 2):** 12 runs, all with a result; 1 diverged numerically (NaN in the learner), left out of every comparison: keepall_int00_s0. Driven by a single pair (shrinks or reverses without it): ensemble, imitate all vs ensemble, keep everything (-25.9 pp, 0/3/0). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 11 of 11 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Harder-task pilot: hex peg from a wider start range (phase 2):** 12 runs, all with a result; 2 diverged numerically (NaN in the learner), left out of every comparison: hilserl_int00_s0, keepall_int00_s0. Driven by a single pair (shrinks or reverses without it): ensemble, keep everything vs HIL-SERL (+22.2 pp, 2/1/0); ensemble, imitate all vs ensemble, keep everything (-21.0 pp, 1/2/0). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 10 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Smoke test of the new arms on the hex peg from a wider start range (phase 2):** 8 runs, all with a result. Ruler by tier: intermediate 72 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 4 of 8 valid runs converged; median by tier: intermediate > 7 571. *Budget and measurement:* cap 8 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

*Written 2026-11-19; rewritten 2026-11-24 for the phase-3 design as pushed. All runs on the second training machine.*

> **State on 20 Dec 2026: phase 4 ran (7–20 Dec) and is analysed** ([phase4_results.md](phase4_results.md)). All 300
> main runs are valid; every manipulation check held. The temperature limit works (unaided success in training
> 30–43 % instead of 1–3 %, no sampled-action drop). At the same operator time asking beats random requests
> (+16.5 AULC points, 11/0/1). Controlled asking saves 37 % of the operator's steps against the operator deciding
> alone at no loss. The full method with imitation saves 37 % and learns faster (+10.2). With the limit, grading's
> AULC gain is not significant (+4.9). Without imitation no filter helps, not even a perfect one. Two critics gain
> more from extra critic updates than the ensemble. The masks 0.7 and 0.8 do the same. **No further campaign.**
> Next: the thesis (§ 9), then the summary deck.
>
> **State on 6 Dec 2026: phase 4, the last campaign of the study, is pushed (commit `7963d2c`) and starts on the
> second machine from a fresh clone that reads phase 3's folder.** Design in § 5
> ("Phase 4"); binding specification [docs/extension_phase4.md](../extension_phase4.md). It tests the two fixes that
> phase 3, the sampled-action test and the offline look at asking point to: SAC's temperature limited to its start value
> in the imitation arms, and an operator-time controller for asking and random requests. Extended on 5 Dec by
> grading and the full method without imitation (Y3_no_imitation, Q5–Q6) and by the critic ensemble, widened on
> 6 Dec to the mask at 0.7 / 0.8 / none (Y4_mask, Q8) and 2, 5, 10, 20 critic updates per step for HIL-SERL and the
> ensemble (Y5_update_rate, Q7). 300 runs + 8 smoke runs on phase 3's inputs (paired by operator and seed), about
> 13 days on the second machine. The author reviewed it and kept everything (6 Dec).
>
> **State on 1 Dec 2026: phase 3 ran and is analysed** ([phase3_results.md](phase3_results.md)).
> - **All 216 main runs are valid.** Grading under imitation holds (H4b), on the ruler. Asking saves nothing (H3′ not
>   supported). Asking and grading do not add up (H5′ interaction negative), although AQI beats HIL-SERL in AULC.
>   E2HiL has no effect (H6).
> - **New:** every imitation run loses nearly all unaided success in training while SAC's temperature rises more than
>   50-fold; the deterministic ruler cannot see it. § 4 and § 7 there say what is proven and how to test the rest.
> - **Corrected analysis:** one AULC grid for every run, the direction of "better", finished retries, and an update
>   ratio of 1.00–1.06 rather than exactly 1.
> - **Pushed on 1 Dec** (GitHub `main` = `0ddb29c`): the update-ratio pilot (`47e87e7`, `d10c850`), the corrected
>   analysis (`e3e3765`) and the sampled-action ruler test (`0ddb29c`, specification
>   [docs/sampled_ruler.md](../sampled_ruler.md)). Neither the test nor the pilot has run yet.
> - **Thesis:** phase 3 is in the thesis since 1 Dec (there called the hex study; chapters 1–7 have 79 of 80 counted
>   pages).
> - **Done on the second machine, 1–2 Dec:** the sampled-action test (13:04–18:06, all 240 scorings valid; results
>   [sampled_ruler_results.md](sampled_ruler_results.md): randomness, not the starts, lowers the imitation policies) and then the update-ratio pilot
>   ([utd_pilot_results.md](utd_pilot_results.md)). **Open:** the reserve runs (phase 4); a proposal is in
>   [sampled_ruler_results.md](sampled_ruler_results.md) (a temperature limit at its starting value). `runs/phase3/` there must not be deleted.
>
> **State on 24 Nov 2026.**
> - **Phases 0–2 ran** (20–23 Nov, 116 new runs). Results: [extension_0_2_results.md](extension_0_2_results.md);
>   specification: [docs/extension_study.md](../extension_study.md).
> - **Phase 3 is built and pushed** (GitHub `main` = `543cc53`; commits `e4b20df`, `2e7fb83`, `543cc53`). It runs
>   unattended from a fresh clone: `bash tools/run_phase3_unattended.sh` plus `bash tools/phase3_watchdog.sh`.
> - The binding specification of phase 3, with the rules as coded, is [docs/extension_phase3.md](../extension_phase3.md).
>   This plan gives the reasons, the schedule and the thesis integration.
>
> **Added 28 Nov 2026: the update-ratio pilot** (§ 5, "Update-ratio pilot"; specification
> [docs/utd_pilot.md](../utd_pilot.md)). It tests REDQ's claim that the critic ensemble allows many critic updates per
> environment step, which chapter 2 uses as a reason for the ensemble. No campaign so far tested it: all of them made
> two critic updates per step (review point 7 in `thesis/REVIEW_ISSUES.md`). 24 runs + 4 smoke runs, run unattended from
> its own clone; it waits until no other training runs on the machine.
>
> **Result, 2 Dec 2026:** all 28 runs valid. Both architectures learn faster at G = 20, HIL-SERL's two critics most
> (AULC 57 → 84 %, 6 of 6 pairs); their over-estimation does not grow. Of the reading table below, the second row
> applies: the first reason for the ensemble does not hold here. Details: [utd_pilot_results.md](utd_pilot_results.md).

## 0. Phase 3 at a glance (design as pushed, 24 Nov 2026)

**Question.** On a harder task, how much does learning depend on the operator's *consistency*? And what helps:
grading the corrections, the robot asking for help, both together, or E2HiL's data selection?

**What phases 0–2 changed** ([extension_0_2_results.md](extension_0_2_results.md)):
- **Imitation is the lever.**
  - Without imitation, careless corrections cost nothing measurable and grading has nothing to do; this was shown
    three times.
  - Under imitation, carelessness costs reliability: 15 points after 8 000 steps on the cuboid.
  - The behavioural discard wins most of it back: +13 points over imitating everything (p 0.062) and +15 over a random
    discard of the same size (p 0.031).
  - So the no-imitation grading arms (`discard`, `perfect`) and `bc-reweight` are dropped.
- **The hex peg from the wider start range is the task.**
  - It is the only candidate whose operators differ when they act alone: a careful expert succeeds in 100 %, a
    careless one in 33 %, the novice at skill 0.15 in 43 %.
  - In the pilots, the novice reached its first success without help later in 8 of 9 pairs.
- **The early stop misleads on hex.** Several pilots stopped on a lucky mini-evaluation at a ruler score of 0.33–0.52.
  Phase 3 uses a fixed budget.
- **Five runs diverged (NaN).** The three on hex froze within the first episodes, all with the intermediate int00 and
  seed 0. The cause is open, so phase 3 has a guard and starts with a probe.

**Design.**
- **Task:** the hex peg from the wider start range (±25 mm, ±0.2 rad); 6 demonstrations per operator and seed.
- **Operators (decided 24 Nov):** 3 experts and 3 intermediates, seeds 0–1, so 12 runs per arm, paired by operator and
  seed. No novices:
  - the careful and careless corrections of experts and intermediates differ most. In the screen they rescue a
    failing robot in 90–93 % (careful) against 20–27 % (careless); a novice's two conditions differ about half as
    much;
  - so every pair carries the full careful–careless contrast;
  - experts and intermediates behave almost alike on this task.
- **Two versions of every operator:** sometimes careless (40 % of takeovers, persistence 0.7) and always careful.
- **Learner:**
  - the ensemble as in the final study: 10 critics, minimum over 2, warm start of 5 000 updates, one update per step;
  - imitation weight λ_BC = 0.1, uniform (γ = 0);
  - discard share 40 %.

| step | campaign | runs | what it does |
|---|---|---|---|
| probe | `X0_probe` | 2 | phase 2's diverged hex run (keepall, int00, seed 0) twice, 3 000 steps; learner metrics and guard every 50 steps: which metric breaks first |
| smoke | `X_smoke` | 8 | every new code path once (one careless intermediate, 4 000 steps) |
| main | `X1_careless` | 144 | 12 arms, sometimes-careless operators |
| twin | `X2_careful` | 72 | 6 arms on the same operators, demonstrations and ruler (copied, checked by hash), never careless |

| arm | X1 | X2 | asking | use of the corrections |
|---|---|---|---|---|
| `hilserl` | x | x | – | plain HIL-SERL: 2 critics, no warm start |
| `e2hil` | x | x | – | E2HiL as published (minimum over the critics) |
| `e2hil-mean` | x | | – | E2HiL's mask alone (mean over the critics, HIL-SERL's actor) |
| `keepall` | x | x | – | keep every correction, no imitation |
| `bc` | x | x | – | imitate every correction |
| `bc-discard` | x | x | – | imitate; the behavioural score drops the lowest 40 % |
| `bc-random` | x | | – | imitate; a random 40 % dropped (same loss of data, blind) |
| `bc-perfect` | x | | – | imitate; exactly the careless ones dropped (reads the label): the ceiling |
| `asks-15` | x | | σ_Q, 15 % | keep every correction, no imitation |
| `random-15` | x | | random, as often | keep every correction, no imitation |
| `asks-15-bc` | x | | σ_Q, 15 % | imitate every correction |
| `aqi` | x | x | σ_Q, 15 % | imitate; the score drops the lowest 40 % |

- **Factorials:** asking × graded imitation is `bc` / `bc-discard` / `asks-15-bc` / `aqi`; E2HiL × operator is `hilserl` /
  `e2hil` × careless / careful.
- **Left out:**
  - `asks-30`, `bc-reweight` and `bc-outcome` (run once in phase 2's smoke test);
  - grading without imitation (null three times);
  - HiRIL: its requests are too short for the synthetic operators to answer, so it would not be a fair test. It is
    named as a limitation.

**Measurement: fixed budget** ([training_budget_and_measurement.md](training_budget_and_measurement.md)).
- **Budget:** every run trains exactly B = 20 000 environment steps.
- **The mini-evaluation observes:** it keeps running every 2 000 steps but never stops the run. Its first would-be stop
  is logged (`WOULD_STOP.json`), so steps and operator steps "until the stop" are still measured.
- **Checkpoints:** one every 2 000 environment steps, for every arm alike, so the warm start does not shift them. All ten
  are scored with the 9-pose ruler, each run right after training; then the run is pruned to the checkpoints its
  result needs.
- **Primary measures:**
  - *AULC*, the mean ruler success over the ten checkpoints. Careful experts and intermediates reach the ceiling early
    (pilot intermediates: 90–100 % after 6 000–8 000 steps, about as fast as on the cuboid), so differences show in
    speed;
  - *operator steps until the would-be stop*.
- **Secondary measures:**
  - success after 8 000 steps (comparable with phase 1);
  - success at B: the mean of the last three checkpoints (16 000, 18 000, 20 000), 27 trials;
  - operator steps over the whole budget. Asking keeps asking until the end, so this penalises it by construction;
  - the careless share of each run's takeovers.
- **Divergence guard:** the core learner metrics are checked every 100 steps. A NaN ends the run, which is retrained
  once from scratch; a second divergence is a technical failure, and its pair is left out and listed.
- **E2HiL diagnostics:** careless takeover states get their own label in E2HiL's batch statistics, so the share of
  careless against careful takeover states that E2HiL keeps is measured per run.

**Hypotheses** (details in § 6; Holm within each hypothesis on its primary measure):

| hypothesis | primary contrasts | measure |
|---|---|---|
| H4b grading under imitation | `bc-discard` − `bc`; `bc-discard` − `bc-random`; `bc` careless − careful (cost) | AULC |
| H3′ asking | `asks-15` − `keepall`; `asks-15` − `random-15` | operator steps until the would-be stop (and AULC) |
| H5′ combination | (`aqi` − `asks-15-bc`) − (`bc-discard` − `bc`); `aqi` − `hilserl` | AULC |
| H6 E2HiL | `e2hil` − `hilserl`, careless and careful; their difference; `e2hil` − `e2hil-mean` | AULC |
| H6 E2HiL's criterion | per E2HiL run: kept share of careless minus careful takeover states | paired over runs |
| H1′ dependency | expert − intermediate, per arm | descriptive |

**What it answers, and what it gives up.**
- **Answers:** dependence on the operator's *consistency*, with 12 full pairs per arm. This is close to a replication of
  phase 1 (grading under imitation, the cost of carelessness) on a second, harder task, plus asking and E2HiL where
  the operator matters.
- **Gives up:** dependence on *skill* on the hard task. It rests on phase 2's pilots (one novice, 12 runs), so the
  thesis reports it as a pilot finding, not a main result.

**Schedule.** About 0.8 runs per hour with two side by side, so about 19 runs a day; about 12 days in all.

| dates | second machine (unattended) | here |
|---|---|---|
| 24 Nov | fresh clone, setup, stage 0 (tests, hex tolerance sweep), NaN probe, smoke | – |
| 25 Nov – about 2 Dec | `X1_careless` (144) | phase-3 records prepared (`run_tables` ids, results folder README); thesis text that does not need phase 3 |
| about 2–6 Dec | `X2_careful` (72), analysis, results archive | – |
| 6–11 Dec | reserve (§ 5, phase 4), by trigger only | full analysis of the archive |
| 11–18 Dec | – | chapter 6 rebuilt around phase 3, chapter 7, abstracts; draft to the supervisor about 18 Dec |
| 19–31 Dec | – | corrections, submission |

If a day is lost (a reboot before the watchdog restarts it, a crash loop), the reserve shrinks first.

**Pages.** The supervisor copy has 78 of 80 pages. Phase 3 needs about 4 pages (design, one table, one figure, the
answers). They come from condensing the original-platform results, the comprehensive study and the first-machine
tables in chapter 6 into one "path to the final design" section.

---

## 1. Summary

**Where we stand (24 Nov).**
- **On the cuboid there was no operator dependency left to reduce.** On the revised platform every method reaches
  89–99 %, and every careful tier does the task alone (final study, 168 runs).
- **Phases 0–2 found the lever and the task:**
  - without imitation, carelessness costs nothing measurable (phase 0, replicated);
  - with imitation, it costs reliability, and the behavioural score wins most of it back, better than a random
    discard (phase 1);
  - on the hex peg from the wider start range, the operators differ again (phase 2).
- **Phase 3 tests the modules there:** grading under imitation, asking, both together and E2HiL, with careful and
  careless experts and intermediates.

| phase | what | runs | when | state |
|---|---|---|---|---|
| 0 | careful-operator control on the cuboid, and its rerun | 24 + 24 | 19–21 Nov | done |
| 1 | imitation on the cuboid: does grading pay when the learner imitates? | 60 | 21–22 Nov | done |
| 2 | harder task: operator screen, pilots, decision, smoke | 32 + screen | 20–23 Nov | done |
| 3 | main study on the hex peg: careless campaign, careful twin, probe, smoke | 226 | 24 Nov – about 6 Dec | pushed; starting |
| 4 | reserve: follow-ups by fixed triggers | ≤ 90 | 6–11 Dec | only if triggered |

All decisions for phase 3 are taken (§ 11).

---

## 2. Are the thesis questions answered?

| question | status | evidence so far | what phase 3 adds |
|---|---|---|---|
| **Main:** can asking and grading reduce operator dependency without a loss in success? | partly | cuboid: no dependency left to reduce; under imitation a dependency on consistency arises, and grading recovers most of it (phase 1) | the same on the harder task, with asking and both together |
| RQ1 dependency | answered for the original platform and the cuboid; dependency on skill back on hex (pilot) | ICC 0.60 / 0.99 (original platform); none on the cuboid; hex novice slower in 8 of 9 pilot pairs | dependency on consistency per arm (careless − careful); expert − intermediate, descriptive |
| RQ2 ensemble | answered | parity after the fix; the warm start speeds learning | HIL-SERL stays as the reference arm |
| RQ3 asking | partly | 15 %: −27 % operator steps, timing beats random requests (final study) | the same where the task is harder |
| RQ4 grading | answered under imitation on the cuboid | phase 1: +13 points over imitating everything, +15 over a random discard | the replication on hex, with 12 full pairs |
| RQ5 combination | weak | no interaction while grading was null; E2HiL equal to keep-all at the ceiling | the factorial under imitation; E2HiL where the operator matters |

---

## 3. Why nothing made a difference on the cuboid

1. **Ceiling.** On the revised platform every arm reaches 91–95 % in the final study. Final success cannot show a
   benefit; only speed and operator effort can.
2. **The tiers are equal on that task.** Stage 0 of the final study (cuboid, rotation control):
   - careful operators of every tier succeed alone in 97–100 % of attempts and rescue in 70–100 %;
   - the novice at skill 0.3 is almost as good as the expert, so nothing makes the result depend on the operator;
   - careless takeovers are clearly worse: alone 47–53 %, rescue 30 %.
3. **Grading has no lever without imitation.**
   - A dropped takeover leaves only the intervention buffer, which supplies half of every batch. Its steps stay in
     the online buffer.
   - Off-policy learning treats a careless action with its real outcome as valid data. Its cost arises while it
     happens. Deleting the data afterwards cannot undo that.
4. **Imitation is where operator quality bites.** On the first machine (original platform), an imitation loss of
   weight 0.1 collapsed novices: 13 % with imitation alone, against 65 % without; 8 % even when weighted by the
   perfect score.
   - **The weights are relative.** The loss is a weighted mean, normalised by the sum of the weights. Grading only
     shifts weight between an operator's corrections; it cannot protect against an operator whose corrections are all
     poor.
   - **The sometimes-careless operator is the opposite case.** It mixes good and bad corrections, and that is where
     relative grading works.

Phases 0–1 confirmed points 3 and 4 on the cuboid.

---

## 4. Strategy

| problem | change | state |
|---|---|---|
| ceiling | a harder task and a fixed budget, with AULC as the primary measure | phase 2 chose the hex peg from the wider start; careful experts and intermediates still learn it fast, so speed (AULC) carries the comparison |
| no lever for grading | imitation of the corrections (λ_BC = 0.1, the value of every earlier imitation run) | confirmed in phase 1 |
| no baseline for the cost | a careful twin for every main condition | `X2_careful` |
| operators equal | careful and careless versions of the same experts and intermediates; skill only in the pilots | phase 3 measures dependency on consistency |
| asking only at the ceiling | asking at 15 %, random requests, asking × imitation on the harder task | `X1_careless` |
| a published competitor | E2HiL, with and without the careless operator, and its mask alone | `X1`/`X2` |

The sometimes-careless operator (40 % careless, persistence 0.7) is the main condition; the careful operator is the
twin.

---

## 5. The phases

### Phase 0 — careful-operator control, cuboid (done)

The final study's keep-everything arm with the careless share at 0 (`F3_careful_hard`, `F4_careful_standard`), 24 runs
paired with the final study; run alone on 19–20 Nov and again as part of the phases 0–2 pipeline. Without imitation,
careful and careless operators gave the same success; the hint of a faster start did not replicate.

### Phase 1 — imitation, cuboid (done)

Twins of the final study on its operators, demonstrations and ruler (copied, checked by hash): `F5_bc_standard`
(careless; `bc`, `bc-discard`, `bc-random`, `bc-perfect`, 48 runs) and `F6_bc_careful_standard` (careful; `bc`, 12
runs). Imitation halves the operator's steps with good corrections; with careless ones it costs reliability, and the
behavioural discard recovers most of it.

### Phase 2 — the harder task (done)

Operator screen of four candidates (hex peg; cuboid with a tighter tolerance; cuboid from a wider start; hex peg from a
wider start), learning pilots of the two that passed, the decision and a smoke test of the new arm types. The rule
chose the hex peg from the wider start range (by the fallback: the diverged runs distorted the pilot means, but the
choice stands without them). Details: [extension_0_2_results.md](extension_0_2_results.md).

### Phase 3 — main study on the harder task (pushed; starting 24 Nov)

See § 0 and the specification [docs/extension_phase3.md](../extension_phase3.md). The design of 19 Nov (16 arms with
novices, `X2` with 5 arms, success at B as the primary measure, HiRIL optional) is superseded:
- by the results of phases 0–2 (23 Nov);
- by the author's decisions on E2HiL and on the no-imitation discard arm (23 Nov);
- by the decision for experts and intermediates only (24 Nov).

### Update-ratio pilot (added 28 Nov; built as 47e87e7 + d10c850, pushed 1 Dec; RAN 1–2 Dec, results in [utd_pilot_results.md](utd_pilot_results.md))

**Why.** Chapter 2 gives four reasons why a critic ensemble may help. The first is REDQ's: the minimum over a random
subset of the critics removes the over-estimation without the full pessimism of a minimum over all, so the learner can
make many critic updates per environment step (G = 20 in REDQ, one actor update per step) and learn from fewer
environment steps. Two critics over-estimate at that ratio. Every campaign of the thesis made G = 2 (one learner step
per environment step, `cta_ratio` 2), and the original platform about 1, so the first reason was never tested, while
chapter 2 says that Sec. 6.2 tests "these advantages".

**Design** (specification [docs/utd_pilot.md](../utd_pilot.md), configs `examples/campaigns/utd_pilot/`):

| arm | critics | target | critic updates per env step |
|---|---|---|---|
| `hilserl` | 2 | minimum of both | 2 |
| `ens` | 10 | minimum of a random 2 | 2 |
| `ens-g20` | 10 | minimum of a random 2 | 20 |
| `hilserl-g20` | 2 | minimum of both | 20 |

- **Task and operators.** The standard cuboid task with careful operators: 3 experts and 3 intermediates from the
  ensemble-fix ablation's roster, one seed, so 24 runs paired by operator. A smoke test of 4 runs comes first.
- **Same setting for all arms.** One actor update per step in every arm and no warm start, so the arms differ only in
  the critics and the critic updates per step. The G = 2 arms repeat the ablation's `ens` and `hilserl` under a fixed
  budget.
- **Fixed budget.** B = 10 000 environment steps, with ten checkpoints (every 1 000 steps), all scored on the ruler.
- **The critics' estimation bias.** The ruler also records REDQ's normalised bias, the critics' estimate against the
  exact discounted return of a successful ruler trial: bias = mean (Q − G) / mean |G|. G_t = γ^(T−1−t) because the
  reward is 1 at the insertion and 0 otherwise.
- **Divergence.** The guard is on, and first-attempt divergences are counted as a result.
- **Measures.** AULC is primary. Also success at 2k, 4k and 6k steps, success at B, the bias (mean and minimum over
  the critics), the share of estimates above 1, and hours per run.
- **Contrasts.** Ensemble 20 vs 2; two critics 20 vs 2; their interaction; at 20 the ensemble vs two critics; the bias
  contrasts. Sign and Wilcoxon tests, with Holm over the four main contrasts. Six pairs give a smallest possible
  p of 0.031, so the pilot gives a direction.

**Reading, fixed now:**

| outcome | what the thesis says |
|---|---|
| the ensemble gains from G = 20 (AULC or early success), two critics gain less or lose, the two critics' bias grows while the ensemble's stays near 0 | REDQ's first reason holds in HIL-SERL: the ensemble allows a higher update ratio, and the thesis's ensemble ran below the ratio where its main advantage lies |
| both gain alike, and neither bias grows | with demonstrations, 50/50 batches and layer-normalised critics, two critics are already stable at G = 20 (as RLPD and DroQ report); the first reason does not apply here |
| neither gains | the update ratio is not the bottleneck of this task; the robot's interaction, not the learner, sets the pace |
| the two critics diverge or over-estimate and lose, and the ensemble does not gain | the ensemble protects, but brings no speed: a stability argument, not an efficiency one |

**Cost and place.**
- **Learner speed.** A G = 20 run makes 20 instead of 2 critic updates per step, so it takes several times as long; at
  one update per step the learner sets the pace. The smoke measures each arm's speed and the pipeline writes the
  estimated duration into `RUN_STATUS.md`. A rough estimate is 2.5–3.5 days on one machine.
- **Which machine.** On the first machine it runs at once (one run at a time on its 8 GB GPU), with results around
  1–2 Dec. On the second machine it waits for phase 3 (about 6 Dec), with results around 9–10 Dec. Either is in time
  for the chapter 6 rebuild (11–18 Dec).
- **Its own clone.** The pilot runs from a separate folder (`aqi_utd_pilot`) and never beside another training.

**Thesis integration** (about half a page):
- Sec. 6.2 gets a paragraph "More critic updates per step" with a small table (the four arms: AULC, success at 4k, bias).
- Ch. 2's sentence "tested in Sec. 6.2" becomes true.
- Ch. 3 and the appendix state G = 2 for the critics and 1 for the actor (review point 7).
- Ch. 7: a verdict sentence, and the threat "low update ratio" either removed or kept with the pilot's limits (one
  task, six pairs).

### Phase 4 — the temperature limit and the operator-time controller (built 3 Dec, pushed 6 Dec)

The author decided on 3 Dec to run one last campaign that answers the open questions properly, with reading rules
fixed before it runs. It replaces the reserve below. Specification with every rule as coded:
[docs/extension_phase4.md](../extension_phase4.md).

**Why these two fixes (the numbers are phase 3's; they stay out of the public specification):**
- **Temperature.** In all 108 imitation runs α rose above its start value 0.01, at 4 000–7 000 environment steps
  (median 5 500), and ended at 0.054–0.133. It never rose above 0.01 in the 108 runs without imitation. With
  imitation, unaided success in training fell to 0–3 % over the last 6 000 steps (52–81 % without), while the
  deterministic ruler stayed at 93–100 %. The sampled-action test then showed that the finished imitation policies
  lose 71–83 points when they sample (72 of 72 runs), and the others none ([sampled_ruler_results.md](sampled_ruler_results.md)).
  Over the last 6 000 steps the imitation arms' entropy sits at SAC's target (about −3): α rose until the policy was
  as wide as the target. At α ≈ 0.01 their entropy was about −6. A limit at the start value is inert without
  imitation and keeps an imitating policy narrow.
- **Operator time.** "Asks in 15 % of the steps" cost 44 % operator time, and random requests "as often" cost 29 %, so
  phase 3's comparison of asking and random did not hold operator time equal ([hex_asking_offline.md](hex_asking_offline.md)).
  Early on, an answered σ_Q request gave 2.5–3 times as many insertions per operator step as a random one. A
  controller that adapts the rate to a target share of operator steps (25 %), the same in both arms, makes their
  comparison a test of timing. Simulated: about 27 % over the budget, with an early floor near 40 %.

**Design.** Y_smoke (4 runs, 6 000 steps; gates the main campaign), Y1_careless (7 arms × 12 = 84: `keepall`,
`asks-ctrl`, `random-ctrl`, `bc-cap`, `bc-discard-cap`, `bc-random-cap`, `aqi-ctrl-cap`), Y2_careful (`bc-cap`, 12),
then the sampled-action test on the end checkpoints. Inputs copied from phase 3's X1_careless and checked by hash.
Compared with the proposal of 2 Dec (48 + 24 runs): `keepall` again as a drift check (12), `bc-random-cap` so that
grading under the limit is tested against blind discarding (12), the full method with the controller (12); the
careful twin only for `bc-cap` (the cost of carelessness under the limit).

**Questions and reading rules (fixed in the specification):**

| question | primary contrast | reading |
|---|---|---|
| Q1 the limit | unaided success (last 6 000 steps), `bc-cap` / `bc-discard-cap` vs phase 3's `bc` / `bc-discard`; sampled drop | works / works in part / does not change imitation; "not tested" if any limited run broke the limit |
| Q2 grading under the limit | AULC: `bc-discard-cap` − `bc-cap`, − `bc-random-cap`; careless − careful | as phase 3's H4b |
| Q3 asking at controlled operator time | AULC `asks-ctrl` − `random-ctrl`; operator steps and AULC vs `keepall` | timing beats chance or not; marked CONFOUNDED if unmatched (> 3 points apart) and in favour of the arm with more operator time; saving with a 10-point AULC margin |
| Q4 the full method | operator steps and AULC, `aqi-ctrl-cap` vs `keepall`; vs `bc-discard-cap` | saving with the margin |

Checks: the limit (manipulation), the operator-time match (|asks − random| ≤ 3 points), drift (`keepall` Y1 vs X1:
|mean| < 5 AULC points and p ≥ 0.05). Holm within each question, bootstrap intervals.

**Time.** 100 runs at about 33 runs a day, so about 3 days, plus about 2 h for the sampled-action test. If started on
4 Dec, results about 7 Dec. (The design as of 3 Dec. With the additions of 5 and 6 Dec below: 308 runs, about 13 days.) The thesis has 1 page left (79 of 80), so phase 4 needs space from elsewhere.

**Added 5 Dec 2026 (author: "using the new hard task, without imitation, using sometimes careless operator, using
discard, [keep] all, reweight, outcome filter, perfect filter etc."): Y3 (then `Y3_grading`), question Q5.** Why: grading without
imitation was only ever tested on the cuboid, where carelessness cost a learner without imitation nothing (careful
control, 20 Nov; final study: every grading arm at the ceiling). On the hex peg it cost `keepall` 6.9 AULC points
(careless vs careful, 1 / 10 / 1, p = 0.003, all six operators), but no phase-3 arm without imitation used a score.
The score's validity there is the weak case: AUROC 0.64 within a run without imitation (0.81–0.85 with).

- **Arms** (no imitation, free temperature; each is `keepall` plus one setting): `discard` (score, 40 %),
  `discard-random` (40 %), `reweight` (replay priority from the score, the inconsistent-operator study's settings),
  `outcome` (drops the takeovers of failed episodes, no warm-up), `perfect` (drops the careless ones). 60 runs; Y1's
  `keepall` is the reference (same inputs, paired by operator and seed). Not added: a careful `keepall` (phase 3's X2
  serves, under the drift check), re-weighting or the outcome filter under imitation (discarding already matched the
  perfect filter under imitation in phase 3, so there is little room above it).
- **Contrasts:** N1–N5 vs `keepall` (discard, reweight, outcome, perfect) and discard vs random, Holm over the five;
  exploratory E1 discard vs perfect, E2 discard vs reweight, E3 careless `keepall` (Y1) vs careful (phase 3 X2).
- **Reading:** the perfect filter first (can removing careless corrections help at all?), then each use; "hurts" is
  reported as such (the outcome filter dropped 56 % of the takeovers in its one earlier run, with imitation).
- **Power:** the perfect filter can win back at most what carelessness costs (6.9 points), and less, because the
  spoiled episodes stay in the replay; a small real gain may not reach significance with 12 pairs.
- **Smoke:** `reweight` and `outcome` once each in Y_smoke (their first runs without imitation on this stack); a
  separate check, never gating Y1.
- **New measure for every arm:** a filter table from the takeover logs (dropped share, careless among the dropped,
  careless ones dropped, score's positive part careful vs careless). On phase 3's real runs: `bc-discard` dropped
  37.7 %, 67.4 % of it careless (base rate 38.8 %), and caught 66.1 % of the careless takeovers; `bc-perfect` caught
  95.5 % (the rest fell inside the 1 000-step warm-up).
- **Order and time:** smoke (6), Y1, Y2, sampled test, interim report (Q1–Q4 complete after about 3 days), Y3, final
  report. 174 runs (with `aqi-ctrl` below), about 5½ days; disk about 110 GB (308 runs, about 13 days, 200 GB
  with the ensemble campaigns below).

**Added later on 5 Dec 2026 (author: "what about AQI, add tests with no imitation, to test all together"): `aqi-ctrl`
in Y3, question Q6; the campaign renamed `Y3_no_imitation`.** Why: every full-method arm so far imitated the
corrections, and in phase 3 asking and graded imitation did not add up (interaction −9.3 AULC points, 2 / 10 / 0,
Holm p = 0.048). Without imitation, the full method had never run on a task where carelessness costs.

- **Arm:** `aqi-ctrl` = Y1's `asks-ctrl` (σ_Q gate, operator-time controller 25 %) plus the score's 40 % discard; no
  imitation, no limit (it differs from `aqi-ctrl-cap` only in λ_BC and the limit). 12 runs. With Y1's `keepall` and
  `asks-ctrl` and Y3's `discard` it completes asking × grading as a 2 × 2 without imitation.
- **Contrasts (Q6, Holm over W1–W4, read like Q4):** W1 operator steps and W2 AULC (margin) against `keepall`; W3
  against `discard` (what asking adds); W4 against `asks-ctrl` (what grading adds). Exploratory (Holm over the two):
  W5 the interaction (`aqi-ctrl` − `asks-ctrl`) − (`discard` − `keepall`), W6 `aqi-ctrl-cap` − `aqi-ctrl`.
- **Order inside Y3:** the runner trains arm by arm, so the arms now run from the most to the least needed: discard,
  perfect, aqi-ctrl, discard-random, reweight, outcome.
- **Caveats:** the 2 × 2 spans Y1 and Y3 (a few days apart, same machine and inputs); an interaction needs four runs
  per pair, so with 12 pairs only a large one reaches significance. At the same operator time, `aqi-ctrl` keeps 40 %
  fewer corrections than `asks-ctrl`.

**Added later on 5 Dec 2026 (author: "also test the gradient update rate for ensemble and also the effect of the
Bernoulli mask, I would like also to examine the ensemble, add them, also to the study"): `Y4_ensemble`, questions Q7
and Q8, and the critics' bias on the ruler in every phase-4 campaign.** Why: RQ2 (the ensemble) had nothing in phase 4.
Two design choices were never tested on the hex peg. (1) The update rate: every campaign made G = 2 critic updates
per step, REDQ's reason for an ensemble is G = 20; the pilot (cuboid, careful, 1 seed) found G = 20 faster for both
designs, two critics most (AULC 57.0 → 83.7 %, ensemble 61.3 → 74.1 %, interaction −13.9), no growing
over-estimation (bias pooled over the last three checkpoints ≈ 0), estimates above 1 in 10 % of steps for two
critics at G = 20. (2) The Bernoulli(0.8) mask (thesis ch. 3: it makes σ_Q reflect missing knowledge), never
switched off in any campaign. Phase 3 for reference: warm-started ensemble vs HIL-SERL +6.7 AULC careless (8 / 3 / 1,
p = 0.12), +13.0 careful.

- **Arms** (48 runs, no imitation, no limit, Y1's inputs): `ens-nomask` (keepall, `bootstrap_p` 1.0),
  `asks-ctrl-nomask` (asks-ctrl, `bootstrap_p` 1.0), `ens-g20` (keepall, `cta_ratio` 20), `hilserl-g20` (phase 3's
  hilserl: no warm start, `cta_ratio` 20). The warm start keeps G = 2 (`train_aqi_rlpd.py` applies `--cta_ratio` to
  the online loop only). Wall-clock cap 960 min for Y4.
- **Q7 (Holm over U1–U4):** U1 ens-g20 − keepall (Y1), U2 hilserl-g20 − hilserl (phase 3 X1, cross-phase), U3
  ens-g20 − hilserl-g20, U4 the same on the bias (last three checkpoints; lower = the ensemble estimates lower).
  Exploratory U5 ens-g20 − keepall on the bias, U6 the interaction (ens 20 − 2) − (two critics 20 − 2).
- **Q8 (Holm over M1–M3):** M1 ens-nomask − keepall, M2 asks-ctrl-nomask − asks-ctrl, M3 asks-ctrl-nomask −
  random-ctrl (matching ≤ 3 pp). Exploratory M4 σ_Q at the operator's own takeovers (ens-nomask − keepall; the
  mask's purpose), M5 the bias.
- **New checks:** update rate (every G20 run logs `cta_ratio` 20 online, every other phase-4 run 2; else Q7 "not
  tested"); mask (no-mask runs `critic_bootstrap_frac` ≥ 0.999, masked phase-4 ensembles 0.7–0.9; else Q8 "not
  tested"); smoke runs `ens-g20` and `ens-nomask` once each with a non-gating check, plus a non-gating check that the
  ruler recorded the bias. Phase 3's real logs: keepall's mask share 80.0 %, hilserl's 100 %; phase 3's learner rows
  have no `cta_ratio` (added with the pilot).
- **The critics' bias everywhere:** `eval.q_bias: true` in Y_smoke, Y1, Y2, Y3, Y4 (records only, no random numbers,
  switches itself off on an error; the drift check keepall Y1 vs X1 also guards against a change of the ruler).
- **Ensemble table** in the report for every arm, phase 3's included: critics, updates, mask share, σ_Q at own
  takeovers (first / last 6k / all), learner Q, bias, estimates above 1, retried runs, learner hours.
- **Caveats:** the ensembles have the warm start and the two critics not (as in phase 3); one update rate; the bias
  only on successful trials; σ_Q only at the operator's takeovers; without the mask the critics still differ by
  initialisation and target draws.
- **Order and time:** smoke (8), Y1, Y2, sampled test, interim report (Q1–Q4, about 3 days), Y3, second interim
  report (Q1–Q6, about 5½ days), Y4 (ens-nomask, asks-ctrl-nomask, ens-g20, hilserl-g20), final report. 224 runs,
  about 9½ days (the 24 runs at G = 20 about 5–7 h each, about 3 days; least certain); disk about 140 GB.
  (Superseded on 6 Dec by the block below: Y4_ensemble is split into Y4_mask and Y5_update_rate.)

**Widened on 6 Dec 2026 (author: "I wanted also to check how the Bernoulli mask difference changes the experiments.
0.7 0.8 and also the gradient updates, how increasing them change with respect to Hil-Serl and Ensemble Extended
Hil-Serl"): `Y4_ensemble` becomes two campaigns, `Y4_mask` (48 runs) and `Y5_update_rate` (84 runs).** Why: one
level each (no mask; G = 20) shows whether a setting matters, not how the outcome changes with it. The author asked
for the dose: the mask at 0.7, 0.8 and none, and a ladder of update rates for both designs.

- **Y4_mask** (G = 2): `ens-p07`, `ens-nomask` (keepall at 0.7 and 1.0), `asks-ctrl-p07`, `asks-ctrl-nomask`. Y1's
  keepall and asks-ctrl are the 0.8 level. Expected: a stricter mask gives each critic less data, so σ_Q should rise
  (0.7 > 0.8 > none); whether asking's timing improves with it is open.
- **Y5_update_rate**: `hilserl` (G = 2 again in this phase, so the two-critic ladder lies in one phase; U14 compares it
  with phase 3's), `hilserl-g5`, `ens-g5`, `hilserl-g10`, `ens-g10`, `hilserl-g20`, `ens-g20`. The ensemble at 2 is
  Y1's keepall. Both designs at each rate next to each other, the slow rates last, so a campaign cut short still
  compares both at every rate it reached. Wall-clock cap 960 min.
- **Q7 (Holm over U1–U5):** U1 the ensemble's slope and U2 the two critics' slope (per pair, least squares of AULC on
  log2 G over 2, 5, 10, 20: AULC points per doubling); U3 slope difference (which design gains more; the pilot: two
  critics, interaction −13.9 between 2 and 20); U4 ens-g20 − hilserl-g20 AULC; U5 the same on the bias (lower).
  Exploratory U6–U14: the 20 − 2 endpoints, ensemble − two critics at 2, 5 and 10, the bias slopes, estimates above 1
  at 20, the two critics at 2 against phase 3.
- **Q8 (Holm over M1–M6):** ensemble without the mask and at 0.7 against 0.8 (M1, M2), asking likewise (M3, M4),
  asking without the mask and at 0.7 against random requests (M5, M6; matching ≤ 3 pp each). Exploratory M7, M8 σ_Q
  at the operator's own takeovers (lower without the mask, higher at 0.7), M9, M10 the bias.
- **Checks:** update rate per arm (every Y5 run logs its own G online, every other phase-4 run 2); mask per run
  (≥ 0.999 without, within 0.05 of 0.7 or 0.8 with it). The smoke is unchanged (ens-g20, ens-nomask: the same code
  paths as G = 5, 10 and p = 0.7).
- **Report:** a table of both designs at each rate (AULC, paired difference, bias, estimates above 1, learner hours)
  and one of the mask levels (batch share, ensemble and asking AULC against 0.8, asking's operator share, σ_Q first
  and last 6k, bias).
- **Order and time:** smoke (8), Y1, Y2, sampled test, interim (Q1–Q4, about 3 days), Y3, interim 2 (Q1–Q6, about
  5½), Y4_mask, interim 3 (+ Q8, about 7), Y5_update_rate, final (+ Q7). 308 runs, about 13 days: 236 runs at G = 2
  (about 7 days at 33 a day), then 24 at G = 5 (about 1 day), 24 at G = 10 (1½–2) and 24 at G = 20 (about 3); the
  learner's time grows about linearly with G (pilot: 0.4–0.6 h per 10 000 steps at 2, 2.1–3.3 h at 20). Disk about
  200 GB. If started on 7 Dec: Q1–Q6 about 12–13 Dec, Q8 about 14 Dec, Q7 about 20 Dec.
- **Cuts if time is short:** drop G = 5 (24 runs, about 1 day; the slope then has three points), or `asks-ctrl-p07`
  (12 runs, about ½ day). The order already makes a late cut cheap: Q1–Q6 and Q8 do not depend on Y5.
- **Caveats:** the ensembles keep their warm start and the two critics have none (as in phase 3); a straight line in
  log2 G summarises the trend, the table shows where it levels off; per environment step, not per hour of compute.

### Phase 4 — the earlier reserve (≤ 90 runs, 6–11 Dec), triggered by results, not by wishes (superseded 3 Dec)

| trigger | follow-up |
|---|---|
| a primary contrast at 0.05 < p < 0.15, in the expected direction for experts and intermediates alike | a third seed for the arms involved (+6 runs per arm) |
| imitation hurts even careful operators (`bc` < `keepall`, careful) | λ_BC = 0.03 for `bc` and `bc-discard`, careful and careless |
| graded imitation recovers with the careless operator | a uniformly weak operator (careful novice at skill 0.15) with `keepall`, `bc` and `bc-discard`: relative grading should not help (§ 3.4); this also documents the skill dependency on hex |
| the probe reproduces the divergence and the main campaign loses pairs to it | a fix (for example gradient clipping in every arm) and a rerun of the lost pairs: a design change, decided by the author |
| everything at the ceiling, AULC included | no further task in the time left: reported as a ceiling result on a second task |

---

## 6. Hypotheses and analysis, fixed before the main runs

| hypothesis | primary contrast (paired by operator and seed) | primary measure |
|---|---|---|
| H4a lever: without imitation, carelessness costs little and grading recovers nothing | careful keepall − careless keepall; perfect − keepall | answered on the cuboid (final study, phase 0); not retested |
| H4b with imitation, carelessness costs, and a valid score recovers part of it | `bc-discard` − `bc` and `bc-discard` − `bc-random` (recovery, score against data loss); `bc` careless − careful (cost); `bc-perfect` as the ceiling | AULC |
| H3′ asking below the operator's own rate saves effort without loss and is better timed than random | `asks-15` − `keepall`; `asks-15` − `random-15` | operator steps until the would-be stop; AULC |
| H5′ asking and graded imitation add up and beat HIL-SERL | (`aqi` − `asks-15-bc`) − (`bc-discard` − `bc`); `aqi` − `hilserl` | AULC |
| H6 E2HiL helps HIL-SERL, more so with a careless operator; its entropy criterion drops careless states | `e2hil` − `hilserl` careless and careful, and their difference; `e2hil` − `e2hil-mean`; kept share careless − careful | AULC; kept share |
| H1′ dependency on the operator | expert − intermediate per arm | descriptive (both tiers are similar on this task) |

**Tests.**
- Exact sign test and exact Wilcoxon signed-rank, per arm pair; an interaction is tested on its per-pair differences.
- Holm correction within each hypothesis's primary contrasts.
- Everything else is reported as secondary, uncorrected: success after 8 000 steps, success at B, both operator-step
  measures.
- Diverged or crashed runs never enter a contrast; their pairs are listed.
- Per-run records with `run_tables.py` in every results document (summary on top, every run at the bottom).

**Reading.**

| outcome | thesis statement |
|---|---|
| H4b holds on hex | careless corrections hurt when the learner imitates them, and an online score wins back part of the loss; shown on two tasks |
| imitation costs nothing with careless operators on hex | careless corrections are harmless on this task; grading is a safeguard without measurable benefit |
| imitation hurts even careful operators | imitating corrections is the risk itself; grading only softens it, and the safer design does not imitate |
| H3′ holds | asking is a budget tool that holds on a harder task |
| the H5′ interaction is positive | asking and graded imitation add up: the full AQI design |
| H6: E2HiL equals HIL-SERL with both operators | published data selection without imitation does not address careless corrections, as grading without imitation did not |
| H6: E2HiL gains more with the careless operator, or keeps fewer careless states | the entropy criterion picks up careless corrections without a label: a competitor to the behavioural score |

---

## 7. Compute and time (second machine only)

- **Speed:** the hex pilots ran at 1.3–1.5 runs per hour with the early stop. With a fixed 20 000 steps and ten scored
  checkpoints, expect about 0.8 runs per hour with two side by side (about 19 a day). E2HiL's update costs about
  twice as much; its runs take longer.
- **Disk:** each run is pruned right after scoring (best window and last three checkpoints), so the study uses about
  150 GB. The machine check asks for about 250 GB, to be safe.
- **Unattended:**
  - a lock keeps a second copy from starting;
  - the watchdog restarts the pipeline if it dies (and from a reboot, through the machine's cron entry);
  - an interrupted run is retrained from scratch, never resumed from a checkpoint.
- **If it runs late:** the order is fixed (probe, smoke, `X1`, `X2`), and the reserve shrinks first. If `X2` cannot finish
  by about 8 Dec, `X1` is analysed alone and the careful twin is reported as far as it ran.

---

## 8. Work list

| step | content | state |
|---|---|---|
| P0–P2 | phases 0–2: twins of the final study, task knobs, screen, pilots, decision, smoke | done, pushed (`a290c12`, `bbba45f`) |
| P3 | phase 3: fixed budget, would-be stop, environment-step checkpoints, divergence guard, E2HiL arms and diagnostics, configs, analysis, tests, rehearsal, fresh-clone support, watchdog | done, pushed (`543cc53`) |
| P4 | paste-in prompt for the machine's Claude: clone, setup, preflight, launch, watchdog, @reboot entry | given on 24 Nov |
| U | update-ratio pilot: `--cta_ratio` (online critic updates per learner step), `eval.q_bias` (the critics' bias on the ruler), configs `utd_pilot/U0_smoke`, `U1_main`, analysis `utd_pilot_analysis.py`, suite `--suite utd`, launcher with wait + watchdog, tests, rehearsal | built 28 Nov (47e87e7, d10c850), pushed 1 Dec; ran 1–2 Dec after the sampled-action test |
| SR | sampled-action ruler test: 120 finished phase-3 runs scored with the most likely and with sampled actions, from the ruler's poses and from training's own starts; `examples/sampled_ruler.py`, launcher, tests, rehearsal on the real records (stand-in ruler, no GPU); reading rules fixed beforehand in `docs/sampled_ruler.md` | built and pushed 1 Dec (`0ddb29c`), ran 1 Dec |
| SRA | when its archive arrives: `results/second_machine/2026-12_sampled_ruler/`; first the report's check against the recorded scores, then the reading; `phase3_results.md` § 4 and § 7; decide on the reserve runs | analysed 2 Dec: [sampled_ruler_results.md](sampled_ruler_results.md); reserve runs open |
| UA | when its archive arrives: `results/<machine>/2026-12_utd_pilot/`; run_tables ids; results document; Sec. 6.2 paragraph; review point 7 | analysed 2 Dec: [utd_pilot_results.md](utd_pilot_results.md); thesis text open |
| A | when the archive arrives: unpack into `results/second_machine/2026-11_phase3/`; `run_tables` ids for `X0`, `X_smoke`, `X1`, `X2` and the root README; `phase3_analysis.py` on the export; results document with per-run records; thesis | open |

The handoff pattern:
- nothing waits for a person;
- nothing is pushed from the machine;
- the results come back as `results/phase3_results_<date>.tgz` with its SHA-256.

---

## 9. Thesis integration (≤ 80 pages including the appendix; now 78)

- **Chapter 6:**
  - phase 3 becomes the main evidence for RQ3–RQ5 and for the main question, read as dependency on the operator's
    consistency;
  - the final study stays as the result at the ceiling;
  - phases 0–1 show how the lever was found;
  - phase 2 gives the task choice and the skill pilot;
  - the original platform shrinks to one section (history and the flaw).
- **Chapter 5:** imitation with uniform weights and the uses of a score (discard, random discard, perfect filter) in one
  table; the fixed budget and AULC.
- **Chapter 3:** the hex peg from the wider start range and the operator screen on it.
- **Chapter 7:**
  - synthesis and verdicts from the reading table in § 6;
  - the outlook item "the full combination on the harder task" is replaced by what phase 3 leaves open: the skill
    dependency on hex, real operators, HiRIL with answerable requests.
- **Space:** about 4 pages, from compressing the original-platform tables and moving per-campaign detail to the
  appendix.

---

## 10. Risks

| risk | mitigation |
|---|---|
| careful experts and intermediates reach the ceiling so early that even AULC separates nothing | success after 8 000 steps and operator steps as further measures; reported as a ceiling result on a second task |
| the NaN divergence recurs | guard plus one retry per run; probe first; a fix only by the author's decision (phase 4) |
| runs take longer than assumed | the reserve shrinks first; `X1` alone is analysable |
| the machine reboots or the pipeline dies | watchdog with a cron entry at reboot; the pipeline resumes, interrupted runs are retrained from scratch |
| disk full mid-campaign | per-run pruning after scoring; the machine check warns before the start |
| too many contrasts | primary contrasts and Holm fixed here; everything else secondary |
| the skill dependency is asked for in the defence | phase 2's pilot (8 of 9 pairs), reported as a pilot; the reserve trigger with a careful novice |

---

## 11. Decisions (all taken)

1. **Deadline:** end of December 2026; draft to the supervisor about 18 December.
2. **Disk:** each run is pruned after scoring (best window and last three checkpoints); nothing else is deleted.
3. **HiRIL:** out; named as a limitation (its requests are too short for synthetic operators to answer).
4. **Publishing:** code and configs are on GitHub (`main` = `543cc53`); results and results documents stay local.
5. **E2HiL** is in, with a careful-operator control and a mask-only arm; the no-imitation `discard` arm is dropped
   (23 Nov).
6. **Experts and intermediates only, no novices** (24 Nov); AULC is the primary measure.

Open only if it happens: should the probe reproduce the divergence and the main campaign lose pairs to it, a fix (for
example gradient clipping in every arm) needs your decision.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:CH START -->
### Every run: Careful-operator control, harder campaign (3 demonstrations)

*36 runs, 36 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Careful-operator control, harder campaign](figures/curves/CH.png)

*Careful-operator control, harder campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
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

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Careful-operator control, standard campaign](figures/curves/CS.png)

*Careful-operator control, standard campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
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

<!-- RUNS:IM START -->
### Every run: Imitation on the standard task (phase 1): learning from corrections with and without imitating them

*108 runs, 108 with a ruler result; second machine, revised platform, cuboid, 6 demonstrations; the final study's operators, seeds and demonstrations; careless = 40 % of takeovers; imitation weight 0.1, every kept correction weighted the same (gamma 0). Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Imitation on the cuboid, careless and careful operators](figures/curves/IM-a.png)

*Imitation on the cuboid, careless and careful operators (second machine, revised platform, cuboid, 6 demonstrations; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Imitation on the cuboid: grading with careless operators](figures/curves/IM-b.png)

*Imitation on the cuboid: grading with careless operators (second machine, revised platform, cuboid, 6 demonstrations; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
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

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Harder-task pilot: hex peg](figures/curves/PH.png)

*Harder-task pilot: hex peg (second machine, revised platform, hex peg (3 mm clearance, yaw alignment); runs per line: HIL-SERL 4, ensemble, keep everything 3, ensemble, imitate all 4). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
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

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Harder-task pilot: hex peg, wider start range](figures/curves/PHW.png)

*Harder-task pilot: hex peg, wider start range (second machine, revised platform, hex peg, start range ±25 mm and ±0.2 rad; runs per line: HIL-SERL 3, ensemble, keep everything 3, ensemble, imitate all 4). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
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
