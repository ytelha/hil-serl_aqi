# The sampled-action ruler test

> **3 December 2026:** phase 4 runs the same test on its own end checkpoints (`--study phase4`, see
> [extension_phase4.md](extension_phase4.md)). The test, its checks and its definition of a drop are unchanged.

Written 1 December 2026, before the test ran. It trains nothing: it scores policies that phase 3
([extension_phase3.md](extension_phase3.md)) already trained.

## Question

The ruler and the mini-evaluation score a policy under conditions that differ from its training in two ways:

| | Ruler and mini-evaluation | Training |
|---|---|---|
| **Action** | the policy's most likely one (`argmax`) | drawn from the policy (sampled) |
| **Start** | nine sideways offsets, always at yaw 0 | random offset in x and y, random yaw |

In principle, a policy could therefore do better on the ruler than while it acts in training. Two things could cause
such a gap: the randomness of its actions, or start poses that the ruler does not contain. This test separates them. Does
either one lower the success of arms **with** an imitation loss but not of arms **without** one?

## Design

The same weights are scored in four conditions, without an operator:

| Start | Most likely action | Sampled action |
|---|---|---|
| **Ruler poses** (9) | repeats the recorded score (the check) | effect of sampling alone |
| **Training starts** (12) | effect of the starts alone | closest to training, without an operator |

- **Policies:** the checkpoint at the end of the 20 000-step budget. This is the checkpoint saved at the budget if
  the run has one, otherwise the final one.
- **Arms:** `keepall` and `hilserl` (no imitation loss); `bc`, `bc-discard` and `aqi` (imitation loss).
- **Runs:** both campaigns (`X1_careless`, `X2_careful`), 6 operators and 2 seeds. That gives 120 runs, 240 ruler
  calls and 5 040 trials.
- **Training starts:** the simulator's own random reset with a fixed seed per start (`reset_seed` 1000 to 1011) and
  the campaign's own ranges. Every policy, in both action modes, meets the same 12 starts. Their offsets are stored
  with the trials.
- **Trial limit:** the campaign's limit (300 steps). A trial that does not succeed within it counts as a failure.
- **Order:** by seed, then operator, campaign and arm. If the test is interrupted, the finished part still holds
  complete comparisons.

## Checks before and during the test

1. **Source:** the source campaign's config hash must equal the hash of this repository's config file. Otherwise
   nothing starts.
2. **Preflight:** one run with a recorded ruler score of 9/9 is scored again with its most likely action. At least 8
   of the 9 outcomes must match the record. If they do not, the settings differ and nothing else is scored. A few
   outcomes may differ between GPUs and driver versions, so the match does not have to be perfect.
3. **Whole test:** the report compares every repeated ruler score with its record: the outcomes, and the number of
   steps of the poses solved both times. When most poses are solved, equal outcomes say little, so the step counts are the sharper
   check. If the two often disagree, the other three conditions cannot be trusted either.
4. **The source is only read:** the number, total size and newest change time of its checkpoint files are compared
   before and after. Any difference is reported.
5. **Failures:** a ruler call that fails is tried once more at the end. The status file lists those that failed twice.

## Analysis

For each arm, each campaign is reported separately. Success is in per cent and differences are in percentage points.

- **Effect of sampling:** sampled minus most likely action, on the same weights and the same starts. It is reported
  for the training starts (the main comparison) and for the ruler poses.
- **Effect of the starts:** training starts minus ruler poses, with the most likely action.
- **Against the reference:** an arm's effect of sampling minus that of `keepall`, for the same operator and seed.
- **Tests:** an exact sign test and an exact Wilcoxon test over the pairs, plus an exact sign-flip test over the six
  operator means. They are not corrected for multiple tests: the reading below depends on the size and consistency of
  the drop, not on p-values.

## Reading rules (fixed before the test)

A **drop** is a mean difference of at most −20 points, with the success lower in at least three quarters of the runs
(9 of 12). The rules apply to each campaign separately.

An arm that solves less than 40 % of the training starts with its **most likely** action leaves sampling little room to
lower its success there. For such an arm, the effect of sampling is read from the ruler poses instead, and the report
says so.

| Outcome on the training starts | Reading |
|---|---|
| Sampling causes a drop in at least one imitation arm and in no arm without imitation | **The randomness of these policies lowers their success, and the ruler overstates how well they act in training.** The next step would be to test one fix (for example, a limit on the temperature or an imitation weight that decreases over time). |
| Sampling causes a drop in an arm without imitation | **Sampling alone does not separate the two groups.** |
| Sampling causes no drop in any arm | **Randomness would not explain a gap between the ruler and training.** Slow policies or an operator who steps in readily would remain possible. |
| The starts cause a drop with the most likely action (in addition to any of the above) | **The ruler leaves out hard starts**, for the arms listed. |

## Limits

- The test measures what sampled actions and the training starts do **to the finished policies**. If one of them
  lowers success, the test cannot show **how** training produced such a policy: that needs new training runs, not a
  ruler.
- It has no operator. Takeovers during training, and what the operator does in them, are not part of it.
- It covers the checkpoint at the end of training, not the course of training.
- Sampling adds randomness to every trial. Each condition has one trial per start and run, so single runs vary. The
  comparison is per arm, over 12 runs.

## How to run it

Use a separate clone, never the folder that holds the source: a `git pull` there would change that study's code.

```bash
bash tools/run_sampled_ruler_unattended.sh --source <clone>/runs/phase3                # in the background
bash tools/run_sampled_ruler_unattended.sh --source <clone>/runs/phase3 --then-pilot   # then the update-ratio pilot
```

- **Waiting:** it starts after 15 minutes without any other training on the machine. `--now` skips the wait.
- **Order:** it sets up `.venv` if needed, then runs its tests, the preflight, all the scoring, the report and the
  archive.
- **Parallel calls:** four ruler processes with at least 20 GB of GPU memory, otherwise one. `--parallel N` changes
  this.
- **Restarting:** starting it again is safe. Finished scores are kept, a lock stops a second copy, and a test that
  has ended is not repeated (delete `runs/sampled_ruler/DONE` to run it again).
- **`--then-pilot`:** starts the update-ratio pilot ([utd_pilot.md](utd_pilot.md)) and its watchdog afterwards,
  whatever the result of the test.

To check the source and print the first commands without scoring anything:

```bash
./.venv/bin/python examples/sampled_ruler.py run --source <clone>/runs/phase3 --dry
```

## Outputs

| Where | What |
|---|---|
| `runs/sampled_ruler/STATUS.md` | progress, estimated time left, preflight result, failures |
| `runs/sampled_ruler/scores/<campaign>/<run>/<mode>/` | `trials.jsonl` and `cell.json` from the ruler |
| `runs/sampled_ruler/recorded/` | the outcomes the source campaign recorded for the same checkpoints |
| `runs/sampled_ruler/grid_<campaign>.json` | the poses and starts |
| `results/sampled_ruler/SAMPLED_RULER_REPORT.md` | tables, tests, the reading and every run |
| `results/sampled_ruler_<date>.tgz` (and `.sha256`) | all of the above, for the transfer (no checkpoints) |

## Code

| File | What |
|---|---|
| `examples/sampled_ruler.py` | source check, grid, preflight, scoring, report |
| `examples/eval_ruler.py` | a trial with `reset_seed` starts from the simulator's own random reset; trials without it are unchanged |
| `tools/run_sampled_ruler_unattended.sh` | launcher |
| `tests/test_sampled_ruler.py` | tests (no GPU, no simulator) |
