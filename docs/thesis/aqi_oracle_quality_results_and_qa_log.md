# Oracle-quality ceiling (campaign C) — results & QA log

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Perfect quality score (oracle), with and without asking:** 90 runs, 1 without a result (1 crashed, no result). Driven by a single pair (shrinks or reverses without it): perfect score (+ hard filters + imitation) vs operator decides, keep everything (-5.8 pp, 9/6/3); asks 30 % + perfect score vs asks 30 % (-4.1 pp, 7/4/7). The other 5 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 34 of 89 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 15 of 18 pairs (p < 0.001); asks 30 % + perfect score vs asks 30 % later in 9 of 18 pairs (p 0.004); 5 of 7 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novices with 20 demonstrations:** 18 runs, all with a result. Driven by a single pair (shrinks or reverses without it): asks 30 % vs operator decides, keep everything (+3.7 pp, 3/2/1). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 11 of 18 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 6 of 6 pairs (p 0.031); 1 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Perfect quality score, with and without asking](figures/curves/C11-a.png)

*Perfect quality score, with and without asking (first machine, original platform; runs per line: operator decides 18, perfect score 18, asks 30 % 18, asks 30 % + perfect score 18, asks 30 % + critics' score 17). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Novices with 20 demonstrations](figures/curves/C11p.png)

*Novices with 20 demonstrations (first machine, original platform; 6 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
<!-- RUNS-SUMMARY END -->

Companion to [active_ratematch_results_and_qa_log.md](active_ratematch_results_and_qa_log.md)
(campaign A) and the RQ2–RQ4 quality logs. This is the **quality half** of AQI:
does *selecting which corrections to keep* — with a **perfect, simulator-ground-
truth oracle** score — reduce operator-dependence on top of *when to ask*?

- Campaign: `runs/aqi_oracle_quality` (90 cells, finished 2026-10-29, run in two
  parts across travel; no crashes bar 1 cell).
- Config: [`examples/campaigns/aqi_oracle_quality.yaml`](../../examples/campaigns/aqi_oracle_quality.yaml).
- Report: `runs/aqi_oracle_quality/report/dependency.md`.

> **Note added 2026-10-31.** The quality arms below changed three things at once: the oracle score, the default hard
> filters (`outcome_filter` drops every takeover from a failed episode, whatever the oracle says) and a BC loss of 0.1.
> So "a perfect score amplifies dependence" is not yet established. See [../novice_ablation.md](../novice_ablation.md)
> for the test that separates them.
>
> **Update 2026-11-14: the novice test ran** (first machine, 4–5 Nov). The imitation loss collapses the novice (13 % alone, 8 % with the score and no filters); the score used only as replay priority does no harm (67.9 against 65.4 %). So the claim is withdrawn: grading did not amplify dependence, imitating novice corrections did. See [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md).

---

## 0. Headline (a decisive NEGATIVE, cleanly explained)

**A quality gate — even a PERFECT oracle one — does NOT reduce operator-dependence;
it dramatically AMPLIFIES it.** ICC rises from `logged` 0.18 to **0.63 (quality-
oracle), 0.93 (aqi-oracle), 0.97 (aqi-cf)**. The mechanism is unambiguous:
quality filtering keeps good operators' corrections (expert/intermediate → 100%)
and **correctly discards bad novice corrections, which STARVES the novice-trained
policy** → the novice tier collapses (65% → 9–36%) → dependence explodes.

This is not a broken-score problem: the **oracle proves it is intrinsic to the
quality-gate paradigm.** It deepens RQ2–RQ4 ("the score is anti-predictive,
AUROC 0.175") to "**even a perfect score makes dependence worse**."

Verified real, not the 2026-08 OOM artifact: the collapsed novice cells each
trained **130+ episodes to ~22–23k steps** and genuinely eval at 0–7%.

## 1. Results

| arm | timing | quality | mean SR | ICC | intervention rate | converged |
|---|---|---|---|---|---|---|
| `logged` | engineered | none | 79.0% | **0.183** | 54.6% | 15/18 |
| `active-q30` | σ_Q | none | 82.9% | **0.234** | 28.4% | 9/18 |
| `quality-oracle` | engineered | oracle | 73.3% | **0.625** | 37.9% | 8/18 |
| `aqi-oracle` | σ_Q | oracle | 78.8% | **0.926** | 27.7% | 0/18 |
| `aqi-cf` | σ_Q | counterfactual | 73.4% | **0.965** | 29.1% | 2/18 |

### Skill gradient (mean SR per tier) — the mechanism in one table

| arm | expert | intermediate | novice |
|---|---|---|---|
| `logged` | 93.8% | 77.8% | **65.4%** |
| `active-q30` | 100.0% | 91.4% | 57.4% |
| `quality-oracle` | 96.9% | 91.4% | **31.5%** |
| `aqi-oracle` | 100.0% | 100.0% | **36.4%** |
| `aqi-cf` | 100.0% | 100.0% | **9.6%** |

Quality **lifts expert/intermediate to the ceiling** (100/100 for the aqi arms)
while **collapsing the novice**. The gap between tiers widens → ICC explodes.

### Paired per-cell vs `logged`

| arm | W/L/T | mean d | sign-p |
|---|---|---|---|
| `active-q30` | 10/4/4 | +3.9 | 0.180 |
| `quality-oracle` | 9/6/3 | −5.8 | 0.607 |
| `aqi-oracle` | 10/4/4 | −0.2 | 0.180 |
| `aqi-cf` | 8/5/4 | −6.8 | 0.581 |

No quality arm beats `logged` on SR; all massively raise ICC.

## 2. The mechanism: quality filtering starves the weak operator

In quality/aqi mode the scorer assigns each takeover a replay priority (q_int)
and imitation weight. The oracle (and the `outcome_filter`) correctly give
**q_int = 0 / weight 0 to takeovers from failed episodes**. For a **novice**,
almost every episode fails early in training, so **its corrections are (correctly)
judged bad and discarded** → the novice policy gets no usable intervention signal,
and its per-operator demos are mediocre too → it collapses (eval SR 0–36%).
Under `logged` (no filtering) the novice's mediocre corrections are **all used**,
so the policy still reaches 65%. **Filtering the bad help is worse than using it.**

The two objectives **conflict**:
- *Quality filtering* optimizes "learn from the best corrections" → amplifies
  skill-dependence (good operators → ceiling, weak operators → starved).
- *Operator-independence* needs the opposite: help the weak operator **more**, not
  discard its help.

## 3. The three designed contrasts

1. **`quality-oracle` vs `logged`** (oracle quality at engineered timing): novice
   65→31%, ICC 0.18→0.63, SR −5.8. **Quality hurts**, even at matched engineered
   timing.
2. **`aqi-oracle` vs `active-q30`** (adding oracle quality to σ_Q timing): ICC
   0.23→**0.93** (4×), novice 57→36%. **Quality DESTROYS active's dependence
   gain** from campaign A.
3. **`aqi-oracle` vs `aqi-cf`** (perfect vs broken score): oracle novice 36% / ICC
   0.93 vs cf 9.6% / 0.97. **The oracle IS the better score** (as hypothesized —
   less destructive), but **both collapse the novice.** So "oracle beats
   counterfactual" holds, yet "quality helps the dependence goal" fails even with
   the oracle.

## 4. What it means for the thesis

- **The quality component of AQI is counterproductive for operator-independence**,
  and this is now proven at the ceiling (a perfect score). It is a *paradigm*
  problem, not an implementation one.
- **Combined with campaign A:** σ_Q *timing* (A) is the useful AQI lever —
  efficient, lifts, reduces dependence modestly; *quality filtering* (C) is
  counterproductive. **Recommendation: use `active` (timing only); `aqi`
  (timing + quality) is dominated.** `active-q55` (A) remains the best single arm
  overall (87% SR, ICC 0.01).
- This is a strong, novel **negative result with a clear mechanism** — publishable
  as the quality-side contribution.

## 5. Caveats

- n = 9 operators × 2 seeds → ICC point estimates are noisy, but the effect is
  huge (0.18 → 0.93), the mechanism is explicit in the per-cell data, and it is
  **consistent across both the oracle AND the counterfactual** score.
- `aqi-oracle` converged 0/18 (best-window eval of non-converged policies); the SR
  is still the frozen-ruler autonomous SR.
- 1 `aqi-cf` cell (`nov02_s1`) failed to eval (17/18 pairs); does not change the
  conclusion.
- Novice collapse is compounded by per-operator demos also being weak.

## 6. How to proceed

1. **Frame the negative (recommended).** A + C together form a complete story:
   timing helps, quality filtering hurts (even at the oracle ceiling). The thesis
   quality chapter can be written now.
2. **Mechanism probes (cheap, high-value follow-ups) — D and E are now the
   interesting ones:**
   - **E `active_demos_sweep`** (more demos): if the collapse is *starvation*, more
     novice demos should rescue the novice under quality. Direct test of the
     mechanism.
   - **D `active_mild_novice`** (weaker-but-informative novice, `tier_s_exec 0.25`):
     a less-catastrophic novice gives *usable* corrections the oracle keeps → the
     collapse should shrink. Bounds the mechanism to very-weak operators.
3. **If salvaging quality:** redesign the objective to be *dependence-aware* — help
   the weak operator MORE when its help is poor (not a keep/drop filter). This is a
   different paradigm and a research pivot, not a tuning fix.
4. **Optional robustness:** +2 seeds on the key arms; re-eval the 1 missing cell.
   Not required — the effect is decisive.

## 7. Artifacts

| what | path |
|---|---|
| report | `runs/aqi_oracle_quality/report/dependency.md` + `plots/` |
| per-cell eval SR | `runs/aqi_oracle_quality/eval_runs/<cell>/cell.json` (`best_window_sr`) |
| per-segment oracle scores | `runs/aqi_oracle_quality/aqi_logs/<cell>_actor/segments.jsonl` (`q_int_mean`) |
| oracle smoke test (de-risk) | `runs/aqi_oracle_smoke/` |
| config | `examples/campaigns/aqi_oracle_quality.yaml` |

Oracle signal at scale (confirmed non-degenerate): `aqi-oracle` 66.7% of segments
q_int>0, `quality-oracle` 45.2% — tracking episode success, exactly as designed.

## 8. Follow-up: the demo mechanism probe (2026-10-31)

Tests whether the novice collapse is demo-STARVATION (fixable with more data) or
quality doing ACTIVE HARM. `runs/quality_starvation_probe` reruns the novice tier
at **20 demos** (vs C's 6) for `logged` / `active-q30` / `aqi-oracle`, using C's
exact novice roster (frozen θ copied in) so each cell pairs with C's 6-demo cell.
18 cells, no crashes. Config: `examples/campaigns/quality_starvation_probe.yaml`.

| arm | novice @ 6 demos (C) | novice @ 20 demos (probe) | Δ |
|---|---|---|---|
| `logged` | 65.4% | 60.5% | −4.9 |
| `active-q30` | 57.4% | 64.2% | +6.8 |
| `aqi-oracle` | 36.4% | 27.2% | **−9.3** |

**More demos do NOT rescue the quality-collapsed novice** — it stays ~27–36% while
`logged` stays ~60–65%; the quality gap persists (29 → 33 pp). So C's "quality
amplifies dependence" is **not a demo-quantity artifact** — it is robust. The
interpretation tilts from "starvation" toward **quality is actively harmful to the
weak operator** (tripling the demo buffer, which bypasses the online quality
filter, doesn't help).

Caveat: this adds more of the novice's OWN mediocre demos — 20 demos barely moved
`logged` either (65→60) — so it refutes "fixable by more of the operator's own
demos," not "fixable by any high-quality signal" (that would need expert demos on
novice cells, which breaks the per-operator design).

NEXT: campaign D (`active_mild_novice`, `tier_s_exec 0.25`) — does a
weaker-but-INFORMATIVE novice (corrections good enough that the oracle KEEPS them)
avoid the collapse? That bounds the active harm to operators weak enough that the
gate filters out their help.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:C11 START -->
### Every run: Perfect quality score (oracle), with and without asking

*90 runs, 89 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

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

**Learning curves:** at the top of this document.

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
