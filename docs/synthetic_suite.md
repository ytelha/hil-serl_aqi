# Synthetic-operator test suite

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Ladder: HIL-SERL from the original platform to the new stack:** 27 runs, all with a result. Driven by a single pair (shrinks or reverses without it): + one update per step (new stack) vs + mini-evaluation (+34.6 pp, 3/0/0); new stack without channel vs + one update per step (new stack) (-9.9 pp, 0/1/2); new stack with rolling stop vs + one update per step (new stack) (-3.7 pp, 1/1/1). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 26 of 27 valid runs converged; 4 of 4 comparisons show no clear difference; 2 not compared (different stop rules or caps). *Budget and measurement:* cap 30 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Asking: rate sweep:** 108 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: asks 55 % vs operator decides (fixed ensemble) (+13.2 pp, 13/3/2); asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) (+19.1 pp, 9/1/2); asks 55 % vs HIL-SERL (experts and intermediates) (+13.3 pp, 8/1/3). Driven by a single pair (shrinks or reverses without it): asks 10 % vs operator decides (fixed ensemble) (-4.1 pp, 9/7/2); asks 55 % vs HIL-SERL (+8.0 pp, 10/4/4); asks 30 % vs random, as asks 30 % (+4.9 pp, 10/5/3). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 69 of 108 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 35 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

<!-- status-2026-11-27 -->
> **The ladder ran on the first machine (5–6 Nov 2026).** Results: `docs/thesis/first_machine_novice_test_and_ladder.md` § 2: rotation control removes most of the slow start, one update per step does the rest. The confirmation stage never ran.

This suite tests the operator and platform changes of patches 0014–0016 on any
machine that hosts the repo. Every setting is a normal campaign config in
`examples/campaigns/synthetic_suite/`, and one driver runs, checks and compares
them: `examples/synthetic_suite.py`.

| group | change | patch | what it does |
|---|---|---|---|
| behaviour | rotation control | 0014 | the synthetic operator also turns the peg back to an insertable orientation ([oracle_and_synthetic_operator.md §6.4](oracle_and_synthetic_operator.md)) |
| signal | orientation box | 0016 | the sim env clips roll, pitch and yaw like the real robot's safety box (§6.6) |
| signal | orientation channel | 0016 | a tilt or yaw error raises the operator's trouble signal `z_t` (§6.6) |
| signal | takeover-channel logging | 0015 | logging only: which channel caused each takeover and how it ended (§6.5) |
| convergence | mini-eval convergence | 0015 | the autonomous fixed-pose mini-eval decides when a cell has converged ([methods.md §3.6](methods.md)) |
| convergence | fixed update ratio | 0015 | actor and learner hold the learner steps per env step fixed, so learning per env step no longer depends on the GPU (§3.6) |

**Why.** In the first 10 000 env steps of the cuboid campaigns 90–99 % of the
episodes ran out of time, and the first success without help came only after
about 17 000 steps. Most of that traces back to the operator and the task: the
operator never turned the peg, the task never bounded the twist, and the trouble
signal never saw it. The suite measures how much each change helps.

## The settings

Each setting is its own campaign, because the switches are campaign-wide. All
pilots record the takeover channels; that is logging only.

| setting | rotation control | orientation box | orientation channel | convergence | update ratio | role |
|---|---|---|---|---|---|---|
| `L0_original` | – | – | – | rolling | asynchronous | reference: the platform of every reported campaign |
| `L1_rotation` | ✓ | – | – | rolling | asynchronous | ladder |
| `L2_box` | ✓ | ✓ | – | rolling | asynchronous | ladder |
| `L3_channel` | ✓ | ✓ | ✓ | rolling | asynchronous | ladder |
| `L4_evalconv` | ✓ | ✓ | ✓ | mini-eval | asynchronous | ladder |
| `L5_full` | ✓ | ✓ | ✓ | mini-eval | fixed, 1 | ladder: the full stack |
| `X_nobox` | ✓ | – | ✓ | mini-eval | fixed, 1 | leave-one-out from L5 |
| `X_nochannel` | ✓ | ✓ | – | mini-eval | fixed, 1 | leave-one-out from L5 |
| `X_noeval` | ✓ | ✓ | ✓ | rolling | fixed, 1 | leave-one-out from L5 |
| `S_smoke` | ✓ | ✓ | ✓ | mini-eval | fixed, 1 | one-cell smoke test (round peg, expert) |
| `C_reference` | – | – | – | rolling | asynchronous | confirmation, original platform |
| `C_full` | ✓ | ✓ | ✓ | mini-eval | fixed, 1 | confirmation, the chosen stack |

- **Ladder (L0 → L5):** each step adds one change, so the step-to-step
  difference is that change's added value.
- **Leave-one-out (X):** each removes one change from the full stack, so the
  difference to L5 is what that change still contributes once all the others
  are on. Removing the update ratio is L4; rotation control cannot be removed
  alone, because the channel needs it.
- **Pilots:** plain HIL-SERL, 1 operator per tier, 1 seed (3 cells), cuboid,
  30 000-step cap, the usual convergence stop with the mini-eval gate.
- **Confirmation:** the thesis base configuration (3 operators per tier × 2
  seeds, the fixed ensemble) with the 35 000-step cap of `active_ratematch`. Arms:
  baseline, ensemble extended and the best asking arm (requests in the 55 % most
  uncertain steps), defined exactly as in `active_ratematch`.
- **Common to all:**
  - orientation box ±0.1 rad roll and pitch, ±0.4 rad yaw;
  - update ratio 1 learner step per env step;
  - mini-eval every 2 000 env steps, stop after 2 passes in a row;
  - orientation-channel limits from stage 0 (below).

## Prerequisites (any machine)

1. The repo with patches 0014, 0015 and 0016 applied (or a later commit that
   contains them), its `.venv`, and the sim environment
   (`examples/experiments/sim_peg_insertion/sim_env.sh`). A separate copy of the
   repo needs a `.venv` too, or a link to an existing one
   (`ln -s <repo>/.venv <copy>/.venv`). The campaign runner starts `python`
   after sourcing `sim_env.sh`, which activates `<copy>/.venv`; without it, the
   system Python would run.
2. One GPU that nothing else uses. The campaign runner's pre-flight refuses
   a busy GPU.
3. Disk: measure after the smoke test (`du -sh runs/synthetic_suite/S_smoke`)
   and multiply by the number of cells.
4. W&B (optional): put `WANDB_API_KEY` into the environment yourself and pass
   `--wandb online`. Never paste the key into a chat or a file in the repo.

All paths are relative to the repo. `--root` moves the suite folder, for
example to a larger disk: `--root /data/synthetic_suite`.

## Stage 0 – no training (CPU, about 1 h)

```bash
cd <repo>
./.venv/bin/python examples/synthetic_suite.py check
./.venv/bin/python examples/synthetic_suite.py stage0
```

- **`check`** writes `runs/synthetic_suite/machine.json` and prints READY or
  what is missing. It checks:
  - which of the patches are present;
  - the packages, and that JAX sees the GPU;
  - that `franka_sim`, `serl_launcher` and `experiments` are imported from this repo;
  - that the sim env renders, with the orientation box on;
  - the free disk space.
- **`stage0`** runs, all into `runs/synthetic_suite/stage0/`:
  - **the tests**: rotation control, update ratio, takeover channels, campaign switches, orientation box, orientation channel, the sim orientation test and the suite itself;
  - **the operator test**: the operator alone in the cuboid and cylinder task, solo and after 60 random actions, per tier, with and without rotation control;
  - **the tolerance sweep**: success against an initial tilt or yaw of 0–22°.

  It writes `limits.json`: the expert's tolerance with rotation control off,
  which becomes the orientation channel's limits. A shape or axis without a
  measured value keeps the default: cuboid yaw 0.25 rad, tilt 0.10 rad.

**Go on only if:**
- every test passes;
- with rotation control on, the cuboid's solo and rescue success is clearly
  above rotation control off;
- the sweep gives a tolerance for the cuboid's tilt and yaw.

If rotation-on success is lower than off, the target orientation is wrong:
stop and report (assumption RC2 of `handoff/EVALUATE_FIRST.md`).

## Stage 1 – smoke test (GPU, about 30–45 min)

```bash
./.venv/bin/python examples/synthetic_suite.py run smoke
./.venv/bin/python examples/synthetic_suite.py report smoke
grep -h "orientation box\|orientation monitor\|fixed update ratio\|mini-eval at step" runs/synthetic_suite/S_smoke/logs/*.log | sort | uniq -c
```

**Expected:**
- the box line in the actor, learner and ruler logs;
- the orientation monitor and its limits in the actor's start-up line;
- `fixed update ratio` in both processes;
- mini-evals after the first unaided success;
- takeover channels in `episodes.jsonl`;
- a scored cell.

Its numbers are not results.

## Stage 2 – pilots (GPU, about 1.5–2 days on one GPU)

```bash
nohup ./.venv/bin/python examples/synthetic_suite.py run pilots --wandb online > runs/synthetic_suite/pilots.out 2>&1 &
./.venv/bin/python examples/synthetic_suite.py plan        # progress per setting
./.venv/bin/python examples/synthetic_suite.py report pilots
```

27 cells, one campaign after the other. A cell takes about 0.8–1.5 h. The
settings with the fixed update ratio may take up to about 100 min, because the
env then waits for the learner. If a run stops, the same command resumes:
finished cells are kept, unfinished ones restart.

**Reading the report** (`runs/synthetic_suite/report.md`, per cell in `report_cells.csv`):

| measure | meaning | primary? |
|---|---|---|
| first unaided success | env steps to the first success without any takeover (median over the cells) | **yes** – the same under every convergence rule |
| ruler SR | success on the fixed 9-pose ruler, as in every campaign | **yes** |
| timeouts / success ≤ 10 k | share of the first-10 k episodes that ran out of time / succeeded | the slow start itself |
| operator share | operator-controlled steps / all steps | help needed |
| orientation takeovers | share of takeovers caused by the orientation channel (first 10 k) | does the channel fire? |
| time-cap hand-backs | share of takeovers that ended at `d_max` (first 10 k) | early hand-back |
| convergence step | compares only between settings with the same rule | – |
| actor minutes | wall-clock time of the actor | cost |

**From the pilots to the confirmation.** One cell per tier shows the direction
and size of an effect, not its significance. As a working rule, keep a change
in the confirmation stack if:
1. adding it (ladder) or removing it (leave-one-out) moves the first unaided
   success in the same direction in at least 2 of the 3 tiers, and
2. the ruler SR does not drop by more than 10 percentage points.

Drop a change that does not pass: a smaller stack is easier to defend. Two
special cases:
- **Mini-eval convergence** changes only when a cell stops, so judge it by the
  ruler SR and the wall-clock time, not by the convergence step.
- **The fixed update ratio** is also what makes cells from different machines
  comparable. Keep it if the confirmation or later campaigns may run on another
  machine and it does not hurt.

## Stage 3 – confirmation (GPU, about 2–6 days per campaign)

1. Edit the switches in `C_full.yaml` to the stack chosen from the pilots, and
   keep `C_reference.yaml` as it is.
2. **On a machine with finished `active_ratematch` cells, skip `C_reference`.**
   Its commands equal those of `active_ratematch` for these three arms, apart from
   the takeover logging. Copy the cells instead (they must come from this machine):

   ```bash
   ./.venv/bin/python examples/copy_campaign_cells.py --src runs/active_ratematch --dst runs/synthetic_suite/C_reference --arms hilserl,logged,active-q55
   ```

3. Run them (`C_reference` first, unless copied), then report:

```bash
nohup ./.venv/bin/python examples/synthetic_suite.py run confirm --wandb online > runs/synthetic_suite/confirm.out 2>&1 &
./.venv/bin/python examples/synthetic_suite.py report confirm
```

The report adds a paired comparison: the same arm, operator and seed in
`C_full` and `C_reference`, with wins, losses and an exact sign test. Each
campaign also writes the usual dependency report (`report/dependency.md`),
with ICC and the comparisons between arms.

`C_reference` may be skipped only if finished cells with this roster, these
arms and this budget exist **from the same machine**. Check with
`examples/roster_audit.py` and `machine.json`.

## A new machine

- Copy or clone the repo with the patches. Create the `.venv` and run `check`
  until it prints READY. Then run stage 0 on that machine: the sweep is cheap,
  and the limits belong to the machine's own simulator build.
- **One machine runs the whole suite.** Updates per env step differ between
  machines (finding F3). The report reads the machine of every campaign and
  warns when they differ. If the machine changes mid-suite, re-run `L0_original`
  (and `C_reference`) on the new machine before comparing.
- Results with the fixed update ratio on are the most portable: the learning
  per env step is then the same everywhere, and only the wall-clock time differs.

## Guardrails

- The suite never touches a finished campaign. Every setting has its own folder
  under `runs/synthetic_suite/`. The driver refuses a folder that was started with
  another config or other limits (`suite_setting.json`).
- With all switches off (`L0_original`, `C_reference`), the operator, the task
  and the training commands are those of the reported campaigns. Only the
  takeover logging is added, which is logging only.
- Results with any switch on are a new operator or platform definition. Using
  them in the thesis means re-running the comparisons they affect; that is a
  decision for after the pilots.

## Files

| file | what |
|---|---|
| `examples/campaigns/synthetic_suite/*.yaml` | the 12 configs (9 pilots, smoke, 2 confirmation) |
| `examples/synthetic_suite.py` | driver: `check`, `stage0`, `plan`, `run`, `report` |
| `tests/test_synthetic_suite.py` | the ladder and leave-one-out structure, the runner accepts every config, the confirmation keeps the thesis base, the driver's limits, guards and report |
| `runs/synthetic_suite/` | `machine.json`, `stage0/`, one folder per setting, `suite_log.jsonl`, `report.md`, `report_cells.csv` |

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:LAD START -->
### Every run: Ladder: HIL-SERL from the original platform to the new stack

*27 runs, 27 with a ruler result; first machine; L0-L4 asynchronous learner, L5 and X_* one update per step. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Ladder: HIL-SERL from the original to the revised platform](thesis/figures/curves/LAD-a.png)

*Ladder: HIL-SERL from the original to the revised platform (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Ladder: the revised platform without one change](thesis/figures/curves/LAD-b.png)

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

<!-- RUNS:D3 START -->
### Every run: Asking: rate sweep

*108 runs, 108 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Asking: how often the robot asks](thesis/figures/curves/D3-a.png)

*Asking: how often the robot asks (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Asking at 30 % against random requests](thesis/figures/curves/D3-b.png)

*Asking at 30 % against random requests (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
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
