# Phase 3 results: the main study on the hex peg

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Phase 3: main study on the hex peg, careless and careful operators:** 216 runs, all with a result. AULC differences that hold pair by pair and without the most extreme pair: careless: imitate, discard lowest 40 % vs careless: imitate all (+9.6 pp, 9/1/2); careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out (+14.1 pp, 10/1/1); careless: imitate all vs careful: imitate all (-10.0 pp, 1/9/2); careless: asks 15 % vs careless: random requests (+14.5 pp, 11/1/0); careful: imitate all vs careful: keep everything (+7.2 pp, 9/1/2); careless: keep everything vs careful: keep everything (-6.9 pp, 1/10/1); careless: asks 15 % + imitate all vs careless: imitate all (+5.6 pp, 10/2/0); careful: AQI vs careful: HIL-SERL (+21.6 pp, 12/0/0). Driven by a single pair (shrinks or reverses without it): careful: E2HiL vs careful: HIL-SERL (+3.5 pp, 7/2/3). The other 11 AULC comparisons: within noise or no difference. Speed differences with sign test p < 0.05: careless: asks 15 % vs careless: random requests: first success without help sooner in 10 of 12 pairs (p 0.039); careless: imitate all vs careless: keep everything: first success without help sooner in 10 of 12 pairs (p 0.039); careless: keep everything vs careful: keep everything: first success without help later in 10 of 12 pairs (p 0.039); careful: AQI vs careful: HIL-SERL: first success without help sooner in 12 of 12 pairs (p < 0.001). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 214 of 216 valid runs converged; careless: asks 15 % vs careless: random requests sooner in 8 of 12 pairs (p 0.039); careful: AQI vs careful: HIL-SERL sooner in 11 of 12 pairs (p < 0.001); 18 of 20 comparisons show no clear difference. *Budget and measurement:* fixed budget of 20 000 env steps for every run; ruler 9 trials per checkpoint, every 2 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
> - **Phase 3, smoke test of the new code paths:** 8 runs, all with a result. Ruler by tier: intermediate 10 %. *Steps to convergence:* not available (8 smoke test (cap below 5 000 steps)). *Budget and measurement:* fixed budget of 4 000 env steps for every run; ruler 9 trials per checkpoint, every 1 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
> - **Phase 3, NaN probe: phase 2's diverged hex run again, twice:** 2 runs, all with a result. Ruler by tier: intermediate 0 %. *Steps to convergence:* not available (2 smoke test (cap below 5 000 steps)). *Budget and measurement:* cap 3 000 env steps, stop rule not recorded in the run files; ruler 9 trials × 3 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Phase 3, careless operators: what the ruler does not show](figures/curves/P3-g.png)

*Phase 3, careless operators: what the ruler does not show (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation. Temperature: geometric mean and spread on a log axis.*

![Phase 3, careless operators: grading with imitation](figures/curves/P3-a.png)

*Phase 3, careless operators: grading with imitation (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: asking](figures/curves/P3-c.png)

*Phase 3, careless operators: asking (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: asking, grading and AQI](figures/curves/P3-d.png)

*Phase 3, careless operators: asking, grading and AQI (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*
<!-- RUNS-SUMMARY END -->

> **2 Dec 2026, sampled-action test ([sampled_ruler_results.md](sampled_ruler_results.md)):** with sampled actions the finished imitation policies fall from
> 88–100 % to 10–26 % on training's own starts (72 of 72 runs); the policies without imitation stay at 100 %. The
> training starts cost nothing with the most likely action. So randomness, not the ruler's poses, explains § 4's gap.

*Analysed 2026-12-01. Contains unpublished results: keep local. Specification (fixed before the runs):
[`../extension_phase3.md`](../extension_phase3.md); reasons and reading table:
[`extension_study_plan.md`](extension_study_plan.md) § 0 and § 6. Data:
`results/second_machine/2026-11_phase3/` (original archive and SHA-256 in `results/_received/`).*

## In short

Phase 3 ran unattended on the second machine (24 Nov – 1 Dec, 226 runs, no warnings). All **216 runs of the main
study are valid**. Percentages marked *AULC* are the mean ruler success over ten checkpoints of the 20 000-step
budget, on one corrected grid (§ 2).

1. **Grading works when the learner imitates, now on a second task.** With a sometimes-careless operator, dropping the
   lowest-scored 40 % of corrections raises AULC by **9.6 points** over imitating everything and by **14.1 points**
   over dropping a random 40 % (both Holm p = 0.029). Carelessness cost 10.0 points, so grading recovers almost all of
   it. It does as well as a perfect filter (+1.8 points, not significant).
2. **But the ruler hides a serious problem with imitation.** In **all 108 runs with imitation**, SAC's temperature ends
   more than 50 times higher than in any run without it. Once it has risen (8 000–12 000 steps), the robot hardly ever
   solves a training episode alone: **0–3 %** at the end, against 52–81 % without imitation. The operator stays busy
   to the end of the budget. The ruler and the mini-evaluation both run the deterministic policy, so they still show
   93–99 % (§ 4). The cause is not proven; one cheap test can settle it (§ 7).
3. **Asking saves no operator effort on this task.** It needs as many operator steps as letting the operator decide
   (+107, p = 0.97) and reaches the would-be stop later. The final study's effort saving is not replicated.
4. **Asking beats random requests in learning speed (+14.5 points), but this does not test their timing.** The random
   arm gave much less help: 29 against 44 % of the steps were requested, and the operator controlled 25 against 38 %.
   On the pre-registered measure asking is **worse**: 975 more operator steps in 10 of 12 pairs (Holm p = 0.007). The
   machine's report labels these 10 pairs "better", which is wrong.
5. **AQI beats HIL-SERL in AULC (+16.7 points), but the parts do not add up.** The interaction of asking and graded
   imitation is negative (−9.3 points, Holm p = 0.048), so together they give less than the sum of their parts. AQI is
   no better than imitating with discard and without asking. It ends slightly lower than HIL-SERL (95 against 100 %),
   and one pair contributes +62 points.
6. **E2HiL makes no measurable difference**, with a careless or a careful operator. Its entropy criterion keeps
   careless corrections almost as often as careful ones (84.8 against 85.8 %).
7. **Carelessness also costs without imitation.** For the ensemble that keeps everything it costs 6.9 points (10 of 12
   pairs, p = 0.003; all six operators). Imitation's larger cost (10.0 points) does not differ from this significantly.
   The earlier message that carelessness hurts only through imitation does not hold on this task.

**What to do first:** do not delete `runs/phase3/` on the second machine. The export contains no weights. The decisive
test for point 2 needs the checkpoints there and no new training.

![Ruler success over training](figures/phase3_fig1_curves.svg)

---

## 1. What ran

| part | runs | content |
|---|---|---|
| NaN probe | 2 | phase 2's diverged hex run again, twice, 3 000 steps, same inputs: **no divergence** |
| smoke test | 8 | every new code path once: all 8 checks passed |
| `X1_careless` | 144 | 12 arms; every operator is careless in 40 % of takeovers |
| `X2_careful` | 72 | 6 arms; the operator is never careless; X1's operators, demonstrations and ruler (55 files, checked by hash) |

- **Task:** hex peg from the wider start range (±25 mm, ±0.2 rad).
- **Operators:** 3 experts and 3 intermediates × 2 seeds, so 12 paired runs per arm.
- **Budget:** exactly 20 000 environment steps per run. The mini-evaluation only records where it would have stopped
  the run.
- **Code:** commit `543cc53`. The config files on the machine match the repository's by SHA-256.
- **Machine:** RTX 5090, two runs side by side, W&B offline. The machine's agent made one environment fix (an unset
  `PYTHONPATH` during setup) and changed no code.

## 2. How far the data can be trusted

I recomputed everything from the raw run files with a separate script, not from the machine's report. Afterwards I
fixed the official script. The two implementations now agree exactly: all 12 pre-registered contrasts (means, Wilcoxon
p, Holm p) and all 216 per-run AULC values. `run_tables.py`, a third implementation, gives the same effects.

**What holds**
- **Commands.** Every arm ran one single command line, read from all 432 actor and learner logs. X1 and X2 differ only
  in the three careless-operator flags, and only in the actor. Each ensemble arm differs from `keepall` only in its
  intended settings; HIL-SERL and E2HiL also run without the warm start, as designed.
- **Runs.** 216 of 216 finished with finite learner metrics to the end and a full ruler curve.

**What I corrected**

| problem | effect | fix |
|---|---|---|
| **The end of many runs counted twice in AULC.** 180 of the 216 runs have the 20 000 checkpoint **and** a final one a few hundred updates later; 36 have only the final one. The official AULC averaged all of them. | Every run without imitation had both, so the official AULC raised those arms by 0.6–3.8 points and the imitation arms by 0.3–0.6. It understated what imitation and AQI do. | one grid of ten points for every run; success at B now uses 16 000, 18 000 and the end, as specified |
| **"Better" and "worse" swapped for operator steps.** The report counted every positive difference as "better", although more operator steps are worse. | "asks 15 % vs random: better 10, worse 2" means asking needed *more* operator steps in 10 of 12 pairs. | direction depends on the measure |
| **Four valid runs look diverged in the export.** Their first attempts diverged and were retried once, as planned. The export only adds files, so the first attempt's `DIVERGED.json` and `.crashed` stayed beside the successful retry. | The official script run on the export finds 220 valid runs; on the machine it found 224. | a finished run (`.done`) is valid; the export now removes markers the run no longer has |
| **The update ratio is not exactly 1.** The image buffer stores one padding frame per episode, and the fixed-ratio rule counts it as received data. In all 216 runs, received = environment steps + episodes, without exception. | 1.004–1.060 learner steps per environment step. Arms with shorter episodes get more updates (about 1.01 with imitation, 1.03–1.04 without), so the labels "after 8 000 steps" are up to a few percent early. Not corrected. | documented; changing it now would break comparability with the earlier studies |

Equal values also tie exactly now (the official Wilcoxon test treated differences of 10⁻¹⁶ as real).

**Official against corrected AULC**

| contrast | official | corrected | Holm p, corrected |
|---|---|---|---|
| imitate + discard − imitate all | +9.8 | **+9.6** | 0.029 |
| imitate + discard − random 40 % out | +14.0 | **+14.1** | 0.029 |
| imitate all: careless − careful | −10.3 | **−10.0** | 0.029 |
| asks 15 % − operator decides | −5.0 | **−5.5** | 0.208 |
| interaction (H5′) | −9.4 (Holm 0.067) | **−9.3** | **0.048** |
| AQI − HIL-SERL | +14.5 | **+16.7** | 0.013 |

The corrections change no direction, but the interaction's Holm p moves from 0.067 to 0.048. Read it as borderline.

**What limits the conclusions**
- **Six operators, not twelve.** The 12 pairs are 6 operators × 2 seeds, and two seeds of one operator are not
  independent operators. With six operators an exact test cannot go below p = 0.031. § 3 therefore also gives a
  sign-flip test on the six operator means. After Holm correction within a hypothesis, none of those tests reaches
  0.05.
- **Exploratory results.** Anything outside the 12 pre-registered contrasts is exploratory and **uncorrected** for the
  many comparisons made. Read those results as leads, not findings.
- **One ruler.** It uses 9 lateral offsets at yaw 0 and the deterministic policy. Training starts also vary sideways
  and in yaw, and training samples actions from the policy. § 4 shows why this matters.
- **Four restarts after a NaN.** All four diverged within the first 100 learner updates: two ensemble runs during the
  warm start, one HIL-SERL and one E2HiL run right after online training began. Every retry ran through. That makes 4
  of 220 attempts (1.8 %). The cause is still open, but it is not specific to careless corrections or to one method.
  Their metrics at update 0 looked normal.

## 3. Results by hypothesis

![Pre-registered contrasts, pair by pair](figures/phase3_fig2_contrasts.svg)

In the tables, *pairs* means up / down / same, and *operators* means up / down among the six operator means.

### H4b: grading under imitation — **supported on the ruler**

| contrast (AULC) | mean | pairs | Holm p (Wilcoxon) | operators | p (six operators) |
|---|---|---|---|---|---|
| imitate + discard − imitate all | **+9.6** | 9 / 1 / 2 | 0.029 | 5 / 0 | 0.062 |
| imitate + discard − random 40 % out | **+14.1** | 10 / 1 / 1 | 0.029 | 6 / 0 | 0.031 |
| cost: imitate all, careless − careful | **−10.0** | 1 / 9 / 2 | 0.029 | 1 / 5 | 0.062 |

- **The order is as expected:** discard 92.3 %, perfect filter 90.6 %, imitate all 82.7 %, random discard 78.2 %.
  Dropping corrections at random costs about 4 points compared with imitating them all (not significant). So the gain
  comes from *which* corrections are dropped.
- **Almost the whole cost is recovered.** Careless operator with discard against careful operator without it: −0.4
  points (not significant).
- **Robust:** no contrast loses its direction when any pair or any operator is left out.
- **The score is valid here.** In this arm, it separates careful from careless takeovers with an AUROC of 0.84 within
  runs. The machine's audit gives 0.76 (0.80 pooled, partly because of timing), because it also includes the arm
  without imitation (see *The score, arm by arm*, below). Discard drops 39 % of the takeovers after its warm-up: 68 % of them
  are careless, and it catches 70 % of all careless ones. Random discard drops them at the base rate (38 %). The
  control signal's jerk separates them even better (0.89 AUROC), but that may only reflect how the simulated careless
  operator moves, so it is not a claim about people.
- **Not shown: that the gain is specific to careless corrections.** Discard also gains 2.9 points (not significant)
  with a careful operator. The difference between the two gains (+6.8) is not significant either (p = 0.19).

### H3′: asking — **not supported**

| contrast | measure | mean | pairs | Holm p | reading |
|---|---|---|---|---|---|
| asks 15 % − operator decides | operator steps until the would-be stop (fewer is better) | +107 | 5 / 7 / 0 | 0.970 | no saving |
| asks 15 % − random requests | operator steps until the would-be stop (fewer is better) | **+975** | 10 / 2 / 0 | **0.007** | asking needs *more* |
| asks 15 % − operator decides | AULC | −5.5 | 4 / 8 / 0 | 0.208 | no difference |

- **Against letting the operator decide,** asking reached the would-be stop about 1 240 steps later (exploratory,
  p = 0.034). Over the whole budget it used 350 fewer operator steps, which is not significant.
- **Against random requests** it learned much faster: AULC **+14.5** (11 / 1 / 0, p = 0.003, exploratory) and the
  would-be stop 2 776 steps sooner. This cannot be credited to *when* it asks, because the arms received different
  amounts of help:

| | requested steps | operator control of the steps | AULC |
|---|---|---|---|
| asks 15 % | 44 % | 38 % | 73.1 % |
| random requests | 29 % | 25 % | 58.6 % |
| operator decides | – | 40 % | 78.6 % |

  The random rate (0.05 per step) was calibrated on the cuboid, where both arms had nearly the same operator time
  (26 and 25 %). It does not carry over to this task. With less help, random requests learned much more slowly than
  letting the operator decide (−20.0 points, 0 / 12 / 0).
- **"15 %" is the share of σ_Q values above the threshold, not the share of requested steps.** A request stays up
  until the operator takes over, for at most 30 steps. Here that made 44 % of all steps requested, about as much help
  as the operator gives on their own (38 against 40 %). So there was nothing to save.
- **With imitation** (exploratory), asking used 2 755 fewer operator steps over the whole budget than imitating
  without asking (0 / 12 / 0). AULC rose by 5.6 points (10 / 2 / 0; sign test p = 0.039, Wilcoxon p = 0.088).

### H5′: asking and graded imitation together — **AQI beats HIL-SERL; the parts do not add up**

| contrast (AULC) | mean | pairs | Holm p (Wilcoxon) | sign test | operators | p (six operators) |
|---|---|---|---|---|---|---|
| interaction: (AQI − asks with imitation) − (discard − imitate all) | **−9.3** | 2 / 10 / 0 | 0.048 | 0.039 | 1 / 5 | 0.062 |
| AQI − HIL-SERL | **+16.7** | 9 / 3 / 0 | 0.013 | 0.146 | 6 / 0 | 0.031 |

- **Grading adds nothing once the robot asks** (AQI against asking with imitation: +0.4, not significant). **A weak
  score is not the reason.** *Corrected on 1 December: this document first blamed the audit's 0.60, which pools AQI
  with three other arms.* In AQI the score reaches 0.85, against 0.84 in imitate + discard. Two reasons are possible,
  but neither was tested:
  - **Less to recover.** With asking, imitating everything already reaches 88.2 %, against 82.7 % when the operator
    decides.
  - **A weaker filter for intermediates.** Without asking, most of the gain comes from them (+16.3 points; experts
    +3.0). With asking, they gain only 1.7 (experts −0.9). In AQI, 50 % of the corrections the filter dropped from
    them were careless (66 % without asking), and it dropped 42 % of their careless ones (63 %). For experts, the
    filter was about as accurate as without asking.
- **Where AQI's lead over HIL-SERL comes from (AULC, careless operator):**

| step | AULC | change |
|---|---|---|
| HIL-SERL | 71.9 % | – |
| + warm-started ensemble (keep everything) | 78.6 % | +6.7 |
| + imitate every correction | 82.7 % | +4.1 |
| + discard the lowest 40 % | **92.3 %** | +9.6 |
| + the robot asks (AQI) | 88.6 % | −3.7 (not significant) |

  So the best design here grades the corrections but does **not** ask. Asking does save effort: AQI uses 1 841 fewer
  operator steps over the whole budget than imitate + discard (11 of 12 pairs). It also uses 1 518 fewer than HIL-SERL
  (10 of 12 pairs).
- **Caveats on AQI − HIL-SERL.**
  - The sign test is not significant. One pair adds +62 points (HIL-SERL with exp02, seed 1, reached only 34 %);
    without it the mean is +12.5.
  - AQI ends slightly lower on the ruler: 95.4 against 100 % (0 / 6 / 6, p = 0.031, exploratory).
  - § 4 applies to AQI in full.
- **With a careful operator** the lead is clearer: +21.6 points, 12 of 12 pairs (exploratory).

### The score, arm by arm (exploratory, added 1 December 2026)

The machine ran two audits of the behavioural score, one of the five arms where the operator decides (0.76) and one
of the four arms with requests (0.60). Both mix arms with and without imitation. Audited one by one with the same
script, the arms differ mainly by **whether the learner imitates**
(`results/analysis/scripts/phase3_audit_by_arm.py`; AUROC within a run):

| learner | takeovers start with | hex peg (this study) | cuboid (40 % careless) |
|---|---|---|---|
| imitates | the operator's decision | 0.81–0.84 (4 arms) | 0.76–0.83 (4 arms, imitation campaign) |
| imitates | a request (robot asks) | 0.84–0.85 (2 arms, AQI 0.85) | not tested |
| does not imitate | the operator's decision | 0.64 (1 arm) | 0.66–0.76 (6 arms, final study) |
| does not imitate | a request (robot asks) | 0.52 (1 arm) | 0.63–0.66 (4 arms, final study) |
| does not imitate | a random request | 0.52 (1 arm) | 0.57–0.60 (2 arms, final study) |

- **With imitation, the score is reliable,** also after requests and also before step 8 000 (AQI: 0.88 before, 0.82
  after).
- **Without imitation, it misses the 0.70 bar on hex,** even when the operator decides. After requests, it is near
  chance.
- **Why imitation helps was not tested.** The cuboid row compares two campaigns that share operators, seeds and
  demonstrations.

### H6: E2HiL — **no effect**

| contrast (AULC) | mean | pairs | Holm p |
|---|---|---|---|
| E2HiL − HIL-SERL, careless operator | +0.4 | 4 / 7 / 1 | 1.00 |
| E2HiL − HIL-SERL, careful operator | +3.5 | 7 / 2 / 3 | 1.00 |
| its gain, careless − careful | −3.1 | 4 / 7 / 1 | 1.00 |
| as published (minimum over critics) − mask only (mean) | +6.9 | 7 / 4 / 1 | 1.00 |

- **Its criterion does not find careless corrections.** It keeps 84.8 % of careless and 85.8 % of careful takeover
  states (−1.0 point, 9 of 12 runs, p = 0.052). Even if the difference is real, it is far too small to filter with.
- With a careless operator it started slower than HIL-SERL (34 points behind after 4 000 steps, exploratory) and
  caught up later.

### H1′: dependency on the operator (descriptive)

AULC by tier (three operators each):

| arm | careless: expert / intermediate (gap) | careful: expert / intermediate (gap) |
|---|---|---|
| imitate all | 92.8 / 72.6 (**20.2**) | 94.6 / 90.7 (3.9) |
| imitate + discard | 95.7 / 88.9 (6.9) | 98.9 / 92.2 (6.7) |
| AQI | 93.3 / 83.9 (9.4) | 95.6 / 92.6 (3.0) |
| ensemble, keep everything | 83.7 / 73.5 (10.2) | 89.4 / 81.5 (8.0) |
| HIL-SERL | 74.1 / 69.8 (4.3) | 70.2 / 74.8 (−4.6) |

- With imitation, carelessness widens the gap between experts and intermediates from 4 to 20 points, and discard brings
  it back to 7. With three operators per tier this is a description, not a test.
- The report's ICC is uninformative: it uses the best three-checkpoint window, where most arms reach 100 %.

### The cost of carelessness, arm by arm (exploratory)

| arm | AULC, careless − careful | pairs | p (Wilcoxon) | operator steps until the would-be stop |
|---|---|---|---|---|
| HIL-SERL | −0.6 | 7 / 5 / 0 | 0.89 | +807 (p = 0.11) |
| E2HiL | −3.7 | 4 / 8 / 0 | 0.21 | +1 045 (p = 0.007) |
| **ensemble, keep everything** | **−6.9** | 1 / 10 / 1 | **0.003** | +862 (p = 0.003) |
| **imitate all** | **−10.0** | 1 / 9 / 2 | **0.014** (pre-registered) | +594 (p = 0.08) |
| imitate + discard | −3.2 | 2 / 9 / 1 | 0.049 | +928 (p = 0.001) |
| AQI | −5.5 | 2 / 10 / 0 | 0.005 | +744 (p = 0.027) |

- **Carelessness costs the ensemble even without imitation** (−6.9; all six operators lose). The loss comes in the
  first 6 000 steps; after that both reach 99 %. On the cuboid there was only a hint of a slower start, so "carelessness costs
  little without imitation" does **not** carry over to the harder task.
- **Imitation's extra cost is not shown for AULC:** the cost with imitation is 3.1 points larger, p = 0.27. At the end
  of training it is (7.7 points, 0 / 6 / 6, p = 0.031): runs that imitate every careless correction end at 93.8 %,
  against 100 % without imitation.

### Steps to convergence (added 1 December 2026, descriptive)

This metric was added after the results were known. It is not one of the planned tests, and its p-values are not
corrected. The definition, the tie rule and the same metric for every earlier campaign are in
[steps_to_convergence.md](steps_to_convergence.md). There are two versions:
- **Stop rule:** the would-be stop (mini-evaluation of at least 60 %, twice in a row). It cannot happen much before
  step 5 000, and 62 of the 108 imitation runs already reach it at the first possible check (9 of the 108 others do).
  At this limit, the metric cannot show which imitation arm learned faster. Differences below 1 000 steps count as
  ties.
- **Ruler check:** the first checkpoint of two in a row with at least 8 of 9 poses solved. It does not depend on the
  stop rule.

| comparison (12 pairs each) | stop rule: sooner / later / tie | p | ruler check: sooner / later / tie | p |
|---|---|---|---|---|
| careless: imitate + discard vs imitate all | 3 / 5 / 4 | 0.73 | 5 / 3 / 4 | 0.73 |
| careless: imitate + discard vs random discard | 7 / 1 / 4 | 0.070 | **8 / 1 / 3** | **0.039** |
| imitate all: careless vs careful | 1 / 3 / 8 | 0.63 | 2 / 6 / 4 | 0.29 |
| careless: asks 15 % vs operator decides | 1 / 7 / 4 | 0.070 | 1 / 7 / 4 | 0.070 |
| careless: asks 15 % vs random requests | **8 / 1 / 3** | **0.039** | 9 / 2 / 1 | 0.065 |
| careless: imitate all vs no imitation | 7 / 1 / 4 | 0.070 | 5 / 5 / 2 | 1.00 |
| ensemble without imitation: careless vs careful | 1 / 7 / 4 | 0.070 | **0 / 7 / 5** | **0.016** |
| careless: AQI vs HIL-SERL | 7 / 3 / 2 | 0.34 | 9 / 2 / 1 | 0.065 |
| careful: AQI vs HIL-SERL | **11 / 0 / 1** | **< 0.001** | **10 / 0 / 2** | **0.002** |
| careless: E2HiL vs HIL-SERL | 3 / 5 / 4 | 0.73 | 3 / 6 / 3 | 0.51 |

The p-values are from the exact sign test. All 20 comparisons and the steps of every run are in the records at the
end.

- **Grading does not make convergence consistently faster than imitating everything,** although its AULC is higher
  (+9.6 points). The ruler check shows one possible reason for the gap: 2 of the 12 imitate-all runs never reach it,
  but every run with discarding does. On that check, discarding converges sooner than a random discard.
- **Asking tends to converge later than the operator deciding, but sooner than random requests.** Only the second is
  significant, and only with the stop rule. Because the random requests were not matched in number (29 against 44 %
  of steps requested), this is not a test of asking's timing.
- **Careless corrections make the ensemble without imitation converge later,** with the ruler check (p 0.016) and
  possibly with the stop rule (p 0.070). This fits its lower AULC.
- **AQI converges sooner than HIL-SERL with careful operators** in both versions. With careless operators, neither
  difference is significant.
- **The limitation in § 4 applies to every row with an imitation arm:** both versions use the policy's most likely
  action, so they cannot see the loss of unaided success in training.

Across all 108 imitation runs, 2 never meet the stop rule and 5 never reach the ruler check; all 108 runs without
imitation reach both.

## 4. What the ruler cannot see: imitation, the temperature and the robot in training

**The contradiction.** After 10 000 steps the ruler gives the runs with imitation 93–100 %. In training, the same runs
look entirely different from the runs without it:

| after 10 000 steps, training episodes | episode length | time-outs (300 steps) | episodes with a takeover | training success (with help) | steps the operator controls |
|---|---|---|---|---|---|
| careless: keep everything | 19 | 0 % | 22 % | 100 % | 33 % |
| careless: imitate all | **171** | **28 %** | **98 %** | 72 % | 51 % |
| careless: imitate + discard | **159** | **23 %** | **95 %** | 77 % | 47 % |
| careless: AQI | **164** | **37 %** | **89 %** | 63 % | 28 % |
| careful: keep everything | 17 | 0 % | 21 % | 100 % | 28 % |
| careful: imitate all | **137** | **12 %** | **97 %** | 88 % | 42 % |
| careful: imitate + discard | **133** | **11 %** | **97 %** | 89 % | 45 % |
| careful: AQI | **126** | **19 %** | **92 %** | 81 % | 31 % |

The deterministic policy on the ruler is also slower with imitation: a successful insertion takes 26–39 steps
(careless) or 20–22 steps (careful), against 9–11 in every run without imitation. That holds in all 12 pairs of every
comparison I checked.

![Ruler, unaided success in training and SAC temperature](figures/phase3_fig3_blind_spot.svg)

**What the logs show, in order of time**
1. **Imitation makes the policy very certain.** The imitation loss rewards a high probability for the operator's
   exact actions. Policy entropy falls to about −7 to −9.
2. **SAC raises its temperature to compensate.** SAC adjusts α until the policy's *average* entropy over a batch
   returns to its target, −3 (minus half the number of action dimensions). Without imitation α settles at 0.0007. With
   imitation it has to rise to **0.07–0.12** to bring the average entropy back to −3. The actor then maximises

   $$\frac1K\sum_k Q_k(s,\tilde a)-\alpha\log\pi(\tilde a\mid s)\;-\;(\text{imitation loss}),\qquad Q\in[0,1].$$

   At α ≈ 0.1, one unit of log-probability weighs as much as 0.1 of Q. Without imitation it weighs 0.0007.
3. **The robot stops solving episodes alone.** With imitation, episodes solved without help first rise (the arms
   peak at 8–35 % with a careless and 17–47 % with a careful operator), then fall to 0–3 % as α passes about 0.05. They stay there until the
   end.

**How strong the evidence is** (all 216 runs, `phase3_temperature_check.py`)

| check | result |
|---|---|
| final α with imitation (108 runs) / without (108 runs) | **0.054–0.133** / **at most 0.0009**: no overlap, more than 50 times higher |
| unaided success after α passes 0.05 (108 runs with imitation) | falls in **104** runs, rises in 1, unchanged in 3; −18.7 points on average |
| when α passes 0.05 | between 8 000 and 10 000 steps in 67 runs, 10 000–12 000 in 40, 14 000–16 000 in 1 |
| the deterministic ruler over the same period | **+6.8** points |
| unaided success without imitation, from 2 000–8 000 to 10 000–20 000 steps | rises in **108 of 108** runs, +50.5 points |

**What is not proven**
- **Cause.** The temperature and the collapse go together, in every run and in the expected order, but both come with
  imitation. So this is an association, not a proof that the temperature causes the collapse.
- **No dose-response within the imitation runs.** Final α does not predict final unaided success (rank correlation
  −0.06), but almost all of these runs are near 0 %, so there is little left to predict. A higher α even goes with
  *fewer* time-outs (−0.59). That is mixed up with the operator: careful runs have a higher α and fewer time-outs.
- **What "alone" measures.** It also depends on how readily the operator steps in. Operators step in more for slow,
  hovering motion: hovering triggers 37–40 % of their takeovers with imitation (when the operator decides), against
  16–19 % without. The time-outs *despite* help show that the policy itself is also weaker.
- **Randomness or slowness.** The logs cannot separate a policy that is too random from one that is simply slow, as
  the operator's own movements are. *Tested on 1 Dec ([sampled_ruler_results.md](sampled_ruler_results.md)): mainly randomness. Sampled actions drop the
  imitation policies by 65–83 points; with the most likely action they are also slower (27–52 against 9–10 steps), but
  succeed.*

**The most likely explanation (a hypothesis).** The imitation loss makes the policy nearly deterministic in the states
where the operator took over. SAC holds only the *average* entropy at −3. So it raises α until the policy is random
enough in all the *other* states, which are the ones where the robot acts alone. Sampling actions then fails there,
while the most likely action (which the ruler uses) still succeeds.

**Why earlier studies missed it.** In phase 1 none of the 60 imitation runs passed 10 000 steps (the longest ran 9 533):
the success rule stopped them before α had risen. Phase 3 is the first imitation study with a fixed 20 000-step
budget. Phase 1's gains up to its early stop still hold, but it could not show what happens afterwards.

**What it changes**
- **"Imitation learns faster"** holds for the deterministic policy on the ruler. It does not hold for the robot in
  training. There the operator controls 42–51 % of the steps after 10 000 steps when everything is imitated, against
  28–33 % when everything is kept.
- **"Imitation saves operator effort"** holds only up to the would-be stop (−1 293 operator steps with a careless
  operator). Over the whole budget, imitating everything needs 1 185 **more** than keeping everything (9 of 12 pairs,
  p = 0.034).
- **The ranking of the imitation arms on the ruler stands** (discard > imitate all > random discard). Every comparison
  between a run with imitation and one without needs this caveat, AQI − HIL-SERL included.

## 5. Other observations

- **Final success.** Without imitation every arm ends at 96–100 %. With a careless operator, the imitation arms end
  between 92.6 % (random discard) and 99.1 % (perfect filter): imitating careless corrections also leaves a lower
  final level, and grading removes most of that loss.
- **Warm-started ensemble against HIL-SERL (AULC, exploratory):** +6.7 careless (p = 0.12), +13.0 careful (11 / 0 / 1,
  p = 0.001).
- **The NaN probe did not reproduce phase 2's divergence** on the same configuration. The new guard caught four
  first attempts, all within the first 100 learner updates, and every retry worked.

## 6. What this means for the thesis

*Done on 1 Dec 2026: the thesis contains phase 3 as "the hex study" (§ 3.4, § 3.7, § 6.1–6.2, § 6.4–6.9, chapter 7,
both abstracts and the appendix). `results/analysis/scripts/verify_thesis_hex.py` checks 346 of its numbers. The list below is kept as the record of what had to change.*

Reading table in the plan (§ 6), decided before the runs:

| planned outcome | what happened |
|---|---|
| **H4b holds on hex** → "careless corrections hurt when imitated, and an online score wins back part of the loss; shown on two tasks" | **holds on the ruler.** Add § 4, and that the gain is not shown to be specific to careless corrections |
| imitation hurts even careful operators | **no on the ruler** (careful: +7.2, p = 0.004). **In training, yes** (§ 4), so this reading can no longer be ruled out |
| H3′ holds → "asking is a budget tool on a harder task" | **no** |
| the H5′ interaction is positive → "the full AQI design adds up" | **no, it is negative** |
| H6: E2HiL equals HIL-SERL with both operators | **yes** |

**Sentences in the current draft that need changing**
- **RQ4 / Chapter 7:** "imitation is the lever that makes carelessness costly" becomes: *grading recovers the cost
  under imitation; on the harder task carelessness also slows the ensemble down without imitation.*
- **RQ3:** the effort saving from the final study does not carry over to the hex task. Asking against random is not a
  timing test here.
- **RQ5:** AQI's lead over HIL-SERL comes from the ensemble, imitation and discard, not from asking. The parts are
  sub-additive.
- **New limitation and discussion point:** with SAC's automatic temperature, the imitation loss goes together with a
  collapse of the stochastic training policy that a deterministic ruler cannot see. It also limits the imitation
  results from phase 1.
- **Chapter 3 and the appendix:** "exactly one learner update per environment step" becomes *one per stored
  transition: 1.00–1.06 per environment step*.

## 7. What to do next, in this order

1. **Keep the second machine's `runs/phase3/` folder.** It holds each run's best-window and last three checkpoints;
   the archive contains no weights.
2. **Run the sampled-action ruler test** on those checkpoints ([docs/sampled_ruler.md](../sampled_ruler.md); built and
   pushed on 1 December as `0ddb29c`; **ran on 1 December, results in [sampled_ruler_results.md](sampled_ruler_results.md): randomness confirmed**). It needs no training, only about 4–6 h of ruler time (estimated).
   It scores 120 policies (`keepall`, `hilserl`, `bc`, `bc-discard`, `aqi`, both operators) with their most likely
   action and with sampled actions. They start from the ruler's 9 poses and from 12 training starts (random x, y and
   yaw), which the ruler leaves out. If the imitation arms fall with sampled actions and the other two do not,
   randomness lowers their success. If none of them falls, slow movement or the operator's readiness to step in is
   more likely. The exact reading rules were fixed before the test.
3. **If that confirms it, test one fix with the reserve runs (6–11 Dec, at most 90 runs).** Examples: `bc-discard`
   with the temperature capped, or with the imitation weight reduced to 0 after about 8 000 steps. Decide which after
   step 2. *Proposal (2 Dec): the temperature limited to its starting value 0.01, see [sampled_ruler_results.md](sampled_ruler_results.md).*
4. **The update-ratio pilot runs after step 2, on the same machine** (pushed on 1 December; ran 1–2 December, [utd_pilot_results.md](utd_pilot_results.md)). Its loader
   has the same fixes. It has no imitation arm, so § 4 does not affect it. The launcher of step 2 starts it with
   `--then-pilot`.

## 8. Files and how to reproduce

| file | content |
|---|---|
| `results/second_machine/2026-11_phase3/` | the delivered results (4 797 files) |
| `results/second_machine/2026-11_phase3/analysis/phase3_full_analysis.json`, `phase3_full_runs.csv` | independent analysis: every contrast on 11 measures, leave-one-out, six-operator tests; every run |
| `…/analysis/corrected_official/` | the fixed official analysis, run on the same data |
| `…/analysis/phase3_speed_effort.json`, `phase3_timecourse.json`, `phase3_temperature_check.json` | § 3 (requests) and § 4 |
| `results/analysis/scripts/phase3_full_analysis.py`, `phase3_speed_effort.py`, `phase3_timecourse.py`, `phase3_temperature_check.py`, `phase3_figures.py` | the scripts (standard library only) |
| `examples/phase3_analysis.py`, `examples/synthetic_suite.py`, `tests/test_phase3.py` | fixes: one grid, direction, finished retries, tie handling, stale export markers (two new tests) |

```bash
python -I results/analysis/scripts/phase3_full_analysis.py
python -I -X utf8 results/analysis/scripts/phase3_speed_effort.py
python -I -X utf8 results/analysis/scripts/phase3_timecourse.py
python -I -X utf8 results/analysis/scripts/phase3_temperature_check.py
python -I -X utf8 results/analysis/scripts/phase3_figures.py
```

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:P3 START -->
### Every run: Phase 3: main study on the hex peg, careless and careful operators

*216 runs, 216 with a ruler result; second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 3 experts and 3 intermediates x 2 seeds per arm; X1 = sometimes careless (40 % of takeovers), X2 = never careless, with X1's operators, demonstrations and ruler (copied, checked by hash); 6 demonstrations. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Phase 3: careless and careful operators, with and without imitation](figures/curves/P3-b.png)

*Phase 3: careless and careful operators, with and without imitation (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: E2HiL](figures/curves/P3-e.png)

*Phase 3, careless operators: E2HiL (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careful operators](figures/curves/P3-f.png)

*Phase 3, careful operators (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 20 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); aqi, aqi-careful, asks-15, asks-15-bc, bc, bc-careful, bc-discard, bc-discard-careful, bc-perfect, bc-random, keepall, keepall-careful, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). A checkpoint is saved every 2 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy, no operator; grid `581ae531`). *AULC* = mean success over one grid for every run: the checkpoints every 2 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy. The export kept the DIVERGED.json and .crashed files of four first attempts next to their successful retries (random-15_exp01_s0, random-15_int02_s0, careful e2hil_int00_s0 and hilserl_int01_s0); all four retries are valid.

**Arms** (means over the runs; AULC and success at the end from the ruler, i.e. the deterministic policy without an operator; *help* = operator share of all training steps; *unaided in training* = last 6 000 steps, stochastic policy)

| arm | runs | AULC | AULC min–max | success at the end | seed spread (AULC) | operator steps until the would-be stop | runs without one | help | unaided in training | final temperature |
|---|---|---|---|---|---|---|---|---|---|---|
| careless: imitate all (`bc`) | 12 | 82.7 % | 62 %–100 % | 93.8 % | 11 % | 2 503 | 0 | 46 % | 1 % | 0.0780 |
| careless: imitate, discard lowest 40 % (`bc-discard`) | 12 | 92.3 % | 82 %–100 % | 98.5 % | 6 % | 2 659 | 0 | 44 % | 3 % | 0.0889 |
| careless: imitate, random 40 % out (`bc-random`) | 12 | 78.2 % | 41 %–98 % | 92.6 % | 18 % | 3 705 | 1 | 45 % | 1 % | 0.0696 |
| careful: imitate all (`bc-careful`) | 12 | 92.7 % | 83 %–100 % | 99.1 % | 2 % | 1 909 | 0 | 38 % | 2 % | 0.0994 |
| careless: keep everything (`keepall`) | 12 | 78.6 % | 69 %–90 % | 100.0 % | 4 % | 3 796 | 0 | 40 % | 81 % | 0.0007 |
| careless: asks 15 % (`asks-15`) | 12 | 73.1 % | 61 %–81 % | 99.7 % | 8 % | 3 903 | 0 | 38 % | 52 % | 0.0007 |
| careless: random requests (`random-15`) | 12 | 58.6 % | 30 %–72 % | 99.7 % | 16 % | 2 928 | 0 | 25 % | 66 % | 0.0007 |
| careless: HIL-SERL (`hilserl`) | 12 | 71.9 % | 34 %–90 % | 100.0 % | 23 % | 4 441 | 0 | 42 % | 75 % | 0.0008 |
| careless: AQI (`aqi`) | 12 | 88.6 % | 72 %–98 % | 95.4 % | 3 % | 2 772 | 1 | 35 % | 0 % | 0.1079 |
| careless: E2HiL (`e2hil`) | 12 | 72.3 % | 49 %–84 % | 98.8 % | 14 % | 4 597 | 0 | 45 % | 69 % | 0.0007 |
| careful: HIL-SERL (`hilserl-careful`) | 12 | 72.5 % | 52 %–86 % | 99.7 % | 10 % | 3 634 | 0 | 36 % | 78 % | 0.0007 |
| careful: E2HiL (`e2hil-careful`) | 12 | 76.0 % | 50 %–90 % | 95.7 % | 11 % | 3 552 | 0 | 36 % | 77 % | 0.0007 |
| careless: E2HiL's mask only (`e2hil-mean`) | 12 | 65.4 % | 34 %–89 % | 99.7 % | 27 % | 5 304 | 0 | 44 % | 75 % | 0.0008 |
| careful: keep everything (`keepall-careful`) | 12 | 85.5 % | 72 %–94 % | 97.5 % | 6 % | 2 934 | 0 | 35 % | 80 % | 0.0007 |
| careless: imitate, perfect filter (`bc-perfect`) | 12 | 90.6 % | 77 %–100 % | 99.1 % | 9 % | 2 394 | 0 | 45 % | 2 % | 0.0951 |
| careless: asks 15 % + imitate all (`asks-15-bc`) | 12 | 88.2 % | 58 %–98 % | 95.4 % | 2 % | 2 585 | 0 | 33 % | 0 % | 0.0904 |
| careful: AQI (`aqi-careful`) | 12 | 94.1 % | 89 %–99 % | 99.4 % | 4 % | 2 029 | 0 | 36 % | 2 % | 0.1162 |
| careful: imitate, discard lowest 40 % (`bc-discard-careful`) | 12 | 95.6 % | 82 %–100 % | 99.4 % | 2 % | 1 731 | 0 | 38 % | 2 % | 0.1033 |


**Noise check** (pairs = same operator and seed in both arms; mean difference of AULC in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference; two seeds of one operator are not independent operators, see the results document for the test on the six operator means)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 9 / 1 / 2 | +9.6 pp | 0.021 | 0.010 | +7.8 pp (dropped int00 s0: +30.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 12 | 10 / 1 / 1 | +14.1 pp | 0.012 | 0.016 | +11.1 pp (dropped int02 s1: +46.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate all vs careful: imitate all | 12 | 1 / 9 / 2 | -10.0 pp | 0.021 | 0.014 | -7.9 pp (dropped int01 s0: -33.3 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: asks 15 % vs careless: keep everything | 12 | 4 / 8 / 0 | -5.5 pp | 0.388 | 0.104 | -3.5 pp (dropped exp01 s1: -26.7 pp) | within noise: smaller than the seed-to-seed spread |
| careless: asks 15 % vs careless: random requests | 12 | 11 / 1 / 0 | +14.5 pp | 0.006 | 0.003 | +11.6 pp (dropped int01 s1: +46.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: AQI vs careless: HIL-SERL | 12 | 9 / 3 / 0 | +16.7 pp | 0.146 | 0.006 | +12.5 pp (dropped exp02 s1: +62.2 pp) | within noise: smaller than the seed-to-seed spread |
| careless: E2HiL vs careless: HIL-SERL | 12 | 4 / 7 / 1 | +0.4 pp | 0.549 | 0.717 | -2.5 pp (dropped exp02 s1: +32.2 pp) | no difference: under 3 pp on average |
| careful: E2HiL vs careful: HIL-SERL | 12 | 7 / 2 / 3 | +3.5 pp | 0.180 | 0.301 | +0.8 pp (dropped exp01 s0: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 7 / 4 / 1 | +6.9 pp | 0.549 | 0.268 | +3.8 pp (dropped exp00 s1: +41.1 pp) | within noise: smaller than the seed-to-seed spread |
| careless: imitate all vs careless: keep everything | 12 | 7 / 4 / 1 | +4.1 pp | 0.549 | 0.183 | +2.2 pp (dropped exp02 s1: +24.4 pp) | within noise: smaller than the seed-to-seed spread |
| careful: imitate all vs careful: keep everything | 12 | 9 / 1 / 2 | +7.2 pp | 0.021 | 0.004 | +6.5 pp (dropped int00 s1: +15.6 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careful: keep everything | 12 | 1 / 10 / 1 | -6.9 pp | 0.012 | 0.003 | -5.5 pp (dropped int01 s0: -22.2 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 8 / 2 / 2 | +7.9 pp | 0.109 | 0.014 | +6.4 pp (dropped int01 s0: +24.4 pp) | within noise: smaller than the seed-to-seed spread |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 7 / 4 / 1 | +1.8 pp | 0.549 | 0.582 | +0.3 pp (dropped int00 s0: +17.8 pp) | no difference: under 3 pp on average |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 4 / 6 / 2 | -0.4 pp | 0.754 | 0.824 | +0.7 pp (dropped int02 s0: -12.2 pp) | no difference: under 3 pp on average |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 10 / 2 / 0 | +5.6 pp | 0.039 | 0.088 | +3.7 pp (dropped int01 s0: +25.6 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: AQI vs careless: asks 15 % + imitate all | 12 | 3 / 5 / 4 | +0.4 pp | 0.727 | 0.484 | -2.6 pp (dropped int02 s1: +33.3 pp) | no difference: under 3 pp on average |
| careless: AQI vs careless: imitate, discard lowest 40 % | 12 | 4 / 8 / 0 | -3.7 pp | 0.388 | 0.109 | -2.4 pp (dropped int01 s0: -17.8 pp) | within noise: smaller than the seed-to-seed spread |
| careful: AQI vs careful: HIL-SERL | 12 | 12 / 0 / 0 | +21.6 pp | < 0.001 | < 0.001 | +19.9 pp (dropped exp01 s0: +40.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careless: HIL-SERL | 12 | 8 / 3 / 1 | +6.7 pp | 0.227 | 0.123 | +4.0 pp (dropped exp02 s1: +35.6 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 5 / 7 / 0 | +476 | 0.774 |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 11 | 7 / 4 / 0 | +311 | 0.549 |
| careless: imitate all vs careful: imitate all | 12 | 5 / 7 / 0 | −1 288 | 0.774 |
| careless: asks 15 % vs careless: keep everything | 12 | 7 / 5 / 0 | −402 | 0.774 |
| careless: asks 15 % vs careless: random requests | 12 | 10 / 2 / 0 | +3 294 | 0.039 |
| careless: AQI vs careless: HIL-SERL | 11 | 8 / 3 / 0 | +2 795 | 0.227 |
| careless: E2HiL vs careless: HIL-SERL | 12 | 4 / 8 / 0 | +379 | 0.388 |
| careful: E2HiL vs careful: HIL-SERL | 12 | 4 / 8 / 0 | −154 | 0.388 |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 6 / 6 / 0 | +1 555 | 1.000 |
| careless: imitate all vs careless: keep everything | 12 | 10 / 2 / 0 | +2 032 | 0.039 |
| careful: imitate all vs careful: keep everything | 12 | 8 / 4 / 0 | +1 449 | 0.388 |
| careless: keep everything vs careful: keep everything | 12 | 2 / 10 / 0 | −1 871 | 0.039 |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 9 / 3 / 0 | +760 | 0.146 |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 4 / 8 / 0 | −283 | 0.388 |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 5 / 7 / 0 | −811 | 0.774 |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 7 / 5 / 0 | +177 | 0.774 |
| careless: AQI vs careless: asks 15 % + imitate all | 11 | 7 / 4 / 0 | −417 | 0.549 |
| careless: AQI vs careless: imitate, discard lowest 40 % | 11 | 4 / 7 / 0 | −265 | 0.549 |
| careful: AQI vs careful: HIL-SERL | 12 | 12 / 0 / 0 | +3 443 | < 0.001 |
| careless: keep everything vs careless: HIL-SERL | 12 | 7 / 5 / 0 | +897 | 0.774 |

**Pair by pair** (AULC in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | exp00 s0: 98/90, exp00 s1: 96/92, exp01 s0: 100/100, exp01 s1: 97/90, exp02 s0: 97/90, exp02 s1: 88/94, int00 s0: 97/67, int00 s1: 89/80, int01 s0: 90/62, int01 s1: 82/82, int02 s0: 88/78, int02 s1: 88/67 |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | exp00 s0: 98/76, exp00 s1: 96/86, exp01 s0: 100/98, exp01 s1: 97/89, exp02 s0: 97/84, exp02 s1: 88/84, int00 s0: 97/89, int00 s1: 89/62, int01 s0: 90/48, int01 s1: 82/94, int02 s0: 88/88, int02 s1: 88/41 |
| careless: imitate all vs careful: imitate all | exp00 s0: 90/92, exp00 s1: 92/96, exp01 s0: 100/100, exp01 s1: 90/100, exp02 s0: 90/90, exp02 s1: 94/90, int00 s0: 67/88, int00 s1: 80/88, int01 s0: 62/96, int01 s1: 82/83, int02 s0: 78/100, int02 s1: 67/90 |
| careless: asks 15 % vs careless: keep everything | exp00 s0: 80/90, exp00 s1: 61/80, exp01 s0: 80/89, exp01 s1: 62/89, exp02 s0: 76/84, exp02 s1: 79/70, int00 s0: 70/71, int00 s1: 70/73, int01 s0: 70/69, int01 s1: 77/72, int02 s0: 81/80, int02 s1: 72/76 |
| careless: asks 15 % vs careless: random requests | exp00 s0: 80/72, exp00 s1: 61/70, exp01 s0: 80/71, exp01 s1: 62/48, exp02 s0: 76/69, exp02 s1: 79/60, int00 s0: 70/60, int00 s1: 70/48, int01 s0: 70/61, int01 s1: 77/30, int02 s0: 81/67, int02 s1: 72/48 |
| careless: AQI vs careless: HIL-SERL | exp00 s0: 93/87, exp00 s1: 93/80, exp01 s0: 87/90, exp01 s1: 92/73, exp02 s0: 98/80, exp02 s1: 97/34, int00 s0: 86/90, int00 s1: 84/50, int01 s0: 72/67, int01 s1: 84/61, int02 s0: 86/90, int02 s1: 91/61 |
| careless: E2HiL vs careless: HIL-SERL | exp00 s0: 79/87, exp00 s1: 76/80, exp01 s0: 84/90, exp01 s1: 72/73, exp02 s0: 80/80, exp02 s1: 67/34, int00 s0: 80/90, int00 s1: 59/50, int01 s0: 78/67, int01 s1: 63/61, int02 s0: 81/90, int02 s1: 49/61 |
| careful: E2HiL vs careful: HIL-SERL | exp00 s0: 90/86, exp00 s1: 78/61, exp01 s0: 86/52, exp01 s1: 50/72, exp02 s0: 73/70, exp02 s1: 80/80, int00 s0: 89/80, int00 s1: 70/70, int01 s0: 74/80, int01 s1: 72/70, int02 s0: 80/79, int02 s1: 70/70 |
| careless: E2HiL vs careless: E2HiL's mask only | exp00 s0: 79/89, exp00 s1: 76/34, exp01 s0: 84/80, exp01 s1: 72/46, exp02 s0: 80/86, exp02 s1: 67/79, int00 s0: 80/61, int00 s1: 59/42, int01 s0: 78/80, int01 s1: 63/63, int02 s0: 81/80, int02 s1: 49/44 |
| careless: imitate all vs careless: keep everything | exp00 s0: 90/90, exp00 s1: 92/80, exp01 s0: 100/89, exp01 s1: 90/89, exp02 s0: 90/84, exp02 s1: 94/70, int00 s0: 67/71, int00 s1: 80/73, int01 s0: 62/69, int01 s1: 82/72, int02 s0: 78/80, int02 s1: 67/76 |
| careful: imitate all vs careful: keep everything | exp00 s0: 92/94, exp00 s1: 96/80, exp01 s0: 100/90, exp01 s1: 100/92, exp02 s0: 90/90, exp02 s1: 90/90, int00 s0: 88/80, int00 s1: 88/72, int01 s0: 96/91, int01 s1: 83/80, int02 s0: 100/84, int02 s1: 90/81 |
| careless: keep everything vs careful: keep everything | exp00 s0: 90/94, exp00 s1: 80/80, exp01 s0: 89/90, exp01 s1: 89/92, exp02 s0: 84/90, exp02 s1: 70/90, int00 s0: 71/80, int00 s1: 73/72, int01 s0: 69/91, int01 s1: 72/80, int02 s0: 80/84, int02 s1: 76/81 |
| careless: imitate, perfect filter vs careless: imitate all | exp00 s0: 90/90, exp00 s1: 100/92, exp01 s0: 100/100, exp01 s1: 100/90, exp02 s0: 93/90, exp02 s1: 92/94, int00 s0: 79/67, int00 s1: 87/80, int01 s0: 87/62, int01 s1: 77/82, int02 s0: 98/78, int02 s1: 84/67 |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | exp00 s0: 98/90, exp00 s1: 96/100, exp01 s0: 100/100, exp01 s1: 97/100, exp02 s0: 97/93, exp02 s1: 88/92, int00 s0: 97/79, int00 s1: 89/87, int01 s0: 90/87, int01 s1: 82/77, int02 s0: 88/98, int02 s1: 88/84 |
| careless: imitate, discard lowest 40 % vs careful: imitate all | exp00 s0: 98/92, exp00 s1: 96/96, exp01 s0: 100/100, exp01 s1: 97/100, exp02 s0: 97/90, exp02 s1: 88/90, int00 s0: 97/88, int00 s1: 89/88, int01 s0: 90/96, int01 s1: 82/83, int02 s0: 88/100, int02 s1: 88/90 |
| careless: asks 15 % + imitate all vs careless: imitate all | exp00 s0: 93/90, exp00 s1: 93/92, exp01 s0: 88/100, exp01 s1: 98/90, exp02 s0: 98/90, exp02 s1: 96/94, int00 s0: 83/67, int00 s1: 84/80, int01 s0: 88/62, int01 s1: 88/82, int02 s0: 92/78, int02 s1: 58/67 |
| careless: AQI vs careless: asks 15 % + imitate all | exp00 s0: 93/93, exp00 s1: 93/93, exp01 s0: 87/88, exp01 s1: 92/98, exp02 s0: 98/98, exp02 s1: 97/96, int00 s0: 86/83, int00 s1: 84/84, int01 s0: 72/88, int01 s1: 84/88, int02 s0: 86/92, int02 s1: 91/58 |
| careless: AQI vs careless: imitate, discard lowest 40 % | exp00 s0: 93/98, exp00 s1: 93/96, exp01 s0: 87/100, exp01 s1: 92/97, exp02 s0: 98/97, exp02 s1: 97/88, int00 s0: 86/97, int00 s1: 84/89, int01 s0: 72/90, int01 s1: 84/82, int02 s0: 86/88, int02 s1: 91/88 |
| careful: AQI vs careful: HIL-SERL | exp00 s0: 92/86, exp00 s1: 98/61, exp01 s0: 92/52, exp01 s1: 99/72, exp02 s0: 99/70, exp02 s1: 93/80, int00 s0: 90/80, int00 s1: 89/70, int01 s0: 92/80, int01 s1: 94/70, int02 s0: 97/79, int02 s1: 93/70 |
| careless: keep everything vs careless: HIL-SERL | exp00 s0: 90/87, exp00 s1: 80/80, exp01 s0: 89/90, exp01 s1: 89/73, exp02 s0: 84/80, exp02 s1: 70/34, int00 s0: 71/90, int00 s1: 73/50, int01 s0: 69/67, int01 s1: 72/61, int02 s0: 80/90, int02 s1: 76/61 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none. *Ruler check*: the first checkpoint from which the ruler solves at least 8 of its 9 poses twice in a row; it does not depend on the stop rule (the runs train their whole budget), but it uses the deterministic policy.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) | ruler check: reached | ruler check: median |
|---|---|---|---|---|---|---|---|---|---|
| careless: imitate all (`bc`) | 12 | 12 | 7 | 5 251 | 5 066–10 477 | 6 242 | expert 5 760 (6/6), intermediate 5 232 (6/6) | 10 of 12 (1 already at the first checkpoint) | 5 000 |
| careless: imitate, discard lowest 40 % (`bc-discard`) | 12 | 12 | 5 | 6 268 | 5 017–9 921 | 6 660 | expert 5 428 (6/6), intermediate 6 874 (6/6) | 12 of 12 (2 already at the first checkpoint) | 4 000 |
| careless: imitate, random 40 % out (`bc-random`) | 12 | 11 | 1 | 7 386 | 5 844–11 865 | ≥ 8 931 | expert 7 270 (6/6), intermediate 8 852 (5/6) | 10 of 12 | 7 000 |
| careful: imitate all (`bc-careful`) | 12 | 12 | 9 | 5 144 | 5 015–7 277 | 5 637 | expert 5 228 (6/6), intermediate 5 134 (6/6) | 12 of 12 (3 already at the first checkpoint) | 4 000 |
| careless: keep everything (`keepall`) | 12 | 12 | 2 | 8 354 | 5 265–9 218 | 7 899 | expert 7 429 (6/6), intermediate 8 766 (6/6) | 12 of 12 | 7 000 |
| careless: asks 15 % (`asks-15`) | 12 | 12 | 0 | 9 276 | 7 324–10 824 | 9 138 | expert 9 276 (6/6), intermediate 9 004 (6/6) | 12 of 12 | 8 000 |
| careless: random requests (`random-15`) | 12 | 12 | 0 | 10 872 | 9 432–17 185 | 11 915 | expert 10 034 (6/6), intermediate 13 514 (6/6) | 12 of 12 | 10 000 |
| careless: HIL-SERL (`hilserl`) | 12 | 12 | 1 | 9 349 | 5 048–16 813 | 9 833 | expert 9 024 (6/6), intermediate 9 525 (6/6) | 12 of 12 | 7 000 |
| careless: AQI (`aqi`) | 12 | 11 | 8 | 5 268 | 5 037–11 493 | ≥ 7 394 | expert 5 238 (6/6), intermediate 7 768 (5/6) | 12 of 12 | 4 000 |
| careless: E2HiL (`e2hil`) | 12 | 12 | 0 | 9 240 | 7 397–13 853 | 9 878 | expert 8 838 (6/6), intermediate 10 075 (6/6) | 12 of 12 | 8 000 |
| careful: HIL-SERL (`hilserl-careful`) | 12 | 12 | 0 | 8 706 | 6 290–12 507 | 9 022 | expert 9 172 (6/6), intermediate 8 706 (6/6) | 12 of 12 | 8 000 |
| careful: E2HiL (`e2hil-careful`) | 12 | 12 | 1 | 8 320 | 5 423–13 828 | 8 685 | expert 7 700 (6/6), intermediate 9 060 (6/6) | 12 of 12 | 6 000 |
| careless: E2HiL's mask only (`e2hil-mean`) | 12 | 12 | 0 | 10 794 | 6 592–17 033 | 11 018 | expert 7 439 (6/6), intermediate 13 274 (6/6) | 12 of 12 | 8 000 |
| careful: keep everything (`keepall-careful`) | 12 | 12 | 5 | 6 380 | 5 019–9 718 | 6 723 | expert 5 334 (6/6), intermediate 7 740 (6/6) | 12 of 12 | 5 000 |
| careless: imitate, perfect filter (`bc-perfect`) | 12 | 12 | 7 | 5 360 | 5 010–8 686 | 6 174 | expert 5 130 (6/6), intermediate 5 939 (6/6) | 12 of 12 (4 already at the first checkpoint) | 4 000 |
| careless: asks 15 % + imitate all (`asks-15-bc`) | 12 | 12 | 6 | 5 748 | 5 018–13 094 | 6 513 | expert 5 736 (6/6), intermediate 6 318 (6/6) | 11 of 12 (1 already at the first checkpoint) | 4 000 |
| careful: AQI (`aqi-careful`) | 12 | 12 | 11 | 5 107 | 5 003–7 416 | 5 352 | expert 5 018 (6/6), intermediate 5 183 (6/6) | 12 of 12 (2 already at the first checkpoint) | 4 000 |
| careful: imitate, discard lowest 40 % (`bc-discard-careful`) | 12 | 12 | 8 | 5 356 | 5 006–7 722 | 5 897 | expert 5 078 (6/6), intermediate 5 666 (6/6) | 12 of 12 (7 already at the first checkpoint) | 2 000 |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 3 / 5 / 4 | 0 / 0 | −418 | 0.727 | 0.461 | −31, p 1.000 (dropped int02 s1: −4 677) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 12 | 7 / 1 / 4 | 0 / 1 | +2 271 | 0.070 | 0.109 | +1 216, p 0.125 (dropped int01 s0: +13 880) | suggestive, not significant |
| careless: imitate all vs careful: imitate all | 12 | 1 / 3 / 8 | 0 / 0 | −605 | 0.625 | 0.625 | −174, p 1.000 (dropped int01 s0: −5 340) | not distinguishable |
| careless: asks 15 % vs careless: keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −1 239 | 0.070 | 0.016 | −986, p 0.125 (dropped exp01 s1: −4 027) | suggestive, not significant |
| careless: asks 15 % vs careless: random requests | 12 | 8 / 1 / 3 | 0 / 0 | +2 776 | 0.039 | 0.008 | +2 368, p 0.070 (dropped int01 s1: +7 263) | consistent: holds pair by pair and without the most extreme pair |
| careless: AQI vs careless: HIL-SERL | 12 | 7 / 3 / 2 | 1 / 0 | +2 439 | 0.344 | 0.105 | +1 607, p 0.508 (dropped exp02 s1: +11 589) | not distinguishable |
| careless: E2HiL vs careless: HIL-SERL | 12 | 3 / 5 / 4 | 0 / 0 | −44 | 0.727 | 0.742 | −543, p 0.453 (dropped exp02 s1: +5 438) | not distinguishable |
| careful: E2HiL vs careful: HIL-SERL | 12 | 3 / 3 / 6 | 0 / 0 | +336 | 1.000 | 0.688 | −126, p 1.000 (dropped exp01 s0: +5 422) | not distinguishable |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 5 / 5 / 2 | 0 / 0 | +1 140 | 1.000 | 0.322 | +529, p 1.000 (dropped exp00 s1: +7 869) | not distinguishable |
| careless: imitate all vs careless: keep everything | 12 | 7 / 1 / 4 | 0 / 0 | +1 657 | 0.070 | 0.016 | +1 468, p 0.125 (dropped int02 s1: +3 741) | suggestive, not significant |
| careful: imitate all vs careful: keep everything | 12 | 6 / 2 / 4 | 0 / 0 | +1 086 | 0.289 | 0.055 | +814, p 0.453 (dropped int00 s1: +4 073) | not distinguishable |
| careless: keep everything vs careful: keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −1 176 | 0.070 | 0.039 | −984, p 0.125 (dropped exp02 s1: −3 291) | suggestive, not significant |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 3 / 2 / 7 | 0 / 0 | +68 | 1.000 | 0.812 | +277, p 0.625 (dropped exp00 s0: −2 227) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 1 / 3 / 8 | 0 / 0 | −486 | 0.625 | 0.625 | −210, p 1.000 (dropped int02 s1: −3 522) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 0 / 4 / 8 | 0 / 0 | −1 022 | 0.125 | 0.125 | −686, p 0.250 (dropped int02 s1: −4 719) | suggestive, not significant |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 2 / 2 / 8 | 0 / 0 | −271 | 1.000 | 1.000 | +418, p 1.000 (dropped int02 s1: −7 850) | not distinguishable |
| careless: AQI vs careless: asks 15 % + imitate all | 12 | 3 / 4 / 5 | 1 / 0 | −881 | 1.000 | 0.297 | −334, p 1.000 (dropped int02 s1: −6 906) | not distinguishable |
| careless: AQI vs careless: imitate, discard lowest 40 % | 12 | 4 / 3 / 5 | 1 / 0 | −734 | 1.000 | 0.688 | +115, p 0.688 (dropped int02 s1: −10 079) | not distinguishable |
| careful: AQI vs careful: HIL-SERL | 12 | 11 / 0 / 1 | 0 / 0 | +3 670 | < 0.001 | < 0.001 | +3 321, p 0.002 (dropped exp01 s0: +7 500) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careless: HIL-SERL | 12 | 6 / 2 / 4 | 0 / 0 | +1 934 | 0.289 | 0.148 | +1 337, p 0.453 (dropped exp02 s1: +8 503) | not distinguishable |

*The same comparisons with the ruler check* (first of two checkpoints in a row with at least 8 of 9 poses solved; every run has the same checkpoints, so equal values tie; *not converged* = never reached it):

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 5 / 3 / 4 | 0 / 2 | +3 833 | 0.727 | 0.125 | +2 545, p 1.000 (dropped int00 s0: +18 000) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 12 | 8 / 1 / 3 | 0 / 2 | +4 667 | 0.039 | 0.023 | +3 636, p 0.070 (dropped int01 s0: +16 000) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate all vs careful: imitate all | 12 | 2 / 6 / 4 | 2 / 0 | −4 333 | 0.289 | 0.062 | −3 273, p 0.453 (dropped int00 s0: −16 000) | not distinguishable |
| careless: asks 15 % vs careless: keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −1 667 | 0.070 | 0.047 | −1 273, p 0.125 (dropped exp01 s1: −6 000) | suggestive, not significant |
| careless: asks 15 % vs careless: random requests | 12 | 9 / 2 / 1 | 0 / 0 | +2 833 | 0.065 | 0.016 | +2 364, p 0.109 (dropped int01 s1: +8 000) | suggestive, not significant |
| careless: AQI vs careless: HIL-SERL | 12 | 9 / 2 / 1 | 0 / 0 | +3 833 | 0.065 | 0.022 | +3 091, p 0.109 (dropped exp02 s1: +12 000) | suggestive, not significant |
| careless: E2HiL vs careless: HIL-SERL | 12 | 3 / 6 / 3 | 0 / 0 | +0 | 0.508 | 0.820 | −545, p 0.289 (dropped exp02 s1: +6 000) | not distinguishable |
| careful: E2HiL vs careful: HIL-SERL | 12 | 5 / 2 / 5 | 0 / 0 | +833 | 0.453 | 0.469 | +364, p 0.688 (dropped exp01 s0: +6 000) | not distinguishable |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 4 / 4 / 4 | 0 / 0 | +833 | 1.000 | 0.438 | +182, p 1.000 (dropped exp00 s1: +8 000) | not distinguishable |
| careless: imitate all vs careless: keep everything | 12 | 5 / 5 / 2 | 2 / 0 | −2 000 | 1.000 | 0.553 | −1 091, p 1.000 (dropped int00 s0: −12 000) | not distinguishable |
| careful: imitate all vs careful: keep everything | 12 | 7 / 2 / 3 | 0 / 0 | +1 000 | 0.180 | 0.148 | +727, p 0.289 (dropped int02 s0: +4 000) | suggestive, not significant |
| careless: keep everything vs careful: keep everything | 12 | 0 / 7 / 5 | 0 / 0 | −1 333 | 0.016 | 0.016 | −1 091, p 0.031 (dropped exp02 s1: −4 000) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 7 / 1 / 4 | 0 / 2 | +4 167 | 0.070 | 0.031 | +3 273, p 0.125 (dropped int00 s0: +14 000) | suggestive, not significant |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 2 / 5 / 5 | 0 / 0 | −333 | 0.453 | 0.812 | +0, p 0.688 (dropped exp00 s1: −4 000) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 2 / 5 / 5 | 0 / 0 | −500 | 0.453 | 0.453 | −364, p 0.688 (dropped exp00 s1: −2 000) | not distinguishable |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 5 / 1 / 6 | 1 / 2 | +3 167 | 0.219 | 0.094 | +2 182, p 0.375 (dropped int00 s0: +14 000) | not distinguishable |
| careless: AQI vs careless: asks 15 % + imitate all | 12 | 2 / 5 / 5 | 0 / 1 | +500 | 0.453 | 0.594 | −909, p 0.219 (dropped int02 s1: +16 000) | not distinguishable |
| careless: AQI vs careless: imitate, discard lowest 40 % | 12 | 4 / 4 / 4 | 0 / 0 | −167 | 1.000 | 0.883 | +182, p 1.000 (dropped exp01 s0: −4 000) | not distinguishable |
| careful: AQI vs careful: HIL-SERL | 12 | 10 / 0 / 2 | 0 / 0 | +3 500 | 0.002 | 0.002 | +3 091, p 0.004 (dropped exp01 s0: +8 000) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careless: HIL-SERL | 12 | 7 / 2 / 3 | 0 / 0 | +2 167 | 0.180 | 0.094 | +1 636, p 0.289 (dropped exp02 s1: +8 000) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (*ruler per grid point*: one digit per checkpoint = poses solved out of 9, from the first environment-step checkpoint to the end; *help* = operator share of all training steps; *unaided in training* = share of the episodes in the last 6 000 steps solved without a takeover by the stochastic policy)

| run | tier | seed | AULC | success at the end | ruler per grid point | how it ended | steps to convergence | ruler check | help | takeovers | first success without help | unaided in training | final temperature | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `bc_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 066 | 5 066 | 4 000 | 48 % | 433 | 2 310 | 0 % | 0.0949 | 433 takeovers logged; 25 % careless |
| `bc_exp00_s1` | expert | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 6 731 | 6 731 | 4 000 | 54 % | 443 | 4 606 | 0 % | 0.0873 | 443 takeovers logged; 39 % careless |
| `bc_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 6 262 | 6 262 | ≤ 2 000 | 49 % | 394 | 4 252 | 0 % | 0.0842 | 394 takeovers logged; 42 % careless |
| `bc_exp01_s1` | expert | 1 | 90.0 % | 96.3 % | `4987999998` (2 000–20 000) | whole budget; would-be stop at 5 151 | 5 151 | 4 000 | 47 % | 386 | 2 765 | 0 % | 0.0842 | 386 takeovers logged; 40 % careless |
| `bc_exp02_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 245 | 7 245 | 4 000 | 46 % | 405 | 2 725 | 2 % | 0.0895 | 405 takeovers logged; 34 % careless |
| `bc_exp02_s1` | expert | 1 | 94.4 % | 100.0 % | `5899999999` (2 000–20 000) | whole budget; would-be stop at 5 258 | 5 258 | 4 000 | 52 % | 411 | 3 252 | 0 % | 0.0879 | 411 takeovers logged; 38 % careless |
| `bc_int00_s0` | intermediate | 0 | 66.7 % | 66.7 % | `0748779576` (2 000–20 000) | whole budget; would-be stop at 5 161 | 5 161 | not reached | 48 % | 253 | 1 860 | 0 % | 0.0673 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 253 takeovers logged; 45 % careless |
| `bc_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `1854999999` (2 000–20 000) | whole budget; would-be stop at 5 220 | 5 220 | 10 000 | 44 % | 233 | 2 806 | 4 % | 0.0725 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 233 takeovers logged; 43 % careless |
| `bc_int01_s0` | intermediate | 0 | 62.2 % | 88.9 % | `3346457996` (2 000–20 000) | whole budget; would-be stop at 10 477 | 10 477 | 16 000 | 38 % | 211 | 8 380 | 0 % | 0.0738 | 211 takeovers logged; 34 % careless |
| `bc_int01_s1` | intermediate | 1 | 82.2 % | 100.0 % | `0398999999` (2 000–20 000) | whole budget; would-be stop at 7 922 | 7 922 | 6 000 | 38 % | 205 | 5 898 | 7 % | 0.0726 | 205 takeovers logged; 37 % careless |
| `bc_int02_s0` | intermediate | 0 | 77.8 % | 92.6 % | `2279898898` (2 000–20 000) | whole budget; would-be stop at 5 167 | 5 167 | 8 000 | 44 % | 225 | 2 194 | 4 % | 0.0613 | 225 takeovers logged; 43 % careless |
| `bc_int02_s1` | intermediate | 1 | 66.7 % | 81.5 % | `0793667679` (2 000–20 000) | whole budget; would-be stop at 5 244 | 5 244 | not reached | 49 % | 243 | 2 588 | 0 % | 0.0606 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 243 takeovers logged; 57 % careless |
| `bc-discard_exp00_s0` | expert | 0 | 97.8 % | 100.0 % | `9799999999` (2 000–20 000) | whole budget; would-be stop at 7 289 | 7 289 | 6 000 | 43 % | 386 | 2 547 | 4 % | 0.1090 | 386 takeovers logged; 23 % careless; 149 dropped (40 % of them careless); by score_filter 149 |
| `bc-discard_exp00_s1` | expert | 1 | 95.6 % | 100.0 % | `8699999999` (2 000–20 000) | whole budget; would-be stop at 5 221 | 5 221 | 6 000 | 47 % | 385 | 2 955 | 0 % | 0.1020 | 385 takeovers logged; 38 % careless; 132 dropped (74 % of them careless); by score_filter 132 |
| `bc-discard_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 032 | 5 032 | ≤ 2 000 | 49 % | 406 | 2 001 | 0 % | 0.1062 | 406 takeovers logged; 42 % careless; 148 dropped (80 % of them careless); by score_filter 148 |
| `bc-discard_exp01_s1` | expert | 1 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 078 | 5 078 | 4 000 | 47 % | 392 | 2 825 | 0 % | 0.1032 | 392 takeovers logged; 40 % careless; 141 dropped (77 % of them careless); by score_filter 141 |
| `bc-discard_exp02_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 7 313 | 7 313 | 4 000 | 45 % | 385 | 1 865 | 3 % | 0.1074 | 385 takeovers logged; 35 % careless; 151 dropped (68 % of them careless); by score_filter 151 |
| `bc-discard_exp02_s1` | expert | 1 | 87.8 % | 92.6 % | `0999999898` (2 000–20 000) | whole budget; would-be stop at 5 635 | 5 635 | 4 000 | 44 % | 373 | 3 618 | 0 % | 0.1082 | 373 takeovers logged; 36 % careless; 135 dropped (73 % of them careless); by score_filter 135 |
| `bc-discard_int00_s0` | intermediate | 0 | 96.7 % | 100.0 % | `8997999999` (2 000–20 000) | whole budget; would-be stop at 5 017 | 5 017 | ≤ 2 000 | 41 % | 227 | 2 307 | 3 % | 0.0773 | 227 takeovers logged; 43 % careless; 84 dropped (67 % of them careless); by score_filter 84 |
| `bc-discard_int00_s1` | intermediate | 1 | 88.9 % | 100.0 % | `0998999999` (2 000–20 000) | whole budget; would-be stop at 6 417 | 6 417 | 4 000 | 42 % | 230 | 4 367 | 0 % | 0.0783 | 230 takeovers logged; 43 % careless; 87 dropped (70 % of them careless); by score_filter 87 |
| `bc-discard_int01_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 120 | 6 120 | 4 000 | 41 % | 233 | 4 042 | 0 % | 0.0755 | 233 takeovers logged; 32 % careless; 83 dropped (57 % of them careless); by score_filter 83 |
| `bc-discard_int01_s1` | intermediate | 1 | 82.2 % | 100.0 % | `0687989999` (2 000–20 000) | whole budget; would-be stop at 9 542 | 9 542 | 10 000 | 45 % | 223 | 5 200 | 15 % | 0.0710 | 223 takeovers logged; 35 % careless; 86 dropped (64 % of them careless); by score_filter 86 |
| `bc-discard_int02_s0` | intermediate | 0 | 87.8 % | 96.3 % | `3988889899` (2 000–20 000) | whole budget; would-be stop at 7 332 | 7 332 | 4 000 | 41 % | 222 | 2 700 | 0 % | 0.0600 | 222 takeovers logged; 42 % careless; 94 dropped (66 % of them careless); by score_filter 94 |
| `bc-discard_int02_s1` | intermediate | 1 | 87.8 % | 92.6 % | `3699999898` (2 000–20 000) | whole budget; would-be stop at 9 921 | 9 921 | 6 000 | 41 % | 221 | 3 488 | 14 % | 0.0682 | 221 takeovers logged; 55 % careless; 90 dropped (73 % of them careless); by score_filter 90 |
| `bc-random_exp00_s0` | expert | 0 | 75.6 % | 100.0 % | `0188789999` (2 000–20 000) | whole budget; would-be stop at 8 834 | 8 834 | 6 000 | 49 % | 406 | 6 737 | 0 % | 0.0902 | 406 takeovers logged; 23 % careless; 169 dropped (22 % of them careless); by random_filter 169 |
| `bc-random_exp00_s1` | expert | 1 | 85.6 % | 100.0 % | `0699989999` (2 000–20 000) | whole budget; would-be stop at 7 165 | 7 165 | 6 000 | 49 % | 398 | 3 102 | 5 % | 0.0756 | 398 takeovers logged; 38 % careless; 166 dropped (42 % of them careless); by random_filter 166 |
| `bc-random_exp01_s0` | expert | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 7 375 | 7 375 | 4 000 | 45 % | 367 | 3 121 | 2 % | 0.0760 | 367 takeovers logged; 41 % careless; 155 dropped (36 % of them careless); by random_filter 155 |
| `bc-random_exp01_s1` | expert | 1 | 88.9 % | 92.6 % | `1999999988` (2 000–20 000) | whole budget; would-be stop at 7 109 | 7 109 | 4 000 | 49 % | 391 | 2 262 | 0 % | 0.0736 | 391 takeovers logged; 40 % careless; 164 dropped (39 % of them careless); by random_filter 164 |
| `bc-random_exp02_s0` | expert | 0 | 84.4 % | 100.0 % | `6179899999` (2 000–20 000) | whole budget; would-be stop at 7 397 | 7 397 | 8 000 | 45 % | 372 | 2 106 | 0 % | 0.0778 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 372 takeovers logged; 35 % careless; 155 dropped (40 % of them careless); by random_filter 155 |
| `bc-random_exp02_s1` | expert | 1 | 84.4 % | 100.0 % | `0979699999` (2 000–20 000) | whole budget; would-be stop at 5 844 | 5 844 | 12 000 | 50 % | 413 | 3 810 | 0 % | 0.0857 | 413 takeovers logged; 38 % careless; 172 dropped (34 % of them careless); by random_filter 172 |
| `bc-random_int00_s0` | intermediate | 0 | 88.9 % | 100.0 % | `1899998999` (2 000–20 000) | whole budget; would-be stop at 7 262 | 7 262 | 4 000 | 49 % | 253 | 2 291 | 0 % | 0.0623 | 253 takeovers logged; 45 % careless; 107 dropped (42 % of them careless); by random_filter 107 |
| `bc-random_int00_s1` | intermediate | 1 | 62.2 % | 77.8 % | `6014798867` (2 000–20 000) | whole budget; would-be stop at 11 865 | 11 865 | 12 000 | 39 % | 206 | 2 263 | 0 % | 0.0628 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 206 takeovers logged; 41 % careless; 91 dropped (42 % of them careless); by random_filter 91 |
| `bc-random_int01_s0` | intermediate | 0 | 47.8 % | 74.1 % | `0211667767` (2 000–20 000) | whole budget; no would-be stop | not converged (> 20 000) | not reached | 40 % | 207 | – | 0 % | 0.0554 | no success without help in training; 207 takeovers logged; 34 % careless; 91 dropped (35 % of them careless); by random_filter 91 |
| `bc-random_int01_s1` | intermediate | 1 | 94.4 % | 96.3 % | `9798899998` (2 000–20 000) | whole budget; would-be stop at 10 010 | 10 010 | 6 000 | 43 % | 233 | 3 594 | 0 % | 0.0650 | 233 takeovers logged; 36 % careless; 100 dropped (35 % of them careless); by random_filter 100 |
| `bc-random_int02_s0` | intermediate | 0 | 87.8 % | 100.0 % | `7947889999` (2 000–20 000) | whole budget; would-be stop at 7 695 | 7 695 | 10 000 | 38 % | 211 | 3 479 | 6 % | 0.0567 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 211 takeovers logged; 42 % careless; 93 dropped (51 % of them careless); by random_filter 93 |
| `bc-random_int02_s1` | intermediate | 1 | 41.1 % | 70.4 % | `0214065487` (2 000–20 000) | whole budget; would-be stop at 6 615 | 6 615 | not reached | 50 % | 255 | 4 529 | 0 % | 0.0539 | 255 takeovers logged; 54 % careless; 107 dropped (55 % of them careless); by random_filter 107 |
| `careful/bc_exp00_s0` | expert | 0 | 92.2 % | 100.0 % | `5699999999` (2 000–20 000) | whole budget; would-be stop at 7 050 | 7 050 | 6 000 | 40 % | 422 | 2 647 | 0 % | 0.1079 | 422 takeovers logged |
| `careful/bc_exp00_s1` | expert | 1 | 95.6 % | 100.0 % | `5999999999` (2 000–20 000) | whole budget; would-be stop at 5 054 | 5 054 | 4 000 | 40 % | 422 | 1 597 | 2 % | 0.1112 | 422 takeovers logged |
| `careful/bc_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 150 | 5 150 | ≤ 2 000 | 34 % | 389 | 2 251 | 2 % | 0.1130 | 389 takeovers logged |
| `careful/bc_exp01_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 305 | 5 305 | ≤ 2 000 | 39 % | 421 | 3 253 | 0 % | 0.1129 | 421 takeovers logged |
| `careful/bc_exp02_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 126 | 7 126 | 4 000 | 37 % | 402 | 2 359 | 0 % | 0.1135 | 402 takeovers logged |
| `careful/bc_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 015 | 5 015 | 4 000 | 37 % | 414 | 2 394 | 0 % | 0.1150 | 414 takeovers logged |
| `careful/bc_int00_s0` | intermediate | 0 | 87.8 % | 96.3 % | `0899999899` (2 000–20 000) | whole budget; would-be stop at 5 132 | 5 132 | 4 000 | 37 % | 239 | 1 872 | 3 % | 0.0880 | 239 takeovers logged |
| `careful/bc_int00_s1` | intermediate | 1 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 5 124 | 5 124 | 6 000 | 39 % | 251 | 3 096 | 0 % | 0.0870 | 251 takeovers logged |
| `careful/bc_int01_s0` | intermediate | 0 | 95.6 % | 92.6 % | `7999999799` (2 000–20 000) | whole budget; would-be stop at 5 137 | 5 137 | 4 000 | 37 % | 243 | 1 614 | 4 % | 0.0891 | 243 takeovers logged |
| `careful/bc_int01_s1` | intermediate | 1 | 83.3 % | 100.0 % | `0678999999` (2 000–20 000) | whole budget; would-be stop at 7 277 | 7 277 | 8 000 | 38 % | 227 | 1 694 | 6 % | 0.0884 | 227 takeovers logged |
| `careful/bc_int02_s0` | intermediate | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 076 | 5 076 | ≤ 2 000 | 41 % | 237 | 3 020 | 3 % | 0.0818 | 237 takeovers logged |
| `careful/bc_int02_s1` | intermediate | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 202 | 5 202 | 4 000 | 41 % | 237 | 2 375 | 0 % | 0.0845 | 237 takeovers logged |
| `keepall_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 428 | 5 428 | 4 000 | 42 % | 378 | 3 137 | 81 % | 0.0006 | 378 takeovers logged; 23 % careless |
| `keepall_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 398 | 8 398 | 6 000 | 53 % | 403 | 6 382 | 68 % | 0.0007 | 403 takeovers logged; 39 % careless |
| `keepall_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 7 618 | 7 618 | 4 000 | 49 % | 390 | 3 400 | 71 % | 0.0007 | 390 takeovers logged; 42 % careless |
| `keepall_exp01_s1` | expert | 1 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 5 265 | 5 265 | 4 000 | 53 % | 438 | 3 240 | 60 % | 0.0007 | 438 takeovers logged; 42 % careless |
| `keepall_exp02_s0` | expert | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 240 | 7 240 | 6 000 | 49 % | 380 | 5 178 | 68 % | 0.0007 | 380 takeovers logged; 35 % careless |
| `keepall_exp02_s1` | expert | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 310 | 8 310 | 8 000 | 53 % | 408 | 6 269 | 62 % | 0.0009 | 408 takeovers logged; 38 % careless |
| `keepall_int00_s0` | intermediate | 0 | 71.1 % | 100.0 % | `0019999999` (2 000–20 000) | whole budget; would-be stop at 8 897 | 8 897 | 8 000 | 33 % | 171 | 6 895 | 92 % | 0.0006 | 171 takeovers logged; 39 % careless |
| `keepall_int00_s1` | intermediate | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 8 636 | 8 636 | 8 000 | 26 % | 158 | 6 607 | 94 % | 0.0006 | 158 takeovers logged; 38 % careless |
| `keepall_int01_s0` | intermediate | 0 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 9 218 | 9 218 | 8 000 | 30 % | 162 | 7 198 | 92 % | 0.0006 | 162 takeovers logged; 31 % careless |
| `keepall_int01_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 8 208 | 8 208 | 8 000 | 27 % | 148 | 6 199 | 96 % | 0.0007 | 148 takeovers logged; 32 % careless |
| `keepall_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 588 | 8 588 | 6 000 | 34 % | 167 | 6 571 | 93 % | 0.0006 | 167 takeovers logged; 40 % careless |
| `keepall_int02_s1` | intermediate | 1 | 75.6 % | 100.0 % | `1049999999` (2 000–20 000) | whole budget; would-be stop at 8 985 | 8 985 | 8 000 | 35 % | 168 | 6 944 | 92 % | 0.0006 | 168 takeovers logged; 56 % careless |
| `asks-15_exp00_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 901 | 7 901 | 6 000 | 46 % | 672 | 5 883 | 24 % | 0.0006 | 672 takeovers logged; 81 % requested; 31 % careless |
| `asks-15_exp00_s1` | expert | 1 | 61.1 % | 100.0 % | `0100999999` (2 000–20 000) | whole budget; would-be stop at 10 572 | 10 572 | 10 000 | 40 % | 539 | 8 526 | 40 % | 0.0008 | 539 takeovers logged; 81 % requested; 36 % careless |
| `asks-15_exp01_s0` | expert | 0 | 80.0 % | 96.3 % | `1099999989` (2 000–20 000) | whole budget; would-be stop at 9 259 | 9 259 | 6 000 | 45 % | 607 | 5 216 | 20 % | 0.0006 | 607 takeovers logged; 82 % requested; 42 % careless |
| `asks-15_exp01_s1` | expert | 1 | 62.2 % | 100.0 % | `0011999999` (2 000–20 000) | whole budget; would-be stop at 9 292 | 9 292 | 10 000 | 46 % | 583 | 7 115 | 40 % | 0.0007 | 583 takeovers logged; 80 % requested; 45 % careless |
| `asks-15_exp02_s0` | expert | 0 | 75.6 % | 100.0 % | `0159899999` (2 000–20 000) | whole budget; would-be stop at 10 824 | 10 824 | 8 000 | 44 % | 590 | 4 583 | 22 % | 0.0007 | 590 takeovers logged; 84 % requested; 38 % careless |
| `asks-15_exp02_s1` | expert | 1 | 78.9 % | 100.0 % | `0099899999` (2 000–20 000) | whole budget; would-be stop at 8 121 | 8 121 | 6 000 | 43 % | 546 | 3 966 | 40 % | 0.0007 | 546 takeovers logged; 79 % requested; 40 % careless |
| `asks-15_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0029799999` (2 000–20 000) | whole budget; would-be stop at 8 513 | 8 513 | 12 000 | 34 % | 336 | 6 512 | 72 % | 0.0006 | 336 takeovers logged; 44 % requested; 48 % careless |
| `asks-15_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0018999999` (2 000–20 000) | whole budget; would-be stop at 7 324 | 7 324 | 8 000 | 32 % | 316 | 5 316 | 75 % | 0.0006 | 316 takeovers logged; 41 % requested; 40 % careless |
| `asks-15_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0207999999` (2 000–20 000) | whole budget; would-be stop at 10 649 | 10 649 | 10 000 | 33 % | 292 | 8 588 | 69 % | 0.0007 | 292 takeovers logged; 46 % requested; 36 % careless |
| `asks-15_int01_s1` | intermediate | 1 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 9 922 | 9 922 | 8 000 | 32 % | 313 | 5 887 | 73 % | 0.0006 | 313 takeovers logged; 41 % requested; 35 % careless |
| `asks-15_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 791 | 7 791 | 6 000 | 33 % | 311 | 5 783 | 78 % | 0.0007 | 311 takeovers logged; 50 % requested; 44 % careless |
| `asks-15_int02_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0038999999` (2 000–20 000) | whole budget; would-be stop at 9 494 | 9 494 | 8 000 | 34 % | 290 | 5 473 | 78 % | 0.0007 | 290 takeovers logged; 43 % requested; 50 % careless |
| `random-15_exp00_s0` | expert | 0 | 72.2 % | 100.0 % | `0209999999` (2 000–20 000) | whole budget; would-be stop at 10 051 | 10 051 | 8 000 | 27 % | 482 | 8 039 | 59 % | 0.0007 | 482 takeovers logged; 86 % requested; 25 % careless |
| `random-15_exp00_s1` | expert | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 018 | 10 018 | 8 000 | 27 % | 470 | 7 992 | 54 % | 0.0008 | 470 takeovers logged; 86 % requested; 37 % careless |
| `random-15_exp01_s0` | expert | 0 | 71.1 % | 100.0 % | `0109999999` (2 000–20 000) | whole budget; would-be stop at 9 868; retried: the first attempt diverged (NaN within 100 learner steps) | 9 868 | 8 000 | 27 % | 467 | 7 865 | 63 % | 0.0007 | 467 takeovers logged; 87 % requested; 40 % careless |
| `random-15_exp01_s1` | expert | 1 | 47.8 % | 100.0 % | `0000079999` (2 000–20 000) | whole budget; would-be stop at 14 022 | 14 022 | 14 000 | 27 % | 463 | 12 013 | 53 % | 0.0009 | 463 takeovers logged; 90 % requested; 43 % careless |
| `random-15_exp02_s0` | expert | 0 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 9 529 | 9 529 | 8 000 | 27 % | 467 | 7 524 | 60 % | 0.0006 | 467 takeovers logged; 87 % requested; 35 % careless |
| `random-15_exp02_s1` | expert | 1 | 60.0 % | 100.0 % | `0000999999` (2 000–20 000) | whole budget; would-be stop at 10 897 | 10 897 | 10 000 | 27 % | 481 | 8 889 | 59 % | 0.0007 | 481 takeovers logged; 86 % requested; 40 % careless |
| `random-15_int00_s0` | intermediate | 0 | 60.0 % | 100.0 % | `0000999999` (2 000–20 000) | whole budget; would-be stop at 14 098 | 14 098 | 10 000 | 22 % | 316 | 5 762 | 79 % | 0.0007 | 316 takeovers logged; 50 % requested; 48 % careless |
| `random-15_int00_s1` | intermediate | 1 | 47.8 % | 100.0 % | `0000079999` (2 000–20 000) | whole budget; would-be stop at 13 672 | 13 672 | 14 000 | 22 % | 324 | 11 610 | 66 % | 0.0005 | 324 takeovers logged; 56 % requested; 41 % careless |
| `random-15_int01_s0` | intermediate | 0 | 61.1 % | 100.0 % | `0005599999` (2 000–20 000) | whole budget; would-be stop at 10 847 | 10 847 | 12 000 | 22 % | 333 | 8 796 | 75 % | 0.0006 | 333 takeovers logged; 55 % requested; 40 % careless |
| `random-15_int01_s1` | intermediate | 1 | 30.0 % | 100.0 % | `0000000999` (2 000–20 000) | whole budget; would-be stop at 17 185 | 17 185 | 16 000 | 22 % | 329 | 15 140 | 66 % | 0.0005 | 329 takeovers logged; 59 % requested; 35 % careless |
| `random-15_int02_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0105999999` (2 000–20 000) | whole budget; would-be stop at 9 432; retried: the first attempt diverged (NaN within 100 learner steps) | 9 432 | 10 000 | 22 % | 314 | 7 429 | 79 % | 0.0006 | 314 takeovers logged; 47 % requested; 45 % careless |
| `random-15_int02_s1` | intermediate | 1 | 47.8 % | 96.3 % | `0000359899` (2 000–20 000) | whole budget; would-be stop at 13 356 | 13 356 | 14 000 | 23 % | 300 | 11 327 | 79 % | 0.0006 | 300 takeovers logged; 47 % requested; 49 % careless |
| `hilserl_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 6 111 | 6 111 | 6 000 | 51 % | 424 | 4 108 | 64 % | 0.0007 |  |
| `hilserl_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `1098999999` (2 000–20 000) | whole budget; would-be stop at 9 206 | 9 206 | 6 000 | 55 % | 416 | 7 100 | 54 % | 0.0008 |  |
| `hilserl_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 048 | 5 048 | 4 000 | 50 % | 413 | 2 784 | 72 % | 0.0007 |  |
| `hilserl_exp01_s1` | expert | 1 | 73.3 % | 100.0 % | `0408999999` (2 000–20 000) | whole budget; would-be stop at 11 224 | 11 224 | 8 000 | 46 % | 371 | 7 213 | 67 % | 0.0008 |  |
| `hilserl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 841 | 8 841 | 6 000 | 49 % | 415 | 4 823 | 69 % | 0.0007 |  |
| `hilserl_exp02_s1` | expert | 1 | 34.4 % | 100.0 % | `0000040999` (2 000–20 000) | whole budget; would-be stop at 16 813 | 16 813 | 16 000 | 41 % | 335 | 14 763 | 45 % | 0.0009 |  |
| `hilserl_int00_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 598 | 6 598 | 4 000 | 28 % | 157 | 4 527 | 96 % | 0.0007 |  |
| `hilserl_int00_s1` | intermediate | 1 | 50.0 % | 100.0 % | `0500094999` (2 000–20 000) | whole budget; would-be stop at 14 596 | 14 596 | 16 000 | 49 % | 232 | 3 955 | 74 % | 0.0009 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int01_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0006999999` (2 000–20 000) | whole budget; would-be stop at 9 492 | 9 492 | 10 000 | 27 % | 148 | 7 486 | 89 % | 0.0007 |  |
| `hilserl_int01_s1` | intermediate | 1 | 61.1 % | 100.0 % | `0005599999` (2 000–20 000) | whole budget; would-be stop at 9 558 | 9 558 | 12 000 | 41 % | 200 | 7 534 | 87 % | 0.0008 |  |
| `hilserl_int02_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 820 | 7 820 | 4 000 | 30 % | 156 | 3 811 | 94 % | 0.0007 |  |
| `hilserl_int02_s1` | intermediate | 1 | 61.1 % | 100.0 % | `0005599999` (2 000–20 000) | whole budget; would-be stop at 12 693 | 12 693 | 12 000 | 39 % | 188 | 10 685 | 90 % | 0.0008 |  |
| `aqi_exp00_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 562 | 5 562 | 4 000 | 43 % | 468 | 3 544 | 0 % | 0.1189 | 468 takeovers logged; 89 % requested; 25 % careless; 182 dropped (51 % of them careless); by score_filter 182 |
| `aqi_exp00_s1` | expert | 1 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 113 | 5 113 | 4 000 | 41 % | 428 | 2 612 | 0 % | 0.1167 | 428 takeovers logged; 93 % requested; 38 % careless; 157 dropped (76 % of them careless); by score_filter 157 |
| `aqi_exp01_s0` | expert | 0 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 5 282 | 5 282 | 6 000 | 34 % | 354 | 2 803 | 2 % | 0.1208 | 354 takeovers logged; 88 % requested; 41 % careless; 117 dropped (74 % of them careless); by score_filter 117 |
| `aqi_exp01_s1` | expert | 1 | 92.2 % | 100.0 % | `3899999999` (2 000–20 000) | whole budget; would-be stop at 5 253 | 5 253 | 4 000 | 37 % | 386 | 2 981 | 0 % | 0.1175 | 386 takeovers logged; 89 % requested; 40 % careless; 144 dropped (78 % of them careless); by score_filter 144 |
| `aqi_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 137 | 5 137 | 4 000 | 41 % | 433 | 1 948 | 0 % | 0.1276 | 433 takeovers logged; 89 % requested; 35 % careless; 162 dropped (72 % of them careless); by score_filter 162 |
| `aqi_exp02_s1` | expert | 1 | 96.7 % | 100.0 % | `7999989999` (2 000–20 000) | whole budget; would-be stop at 5 224 | 5 224 | 4 000 | 40 % | 408 | 2 487 | 0 % | 0.1215 | 408 takeovers logged; 89 % requested; 38 % careless; 155 dropped (74 % of them careless); by score_filter 155 |
| `aqi_int00_s0` | intermediate | 0 | 85.6 % | 92.6 % | `0989899979` (2 000–20 000) | whole budget; would-be stop at 8 881 | 8 881 | 4 000 | 30 % | 204 | 4 577 | 0 % | 0.0985 | 204 takeovers logged; 53 % requested; 41 % careless; 69 dropped (54 % of them careless); by score_filter 69 |
| `aqi_int00_s1` | intermediate | 1 | 84.4 % | 88.9 % | `3989878879` (2 000–20 000) | whole budget; would-be stop at 6 654 | 6 654 | 4 000 | 28 % | 202 | 4 599 | 0 % | 0.1056 | 202 takeovers logged; 50 % requested; 40 % careless; 77 dropped (51 % of them careless); by score_filter 77 |
| `aqi_int01_s0` | intermediate | 0 | 72.2 % | 96.3 % | `0278886899` (2 000–20 000) | whole budget; would-be stop at 11 493 | 11 493 | 8 000 | 25 % | 183 | 7 120 | 0 % | 0.0861 | 183 takeovers logged; 57 % requested; 34 % careless; 48 dropped (29 % of them careless); by score_filter 48 |
| `aqi_int01_s1` | intermediate | 1 | 84.4 % | 85.2 % | `2799989968` (2 000–20 000) | whole budget; would-be stop at 5 037 | 5 037 | 6 000 | 30 % | 195 | 2 712 | 0 % | 0.0992 | 195 takeovers logged; 57 % requested; 34 % careless; 75 dropped (36 % of them careless); by score_filter 75 |
| `aqi_int02_s0` | intermediate | 0 | 85.6 % | 85.2 % | `4799988977` (2 000–20 000) | whole budget; would-be stop at 5 094 | 5 094 | 6 000 | 35 % | 228 | 1 969 | 0 % | 0.0940 | 228 takeovers logged; 54 % requested; 43 % careless; 88 dropped (57 % of them careless); by score_filter 88 |
| `aqi_int02_s1` | intermediate | 1 | 91.1 % | 96.3 % | `5989799989` (2 000–20 000) | whole budget; no would-be stop | not converged (> 20 000) | 4 000 | 32 % | 200 | – | 0 % | 0.0883 | no success without help in training; 200 takeovers logged; 49 % requested; 53 % careless; 62 dropped (71 % of them careless); by score_filter 62 |
| `e2hil_exp00_s0` | expert | 0 | 78.9 % | 100.0 % | `0179999999` (2 000–20 000) | whole budget; would-be stop at 7 397 | 7 397 | 8 000 | 52 % | 418 | 5 385 | 62 % | 0.0008 |  |
| `e2hil_exp00_s1` | expert | 1 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 9 164 | 9 164 | 8 000 | 55 % | 445 | 1 753 | 57 % | 0.0008 |  |
| `e2hil_exp01_s0` | expert | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 8 512 | 8 512 | 6 000 | 53 % | 412 | 4 220 | 56 % | 0.0007 |  |
| `e2hil_exp01_s1` | expert | 1 | 72.2 % | 85.2 % | `0169899599` (2 000–20 000) | whole budget; would-be stop at 9 315 | 9 315 | 8 000 | 56 % | 406 | 1 516 | 45 % | 0.0008 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `e2hil_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 173 | 8 173 | 6 000 | 57 % | 457 | 6 028 | 54 % | 0.0007 |  |
| `e2hil_exp02_s1` | expert | 1 | 66.7 % | 100.0 % | `0006999999` (2 000–20 000) | whole budget; would-be stop at 11 375 | 11 375 | 10 000 | 52 % | 389 | 9 302 | 48 % | 0.0009 |  |
| `e2hil_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 740 | 8 740 | 6 000 | 33 % | 203 | 4 725 | 87 % | 0.0007 |  |
| `e2hil_int00_s1` | intermediate | 1 | 58.9 % | 100.0 % | `0000899999` (2 000–20 000) | whole budget; would-be stop at 12 726 | 12 726 | 10 000 | 36 % | 194 | 8 485 | 89 % | 0.0007 |  |
| `e2hil_int01_s0` | intermediate | 0 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 9 126 | 9 126 | 8 000 | 31 % | 171 | 7 020 | 91 % | 0.0007 |  |
| `e2hil_int01_s1` | intermediate | 1 | 63.3 % | 100.0 % | `0006699999` (2 000–20 000) | whole budget; would-be stop at 9 857 | 9 857 | 12 000 | 38 % | 197 | 7 838 | 78 % | 0.0008 |  |
| `e2hil_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `3079999999` (2 000–20 000) | whole budget; would-be stop at 10 293 | 10 293 | 8 000 | 32 % | 172 | 6 198 | 92 % | 0.0007 |  |
| `e2hil_int02_s1` | intermediate | 1 | 48.9 % | 100.0 % | `0001169999` (2 000–20 000) | whole budget; would-be stop at 13 853 | 13 853 | 14 000 | 46 % | 220 | 11 766 | 75 % | 0.0008 |  |
| `careful/hilserl_exp00_s0` | expert | 0 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 6 652 | 6 652 | 6 000 | 43 % | 404 | 4 651 | 69 % | 0.0006 |  |
| `careful/hilserl_exp00_s1` | expert | 1 | 61.1 % | 100.0 % | `0001999999` (2 000–20 000) | whole budget; would-be stop at 11 239 | 11 239 | 10 000 | 42 % | 380 | 9 232 | 64 % | 0.0008 |  |
| `careful/hilserl_exp01_s0` | expert | 0 | 52.2 % | 100.0 % | `0200099999` (2 000–20 000) | whole budget; would-be stop at 12 507 | 12 507 | 12 000 | 46 % | 424 | 10 489 | 60 % | 0.0008 |  |
| `careful/hilserl_exp01_s1` | expert | 1 | 72.2 % | 100.0 % | `1019999999` (2 000–20 000) | whole budget; would-be stop at 9 788 | 9 788 | 8 000 | 51 % | 451 | 7 746 | 44 % | 0.0008 |  |
| `careful/hilserl_exp02_s0` | expert | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 557 | 8 557 | 8 000 | 39 % | 406 | 6 556 | 69 % | 0.0007 |  |
| `careful/hilserl_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 290 | 6 290 | 6 000 | 47 % | 441 | 4 273 | 68 % | 0.0006 |  |
| `careful/hilserl_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 676 | 8 676 | 6 000 | 23 % | 154 | 4 645 | 96 % | 0.0006 |  |
| `careful/hilserl_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 684 | 10 684 | 8 000 | 28 % | 171 | 6 609 | 91 % | 0.0008 |  |
| `careful/hilserl_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 872; retried: the first attempt diverged (NaN within 100 learner steps) | 7 872 | 6 000 | 29 % | 170 | 3 847 | 94 % | 0.0007 |  |
| `careful/hilserl_int01_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 791 | 9 791 | 8 000 | 26 % | 146 | 5 775 | 94 % | 0.0008 |  |
| `careful/hilserl_int02_s0` | intermediate | 0 | 78.9 % | 96.3 % | `0099999899` (2 000–20 000) | whole budget; would-be stop at 7 467 | 7 467 | 6 000 | 26 % | 150 | 3 419 | 97 % | 0.0006 |  |
| `careful/hilserl_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 736 | 8 736 | 8 000 | 31 % | 171 | 6 533 | 93 % | 0.0007 |  |
| `careful/e2hil_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 564 | 6 564 | 4 000 | 41 % | 409 | 4 519 | 70 % | 0.0007 |  |
| `careful/e2hil_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0098989999` (2 000–20 000) | whole budget; would-be stop at 8 326 | 8 326 | 6 000 | 39 % | 405 | 6 326 | 65 % | 0.0006 |  |
| `careful/e2hil_exp01_s0` | expert | 0 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 7 085 | 7 085 | 6 000 | 42 % | 406 | 4 981 | 59 % | 0.0007 |  |
| `careful/e2hil_exp01_s1` | expert | 1 | 50.0 % | 100.0 % | `0004059999` (2 000–20 000) | whole budget; would-be stop at 13 828 | 13 828 | 14 000 | 43 % | 387 | 11 759 | 62 % | 0.0007 |  |
| `careful/e2hil_exp02_s0` | expert | 0 | 73.3 % | 48.1 % | `0899999409` (2 000–20 000) | whole budget; would-be stop at 5 423 | 5 423 | 4 000 | 48 % | 465 | 3 411 | 42 % | 0.0007 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `careful/e2hil_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 314 | 8 314 | 6 000 | 50 % | 452 | 6 238 | 60 % | 0.0007 |  |
| `careful/e2hil_int00_s0` | intermediate | 0 | 88.9 % | 100.0 % | `0999989999` (2 000–20 000) | whole budget; would-be stop at 7 720; retried: the first attempt diverged (NaN within 100 learner steps) | 7 720 | 4 000 | 29 % | 181 | 5 701 | 94 % | 0.0007 |  |
| `careful/e2hil_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 864 | 10 864 | 8 000 | 29 % | 175 | 6 792 | 91 % | 0.0008 |  |
| `careful/e2hil_int01_s0` | intermediate | 0 | 74.4 % | 100.0 % | `4009999999` (2 000–20 000) | whole budget; would-be stop at 10 361 | 10 361 | 8 000 | 24 % | 153 | 6 311 | 94 % | 0.0007 |  |
| `careful/e2hil_int01_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 044 | 9 044 | 8 000 | 31 % | 184 | 6 991 | 94 % | 0.0007 |  |
| `careful/e2hil_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 616 | 7 616 | 6 000 | 24 % | 139 | 5 595 | 97 % | 0.0007 |  |
| `careful/e2hil_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 077 | 9 077 | 8 000 | 33 % | 176 | 7 005 | 94 % | 0.0006 |  |
| `e2hil-mean_exp00_s0` | expert | 0 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 6 592 | 6 592 | 4 000 | 49 % | 427 | 4 563 | 72 % | 0.0007 |  |
| `e2hil-mean_exp00_s1` | expert | 1 | 34.4 % | 100.0 % | `0000004999` (2 000–20 000) | whole budget; would-be stop at 17 033 | 17 033 | 16 000 | 58 % | 391 | 15 015 | 61 % | 0.0008 |  |
| `e2hil-mean_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 966 | 6 966 | 6 000 | 48 % | 424 | 4 871 | 65 % | 0.0007 |  |
| `e2hil-mean_exp01_s1` | expert | 1 | 45.6 % | 100.0 % | `0000059999` (2 000–20 000) | whole budget; would-be stop at 14 193 | 14 193 | 14 000 | 57 % | 416 | 12 159 | 53 % | 0.0008 |  |
| `e2hil-mean_exp02_s0` | expert | 0 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 6 892 | 6 892 | 6 000 | 49 % | 433 | 4 887 | 61 % | 0.0008 |  |
| `e2hil-mean_exp02_s1` | expert | 1 | 78.9 % | 96.3 % | `0099999989` (2 000–20 000) | whole budget; would-be stop at 7 912 | 7 912 | 6 000 | 55 % | 420 | 5 829 | 56 % | 0.0008 |  |
| `e2hil-mean_int00_s0` | intermediate | 0 | 61.1 % | 100.0 % | `0020899999` (2 000–20 000) | whole budget; would-be stop at 14 277 | 14 277 | 10 000 | 30 % | 168 | 8 108 | 90 % | 0.0007 |  |
| `e2hil-mean_int00_s1` | intermediate | 1 | 42.2 % | 100.0 % | `0000209999` (2 000–20 000) | whole budget; would-be stop at 15 251 | 15 251 | 14 000 | 38 % | 199 | 11 106 | 76 % | 0.0009 |  |
| `e2hil-mean_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 204 | 9 204 | 6 000 | 33 % | 197 | 2 885 | 90 % | 0.0007 |  |
| `e2hil-mean_int01_s1` | intermediate | 1 | 63.3 % | 100.0 % | `0005799999` (2 000–20 000) | whole budget; would-be stop at 14 165 | 14 165 | 12 000 | 42 % | 208 | 10 090 | 89 % | 0.0008 |  |
| `e2hil-mean_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 347 | 7 347 | 6 000 | 31 % | 160 | 3 211 | 94 % | 0.0007 |  |
| `e2hil-mean_int02_s1` | intermediate | 1 | 44.4 % | 100.0 % | `0000319999` (2 000–20 000) | whole budget; would-be stop at 12 383 | 12 383 | 14 000 | 42 % | 196 | 10 173 | 88 % | 0.0008 |  |
| `careful/keepall_exp00_s0` | expert | 0 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 042 | 5 042 | 4 000 | 39 % | 399 | 2 636 | 75 % | 0.0006 | 399 takeovers logged |
| `careful/keepall_exp00_s1` | expert | 1 | 80.0 % | 70.4 % | `0899999919` (2 000–20 000) | whole budget; would-be stop at 7 171 | 7 171 | 4 000 | 45 % | 382 | 2 592 | 65 % | 0.0008 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 382 takeovers logged |
| `careful/keepall_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 515 | 5 515 | 4 000 | 46 % | 430 | 3 501 | 66 % | 0.0007 | 430 takeovers logged |
| `careful/keepall_exp01_s1` | expert | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 154 | 5 154 | 4 000 | 47 % | 430 | 2 824 | 59 % | 0.0007 | 430 takeovers logged |
| `careful/keepall_exp02_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 619 | 5 619 | 4 000 | 49 % | 476 | 3 611 | 59 % | 0.0007 | best window and last checkpoint differ by 89 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 476 takeovers logged |
| `careful/keepall_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `1989999999` (2 000–20 000) | whole budget; would-be stop at 5 019 | 5 019 | 4 000 | 47 % | 428 | 1 696 | 71 % | 0.0007 | 428 takeovers logged |
| `careful/keepall_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 106 | 6 106 | 6 000 | 25 % | 152 | 4 100 | 96 % | 0.0007 | 152 takeovers logged |
| `careful/keepall_int00_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 197 | 9 197 | 8 000 | 28 % | 168 | 7 166 | 95 % | 0.0007 | 168 takeovers logged |
| `careful/keepall_int01_s0` | intermediate | 0 | 91.1 % | 100.0 % | `6499999999` (2 000–20 000) | whole budget; would-be stop at 6 654 | 6 654 | 6 000 | 20 % | 128 | 4 646 | 96 % | 0.0007 | 128 takeovers logged |
| `careful/keepall_int01_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0288999999` (2 000–20 000) | whole budget; would-be stop at 9 718 | 9 718 | 6 000 | 25 % | 162 | 5 676 | 94 % | 0.0006 | 162 takeovers logged |
| `careful/keepall_int02_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 254 | 7 254 | 6 000 | 25 % | 138 | 2 907 | 97 % | 0.0007 | 138 takeovers logged |
| `careful/keepall_int02_s1` | intermediate | 1 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 8 227 | 8 227 | 6 000 | 29 % | 159 | 4 209 | 93 % | 0.0006 | 159 takeovers logged |
| `bc-perfect_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 293 | 7 293 | 4 000 | 46 % | 417 | 2 197 | 0 % | 0.1087 | 417 takeovers logged; 24 % careless; 89 dropped (100 % of them careless); by oracle_filter 89 |
| `bc-perfect_exp00_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 096 | 5 096 | ≤ 2 000 | 50 % | 410 | 2 332 | 0 % | 0.1121 | 410 takeovers logged; 39 % careless; 147 dropped (100 % of them careless); by oracle_filter 147 |
| `bc-perfect_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 012 | 5 012 | ≤ 2 000 | 46 % | 376 | 2 183 | 0 % | 0.1130 | 376 takeovers logged; 41 % careless; 148 dropped (100 % of them careless); by oracle_filter 148 |
| `bc-perfect_exp01_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 010 | 5 010 | ≤ 2 000 | 45 % | 377 | 1 981 | 0 % | 0.1100 | 377 takeovers logged; 41 % careless; 145 dropped (100 % of them careless); by oracle_filter 145 |
| `bc-perfect_exp02_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 7 355 | 7 355 | 4 000 | 48 % | 399 | 1 783 | 0 % | 0.1171 | 399 takeovers logged; 35 % careless; 136 dropped (100 % of them careless); by oracle_filter 136 |
| `bc-perfect_exp02_s1` | expert | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 164 | 5 164 | 4 000 | 45 % | 369 | 2 863 | 0 % | 0.1150 | 369 takeovers logged; 36 % careless; 128 dropped (100 % of them careless); by oracle_filter 128 |
| `bc-perfect_int00_s0` | intermediate | 0 | 78.9 % | 96.3 % | `0099999989` (2 000–20 000) | whole budget; would-be stop at 5 479 | 5 479 | 6 000 | 44 % | 238 | 3 241 | 0 % | 0.0764 | 238 takeovers logged; 42 % careless; 93 dropped (100 % of them careless); by oracle_filter 93 |
| `bc-perfect_int00_s1` | intermediate | 1 | 86.7 % | 96.3 % | `3995989989` (2 000–20 000) | whole budget; would-be stop at 5 072 | 5 072 | 4 000 | 43 % | 239 | 2 793 | 7 % | 0.0792 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 239 takeovers logged; 43 % careless; 103 dropped (100 % of them careless); by oracle_filter 103 |
| `bc-perfect_int01_s0` | intermediate | 0 | 86.7 % | 100.0 % | `1779999999` (2 000–20 000) | whole budget; would-be stop at 8 279 | 8 279 | 8 000 | 43 % | 237 | 4 230 | 4 % | 0.0740 | 237 takeovers logged; 32 % careless; 75 dropped (100 % of them careless); by oracle_filter 75 |
| `bc-perfect_int01_s1` | intermediate | 1 | 76.7 % | 100.0 % | `1068999999` (2 000–20 000) | whole budget; would-be stop at 8 686 | 8 686 | 8 000 | 41 % | 217 | 4 470 | 7 % | 0.0845 | 217 takeovers logged; 35 % careless; 70 dropped (100 % of them careless); by oracle_filter 70 |
| `bc-perfect_int02_s0` | intermediate | 0 | 97.8 % | 100.0 % | `8989999999` (2 000–20 000) | whole budget; would-be stop at 5 241 | 5 241 | ≤ 2 000 | 43 % | 216 | 2 241 | 0 % | 0.0713 | 216 takeovers logged; 42 % careless; 89 dropped (100 % of them careless); by oracle_filter 89 |
| `bc-perfect_int02_s1` | intermediate | 1 | 84.4 % | 96.3 % | `0789998899` (2 000–20 000) | whole budget; would-be stop at 6 399 | 6 399 | 6 000 | 47 % | 239 | 4 195 | 3 % | 0.0804 | 239 takeovers logged; 56 % careless; 132 dropped (100 % of them careless); by oracle_filter 132 |
| `asks-15-bc_exp00_s0` | expert | 0 | 93.3 % | 100.0 % | `4899999999` (2 000–20 000) | whole budget; would-be stop at 5 079 | 5 079 | 4 000 | 35 % | 388 | 3 058 | 2 % | 0.1043 | 388 takeovers logged; 89 % requested; 23 % careless |
| `asks-15-bc_exp00_s1` | expert | 1 | 93.3 % | 100.0 % | `4999899999` (2 000–20 000) | whole budget; would-be stop at 6 210 | 6 210 | 4 000 | 32 % | 325 | 4 193 | 0 % | 0.1000 | 325 takeovers logged; 89 % requested; 38 % careless |
| `asks-15-bc_exp01_s0` | expert | 0 | 87.8 % | 100.0 % | `0999979999` (2 000–20 000) | whole budget; would-be stop at 6 277 | 6 277 | 4 000 | 35 % | 375 | 4 179 | 0 % | 0.0976 | 375 takeovers logged; 89 % requested; 41 % careless |
| `asks-15-bc_exp01_s1` | expert | 1 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 6 345 | 6 345 | 4 000 | 37 % | 383 | 4 338 | 0 % | 0.0999 | 383 takeovers logged; 89 % requested; 40 % careless |
| `asks-15-bc_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 018 | 5 018 | 4 000 | 38 % | 427 | 2 176 | 0 % | 0.1002 | 427 takeovers logged; 89 % requested; 34 % careless |
| `asks-15-bc_exp02_s1` | expert | 1 | 95.6 % | 100.0 % | `7889999999` (2 000–20 000) | whole budget; would-be stop at 5 262 | 5 262 | 4 000 | 35 % | 371 | 2 624 | 0 % | 0.1001 | 371 takeovers logged; 92 % requested; 36 % careless |
| `asks-15-bc_int00_s0` | intermediate | 0 | 83.3 % | 100.0 % | `0699699999` (2 000–20 000) | whole budget; would-be stop at 5 252 | 5 252 | 6 000 | 32 % | 221 | 2 902 | 0 % | 0.0811 | 221 takeovers logged; 56 % requested; 44 % careless |
| `asks-15-bc_int00_s1` | intermediate | 1 | 84.4 % | 85.2 % | `8876996959` (2 000–20 000) | whole budget; would-be stop at 5 286 | 5 286 | ≤ 2 000 | 27 % | 206 | 1 902 | 0 % | 0.0871 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 206 takeovers logged; 57 % requested; 41 % careless |
| `asks-15-bc_int01_s0` | intermediate | 0 | 87.8 % | 100.0 % | `6886879999` (2 000–20 000) | whole budget; would-be stop at 7 350 | 7 350 | 4 000 | 28 % | 183 | 928 | 3 % | 0.0888 | 183 takeovers logged; 54 % requested; 34 % careless |
| `asks-15-bc_int01_s1` | intermediate | 1 | 87.8 % | 96.3 % | `0989999899` (2 000–20 000) | whole budget; would-be stop at 7 832 | 7 832 | 4 000 | 36 % | 254 | 3 714 | 0 % | 0.0796 | 254 takeovers logged; 59 % requested; 36 % careless |
| `asks-15-bc_int02_s0` | intermediate | 0 | 92.2 % | 100.0 % | `3999899999` (2 000–20 000) | whole budget; would-be stop at 5 150 | 5 150 | 4 000 | 27 % | 181 | 2 747 | 0 % | 0.0832 | 181 takeovers logged; 55 % requested; 43 % careless |
| `asks-15-bc_int02_s1` | intermediate | 1 | 57.8 % | 63.0 % | `0746657494` (2 000–20 000) | whole budget; would-be stop at 13 094 | 13 094 | not reached | 29 % | 198 | 8 740 | 0 % | 0.0622 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 198 takeovers logged; 47 % requested; 53 % careless |
| `careful/aqi_exp00_s0` | expert | 0 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 105 | 5 105 | 4 000 | 38 % | 492 | 3 104 | 5 % | 0.1235 | 492 takeovers logged; 86 % requested; 208 dropped; by score_filter 208 |
| `careful/aqi_exp00_s1` | expert | 1 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 015 | 5 015 | 4 000 | 41 % | 501 | 2 762 | 3 % | 0.1288 | 501 takeovers logged; 81 % requested; 229 dropped; by score_filter 229 |
| `careful/aqi_exp01_s0` | expert | 0 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 007 | 5 007 | 4 000 | 39 % | 487 | 2 213 | 0 % | 0.1287 | 487 takeovers logged; 82 % requested; 209 dropped; by score_filter 209 |
| `careful/aqi_exp01_s1` | expert | 1 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 003 | 5 003 | ≤ 2 000 | 41 % | 501 | 1 896 | 2 % | 0.1295 | 501 takeovers logged; 80 % requested; 216 dropped; by score_filter 216 |
| `careful/aqi_exp02_s0` | expert | 0 | 98.9 % | 100.0 % | `9989999999` (2 000–20 000) | whole budget; would-be stop at 5 022 | 5 022 | ≤ 2 000 | 43 % | 501 | 1 901 | 3 % | 0.1344 | 501 takeovers logged; 78 % requested; 217 dropped; by score_filter 217 |
| `careful/aqi_exp02_s1` | expert | 1 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 748 | 5 748 | 4 000 | 33 % | 417 | 3 733 | 0 % | 0.1282 | 417 takeovers logged; 87 % requested; 197 dropped; by score_filter 197 |
| `careful/aqi_int00_s0` | intermediate | 0 | 90.0 % | 92.6 % | `3989999898` (2 000–20 000) | whole budget; would-be stop at 7 416 | 7 416 | 4 000 | 37 % | 281 | 2 293 | 8 % | 0.1052 | 281 takeovers logged; 49 % requested; 88 dropped; by score_filter 88 |
| `careful/aqi_int00_s1` | intermediate | 1 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 5 391 | 5 391 | 4 000 | 29 % | 225 | 3 342 | 0 % | 0.1106 | 225 takeovers logged; 55 % requested; 70 dropped; by score_filter 70 |
| `careful/aqi_int01_s0` | intermediate | 0 | 92.2 % | 100.0 % | `4799999999` (2 000–20 000) | whole budget; would-be stop at 5 168 | 5 168 | 6 000 | 31 % | 209 | 2 718 | 0 % | 0.1054 | 209 takeovers logged; 58 % requested; 63 dropped; by score_filter 63 |
| `careful/aqi_int01_s1` | intermediate | 1 | 94.4 % | 100.0 % | `5999989999` (2 000–20 000) | whole budget; would-be stop at 5 198 | 5 198 | 4 000 | 32 % | 236 | 3 164 | 6 % | 0.1123 | 236 takeovers logged; 61 % requested; 84 dropped; by score_filter 84 |
| `careful/aqi_int02_s0` | intermediate | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 109 | 5 109 | 4 000 | 38 % | 265 | 2 281 | 3 % | 0.0906 | 265 takeovers logged; 52 % requested; 95 dropped; by score_filter 95 |
| `careful/aqi_int02_s1` | intermediate | 1 | 93.3 % | 100.0 % | `5979999999` (2 000–20 000) | whole budget; would-be stop at 5 041 | 5 041 | 8 000 | 30 % | 211 | 3 042 | 0 % | 0.0977 | 211 takeovers logged; 50 % requested; 67 dropped; by score_filter 67 |
| `careful/bc-discard_exp00_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 7 075 | 7 075 | ≤ 2 000 | 36 % | 380 | 1 761 | 5 % | 0.1091 | 380 takeovers logged; 139 dropped; by score_filter 139 |
| `careful/bc-discard_exp00_s1` | expert | 1 | 97.8 % | 100.0 % | `8899999999` (2 000–20 000) | whole budget; would-be stop at 5 031 | 5 031 | ≤ 2 000 | 37 % | 426 | 2 248 | 1 % | 0.1149 | 426 takeovers logged; 170 dropped; by score_filter 170 |
| `careful/bc-discard_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 006 | 5 006 | ≤ 2 000 | 37 % | 403 | 1 628 | 4 % | 0.1160 | 403 takeovers logged; 151 dropped; by score_filter 151 |
| `careful/bc-discard_exp01_s1` | expert | 1 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 119 | 5 119 | ≤ 2 000 | 40 % | 420 | 2 007 | 2 % | 0.1179 | 420 takeovers logged; 163 dropped; by score_filter 163 |
| `careful/bc-discard_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `9979999999` (2 000–20 000) | whole budget; would-be stop at 5 038 | 5 038 | ≤ 2 000 | 37 % | 382 | 1 768 | 0 % | 0.1202 | 382 takeovers logged; 141 dropped; by score_filter 141 |
| `careful/bc-discard_exp02_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 7 253 | 7 253 | ≤ 2 000 | 37 % | 405 | 1 305 | 1 % | 0.1206 | 405 takeovers logged; 148 dropped; by score_filter 148 |
| `careful/bc-discard_int00_s0` | intermediate | 0 | 95.6 % | 100.0 % | `5999999999` (2 000–20 000) | whole budget; would-be stop at 5 079 | 5 079 | 4 000 | 37 % | 239 | 2 299 | 0 % | 0.0934 | 239 takeovers logged; 94 dropped; by score_filter 94 |
| `careful/bc-discard_int00_s1` | intermediate | 1 | 97.8 % | 100.0 % | `8899999999` (2 000–20 000) | whole budget; would-be stop at 5 418 | 5 418 | ≤ 2 000 | 37 % | 239 | 3 392 | 0 % | 0.0985 | 239 takeovers logged; 89 dropped; by score_filter 89 |
| `careful/bc-discard_int01_s0` | intermediate | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 293 | 5 293 | 4 000 | 38 % | 231 | 2 191 | 3 % | 0.0965 | 231 takeovers logged; 84 dropped; by score_filter 84 |
| `careful/bc-discard_int01_s1` | intermediate | 1 | 95.6 % | 100.0 % | `9698999999` (2 000–20 000) | whole budget; would-be stop at 5 915 | 5 915 | 6 000 | 40 % | 242 | 3 743 | 3 % | 0.0884 | 242 takeovers logged; 94 dropped; by score_filter 94 |
| `careful/bc-discard_int02_s0` | intermediate | 0 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 6 811 | 6 811 | 4 000 | 42 % | 238 | 4 801 | 3 % | 0.0757 | 238 takeovers logged; 96 dropped; by score_filter 96 |
| `careful/bc-discard_int02_s1` | intermediate | 1 | 82.2 % | 92.6 % | `0688999889` (2 000–20 000) | whole budget; would-be stop at 7 722 | 7 722 | 6 000 | 38 % | 219 | 5 708 | 3 % | 0.0889 | 219 takeovers logged; 77 dropped; by score_filter 77 |

<!-- RUNS:P3 END -->

<!-- RUNS:XS START -->
### Every run: Phase 3, smoke test of the new code paths

*8 runs, 8 with a ruler result; second machine, hex peg from the wider start; one sometimes-careless intermediate, seed 0, 4 000 steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

*Note:* smoke test: checks that every new code path runs, not a result.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 4 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); aqi, asks-15, bc-random, keepall, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). A checkpoint is saved every 1 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy, no operator; grid `581ae531`). *AULC* = mean success over one grid for every run: the checkpoints every 1 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| aqi (`aqi`) | 1 | 26 % | 26 %–26 % | 67 % | – | 38 % | – |
| asks-15 (`asks-15`) | 1 | 0 % | 0 %–0 % | 0 % | – | 47 % | – |
| bc-random (`bc-random`) | 1 | 30 % | 30 %–30 % | 56 % | – | 44 % | 1 954 |
| e2hil-mean (`e2hil-mean`) | 1 | 0 % | 0 %–0 % | 0 % | – | 34 % | – |
| e2hil (`e2hil`) | 1 | 22 % | 22 %–22 % | 0 % | – | 51 % | – |
| HIL-SERL (`hilserl`) | 1 | 0 % | 0 %–0 % | 0 % | – | 46 % | – |
| keepall (`keepall`) | 1 | 0 % | 0 %–0 % | 0 % | – | 49 % | – |
| random-15 (`random-15`) | 1 | 0 % | 0 %–0 % | 0 % | – | 20 % | – |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

Not available for this campaign: 8 smoke test (cap below 5 000 steps).

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `aqi_int00_s0` | intermediate | 0 | 26 % | 67 % | `0016` (5 999–8 828) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 809 | 38 % | 39 | – | best window and last checkpoint differ by 41 pp; no success without help in training; 39 takeovers logged; 49 % requested; 41 % careless; 10 dropped (60 % of them careless); by score_filter 10 |
| `asks-15_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000` (5 999–8 840) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 825 | 47 % | 40 | – | never solved a ruler pose; no success without help in training; 40 takeovers logged; 50 % requested; 40 % careless |
| `bc-random_int00_s0` | intermediate | 0 | 30 % | 56 % | `0305` (5 999–8 858) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 842 | 44 % | 43 | 1 954 | 43 takeovers logged; 44 % careless; 13 dropped (23 % of them careless); by random_filter 13 |
| `e2hil-mean_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000` (999–3 924) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 910 | 34 % | 32 | – | never solved a ruler pose; no success without help in training |
| `e2hil_int00_s0` | intermediate | 0 | 22 % | 0 % | `0060` (999–3 868) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 854 | 51 % | 45 | – | falls back after learning (1 checkpoint at least 4 poses below the best so far); no success without help in training |
| `hilserl_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000` (999–3 912) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 898 | 46 % | 38 | – | never solved a ruler pose; no success without help in training |
| `keepall_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000` (5 999–8 754) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 741 | 49 % | 43 | – | never solved a ruler pose; no success without help in training; 43 takeovers logged; 44 % careless |
| `random-15_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000` (5 999–8 912) | whole budget; no would-be stop | – (smoke test (cap below 5 000 steps)) | 3 900 | 20 % | 52 | – | never solved a ruler pose; no success without help in training; 52 takeovers logged; 58 % requested; 50 % careless |

<!-- RUNS:XS END -->

<!-- RUNS:X0 START -->
### Every run: Phase 3, NaN probe: phase 2's diverged hex run again, twice

*2 runs, 2 with a ruler result; second machine, hex peg; careful intermediate int00, seed 0, 3 000 environment steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

*Note:* a probe for the NaN divergence, not a learning result (3 000 steps are too few, so the ruler shows 0 %); neither run diverged, so phase 2's divergence did not reproduce.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 3 000 environment steps; the run stop rule not recorded in the run files; one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-rerun start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 3 per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `e4befdc2`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| keepall-rerun (`keepall-rerun`) | 1 | 0 % | 0 %–0 % | 0 % | – | 23 % | – |
| keepall (`keepall`) | 1 | 0 % | 0 %–0 % | 0 % | – | 26 % | – |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

Not available for this campaign: 2 smoke test (cap below 5 000 steps).

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall-rerun_int00_s0` | intermediate | 0 | 0 % | 0 % | `000` (6 000–7 716) | budget reached, not converged | – (smoke test (cap below 5 000 steps)) | 3 000 | 23 % | 22 | – | never solved a ruler pose; no success without help in training; 22 takeovers logged |
| `keepall_int00_s0` | intermediate | 0 | 0 % | 0 % | `000` (6 000–7 849) | budget reached, not converged | – (smoke test (cap below 5 000 steps)) | 2 840 | 26 % | 21 | – | never solved a ruler pose; no success without help in training; 21 takeovers logged |

<!-- RUNS:X0 END -->
