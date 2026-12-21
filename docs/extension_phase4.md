# Extension study, phase 4: the temperature limit, the operator-time controller, learning without imitation and the critic ensemble

> **Status, 20 Dec 2026: ran and analysed.** Phase 4 ran on the second machine from 7 Dec 20:02 to 20 Dec 02:17 (commit `ee8cf91`, 308 runs). All 300 main runs are valid; three first attempts diverged in their first 100 updates and were retried once, as planned. Every check below held. Results: [thesis/phase4_results.md](thesis/phase4_results.md). The specification below is as the runs used it; the only later addition is the optional sampled scoring of every arm (`--study phase4-all`, 10 Dec), which is not part of the campaign and has not run.

Written 3 December 2026, before any run. Extended on 5 December 2026, still before any run, by a third campaign,
`Y3_no_imitation` (grading and the full method without imitation, questions Q5 and Q6), and later that day by the
critic ensemble (the critics' update rate and the Bernoulli mask, questions Q7 and Q8), with the critics' estimation
bias recorded by the ruler in every campaign. Widened on 6 December 2026, still before any run, to two campaigns:
`Y4_mask` (the mask at 0.7 and switched off, against 0.8) and `Y5_update_rate` (2, 5, 10 and 20 critic updates per
step, for HIL-SERL and for the ensemble). Phase 4 is the last campaign of the study. It trains on phase 3's task,
operators, demonstrations and ruler ([extension_phase3.md](extension_phase3.md)), so every run pairs by operator and
seed with phase 3's runs. It changes two things, one for each open question of phase 3:

- **The temperature limit.** With the imitation loss, SAC's automatic temperature α can rise far above its start
  value. A larger α widens the actions the policy samples in training. The ruler and the mini-evaluation score the
  most likely action, so they do not see this ([sampled_ruler.md](sampled_ruler.md)). Phase 4 limits α to its start
  value 0.01 in the imitation arms.
- **The operator-time controller.** The asking gate requests help in a fixed share of steps (a quantile of its recent
  scores). How much operator time that costs depends on how long the operator's answers last, so a fixed rate does
  not fix the operator time. Random requests, set to be "as often", then get a different operator time, and their
  comparison with asking does not isolate the timing. Phase 4 adapts the request rate in both arms, so that the
  operator drives in about the same share of the steps.
- **Grading without imitation, where carelessness costs.** On the cuboid, careless corrections cost a learner without
  imitation nothing, so no use of a score could show a gain there. On the hex peg they slowed the ensemble that keeps
  everything in phase 3 (careless against careful operator), but no arm without imitation used a score there. Phase 4 adds every use of the corrections that the earlier studies tested,
  without imitation, on phase 3's task and careless operator: the score's discard, a random discard, re-weighting
  by the score, the outcome filter and the perfect filter.
- **The full method without imitation.** Phase 3's full method imitated the corrections, and with imitation asking
  and grading did not add up. Phase 4 also runs controlled asking with the score's discard and no imitation. With
  `keepall`, `asks-ctrl` and `discard` it completes asking × grading as a 2 × 2 without imitation.
- **The critic ensemble.** Two of its design choices were never tested on the hex peg. Every campaign made 2 critic
  updates per environment step, while REDQ, the reason given for an ensemble, makes 20; the update-ratio pilot
  tested 20 only on the cuboid with careful operators. And every ensemble trained each critic on its own fixed
  Bernoulli(0.8) subset of the data, so that their disagreement σ_Q reflects missing knowledge; whether it does was
  never tested. Phase 4 runs HIL-SERL's two critics and the ensemble at 2, 5, 10 and 20 updates, and the ensemble
  and asking with a mask of 0.7 and without the mask. The ruler records the critics' estimation bias (REDQ's
  measure) in every run of phase 4.

Nothing else changes: phase 3's `keepall` runs again, byte for byte, as a check that the two phases are comparable.

```bash
# in its own clone (never the folder that holds phase 3: a pull there would change that study's code)
git clone https://github.com/ytelha/hil-serl_aqi.git hil-serl_aqi_phase4 && cd hil-serl_aqi_phase4
bash tools/run_phase4_unattended.sh --source <phase 3's clone>/runs/phase3   # in the background; resumable
bash tools/phase4_watchdog.sh                     # optional: restarts the pipeline if it dies before it finished
tail -f runs/phase4/pipeline.out                  # progress
```

Status and results: `results/phase4/RUN_STATUS.md` and `results/phase4/PHASE4_REPORT.md` (never pushed). At the end
the results folder is packed into `results/phase4_results_<date>.tgz` (with its sha256). Phase 3's folder is only
read.

## Questions

| | Question | Primary measure |
|---|---|---|
| Q1 | Does the limit keep an imitating policy reliable when it acts on its own in training? | unaided success in the last 6 000 steps |
| Q2 | Does grading still help imitation once the temperature is limited? | AULC |
| Q3 | At the same operator time, does asking at uncertain moments beat random requests? Does controlled asking save operator time against the operator deciding alone? | AULC; operator steps over the budget |
| Q4 | Does the full method (controlled asking, graded imitation, the limit) save operator time against the operator deciding alone, without a loss of learning? | operator steps over the budget; AULC |
| Q5 | Without imitation, on a task where careless corrections cost the learner: can removing them help at all (perfect filter), and does the score's discard, re-weighting by the score or the outcome filter help? | AULC |
| Q6 | Without imitation, does the full method (controlled asking and the score's discard) save operator time against the operator deciding alone, without a loss of learning? What do asking and grading each add? | operator steps over the budget; AULC |
| Q7 | How do more critic updates per environment step (2, 5, 10, 20) change HIL-SERL and the ensemble: does each learn better as the rate grows, which gains more, and at 20, does the ensemble learn better and over-estimate less than two critics (REDQ)? | AULC (change per doubling of the rate); the critics' bias |
| Q8 | What does the Bernoulli mask's keep probability (0.7, 0.8, none) do: does the ensemble learn differently, does asking still work and still beat random requests, and does a stricter mask raise the critics' disagreement? | AULC; σ_Q at the operator's takeovers |

## Campaigns

| step | campaign | runs | what it is for |
|---|---|---|---|
| smoke | `phase4/Y_smoke` | 8 | `asks-ctrl`, `random-ctrl`, `bc-cap`, `aqi-ctrl-cap`: one careless intermediate, seed 0, 6 000 environment steps. Checks that the limit and the controller are applied as configured. Also `reweight` and `outcome` of Y3 (their first runs without imitation on this stack), `ens-nomask` of Y4 and `ens-g20` of Y5 once each: checked, never gating. |
| main | `phase4/Y1_careless` | 84 | 7 arms with the sometimes-careless operator (careless in 40 % of takeovers, persistence 0.7), as in phase 3's `X1_careless`. |
| twin | `phase4/Y2_careful` | 12 | `bc-cap` with an operator who is never careless, on the same inputs (the reference for what carelessness costs). |
| without imitation | `phase4/Y3_no_imitation` | 72 | 6 arms without imitation and without the limit (5 uses of the corrections and the full method), the same careless operator and inputs as Y1 (copied from Y1, checked by hash). Y1's `keepall` and `asks-ctrl` are the references. Runs after the sampled test, so Q1–Q4 are complete first (interim report). |
| mask | `phase4/Y4_mask` | 48 | 4 arms without imitation and without the limit: the ensemble alone and asking, each with a Bernoulli mask of 0.7 and without the mask; the same careless operator and inputs as Y1 (copied from Y1, checked by hash). Y1's `keepall`, `asks-ctrl` and `random-ctrl` are the 0.8 level and the references. Runs after a second interim report. |
| update rate | `phase4/Y5_update_rate` | 84 | 7 arms without imitation and without the limit: HIL-SERL's two critics at 2, 5, 10 and 20 critic updates per step and the ensemble at 5, 10 and 20 (Y1's `keepall` is the ensemble at 2); the same operator and inputs. Runs last, after a third interim report, the slow rates at the end. |
| sampled test | (ruler only) | – | The end checkpoints of `keepall`, `bc-cap`, `bc-discard-cap` and `aqi-ctrl-cap` (Y1) and `bc-cap` (Y2), with the most likely and with sampled actions, on the ruler poses and on training's starts ([sampled_ruler.md](sampled_ruler.md), `--study phase4`). After the campaign, `--study phase4-all` adds every other arm of Y1–Y5 (added 10 December 2026, while the campaign ran; not part of its pipeline). |

Each main campaign has 3 experts and 3 intermediates with seeds 0–1, so 12 runs per arm. 300 runs in all (308 with
the smoke). Order: smoke, Y1, Y2, the sampled test, an interim report, Y3, a second interim report, Y4, a third
interim report, Y5, the final report.

## Arms

| arm | Y1 | Y2 | phase 3's counterpart | asking | use of the corrections | temperature |
|---|---|---|---|---|---|---|
| `keepall` | x | | `keepall` (identical) | – | keep every correction, no imitation | free |
| `asks-ctrl` | x | | `asks-15` | σ_Q, rate controlled (starts at 10 %) | keep every correction, no imitation | free |
| `random-ctrl` | x | | `random-15` | random, rate controlled (starts at 5 %) | keep every correction, no imitation | free |
| `bc-cap` | x | x | `bc` | – | imitate every correction | ≤ 0.01 |
| `bc-discard-cap` | x | | `bc-discard` | – | imitate; the behavioural score drops the lowest 40 % | ≤ 0.01 |
| `bc-random-cap` | x | | `bc-random` | – | imitate; a random 40 % dropped (same loss of data, blind) | ≤ 0.01 |
| `aqi-ctrl-cap` | x | | `aqi` | σ_Q, rate controlled (starts at 10 %) | imitate; the score drops the lowest 40 % | ≤ 0.01 |

Y3_no_imitation (no imitation, free temperature; each grading arm is `keepall` plus the one setting in the last column,
the full method `aqi-ctrl` is `asks-ctrl` plus the score's discard, checked by `tests/test_phase4.py`). The runner
trains arm by arm in this order, from the most to the least needed:

| arm | use of the corrections | setting |
|---|---|---|
| `discard` | the behavioural score drops the lowest 40 % (after the 1 000-step warm-up) | `quality_filters: [score_filter]`, drop share 0.4 |
| `perfect` | the careless takeovers are dropped (reads the hidden label: the ceiling of any filter) | `oracle_filter` |
| `aqi-ctrl` | the full method without imitation: asking with the controller, as `asks-ctrl`; the score drops the lowest 40 % | the asking settings of `asks-ctrl`, `score_filter`, 0.4 |
| `discard-random` | a random 40 % dropped: the same loss of data, chosen blindly | `random_filter`, 0.4 |
| `reweight` | every correction kept; the score sets its replay priority, as in the inconsistent-operator study's re-weight arm | `per_eta` 1, standardised score, refresh every 2 000, importance weights β 0.5 |
| `outcome` | the takeovers of failed episodes are dropped (label-free, from the first episode on) | `outcome_filter` |

Y4_mask (no imitation, free temperature, 2 critic updates per step; each arm is its reference plus its mask, checked
by `tests/test_phase4.py`):

| arm | reference (the 0.8 level) | setting | what it tests |
|---|---|---|---|
| `ens-p07` | `keepall` (Y1) | `bootstrap_p: 0.7`: each critic sees a transition with probability 0.7 | a stricter mask, for learning and for the critics' disagreement |
| `ens-nomask` | `keepall` (Y1) | `bootstrap_p: 1.0`: every critic sees every transition | no mask, likewise |
| `asks-ctrl-p07` | `asks-ctrl` (Y1) | `bootstrap_p: 0.7` | a stricter mask, for asking (against asking at 0.8 and against random requests) |
| `asks-ctrl-nomask` | `asks-ctrl` (Y1) | `bootstrap_p: 1.0` | no mask, likewise |

Y5_update_rate (no imitation, free temperature, operator decides; each arm is its reference plus its update rate,
checked by `tests/test_phase4.py`). Both designs at each rate run next to each other, the slow rates last, so a
campaign cut short still compares the two designs at every rate it reached:

| arm | reference | setting |
|---|---|---|
| `hilserl` | `hilserl` (phase 3, X1): the same arm again, so the two-critic ladder lies in one phase | 2 updates |
| `hilserl-g5`, `ens-g5` | `hilserl` (X1), `keepall` (Y1) | `cta_ratio: 5` |
| `hilserl-g10`, `ens-g10` | likewise | `cta_ratio: 10` |
| `hilserl-g20`, `ens-g20` | likewise | `cta_ratio: 20` (REDQ's ratio) |

The ensemble at 2 updates is Y1's `keepall`. The two critics have no warm start, as phase 3's `hilserl`; the
ensembles keep theirs (5 000 updates at 2).

Every arm trains exactly like its phase-3 counterpart apart from the settings in the last two columns
(`tests/test_phase4.py` compares the commands). The ensemble is the same: 10 critics, minimum over 2 in the target,
warm start of 5 000 updates. Imitation weight λ_BC = 0.1, uniform; discard share 40 %.

The arms without imitation keep a free temperature. In phase 3, α rose above its start value only in the arms with
imitation, so the limit would not have changed the others. Their comparisons with `keepall` therefore stay like
phase 3's.

## The temperature limit

- **What it does:** after every update of the temperature, its raw parameter is clamped so that α ≤ 0.01
  (`temperature_max: 0.01`, `--temperature_max 0.01`). The clamp is a projection: the temperature's own loss and
  optimiser are unchanged, and nothing else in the update changes. Updates that train only the critics leave α alone.
- **Why 0.01:** it is the start value of α, so the limit binds only where training drives α above where it began.
  The warm start lowers α below the limit; the limit binds later, once α has risen back.
- **Proof in the logs:** the learner writes the limit it applies (`temperature_max`, read back from the agent's
  configuration) into every row of `learner_metrics.jsonl`, next to α and the policy's entropy.
- **Off by default:** without the setting (or with 0) the update is the old one.

## The operator-time controller

The asking gate (σ_Q, quantile threshold) and the random requests keep their rules. Only their rate adapts:

  log r ← log r + k · (T − m), after the gate's warm-up, at every step

- r: the quantile rate (asking) or the request probability per eligible step (random requests);
- m: the moving average, over about H steps, of "the operator drove the previous step" (answers to requests and the
  operator's own takeovers alike);
- T = 25 % (the target share of operator steps), k = 0.005, H = 1 000, r kept within 0.005–0.5;
- start: r = 0.10 for asking, 0.05 for random requests (phase 3's start value of random requests).

The rule is the same in both arms. If the operator drives more than the target, r falls; if less, it rises. A request
that has started still runs to its end, and the operator still takes over on their own. So the controller steers the
operator's share, but it cannot force it below what the operator's own takeovers and running answers cost. The
actor logs r and m per episode (`query_rate`, `op_share_ema` in the AQI episode log). Off by default
(`query_target_operator_share` unset).

## The update rate and the Bernoulli mask

- **Update rate:** every learner step makes `cta_ratio − 1` critic-only updates and one update of critics and
  actor; at one learner step per environment step (`utd_ratio` 1) that is G = 2 critic updates per step in every
  earlier campaign. `cta_ratio: G` gives G critic updates with one actor update per step; Y5 uses 5, 10 and 20
  (REDQ's ratio, as in the update-ratio pilot). It acts on the online loop only: the ensemble's warm start keeps 2. The learner writes its G into every row
  of `learner_metrics.jsonl`.
- **Bernoulli mask:** each stored transition gets a fixed mask m ∈ {0, 1}^K with m_k ~ Bernoulli(p), and critic k
  learns only from the transitions with m_k = 1. Every earlier campaign used p = 0.8. `bootstrap_p: 0.7` gives each
  critic less data, so the critics should disagree more; `bootstrap_p: 1.0` switches the mask off: every critic sees
  every transition, and the critics still differ in their initialisation and in their own random draws of the target
  critics. The learner logs the share of the batch each critic trained on (`critic_bootstrap_frac`): about p with
  the mask, 1.0 without.
- **The critics' bias:** the ruler evaluates every critic on the states and actions of each trial and compares the
  estimate with the discounted return that followed (`eval.q_bias`, `serl_launcher/utils/q_bias.py`, REDQ's
  normalised bias). It uses no random numbers, so the trials themselves are unchanged; an error switches it off for
  that run and never costs the success measurement. On in every campaign of phase 4 (not in phase 3).

## Fixed budget and measurement

As in phase 3 ([extension_phase3.md](extension_phase3.md#fixed-budget-and-measurement)): B = 20 000 environment steps,
a checkpoint every 2 000, the 9-pose ruler on each, the mini-evaluation observes only, the divergence guard, learner
metrics every 200 updates. AULC = mean ruler success over the ten checkpoints; success at B = mean of the last three.

New measures (all from the raw run folders, `examples/phase4_analysis.py`):

- **unaided success in the last 6 000 steps:** the share of training episodes that started in the last 6 000
  environment steps and ended in success without any takeover. It measures how the robot acts on its own with its
  sampled actions, while it trains;
- **operator share:** operator steps / environment steps, over the budget and per 2 000 steps;
- **temperature:** the largest α logged online, and the share of logged online rows at the limit (α ≥ 0.0099);
- **entropy:** the policy's entropy estimate, mean over the last 6 000 updates;
- **request rate:** the controller's r per 2 000 steps, and its last value;
- **sampled drop:** on training's starts, success with sampled minus with the most likely action, end checkpoint;
- **filters:** from each run's takeover log, the careless share, the share dropped and by which filter, the careless
  share among the dropped (precision), the share of the careless takeovers dropped (recall), and the score's positive
  part for careful and careless takeovers (the replay priority in `reweight`);
- **the ensemble:** critic updates per step and the share of the batch per critic (learner metrics); σ_Q at the
  first step of the operator's own takeovers (answers to requests left out, because the gate chose those by σ_Q),
  over the first 6 000 steps, the last 6 000 and all; the learner's Q estimate; and on the ruler the critics'
  normalised bias on the successful trials, pooled over the last three checkpoints, and the share of steps whose
  estimate exceeds 1. A mean over all checkpoints is dominated by the first ones, where few trials succeed, so the last
  three are the measure fixed here.

## Checks (fixed now)

| check | holds if | if it fails |
|---|---|---|
| smoke gate | the 4 gating smoke runs finished; every limited run reports the limit 0.01; α never exceeds it (0.0101 with float tolerance); the controller moved r away from its start in asking and random runs, within its bounds; no limit in the arms without it | the main campaign does not run (recorded; needs a person) |
| temperature (manipulation) | every valid limited run reports the limit 0.01 and its largest α ≤ 0.0101 | Q1 is "not tested" |
| operator time (matching) | the mean operator shares of `asks-ctrl` and `random-ctrl` over the budget lie within 3 percentage points of each other | Q3's timing verdict is marked CONFOUNDED when it favours the arm that had more operator time (a null result, or one against that arm, stands) |
| drift | `keepall` in Y1 − `keepall` in phase 3: \|mean\| < 5 AULC points and Wilcoxon p ≥ 0.05 | Q1's comparisons with phase 3 carry a caution: they may not be the limit's effect alone; so does Q5's comparison with phase 3's careful operator (E3) |
| Y3's uses in the smoke (not gating) | `reweight` and `outcome` finished; some takeovers got a score-based priority; the outcome filter dropped takeovers | a warning in `SMOKE.md` and `RUN_STATUS.md`; everything still runs |
| the critic settings in the smoke (not gating) | `ens-g20` logs 20 critic updates per step online; `ens-nomask` trains every critic on the whole batch; the masked smoke runs on about 0.8 | a warning; everything still runs |
| the critics' bias in the smoke (not gating) | the ruler recorded the bias in every scored smoke run | a warning; the campaigns run, possibly without the bias |
| update rate (manipulation) | every valid run of Y5 logs its own update rate (2, 5, 10 or 20) online, every other phase-4 run 2 | Q7 is "not tested" |
| Bernoulli mask (manipulation) | every valid ensemble run of phase 4 trained each critic on its own share of the batch: ≥ 0.999 without the mask, within 0.05 of 0.7 or 0.8 with it | Q8 is "not tested" |
| operator time, asking at 0.7 and without the mask | `asks-ctrl-p07` and `asks-ctrl-nomask` each within 3 percentage points of `random-ctrl` | M5 or M6 is marked CONFOUNDED when it favours asking and asking had more operator time |

Whether each controlled arm lies within 5 points of the target 25 % is reported, not required, and so are the shares of the full method with and without imitation. The comparison of
asking and random requests needs equal operator time, not the target itself.

## Contrasts and reading rules (fixed now)

`python examples/phase4_analysis.py --root runs/phase4 --ref <phase 3's runs/phase3> --sampled <results>/sampled --out
results/phase4` (the suite runs it at the end).

| question | key | contrast (A − B) | measure |
|---|---|---|---|
| Q1 | T1 | `bc-cap` (Y1) − `bc` (phase 3, X1) | unaided success, last 6 000 steps |
| Q1 | T2 | `bc-discard-cap` (Y1) − `bc-discard` (X1) | unaided success, last 6 000 steps |
| Q1 | T3 | `bc-cap` (Y1) − `bc` (X1) | AULC (either direction) |
| Q1 | T4 | `bc-discard-cap` (Y1) − `bc-discard` (X1) | AULC (either direction) |
| Q2 | G1 | `bc-discard-cap` − `bc-cap` | AULC |
| Q2 | G2 | `bc-discard-cap` − `bc-random-cap` | AULC |
| Q2 | G3 | `bc-cap` careless (Y1) − `bc-cap` careful (Y2) | AULC |
| Q3 | A1 | `asks-ctrl` − `random-ctrl` | AULC |
| Q3 | A2 | `asks-ctrl` − `keepall` | operator steps over the budget |
| Q3 | A3 | `asks-ctrl` − `keepall` | AULC (margin) |
| Q4 | F1 | `aqi-ctrl-cap` − `keepall` | operator steps over the budget |
| Q4 | F2 | `aqi-ctrl-cap` − `keepall` | AULC (margin) |
| Q4 | F3 | `aqi-ctrl-cap` − `bc-discard-cap` | AULC (either direction) |
| Q5 | N1 | `discard` (Y3) − `keepall` (Y1) | AULC |
| Q5 | N2 | `discard` − `discard-random` (Y3) | AULC |
| Q5 | N3 | `reweight` (Y3) − `keepall` (Y1) | AULC |
| Q5 | N4 | `outcome` (Y3) − `keepall` (Y1) | AULC |
| Q5 | N5 | `perfect` (Y3) − `keepall` (Y1) | AULC |
| Q5, exploratory | E1 | `discard` − `perfect` (Y3): distance to the ceiling | AULC (either direction) |
| Q5, exploratory | E2 | `discard` − `reweight` (Y3) | AULC (either direction) |
| Q5, exploratory | E3 | `keepall` careless (Y1) − `keepall` careful (phase 3, X2): what carelessness costs without imitation | AULC |
| Q6 | W1 | `aqi-ctrl` (Y3) − `keepall` (Y1) | operator steps over the budget |
| Q6 | W2 | `aqi-ctrl` (Y3) − `keepall` (Y1) | AULC (margin) |
| Q6 | W3 | `aqi-ctrl` − `discard` (Y3): what asking adds to the score's discard | AULC (either direction) |
| Q6 | W4 | `aqi-ctrl` (Y3) − `asks-ctrl` (Y1): what grading adds to asking | AULC (either direction) |
| Q6, exploratory | W5 | interaction: (`aqi-ctrl` − `asks-ctrl`) − (`discard` − `keepall`) | AULC (either direction) |
| Q6, exploratory | W6 | `aqi-ctrl-cap` (Y1) − `aqi-ctrl` (Y3): the full method with imitation and the limit against without | AULC (either direction) |
| Q7 | U1 | the ensemble's slope: `keepall` (Y1), `ens-g5`, `ens-g10`, `ens-g20` (Y5) | AULC per doubling of the update rate |
| Q7 | U2 | two critics' slope: `hilserl`, `hilserl-g5`, `hilserl-g10`, `hilserl-g20` (Y5) | AULC per doubling of the update rate |
| Q7 | U3 | U1's slope − U2's slope: which design gains more | AULC per doubling (either direction) |
| Q7 | U4 | `ens-g20` − `hilserl-g20` (Y5) | AULC (either direction) |
| Q7 | U5 | `ens-g20` − `hilserl-g20` (Y5) | the critics' bias, last three checkpoints (lower) |
| Q7, exploratory | U6, U7 | `ens-g20` (Y5) − `keepall` (Y1); `hilserl-g20` − `hilserl` (Y5) | AULC |
| Q7, exploratory | U8, U9, U10 | ensemble − two critics at 2 (`keepall` Y1 − `hilserl` Y5), 5 and 10 updates | AULC (either direction) |
| Q7, exploratory | U11, U12 | the critics' bias per doubling of the update rate: the ensemble, two critics | the critics' bias (either direction) |
| Q7, exploratory | U13 | `ens-g20` − `hilserl-g20` (Y5) | share of the ruler's steps whose estimate exceeds 1 (lower) |
| Q7, exploratory | U14 | `hilserl` (Y5) − `hilserl` (phase 3, X1): the same arm in two phases | AULC (either direction) |
| Q8 | M1 | `ens-nomask` (Y4) − `keepall` (Y1) | AULC (either direction) |
| Q8 | M2 | `ens-p07` (Y4) − `keepall` (Y1) | AULC (either direction) |
| Q8 | M3 | `asks-ctrl-nomask` (Y4) − `asks-ctrl` (Y1) | AULC (either direction) |
| Q8 | M4 | `asks-ctrl-p07` (Y4) − `asks-ctrl` (Y1) | AULC (either direction) |
| Q8 | M5 | `asks-ctrl-nomask` (Y4) − `random-ctrl` (Y1) | AULC |
| Q8 | M6 | `asks-ctrl-p07` (Y4) − `random-ctrl` (Y1) | AULC |
| Q8, exploratory | M7 | `ens-nomask` (Y4) − `keepall` (Y1) | σ_Q at the operator's own takeovers (lower) |
| Q8, exploratory | M8 | `ens-p07` (Y4) − `keepall` (Y1) | σ_Q at the operator's own takeovers (higher) |
| Q8, exploratory | M9, M10 | `ens-nomask` − `keepall`; `ens-p07` − `keepall` | the critics' bias (either direction) |
| drift | D1 | `keepall` (Y1) − `keepall` (X1) | AULC |

- **Tests:** exact two-sided sign and Wilcoxon signed-rank tests, paired by operator and seed; Holm within each
  question.
- **Slope:** for each operator and seed, the least-squares slope of the measure on log2 of the update rate over all
  four rates (2, 5, 10, 20), i.e. the change per doubling of the rate; the pair enters only if all four runs are
  valid. The slopes are then tested like differences. The mean difference gets a 95 % percentile bootstrap interval over the pairs (10 000 resamples, seed 0).
  Every contrast also lists AULC, success at B, unaided success and both operator-step measures.
- **Significant:** Holm p < 0.05 with the mean difference on the stated side.
- **Margin:** "without a loss beyond the margin" means that the interval's lower end lies above −10 AULC points.
- **Sampled drop:** as in the sampled test, a mean of at most −20 points with the success lower in at least three
  quarters of the runs.
- Diverged or crashed runs never enter a contrast; their pairs are listed.

| question | reading |
|---|---|
| Q1 | **The limit works** if T1 and T2 are significantly positive and the sampled test shows no drop in `bc-cap` or `bc-discard-cap`. **It works in part** if at least one of these holds. Otherwise **the limit does not change imitation**. T3 and T4 say whether the ruler's result changes with the limit. |
| Q2 | G1 and G2 significantly positive: **grading helps and beats blind discarding**. G1 only: **grading helps, but not more than blind discarding**. G2 only: **grading beats blind discarding only**. Neither: **grading shows no effect**. If G3 is not significantly negative, the careless corrections did not cost imitation, and there was little for grading to win back. |
| Q3 | A1 significantly positive: **asking's timing beats chance**; significantly negative: **random requests did better**; otherwise **asking's timing does not beat chance**. The matching check applies as above. A2 significantly negative: **asking saves operator time**, with or without a loss beyond the margin (A3); otherwise **no significant saving**. |
| Q4 | F1 significantly negative: **the full method saves operator time**, with or without a loss beyond the margin (F2); otherwise **no significant saving**. F3 says whether asking adds to graded imitation or costs it. |
| Q5 | Holm over N1–N5. N5 significantly positive: **removing exactly the careless corrections helps learning without imitation**; otherwise **even a perfect filter does not help** (or **hurts**, if significantly negative). The score's discard is read as in Q2: N1 and N2 significantly positive: **helps and beats blind discarding**; N1 only: **helps, but not more than blind discarding**; N2 only: **beats blind discarding only**; otherwise **no effect** (or **hurts**). Re-weighting (N3) and the outcome filter (N4): **helps**, **hurts** or **no effect**. E1–E3 are exploratory: how far the score's discard stays below the ceiling, discard against re-weighting, and what carelessness cost `keepall` (across phases, under the drift check). |
| Q6 | Holm over W1–W4. W1 significantly negative: **the full method without imitation saves operator time**, and W2 decides the rest: significantly positive, **and learns better than the operator deciding**; otherwise with or without **a loss beyond the margin**. W1 not significant: **no significant saving** (with **but learns better** if W2 is significantly positive). W3 and W4: adding asking to the score's discard, and grading to asking, **helps**, **hurts** or **shows no effect**. W5 and W6 are exploratory (Holm between the two): whether asking and grading add up without imitation (phase 3 found that with imitation they did not), and how the full method with imitation compares with the one without. |
| Q7 | Holm over U1–U5. U1 and U2: with more critic updates per step the ensemble and two critics **improve**, **get worse** or **do not change significantly**. U3: **the ensemble gains more from them than two critics**, **two critics gain more**, or **neither gains significantly more** (the update-ratio pilot found that two critics gained more). U4: at 20 updates the ensemble learns **better**, **worse** or **neither better nor worse** than two critics. U5 significantly negative: **the ensemble's critics estimate lower than the two critics** (REDQ: two critics over-estimate at a high update rate); positive: **higher**; otherwise **the bias does not differ**. The runs retried after a divergence are listed per arm (at a high update rate a divergence is a result). U6–U14 are exploratory (Holm among them); the report also shows both designs side by side at each rate. If the manipulation check fails, Q7 is **not tested**. |
| Q8 | Holm over M1–M6. M1 and M2: against a mask of 0.8, the ensemble learns **better**, **worse** or **neither better nor worse** without the mask and at 0.7; M3 and M4 likewise for asking. M5 and M6 significantly positive: asking without the mask, or at 0.7, **beats random requests** (CONFOUNDED as in Q3); otherwise it **does not beat them** (or **does worse**). M7 and M8 (exploratory, Holm with M9 and M10): the critics' disagreement at the operator's takeovers is **higher**, **lower** or **not measurably different** without the mask and at 0.7. If the manipulation check fails, Q8 is **not tested**. |

## Limits

- **Across phases:** Q1 compares phase 4's runs with phase 3's. The code, inputs and seeds are the same, but the runs
  are not repeated in one campaign, and GPU training is not deterministic. The drift check on `keepall` guards
  against a shift between the two phases. It cannot rule out a shift that affects the imitation arms only.
- **One value each:** one limit (0.01) and one target (25 %). The campaign shows what they do, not how the outcome
  depends on them.
- **Cause:** the limit acts on the temperature. If it restores unaided success, that shows that the rising
  temperature caused the loss, under the imitation loss. It does not show what an imitation loss without the
  temperature would do.
- **Operator time is steered, not fixed:** the controller cannot stop the operator's own takeovers or a running
  answer. Early in training the share can stay above the target in both arms. The matching check decides whether
  the comparison of timing stands.
- **Synthetic operators, one task:** the hex peg from the wider start range; experts and intermediates only.
- **Q5's reference and dose:** Y3 has no `keepall` of its own; Y1's runs on the same inputs are the reference. The
  filters drop different shares: the score's discard and the random discard about 40 % after the warm-up, the
  perfect filter the careless share (about 40 %), the outcome filter every takeover of a failed episode, from the
  start, which can be much more. The filter table reports what each one dropped. A gain can be at most
  what carelessness costs, and dropping a careless takeover does not undo the episode it spoiled, so a real but
  small gain may stay below significance with 12 pairs.
- **Q5 with one score:** the behavioural score only, with one drop share (40 %) and one warm-up (1 000 steps).
- **Q6 across two campaigns:** the 2 × 2 takes `keepall` and `asks-ctrl` from Y1 and `discard` and `aqi-ctrl` from
  Y3, trained a few days apart on the same machine, inputs and seeds. An interaction needs four runs per pair, so it
  is noisier than a single contrast; with 12 pairs only a large one can be significant.
- **Q7's references:** the ensemble at 2 updates is Y1's `keepall`, trained a few days before Y5 on the same machine,
  inputs and seeds; the two critics at 2 updates run again in Y5 (U14 compares them with phase 3's). The ensembles
  have the warm start of 5 000 updates on the demonstrations and the two critics do not, as in phase 3 and in every
  earlier comparison of the two, so U3, U4 and U8–U10 compare the two designs as used, not the critics alone.
- **Q7's slope:** a straight line in log2 of the rate summarises the trend; it does not say where the gain levels
  off. The table of both designs at each rate shows the shape. A run at 20 updates takes several times longer than
  one at 2, so the comparison is per environment step, not per hour of computing; the report lists the learner's
  hours per arm.
- **Q7's bias:** measured on the ruler's successful trials only, where the return is known, and pooled over the last
  three checkpoints.
- **Q8's levels:** three keep probabilities (0.7, 0.8 and none); the 0.8 level comes from Y1. The campaign shows
  whether the level matters in this range, not the best level.
- **Q8's σ_Q:** taken where the operator chose to take over, not at random states, and only for the ensembles (two
  critics do not compute it). Without the mask the critics still differ in their initialisation and their own
  target draws, so the test removes one of the two sources of their disagreement, not both.
- **Q6's operator time:** `aqi-ctrl` asks at the same controlled operator time as `asks-ctrl`, but the score then
  drops 40 % of the corrections. At the same operator time, the learner keeps fewer corrections.

## Guardrails

- **Inputs:** `operators/`, `demos/` and `eval_grid.json` are copied from phase 3's `X1_careless` and checked by
  hash (`inputs_from.json`); Y2–Y5 copy them from Y1. Inputs that differ are never trained on: the pipeline stops
  and records why. The hex orientation limits come from phase 3's stage 0.
- **Read only:** phase 3's root (`--source`). It is remembered in `runs/phase4/SOURCE`, so a restart needs no
  argument. Without it nothing trains (`runs/phase4/NOT_STARTED.md`).
- **One pipeline at a time:** a lock (`runs/phase4/.pipeline.lock`); the launcher waits until no other training
  runs on the machine (15 minutes, `--now` skips the wait). The watchdog restarts a pipeline that died, and gives up
  after 6 starts within 3 hours (`runs/phase4/WATCHDOG.md`). An interrupted run is retrained from scratch, never
  resumed from a checkpoint; a crashed or diverged run is retrained once.
- **No stops:** nothing waits for a person. If the smoke gate fails, Y1, Y2, the sampled test, Y3, Y4 and Y5 (whose
  references are Y1's runs) are skipped and the pipeline ends with its report. Every step records its outcome in `RUN_STATUS.md`.
- **Never pushes:** results go to `results/phase4/`.
- **New settings are off by default:** `temperature_max`, `query_target_operator_share` and its four companions.
  Every earlier config gives the same commands as before (`tests/test_phase4.py` checks all of them).
- **Time:** about 13 days. The 236 runs at 2 critic updates per step run at about 33 a day with two side by side
  (about 7 days with the smoke and the sampled test). The learner's time grows about linearly with the rate, so the
  24 runs at 5 take about 1 more day,
  the 24 at 10 about 1½–2 and the 24 at 20 (about 5–7 hours each) about 3 (the least certain numbers). Q1–Q4 are
  complete after about 3 days (interim report), Q5 and Q6 after about 5½ (second interim report), Q8 after about 7
  (third interim report), Q7 at the end. Y5's wall-clock safety cap is 960 minutes per run instead of 480.
- **Disk:** every run is pruned right after it is scored (about 0.3–0.6 GB stay per run), so about 200 GB must be
  free.

## Outputs

| Where | What |
|---|---|
| `results/phase4/RUN_STATUS.md` | every step, decisions, warnings |
| `runs/phase4/Y_smoke/SMOKE.md` | the smoke checks (the first five gate the main campaign) |
| `results/phase4/PHASE4_REPORT.md` | answers, checks, contrasts, sampled drops, what the filters did, arms, curves, every run (written after the sampled test with Q1–Q4, after Y3 with Q1–Q6, after Y4 with Q8 too, and at the end with all eight); it also has a table of both designs at each update rate, one of the ensemble and asking at each mask level, and one of the ensemble per arm (critics, updates, mask share, σ_Q, learner Q, bias, divergences) |
| `results/phase4/phase4.json`, `phase4_runs.csv` | the same as data |
| `results/phase4/sampled/` | the sampled test's report |
| `results/phase4_results_<date>.tgz` (and `.sha256`) | all of the above, for the transfer (no checkpoints) |

## Code

| File | What |
|---|---|
| `serl_launcher/serl_launcher/agents/continuous/sac.py` | `cap_temperature_params`, applied in `SACAgent.update` when the config has `temperature_max` |
| `serl_launcher/serl_launcher/aqi/query_gate.py`, `aqi/config.py` | the controller and its settings |
| `examples/train_aqi_rlpd.py` | `--temperature_max`, the controller flags, the limit in the learner metrics |
| `examples/run_campaign.py` | the new arm keys |
| `examples/campaigns/phase4/` | `Y_smoke`, `Y1_careless`, `Y2_careful`, `Y3_no_imitation`, `Y4_mask`, `Y5_update_rate` |
| `examples/synthetic_suite.py` | `--suite phase4 all` and `phase4report` |
| `examples/phase4_analysis.py` | measures, checks, contrasts, readings (the bias reader from `examples/utd_pilot_analysis.py`) |
| `examples/sampled_ruler.py` | `--study phase4` |
| `tools/run_phase4_unattended.sh`, `tools/phase4_watchdog.sh` | launcher, watchdog |
| `tests/test_phase4.py`, `tests/test_operator_time_controller.py` | commands, analysis, smoke checks, the controller (no GPU) |
| `tests/test_temperature_cap.py` | the limit inside the SAC update (needs JAX; runs in stage 0 on the machine) |
