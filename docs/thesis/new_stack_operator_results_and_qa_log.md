# The operator that can turn the peg, and the new stack — results & QA log

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Sometimes-careless operator: validity run (ensemble extended):** 6 runs, all with a result. Ruler by tier: expert 98 %, intermediate 100 %, novice 96 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 6 of 6 valid runs converged; median by tier: expert 7 417, intermediate 11 152, novice 13 496. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 15 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: headroom (keep all, perfect filter, random filter):** 9 runs, all with a result. Driven by a single pair (shrinks or reverses without it): perfect filter vs keep everything (-4.9 pp, 0/1/2); random filter vs keep everything (-7.4 pp, 0/2/1). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 9 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, pilot:** 6 runs, all with a result. All 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 6 of 6 valid runs converged; 1 of 1 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, confirmation:** 36 runs, all with a result. All 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

Companion to [second_machine_synthesis.md](second_machine_synthesis.md). This log covers
what was measured on the **second training machine** without or before the quality
question: the operator alone in the simulator, the orientation tolerance, the smoke test,
how fast training runs on the new stack, and the engineering record.

> **Update 2026-11-14: the ladder ran on the first machine** (5–6 Nov, HIL-SERL, 3 runs per setting). Where this log
> says "the ladder decides": rotation control cut the first unaided success from 18 275 to 7 118 steps, one update
> per step cut it further to 4 464; the box and the stopping rule did not speed learning; the channel is unclear.
> See [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md).

- Machine: `LSPEM499`, one RTX 5090 (32 GB, driver 610.88), 24 CPU threads, Linux under WSL2, repo at commit `d191f9d`
  (patches 0001–0019), Python 3.12.3, JAX 0.11.0, MuJoCo 3.10.0: the first machine's exact
  package lock.
- Dates: 24–29 October 2026.
- Raw results: `presentation_bundle/results/second_machine_stage0/`,
  `presentation_bundle/results/S_smoke/` and `presentation_bundle/results/second_machine_reports/`.
- Tools: `examples/oracle_insertion_test.py`, `examples/synthetic_suite.py stage0`.
- All tables are generated from those files and the raw logs. Checked on 2026-11-03 against the machine's
  reports; section 9 lists what that check changed.

---

## 0. Headline

**The synthetic operator of every finished cuboid campaign could rarely rescue a twisted
peg.** With rotation control it can. Success of a takeover after 60 random actions rises
from 13 / 10 / 7 % (expert / intermediate / novice) to 100 / 100 / 70 %. The cause is
measured: the peg is about 21° twisted at the takeover, and without rotation control the
expert tolerates about 8° of yaw.

**On the new stack the slow start of the cuboid is gone.** For the same method (ensemble extended), the first
success without help comes after about 4 600 environment steps, against about 18 000–20 000 on the first machine.
This compares two machines and five changes at once, so it shows the size of what can be gained, not which change gains it. The ladder that
separates them (`synthetic_suite` pilots) has **not** been run.

**Learning got faster; a whole cell did not get much shorter.** Training takes about 30 minutes per cell, but the final ruler takes about 55
more, so a cell still costs about 1.5 h. A shorter ruler that leaves every one of these cells' scores unchanged would take
about 20 minutes (§5 (c); implemented, not yet used in a campaign).

---

## 1. The new stack

"New stack" means all of these switched on, with the settings of `L5_full`:

| change | patch | what it does | type |
|---|---|---|---|
| rotation control | 0014 | the operator also turns the tool to the nearest insertable orientation | operator |
| orientation box | 0016 | the task clips the commanded orientation: ±0.1 rad roll and pitch, ±0.4 rad yaw | task |
| orientation channel | 0016 | a twist raises the operator's trouble signal | operator |
| mini-eval convergence | 0015 | the autonomous mini-eval decides when a cell stops (threshold 0.6, 2 passes in a row, 5 poses, every 2 000 steps) | training |
| fixed update ratio | 0015 | 1 learner step per environment step, so learning per step does not depend on the GPU | training |

The "original" platform is the operator and task of the finished campaigns.

## 2. The operator alone (no training)

30 episodes per row, cuboid and cylinder. *Solo* starts from a training reset; *rescue*
takes over after 60 random actions. No learning is involved, so these numbers should carry
over to any machine with the same package versions.

| peg | tier | start | success, rotation off → on | median steps of a success run, off → on | twist when the operator starts (mean) |
|---|---|---|---|---|---|
| cuboid | expert | solo | 96.7 → 100.0 % | 17 → 17 | 2.4° (max 4.6°) |
| cuboid | expert | rescue | 13.3 → 100.0 % | 69.5 → 31 | 21.0° (max 32.3°) |
| cuboid | intermediate | solo | 86.7 → 100.0 % | 24.5 → 22 | 2.4° (max 4.6°) |
| cuboid | intermediate | rescue | 10.0 → 100.0 % | 87 → 56 | 21.0° (max 32.3°) |
| cuboid | novice | solo | 40.0 → 83.3 % | 59 → 103 | 2.4° (max 4.6°) |
| cuboid | novice | rescue | 6.7 → 70.0 % | 158.5 → 109 | 21.0° (max 32.3°) |
| cylinder | expert | solo | 100.0 → 100.0 % | 16.5 → 16.5 | 0.2° (max 0.2°) |
| cylinder | expert | rescue | 96.7 → 100.0 % | 36 → 28 | 15.0° (max 29.7°) |
| cylinder | intermediate | solo | 100.0 → 100.0 % | 20.5 → 20 | 0.2° (max 0.2°) |
| cylinder | intermediate | rescue | 86.7 → 100.0 % | 56.5 → 40 | 15.0° (max 29.7°) |
| cylinder | novice | solo | 90.0 → 83.3 % | 41 → 43 | 0.2° (max 0.2°) |
| cylinder | novice | rescue | 70.0 → 76.7 % | 140 → 80 | 15.0° (max 29.7°) |

- **The cuboid's rescue is what changes:** the expert goes from 13 to 100 %, and when it succeeds it also takes less than half the steps.
- **The cylinder barely changes,** as expected: a round peg has no yaw to get wrong. This is why
  the problem only showed on the cuboid.
- **Solo starts are not the problem.** The twist there is 2.4° on average, within the tolerance below.
- **The novice is slower when it can turn** from a training reset (59 → 103 steps), probably because it now also waits to align the yaw. It succeeds twice as often.

## 3. Orientation tolerance (no training)

10 episodes per angle, starting centred over the bore with a set twist. Success in %:

| peg | axis | tier | rotation | 0° | 2° | 4° | 6° | 8° | 10° | 12° | 15° | 18° | 22° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cuboid | yaw | expert | off | 100 | 100 | 100 | 90 | 90 | 50 | 30 | 0 | 0 | 0 |
| cuboid | yaw | expert | on | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| cuboid | yaw | novice | off | 50 | 20 | 30 | 10 | 40 | 30 | 30 | 0 | 0 | 0 |
| cuboid | yaw | novice | on | 50 | 70 | 80 | 60 | 80 | 60 | 70 | 80 | 50 | 80 |
| cuboid | tilt | expert | off | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 90 |
| cuboid | tilt | expert | on | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| cuboid | tilt | novice | off | 50 | 30 | 40 | 50 | 40 | 40 | 30 | 30 | 10 | 20 |
| cuboid | tilt | novice | on | 50 | 70 | 60 | 70 | 80 | 60 | 80 | 90 | 50 | 20 |
| cylinder | tilt | expert | off | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| cylinder | tilt | expert | on | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| cylinder | tilt | novice | off | 90 | 100 | 100 | 90 | 90 | 90 | 90 | 80 | 90 | 90 |
| cylinder | tilt | novice | on | 90 | 100 | 70 | 80 | 90 | 70 | 100 | 80 | 90 | 90 |

By the rule "largest angle with at least 80 % of the success at 0°":

| peg | axis | tier | tolerance by the rule |
|---|---|---|---|
| cuboid | tilt | expert | 22° |
| cuboid | tilt | novice | 0° |
| cuboid | yaw | expert | 8° |
| cuboid | yaw | novice | 0° |
| cylinder | tilt | expert | 22° |
| cylinder | tilt | novice | 22° |

- **With rotation control, the expert succeeds at every angle tested (0–22°),** in yaw and
  in tilt.
- **Yaw tolerance of the expert: 8°** (0.1396 rad). That is well below the geometric 19.6° of a perfectly centred
  peg, and below the placeholder limit of 0.25 rad.
- **Tilt tolerance: at least 22°.** The value 0.384 rad written to `limits.json` is only the
  top of the sweep, not a measured limit. With the orientation box at ±0.1 rad the tilt part of
  the channel practically cannot fire; the channel works through yaw.
- **Novice tolerance reads 0°** because the novice's success at 0° is already only 50 %, with
  10 noisy episodes per angle. It does not mean a novice cannot insert. With rotation control it holds 50–80 % across the whole yaw sweep.
- **Limits used by all later campaigns:** cuboid tilt 0.384, yaw 0.1396 rad; cylinder tilt 0.384 rad, yaw free.

## 4. Smoke test

One cell: plain HIL-SERL, expert, cylinder, full stack, W&B off, 0.41 h in all. All nine checks passed: the box in the actor, learner and ruler; the
orientation monitor; the fixed ratio in both processes; takeover channels; mini-eval; scored. Ruler 92.6 %, first unaided success at 1 221 steps, converged at 4 286 steps, operator
share 28 %, 92 training episodes with 88 successes, 61 of them without help. Not a result, as intended.

| mini-eval at env step | 1 221 | 2 275 | 3 283 | 4 286 |
|---|---|---|---|---|
| success | 0.0 | 0.2 | 1.0 | 1.0 |
| passes in a row | 0 | 0 | 1 | 2: stop |

## 5. Training speed on the new stack

"Speed" means three different things, so they are kept apart.

**(a) Learning per environment step: much faster.** Same-method rows are the fairest comparison: ensemble extended on both sides, recomputed from the raw logs (W&B episodes on the first machine, `episodes.jsonl` on the second).

| machine and platform | arm | cells | first success without help (median steps) | episodes out of time, first 10 000 steps | success, first 10 000 steps | steps when training stopped (median) | operator share | env steps per second | training time per cell |
|---|---|---|---|---|---|---|---|---|---|
| first machine, original | `hilserl`, first ensemble campaign | 12 | 18 836 | 95 % | 5 % | 28 404 | 53 % | 9.8 | 49 min |
| first machine, original | `hilserl`, fixed-ensemble campaign | 18 | 18 164 | 95 % | 5 % | 26 801 | 52 % | 9.8 | 47 min |
| first machine, original | ensemble extended (`logged`), fixed-ensemble campaign | 18 | 20 179 | 92 % | 8 % | 33 288 | 54 % | 9.4 | 79 min |
| first machine, original | ensemble extended (`logged`), asking experiment | 18 | 18 330 | 93 % | 7 % | 30 395 | 54 % | 9.0 | 76 min |
| second machine, new stack | ensemble extended (`logged`), validity (Q1) | 6 | 4 599 | 27 % | 73 % | 9 560 | 41 % | 6.3 | ≈ 36 min |
| second machine, new stack | keep-all, perfect-filter check | 3 | 5 585 | 22 % | 78 % | 8 166 | 43 % | 6.5 | ≈ 29 min |
| second machine, new stack | discard, pilot | 3 | 4 578 | 20 % | 80 % | 9 877 | 43 % | 6.1 | ≈ 30 min |
| second machine, new stack | re-weight, pilot | 3 | 6 382 | 20 % | 80 % | 8 401 | 41 % | 6.4 | ≈ 30 min |
| second machine, new stack | discard, confirmation | 18 | 4 174 | 29 % | 71 % | 9 007 | 41 % | 6.1 | ≈ 31 min |
| second machine, new stack | re-weight, confirmation | 18 | 5 442 | 34 % | 66 % | 8 802 | 39 % | 6.5 | ≈ 31 min |

- **Same method: about 4 × sooner.** First success without help 18 300–20 200 → 4 600 steps; out of time 92–93 → 27 %; success in the first 10 000 steps 7–8 → 73 %.
- **Steps at the stop are not comparable** (about 30 000 → 9 600). The stop rule changed from a rolling window of untouched episodes at 0.9 to a mini-eval at 0.6. A lower bar stops earlier by itself.
- **The new side has the harder operator:** about a third of its takeovers are inattentive.
- **Env steps per second** are averages over the online training (medians over cells); on the second machine from the actor's progress lines (corrected 2026-11-04, see (b)).
- Plain HIL-SERL on the first machine took about 18 000–19 000 steps. The docs earlier rounded this to about 17 000 from another count; the direction is the same.

**(b) Clock time of training: 2.5 × shorter, while the steps at the stop fell 3.4 ×.** Split measured on 2026-11-04 from
the progress lines in `logs/<cell>.learner.log` and `logs/<cell>.actor.log` of all 57 cells; the first machine from
the table above.

| part of a cell's training | first machine, ensemble extended | second machine, all arms |
|---|---|---|
| learner steps per env step | about 0.45 (finding F3) | 1 |
| demo pre-training (5 000 learner steps) | about 20 min (about 4 per second; engineering log, 6 Sep) | 5.1 min median (4.7–7.5; 16–21 per second) |
| online training: env steps | 30 400–33 300 | 8 700 median |
| online: env steps per second, average | 9.0–9.4 (paced at 10 Hz) | 6.2–6.4 (about 7 while stepping) |
| online training time | 56–59 min | 23–25 min (validity campaign: 29) |
| training per cell | 76–79 min | 29–36 min |

Check: plain HIL-SERL on the first machine has no pre-training, and 26 801 steps at 9.8 per second are 46 minutes,
against 47 measured. The earlier version of this table gave 7.7–8.4 steps per second for the second machine: that was
the progress bar's smoothed rate at the end of a run, not the average.

Why the time fell less than the steps:
1. **The 4 × is the first success without help, not where training stops.** Training runs on until the mini-eval passes
   twice: 3.4 × fewer steps than on the first machine.
2. **Each env step takes about 1.45 × longer** (9.2 → 6.3 per second on average). On the first machine the 10 Hz pacing
   was the limit, and the learner did what it could alongside, about 4 updates per second. With the fixed update ratio
   the pacing is off, but the learner must make one update per step, about 7 per second, on the same GPU that renders
   the two cameras and runs the actor's policy. The actor waited for the learner only 0.5–0.7 minutes per cell (its own
   log line), so the limit is the actor's step on a shared GPU. Even the ruler, with no learner at all, ran at only
   about 9 steps per second on that machine. The two or three mini-evals and the start-up take another 1–3 minutes.
3. **Pre-training does not shrink with fewer steps.** It is a fixed 5 000 learner steps. The RTX 5090 made it 4 × faster
   (20 → 5 minutes), but it is still a sixth of a new-stack cell's training.

From 77 to 31 minutes: fewer env steps save about 40 minutes, faster pre-training about 15, and the slower steps cost
about 8 back. At the first machine's step rate a new-stack cell would train in about 23 minutes. Whether the slower
step comes from the fixed update ratio or from the machine (another GPU, under WSL2) shows only on one machine: the
ladder rung that adds the fixed update ratio measures it. At its measured rate of about 5 learner steps per second,
the first machine should train a new-stack cell in about 50 minutes instead of about 78. That is an estimate; the smoke
test will measure it.

**(c) Clock time of a whole cell: about 1.5 h, mostly the ruler.**

| campaign | cells | total | demos | training (per cell) | ruler and reports (per cell) |
|---|---|---|---|---|---|
| smoke | 1 | 0.41 h | – | – | – |
| validity (Q1) | 6 | 10.09 h | 0.19 h | ≈ 3.6 h (36 min) ¹ | ≈ 6.3 h (63 min) |
| perfect-filter check | 9 | 12.4 h | reused | 4.3 h (29 min) | 8.1 h (54 min) |
| pilot | 6 | 8.42 h | 0.13 h | 3.0 h (30 min) | 5.3 h (53 min) |
| confirmation | 36 | 53.79 h | 0.74 h | 18.6 h (31 min) | 34.4 h (57 min) |
| **all 58 cells** | | **85.1 h** | | | |

¹ The machine's own estimate; Q1 spans the clock change, so file times cannot give it directly. The other rows add up to the recorded totals.

The ruler scores every saved checkpoint: on average 14–17 per cell (a checkpoint every 1 000 learner steps, including the 5 000 pre-training steps), 9 trials each. Pre-training takes 5–7 minutes of the training time. Scoring fewer checkpoints is the obvious way to shorten a campaign, but it changes the ruler's "best window", so it would have to be decided before a campaign and kept the same across a comparison. For the first machine there is only a rough total: its 18-cell probe took about a day, about 1.3 h per cell.

**Why the ruler takes longer than training** (measured from `eval_runs/<cell>/trials.jsonl` of the four campaigns, 2026-11-04):

| campaign | checkpoints scored per cell | of them from pre-training | trials per cell | ruler steps per cell | trials that run the full 300 steps |
|---|---|---|---|---|---|
| validity (Q1) | 16.5 | 5 | 148 | 33 157 | 71 % |
| perfect-filter check | 14.1 | 5 | 127 | 28 198 | 72 % |
| pilot | 14.2 | 5 | 128 | 27 907 | 70 % |
| confirmation | 14.9 | 5 | 134 | 30 372 | 73 % |

1. **The ruler scores every saved checkpoint,** not only the last, because it reports the best window of three in a row.
2. **A checkpoint is saved every 1 000 learner steps, and the first five come from the demonstration pre-training,**
   before the policy has acted once.
3. **Early checkpoints fail every trial, and a failed trial runs to the 300-step limit.** About 72 % of all trials do.
   Example `drop-hind_exp00_s0`: checkpoints 1 000–8 000 score 0 of 9, all at 300 steps; from 13 000 on, 9 of 9 at 12–17 steps.
4. **So the ruler simulates about 30 000 steps per cell, three times the training's 9 000–10 000.** Each step renders two
   camera images and runs the policy, so it runs at about 9 steps per second (30 372 steps in about 57 minutes), only a
   little faster than training (6.2–6.4 on average, see (b)), even without the 10 Hz pacing and without a learner.
5. **Faster learning did not reduce the number of checkpoints.** Checkpoints count learner steps, and the fixed update ratio
   doubled the learner steps per environment step (1 against about 0.45). The old setup made about 30 000 × 0.45 + 5 000 ≈
   18 500 learner steps per cell; the new one about 9 500 + 5 000 = 14 500: almost as many checkpoints, in a third of the
   environment steps.

**Shortening it (implemented 2026-11-04, off by default; `docs/eval_ruler.md`, *A shorter ruler*).** Three options, measured
by re-selecting the 57 cells from their own trials (`examples/ruler_reselect.py`):

| selection | ruler time | cells whose score changes |
|---|---|---|
| skip the pre-training checkpoints (`eval.skip_pretrain`) | 55 % | 0 |
| only the newest 8 (`eval.newest: 8`) | 39 % | 0 |
| **both** | **36 % (about 20 instead of 55 minutes)** | **0** |
| every second checkpoint (`eval.stride: 2`) | 51 % | 46, by −21 points on average |

Skipping costs nothing here because no cell succeeded at a pre-training checkpoint and the best window always sat among
the newest checkpoints (training stops right after the mini-eval passes twice). Every second checkpoint does change the
score: only the last two or three checkpoints are good, so the window of three reaches back into failing ones. With both
safe options, a cell would take about 30 + 20 minutes instead of 1.5 h. It must still be chosen before a campaign and kept
across a comparison, and on the old stack it has to be measured first on that machine's own cells.

**What each change is likely doing.** No training run has tested any of them alone.

| change | what we know | effect on speed |
|---|---|---|
| rotation control | rescue 7–13 → 70–100 %, measured without learning | probably the main cause; not isolated in training |
| orientation box | never tested alone; it also changes the task | unknown |
| orientation channel | triggers about 1 % of takeovers | probably small |
| mini-eval convergence | stops training earlier; can stop in a dip | saves time, does not make learning faster |
| fixed update ratio | 1 instead of about 0.45 learner steps per env step, but each step takes longer | may explain part of the 4 ×; costs clock time |

**(d) The fixed update ratio: what it is, why it exists, what it means for convergence.**

*What it is* (patch 0015, YAML `budget.utd_ratio: 1`). HIL-SERL runs two processes side by side: the actor drives the robot (it
renders the two cameras, runs the policy, steps the simulator and lets the operator take over) and the learner trains the
networks on batches from the replay buffer and sends new weights back. Originally they run independently: the actor at
real-time 10 steps per second, because HIL-SERL was built for a real robot, and the learner as fast as its GPU allows. So
the number of learner updates per environment step was not set by anyone; it fell out of the hardware and the method. With
the fixed ratio the learner makes exactly one update per environment step collected. It writes its update count to
`learner_progress.json`; when it is ahead it waits for data, and when it is behind the actor waits before its next episode
(never in the middle of one). The 10 Hz pacing is switched off, since the simulator does not need it.

*Why it exists* (finding F3, cluster method test of 26 September):

| where | learner updates per env step |
|---|---|
| first training machine (8 GB GPU) | about 0.45 |
| RWTH cluster (H100), quality and asking arms | 2.5–2.7 |
| RWTH cluster (H100), E2HiL | 1.3 |

1. **Results depended on the machine:** the same config, operator and seed got about six times more learning per step on the
   H100 than on the first machine, so steps to converge meant something different on each.
2. **Methods were compared unequally:** a method with a more expensive update gets fewer updates in the same steps. E2HiL's
   update costs about twice as much, so at an equal step budget it got about half the training. The same holds for the
   8-critic ensemble against plain HIL-SERL with 2 critics (not measured on the first machine).
3. **The first machine learned little per step:** less than one update for every two steps of experience.

The value 1 is a round value every machine can afford, not a tuned one. A higher value would slow cells further on the first
machine, whose learner makes about 5 updates per second.

*What it means for convergence.* It depends on what is counted:
- **In environment steps** (robot experience, and with it the operator's effort): probably faster, since each step is used for
  more learning (on the first machine about 2.2 × more). Too many updates on little data can destabilise the critics, but 1
  is moderate.
- **In clock time it depends on the machine.** On the second machine the cost is small: the actor waited for the learner
  only 0.5–0.7 minutes per cell, so the actor's own step was the limit and would have been as slow without the lock. On the
  first machine each step can take about twice as long (at most about 5 steps per second, set by the learner, against
  9–9.8). It breaks even only if the steps needed fall by about half: old cells needed about 30 000 steps, about 55 minutes
  online; at 13 600 steps a new cell would take about 45 minutes, and with no fewer steps about 100.
- **Fair comparisons:** every method gets the same learning per step, whatever its update costs.
- **Not comparable with the finished campaigns,** in steps to converge or minutes: new-stack runs need their own references
  on the same machine.
- **On the real UR5** the robot cannot run faster than real time: if the learner makes fewer than 10 updates per second, the
  robot and the operator wait between episodes.

None of this is measured alone. The ladder on the first machine has two settings that differ only in this switch
(`L4_evalconv` without it, `L5_full` with it); they give the steps to converge and the minutes with and without it, on the
machine where it costs the most time.

**Is success still skill-graded?** Final success is flat across tiers in the discard arm (92.6 / 93.2 / 93.8 %, against 94 / 78 / 65 % for ensemble extended in the first
machine's oracle campaign), but novices need 1.5–1.8 times the steps of experts (12 616 vs 6 946 and 11 060 vs 7 514). The ICC of 0.000 says little on its own: ensemble extended already has an ICC of 0.00, 0.18 and 0.84 in three campaigns on the original platform, so a single campaign's ICC is unstable. Whether plain HIL-SERL stays
operator-dependent on the new stack is unknown, because it was not run on the cuboid.

## 6. How the takeovers end and start

Over the 36 confirmation cells:

| what triggered the takeover | share | | how it ended | share |
|---|---|---|---|---|
| corridor | 45.0 % | | time cap $d_{\max}$ | 42.0 % |
| hover | 27.2 % | | the operator's signal | 36.8 % |
| false alarm | 9.2 % | | episode end | 21.2 % |
| off bore | 9.2 % | | | |
| force excess | 6.9 % | | | |
| **orientation** | **1.0 %** | | | |
| stagnation | 1.0 % | | | |
| time | 0.5 % | | | |

**The orientation channel hardly fires** (0.3–1.4 % across campaigns). Together with the
tilt limit above, this makes it the least justified piece of the stack. The ladder's
leave-one-out setting `X_nochannel` will tell whether it matters. Operator share stays high
at about 40 %.

## 7. Engineering record

**Environment.**
- All 153 retained lock requirements match their pins or the pinned VCS commit. Installed with `--no-deps`, without `setup_env.sh`, sudo or system packages.
- Requested adaptations: `opencv-python` → `opencv-python-headless` at the same version; robot hardware packages left out (`easyhid-ng`, `evdev`, `hidapi`, `pymodbus`, `pynput`, `pyrealsense2`, `pyspacemouse`, `python-xlib`, `rospkg`), with the repo's headless stubs on `PYTHONPATH`.
- `pip check` reports metadata conflicts, recorded and not resolved: the omitted packages, the OpenCV name, `tf-keras` asking for `tensorflow` while `tensorflow_cpu` is installed, and `dm-robotics-transformations` declaring NumPy < 2 against the pinned 2.1.3. The installer also notes that the pinned cuDNN package is yanked. The import, render and GPU checks all passed.
- No source was changed. The only tracked changes are `quality_score_mode` in the two `_new` two-arm configs. The repo reads as dirty only because of those and of untracked copied files.

**Tests.** 136 repository tests passed with no skips, across 18 files, on the real stack (`test-summary.json`). Two test bugs appeared and were reported rather than hidden; both are fixed in patch 0021:
- `test_run_passes_limits...` failed once real stage-0 limits existed, because `read_limits` fell back on them. It caused the first no-go together with the 20-point rule. The whole seven-file bundle (71 tests) then passed in a clean `git archive` of the same commit; the failed result is preserved.
- `test_suite_configs` failed after the intended score edit in the two-arm configs (13 of 14 in that file).

**Assumptions checked on the machine** (`handoff/EVALUATE_FIRST.md`, final state):

| | assumption | result |
|---|---|---|
| IO1 | patches 0014–0019 present | holds |
| IO2 | the actor uses the geometric oracle | holds (actor logs) |
| IO3, IO4 | the condition reaches the takeover's segment | holds (tests) |
| IO5 | segments carry `condition`, `drop_score`, `drop_warmup` | holds (every Q1 segment labelled) |
| IO6 | inattentive at least 20 points worse | holds on the new platform; **fails on the original** in 4 of 6 |
| IO7 | scores computed with window 10, discount 0.97 | holds (`meta.json`) |
| IO8 | a dropped takeover leaves only the intervention buffer | holds |
| IO9 | the warm-up holds the filter off | holds (pilot and confirmation) |
| IO10 | keep-all and the drop arms replay the same way | holds |
| IO11 | `_new` equals the full stack | holds |
| IO12 | GPU free, disk sufficient | holds |
| IO13 | a campaign without `hilserl` reports normally | holds |

**Stability.** All 57 cuboid training cells and the smoke cell converged. No crash, no traceback, no repeated
cell. The fixed update ratio worked between real processes with no deadlock.

**A non-fatal error in every learner.** One `CUDA_ERROR_OUT_OF_MEMORY` allocating 4 GiB at the
start of demo pre-training (`XLA_PYTHON_CLIENT_MEM_FRACTION` 0.6 on 32 GB). Training continues
normally. The log does not show which allocation failed. Worth watching on a smaller GPU.

**Other interventions on the machine.** At the user's request an unrelated backend (`Alive_Dashboard`) was stopped. About 1.6 GiB of GPU memory stayed allocated with no compute process, owner unknown, so the automation's idle check was raised from 1 500 to 4 096 MiB; the campaign memory fractions did not change. An early CPU stage-0 attempt was restarted while the automation was being tested. The automation itself lived outside the repo.

**Storage.** Up to 2.4 GB per cell, checkpoints included:

| campaign | cells | checkpoints per cell, mean | largest cell |
|---|---|---|---|
| smoke | 1 | 0.46 GB | 0.46 GB |
| validity (Q1) | 6 | 1.74 GB | 2.38 GB |
| perfect-filter check | 9 | 1.50 GB | 1.79 GB |
| pilot | 6 | 1.51 GB | 1.69 GB |
| confirmation | 36 | 1.58 GB | 2.38 GB |

**The archive.** After the run the originals on the machine were deleted. The archive was verified first: 76 988 entries, 102.2 GB, every entry decompressed and compared by SHA-256 (`VERIFICATION.json`). So `AQI_HIL_SERL_complete_2026-10-29` is the only copy of the checkpoints. W&B runs of Q1, the check, the pilot and the confirmation are in the project `hil-serl`.

**Scope decision on the machine.** Stage 0 showed the inconsistent operator cannot be separated
on the original platform (below 20 points in 4 of 6 rotation-off comparisons), so nothing
was trained on `_orig`. The driver now refuses it unless `--allow_orig` is given.

## 8. Q&A log

**Why did the Cuboid train so slowly in all the earlier campaigns?** The policy's near-random
rotation commands twist the peg by about 21° before the operator takes over. The original
operator commands only translation, and it can insert only up to about 8° of yaw. So most
takeovers could not succeed, and the critic saw almost no reward.

**Does this invalidate the finished campaigns?** No. All arms of a campaign shared the condition,
so the paired comparisons still compare the methods under equal conditions. But absolute
convergence times, the size of the effects and possibly the operator dependency itself may change
with an operator who can turn the peg. That is what the comparison of old and new stack on the
first machine has to find out.

**Did the changes speed up training?** Learning per step, yes, by about 4 × for the same method. Training clock time, yes, 2.5 × (77 → 31 minutes), less than the steps (3.4 × fewer at the stop): each step takes about 1.45 × longer now, and the 5-minute pre-training does not shrink with the steps (§5 (b)). The whole cell hardly, because the ruler takes about 55 minutes. Which change does it is open.

**What is the fixed update ratio, and why was it added?** The learner makes exactly one update per environment step. Before,
the learner ran as fast as its GPU allowed while the robot stepped at 10 Hz, so learning per step depended on the machine
(about 0.45 on the first machine, 2.5–2.7 on the H100) and on the method (E2HiL got about half). Fixing it makes runs
comparable across machines and methods (§5 (d)).

**Does it make convergence slower?** In environment steps, probably not: each step is used for more learning. In clock time,
on the first machine probably yes per step (about twice as long), so a cell only breaks even if it needs about half the
steps; on the second machine it cost little. The ladder's settings with and without it will measure both (§5 (d)).

**Can the ruler be made shorter without changing the results?** On these cells, yes: skipping the pre-training checkpoints
and scoring only the newest 8 keeps 36 % of the ruler time and leaves all 57 scores unchanged (§5 (c)). Scoring every
second checkpoint is not a shortcut: it changes 46 of 57 scores. The options are in the code since 2026-11-04, off by
default; they have to be chosen before a campaign, and the first machine has to measure them on its own cells first.

**Can these numbers be compared with the first machine?** Stage 0 yes: no learning is involved.
Training numbers no, except as a stated caveat: updates per environment step differ between
machines (finding F3).

**Is the ICC of 0.000 good news?** It says little here. The ruler is near its ceiling, and
seed noise is large, so the between-operator variance estimates to zero. The flat tier means say
more, and only a plain HIL-SERL arm on the new stack can show whether the dependency has gone.

## 9. What the check of 2026-11-03 changed in this log

- **Added:** steps of a success run and twist per row (2); the full tolerance table including novice, tilt and cylinder (3); smoke timeline and checks (4); speed split into three meanings, with a same-method comparison and a clock breakdown per campaign (5); environment, tests, assumptions, interventions, storage and archive (7).
- **Corrected:**
  - **Wall times:** Q1 took 10.09 h, not 9.1 h; the earlier figure missed the clock change that night. The smoke test took 0.41 h, not 0.3 h.
  - **Storage:** up to 2.4 GB per cell, not 1.7 GB.
  - **"The ICC of 0.000 is not new: ensemble extended already had 0.00–0.18":** that left out the 0.84 of the asking experiment.
  - **"About 17 000 steps":** this compared plain HIL-SERL with other arms. The fair same-method figure is 18 000–20 000 → 4 600.
  - **Counts:** 57 cuboid cells plus 1 smoke cell on the cylinder, 58 in all.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:Q1 START -->
### Every run: Sometimes-careless operator: validity run (ensemble extended)

*6 runs, 6 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Sometimes-careless operator: validity run, by operator skill](figures/curves/Q1.png)

*Sometimes-careless operator: validity run, by operator skill (second machine, new stack; 2 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); logged start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 15 (range 12–23) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| logged (`logged`) | 6 | 98 % | 93 %–100 % | 100 % | 4 % | 41 % | 4 600 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| logged (`logged`) | 6 | 6 | 0 | 9 560 | 6 316–16 999 | 10 689 | expert 7 417 (2/2), intermediate 11 152 (2/2), novice 13 496 (2/2) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_exp00_s0` | expert | 0 | 96 % | 100 % | `000000002989` (1 000–11 150) | converged at 6 316 (mini-eval) | 6 316 | 6 317 | 58 % | 141 | 4 127 | 141 takeovers logged; 37 % careless; 39 flagged by the filters but kept (this mode only logs them) (67 % of them careless); by outcome_filter 31, safety_veto 8 |
| `logged_exp00_s1` | expert | 1 | 100 % | 100 % | `00000000019999` (1 000–13 672) | converged at 8 518 (mini-eval) | 8 518 | 8 519 | 37 % | 120 | 4 454 | 120 takeovers logged; 27 % careless; 27 flagged by the filters but kept (this mode only logs them) (37 % of them careless); by outcome_filter 12, safety_veto 15 |
| `logged_int00_s0` | intermediate | 0 | 100 % | 100 % | `000000200599999` (1 000–14 337) | converged at 9 125 (mini-eval) | 9 125 | 9 126 | 29 % | 72 | 2 468 | 72 takeovers logged; 39 % careless; 28 flagged by the filters but kept (this mode only logs them) (36 % of them careless); by safety_veto 13, outcome_filter 15 |
| `logged_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000000006871049999` (1 000–18 310) | converged at 13 180 (mini-eval) | 13 180 | 13 181 | 45 % | 140 | 4 746 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 140 takeovers logged; 29 % careless; 74 flagged by the filters but kept (this mode only logs them) (39 % of them careless); by safety_veto 28, outcome_filter 46 |
| `logged_nov00_s0` | novice | 0 | 100 % | 100 % | `0000000005015999` (1 000–15 085) | converged at 9 994 (mini-eval) | 9 994 | 9 995 | 41 % | 63 | 7 993 | 63 takeovers logged; 37 % careless; 53 flagged by the filters but kept (this mode only logs them) (40 % of them careless); by outcome_filter 44, safety_veto 9 |
| `logged_nov00_s1` | novice | 1 | 93 % | 100 % | `00000030000000000004799` (1 000–22 087) | converged at 16 999 (mini-eval) | 16 999 | 17 000 | 34 % | 105 | 14 996 | 105 takeovers logged; 29 % careless; 76 flagged by the filters but kept (this mode only logs them) (26 % of them careless); by outcome_filter 61, safety_veto 15 |

<!-- RUNS:Q1 END -->

<!-- RUNS:HR START -->
### Every run: Sometimes-careless operator: headroom (keep all, perfect filter, random filter)

*9 runs, 9 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Sometimes-careless operator: keep everything, perfect and random filter](figures/curves/HR.png)

*Sometimes-careless operator: keep everything, perfect and random filter (second machine, new stack; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); drop-oracle, drop-random, keepall start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 14 (range 11–17) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| keep everything (`keepall`) | 3 | 99 % | 96 %–100 % | 96 % | – | 43 % | 5 586 |
| perfect filter (`drop-oracle`) | 3 | 94 % | 81 %–100 % | 100 % | – | 46 % | 4 816 |
| random filter (`drop-random`) | 3 | 91 % | 78 %–100 % | 100 % | – | 43 % | 4 638 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| perfect filter vs keep everything | 3 | 0 / 1 / 2 | -4.9 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s0: -14.8 pp) | driven by one pair: without it the difference shrinks or reverses |
| random filter vs keep everything | 3 | 0 / 2 / 1 | -7.4 pp | 0.500 | 0.500 | -1.9 pp (dropped nov00 s0: -18.5 pp) | driven by one pair: without it the difference shrinks or reverses |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| perfect filter vs keep everything | exp00 s0: 100/100, int00 s0: 100/100, nov00 s0: 81/96 |
| random filter vs keep everything | exp00 s0: 100/100, int00 s0: 96/100, nov00 s0: 78/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| keep everything (`keepall`) | 3 | 3 | 0 | 8 166 | 7 447–11 876 | 9 163 | expert 7 447 (1/1), intermediate 8 166 (1/1), novice 11 876 (1/1) |
| perfect filter (`drop-oracle`) | 3 | 3 | 1 | 9 082 | 5 705–9 745 | 8 177 | expert 9 082 (1/1), intermediate 5 705 (1/1), novice 9 745 (1/1) |
| random filter (`drop-random`) | 3 | 3 | 0 | 8 200 | 6 651–11 050 | 8 634 | expert 11 050 (1/1), intermediate 6 651 (1/1), novice 8 200 (1/1) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| perfect filter vs keep everything | 3 | 2 / 1 / 0 | 0 / 0 | +986 | 1.000 | 0.500 | +248, p 1.000 (dropped int00 s0: +2 461) | not distinguishable |
| random filter vs keep everything | 3 | 2 / 1 / 0 | 0 / 0 | +529 | 1.000 | 0.750 | −1 044, p 1.000 (dropped nov00 s0: +3 676) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `0000000053999` (1 000–12 532) | converged at 7 447 (mini-eval) | 7 447 | 7 448 | 52 % | 145 | 5 439 | 145 takeovers logged; 36 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000000018999` (1 000–13 240) | converged at 8 166 (mini-eval) | 8 166 | 8 167 | 30 % | 66 | 6 162 | 66 takeovers logged; 35 % careless |
| `keepall_nov00_s0` | novice | 0 | 96 % | 89 % | `00000000000628998` (1 000–16 979) | converged at 11 876 (mini-eval) | 11 876 | 11 877 | 47 % | 89 | 5 586 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 89 takeovers logged; 37 % careless |
| `drop-oracle_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000499999` (1 000–14 247) | converged at 9 082 (mini-eval) | 9 082 | 9 083 | 45 % | 162 | 4 816 | 162 takeovers logged; 35 % careless; 23 dropped (100 % of them careless); by oracle_filter 23 |
| `drop-oracle_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000000999` (1 000–10 658) | converged at 5 705 (mini-eval) | 5 705 | 5 706 | 47 % | 66 | 3 697 | 66 takeovers logged; 35 % careless |
| `drop-oracle_nov00_s0` | novice | 0 | 81 % | 100 % | `000000000000589` (1 000–14 798) | converged at 9 745 (mini-eval) | 9 745 | 9 746 | 45 % | 74 | 7 739 | 74 takeovers logged; 41 % careless; 26 dropped (100 % of them careless); by oracle_filter 26 |
| `drop-random_exp00_s0` | expert | 0 | 100 % | 100 % | `00000000002499999` (1 000–16 182) | converged at 11 050 (mini-eval) | 11 050 | 11 051 | 40 % | 174 | 4 694 | 174 takeovers logged; 37 % careless; 36 dropped (19 % of them careless); by random_filter 36 |
| `drop-random_int00_s0` | intermediate | 0 | 96 % | 100 % | `000000009989` (1 000–11 700) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 47 % | 78 | 4 638 | 78 takeovers logged; 41 % careless; 7 dropped (57 % of them careless); by random_filter 7 |
| `drop-random_nov00_s0` | novice | 0 | 78 % | 100 % | `0000000030489` (1 000–12 951) | converged at 8 200 (mini-eval) | 8 200 | 8 201 | 43 % | 59 | 3 948 | 59 takeovers logged; 39 % careless; 13 dropped (92 % of them careless); by random_filter 13 |

<!-- RUNS:HR END -->

<!-- RUNS:PIL START -->
### Every run: Sometimes-careless operator: discard vs re-weight, pilot

*6 runs, 6 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Discard against re-weight (behavioural score), pilot](figures/curves/PIL.png)

*Discard against re-weight (behavioural score), pilot (second machine, new stack; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); drop-hind, reweight-hind start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 14 (range 13–16) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| re-weight (behavioural score) (`reweight-hind`) | 3 | 96 % | 89 %–100 % | 100 % | – | 41 % | 6 383 |
| discard (behavioural score) (`drop-hind`) | 3 | 98 % | 93 %–100 % | 93 % | – | 43 % | 4 579 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | 3 | 1 / 0 / 2 | +1.2 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s0: +3.7 pp) | no difference: under 3 pp on average |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | exp00 s0: 100/100, int00 s0: 100/100, nov00 s0: 93/89 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| re-weight (behavioural score) (`reweight-hind`) | 3 | 3 | 0 | 8 401 | 7 100–8 686 | 8 062 | expert 8 401 (1/1), intermediate 7 100 (1/1), novice 8 686 (1/1) |
| discard (behavioural score) (`drop-hind`) | 3 | 3 | 0 | 9 877 | 7 836–10 663 | 9 459 | expert 10 663 (1/1), intermediate 7 836 (1/1), novice 9 877 (1/1) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | 3 | 0 / 2 / 1 | 0 / 0 | −1 396 | 0.500 | 0.500 | −964, p 1.000 (dropped exp00 s0: −2 262) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `reweight-hind_exp00_s0` | expert | 0 | 100 % | 100 % | `00000000005999` (1 000–13 369) | converged at 8 401 (mini-eval) | 8 401 | 8 402 | 45 % | 136 | 6 383 | 136 takeovers logged; 35 % careless |
| `reweight-hind_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000000348999` (1 000–12 159) | converged at 7 100 (mini-eval) | 7 100 | 7 101 | 37 % | 66 | 2 858 | 66 takeovers logged; 35 % careless |
| `reweight-hind_nov00_s0` | novice | 0 | 89 % | 100 % | `00000000002879` (1 000–13 745) | converged at 8 686 (mini-eval) | 8 686 | 8 687 | 42 % | 55 | 6 687 | 55 takeovers logged; 35 % careless |
| `drop-hind_exp00_s0` | expert | 0 | 100 % | 100 % | `0000000001899999` (1 000–15 827) | converged at 10 663 (mini-eval) | 10 663 | 10 664 | 54 % | 206 | 4 579 | 206 takeovers logged; 35 % careless; 38 dropped (61 % of them careless); by score_filter 38 |
| `drop-hind_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000000039999` (1 000–12 750) | converged at 7 836 (mini-eval) | 7 836 | 7 837 | 31 % | 66 | 3 669 | 66 takeovers logged; 35 % careless; 19 dropped (79 % of them careless); by score_filter 19 |
| `drop-hind_nov00_s0` | novice | 0 | 93 % | 78 % | `000000012007997` (1 000–14 800) | converged at 9 877 (mini-eval) | 9 877 | 9 878 | 43 % | 69 | 7 819 | 69 takeovers logged; 38 % careless; 15 dropped (80 % of them careless); by score_filter 15 |

<!-- RUNS:PIL END -->

<!-- RUNS:CONF START -->
### Every run: Sometimes-careless operator: discard vs re-weight, confirmation

*36 runs, 36 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Discard against re-weight (behavioural score)](figures/curves/CONF.png)

*Discard against re-weight (behavioural score) (second machine, new stack; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); drop-hind, reweight-hind start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 14 (range 10–23) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| re-weight (behavioural score) (`reweight-hind`) | 18 | 90 % | 44 %–100 % | 87 % | 11 % | 39 % | 5 442 |
| discard (behavioural score) (`drop-hind`) | 18 | 93 % | 63 %–100 % | 98 % | 7 % | 41 % | 4 174 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | 18 | 4 / 8 / 6 | +2.9 pp | 0.388 | 0.954 | -0.2 pp (dropped nov01 s0: +55.6 pp) | no difference: under 3 pp on average |
| discard (behavioural score) vs re-weight (behavioural score) (experts and intermediates) | 12 | 2 / 5 / 5 | -0.9 pp | 0.453 | 0.797 | -4.0 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | 18 | 13 / 5 / 0 | +697 | 0.096 |
| discard (behavioural score) vs re-weight (behavioural score) (experts and intermediates) | 12 | 9 / 3 / 0 | +374 | 0.146 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | exp00 s0: 100/67, exp00 s1: 100/100, exp01 s0: 63/89, exp01 s1: 100/100, exp02 s0: 93/96, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 81/96, int01 s0: 93/96, int01 s1: 100/100, int02 s0: 85/100, int02 s1: 100/81, nov00 s0: 74/100, nov00 s1: 100/56, nov01 s0: 100/44, nov01 s1: 96/100, nov02 s0: 100/100, nov02 s1: 93/100 |
| discard (behavioural score) vs re-weight (behavioural score) (experts and intermediates) | exp00 s0: 100/67, exp00 s1: 100/100, exp01 s0: 63/89, exp01 s1: 100/100, exp02 s0: 93/96, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 81/96, int01 s0: 93/96, int01 s1: 100/100, int02 s0: 85/100, int02 s1: 100/81 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| re-weight (behavioural score) (`reweight-hind`) | 18 | 18 | 2 | 8 802 | 5 333–17 376 | 9 359 | expert 7 714 (6/6), intermediate 9 781 (6/6), novice 10 354 (6/6) |
| discard (behavioural score) (`drop-hind`) | 18 | 18 | 5 | 9 007 | 5 109–16 433 | 9 264 | expert 7 224 (6/6), intermediate 7 598 (6/6), novice 12 000 (6/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| discard (behavioural score) vs re-weight (behavioural score) | 18 | 8 / 5 / 5 | 0 / 0 | +94 | 0.581 | 0.735 | +561, p 0.388 (dropped nov01 s0: −7 837) | not distinguishable |
| discard (behavioural score) vs re-weight (behavioural score) (experts and intermediates) | 12 | 5 / 2 / 5 | 0 / 0 | +920 | 0.453 | 0.156 | +573, p 0.688 (dropped int02 s0: +4 731) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `reweight-hind_exp00_s0` | expert | 0 | 67 % | 100 % | `000000000401099` (1 000–14 861) | converged at 9 840 (mini-eval) | 9 840 | 9 841 | 43 % | 157 | 7 800 | best window and last checkpoint differ by 33 pp; 157 takeovers logged; 34 % careless |
| `reweight-hind_exp00_s1` | expert | 1 | 100 % | 100 % | `000000005549999` (1 000–14 182) | converged at 9 007 (mini-eval) | 9 007 | 9 008 | 34 % | 112 | 4 944 | 112 takeovers logged; 27 % careless |
| `reweight-hind_exp01_s0` | expert | 0 | 89 % | 100 % | `00000000699` (1 000–10 548) | converged at 5 477 (mini-eval) | 5 477 | 5 478 | 45 % | 94 | 3 470 | 94 takeovers logged; 35 % careless |
| `reweight-hind_exp01_s1` | expert | 1 | 100 % | 100 % | `0000003209999` (1 000–12 321) | converged at 7 272 (mini-eval) | 7 272 | 7 273 | 41 % | 113 | 2 722 | 113 takeovers logged; 27 % careless |
| `reweight-hind_exp02_s0` | expert | 0 | 96 % | 100 % | `00000008989` (1 000–10 427) | converged at 5 333 (mini-eval) | 5 333 | 5 334 | 45 % | 89 | 3 325 | 89 takeovers logged; 37 % careless |
| `reweight-hind_exp02_s1` | expert | 1 | 100 % | 100 % | `00000000099999` (1 000–13 343) | converged at 8 156 (mini-eval) | 8 156 | 8 157 | 39 % | 130 | 4 101 | 130 takeovers logged; 26 % careless |
| `reweight-hind_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000000000699999` (1 000–16 474) | converged at 11 333 (mini-eval) | 11 333 | 11 334 | 40 % | 113 | 1 267 | 113 takeovers logged; 33 % careless |
| `reweight-hind_int00_s1` | intermediate | 1 | 96 % | 100 % | `0000000001899` (1 000–12 939) | converged at 7 876 (mini-eval) | 7 876 | 7 877 | 38 % | 86 | 5 857 | 86 takeovers logged; 29 % careless |
| `reweight-hind_int01_s0` | intermediate | 0 | 96 % | 100 % | `00000000000309899` (1 000–16 172) | converged at 11 215 (mini-eval) | 11 215 | 11 216 | 32 % | 93 | 9 213 | 93 takeovers logged; 35 % careless |
| `reweight-hind_int01_s1` | intermediate | 1 | 100 % | 100 % | `0000030059999` (1 000–12 137) | converged at 7 028 (mini-eval) | 7 028 | 7 029 | 32 % | 59 | 5 028 | 59 takeovers logged; 27 % careless |
| `reweight-hind_int02_s0` | intermediate | 0 | 100 % | 100 % | `000000001003999` (1 000–14 795) | converged at 10 009 (mini-eval) | 10 009 | 10 010 | 44 % | 110 | 7 815 | 110 takeovers logged; 33 % careless |
| `reweight-hind_int02_s1` | intermediate | 1 | 81 % | 33 % | `000000000015983` (1 000–14 318) | converged at 9 553 (mini-eval) | 9 553 | 9 554 | 46 % | 115 | 7 361 | best window and last checkpoint differ by 48 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 115 takeovers logged; 27 % careless |
| `reweight-hind_nov00_s0` | novice | 0 | 100 % | 100 % | `00000000080050300189999` (1 000–22 297) | converged at 17 376 (mini-eval) | 17 376 | 17 377 | 40 % | 122 | 6 866 | falls back after learning (7 checkpoints at least 4 poses below the best so far); 122 takeovers logged; 35 % careless |
| `reweight-hind_nov00_s1` | novice | 1 | 56 % | 33 % | `000000000573` (1 000–11 536) | converged at 6 586 (mini-eval) | 6 586 | 6 587 | 41 % | 47 | 4 512 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 47 takeovers logged; 26 % careless |
| `reweight-hind_nov01_s0` | novice | 0 | 44 % | 11 % | `00000000000741` (1 000–13 626) | converged at 8 596 (mini-eval) | 8 596 | 8 597 | 38 % | 49 | 6 594 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 49 takeovers logged; 27 % careless |
| `reweight-hind_nov01_s1` | novice | 1 | 100 % | 100 % | `0000001007999` (1 000–12 119) | converged at 7 112 (mini-eval) | 7 112 | 7 113 | 37 % | 46 | 3 082 | 46 takeovers logged; 24 % careless |
| `reweight-hind_nov02_s0` | novice | 0 | 100 % | 89 % | `00000000000000019998` (1 000–19 733) | converged at 14 578 (mini-eval) | 14 578 | 14 579 | 34 % | 88 | 10 454 | 88 takeovers logged; 38 % careless |
| `reweight-hind_nov02_s1` | novice | 1 | 100 % | 100 % | `000000000000179999` (1 000–17 239) | converged at 12 111 (mini-eval) | 12 111 | 12 112 | 40 % | 77 | 8 100 | 77 takeovers logged; 22 % careless |
| `drop-hind_exp00_s0` | expert | 0 | 100 % | 100 % | `000000001208999` (1 000–14 197) | converged at 9 397 (mini-eval) | 9 397 | 9 398 | 46 % | 167 | 7 322 | 167 takeovers logged; 36 % careless; 25 dropped (56 % of them careless); by score_filter 25 |
| `drop-hind_exp00_s1` | expert | 1 | 100 % | 100 % | `0000000479999` (1 000–12 353) | converged at 7 247 (mini-eval) | 7 247 | 7 248 | 38 % | 110 | 2 204 | 110 takeovers logged; 27 % careless; 17 dropped (47 % of them careless); by score_filter 17 |
| `drop-hind_exp01_s0` | expert | 0 | 63 % | 89 % | `0000000638` (1 000–9 961) | converged at 5 223 (mini-eval) | 5 223 | 5 224 | 40 % | 77 | 2 804 | 77 takeovers logged; 42 % careless; 6 dropped (83 % of them careless); by score_filter 6 |
| `drop-hind_exp01_s1` | expert | 1 | 100 % | 100 % | `0000003899999` (1 000–12 363) | converged at 7 201 (mini-eval) | 7 201 | 7 202 | 44 % | 125 | 2 251 | 125 takeovers logged; 26 % careless; 14 dropped (43 % of them careless); by score_filter 14 |
| `drop-hind_exp02_s0` | expert | 0 | 93 % | 89 % | `00000005898` (1 000–10 083) | converged at 5 109 (mini-eval) | 5 109 | 5 110 | 57 % | 101 | 3 056 | 101 takeovers logged; 34 % careless; 1 dropped (100 % of them careless); by score_filter 1 |
| `drop-hind_exp02_s1` | expert | 1 | 100 % | 100 % | `0000000021999` (1 000–12 619) | converged at 7 501 (mini-eval) | 7 501 | 7 502 | 34 % | 92 | 5 496 | 92 takeovers logged; 32 % careless; 14 dropped (79 % of them careless); by score_filter 14 |
| `drop-hind_int00_s0` | intermediate | 0 | 100 % | 100 % | `000000000000002999` (1 000–17 635) | converged at 12 548 (mini-eval) | 12 548 | 12 549 | 36 % | 115 | 10 504 | 115 takeovers logged; 34 % careless; 24 dropped (67 % of them careless); by score_filter 24 |
| `drop-hind_int00_s1` | intermediate | 1 | 81 % | 89 % | `00000003598` (1 000–10 332) | converged at 5 305 (mini-eval) | 5 305 | 5 306 | 38 % | 53 | 2 449 | 53 takeovers logged; 25 % careless; 1 dropped (0 % of them careless); by score_filter 1 |
| `drop-hind_int01_s0` | intermediate | 0 | 93 % | 100 % | `000000000386889` (1 000–14 185) | converged at 9 315 (mini-eval) | 9 315 | 9 316 | 40 % | 105 | 7 280 | 105 takeovers logged; 34 % careless; 28 dropped (46 % of them careless); by score_filter 28 |
| `drop-hind_int01_s1` | intermediate | 1 | 100 % | 100 % | `00000000999` (1 000–10 958) | converged at 5 882 (mini-eval) | 5 882 | 5 883 | 42 % | 65 | 3 877 | 65 takeovers logged; 25 % careless; 3 dropped (0 % of them careless); by score_filter 3 |
| `drop-hind_int02_s0` | intermediate | 0 | 85 % | 89 % | `00000010878` (1 000–10 198) | converged at 5 278 (mini-eval) | 5 278 | 5 279 | 54 % | 74 | 2 114 | 74 takeovers logged; 41 % careless; 4 dropped (100 % of them careless); by score_filter 4 |
| `drop-hind_int02_s1` | intermediate | 1 | 100 % | 100 % | `00000000000039999` (1 000–16 250) | converged at 11 057 (mini-eval) | 11 057 | 11 058 | 33 % | 93 | 9 052 | 93 takeovers logged; 31 % careless; 13 dropped (69 % of them careless); by score_filter 13 |
| `drop-hind_nov00_s0` | novice | 0 | 74 % | 100 % | `000000000010010206389` (1 000–20 182) | converged at 15 239 (mini-eval) | 15 239 | 15 240 | 45 % | 102 | 8 927 | 102 takeovers logged; 33 % careless; 33 dropped (52 % of them careless); by score_filter 33 |
| `drop-hind_nov00_s1` | novice | 1 | 100 % | 100 % | `00000000000008999` (1 000–16 332) | converged at 11 326 (mini-eval) | 11 326 | 11 327 | 42 % | 77 | 630 | 77 takeovers logged; 22 % careless; 23 dropped (30 % of them careless); by score_filter 23 |
| `drop-hind_nov01_s0` | novice | 0 | 100 % | 100 % | `0000000100000001099999` (1 000–21 604) | converged at 16 433 (mini-eval) | 16 433 | 16 434 | 31 % | 89 | 3 619 | 89 takeovers logged; 37 % careless; 27 dropped (59 % of them careless); by score_filter 27 |
| `drop-hind_nov01_s1` | novice | 1 | 96 % | 100 % | `00000000120799899` (1 000–16 695) | converged at 11 573 (mini-eval) | 11 573 | 11 574 | 40 % | 78 | 5 481 | 78 takeovers logged; 23 % careless; 20 dropped (45 % of them careless); by score_filter 20 |
| `drop-hind_nov02_s0` | novice | 0 | 100 % | 100 % | `000000000000599999` (1 000–17 635) | converged at 12 427 (mini-eval) | 12 427 | 12 428 | 35 % | 70 | 8 415 | 70 takeovers logged; 39 % careless; 12 dropped (83 % of them careless); by score_filter 12 |
| `drop-hind_nov02_s1` | novice | 1 | 93 % | 100 % | `00000000007799` (1 000–13 488) | converged at 8 699 (mini-eval) | 8 699 | 8 700 | 45 % | 64 | 4 472 | 64 takeovers logged; 25 % careless; 12 dropped (33 % of them careless); by score_filter 12 |

<!-- RUNS:CONF END -->
