# Inconsistent operator: do the quality scores find the bad corrections?

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Sometimes-careless operator: validity run (ensemble extended):** 6 runs, all with a result. Ruler by tier: expert 98 %, intermediate 100 %, novice 96 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 6 of 6 valid runs converged; median by tier: expert 7 417, intermediate 11 152, novice 13 496. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 15 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: headroom (keep all, perfect filter, random filter):** 9 runs, all with a result. Driven by a single pair (shrinks or reverses without it): perfect filter vs keep everything (-4.9 pp, 0/1/2); random filter vs keep everything (-7.4 pp, 0/2/1). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 9 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, pilot:** 6 runs, all with a result. All 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 6 of 6 valid runs converged; 1 of 1 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, confirmation:** 36 runs, all with a result. All 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

<!-- status-2026-11-27 -->
> **Q1 and the two-arm campaigns ran on the second machine (24–29 Oct 2026);** Q2/Q3 did not. Results: `docs/thesis/inconsistent_operator_results_and_qa_log.md`. The sometimes-careless operator became the main condition of the final study and the extension study.

**The question.** A human operator is not one fixed skill level. One takeover
is careful, the next is rushed and lands next to the hole. If a quality score
can tell those takeovers apart, the learner can keep the good corrections and
drop the bad ones. This suite tests that in two steps:

1. **Do the scores reflect the quality of a correction?** The model logs the
   true condition of every takeover, so each score's ability to find the bad
   ones can be measured directly.
2. **Does using the score help?** It compares dropping the low-scored
   corrections, re-weighting them, and keeping all of them, against plain
   HIL-SERL.

**Why a new operator.** The synthetic operator of every finished campaign is
*consistent*. Its skill vector θ is drawn once and never changes. Its noise
within an episode is zero-mean: motor tremor, a per-approach aim bias, pauses
and the rare lapse. Nothing marks a correction as bad, so quality scores could
only be judged by proxies. This was limitation C10 of the thesis, and the
earlier score audit was confounded by takeover timing
([quality_signal_audit.md](quality_signal_audit.md)).

## 1. The model (patch 0018)

`SyntheticOperator(..., inconsistency=Inconsistency(bad_share, persistence))`
in `serl_launcher/serl_launcher/aqi/operator_model.py`. Off (`None`, the default),
the operator is exactly the previous one: its actions are identical in 15 runs
× 400 steps against the previous code.

| | |
|---|---|
| **hidden condition** | `attentive` or `inattentive`, one per takeover |
| **switch** | at every takeover onset: with probability `persistence` (default 0.7) the condition stays; otherwise it is redrawn, inattentive with probability `bad_share` (default 0.4) |
| **long-run share** | `bad_share` of the takeovers are inattentive. Two takeovers in a row share the condition with probability ρ + (1 − ρ)(b² + (1 − b)²) = 0.86 at the defaults, so bad spells come in runs, like fatigue or distraction |
| **inattentive = sloppy** | the execution fields of θ become the novice anchors: `sigma0`, `k_sdn`, `sigma_tr` (tremor), `lag`, `v_max`, `p_pause`, `pause_len_mean`, `q_rec` (recovery) |
| **inattentive = wrong** | premature commit with probability 0.5 (`p_early`), and the aim is off by 1.5 × the commit threshold in a random direction for that takeover, so it descends next to the hole and jams |
| **unchanged** | the monitoring fields (when the operator steps in, reacts and hands back), so *when* a takeover starts does not depend on the condition. The demos are recorded by the consistent operator. Episodes start from the operator's own θ |
| **label** | `info["synthetic_operator"]["condition"]` in the actor and `condition` on every segment in `aqi_logs/<run>/segments.jsonl` |

The persistence works across episodes: a bad spell can continue after a reset.

Every step of the model in formulas (the two-state chain and its spell lengths, the motor model, the replaced parameter
values, the aim offset): [docs/thesis/inconsistent_operator_results_and_qa_log.md](thesis/inconsistent_operator_results_and_qa_log.md) section 2.1.

Switches: `--synthetic_inconsistent`, `--synthetic_bad_share`,
`--synthetic_bad_persistence` (actor only; YAML `aqi.synthetic_inconsistent`,
`aqi.synthetic_bad_share`, `aqi.synthetic_bad_persistence`). It needs the
geometric phase oracle (the sim); a policy oracle refuses it.

## 2. Using a score: discard or re-weight

Three discard filters join the quality filter pipeline (`quality_filters`).
None of them is in the default pipeline:

| filter | drops a takeover when | role |
|---|---|---|
| `score_filter` | its final score is below the `quality_drop_fraction` quantile (default 0.4) of the last `quality_drop_window` (200) scores. It acts from the `quality_drop_min_segments`-th (20th) score; ties at the threshold are dropped at random, so the share stays right for a score with few values | the score in use |
| `oracle_filter` | it was inattentive (the hidden label) | upper bound: a perfect score |
| `random_filter` | at random with probability `quality_drop_fraction` | control: losing the same amount of data without information |

- The score is the segment score of `quality_score_mode` (hindsight,
  behavioral, progress, outcome), or the mean counterfactual gap for
  `counterfactual`.
- Nothing is dropped during the quality warm-up (`quality_warmup_steps`). The
  score window fills from the start.
- A dropped takeover leaves the **intervention buffer** only: its steps stay in
  the online replay buffer like every other environment step. This is the
  quality filters' existing behaviour.
- Every segment logs `drop_score`, and `drop_warmup` tells whether the warm-up
  still held the filter off. An excluded takeover has `exclusion_reason` set
  to the filter's name.

**Re-weighting** is the existing quality replay priority,
`(per_eps + |δ| + per_eta · q)^α`. It keeps every correction and replays the
well-scored ones more often.

The formula of every score (behavioural, hindsight, progress, outcome, counterfactual, consistency, smoothness, the
yardsticks), of the AUROC used to judge them and of both arms: the same log, section 3.0.

## 3. The experiments

All configs are in `examples/campaigns/inconsistent_operator/`, and they share
one base. In the finished campaigns, this base is called the *fixed ensemble*:
8 critics, 1 sub-sampled, per-member targets, demo pre-training and a learning
rate of 1.5·10⁻⁴. Plain HIL-SERL opts out of the pre-training as usual.
`_orig` keeps the operator and task of the finished campaigns. `_new` uses the
full stack of the synthetic-operator suite: rotation control, the orientation
box and channel, mini-eval convergence and the fixed update ratio
([synthetic_suite.md](synthetic_suite.md)).

| setting | operator | arms | cells | cap |
|---|---|---|---|---|
| `Q1_validity_{orig,new}` | inconsistent | ensemble extended (logs every score) | 1 per tier × 2 seeds = 6 | 30 k |
| `Q2_pilot_{orig,new}` | inconsistent | the six below | 6 × 3 = 18 | 30 k |
| `Q3_consistent_{orig,new}` | consistent | the six without the oracle | 5 × 3 = 15 | 30 k |
| `Q2_confirm_{orig,new}` | inconsistent | the arms the pilot keeps | 6 × 3 per tier × 2 seeds = 108 | 40 k |
| `two_arm_pilot_{orig,new}` | inconsistent | `drop-hind`, `reweight-hind` only | 2 × 3 = 6 | 30 k |
| `two_arm_confirm_{orig,new}` | inconsistent | `drop-hind`, `reweight-hind` only | 2 × 3 per tier × 2 seeds = 36 | 40 k |

| arm | what it does with the corrections | compared with |
|---|---|---|
| `hilserl` | plain HIL-SERL | – (the baseline) |
| `keepall` | quality mode, keeps all, uniform replay (`per_eta 0`) | the matched control of every quality arm |
| `drop-hind` | drops the lowest-scored 40 % | keepall, drop-random |
| `drop-oracle` | drops the inattentive ones | keepall |
| `drop-random` | drops 40 % at random | keepall |
| `reweight-hind` | keeps all, replay priority from the score (the settings of the quality-score campaign) | keepall |

The quality arms differ only in what they drop and how they replay. They all
use the score chosen by Q1 and a 5 000-step warm-up, and no other filter, not
even the default outcome filter. The configs ship with `hindsight` as a
placeholder. The discard fraction 0.4 equals the bad share, so the score, oracle
and random arms drop about the same amount.

### Stage 0 – the operator in each condition (CPU, about 1 h)

```bash
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator check
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator stage0
```

- **Tests:** the inconsistent operator, rotation control, takeover channels,
  quality scores, score audit, campaign switches, the suite driver.
- **Operator test:** cuboid, solo and rescue, per tier, rotation off and on,
  with the operator held attentive or inattentive
  (`stage0/operator_conditions.json`).

**Go on only if** inattentive success is at least 20 percentage points below
attentive, in solo and rescue, for every tier, with rotation control on. If it is
not, the bad condition is not bad enough to matter: raise `BAD_AIM_OFF` in
`operator_model.py`, re-run stage 0 and report the change.

Rotation control off, this cannot hold. The attentive operator then rescues a
twisted cuboid in only 13–17 % of the episodes (measured, §6), so the rescue gap
stays at 10–13 points whatever `BAD_AIM_OFF` is. That is why the driver refuses the
`_orig` settings of this suite unless you pass `--allow_orig`.

### Q1 – score validity (GPU, about 6–9 h per platform)

```bash
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator run Q1_validity_orig
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator audit Q1_validity_orig
```

`audit` runs `examples/inconsistent_operator_audit.py` and writes
`<setting>/report/inconsistent_audit.{md,json}`. For every score it reports the
AUROC for "attentive" (higher score = better correction), with a 95 % CI that
resamples whole episodes, and the AUROC per tier.

**Pre-registered reading:**

| verdict | rule |
|---|---|
| valid | AUROC ≥ 0.70 and the CI's lower bound > 0.5 |
| weak | 0.5 < AUROC < 0.70, or the CI includes 0.5 |
| invalid | AUROC ≤ 0.5 |

- **Label check:** the inattentive share is 0.3–0.5 in every tier. The two
  onset yardsticks (takeover start time, critic value at the onset) are within
  0.5 ± 0.1. Otherwise the audit warns that the label is confounded: report it,
  and do not choose a score from it. The end-time yardstick may differ, since
  inattentive takeovers last longer by design.
- **The score for Q2/Q3:** the audit names the best score that can run online
  (counterfactual, behavioral, hindsight, progress, outcome). Set
  `quality_score_mode` of every quality arm in `Q2_*` and `Q3_*` of the same
  platform to it **before** their first run. The driver refuses to start Q2 or
  Q3 until the configs match that platform's Q1 audit (`--score_as_is`
  overrides).
- **If no score is valid,** run Q2 anyway. The oracle and random arms still
  measure whether discarding bad corrections can help at all. The score arms
  then show what an uninformative score does; the expectation is
  drop-hind ≈ drop-random.

### Q2 – discard or re-weight (pilot about 15–27 h per platform)

```bash
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator run Q2_pilot_orig
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator report Q2_pilot_orig
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator audit Q2_pilot_orig
```

`report` pairs every arm with `keepall` and with `hilserl`: same operator,
same seed, ruler SR difference, wins and losses. `audit` adds a table per
discard arm with what it dropped after the warm-up:

- **precision:** the dropped takeovers that were inattentive. A random drop
  scores the inattentive share (0.4).
- **recall:** the inattentive takeovers that were dropped.
- **attentive lost** and **inattentive kept**.

The oracle has precision and recall 1.

**Primary measure:** ruler SR, paired with `keepall`. Secondary measures: the
first unaided success, the operator share, and the comparison with `hilserl`.

| difference | answers |
|---|---|
| **headroom** = drop-oracle − keepall | do bad corrections hurt? > 0: yes, and dropping them helps. ≈ 0: this learner is robust to them, so no score can help by discarding. < 0: even bad corrections carry useful data |
| **data loss** = drop-random − keepall | the cost of losing 40 % of the corrections without information |
| **score value** = drop-hind − drop-random | what the score's information is worth. As a share of the headroom: (drop-hind − drop-random) / (drop-oracle − drop-random), when the denominator is clearly > 0 |
| **re-weighting** = reweight-hind − keepall | keeping everything but replaying by score |
| **the claim** = best quality arm − hilserl | quality-extended HIL-SERL against the baseline |

**From the pilot to the confirmation.** One cell per tier shows direction and
size, not significance.

- **Full confirmation:** run all six arms if drop-oracle *or* drop-hind beats
  keepall in at least 2 of the 3 tiers.
- **Reduced confirmation:** otherwise run only `hilserl`, `keepall` and
  `drop-oracle` (54 cells), to establish at scale that discarding does not
  help.
- Remove arms from `methods` in `Q2_confirm_*`; never change the arms that
  stay.

### Q3 – the consistent operator (about 12–23 h per platform)

Run the same arms with the consistent operator (no oracle arm: there is no
inattentive takeover to find). The hypothesis predicts that quality helps
*more* when the operator is inconsistent. Per tier, the pilot difference
drop-hind − keepall (and reweight-hind − keepall) should be larger in Q2 than
in Q3. With a consistent operator, a score-based drop should act like
drop-random.

### Q2 confirmation (about 4.5–9 days per platform)

```bash
nohup ./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator run Q2_confirm_orig --wandb online > runs/inconsistent_operator/confirm.out 2>&1 &
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator report Q2_confirm_orig
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator audit Q2_confirm_orig
```

That is 9 operators × 2 seeds = 18 pairs per arm. The report gives the exact
sign test per pair of arms. The campaign's own dependency report
(`report/dependency.md`) adds the ICC and the comparisons between arms.
Significance: two-sided p < 0.05 on the paired ruler SR.

### The two-arm experiment: discard against re-weight (patch 0019)

This is the lean alternative to Q2, chosen by the user: only the two ways to use
the score, with the inconsistent operator, a pilot first and then thesis scale.

- **Arms:** `drop-hind` drops the lowest-scored 40 %; `reweight-hind` keeps
  everything and replays by score. Both are defined exactly as in Q2 and use
  the score Q1 picked. The driver refuses to start them until the score is set
  (`--score_as_is` overrides).
- **What it answers:** which use of the score trains better, paired per
  operator and seed (`reweight-hind − drop-hind`). The audit adds how well the
  discard arm separated the corrections: precision and recall against the
  label. Whether the score itself beats the baseline needs Q2's `hilserl`,
  `keepall` and `drop-random`; this experiment does not have them.

```bash
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator run two_arm_pilot_orig
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator report two_arm_pilot_orig
./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator audit two_arm_pilot_orig
# after the pilot, at thesis scale (18 pairs):
nohup ./.venv/bin/python examples/synthetic_suite.py --suite inconsistent_operator run two_arm_confirm_orig --wandb online > runs/inconsistent_operator/two_arm_confirm.out 2>&1 &
```

The campaign report names `drop-hind` as its reference, so its paired table
is `reweight-hind` against `drop-hind`. The groups are `twoarm` (both pilots)
and `twoarmconfirm`.

**From the pilot to thesis scale:** run the confirmation unless both arms fail
to learn at all, i.e. a ruler SR below 0.1 in every tier. The pilot's
direction is not a reason to stop: three pairs cannot decide it.

## 4. Platforms, order and cost

- Use the `_new` settings. The `_orig` settings fail the stage-0 rule (above).
- Edit the `_new` switches to the stack the synthetic-operator suite chose.

| step | cells | GPU time (one GPU, about 0.8–1.5 h per 30 k cell) |
|---|---|---|
| stage 0 | – | about 1 h CPU |
| Q1 per platform | 6 | 5–9 h |
| Q2 pilot per platform | 18 | 15–27 h |
| Q3 pilot per platform | 15 | 12–23 h |
| Q2 confirmation (6 arms) | 108 | 4.5–9 days |
| two-arm pilot per platform | 6 | 5–9 h |
| two-arm confirmation per platform | 36 | 1.5–3 days |

**Order:** stage 0 → Q1 → set the score → Q2 pilot → Q3 pilot → decide →
confirmation. `run orig` (or `run new`) runs a platform's Q1, Q2 pilot and Q3
in this order and stops before Q2 until the score is set. The confirmation runs
only by name (`run Q2_confirm_orig`, or the group `q2confirm`). The two-arm
experiment runs only by name too: stage 0 → Q1 → set the score → two-arm pilot
→ two-arm confirmation.

**One machine runs the whole suite** (finding F3). The `_new` settings need
the orientation-channel limits from the synthetic-operator suite's stage 0. The
driver reads `runs/inconsistent_operator/stage0/limits.json` first, then
`runs/synthetic_suite/stage0/limits.json`. Without either, pass
`--default_limits`.

## 5. Guardrails and limits

- Off, nothing changes. The operator, the monitor and the takeover gate give
  identical results against the previous code. The 37 existing campaign
  configs produce identical commands. The discard filters run only when named
  in `quality_filters`.
- Every setting has its own folder under `runs/inconsistent_operator/`. No
  finished campaign is touched.
- The condition is a model of one kind of inconsistency: a correction that is
  sloppy and aimed wrong, in spells. Real lapses vary more. The label is per
  takeover, not per step: the whole takeover is good or bad.
- `oracle_filter` needs the hidden label, so it exists only in simulation. It
  is the upper bound, not a method.
- A dropped takeover still trains the critic through the online replay buffer.
  The suite tests the intervention buffer's selection, as the quality filters
  do.

## 6. Results so far (second training machine, 2026-10-29)

Stage 0, Q1, the keep-all / oracle / random check (3 pairs) and the two-arm pilot
and confirmation (18 pairs) ran on the `_new` stack with the behavioral score. All
57 cuboid cells converged. The sequence bug below was still in the code. Full log:
[thesis/inconsistent_operator_results_and_qa_log.md](thesis/inconsistent_operator_results_and_qa_log.md).

| question | result |
|---|---|
| Is the inattentive condition worse? | stage 0, rotation on: 33–70 points in every tier. In training, episode success attentive vs inattentive: expert 81 / 59 %, intermediate 66 / 33 %, novice 23 / 24 % (no effect) |
| Do the scores find it? (AUROC within run, phase and onset; all / expert / intermediate / novice) | behavioral .66 / .71 / .67 / .52; takeover length alone .65 / .69 / .68 / .51; hindsight .62 / .66 / .63 / .49; counterfactual .49; jerk .76 / .86 / .85 / .40, circular, since inattentive *is* novice motor noise |
| Does the filter drop the bad ones? | precision .54 against a base rate of .40; lift expert 1.71, intermediate 1.50, novice 1.07 |
| Discard vs re-weight | SR 93.2 vs 90.3 %, paired −2.9 points, 95 % CI −13.4 to +6.2, 8 / 4 / 6, p 0.39; steps to converge 9264 vs 9359 |
| Would a perfect filter help? | keep-all 98.8, oracle drop 93.8, random drop 91.4 % (3 pairs, at the ceiling) |

**Why this was a weak test of the hypothesis:**
- The 5000-step warm-up covered 61 % of the takeovers and 58 % of the operator
  steps; half the cells succeeded unaided before it ended. The filter dropped 17 %
  of all takeovers, not 40 %.
- All operators with one seed shared the same condition sequence, in every campaign
  (fixed in patch 0021), so only two sequences existed, and their first 25 takeovers
  were about 10 % inattentive.
- One novice-model caveat: an inattentive takeover uses fixed novice anchors, and some
  novices are noisier than those, so for them "inattentive" can be smoother.
- The same cell run twice (`exp00`, the one operator shared by the rosters) gave SR
  1.00 and 0.67. Across pairs the two arms' SR
  correlates at −0.21, so about 75 pairs would be needed for ±5 points. Steps to
  converge pair better (+0.56; about 38 pairs for ±1000 steps) and are the better
  primary measure on this stack, together with the operator share.
- Stopping at mini-eval 0.6 catches the policy mid-swing: of the 5 cells below 0.8,
  3 were at 0.89 or more on their last checkpoint, and 3 cells collapsed to 0.33 or
  less at the stop. The report now lists the last-checkpoint SR too.

The first machine's oracle campaign reads differently; see
[novice_ablation.md](novice_ablation.md).

## Files

| file | what |
|---|---|
| `serl_launcher/serl_launcher/aqi/operator_model.py` | `Inconsistency`, `inattentive_theta`, the condition switch, `force_condition` |
| `serl_launcher/serl_launcher/aqi/operator_gate.py` | `condition` in the wrapper's info (inconsistent operator only) |
| `serl_launcher/serl_launcher/aqi/runtime.py`, `quality.py`, `config.py` | the label on the segments; `score_filter`, `oracle_filter`, `random_filter` (`DISCARD_FILTERS`), `quality_drop_fraction`, `quality_drop_window`, `quality_drop_min_segments` |
| `examples/train_aqi_rlpd.py`, `examples/run_campaign.py` | the switches; `quality_drop_fraction` per arm |
| `examples/oracle_insertion_test.py` | `--conditions attentive,inattentive` |
| `examples/inconsistent_operator_audit.py` | score validity (Q1) and what the discard arms dropped (Q2, Q3) |
| `examples/campaigns/inconsistent_operator/*.yaml` | the 12 configs (Q1, Q2 pilot and confirmation, Q3, the two-arm pilot and confirmation; each `_orig` and `_new`) |
| `examples/synthetic_suite.py --suite inconsistent_operator` | driver: `check`, `stage0`, `plan`, `run`, `audit`, `report` |
| `tests/test_inconsistent_operator.py` | the model, the label, the filters, the wiring, the audit, the suite |

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:Q1 START -->
### Every run: Sometimes-careless operator: validity run (ensemble extended)

*6 runs, 6 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Sometimes-careless operator: validity run, by operator skill](thesis/figures/curves/Q1.png)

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

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Sometimes-careless operator: keep everything, perfect and random filter](thesis/figures/curves/HR.png)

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

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Discard against re-weight (behavioural score), pilot](thesis/figures/curves/PIL.png)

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

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![Discard against re-weight (behavioural score)](thesis/figures/curves/CONF.png)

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
