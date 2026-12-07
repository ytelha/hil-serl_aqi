# 06 — The six quality scores, in depth

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Structural ablation: HIL-SERL, first ensemble, critics' score:** 36 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: first ensemble + critics' score vs HIL-SERL (-35.8 pp, 1/11/0). Driven by a single pair (shrinks or reverses without it): first ensemble (K 10, M 2) vs HIL-SERL (experts and intermediates) (-12.5 pp, 3/3/2). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 26 of 35 valid runs converged; first ensemble (K 10, M 2) vs HIL-SERL later in 11 of 12 pairs (p 0.006); 3 of 4 comparisons show no clear difference. *Budget and measurement:* cap 50 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 16 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Perfect quality score (oracle), with and without asking:** 90 runs, 1 without a result (1 crashed, no result). Driven by a single pair (shrinks or reverses without it): perfect score (+ hard filters + imitation) vs operator decides, keep everything (-5.8 pp, 9/6/3); asks 30 % + perfect score vs asks 30 % (-4.1 pp, 7/4/7). The other 5 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 34 of 89 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 15 of 18 pairs (p < 0.001); asks 30 % + perfect score vs asks 30 % later in 9 of 18 pairs (p 0.004); 5 of 7 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novice test: score, filters and imitation one at a time:** 36 runs, 1 without a result (1 crashed, no result). Success differences that hold pair by pair and without the most extreme pair: score + imitation vs keep everything (-57.4 pp, 0/6/0); imitation only vs keep everything (-52.5 pp, 0/6/0). Driven by a single pair (shrinks or reverses without it): hard filters only vs keep everything (+13.3 pp, 3/2/0). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 12 of 35 valid runs converged; 5 of 5 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: headroom (keep all, perfect filter, random filter):** 9 runs, all with a result. Driven by a single pair (shrinks or reverses without it): perfect filter vs keep everything (-4.9 pp, 0/1/2); random filter vs keep everything (-7.4 pp, 0/2/1). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 9 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, confirmation:** 36 runs, all with a result. All 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL:** 72 runs, 1 without a result (1 crashed after 193 steps, no result). Success differences that hold pair by pair and without the most extreme pair: HiRIL vs ensemble, keep everything (-21.4 pp, 0/8/1). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 67 of 71 valid runs converged; HiRIL vs ensemble, keep everything later in 9 of 9 pairs (p 0.004); HiRIL vs HIL-SERL later in 9 of 9 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

*Added 2026-11-08, for the presentation (slide "Scores that watch the takeover find careless corrections" and
its backups). Every number here is for **experts and intermediates** (the novice is left out of all results
except the teacher-dependency slide), recomputed from the logs of the second training machine.*

*Updated 2026-11-10.* A second, cleaner test now exists: the comprehensive study, with a 20 % careless expert. There
the behavioural score passes the "valid" bar, 0.76 within a run. The ensemble-fix ablation adds a hint about why the
critics' comparison fails. Both are in **§6b**; §7 and §9 are updated.

*Updated 2026-12-01.* **The behavioural score depends strongly on whether the learner imitates** (new **§6c**). This
also corrects an explanation in the phase 3 results.

You should leave this part able to:
- say in one sentence what each of the six scores measures, and write its formula;
- explain how a score is tested (the careless operator, AUROC, "within a run");
- say why three scores work, three don't, and what the numbers do and don't prove;
- answer the questions on the list at the end without notes.

---

## 1. The question

During training the operator takes over many times. Some takeovers are good corrections, others are sloppy. The
idea of **grading** is to give every takeover one number, its quality score q, and to use it in training:
- **replay priority**: good takeovers are replayed more often from the intervention buffer;
- **imitation weight**: if an imitation loss is on, good takeovers are copied more strongly;
- **discard**: the worst-scored takeovers are dropped.

To know whether a score is any good, you need takeovers whose quality you **know**. A consistent synthetic operator
doesn't give you that: all its takeovers are equally good. So we built the **sometimes-careless operator**.

## 2. The test: the sometimes-careless operator

At every takeover the operator is in a hidden state, **careful** or **careless**:
- **careful:** the operator's own skill (expert or intermediate);
- **careless:** novice motor skill (more noise and tremor), it often pushes down too early, and it aims beside the hole;
- **in spells:** a takeover keeps the previous state with probability 0.7; in the long run 40 % of the takeovers are
  careless (`--synthetic_bad_share 0.4`, `--synthetic_bad_persistence 0.7`);
- **monitoring unchanged:** *when* the operator steps in does not depend on the state. So the start time of a
  takeover can't give the state away. That leak fooled the earlier audits (finding F4/F7).

The state is logged with every takeover (`condition` in `segments.jsonl`). It is a **ground-truth label of correction
quality**.

Alone, without any learning, the difference is real: an expert rescues the peg in 100 % of the tries when careful
and in 30 % when careless. The intermediate is the same, 100 vs 30 %.

Code: `examples/train_aqi_rlpd.py` (flags `--synthetic_inconsistent`, `--synthetic_bad_share`,
`--synthetic_bad_persistence`), `serl_launcher/serl_launcher/aqi/operator_model.py`. Background:
[`docs/inconsistent_operator.md`](../inconsistent_operator.md).

**The data on the slide:** second training machine, new stack, cuboid peg. 24 training runs of experts and
intermediates: 6 operators × 2 seeds × 2 ways of using the score. In total 2 448 labelled takeovers, of which
about a third are careless.

## 3. How a score is judged: AUROC, and "within a run"

**AUROC** = the chance that a random careful takeover scores **higher** than a random careless one.
- 0.5 = a coin flip;
- 1.0 = perfect;
- below 0.5 = the score points the wrong way.

*Tiny example.* Careful takeovers score 0.9, 0.4 and 0.1; careless ones score 0.5 and −0.2. There are 3 × 2 = 6
pairs. The careful one wins in 4 of them (0.9 > 0.5, 0.9 > −0.2, 0.4 > −0.2, 0.1 > −0.2), so AUROC = 4/6 = 0.67.

**Within a run.** Pairs are only compared inside the same *stratum*:
- the same run;
- the same training phase (blocks of 15 consecutive takeovers);
- the same onset time in the episode (blocks of 50 steps).

**Why within?** The state comes in spells, and runs differ. If you pool everything, a score could look good just
because it knows *which run* or *which phase of training* a takeover came from. Inside a stratum it can't. The
within-run number is the clean one; it's the number on the slide.

Code: `examples/quality_signal_audit.py` → `stratified_auroc`, and `examples/inconsistent_operator_audit.py` →
`analyse`. The 95 % interval resamples whole episodes, because the takeovers of one episode aren't independent.

**Verdict rule, fixed before the runs:**

| verdict | condition |
|---|---|
| valid | AUROC ≥ 0.70 and the interval's lower end > 0.5 |
| weak | between 0.5 and 0.70, or the interval includes 0.5 |
| invalid | ≤ 0.5 |

**Yardsticks**, which know nothing about quality:
- the start time of the takeover;
- the critics' value at its start.

Both should come out near 0.5. If they don't, the label is tied to the situation (see §7).

## 4. What every score has in common

Each score is **one number per takeover**, computed when the episode ends (`AQIRuntime.end_episode` in
`aqi/runtime.py`). It is put on a common scale so that "about +1 = good, about −1 = bad":

| score | scale used in training |
|---|---|
| behavioural | each term is a z-score over the run's earlier takeovers (running mean and spread) |
| hindsight, progress | divided by the running mean of its magnitude (the sign is kept) |
| outcome | +1 or −1 already |
| critics' comparison | divided by the running mean of \|Â\| |

How it enters training (`aqi/quality.py` → `apply_segment_score`; the buffer `data/data_store.py`):
- **replay priority** in the intervention half of each batch: p = (0.05 + |δ| + max(q, 0))^0.6;
- **imitation weight**, only if an imitation loss is on: w = clip(sigmoid(2q), 0.05, 1);
- **discard**, on the second machine: after a warm-up of 5 000 steps, drop a takeover if its score is in the lowest
  40 % of the last 200 scores. Settings: `quality_drop_fraction 0.4`, `quality_drop_window 200`,
  `quality_warmup_steps 5000`; code: `AQIRuntime._discard`.

The quality mode is chosen with `quality_score_mode` in the campaign config:
- `behavioral`, `hindsight`, `progress`, `outcome`, `counterfactual` (= the critics' comparison);
- plus `oracle` (simulator truth, page 25) and `uniform` (0, a control).

Takeover length is not a mode of its own; it is one of the three terms of the behavioural score.

---

## 5. The six scores

Notation:
- a takeover starts at step t₀ (the onset) and lasts T steps, so it hands back at t₀ + T (10 steps = 1 second);
- Q̄(s, a) = the mean over the critics of their value for action a in state s;
- the robot's own move a^robot is the action the policy proposed in the same state while the operator was in control.

### 5.1 Behavioural score — B = z(ΔV) − z(T) − z(F_peak)

**In words:** a short, gentle takeover after which the critics think the situation is better scores high.

**The three terms:**
- **ΔV, value gained:** ΔV = Q̄(s_last, a^op_last) − Q̄(s_onset, a^robot_onset). The first term is the critics'
  value of the operator's move at the last step of the takeover; the second is their value of the robot's own move at
  its first step. In short: how much better the critics rate the situation at the end of the takeover than at its
  start.
- **T, length:** the number of steps the operator was in control.
- **F_peak, peak force:** the largest wrist force during the takeover.
- **z(·):** each term is standardised over the run's takeovers, so the three can be added. During training this is a
  running z-score over the earlier takeovers; it gives 0 until enough takeovers have been seen.

**Worked example** (illustrative numbers). Say this run averages ΔV = 0.05 (spread 0.10), T = 33 steps (spread 12)
and F_peak = 12 (spread 5).
- **Careful takeover:** ΔV 0.20, T 20, F 9.
  - z(ΔV) = (0.20 − 0.05)/0.10 = +1.5
  - z(T) = (20 − 33)/12 = −1.1
  - z(F) = (9 − 12)/5 = −0.6
  - B = 1.5 + 1.1 + 0.6 = **+3.2**
- **Careless takeover:** ΔV −0.05, T 48, F 20.
  - z(ΔV) = −1.0
  - z(T) = +1.25
  - z(F) = +1.6
  - B = −1.0 − 1.25 − 1.6 = **−3.85**

**Result:**
- within a run **0.70** (expert 0.71, intermediate 0.67); over all takeovers 0.69 (0.67–0.71);
- **computed live during training: 0.67.** The audit standardises with the whole run, which a live system can't, so
  0.67 is what the filter really saw.

**Where its signal comes from:**

| part | AUROC within a run |
|---|---|
| length alone | 0.69 |
| value gained alone | 0.63 |
| peak force alone | 0.59 |
| B without the length term | 0.63 |

So most of it is length; the value term adds a little, and force less.

**Verdict:** "weak" by the rule (0.698 within a run, just under 0.70). It is the best score that can run online.

**Note:** B uses the critics only to read the *value of the situation*. It never compares the operator's move with
the robot's, which is why it avoids the failure of §5.6.

**Code:** `QualityScorer.behavioral_q` (`aqi/quality.py`). ΔV is computed in `AQIRuntime.end_episode` as
`mu_h[-1] - mu_r[0]`. The audit's version is `_add_composites` in `quality_signal_audit.py`.

### 5.1b Where the name "behavioural score" comes from, and what the literature calls it

**Origin: this project.** No paper defines a "behavioural score" for takeovers.
- The research proposal listed design options for the quality score. The thesis draft keeps them as the table
  *Design options for the intervention quality score* (methodology chapter).
- Option **A is "hand-weighted features":** progress, ΔV, success, force, jerk, duration. Option B, the counterfactual
  advantage, was chosen in the proposal.
- When B failed (AUROC 0.18, §5.6), option A was built with three of those features: ΔV, duration and peak force.
  The code named it `behavioral` (`aqi/config.py`, "a critic-FREE composite of the takeover's behaviour").
- The name says what the score reads: how the takeover went, not what the critics think of the operator's move.
- "Critic-free" is not quite true. ΔV reads the critics' value of the situation; the score never asks them to compare
  the operator's move with the robot's.

**Where the idea has roots outside RL:**

| field | what they call it | what it measures | closest to |
|---|---|---|---|
| human factors (workload, vigilance) | **performance-based (behavioural) measures**, one of three classic families next to subjective and physiological measures | the operator's own task performance | the whole idea: judge the operator by what they do |
| driver monitoring | **steering entropy** (Nakayama, Futami, Nakamura & Boer, SAE 1999) | how unpredictable the steering corrections are; rises with distraction | detecting a careless operator from control behaviour |
| driver drowsiness | *vehicle-based* measures (steering, lane keeping) vs *behavioural* measures (eye closure, yawning, head pose) (Sahayadhas et al., Sensors 2012) | – | careful: here "behavioural" means the face, and our score would be "vehicle-based" |
| surgical skill assessment | **kinematic / motion-based metrics** | completion time, path length, jerk, sometimes force | T and F_peak are exactly these |
| learning from demonstration | **demonstration quality** (Sena & Howard, IJRR 2020; Belkhale, Cui & Sadigh, NeurIPS 2023) | how useful a demonstration is to the learner | the goal of grading |

**What the RL and imitation-learning literature calls the same job** (a weight per demonstration or correction, so
that bad ones count less):

| name | papers | how the weight is found |
|---|---|---|
| **confidence score** | Wu et al., ICML 2019 (2IWIL, IC-GAIL); Zhang et al., NeurIPS 2021 (CAIL) | given for a few demonstrations (Wu), or learned in a bilevel loop (CAIL) |
| **demonstrator expertise** | Beliaev et al., ICML 2022 (ILEED) | learned per demonstrator and state, with the policy |
| **ranking / preference** | Brown et al., ICML 2019 (T-REX); PACT (arXiv 2606.03949) | ranked trajectories; preference pairs at the takeover |
| **advantage weighting** | AWR (Peng 2019), CRR (Wang 2020) | the critic's advantage; the lineage of our hindsight score and the critics' comparison |
| **intervention weighting** | IWR (Mandlekar 2020), Sirius (Liu et al., RSS 2023) | by data source: takeovers up, the robot steps just before them down; not by quality |
| **intervention as reward** | RLIF (Luo et al., ICLR 2024) | the takeover itself is a negative reward |
| **uncertainty of the corrections** | SiLRI (Zhao et al. 2025), GAINS (arXiv 2608.15707) | per-state spread of the operator's actions; distributional values |
| **data curation** | Demo-SCORE (arXiv 2503.03707), CUPID (arXiv 2506.19121) | a success classifier; influence on the policy's return |
| **outcome filter** | Hi-ORS (Lu et al. 2025) | episode success (our `outcome` score and `outcome_filter`) |

**The closest established term is "confidence score"** (Wu 2019, Zhang 2021). Ours is a *hand-crafted* one: three
fixed features, standardised, no learning.

**A trap with the word.** In RL, "behaviour" usually means the *behaviour policy* that collected the data
(behaviour-regularised offline RL) or *behavioural cloning*. A reviewer may read "behavioural score" as "a score of
the behaviour policy". **Candidate names, each with the literature it borrows from:**

| name | borrowed from | for | against |
|---|---|---|---|
| **heuristic quality score** | Sirius calls its weights an "approximate quality score"; RINSE and CUPID contrast learned data quality with "heuristic" filters (success, length) | keeps the deck's word "quality score" for the whole family; "heuristic" says hand-crafted, not learned | sounds modest, which is honest |
| **heuristic confidence score** | "confidence score" for a per-demonstration trust weight: Wu et al. 2019, CAIL (Zhang et al. 2021); "confidence weighting" in NetLfD (RA-L 2023) | the closest established IL term | "confidence" may be read as the critics' certainty (σ_Q) |
| **takeover data-quality score** | data quality in imitation learning (Belkhale et al. 2023); an episode-level data-quality score from teleoperation telemetry, normalised subscores with weights (arXiv 2605.26349) | the structure matches ours: normalised features, weighted sum | long |
| **performance-based score** | human factors: performance-based measures of the operator, next to subjective and physiological ones | explains "behavioural" to a human-factors reader | rare in RL |
| **takeover-feature score** | the proposal's option A, "hand-weighted features" | plain description | no literature behind it |

Length as a quality signal is not ours alone: SiLRI (arXiv 2512.24288) treats shorter successful episodes as
higher-quality intervention data, and RINSE scores demonstrations by smoothness.

**Recommendation: "heuristic quality score".**
- It keeps "quality score", the word the deck and the thesis use for the whole family.
- It removes the clash with "behaviour policy".
- On first mention, define it: "a heuristic quality score from three observable features of the takeover (value
  gained, length, peak force), in the sense of a hand-crafted confidence score (Wu et al. 2019; Zhang et al. 2021)".
- The code name `behavioral` stays.

If you keep "behavioural score", add the same defining sentence.

Sources: [Nakayama et al. 1999](https://saemobilus.sae.org/papers/development-a-steering-entropy-method-evaluating-driver-workload-1999-01-0892),
[Sahayadhas et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3571819/),
[workload measure families (DTIC)](https://apps.dtic.mil/sti/pdfs/ADA289568.pdf),
[surgical motion smoothness metrics](https://www.mdpi.com/1424-8220/23/6/3146/html),
[Sena & Howard 2020](https://arxiv.org/pdf/1905.04218v1.pdf), [Belkhale et al. 2023](https://arxiv.org/abs/2306.02437v1),
[Wu et al. 2019](https://proceedings.mlr.press/v97/wu19a.html), [Zhang et al. 2021](https://arxiv.org/abs/2110.14754),
[Beliaev et al. 2022](https://arxiv.org/pdf/2202.01288), [Brown et al. 2019](https://arxiv.org/abs/1904.06387),
[Mandlekar et al. 2020](https://arxiv.org/pdf/2012.06733), [Liu et al. 2023](https://arxiv.org/pdf/2211.08416),
[Luo et al. 2024](https://arxiv.org/pdf/2311.12996), [SiLRI](https://arxiv.org/pdf/2512.24288),
[PACT](https://arxiv.org/pdf/2606.03949), [GAINS](https://arxiv.org/pdf/2608.15707),
[Demo-SCORE](https://pdf.arxiv.org/pdf/2503.03707), [CUPID](https://arxiv.org/html/2506.19121v1),
[RINSE, smoothness-driven data quality](https://arxiv.org/html/2604.23000),
[episode-level data-quality assessment in teleoperation](https://arxiv.org/pdf/2605.26349),
[NetLfD, confidence weighting](https://fis.tu-dresden.de/portal/en/publications/netlfd(c4a7553e-ac39-4004-a620-1cb603256c09).html).

### 5.2 Takeover length — −T

**In words:** shorter is better.

**Example:** careful takeovers of experts and intermediates last 29 steps on average (2.9 s); careless ones last 38
steps (3.8 s).

**Result:** within a run **0.69** (expert 0.69, intermediate 0.68); overall 0.66.

**The honest caveat:** in our model, careless takeovers last longer **partly by design**. Aiming beside the hole and
pushing too early take longer to undo. The audit script itself says so ("inattentive takeovers last longer by
design"). Whether a real careless person also takes longer is plausible, but it is a hypothesis to test with people.

### 5.3 Hindsight advantage — A_hind

**In words:** what the robot actually reached shortly after it got control back, compared with what the critics
expected at the start of the takeover.

**Formula:**
A_hind = Σ_{k=0}^{n−1} 0.97^k r_{t₀+k} + 0.97^n V(s_{t₀+n}) − V(s_{t₀})

- **Window:** from the onset to 10 steps after the hand-back, so n = T + 10. It is cut at the episode end; if the
  episode ended by success there is nothing to bootstrap.
- **r:** the task reward, 1 at the insertion.
- **V(s):** the critics' mean value **at the robot's own action**, Q̄(s, a^robot). The critics never judge the
  operator's move.
- **0.97:** the training discount.

**Worked examples:**
- **Careful.** The critics expected 0.40 at the takeover, and the peg is inserted 15 steps later:
  0.97¹⁵ × 1 − 0.40 = 0.633 − 0.40 = **+0.23**.
- **Careless.** The peg is stuck, the value is 0.30 at the end of an 18-step window:
  0.97¹⁸ × 0.30 − 0.40 = 0.173 − 0.40 = **−0.23**.

**Result:** within a run **0.65** (expert 0.66, intermediate 0.63); overall 0.60.

**Caveat (finding F4):** early in training the critic has seen no reward, so r = 0 and V is almost flat. Then
A_hind ≈ (0.97ⁿ − 1)·V(s_t₀): negative, and set by the window length and the starting value rather than by what the
takeover achieved. So early on, hindsight is partly a *length* signal too.

**Code:** `hindsight_advantage` and `post_release_window` (`aqi/quality.py`); `AQIRuntime._post_release`
(`aqi/runtime.py`). Settings: `quality_post_release_steps 10`, `quality_hindsight_discount 0.97`.

### 5.4 Episode outcome — ±1

**In words:** +1 if the episode ended in success, −1 if not. **Every takeover of an episode gets the same score.**

**Example:** episodes with a careless takeover succeeded in 48 % of cases, episodes with a careful one in 74 %.

**Result:** overall **0.63**, but within a run only **0.56** (expert 0.56, intermediate 0.58).

**Why it drops within a run:** pooled, the outcome mostly tracks *when* and *where* the takeover happened. Late in
training and in good runs more episodes succeed, and careless spells aren't spread evenly. Inside one run and phase
that information is gone. And the outcome also depends on everything the robot does after the hand-back, not only on
the correction.

**Why it matters anyway:** the same idea is the **outcome filter** ("drop every takeover of a failed episode",
Hi-ORS, Lu et al. 2025). On the first machine the oracle runs had it on. There, 47 % of an expert's takeovers lay in
failed episodes and were dropped; an expert run still kept about 110, a novice run about 7 (counted in those
runs' takeover logs on 14 Nov; the earlier "67 %, about 200" came from the asking-rate campaign).

### 5.5 Progress to the hole — Δd

**In words:** how much deeper the peg got over the same window as hindsight.

**Formula:** Δd = d(s_{hand-back+10}) − d(s_onset), where d = the depth of the tool below its start pose. In the
code this is the negative height of the tool in the start frame.

**Example:** going from 0 to 4 mm deeper scores +4; staying stuck at the rim scores about +0.5.

**Result:** within a run **0.51** (expert 0.51, intermediate 0.50): chance.

**Why (likely, not proven):** within 10 steps after the hand-back the depth hardly changes in either state.
- A careful operator often hands back *above* the hole, aligned but not yet inserted.
- A careless one pushes beside it and gets stuck at the surface.
- Depth doesn't see alignment, which is exactly what the careful operator fixes.

**Code:** `AQIRuntime._post_release` (`d_progress_post`); the depth function `_progress_fn` in `AQIRuntime.__init__`.

### 5.6 Critics' comparison — Â (the counterfactual advantage)

**In words:** in each state of the takeover, the critics compare the operator's move with the move the robot would
have made.

**Formula:** Â = (1/T) Σ_t [Q̄(s_t, a^op_t) − Q̄(s_t, a^robot_t)]

**Example:** the correction scores 0.55, the robot's own move 0.70, so −0.15 for that step. The score is the average
over the takeover.

**Result:** within a run **0.48** (expert 0.46, intermediate 0.50): chance. And against episode success, with the
fixed ensemble's critics on 5 790 corrections of experts and intermediates, it is **0.15**, pointing the wrong way.
The critics rated the robot's move higher in 80 % of the corrections.

**Why it fails** (page 24 of the deck):
1. **It never saw the operator's move.** The critics learn from the robot's own actions. A human correction lies
   outside that cloud, so its grade is an extrapolation, a guess.
2. **The robot's own move is favoured.** The actor is trained to maximise these very critics, so its action sits
   where the critics are most optimistic. The correction loses by default. This is probably the main reason.
3. **Recoveries are rare in its data.** Backing off and realigning is right, but the critics have rarely seen such a
   recovery end in success, so they rate it low.

**Better-grounded versions don't help.** A pre-registered study on the cluster tried three of them:
- Q(s, a_H) − V(s);
- the rank of the human action among the policy's own samples;
- a per-critic t-test.

All ranked below chance against the simulator's truth
([`counterfactual_score_study.md`](../counterfactual_score_study.md)).

**Code:** `counterfactual_advantage_batch` (`aqi/uncertainty.py`); `QualityScorer.score_segment` (`aqi/quality.py`).
There is an optional disagreement gate, q = Â · 1/(1 + (σ/σ_ref)²).

---

## 6. All six at a glance

AUROC for careful > careless, experts and intermediates, 24 runs, 2 448 takeovers:

| score | measures | within a run | expert / interm. | overall (95 % CI) | verdict |
|---|---|---|---|---|---|
| behavioural | value gained − length − peak force | **0.70** | 0.71 / 0.67 | 0.69 (0.67–0.71) | weak (just under) |
| takeover length | shorter is better | **0.69** | 0.69 / 0.68 | 0.66 (0.63–0.68) | weak |
| hindsight advantage | what the robot reached after the hand-back vs what was expected | **0.65** | 0.66 / 0.63 | 0.60 (0.57–0.63) | weak |
| episode outcome | did the episode succeed | 0.56 | 0.56 / 0.58 | 0.63 (0.60–0.67) | weak |
| progress to the hole | depth gained over the same window | 0.51 | 0.51 / 0.50 | 0.51 (0.48–0.53) | ≈ chance |
| critics' comparison | Q̄(operator) − Q̄(robot) | 0.48 | 0.46 / 0.50 | 0.47 (0.44–0.50) | ≈ chance |

Not on the slide: **smoothness** (mean jerk of the operator's actions) reaches 0.85. But it is **circular**: the
model defines carelessness partly by motor noise, and smoothness measures motor noise. So it says nothing about real
people.

The pattern to remember: the scores that **watch the takeover itself** carry the signal (its length, the value it
gained, what the robot reached afterwards). The **critics' comparison** of two moves does not.

## 6b. The second test: the comprehensive study (20 % careless expert, November)

Second machine, new stack. 4 583 labelled takeovers from 45 runs of the five ensemble-based grading arms. Careless
share 19 %. Careless takeovers last 33.5 against 23.5 steps; their episodes succeed in 60 against 90 %.

| score | within a run | overall (95 % CI) | verdict | first test (40 % careless) |
|---|---|---|---|---|
| behavioural | **0.76** | 0.78 (0.76–0.79) | **valid** | 0.70 |
| hindsight advantage | **0.74** | 0.77 (0.74–0.78) | valid | 0.65 |
| value gained alone | 0.73 | 0.70 | valid | 0.63 |
| behavioural without length | 0.72 | 0.68 | weak | 0.63 |
| behavioural as computed live | 0.70 | 0.73 | valid | 0.67 |
| takeover length | 0.69 | 0.76 | valid | 0.69 |
| episode outcome | 0.55 | 0.65 | weak | 0.56 |
| peak force | 0.51 | 0.54 | weak | 0.59 |
| progress to the hole | 0.47 | 0.49 | invalid | 0.51 |
| critics' comparison | 0.47 | 0.42 | invalid | 0.48 |

What changed against the first test:
- **The scores separate better.** The behavioural score passes the bar.
- **The value gained and hindsight now carry signal of their own:** without its length term the behavioural score
  keeps 0.72. So the answer to "isn't it just length?" is now "no, not only".
- **The label is cleaner.** Within a run, the start time sits at 0.52 and the critics' value at the onset at 0.47, both
  near 0.5. The audit's warning comes only from the pooled start time (0.69), which the within-run comparison
  removes.
- **The filter worked as a filter:** 41 % of what it dropped was careless, against a base rate of 19 % (a lift of
  2.2).
- **But training still showed no gain.** Every grading arm reached the same 95–99 % as keeping everything. The new
  stack makes the task easy, so there was nothing left to improve.

**The hint from the ensemble-fix ablation** (first machine, consistent operator, label = episode success):
- The critics' comparison sits at chance (0.49–0.56) in the two arms with the pessimistic target and no warm start.
- It points the wrong way (0.31–0.43) in the arms with the optimistic one-critic target or the warm start.
- This holds under every timing control.
- It fits the explanation of §5.6, reason 2: the more optimistic the critics are about the robot's own move, the more
  the correction loses.
- 12 runs per arm, so treat it as a hint.

Details: [`../thesis/comprehensive_study_results.md`](../thesis/comprehensive_study_results.md) §4,
[`../thesis/ensemble_fix_ablation_results.md`](../thesis/ensemble_fix_ablation_results.md) §2.

## 6c. The score depends on imitation (phase 3 and the cuboid, 1 December)

The same audit, run for each arm separately (operators careless in 40 % of their takeovers; AUROC of the behavioural
score within a run; exploratory):

| learner | takeovers start with | cuboid | hex peg |
|---|---|---|---|
| imitates | the operator's decision | 0.76–0.83 (4 arms) | 0.81–0.84 (4 arms) |
| imitates | a request (robot asks) | not tested | 0.84–0.85 (2 arms, AQI 0.85) |
| does not imitate | the operator's decision | 0.66–0.76 (6 arms) | 0.64 (1 arm) |
| does not imitate | a request (robot asks) | 0.63–0.66 (4 arms) | 0.52 (1 arm) |
| does not imitate | a random request | 0.57–0.60 (2 arms) | 0.52 (1 arm) |

- **Don't quote the phase 3 audits' 0.76 and 0.60 on their own.** They mix arms with and without imitation.
- **The score is reliable where grading matters,** because grading helped only when the learner imitated.
- **A weak score doesn't explain why grading added nothing to asking** on hex: in AQI it reaches 0.85.
- **Why imitation helps the score was not tested.**

Scripts: `results/analysis/scripts/phase3_audit_by_arm.py` (hex) and `score_audit_cuboid_by_arm.py` (cuboid). Details:
[phase3_results.md](../thesis/phase3_results.md), *The score, arm by arm*. Thesis: Table 6.11.

## 7. What the numbers do *not* prove (say this before someone else does)

- **Much of the signal is length,** and in our model careless takeovers are longer partly by design. Without the
  length term the behavioural score drops to 0.63 in the first test, but keeps 0.72 in the second.
- **Two series of runs, one machine,** experts and intermediates only (40 % and 20 % careless). Never with real
  people.
- **The label check raised a flag** for experts and intermediates in the first test. In the second, the within-run
  yardsticks are clean (§6b).
  - Pooled over all takeovers, the start time of a takeover reaches 0.62 (careful ones start earlier on average).
    The automatic rule flags anything more than 0.1 from 0.5. Inside the strata it is 0.48, so the within-run
    numbers are protected against timing.
  - But the critics' value at the onset reaches 0.61 within a run: careful takeovers start in states the critics
    rate higher. A likely reason is the spells: a careless takeover leaves the peg worse off, and the next one, often
    careless too, starts from there.
  - Scores that subtract the onset value (ΔV, A_hind) are, if anything, pushed *against* the label by this. Length
    doesn't use it. With novices included the flag did not fire (0.59 and 0.58).
- **A good AUROC does not yet mean better training.** In the second test, too, every grading arm equalled keeping
  everything (§6b). The first test in detail:
  - Discarding by the behavioural score versus keeping everything with a replay weight gave the same success: 93 vs
    94 %, p = 0.45.
  - Discarding did not converge faster either: 7 600 vs 8 500 steps on average, but sooner in 5 of 12 pairs, later
    in 2 and within 1 000 steps in 5 (sign test p = 0.45, Wilcoxon p = 0.16). With novices (18 pairs): 8 / 5 / 5,
    p = 0.58. *Corrected 5 Dec 2026:* the earlier "faster in 10 of 12 pairs, p = 0.039" counted differences below
    1 000 steps, which the convergence rule of 1 Dec counts as ties
    ([`steps_to_convergence.md`](../thesis/steps_to_convergence.md)).
  - Of what the filter dropped, 58 % was careless, against a base rate of 36 %.
  - It dropped only 13 % of all takeovers, because 67 % fell inside its 5 000-step warm-up.
  - A perfect filter that knows the hidden state reached 100 %, and so did keeping everything. Only 2 pairs, at the
    ceiling.
- **Arm names.** The second machine's training arms are called `drop-hind` and `reweight-hind`, but they ran
  `quality_score_mode: behavioral`. The config was switched after the pilot, and the arm names stayed (check:
  `campaign.json` in the archive). In this repo the config already says `behavioral`.

## 8. Related, but not one of the six: the quality oracle (page 25)

This score uses the **simulator's truth**:

q_raw = (z_onset − z_hand-back) − 1[jam] + ½·outcome, then divided by its running mean magnitude.

- z is the trouble signal of the operator's monitor, from 0 to 1.
- It is a ceiling, not deployable on a real robot.
- It ran on the first machine with a **consistent** operator, together with the outcome filter and an imitation
  loss. With experts and intermediates success rose 85.8 → 94.1 % (operator decides) and 95.7 → 100 % (robot asks).
- The three changes were made at once, so the gain is not yet the score's alone.
- **The novice test (4–5 Nov) separated them for novices:** the imitation loss collapses the novice, not the score.
  Used only as replay priority, the oracle gave 68 % against 65 % for ensemble extended
  ([`thesis/first_machine_novice_test_and_ladder.md`](../thesis/first_machine_novice_test_and_ladder.md)).

Code: `QualityScorer.oracle_q`.

## 9. Questions you should be able to answer

| question | short answer |
|---|---|
| Which score is best? | The behavioural score: 0.70 within a run in the first test, 0.76 (valid) in the second. Hindsight is next (0.65 / 0.74). |
| Does the score also work when the robot asks? | On hex with imitation, yes: 0.84–0.85, as good as when the operator decides. Without imitation, no: 0.52 on hex and 0.63–0.66 on the cuboid (§6c). |
| Isn't length trivial? | Partly: in our model careless takeovers are longer by design. But without length the composite still reaches 0.63 in the first test and 0.72 in the second. For real people it's a hypothesis to test. |
| Why does the critics' comparison fail? | It grades a move the critics never saw, against a move the actor was trained to make the critics like. And recoveries are rare in the critics' data. Better-grounded versions failed too. |
| Why is the outcome good overall but weak within a run? | Pooled, it mostly encodes the run and the training phase. It also gives every takeover of an episode the same grade. |
| Why is progress at chance? | Likely because depth barely changes within 10 steps after the hand-back in either state, and depth doesn't see alignment. |
| What does AUROC 0.70 mean? | In 70 % of the (careful, careless) pairs from the same run, phase and onset time, the careful one scores higher. |
| Why compare within a run? | The state comes in spells and runs differ. Pooled numbers would reward knowing the run or the phase. |
| Is the label clean? | Timing is controlled within a run (start time 0.48). The onset value is 0.61, so careful takeovers start in slightly better states, likely from the spells. That's stated as a limit. |
| Did grading help training? | Not in success, in either test. First test: 93 vs 94 %, and no difference in speed either (5 sooner, 2 later, 5 ties, p = 0.45; the earlier "p = 0.039" counted differences below 1 000 steps, corrected 5 Dec). Second test: every grading arm 95–99 %, the same as keeping everything. On the new stack the task is too easy for a gain to show. That needs a harder task and a measure of learning speed. |
| Why is the critics' comparison sometimes inverted and sometimes at chance? | In the ablation it is inverted when the critics are optimistic about the robot's own move (one-critic target or warm start), at chance otherwise. That supports reason 2 of §5.6. |
| Why not smoothness (0.85)? | Circular: the model's carelessness *is* motor noise. |
| Why without novices? | The model's careless novice is almost its normal novice (0.52), so it can't test a score. |
| What comes next? | Detection is shown. Next is the training benefit: careless corrections that actually hurt (a 40 % careless share or a careless intermediate), on a harder task, measured by learning speed and human effort; then the comparison with HiRIL, once its requests can be answered. |

## 10. Exercises

1. Open `aqi/quality.py` and find, for each of the six scores, the line that computes it. For the critics'
   comparison, follow `counterfactual_advantage_batch` in `aqi/uncertainty.py`.
2. Compute the AUROC of the tiny example in §3 by hand, then with `quality_signal_audit.auroc` in a Python shell.
3. Re-run the audit on the second machine's logs. This works on the Windows PC; it needs only NumPy:

   ```bash
   python examples/inconsistent_operator_audit.py --log_root "%USERPROFILE%/Downloads/AQI_HIL_SERL_complete_2026-10-29/repo/runs/inconsistent_operator/two_arm_confirm_new/aqi_logs" --out runs/audit_two_arm
   ```

   This run includes the novice cells; the per-tier columns show expert and intermediate separately. Compare with §6.
4. Explain to someone, in 60 seconds and without notes, why the behavioural score works and the critics' comparison
   doesn't.
5. Write down one change to the operator model that would make length *not* informative. Then say what you would
   expect from the behavioural score in that case.

**Further reading:**
- [`docs/inconsistent_operator.md`](../inconsistent_operator.md) (the model and every score);
- [`docs/thesis/inconsistent_operator_results_and_qa_log.md`](../thesis/inconsistent_operator_results_and_qa_log.md)
  (all tiers, all series);
- [`docs/quality_signal_audit.md`](../quality_signal_audit.md);
- [`docs/counterfactual_score_study.md`](../counterfactual_score_study.md);
- references: Peng et al. (AWR) 2019 and Wang et al. (CRR) 2020 for advantages; Spencer et al. 2020 and Liu et al.
  (Sirius) 2023 for grading human interventions; Lu et al. (Hi-ORS) 2025 for the outcome filter.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:B1 START -->
### Every run: Structural ablation: HIL-SERL, first ensemble, critics' score

*36 runs, 36 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![HIL-SERL, the first ensemble, and the ensemble with the critics' score](../thesis/figures/curves/B1.png)

*HIL-SERL, the first ensemble, and the ensemble with the critics' score (first machine, original platform; runs per line: HIL-SERL 12, first ensemble 12, first ensemble + critics' score 11). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 50 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.44 learner updates per environment step (checkpoint steps are learner steps, not environment steps); no warm start. Checkpoints are saved every 1 000 learner steps and all of them (no limit in the run command; the trainer keeps up to 100) are kept. The ruler scores the newest kept checkpoints: 16 (range 10–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 12 | 87 % | 41 %–100 % | 95 % | 9 % | 53 % | 19 135 |
| first ensemble (K 10, M 2) (`logged`) | 12 | 68 % | 4 %–100 % | 65 % | 7 % | 55 % | 29 727 |
| first ensemble + critics' score (`quality`) | 12 | 51 % | 0 %–100 % | 53 % | 11 % | 59 % | 21 498 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 4 / 6 / 2 | -18.5 pp | 0.754 | 0.105 | -11.8 pp (dropped int00 s0: -92.6 pp) | not distinguishable |
| first ensemble (K 10, M 2) vs HIL-SERL (experts and intermediates) | 8 | 3 / 3 / 2 | -12.5 pp | 1.000 | 0.531 | -1.1 pp (dropped int00 s0: -92.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| first ensemble + critics' score vs HIL-SERL | 12 | 1 / 11 / 0 | -35.8 pp | 0.006 | 0.004 | -31.0 pp (dropped int00 s0: -88.9 pp) | consistent: holds pair by pair and without the most extreme pair |
| first ensemble + critics' score vs first ensemble (K 10, M 2) | 12 | 2 / 8 / 2 | -17.3 pp | 0.109 | 0.014 | -10.8 pp (dropped nov00 s0: -88.9 pp) | suggestive, not significant |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| first ensemble (K 10, M 2) vs HIL-SERL | exp00 s0: 100/89, exp00 s1: 96/93, exp01 s0: 93/100, exp01 s1: 100/96, int00 s0: 4/96, int00 s1: 70/70, int01 s0: 89/89, int01 s1: 81/100, nov00 s0: 89/85, nov00 s1: 78/93, nov01 s0: 7/41, nov01 s1: 11/89 |
| first ensemble (K 10, M 2) vs HIL-SERL (experts and intermediates) | exp00 s0: 100/89, exp00 s1: 96/93, exp01 s0: 93/100, exp01 s1: 100/96, int00 s0: 4/96, int00 s1: 70/70, int01 s0: 89/89, int01 s1: 81/100 |
| first ensemble + critics' score vs HIL-SERL | exp00 s0: 100/89, exp00 s1: 81/93, exp01 s0: 96/100, exp01 s1: 89/96, int00 s0: 7/96, int00 s1: 52/70, int01 s0: 85/89, int01 s1: 81/100, nov00 s0: 0/85, nov00 s1: 15/93, nov01 s0: 0/41, nov01 s1: 4/89 |
| first ensemble + critics' score vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 81/96, exp01 s0: 96/93, exp01 s1: 89/100, int00 s0: 7/4, int00 s1: 52/70, int01 s0: 85/89, int01 s1: 81/81, nov00 s0: 0/89, nov00 s1: 15/78, nov01 s0: 0/7, nov01 s1: 4/11 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: 1 cut short.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 12 | 12 | 28 656 | 21 902–49 562 | 30 812 | expert 28 712 (4/4), intermediate 26 079 (4/4), novice 30 052 (4/4) |
| first ensemble (K 10, M 2) (`logged`) | 12 | 7 | 43 795 | 28 565–45 702 | ≥ 42 880 | expert 39 676 (4/4), intermediate > 47 851 (2/4), novice > 50 000 (1/4) |
| first ensemble + critics' score (`quality`) | 11 | 7 | 44 070 | 22 224–44 907 | ≥ 38 946 | expert 39 166 (4/4), intermediate 28 728 (3/4), novice > 50 000 (0/3) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 1 / 11 / 0 | 5 / 0 | −12 068 | 0.006 | 0.005 | −10 821, p 0.012 (dropped int00 s1: −25 792) | consistent: holds pair by pair and without the most extreme pair |
| first ensemble (K 10, M 2) vs HIL-SERL (experts and intermediates) | 8 | 1 / 7 / 0 | 2 / 0 | −10 017 | 0.070 | 0.055 | −7 764, p 0.125 (dropped int00 s1: −25 792) | suggestive, not significant |
| first ensemble + critics' score vs HIL-SERL | 11 | 3 / 8 / 0 | 4 / 0 | −8 225 | 0.227 | 0.019 | −6 881, p 0.344 (dropped nov01 s1: −21 660) | not distinguishable |
| first ensemble + critics' score vs first ensemble (K 10, M 2) | 11 | 4 / 4 / 3 | 4 / 4 | +3 287 | 1.000 | 0.461 | +1 446, p 1.000 (dropped int00 s1: +21 692) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_exp00_s0` | expert | 0 | 89 % | 100 % | `00000795879` (1 000–10 793) | converged at 24 540 (mini-eval) | 24 540 | 24 541 | 63 % | 485 | 11 284 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp00_s1` | expert | 1 | 93 % | 100 % | `00000300799` (1 000–10 726) | converged at 24 201 (mini-eval) | 24 201 | 24 202 | 60 % | 467 | 19 417 |  |
| `hilserl_exp01_s0` | expert | 0 | 100 % | 100 % | `00020000000000178978999` (1 000–22 063) | converged at 49 562 (mini-eval) | 49 562 | 49 563 | 60 % | 925 | 35 724 |  |
| `hilserl_exp01_s1` | expert | 1 | 96 % | 100 % | `000100005798899` (1 000–14 628) | converged at 32 885 (mini-eval) | 32 885 | 32 886 | 63 % | 678 | 18 854 |  |
| `hilserl_int00_s0` | intermediate | 0 | 96 % | 100 % | `00000000000000249899` (1 000–19 600) | converged at 44 247 (mini-eval) | 44 247 | 44 248 | 54 % | 522 | 32 965 |  |
| `hilserl_int00_s1` | intermediate | 1 | 70 % | 67 % | `00000020586` (1 000–10 855) | converged at 24 208 (mini-eval) | 24 208 | 24 209 | 50 % | 273 | 20 372 |  |
| `hilserl_int01_s0` | intermediate | 0 | 89 % | 100 % | `0000000360789` (1 000–12 422) | converged at 27 950 (mini-eval) | 27 950 | 27 951 | 53 % | 327 | 14 766 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int01_s1` | intermediate | 1 | 100 % | 100 % | `0000000999` (1 000–9 537) | converged at 21 902 (mini-eval) | 21 902 | 21 903 | 39 % | 208 | 11 651 |  |
| `hilserl_nov00_s0` | novice | 0 | 85 % | 100 % | `000000001057689` (1 000–14 270) | converged at 31 805 (mini-eval) | 31 805 | 31 806 | 48 % | 238 | 26 560 |  |
| `hilserl_nov00_s1` | novice | 1 | 93 % | 100 % | `0000000008889` (1 000–12 730) | converged at 28 972 (mini-eval) | 28 972 | 28 973 | 49 % | 211 | 17 175 |  |
| `hilserl_nov01_s0` | novice | 0 | 41 % | 78 % | `00000002110137` (1 000–13 709) | converged at 31 131 (mini-eval) | 31 131 | 31 132 | 52 % | 246 | 21 555 | best window and last checkpoint differ by 37 pp |
| `hilserl_nov01_s1` | novice | 1 | 89 % | 100 % | `0004005963789` (1 000–12 500) | converged at 28 340 (mini-eval) | 28 340 | 28 341 | 47 % | 198 | 11 005 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `logged_exp00_s0` | expert | 0 | 100 % | 100 % | `0000001031245389999` (1 000–18 853) | converged at 41 888 (mini-eval) | 41 888 | 41 889 | 61 % | 777 | 20 573 | 777 takeovers logged; 623 flagged by the filters but kept (this mode only logs them); by outcome_filter 421, safety_veto 202 |
| `logged_exp00_s1` | expert | 1 | 96 % | 89 % | `0000300010151998` (1 000–15 270) | converged at 34 125 (mini-eval) | 34 125 | 34 126 | 65 % | 678 | 12 281 | 678 takeovers logged; 539 flagged by the filters but kept (this mode only logs them); by outcome_filter 381, safety_veto 158 |
| `logged_exp01_s0` | expert | 0 | 93 % | 100 % | `00000000000659799` (1 000–16 862) | converged at 40 470 (mini-eval) | 40 470 | 40 471 | 65 % | 787 | 21 844 | 787 takeovers logged; 701 flagged by the filters but kept (this mode only logs them); by outcome_filter 530, safety_veto 171 |
| `logged_exp01_s1` | expert | 1 | 100 % | 100 % | `000000000120097999` (1 000–17 356) | converged at 38 883 (mini-eval) | 38 883 | 38 884 | 61 % | 752 | 24 663 | 752 takeovers logged; 615 flagged by the filters but kept (this mode only logs them); by outcome_filter 461, safety_veto 154 |
| `logged_int00_s0` | intermediate | 0 | 4 % | 0 % | `00000000000000000000010` (1 000–22 224) | budget reached, not converged | not converged (> 50 000) | 49 722 | 54 % | 568 | 47 505 | 568 takeovers logged; 551 flagged by the filters but kept (this mode only logs them); by outcome_filter 413, safety_veto 138 |
| `logged_int00_s1` | intermediate | 1 | 70 % | 67 % | `00020000005010004264936` (1 000–22 290) | budget reached, not converged | not converged (> 50 000) | 49 912 | 55 % | 589 | 42 833 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 589 takeovers logged; 562 flagged by the filters but kept (this mode only logs them); by outcome_filter 426, safety_veto 136 |
| `logged_int01_s0` | intermediate | 0 | 89 % | 67 % | `000000000200133107896` (1 000–20 386) | converged at 45 702 (mini-eval) | 45 702 | 45 703 | 52 % | 526 | 33 801 | 526 takeovers logged; 498 flagged by the filters but kept (this mode only logs them); by outcome_filter 371, safety_veto 127 |
| `logged_int01_s1` | intermediate | 1 | 81 % | 89 % | `0000010015688` (1 000–12 592) | converged at 28 565 (mini-eval) | 28 565 | 28 566 | 48 % | 316 | 25 048 | 316 takeovers logged; 304 flagged by the filters but kept (this mode only logs them); by outcome_filter 224, safety_veto 80 |
| `logged_nov00_s0` | novice | 0 | 89 % | 89 % | `000000000000011002565798` (1 000–23 409) | budget reached, not converged | not converged (> 50 000) | 49 915 | 49 % | 375 | 31 047 | 375 takeovers logged; 369 flagged by the filters but kept (this mode only logs them); by safety_veto 58, outcome_filter 311 |
| `logged_nov00_s1` | novice | 1 | 78 % | 78 % | `0000000000009397` (1 000–15 487) | converged at 34 930 (mini-eval) | 34 930 | 34 931 | 51 % | 275 | 29 727 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 275 takeovers logged; 270 flagged by the filters but kept (this mode only logs them); by outcome_filter 228, safety_veto 42 |
| `logged_nov01_s0` | novice | 0 | 7 % | 0 % | `00000000000000101000000` (1 000–22 240) | budget reached, not converged | not converged (> 50 000) | 49 800 | 53 % | 387 | – | no success without help in training; 387 takeovers logged; 387 flagged by the filters but kept (this mode only logs them); by safety_veto 47, outcome_filter 340 |
| `logged_nov01_s1` | novice | 1 | 11 % | 0 % | `00000000010000000300000` (1 000–22 272) | budget reached, not converged | not converged (> 50 000) | 49 861 | 52 % | 383 | 31 738 | 383 takeovers logged; 378 flagged by the filters but kept (this mode only logs them); by outcome_filter 320, safety_veto 58 |
| `quality_exp00_s0` | expert | 0 | 100 % | 100 % | `0004100000209999` (1 000–15 316) | converged at 34 263 (mini-eval) | 34 263 | 34 264 | 70 % | 716 | 26 864 | 716 takeovers logged; 191 dropped; by safety_veto 191 |
| `quality_exp00_s1` | expert | 1 | 81 % | 100 % | `0000025589` (1 000–9 806) | converged at 22 224 (mini-eval) | 22 224 | 22 225 | 65 % | 446 | 16 113 | 446 takeovers logged; 105 dropped; by safety_veto 105 |
| `quality_exp01_s0` | expert | 0 | 96 % | 100 % | `000000100000024499899` (1 000–20 122) | converged at 44 907 (mini-eval) | 44 907 | 44 908 | 64 % | 891 | 29 645 | 891 takeovers logged; 207 dropped; by safety_veto 207 |
| `quality_exp01_s1` | expert | 1 | 89 % | 89 % | `00000010011155657798` (1 000–19 672) | converged at 44 070 (mini-eval) | 44 070 | 44 071 | 60 % | 801 | 25 613 | 801 takeovers logged; 198 dropped; by safety_veto 198 |
| `quality_int00_s0` | intermediate | 0 | 7 % | 0 % | `00000000000010100100000` (1 000–22 287) | budget reached, not converged | not converged (> 50 000) | 49 812 | 60 % | 621 | – | no success without help in training; 621 takeovers logged; 149 dropped; by safety_veto 149 |
| `quality_int00_s1` | intermediate | 1 | 52 % | 78 % | `0000006105167` (1 000–12 739) | converged at 28 308 (mini-eval) | 28 308 | 28 309 | 53 % | 338 | 20 324 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 338 takeovers logged; 72 dropped; by safety_veto 72 |
| `quality_int01_s0` | intermediate | 0 | 85 % | 67 % | `000000166896` (1 000–11 255) | converged at 25 488 (mini-eval) | 25 488 | 25 489 | 60 % | 329 | 18 767 | 329 takeovers logged; 77 dropped; by safety_veto 77 |
| `quality_int01_s1` | intermediate | 1 | 81 % | 100 % | `0000100165499` (1 000–12 924) | converged at 29 149 (mini-eval) | 29 149 | 29 150 | 56 % | 366 | 21 498 | 366 takeovers logged; 87 dropped; by safety_veto 87 |
| `quality_nov00_s0` | novice | 0 | 0 % | 0 % | `0000000000000000` (1 000–16 000) | stopped, not converged; traceback in log | – (cut short) | 36 900 | 54 % | 304 | – | stopped at about 16 000 of 50 000 steps (disk full) and was scored as it was; never solved a ruler pose; no success without help in training; 304 takeovers logged; 45 dropped; by safety_veto 45 |
| `quality_nov00_s1` | novice | 1 | 15 % | 0 % | `00001000000000010012100` (1 000–22 211) | budget reached, not converged | not converged (> 50 000) | 49 876 | 53 % | 401 | – | no success without help in training; 989 takeovers logged; 110 dropped; by safety_veto 110 |
| `quality_nov01_s0` | novice | 0 | 0 % | 0 % | `00000000000000000000000` (1 000–22 243) | budget reached, not converged | not converged (> 50 000) | 49 800 | 54 % | 411 | – | never solved a ruler pose; no success without help in training; 411 takeovers logged; 51 dropped; by safety_veto 51 |
| `quality_nov01_s1` | novice | 1 | 4 % | 0 % | `00000000000001000000000` (1 000–22 225) | budget reached, not converged | not converged (> 50 000) | 49 800 | 55 % | 408 | – | no success without help in training; 408 takeovers logged; 55 dropped; by safety_veto 55 |

<!-- RUNS:B1 END -->

<!-- RUNS:C11 START -->
### Every run: Perfect quality score (oracle), with and without asking

*90 runs, 89 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Perfect quality score, with and without asking](../thesis/figures/curves/C11-a.png)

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

<!-- RUNS:NT START -->
### Every run: Novice test: score, filters and imitation one at a time

*36 runs, 35 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Novice test: filters and score without imitation](../thesis/figures/curves/NT-a.png)

*Novice test: filters and score without imitation (first machine, original platform; runs per line: keep everything 6, hard filters only 5, score as replay priority only 6). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Novice test: the arms with imitation](../thesis/figures/curves/NT-b.png)

*Novice test: the arms with imitation (first machine, original platform; 6 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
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

<!-- RUNS:HR START -->
### Every run: Sometimes-careless operator: headroom (keep all, perfect filter, random filter)

*9 runs, 9 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Sometimes-careless operator: keep everything, perfect and random filter](../thesis/figures/curves/HR.png)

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

<!-- RUNS:CONF START -->
### Every run: Sometimes-careless operator: discard vs re-weight, confirmation

*36 runs, 36 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Discard against re-weight (behavioural score)](../thesis/figures/curves/CONF.png)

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

<!-- RUNS:CSB START -->
### Every run: Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL

*72 runs, 71 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Comprehensive study: grading corrections](../thesis/figures/curves/CSB-a.png)

*Comprehensive study: grading corrections (second machine, new stack; 9 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: published methods](../thesis/figures/curves/CSB-b.png)

*Comprehensive study: published methods (second machine, new stack; runs per line: ensemble, keep everything 9, HIL-SERL 9, E2HiL 8, HiRIL 9). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); beh-discard, beh-reweight, keepall, oracle-reweight, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 12 are kept. The ruler scores the newest 8 kept checkpoints after the warm start (learner step > 5 000); for arms without a warm start (e2hil, hilserl, hiril) every kept checkpoint: 8 (range 5–8) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 9 | 98 % | 93 %–100 % | 98 % | 4 % | 43 % | 3 570 |
| discard (behavioural) (`beh-discard`) | 9 | 99 % | 96 %–100 % | 100 % | 0 % | 44 % | 2 789 |
| re-weight (behavioural) (`beh-reweight`) | 9 | 99 % | 96 %–100 % | 99 % | 0 % | 39 % | 3 294 |
| re-weight (perfect score) (`oracle-reweight`) | 9 | 98 % | 89 %–100 % | 99 % | 7 % | 41 % | 2 547 |
| perfect filter (`perfect-filter`) | 9 | 95 % | 85 %–100 % | 99 % | 11 % | 41 % | 2 993 |
| HIL-SERL (`hilserl`) | 9 | 88 % | 59 %–100 % | 99 % | 37 % | 46 % | 3 730 |
| E2HiL (`e2hil`) | 9 | 99 % | 93 %–100 % | 100 % | 4 % | 45 % | 6 248 |
| HiRIL (`hiril`) | 9 | 77 % | 52 %–96 % | 67 % | 33 % | 8 % | 19 266 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| discard (behavioural) vs ensemble, keep everything | 9 | 1 / 0 / 8 | +0.8 pp | 1.000 | 1.000 | +0.0 pp (dropped exp02 s1: +7.4 pp) | no difference: under 3 pp on average |
| re-weight (behavioural) vs ensemble, keep everything | 9 | 3 / 2 / 4 | +0.8 pp | 1.000 | 0.750 | +0.0 pp (dropped exp02 s1: +7.4 pp) | no difference: under 3 pp on average |
| re-weight (perfect score) vs ensemble, keep everything | 9 | 3 / 3 / 3 | -0.8 pp | 1.000 | 0.812 | +0.5 pp (dropped exp02 s0: -11.1 pp) | no difference: under 3 pp on average |
| perfect filter vs ensemble, keep everything | 9 | 1 / 3 / 5 | -2.9 pp | 0.625 | 0.375 | -1.4 pp (dropped exp02 s2: -14.8 pp) | no difference: under 3 pp on average |
| ensemble, keep everything vs HIL-SERL | 9 | 4 / 3 / 2 | +9.9 pp | 1.000 | 0.375 | +6.0 pp (dropped exp01 s2: +40.7 pp) | within noise: smaller than the seed-to-seed spread |
| E2HiL vs ensemble, keep everything | 8 | 2 / 1 / 5 | +0.5 pp | 1.000 | 1.000 | +1.6 pp (dropped exp02 s0: -7.4 pp) | no difference: under 3 pp on average |
| E2HiL vs HIL-SERL | 8 | 3 / 2 / 3 | +11.1 pp | 1.000 | 0.312 | +6.9 pp (dropped exp01 s2: +40.7 pp) | within noise: smaller than the seed-to-seed spread |
| HiRIL vs ensemble, keep everything | 9 | 0 / 8 / 1 | -21.4 pp | 0.008 | 0.008 | -19.0 pp (dropped exp02 s1: -40.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| HiRIL vs HIL-SERL | 9 | 2 / 7 / 0 | -11.5 pp | 0.180 | 0.234 | -6.9 pp (dropped exp02 s1: -48.1 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| discard (behavioural) vs ensemble, keep everything | 9 | 5 / 4 / 0 | +579 | 1.000 |
| re-weight (behavioural) vs ensemble, keep everything | 9 | 5 / 4 / 0 | +184 | 1.000 |
| re-weight (perfect score) vs ensemble, keep everything | 9 | 6 / 3 / 0 | +484 | 0.508 |
| perfect filter vs ensemble, keep everything | 9 | 4 / 5 / 0 | +121 | 1.000 |
| ensemble, keep everything vs HIL-SERL | 9 | 5 / 4 / 0 | +1 421 | 1.000 |
| E2HiL vs ensemble, keep everything | 8 | 2 / 6 / 0 | −1 583 | 0.289 |
| E2HiL vs HIL-SERL | 8 | 5 / 3 / 0 | −223 | 0.727 |
| HiRIL vs ensemble, keep everything | 7 | 1 / 6 / 0 | −13 632 | 0.125 |
| HiRIL vs HIL-SERL | 7 | 1 / 6 / 0 | −12 937 | 0.125 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| discard (behavioural) vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp00 s2: 100/100, exp01 s0: 96/96, exp01 s1: 96/96, exp01 s2: 100/100, exp02 s0: 100/100, exp02 s1: 100/93, exp02 s2: 100/100 |
| re-weight (behavioural) vs ensemble, keep everything | exp00 s0: 96/100, exp00 s1: 100/100, exp00 s2: 96/100, exp01 s0: 100/96, exp01 s1: 100/96, exp01 s2: 100/100, exp02 s0: 100/100, exp02 s1: 100/93, exp02 s2: 100/100 |
| re-weight (perfect score) vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 93/100, exp00 s2: 100/100, exp01 s0: 100/96, exp01 s1: 100/96, exp01 s2: 96/100, exp02 s0: 89/100, exp02 s1: 100/93, exp02 s2: 100/100 |
| perfect filter vs ensemble, keep everything | exp00 s0: 89/100, exp00 s1: 100/100, exp00 s2: 100/100, exp01 s0: 96/96, exp01 s1: 100/96, exp01 s2: 96/100, exp02 s0: 100/100, exp02 s1: 93/93, exp02 s2: 85/100 |
| ensemble, keep everything vs HIL-SERL | exp00 s0: 100/78, exp00 s1: 100/100, exp00 s2: 100/63, exp01 s0: 96/100, exp01 s1: 96/100, exp01 s2: 100/59, exp02 s0: 100/100, exp02 s1: 93/100, exp02 s2: 100/96 |
| E2HiL vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp00 s2: 100/100, exp01 s0: 100/96, exp01 s1: 96/96, exp01 s2: 100/100, exp02 s0: 93/100, exp02 s1: 100/93 |
| E2HiL vs HIL-SERL | exp00 s0: 100/78, exp00 s1: 100/100, exp00 s2: 100/63, exp01 s0: 100/100, exp01 s1: 96/100, exp01 s2: 100/59, exp02 s0: 93/100, exp02 s1: 100/100 |
| HiRIL vs ensemble, keep everything | exp00 s0: 67/100, exp00 s1: 93/100, exp00 s2: 85/100, exp01 s0: 96/96, exp01 s1: 59/96, exp01 s2: 74/100, exp02 s0: 81/100, exp02 s1: 52/93, exp02 s2: 85/100 |
| HiRIL vs HIL-SERL | exp00 s0: 67/78, exp00 s1: 93/100, exp00 s2: 85/63, exp01 s0: 96/100, exp01 s1: 59/100, exp01 s2: 74/59, exp02 s0: 81/100, exp02 s1: 52/100, exp02 s2: 85/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 1 crashed.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 9 | 9 | 6 | 5 699 | 5 019–11 696 | 6 443 | expert 5 699 (9/9) |
| discard (behavioural) (`beh-discard`) | 9 | 9 | 5 | 5 122 | 5 010–7 308 | 6 021 | expert 5 122 (9/9) |
| re-weight (behavioural) (`beh-reweight`) | 9 | 9 | 2 | 7 065 | 5 055–8 157 | 6 874 | expert 7 065 (9/9) |
| re-weight (perfect score) (`oracle-reweight`) | 9 | 9 | 5 | 5 115 | 5 003–9 521 | 6 230 | expert 5 115 (9/9) |
| perfect filter (`perfect-filter`) | 9 | 9 | 6 | 5 357 | 5 013–7 145 | 5 795 | expert 5 357 (9/9) |
| HIL-SERL (`hilserl`) | 9 | 9 | 3 | 7 793 | 5 034–11 063 | 7 651 | expert 7 793 (9/9) |
| E2HiL (`e2hil`) | 8 | 8 | 1 | 8 472 | 5 290–14 920 | 9 238 | expert 8 472 (8/8) |
| HiRIL (`hiril`) | 9 | 5 | 0 | 28 801 | 17 522–28 801 | ≥ 26 160 | expert 28 801 (5/9) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| discard (behavioural) vs ensemble, keep everything | 9 | 1 / 1 / 7 | 0 / 0 | +422 | 1.000 | 1.000 | −80, p 1.000 (dropped exp00 s0: +4 438) | not distinguishable |
| re-weight (behavioural) vs ensemble, keep everything | 9 | 2 / 5 / 2 | 0 / 0 | −430 | 0.453 | 0.375 | −926, p 0.219 (dropped exp00 s0: +3 539) | not distinguishable |
| re-weight (perfect score) vs ensemble, keep everything | 9 | 2 / 2 / 5 | 0 / 0 | +213 | 1.000 | 0.875 | +533, p 1.000 (dropped exp02 s1: −2 342) | not distinguishable |
| perfect filter vs ensemble, keep everything | 9 | 1 / 0 / 8 | 0 / 0 | +648 | 1.000 | 1.000 | +154, p 1.000 (dropped exp00 s0: +4 597) | not distinguishable |
| ensemble, keep everything vs HIL-SERL | 9 | 5 / 2 / 2 | 0 / 0 | +1 208 | 0.453 | 0.297 | +617, p 0.688 (dropped exp02 s1: +5 938) | not distinguishable |
| E2HiL vs ensemble, keep everything | 8 | 1 / 6 / 1 | 0 / 0 | −2 631 | 0.125 | 0.156 | −1 639, p 0.219 (dropped exp00 s1: −9 576) | suggestive, not significant |
| E2HiL vs HIL-SERL | 8 | 1 / 5 / 2 | 0 / 0 | −1 597 | 0.219 | 0.156 | −946, p 0.375 (dropped exp00 s1: −6 155) | not distinguishable |
| HiRIL vs ensemble, keep everything | 9 | 0 / 9 / 0 | 4 / 0 | −19 716 | 0.004 | 0.004 | −19 072, p 0.008 (dropped exp02 s1: −24 875) | consistent: holds pair by pair and without the most extreme pair |
| HiRIL vs HIL-SERL | 9 | 0 / 9 / 0 | 4 / 0 | −18 509 | 0.004 | 0.004 | −17 872, p 0.008 (dropped exp00 s2: −23 603) | consistent: holds pair by pair and without the most extreme pair |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `32099999` (10 000–16 948) | converged at 11 696 (mini-eval) | 11 696 | 11 697 | 44 % | 200 | 7 679 | 200 takeovers logged; 22 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `109999` (6 000–10 150) | converged at 5 344 (mini-eval) | 5 344 | 5 345 | 45 % | 95 | 2 117 | 95 takeovers logged; 9 % careless |
| `keepall_exp00_s2` | expert | 2 | 100 % | 100 % | `00029999` (6 000–12 749) | converged at 7 617 (mini-eval) | 7 617 | 7 618 | 36 % | 107 | 3 570 | 107 takeovers logged; 15 % careless |
| `keepall_exp01_s0` | expert | 0 | 96 % | 100 % | `029989` (6 000–10 022) | converged at 5 019 (mini-eval) | 5 019 | 5 020 | 53 % | 94 | 1 312 | 94 takeovers logged; 19 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 89 % | `0001998` (6 000–11 716) | converged at 6 604 (mini-eval) | 6 604 | 6 605 | 31 % | 87 | 4 604 | 87 takeovers logged; 5 % careless |
| `keepall_exp01_s2` | expert | 2 | 100 % | 100 % | `003999` (6 000–10 774) | converged at 5 699 (mini-eval) | 5 699 | 5 700 | 44 % | 92 | 3 673 | 92 takeovers logged; 29 % careless |
| `keepall_exp02_s0` | expert | 0 | 100 % | 100 % | `002999` (6 000–10 735) | converged at 5 751 (mini-eval) | 5 751 | 5 752 | 43 % | 101 | 3 682 | 101 takeovers logged; 20 % careless |
| `keepall_exp02_s1` | expert | 1 | 93 % | 89 % | `008898` (6 000–10 173) | converged at 5 125 (mini-eval) | 5 125 | 5 126 | 37 % | 74 | 2 588 | 74 takeovers logged; 30 % careless |
| `keepall_exp02_s2` | expert | 2 | 100 % | 100 % | `83999` (6 000–9 946) | converged at 5 136 (mini-eval) | 5 136 | 5 137 | 52 % | 100 | 1 765 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 100 takeovers logged; 11 % careless |
| `beh-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `00018999` (6 000–12 340) | converged at 7 258 (mini-eval) | 7 258 | 7 259 | 48 % | 122 | 5 252 | 122 takeovers logged; 28 % careless; 15 dropped (27 % of them careless); by score_filter 15 |
| `beh-discard_exp00_s1` | expert | 1 | 100 % | 100 % | `039999` (6 000–10 116) | converged at 5 025 (mini-eval) | 5 025 | 5 026 | 42 % | 87 | 2 691 | 87 takeovers logged; 10 % careless; 19 dropped (16 % of them careless); by score_filter 19 |
| `beh-discard_exp00_s2` | expert | 2 | 100 % | 100 % | `25039999` (6 000–12 449) | converged at 7 308 (mini-eval) | 7 308 | 7 309 | 38 % | 103 | 2 159 | 103 takeovers logged; 16 % careless; 19 dropped (21 % of them careless); by score_filter 19 |
| `beh-discard_exp01_s0` | expert | 0 | 96 % | 100 % | `049899` (6 000–10 100) | converged at 5 037 (mini-eval) | 5 037 | 5 038 | 46 % | 91 | 2 893 | 91 takeovers logged; 20 % careless; 8 dropped (0 % of them careless); by score_filter 8 |
| `beh-discard_exp01_s1` | expert | 1 | 96 % | 100 % | `00179989` (6 000–12 187) | converged at 7 300 (mini-eval) | 7 300 | 7 301 | 39 % | 113 | 2 654 | 113 takeovers logged; 15 % careless; 27 dropped (44 % of them careless); by score_filter 27 |
| `beh-discard_exp01_s2` | expert | 2 | 100 % | 100 % | `00799999` (6 000–12 252) | converged at 7 032 (mini-eval) | 7 032 | 7 033 | 42 % | 124 | 2 904 | 124 takeovers logged; 27 % careless; 17 dropped (71 % of them careless); by score_filter 17 |
| `beh-discard_exp02_s0` | expert | 0 | 100 % | 100 % | `07999` (6 000–9 878) | converged at 5 101 (mini-eval) | 5 101 | 5 102 | 54 % | 106 | 1 333 | 106 takeovers logged; 24 % careless; 15 dropped (53 % of them careless); by score_filter 15 |
| `beh-discard_exp02_s1` | expert | 1 | 100 % | 100 % | `009999` (6 000–10 192) | converged at 5 122 (mini-eval) | 5 122 | 5 123 | 46 % | 97 | 3 099 | 97 takeovers logged; 27 % careless; 10 dropped (80 % of them careless); by score_filter 10 |
| `beh-discard_exp02_s2` | expert | 2 | 100 % | 100 % | `008999` (6 000–10 100) | converged at 5 010 (mini-eval) | 5 010 | 5 011 | 42 % | 85 | 2 789 | 85 takeovers logged; 13 % careless; 11 dropped (64 % of them careless); by score_filter 11 |
| `beh-reweight_exp00_s0` | expert | 0 | 96 % | 100 % | `00688989` (7 000–13 193) | converged at 8 157 (mini-eval) | 8 157 | 8 158 | 48 % | 151 | 4 066 | 151 takeovers logged; 29 % careless |
| `beh-reweight_exp00_s1` | expert | 1 | 100 % | 100 % | `007999` (6 000–10 152) | converged at 5 055 (mini-eval) | 5 055 | 5 056 | 49 % | 102 | 2 079 | 102 takeovers logged; 9 % careless |
| `beh-reweight_exp00_s2` | expert | 2 | 96 % | 100 % | `2000899` (6 000–11 665) | converged at 6 539 (mini-eval) | 6 539 | 6 540 | 41 % | 101 | 4 533 | 101 takeovers logged; 16 % careless |
| `beh-reweight_exp01_s0` | expert | 0 | 100 % | 100 % | `02199999` (6 000–12 447) | converged at 7 282 (mini-eval) | 7 282 | 7 283 | 36 % | 106 | 3 243 | 106 takeovers logged; 17 % careless |
| `beh-reweight_exp01_s1` | expert | 1 | 100 % | 100 % | `04399999` (7 000–13 150) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 28 % | 101 | 3 963 | 101 takeovers logged; 10 % careless |
| `beh-reweight_exp01_s2` | expert | 2 | 100 % | 100 % | `00599999` (6 000–12 461) | converged at 7 304 (mini-eval) | 7 304 | 7 305 | 34 % | 96 | 3 294 | 96 takeovers logged; 28 % careless |
| `beh-reweight_exp02_s0` | expert | 0 | 100 % | 89 % | `00689998` (6 000–12 211) | converged at 7 031 (mini-eval) | 7 031 | 7 032 | 38 % | 111 | 1 808 | 111 takeovers logged; 24 % careless |
| `beh-reweight_exp02_s1` | expert | 1 | 100 % | 100 % | `0059999` (6 000–11 976) | converged at 7 065 (mini-eval) | 7 065 | 7 066 | 39 % | 112 | 2 974 | 112 takeovers logged; 24 % careless |
| `beh-reweight_exp02_s2` | expert | 2 | 100 % | 100 % | `000999` (6 000–10 490) | converged at 5 438 (mini-eval) | 5 438 | 5 439 | 35 % | 75 | 3 367 | 75 takeovers logged; 12 % careless |
| `oracle-reweight_exp00_s0` | expert | 0 | 100 % | 100 % | `02629999` (8 000–14 700) | converged at 9 521 (mini-eval) | 9 521 | 9 522 | 46 % | 153 | 5 516 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 153 takeovers logged; 29 % careless |
| `oracle-reweight_exp00_s1` | expert | 1 | 93 % | 100 % | `079889` (6 000–10 183) | converged at 5 115 (mini-eval) | 5 115 | 5 116 | 47 % | 87 | 2 032 | 87 takeovers logged; 10 % careless |
| `oracle-reweight_exp00_s2` | expert | 2 | 100 % | 100 % | `0120999` (6 000–11 538) | converged at 6 710 (mini-eval) | 6 710 | 6 711 | 39 % | 107 | 4 486 | 107 takeovers logged; 15 % careless |
| `oracle-reweight_exp01_s0` | expert | 0 | 100 % | 100 % | `009999` (6 000–10 073) | converged at 5 003 (mini-eval) | 5 003 | 5 004 | 43 % | 84 | 2 881 | 84 takeovers logged; 21 % careless |
| `oracle-reweight_exp01_s1` | expert | 1 | 100 % | 100 % | `119999` (6 000–10 140) | converged at 5 014 (mini-eval) | 5 014 | 5 015 | 41 % | 85 | 1 746 | 85 takeovers logged; 5 % careless |
| `oracle-reweight_exp01_s2` | expert | 2 | 96 % | 89 % | `028998` (6 000–10 166) | converged at 5 082 (mini-eval) | 5 082 | 5 083 | 41 % | 81 | 2 547 | 81 takeovers logged; 33 % careless |
| `oracle-reweight_exp02_s0` | expert | 0 | 89 % | 100 % | `009699` (6 000–10 171) | converged at 5 090 (mini-eval) | 5 090 | 5 091 | 42 % | 89 | 2 124 | 89 takeovers logged; 15 % careless |
| `oracle-reweight_exp02_s1` | expert | 1 | 100 % | 100 % | `01189999` (6 000–12 454) | converged at 7 467 (mini-eval) | 7 467 | 7 468 | 38 % | 113 | 2 262 | 113 takeovers logged; 25 % careless |
| `oracle-reweight_exp02_s2` | expert | 2 | 100 % | 100 % | `00399999` (6 000–12 236) | converged at 7 069 (mini-eval) | 7 069 | 7 070 | 35 % | 101 | 3 032 | 101 takeovers logged; 11 % careless |
| `perfect-filter_exp00_s0` | expert | 0 | 89 % | 100 % | `0000699` (6 000–11 877) | converged at 7 099 (mini-eval) | 7 099 | 7 100 | 56 % | 146 | 5 047 | 146 takeovers logged; 30 % careless; 34 dropped (100 % of them careless); by oracle_filter 34 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `059999` (6 000–10 116) | converged at 5 042 (mini-eval) | 5 042 | 5 043 | 39 % | 81 | 2 588 | 81 takeovers logged; 11 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_exp00_s2` | expert | 2 | 100 % | 100 % | `00309999` (6 000–12 232) | converged at 7 145 (mini-eval) | 7 145 | 7 146 | 37 % | 109 | 2 801 | 109 takeovers logged; 15 % careless; 12 dropped (100 % of them careless); by oracle_filter 12 |
| `perfect-filter_exp01_s0` | expert | 0 | 96 % | 100 % | `009899` (6 000–10 396) | converged at 5 357 (mini-eval) | 5 357 | 5 358 | 33 % | 71 | 3 323 | 71 takeovers logged; 24 % careless; 8 dropped (100 % of them careless); by oracle_filter 8 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `006999` (6 000–10 697) | converged at 5 637 (mini-eval) | 5 637 | 5 638 | 35 % | 87 | 3 626 | 87 takeovers logged; 5 % careless; 2 dropped (100 % of them careless); by oracle_filter 2 |
| `perfect-filter_exp01_s2` | expert | 2 | 96 % | 100 % | `3023899` (6 000–11 470) | converged at 6 653 (mini-eval) | 6 653 | 6 654 | 37 % | 93 | 4 608 | 93 takeovers logged; 29 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_exp02_s0` | expert | 0 | 100 % | 100 % | `008999` (6 000–10 050) | converged at 5 013 (mini-eval) | 5 013 | 5 014 | 44 % | 93 | 2 993 | 93 takeovers logged; 14 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_exp02_s1` | expert | 1 | 93 % | 89 % | `009798` (6 000–10 234) | converged at 5 171 (mini-eval) | 5 171 | 5 172 | 40 % | 80 | 2 735 | 80 takeovers logged; 31 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_exp02_s2` | expert | 2 | 85 % | 100 % | `009599` (6 000–10 142) | converged at 5 042 (mini-eval) | 5 042 | 5 043 | 44 % | 90 | 2 178 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 12 % careless; 11 dropped (100 % of them careless); by oracle_filter 11 |
| `hilserl_exp00_s0` | expert | 0 | 78 % | 100 % | `00000489` (1 000–7 910) | converged at 7 943 (mini-eval) | 7 943 | 7 944 | 47 % | 133 | 5 839 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `00001999` (2 000–8 885) | converged at 8 765 (mini-eval) | 8 765 | 8 766 | 47 % | 169 | 6 757 |  |
| `hilserl_exp00_s2` | expert | 2 | 63 % | 89 % | `002098` (1 000–5 044) | converged at 5 198 (mini-eval) | 5 198 | 5 199 | 48 % | 98 | 3 087 |  |
| `hilserl_exp01_s0` | expert | 0 | 100 % | 100 % | `00509999` (1 000–7 903) | converged at 7 793 (mini-eval) | 7 793 | 7 794 | 45 % | 150 | 3 730 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 100 % | `00008999` (4 000–10 093) | converged at 10 269 (mini-eval) | 10 269 | 10 270 | 31 % | 135 | 8 071 |  |
| `hilserl_exp01_s2` | expert | 2 | 59 % | 100 % | `026079` (1 000–5 050) | converged at 5 058 (mini-eval) | 5 058 | 5 059 | 58 % | 106 | 3 053 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp02_s0` | expert | 0 | 100 % | 100 % | `100999` (1 000–5 084) | converged at 5 034 (mini-eval) | 5 034 | 5 035 | 49 % | 92 | 2 512 |  |
| `hilserl_exp02_s1` | expert | 1 | 100 % | 100 % | `00999999` (5 000–11 237) | converged at 11 063 (mini-eval) | 11 063 | 11 064 | 45 % | 198 | 7 049 |  |
| `hilserl_exp02_s2` | expert | 2 | 96 % | 100 % | `00899899` (1 000–7 844) | converged at 7 739 (mini-eval) | 7 739 | 7 740 | 42 % | 135 | 3 687 |  |
| `e2hil_exp00_s0` | expert | 0 | 100 % | 100 % | `009999` (1 000–5 325) | converged at 5 290 (mini-eval) | 5 290 | 5 291 | 49 % | 94 | 3 286 |  |
| `e2hil_exp00_s1` | expert | 1 | 100 % | 100 % | `00006999` (8 000–14 863) | converged at 14 920 (mini-eval) | 14 920 | 14 921 | 44 % | 268 | 6 450 |  |
| `e2hil_exp00_s2` | expert | 2 | 100 % | 100 % | `00002999` (2 000–8 573) | converged at 8 490 (mini-eval) | 8 490 | 8 491 | 38 % | 128 | 6 479 |  |
| `e2hil_exp01_s0` | expert | 0 | 100 % | 100 % | `00199999` (1 000–7 170) | converged at 7 135 (mini-eval) | 7 135 | 7 136 | 48 % | 137 | 2 063 |  |
| `e2hil_exp01_s1` | expert | 1 | 96 % | 100 % | `00599899` (4 000–10 070) | converged at 10 055 (mini-eval) | 10 055 | 10 056 | 45 % | 185 | 6 047 |  |
| `e2hil_exp01_s2` | expert | 2 | 100 % | 100 % | `00049999` (1 000–7 203) | converged at 7 091 (mini-eval) | 7 091 | 7 092 | 36 % | 99 | 2 765 |  |
| `e2hil_exp02_s0` | expert | 0 | 93 % | 100 % | `13415979` (2 000–8 492) | converged at 8 453 (mini-eval) | 8 453 | 8 454 | 55 % | 160 | 6 449 |  |
| `e2hil_exp02_s1` | expert | 1 | 100 % | 100 % | `00309999` (6 000–12 500) | converged at 12 468 (mini-eval) | 12 468 | 12 469 | 43 % | 209 | 8 350 |  |
| `e2hil_exp02_s2` | expert | 2 | – | – | – | crashed after 193 steps, no result | – (crashed) | 193 | 44 % | 4 | – | no success without help in training |
| `hiril_exp00_s0` | expert | 0 | 67 % | 44 % | `23125764` (24 000–30 048) | budget reached, not converged | not converged (> 30 000) | 29 970 | 8 % | 140 | 3 928 | 140 takeovers logged; 84 % requested; 31 % careless |
| `hiril_exp00_s1` | expert | 1 | 93 % | 100 % | `08589889` (15 000–21 082) | converged at 21 248 (mini-eval) | 21 248 | 21 249 | 7 % | 90 | 19 175 | 90 takeovers logged; 81 % requested; 10 % careless |
| `hiril_exp00_s2` | expert | 2 | 85 % | 67 % | `55887766` (22 000–28 717) | converged at 28 801 (mini-eval) | 28 801 | 28 802 | 11 % | 161 | 19 962 | 161 takeovers logged; 86 % requested; 27 % careless |
| `hiril_exp01_s0` | expert | 0 | 96 % | 56 % | `00448995` (16 000–22 881) | converged at 22 976 (mini-eval) | 22 976 | 22 977 | 5 % | 78 | 20 804 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 78 takeovers logged; 77 % requested; 22 % careless |
| `hiril_exp01_s1` | expert | 1 | 59 % | 56 % | `31504565` (24 000–30 010) | budget reached, not converged | not converged (> 30 000) | 29 889 | 8 % | 152 | – | no success without help in training; 152 takeovers logged; 88 % requested; 17 % careless |
| `hiril_exp01_s2` | expert | 2 | 74 % | 89 % | `00018578` (11 000–17 300) | converged at 17 522 (mini-eval) | 17 522 | 17 523 | 5 % | 37 | 13 300 | 37 takeovers logged; 70 % requested; 38 % careless |
| `hiril_exp02_s0` | expert | 0 | 81 % | 67 % | `32377876` (18 000–24 718) | converged at 24 892 (mini-eval) | 24 892 | 24 893 | 6 % | 89 | 22 791 | 89 takeovers logged; 70 % requested; 15 % careless |
| `hiril_exp02_s1` | expert | 1 | 52 % | 67 % | `11444446` (23 000–29 984) | budget reached, not converged | not converged (> 30 000) | 29 909 | 8 % | 140 | – | no success without help in training; 140 takeovers logged; 81 % requested; 26 % careless |
| `hiril_exp02_s2` | expert | 2 | 85 % | 56 % | `53968565` (23 000–29 957) | budget reached, not converged | not converged (> 30 000) | 29 941 | 10 % | 155 | 19 266 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 155 takeovers logged; 83 % requested; 12 % careless |

<!-- RUNS:CSB END -->
