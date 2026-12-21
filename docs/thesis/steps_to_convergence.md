# Steps to convergence

*Added on 1 December 2026, after all of these results were known. The metric, its tie rule and its comparisons were
not fixed beforehand and are not corrected for the number of comparisons. Treat them as descriptive: they support the
planned measures but do not replace them. The results are local and are not in the public specifications.*

## 1. Summary

**What it measures.** *Steps to convergence* is the environment step at which a run first met its own campaign's stop
rule. In the fixed-budget studies (phase 3 and the update-ratio pilot), the rule does not stop the run; its recorded
*would-be stop* counts. A run that reached its step limit (*cap*) without meeting the rule **did not converge**. It
ranks later than every run that did.

**Where it applies.** It was calculated for all 44 campaigns and test groups (1 408 different runs):
- 1 158 runs converged and 201 did not converge by their cap;
- 49 runs are left out: 24 smoke tests, 9 that never ran, 5 without a training record, 5 that diverged (NaN), 3 that
  crashed, 2 without a ruler result and 1 that was cut short.

Every results document now has this metric for each run (a new column), for each arm and for each comparison.

**What it shows** (*sooner / later / tie* over pairs of the same operator and seed; p = exact sign test):

1. **Asking usually delays convergence compared with letting the operator decide.**
   - It was clearly later in both final-study campaigns: harder 1 / 10 / 1 (p 0.012) and standard 1 / 9 / 2 (p 0.021),
     by about 2 300–2 500 steps on average.
   - It was also later in the first asking experiment (4 / 14 / 0, p 0.031; louder trigger 1 / 15 / 2, p < 0.001).
   - Phase 3 points the same way (1 / 7 / 4, p 0.070). The comprehensive study points the other way, but not
     significantly (asks 55 %: 7 / 1 / 4, p 0.070).
2. **In the final study and phase 3, asking converged sooner than random requests:** 8 / 1 / 3 (p 0.039) in the harder
   campaign, 7 / 0 / 4 (p 0.016) in the standard one, and 8 / 1 / 3 (p 0.039) in phase 3.
   - This is not proof that asking picks better moments: in phase 3, the random requests were not matched in number
     (29 against 44 % of steps requested).
   - Earlier studies show no clear difference between asking and random requests.
3. **Ensemble against HIL-SERL: the direction depends on the platform.**
   - *Original platform:* the first ensemble converged later (1 / 11 / 0, p 0.006), and 5 of its 12 runs did not
     converge at all. The fixed ensemble shows no clear difference (6 / 11 / 1, p 0.33).
   - *Revised platform:* the ensemble converged sooner in the ablation (6 / 0 / 6, p 0.031; with a warm start 9 / 0 / 3,
     p 0.004) and in the standard final campaign (8 / 1 / 2, p 0.039). The other comparisons are not significant.
4. **Grading shows no clear effect on steps to convergence.**
   - Discarding by the behavioural score is not clearly faster or slower than keeping or imitating every correction,
     in any study that tested it.
   - This includes phase 3 (discard against imitate all: 3 / 5 / 4, p 0.73), where discarding still has the higher
     AULC. So the AULC gain does not come from discarding consistently converging sooner. The ruler check shows one
     possible source: 2 of 12 imitate-all runs never reach it, but every run with discarding does.
5. **Imitation depends on the study.**
   - *Phase 1 (cuboid, revised platform):* it converges sooner than no imitation, 8 / 1 / 3 with careless operators
     (p 0.039) and 10 / 1 / 1 with careful ones (p 0.012).
   - *Novice test (original platform):* none of the 6 imitation-only runs converged, against 4 of 6 without imitation
     (0 / 4 / 2, p 0.125).
   - *Phase 3 (hex peg):* the stop rule points the same way as phase 1 (careless 7 / 1 / 4, p 0.070). The ruler check shows
     no difference (5 / 5 / 2, p 1.00), and 2 of 12 imitate-all runs never reach it.
6. **In phase 3, AQI with careful operators converges sooner than HIL-SERL:** 11 / 0 / 1 (p < 0.001), and 10 / 0 / 2
   (p 0.002) on the ruler check. With careless operators the difference is not significant (7 / 3 / 2, p 0.34; ruler
   check 9 / 2 / 1, p 0.065).
7. **Clearly slow methods:**
   - HiRIL, in all 9 pairs (p 0.004). 4 of its 9 runs did not converge; its requests were too short for the operator
     to answer.
   - The perfect score combined with asking on the original platform: none of its 18 runs converged.

**Caveat for points 5 and 6.** "Converged" is based on the policy's **most likely** action, from the poses of the
mini-evaluation or the ruler. In phase 3, imitation runs pass this test but almost never succeed unaided late in
training, when their actions are sampled ([phase3_results.md](phase3_results.md) § 4). An imitation run can therefore
count as converged while the policy that acts in training is still unreliable. The sampled-action test
([../sampled_ruler.md](../sampled_ruler.md)) checks one possible reason.

## 2. Exact definition

| case | value |
|---|---|
| the run met its stop rule | the environment step recorded at that moment (`CONVERGED.json`, `.done` or the manifest) |
| fixed-budget run | its would-be stop (`WOULD_STOP.json`); the run continues to its budget |
| the run reached its cap without meeting the rule | **not converged**: later than any run that converged. It counts with its cap in means and medians, so these are lower bounds (`≥` or `>`) |
| left out | diverged (NaN), crashed, never ran, cut short, no ruler result, no training record, or smoke tests (cap below 5 000 steps) |

**The stop rules:**
- *Original platform:* at least 90 % of the last 20 training episodes solved without help, then a mini-evaluation of
  at least 60 %.
- *Revised platform (from step L4 of the ladder on):* a mini-evaluation of at least 60 % (3 of 5 poses) twice in a row.
  The first one runs at the end of an episode after step 3 000, once the policy has succeeded without help. The next
  ones follow at least 2 000 steps apart. **So no run can converge before about step 5 000.** The tables count the
  runs *at the earliest check*, where the metric cannot show who learned faster.
- *Fixed-budget studies:* the revised rule, recorded but not used to stop the run.

**Comparisons.** Pairs have the same operator and seed.
- **Order:** a run that converged beats one that did not. If neither converged, the pair is a tie.
- **Tie rule:** differences below **half the interval between two mini-evaluations (1 000 steps)** are ties. With the
  original rule, which is checked after every episode, the limit is **one episode (300 steps)**. Smaller differences
  mainly show when an episode happened to end, and an arm with shorter episodes reaches every check slightly earlier.
- **Never compared:** runs with different stop rules or caps. This affects two ladder comparisons.
- **Tests:** exact sign test. The Wilcoxon test uses the same ties and counts runs that did not converge with their
  cap. Each comparison is repeated without its most extreme pair. Runs of the same operator are not fully independent.
- **How much the tie rule matters:** the generated section below lists every comparison that changes between
  significant and not significant without it.

**Ruler check (fixed-budget studies only).** This is the first checkpoint of two in a row at which the ruler solves at
least 8 of 9 poses. It uses the same ten checkpoints in every run and does not depend on the stop rule, so it is the
better check there. If the first checkpoint already counts, the true value is at or before it (`≤`). Checkpoint steps
count learner updates, which are 1.00–1.06 per environment step. Earlier studies have no ruler check, because the stop
rule ended their runs or the original platform's checkpoints cannot be matched to environment steps.

## 3. How to use it

- **Compare only within one campaign.** Between platforms, the rule, the learner and the robot's control all changed,
  so for example 30 000 steps on the original platform and 9 000 on the revised one do not compare.
- **Give the number of converged runs with every median or mean.** In the three largest asking studies on the original
  platform, 36–62 % of the runs did not converge.
- **It is not a measure of quality or of operator effort.** A 60 % mini-evaluation is a low bar, and some hex runs of
  phase 2 stopped with ruler success of only 33–52 %. Report it together with success, AULC and operator steps.

| question | use |
|---|---|
| When did a run first become good enough to stop? | steps to convergence |
| How good was it over the whole training? (fixed budget) | AULC |
| How good is the final policy? | success at the end, or evaluation success |
| How much work did the operator do? | operator steps |

## 4. Why some older numbers differ

- **Averages over converged runs only.** Older documents often average only the runs that converged, which hides the
  slow ones. I reproduced those values exactly; here they are next to the new ones:

  | campaign, arm | converged | older value (converged runs only) | new mean (not converged = cap) |
  |---|---|---|---|
  | first ensemble, structural ablation (`B1` `logged`) | 7 of 12 | 37 795 | ≥ 42 880 |
  | critics' score, structural ablation (`B1` `quality`) | 7 of 11 valid (older table: 7 of 12) | 32 630 | ≥ 38 946 |
  | HIL-SERL, first replay-priority study (`C1`) | 6 of 9 | 27 154 | ≥ 34 769 |
  | critics' score, first replay-priority study (`C1`) | 5 of 9 | 35 636 | ≥ 42 020 |
  | critics' score, replay priority, experts and intermediates (`C2`) | 3 of 6 | 31 120 | ≥ 40 560 |
  | HIL-SERL, ensemble convergence (`B2`) | 16 of 18 | about 27 700 | ≥ 29 075 |
  | fixed ensemble, ensemble convergence (`B2`) | 16 of 18 | about 32 500 | ≥ 33 314 |

  Where every run converged, the new mean is the same as the old one (for example 9 264 and 9 359 in the discard
  against re-weight study).
- **Mean or median.** HIL-SERL in the ensemble-fix ablation appears as about 8 400 and as about 8 600. The first is the
  mean (8 435) and the second the median (8 612).
- **Every difference counted.** Older sign tests of the steps until the stop, including those in the final-study
  results and the thesis, have no tie rule. Some also combine or average pairs differently. They are not wrong, but
  their counts and p-values can differ from those here. When you quote a test, name its source.
- **Speed check.** In the per-run records, the old *until the stop* columns were replaced by the new table. They ranked
  two runs that did not converge by when their last episode ended. They now tie.

## 5. Records and checks

| file | content |
|---|---|
| `results/analysis/outputs/steps_to_convergence_runs.csv` | one row per run record: status, step, cap, why it was left out, stop rule, ruler check (1 576 rows; some campaigns reuse runs of another) |
| `results/analysis/outputs/steps_to_convergence_contrasts.csv` | every stop-rule comparison, with and without the tie rule |
| `results/analysis/scripts/run_tables.py` | calculates the metric and updates every results document; future campaigns are included automatically |
| `results/analysis/scripts/verify_steps_to_convergence.py` | independent check without any code from `run_tables.py` |

**Result of the check (1 December):** all 1 576 run records match the raw files. For 1 015 of them, the step also
follows from the trainer's own list of mini-evaluations. All 130 comparisons were recalculated without any difference.
The ruler check was recalculated for every run. Its paired comparisons come from `run_tables.py` only.

```bash
python -I -X utf8 results/analysis/scripts/run_tables.py .
python -I -X utf8 results/analysis/scripts/verify_steps_to_convergence.py .
```

## 6. All campaigns and significant comparisons

<!-- CONVERGENCE-TABLE START -->

*Generated by `results/analysis/scripts/run_tables.py` from the runs' own files (2026-12-20); do not edit by hand.*

### Every campaign

| id | campaign | platform | stop rule | cap | valid runs | converged | median | left out |
|---|---|---|---|---|---|---|---|---|
| A1 | Teacher dependency, geometric operators, 3 seeds (HIL-SERL) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 9 | 9 | 24 318 | none |
| A2 | Teacher dependency, geometric operators, 5 seeds (HIL-SERL) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 15 | 15 | 23 266 | none |
| A3 | Teacher dependency with demonstration pre-training (HIL-SERL) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 9 | 9 | 28 566 | none |
| A4 | Teacher dependency, policy-oracle demonstrations (HIL-SERL) | first machine, original platform; demonstrations from the policy oracle, every takeover from the geometric oracle | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 9 | 6 | 36 847 | none |
| C1 | Critics' score as replay priority, first try (left out: confounded) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 18 | 11 | 36 830 | 9 never ran |
| C2 | Critics' score as replay priority, experts and intermediates (left out: confounded) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 12 | 9 | 31 614 | none |
| C3 | Critics' score as replay priority with warm-up and stabilisers (left out: confounded) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 12 | 11 | 28 428 | none |
| B1 | Structural ablation: HIL-SERL, first ensemble, critics' score | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 50 000 | 35 | 26 | 34 930 | 1 cut short |
| B2 | Ensemble convergence: fixed ensemble against HIL-SERL | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 40 000 | 36 | 32 | 30 973 | none |
| C4 | Critics' score on a healthy critic (one run per tier) | first machine, original platform | the stop rule recorded in no run file (no run met it) | 30 000 | 3 | 0 | > 30 000 | none |
| C5 | Behavioural score diagnostic (one run per tier) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 30 000 | 3 | 1 | > 30 000 | none |
| D1 | Asking: validity of the critics' disagreement | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 40 000 | 9 | 8 | 32 894 | none |
| D2 | Asking: first experiment (fixed threshold) | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 40 000 | 72 | 40 | 36 984 | none |
| D3 | Asking: rate sweep | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 35 000 | 108 | 69 | 31 285 | none |
| C11 | Perfect quality score (oracle), with and without asking | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 40 000 | 89 | 34 | > 40 000 | 1 crashed |
| C11p | Novices with 20 demonstrations | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 40 000 | 18 | 11 | 28 641 | none |
| NT | Novice test: score, filters and imitation one at a time | first machine, original platform | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % | 40 000 | 35 | 12 | > 40 000 | 1 crashed |
| LAD | Ladder: HIL-SERL from the original platform to the new stack | first machine; L0-L4 asynchronous learner, L5 and X_* one update per step | at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 % / mini-evaluation of at least 60 % 2 times in a row | 30 000 | 27 | 26 | 10 945 | none |
| ABL | Ensemble-fix ablation (new stack) | first machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 96 | 96 | 7 108 | none |
| Q1 | Sometimes-careless operator: validity run (ensemble extended) | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 6 | 6 | 9 560 | none |
| HR | Sometimes-careless operator: headroom (keep all, perfect filter, random filter) | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 9 | 9 | 8 200 | none |
| PIL | Sometimes-careless operator: discard vs re-weight, pilot | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 6 | 6 | 8 544 | none |
| CONF | Sometimes-careless operator: discard vs re-weight, confirmation | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 40 000 | 36 | 36 | 8 853 | none |
| CSA | Comprehensive study A: ensembles and asking (consistent experts and intermediates) | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 96 | 96 | 7 172 | none |
| CSB | Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 71 | 67 | 7 069 | 1 crashed |
| CMT | Cluster method test (one intermediate, one seed, five methods) | RWTH cluster, original platform | – | – | 0 | 0 | – | 5 no training record |
| SSM | Second machine: smoke test of the synthetic suite | second machine, new stack | mini-evaluation of at least 60 % 2 times in a row | 8 000 | 1 | 1 | 4 286 | none |
| SA | Comprehensive study: smoke test A | second machine, new stack | – | – | 0 | 0 | – | 3 smoke test (cap below 5 000 steps) |
| SB | Comprehensive study: smoke test B | second machine, new stack | – | – | 0 | 0 | – | 5 smoke test (cap below 5 000 steps) |
| FH | Final study, harder campaign (3 demonstrations): asking x grading | second machine, revised platform; 2 experts, 2 intermediates, 2 novices (s = 0.3), every operator careless in 40 % of its takeovers | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 84 | 84 | 8 356 | none |
| FS | Final study, standard campaign (6 demonstrations): asking x grading | second machine, revised platform; 2 experts, 2 intermediates, 2 novices (s = 0.3), every operator careless in 40 % of its takeovers | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 82 | 82 | 8 836 | 2 diverged (NaN) |
| FS0 | Final study: smoke test | second machine, revised platform | – | – | 0 | 0 | – | 6 smoke test (cap below 5 000 steps) |
| CH | Careful-operator control, harder campaign (3 demonstrations) | second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 36 | 36 | 7 076 | none |
| CS | Careful-operator control, standard campaign (6 demonstrations) | second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 36 | 36 | 7 110 | none |
| TH | Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study | second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful = never careless, final study = careless in 40 % of its takeovers | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 48 | 48 | 7 076 | none |
| TS | Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study | second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful = never careless, final study = careless in 40 % of its takeovers | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 48 | 48 | 7 108 | none |
| IM | Imitation on the standard task (phase 1): learning from corrections with and without imitating them | second machine, revised platform, cuboid, 6 demonstrations; the final study's operators, seeds and demonstrations; careless = 40 % of takeovers; imitation weight 0.1, every kept correction weighted the same (gamma 0) | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 108 | 108 | 6 676 | none |
| PH | Harder-task pilot: hex peg (phase 2) | second machine, revised platform, hex peg (3 mm clearance, yaw alignment); careful operators: one intermediate, one novice at s = 0.15 (chosen by the operator screen); 6 demonstrations | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 11 | 11 | 10 082 | 1 diverged (NaN) |
| PHW | Harder-task pilot: hex peg from a wider start range (phase 2) | second machine, revised platform, hex peg, start range ±25 mm and ±0.2 rad; careful operators: one intermediate, one novice at s = 0.15; 6 demonstrations | mini-evaluation of at least 60 % 2 times in a row | 30 000 | 10 | 9 | 10 164 | 2 diverged (NaN) |
| SHW | Smoke test of the new arms on the hex peg from a wider start range (phase 2) | second machine, revised platform; one sometimes-careless intermediate (40 %), seed 0, cap 8 000 steps | mini-evaluation of at least 60 % 2 times in a row | 8 000 | 8 | 4 | > 7 571 | none |
| X0 | Phase 3, NaN probe: phase 2's diverged hex run again, twice | second machine, hex peg; careful intermediate int00, seed 0, 3 000 environment steps | – | – | 0 | 0 | – | 2 smoke test (cap below 5 000 steps) |
| XS | Phase 3, smoke test of the new code paths | second machine, hex peg from the wider start; one sometimes-careless intermediate, seed 0, 4 000 steps | – | – | 0 | 0 | – | 8 smoke test (cap below 5 000 steps) |
| P3 | Phase 3: main study on the hex peg, careless and careful operators | second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 3 experts and 3 intermediates x 2 seeds per arm; X1 = sometimes careless (40 % of takeovers), X2 = never careless, with X1's operators, demonstrations and ruler (copied, checked by hash); 6 demonstrations | mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run) | 20 000 | 216 | 214 | 7 318 | none |
| U0 | Update-ratio pilot, smoke test (four arms once, 1 500 steps) | second machine, revised platform, cuboid; one careful expert, seed 0, 1 500 environment steps | – | – | 0 | 0 | – | 4 smoke test (cap below 5 000 steps) |
| U1 | Update-ratio pilot: two critics and the ensemble at 2 and 20 critic updates per step | second machine, revised platform, cuboid; careful operators: 3 experts and 3 intermediates, 1 seed; 6 demonstrations; no warm start; one actor update per environment step in every arm; fixed budget of 10 000 environment steps | mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run) | 10 000 | 24 | 24 | 7 204 | none |
| YS | Phase 4, smoke test of the new code paths | second machine, hex peg from the wider start; one sometimes-careless intermediate, seed 0, 6 000 steps | mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run) | 6 000 | 8 | 1 | > 6 000 | none |
| P4 | Phase 4: temperature limit, operator-time controller, learning without imitation, critic ensemble | second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 3 experts and 3 intermediates x 2 seeds per arm; sometimes careless (40 % of takeovers) except Y2 (never careless); phase 3's operators, demonstrations and ruler (copied, checked by hash); 6 demonstrations; temperature limit 0.01 in the arms marked 'limit'; operator-time controller (target 25 %) in the 'controlled' arms; 2 critic updates per step unless stated | mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run) | 20 000 | 300 | 300 | 7 882 | none |
| E2C | Small E2HiL campaign on the cluster (failed technically) | RWTH cluster | – | – | 0 | 0 | – | 2 no ruler result |

In total: **1 744 different runs**: 1 483 converged, 208 did not converge by their cap, 53 left out. The table lists 1 912 run records, because some campaigns compare with the runs of another one (for example the careful control with the final study).

### Comparisons with sign test p < 0.05

29 of 161 comparisons. Without any real difference, at most about 8 would be expected by chance; the sign test is conservative for few pairs, and many comparisons share runs, so this is only a rough guide. 2 comparisons were not made (different stop rules or caps). Positive difference = the first arm converges sooner (environment steps).

*Without the tie rule* (every difference counts, even one step), 36 of 161 comparisons reach p < 0.05. These 13 change sides: ABL fixed ensemble (all four) vs HIL-SERL (p 0.125 with ties, 0.039 without: 10 sooner, 2 later); CONF discard (behavioural score) vs re-weight (behavioural score) (experts and intermediates) (p 0.453 with ties, 0.039 without: 10 sooner, 2 later); CSA asks 55 % vs ensemble K 8 (operator decides) (p 0.070 with ties, 0.039 without: 10 sooner, 2 later); FS AQI (asks + discard) vs ensemble, keep everything (p 0.125 with ties, 0.039 without: 2 sooner, 10 later); FS asks 15 % vs random requests (p 0.016 with ties, 0.549 without: 7 sooner, 4 later); P3 careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out (p 0.070 with ties, 0.006 without: 11 sooner, 1 later); P3 careless: imitate all vs careful: imitate all (p 0.625 with ties, 0.039 without: 2 sooner, 10 later); P3 careless: imitate all vs careless: keep everything (p 0.070 with ties, 0.039 without: 10 sooner, 2 later); P3 careless: keep everything vs careful: keep everything (p 0.070 with ties, 0.039 without: 2 sooner, 10 later); P4 imitate, discard lowest 40 %, limit vs imitate all, limit (p 0.375 with ties, 0.039 without: 10 sooner, 2 later); P4 imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit (p 0.039 with ties, 0.146 without: 9 sooner, 3 later); P4 ensemble, UTD 20 vs HIL-SERL, UTD 20 (p 0.021 with ties, 0.146 without: 3 sooner, 9 later); P4 ensemble, no mask vs ensemble, keep everything (p 0.070 with ties, 0.006 without: 1 sooner, 11 later).

| id | contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | reading |
|---|---|---|---|---|---|---|---|---|
| B1 | first ensemble (K 10, M 2) vs HIL-SERL | 12 | 1 / 11 / 0 | 5 / 0 | −12 068 | 0.006 | 0.005 | consistent: holds pair by pair and without the most extreme pair |
| D2 | robot asks vs operator decides (fixed ensemble) | 18 | 4 / 14 / 0 | 8 / 3 | −4 629 | 0.031 | 0.038 | consistent: holds pair by pair and without the most extreme pair |
| D2 | robot asks, louder trigger vs operator decides (fixed ensemble) | 18 | 1 / 15 / 2 | 13 / 3 | −7 382 | < 0.001 | < 0.001 | consistent: holds pair by pair and without the most extreme pair |
| C11 | asks 30 % + perfect score vs operator decides, keep everything | 18 | 0 / 15 / 3 | 18 / 3 | −7 767 | < 0.001 | < 0.001 | consistent: holds pair by pair and without the most extreme pair |
| C11 | asks 30 % + perfect score vs asks 30 % | 18 | 0 / 9 / 9 | 18 / 9 | −4 595 | 0.004 | 0.004 | consistent: holds pair by pair and without the most extreme pair |
| C11p | asks 30 % + perfect score vs operator decides, keep everything | 6 | 0 / 6 / 0 | 6 / 0 | −16 328 | 0.031 | 0.031 | consistent: holds pair by pair and without the most extreme pair |
| ABL | first ensemble (K 10, M 2) vs HIL-SERL | 12 | 6 / 0 / 6 | 0 / 0 | +1 220 | 0.031 | 0.031 | consistent: holds pair by pair and without the most extreme pair |
| ABL | with warm start vs HIL-SERL | 12 | 9 / 0 / 3 | 0 / 0 | +1 969 | 0.004 | 0.004 | consistent: holds pair by pair and without the most extreme pair |
| CSB | HiRIL vs ensemble, keep everything | 9 | 0 / 9 / 0 | 4 / 0 | −19 716 | 0.004 | 0.004 | consistent: holds pair by pair and without the most extreme pair |
| CSB | HiRIL vs HIL-SERL | 9 | 0 / 9 / 0 | 4 / 0 | −18 509 | 0.004 | 0.004 | consistent: holds pair by pair and without the most extreme pair |
| FH | asks 15 % vs ensemble, keep everything | 12 | 1 / 10 / 1 | 0 / 0 | −2 514 | 0.012 | 0.019 | consistent: holds pair by pair and without the most extreme pair |
| FH | AQI (asks + discard) vs ensemble, keep everything | 12 | 1 / 11 / 0 | 0 / 0 | −2 659 | 0.006 | 0.005 | consistent: holds pair by pair and without the most extreme pair |
| FH | asks 15 % vs random requests | 12 | 8 / 1 / 3 | 0 / 0 | +2 242 | 0.039 | 0.012 | consistent: holds pair by pair and without the most extreme pair |
| FS | asks 15 % vs ensemble, keep everything | 12 | 1 / 9 / 2 | 0 / 0 | −2 320 | 0.021 | 0.004 | consistent: holds pair by pair and without the most extreme pair |
| FS | asks 15 % vs random requests | 11 | 7 / 0 / 4 | 0 / 0 | +1 447 | 0.016 | 0.016 | consistent: holds pair by pair and without the most extreme pair |
| FS | ensemble, keep everything vs HIL-SERL | 11 | 8 / 1 / 2 | 0 / 0 | +3 465 | 0.039 | 0.008 | consistent: holds pair by pair and without the most extreme pair |
| IM | careless, imitate all vs careless, keep everything (no imitation) | 12 | 8 / 1 / 3 | 0 / 0 | +1 433 | 0.039 | 0.012 | consistent: holds pair by pair and without the most extreme pair |
| IM | careful, imitate all vs careful, keep everything (no imitation) | 12 | 10 / 1 / 1 | 0 / 0 | +1 999 | 0.012 | 0.014 | consistent: holds pair by pair and without the most extreme pair |
| P3 | careless: asks 15 % vs careless: random requests | 12 | 8 / 1 / 3 | 0 / 0 | +2 776 | 0.039 | 0.008 | consistent: holds pair by pair and without the most extreme pair |
| P3 | careful: AQI vs careful: HIL-SERL | 12 | 11 / 0 / 1 | 0 / 0 | +3 670 | < 0.001 | < 0.001 | consistent: holds pair by pair and without the most extreme pair |
| P4 | imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 8 / 1 / 3 | 0 / 0 | +1 935 | 0.039 | 0.020 | consistent: holds pair by pair and without the most extreme pair |
| P4 | controlled asking vs controlled random requests | 12 | 10 / 0 / 2 | 0 / 0 | +3 017 | 0.002 | 0.002 | consistent: holds pair by pair and without the most extreme pair |
| P4 | AQI with imitation (limit) vs ensemble, keep everything | 12 | 9 / 0 / 3 | 0 / 0 | +2 138 | 0.004 | 0.004 | consistent: holds pair by pair and without the most extreme pair |
| P4 | AQI without imitation vs ensemble, keep everything | 12 | 0 / 7 / 5 | 0 / 0 | −1 372 | 0.016 | 0.016 | consistent: holds pair by pair and without the most extreme pair |
| P4 | AQI with imitation (limit) vs AQI without imitation | 12 | 11 / 0 / 1 | 0 / 0 | +3 510 | < 0.001 | < 0.001 | consistent: holds pair by pair and without the most extreme pair |
| P4 | ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 1 / 9 / 2 | 0 / 0 | −2 229 | 0.021 | 0.014 | consistent: holds pair by pair and without the most extreme pair |
| P4 | ensemble, UTD 20 vs ensemble, keep everything | 12 | 1 / 9 / 2 | 0 / 0 | −2 142 | 0.021 | 0.014 | consistent: holds pair by pair and without the most extreme pair |
| P4 | ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 8 / 1 / 3 | 0 / 0 | +2 029 | 0.039 | 0.020 | consistent: holds pair by pair and without the most extreme pair |
| P4 | controlled asking, mask 0.7 vs controlled random requests | 12 | 11 / 0 / 1 | 0 / 0 | +3 125 | < 0.001 | < 0.001 | consistent: holds pair by pair and without the most extreme pair |

<!-- CONVERGENCE-TABLE END -->
