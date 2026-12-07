# Update-ratio pilot: results (2 December 2026)

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Update-ratio pilot: two critics and the ensemble at 2 and 20 critic updates per step:** 24 runs, all with a result. AULC differences that hold pair by pair and without the most extreme pair: 2 critics, G = 20 vs 2 critics, G = 2 (+26.7 pp, 6/0/0). Driven by a single pair (shrinks or reverses without it): ensemble, G = 20 vs 2 critics, G = 20 (-9.6 pp, 2/4/0); ensemble, G = 2 vs 2 critics, G = 2 (+4.3 pp, 3/3/0). The other 1 AULC comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 24 of 24 valid runs converged; 4 of 4 comparisons show no clear difference. *Budget and measurement:* fixed budget of 10 000 env steps for every run; ruler 9 trials per checkpoint, every 1 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
> - **Update-ratio pilot, smoke test (four arms once, 1 500 steps):** 4 runs, all with a result. Ruler by tier: expert 7 %. *Steps to convergence:* not available (4 smoke test (cap below 5 000 steps)). *Budget and measurement:* fixed budget of 1 500 env steps for every run; ruler 5 trials per checkpoint, every 500 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

> **Local results document, not pushed.** Design: [docs/utd_pilot.md](../utd_pilot.md). Data:
> `results/second_machine/2026-12_utd_pilot/` (original archive in `results/_received/`, SHA-256 in `SHA256SUMS.txt`).
> The pipeline's own report is `UTD_REPORT.md` there. Every number below was also recomputed from the raw ruler trials
> (`trials.jsonl`), the checkpoint logs and the learner logs.

**Question.** REDQ argues that an ensemble of critics allows many critic updates per environment step (G = 20) and that
two critics over-estimate at that ratio. Every campaign of this thesis made G = 2. Does the argument hold here?

**Answer.** Not as a reason for the ensemble. **Both architectures learned faster per environment step at G = 20, and
the two critics of HIL-SERL gained the most.** Their over-estimation did not grow in the way REDQ predicts. The update
ratio is a lever for sample efficiency of its own, independent of the ensemble.

![Learning curves of the update-ratio pilot](figures/curves/U1.png)

*Mean over six runs per arm (3 experts, 3 intermediates, one seed, careful operators, no warm start, cuboid). Bands:
±1 standard deviation between runs. Panels (b) and (c) use only successful ruler trials. At 2 000–4 000 steps a run often
has only one or two of them, so the early bias values are noisy (see "The bias measure" below).*

## Summary

| arm | critics | critic updates per env step | AULC | success at 2k / 4k / 6k | success at the end | bias, last three checkpoints | estimates above 1 | hours per run |
|---|---|---|---|---|---|---|---|---|
| HIL-SERL | 2 | 2 | 57.0 % | 0 / 31 / 67 % | 100 % | +0.08 | 1.4 % | 0.4–0.5 |
| ensemble | 10 | 2 | 61.3 % | 15 / 30 / 83 % | 100 % | −0.00 | 0.8 % | 0.5–0.6 |
| ensemble, G = 20 | 10 | 20 | 74.1 % | 41 / 63 / 96 % | 98 % | −0.00 | 1.1 % | 2.3–3.3 |
| HIL-SERL, G = 20 | 2 | 20 | **83.7 %** | 54 / **96** / 100 % | 100 % | +0.00 | **10.0 %** | 2.1–2.9 |

AULC = mean ruler success over the ten checkpoints (every 1 000 environment steps; primary measure). Bias = REDQ's
normalised bias (Q − G) / mean |G| on the successful ruler trials, pooled over the last three checkpoints, for the mean
of the critics. Estimates above 1 = share of all evaluated steps where the mean of the critics exceeds 1, which a
correct critic never does (the reward is at most 1).

| contrast (6 pairs, paired by operator) | AULC difference | higher / lower | sign p | Wilcoxon p | Holm p |
|---|---|---|---|---|---|
| ensemble: G = 20 − G = 2 | +12.8 points | 4 / 2 | 0.69 | 0.16 | 0.47 |
| two critics: G = 20 − G = 2 | **+26.7 points** | **6 / 0** | **0.031** | **0.031** | 0.125 |
| interaction (ensemble's gain − two critics' gain) | −13.9 points | 2 / 4 | 0.69 | 0.56 | 1.00 |
| at G = 20: ensemble − two critics | −9.6 points | 2 / 4 | 0.69 | 0.53 | 1.00 |
| at G = 2: ensemble − two critics (reference) | +4.3 points | 3 / 3 | 1.00 | 0.69 | – |

## Is the run valid?

Yes. All checks passed:
- **Complete:** 24 of 24 main runs and 4 of 4 smoke runs valid. No first attempt diverged, so no run was retried.
- **The intended update ratio:** in every run, the learner made exactly one learner step per environment step (10 000
  by 10 000). The learner logs show 2 or 20 critic updates per learner step as configured, with one actor update.
- **Same conditions:** one ruler grid (hash `d0721170…`) for all 24 runs; the same six operators in every arm; the
  pushed code (commit `0ddb29c`, no local changes); all seven test files passed before the start.
- **Numbers reproduced:** all 24 AULC values recomputed from the raw trials match the report exactly.
- **One note on the report:** its bias averages over all scored checkpoints, including the final one (11 checkpoints).
  The recomputation over the ten environment checkpoints gives slightly different values, as expected.

## What the results show

1. **More critic updates made both architectures learn faster.** With two critics, success at 4 000 steps rose from 31 to
   96 %, and AULC rose in all six pairs. The ensemble gained in four of six pairs (31 → 63 % at 4 000 steps). All arms
   end at 98–100 %, so the gain lies in speed.
2. **The two critics gained more than the ensemble** (interaction −13.9 points, 2 of 6 pairs). At G = 20, the ensemble
   was not better than two critics (−9.6 points). REDQ's prediction, that the ensemble gains and two critics do not, was
   not confirmed.
3. **The two critics' bias did not grow with G.** Late in training, it is near zero at G = 20 (+0.00) and slightly
   positive at G = 2 (+0.08; higher than the ensemble's in all six pairs, p 0.031). The ensemble's bias is near zero at
   both ratios. One sign of over-estimation remains: at G = 20, the two critics' estimates exceed 1 in 10 % of the
   evaluated steps (1.4 % at G = 2), and the learner's largest predicted Q is 1.32 instead of 0.71. It did not harm
   learning.
4. **Effort and convergence follow the speed.** The stop rule would have stopped the two critics at a median of 5 186
   instead of 7 762 steps (5 of 6 pairs sooner, sign p 0.22, descriptive), and their operator time fell from 34 to 28 %.
   For the ensemble, neither changed clearly (7 384 against 7 108 steps; 27 against 31 %).
5. **The price is computing time.** A G = 20 run took 2.1–3.3 hours for 10 000 environment steps instead of 0.4–0.6
   (two runs side by side on one RTX 5090), about five times as much learner time per environment step. On a real robot
   at 10 Hz, 10 000 steps are about 17 minutes, so at G = 20 the learner, not the robot, would set the pace on this GPU.

### Reading, fixed before the runs

| outcome (from `extension_study_plan.md` § 5) | observed? |
|---|---|
| the ensemble gains, two critics gain less or lose, and the two critics' bias grows while the ensemble's stays near 0 | **no** |
| both gain alike, and neither bias grows: with demonstrations, 50/50 batches and layer-normalised critics, two critics are already stable at G = 20 | **yes, and the two critics even gained more** |
| neither gains: the update ratio is not the bottleneck | no: both gained |
| the two critics diverge or over-estimate and lose, and the ensemble does not gain | no |

**Consequence for the thesis.** Chapter 2 names REDQ's high update ratio as the first reason why an ensemble may help,
and Sec. 6.2 said that it was not tested. It is now tested: in HIL-SERL with demonstrations, the first reason does not
apply, because two critics are already stable at G = 20. The ensemble remains justified by its other uses, above all the
uncertainty signal that asking needs and the warm start's speed (Sec. 6.2). The ladder of Sec. 6.3 already showed that
more learner updates per environment step speed up learning (0.45 → 1 learner step). The pilot shows that this lever
goes further, for both architectures.

## The bias measure

The measure fixed in advance averages the bias over the checkpoints. At early checkpoints, a run often has only one or
two successful ruler trials, so a single trial sets the value (two critics at G = 2: +4.7 at 3 000 steps, see the
graph). The arm means of this measure (+0.40, +0.00, +0.03, +0.16) are therefore dominated by early checkpoints and by
two experts' runs. Pooled over the last three checkpoints, where nearly every trial succeeds, the bias is +0.08, −0.00,
−0.00 and +0.00. The thesis should use the late, pooled value and say why.

## Limits

- Six pairs, one seed, careful operators, the cuboid and no warm start. No contrast survives Holm's correction; the
  two critics' gain from G = 20 is consistent (6 of 6 pairs), not confirmed.
- The ruler measures success with the most likely action, as everywhere in the thesis.
- The bias is measured on the frozen policy's own ruler trials, not on REDQ's on-policy Monte Carlo returns.
- At 10 000 steps every arm reaches 98–100 %. The pilot says nothing about harder tasks such as the hex peg, or about
  asking and grading at G = 20.

## What to do next

1. **Thesis** (about half a page, plus the figure if space allows; 1 page is left): Ch. 2, end of "Why an ensemble may
   help" (the first reason is now tested); Ch. 3 and appendix (G = 2 for the critics, 1 for the actor); Sec. 6.2, a new
   paragraph and the H2 answer; Ch. 7, the H2 verdict, the discussion of the ensemble and the outlook (the item "A higher
   update ratio" becomes a result; a new item: asking and grading at G = 20).
2. **The sampled-action test** ran before the pilot (1 December, 13:04–18:06); its launcher then started the pilot. Its archive arrived separately: [sampled_ruler_results.md](sampled_ruler_results.md). It decides the reserve runs (6–11 December).
3. **Learning course and inventory:** `docs/learn/07_whats_new_since_september.md`, `data_inventory.md` § 3f.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:U1 START -->
### Every run: Update-ratio pilot: two critics and the ensemble at 2 and 20 critic updates per step

*24 runs, 24 with a ruler result; second machine, revised platform, cuboid; careful operators: 3 experts and 3 intermediates, 1 seed; 6 demonstrations; no warm start; one actor update per environment step in every arm; fixed budget of 10 000 environment steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Update-ratio pilot: two critics and the ensemble at 2 and 20 critic updates per step](figures/curves/U1.png)

*Update-ratio pilot: two critics and the ensemble at 2 and 20 critic updates per step (second machine, revised platform, cuboid; 6 runs per line). Mean over the runs ± 1 standard deviation.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 10 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); no warm start. A checkpoint is saved every 1 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy, no operator; grid `d0721170`). *AULC* = mean success over one grid for every run: the checkpoints every 1 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy.

**Arms** (means over the runs; AULC and success at the end from the ruler, i.e. the deterministic policy without an operator; *help* = operator share of all training steps; *unaided in training* = last 6 000 steps, stochastic policy)

| arm | runs | AULC | AULC min–max | success at the end | seed spread (AULC) | operator steps until the would-be stop | runs without one | help | unaided in training | final temperature |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 critics, G = 20 (`hilserl-g20`) | 6 | 83.7 % | 70 %–99 % | 100.0 % | – | 2 266 | 0 | 28 % | 93 % | 0.0007 |
| ensemble, G = 20 (`ens-g20`) | 6 | 74.1 % | 54 %–97 % | 98.1 % | – | 2 360 | 0 | 27 % | 87 % | 0.0006 |
| ensemble, G = 2 (`ens`) | 6 | 61.3 % | 44 %–79 % | 100.0 % | – | 2 430 | 0 | 31 % | 85 % | 0.0007 |
| 2 critics, G = 2 (`hilserl`) | 6 | 57.0 % | 40 %–72 % | 100.0 % | – | 2 956 | 0 | 34 % | 79 % | 0.0008 |


**Noise check** (pairs = same operator and seed in both arms; mean difference of AULC in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference; two seeds of one operator are not independent operators, see the results document for the test on the six operator means)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble, G = 20 vs 2 critics, G = 20 | 6 | 2 / 4 / 0 | -9.6 pp | 0.688 | 0.531 | -4.2 pp (dropped exp00 s0: -36.7 pp) | driven by one pair: without it the difference shrinks or reverses |
| ensemble, G = 20 vs ensemble, G = 2 | 6 | 4 / 2 / 0 | +12.8 pp | 0.688 | 0.156 | +8.4 pp (dropped exp01 s0: +34.4 pp) | not distinguishable |
| 2 critics, G = 20 vs 2 critics, G = 2 | 6 | 6 / 0 / 0 | +26.7 pp | 0.031 | 0.031 | +21.8 pp (dropped exp02 s0: +51.1 pp) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, G = 2 vs 2 critics, G = 2 | 6 | 3 / 3 / 0 | +4.3 pp | 1.000 | 0.688 | -2.0 pp (dropped exp02 s0: +35.6 pp) | driven by one pair: without it the difference shrinks or reverses |

**Pair by pair** (AULC in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble, G = 20 vs 2 critics, G = 20 | exp00 s0: 62/99, exp01 s0: 97/82, exp02 s0: 88/94, int00 s0: 78/70, int01 s0: 54/84, int02 s0: 66/72 |
| ensemble, G = 20 vs ensemble, G = 2 | exp00 s0: 62/56, exp01 s0: 97/62, exp02 s0: 88/79, int00 s0: 78/44, int01 s0: 54/60, int02 s0: 66/67 |
| 2 critics, G = 20 vs 2 critics, G = 2 | exp00 s0: 99/72, exp01 s0: 82/70, exp02 s0: 94/43, int00 s0: 70/59, int01 s0: 84/40, int02 s0: 72/58 |
| ensemble, G = 2 vs 2 critics, G = 2 | exp00 s0: 56/72, exp01 s0: 62/70, exp02 s0: 79/43, int00 s0: 44/59, int01 s0: 60/40, int02 s0: 67/58 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none. *Ruler check*: the first checkpoint from which the ruler solves at least 8 of its 9 poses twice in a row; it does not depend on the stop rule (the runs train their whole budget), but it uses the deterministic policy.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) | ruler check: reached | ruler check: median |
|---|---|---|---|---|---|---|---|---|---|
| 2 critics, G = 20 (`hilserl-g20`) | 6 | 6 | 4 | 5 186 | 5 012–9 892 | 6 244 | expert 5 094 (3/3), intermediate 7 094 (3/3) | 6 of 6 (1 already at the first checkpoint) | 3 500 |
| ensemble, G = 20 (`ens-g20`) | 6 | 6 | 2 | 7 384 | 5 008–9 100 | 6 955 | expert 5 048 (3/3), intermediate 7 807 (3/3) | 6 of 6 | 5 000 |
| ensemble, G = 2 (`ens`) | 6 | 6 | 2 | 7 108 | 5 070–9 287 | 6 850 | expert 7 035 (3/3), intermediate 7 228 (3/3) | 6 of 6 | 5 000 |
| 2 critics, G = 2 (`hilserl`) | 6 | 6 | 1 | 7 762 | 5 282–9 020 | 7 646 | expert 7 783 (3/3), intermediate 7 740 (3/3) | 6 of 6 | 5 000 |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble, G = 20 vs 2 critics, G = 20 | 6 | 1 / 2 / 3 | 0 / 0 | −711 | 1.000 | 0.750 | −86, p 1.000 (dropped int01 s0: −3 833) | not distinguishable |
| ensemble, G = 20 vs ensemble, G = 2 | 6 | 2 / 2 / 2 | 0 / 0 | −105 | 1.000 | 1.000 | +375, p 1.000 (dropped int02 s0: −2 508) | not distinguishable |
| 2 critics, G = 20 vs 2 critics, G = 2 | 6 | 3 / 1 / 2 | 0 / 0 | +1 402 | 0.625 | 0.250 | +881, p 1.000 (dropped exp02 s0: +4 008) | not distinguishable |
| ensemble, G = 2 vs 2 critics, G = 2 | 6 | 3 / 2 / 1 | 0 / 0 | +796 | 1.000 | 0.625 | +165, p 1.000 (dropped exp02 s0: +3 950) | not distinguishable |

*The same comparisons with the ruler check* (first of two checkpoints in a row with at least 8 of 9 poses solved; every run has the same checkpoints, so equal values tie; *not converged* = never reached it):

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble, G = 20 vs 2 critics, G = 20 | 6 | 1 / 3 / 2 | 0 / 0 | −1 667 | 0.625 | 0.375 | −1 000, p 1.000 (dropped exp00 s0: −5 000) | not distinguishable |
| ensemble, G = 20 vs ensemble, G = 2 | 6 | 3 / 1 / 2 | 0 / 0 | +333 | 0.625 | 0.875 | +1 200, p 0.250 (dropped int01 s0: −4 000) | not distinguishable |
| 2 critics, G = 20 vs 2 critics, G = 2 | 6 | 5 / 0 / 1 | 0 / 0 | +2 167 | 0.062 | 0.062 | +1 800, p 0.125 (dropped exp00 s0: +4 000) | suggestive, not significant |
| ensemble, G = 2 vs 2 critics, G = 2 | 6 | 2 / 3 / 1 | 0 / 0 | +167 | 1.000 | 0.938 | −400, p 0.625 (dropped exp02 s0: +3 000) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (*ruler per grid point*: one digit per checkpoint = poses solved out of 9, from the first environment-step checkpoint to the end; *help* = operator share of all training steps; *unaided in training* = share of the episodes in the last 6 000 steps solved without a takeover by the stochastic policy)

| run | tier | seed | AULC | success at the end | ruler per grid point | how it ended | steps to convergence | ruler check | help | takeovers | first success without help | unaided in training | final temperature | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl-g20_exp00_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (1 000–10 000) | whole budget; would-be stop at 5 106 | 5 106 | ≤ 1 000 | 21 % | 100 | 1 369 | 95 % | 0.0007 |  |
| `hilserl-g20_exp01_s0` | expert | 0 | 82.2 % | 100.0 % | `0299999999` (1 000–10 000) | whole budget; would-be stop at 5 094 | 5 094 | 3 000 | 28 % | 132 | 2 337 | 89 % | 0.0007 |  |
| `hilserl-g20_exp02_s0` | expert | 0 | 94.4 % | 100.0 % | `6799999999` (1 000–10 000) | whole budget; would-be stop at 5 012 | 5 012 | 3 000 | 24 % | 97 | 1 248 | 95 % | 0.0007 |  |
| `hilserl-g20_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (1 000–10 000) | whole budget; would-be stop at 9 892 | 9 892 | 4 000 | 31 % | 85 | 3 568 | 90 % | 0.0008 |  |
| `hilserl-g20_int01_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0769999999` (1 000–10 000) | whole budget; would-be stop at 5 267 | 5 267 | 4 000 | 38 % | 89 | 2 871 | 91 % | 0.0008 |  |
| `hilserl-g20_int02_s0` | intermediate | 0 | 72.2 % | 100.0 % | `0407999999` (1 000–10 000) | whole budget; would-be stop at 7 094 | 7 094 | 5 000 | 28 % | 71 | 2 426 | 96 % | 0.0007 |  |
| `ens-g20_exp00_s0` | expert | 0 | 62.2 % | 100.0 % | `0240599999` (1 000–10 000) | whole budget; would-be stop at 7 447 | 7 447 | 6 000 | 35 % | 158 | 3 401 | 75 % | 0.0006 | 158 takeovers logged; 36 flagged by the filters but kept (this mode only logs them); by outcome_filter 12, safety_veto 24 |
| `ens-g20_exp01_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (1 000–10 000) | whole budget; would-be stop at 5 008 | 5 008 | 2 000 | 25 % | 109 | 1 039 | 93 % | 0.0006 | 109 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by safety_veto 20, outcome_filter 3 |
| `ens-g20_exp02_s0` | expert | 0 | 87.8 % | 100.0 % | `0799999999` (1 000–10 000) | whole budget; would-be stop at 5 048 | 5 048 | 3 000 | 18 % | 85 | 1 952 | 95 % | 0.0007 | 85 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 8 |
| `ens-g20_int00_s0` | intermediate | 0 | 77.8 % | 100.0 % | `0484999999` (1 000–10 000) | whole budget; would-be stop at 7 320 | 7 320 | 5 000 | 32 % | 87 | 322 | 88 % | 0.0006 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 87 takeovers logged; 31 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 13 |
| `ens-g20_int01_s0` | intermediate | 0 | 54.4 % | 88.9 % | `0007378699` (1 000–10 000) | whole budget; would-be stop at 9 100 | 9 100 | 9 000 | 30 % | 98 | 2 408 | 81 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 98 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 6 |
| `ens-g20_int02_s0` | intermediate | 0 | 65.6 % | 100.0 % | `0005999999` (1 000–10 000) | whole budget; would-be stop at 7 807 | 7 807 | 5 000 | 25 % | 77 | 5 718 | 88 % | 0.0007 | 77 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 7 |
| `ens_exp00_s0` | expert | 0 | 55.6 % | 100.0 % | `0100499999` (1 000–10 000) | whole budget; would-be stop at 7 180 | 7 180 | 6 000 | 26 % | 134 | 2 086 | 75 % | 0.0007 | 134 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 9 |
| `ens_exp01_s0` | expert | 0 | 62.2 % | 100.0 % | `0101999999` (1 000–10 000) | whole budget; would-be stop at 7 035 | 7 035 | 5 000 | 33 % | 142 | 1 761 | 82 % | 0.0006 | 142 takeovers logged; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 26, safety_veto 15 |
| `ens_exp02_s0` | expert | 0 | 78.9 % | 100.0 % | `0629999999` (1 000–10 000) | whole budget; would-be stop at 5 070 | 5 070 | 4 000 | 39 % | 155 | 2 801 | 89 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 155 takeovers logged; 44 flagged by the filters but kept (this mode only logs them); by safety_veto 19, outcome_filter 25 |
| `ens_int00_s0` | intermediate | 0 | 44.4 % | 100.0 % | `0000409999` (1 000–10 000) | whole budget; would-be stop at 9 287 | 9 287 | 7 000 | 29 % | 100 | 5 279 | 87 % | 0.0006 | 100 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by safety_veto 4, outcome_filter 9 |
| `ens_int01_s0` | intermediate | 0 | 60.0 % | 100.0 % | `0000999999` (1 000–10 000) | whole budget; would-be stop at 7 228 | 7 228 | 5 000 | 26 % | 82 | 2 860 | 89 % | 0.0007 | 82 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 12, safety_veto 10 |
| `ens_int02_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0016899999` (1 000–10 000) | whole budget; would-be stop at 5 299 | 5 299 | 5 000 | 33 % | 87 | 3 236 | 86 % | 0.0007 | 87 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 7 |
| `hilserl_exp00_s0` | expert | 0 | 72.2 % | 100.0 % | `0047999999` (1 000–10 000) | whole budget; would-be stop at 5 282 | 5 282 | 5 000 | 31 % | 138 | 3 283 | 83 % | 0.0008 |  |
| `hilserl_exp01_s0` | expert | 0 | 70.0 % | 100.0 % | `0019899999` (1 000–10 000) | whole budget; would-be stop at 7 783 | 7 783 | 4 000 | 33 % | 149 | 3 719 | 77 % | 0.0008 |  |
| `hilserl_exp02_s0` | expert | 0 | 43.3 % | 100.0 % | `0011019999` (1 000–10 000) | whole budget; would-be stop at 9 020 | 9 020 | 7 000 | 45 % | 175 | 4 989 | 62 % | 0.0008 |  |
| `hilserl_int00_s0` | intermediate | 0 | 58.9 % | 100.0 % | `0000899999` (1 000–10 000) | whole budget; would-be stop at 7 426 | 7 426 | 5 000 | 33 % | 88 | 5 379 | 86 % | 0.0008 |  |
| `hilserl_int01_s0` | intermediate | 0 | 40.0 % | 100.0 % | `0000009999` (1 000–10 000) | whole budget; would-be stop at 8 625 | 8 625 | 7 000 | 32 % | 88 | 6 622 | 83 % | 0.0007 |  |
| `hilserl_int02_s0` | intermediate | 0 | 57.8 % | 100.0 % | `0000889999` (1 000–10 000) | whole budget; would-be stop at 7 740 | 7 740 | 5 000 | 31 % | 88 | 3 651 | 84 % | 0.0007 |  |

<!-- RUNS:U1 END -->

<!-- RUNS:U0 START -->
### Every run: Update-ratio pilot, smoke test (four arms once, 1 500 steps)

*4 runs, 4 with a ruler result; second machine, revised platform, cuboid; one careful expert, seed 0, 1 500 environment steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

*Note:* smoke test: checks the new code paths and measures each arm's speed, not a result.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 1 500 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); no warm start. A checkpoint is saved every 500 environment steps, plus one at the end; all are scored with 5 trials each (5 start poses (lateral offsets -16 to +16 mm in 8 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy, no operator; grid `83236040`). *AULC* = mean success over one grid for every run: the checkpoints every 500 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ens-g20 (`ens-g20`) | 1 | 0 % | 0 %–0 % | 0 % | – | 33 % | – |
| ens (`ens`) | 1 | 7 % | 7 %–7 % | 0 % | – | 34 % | – |
| hilserl-g20 (`hilserl-g20`) | 1 | 20 % | 20 %–20 % | 60 % | – | 43 % | – |
| HIL-SERL (`hilserl`) | 1 | 0 % | 0 %–0 % | 0 % | – | 32 % | – |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

Not available for this campaign: 4 smoke test (cap below 5 000 steps).

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ens-g20_exp00_s0` | expert | 0 | 0 % | 0 % | `000` (499–1 493) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 1 485 | 33 % | 20 | – | never solved a ruler pose; no success without help in training; 20 takeovers logged; 4 flagged by the filters but kept (this mode only logs them); by outcome_filter 4 |
| `ens_exp00_s0` | expert | 0 | 7 % | 0 % | `020` (499–1 481) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 1 475 | 34 % | 19 | – | no success without help in training; 19 takeovers logged; 5 flagged by the filters but kept (this mode only logs them); by outcome_filter 4, safety_veto 1 |
| `hilserl-g20_exp00_s0` | expert | 0 | 20 % | 60 % | `005` (499–1 379) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 1 367 | 43 % | 25 | – | best window and last checkpoint differ by 40 pp; no success without help in training |
| `hilserl_exp00_s0` | expert | 0 | 0 % | 0 % | `000` (499–1 474) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 1 467 | 32 % | 19 | – | never solved a ruler pose; no success without help in training |

<!-- RUNS:U0 END -->
