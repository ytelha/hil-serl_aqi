# Both training machines — summary for the presentation

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Asking: rate sweep:** 108 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: asks 55 % vs operator decides (fixed ensemble) (+13.2 pp, 13/3/2); asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) (+19.1 pp, 9/1/2); asks 55 % vs HIL-SERL (experts and intermediates) (+13.3 pp, 8/1/3). Driven by a single pair (shrinks or reverses without it): asks 10 % vs operator decides (fixed ensemble) (-4.1 pp, 9/7/2); asks 55 % vs HIL-SERL (+8.0 pp, 10/4/4); asks 30 % vs random, as asks 30 % (+4.9 pp, 10/5/3). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 69 of 108 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 35 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Perfect quality score (oracle), with and without asking:** 90 runs, 1 without a result (1 crashed, no result). Driven by a single pair (shrinks or reverses without it): perfect score (+ hard filters + imitation) vs operator decides, keep everything (-5.8 pp, 9/6/3); asks 30 % + perfect score vs asks 30 % (-4.1 pp, 7/4/7). The other 5 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 34 of 89 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 15 of 18 pairs (p < 0.001); asks 30 % + perfect score vs asks 30 % later in 9 of 18 pairs (p 0.004); 5 of 7 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novice test: score, filters and imitation one at a time:** 36 runs, 1 without a result (1 crashed, no result). Success differences that hold pair by pair and without the most extreme pair: score + imitation vs keep everything (-57.4 pp, 0/6/0); imitation only vs keep everything (-52.5 pp, 0/6/0). Driven by a single pair (shrinks or reverses without it): hard filters only vs keep everything (+13.3 pp, 3/2/0). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 12 of 35 valid runs converged; 5 of 5 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: validity run (ensemble extended):** 6 runs, all with a result. Ruler by tier: expert 98 %, intermediate 100 %, novice 96 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 6 of 6 valid runs converged; median by tier: expert 7 417, intermediate 11 152, novice 13 496. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 15 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: headroom (keep all, perfect filter, random filter):** 9 runs, all with a result. Driven by a single pair (shrinks or reverses without it): perfect filter vs keep everything (-4.9 pp, 0/1/2); random filter vs keep everything (-7.4 pp, 0/2/1). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 9 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, pilot:** 6 runs, all with a result. All 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 6 of 6 valid runs converged; 1 of 1 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, confirmation:** 36 runs, all with a result. All 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

<!-- status-2026-11-27 -->
> **Written for the mid-term presentation (early November 2026).** Since then: the summary of everything since 10 Nov is `presentation_bundle/output/results_since_10_november.md` (local); the results documents are `docs/thesis/final_study_results.md`, `docs/thesis/careful_control_results.md` and `docs/thesis/extension_0_2_results.md`; phase 3 is specified in `docs/extension_phase3.md`.

Status 5 November 2026. One file for the supervisors: what ran on the two training machines, how the mechanisms work
(with formulas and small worked examples), what improved, and the questions asked while preparing. Every symbol is
explained where it first appears and again in the glossary (section 10). Details: the guides
[first_machine_latest_experiments_guide.md](first_machine_latest_experiments_guide.md) and
[second_machine_latest_experiments_guide.md](second_machine_latest_experiments_guide.md).

**How to read the tables.** "93 / 95 / 74" means expert / intermediate / novice. "pp" means percentage points (87 % − 74 %
= 13 pp). "13 / 3 / 2" means 13 wins, 3 losses, 2 ties over 18 pairs of runs with the same operator and seed. "p" is the
chance of a result at least this lopsided if the two methods were really equal (below 0.05 = significant).

---

## 1. The story in one minute

The first training machine answered the four research questions on the original platform (459 runs). The teacher
matters to plain HIL-SERL; a critic ensemble can be made to learn as well as HIL-SERL; no learned score could grade
corrections; and letting the robot ask for help saves human effort and removes the measurable teacher effect. Asking in
the 55 % most uncertain steps beats the same critics with the operator deciding (87 against 74 %) with less help.

A second machine then showed that the synthetic operator of all those runs could rarely rescue a twisted peg, because it
could move the peg but not turn it. With rotation control it can, and training starts about four times sooner. It also
tested an operator who is sometimes careless: a score notices carelessness moderately (0.66), and using the score
showed no difference in a test that was too weak to decide.

Next: check whether the main results hold with the operator who can turn the peg.

## 2. What ran where

| | first training machine | second training machine | RWTH cluster |
|---|---|---|---|
| when | 4 Sep – 31 Oct | 24–29 Oct | 26 Sep, 29 Sep, 5 Nov |
| runs | 459 in 16 campaigns; latest: asking rate (108), perfect grading score (90), more demonstrations (18) | 58 in 5 campaigns, 85.1 hours | method test; 1-run counterfactual study; 4-run E2HiL test (ran 5 Nov and failed technically: in all 4 runs the camera rendering stalled once the policy took over (step 201) and aborted; no result) |
| platform | original: the operator moves the peg but cannot turn it | new stack: rotation control + four other changes (section 5.2) | – |
| learner updates per environment step | about 0.45 | exactly 1 | 2.5–2.7 (H100) |
| latest answers | asking more buys more success; a perfect score collapsed the novices, but three things changed at once (the novice test, 24 runs, decides which) | the operator can now rescue a twisted peg; a score notices a careless operator moderately; discard against re-weight: no difference | the counterfactual score cannot be repaired; the E2HiL test has no result yet |

**Never compare runs across machines.** The learning per step differs (0.45 against 1 update per step), so every
comparison has its reference on its own machine.

**Which results are against plain HIL-SERL** (HIL-SERL = the published method: 2 critics, the operator decides when to help):

| result | against plain HIL-SERL? | outcome |
|---|---|---|
| asks 55 % (robot asks in its 55 % most uncertain steps) | **yes**, same campaign, 18 pairs | **+8.0 pp** (10 / 4 / 4, p 0.18), not yet significant; **intermediates +31 pp**; a fifth less help (41.8 against 52.5 % of the steps) |
| asks 30 % | **yes** | +1.9 pp (p 0.42) with **about half the help** (28.5 against 52.5 %, lower in all 18 pairs) |
| asks 10 % | **yes** | −9.3 pp (p 0.63) with less than a third of the help (15.9 %) |
| random requests | **yes** | −3.1 pp (p 1.00) |
| ensemble extended (8 critics, operator decides) | **yes** | −5.1 pp here (p 1.00); 82 against 84 % (p 0.30) in its own campaign: parity |
| quality replay, learned score (earlier) | **yes** | always below HIL-SERL; −13.0 pp (p 0.031) |
| teacher effect (earlier) | HIL-SERL itself | ICC 0.60 (p 0.035); 0.66 (p 0.001) in the asking-rate campaign |
| perfect grading score, more demonstrations | **no** HIL-SERL arm | reference: ensemble extended |
| everything on the second machine | **no** HIL-SERL arm at scale (one smoke run on the cylinder) | references: keep-all, each other; the speed-up compares ensemble extended across machines |
| E2HiL with the careless operator (cluster, 4 runs) | **yes** by design (E2HiL against HIL-SERL, same operators) | no result yet: the runs failed technically (rendering stall), so nothing was trained |

---

## 3. First machine: how often should the robot ask? (108 runs)

Six arms, the same 9 operators (3 per tier) and 2 seeds, the same 6 demonstrations per operator, cuboid peg, original
platform, cap 35 000 steps.

### 3.1 How asking works, in five steps

1. **How unsure is the robot?** Every step (10 per second), the 8 critics each value the action the robot is about to
   take. Their spread is **σ_Q**. Critics that have seen similar situations agree (small σ_Q); in unfamiliar ones they
   disagree (large σ_Q). σ_Q measures unfamiliarity, not danger.
2. **Is that unusual for this run?** σ_Q is turned into a z-score against its running mean and spread.
3. **Is it among the most uncertain recent steps?** "Asks r %" opens a request when the z-score is above the line that
   only r % of the last 2 000 steps exceed. "Asks 55 %": above the 45th percentile; "asks 10 %": above the 90th.
4. **Timing.** A request lasts 10 steps (1 s), then 5 steps of pause. The robot keeps moving while it asks. No request in
   the first 500 steps.
5. **The operator answers** if its slow, noisy attention notices the request in time (section 3.3).

**Why it was built this way:**
- **A rank line, not a fixed threshold.** σ_Q's size drifts as the critics learn. The first asking experiment used a
  fixed threshold (z > 0.5): it requested about 15 % of the steps (9 % help), a rate nobody chose. A rank line sets
  the rate on purpose, so the arms can be compared at known amounts of asking.
- **A 5-step pause, not 20.** With a 20-step pause the three rates collapsed onto almost the same value.
- **A random arm** asks state-blind at about the rate of asks 30 %, so it tests whether *when* the robot asks matters.
- **Ensemble extended as the main reference:** the same 8 critics, but the operator decides. Only the asking differs.
- **The robot's own next action** goes into σ_Q, because the gate must decide before anyone acts.

### 3.2 Worked example (made-up numbers, real rules)

**1 · How unsure:**

| situation | the 8 critics' values | σ_Q |
|---|---|---|
| familiar: they agree | 5.0, 5.1, 4.9, 5.0, 5.2, 4.8, 5.0, 5.0 | **0.11** |
| unfamiliar: they disagree | 5.0, 6.1, 4.2, 5.5, 3.9, 6.0, 4.6, 5.3 | **0.75** |

**2 · Unusual for this run:** σ_Q has so far averaged 0.40 with a spread of 0.20, so
z = (0.11 − 0.40) / 0.20 = **−1.4** (calm) and z = (0.75 − 0.40) / 0.20 = **+1.75** (unsure).

**3 · The line:** if the last 2 000 z-values were bell-shaped, asks 10 % / 30 % / 55 % would need z > 1.27 / 0.51 / −0.15.

**4 · The timeline** of one tricky moment (computed with the gate code). `ask` = request on, `-` = pause, `.` = nothing:

```
step         1    2    3    4    5    6    7    8    9   10   11   12   13   14   15   16   17   18   19   20
z         -1.4 -0.9 -0.5  0.0  0.3  0.7  1.1  1.6  2.0  1.8  1.5  1.2  0.9  0.6  0.4  0.2  0.1  0.0 -0.2 -0.4
asks 10 %    .    .    .    .    .    .    .  ask  ask  ask  ask  ask  ask  ask  ask  ask  ask    -    -    -
asks 30 %    .    .    .    .    .  ask  ask  ask  ask  ask  ask  ask  ask  ask  ask    -    -    -    -    -
asks 55 %    .    .    .  ask  ask  ask  ask  ask  ask  ask  ask  ask  ask    -    -    -    -    -    .    .
```

All three ask about the same moment; the lower line starts sooner and also catches milder moments.

**5 · Does the operator answer?** Its attention ẑ rises during the request (0.40, 0.64, 0.78, 0.87, 0.92, …) and falls
after it (0.60, 0.36, …). Without noise:

| tier | needs | takes over |
|---|---|---|
| expert | ẑ above 0.54 for 2 steps, then reacts in 4 | step 6, inside the request |
| intermediate | above 0.67 for 3 steps, then 6 | step 10, the request's last step |
| novice | above 0.80 for 4 steps, then 8 | would need step 14; at step 11 ẑ drops below 0.80 and the reaction is cancelled |

With noise and misses, 87.5 / 54 / 0.4 of 100 isolated requests are answered (simulation); in training 77 / 47 / 2–9.

### 3.3 The formulas

**Request gate** (code: `query_gate.py`):

$$
\sigma_Q(s_t, a^R_t) = \sqrt{\frac18 \sum_{k=1}^{8} \big(Q_k(s_t, a^R_t) - \mu_Q\big)^2}, \qquad
z_t = \frac{\sigma_Q(s_t, a^R_t) - m_t}{s_t}, \qquad
\tau_t = \operatorname{quantile}_{1-r}\big(z_{t-1999}, \dots, z_t\big)
$$

$$
\text{a request opens at step } t \text{ if } z_t > \tau_t,\ \text{no request is on, the pause is over and } t > 500;
\qquad \text{requested share} \le \frac{10}{10 + 5} = 67\,\%
$$

| symbol | meaning |
|---|---|
| $s_t$, $a^R_t$ | the state at step $t$; the action the robot (policy) is about to take |
| $Q_k$, $\mu_Q$ | critic $k$'s value estimate; the mean of the 8 |
| $\sigma_Q$ | the spread of the 8 critics |
| $m_t$, $s_t$ (in $z_t$) | running mean and standard deviation of σ_Q over every step of the run so far (three running numbers, no list) |
| $\tau_t$ | the line: the value that a share $r$ of the last 2 000 z-values exceed, recomputed every step; nothing is fitted |
| $r$ | the target share: 0.10, 0.30 or 0.55 |

**Random arm:** at each step where a request may start, it opens one with probability $p = 0.08$. On average
$(1-p)/p = 11.5$ steps pass first, then 10 on and 5 off, so it requests about $10 / (14 + 1/p) \approx 38\,\%$ of the steps.

**The operator's answer** (code: `operator_gate.py`). The input is $z = 1$ while a request is on, else 0:

$$
\hat z_t = 0.6\, \hat z_{t-1} + 0.4\, z_t + \nu_t, \qquad \nu_t \sim \mathcal N(0, \sigma_{mon}^2)
$$

It takes over once $\hat z_t > \delta_{in}$ for $m_{in}$ steps in a row and a reaction of $l_{react}$ steps has passed,
unless $\hat z$ falls below $\delta_{in}$ first (then the reaction is cancelled). A whole request is missed with
probability $p_{miss}$. It hands back when $\hat z < \delta_{out}$ for $k_{out}$ steps, or after $d_{max}$ seconds.

| tier anchor | $\delta_{in}$ threshold | $m_{in}$ steps above | $l_{react}$ reaction steps | $\sigma_{mon}$ noise | $p_{miss}$ |
|---|---|---|---|---|---|
| expert | 0.538 | 2 | 4 | 0.072 | 0.125 |
| intermediate | 0.669 | 3 | 6 | 0.126 | 0.237 |
| novice | 0.80 | 4 | 8 | 0.22 | 0.35 |

### 3.4 Results

| arm | help (% of steps) | success | expert / intermediate / novice | ICC | vs ensemble extended | vs plain HIL-SERL |
|---|---|---|---|---|---|---|
| HIL-SERL (operator decides) | 52.5 % | 79.4 % | 97.5 / 64.2 / 76.5 | 0.66 | +5.1 (9 / 8 / 1, p 1.00) | – |
| ensemble extended (operator decides) | 53.8 % | 74.3 % | 86.4 / 63.6 / 72.8 | 0.00 | – | −5.1 (p 1.00) |
| asks 10 % | 15.9 % | 70.2 % | 85.8 / 71.0 / 53.7 | 0.00 | −4.1 (9 / 7 / 2, p 0.80) | −9.3 (7 / 10 / 1, p 0.63) |
| asks 30 % | 28.5 % | 81.3 % | 100 / 87.0 / 56.8 | 0.42 | +7.0 (9 / 6 / 3, p 0.61) | +1.9 (9 / 5 / 4, p 0.42) |
| **asks 55 %** | **41.8 %** | **87.4 %** | 93.2 / **95.1** / 74.1 | **0.01** | **+13.2 (13 / 3 / 2, p 0.021)** | +8.0 (10 / 4 / 4, p 0.18) |
| random 30 % | 25.7 % | 76.3 % | 89.5 / 71.6 / 67.9 | 0.00 | +2.1 (11 / 5 / 2, p 0.21) | −3.1 (8 / 9 / 1, p 1.00) |

Help = the share of training steps the operator controlled. Success = the ruler: the frozen policy alone on 9 fixed
starting poses, best 3 checkpoints in a row (27 trials). ICC = the share of the differences between runs that comes from
which operator trained them (0 = none, 1 = all).

**What improved:**
- **More asking, more success:** 70 → 81 → 87 %, at 16 → 29 → 42 % help.
- **Asks 55 % beats the same critics with the operator deciding** by 13 pp with less help: the first significant gain
  over the operator's own judgement in the thesis.
- **Asks 30 % matches plain HIL-SERL with about half the help.**
- **Intermediates gain most:** 95 % under asks 55 %, against 64 % with HIL-SERL (+31 pp). Experts stay at 93–100 % at the two higher rates.
  Novices rise with more asking (54 → 57 → 74 %).
- **The teacher effect disappears:** ICC 0.66 with HIL-SERL, 0.01 with asks 55 %. Part of this is that novices answer few
  requests (section 7).

**Worked example of p** (asks 55 % against ensemble extended): 13 wins, 3 losses, 2 ties. Ties are dropped, leaving 16
pairs. If the arms were equal, each pair is a coin flip; a split of 3 or fewer on either side has probability
$2 \times (1 + 16 + 120 + 560) / 2^{16} = 2 \times 697 / 65\,536 = 0.021$.

**Worked example of ICC:** two operators, two seeds each. A: 90, 94; B: 60, 64. Almost all differences are between
operators: ICC near 1. A: 90, 60; B: 64, 94. The differences are within operators: ICC near 0. The formula is
$\mathrm{ICC} = \sigma^2_{op} / (\sigma^2_{op} + \sigma^2_{seed})$ (operator variance over total variance).

### 3.5 Timing against random

At the same rate, asking at high σ_Q beats random requests by **+4.9 pp** (asks 30 % against random 30 %, 10 / 5 / 3,
p 0.30). The first asking experiment pointed the same way (+14.6 pp, not significant). The direction is positive in
both, but not yet shown; more seeds are planned. Most of the gain may come from asking more, in short structured requests.

---

## 4. First machine: grading corrections with a perfect score (90 runs)

### 4.1 The setup: the original platform, no rotation control

| | first machine (asking rate, perfect score, more demonstrations) | new stack (second machine) |
|---|---|---|
| the operator can turn the peg | **no**: rescue of a twisted cuboid 13 / 10 / 7 % | yes: 100 / 100 / 70 % |
| orientation limit, twist channel | no | yes |
| stop rule | 90 % success over the last 20 unaided training episodes, plus the mini-eval | the mini-eval alone: 5 poses, 0.6, twice in a row |
| learner updates per environment step | about 0.45 | 1 |
| step cap | 35 000 (asking rate); 40 000 (perfect score, more demonstrations) | 30 000–40 000 |
| operator | always careful | sometimes careless |

The comparisons inside each campaign stay fair, because every arm had the same operator. Absolute numbers (steps,
minutes, maybe the size of the teacher effect) do not carry over to the new stack.

### 4.2 How a score enters training

Every learner batch is **half online experience** (everything the robot did, takeovers included) and **half a
demonstration buffer** (the 6 demonstrations plus takeovers). A takeover (from the operator's first step to the
hand-back) is graded once, at the end of its episode.

- **Without grading** (HIL-SERL, ensemble extended, asking): every takeover goes into the demonstration half.
- **With grading:** a takeover first has to pass the **filters**. Here the defaults were on, including the
  **outcome filter**: a takeover from a failed episode is dropped from the demonstration half. A kept takeover gets:

| use | formula | effect |
|---|---|---|
| replay priority | $p = (\epsilon + \lvert \delta \rvert + \eta \max(q, 0))^{\alpha}$ | a positively scored takeover is sampled more often |
| imitation weight | $w = \mathrm{clip}(\mathrm{sigmoid}(2q),\ 0.05,\ 1)$ | $q = 0 \to 0.5$, $q = +1 \to 0.88$, $q = -1 \to 0.12$ |
| imitation loss | $L_{actor} = L_{RL} + 0.1 \cdot \mathrm{mean}(w \cdot L_{imitate})$ | the policy also copies the kept takeovers |

$q$ = the takeover's score; $\delta$ = its TD error (how surprised the critic is); $\epsilon = 0.05$, $\eta = 1$,
$\alpha = 0.6$ (how strongly priority matters); $L_{RL}$ the usual actor loss, $L_{imitate}$ the copying loss.

**Why a perfect score:** every learned score had failed. The oracle uses the simulator's truth, so it is the upper bound
that a learned score could reach: if even it does not help, grading itself is in doubt.

### 4.3 The oracle score, with examples

$$
q_{raw} = \big(z_{task}(\text{takeover}) - z_{task}(\text{hand-back})\big) - \mathbf{1}[\text{jammed at hand-back}] + 0.5 \cdot \text{outcome},
\qquad q = \frac{q_{raw}}{\text{running mean of } \lvert q_{raw} \rvert}
$$

$z_{task}$ = the operator's trouble signal computed on the true state (for example the sideways error relative to the
5 mm clearance); outcome = +1 if the episode succeeded, −1 if not.

**The trouble signal**, from the operator's own monitor (`MonitoringSignal` in `serl_launcher/aqi/operator_gate.py`,
cuboid values of the simulation), is the largest of its channels, each capped at 1:

$$
z = \min\Big(1,\ \max\big(\tfrac{e}{c},\ \tfrac{n_{stall}}{12},\ \tfrac{(|F| - 20)^{+}}{20},\ \tfrac{t}{2T}\big)\Big)
$$

$e$ = lateral error of the peg, $c$ = 5 mm clearance; $n_{stall}$ = steps without 0.3 mm of descent (12 steps = 1.2 s);
both count only near the hole, below 12 mm. $F$ = wrist force (sensor units), $t/T$ = share of the episode used.
Higher up, only drifting beyond 12.5 mm counts, $(e - 12.5)/12.5$; a peg below the opening but off-axis has missed the
bore: $z = 1$. The first machine had no orientation channel. So $z \le 1$, and the resolved trouble is at most 1.

- **An expert** takes over 6 mm off ($e/c = 1.2$, capped at $z = 1.0$), centres the peg ($z = 0.1$), no jam, success:
  $q_{raw} = 0.9 - 0 + 0.5 = 1.4$, high priority, weight near 1.
- **A novice** takes over at 0.8, ends at 0.9 with the peg jammed, failure: $q_{raw} = -0.1 - 1 - 0.5 = -1.6$, lowest
  priority, weight 0.05. In practice the outcome filter had already dropped it.

The oracle never drops a takeover; it only ranks. The result (novices fell from 65 to 32 %) came with the outcome
filter and the imitation loss switched on for the first time, so the novice test (24 runs) separates the three.

---

## 5. Second machine: an operator who can turn the peg, and the new stack

### 5.1 Why the old operator failed

At a takeover the cuboid is on average **21 degrees twisted** (up to 32). The old operator only moved the peg; even the
expert tolerates about **8 degrees** (100 % up to 4, 50 % at 10, 0 % from 15). So it centred a twisted peg and stayed
stuck at the rim. Measured without any learning, 30 episodes each:

| tier | solo: success from a normal start, without → with rotation control | rescue: success after 60 random actions, without → with |
|---|---|---|
| expert | 97 → 100 % | **13 → 100 %** |
| intermediate | 87 → 100 % | **10 → 100 %** |
| novice | 40 → 83 % | **7 → 70 %** |

*Solo* = the operator does a whole episode from a training reset. *Rescue* = it takes over after 60 random actions, a
messed-up, twisted state like a real takeover. The cylinder barely changes (a round peg has no twist to get wrong), which
is why the problem showed only on the cuboid. **Every tier improves; the novice's rescue rises tenfold.**

### 5.2 The five changes of the new stack, and why

| change | what | why |
|---|---|---|
| rotation control | the operator also turns the peg toward the nearest orientation that fits (every 90 degrees), 30 % of the remaining error per step, and pushes down only once aligned within 0.03 rad; a twist above 0.08 rad in contact counts as a jam | without it, rescues of a twisted peg failed |
| orientation limit | tilt within ±0.1 rad, twist within ±0.4 rad, as on the real robot | keeps the simulation close to the hardware |
| twist channel | a twist raises the operator's trouble signal | so the operator notices a twisted peg |
| mini-eval stop | every 2 000 steps, 5 poses without help; stop at ≥ 0.6 twice in a row | a direct test of the policy instead of training episodes |
| fixed update ratio | exactly one learner update per environment step | the same learning per step on every machine and for every method (section 5.5) |

### 5.3 Training starts about four times sooner

Same method (ensemble extended) on both machines:

| | first machine, old setup | second machine, new stack |
|---|---|---|
| first success without help | 18 300–20 200 steps | **4 600** |
| episodes that ran out of time, first 10 000 steps | 92–93 % | 27 % |
| steps when training stopped | 30 400–33 300 | about 9 000 |

**Not attributed:** another machine, another operator and five changes at once. A ladder of 27 runs will add the changes
one at a time to find out which one does it.

### 5.4 Time per run, and why it fell less than the steps

| | first machine | second machine |
|---|---|---|
| demonstration pre-training | about 20 min | about 5 min |
| online training | 30 400–33 300 steps at 9.0–9.4 per second: 56–59 min | about 9 000 steps at 6.2–6.4 per second: 23–25 min |
| training in total | about 77 min | about 31 min |
| ruler (final test) | not measured | about 55 min (a shorter one: about 20, section 8) |

**Worked example:** 3.4 × fewer steps, but each step is 1.45 × slower, and pre-training is a fixed 5 000 updates.
Fewer steps save about 40 minutes, faster pre-training about 15, the slower steps cost about 8 back: 77 − 40 − 15 + 8
≈ 30 minutes, so 2.5 × shorter, not 3.4 ×. The "4 × sooner" is the first success; training stops later.

### 5.5 The fixed update ratio

**What:** two processes run side by side. The actor renders the two cameras, runs the policy and steps the robot; the
learner trains the networks on batches and sends new weights. Now the learner makes exactly **one update per environment
step**. If it falls behind, the actor waits between episodes.

**Why:** before, the actor stepped at 10 Hz and the learner trained as fast as its GPU allowed, so the learning per step
depended on the machine and the method:

| setting | updates per environment step |
|---|---|
| first machine | about 0.45 |
| cluster H100 | 2.5–2.7 |
| E2HiL on the H100 (its update costs twice as much) | about 1.3 |
| new stack, everywhere | 1 |

Same settings, six times more learning per step on one machine than on another, and a costlier method got less learning
for the same budget. Fixing it makes machines and methods comparable.

**Does it slow convergence?** In steps, probably not: each step now gets more learning (about 2.2 × on the first
machine). In minutes it depends on the learner. On the second machine it cost little: the actor waited 0.5–0.7 minutes
per run. On the first machine the learner makes about 5 updates per second, so a step takes about twice as long:
30 000 steps would take about 100 minutes instead of 55, and a run breaks even only if it needs about half the steps. The
ladder measures it.

---

## 6. Second machine: the sometimes-careless operator

### 6.1 How it works

Once per takeover, at its start, the operator is **careful** or **careless**, and stays so until the hand-back. With
probability 0.7 the state stays what it was last time; otherwise it is drawn anew, careless with probability 0.4. So 40 %
of takeovers are careless, and they come in spells, like a person who gets tired or distracted for a while.

A careless takeover:
1. **moves like a novice:** novice motor noise, tremor, lag, speed, pauses and recovery;
2. **pushes down too early** in half the attempts;
3. **aims about 6 mm beside the hole**, more than the 5 mm the cuboid allows.

What stays: *when* the operator steps in (its own monitor), so the start of a takeover gives nothing away; and the
demonstrations, which are always careful. Every takeover records whether it was careless; nothing in training reads that
label except the perfect filter.

**Why:** to test whether a score can find bad corrections, the bad ones must be known. The label gives that ground truth.
Spells make it realistic and keep a score from guessing by training phase alone.

**Worked example:** ten takeovers of one run could come out as careful, careful, careful, careless, careless, careless,
careless, careless, careful, careful: one careless spell of five.

### 6.2 The formulas

**The hidden state** $c_n$ of takeover $n$:

$$
c_n = \begin{cases} c_{n-1} & \text{prob. } \rho = 0.7 \\ \text{careless} & \text{prob. } (1-\rho)\,b = 0.12 \\ \text{careful} & \text{prob. } (1-\rho)(1-b) = 0.18 \end{cases}
\qquad P(\text{careless}) = b = 0.4, \qquad P(c_n = c_{n-1}) = \rho + (1-\rho)\big(b^2 + (1-b)^2\big) = 0.856
$$

Careless spells last $1/0.18 \approx 5.6$ takeovers on average, careful ones $1/0.12 \approx 8.3$.

**The motor model** (each step the operator turns its intent into a command):

$$
a_t = (1-\lambda)\,a_{t-1} + \lambda\,(u_t + \varepsilon_t + \xi_t), \qquad
\varepsilon_t \sim \mathcal N\big(0,\ (\sigma_0 + k_{sdn}\,\lVert u_t \rVert)^2\big), \qquad \lVert a_t \rVert \le v_{max}
$$

**The aim point:** careful $\mathbf b \sim \mathcal N(0, \sigma_{perc}^2 I)$ (small perception error); careless
$\mathbf b = 1.5\, c_{commit}\, \mathbf d / \lVert \mathbf d \rVert$, a fixed 6 mm offset in a random direction ($c_{commit} = 4$ mm).

| symbol | meaning | expert / novice value (careless = novice) |
|---|---|---|
| $\rho$, $b$ | how often the state is kept; the careless share | 0.7; 0.4 |
| $a_t$, $u_t$ | the command sent; the intent (from the path planner) | – |
| $\lambda$ | lag: how fast a command follows the intent | 0.64 / 0.40 |
| $\varepsilon_t$, $\sigma_0$, $k_{sdn}$ | motor noise; its base size; its growth with speed | $\sigma_0$ 0.63 / 10; $k_{sdn}$ 0.03 / 0.10 |
| $\xi_t$, $\sigma_{tr}$ | tremor (a slowly wandering jitter); its size | $\sigma_{tr}$ 1.7 / 9.0 |
| $v_{max}$ | top speed | 79.6 / 55.0 |
| $p_{early}$ | chance of pushing down too early | 0.05 / 0.18, careless 0.5 |
| $\mathbf b$, $c_{commit}$ | the aim offset; the distance at which the operator commits to pushing | – ; 4 mm |

**It matters even without learning** (rescue, rotation control on): careful against careless, expert 100 against 30 %,
intermediate 100 against 30 %, novice 60 against 27 %.

### 6.3 Do scores spot careless takeovers?

A score is one number per takeover, higher for a careful one. It is judged by the **AUROC**: the chance that a random
careful takeover scores higher than a random careless one (0.5 = coin flip, 1 = perfect; the bar fixed in advance: 0.70).
Pairs are only compared within the same run, training phase and onset time, so a score cannot win by timing.

**Worked example of AUROC:** careful takeovers score 2, 1, 0; careless ones 1.5 and −1. Of the 6 careful–careless
pairs, the careful one is higher in 4 (2 > 1.5, 2 > −1, 1 > −1, 0 > −1): AUROC = 4 / 6 = 0.67.

Confirmation run, 3 357 takeovers:

| score | AUROC | expert / intermediate / novice |
|---|---|---|
| behavioural (the one both arms used) | **0.66** | 0.71 / 0.67 / 0.52 |
| takeover length alone | 0.65 | 0.69 / 0.68 / 0.51 |
| hindsight | 0.62 | 0.66 / 0.63 / 0.49 |
| counterfactual (the critics' score) | 0.49 | 0.46 / 0.50 / 0.54 |
| smoothness (not available live; circular) | 0.76 | 0.86 / 0.85 / 0.40 |

**What it shows:** the behavioural score notices carelessness moderately, mostly through length (careless takeovers last
44 against 38 steps). It works for experts (0.71) and intermediates (0.67), not for novices (0.52, section 7). The
critics' score is at chance, which confirms why it was abandoned.

### 6.4 The score formulas

A takeover covers steps $t_0 \dots t_1$, so it lasts $T = t_1 - t_0 + 1$ steps. $a^H_t$ is the operator's action, $a^R_t$
the robot's at the same state, $\mu_Q$ the mean of the 8 critics, $z(\cdot)$ a running standardisation over the run's
earlier takeovers.

| score | formula | in words |
|---|---|---|
| behavioural | $B = z(\Delta V) - z(T) - z(F_{peak})$, with $\Delta V = \mu_Q(s_{t_1}, a^H_{t_1}) - \mu_Q(s_{t_0}, a^R_{t_0})$, $F_{peak} = \max_t F_t$ | value gained, minus length, minus peak force: a short, value-raising, gentle correction scores high |
| hindsight | $A_{hind} = \sum_{t=t_0}^{t_e-1} \gamma^{t-t_0} r_t + \gamma^{t_e-t_0} V(s_{t_e}) - V(s_{t_0})$, $t_e = t_0 + T + 10$, $V(s) = \mu_Q(s, a^R)$ | what the robot reached 10 steps after getting control back ($\gamma = 0.97$, $r_t$ the reward) |
| progress | $\Delta d = d(s_{t_e}) - d(s_{t_0})$, $d$ = depth of the tool below its start pose, same window as hindsight | how much deeper the peg got by 10 steps after the hand-back; at chance here (0.50) |
| counterfactual | $\frac1T \sum_t \big[\mu_Q(s_t, a^H_t) - \mu_Q(s_t, a^R_t)\big]$ | how much better the critics rate the operator's move than the robot's; fails because the robot is trained to maximise these same critics |
| smoothness | $-\frac1T \sum_t \lVert a^H_t - 2a^H_{t-1} + a^H_{t-2} \rVert$ | jerky commands score low; circular, because careless is novice jitter by construction |

**Worked example of $B$** (each term already standardised):
- careful: value gain $z = +1.0$, shorter than usual $z(T) = -0.5$, normal force $z = 0$: $B = 1.0 + 0.5 - 0 = 1.5$;
- careless: value gain $z = -0.5$, longer $z(T) = +1.2$, harder push $z = +0.8$: $B = -0.5 - 1.2 - 0.8 = -2.5$.

**How the arms used $B$:** *discard* drops a takeover from the demonstration half if $B$ is below the 40th percentile of
the last 200 scores (after a 5 000-step warm-up); *re-weight* keeps every takeover and replays it more often the higher
$\max(B, 0)$. No outcome filter and no imitation loss, unlike the first machine. Result: 93.2 against 90.3 % (p 0.39), no
difference. The discard arm kept novices at 93.8 % while dropping 26 % of their takeovers.

---

## 7. The synthetic novice is too weak

Several results depend on how weak the synthetic novice is. This is a property of the operator model, not proven for
real people, and it may change in the future.

| where | what the novice does |
|---|---|
| asking | answers 2–9 of 100 ten-step requests: its attention needs until step 14, the request ends at 10. Takeovers per run fall from 206 to 85; its share of the steps from 47 to 13 % |
| the old platform | rescues a twisted peg in 7 % of the tries (experts 13 %) |
| the perfect-score campaign | 97 % of its takeovers fall in failed episodes (experts 47 % in that campaign's own logs), so the outcome filter left about 7 novice takeovers per run, against about 110 for an expert |
| the careless operator | careless execution uses novice values, so a careless novice barely changes (episode success 23 against 24 %); scores cannot test novices (AUROC 0.52) |

**Consequences:** part of the vanished teacher effect under asking is that novice corrections drop out of the data;
the careless-operator test rests on experts and intermediates.

**What may change:**
- **A held request** stays on until the operator answers or a timeout expires, so a slow operator can answer. It is
  implemented, not yet run.
- **Rotation control** already lifts the novice's rescue from 7 to 70 %.
- **Calibrating the novice against human data** (detection delay and patience separately) is a future step; the first
  machine also has a milder novice variant.

---

## 8. Questions asked while preparing, with short answers

| question | answer |
|---|---|
| Why does the ruler take about 55 minutes when training takes about 30? | It scores every saved checkpoint (one per 1 000 learner steps, the first five from pre-training) on 9 poses. Early checkpoints fail every trial, and a failed trial runs to the 300-step limit: about 30 000 simulated steps per run, three times the training. |
| Can it be shorter? | Yes: skip the pre-training checkpoints and score only the newest 8. That keeps 36 % of the time (about 20 minutes) and changes none of the 57 scores. Scoring every second checkpoint would change 46 of 57, so it is not used. Implemented, off by default, to be checked on the first machine first. |
| The steps fell to about a quarter, why did training time only halve? | The quarter is the first success; training stops later (3.4 × fewer steps). Each step is 1.45 × slower, and pre-training is fixed (section 5.4). |
| What is the fixed update ratio and why was it made? | One learner update per environment step, so learning per step no longer depends on the GPU or the method (section 5.5). |
| Does it make convergence slower? | In steps probably not; in minutes little on the second machine, about twice per step on the first (section 5.5). |
| What do solo and rescue mean? | Solo: the operator does a whole episode from a normal start. Rescue: it takes over after 60 random actions, from a twisted, messed-up state (section 5.1). |
| What do validity, perfect-filter check, pilot and confirmation mean? | Four steps of the careless-operator study. Validity (6 runs): does a live score spot careless takeovers? (0.61, weak.) Perfect-filter check (9 runs): could dropping exactly the careless ones help at all? (no clear direction, 3 pairs.) Pilot (6 runs): a small first run of discard against re-weight. Confirmation (36 runs): the same at thesis scale (93 against 90 %, p 0.39). |
| How was the careless behaviour implemented? | A hidden state per takeover, kept with probability 0.7, else redrawn (careless 0.4); careless = novice movement, early push, aim 6 mm off (section 6). |
| What do the scores mean? | One number per takeover, higher = more careful; formulas and examples in sections 6.3–6.4. |
| Did the first machine's latest experiments use the old setup, without rotation control? | Yes. Its code is patches 0001–0010 plus local features; rotation control came in patch 0014 (section 4.1). |
| How does the asking rate work? | Sections 3.1–3.3, with the worked example in 3.2. |
| Is σ_Q stored for every step, or fitted to a normal distribution? | For the decision, no list: the z-score keeps three running numbers (count, mean, spread) over the whole run. The line keeps the last 2 000 scores. Nothing is fitted: the line counts. Every step's σ_Q is also written to a log file, for analysis only. |
| Does this make the threshold adaptive? | Yes, it is recomputed every step. Replayed on logged σ_Q from the second machine: in a run where σ_Q fell from 0.0147 to 0.0085, the asks-55 % line fell from 0.0131 to 0.0061. A frozen line would have put 28 % of the later steps above it instead of 55 %. |
| Does "asks 55 %" request 55 % of the steps? | No. About 55 % of the recent steps are above the line; each crossing buys 10 steps, so about 57 % are requested (replay), and the operator's answers turn that into 42 % help. |
| What did we learn from it? | A fixed line gives an accidental rate (it drifted from 19 to 36 % within a run in the replay); a rank line holds it (53–60 % in every run). A set rate makes the arms comparable. With one signal the z-score hardly matters. And a rank line never stops asking, even when the robot is confident: fine for a comparison, but a deployed system needs a floor or a falling rate. |

## 9. Likely questions from the supervisors

| question | short answer |
|---|---|
| Does asking beat plain HIL-SERL? | Not yet significantly: +8 pp (p 0.18), mostly intermediates (+31). It beats the same critics with the operator deciding (+13 pp, p 0.021), and asks 30 % matches HIL-SERL with half the help. |
| Is the gate's timing better than random? | It points that way in both asking experiments (+15 and +5 pp) without significance; more seeds are planned. |
| Is the ICC of 0 under asking real? | It is measured correctly, but partly mechanical: novices answer few short requests. The held request tests this. |
| Did the perfect score prove that grading is wrong? | No: score, outcome filter and imitation loss changed at once. The novice test (24 runs) decides which one hurt. |
| Can I compare the speed-up across machines? | Only as the size of what can be gained: same method, about 19 000 → 4 600 steps, but a different machine, operator and five settings. |
| Why is 0.66 not "valid"? | The bar fixed in advance was 0.70. |
| Why two machines, and why not the cluster? | The first ran the thesis campaigns; the second was available for a week for the new stack and the careless operator. The cluster quota is 3 GPU-hours a month; a campaign needs 80–135. |
| What runs next? | The comprehensive study on the second machine (about a week, new stack, no novice): study A, plain HIL-SERL against 4, 8 and 16 critics and asking in the 40, 55 and 70 % most uncertain steps (random control at 55 %), experts and intermediates; study B, a 20 % careless expert, the behavioural score (discard, re-weight), the simulator-truth oracle and the perfect filter against plain HIL-SERL, E2HiL and HiRIL ([comprehensive_study.md](../comprehensive_study.md)). The cluster's 4-run E2HiL test failed technically, so E2HiL runs there. On the first machine: the novice test, then the new stack. |

## 10. Glossary

**Words**

| word | meaning |
|---|---|
| HIL-SERL | the published method: reinforcement learning with demonstrations and human corrections, 2 critics, the operator decides when to help |
| critic | a network that predicts how much reward to expect from a state and an action |
| ensemble extended | HIL-SERL with 8 critics; the operator still decides when to help (the reference for asking and grading) |
| asks r % | the robot asks when its σ_Q is in the top r % of the last 2 000 steps |
| request / answered | the robot asks for 10 steps (1 s) / the operator actually takes over during it |
| takeover, hand-back | the operator takes control / gives it back |
| tier | expert, intermediate, novice: three skill levels of the synthetic operator (3 operators each) |
| cell, arm, campaign | one training run / one method in a comparison / a set of arms × operators × seeds |
| ruler | the final test: every saved checkpoint, 9 fixed starting poses, no operator; best 3 checkpoints in a row |
| demonstration half | half of every learner batch: the 6 demonstrations plus takeovers |
| outcome filter | drops a takeover from the demonstration half if its episode failed |
| imitation loss | the policy also copies kept takeovers (weight 0.1) |
| new stack | rotation control, orientation limit, twist channel, mini-eval stop, fixed update ratio |
| mini-eval | a small test during training: 5 poses without help, every 2 000 steps |
| solo, rescue | the operator alone from a normal start / taking over after 60 random actions |
| careful, careless | the hidden state of a takeover on the second machine |
| warm-up | steps before a mechanism acts: 500 for the asking gate, 5 000 for the discard filter |
| pp | percentage points |

**Symbols**

| symbol | meaning |
|---|---|
| $Q_k$, $\mu_Q$, $\sigma_Q$ | critic $k$'s value; the mean of the 8; their spread (how unsure the robot is) |
| $s_t$, $a^R_t$, $a^H_t$ | state at step $t$; the robot's action; the operator's action |
| $z_t$, $m_t$, $s_t$ | the z-score of σ_Q; its running mean and spread |
| $r$, $\tau_t$ | the target share of asking; the line (a rank among the last 2 000 steps) |
| $p$ (random arm) | probability of starting a request at a free step (0.08) |
| $\hat z_t$, $\sigma_{mon}$ | the operator's smoothed, noisy attention; its noise |
| $\delta_{in}$, $m_{in}$, $l_{react}$, $p_{miss}$ | threshold, steps above it, reaction steps, chance of missing a request |
| $\delta_{out}$, $k_{out}$, $d_{max}$ | hand-back threshold, steps below it, time cap |
| $q$, $q_{raw}$, $z_{task}$ | a takeover's score; before scaling; the operator's trouble signal |
| $\delta$, $\epsilon$, $\eta$, $\alpha$ | TD error; base priority 0.05; score weight 1; priority exponent 0.6 |
| $w$ | imitation weight of a kept takeover |
| $c_n$, $\rho$, $b$ | careful/careless state of takeover $n$; keep probability 0.7; careless share 0.4 |
| $a_t$, $u_t$, $\lambda$ | command; intent; lag |
| $\varepsilon_t$, $\sigma_0$, $k_{sdn}$, $\xi_t$, $\sigma_{tr}$, $v_{max}$ | motor noise and its sizes; tremor and its size; top speed |
| $p_{early}$, $\mathbf b$, $c_{commit}$ | early push chance; aim offset; commit distance (4 mm) |
| $t_0$, $t_1$, $T$ | first and last step of a takeover; its length |
| $B$, $\Delta V$, $F_{peak}$ | behavioural score; value gained; peak force |
| $A_{hind}$, $\gamma$, $r_t$, $V$ | hindsight score; discount 0.97; reward; the critics' value at the robot's action |
| AUROC | chance that a careful takeover scores higher than a careless one (0.5 chance, 0.70 the bar) |
| ICC | share of the differences between runs that comes from the operator |
| p | chance of a result at least this lopsided if the methods were equal (exact sign test over pairs) |
| W / L / T | wins / losses / ties over the paired runs |

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-07); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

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

<!-- RUNS:NT START -->
### Every run: Novice test: score, filters and imitation one at a time

*36 runs, 35 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Novice test: filters and score without imitation](figures/curves/NT-a.png)

*Novice test: filters and score without imitation (first machine, original platform; runs per line: keep everything 6, hard filters only 5, score as replay priority only 6). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Novice test: the arms with imitation](figures/curves/NT-b.png)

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

<!-- RUNS:Q1 START -->
### Every run: Sometimes-careless operator: validity run (ensemble extended)

*6 runs, 6 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Sometimes-careless operator: validity run, by operator skill](figures/curves/Q1.png)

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

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Sometimes-careless operator: keep everything, perfect and random filter](figures/curves/HR.png)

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

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Discard against re-weight (behavioural score), pilot](figures/curves/PIL.png)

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

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Discard against re-weight (behavioural score)](figures/curves/CONF.png)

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
