# AQI active + quality campaigns — synthesis & interpretation

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Asking: validity of the critics' disagreement:** 9 runs, all with a result. Ruler by tier: expert 99 %, intermediate 89 %, novice 56 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 8 of 9 valid runs converged; median by tier: expert 35 225, intermediate 32 894, novice 24 878. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Asking: first experiment (fixed threshold):** 72 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: random requests vs operator decides (fixed ensemble) (-22.0 pp, 2/13/3). Driven by a single pair (shrinks or reverses without it): robot asks vs operator decides (fixed ensemble) (-7.4 pp, 5/8/5). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 40 of 72 valid runs converged; robot asks vs operator decides (fixed ensemble) later in 14 of 18 pairs (p 0.031); robot asks, louder trigger vs operator decides (fixed ensemble) later in 15 of 18 pairs (p < 0.001); 2 of 4 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 22 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Asking: rate sweep:** 108 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: asks 55 % vs operator decides (fixed ensemble) (+13.2 pp, 13/3/2); asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) (+19.1 pp, 9/1/2); asks 55 % vs HIL-SERL (experts and intermediates) (+13.3 pp, 8/1/3). Driven by a single pair (shrinks or reverses without it): asks 10 % vs operator decides (fixed ensemble) (-4.1 pp, 9/7/2); asks 55 % vs HIL-SERL (+8.0 pp, 10/4/4); asks 30 % vs random, as asks 30 % (+4.9 pp, 10/5/3). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 69 of 108 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 35 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Perfect quality score (oracle), with and without asking:** 90 runs, 1 without a result (1 crashed, no result). Driven by a single pair (shrinks or reverses without it): perfect score (+ hard filters + imitation) vs operator decides, keep everything (-5.8 pp, 9/6/3); asks 30 % + perfect score vs asks 30 % (-4.1 pp, 7/4/7). The other 5 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 34 of 89 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 15 of 18 pairs (p < 0.001); asks 30 % + perfect score vs asks 30 % later in 9 of 18 pairs (p 0.004); 5 of 7 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novices with 20 demonstrations:** 18 runs, all with a result. Driven by a single pair (shrinks or reverses without it): asks 30 % vs operator decides, keep everything (+3.7 pp, 3/2/1). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 11 of 18 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 6 of 6 pairs (p 0.031); 1 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

**Master analysis of every campaign run in this experimental arc** (Oct 2026):
the active-query trigger (campaign A), the quality-gate oracle ceiling
(campaign C), and the demo mechanism probe. It ties the detailed per-campaign
logs together into one interpretation and the thesis-level conclusions.

Detailed companions (read for full tables, per-cell data, caveats):
- [active_ratematch_results_and_qa_log.md](active_ratematch_results_and_qa_log.md) — campaign A
- [aqi_oracle_quality_results_and_qa_log.md](aqi_oracle_quality_results_and_qa_log.md) — campaign C + the demo probe (§8)

All on the same base: RQ4 fixed ensemble (K=8 critics, M=1 subsample, per-member
targets, 5000-step demo warm start, LR 1.5e-4), cuboid peg, synthetic operators
at 3 skill tiers (3 operators/tier × 2 seeds), autonomous success on a frozen
9-pose ruler, `signal` handback.

> **Note added 2026-10-31.** The quality arms below changed three things at once: the oracle score, the default hard
> filters (`outcome_filter` drops every takeover from a failed episode, whatever the oracle says) and a BC loss of 0.1.
> So "a perfect score amplifies dependence" is not yet established. See [../novice_ablation.md](../novice_ablation.md)
> for the test that separates them.
>
> **Update 2026-11-14: the novice test ran** (first machine, 4–5 Nov). The imitation loss collapses the novice (13 % alone, 8 % with the score and no filters); the score used only as replay priority does no harm (67.9 against 65.4 %). So the claim is withdrawn: grading did not amplify dependence, imitating novice corrections did. See [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md).

---

## 0. Executive summary

AQI has two components: **when to ask** the operator for help (the active σ_Q
trigger) and **which corrections to keep** (the quality gate). This arc tested
each at the ceiling.

- **Timing helps (campaign A).** σ_Q-timed help at a moderate rate (`active-q55`)
  reaches the best autonomous success (87.4%) at **lower** human cost than the
  engineered monitor (42% vs 54%), is operator-independent (ICC 0.01), and lifts
  the weak tiers — a **significant** win over `logged` (+13.2 pp, p=0.021). But
  σ_Q's *timing* is only **suggestively** better than random at matched rate
  (+4.9 pp, p=0.30): most of the gain is efficient *volume*, not smart *timing*.
- **Quality hurts (campaign C).** A **perfect simulator-oracle** quality score
  does NOT reduce operator-dependence — it **dramatically amplifies** it (ICC
  0.18 → 0.93) by **collapsing the novice tier** (65% → 9–36%). It keeps good
  operators' corrections (expert/intermediate → 100%) and correctly discards bad
  novice ones, starving the novice policy. Because the **oracle** proves this,
  it is a *paradigm* problem, not a broken-score problem.
- **The harm is robust (demo probe).** Tripling the novice's demos (6→20) does
  **not** rescue the quality-collapsed novice (stays ~27–36% vs `logged` ~60%).
  So the quality-induced dependence is not a demo-quantity artifact.

**Headline conclusion:** use the **active trigger** (timing); **drop the quality
gate** (filtering). `aqi` (timing + quality) is dominated by `active` (timing
alone). The two AQI objectives *conflict* — see §4.

---

## 1. Campaign A — the active trigger (108 cells)

**Question:** at a *matched* intervention budget, does timing help by the
policy's own uncertainty σ_Q beat the hand-engineered monitor, and dominate the
success-vs-cost frontier? (Fixes the volume confound of the earlier
`active_effect` run.) The `query_target_rate` quantile sets the request rate
explicitly; `active-q10/q30/q55` sweep it. A calibration probe fixed
`cooldown=5` so the rates separate (see A doc §3).

| arm | timing | interv. rate | autonomous SR | ICC |
|---|---|---|---|---|
| `hilserl` | none | 0% | 79.4% | **0.662** |
| `active-q10` | σ_Q | 16% | 70.2% | 0.000 |
| `random-q30` | random | 26% | 76.3% | 0.000 |
| `active-q30` | σ_Q | 28% | 81.3% | 0.421 |
| **`active-q55`** | σ_Q | 42% | **87.4%** | 0.010 |
| `logged` | engineered | 54% | 74.3% | 0.000 |

Per-tier (expert / intermediate / novice): `active-q55` 93 / **95** / 74 vs
`logged` 86 / 64 / 73 — it **lifts** the middle without dropping the top.

**Findings:**
1. **`active` > `logged` (well supported).** `active-q55` dominates the frontier:
   best SR at lower cost, paired +13.2 pp, **p=0.021**. The active arms sit
   above-and-left of the `logged` point.
2. **Timing beats chance — only suggestive.** `active-q30` vs rate-matched
   `random-q30`: +4.9 pp, **p=0.302** (not significant). Consistent with the
   `active_validity` audit (σ_Q AUROC ≈ 0.5 vs ground-truth trouble). Most of the
   win is efficient *budget*, not *timing*.
3. **Beats the no-trigger baseline — on dependence, not SR.** No arm beats plain
   `hilserl` on SR (it is a strong 79.4%), but `hilserl` is operator-**dependent**
   (ICC 0.662, because demos are per-operator); any online help washes that to
   ICC ≈ 0.

## 2. Campaign C — the quality gate at the oracle ceiling (90 cells)

**Question:** does *selecting which corrections to keep* — with a **perfect
simulator-oracle** score (not the known-broken counterfactual) — reduce
operator-dependence on top of σ_Q timing? This isolates the quality *paradigm*
from the quality *score*.

| arm | timing | quality | SR | ICC | expert / inter / **novice** |
|---|---|---|---|---|---|
| `logged` | engineered | — | 79.0% | **0.18** | 94 / 78 / **65** |
| `active-q30` | σ_Q | — | 82.9% | **0.23** | 100 / 91 / **57** |
| `quality-oracle` | engineered | oracle | 73.3% | **0.63** | 97 / 91 / **32** |
| `aqi-oracle` | σ_Q | oracle | 78.8% | **0.93** | 100 / 100 / **36** |
| `aqi-cf` | σ_Q | counterfactual | 73.4% | **0.97** | 100 / 100 / **10** |

**Findings (a decisive NEGATIVE, verified real — collapsed novice cells trained
130+ episodes, not the 2026-08 OOM artifact):**
1. **Quality AMPLIFIES operator-dependence** (ICC 0.18 → 0.63 / 0.93 / 0.97). It
   lifts expert/intermediate to the ceiling (100/100) and **collapses the
   novice** (65 → 9–36%) → the tier gap, and ICC, explode.
2. **Mechanism = the quality gate starves the weak operator.** The oracle (and
   the outcome filter) correctly give q_int=0 to corrections from failed
   episodes. Novices fail most episodes, so their corrections are (correctly)
   discarded → the novice policy loses its learning signal. `logged` uses the
   novice's mediocre corrections and reaches 65%. **Filtering bad help is worse
   than using it.**
3. **It is the paradigm, not the score.** The **oracle** — the best possible
   score — makes dependence worst. So this is not fixable by a better score; it
   deepens the RQ2–RQ4 finding ("score is anti-predictive, AUROC 0.175") to
   "**even a perfect score makes dependence worse**."
4. **Oracle vs broken score:** `aqi-oracle` (novice 36%, ICC 0.93) beats `aqi-cf`
   (10%, 0.97) — the oracle *is* the better score, as hypothesized — but **both
   collapse the novice.** "Oracle beats counterfactual" holds; "quality helps"
   fails even at the ceiling.

## 3. The demo mechanism probe (18 cells)

Is the novice collapse demo-**starvation** (fixable with more data) or quality
doing **active harm**? Rerun the novice tier at **20 demos** (vs C's 6), same
roster, paired per operator×seed.

| arm | novice @ 6 demos | novice @ 20 demos | Δ |
|---|---|---|---|
| `logged` | 65.4% | 60.5% | −4.9 |
| `active-q30` | 57.4% | 64.2% | +6.8 |
| `aqi-oracle` | 36.4% | 27.2% | **−9.3** |

**More demos do not rescue the quality-collapsed novice** — it stays ~27–36%,
the quality gap persists (29 → 33 pp). So C's result is **robust to demo
quantity**, not a starvation artifact; the interpretation tilts toward quality
being **actively harmful** to weak operators. (Caveat: this adds the novice's own
mediocre demos — 20 barely moved `logged` either — so it refutes "fixable by more
of the operator's own demos," not "by any high-quality signal.")

## 4. Cross-campaign synthesis — why timing helps and quality hurts

The two AQI objectives pull in **opposite directions** on operator-dependence:

| | **Active trigger (timing)** | **Quality gate (filtering)** |
|---|---|---|
| what it does | asks for help when the policy is uncertain | keeps good corrections, drops bad ones |
| effect on the weak operator | gets the *same* kind of (modest) help, just less of it | its help is *filtered out* → policy starves |
| effect on dependence | **reduces** it (everyone converges to a similar band; A: ICC→0) | **amplifies** it (good operators → ceiling, weak → collapse; C: ICC→0.93) |
| at the ceiling | σ_Q timing ≈ chance (A: p=0.30) — the *rate* matters, not the picking | oracle is worst (C) — perfect picking maximally amplifies skill |

The deep reason: **operator-independence requires helping the weak operator
MORE, while quality filtering does the opposite** — it trusts the strong and
abandons the weak. A *perfect* quality score is therefore the *most* skill-
amplifying, which is exactly backwards for the dependence goal. Active timing,
by contrast, is dependence-reducing precisely because it is *indiscriminate*
about correction quality — it just modulates *how often* help arrives.

This also reconciles A's weak timing result: if σ_Q's per-moment picking carried
real value, you would expect quality (per-moment value picking) to help — but it
is catastrophic. Both point to the same thing: **per-moment value signals from
this critic are not the useful lever; help *volume/rate* is.**

## 5. Thesis-level conclusions

1. **Keep the active trigger, drop the quality gate.** `active` (timing) is the
   useful AQI component; `aqi` (timing + quality) is strictly dominated.
   `active-q55` is the best single configuration (87% SR, ICC 0.01, 42% cost).
2. **The operator-independence win is real but comes from efficient help volume,
   not smart timing or smart correction-selection.** State this honestly.
3. **A perfect quality gate is counterproductive for operator-independence** — a
   novel, mechanistically-explained negative that subsumes the RQ2–RQ4 quality
   failures (it is the paradigm, not the score).
4. **Caveats across the arc:** n = 9 operators × 2 seeds (ICC noisy, but effects
   are large, mechanisms explicit in per-cell data, and consistent across oracle
   AND counterfactual); `active-q10` unstable at very low help; `aqi-oracle`
   converged 0/18 (best-window eval of non-converged policies); `logged`'s own
   ICC is run-noisy (0.00 in A at 35k, 0.18 in C at 40k) — both low.

## 6. Recommendations / how to proceed

- **Write-up ready:** A + C + the demo probe form a complete, publishable arc
  (timing helps; quality hurts even at the oracle ceiling; robust to demos).
- **Optional — campaign D (`active_mild_novice`, `tier_s_exec 0.25`):** does a
  weaker-but-*informative* novice (corrections good enough that the oracle keeps
  them) avoid the collapse? Would **bound** the active harm to operators weak
  enough that the gate filters their help. ~2 days, config ready.
- **Optional — +2 seeds** on the key arms to firm up A's timing/baseline p-values
  and C's ICC estimates.
- **If salvaging quality:** redesign the objective to be *dependence-aware* (help
  the weak operator MORE when its help is poor) — a different paradigm, not a
  tuning fix.
- **Not worth running as headline:** campaign B (`active_trigger_loudness`,
  σ_Q-ranking at matched rate) — A already shows per-moment σ_Q timing ≈ chance,
  so a louder ranking is unlikely to help; keep it only as a ranking control.

## 7. Artifact + document index

| campaign | run dir | detailed doc |
|---|---|---|
| A — active frontier | `runs/active_ratematch/` | [active_ratematch_results_and_qa_log.md](active_ratematch_results_and_qa_log.md) |
| A calibration probe | `runs/active_ratematch_probe/` | A doc §3 |
| C — oracle quality | `runs/aqi_oracle_quality/` | [aqi_oracle_quality_results_and_qa_log.md](aqi_oracle_quality_results_and_qa_log.md) |
| C oracle smoke test | `runs/aqi_oracle_smoke/` | C doc §0, §7 |
| demo mechanism probe | `runs/quality_starvation_probe/` | C doc §8 |

Each run dir has `report/dependency.md` (+ `_baseline_*` variants for A),
`report/plots/`, `eval_runs/<cell>/cell.json` (per-cell SR), and
`aqi_logs/<cell>_actor/{steps,segments,episodes}.jsonl` (per-step/segment data).

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:D1 START -->
### Every run: Asking: validity of the critics' disagreement

*9 runs, 9 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Asking: validity of the critics' disagreement, by operator skill](figures/curves/D1.png)

*Asking: validity of the critics' disagreement, by operator skill (first machine, original platform; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.60 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 20 (range 16–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| active (`active`) | 9 | 81 % | 26 %–100 % | 91 % | – | 9 % | 23 038 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| active (`active`) | 9 | 8 | 32 894 | 23 382–38 179 | ≥ 32 950 | expert 35 225 (2/3), intermediate 32 894 (3/3), novice 24 878 (3/3) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `active_exp00_s0` | expert | 0 | 96 % | 100 % | `02000010000030979989` (1 000–19 394) | converged at 31 606 (mini-eval) | 31 606 | 31 607 | 16 % | 433 | 15 715 | 433 takeovers logged; 96 % requested; 238 flagged by the filters but kept (this mode only logs them); by outcome_filter 205, safety_veto 33 |
| `active_exp01_s0` | expert | 0 | 100 % | 100 % | `000000000000040298999999` (1 000–23 282) | budget reached, not converged | not converged (> 40 000) | 39 989 | 17 % | 575 | 23 272 | 575 takeovers logged; 94 % requested; 239 flagged by the filters but kept (this mode only logs them); by outcome_filter 193, safety_veto 46 |
| `active_exp02_s0` | expert | 0 | 100 % | 100 % | `000000000001000778999` (1 000–20 934) | converged at 35 225 (mini-eval) | 35 225 | 35 226 | 15 % | 432 | 25 258 | 432 takeovers logged; 95 % requested; 272 flagged by the filters but kept (this mode only logs them); by outcome_filter 222, safety_veto 50 |
| `active_int00_s0` | intermediate | 0 | 74 % | 89 % | `00000000000000208758` (1 000–19 674) | converged at 32 894 (mini-eval) | 32 894 | 32 895 | 8 % | 196 | 25 776 | 196 takeovers logged; 79 % requested; 155 flagged by the filters but kept (this mode only logs them); by outcome_filter 124, safety_veto 31 |
| `active_int01_s0` | intermediate | 0 | 96 % | 67 % | `00000000000200365668996` (1 000–22 212) | converged at 38 179 (mini-eval) | 38 179 | 38 180 | 8 % | 268 | 14 496 | 268 takeovers logged; 88 % requested; 197 flagged by the filters but kept (this mode only logs them); by outcome_filter 174, safety_veto 23 |
| `active_int02_s0` | intermediate | 0 | 96 % | 100 % | `00000000000001000989` (1 000–19 440) | converged at 32 554 (mini-eval) | 32 554 | 32 555 | 5 % | 129 | 25 548 | 129 takeovers logged; 70 % requested; 116 flagged by the filters but kept (this mode only logs them); by outcome_filter 104, safety_veto 12 |
| `active_nov00_s0` | novice | 0 | 81 % | 100 % | `0000000000000949` (1 000–15 342) | converged at 23 382 (mini-eval) | 23 382 | 23 383 | 4 % | 59 | 19 056 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % requested; 55 flagged by the filters but kept (this mode only logs them); by outcome_filter 43, safety_veto 12 |
| `active_nov01_s0` | novice | 0 | 59 % | 89 % | `0001200000000000000448` (1 000–21 844) | converged at 37 835 (mini-eval) | 37 835 | 37 836 | 4 % | 83 | 21 963 | 83 takeovers logged; 30 % requested; 80 flagged by the filters but kept (this mode only logs them); by outcome_filter 71, safety_veto 9 |
| `active_nov02_s0` | novice | 0 | 26 % | 78 % | `0000000000000007` (1 000–15 945) | converged at 24 878 (mini-eval) | 24 878 | 24 879 | 3 % | 43 | 23 038 | best window and last checkpoint differ by 52 pp; 43 takeovers logged; 30 % requested; 43 flagged by the filters but kept (this mode only logs them); by outcome_filter 37, safety_veto 6 |

<!-- RUNS:D1 END -->

<!-- RUNS:D2 START -->
### Every run: Asking: first experiment (fixed threshold)

*72 runs, 72 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Asking: first experiment (fixed threshold)](figures/curves/D2.png)

*Asking: first experiment (fixed threshold) (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.61 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active, active-loud, logged, random start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 22 (range 15–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| operator decides (fixed ensemble) (`logged`) | 18 | 78 % | 4 %–100 % | 85 % | 7 % | 54 % | 18 330 |
| robot asks (`active`) | 18 | 71 % | 0 %–100 % | 77 % | 37 % | 9 % | 24 473 |
| robot asks, louder trigger (`active-loud`) | 18 | 64 % | 7 %–100 % | 67 % | 33 % | 7 % | 29 626 |
| random requests (`random`) | 18 | 56 % | 0 %–100 % | 72 % | 26 % | 12 % | 22 538 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| robot asks vs operator decides (fixed ensemble) | 18 | 5 / 8 / 5 | -7.4 pp | 0.581 | 0.443 | -2.0 pp (dropped exp00 s1: -100.0 pp) | driven by one pair: without it the difference shrinks or reverses |
| robot asks, louder trigger vs operator decides (fixed ensemble) | 18 | 4 / 11 / 3 | -14.6 pp | 0.118 | 0.071 | -10.9 pp (dropped int01 s0: -77.8 pp) | within noise: smaller than the seed-to-seed spread |
| random requests vs operator decides (fixed ensemble) | 18 | 2 / 13 / 3 | -22.0 pp | 0.007 | 0.027 | -17.4 pp (dropped exp02 s1: -100.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| robot asks vs random requests | 18 | 9 / 8 / 1 | +14.6 pp | 1.000 | 0.371 | +9.6 pp (dropped exp02 s0: +100.0 pp) | within noise: smaller than the seed-to-seed spread |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| robot asks vs operator decides (fixed ensemble) | exp00 s0: 100/100, exp00 s1: 0/100, exp01 s0: 56/74, exp01 s1: 100/100, exp02 s0: 100/85, exp02 s1: 100/100, int00 s0: 59/100, int00 s1: 96/96, int01 s0: 33/85, int01 s1: 100/78, int02 s0: 96/89, int02 s1: 56/89, nov00 s0: 67/67, nov00 s1: 37/85, nov01 s0: 89/11, nov01 s1: 52/4, nov02 s0: 85/89, nov02 s1: 48/56 |
| robot asks, louder trigger vs operator decides (fixed ensemble) | exp00 s0: 100/100, exp00 s1: 85/100, exp01 s0: 19/74, exp01 s1: 100/100, exp02 s0: 11/85, exp02 s1: 93/100, int00 s0: 96/100, int00 s1: 63/96, int01 s0: 7/85, int01 s1: 85/78, int02 s0: 67/89, int02 s1: 89/89, nov00 s0: 33/67, nov00 s1: 67/85, nov01 s0: 41/11, nov01 s1: 63/4, nov02 s0: 63/89, nov02 s1: 63/56 |
| random requests vs operator decides (fixed ensemble) | exp00 s0: 100/100, exp00 s1: 89/100, exp01 s0: 70/74, exp01 s1: 89/100, exp02 s0: 0/85, exp02 s1: 0/100, int00 s0: 100/100, int00 s1: 63/96, int01 s0: 67/85, int01 s1: 0/78, int02 s0: 59/89, int02 s1: 33/89, nov00 s0: 56/67, nov00 s1: 74/85, nov01 s0: 93/11, nov01 s1: 59/4, nov02 s0: 4/89, nov02 s1: 56/56 |
| robot asks vs random requests | exp00 s0: 100/100, exp00 s1: 0/89, exp01 s0: 56/70, exp01 s1: 100/89, exp02 s0: 100/0, exp02 s1: 100/0, int00 s0: 59/100, int00 s1: 96/63, int01 s0: 33/67, int01 s1: 100/0, int02 s0: 96/59, int02 s1: 56/33, nov00 s0: 67/56, nov00 s1: 37/74, nov01 s0: 89/93, nov01 s1: 52/59, nov02 s0: 85/4, nov02 s1: 48/56 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| operator decides (fixed ensemble) (`logged`) | 18 | 15 | 30 394 | 21 797–39 516 | ≥ 30 806 | expert 29 630 (6/6), intermediate 29 376 (5/6), novice 30 883 (4/6) |
| robot asks (`active`) | 18 | 10 | 35 089 | 27 651–35 739 | ≥ 35 435 | expert > 40 000 (1/6), intermediate 32 658 (5/6), novice 34 412 (4/6) |
| robot asks, louder trigger (`active-loud`) | 18 | 5 | > 40 000 | 31 433–38 405 | ≥ 38 188 | expert > 40 000 (0/6), intermediate 36 134 (4/6), novice > 40 000 (1/6) |
| random requests (`random`) | 18 | 10 | 37 632 | 22 201–38 479 | ≥ 35 482 | expert > 40 000 (1/6), intermediate 36 644 (4/6), novice 33 507 (5/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| robot asks vs operator decides (fixed ensemble) | 18 | 4 / 14 / 0 | 8 / 3 | −4 629 | 0.031 | 0.038 | −3 905, p 0.049 (dropped exp01 s0: −16 930) | consistent: holds pair by pair and without the most extreme pair |
| robot asks, louder trigger vs operator decides (fixed ensemble) | 18 | 1 / 15 / 2 | 13 / 3 | −7 382 | < 0.001 | < 0.001 | −6 746, p < 0.001 (dropped nov02 s0: −18 203) | consistent: holds pair by pair and without the most extreme pair |
| random requests vs operator decides (fixed ensemble) | 18 | 5 / 12 / 1 | 8 / 3 | −4 676 | 0.143 | 0.040 | −3 880, p 0.210 (dropped nov02 s0: −18 203) | suggestive, not significant |
| robot asks vs random requests | 18 | 7 / 5 / 6 | 8 / 8 | +47 | 0.774 | 1.000 | +892, p 0.549 (dropped nov02 s1: −14 313) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000002147658999999` (1 000–23 760) | converged at 39 516 (mini-eval) | 39 516 | 39 517 | 61 % | 750 | 15 766 | 750 takeovers logged; 551 flagged by the filters but kept (this mode only logs them); by outcome_filter 372, safety_veto 179 |
| `logged_exp00_s1` | expert | 1 | 100 % | 100 % | `00000000000000236468999` (1 000–22 695) | converged at 37 182 (mini-eval) | 37 182 | 37 183 | 66 % | 746 | 21 566 | 746 takeovers logged; 588 flagged by the filters but kept (this mode only logs them); by outcome_filter 419, safety_veto 169 |
| `logged_exp01_s0` | expert | 0 | 74 % | 89 % | `0000000000162398` (1 000–15 946) | converged at 23 070 (mini-eval) | 23 070 | 23 071 | 58 % | 412 | 15 547 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 412 takeovers logged; 357 flagged by the filters but kept (this mode only logs them); by outcome_filter 262, safety_veto 95 |
| `logged_exp01_s1` | expert | 1 | 100 % | 100 % | `000000001020206088999` (1 000–20 109) | converged at 32 030 (mini-eval) | 32 030 | 32 031 | 59 % | 581 | 19 130 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 581 takeovers logged; 469 flagged by the filters but kept (this mode only logs them); by outcome_filter 329, safety_veto 140 |
| `logged_exp02_s0` | expert | 0 | 85 % | 100 % | `00000000200401599` (1 000–16 777) | converged at 25 041 (mini-eval) | 25 041 | 25 042 | 56 % | 432 | 11 194 | 432 takeovers logged; 338 flagged by the filters but kept (this mode only logs them); by outcome_filter 247, safety_veto 91 |
| `logged_exp02_s1` | expert | 1 | 100 % | 100 % | `000000000017476999` (1 000–17 918) | converged at 27 229 (mini-eval) | 27 229 | 27 230 | 60 % | 529 | 14 365 | 529 takeovers logged; 397 flagged by the filters but kept (this mode only logs them); by outcome_filter 278, safety_veto 119 |
| `logged_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000100010110007999` (1 000–18 340) | converged at 28 352 (mini-eval) | 28 352 | 28 353 | 55 % | 349 | 22 362 | 349 takeovers logged; 307 flagged by the filters but kept (this mode only logs them); by outcome_filter 219, safety_veto 88 |
| `logged_int00_s1` | intermediate | 1 | 96 % | 100 % | `000000000101075989` (1 000–17 844) | converged at 26 923 (mini-eval) | 26 923 | 26 924 | 57 % | 343 | 15 535 | 343 takeovers logged; 296 flagged by the filters but kept (this mode only logs them); by outcome_filter 209, safety_veto 87 |
| `logged_int01_s0` | intermediate | 0 | 85 % | 100 % | `00000000000048689` (1 000–16 617) | converged at 25 004 (mini-eval) | 25 004 | 25 005 | 51 % | 277 | 11 850 | 277 takeovers logged; 255 flagged by the filters but kept (this mode only logs them); by outcome_filter 177, safety_veto 78 |
| `logged_int01_s1` | intermediate | 1 | 78 % | 78 % | `000000000000000052306777` (1 000–23 500) | budget reached, not converged | not converged (> 40 000) | 39 736 | 54 % | 468 | 32 846 | 468 takeovers logged; 446 flagged by the filters but kept (this mode only logs them); by outcome_filter 343, safety_veto 103 |
| `logged_int02_s0` | intermediate | 0 | 89 % | 78 % | `00001000000300063987` (1 000–19 396) | converged at 31 005 (mini-eval) | 31 005 | 31 006 | 51 % | 357 | 21 953 | 357 takeovers logged; 308 flagged by the filters but kept (this mode only logs them); by outcome_filter 224, safety_veto 84 |
| `logged_int02_s1` | intermediate | 1 | 89 % | 100 % | `00021000000054003699` (1 000–19 160) | converged at 30 401 (mini-eval) | 30 401 | 30 402 | 57 % | 386 | 17 531 | 386 takeovers logged; 332 flagged by the filters but kept (this mode only logs them); by outcome_filter 229, safety_veto 103 |
| `logged_nov00_s0` | novice | 0 | 67 % | 100 % | `00000000000008549` (1 000–16 697) | converged at 25 186 (mini-eval) | 25 186 | 25 187 | 41 % | 162 | 19 764 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 162 takeovers logged; 153 flagged by the filters but kept (this mode only logs them); by outcome_filter 135, safety_veto 18 |
| `logged_nov00_s1` | novice | 1 | 85 % | 100 % | `00000000000000007599` (1 000–19 049) | converged at 30 387 (mini-eval) | 30 387 | 30 388 | 48 % | 216 | 26 586 | 216 takeovers logged; 208 flagged by the filters but kept (this mode only logs them); by outcome_filter 182, safety_veto 26 |
| `logged_nov01_s0` | novice | 0 | 11 % | 0 % | `001020000000000000000000` (1 000–23 467) | budget reached, not converged | not converged (> 40 000) | 39 714 | 51 % | 308 | – | no success without help in training; 308 takeovers logged; 307 flagged by the filters but kept (this mode only logs them); by safety_veto 47, outcome_filter 260 |
| `logged_nov01_s1` | novice | 1 | 4 % | 0 % | `000000000000010000000000` (1 000–23 499) | budget reached, not converged | not converged (> 40 000) | 39 993 | 52 % | 309 | – | no success without help in training; 309 takeovers logged; 308 flagged by the filters but kept (this mode only logs them); by outcome_filter 275, safety_veto 33 |
| `logged_nov02_s0` | novice | 0 | 89 % | 100 % | `0000000000026699` (1 000–15 182) | converged at 21 797 (mini-eval) | 21 797 | 21 798 | 50 % | 164 | 12 458 | 164 takeovers logged; 150 flagged by the filters but kept (this mode only logs them); by outcome_filter 121, safety_veto 29 |
| `logged_nov02_s1` | novice | 1 | 56 % | 89 % | `00010000000100005258` (1 000–19 464) | converged at 31 379 (mini-eval) | 31 379 | 31 380 | 46 % | 225 | 26 567 | best window and last checkpoint differ by 33 pp; 225 takeovers logged; 224 flagged by the filters but kept (this mode only logs them); by outcome_filter 183, safety_veto 41 |
| `active_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000001398999999` (1 000–20 072) | converged at 32 878 (mini-eval) | 32 878 | 32 879 | 19 % | 514 | 18 356 | 514 takeovers logged; 95 % requested; 228 flagged by the filters but kept (this mode only logs them); by outcome_filter 176, safety_veto 52 |
| `active_exp00_s1` | expert | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 070) | budget reached, not converged | not converged (> 40 000) | 39 890 | 14 % | 463 | – | never solved a ruler pose; no success without help in training; 463 takeovers logged; 97 % requested; 438 flagged by the filters but kept (this mode only logs them); by safety_veto 41, outcome_filter 397 |
| `active_exp01_s0` | expert | 0 | 56 % | 89 % | `00000000000000000433348` (1 000–22 785) | budget reached, not converged | not converged (> 40 000) | 39 829 | 9 % | 267 | 38 112 | best window and last checkpoint differ by 33 pp; 267 takeovers logged; 95 % requested; 256 flagged by the filters but kept (this mode only logs them); by outcome_filter 204, safety_veto 52 |
| `active_exp01_s1` | expert | 1 | 100 % | 100 % | `000000000030201368779999` (1 000–23 140) | budget reached, not converged | not converged (> 40 000) | 39 967 | 15 % | 473 | 26 649 | 473 takeovers logged; 95 % requested; 214 flagged by the filters but kept (this mode only logs them); by outcome_filter 151, safety_veto 63 |
| `active_exp02_s0` | expert | 0 | 100 % | 100 % | `000000000000000039999999` (1 000–23 174) | budget reached, not converged | not converged (> 40 000) | 39 998 | 16 % | 510 | 26 643 | 510 takeovers logged; 95 % requested; 232 flagged by the filters but kept (this mode only logs them); by outcome_filter 176, safety_veto 56 |
| `active_exp02_s1` | expert | 1 | 100 % | 100 % | `000000000000003986998999` (1 000–23 150) | budget reached, not converged | not converged (> 40 000) | 40 000 | 14 % | 415 | 24 473 | 415 takeovers logged; 95 % requested; 233 flagged by the filters but kept (this mode only logs them); by outcome_filter 161, safety_veto 72 |
| `active_int00_s0` | intermediate | 0 | 59 % | 89 % | `000000000000000358` (1 000–17 859) | converged at 29 153 (mini-eval) | 29 153 | 29 154 | 5 % | 114 | 26 215 | 114 takeovers logged; 72 % requested; 109 flagged by the filters but kept (this mode only logs them); by outcome_filter 97, safety_veto 12 |
| `active_int00_s1` | intermediate | 1 | 96 % | 89 % | `000000000000017377998` (1 000–20 669) | converged at 34 439 (mini-eval) | 34 439 | 34 440 | 9 % | 244 | 19 250 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 244 takeovers logged; 83 % requested; 200 flagged by the filters but kept (this mode only logs them); by outcome_filter 171, safety_veto 29 |
| `active_int01_s0` | intermediate | 0 | 33 % | 100 % | `00000000100000000001009` (1 000–22 735) | budget reached, not converged | not converged (> 40 000) | 39 952 | 7 % | 233 | 39 095 | best window and last checkpoint differ by 67 pp; 233 takeovers logged; 86 % requested; 207 flagged by the filters but kept (this mode only logs them); by outcome_filter 186, safety_veto 21 |
| `active_int01_s1` | intermediate | 1 | 100 % | 100 % | `0000000000101008999` (1 000–18 614) | converged at 30 087 (mini-eval) | 30 087 | 30 088 | 10 % | 235 | 23 909 | 235 takeovers logged; 86 % requested; 186 flagged by the filters but kept (this mode only logs them); by safety_veto 33, outcome_filter 153 |
| `active_int02_s0` | intermediate | 0 | 96 % | 100 % | `00100000000000000989` (1 000–19 623) | converged at 32 604 (mini-eval) | 32 604 | 32 605 | 8 % | 196 | 30 015 | 196 takeovers logged; 83 % requested; 166 flagged by the filters but kept (this mode only logs them); by outcome_filter 149, safety_veto 17 |
| `active_int02_s1` | intermediate | 1 | 56 % | 78 % | `00000000000030121087` (1 000–19 799) | converged at 32 711 (mini-eval) | 32 711 | 32 712 | 11 % | 261 | 30 392 | 261 takeovers logged; 84 % requested; 233 flagged by the filters but kept (this mode only logs them); by outcome_filter 209, safety_veto 24 |
| `active_nov00_s0` | novice | 0 | 67 % | 89 % | `000000000000004000288` (1 000–20 774) | converged at 35 739 (mini-eval) | 35 739 | 35 740 | 4 % | 86 | 23 456 | 86 takeovers logged; 27 % requested; 82 flagged by the filters but kept (this mode only logs them); by outcome_filter 73, safety_veto 9 |
| `active_nov00_s1` | novice | 1 | 37 % | 0 % | `00000000000000000012700` (1 000–22 760) | budget reached, not converged | not converged (> 40 000) | 39 969 | 4 % | 96 | 4 132 | best window and last checkpoint differ by 37 pp; falls back after learning (2 checkpoints at least 4 poses below the best so far); 96 takeovers logged; 20 % requested; 93 flagged by the filters but kept (this mode only logs them); by outcome_filter 88, safety_veto 5 |
| `active_nov01_s0` | novice | 0 | 89 % | 89 % | `00001000000000301888` (1 000–19 626) | converged at 33 084 (mini-eval) | 33 084 | 33 085 | 5 % | 68 | 2 750 | 68 takeovers logged; 31 % requested; 64 flagged by the filters but kept (this mode only logs them); by outcome_filter 49, safety_veto 15 |
| `active_nov01_s1` | novice | 1 | 52 % | 22 % | `0000000000000000392` (1 000–18 310) | converged at 29 478 (mini-eval) | 29 478 | 29 479 | 5 % | 71 | 23 116 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 71 takeovers logged; 31 % requested; 66 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 55 |
| `active_nov02_s0` | novice | 0 | 85 % | 89 % | `000000000000001788` (1 000–17 428) | converged at 27 651 (mini-eval) | 27 651 | 27 652 | 3 % | 60 | 25 034 | 60 takeovers logged; 27 % requested; 58 flagged by the filters but kept (this mode only logs them); by outcome_filter 52, safety_veto 6 |
| `active_nov02_s1` | novice | 1 | 48 % | 44 % | `00000000000000010454334` (1 000–22 737) | budget reached, not converged | not converged (> 40 000) | 39 951 | 3 % | 80 | 22 658 | 80 takeovers logged; 39 % requested; 78 flagged by the filters but kept (this mode only logs them); by outcome_filter 70, safety_veto 8 |
| `active-loud_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000000002069998999` (1 000–23 114) | budget reached, not converged | not converged (> 40 000) | 39 992 | 16 % | 498 | 22 047 | 498 takeovers logged; 96 % requested; 301 flagged by the filters but kept (this mode only logs them); by outcome_filter 243, safety_veto 58 |
| `active-loud_exp00_s1` | expert | 1 | 85 % | 78 % | `000000000000000101005887` (1 000–23 089) | budget reached, not converged | not converged (> 40 000) | 40 000 | 12 % | 364 | 34 630 | 364 takeovers logged; 95 % requested; 267 flagged by the filters but kept (this mode only logs them); by safety_veto 61, outcome_filter 206 |
| `active-loud_exp01_s0` | expert | 0 | 19 % | 22 % | `00000000000000000000032` (1 000–22 699) | budget reached, not converged | not converged (> 40 000) | 39 937 | 6 % | 175 | 35 619 | 175 takeovers logged; 93 % requested; 169 flagged by the filters but kept (this mode only logs them); by outcome_filter 150, safety_veto 19 |
| `active-loud_exp01_s1` | expert | 1 | 100 % | 100 % | `000000000000321337498999` (1 000–23 233) | budget reached, not converged | not converged (> 40 000) | 39 990 | 16 % | 472 | 29 807 | 472 takeovers logged; 96 % requested; 295 flagged by the filters but kept (this mode only logs them); by outcome_filter 226, safety_veto 69 |
| `active-loud_exp02_s0` | expert | 0 | 11 % | 11 % | `00000000000000000010201` (1 000–22 726) | budget reached, not converged | not converged (> 40 000) | 40 000 | 7 % | 196 | – | no success without help in training; 196 takeovers logged; 92 % requested; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 150, safety_veto 42 |
| `active-loud_exp02_s1` | expert | 1 | 93 % | 100 % | `00000000000000000008799` (1 000–22 979) | budget reached, not converged | not converged (> 40 000) | 39 998 | 9 % | 282 | 35 010 | 282 takeovers logged; 95 % requested; 214 flagged by the filters but kept (this mode only logs them); by outcome_filter 188, safety_veto 26 |
| `active-loud_int00_s0` | intermediate | 0 | 96 % | 89 % | `00000000000000020998` (1 000–19 235) | converged at 31 760 (mini-eval) | 31 760 | 31 761 | 6 % | 175 | 28 802 | 175 takeovers logged; 80 % requested; 150 flagged by the filters but kept (this mode only logs them); by outcome_filter 139, safety_veto 11 |
| `active-loud_int00_s1` | intermediate | 1 | 63 % | 33 % | `00000000000000301401863` (1 000–22 877) | budget reached, not converged | not converged (> 40 000) | 39 936 | 6 % | 211 | 29 006 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 211 takeovers logged; 79 % requested; 188 flagged by the filters but kept (this mode only logs them); by outcome_filter 172, safety_veto 16 |
| `active-loud_int01_s0` | intermediate | 0 | 7 % | 0 % | `00020000000000000000000` (1 000–22 660) | budget reached, not converged | not converged (> 40 000) | 39 900 | 5 % | 149 | – | no success without help in training; 149 takeovers logged; 73 % requested; 149 flagged by the filters but kept (this mode only logs them); by outcome_filter 136, safety_veto 13 |
| `active-loud_int01_s1` | intermediate | 1 | 85 % | 100 % | `00000000001000001689` (1 000–19 348) | converged at 31 919 (mini-eval) | 31 919 | 31 920 | 9 % | 204 | 25 347 | 204 takeovers logged; 84 % requested; 193 flagged by the filters but kept (this mode only logs them); by safety_veto 31, outcome_filter 162 |
| `active-loud_int02_s0` | intermediate | 0 | 67 % | 100 % | `00000000000000000000099` (1 000–22 046) | converged at 38 405 (mini-eval) | 38 405 | 38 406 | 7 % | 190 | 34 203 | best window and last checkpoint differ by 33 pp; 190 takeovers logged; 74 % requested; 172 flagged by the filters but kept (this mode only logs them); by outcome_filter 149, safety_veto 23 |
| `active-loud_int02_s1` | intermediate | 1 | 89 % | 100 % | `100000000000002010789` (1 000–20 378) | converged at 33 863 (mini-eval) | 33 863 | 33 864 | 8 % | 217 | 21 065 | 217 takeovers logged; 79 % requested; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 171, safety_veto 21 |
| `active-loud_nov00_s0` | novice | 0 | 33 % | 11 % | `00000000000011000002341` (1 000–22 589) | budget reached, not converged | not converged (> 40 000) | 39 839 | 4 % | 98 | 36 911 | 98 takeovers logged; 19 % requested; 96 flagged by the filters but kept (this mode only logs them); by outcome_filter 88, safety_veto 8 |
| `active-loud_nov00_s1` | novice | 1 | 67 % | 78 % | `00000000000000100477` (1 000–19 295) | converged at 31 433 (mini-eval) | 31 433 | 31 434 | 4 % | 75 | 26 211 | 75 takeovers logged; 23 % requested; 74 flagged by the filters but kept (this mode only logs them); by outcome_filter 66, safety_veto 8 |
| `active-loud_nov01_s0` | novice | 0 | 41 % | 78 % | `00000100000000000000227` (1 000–22 620) | budget reached, not converged | not converged (> 40 000) | 39 979 | 3 % | 81 | 39 379 | best window and last checkpoint differ by 37 pp; 81 takeovers logged; 21 % requested; 81 flagged by the filters but kept (this mode only logs them); by outcome_filter 77, safety_veto 4 |
| `active-loud_nov01_s1` | novice | 1 | 63 % | 67 % | `00000000000000011256476` (1 000–22 757) | budget reached, not converged | not converged (> 40 000) | 39 907 | 4 % | 90 | 23 837 | 90 takeovers logged; 27 % requested; 89 flagged by the filters but kept (this mode only logs them); by outcome_filter 76, safety_veto 13 |
| `active-loud_nov02_s0` | novice | 0 | 63 % | 67 % | `00000000000000000050836` (1 000–22 598) | budget reached, not converged | not converged (> 40 000) | 39 719 | 3 % | 85 | 29 445 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 85 takeovers logged; 24 % requested; 81 flagged by the filters but kept (this mode only logs them); by outcome_filter 72, safety_veto 9 |
| `active-loud_nov02_s1` | novice | 1 | 63 % | 78 % | `00000000000000000000557` (1 000–22 714) | budget reached, not converged | not converged (> 40 000) | 39 990 | 3 % | 83 | 32 114 | 83 takeovers logged; 17 % requested; 83 flagged by the filters but kept (this mode only logs them); by safety_veto 6, outcome_filter 77 |
| `random_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000000099999` (1 000–17 187) | converged at 26 676 (mini-eval) | 26 676 | 26 677 | 18 % | 402 | 19 207 | 402 takeovers logged; 98 % requested; 284 flagged by the filters but kept (this mode only logs them); by outcome_filter 246, safety_veto 38 |
| `random_exp00_s1` | expert | 1 | 89 % | 89 % | `000000000000003154778798` (1 000–23 276) | budget reached, not converged | not converged (> 40 000) | 39 948 | 19 % | 616 | 21 253 | 616 takeovers logged; 97 % requested; 549 flagged by the filters but kept (this mode only logs them); by outcome_filter 485, safety_veto 64 |
| `random_exp01_s0` | expert | 0 | 70 % | 89 % | `000000000000000001028298` (1 000–23 073) | budget reached, not converged | not converged (> 40 000) | 39 993 | 19 % | 608 | 32 624 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 608 takeovers logged; 97 % requested; 566 flagged by the filters but kept (this mode only logs them); by outcome_filter 511, safety_veto 55 |
| `random_exp01_s1` | expert | 1 | 89 % | 89 % | `000000000000000100100978` (1 000–23 224) | budget reached, not converged | not converged (> 40 000) | 39 733 | 18 % | 602 | 35 778 | 602 takeovers logged; 97 % requested; 568 flagged by the filters but kept (this mode only logs them); by outcome_filter 528, safety_veto 40 |
| `random_exp02_s0` | expert | 0 | 0 % | 0 % | `000000000000000000000000` (1 000–23 056) | budget reached, not converged | not converged (> 40 000) | 39 900 | 17 % | 586 | – | never solved a ruler pose; no success without help in training; 586 takeovers logged; 98 % requested; 586 flagged by the filters but kept (this mode only logs them); by outcome_filter 551, safety_veto 35 |
| `random_exp02_s1` | expert | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 188) | budget reached, not converged | not converged (> 40 000) | 39 778 | 17 % | 580 | – | never solved a ruler pose; no success without help in training; 580 takeovers logged; 97 % requested; 578 flagged by the filters but kept (this mode only logs them); by outcome_filter 551, safety_veto 27 |
| `random_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000000000000000720999` (1 000–21 750) | converged at 36 786 (mini-eval) | 36 786 | 36 787 | 13 % | 364 | 22 538 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 364 takeovers logged; 87 % requested; 339 flagged by the filters but kept (this mode only logs them); by outcome_filter 302, safety_veto 37 |
| `random_int00_s1` | intermediate | 1 | 63 % | 78 % | `000000000000120111467` (1 000–20 741) | converged at 34 738 (mini-eval) | 34 738 | 34 739 | 13 % | 358 | 21 018 | 358 takeovers logged; 87 % requested; 355 flagged by the filters but kept (this mode only logs them); by outcome_filter 312, safety_veto 43 |
| `random_int01_s0` | intermediate | 0 | 67 % | 100 % | `0000000001300000099` (1 000–18 760) | converged at 30 588 (mini-eval) | 30 588 | 30 589 | 14 % | 322 | 23 134 | best window and last checkpoint differ by 33 pp; 322 takeovers logged; 89 % requested; 308 flagged by the filters but kept (this mode only logs them); by outcome_filter 272, safety_veto 36 |
| `random_int01_s1` | intermediate | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 054) | budget reached, not converged | not converged (> 40 000) | 39 992 | 12 % | 432 | – | never solved a ruler pose; no success without help in training; 432 takeovers logged; 88 % requested; 425 flagged by the filters but kept (this mode only logs them); by safety_veto 33, outcome_filter 392 |
| `random_int02_s0` | intermediate | 0 | 59 % | 100 % | `00000000000002011442709` (1 000–22 910) | budget reached, not converged | not converged (> 40 000) | 39 878 | 13 % | 381 | 20 429 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 381 takeovers logged; 88 % requested; 373 flagged by the filters but kept (this mode only logs them); by outcome_filter 340, safety_veto 33 |
| `random_int02_s1` | intermediate | 1 | 33 % | 89 % | `0000000000000000000018` (1 000–21 586) | converged at 36 502 (mini-eval) | 36 502 | 36 503 | 15 % | 357 | 31 835 | best window and last checkpoint differ by 56 pp; 357 takeovers logged; 88 % requested; 350 flagged by the filters but kept (this mode only logs them); by outcome_filter 293, safety_veto 57 |
| `random_nov00_s0` | novice | 0 | 56 % | 89 % | `000100000000078` (1 000–14 790) | converged at 22 201 (mini-eval) | 22 201 | 22 202 | 3 % | 45 | 19 817 | best window and last checkpoint differ by 33 pp; 45 takeovers logged; 22 % requested; 44 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 3 |
| `random_nov00_s1` | novice | 1 | 74 % | 89 % | `000000000000000105488` (1 000–20 726) | converged at 34 893 (mini-eval) | 34 893 | 34 894 | 5 % | 87 | 27 896 | 87 takeovers logged; 32 % requested; 85 flagged by the filters but kept (this mode only logs them); by outcome_filter 78, safety_veto 7 |
| `random_nov01_s0` | novice | 0 | 93 % | 89 % | `00001000000000010008898` (1 000–22 055) | converged at 38 479 (mini-eval) | 38 479 | 38 480 | 6 % | 89 | 23 544 | 89 takeovers logged; 44 % requested; 81 flagged by the filters but kept (this mode only logs them); by outcome_filter 71, safety_veto 10 |
| `random_nov01_s1` | novice | 1 | 59 % | 100 % | `00000000000000024079` (1 000–19 394) | converged at 32 121 (mini-eval) | 32 121 | 32 122 | 5 % | 74 | 25 619 | best window and last checkpoint differ by 41 pp; 74 takeovers logged; 32 % requested; 68 flagged by the filters but kept (this mode only logs them); by outcome_filter 59, safety_veto 9 |
| `random_nov02_s0` | novice | 0 | 4 % | 0 % | `00000000000000000010000` (1 000–22 623) | budget reached, not converged | not converged (> 40 000) | 39 850 | 4 % | 85 | 22 220 | 85 takeovers logged; 36 % requested; 85 flagged by the filters but kept (this mode only logs them); by outcome_filter 73, safety_veto 12 |
| `random_nov02_s1` | novice | 1 | 56 % | 100 % | `00000000000100069` (1 000–16 523) | converged at 25 687 (mini-eval) | 25 687 | 25 688 | 4 % | 64 | 19 955 | best window and last checkpoint differ by 44 pp; 64 takeovers logged; 33 % requested; 64 flagged by the filters but kept (this mode only logs them); by outcome_filter 59, safety_veto 5 |

<!-- RUNS:D2 END -->

<!-- RUNS:D3 START -->
### Every run: Asking: rate sweep

*108 runs, 108 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Asking: how often the robot asks](figures/curves/D3-a.png)

*Asking: how often the robot asks (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Asking at 30 % against random requests](figures/curves/D3-b.png)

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
