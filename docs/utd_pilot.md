# The update-ratio pilot: does the critic ensemble allow many critic updates per step?

The thesis motivates the critic ensemble partly with REDQ (Chen et al., ICLR 2021). REDQ trains 10 critics. The
target of each update is the minimum over a random subset of 2 of them, and the actor maximises their mean. The
learner makes G = 20 critic updates per environment step, with one actor update per step. REDQ reports two results:
at this ratio the ensemble stays stable and learns faster per environment step, while SAC's two critics over-estimate
the value and do not benefit.

Every campaign of this repository so far made **G = 2** critic updates per environment step: one learner step per
environment step (`utd_ratio: 1`), and each learner step is `cta_ratio − 1 = 1` critic-only update plus one critic +
actor update (`cta_ratio = 2`, `examples/experiments/config.py`). So REDQ's claim has not been tested here. This pilot
tests it on the standard task.

```bash
git clone https://github.com/ytelha/hil-serl_aqi.git aqi_utd_pilot && cd aqi_utd_pilot   # its OWN clone
bash tools/run_utd_pilot_unattended.sh       # in the background; waits until no other training runs; resumable
bash tools/utd_pilot_watchdog.sh             # optional: restarts the pipeline if it dies before it finished
tail -f runs/utd_pilot/pipeline.out          # progress
```

**Waiting.** The launcher first waits until no other training runs on the machine: no `train_aqi_rlpd.py`,
`train_hiril.py`, `run_campaign.py`, `synthetic_suite.py` or `eval_ruler.py` process of another folder. It checks
every 5 minutes and starts after 15 minutes without one, so it can be started on a machine that is still busy with
another study. While it waits, `runs/utd_pilot/WAITING.md` lists the processes. `--now` skips the wait.

Use a separate clone, never a folder where another study is running: a `git pull` there would change the code that
study's later runs load.

Status and results: `results/utd_pilot/RUN_STATUS.md` and `results/utd_pilot/UTD_REPORT.md` (never pushed). At the
end the results folder is packed into `results/utd_pilot_results_<date>.tgz`, with its sha256, for the transfer.

| step | campaign | runs | what it is for |
|---|---|---|---|
| smoke | `utd_pilot/U0_smoke` | 4 | The four arms once (one expert, seed 0), 1 500 environment steps. It checks every new code path and measures the training speed of each arm, from which the pipeline states how long the main campaign will take. |
| main | `utd_pilot/U1_main` | 24 | Four arms × 3 experts + 3 intermediates, one seed, paired by operator. |

## Arms

| arm | mode | critics | target | critic updates per env step | actor updates per env step |
|---|---|---|---|---|---|
| `hilserl` | hilserl | 2 | minimum of both | 2 | 1 |
| `ens` | logged | 10 | minimum of a random 2 | 2 | 1 |
| `ens-g20` | logged | 10 | minimum of a random 2 | 20 (`cta_ratio: 20`) | 1 |
| `hilserl-g20` | hilserl | 2 | minimum of both | 20 (`cta_ratio: 20`) | 1 |

- **`logged`** is HIL-SERL with the critic ensemble and nothing else: no asking, no grading. It is the first ensemble
  of the ensemble-fix ablation (`ensemble_fix_ablation.yaml`, arm `ens`): per-member targets, bootstrap masks with
  p = 0.8, learning rate 3e-4.
- **No warm start.** No arm has one, so the arms differ only in the critics and in the critic updates per step.
- **Same setting as the ablation.** The G = 2 arms repeat the ablation's `ens` and `hilserl` arms on the same task,
  operator roster (`sample_seed: 0`), demonstrations and ruler poses, now under a fixed budget.
- **Same operator.** The operator is careful in every arm (`synthetic_inconsistent: false`).
- **Not exactly REDQ.** Two differences remain, both kept because they define this thesis's ensemble:
  - every critic draws its own random target subset (`per_member_targets`), where REDQ uses one subset for all;
  - bootstrap masks give each critic a different share of the data.

**How the ratio is set.** `cta_ratio` is a new arm key (and `budget.cta_ratio`). It is passed to the learner as
`--cta_ratio` and sets the critic updates per learner step in the online loop. The demonstration warm start keeps the
config's value, so a warm-started arm's warm start does not change with it. With `utd_ratio: 1` the actor still makes
one update per environment step and waits for the learner. A G = 20 run therefore takes several times as long in
wall-clock time as a G = 2 run; its environment steps are the same.

## Fixed budget and measurement

The protocol is the same as in phase 3 ([extension_phase3.md](extension_phase3.md)):

- **Budget.** Every run trains exactly B = 10 000 environment steps.
- **Checkpoints.** One after every 1 000 environment steps (`checkpoint_env_every: 1000`). All ten are scored on the
  ruler: 9 start poses, −16 to +16 mm, yaw 0.
- **Stop rule.** The mini-evaluation only records where it would have stopped the run (`converge_mode: observe`).
- **Divergence guard.** A run whose learner losses become NaN or infinite is archived in `<campaign>/diverged/` and
  retrained once. At G = 20 a divergence is itself a result, so the analysis counts the first attempts per arm.

**The critics' estimation bias (`eval.q_bias: true`).** On every ruler trial the ruler also evaluates every critic on
the steps the frozen policy took, and compares the estimate Q(s_t, a_t) with the discounted return that followed,
G_t. The task's reward is 1 on the step that inserts the peg (the episode then ends) and 0 otherwise. For a trial
that succeeds after T steps the return is therefore exact:

    G_t = γ^(T − 1 − t),   t = 0 … T − 1,   γ = 0.97.

A perfect critic of the frozen policy would estimate exactly this. Following REDQ, the measure is the normalised bias,

    bias = mean_t (Q(s_t, a_t) − G_t) / mean_t |G_t|,

where a value above 0 means over-estimation. It is computed for the mean over the critics (the value the actor
follows) and for the minimum over the critics. The main measure uses the successful trials, where the return is
exact. Failed trials have G_t = 0 within their horizon and are reported separately. Two more values are recorded:
the share of steps whose estimate exceeds 1, which is impossible for a correct critic, and the learner's own predicted
Q over its batches (`learner_metrics.jsonl`).

The bias computation itself is `serl_launcher/utils/q_bias.py` and the `_QBias` helper in `examples/eval_ruler.py`.
The ruler rebuilds the agent with the checkpoint's number of critics: 2, or 10 for an ensemble. The bias measurement
uses no random numbers and does not change the actions, so the success is unchanged. If it fails, it switches itself
off with one message, and the success measurement goes on.

## Analysis (fixed now)

`examples/utd_pilot_analysis.py`, run by the pipeline, writes `UTD_REPORT.md`, `utd_runs.csv` and
`utd_contrasts.json`.

| question | contrast | measure |
|---|---|---|
| main | ensemble at G = 20 vs G = 2 (REDQ: faster per environment step) | AULC |
| main | two critics at G = 20 vs G = 2 (REDQ: no gain, or worse) | AULC |
| main | interaction: the ensemble's gain from G = 20 minus that of two critics | AULC |
| main | at G = 20: ensemble vs two critics | AULC |
| reference | at G = 2: ensemble vs two critics (repeats the ablation's early advantage) | AULC |
| bias | two critics, G = 20 vs 2 (REDQ: over-estimation grows) | normalised bias |
| bias | ensemble, G = 20 vs 2 (REDQ: stays near zero) | normalised bias |
| bias | at G = 20: two critics minus the ensemble | normalised bias |

- **AULC** is the mean ruler success over the ten checkpoints and is the primary measure.
- **Secondary measures:** success at 2 000, 4 000 and 6 000 environment steps, success at B (the last three
  checkpoints), the bias for the minimum over the critics, first-attempt divergences, and training hours per run.
- **Tests.** Runs are paired by operator. Each contrast gets exact two-sided sign and Wilcoxon tests, with Holm over
  the four main contrasts.

**Reading.** Six pairs per contrast give a smallest possible p of 0.031, so the pilot shows a direction and how
consistent it is, not a confirmation. It supports REDQ's claim only if three things hold together:
- the ensemble gains from G = 20 in AULC, or at least in early success;
- the two critics gain less, or lose;
- the two critics' bias grows with G while the ensemble's stays near zero.

If neither architecture gains, the claim does not carry over to this task with demonstrations, 50/50 batches and
layer-normalised critics. RLPD and DroQ report that those choices already keep two critics stable. Either outcome
answers the open point of the thesis.

## Guardrails

- **Earlier campaigns are unchanged.** The new keys are off by default (`cta_ratio` absent or 0, `eval.q_bias`
  absent), and every earlier config gives byte-identical commands in a dry run.
- **Phase 3 is not disturbed.** The pilot never runs beside another training on the same machine (see Waiting) and
  uses its own ports (6300+).
- **Nothing leaves the machine.** The pipeline never pushes. The results archive goes to the author.
