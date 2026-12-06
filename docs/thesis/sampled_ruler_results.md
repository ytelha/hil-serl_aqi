# Sampled-action ruler test: results

*Ran 1 Dec 2026 (13:04–18:06) on the second machine, commit 0ddb29c; archive received 2 Dec. Spec, design and reading
rules fixed before the test: [../sampled_ruler.md](../sampled_ruler.md). Data:
`results/second_machine/2026-12_sampled_ruler/`. Background: [phase3_results.md](phase3_results.md) § 4.*

## Question and answer

**Question.** In the hex study (phase 3), every run with an imitation loss scored 93–100 % on the ruler, but solved
only 0–3 % of its training episodes alone in the last 6 000 steps. The ruler differs from training in two ways: it
uses the policy's most likely action, and it starts from nine sideways offsets at yaw 0. Which of the two explains the
gap?

**Answer: the randomness of the actions.** With sampled actions, the finished imitation policies fall from 88–100 % to
10–26 % on the training starts, in 72 of 72 runs. The policies without imitation stay at 100 % (48 of 48). The
training starts themselves cost nothing with the most likely action. So the ruler's poses are not too easy. The ruler
overstates how well the imitation policies act while they are trained, because training samples its actions.

![Success on the training starts, most likely vs sampled action](figures/sampled_ruler.png)

*Each dot is one finished phase-3 policy (6 operators × 2 seeds per arm), scored without an operator on the same 12
training starts (the simulator's own random reset: x, y and yaw). Bars: mean of the 12 runs.*

## Results

Success in %, mean of 12 runs per arm. Steps: mean number of steps of the solved training starts.

| campaign | arm | ruler poses: most likely / sampled | training starts: most likely / sampled | steps to success: most likely / sampled | trials that ran out of time (300 steps), sampled |
|---|---|---|---|---|---|
| careless | keep everything | 100 / 100 | 100 / 100 | 9 / 10 | 0 of 252 |
| careless | HIL-SERL | 98 / 100 | 100 / 100 | 10 / 10 | 0 of 252 |
| careless | imitate all | 92 / 23 | 89 / **18** | 52 / 148 | 201 of 252 |
| careless | imitate + discard | 98 / 27 | 100 / **17** | 36 / 171 | 199 of 252 |
| careless | AQI | 94 / 27 | 88 / **10** | 49 / 158 | 209 of 252 |
| careful | keep everything | 100 / 100 | 100 / 100 | 10 / 10 | 0 of 252 |
| careful | HIL-SERL | 100 / 100 | 100 / 100 | 10 / 10 | 0 of 252 |
| careful | imitate all | 100 / 20 | 100 / **18** | 29 / 144 | 204 of 252 |
| careful | imitate + discard | 100 / 31 | 100 / **26** | 27 / 141 | 182 of 252 |
| careful | AQI | 100 / 35 | 99 / **25** | 29 / 135 | 178 of 252 |

**Effects in points (12 pairs per arm; the same weights and starts).**

| campaign | arm | sampling, training starts | sampling, ruler poses | training starts vs ruler poses, most likely action |
|---|---|---|---|---|
| careless | keep everything | 0 (0 of 12 lower) | 0 | 0 |
| careless | HIL-SERL | 0 (0 of 12) | +2 | +2 |
| careless | imitate all | **−71 (12 of 12, all 6 operators)** | −69 | −3 (5 of 12 lower) |
| careless | imitate + discard | **−83 (12 of 12, all 6 operators)** | −71 | +2 |
| careless | AQI | **−78 (12 of 12, all 6 operators)** | −68 | −7 (6 of 12 lower, p 0.031) |
| careful | keep everything | 0 | 0 | 0 |
| careful | HIL-SERL | 0 | 0 | 0 |
| careful | imitate all | **−82 (12 of 12, all 6 operators)** | −80 | 0 |
| careful | imitate + discard | **−74 (12 of 12, all 6 operators)** | −69 | 0 |
| careful | AQI | **−74 (12 of 12, all 6 operators)** | −65 | −1 |

Exact Wilcoxon p for every drop: 0.0005 (12 of 12 pairs lower); over the six operator means: 0.031 (the smallest
possible with six).

## Is the test valid?

Yes. I recomputed every number from the raw trials (`results/analysis/scripts/sampled_ruler_check.py`); all match the
machine's report.

- **Complete:** 240 of 240 scorings (120 policies × 2 action modes), 21 trials each, none failed or retried. Exit 0;
  the 9 + 13 tests passed before the start.
- **Right policies and settings:** every scoring used the checkpoint the campaign recorded at the end of its budget.
  The most likely action was used exactly in the deterministic scorings, sampling exactly in the others. No operator
  intervened in any trial.
- **The same starts for everyone:** all 240 scorings met the same 12 training starts (seeds 1000–1011; x −23 to +12 mm,
  y −21 to +21 mm, yaw −0.20 to +0.18 rad), in both campaigns.
- **Preflight:** a recorded 9/9 policy repeated 9 of 9 outcomes with the same step counts.
- **Repeat of the recorded ruler scores** (the check of the whole test): careless 526 of 540 outcomes (97 %), careful
  539 of 540. The few differences sit almost all in the imitation arms of the careless campaign, whose policies are
  slow and close to failing on some poses. The step counts agree within 2 steps in 91 % (careless) and 95 % (careful)
  of the poses solved both times. A difference of a few per cent cannot produce drops of 65–83 points.
- **The recorded scores** used in the check equal my own copy of the phase-3 campaign in 120 of 120 runs.
- **The source was only read:** its checkpoint files were unchanged after the test.
- One p value differs: the report gives p 0.109 for imitate all's effect of the starts (careless), my script 0.141
  (a different handling of tied pairs). It changes no reading.

## Reading (rules fixed before the test)

A drop is a mean of at most −20 points with at least 9 of 12 runs lower.

| rule | outcome |
|---|---|
| sampling: drop in at least one imitation arm and in no arm without imitation | **applies in both campaigns**: all three imitation arms drop, neither arm without imitation does |
| the training starts cause a drop with the most likely action | does not apply: at most −7 points (AQI, careless) |
| an arm below 40 % on the training starts with the most likely action | none (lowest 88 %) |

So, in the words fixed in advance: **the randomness of these policies lowers their success, and the ruler overstates
how well they act in training.** The ruler's poses are not too easy.

## What the results show

1. **The finished imitation policies are random where they act alone.** With sampled actions they run out of time in
   70–83 % of the trials and, when they succeed, need 135–171 steps instead of 27–52. That is the slow, hovering
   motion the operators answered with takeovers in 89–98 % of the training episodes (phase 3, § 4). Without an
   operator they still solve 10–26 % of the starts; in training, where the operator steps in, unaided success was
   0–3 %.
2. **Without imitation, sampling changes nothing.** These policies are nearly deterministic (temperature at most
   0.0009 at the end): 100 % in both modes, about 10 steps.
3. **The most likely action is fine.** It solves 88–100 % of the training starts, which include yaw, so the ruler's
   yaw-0 poses do not hide hard starts at the end of training.
4. **But it is slower with imitation.** Even with the most likely action, the imitation policies need 27–52 steps
   against 9–10 (slower than keep everything in 71 of 72 pairs; +17 to +42 steps). A careless operator makes this
   worse. So part of the slowness comes from imitation itself, not from the randomness.
5. **This supports the explanation of phase 3, § 4, but does not prove its cause.** The test shows *what* the
   finished policies do: they act randomly when sampled. It cannot show that the rising temperature *made* them so.
   The test cannot show this alone, because it trains nothing (see the limits).

## What it changes

- **The ruler results of the hex study stand** for the policy one would deploy (the most likely action). That
  includes graded imitation's gain (H4b).
- **The training-time picture of phase 3 § 4 is confirmed:** with imitation, the robot in training acts with a policy
  that mostly fails alone, so the operator has to step in. "Imitation saves operator effort" holds only up to the
  would-be stop.
- **For the thesis:** the outlook item "score the stored policies with sampled actions" (Ch. 7) becomes a result. The
  ruler's blind spot (Sec. 6.4) gets a direct measurement: sampled actions drop by 65–83 points in every imitation
  run, none without imitation.

## Limits

- It scores the checkpoint at the end of the 20 000-step budget, not the course of training. Phase 3 shows that
  unaided success peaked between 2 000 and 8 000 steps with imitation, before the temperature rose.
- It has no operator. What the operator does in training is not part of it.
- It cannot separate the temperature from the imitation loss as the cause: both come with imitation. Only new training
  runs with one of them changed can do that.
- One trial per start, policy and mode: single runs vary, the arms are compared over 12 runs.

## What to do next

> **3 Dec 2026: decided.** The author chose one last campaign instead of the reserve: phase 4
> ([docs/extension_phase4.md](../extension_phase4.md)), with the limit at 0.01 in `bc-cap`, `bc-discard-cap`,
> `bc-random-cap` and the full method, the operator-time controller for asking, and this test on its end checkpoints.
> The proposal below is kept as written.

**A proposal for the reserve runs (6–11 Dec, at most 90 runs), to be decided by the author.** The rules fixed before
the test name the next step: test one fix. I would test **a limit on the temperature at its starting value (α ≤ 0.01)**
rather than an imitation weight that decreases:

- **It changes nothing without imitation.** In phase 3, the temperature never rose above 0.01 in any of the 108 runs
  without imitation. It rose above it in all 108 runs with imitation, between 4 000 and 7 000 environment steps
  (median 5 500; per run from `learner_metrics.jsonl`). So the phase-3 runs of keep everything and HIL-SERL
  stay valid references and need no reruns.
- **It holds the temperature where imitation did best.** With imitation, unaided success in training peaked between
  2 000 and 8 000 steps (14–47 % per arm), while the temperature was below about 0.03. It collapsed once it passed
  about 0.05 (`phase3_timecourse.json`).
- **It is a test of the cause.** If the limit keeps unaided success up, the temperature caused the collapse. A
  decreasing imitation weight would change two things at once (less imitation and, through it, the temperature), and
  it would weaken exactly the imitation whose grading the thesis studies.
- **Design.** `bc` and `bc-discard` with the limit, careless and careful operators, 6 operators × 2 seeds, 20 000
  steps: 48 runs, paired with the phase-3 runs of the same operator and seed. AQI with the limit would add 24 (72 in
  all). Phase 3 ran about 33 runs a day (144 runs in 106 h, then 72 in 48 h), so 48 runs take about 1.5 days and 72
  about 2.2, plus about 2 h for the sampled-action test. The machine has been free since the pilot ended (2 Dec, 19:09).
- **Measures, to be fixed before the runs:** unaided success in training over the last 6 000 steps (main measure of
  the fix), the sampled-action test on the new end checkpoints (about 1–2 h), AULC, operator steps over the whole
  budget, and graded imitation's gain (`bc-discard` − `bc`) under the limit.

**Without reserve runs**, the thesis reports the result above as a measured limitation of SAC's automatic temperature
under imitation, with the limit as the first fix to test.

## Files

| file | content |
|---|---|
| `results/_received/sampled_ruler_20261201_1806.tgz` | the original archive (SHA-256 `4c5b567f…7e23b4` in `SHA256SUMS.txt`) |
| `results/second_machine/2026-12_sampled_ruler/results/sampled_ruler/SAMPLED_RULER_REPORT.md` | the machine's report |
| `results/second_machine/2026-12_sampled_ruler/runs/sampled_ruler/` | status, logs, grids, recorded outcomes, every scoring (`scores/<campaign>/<run>/<mode>/trials.jsonl`) |
| `results/second_machine/2026-12_sampled_ruler/analysis/sampled_ruler_check.json` | my recomputation |
| `results/analysis/scripts/sampled_ruler_check.py`, `sampled_ruler_figure.py` | the check and the figure |
| `figures/sampled_ruler.png`, `thesis/figures/plots/sampled_ruler.pdf` | the figure (thesis version drawn, not included) |

```
python -I -X utf8 results/analysis/scripts/sampled_ruler_check.py results/second_machine/2026-12_sampled_ruler results/second_machine/2026-11_phase3 results/second_machine/2026-12_sampled_ruler/analysis/sampled_ruler_check.json
python -E -P -X utf8 results/analysis/scripts/sampled_ruler_figure.py
```

## Every run

<!-- per-run table: generated from sampled_ruler_check.json -->
Success in %; steps = mean steps of the solved training starts; *repeat* = recorded ruler outcomes repeated with the most likely action (of 9).

| campaign | run | arm | operator | seed | checkpoint | ruler: most likely / sampled | training starts: most likely / sampled | steps: most likely / sampled | repeat |
|---|---|---|---|---|---|---|---|---|---|
| careless | `keepall_exp00_s0` | keep everything | exp00 | 0 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_exp00_s1` | keep everything | exp00 | 1 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_exp01_s0` | keep everything | exp01 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careless | `keepall_exp01_s1` | keep everything | exp01 | 1 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_exp02_s0` | keep everything | exp02 | 0 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_exp02_s1` | keep everything | exp02 | 1 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_int00_s0` | keep everything | int00 | 0 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_int00_s1` | keep everything | int00 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careless | `keepall_int01_s0` | keep everything | int01 | 0 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `keepall_int01_s1` | keep everything | int01 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careless | `keepall_int02_s0` | keep everything | int02 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careless | `keepall_int02_s1` | keep everything | int02 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careless | `hilserl_exp00_s0` | HIL-SERL | exp00 | 0 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `hilserl_exp00_s1` | HIL-SERL | exp00 | 1 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `hilserl_exp01_s0` | HIL-SERL | exp01 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careless | `hilserl_exp01_s1` | HIL-SERL | exp01 | 1 | 19999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careless | `hilserl_exp02_s0` | HIL-SERL | exp02 | 0 | 19999 | 89 / 100 | 100 / 100 | 10 / 10 | 8 |
| careless | `hilserl_exp02_s1` | HIL-SERL | exp02 | 1 | 19999 | 89 / 100 | 100 / 100 | 11 / 11 | 8 |
| careless | `hilserl_int00_s0` | HIL-SERL | int00 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careless | `hilserl_int00_s1` | HIL-SERL | int00 | 1 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `hilserl_int01_s0` | HIL-SERL | int01 | 0 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careless | `hilserl_int01_s1` | HIL-SERL | int01 | 1 | 19999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careless | `hilserl_int02_s0` | HIL-SERL | int02 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careless | `hilserl_int02_s1` | HIL-SERL | int02 | 1 | 19999 | 100 / 100 | 100 / 100 | 12 / 11 | 9 |
| careless | `bc_exp00_s0` | imitate all | exp00 | 0 | 24999 | 100 / 33 | 92 / 8 | 35 / 300 | 9 |
| careless | `bc_exp00_s1` | imitate all | exp00 | 1 | 24999 | 100 / 11 | 100 / 17 | 43 / 230 | 9 |
| careless | `bc_exp01_s0` | imitate all | exp01 | 0 | 24999 | 100 / 22 | 100 / 0 | 27 / – | 9 |
| careless | `bc_exp01_s1` | imitate all | exp01 | 1 | 24949 | 89 / 33 | 92 / 50 | 20 / 154 | 9 |
| careless | `bc_exp02_s0` | imitate all | exp02 | 0 | 24999 | 100 / 33 | 100 / 8 | 20 / 35 | 9 |
| careless | `bc_exp02_s1` | imitate all | exp02 | 1 | 24999 | 100 / 22 | 100 / 17 | 23 / 162 | 9 |
| careless | `bc_int00_s0` | imitate all | int00 | 0 | 24816 | 67 / 33 | 58 / 8 | 116 / 114 | 7 |
| careless | `bc_int00_s1` | imitate all | int00 | 1 | 24855 | 100 / 0 | 100 / 17 | 50 / 40 | 9 |
| careless | `bc_int01_s0` | imitate all | int01 | 0 | 24970 | 78 / 11 | 67 / 25 | 82 / 232 | 8 |
| careless | `bc_int01_s1` | imitate all | int01 | 1 | 24864 | 100 / 22 | 92 / 25 | 47 / 135 | 9 |
| careless | `bc_int02_s0` | imitate all | int02 | 0 | 24912 | 78 / 33 | 75 / 25 | 53 / 146 | 8 |
| careless | `bc_int02_s1` | imitate all | int02 | 1 | 24918 | 89 / 22 | 92 / 17 | 107 / 78 | 8 |
| careless | `bc-discard_exp00_s0` | imitate + discard | exp00 | 0 | 24999 | 100 / 44 | 100 / 42 | 22 / 243 | 9 |
| careless | `bc-discard_exp00_s1` | imitate + discard | exp00 | 1 | 24999 | 100 / 33 | 100 / 8 | 22 / 273 | 9 |
| careless | `bc-discard_exp01_s0` | imitate + discard | exp01 | 0 | 24999 | 100 / 67 | 100 / 25 | 20 / 143 | 9 |
| careless | `bc-discard_exp01_s1` | imitate + discard | exp01 | 1 | 24999 | 100 / 11 | 100 / 0 | 21 / – | 9 |
| careless | `bc-discard_exp02_s0` | imitate + discard | exp02 | 0 | 24999 | 100 / 11 | 100 / 8 | 20 / 182 | 9 |
| careless | `bc-discard_exp02_s1` | imitate + discard | exp02 | 1 | 24999 | 89 / 11 | 100 / 17 | 28 / 186 | 9 |
| careless | `bc-discard_int00_s0` | imitate + discard | int00 | 0 | 24963 | 100 / 11 | 100 / 8 | 58 / 54 | 9 |
| careless | `bc-discard_int00_s1` | imitate + discard | int00 | 1 | 24885 | 100 / 11 | 100 / 8 | 33 / 165 | 9 |
| careless | `bc-discard_int01_s0` | imitate + discard | int01 | 0 | 24999 | 100 / 11 | 100 / 8 | 53 / 269 | 9 |
| careless | `bc-discard_int01_s1` | imitate + discard | int01 | 1 | 24999 | 100 / 33 | 100 / 17 | 78 / 72 | 9 |
| careless | `bc-discard_int02_s0` | imitate + discard | int02 | 0 | 24999 | 100 / 22 | 100 / 8 | 51 / 154 | 9 |
| careless | `bc-discard_int02_s1` | imitate + discard | int02 | 1 | 24824 | 89 / 56 | 100 / 50 | 30 / 137 | 7 |
| careless | `aqi_exp00_s0` | AQI | exp00 | 0 | 24999 | 100 / 56 | 100 / 17 | 20 / 122 | 9 |
| careless | `aqi_exp00_s1` | AQI | exp00 | 1 | 24951 | 100 / 33 | 100 / 17 | 19 / 161 | 9 |
| careless | `aqi_exp01_s0` | AQI | exp01 | 0 | 24999 | 100 / 33 | 100 / 0 | 20 / – | 9 |
| careless | `aqi_exp01_s1` | AQI | exp01 | 1 | 24999 | 100 / 11 | 100 / 8 | 26 / 105 | 9 |
| careless | `aqi_exp02_s0` | AQI | exp02 | 0 | 24999 | 100 / 33 | 100 / 0 | 20 / – | 9 |
| careless | `aqi_exp02_s1` | AQI | exp02 | 1 | 24999 | 100 / 33 | 100 / 17 | 22 / 188 | 9 |
| careless | `aqi_int00_s0` | AQI | int00 | 0 | 24908 | 100 / 11 | 83 / 8 | 37 / 56 | 9 |
| careless | `aqi_int00_s1` | AQI | int00 | 1 | 24983 | 89 / 22 | 83 / 8 | 51 / 211 | 8 |
| careless | `aqi_int01_s0` | AQI | int01 | 0 | 24999 | 89 / 22 | 67 / 8 | 104 / 183 | 8 |
| careless | `aqi_int01_s1` | AQI | int01 | 1 | 24980 | 89 / 22 | 67 / 0 | 48 / – | 9 |
| careless | `aqi_int02_s0` | AQI | int02 | 0 | 24999 | 89 / 22 | 75 / 25 | 89 / 279 | 8 |
| careless | `aqi_int02_s1` | AQI | int02 | 1 | 24812 | 78 / 22 | 75 / 8 | 137 / 117 | 7 |
| careful | `keepall_exp00_s0` | keep everything | exp00 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `keepall_exp00_s1` | keep everything | exp00 | 1 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careful | `keepall_exp01_s0` | keep everything | exp01 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careful | `keepall_exp01_s1` | keep everything | exp01 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `keepall_exp02_s0` | keep everything | exp02 | 0 | 24999 | 100 / 100 | 100 / 100 | 20 / 18 | 9 |
| careful | `keepall_exp02_s1` | keep everything | exp02 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `keepall_int00_s0` | keep everything | int00 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careful | `keepall_int00_s1` | keep everything | int00 | 1 | 24999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careful | `keepall_int01_s0` | keep everything | int01 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `keepall_int01_s1` | keep everything | int01 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `keepall_int02_s0` | keep everything | int02 | 0 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `keepall_int02_s1` | keep everything | int02 | 1 | 24999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `hilserl_exp00_s0` | HIL-SERL | exp00 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `hilserl_exp00_s1` | HIL-SERL | exp00 | 1 | 19999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careful | `hilserl_exp01_s0` | HIL-SERL | exp01 | 0 | 19999 | 100 / 100 | 100 / 100 | 18 / 9 | 9 |
| careful | `hilserl_exp01_s1` | HIL-SERL | exp01 | 1 | 19999 | 100 / 100 | 100 / 100 | 13 / 14 | 9 |
| careful | `hilserl_exp02_s0` | HIL-SERL | exp02 | 0 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careful | `hilserl_exp02_s1` | HIL-SERL | exp02 | 1 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careful | `hilserl_int00_s0` | HIL-SERL | int00 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `hilserl_int00_s1` | HIL-SERL | int00 | 1 | 19999 | 100 / 100 | 100 / 100 | 9 / 14 | 9 |
| careful | `hilserl_int01_s0` | HIL-SERL | int01 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 9 | 9 |
| careful | `hilserl_int01_s1` | HIL-SERL | int01 | 1 | 19999 | 100 / 100 | 100 / 100 | 9 / 10 | 9 |
| careful | `hilserl_int02_s0` | HIL-SERL | int02 | 0 | 19999 | 100 / 100 | 100 / 100 | 9 / 11 | 9 |
| careful | `hilserl_int02_s1` | HIL-SERL | int02 | 1 | 19999 | 100 / 100 | 100 / 100 | 10 / 10 | 9 |
| careful | `bc_exp00_s0` | imitate all | exp00 | 0 | 24999 | 100 / 22 | 100 / 8 | 20 / 161 | 9 |
| careful | `bc_exp00_s1` | imitate all | exp00 | 1 | 24999 | 100 / 11 | 100 / 17 | 18 / 176 | 9 |
| careful | `bc_exp01_s0` | imitate all | exp01 | 0 | 24999 | 100 / 44 | 100 / 25 | 19 / 180 | 9 |
| careful | `bc_exp01_s1` | imitate all | exp01 | 1 | 24999 | 100 / 0 | 100 / 33 | 19 / 168 | 9 |
| careful | `bc_exp02_s0` | imitate all | exp02 | 0 | 24999 | 100 / 11 | 100 / 0 | 23 / – | 9 |
| careful | `bc_exp02_s1` | imitate all | exp02 | 1 | 24999 | 100 / 22 | 100 / 33 | 20 / 75 | 9 |
| careful | `bc_int00_s0` | imitate all | int00 | 0 | 24999 | 100 / 0 | 100 / 8 | 32 / 53 | 9 |
| careful | `bc_int00_s1` | imitate all | int00 | 1 | 24999 | 100 / 33 | 100 / 25 | 36 / 129 | 9 |
| careful | `bc_int01_s0` | imitate all | int01 | 0 | 24999 | 100 / 0 | 100 / 42 | 44 / 144 | 9 |
| careful | `bc_int01_s1` | imitate all | int01 | 1 | 24999 | 100 / 33 | 100 / 17 | 23 / 214 | 9 |
| careful | `bc_int02_s0` | imitate all | int02 | 0 | 24847 | 100 / 22 | 100 / 0 | 38 / – | 9 |
| careful | `bc_int02_s1` | imitate all | int02 | 1 | 24898 | 100 / 44 | 100 / 8 | 62 / 140 | 9 |
| careful | `bc-discard_exp00_s0` | imitate + discard | exp00 | 0 | 24999 | 100 / 33 | 100 / 50 | 18 / 159 | 9 |
| careful | `bc-discard_exp00_s1` | imitate + discard | exp00 | 1 | 24999 | 100 / 56 | 100 / 42 | 17 / 171 | 9 |
| careful | `bc-discard_exp01_s0` | imitate + discard | exp01 | 0 | 24999 | 100 / 67 | 100 / 58 | 19 / 142 | 9 |
| careful | `bc-discard_exp01_s1` | imitate + discard | exp01 | 1 | 24999 | 100 / 11 | 100 / 33 | 19 / 220 | 9 |
| careful | `bc-discard_exp02_s0` | imitate + discard | exp02 | 0 | 24999 | 100 / 33 | 100 / 25 | 17 / 122 | 9 |
| careful | `bc-discard_exp02_s1` | imitate + discard | exp02 | 1 | 24999 | 100 / 22 | 100 / 25 | 22 / 124 | 9 |
| careful | `bc-discard_int00_s0` | imitate + discard | int00 | 0 | 24999 | 100 / 22 | 100 / 8 | 30 / 147 | 9 |
| careful | `bc-discard_int00_s1` | imitate + discard | int00 | 1 | 24999 | 100 / 22 | 100 / 8 | 30 / 71 | 9 |
| careful | `bc-discard_int01_s0` | imitate + discard | int01 | 0 | 24979 | 100 / 33 | 100 / 0 | 39 / – | 9 |
| careful | `bc-discard_int01_s1` | imitate + discard | int01 | 1 | 24999 | 100 / 11 | 100 / 25 | 27 / 151 | 9 |
| careful | `bc-discard_int02_s0` | imitate + discard | int02 | 0 | 24999 | 100 / 33 | 100 / 8 | 53 / 78 | 9 |
| careful | `bc-discard_int02_s1` | imitate + discard | int02 | 1 | 24999 | 100 / 22 | 100 / 25 | 29 / 161 | 9 |
| careful | `aqi_exp00_s0` | AQI | exp00 | 0 | 24999 | 100 / 56 | 100 / 25 | 20 / 152 | 9 |
| careful | `aqi_exp00_s1` | AQI | exp00 | 1 | 24999 | 100 / 11 | 100 / 25 | 21 / 102 | 9 |
| careful | `aqi_exp01_s0` | AQI | exp01 | 0 | 24999 | 100 / 33 | 100 / 33 | 22 / 114 | 9 |
| careful | `aqi_exp01_s1` | AQI | exp01 | 1 | 24999 | 100 / 44 | 100 / 33 | 19 / 190 | 9 |
| careful | `aqi_exp02_s0` | AQI | exp02 | 0 | 24999 | 100 / 56 | 100 / 50 | 21 / 97 | 9 |
| careful | `aqi_exp02_s1` | AQI | exp02 | 1 | 24999 | 100 / 22 | 100 / 17 | 20 / 168 | 9 |
| careful | `aqi_int00_s0` | AQI | int00 | 0 | 24999 | 100 / 44 | 100 / 33 | 54 / 189 | 8 |
| careful | `aqi_int00_s1` | AQI | int00 | 1 | 24999 | 100 / 33 | 100 / 8 | 32 / 54 | 9 |
| careful | `aqi_int01_s0` | AQI | int01 | 0 | 24936 | 100 / 22 | 92 / 8 | 39 / 240 | 9 |
| careful | `aqi_int01_s1` | AQI | int01 | 1 | 24993 | 100 / 11 | 100 / 25 | 33 / 113 | 9 |
| careful | `aqi_int02_s0` | AQI | int02 | 0 | 24999 | 100 / 56 | 100 / 33 | 35 / 142 | 9 |
| careful | `aqi_int02_s1` | AQI | int02 | 1 | 24999 | 100 / 33 | 100 / 8 | 35 / 64 | 9 |
