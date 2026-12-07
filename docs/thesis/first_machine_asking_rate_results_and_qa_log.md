# How often should the robot ask? The critics' disagreement σ_Q and the asking-rate campaign — results & QA log

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Asking: rate sweep:** 108 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: asks 55 % vs operator decides (fixed ensemble) (+13.2 pp, 13/3/2); asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) (+19.1 pp, 9/1/2); asks 55 % vs HIL-SERL (experts and intermediates) (+13.3 pp, 8/1/3). Driven by a single pair (shrinks or reverses without it): asks 10 % vs operator decides (fixed ensemble) (-4.1 pp, 9/7/2); asks 55 % vs HIL-SERL (+8.0 pp, 10/4/4); asks 30 % vs random, as asks 30 % (+4.9 pp, 10/5/3). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 69 of 108 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 35 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

Companion to [first_machine_synthesis.md](first_machine_full_history/first_machine_synthesis.md). This log explains **what σ_Q is, how it becomes
a request for help, how a synthetic operator answers**, and what the asking-rate campaign `active_ratematch` (thesis D3)
showed. It is written from the code, the campaign config and the report, and adds measurements made here from the
report's per-takeover table (section 6).

- Machine: the first training machine, original platform (the operator moves the peg but cannot turn it), cuboid.
- Campaign: `runs/active_ratematch`, 108 cells, finished 2026-10-21. Config `examples/campaigns/active_ratematch.yaml`.
- Report: `OneDrive/active_ratematch_report/` = `presentation_bundle/results/active_ratematch/` (`dependency.md`,
  `quality_audit/summary.md` and `segments.csv` with 37 565 takeovers, `plots/`).
- Code: `serl_launcher/aqi/uncertainty.py` (σ_Q), `query_gate.py` (the request), `operator_gate.py` (the operator's answer),
  `runtime.py` (the per-step loop).
- The machine's own log of the same campaign: [active_ratematch_results_and_qa_log.md](active_ratematch_results_and_qa_log.md).

---

## 0. Headline

- **Asking more buys more success.** The robot asking in the 10, 30 and 55 % most uncertain steps reaches 70.2, 81.3 and
  87.4 % ruler success at 15.9, 28.5 and 41.8 % operator share of the steps.
- **Asking in the 55 % most uncertain steps beats the same critics with the operator deciding:** 87.4 against 74.3 %,
  +13.2 points, 13 wins / 3 losses / 2 ties, p = 0.021, with less help (41.8 against 53.8 %).
- **Against plain HIL-SERL it is +8.0 points, not significant** (p = 0.18), with a fifth less help; almost all of the
  gain is among intermediates.
- **The teacher hardly shows when asking most:** ICC 0.01, against 0.66 for HIL-SERL (p = 0.001).
- **Why there is less help, and why the teacher disappears:** experts answer the robot more than they would step in on
  their own (63.8 against 60.5 % of the steps); novices answer little (13.4 against 46.9 %). Novices make about 85
  takeovers per run under the gate against about 936 for experts, and only 38–60 % of their takeovers answer a request.
- **The timing of σ_Q beats random requests at the same rate by 4.9 points,** not significantly (p = 0.30).

## 1. The critics' disagreement σ_Q

**What a critic is.** A critic is a network that predicts Q(s, a): how much reward to expect from state s if the robot
takes action a now and then follows its policy. HIL-SERL has 2 critics. The ensemble extension has **8** (K = 8), trained
on the same data but with different initialisations and their own learning targets (`per_member_targets`, one randomly
chosen member as target, M = 1).

**What σ_Q is.** At every step the runtime asks all 8 critics for the value of the action the robot is about to take,
a_robot, and computes

$$
\mu_Q(s, a) = \frac1K \sum_{k=1}^{K} Q_k(s, a), \qquad
\sigma_Q(s, a) = \sqrt{\frac1K \sum_{k=1}^{K} \big(Q_k(s, a) - \mu_Q(s, a)\big)^2}, \qquad K = 8
$$

(`uncertainty.py`; `runtime.observe_step` calls it with the robot's own action, also during a takeover, where a_robot is
what the policy would have done.)

**What it means.** Where the critics have seen much data they agree, and σ_Q is small. In unfamiliar states, or for
unfamiliar actions, each critic extrapolates differently, and σ_Q is large. So σ_Q measures how little the robot *knows*
about its next move (epistemic uncertainty), not how badly things are going.

**What it is not.** The validity campaign (D1) compared σ_Q with the simulator's ground truth: it does not detect a jam
(AUROC 0.51 in the contact zone). It also fades as training proceeds, because the critics converge and agree more
everywhere (finding F6). That is why the gate uses a **relative** threshold (section 2), and why the question became
"does asking at high σ_Q train a better policy?" instead of "does σ_Q detect trouble?".

## 2. From σ_Q to a request

`query_gate.py`, configured by `trigger_terms: [uncertainty]` and `trigger_combiner: max`:

1. **Normalise.** z = (σ_Q − running mean) / running standard deviation, over all steps of the run so far.
2. **Score.** With one term, the score A(s_t) is simply z.
3. **Threshold.** With `query_target_rate` r, the threshold is the (1 − r) quantile of the last 2 000 scores. So
   "asks 55 %" requests whenever the current score is above the 45th percentile of the recent scores, "asks 10 %" only
   above the 90th. The rate is set explicitly and does not depend on σ_Q's drifting scale.
4. **Hold and pause.** A request stays on for 10 steps (1 s, `query_min_on_steps`), then the gate waits 5 steps
   (`query_cooldown_steps`) before it can ask again. So at most 10 of every 15 steps can be requested (67 %).
5. **The robot keeps moving** while it asks (`query_behavior: continue`); the operator overrides the moment it steps in.

**The gate in formulas** (`query_gate.ActiveQueryGate.step`, once per control step, 10 steps per second). With the robot's
own next action $a^R_t$:

$$
z_t = \frac{\sigma_Q(s_t, a^R_t) - m_t}{s_t + \epsilon}, \qquad
A_t = \lambda_{uq}\, z_t = z_t, \qquad
\tau_t = Q_{1-r}\big(A_{t-1999}, \dots, A_t\big)
$$

- $m_t, s_t$: running (Welford) mean and standard deviation of $\sigma_Q$ over every step of the run so far, including this
  one; $z_t = 0$ for the first 10 steps.
- $A_t$: the request score. With the single term `uncertainty`, combiner `max`, $\lambda_{uq} = 1$ and no workload term, it
  is just $z_t$.
- $\tau_t$: the empirical $(1 - r)$ quantile of the last 2 000 scores, used once 10 are in; $r$ = `query_target_rate`
  (0.10, 0.30 or 0.55). Without $r$ the threshold would be the fixed $\tau_A = 0.5$.

A request **opens** at step $t$ if no request is on, the cool-down is over, $t > 500$ (the gate's warm-up: 500 steps in the simulation config
`sim_peg_insertion/config.py`, 1 000 is the code default), and
$A_t > \tau_t$. It then stays on for exactly 10 steps ($t, \dots, t+9$, `query_min_on_steps`), followed by 5 steps without a
request (`query_cooldown_steps`). About a share $r$ of all recent steps lie above $\tau_t$, because $\tau_t$ is that
quantile of the recent scores. At the steps where a request may start the chance is lower, because unsure stretches
are already covered by a request (section 3.2). A breach of the hard force or torque limit opens or extends a request whatever the score (a safety
override, reason `safety`). The 10-on, 5-off cycle caps the requested share of the steps:

$$
\text{requested share} \;\le\; \frac{10}{10 + 5} = 67\,\%
$$

**The random control** (`random-q30`) has no trigger term, so its score is always 0. It asks by a coin flip with
probability 0.08 at every step where a request may start, with the same 10-step hold and 5-step pause. That gave a
similar operator share to "asks 30 %" (25.7 against 28.5 %), so the two differ only in *when* they ask.

In formulas: $A_t \equiv 0$ never exceeds a threshold, and at every eligible step a request opens with probability
$p = 0.08$ (`random_request_rate`). The step that opens a request is its first requested step, so on average
$(1 - p)/p = 11.5$ steps pass without a request before it. One cycle is then about 11.5 waiting, 10 on and 5 off:

$$
\text{requested share} \approx \frac{10}{10 + 5 + (1 - p)/p} = \frac{10}{14 + 1/p} = \frac{10}{26.5} \approx 38\,\%, \qquad
p = \frac{1}{10/f - 14} \ \text{ for a target share } f
$$

Replaying the real gate with $p = 0.08$ on 9 logged runs gives 37.9 % (37.4–38.6 %; section 3.2). An earlier version of
this log wrote $10 / (15 + 1/p) \approx 36\,\%$, which counts the opening step twice.

The config chose $p = 0.08$ to match the roughly 34 % that asks 30 % reached in the probe.

**Why the quantile.** In the first asking experiment (D2) the gate used a fixed threshold, τ_A = 0.5 on the z-score.
Because z is normalised, it fired at a rate nobody chose (about 9 % of the steps). A 3-hour probe before this campaign
measured the rates of the quantile gate (intermediate operator, 8 000 steps):

| setting | operator share in the probe |
|---|---|
| fixed threshold τ_A = 0.5 | 3.7 % |
| asks 10 % (cool-down 5) | 14.1 % |
| asks 30 % | 33.9 % |
| asks 55 % | 43.6 % |
| the operator's own monitor | 59.6 % |

With the default cool-down of 20 steps the three rates collapsed onto one (the 10-of-30 duty cycle caps them), so the
campaign uses a cool-down of 5.

## 3. From a request to a takeover: how the synthetic operator answers

In the asking arms the operator does not watch the task itself. Its takeover gate gets z = 1 while a request is on and
0 otherwise (`operator_gate.py`), and decides as a signal detector would:

- it smooths the input with lag and adds monitoring noise (ẑ = EWMA(z) + N(0, σ_mon));
- it takes over once ẑ has stayed above its threshold δ_in for m_in steps, after a further reaction delay;
- it misses whole events with probability p_miss, and sometimes steps in for no reason (false alarms at rate ρ_fa);
- it hands back when ẑ falls below δ_out for k_out steps, or at its time cap d_max.

**The operator's answer in formulas** (`operator_gate.SyntheticInterventionGate.update`). The stimulus is $z_t = 1$ while a
request is on and $0$ otherwise; the operator sees it through a smoothed, noisy estimate

$$
\hat z_t = (1 - \lambda)\,\hat z_{t-1} + \lambda\, z_t + \nu_t, \qquad \nu_t \sim \mathcal N(0, \sigma_{mon}^2), \qquad \lambda = 0.4
$$

- **Detection:** once $\hat z_t > \delta_{in}$ for $m_{in}$ steps in a row, the event is missed with probability $p_{miss}$;
  otherwise a reaction countdown of $l_{react}$ steps starts. If $\hat z$ falls below $\delta_{in}$ before it ends, the
  countdown is **cancelled**.
- **Takeover** when the countdown reaches zero.
- **Hand-back** once $\hat z_t < \delta_{out}$ for $k_{out}$ steps in a row, or after $d_{max}$ seconds in control.
- **False alarms:** a takeover for no reason with probability $\rho_{fa}\, \Delta t / 60$ per step ($\rho_{fa}$ per minute,
  $\Delta t = 0.1$ s).

Without noise, after $n$ request steps $\hat z = 1 - 0.6^n$: 0.40, 0.64, 0.78, 0.87, 0.92, 0.95, 0.97, 0.98, 0.99, 0.99. That
is enough to see why a 10-step request suits experts and loses novices. With the tier anchors, run through the real gate
(computed here on 2026-11-04, 20 000 isolated 10-step requests per tier):

| tier anchor | $\delta_{in}$ | $m_{in}$ | $l_{react}$ | $\sigma_{mon}$ | $p_{miss}$ | takeover without noise | requests answered |
|---|---|---|---|---|---|---|---|
| expert | 0.538 | 2 | 4 | 0.072 | 0.125 | step 6 | 87.5 % |
| intermediate | 0.669 | 3 | 6 | 0.126 | 0.237 | step 10, the request's last | 54.3 % |
| novice | 0.80 | 4 | 8 | 0.22 | 0.35 | never: it would need step 14, but at step 11 $\hat z$ drops to 0.60 and the countdown is cancelled | 0.4 % |

The novice's own monitoring is slower on every count: a higher threshold, more steps above it, a longer reaction, more
noise and more misses. The campaign's operators are jittered around these anchors, and requests often come in trains, so
the logs show 77 / 47 / 2–9 % (below). The direction is the same.

Novices have more lag, more noise and slower reactions. **A 10-step request often ends before a novice's smoothed
signal crosses its threshold**, and a pending reaction is cancelled when the signal drops. On the W&B logs of the first
asking experiments the share of requests answered was about 77 % for experts, 47 % for intermediates and 2–9 % for
novices. This is a property of the synthetic operator model, and it matters for every result below.

### 3.1 A worked example, step by step

One tricky moment in a run, followed through the gate and the three kinds of operator. The σ_Q values are made up so that
the arithmetic is easy (in the logs σ_Q is about 0.005–0.03). The rules and the timelines are from running the real
`query_gate.py` and `operator_gate.py` on these numbers (computed here on 2026-11-04).

**Step 1 – How unsure is the robot?** The 8 critics value the action the robot is about to take. σ_Q is their spread.

| situation | the 8 critics' values | σ_Q |
|---|---|---|
| familiar: they agree | 5.0, 5.1, 4.9, 5.0, 5.2, 4.8, 5.0, 5.0 | **0.11** |
| unfamiliar: they disagree | 5.0, 6.1, 4.2, 5.5, 3.9, 6.0, 4.6, 5.3 | **0.75** |

**Step 2 – Is that unusual for this run?** Say σ_Q has so far averaged 0.40 in this run, with a typical spread of 0.20.

- familiar: z = (0.11 − 0.40) / 0.20 = **−1.4**, calmer than usual;
- unfamiliar: z = (0.75 − 0.40) / 0.20 = **+1.75**, much less sure than usual.

**Step 3 – Unusual enough to ask?** The gate ranks the current z among the last 2 000 steps (200 seconds):

| arm | asks when this step is more uncertain than … | the line, if the last 2 000 z were bell-shaped |
|---|---|---|
| asks 10 % | 1 800 of the last 2 000 steps | z > 1.27 |
| asks 30 % | 1 400 of them | z > 0.51 |
| asks 55 % | 900 of them | z > −0.15 |

Real σ_Q is lopsided (many calm steps, a few very unsure ones), so the real lines sit lower. In a logged run at step
2 000 they were +0.56, −0.27 and −0.70 (section 3.2).

**Step 4 – The timing rule: 10 steps on, 5 off.** The robot meets a tricky moment; z rises from −1.4 to 2.0 and falls
again. `ask` = request on, `-` = forced pause (it may not ask), `.` = no request:

```
step         1    2    3    4    5    6    7    8    9   10   11   12   13   14   15   16   17   18   19   20
z         -1.4 -0.9 -0.5  0.0  0.3  0.7  1.1  1.6  2.0  1.8  1.5  1.2  0.9  0.6  0.4  0.2  0.1  0.0 -0.2 -0.4
asks 10 %    .    .    .    .    .    .    .  ask  ask  ask  ask  ask  ask  ask  ask  ask  ask    -    -    -
asks 30 %    .    .    .    .    .  ask  ask  ask  ask  ask  ask  ask  ask  ask  ask    -    -    -    -    -
asks 55 %    .    .    .  ask  ask  ask  ask  ask  ask  ask  ask  ask  ask    -    -    -    -    -    .    .
```

- Asks 55 % crosses its line first (step 4, z 0.0 > −0.15), asks 30 % at step 6 (0.7 > 0.51), asks 10 % at step 8
  (1.6 > 1.27). All three ask about the same tricky moment; the low line simply starts sooner and also catches the
  milder moments.
- A request stays on for 10 steps (1 second) even when z drops, then 5 steps of pause.
- So at most 10 of every 15 steps can be requested: in 1 000 steps (100 seconds) at most 66 requests and 667 requested
  steps. The first 500 steps of a run never ask (the simulation's warm-up).

**Step 5 – The random arm.** No σ_Q: at every step where a request may start, a coin comes up "ask" with probability
0.08. On average 11.5 steps pass before it does; then 10 steps on and 5 off. One cycle is about 26.5 steps, 10 of them
requested: **about 38 %** of the steps, close to asks 30 %. Only *when* it asks differs.

**Step 6 – Does the operator answer?** While a request is on, the operator's input is 1. Its attention ẑ builds up
slowly (0.40, 0.64, 0.78, 0.87, 0.92, …, 0.99) and decays when the request ends (0.60, 0.36, 0.22). Each tier needs a
level, held for some steps, and then reaction time. Without noise:

| step | ẑ | expert: above 0.54 for 2 steps, reacts in 4 | intermediate: above 0.67 for 3, reacts in 6 | novice: above 0.80 for 4, reacts in 8 |
|---|---|---|---|---|
| 1 | 0.40 | – | – | – |
| 2 | 0.64 | above, 1 of 2 | – | – |
| 3 | 0.78 | 2 of 2 → **reacting** | above, 1 of 3 | – |
| 4 | 0.87 | reacting | 2 of 3 | above, 1 of 4 |
| 5 | 0.92 | reacting | 3 of 3 → **reacting** | 2 of 4 |
| 6 | 0.95 | **TAKES OVER** | reacting | 3 of 4 |
| 7 | 0.97 | | reacting | 4 of 4 → **reacting** (would take over at step 14) |
| 8–9 | 0.98–0.99 | | reacting | reacting |
| 10 | 0.99 | | **TAKES OVER**, on the request's last step | reacting |
| 11 | 0.60 | | | request over; ẑ below 0.80 → **reaction cancelled** |

With noise and the chance of missing a request (20 000 simulated requests per tier):

| tier | answers, of 100 requests | why |
|---|---|---|
| expert | **87.5** | only its 12.5 % chance of missing; 4 steps to spare |
| intermediate | **54** | 24 % misses, and one step of delay from noise is already too late |
| novice | **0.4** | always 4 steps too slow; the few cases are late takeovers just after the request ended |

In the campaign, with operators spread around these anchors, the logs show 77, 47 and 2–9 answers per 100 requests.

**Step 7 – Over a whole run (asks 55 % against the operator's own monitor, section 6).** An expert takes over 936 times
per run instead of 615 and controls 63.8 % of the steps instead of 60.5 %. A novice takes over 85 times instead of 206
and controls 13.4 % instead of 46.9 %. The "less help" of asks 55 % is the novices' missing answers.

### 3.2 What the gate keeps in memory, and how its line moves

**What is stored.**

- **For the z-score: three numbers, not a list.** A running count, mean and sum of squared deviations (Welford's method,
  `normalization.RunningZScore`) over every step since the run started. Each new σ_Q updates them and is then dropped.
  This memory never forgets: step 30 000 is still compared with an average that includes step 1.
- **For the line: the last 2 000 scores, as a list** (`deque(maxlen=2000)`), about 200 seconds of robot time. Each new
  score pushes the oldest one out. Every step goes in: during requests, pauses and takeovers too.
- **For the analysis only:** σ_Q, z, the score and the request flag of every step are written to `steps.jsonl`
  (`log_every_step`, on by default). The gate never reads that file.

**No normal distribution is fitted.** The z-score only shifts and rescales σ_Q. The line is the empirical quantile of the
2 000 stored scores (`np.quantile`): it counts, it does not assume a shape. The bell-shaped lines in section 3.1 are an
illustration only.

**The line is adaptive: it is recomputed at every step** from the last 2 000 scores. Below, the real gate replays real
σ_Q traces: 9 runs of the second machine's headroom diagnostic (inconsistent-operator suite, quality mode, 5 700–11 900
steps; `runs/inconsistent_operator/headroom_diagnostic_new/aqi_logs/*/steps.jsonl` in the 2026-10-29 export). These are
not the asking campaign's runs (its raw logs stay on the first machine), and the replay is open loop: the requests do
not change the data. It shows the mechanism, not a result.

Asks 55 %, its line translated back into σ_Q:

| run | typical σ_Q (median), steps 1 000–2 000 → 4 000–5 000 | line at step 2 000 | at 4 000 | at 6 000 |
|---|---|---|---|---|
| expert run, σ_Q falls | 0.0147 → 0.0085 | 0.0131 | 0.0061 | 0.0083 |
| novice run, σ_Q rises | 0.0060 → 0.0092 | 0.0045 | 0.0072 | 0.0088 |

A line fixed at its step-2 000 value would have gone wrong both ways. In the expert run, σ_Q above 0.0131 at steps
4 000–5 000: 28 % of the steps instead of 55 %. In the novice run, σ_Q above 0.0045: 88 %.

Requested share of the steps after the first 1 000 (the replay uses the code-default warm-up of 1 000 steps), mean over
the 9 runs (range across runs):

| rule | requested | first 2 000 steps → last 2 000 | of all recent steps above the line | chance at a step where a request may start |
|---|---|---|---|---|
| fixed line z > 0.5 (the old τ_A) | 28.8 % (19.8–36.0) | 18.6 → 36.0 % | – | 5.0 % |
| asks 10 % | 23.8 % (20.0–29.0) | 19.9 → 26.4 % | 11.5 % | 3.6 % |
| asks 30 % | 42.9 % (40.2–45.3) | 41.1 → 44.4 % | 33.4 % | 10.8 % |
| asks 55 % | 57.1 % (53.1–59.6) | 58.5 → 56.5 % | 59.3 % | 29.2 % |
| random, p = 0.08 | 37.9 % (37.4–38.6) | 35.5 → 37.7 % | – | 8.1 % |

Reading the table:

- **"Asks r %" holds what it promises:** about r of the recent steps are above the line (11.5 / 33.4 / 59.3 %).
- **The requested share is different:** 24 / 43 / 57 %. Each crossing buys 10 steps of request, even when z drops back,
  and the pause skips some crossings. A brief crossing of the 10 % line therefore costs 10 steps.
- **At a step where a request may start, the chance is lower than r** (3.6 / 10.8 / 29 %). Unsure stretches are already
  covered by a request, so the free steps are mostly calm ones.
- **The fixed line drifts:** its share doubles within a run (18.6 → 36 %) and differs between runs (20–36 %). On the
  first machine the same rule gave about 9 % in D2. The rank line keeps asks 55 % at 53–60 % in every run, early and late.

**What this taught us.**

1. **A fixed line gives an accidental rate**, set by σ_Q's shape and drift: about 9 % on the first machine, 20–36 % on
   the second machine's traces. A rank line sets the rate on purpose.
2. **A set rate makes the arms comparable** at known budgets. That is what produced the clean ladder 70 → 81 → 87 %
   success at 16 → 29 → 42 % operator share.
3. **With one signal the z-score matters little.** Within 2 000 steps the running mean and spread barely move, so ranking z
   is almost the same as ranking σ_Q: the same above/below decision at 92 % of the steps (at least 88 % in every run of
   the replay). The z-score matters when several signals are added.
4. **The label is not the help.** "Asks 55 %" means 55 % of recent steps are above the line. The 10-on, 5-off timing turns
   that into the requested share, and the operator's answers into the operator share (41.8 % on the first machine).
5. **A rank line always asks.** Even a confident robot has a "most uncertain 10 %", so the requests never fade as the
   policy improves. That is fair for a comparison, but a deployed system would need a floor (never ask below a fixed
   σ_Q) or a falling rate. It is also one reason the gated arms see fewer autonomous episodes and converge less often
   (section 5.4).
6. **The timing rules shape the rate as much as the line:** with a 20-step pause the three rates collapsed onto one
   (section 2).

## 4. Design

| arm | what decides when the operator helps |
|---|---|
| `hilserl` | plain HIL-SERL (2 critics); the operator's own monitor |
| `logged` = ensemble extended | the fixed 8-critic ensemble; the operator's own monitor |
| `active-q10` / `q30` / `q55` | the same ensemble; the robot asks in the 10 / 30 / 55 % most uncertain steps |
| `random-q30` | the same ensemble; random requests at the rate of q30 |

Same 9 operators (3 per tier, sample seed 0), 2 seeds, the same demonstrations (6 per operator) and the same ruler for
all six arms: 108 cells. Cap 35 000 environment steps (40 000 in D2). The ensemble arms start from 5 000 steps of
demonstration pre-training with learning rate 1.5e-4; HIL-SERL stays plain. The operator's corrections come from the
geometric oracle (path planner).

**How the results are measured.** A *cell* is one arm × operator × seed; each arm has 18 cells (9 operators × 2 seeds).

- **Ruler success** $SR_c$: the frozen policy's success on the 9 fixed starting poses, best mean over 3 consecutive
  checkpoints (`best_window`), resolution $1/27 \approx 3.7$ points.
- **Operator share** of a cell: $\dfrac{\text{steps the operator controlled}}{\text{all environment steps of the training}}$.
- **Paired comparison** of an arm with a reference: $d_c = SR^{arm}_c - SR^{ref}_c$ over the 18 cells with the same
  operator and seed; $W, L, T$ count $d_c > 0$, $< 0$ and $= 0$. Exact two-sided sign test over the $n = W + L$ untied pairs:

  $$
  p = \min\Big(1,\; 2 \sum_{k=0}^{\min(W, L)} \binom{n}{k}\, 0.5^{\,n}\Big)
  $$

  For example asks 55 % against ensemble extended, 13 / 3 / 2: $n = 16$, $p = 2 \cdot 697 / 65\,536 = 0.021$.
- **ICC** (how much of the spread between cells is the operator): the one-way random-effects ICC(1,1) over operator groups
  of per-seed success rates,

  $$
  \mathrm{ICC} = \frac{\sigma^2_{op}}{\sigma^2_{op} + \sigma^2_{seed}}, \qquad
  \sigma^2_{op} = \max\Big(\frac{MS_{between} - MS_{within}}{k_0},\, 0\Big), \qquad
  \sigma^2_{seed} = MS_{within}
  $$

  with the ANOVA mean squares between and within operators and $k_0$ the mean group size (2 here). 0 means the operator
  explains nothing; 1 means everything.
- **p (operator matters):** a permutation test. Shuffle the operator labels across the arm's 18 cells, recompute the
  variance of the operator means, and count how often it reaches the observed one: $p = (\#\{\text{shuffled} \ge
  \text{observed}\} + 1) / (B + 1)$.
- **CV:** the standard deviation of the 9 operator means over their mean.

## 5. Results

### 5.1 Success and human effort

| arm | operator share of the steps | ruler success | vs ensemble extended (W/L/T, p) | vs HIL-SERL (W/L/T, p) |
|---|---|---|---|---|
| HIL-SERL | 52.5 % | 79.4 % | +5.1 (9/8/1, 1.00) | – |
| ensemble extended | 53.8 % | 74.3 % | – | −5.1 (8/9/1, 1.00) |
| asks 10 % | 15.9 % | 70.2 % | −4.1 (9/7/2, 0.80) | −9.3 (7/10/1, 0.63) |
| asks 30 % | 28.5 % | 81.3 % | +7.0 (9/6/3, 0.61) | +1.9 (9/5/4, 0.42) |
| **asks 55 %** | **41.8 %** | **87.4 %** | **+13.2 (13/3/2, 0.021)** | +8.0 (10/4/4, 0.18) |
| random 30 % | 25.7 % | 76.3 % | +2.1 (11/5/2, 0.21) | −3.1 (8/9/1, 1.00) |

Paired per cell (same operator and seed), exact sign test. Asks 30 % needs less help than HIL-SERL in all 18 pairs;
asks 55 % needs less than ensemble extended in 13 of 18 (p = 0.096). Dose–response: asks 30 vs 10 % +11.1 (p = 0.057),
55 vs 30 % +6.2 (p = 1.00).

### 5.2 By tier

| arm | expert | intermediate | novice |
|---|---|---|---|
| HIL-SERL | 97.5 | 64.2 | 76.5 |
| ensemble extended | 86.4 | 63.6 | 72.8 |
| asks 10 % | 85.8 | 71.0 | 53.7 |
| asks 30 % | 100.0 | 87.0 | 56.8 |
| asks 55 % | 93.2 | 95.1 | 74.1 |
| random 30 % | 89.5 | 71.6 | 67.9 |

Asks 55 % minus HIL-SERL by tier: −4.3 / **+30.9** / −2.4 points. Asks 30 %: +2.5 / +22.8 / −19.7.

### 5.3 Does the teacher show?

| arm | ICC | p (operator matters) | spread of operator means (CV) | worst operator |
|---|---|---|---|---|
| HIL-SERL | **0.662** | **0.001** | 0.29 | int00, 27.8 % |
| ensemble extended | 0.000 | 0.61 | 0.18 | int02, 55.6 % |
| asks 10 % | 0.000 | 0.50 | 0.30 | int01, 38.9 % |
| asks 30 % | 0.421 | 0.12 | 0.28 | nov02, 37.0 % |
| asks 55 % | 0.010 | 0.38 | 0.15 | nov00, 61.1 % |
| random 30 % | 0.000 | 0.66 | 0.20 | int01, 48.1 % |

The ICC of 0.42 under asks 30 % comes mostly from one novice (nov02: 63 and 11 % on its two seeds). The ICC of a single
campaign with three operators per tier is unstable: ensemble extended had 0.84 in D2 and 0.00 here.

### 5.4 Convergence

HIL-SERL converged in 15 of 18 cells, ensemble extended 11, asks 10 / 30 / 55 % 14 / 8 / 11, random 10. The rolling-window
rule (20 autonomous episodes at ≥ 90 % plus a mini-evaluation) sees fewer autonomous episodes when the operator is asked
more, so the gated arms converge less often; the ruler scores every cell either way.

## 6. The mechanism: who answers the robot (measured here)

From the report's per-takeover table (`quality_audit/segments.csv`, 37 565 takeovers in the five arms that log them;
computed 2026-11-03). "Requested" = the takeover answered a request of the robot; the rest are the operator's spontaneous
takeovers (false alarms in the model).

| arm | tier | takeovers per run | requested | mean length (steps) | in successful episodes | end at the time cap |
|---|---|---|---|---|---|---|
| ensemble extended | expert | 615 | – | 31 | 33 % | 62 % |
| | intermediate | 350 | – | 46 | 11 % | 65 % |
| | novice | 206 | – | 65 | **3 %** | 64 % |
| asks 30 % | expert | 857 | 97 % | 19 | 55 % | 16 % |
| | intermediate | 335 | 89 % | 26 | 20 % | 19 % |
| | novice | **71** | **46 %** | 34 | 8 % | 18 % |
| asks 55 % | expert | 936 | 98 % | 24 | 45 % | 31 % |
| | intermediate | 406 | 91 % | 35 | 20 % | 36 % |
| | novice | **85** | **60 %** | 49 | 6 % | 34 % |
| random 30 % | expert | 992 | 98 % | 15 | 24 % | 5 % |
| | intermediate | 566 | 91 % | 17 | 6 % | 3 % |
| | novice | 72 | 50 % | 31 | 4 % | 8 % |

Operator share of the steps by tier (report): asks 55 % 63.8 / 48.1 / 13.4 %, ensemble extended 60.5 / 53.9 / 46.9 %,
HIL-SERL 59.5 / 55.0 / 43.0 %.

**Reading.**
- The gate does not reduce the experts' help: they take over more often (936 against 615 times per run) and, in sum,
  control more steps than with their own monitor. The "less help" of the asking arms is the novices' missing answers.
- Under the gate, takeovers are short and mostly end when the request ends; with the operator's own monitor about two
  thirds run into the time cap.
- So the near-zero ICC is partly mechanical. Novice-trained cells learn mostly from the robot's own experience and the
  novice's six demonstrations, so they look more like the others. This is one reason the thesis calls the asking result
  "largely supported", not "supported".
- **The same table matters for grading:** 97 % of a novice's takeovers under its own monitor fall in failed episodes
  (67 % for experts). A filter that drops failed-episode takeovers removes almost all novice corrections (see
  [first_machine_oracle_quality_results_and_qa_log.md](first_machine_oracle_quality_results_and_qa_log.md)).

## 7. The quality audit on these runs

`quality_audit/summary.md`: the counterfactual advantage Â is inverted in every arm (AUROC against episode success
0.06–0.16, 0.06–0.13 on takeovers released by hand-back). A score that knows only when the takeover started reaches
0.82–0.89. This replicates the earlier finding on another campaign.

## 8. What this means, and its limits

1. **Asking is the thesis's positive result.** It trades effort for success along a monotone curve, and at the high rate
   it beats the same critics with the operator deciding, with less help and no measurable teacher effect.
2. **It does not yet beat plain HIL-SERL significantly,** and its gain over HIL-SERL comes from one tier.
3. **The timing claim is open:** +4.9 points over random requests at a matched rate (10 / 5 / 3, p = 0.30); D2 pointed the
   same way (+14.6, sign test p = 1.00).
4. **Part of the independence is the operator model** (section 6), so a held request, which waits until the operator
   answers, is the next test (implemented as patch 0025, not run).
5. **Threats:** one campaign; 35 000-step cap; fewer gated cells converge; the operator could not turn the peg (second
   machine). The asking result is to be repeated on the new stack (`C_full`).
6. **It replicates:** the oracle campaign ran asks 30 % again on the same roster: 82.9 % (here 81.3 %), tiers 100 / 91 /
   57 % (here 100 / 87 / 57 %), operator share 28.4 % (here 28.5 %).

## 9. Q&A log

| question | answer |
|---|---|
| Is σ_Q a measure of danger? | No. It measures how much the 8 critics disagree about the robot's next action: unfamiliarity. D1 showed it does not detect jams. |
| Why the robot's own action, not the operator's? | The gate must decide before anyone acts, so it can only ask about what the robot would do next. |
| What does "asks 55 %" mean exactly? | A request opens when the current disagreement is above the 45th percentile of the last 2 000 steps, lasts 10 steps, then a 5-step pause. The realised operator share was 41.8 %. Worked example with numbers: section 3.1. |
| Does "asks 55 %" request 55 % of the steps? | No. About 55 % of the recent steps are above the line; the 10-on, 5-off timing turns that into the requested share (57 % in a replay on logged σ_Q; 24 % for asks 10 %, 43 % for asks 30 %), and the operator's answers into the operator share (41.8 %). Section 3.2. |
| Is σ_Q stored for every step, or fitted to a normal distribution? | For the z-score only three running numbers are kept (count, mean, sum of squared deviations) over the whole run; for the line, the last 2 000 scores. No distribution is fitted: the line is the empirical quantile of those 2 000 values. Every step's σ_Q is also written to `steps.jsonl`, for the analysis only. |
| Is the threshold adaptive? | Yes: it is recomputed every step from the last 2 000 scores, so it follows σ_Q down as the critics converge (and up when σ_Q rises). It keeps the rate fixed, so it never stops asking; a deployed system would need a floor or a falling rate. Section 3.2. |
| Why not simply a fixed threshold? | Its rate is an accident of σ_Q's shape and drift: about 4–9 % on the first machine in D2; in a replay on second-machine traces 20–36 % per run, doubling within a run. The rank line keeps asks 55 % at 53–60 % in every run. |
| Does the robot stop while asking? | No (`continue`): it keeps executing its own action until the operator takes over. |
| Why do novices answer so little? | In the model, a novice's monitoring is slow and noisy; a 10-step request often ends before its smoothed signal crosses the threshold. Real people may differ. |
| Is "less help" a saving? | Partly. Experts help more under the gate; the total falls because novices answer little. |
| Then is the ICC of 0 real? | It is measured correctly, but part of it comes from novices dropping out of the data. A held request will test this. |
| Why does HIL-SERL show a strong teacher effect here but ICC 0.00 in B2? | Single-campaign ICC is unstable with three operators per tier; here one intermediate (int00) failed badly with HIL-SERL. Compare only within a campaign. |
| Which arm goes forward? | Asks 55 %, as the asking arm of the repeat at thesis scale on the new stack. |

## 10. Artifacts and how well it is checked

| what | where | checked |
|---|---|---|
| report, tables, plots | `presentation_bundle/results/active_ratematch/` | read; numbers above copied from it |
| pairings against HIL-SERL and by tier | computed here from the report's per-cell tables | yes |
| who answers (section 6) | computed here from `quality_audit/segments.csv` | yes |
| answered share of requests (77 / 47 / 2–9 %) | W&B logs of D1 and D2 (`wandb_analysis/`) | yes, on those campaigns |
| raw logs and checkpoints of this campaign | first machine only | not here |

Report display bugs (the tables are right): the headline puts a minus sign on ICC increases, the header says 5 operators
per tier (it is 3), and `plots/frontier.png` puts HIL-SERL at 0 % help (it is 52.5 %). Fixed in patch 0013, not yet on
the first machine; use `presentation_bundle/output/_siemens/gen/r_rate.png` instead.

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
