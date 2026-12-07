# The first machine's last two campaigns: the novice test and the ladder

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Novice test: score, filters and imitation one at a time:** 36 runs, 1 without a result (1 crashed, no result). Success differences that hold pair by pair and without the most extreme pair: score + imitation vs keep everything (-57.4 pp, 0/6/0); imitation only vs keep everything (-52.5 pp, 0/6/0). Driven by a single pair (shrinks or reverses without it): hard filters only vs keep everything (+13.3 pp, 3/2/0). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 12 of 35 valid runs converged; 5 of 5 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Ladder: HIL-SERL from the original platform to the new stack:** 27 runs, all with a result. Driven by a single pair (shrinks or reverses without it): + one update per step (new stack) vs + mini-evaluation (+34.6 pp, 3/0/0); new stack without channel vs + one update per step (new stack) (-9.9 pp, 0/1/2); new stack with rolling stop vs + one update per step (new stack) (-3.7 pp, 1/1/1). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 26 of 27 valid runs converged; 4 of 4 comparisons show no clear difference; 2 not compared (different stop rules or caps). *Budget and measurement:* cap 30 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Novice test: filters and score without imitation](figures/curves/NT-a.png)

*Novice test: filters and score without imitation (first machine, original platform; runs per line: keep everything 6, hard filters only 5, score as replay priority only 6). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Novice test: the arms with imitation](figures/curves/NT-b.png)

*Novice test: the arms with imitation (first machine, original platform; 6 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Ladder: HIL-SERL from the original to the revised platform](figures/curves/LAD-a.png)

*Ladder: HIL-SERL from the original to the revised platform (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Ladder: the revised platform without one change](figures/curves/LAD-b.png)

*Ladder: the revised platform without one change (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
<!-- RUNS-SUMMARY END -->

*Written 2026-11-14 from the raw runs* (`results/first_machine/campaigns/`, received as
`first_machine_runs_slim_2026-11-14.tgz`). Both campaigns ran 1–6 Nov, before the ensemble-fix ablation. Until now the
docs listed both as "not run".

| campaign | runs | question | answer |
|---|---|---|---|
| novice test (`quality_novice_ablation`) | 24 new + 12 copied | which part of the perfect-score arms collapses the novice: the score, the hard filters or the imitation loss? | **the imitation loss** |
| ladder (`synthetic_suite`, `L0`–`L5`, `X_*`) | 27 + stage 0 | which new-stack change removes the slow start? | **rotation control first, one update per step second** |

---

## 1. The novice test

### What it tested

The perfect-score campaign (C11) found that novices collapse in the quality arms:
- ensemble extended: 65 %;
- perfect score: 32 %;
- asks + perfect score: 36 %.

Its log concluded that "even a perfect score amplifies operator dependence". But the quality arms changed three
things at once:
1. the score;
2. the default hard filters (the outcome filter drops every takeover of a failed episode);
3. an imitation loss of weight 0.1.

The test separates them (design: [docs/novice_ablation.md](../novice_ablation.md)). It used novices only, the three
operators of C11 and 2 seeds.

### Results

Each arm has 6 runs; filter-only has 5 (one crashed). "Paired" compares the same operator and seed with ensemble
extended (wins / losses / ties, exact sign test).

| arm | score | hard filters | imitation | ruler | last checkpoint | converged | takeovers dropped | paired with ensemble extended |
|---|---|---|---|---|---|---|---|---|
| ensemble extended (`logged`) | – | – | – | 65.4 % | 87.0 % | 4 / 6 | none (see note) | – |
| perfect score as in C11 (`quality-oracle`) | oracle | yes | 0.1 | 31.5 % | 20.4 % | 0 / 6 | 97.6 % | −34.0 (2 / 4 / 0, p 0.69) |
| score, no filters (`oracle-nofilter`) | oracle | – | 0.1 | **8.0 %** | 1.9 % | 0 / 6 | 0 % | −57.4 (0 / 6 / 0, **p 0.031**) |
| score only, as replay priority (`oracle-nobc`) | oracle | – | – | 67.9 % | 70.4 % | 3 / 6 | 0 % | +2.5 (2 / 3 / 1, p 1.00) |
| filters only (`filter-only`) | – | yes | – | 80.0 % | 100 % | 5 / 5 | 94.4 % | +13.3 (3 / 2 / 0, p 1.00) |
| imitation only (`bc-only`) | – | – | 0.1 | **13.0 %** | 9.3 % | 0 / 6 | 0 % | −52.5 (0 / 6 / 0, **p 0.031**) |

**Note on the dropped column.** The report gives 97.3 % for ensemble extended. That number is only what the filters
*would* have dropped. In this mode every takeover step goes straight to replay (`examples/train_aqi_rlpd.py:1076`); the
filters only write their verdict to the log. This is a display bug in `examples/novice_ablation_report.py`.

### Reading

The rule was fixed in advance: if the collapse needs the imitation loss, the result is about imitating corrections,
not about the score. That is what happened.

1. **The imitation loss alone collapses the novice:** 13 % against 65 %, 0 of 6 pairs better.
2. **Without the imitation loss, the perfect score does no harm:** 67.9 % against 65.4 %. Used only as a replay
   priority, it neither helps nor hurts the novice.
3. **The filters soften the collapse:** with imitation, the score reaches 31.5 % with filters and 8.0 % without. The
   outcome filter drops 94–98 % of a novice's takeovers, so there is little left to imitate.
4. **Filters alone did best** (80 %, every run converged), but on 5 pairs this is not significant (3 / 2).

The demonstration probe agrees. With 20 instead of 6 demonstrations:
- asks + perfect score, which has the imitation loss, reached 27 %;
- ensemble extended reached 60.5 %;
- asks 30 % reached 64.2 %.

So the novices' problem in C11 was copying their corrections, not grading them.

**What it changes:**
- "Even a perfect score amplifies operator dependence" is withdrawn.
- The correct statement: imitating a novice's corrections collapses the novice. Grading them as a replay priority
  changes nothing for the novice.
- For experts and intermediates, the perfect-score lift (85.8 → 94.1 %) still mixes the three parts. This test used
  novices only.

### Caveats

- **Six runs per arm.** Only the two collapses are significant (p 0.031).
- **Old and new runs mixed.** The 12 copied runs (ensemble extended and the original perfect-score arm) ran on 22–26
  Oct. The 24 new runs ran on 4–5 Nov, on newer code (`c0bc257`, new-stack features off). The commands are identical
  apart from the arm's own flags and `--checkpoint_keep` (25 against 10). More kept checkpoints give the ruler's best
  window more chances, which favours the new arms a little.
- The main reading does not depend on that mix. Among the new runs alone, imitation only (13 %) and the score without
  filters (8 %) are far below the score without imitation (67.9 %) and the filters alone (80 %).
- **One crash:** `filter-only_nov02_s1` hit the zero-norm-quaternion crash (`panda_peg_insert_gym_env.py:287`) before
  training. This is the same crash as E2HiL's on the second machine and `aqi-cf_nov02_s1` in C11.

---

## 2. The ladder

### What it tested

The ladder runs HIL-SERL on the original platform (`L0`) and adds the new-stack changes one at a time. Three more
settings each remove one change from the full stack (`X_*`).

The changes:
- **rot:** the operator can turn the peg;
- **box:** orientation limits;
- **chan:** the orientation takeover channel;
- **conv:** the stopping rule, a rolling window or a mini-evaluation;
- **utd:** one learner update per environment step.

Each setting has one operator per tier and one seed. This gives the direction of an effect, not its significance.

### Results

Table from `results/first_machine/campaigns/synthetic_suite/report.md`. This repo's `examples/synthetic_suite.py report`
regenerates the same table.

| setting | rot | box | chan | stop rule | utd | first unaided success (median env steps) | time-outs ≤ 10 k | operator share | ruler | last checkpoint | actor minutes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `L0_original` | – | – | – | rolling | async | 18 275 | 96 % | 0.55 | 72 % | 81 % | 46 |
| `L1_rotation` | x | – | – | rolling | async | 7 118 | 36 % | 0.47 | 73 % | 93 % | 23 |
| `L2_box` | x | x | – | rolling | async | 9 209 | 43 % | 0.38 | 75 % | 100 % | 24 |
| `L3_channel` | x | x | x | rolling | async | 6 811 | 42 % | 0.39 | 94 % | 100 % | 23 |
| `L4_evalconv` | x | x | x | mini-eval | async | 7 594 | 39 % | 0.41 | 63 % | 63 % | 25 |
| `L5_full` | x | x | x | mini-eval | 1 | 4 464 | 20 % | 0.38 | 97 % | 96 % | 36 |
| `X_nobox` | x | – | x | mini-eval | 1 | 4 642 | 21 % | 0.41 | 95 % | 89 % | 28 |
| `X_nochannel` | x | x | – | mini-eval | 1 | 7 246 | 22 % | 0.38 | 88 % | 100 % | 34 |
| `X_noeval` | x | x | x | rolling | 1 | 3 866 | 20 % | 0.44 | 94 % | 100 % | 38 |

**Why rotation matters.** Stage 0 on the same machine tested the operators alone on the cuboid (30 episodes each). In
the "rescue" test the operator takes over a peg that is already twisted.

| tier | solo, cannot turn | solo, can turn | rescue, cannot turn | rescue, can turn |
|---|---|---|---|---|
| expert | 97 % | 100 % | **13 %** | **100 %** |
| intermediate | 87 % | 100 % | **10 %** | **100 %** |
| novice | 40 % | 83 % | **7 %** | **70 %** |

### Reading

1. **Rotation control removes most of the slow start.**
   - First unaided success: 18 275 → 7 118 steps (−61 %).
   - Early time-outs: 96 → 36 %.
   - Actor time: halved.

   On the original platform an operator who takes over a twisted peg cannot untwist it (rescues 7–13 %), so most early
   takeovers end in a time-out and teach little.
2. **One update per step does the rest:** 7 594 → 4 464 steps (`L4` → `L5`); the ruler rose from 63 to 97 %. Each
   step costs more learner time (actor 25 → 36 min), so the saving in clock time is smaller than in steps.
3. **The box and the stopping rule do not speed up learning.**
   - Without the box: 4 642 steps, against 4 464 with the full stack.
   - With the rolling stop instead of the mini-evaluation: 3 866.
   - `L4`'s low ruler score (63 %; the intermediate scored 30 %) shows the mini-evaluation stop landing mid-swing.
4. **The channel is unclear.** Removing it slowed the full stack (7 246 against 4 464), but adding it on the
   asynchronous learner barely helped (9 209 → 6 811). One run per tier cannot settle this.

**What it changes:** the ladder answers the question the second machine left open:
- The new stack reaches the ceiling mainly because the operator can turn the peg, and because the learner makes one
  update per step instead of about 0.45.
- This explains why the old-stack differences (the slow first ensemble, the help from asking) shrink or vanish on the
  new stack. Those methods had room to help because the operator could not rescue.

### Caveats

- Three runs per setting, one seed. The confirmation stage (more seeds, the asking arm) was never run.
- `L0`–`L4` compare against `L0` in the same operators; `int00` and `nov00` here differ from the 3-per-tier rosters of
  other campaigns.
- "Ruler" is the best window of three checkpoints. With the early stop it can sit far from the last checkpoint (`L4`).

---

## 3. Consequences for the deck and the thesis

**Done on 14 Nov:**
- In the Siemens deck: backup 51 (exact numbers, the test's result instead of "planned", the takeovers kept
  counted in these runs' own logs); backup 52 (an expert kept about 110, not 200; the collapse came from imitation,
  not from the filter); the notes of pages 25 and 27.
- `examples/novice_ablation_report.py` reports "0 % (would 97 %)" for arms whose mode does not apply the filters.
  The corrected tables are in `results/analysis/outputs/first_machine_campaigns/`.

Before that, the list read:

- **Deck page 25, backup "a perfect score on the first machine", next-steps text:**
  - The novice test is no longer "planned".
  - The deck's backup card describes it as "experts and intermediates". It actually ran on novices.
  - Its answer is "imitating the corrections".
- **Backup numbers.** Backup 51's 86.0 % and 95.5 % come from rounded tier means; the exact values from the raw runs
  are 85.8 % and 95.7 %. The other rows match (94.1, 100, 100).
- **Thesis, quality chapter:** replace "a perfect score amplifies dependence" with the imitation result. Keep the
  limit: experts and intermediates were not tested.
- **Thesis, platform chapter:** the ladder is the evidence for why the new stack is at the ceiling.

## 4. Files

| what | where |
|---|---|
| raw runs | `results/first_machine/campaigns/quality_novice_ablation/`, `…/synthetic_suite/` |
| the machine's own reports | `…/quality_novice_ablation/report/novice_ablation.md`, `…/synthetic_suite/report.md` |
| how they ran | `…/_orchestrator_logs/first_machine_chain.sh` and `.out` (stage 0, roster audit, cell copy, novice test, ladder) |
| per-arm tier means from the raw runs | `results/analysis/outputs/first_machine_campaigns/tier_means_from_raw.txt` (script `fm_check_numbers.py`) |
| which campaigns were kept and why | `results/first_machine/campaigns/README.md` |

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:NT START -->
### Every run: Novice test: score, filters and imitation one at a time

*36 runs, 35 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.62 learner updates per environment step (checkpoint steps are learner steps, not environment steps); bc-only, filter-only, logged, oracle-nobc, oracle-nofilter, quality-oracle start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 20 (range 10–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| keep everything (`logged`) | 6 | 65 % | 33 %–89 % | 87 % | 41 % | 45 % | 20 702 |
| as in the campaign (score + filters + imitation) (`quality-oracle`) | 6 | 31 % | 4 %–78 % | 20 % | 19 % | 45 % | 17 831 |
| score + imitation (`oracle-nofilter`) | 6 | 8 % | 0 %–22 % | 2 % | 4 % | 38 % | 11 657 |
| score as replay priority only (`oracle-nobc`) | 6 | 68 % | 7 %–100 % | 70 % | 44 % | 47 % | 20 970 |
| hard filters only (`filter-only`) | 6 | 80 % | 67 %–89 % | 100 % | 4 % | 44 % | 17 405 |
| imitation only (`bc-only`) | 6 | 13 % | 0 %–26 % | 9 % | 15 % | 41 % | 15 675 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| as in the campaign (score + filters + imitation) vs keep everything | 6 | 2 / 4 / 0 | -34.0 pp | 0.688 | 0.156 | -23.7 pp (dropped nov01 s0: -85.2 pp) | within noise: smaller than the seed-to-seed spread |
| score + imitation vs keep everything | 6 | 0 / 6 / 0 | -57.4 pp | 0.031 | 0.031 | -51.1 pp (dropped nov01 s0: -88.9 pp) | consistent: holds pair by pair and without the most extreme pair |
| score as replay priority only vs keep everything | 6 | 2 / 3 / 1 | +2.5 pp | 1.000 | 0.875 | -8.1 pp (dropped nov00 s1: +55.6 pp) | no difference: under 3 pp on average |
| hard filters only vs keep everything | 5 | 3 / 2 / 0 | +13.3 pp | 1.000 | 0.625 | +2.8 pp (dropped nov00 s1: +55.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| imitation only vs keep everything | 6 | 0 / 6 / 0 | -52.5 pp | 0.031 | 0.031 | -48.1 pp (dropped nov00 s0: -74.1 pp) | consistent: holds pair by pair and without the most extreme pair |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| as in the campaign (score + filters + imitation) vs keep everything | nov00 s0: 19/85, nov00 s1: 37/33, nov01 s0: 4/89, nov01 s1: 78/48, nov02 s0: 26/78, nov02 s1: 26/59 |
| score + imitation vs keep everything | nov00 s0: 4/85, nov00 s1: 4/33, nov01 s0: 0/89, nov01 s1: 4/48, nov02 s0: 15/78, nov02 s1: 22/59 |
| score as replay priority only vs keep everything | nov00 s0: 85/85, nov00 s1: 89/33, nov01 s0: 56/89, nov01 s1: 100/48, nov02 s0: 70/78, nov02 s1: 7/59 |
| hard filters only vs keep everything | nov00 s0: 89/85, nov00 s1: 89/33, nov01 s0: 81/89, nov01 s1: 74/48, nov02 s0: 67/78 |
| imitation only vs keep everything | nov00 s0: 11/85, nov00 s1: 19/33, nov01 s0: 26/89, nov01 s1: 0/48, nov02 s0: 19/78, nov02 s1: 4/59 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: 1 crashed.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| keep everything (`logged`) | 6 | 4 | 33 637 | 30 114–34 196 | ≥ 34 884 | novice 33 637 (4/6) |
| as in the campaign (score + filters + imitation) (`quality-oracle`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |
| score + imitation (`oracle-nofilter`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |
| score as replay priority only (`oracle-nobc`) | 6 | 3 | > 39 518 | 21 732–39 037 | ≥ 34 905 | novice > 39 518 (3/6) |
| hard filters only (`filter-only`) | 5 | 5 | 29 089 | 21 954–38 852 | 30 201 | novice 29 089 (5/5) |
| imitation only (`bc-only`) | 6 | 0 | > 40 000 | – | ≥ 40 000 | novice > 40 000 (0/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| as in the campaign (score + filters + imitation) vs keep everything | 6 | 0 / 4 / 2 | 6 / 2 | −5 116 | 0.125 | 0.125 | −4 161, p 0.250 (dropped nov02 s0: −9 886) | suggestive, not significant |
| score + imitation vs keep everything | 6 | 0 / 4 / 2 | 6 / 2 | −5 116 | 0.125 | 0.125 | −4 161, p 0.250 (dropped nov02 s0: −9 886) | suggestive, not significant |
| score as replay priority only vs keep everything | 6 | 2 / 3 / 1 | 3 / 2 | −20 | 1.000 | 0.812 | −2 292, p 0.625 (dropped nov00 s1: +11 341) | not distinguishable |
| hard filters only vs keep everything | 5 | 3 / 2 / 0 | 0 / 1 | +3 660 | 1.000 | 0.438 | +1 514, p 1.000 (dropped nov01 s1: +12 242) | not distinguishable |
| imitation only vs keep everything | 6 | 0 / 4 / 2 | 6 / 2 | −5 116 | 0.125 | 0.125 | −4 161, p 0.250 (dropped nov02 s0: −9 886) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_nov00_s0` | novice | 0 | 85 % | 100 % | `0000083599` (12 000–20 250) | converged at 33 078 (mini-eval) | 33 078 | 33 079 | 44 % | 222 | 21 642 | copied from the perfect-score campaign (same runs); falls back after learning (1 checkpoint at least 4 poses below the best so far); 222 takeovers logged; 209 flagged by the filters but kept (this mode only logs them); by outcome_filter 175, safety_veto 34 |
| `logged_nov00_s1` | novice | 1 | 33 % | 100 % | `0300510009` (15 000–23 133) | budget reached, not converged | not converged (> 40 000) | 39 785 | 30 % | 199 | 31 153 | copied from the perfect-score campaign (same runs); best window and last checkpoint differ by 67 pp; 199 takeovers logged; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 155, safety_veto 37 |
| `logged_nov01_s0` | novice | 0 | 89 % | 100 % | `0010050789` (11 000–19 850) | converged at 31 919 (mini-eval) | 31 919 | 31 920 | 48 % | 233 | 16 620 | copied from the perfect-score campaign (same runs); 233 takeovers logged; 229 flagged by the filters but kept (this mode only logs them); by safety_veto 56, outcome_filter 173 |
| `logged_nov01_s1` | novice | 1 | 48 % | 56 % | `0000203175` (12 000–20 869) | converged at 34 196 (mini-eval) | 34 196 | 34 197 | 49 % | 263 | 13 818 | copied from the perfect-score campaign (same runs); 263 takeovers logged; 261 flagged by the filters but kept (this mode only logs them); by outcome_filter 216, safety_veto 45 |
| `logged_nov02_s0` | novice | 0 | 78 % | 100 % | `0001212669` (11 000–19 276) | converged at 30 114 (mini-eval) | 30 114 | 30 115 | 52 % | 231 | 19 762 | copied from the perfect-score campaign (same runs); 231 takeovers logged; 223 flagged by the filters but kept (this mode only logs them); by outcome_filter 178, safety_veto 45 |
| `logged_nov02_s1` | novice | 1 | 59 % | 67 % | `0001020376` (15 000–23 470) | budget reached, not converged | not converged (> 40 000) | 39 995 | 48 % | 289 | 33 195 | copied from the perfect-score campaign (same runs); 289 takeovers logged; 284 flagged by the filters but kept (this mode only logs them); by outcome_filter 236, safety_veto 48 |
| `quality-oracle_nov00_s0` | novice | 0 | 19 % | 56 % | `0000002005` (15 000–23 343) | budget reached, not converged | not converged (> 40 000) | 39 734 | 46 % | 282 | 7 163 | copied from the perfect-score campaign (same runs); best window and last checkpoint differ by 37 pp; 282 takeovers logged; 274 dropped; by outcome_filter 222, safety_veto 52 |
| `quality-oracle_nov00_s1` | novice | 1 | 37 % | 11 % | `5320001121` (15 000–23 338) | budget reached, not converged | not converged (> 40 000) | 39 713 | 47 % | 292 | 21 434 | copied from the perfect-score campaign (same runs); 292 takeovers logged; 283 dropped; by outcome_filter 223, safety_veto 60 |
| `quality-oracle_nov01_s0` | novice | 0 | 4 % | 0 % | `0010000000` (15 000–23 344) | budget reached, not converged | not converged (> 40 000) | 39 815 | 45 % | 277 | 23 874 | copied from the perfect-score campaign (same runs); 277 takeovers logged; 274 dropped; by safety_veto 40, outcome_filter 234 |
| `quality-oracle_nov01_s1` | novice | 1 | 78 % | 0 % | `6782002310` (15 000–23 290) | budget reached, not converged | not converged (> 40 000) | 39 832 | 40 % | 269 | 15 729 | copied from the perfect-score campaign (same runs); best window and last checkpoint differ by 78 pp; falls back after learning (7 checkpoints at least 4 poses below the best so far); 269 takeovers logged; 258 dropped; by outcome_filter 223, safety_veto 35 |
| `quality-oracle_nov02_s0` | novice | 0 | 26 % | 33 % | `0000030223` (15 000–23 290) | budget reached, not converged | not converged (> 40 000) | 39 976 | 41 % | 280 | 17 634 | copied from the perfect-score campaign (same runs); 280 takeovers logged; 272 dropped; by outcome_filter 233, safety_veto 39 |
| `quality-oracle_nov02_s1` | novice | 1 | 26 % | 22 % | `0211010232` (15 000–23 383) | budget reached, not converged | not converged (> 40 000) | 39 820 | 48 % | 300 | 18 029 | copied from the perfect-score campaign (same runs); 300 takeovers logged; 298 dropped; by outcome_filter 260, safety_veto 38 |
| `oracle-nofilter_nov00_s0` | novice | 0 | 4 % | 0 % | `000000000000000000001000` (1 000–23 161) | budget reached, not converged | not converged (> 40 000) | 39 945 | 40 % | 249 | – | no success without help in training; 249 takeovers logged |
| `oracle-nofilter_nov00_s1` | novice | 1 | 4 % | 0 % | `010000000000000000000000` (1 000–23 054) | budget reached, not converged | not converged (> 40 000) | 39 795 | 39 % | 255 | – | no success without help in training; 255 takeovers logged |
| `oracle-nofilter_nov01_s0` | novice | 0 | 0 % | 0 % | `000000000000000000000000` (1 000–23 036) | budget reached, not converged | not converged (> 40 000) | 39 907 | 39 % | 251 | 3 317 | never solved a ruler pose; 251 takeovers logged |
| `oracle-nofilter_nov01_s1` | novice | 1 | 4 % | 0 % | `00000001000000000000000` (1 000–22 905) | budget reached, not converged | not converged (> 40 000) | 39 765 | 34 % | 226 | – | no success without help in training; 226 takeovers logged |
| `oracle-nofilter_nov02_s0` | novice | 0 | 15 % | 11 % | `000000001100300000013001` (1 000–23 006) | budget reached, not converged | not converged (> 40 000) | 39 836 | 38 % | 252 | 11 657 | 252 takeovers logged |
| `oracle-nofilter_nov02_s1` | novice | 1 | 22 % | 0 % | `000000000001000000501000` (1 000–23 029) | budget reached, not converged | not converged (> 40 000) | 39 716 | 38 % | 251 | 37 916 | 251 takeovers logged |
| `oracle-nobc_nov00_s0` | novice | 0 | 85 % | 44 % | `000001000000000162368784` (1 000–23 377) | budget reached, not converged | not converged (> 40 000) | 39 872 | 48 % | 284 | 10 306 | best window and last checkpoint differ by 41 pp; falls back after learning (2 checkpoints at least 4 poses below the best so far); 284 takeovers logged |
| `oracle-nobc_nov00_s1` | novice | 1 | 89 % | 100 % | `0000000000010029789` (1 000–18 305) | converged at 28 659 (mini-eval) | 28 659 | 28 660 | 41 % | 184 | 20 970 | 184 takeovers logged |
| `oracle-nobc_nov01_s0` | novice | 0 | 56 % | 78 % | `000310000000000000000087` (1 000–23 340) | budget reached, not converged | not converged (> 40 000) | 39 801 | 46 % | 284 | 33 070 | 583 takeovers logged |
| `oracle-nobc_nov01_s1` | novice | 1 | 100 % | 100 % | `000000000000021003384999` (1 000–23 152) | converged at 39 037 (mini-eval) | 39 037 | 39 038 | 52 % | 297 | 29 481 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 297 takeovers logged |
| `oracle-nobc_nov02_s0` | novice | 0 | 70 % | 100 % | `0000000000000199` (1 000–15 010) | converged at 21 732 (mini-eval) | 21 732 | 21 733 | 44 % | 154 | 19 961 | 154 takeovers logged |
| `oracle-nobc_nov02_s1` | novice | 1 | 7 % | 0 % | `001000000000020000001000` (1 000–23 420) | budget reached, not converged | not converged (> 40 000) | 39 900 | 52 % | 326 | – | no success without help in training; 326 takeovers logged |
| `filter-only_nov00_s0` | novice | 0 | 89 % | 100 % | `0000000000010022699` (1 000–18 080) | converged at 28 877 (mini-eval) | 28 877 | 28 878 | 37 % | 173 | 15 641 | 173 takeovers logged; 168 dropped; by outcome_filter 137, safety_veto 31 |
| `filter-only_nov00_s1` | novice | 1 | 89 % | 100 % | `0000000100000001969` (1 000–18 370) | converged at 29 089 (mini-eval) | 29 089 | 29 090 | 41 % | 180 | 25 441 | 180 takeovers logged; 174 dropped; by outcome_filter 148, safety_veto 26 |
| `filter-only_nov01_s0` | novice | 0 | 81 % | 100 % | `000000000000000014515499` (1 000–23 048) | converged at 38 852 (mini-eval) | 38 852 | 38 853 | 47 % | 278 | 19 098 | 278 takeovers logged; 263 dropped; by safety_veto 39, outcome_filter 224 |
| `filter-only_nov01_s1` | novice | 1 | 74 % | 100 % | `1000000000011299` (1 000–15 070) | converged at 21 954 (mini-eval) | 21 954 | 21 955 | 45 % | 147 | 17 405 | 147 takeovers logged; 134 dropped; by outcome_filter 110, safety_veto 24 |
| `filter-only_nov02_s0` | novice | 0 | 67 % | 100 % | `00001000000001247459` (1 000–19 890) | converged at 32 235 (mini-eval) | 32 235 | 32 236 | 49 % | 241 | 1 553 | best window and last checkpoint differ by 33 pp; 241 takeovers logged; 223 dropped; by outcome_filter 174, safety_veto 49 |
| `filter-only_nov02_s1` | novice | 1 | – | – | – | crashed, no result | – (crashed) | – | – | – | – | crashed before training (zero-norm quaternion) |
| `bc-only_nov00_s0` | novice | 0 | 11 % | 0 % | `000300000000010000002100` (1 000–23 312) | budget reached, not converged | not converged (> 40 000) | 39 780 | 40 % | 254 | 8 537 | 254 takeovers logged |
| `bc-only_nov00_s1` | novice | 1 | 19 % | 0 % | `000000022100001001000000` (1 000–23 300) | budget reached, not converged | not converged (> 40 000) | 39 964 | 40 % | 262 | – | no success without help in training; 262 takeovers logged |
| `bc-only_nov01_s0` | novice | 0 | 26 % | 56 % | `000000012000002310000205` (1 000–23 318) | budget reached, not converged | not converged (> 40 000) | 39 923 | 40 % | 265 | 39 023 | 265 takeovers logged |
| `bc-only_nov01_s1` | novice | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 319) | budget reached, not converged | not converged (> 40 000) | 39 814 | 39 % | 255 | – | never solved a ruler pose; no success without help in training; 255 takeovers logged |
| `bc-only_nov02_s0` | novice | 0 | 19 % | 0 % | `000000200000111000203000` (1 000–23 386) | budget reached, not converged | not converged (> 40 000) | 39 873 | 44 % | 286 | 15 675 | 286 takeovers logged |
| `bc-only_nov02_s1` | novice | 1 | 4 % | 0 % | `000100000000000000000000` (1 000–23 390) | budget reached, not converged | not converged (> 40 000) | 39 900 | 44 % | 281 | – | no success without help in training; 281 takeovers logged |

<!-- RUNS:NT END -->

<!-- RUNS:LAD START -->
### Every run: Ladder: HIL-SERL from the original platform to the new stack

*27 runs, 27 with a ruler result; first machine; L0-L4 asynchronous learner, L5 and X_* one update per step. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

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
