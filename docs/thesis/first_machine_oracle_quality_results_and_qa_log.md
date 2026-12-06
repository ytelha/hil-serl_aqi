# A perfect quality score? The oracle campaign and the demonstration probe — results & QA log

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Perfect quality score (oracle), with and without asking:** 90 runs, 1 without a result (1 crashed, no result). Driven by a single pair (shrinks or reverses without it): perfect score (+ hard filters + imitation) vs operator decides, keep everything (-5.8 pp, 9/6/3); asks 30 % + perfect score vs asks 30 % (-4.1 pp, 7/4/7). The other 5 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 34 of 89 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 15 of 18 pairs (p < 0.001); asks 30 % + perfect score vs asks 30 % later in 9 of 18 pairs (p 0.004); 5 of 7 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novices with 20 demonstrations:** 18 runs, all with a result. Driven by a single pair (shrinks or reverses without it): asks 30 % vs operator decides, keep everything (+3.7 pp, 3/2/1). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 11 of 18 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 6 of 6 pairs (p 0.031); 1 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

Companion to [first_machine_synthesis.md](first_machine_full_history/first_machine_synthesis.md). This log explains **what the quality oracle
computed, how a quality score enters training, and what the campaign actually changed**. It then gives what
`aqi_oracle_quality` (thesis C11) and `quality_starvation_probe` showed, and why their conclusion does not follow yet. It
is written from the code and configs; the numbers of both campaigns come from the first machine's own log, because no
report or raw data of them has come back (section 10).

- Machine: the first training machine, original platform, cuboid, consistent operators.
- Campaigns: `runs/aqi_oracle_quality` (90 cells, finished 2026-10-29, run in two parts) and
  `runs/quality_starvation_probe` (18 novice cells, finished 2026-10-31).
- Configs: `examples/campaigns/aqi_oracle_quality.yaml`, `quality_starvation_probe.yaml`.
- Code: `serl_launcher/aqi/quality.py` (scores, filters, weights), `config.py` (defaults), `runtime.py`
  (`end_episode`), `examples/train_aqi_rlpd.py` (buffers, BC loss).
- The machine's own log: [aqi_oracle_quality_results_and_qa_log.md](aqi_oracle_quality_results_and_qa_log.md).
- The follow-up test: [../novice_ablation.md](../novice_ablation.md).

---

## 0. Headline

- **The quality arms collapsed the novice and raised the teacher effect.** Novice success 65 % with ensemble extended
  against 32 % with the oracle score, 36 % with asking plus the oracle, 10 % with asking plus the counterfactual score; ICC
  0.18 against 0.63, 0.93 and 0.97. Experts and intermediates rose to the ceiling.
- **Twenty demonstrations instead of six did not rescue the novice** (asks + oracle 36 → 27 %).
- **The campaign does not show that the score did it.** Its quality arms changed three things at once: the oracle score,
  a hard filter that drops every takeover from a failed episode, and an imitation loss.
- **That filter alone removes almost all novice corrections.** On the asking-rate campaign (same operators, same
  platform), 97 % of a novice's takeovers under its own monitor fall in failed episodes, against 67 % for experts
  (measured here). With the filter, a novice run keeps about 7 takeovers in its demonstration half; an expert run about 200.
  **Counted in this campaign's own logs (14 Nov):** in the perfect-score arm 47 % of an expert's takeovers, 62 % of
  an intermediate's and 97 % of a novice's lay in failed episodes; the filter left about 114, 126 and 7 per run.
- **The novice test separates the three.** It ran on 4–5 Nov: the imitation loss is the cause, not the score
  (see [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md)). The thesis does not say
  "even a perfect score amplifies dependence".

## 1. How a quality score enters training

**What gets graded.** Each takeover is a *segment*: from the step the operator takes over to the hand-back. It is graded
once, at the end of the episode (`runtime.end_episode`).

**Where takeovers go.** Every learner batch is half online experience (everything the actor did, takeovers included)
and half from a *demonstration buffer* (the operator's demonstrations plus takeover transitions)
(`train_aqi_rlpd.py`: two iterators of batch size / 2).
- In the modes without quality (`hilserl`, ensemble extended, `active`), **every** takeover step goes into the
  demonstration buffer.
- In `quality` and `aqi` modes, only the takeovers that survive the filters go there, each tagged with its score. The
  others stay in the online half only.

**What the score does to a kept takeover** (`quality.py`):

| use | formula | effect |
|---|---|---|
| replay priority | p = (ε + \|TD error\| + η · max(q, 0))^α, η = 1 | a positively scored takeover is sampled more often; a negative one gets the baseline priority |
| imitation weight | w = clip(sigmoid(2 · q), 0.05, 1) | q = 0 → 0.5, q = +1 → 0.88, q = −1 → 0.12, very negative → 0.05 |
| imitation loss | L_actor = L_RL + 0.1 · mean(w · L_imitate) | the actor also copies the kept takeovers, weighted by w |

The imitation loss (`bc_loss_weight: 0.1`) is switched on only in the quality arms (`bc_weight = … if quality_on else 0`).

**The filters.** The quality arms did not set `quality_filters`, so the defaults were on (`config.py`):

| filter | drops a takeover from the demonstration buffer when | on? |
|---|---|---|
| `safety_veto` | the force/torque limit was breached during it | yes |
| `jerk_veto` | its action jerk exceeds `jerk_hard` | no-op (`jerk_hard` unset) |
| `outcome_filter` | **its episode failed** | **yes** |
| `unsolicited` | the robot had not asked for it | off (needs `unsolicited_policy: rl_only`) |

A dropped takeover keeps its steps in the online half; it only loses its place in the demonstration half, its priority
and its imitation weight.

## 2. What the quality oracle computed

`quality_score_mode: oracle` (`QualityScorer.oracle_q`). It needs `quality_cf_diag`, which records the simulator's
ground truth at every step. For one takeover:

    resolved = z_task at the takeover − z_task at the hand-back
    jam_end  = 1 if the peg is physically jammed at the hand-back, else 0
    outcome  = +1 if the episode succeeded, −1 if it failed
    q_raw    = resolved − jam_end + 0.5 · outcome
    q        = q_raw / (running mean of |q_raw|)          (sign kept)

**z_task** is the synthetic operator's own trouble signal, computed from the *true* state: the lateral error relative
to the clearance inside the corridor above the hole, the error while hovering, 1 for a peg pressed beside the hole,
stagnation, force and elapsed time. "Resolved" is therefore how much the takeover reduced the real trouble.

**Examples.**
- An expert takes over with the peg 6 mm off the bore (e/c = 1.2, but z is capped at 1.0), centres it (z ≈ 0.1), no
  jam, the episode succeeds: q_raw = 0.9 − 0 + 0.5 = 1.4 → high priority, weight near 1.
  (Corrected 5 November: an earlier version used z ≈ 1.2, which the cap makes impossible.)

  The trouble signal, exactly: z = min(1, max(e/c, n_stall/12, (|F| − 20)⁺/20, t/2T)), with e the lateral error,
  c = 5 mm, n_stall the steps without 0.3 mm of descent (e/c and n_stall only below 12 mm above the hole), F the wrist
  force, t/T the share of the episode used; drifting beyond 12.5 mm higher up counts as (e − 12.5)/12.5, and a peg
  below the opening but off-axis gives z = 1.
- A novice takes over at z ≈ 0.8, ends at 0.9 with the peg jammed, the episode fails: q_raw = −0.1 − 1 − 0.5 = −1.6 →
  baseline priority, weight 0.05. But this takeover never gets graded in practice, because `outcome_filter` has already
  dropped it.

**What it is.** A grade from information no real system has: the true alignment, the true jam flag and the episode's
outcome. It is a research instrument, the upper bound that a learned score could approximate. It never drops a takeover
itself; it only ranks the ones that reach the buffer. Its log reports a positive score for 67 % of the segments under
asks + oracle and 45 % under quality-oracle.

**What the oracle grades in effect.** With `outcome_filter` on, every graded takeover comes from a successful episode, so
its outcome term is always +0.5. Among those, the oracle orders by trouble resolved and jams.

## 3. What each quality arm changed against its reference

| change | quality-oracle vs ensemble extended | asks + oracle vs asks 30 % |
|---|---|---|
| the score sets priority and imitation weight | yes | yes |
| `outcome_filter` and `safety_veto` drop takeovers | yes | yes |
| imitation loss 0.1 | yes | yes |
| asks + counterfactual: the same, with the counterfactual score instead of the oracle | | yes |

The oracle arm and the counterfactual arm share the filter and the imitation loss, and both collapse the novice. That
is the reason to suspect them, not the score.

**This campaign was the first to switch them on.** Every earlier quality campaign (C1–C5:
`rq2_quality_replayonly*`, `rq3_plain_logged_quality`, `quality_on_rq4_diag`, `quality_behavioral_diag`) set
`quality_filters: [safety_veto, jerk_veto]` and `bc_loss_weight: 0`. `aqi_oracle_quality` and the probe set no
`quality_filters` (so the defaults, with `outcome_filter`) and `bc_loss_weight: 0.1`. So its quality arms differ from
every earlier quality arm in two settings besides the score.

## 4. Design

| arm | timing of help | grading |
|---|---|---|
| ensemble extended (`logged`) | the operator's own monitor | none |
| asks 30 % (`active-q30`) | the critics' disagreement σ_Q, top 30 % | none |
| quality-oracle | the operator's own monitor | oracle + filters + imitation |
| asks + oracle (`aqi-oracle`) | σ_Q, top 30 % | oracle + filters + imitation |
| asks + counterfactual (`aqi-cf`) | σ_Q, top 30 % | counterfactual + filters + imitation |

9 operators (3 per tier, sample seed 0, the same roster as the asking-rate campaign), 2 seeds, 6 demonstrations each:
90 cells. Cap 40 000 steps. Fixed ensemble base (8 critics, 5 000 pre-training steps, learning rate 1.5e-4), request
cool-down 5, no quality warm-up. Run in two parts across travel (a 72-hour cap, then resumed).

## 5. Results (from the machine's log)

| arm | ruler success | ICC | expert / intermediate / novice | operator share | converged |
|---|---|---|---|---|---|
| ensemble extended | 79.0 % | 0.18 | 93.8 / 77.8 / **65.4** | 54.6 % | 15 / 18 |
| asks 30 % | 82.9 % | 0.23 | 100 / 91.4 / 57.4 | 28.4 % | 9 / 18 |
| quality-oracle | 73.3 % | 0.63 | 96.9 / 91.4 / **31.5** | 37.9 % | 8 / 18 |
| asks + oracle | 78.8 % | 0.93 | 100 / 100 / **36.4** | 27.7 % | 0 / 18 |
| asks + counterfactual | 73.4 % | 0.97 | 100 / 100 / **9.6** | 29.1 % | 2 / 18 |

Paired against ensemble extended (W/L/T, sign test): asks 30 % +3.9 (10/4/4, p 0.18); quality-oracle −5.8 (9/6/3, 0.61);
asks + oracle −0.2 (10/4/4, 0.18); asks + counterfactual −6.8 (8/5/4, 0.58; one cell failed to be scored).

The log checked that the collapsed novice cells really trained (130 and more episodes, 22–23 k steps) and score 0–7 % on
the ruler, so this is not the old out-of-memory artefact. "Converged" uses the rolling-window rule, which the gated arms
rarely satisfy; the ruler scores every cell anyway. Why quality-oracle needed less help than ensemble extended with the
same monitor (37.9 against 54.6 %) is not explained in the log.

## 6. How much the outcome filter removes (measured here)

No count came back from the oracle campaign. The asking-rate campaign has the same 9 operators, the same platform and
base, and logs every takeover with its episode's outcome (`quality_audit/segments.csv`). Its share of takeovers in
successful episodes is what `outcome_filter` would have kept:

| timing (asking-rate campaign arm) | tier | takeovers per run | in successful episodes = kept | kept per run |
|---|---|---|---|---|
| the operator's own monitor (ensemble extended) | expert | 615 | 33 % | ≈ 202 |
| | intermediate | 350 | 11 % | ≈ 37 |
| | novice | 206 | **3 %** | **≈ 7** |
| asks 30 % | expert | 857 | 55 % | ≈ 471 |
| | intermediate | 335 | 20 % | ≈ 67 |
| | novice | 71 | **8 %** | **≈ 6** |

So in the quality arms the novice's demonstration half held its 6 demonstrations and a handful of takeovers; the
expert's held hundreds of graded takeovers, mostly good ones. This is a proxy (35 000-step cap instead of 40 000; a
different campaign), but it is large enough that the filter is the first suspect. On the second machine's new stack, where
the operator can turn the peg, 76–78 % of novice takeovers were in failed episodes, against 26 % for experts; there,
score-based discarding without filter and imitation kept novices at 94 %.

## 7. The demonstration probe

`quality_starvation_probe`: novice tier only, the campaign's three novices (their parameters copied in), 2 seeds, **20**
demonstrations instead of 6; arms ensemble extended, asks 30 %, asks + oracle. Otherwise identical.

| arm | novice, 6 demos (oracle campaign) | novice, 20 demos (probe) | change |
|---|---|---|---|
| ensemble extended | 65.4 % | 60.5 % | −4.9 |
| asks 30 % | 57.4 % | 64.2 % | +6.8 |
| asks + oracle | 36.4 % | 27.2 % | −9.3 |

**Reading.** More of the novice's own demonstrations do not rescue it. The log concludes "quality is actively harmful".
What the probe shows is narrower: adding demonstrations does not undo whatever the quality package does. It adds more of
the same novice's mediocre demonstrations (20 barely changed ensemble extended either), and it does not remove the filter
or the imitation loss.

## 8. Why the log's conclusion does not follow yet

The log says that even a perfect score amplifies dependence, so grading corrections is wrong in principle ("a paradigm
problem"). Three reasons it is premature:
1. **Three changes at once** (section 3). The oracle score never drops a takeover; `outcome_filter` does, and it removes
   about 97 % of a novice's corrections (section 6).
2. **The imitation loss** makes the quality arms copy the kept takeovers. For a novice those are few and noisy; the
   reference arms have no imitation loss at all.
3. **The counterfactual arm collapses too,** with a score known to be inverted. Shared ingredients (filter, imitation)
   explain both collapses more simply than "any score".

**A hint the other way:** the intermediate rises from 78 to 91 % with the oracle, and to 100 % with asks + oracle. Grading
may help where enough good corrections survive.

## 9. The novice test that decides

[../novice_ablation.md](../novice_ablation.md): novices only, the campaign's 3 operators, 2 seeds, on the code that ran
the campaign. Two reference arms are copied from it, so every new cell pairs.

| arm | score | filters | imitation | cells |
|---|---|---|---|---|
| ensemble extended | – | – | – | 6 copied |
| quality-oracle | oracle | default | 0.1 | 6 copied |
| oracle without filters | oracle | none | 0.1 | 6 new |
| oracle without filters and imitation | oracle | none | 0 | 6 new |
| filters only | none (uniform) | default | 0 | 6 new |
| imitation only | none (uniform) | none | 0.1 | 6 new |

Reading, fixed before the results (collapsed = below the midpoint of the two references):

| if | the cause is |
|---|---|
| filters only collapses, the oracle without filters recovers | the outcome filter |
| imitation only collapses, the oracle without imitation recovers | imitating novice corrections |
| both harmless, the oracle alone collapses | the oracle's replay priority: the log's conclusion stands |

A count that takes seconds comes first: `novice_ablation_report.py --count` reports what the campaign's filters actually
dropped. 24 new cells, about 1.5 days on the first machine.

## 10. Artifacts and how well it is checked

| what | where | checked |
|---|---|---|
| campaign results (section 5), probe (section 7) | the machine's log | **not checked:** no report, cell table or log of either campaign has come back |
| score, filters, buffers, imitation (sections 1–3) | the code in this repo; the same functions are in the machine's code of 31 Oct | read |
| filter proxy (section 6) | asking-rate campaign, `quality_audit/segments.csv` | computed here |
| report, per-cell results, per-segment scores | `runs/aqi_oracle_quality/{report, eval_runs, aqi_logs}` on the first machine | not received |

## 11. Q&A log

| question | answer |
|---|---|
| What exactly was the "quality oracle"? | A grade per takeover from the simulator's truth: how much the real trouble fell during it, minus 1 if it ended jammed, plus or minus 0.5 for the episode's outcome. |
| Did the oracle throw away bad corrections? | No. It only set priority and imitation weight. The `outcome_filter`, on by default, threw away every takeover of a failed episode. |
| Why would that hurt novices so much? | Almost all novice takeovers happen in failed episodes (97 % in the same setting), so the filter leaves a novice run with about 7 takeovers to learn from in its demonstration half. |
| Is the oracle then useless? | Not shown. With the filter on, it only ranked takeovers from successful episodes. Its own effect is what the novice test measures. |
| Did more demonstrations help? | No (36 → 27 %), but they were more of the novice's own, and the filter and imitation stayed on. |
| Why does the ICC jump to 0.93? | Experts and intermediates reach 100 % while novices fall to 36 %: the gap between tiers is almost all the variance. |
| Does this contradict the second machine? | No. There, discarding by a score without the outcome filter and without imitation kept novices at 94 %, on another platform. |
| What can the thesis say now? | That this package of score, filter and imitation collapses novices, and that which part does it is open (C12). |

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:C11 START -->
### Every run: Perfect quality score (oracle), with and without asking

*90 runs, 89 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Perfect quality score, with and without asking](figures/curves/C11-a.png)

*Perfect quality score, with and without asking (first machine, original platform; runs per line: operator decides 18, perfect score 18, asks 30 % 18, asks 30 % + perfect score 18, asks 30 % + critics' score 17). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.64 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active-q30, aqi-cf, aqi-oracle, logged, quality-oracle start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 10 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 10 per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| operator decides, keep everything (`logged`) | 18 | 79 % | 33 %–100 % | 94 % | 15 % | 55 % | 18 678 |
| perfect score (+ hard filters + imitation) (`quality-oracle`) | 18 | 73 % | 4 %–100 % | 73 % | 0 % | 38 % | 7 543 |
| asks 30 % (`active-q30`) | 18 | 83 % | 7 %–100 % | 83 % | 4 % | 28 % | 20 684 |
| asks 30 % + perfect score (`aqi-oracle`) | 18 | 79 % | 0 %–100 % | 78 % | 0 % | 28 % | 10 386 |
| asks 30 % + critics' score (`aqi-cf`) | 18 | 73 % | 0 %–100 % | 71 % | 0 % | 29 % | 10 412 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| perfect score (+ hard filters + imitation) vs operator decides, keep everything | 18 | 9 / 6 / 3 | -5.8 pp | 0.607 | 0.689 | -1.1 pp (dropped nov01 s0: -85.2 pp) | driven by one pair: without it the difference shrinks or reverses |
| perfect score (+ hard filters + imitation) vs operator decides, keep everything (experts and intermediates) | 12 | 7 / 2 / 3 | +8.3 pp | 0.180 | 0.250 | +5.1 pp (dropped int02 s0: +44.4 pp) | within noise: smaller than the seed-to-seed spread |
| asks 30 % vs operator decides, keep everything | 18 | 10 / 4 / 4 | +3.9 pp | 0.180 | 0.234 | +7.2 pp (dropped nov02 s1: -51.9 pp) | within noise: smaller than the seed-to-seed spread |
| asks 30 % + perfect score vs operator decides, keep everything | 18 | 10 / 4 / 4 | -0.2 pp | 0.180 | 0.552 | +4.8 pp (dropped nov00 s0: -85.2 pp) | no difference: under 3 pp on average |
| asks 30 % + perfect score vs asks 30 % | 18 | 7 / 4 / 7 | -4.1 pp | 0.549 | 0.915 | +0.9 pp (dropped nov00 s0: -88.9 pp) | driven by one pair: without it the difference shrinks or reverses |
| asks 30 % + perfect score vs asks 30 % (experts and intermediates) | 12 | 5 / 0 / 7 | +4.3 pp | 0.062 | 0.062 | +3.0 pp (dropped int00 s1: +18.5 pp) | suggestive, not significant |
| asks 30 % + critics' score vs asks 30 % | 17 | 5 / 5 / 7 | -13.9 pp | 1.000 | 0.285 | -9.0 pp (dropped nov01 s0: -92.6 pp) | not distinguishable |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| perfect score (+ hard filters + imitation) vs operator decides, keep everything | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/93, exp01 s1: 100/100, exp02 s0: 81/100, exp02 s1: 100/96, int00 s0: 100/100, int00 s1: 48/89, int01 s0: 100/70, int01 s1: 100/85, int02 s0: 100/56, int02 s1: 100/67, nov00 s0: 19/85, nov00 s1: 37/33, nov01 s0: 4/89, nov01 s1: 78/48, nov02 s0: 26/78, nov02 s1: 26/59 |
| perfect score (+ hard filters + imitation) vs operator decides, keep everything (experts and intermediates) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/93, exp01 s1: 100/100, exp02 s0: 81/100, exp02 s1: 100/96, int00 s0: 100/100, int00 s1: 48/89, int01 s0: 100/70, int01 s1: 100/85, int02 s0: 100/56, int02 s1: 100/67 |
| asks 30 % vs operator decides, keep everything | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/93, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/96, int00 s0: 100/100, int00 s1: 81/89, int01 s0: 93/70, int01 s1: 93/85, int02 s0: 93/56, int02 s1: 89/67, nov00 s0: 89/85, nov00 s1: 11/33, nov01 s0: 100/89, nov01 s1: 67/48, nov02 s0: 70/78, nov02 s1: 7/59 |
| asks 30 % + perfect score vs operator decides, keep everything | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/93, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/96, int00 s0: 100/100, int00 s1: 100/89, int01 s0: 100/70, int01 s1: 100/85, int02 s0: 100/56, int02 s1: 100/67, nov00 s0: 0/85, nov00 s1: 37/33, nov01 s0: 63/89, nov01 s1: 56/48, nov02 s0: 26/78, nov02 s1: 37/59 |
| asks 30 % + perfect score vs asks 30 % | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/81, int01 s0: 100/93, int01 s1: 100/93, int02 s0: 100/93, int02 s1: 100/89, nov00 s0: 0/89, nov00 s1: 37/11, nov01 s0: 63/100, nov01 s1: 56/67, nov02 s0: 26/70, nov02 s1: 37/7 |
| asks 30 % + perfect score vs asks 30 % (experts and intermediates) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/81, int01 s0: 100/93, int01 s1: 100/93, int02 s0: 100/93, int02 s1: 100/89 |
| asks 30 % + critics' score vs asks 30 % | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/81, int01 s0: 100/93, int01 s1: 100/93, int02 s0: 100/93, int02 s1: 100/89, nov00 s0: 0/89, nov00 s1: 0/11, nov01 s0: 7/100, nov01 s1: 41/67, nov02 s0: 0/70 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: 1 crashed.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| operator decides, keep everything (`logged`) | 18 | 15 | 32 498 | 23 048–39 876 | ≥ 32 233 | expert 28 414 (5/6), intermediate 30 837 (6/6), novice 33 637 (4/6) |
| perfect score (+ hard filters + imitation) (`quality-oracle`) | 18 | 8 | > 40 000 | 14 418–33 458 | ≥ 30 678 | expert 17 510 (6/6), intermediate > 40 000 (2/6), novice > 40 000 (0/6) |
| asks 30 % (`active-q30`) | 18 | 9 | > 39 635 | 21 482–39 270 | ≥ 35 405 | expert > 40 000 (0/6), intermediate 31 624 (5/6), novice 36 790 (4/6) |
| asks 30 % + perfect score (`aqi-oracle`) | 18 | 0 | > 40 000 | – | ≥ 40 000 | expert > 40 000 (0/6), intermediate > 40 000 (0/6), novice > 40 000 (0/6) |
| asks 30 % + critics' score (`aqi-cf`) | 17 | 2 | > 40 000 | 21 830–29 133 | ≥ 38 292 | expert > 40 000 (1/6), intermediate > 40 000 (1/6), novice > 40 000 (0/5) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| perfect score (+ hard filters + imitation) vs operator decides, keep everything | 18 | 8 / 8 / 2 | 10 / 3 | +1 555 | 1.000 | 0.744 | +149, p 1.000 (dropped int00 s1: +25 458) | not distinguishable |
| perfect score (+ hard filters + imitation) vs operator decides, keep everything (experts and intermediates) | 12 | 8 / 4 / 0 | 4 / 1 | +4 890 | 0.388 | 0.301 | +3 021, p 0.549 (dropped int00 s1: +25 458) | not distinguishable |
| asks 30 % vs operator decides, keep everything | 18 | 5 / 10 / 3 | 9 / 3 | −3 172 | 0.302 | 0.151 | −2 508, p 0.424 (dropped exp02 s1: −14 456) | not distinguishable |
| asks 30 % + perfect score vs operator decides, keep everything | 18 | 0 / 15 / 3 | 18 / 3 | −7 767 | < 0.001 | < 0.001 | −7 226, p < 0.001 (dropped int02 s1: −16 952) | consistent: holds pair by pair and without the most extreme pair |
| asks 30 % + perfect score vs asks 30 % | 18 | 0 / 9 / 9 | 18 / 9 | −4 595 | 0.004 | 0.004 | −3 776, p 0.008 (dropped int02 s1: −18 518) | consistent: holds pair by pair and without the most extreme pair |
| asks 30 % + perfect score vs asks 30 % (experts and intermediates) | 12 | 0 / 5 / 7 | 12 / 7 | −4 418 | 0.062 | 0.062 | −3 136, p 0.125 (dropped int02 s1: −18 518) | suggestive, not significant |
| asks 30 % + critics' score vs asks 30 % | 17 | 2 / 9 / 6 | 15 / 8 | −3 157 | 0.065 | 0.206 | −2 197, p 0.109 (dropped int02 s1: −18 518) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_exp00_s0` | expert | 0 | 100 % | 100 % | `0052799999` (10 000–18 255) | converged at 27 754 (mini-eval) | 27 754 | 27 755 | 63 % | 569 | 15 605 | 569 takeovers logged; 373 flagged by the filters but kept (this mode only logs them); by outcome_filter 261, safety_veto 112 |
| `logged_exp00_s1` | expert | 1 | 74 % | 100 % | `1000150299` (15 000–23 980) | budget reached, not converged | not converged (> 40 000) | 39 911 | 67 % | 839 | 25 226 | 839 takeovers logged; 695 flagged by the filters but kept (this mode only logs them); by outcome_filter 539, safety_veto 156 |
| `logged_exp01_s0` | expert | 0 | 93 % | 100 % | `0020473979` (10 000–18 872) | converged at 29 075 (mini-eval) | 29 075 | 29 076 | 64 % | 581 | 11 196 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 581 takeovers logged; 447 flagged by the filters but kept (this mode only logs them); by outcome_filter 324, safety_veto 123 |
| `logged_exp01_s1` | expert | 1 | 100 % | 100 % | `1010999999` (9 000–17 420) | converged at 25 996 (mini-eval) | 25 996 | 25 997 | 61 % | 525 | 8 528 | 525 takeovers logged; 349 flagged by the filters but kept (this mode only logs them); by outcome_filter 226, safety_veto 123 |
| `logged_exp02_s0` | expert | 0 | 100 % | 100 % | `0000866999` (13 000–21 220) | converged at 34 152 (mini-eval) | 34 152 | 34 153 | 64 % | 669 | 26 610 | 669 takeovers logged; 563 flagged by the filters but kept (this mode only logs them); by outcome_filter 370, safety_veto 193 |
| `logged_exp02_s1` | expert | 1 | 96 % | 100 % | `0011899889` (9 000–17 018) | converged at 25 544 (mini-eval) | 25 544 | 25 545 | 55 % | 462 | 16 919 | 462 takeovers logged; 333 flagged by the filters but kept (this mode only logs them); by outcome_filter 232, safety_veto 101 |
| `logged_int00_s0` | intermediate | 0 | 100 % | 100 % | `1039385999` (13 000–21 620) | converged at 35 461 (mini-eval) | 35 461 | 35 462 | 59 % | 445 | 13 551 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 445 takeovers logged; 357 flagged by the filters but kept (this mode only logs them); by outcome_filter 237, safety_veto 120 |
| `logged_int00_s1` | intermediate | 1 | 89 % | 100 % | `0324594969` (15 000–23 595) | converged at 39 876 (mini-eval) | 39 876 | 39 877 | 56 % | 483 | 27 706 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 483 takeovers logged; 445 flagged by the filters but kept (this mode only logs them); by outcome_filter 312, safety_veto 133 |
| `logged_int01_s0` | intermediate | 0 | 70 % | 100 % | `0101011289` (9 000–17 204) | converged at 26 213 (mini-eval) | 26 213 | 26 214 | 55 % | 325 | 18 224 | 325 takeovers logged; 288 flagged by the filters but kept (this mode only logs them); by outcome_filter 215, safety_veto 73 |
| `logged_int01_s1` | intermediate | 1 | 85 % | 89 % | `0000365878` (8 000–16 863) | converged at 25 423 (mini-eval) | 25 423 | 25 424 | 55 % | 319 | 16 317 | 319 takeovers logged; 285 flagged by the filters but kept (this mode only logs them); by outcome_filter 209, safety_veto 76 |
| `logged_int02_s0` | intermediate | 0 | 56 % | 100 % | `0001124519` (14 000–22 912) | converged at 38 352 (mini-eval) | 38 352 | 38 353 | 59 % | 487 | 23 782 | best window and last checkpoint differ by 44 pp; 487 takeovers logged; 461 flagged by the filters but kept (this mode only logs them); by outcome_filter 343, safety_veto 118 |
| `logged_int02_s1` | intermediate | 1 | 67 % | 78 % | `0000020387` (7 000–15 680) | converged at 23 048 (mini-eval) | 23 048 | 23 049 | 52 % | 264 | 19 132 | 264 takeovers logged; 259 flagged by the filters but kept (this mode only logs them); by outcome_filter 203, safety_veto 56 |
| `logged_nov00_s0` | novice | 0 | 85 % | 100 % | `0000083599` (12 000–20 250) | converged at 33 078 (mini-eval) | 33 078 | 33 079 | 44 % | 222 | 21 642 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 222 takeovers logged; 209 flagged by the filters but kept (this mode only logs them); by outcome_filter 175, safety_veto 34 |
| `logged_nov00_s1` | novice | 1 | 33 % | 100 % | `0300510009` (15 000–23 133) | budget reached, not converged | not converged (> 40 000) | 39 785 | 30 % | 199 | 31 153 | best window and last checkpoint differ by 67 pp; 199 takeovers logged; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 155, safety_veto 37 |
| `logged_nov01_s0` | novice | 0 | 89 % | 100 % | `0010050789` (11 000–19 850) | converged at 31 919 (mini-eval) | 31 919 | 31 920 | 48 % | 233 | 16 620 | 233 takeovers logged; 229 flagged by the filters but kept (this mode only logs them); by safety_veto 56, outcome_filter 173 |
| `logged_nov01_s1` | novice | 1 | 48 % | 56 % | `0000203175` (12 000–20 869) | converged at 34 196 (mini-eval) | 34 196 | 34 197 | 49 % | 263 | 13 818 | 263 takeovers logged; 261 flagged by the filters but kept (this mode only logs them); by outcome_filter 216, safety_veto 45 |
| `logged_nov02_s0` | novice | 0 | 78 % | 100 % | `0001212669` (11 000–19 276) | converged at 30 114 (mini-eval) | 30 114 | 30 115 | 52 % | 231 | 19 762 | 231 takeovers logged; 223 flagged by the filters but kept (this mode only logs them); by outcome_filter 178, safety_veto 45 |
| `logged_nov02_s1` | novice | 1 | 59 % | 67 % | `0001020376` (15 000–23 470) | budget reached, not converged | not converged (> 40 000) | 39 995 | 48 % | 289 | 33 195 | 289 takeovers logged; 284 flagged by the filters but kept (this mode only logs them); by outcome_filter 236, safety_veto 48 |
| `quality-oracle_exp00_s0` | expert | 0 | 100 % | 100 % | `0000548999` (4 000–12 750) | converged at 16 946 (mini-eval) | 16 946 | 16 947 | 30 % | 210 | 3 814 | 210 takeovers logged; 106 dropped; by outcome_filter 80, safety_veto 26 |
| `quality-oracle_exp00_s1` | expert | 1 | 100 % | 100 % | `0000087999` (3 000–11 938) | converged at 15 116 (mini-eval) | 15 116 | 15 117 | 32 % | 177 | 5 118 | 177 takeovers logged; 116 dropped; by outcome_filter 83, safety_veto 33 |
| `quality-oracle_exp01_s0` | expert | 0 | 100 % | 100 % | `0006949999` (4 000–12 040) | converged at 15 236 (mini-eval) | 15 236 | 15 237 | 28 % | 227 | 3 734 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 227 takeovers logged; 61 dropped; by outcome_filter 49, safety_veto 12 |
| `quality-oracle_exp01_s1` | expert | 1 | 100 % | 100 % | `0018877999` (6 000–14 053) | converged at 19 733 (mini-eval) | 19 733 | 19 734 | 32 % | 231 | 7 256 | 231 takeovers logged; 147 dropped; by outcome_filter 112, safety_veto 35 |
| `quality-oracle_exp02_s0` | expert | 0 | 81 % | 100 % | `0000982679` (5 000–13 442) | converged at 18 073 (mini-eval) | 18 073 | 18 074 | 35 % | 241 | 7 830 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 241 takeovers logged; 148 dropped; by outcome_filter 106, safety_veto 42 |
| `quality-oracle_exp02_s1` | expert | 1 | 100 % | 100 % | `0009909999` (5 000–13 890) | converged at 19 229 (mini-eval) | 19 229 | 19 230 | 31 % | 283 | 5 278 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 283 takeovers logged; 110 dropped; by outcome_filter 82, safety_veto 28 |
| `quality-oracle_int00_s0` | intermediate | 0 | 100 % | 100 % | `0905699999` (12 000–20 258) | converged at 33 458 (mini-eval) | 33 458 | 33 459 | 32 % | 297 | 10 355 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 297 takeovers logged; 199 dropped; by outcome_filter 154, safety_veto 45 |
| `quality-oracle_int00_s1` | intermediate | 1 | 48 % | 100 % | `0000017049` (3 000–11 619) | converged at 14 418 (mini-eval) | 14 418 | 14 419 | 34 % | 132 | 6 894 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 132 takeovers logged; 109 dropped; by outcome_filter 85, safety_veto 24 |
| `quality-oracle_int01_s0` | intermediate | 0 | 100 % | 100 % | `8999999999` (15 000–23 273) | budget reached, not converged | not converged (> 40 000) | 39 756 | 36 % | 394 | 616 | 394 takeovers logged; 222 dropped; by outcome_filter 177, safety_veto 45 |
| `quality-oracle_int01_s1` | intermediate | 1 | 100 % | 100 % | `9988999999` (15 000–23 380) | budget reached, not converged | not converged (> 40 000) | 39 728 | 39 % | 433 | 2 455 | 433 takeovers logged; 229 dropped; by outcome_filter 160, safety_veto 69 |
| `quality-oracle_int02_s0` | intermediate | 0 | 100 % | 100 % | `9999999999` (15 000–23 345) | budget reached, not converged | not converged (> 40 000) | 39 783 | 45 % | 442 | 9 715 | 442 takeovers logged; 331 dropped; by outcome_filter 246, safety_veto 85 |
| `quality-oracle_int02_s1` | intermediate | 1 | 100 % | 100 % | `8798999999` (15 000–23 330) | budget reached, not converged | not converged (> 40 000) | 39 871 | 40 % | 411 | 11 362 | 411 takeovers logged; 266 dropped; by outcome_filter 192, safety_veto 74 |
| `quality-oracle_nov00_s0` | novice | 0 | 19 % | 56 % | `0000002005` (15 000–23 343) | budget reached, not converged | not converged (> 40 000) | 39 734 | 46 % | 282 | 7 163 | best window and last checkpoint differ by 37 pp; 282 takeovers logged; 274 dropped; by outcome_filter 222, safety_veto 52 |
| `quality-oracle_nov00_s1` | novice | 1 | 37 % | 11 % | `5320001121` (15 000–23 338) | budget reached, not converged | not converged (> 40 000) | 39 713 | 47 % | 292 | 21 434 | 292 takeovers logged; 283 dropped; by outcome_filter 223, safety_veto 60 |
| `quality-oracle_nov01_s0` | novice | 0 | 4 % | 0 % | `0010000000` (15 000–23 344) | budget reached, not converged | not converged (> 40 000) | 39 815 | 45 % | 277 | 23 874 | 277 takeovers logged; 274 dropped; by safety_veto 40, outcome_filter 234 |
| `quality-oracle_nov01_s1` | novice | 1 | 78 % | 0 % | `6782002310` (15 000–23 290) | budget reached, not converged | not converged (> 40 000) | 39 832 | 40 % | 269 | 15 729 | best window and last checkpoint differ by 78 pp; falls back after learning (7 checkpoints at least 4 poses below the best so far); 269 takeovers logged; 258 dropped; by outcome_filter 223, safety_veto 35 |
| `quality-oracle_nov02_s0` | novice | 0 | 26 % | 33 % | `0000030223` (15 000–23 290) | budget reached, not converged | not converged (> 40 000) | 39 976 | 41 % | 280 | 17 634 | 280 takeovers logged; 272 dropped; by outcome_filter 233, safety_veto 39 |
| `quality-oracle_nov02_s1` | novice | 1 | 26 % | 22 % | `0211010232` (15 000–23 383) | budget reached, not converged | not converged (> 40 000) | 39 820 | 48 % | 300 | 18 029 | 300 takeovers logged; 298 dropped; by outcome_filter 260, safety_veto 38 |
| `active-q30_exp00_s0` | expert | 0 | 100 % | 100 % | `9999999999` (15 000–23 856) | budget reached, not converged | not converged (> 40 000) | 39 917 | 46 % | 1 020 | 17 888 | 1020 takeovers logged; 96 % requested; 406 flagged by the filters but kept (this mode only logs them); by outcome_filter 301, safety_veto 105 |
| `active-q30_exp00_s1` | expert | 1 | 100 % | 100 % | `9999999999` (16 000–24 028) | budget reached, not converged | not converged (> 40 000) | 39 989 | 45 % | 996 | 19 542 | 996 takeovers logged; 96 % requested; 406 flagged by the filters but kept (this mode only logs them); by outcome_filter 311, safety_veto 95 |
| `active-q30_exp01_s0` | expert | 0 | 100 % | 100 % | `0798999999` (15 000–23 823) | budget reached, not converged | not converged (> 40 000) | 39 977 | 43 % | 911 | 22 543 | 911 takeovers logged; 95 % requested; 495 flagged by the filters but kept (this mode only logs them); by outcome_filter 373, safety_veto 122 |
| `active-q30_exp01_s1` | expert | 1 | 100 % | 100 % | `9999999999` (16 000–24 222) | budget reached, not converged | not converged (> 40 000) | 39 995 | 47 % | 1 105 | 7 935 | 1105 takeovers logged; 97 % requested; 358 flagged by the filters but kept (this mode only logs them); by outcome_filter 211, safety_veto 147 |
| `active-q30_exp02_s0` | expert | 0 | 100 % | 100 % | `9998999999` (15 000–23 796) | budget reached, not converged | not converged (> 40 000) | 39 994 | 47 % | 972 | 19 392 | 972 takeovers logged; 98 % requested; 477 flagged by the filters but kept (this mode only logs them); by outcome_filter 350, safety_veto 127 |
| `active-q30_exp02_s1` | expert | 1 | 100 % | 100 % | `9999999999` (16 000–24 193) | budget reached, not converged | not converged (> 40 000) | 39 936 | 45 % | 986 | 17 610 | 986 takeovers logged; 92 % requested; 399 flagged by the filters but kept (this mode only logs them); by safety_veto 130, outcome_filter 269 |
| `active-q30_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000307999` (10 000–18 925) | converged at 30 304 (mini-eval) | 30 304 | 30 305 | 34 % | 383 | 21 597 | 383 takeovers logged; 91 % requested; 320 flagged by the filters but kept (this mode only logs them); by outcome_filter 244, safety_veto 76 |
| `active-q30_int00_s1` | intermediate | 1 | 81 % | 89 % | `0010459588` (11 000–19 945) | converged at 31 947 (mini-eval) | 31 947 | 31 948 | 32 % | 406 | 20 349 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 406 takeovers logged; 89 % requested; 341 flagged by the filters but kept (this mode only logs them); by outcome_filter 290, safety_veto 51 |
| `active-q30_int01_s0` | intermediate | 0 | 93 % | 100 % | `1003669889` (15 000–23 136) | budget reached, not converged | not converged (> 40 000) | 39 992 | 31 % | 479 | 23 173 | 479 takeovers logged; 91 % requested; 421 flagged by the filters but kept (this mode only logs them); by outcome_filter 367, safety_veto 54 |
| `active-q30_int01_s1` | intermediate | 1 | 93 % | 67 % | `0034687996` (11 000–19 431) | converged at 31 365 (mini-eval) | 31 365 | 31 366 | 32 % | 383 | 18 994 | 383 takeovers logged; 92 % requested; 307 flagged by the filters but kept (this mode only logs them); by outcome_filter 243, safety_veto 64 |
| `active-q30_int02_s0` | intermediate | 0 | 93 % | 89 % | `0000086988` (11 000–19 446) | converged at 31 884 (mini-eval) | 31 884 | 31 885 | 30 % | 364 | 23 919 | 364 takeovers logged; 87 % requested; 307 flagged by the filters but kept (this mode only logs them); by outcome_filter 256, safety_veto 51 |
| `active-q30_int02_s1` | intermediate | 1 | 89 % | 100 % | `0000007699` (7 000–15 023) | converged at 21 482 (mini-eval) | 21 482 | 21 483 | 34 % | 259 | 17 054 | 259 takeovers logged; 90 % requested; 223 flagged by the filters but kept (this mode only logs them); by outcome_filter 178, safety_veto 45 |
| `active-q30_nov00_s0` | novice | 0 | 89 % | 89 % | `0000129698` (11 000–19 923) | converged at 33 943 (mini-eval) | 33 943 | 33 944 | 7 % | 76 | 21 558 | 76 takeovers logged; 41 % requested; 74 flagged by the filters but kept (this mode only logs them); by outcome_filter 60, safety_veto 14 |
| `active-q30_nov00_s1` | novice | 1 | 11 % | 0 % | `0000020100` (14 000–22 660) | budget reached, not converged | not converged (> 40 000) | 39 886 | 9 % | 98 | 30 739 | 98 takeovers logged; 43 % requested; 98 flagged by the filters but kept (this mode only logs them); by outcome_filter 83, safety_veto 15 |
| `active-q30_nov01_s0` | novice | 0 | 100 % | 100 % | `0000006999` (12 000–20 039) | converged at 34 310 (mini-eval) | 34 310 | 34 311 | 6 % | 63 | 30 085 | 63 takeovers logged; 46 % requested; 60 flagged by the filters but kept (this mode only logs them); by outcome_filter 47, safety_veto 13 |
| `active-q30_nov01_s1` | novice | 1 | 67 % | 100 % | `2200022369` (14 000–22 504) | converged at 39 270 (mini-eval) | 39 270 | 39 271 | 7 % | 92 | 20 026 | best window and last checkpoint differ by 33 pp; 92 takeovers logged; 40 % requested; 86 flagged by the filters but kept (this mode only logs them); by outcome_filter 77, safety_veto 9 |
| `active-q30_nov02_s0` | novice | 0 | 70 % | 67 % | `0000002586` (7 000–15 135) | converged at 22 791 (mini-eval) | 22 791 | 22 792 | 9 % | 56 | 21 019 | 56 takeovers logged; 50 % requested; 56 flagged by the filters but kept (this mode only logs them); by outcome_filter 47, safety_veto 9 |
| `active-q30_nov02_s1` | novice | 1 | 7 % | 0 % | `0000000110` (14 000–22 779) | budget reached, not converged | not converged (> 40 000) | 39 723 | 6 % | 89 | 36 723 | 98 takeovers logged; 43 % requested; 98 flagged by the filters but kept (this mode only logs them); by outcome_filter 88, safety_veto 10 |
| `aqi-oracle_exp00_s0` | expert | 0 | 100 % | 100 % | `9999999999` (15 000–23 930) | budget reached, not converged | not converged (> 40 000) | 39 795 | 44 % | 1 121 | 4 541 | 1121 takeovers logged; 97 % requested; 227 dropped; by outcome_filter 191, safety_veto 36 |
| `aqi-oracle_exp00_s1` | expert | 1 | 100 % | 100 % | `9999999999` (16 000–24 207) | budget reached, not converged | not converged (> 40 000) | 39 987 | 45 % | 1 164 | 4 010 | 1164 takeovers logged; 97 % requested; 189 dropped; by safety_veto 51, outcome_filter 138 |
| `aqi-oracle_exp01_s0` | expert | 0 | 100 % | 100 % | `9999999999` (16 000–24 023) | budget reached, not converged | not converged (> 40 000) | 39 879 | 45 % | 1 178 | 5 200 | 1178 takeovers logged; 98 % requested; 214 dropped; by outcome_filter 177, safety_veto 37 |
| `aqi-oracle_exp01_s1` | expert | 1 | 100 % | 100 % | `9999999999` (16 000–24 059) | budget reached, not converged | not converged (> 40 000) | 39 711 | 43 % | 1 101 | 6 568 | 1101 takeovers logged; 98 % requested; 246 dropped; by outcome_filter 205, safety_veto 41 |
| `aqi-oracle_exp02_s0` | expert | 0 | 100 % | 100 % | `9999999999` (15 000–23 995) | budget reached, not converged | not converged (> 40 000) | 39 893 | 45 % | 1 191 | 3 640 | 1191 takeovers logged; 97 % requested; 176 dropped; by outcome_filter 143, safety_veto 33 |
| `aqi-oracle_exp02_s1` | expert | 1 | 100 % | 100 % | `9999999999` (15 000–23 938) | budget reached, not converged | not converged (> 40 000) | 39 905 | 46 % | 1 172 | 4 587 | 1172 takeovers logged; 98 % requested; 214 dropped; by outcome_filter 160, safety_veto 54 |
| `aqi-oracle_int00_s0` | intermediate | 0 | 100 % | 100 % | `8999999999` (15 000–23 327) | budget reached, not converged | not converged (> 40 000) | 39 994 | 31 % | 491 | 9 860 | 491 takeovers logged; 87 % requested; 255 dropped; by outcome_filter 207, safety_veto 48 |
| `aqi-oracle_int00_s1` | intermediate | 1 | 100 % | 100 % | `3999999999` (15 000–23 400) | budget reached, not converged | not converged (> 40 000) | 40 000 | 32 % | 480 | 17 000 | 480 takeovers logged; 89 % requested; 294 dropped; by outcome_filter 248, safety_veto 46 |
| `aqi-oracle_int01_s0` | intermediate | 0 | 100 % | 100 % | `9999999999` (15 000–23 340) | budget reached, not converged | not converged (> 40 000) | 39 950 | 32 % | 509 | 4 606 | 509 takeovers logged; 91 % requested; 256 dropped; by outcome_filter 206, safety_veto 50 |
| `aqi-oracle_int01_s1` | intermediate | 1 | 100 % | 89 % | `8999999998` (15 000–23 481) | budget reached, not converged | not converged (> 40 000) | 39 973 | 31 % | 514 | 11 827 | 514 takeovers logged; 91 % requested; 244 dropped; by outcome_filter 212, safety_veto 32 |
| `aqi-oracle_int02_s0` | intermediate | 0 | 100 % | 89 % | `8888899998` (15 000–23 202) | budget reached, not converged | not converged (> 40 000) | 39 970 | 28 % | 390 | 10 913 | 390 takeovers logged; 86 % requested; 237 dropped; by outcome_filter 204, safety_veto 33 |
| `aqi-oracle_int02_s1` | intermediate | 1 | 100 % | 100 % | `8899999999` (15 000–23 403) | budget reached, not converged | not converged (> 40 000) | 39 956 | 30 % | 444 | 9 060 | 444 takeovers logged; 89 % requested; 264 dropped; by safety_veto 54, outcome_filter 210 |
| `aqi-oracle_nov00_s0` | novice | 0 | 0 % | 0 % | `0000000000` (14 000–22 697) | budget reached, not converged | not converged (> 40 000) | 39 986 | 9 % | 92 | 18 054 | never solved a ruler pose; 92 takeovers logged; 40 % requested; 91 dropped; by outcome_filter 81, safety_veto 10 |
| `aqi-oracle_nov00_s1` | novice | 1 | 37 % | 44 % | `6400000024` (14 000–22 869) | budget reached, not converged | not converged (> 40 000) | 39 791 | 9 % | 97 | 17 526 | falls back after learning (7 checkpoints at least 4 poses below the best so far); 97 takeovers logged; 37 % requested; 94 dropped; by outcome_filter 82, safety_veto 12 |
| `aqi-oracle_nov01_s0` | novice | 0 | 63 % | 44 % | `2420505574` (14 000–22 580) | budget reached, not converged | not converged (> 40 000) | 39 945 | 6 % | 82 | 14 373 | 82 takeovers logged; 44 % requested; 76 dropped; by outcome_filter 71, safety_veto 5 |
| `aqi-oracle_nov01_s1` | novice | 1 | 56 % | 78 % | `0000001177` (14 000–22 659) | budget reached, not converged | not converged (> 40 000) | 39 809 | 8 % | 93 | 27 192 | 93 takeovers logged; 44 % requested; 93 dropped; by outcome_filter 74, safety_veto 19 |
| `aqi-oracle_nov02_s0` | novice | 0 | 26 % | 56 % | `0011000115` (14 000–22 568) | budget reached, not converged | not converged (> 40 000) | 39 863 | 7 % | 107 | 18 032 | 107 takeovers logged; 55 % requested; 107 dropped; by outcome_filter 83, safety_veto 24 |
| `aqi-oracle_nov02_s1` | novice | 1 | 37 % | 0 % | `2170000000` (14 000–22 700) | budget reached, not converged | not converged (> 40 000) | 39 753 | 7 % | 85 | 18 681 | best window and last checkpoint differ by 37 pp; falls back after learning (7 checkpoints at least 4 poses below the best so far); 85 takeovers logged; 53 % requested; 82 dropped; by outcome_filter 72, safety_veto 10 |
| `aqi-cf_exp00_s0` | expert | 0 | 100 % | 100 % | `9999999999` (15 000–23 710) | budget reached, not converged | not converged (> 40 000) | 39 985 | 46 % | 1 023 | 4 385 | 1023 takeovers logged; 98 % requested; 295 dropped; by outcome_filter 228, safety_veto 67 |
| `aqi-cf_exp00_s1` | expert | 1 | 100 % | 100 % | `9999999999` (15 000–23 934) | budget reached, not converged | not converged (> 40 000) | 39 823 | 47 % | 1 073 | 5 746 | 1073 takeovers logged; 98 % requested; 220 dropped; by outcome_filter 174, safety_veto 46 |
| `aqi-cf_exp01_s0` | expert | 0 | 100 % | 100 % | `0999999999` (7 000–15 385) | converged at 21 830 (mini-eval) | 21 830 | 21 831 | 47 % | 620 | 5 982 | 620 takeovers logged; 98 % requested; 108 dropped; by outcome_filter 87, safety_veto 21 |
| `aqi-cf_exp01_s1` | expert | 1 | 100 % | 100 % | `9999999999` (15 000–23 918) | budget reached, not converged | not converged (> 40 000) | 39 752 | 46 % | 1 128 | 8 540 | 1128 takeovers logged; 98 % requested; 244 dropped; by safety_veto 44, outcome_filter 200 |
| `aqi-cf_exp02_s0` | expert | 0 | 100 % | 100 % | `9999999999` (15 000–23 870) | budget reached, not converged | not converged (> 40 000) | 39 975 | 46 % | 1 108 | 7 033 | 1108 takeovers logged; 98 % requested; 254 dropped; by outcome_filter 185, safety_veto 69 |
| `aqi-cf_exp02_s1` | expert | 1 | 100 % | 100 % | `9999999999` (15 000–23 973) | budget reached, not converged | not converged (> 40 000) | 39 952 | 45 % | 1 078 | 5 851 | 1078 takeovers logged; 97 % requested; 168 dropped; by outcome_filter 118, safety_veto 50 |
| `aqi-cf_int00_s0` | intermediate | 0 | 100 % | 100 % | `9999998999` (15 000–23 242) | budget reached, not converged | not converged (> 40 000) | 39 912 | 32 % | 520 | 9 827 | 520 takeovers logged; 90 % requested; 225 dropped; by outcome_filter 176, safety_veto 49 |
| `aqi-cf_int00_s1` | intermediate | 1 | 100 % | 100 % | `9999799989` (15 000–23 310) | budget reached, not converged | not converged (> 40 000) | 39 993 | 31 % | 470 | 13 315 | 470 takeovers logged; 92 % requested; 232 dropped; by outcome_filter 200, safety_veto 32 |
| `aqi-cf_int01_s0` | intermediate | 0 | 100 % | 100 % | `9999999999` (10 000–18 300) | converged at 29 133 (mini-eval) | 29 133 | 29 134 | 32 % | 377 | 10 998 | 377 takeovers logged; 89 % requested; 202 dropped; by outcome_filter 173, safety_veto 29 |
| `aqi-cf_int01_s1` | intermediate | 1 | 100 % | 100 % | `9899989999` (15 000–23 350) | budget reached, not converged | not converged (> 40 000) | 39 888 | 32 % | 483 | 11 767 | 483 takeovers logged; 94 % requested; 228 dropped; by outcome_filter 184, safety_veto 44 |
| `aqi-cf_int02_s0` | intermediate | 0 | 100 % | 100 % | `9899988979` (14 000–22 995) | budget reached, not converged | not converged (> 40 000) | 39 981 | 28 % | 443 | 12 292 | 443 takeovers logged; 88 % requested; 301 dropped; by outcome_filter 267, safety_veto 34 |
| `aqi-cf_int02_s1` | intermediate | 1 | 100 % | 100 % | `9999799999` (15 000–23 280) | budget reached, not converged | not converged (> 40 000) | 39 886 | 29 % | 462 | 12 413 | 462 takeovers logged; 85 % requested; 236 dropped; by outcome_filter 201, safety_veto 35 |
| `aqi-cf_nov00_s0` | novice | 0 | 0 % | 0 % | `0000000000` (14 000–22 530) | budget reached, not converged | not converged (> 40 000) | 39 899 | 7 % | 94 | – | never solved a ruler pose; no success without help in training; 94 takeovers logged; 39 % requested; 93 dropped; by outcome_filter 86, safety_veto 7 |
| `aqi-cf_nov00_s1` | novice | 1 | 0 % | 0 % | `0000000000` (14 000–22 614) | budget reached, not converged | not converged (> 40 000) | 39 712 | 7 % | 87 | 7 038 | never solved a ruler pose; 87 takeovers logged; 22 % requested; 85 dropped; by outcome_filter 80, safety_veto 5 |
| `aqi-cf_nov01_s0` | novice | 0 | 7 % | 11 % | `0000100011` (14 000–22 520) | budget reached, not converged | not converged (> 40 000) | 39 839 | 6 % | 89 | 38 339 | 89 takeovers logged; 27 % requested; 86 dropped; by outcome_filter 77, safety_veto 9 |
| `aqi-cf_nov01_s1` | novice | 1 | 41 % | 0 % | `0171350000` (14 000–22 700) | budget reached, not converged | not converged (> 40 000) | 39 872 | 8 % | 92 | 24 352 | best window and last checkpoint differ by 41 pp; falls back after learning (6 checkpoints at least 4 poses below the best so far); 92 takeovers logged; 39 % requested; 90 dropped; by outcome_filter 81, safety_veto 9 |
| `aqi-cf_nov02_s0` | novice | 0 | 0 % | 0 % | `0000000000` (14 000–22 525) | budget reached, not converged | not converged (> 40 000) | 39 959 | 7 % | 87 | 17 626 | never solved a ruler pose; 87 takeovers logged; 30 % requested; 83 dropped; by outcome_filter 77, safety_veto 6 |
| `aqi-cf_nov02_s1` | novice | 1 | – | – | – | crashed, no result | – (crashed) | – | – | – | – | crashed (zero-norm quaternion), no ruler result |

<!-- RUNS:C11 END -->

<!-- RUNS:C11p START -->
### Every run: Novices with 20 demonstrations

*18 runs, 18 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Novices with 20 demonstrations](figures/curves/C11p.png)

*Novices with 20 demonstrations (first machine, original platform; 6 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.66 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active-q30, aqi-oracle, logged start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 10 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 10 per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| operator decides, keep everything (`logged`) | 6 | 60 % | 22 %–89 % | 91 % | 44 % | 42 % | 15 272 |
| asks 30 % (`active-q30`) | 6 | 64 % | 30 %–100 % | 67 % | 33 % | 9 % | 18 338 |
| asks 30 % + perfect score (`aqi-oracle`) | 6 | 27 % | 0 %–78 % | 20 % | 26 % | 8 % | 14 865 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| asks 30 % vs operator decides, keep everything | 6 | 3 / 2 / 1 | +3.7 pp | 1.000 | 1.000 | -11.1 pp (dropped nov01 s1: +77.8 pp) | driven by one pair: without it the difference shrinks or reverses |
| asks 30 % + perfect score vs operator decides, keep everything | 6 | 1 / 5 / 0 | -33.3 pp | 0.219 | 0.156 | -27.4 pp (dropped nov00 s1: -63.0 pp) | within noise: smaller than the seed-to-seed spread |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| asks 30 % vs operator decides, keep everything | nov00 s0: 67/41, nov00 s1: 30/89, nov01 s0: 81/67, nov01 s1: 100/22, nov02 s0: 70/70, nov02 s1: 37/74 |
| asks 30 % + perfect score vs operator decides, keep everything | nov00 s0: 0/41, nov00 s1: 26/89, nov01 s0: 7/67, nov01 s1: 78/22, nov02 s0: 37/70, nov02 s1: 15/74 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| operator decides, keep everything (`logged`) | 6 | 6 | 22 762 | 19 547–29 123 | 23 672 | novice 22 762 (6/6) |
| asks 30 % (`active-q30`) | 6 | 5 | 25 495 | 14 379–34 297 | ≥ 27 200 | novice 25 495 (5/6) |
| asks 30 % + perfect score (`aqi-oracle`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| asks 30 % vs operator decides, keep everything | 6 | 2 / 3 / 1 | 1 / 0 | −3 528 | 1.000 | 0.625 | −144, p 1.000 (dropped nov02 s1: −20 453) | not distinguishable |
| asks 30 % + perfect score vs operator decides, keep everything | 6 | 0 / 6 / 0 | 6 / 0 | −16 328 | 0.031 | 0.031 | −15 503, p 0.062 (dropped nov02 s1: −20 453) | consistent: holds pair by pair and without the most extreme pair |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_nov00_s0` | novice | 0 | 41 % | 100 % | `0000000029` (6 000–14 869) | converged at 21 740 (mini-eval) | 21 740 | 21 741 | 39 % | 137 | 5 822 | best window and last checkpoint differ by 59 pp; 137 takeovers logged; 132 flagged by the filters but kept (this mode only logs them); by outcome_filter 116, safety_veto 16 |
| `logged_nov00_s1` | novice | 1 | 89 % | 100 % | `0000035879` (7 000–15 844) | converged at 23 783 (mini-eval) | 23 783 | 23 784 | 44 % | 157 | 15 571 | 157 takeovers logged; 147 flagged by the filters but kept (this mode only logs them); by outcome_filter 117, safety_veto 30 |
| `logged_nov01_s0` | novice | 0 | 67 % | 100 % | `0001012549` (10 000–18 255) | converged at 29 123 (mini-eval) | 29 123 | 29 124 | 42 % | 194 | 21 373 | best window and last checkpoint differ by 33 pp; 194 takeovers logged; 182 flagged by the filters but kept (this mode only logs them); by safety_veto 39, outcome_filter 143 |
| `logged_nov01_s1` | novice | 1 | 22 % | 67 % | `0000300006` (9 000–17 846) | converged at 28 159 (mini-eval) | 28 159 | 28 160 | 45 % | 202 | 11 160 | best window and last checkpoint differ by 44 pp; 202 takeovers logged; 198 flagged by the filters but kept (this mode only logs them); by outcome_filter 164, safety_veto 34 |
| `logged_nov02_s0` | novice | 0 | 70 % | 89 % | `0010000298` (5 000–13 937) | converged at 19 678 (mini-eval) | 19 678 | 19 679 | 39 % | 121 | 14 973 | 121 takeovers logged; 113 flagged by the filters but kept (this mode only logs them); by outcome_filter 97, safety_veto 16 |
| `logged_nov02_s1` | novice | 1 | 74 % | 89 % | `0000006398` (6 000–14 029) | converged at 19 547 (mini-eval) | 19 547 | 19 548 | 45 % | 134 | 15 711 | 134 takeovers logged; 126 flagged by the filters but kept (this mode only logs them); by outcome_filter 99, safety_veto 27 |
| `active-q30_nov00_s0` | novice | 0 | 67 % | 100 % | `0000000189` (3 000–11 288) | converged at 14 379 (mini-eval) | 14 379 | 14 380 | 7 % | 32 | 8 665 | best window and last checkpoint differ by 33 pp; 32 takeovers logged; 38 % requested; 30 flagged by the filters but kept (this mode only logs them); by outcome_filter 28, safety_veto 2 |
| `active-q30_nov00_s1` | novice | 1 | 30 % | 78 % | `0000002107` (7 000–15 656) | converged at 23 768 (mini-eval) | 23 768 | 23 769 | 12 % | 80 | 17 145 | best window and last checkpoint differ by 48 pp; 80 takeovers logged; 44 % requested; 78 flagged by the filters but kept (this mode only logs them); by outcome_filter 67, safety_veto 11 |
| `active-q30_nov01_s0` | novice | 0 | 81 % | 44 % | `0000000994` (12 000–20 121) | converged at 34 297 (mini-eval) | 34 297 | 34 298 | 8 % | 78 | 29 424 | best window and last checkpoint differ by 37 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 78 takeovers logged; 42 % requested; 76 flagged by the filters but kept (this mode only logs them); by outcome_filter 60, safety_veto 16 |
| `active-q30_nov01_s1` | novice | 1 | 100 % | 100 % | `0000061999` (9 000–17 166) | converged at 27 222 (mini-eval) | 27 222 | 27 223 | 9 % | 66 | 21 031 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 66 takeovers logged; 44 % requested; 62 flagged by the filters but kept (this mode only logs them); by outcome_filter 50, safety_veto 12 |
| `active-q30_nov02_s0` | novice | 0 | 70 % | 78 % | `0000000667` (7 000–15 454) | converged at 23 535 (mini-eval) | 23 535 | 23 536 | 8 % | 54 | 5 539 | 54 takeovers logged; 56 % requested; 50 flagged by the filters but kept (this mode only logs them); by outcome_filter 46, safety_veto 4 |
| `active-q30_nov02_s1` | novice | 1 | 37 % | 0 % | `0109000100` (14 000–22 519) | budget reached, not converged | not converged (> 40 000) | 39 723 | 8 % | 103 | 19 532 | best window and last checkpoint differ by 37 pp; falls back after learning (6 checkpoints at least 4 poses below the best so far); 103 takeovers logged; 54 % requested; 102 flagged by the filters but kept (this mode only logs them); by outcome_filter 83, safety_veto 19 |
| `aqi-oracle_nov00_s0` | novice | 0 | 0 % | 0 % | `0000000000` (14 000–22 574) | budget reached, not converged | not converged (> 40 000) | 39 775 | 8 % | 103 | 8 435 | never solved a ruler pose; 103 takeovers logged; 33 % requested; 102 dropped; by outcome_filter 94, safety_veto 8 |
| `aqi-oracle_nov00_s1` | novice | 1 | 26 % | 0 % | `3220000000` (14 000–22 694) | budget reached, not converged | not converged (> 40 000) | 39 910 | 9 % | 103 | 15 047 | 103 takeovers logged; 43 % requested; 102 dropped; by outcome_filter 90, safety_veto 12 |
| `aqi-oracle_nov01_s0` | novice | 0 | 7 % | 0 % | `1001100000` (14 000–22 537) | budget reached, not converged | not converged (> 40 000) | 39 726 | 7 % | 77 | 15 193 | 77 takeovers logged; 38 % requested; 71 dropped; by outcome_filter 64, safety_veto 7 |
| `aqi-oracle_nov01_s1` | novice | 1 | 78 % | 100 % | `0000074579` (14 000–22 630) | budget reached, not converged | not converged (> 40 000) | 39 942 | 7 % | 81 | 14 684 | 81 takeovers logged; 35 % requested; 78 dropped; by outcome_filter 63, safety_veto 15 |
| `aqi-oracle_nov02_s0` | novice | 0 | 37 % | 22 % | `0123342202` (14 000–22 520) | budget reached, not converged | not converged (> 40 000) | 39 984 | 8 % | 93 | 7 692 | 93 takeovers logged; 55 % requested; 92 dropped; by outcome_filter 78, safety_veto 14 |
| `aqi-oracle_nov02_s1` | novice | 1 | 15 % | 0 % | `0211000010` (14 000–22 647) | budget reached, not converged | not converged (> 40 000) | 39 949 | 8 % | 95 | 18 873 | 95 takeovers logged; 42 % requested; 92 dropped; by outcome_filter 78, safety_veto 14 |

<!-- RUNS:C11p END -->
