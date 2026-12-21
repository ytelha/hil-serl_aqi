# 09 — Questions and answers, 5–10 December 2026: technicalities and implementation details

Written on 10 December 2026. It collects the answers to the questions asked between 5 and 10 December. Every answer
was checked again against the code and the run data while this file was written.

- **Numbers:** unless a section says otherwise, they come from the hex study (phase 3: hex peg, 216 runs, 12 per arm,
  20 000 environment steps each).
- **Page numbers:** in the answers they refer to the summary deck in its 66-slide version of 16 December (from page 8
  one higher than on 10 December, from the old page 38 two higher). The questions below keep the numbers they were
  asked with.
- **Code lines:** they are as of 10 December.

**Contents**
1. [How the robot chooses its actions (SAC)](#1-how-the-robot-chooses-its-actions-sac)
2. [Imitation, the critics, asking and the operator](#2-imitation-the-critics-asking-and-the-operator)
3. [Measuring success](#3-measuring-success)
4. [Convergence](#4-convergence)
5. [The intervention rate](#5-the-intervention-rate)
6. [Questions about results](#6-questions-about-results)
7. [The last campaign (phase 4)](#7-the-last-campaign-phase-4)
8. [Decisions still open](#8-decisions-still-open)

**Your questions and where they are answered**

| Date | Question | Section |
|---|---|---|
| 5 Dec | What can you tell me about the quality score so far? How does it behave without imitation? | 6.4 |
| 5 Dec | Discard, re-weight, the outcome filter and the others are tested, right? Do we know everything about the quality? | 2.2, 6.4 |
| 5 Dec | The mask at 0.7 / 0.8 and more gradient updates, against HIL-SERL and the ensemble extended | 2.3, 7.1 |
| 6 Dec | Pages 9 and 10: why "worse"? It was about the dependency | 6.3 |
| 8 Dec | Hex peg: AQI 16.7 AULC above HIL-SERL, what does it mean? Was AQI imitating? HIL-SERL did not imitate? | 6.1 |
| 8 Dec | Is it true that the operator still decides when to take over? | 2.4 |
| 8 Dec | What exactly is imitation, and how is it implemented? | 2.1 |
| 9 Dec | Page 28 (the ensemble) and page 30 (asking 15 %, fewer operator steps) | 2.3, 6.2 |
| 9 Dec | What is meant by training success without help? | 3.2 |
| 9 Dec | While training we get a measure of success: how do we evaluate this? | 3.3 |
| 9 Dec | How is "78 % success after 6 000 environment steps" calculated? | 3.4 |
| 9 Dec | UTD wherever there are gradient updates; "geometric signal" instead of "operator decides" | 2.3, 2.4 |
| 10 Dec | Page 47: does AQI imitate? Where is the score used, where does AQI imitate, re-weight or only discard? | 2.2 |
| 10 Dec | E2HiL as published vs E2HiL as mask only | 2.5 |
| 10 Dec | Page 57 (the blind spot) | 3.10 |
| 10 Dec | Goal of the last campaign; how long it runs; how training stops | 7.1, 7.3, 7.2 |
| 10 Dec | Why 10 checkpoints: because of the 10 critics? | 3.8 |
| 10 Dec | Why this style of evaluation? | 3.7 |
| 10 Dec | Did we also have a 20-episode evaluation? | 3.5 |
| 10 Dec | Where are the evaluations stored, and in which figures and tables? | 3.11 |
| 10 Dec | How are the converged runs calculated? Where does "3 of 5 twice" come from? | 4.1–4.3 |
| 10 Dec | A convergence rule of all 5 poses; convergence as zero intervention; 5/5 twice | 4.4 |
| 10 Dec | SAC takes the most likely action with a small exploration probability, so why mention it? | 1.2–1.5 |
| 10 Dec | The intervention graph everywhere; HIL-SERL should reach zero | 5 |
| 10 Dec | A realistic measure that the policy learned, and what the literature does | 4.5, 4.6 |
| 10 Dec | How is the final policy picked? How do SERL and HIL-SERL pick theirs? | 3.9, 1.6 |
| 10 Dec | Why the mean action, and who decided it? | 1.6 |
| 10 Dec | What are the sampled and the mean action; what does the policy do in training and in evaluation? Did all my runs sample in training? | 1.2, 1.3 |
| 10 Dec | Can the 5-pose test use sampled actions instead? (The campaign is already running.) | 7.4 |
| 10 Dec | Once more: sampled vs mean action, and why SERL and HIL-SERL differ | 1.2, 1.6 |
| 10 Dec | What exactly is SAC's exploration? | 1.4 |

---

## 1. How the robot chooses its actions (SAC)

### 1.1 What the policy outputs

At every control step (10 per second), the policy network sees the camera images and the robot state. For each of the
6 action dimensions (3 for moving the tool, 3 for turning it) it outputs two numbers:

- **μ (the mean):** the action it currently thinks is best;
- **σ (the spread):** how far its actions may scatter around μ.

Together they form a Gaussian bell curve. A draw from it is squashed by tanh into the range −1 to +1
(`TanhMultivariateNormalDiag` in `serl_launcher/serl_launcher/networks/actor_critic_nets.py`).

### 1.2 Mean action and sampled action

- **Mean action:** the centre of the curve, tanh(μ) (`dist.mode()`). The same situation always gives the same action.
- **Sampled action:** a random draw, tanh(μ + σ·ε) with fresh noise ε at every step (`dist.sample()`). The same
  situation gives a slightly different action each time, and σ decides how different.

As an illustration (not measured values): the policy says "move right by 3 mm".
- **Small σ:** sampled actions land at about 2–4 mm, practically the mean.
- **Large σ:** they land anywhere from far left to far right. The mean is still a good move, but what the robot
  actually does is mostly noise.

### 1.3 What the policy does in training and in evaluation

| Phase | Action | Code |
|---|---|---|
| First 200 environment steps of a run | uniformly random | `random_steps = 200` (sim task config) |
| Training, after that | **sampled**, every step | `examples/train_aqi_rlpd.py` line 1052, `argmax=False` |
| A takeover (the operator drives) | the operator's action is executed and stored | operator wrapper |
| 5-pose convergence test (inside training) | **mean** | `train_aqi_rlpd.py` line 953, `argmax=True` |
| 9-pose evaluation after training | **mean** | `examples/eval_ruler.py` line 105, `--argmax` default `True` |

- **Which runs this covers:** every run with HIL-SERL, the ensemble, asking, grading, AQI, imitation or E2HiL. All of
  them train with `examples/train_aqi_rlpd.py`, whose action code is unchanged since the first snapshot of
  24 September, on both machines.
- **Exceptions:**
  - **HiRIL** (comprehensive study) uses a TD3-style deterministic actor plus added Gaussian noise. It is noisy in
    training too, by a different mechanism.
  - **The policy oracle** (`train_aqi_rlpd.py` line 663) takes its mean action. It is the teacher, not the learner.
- **An unused loop:** the evaluation loop inherited from HIL-SERL (line 777, sampled) is still in the script. No
  campaign uses it.

### 1.4 SAC's exploration

SAC has no separate exploration step. The randomness is the policy's own spread, and SAC is rewarded for keeping some
of it. This differs from other methods:
- **DQN** uses ε-greedy: the best action, and now and then a random one.
- **TD3 and HiRIL** add fixed noise to a single deterministic action.
- **SAC** learns how much noise to use, per state and per dimension.

**The actor's objective** (`serl_launcher/serl_launcher/agents/continuous/sac.py` line 297):

```
maximise   Q(s, a) − α · log π(a | s)        a sampled from π(· | s)
```

- **The first term** asks for actions with a high predicted return.
- **The second term** is an entropy bonus: a wide curve (high entropy) is worth more.
- **The temperature α** sets the exchange rate between the two.
- **Where the bonus enters:** in this code, inherited from SERL and HIL-SERL, the bonus enters only the actor's
  objective. Textbook SAC also adds it to the critic's target (`backup_entropy: False` here, `utils/launcher.py`).

**α is tuned automatically** (`temperature_loss_fn`, a Lagrange penalty):
- **The target entropy** is −(number of action dimensions)/2 = −3 (`sac.py` line 529). Roughly, that is a spread of
  about 0.15 per dimension on the −1 to +1 scale. This is an approximation that ignores the squashing.
- **The rule:** after every update, α goes up if the policy's average entropy is below −3 (pushing the curve wider), and
  down if it is above.
- **Start value:** α = 0.01 (`temperature_init=1e-2`, `utils/launcher.py` line 115).

**The operator is a second source of new experience** in human-in-the-loop training. Takeovers put states and actions
into the data that sampling alone would rarely reach. The robot's own exploration, though, is only the sampling above.

### 1.5 Why sampled and mean actions agree without imitation and not with it

- **Without imitation:** the critics come to prefer clearly better actions, and the curve narrows by itself. α falls
  below 0.001, so sampled actions sit close to the mean and exploration fades as the robot gets good. In the
  sampled-action test (1 December), these policies scored 100 % with either action.
- **With imitation:**
  1. The imitation loss (section 2.1) makes the curve very narrow wherever the operator acted.
  2. The average entropy falls to about −7 to −9.
  3. SAC can't tell why; it only sees too little entropy and keeps raising α, more than fiftyfold, to 0.05–0.13.
  4. The only place the curve can widen is in states the operator never showed. There the sampled actions are mostly
     noise, while the mean stays good.
  5. In the sampled-action test the same checkpoints scored 88–100 % with the mean action and 10–26 % with sampled
     actions (72 of 72 runs).

This is the blind spot (section 3.10). The last campaign caps α at its start value of 0.01 to prevent it.

### 1.6 Why the evaluation uses the mean action, and what SERL and HIL-SERL do

**Who decided:** nobody did explicitly. The mean action was built into the evaluation tool when it was written in
early September (`eval_ruler.py` line 105, `--argmax` default `True`, in the snapshot of 24 September). Most likely the
choice came from Claude, not from the user. It was never set against HIL-SERL's own evaluation until 10 December.

**The reasons recorded at the time:**
- **Exact repeatability.** The evaluation reset is deterministic and so is the mean action, so one attempt per pose
  fixes the outcome. Nine attempts per checkpoint are therefore enough, and old checkpoints can be re-scored exactly
  (`examples/run_campaign.py` line 719).
- **The SAC convention.** The SAC paper evaluates with the mean of the policy.

**What the two reference codebases do:**

| | SERL (`examples/async_peg_insert_drq/async_drq_randomized.py`) | HIL-SERL (`examples/train_rlpd.py`) |
|---|---|---|
| Action in evaluation | mean (`argmax=True`) | **sampled** (`argmax=False`) |
| Which checkpoint | the step a person passes, `--eval_checkpoint_step` | the same |
| Automatic choice of the best checkpoint | none | none |
| Number of trials | `--eval_n_trajs`, default 5 | `--eval_n_trajs`, default 0 (must be set) |
| Trials reported in the paper | 100 per task | 100 per task, from randomised starts |

**Why they differ** (neither paper says; this is a reading of the code):
- **SERL** follows the SAC convention.
- **HIL-SERL's** evaluation loop is written like its training loop, which samples. It may be deliberate (test the robot
  as it behaves while collecting data) or simply left that way.
- **Why it hardly matters for them:** HIL-SERL has no imitation loss, so α falls and σ shrinks, and the two kinds of
  action nearly coincide.

**Consequence for the thesis:** without imitation the choice changes nothing. With imitation it decides the result:
measured the way HIL-SERL measures, the imitating arms would have failed. Suggested wording: "Following SAC and SERL,
the evaluation uses the mean action. HIL-SERL evaluates with sampled actions. The two agree without imitation and differ
sharply with imitation, so the imitation results are reported both ways."

---

## 2. Imitation, the critics, asking and the operator

### 2.1 Imitation: what it is and how it is implemented

Imitation is a behaviour-cloning term added to the SAC actor's loss (`sac.py` lines 330–341):

```
L_actor = mean[ α·log π(a|s) − Q̄(s,a) ]                                    normal SAC
        + λ · Σ_i w_i·m_i·( −log π(a_i^op | s_i) ) / (Σ_i w_i·m_i + 1e-6)       imitation
```

- **λ = 0.1** (`bc_loss_weight`). It is forced to 0 unless the arm grades corrections (`train_aqi_rlpd.py`), so
  HIL-SERL never imitates.
- **a_i^op** is the action the operator executed. It is clipped to ±(1 − 10⁻⁵), because the policy is tanh-squashed
  and its log-probability needs atanh.
- **log π(a^op | s)** comes from the same forward pass as the SAC term, so the gradient reaches both μ and σ.
- **Normalisation:** the sum is divided by the total weight in the batch. The term is therefore an average over the kept
  correction steps in that batch, whether there are 5 or 50 of them.

**Which steps are imitated.** A batch has 256 samples: 128 from the online buffer and 128 from the
demonstration/correction buffer (RLPD). The mask m decides which ones count:

| Data in the batch | m | Imitated? |
|---|---|---|
| The robot's own steps (online buffer) | 0 | no |
| Takeover steps in the online buffer | 0 | no; the critic still learns from them |
| Demonstrations | 0 (`demo_weight` 0) | no |
| Kept takeovers copied to the correction buffer | 1 | **yes** |
| Takeovers in the first 1 000 steps (the score's warm-up) | weight 0 | never |
| Discarded takeovers | not copied at all | never |

**The weight w:** w = clip(σ(γ·q), 0.05, 1) (`serl_launcher/serl_launcher/aqi/quality.py`). Every campaign used γ = 0,
so each kept correction gets w = 0.5, which cancels in the normalisation. **So the score acts only through which
takeovers are discarded**, never through how strongly a kept one is copied.

**What imitation is not:**
- not the warm start (pre-training on the demonstrations before training);
- not DAgger (nothing is relabelled);
- not a change to the critic, which learns from every step in every arm.

### 2.2 Which score each study used, and where AQI imitates, discards or re-weights

This is the table on page 40 of the deck; page 39 sketches the four ways a score can act on the same five example
takeovers.
- **Discarded:** not copied into the correction buffer, so never replayed from it or imitated. The critic still learns
  from it in the online buffer.
- **Label:** the hidden careless label, used by the perfect filter.
- **HIL-SERL** never discards, re-weights or imitates.

| Study | Score | Discard | Re-weight (replayed more) | Imitation (λ 0.1) | AQI in this study |
|---|---|---|---|---|---|
| Original platform: perfect-score campaign | perfect score (simulator truth) | hard filters: takeovers of failed episodes, force-limit breaches | yes, by the perfect score | yes, weighted by the perfect score | asks 30 % + all three: **AQI with imitation** |
| Original platform: novice test | perfect score or none | hard filters (2 arms) | perfect score (3 arms) | yes (3 arms) | none |
| Cuboid: comprehensive study (experts, 20 % careless) | behavioural; label; simulator truth | lowest 20 % (behavioural); careless ones (perfect filter) | one arm by the behavioural score, one by simulator truth | none | none |
| Cuboid: final study and careful control (three tiers, 40 % careless) | behavioural; label | lowest 40 % (behavioural); careless ones (perfect filter) | none | none | asks 15 % + discard lowest 40 %, **no imitation** |
| Cuboid: imitation campaign | behavioural; random; label | lowest 40 %; random 40 %; careless ones | none | every arm, each kept correction the same | none |
| Hex peg: hex study | behavioural; random; label | lowest 40 %; random 40 %; careless ones | none | the imitation arms, each kept correction the same | asks 15 % + imitate + discard lowest 40 %: **AQI with imitation** |
| Hex peg: last campaign | behavioural; random; label; outcome | lowest 40 %; random 40 %; careless ones; failed episodes | one arm (behavioural) | with and without | controlled asking + discard, with and without imitation |

**In short:**
- On the revised platform, AQI discards the lowest-scored 40 % and never re-weights.
- AQI imitates only on the original platform and on the hex peg.

### 2.3 The critics: HIL-SERL, the ensembles, UTD and the Bernoulli mask

| | HIL-SERL | "Modified" ensemble, original platform | Ensemble, revised platform (cuboid and hex) |
|---|---|---|---|
| Critics | 2 | 8 | 10 |
| Learning target | minimum of the 2 | from one randomly drawn critic (no minimum, less pessimistic) | minimum of 2 randomly drawn critics (REDQ) |
| Warm start on the demonstrations | none | 5 000 updates | 5 000 updates |
| Learning rate | standard | 1.5 × 10⁻⁴ | standard |
| Bernoulli mask | none | not checked | each critic trains on its own random 80 % of every batch (`critic_bootstrap_frac` 0.8) |

**UTD** (update-to-data ratio) is the number of critic gradient updates per environment step:

| Platform | How it is set | UTD |
|---|---|---|
| Revised platform | fixed: about 1 learner step per environment step (measured 1.00–1.06), 2 critic updates per learner step (`cta_ratio` 2) | 2 |
| Original platform | not fixed: the learner ran asynchronously at 0.44–0.66 learner steps per environment step | about 0.9–1.3 (≈ 0.9 on page 12, ≈ 1.2 on pages 28–29) |
| Ladder, first five settings | not measured | unknown, then 2 |
| UTD pilot and last campaign | fixed per arm | 2, 5, 10 or 20 |

**The mask's purpose:** if each critic sees a different 80 % of the data, their disagreement σ_Q should reflect missing
knowledge. That is what the asking gate uses. This was never checked; the last campaign tests 0.7 and no mask
(question Q8).

### 2.4 The geometric signal and the asking arms

**The geometric signal** is the operator's own trigger when nobody asks. The synthetic operator watches the peg's
geometry and takes over when a channel fires (`serl_launcher/serl_launcher/aqi/operator_gate.py`):

| Channel | Fires when |
|---|---|
| corridor | near the hole, the peg is too far sideways from the bore axis |
| off_bore | the peg is at or below the hole's height but outside the corridor (fires at once) |
| stagnation | the peg stalls for about 1.2 s |
| hover | the peg drifts above the approach height |
| orientation | the peg is tilted too far (revised platform) |
| force, time | a force limit, or the episode running long |
| false_alarm | random, at a fixed rate per minute, in every arm |

The thresholds depend on the skill level (expert, intermediate, novice).

**In every asking arm the request replaces this signal.** The operator stops watching and takes over only when the
robot asks, or when a random request comes in the control arm. Its skill then decides only whether and how fast it
answers, which is why novices answer few requests. The code also has a mode in which the operator watches as well and
can step in unasked (`synthetic_request_or`), but no campaign turned it on.

**The run logs confirm it.** Each takeover records why it started:

| Takeovers in the asking arms | Answered a request | Random false alarm |
|---|---|---|
| Hex study, experts | 98–99 % | 1–2 % |
| Hex study, intermediates | 92–95 % | 5–8 % |
| Final study, all three tiers | 89–98 % | 2–11 % |

**The asking gate:** the robot asks when its critics' disagreement σ_Q is in the top q % of its last 2 000 values (for
example "asks 15 %"), after a warm-up of 500 steps in simulation.

**The last campaign's controller** adjusts that rate so the operator drives about 25 % of the steps:
- the rule: log r += 0.005 · (0.25 − m), where m is a moving average over about 1 000 steps of "the operator drove";
- the bounds: 0.005–0.5;
- the start: 0.10 for asking, 0.05 for random requests;
- the same rule applies in both arms, so asking and random requests are compared at the same operator time.

### 2.5 E2HiL as published and E2HiL as mask only

Both are HIL-SERL with 2 critics and no warm start, plus E2HiL's mask on the actor update
(`serl_launcher/serl_launcher/agents/continuous/e2hil.py`):

1. For every state s in a batch, draw K = 8 actions from the policy, with their log-probabilities.
2. Compute g_k = Q(s, a_k) − α·log π(a_k|s), its soft advantage A_k = g_k − mean(g), and y_k = π(a_k|s)·A_k.
3. Compute c(s) = −Cov_k(log π, y), an estimate of how strongly an update at s would change the policy's entropy.
4. Only states with |c(s)| between the 5th and 90th percentile of the batch enter the actor loss.
5. The critic and temperature losses are unchanged. The mask looks only at the state; it never checks whether a takeover
   was careful or careless.

**The only difference between the two is `e2hil_q_agg`:**
- **As published:** `min`, so Q is the minimum of the two critics, as in the E2HiL paper and its code. It enters both
  the actor's objective and c(s).
- **Mask only:** `mean`, so Q is the mean, as plain HIL-SERL's actor uses.

The published version therefore changes two things at once: the mask and a more pessimistic actor. The mask-only arm
separates them.

**Results (hex study):**
- **As published vs mask only, careless operators:** +6.9 AULC points (7 pairs better, 4 worse, 1 equal; Holm p 1.00).
  One pair (expert 00, seed 1) carries much of it; without it the gap is +3.8.
- **As published vs HIL-SERL:** +0.4 with careless operators, +3.5 with careful operators (Holm p 1.00 each).

---

## 3. Measuring success

### 3.1 What counts as one success

At every step the simulator checks two things (`franka_sim/franka_sim/envs/panda_peg_insert_gym_env.py`):
- the peg tip is within 12 mm of the hole's centre line, sideways;
- the tip is more than 5 cm below the hole's opening.

If both hold, the episode ends with reward 1 (a success). If 300 steps (30 s) pass first, it is a failure. There is
nothing in between.

### 3.2 What "training success without help" means

*Asked on 9 December.*

It is the share of the robot's **training episodes** that ended with the peg inserted and **no takeover at all** during
that episode. In the code (`examples/train_aqi_rlpd.py` line 1320), an episode counts only if it succeeded and its
`intervention_count` is 0.
- **One takeover of any length disqualifies the episode.** It doesn't matter whether the geometric signal fired, the
  robot asked, a random request came, or it was a false alarm.
- **On the training curves** it is the share of the last 20 training episodes. In the hex study and the last campaign,
  "success without help" also means the share of every training episode that started in the last 6 000 steps.

Where it is used:
- the training curves, as the panel "training success without help";
- the original platform's stop rule: 18 of the last 20 (section 4.3);
- the blind spot (section 3.10): in the hex study's last 6 000 steps it is 0–3 % with imitation and 52–81 % without;
- the last campaign's question Q1: does the temperature limit bring it back?

### 3.3 Training success and evaluation success: the four measures

*Asked on 9 December: "while training we get a measure of success, how do we evaluate this?"*

There are four measures. All use the same definition of one success (section 3.1). They differ in who acts, from where
and when:

| | Training success | Training success without help | 5-pose mini-evaluation | 9-pose evaluation ("the ruler") |
|---|---|---|---|---|
| What is run | the normal training episodes | the normal training episodes | a short test; training pauses | a test of every saved checkpoint |
| Start poses | random (about ±15 mm and ±0.08 rad on the cuboid, wider on the hex peg) | random | 5 fixed | 9 fixed |
| Actions | sampled | sampled | mean | mean |
| Operator | may take over; rescued episodes count as successes | may take over; such episodes don't count | absent | absent |
| When | every episode | every episode | every 2 000 steps, inside training | after training, from the saved checkpoints |
| Code | `train_aqi_rlpd.py` line 1274 | line 1320 | line 936 | `examples/eval_ruler.py` |
| Used for | training curves | training curves; old stop rule; blind spot | convergence (section 4) | every success number, AULC and the best window |

**Why their numbers can differ so much:**
- **Training success overstates the policy.** The operator's rescues count as successes.
- **Training success without help understates it.** Two things count against it:
  - sampling noise;
  - an operator that steps in even when the robot would have recovered (section 5.2).
- **The evaluation shows the best guess alone, on a fixed test.** It can't see sampling noise, which is how the blind
  spot arises (section 3.10).

**In short:**
- The evaluation measures how good the robot's best guess is on a fixed test.
- Training success without help measures how often the robot actually manages alone while it is learning.
- Without imitation the two tell the same story. With imitation they don't.

### 3.4 How "78 % after 6 000 steps" is calculated

*Asked on 9 December, with 78 % as an example.*

The example matches a real number: HIL-SERL's training success after 6 000 environment steps in the final study's
harder campaign (3 demonstrations, 12 runs) is **77.9 %**. Recomputing it by hand from the raw episode records
(`results/second_machine/2026-11_final_study/final/F1_hard/checkpoints/hilserl_*/episodes.jsonl`) gives exactly the
plotted value. The data was checked again on 10 December.

**Step 1: each run records every training episode.** The training script appends one line per finished episode to
`episodes.jsonl`. Each line holds:
- the step at which the episode ended;
- its length;
- the number of takeovers and the steps they covered;
- the channels behind each takeover;
- success or failure.

**Step 2: for each run, look at the moment "step 6 000".** Take the **last 20 training episodes that ended at or before
step 6 000**, and count how many succeeded. That run's value is successes ÷ 20.
- **Example:** `hilserl_exp00_s0` had finished 80 episodes by step 6 000. Its last 20 ended between steps 5 575 and
  5 959, and all 20 succeeded, 15 of them without a takeover. Its value is 100 %.

**Step 3: do the same for all 12 runs and average them.**

| Run | Episodes finished by step 6 000 | Successes in the last 20 (of them without help) | Run's training success | Evaluation of the checkpoint at 6 000 |
|---|---|---|---|---|
| expert 00, seed 0 | 80 | 20 (15) | 100 % | 9/9 |
| expert 00, seed 1 | 55 | 20 (11) | 100 % | 7/9 |
| expert 01, seed 0 | 100 | 20 (13) | 100 % | 8/9 |
| expert 01, seed 1 | 39 | 18 (0) | 90 % | 0/9 |
| intermediate 00, seed 0 | 26 | 10 (0) | 50 % | 9/9 |
| intermediate 00, seed 1 | 25 | 9 (0) | 45 % | 0/9 |
| intermediate 01, seed 0 | 42 | 19 (9) | 95 % | 9/9 |
| intermediate 01, seed 1 | 38 | 19 (9) | 95 % | 9/9 |
| novice 00, seed 0 | 27 | 10 (1) | 50 % | 9/9 |
| novice 00, seed 1 | 21 | 6 (0) | 30 % | 0/9 |
| novice 01, seed 0 | 49 | 20 (16) | 100 % | 9/9 |
| novice 01, seed 1 | 32 | 16 (0) | 80 % | 6/9 |
| **Mean over the 12 runs** | | | **77.9 % (SD 26.3)** | **69.4 % (SD 43.2)** |

**As formulas.** For run r, let W_r(6000) be its last min(20, n_r) episodes that ended by step 6 000:

```
S_r(6000) = (1 / |W_r(6000)|) · Σ_{e ∈ W_r(6000)} 1[episode e succeeded]

S̄(6000)  = (1 / 12) · Σ_r S_r(6000) = 77.9 %,   SD = 26.3
```

**Details:**
- **Environment step:** one control step of the robot at 10 Hz, whether the robot or the operator is acting.
  6 000 steps are 10 minutes of interaction. The warm-start updates on the demonstrations are not environment steps.
- **Fewer than 20 episodes:** the window takes all episodes so far. No value is given before the 5th episode.
- **A run that has stopped** keeps its last value, so the average always covers the same runs. Here all 12 were still
  running at step 6 000.
- **Where the curve comes from:** `results/analysis/scripts/learning_curves.py` line 267. It draws a point every
  250 steps. The plotted numbers are in `results/analysis/outputs/curves/FH-a.csv`, in the row
  `success, HIL-SERL, 12, 6000`.

**The same moment gives three different numbers:**

| HIL-SERL, harder campaign, step 6 000 | Value |
|---|---|
| Training success (the operator's rescues count) | **77.9 %** |
| Training success without help (zero takeovers) | **30.8 %** (74 of the 240 episodes) |
| Evaluation of the newest checkpoint on the 9 fixed poses | **69.4 %** |

**Two runs show why the measure always has to be named:**
- **expert 01, seed 1:** 90 % training success, but none of those 18 successes was without help, and 0/9 in the
  evaluation. The operator carried it.
- **intermediate 00, seed 0:** only 50 % training success, but 9/9 in the evaluation. Its mean action already worked,
  while its sampled actions still failed often.

**How to state it in the thesis or on a slide:** "After 6 000 environment steps, HIL-SERL succeeded in 78 % of its
training episodes (mean of 12 runs, SD 26 %; share of the last 20 episodes of each run, rescues by the operator
included)."

**Caveats that go with it:**
- **The spread is large.** The standard error is 26.3 / √12 ≈ 7.6 points, so the 95 % interval is roughly 61–95 %.
- **The 20-episode window covers different stretches of time in different runs.**
  - A fast run's last 20 episodes took about 400 steps (5 575–5 959).
  - A slow run had only 21 episodes by step 6 000, so its window covers almost its whole training.

### 3.5 Is there a 20-episode evaluation?

*Asked on 10 December.*

**Partly.** A 20-episode window exists, but it is a window over **training** episodes, not a separate evaluation of the
policy alone. It is used in two places:

1. **The training curves (current):**
   - training success, with and without help: the share of the last 20 training episodes that succeeded;
   - the intervention rate: the operator's share of the steps, averaged over the last 20 episodes;
   - the episode time: the average length of the last 20 episodes.

   This is the style of HIL-SERL's own learning-curve figure. Panel (b) on page 59 is one of these curves.
2. **The old stop rule** of the original platform (September–October, first machine):
   - **the rule:** at least 90 % of the last 20 training episodes succeeded without help, confirmed by the 5-pose test;
   - **replaced:** from late October by "the 5-pose test passes twice in a row" (section 4.3).

**The tests of the policy alone have never used 20 episodes.** There are only two:
- the 9-pose evaluation of every checkpoint after training;
- the 5-pose mini-evaluation inside training.

The last campaign's success without help uses yet another window: every training episode that started in the last
6 000 steps. Episodes last at most 300 steps, so that is at least 20 episodes, and usually many more.

### 3.6 The evaluation ("the ruler")

1. Every saved checkpoint is loaded (`examples/eval_ruler.py`).
2. It runs alone (no operator), with its mean action, from a fixed set of 9 start poses, at most 300 steps each:

   | Platform | The 9 poses |
   |---|---|
   | Cuboid | −16 to +16 mm sideways in 4 mm steps, no rotation |
   | Hex peg | −24 to +24 mm in 6 mm steps, no rotation |

3. The checkpoint's score is its successes out of 9.

**Checkpoints are saved every 2 000 environment steps.** Each run's `cell.json` names them by learner step, for example
6 999 = 5 000 warm-start updates + about 2 000. The file `env_checkpoints.jsonl` maps learner steps to environment
steps.

**The numbers on the slides come from these scores:**

| Number | Which checkpoints | Used in |
|---|---|---|
| **Best window** | mean of the 3 consecutive checkpoints with the highest score (27 attempts) | original platform and cuboid studies |
| **Success at the end** | mean of the last 3 checkpoints | fixed-budget studies (hex study, UTD pilot, last campaign) |
| **AULC** | mean over all 10 checkpoints | fixed-budget studies; the main measure there |
| "Success after 4 000 steps" | the newest checkpoint at that point | some cuboid slides |

**Precision:**
- Each run gets 90 evaluation attempts (9 poses × 10 checkpoints).
- One checkpoint alone is coarse: about ±15 points around 50 %. So results use the mean over several checkpoints,
  with runs paired by operator and seed.

### 3.7 Why this style of evaluation

1. **The policy alone, without the operator.** In training the operator rescues episodes, so training success mixes the
   robot's skill with the operator's.
2. **Fixed start poses.** Every checkpoint and every arm meets the same starts. A difference between paired arms
   therefore can't come from one getting easier starts.
3. **The mean action.** It is repeatable, so one attempt per pose is enough (section 1.6).
4. **Scored after training, from saved checkpoints.** Scoring doesn't slow or disturb training, and checkpoints can be
   re-scored later. The sampled-action test did exactly that.
5. **Counted in environment steps and summarised as AULC.** In human-in-the-loop learning the cost is robot and
   operator time, so arms are compared after equal interaction. AULC rewards learning fast as well as learning well.
   That matters because on the cuboid every arm ended at the ceiling (89–99 %).

**Limits, and what covers them:**
- **It hides how the robot acts in training** (the blind spot). Since the hex study, success without help is reported
  next to it, and the last campaign also scores sampled actions.
- **It only tests sideways offsets at zero rotation.** The sampled-action test also ran from training's own starts,
  and they were not harder.
- **It says nothing about operator effort.** Operator steps are a separate measure.

### 3.8 Why 10 checkpoints (not because of the 10 critics)

The two tens are a coincidence:
- **10 checkpoints** = a budget of 20 000 environment steps with a checkpoint every 2 000 steps. HIL-SERL, with its
  2 critics, has the same 10 checkpoints.
- **10 critics** come from REDQ, which the ensemble follows: 10 critics, with each target the minimum of 2 drawn at
  random.

A 30 000-step budget would give 15 checkpoints with the same 10 critics.

### 3.9 How the final policy is picked

**There is no single final policy per run.** Every checkpoint is scored, and the headline number summarises those
scores:
- **Original platform and cuboid studies:** the best window. It is chosen after seeing the scores, so it is
  optimistic.
- **Fixed-budget studies:** success at the end and AULC, which involve no choice.

**Why the best window exists** (September, engineering log iteration 3.2):
- **The problem:** policies swung between success and failure, and competence showed up as isolated spikes at single
  checkpoints. Scoring the last checkpoints gave 0 % for an expert run whose policy had reached 56 % at two earlier
  checkpoints.
- **What was tried, in order:**
  1. the last checkpoint;
  2. the actor weights at the moment of convergence;
  3. the single best checkpoint (too optimistic);
  4. the best window of 3, which requires the success to last. This one was kept.

**How much it inflates (hex study, 216 runs):**
- **Overall:** best window 99.3 % against 98.1 % for the last three checkpoints. It is higher in 27 runs and never
  lower.
- **Largest gaps:**

  | Arm | Best window | Last three |
  |---|---|---|
  | AQI, careless operators | 99.7 | 95.1 |
  | Keep everything, careful operators | 100 | 95.1 |
  | E2HiL, careful operators | 100 | 97.2 |

**SERL and HIL-SERL** choose by hand: a person passes `--eval_checkpoint_step`, and neither paper says which
checkpoint it was (section 1.6).

**Recommendation for the thesis:**
- Make success at the end and AULC the main numbers.
- Report the best window as secondary, noting that it was chosen after seeing the scores.
- For the cuboid studies, the last checkpoint's score can be recomputed from the stored per-checkpoint scores, without
  new runs. There, the last checkpoint is the one at the convergence stop.

### 3.10 The blind spot (page 59)

**In the evaluation**, the imitating policies on the hex peg score 93–99 %. **In training** they almost never finish
alone:

| | With imitation | Without imitation |
|---|---|---|
| Training success without help, last 6 000 steps | 0–3 % | 52–81 % |
| Steps per insertion | 20–39 | 9–11 |

**What the 108 imitation runs show** (careless and careful operators together):
- **α passes 0.05** between 8 000 and 12 000 steps in 107 of the 108 runs.
- **The two measures move apart:** in 104 of 108 runs, success without help falls by 18.7 points on average while the
  evaluation rises by 6.8.
- **The operator keeps stepping in:** after 10 000 steps there are takeovers in 89–98 % of episodes, and 11–37 % of
  episodes time out.

**The mechanism** is section 1.5.

**Its limits:**
- **It is an association.** Within the imitation runs, the final α and the final success without help are not
  correlated (rank −0.06).
- **The direct test** is the last campaign's cap on α.

**Why it matters:** every comparison that rests only on the evaluation favours imitation. That includes graded
imitation and AQI with imitation on the hex peg.

### 3.11 Where the results are stored, and where they appear

**Per run** (for example `results/second_machine/2026-11_phase3/X1_careless/`):

| File | Holds |
|---|---|
| `eval_runs/<run>/cell.json` | the 9-pose score of every checkpoint (`sr_per_checkpoint`) and the summaries |
| `eval_runs/<run>/trials.jsonl` | every evaluation attempt: pose, success, steps |
| `checkpoints/<run>/episodes.jsonl` | every training episode: end step, length, takeovers and their channels, success |
| `checkpoints/<run>/convergence_evals.jsonl` | every 5-pose test: step, score, passes in a row |
| `checkpoints/<run>/WOULD_STOP.json` | the would-be stop (fixed-budget studies) |
| `checkpoints/<run>/env_checkpoints.jsonl` | learner step ↔ environment step of each checkpoint |
| `checkpoints/<run>/learner_metrics.jsonl` | the learner's losses, the temperature α, the update ratio |
| `aqi_logs/<run>_actor/` | the gate's and the operator's logs (`segments.jsonl`, `gate_state.json`) |

**How they are summarised:**
- `results/analysis/scripts/run_tables.py` makes the per-run tables in every results document and the steps to
  convergence.
- `results/analysis/scripts/learning_curves.py` draws the curves. The plotted numbers are in
  `results/analysis/outputs/curves/*.csv`.
- `docs/thesis/data_inventory.md` maps every dataset to its folder, its slide and its script (§ 5b for the summary
  deck).

**In the thesis (chapter 6):**

| Figures and tables | What they show |
|---|---|
| Figs. 6.1 and 6.4 | evaluation success |
| Fig. 6.2 | training measures only (no evaluation panel) |
| Figs. 6.3 and 6.5–6.9 | evaluation success plus intervention rate, with converged runs or episode time as the third panel (Figs. 6.7 and 6.8 have training success without help as the second panel) |
| Fig. 6.10 | the blind spot |
| Success columns of tables 6.1–6.3, 6.5, 6.6, 6.10, 6.12 and 6.14 | evaluation numbers |
| Table 6.4 (the ladder) | which stop rule each setting used |
| Table 6.15 | the hex study's training after 10 000 steps |

---

## 4. Convergence

### 4.1 The current rule

**The 5-pose test** (the "mini-evaluation"):
- **When:** every 2 000 environment steps, at the end of an episode, from step 3 000 on, once the robot has succeeded
  alone at least once.
- **How:** the current policy gets one attempt from each of 5 fixed poses, alone, with its mean action.
  - Cuboid poses: −16, −8, 0, +8 and +16 mm.
  - Hex poses: −24, −12, 0, +12 and +24 mm.
- **Where it is written:** `convergence_evals.jsonl`.

**The rule:**
- A run converges when the test passes (at least 3 of 5) at two checks in a row.
- Its convergence step is the step of the second pass.

**What the rule does depends on the study:**
- **Cuboid studies, up to the final study and the careful control:** the run stopped there.
- **Hex study, UTD pilot and last campaign:** the run trains its full 20 000 steps (`converge_mode: observe`), and the
  step is only recorded in `WOULD_STOP.json`.

### 4.2 How the "converged runs" panel is computed

At each step t, the panel shows the share of an arm's runs whose convergence step is at or before t:
- **Shape:** a staircase, rising by 1/12 when one of 12 runs converges.
- **Runs that never converge** never count, so the line ends below 100 %.
- **Runs that diverged** are left out.

**How to read it:**
- **Compare arms only within one graph.** The rule and the budget differ between studies.
- **It is coarse:** checks are every 2 000 steps, so differences under 1 000 steps count as ties.
- **It is a low bar:** 3 of 5 with the mean action.
- **It was added on 1 December**, after the results were known, so it is descriptive.

**A stricter cross-check** in the results documents: the first time the 9-pose evaluation reaches at least 8 of 9
twice in a row.

### 4.3 Where the rule came from

It grew out of three practical problems. Its numbers were judgement calls, never derived, tuned or validated
beforehand:

| When | Change | Why |
|---|---|---|
| September (start) | **Rolling rule:** at least 90 % of the last 20 training episodes succeed without help | the first stop rule |
| 5 September (engineering log, iteration 2.2) | **Gate added:** the 5-pose test (threshold 0.6, i.e. 3 of 5) must also pass | runs "converged" on easy random starts while failing the fixed ruler |
| 6 September (iteration 3.2) | competence found to come in single-checkpoint spikes | this later motivated "twice in a row" |
| 24 October (ladder step L4, patch 0015, commit `9d735c6`) | **`converge_mode eval`:** the 5-pose test alone decides, and must pass twice in a row | the rolling rule counted untouched training episodes, which depend on how readily the operator steps in and on sampling; one pass could be luck |
| Hex study onwards | the rule only records (fixed budget) | its problems, below |

**The 2 000-step interval:** no derivation is recorded. It is a trade-off between how finely convergence is located
and how many extra evaluation attempts it costs.

**Problems that led to demoting it:**
- **A lower bar stops earlier by itself.** Steps at the stop fell from about 30 000 to about 9 600 when the rule
  changed.
- **Ladder step L4:** an intermediate passed twice but scored only 30 % in the evaluation.
- **Hex pilots (23 November):** runs stopped after lucky passes at evaluation scores of 0.33–0.52.
- **It uses the mean action**, so it can't see the blind spot.

### 4.4 Alternatives, recomputed on the hex study

The hex study recorded every 5-pose test until the end of each run, so other rules can be recomputed from those logs.
The script reproduces the recorded would-be stop in 216 of 216 runs.

**Rule "5/5 twice"** (all 5 poses solved alone, at two checks in a row):
- **Not a harder test for most runs:** 84 % of all 5-pose tests were already 5/5.
- **How many converge:** 207 of 216 runs, against 214 now. The 7 runs that never reach it are all intermediates in
  imitating arms.
- **When:** at the same step as now in 129 runs; on average 1 250 steps later (median 0, at most 10 716).

| | ≥ 3/5 twice (now) | 5/5 twice |
|---|---|---|
| 9-pose evaluation at the next checkpoint | 97 % on average; below 6/9 in 5 runs | 99 %; below 6/9 in 1 run |
| The 5-pose test later fell below its own bar | 5 runs | 33 runs |

Paired contrasts of the convergence step: pairs converging sooner / later / tie (ties are differences under 1 000
steps), with the sign-test p. They were defined after the results, with no correction for multiple tests, so they are
descriptive.

| Contrast | ≥ 3/5 twice | 5/5 twice |
|---|---|---|
| Discard vs imitate all, careless | 3/5/4, p 0.73 | 5/3/4, p 0.73 |
| Discard vs random discard, careless | 7/1/4, p 0.070 | 8/1/3, p 0.039 |
| Asks 15 % vs keep everything, careless | 1/7/4, p 0.070 | 2/7/3, p 0.18 |
| Asks 15 % vs random requests, careless | 8/1/3, p 0.039 | 8/1/3, p 0.039 |
| AQI vs HIL-SERL, careless | 7/3/2, p 0.34 | 6/4/2, p 0.75 |
| Keep everything vs HIL-SERL, careless | 6/2/4, p 0.29 | 7/1/4, p 0.070 |
| Imitate all vs keep everything, careless | 7/1/4, p 0.070 | **4/6/2, p 0.75** |
| E2HiL vs HIL-SERL, careless | 3/5/4, p 0.73 | 5/4/3, p 1.00 |
| AQI vs HIL-SERL, careful | 11/0/1, p 0.001 | 9/1/2, p 0.021 |
| Keep everything vs HIL-SERL, careful | 9/0/3, p 0.004 | 9/1/2, p 0.021 |
| Imitate all vs keep everything, careful | 6/2/4, p 0.29 | 7/4/1, p 0.55 |

**What changes:** most directions hold. The one real change is that imitation's apparent speed advantage disappears.

**What 5/5 twice still can't see:** the imitating arms still converge early, at a median of 5 300–9 500 steps (now:
5 100–7 400), although they almost never succeed alone in training. The test uses the mean action and no operator.

**Rule "zero intervention in training"** (the last 20 training episodes all succeed without any takeover; 18 of 20 as a
looser version):

| Arm (careless operators unless noted) | ≥ 3/5 twice | 18 of 20 | 20 of 20 |
|---|---|---|---|
| Keep everything | 12/12 | 12/12 | 7/12 |
| HIL-SERL | 12/12 | 9/12 | 5/12 |
| E2HiL | 12/12 | 7/12 | 5/12 |
| Asks 15 % | 12/12 | 6/12 | 4/12 |
| Random requests 15 % | 12/12 | 8/12 | 1/12 |
| Every imitating arm (careless or careful) | 11–12/12 | 0/12 | 0/12 |
| HIL-SERL, careful | 12/12 | 9/12 | 6/12 |
| Keep everything, careful | 12/12 | 10/12 | 8/12 |

- **What it catches:** the blind spot. No imitating run ever converges under it.
- **What it penalises unfairly:**
  - Asking and random requests count as interventions, so those arms are penalised by design.
  - The synthetic operator steps in even when the policy would recover (section 5.2), so even good runs rarely reach
    20 of 20.
- **Where it can be computed:**
  - Hex study, UTD pilot and last campaign: from the logs, without new runs.
  - Cuboid studies: only partly, because runs stopped at the old rule.

### 4.5 What the literature does

No paper in this line of work uses "zero interventions" as the test of whether a policy has learned. They test the
policy alone, and report the human's share separately:

| Paper | Whether the policy learned | The human's share |
|---|---|---|
| HIL-SERL | 100 evaluation trials from randomised starts; success rate and cycle time; training continues "until the policy converges", with no formal rule | intervention rate (intervened steps ÷ episode steps, averaged over 20 episodes), which should trend toward zero and reached 0 % |
| SERL | 100 trials per task; reports the training time to reach full success | — |
| SAC | one evaluation rollout every 1 000 steps with the mean action, 5 seeds | — |
| RLPD | 10 seeds, 100 trials per evaluation | — |
| HG-DAgger | the policy alone: road-departure and collision rates | separate |
| ThriftyDAgger | the policy alone | human burden (context switches) as its own quantity |
| Agarwal et al. 2021 | interquartile mean and bootstrap confidence intervals over runs | — |
| Taylor & Stone 2009 | time to a threshold and area under the curve | — (from memory, not re-checked) |

### 4.6 Recommendation

1. **What it learned:** the 9-pose evaluation, alone, with the mean action. For imitating policies, add the sampled
   action, because that is where they fail.
2. **When it learned:** the first checkpoint where the policy alone reaches at least 8 of 9 (or 9 of 9) **and stays
   there for the rest of the budget**. It doesn't depend on the operator, one lucky pass isn't enough, and it uses the
   same measure as AULC.
3. **Reliance on the human:** report the intervention rate as HIL-SERL does, label it operator effort, and explain
   why it stays above zero.
   - **A possible extension** (new code; last campaign or later only): at each takeover, save the state, let the
     policy continue alone, and record whether it would have failed. This gives the share of necessary takeovers,
     which should fall to zero once the policy has learned.

Measures 1 and 2 can be recomputed for every fixed-budget study from the stored files.

---

## 5. The intervention rate

### 5.1 Definition

The intervention rate is the operator's share of the steps in an episode, averaged over the last 20 training episodes,
as in HIL-SERL. Every learning-curve page of the summary deck should show it next to evaluation success (section 8).

### 5.2 Why HIL-SERL never reaches zero here

HIL-SERL ends at 6–25 % in every study:
- about 13 % in the final study;
- about 14 % in the hex study with careless operators;
- about 7 % in the UTD pilot.

**Hex study, HIL-SERL, last 6 000 steps:**

| | Careless operators | Careful operators |
|---|---|---|
| Episodes with a takeover | 19.8 % | 16.8 % |
| Episodes that succeed alone | 80.2 % | 83.1 % |
| Intervention rate | 11.2 % | 9.4 % |

**Why the takeovers happened** (both operator types): off-bore 40–46 %, corridor 35–43 %, hover 12–15 %, false alarms
3–5 %. 99–100 % of takeover episodes still succeed, and the median episode lasts 10 steps.

**The policy itself doesn't need these takeovers.** In the sampled-action test, HIL-SERL's final policy alone, with
sampled actions, solved 100 % of the training starts. The operator steps in on deviations the robot would have
recovered from. Its trigger is a fixed geometric threshold, and unlike the human in the HIL-SERL paper it never learns
to trust the robot. So here the intervention rate measures the operator's caution as much as the policy.

---

## 6. Questions about results

### 6.1 Hex peg: "AQI 16.7 AULC above HIL-SERL, but discarding gains 9.6 without asking and only 0.4 with it"

All four arms below imitate and have careless operators (12 runs each). AULC is the mean evaluation success over the
10 checkpoints.

| | Geometric signal (the operator's own trigger) | Robot asks (15 %) |
|---|---|---|
| Keep all corrections | 82.7 | 88.2 |
| Discard the lowest-scored 40 % | 92.3 | 88.6 (= AQI) |
| **Gain from discarding** | **+9.6** | **+0.4** |

**HIL-SERL:**
- It reaches 71.9, so AQI is 16.7 points higher (Holm p 0.013).
- It does not imitate (`bc_loss_weight: 0.0`). It learns from takeovers only through the critic (they make up half of
  every batch), never by copying them.

**Comparisons within the table:**
- **The two discarding gains differ significantly:** 9.6 against 0.4, Holm p 0.048. Why asking cancels the gain was
  not tested. Two likely reasons:
  - with asking there was less to recover;
  - the score picked careless corrections less well for intermediates (50 % of what it dropped, against 66 % for
    experts).
- **The best arm is grading without asking (92.3).** AQI is 3.7 points below it, which is not significant. AQI used
  1 841 fewer operator steps.

**AQI on the hex peg imitates; on the cuboid it doesn't.** So the +16.7 compares an imitating learner with a
non-imitating one:
- **The gain built up one part at a time from HIL-SERL:** ensemble +6.7, imitation +4.1, discarding +9.6, asking −3.7.
- **It holds only in the evaluation:** AQI with imitation succeeds alone in training in 0–3 % of episodes; HIL-SERL in
  52–81 %.

The like-for-like comparison, AQI without imitation against HIL-SERL, is in the last campaign (Q6).

### 6.2 Final study: did asking 15 % really need fewer operator steps?

Yes. Recounted over all 24 operator–seed pairs:

| | Asks 15 % | Geometric signal (ensemble) |
|---|---|---|
| Operator steps, median | 2 432 | 3 002 (−19 %) |
| Operator steps, mean | 2 446 | 3 188 (−23 %) |
| Pairs with fewer operator steps | 18 of 24 | sign test p 0.023, Wilcoxon p 0.002 |

**Qualifications:**
- In 6 of 24 pairs, asking needed more operator steps.
- **By campaign,** the saving is clear only with 3 demonstrations (10 of 12 pairs, p 0.039). With 6 demonstrations it
  is 8 of 12, which is not significant.
- **The share falls more than the steps.** Asking runs trained about 2 500 steps longer, so the operator's share fell
  from 43 to 25 %, but the operator steps fell by about a fifth.

### 6.3 The dependency pages (9 and 10)

- **Verdict labels:** "better / worse" only make sense when a method is compared with its baseline. These pages
  measure whether HIL-SERL's result depends on who trains it, so they carry a neutral finding tag (DEPENDENT,
  PARTLY, …).
- **How strong the dependency is:** on the original platform it was significant in 3 of 5 configurations. It was not
  significant with 5 seeds (p 0.10) and vanished with pre-training on the demonstrations.
- **What the policy-oracle campaign (ICC 0.99) changed:** only the demonstrations came from the policy oracle. Every
  takeover came from the geometric oracle. That campaign also drew different operators and could stop earlier, so why
  its dependency is wider is not known.

### 6.4 The quality score: what is known

**The behavioural score:**
- **Formula:** B = z(ΔV) − z(T) − z(F_peak). A short, gentle takeover after which the critics rate the situation higher
  scores well. Each term is z-scored against the run's earlier takeovers.
- **What it never does:** compare the operator's move with the robot's.

**How well it recognises careless takeovers** (AUROC within a run):

| How takeovers start | Cuboid | Hex peg |
|---|---|---|
| Geometric signal, no imitation | 0.66–0.76 | 0.64 |
| The robot asks, no imitation | 0.62–0.66 | 0.52 |
| Random requests, no imitation | 0.57–0.60 | 0.52 |
| The learner imitates | 0.76–0.83 | 0.81–0.85 |

- **Much of its signal is takeover length.** The operator model makes careless takeovers longer by design.
- **Why imitation makes it better** was never tested.

**How each use of the score worked out:**

| Use | Without imitation | With imitation |
|---|---|---|
| Discard (behavioural) | equal to keeping everything, every time | cuboid +13 points after 8 000 steps; hex AULC +9.6 vs imitate all, +14.1 vs random discard (Holm p 0.029 each); matches the perfect filter (92.3 vs 90.6) |
| Re-weight (behavioural) | no different from discarding (p 0.45); both at the ceiling | never tested |
| Outcome filter | never a clean test; drops 94–98 % of a novice's takeovers | never a clean test |
| Perfect filter | no gain | equal to the behavioural discard |
| Random discard | — | gains nothing, so it matters which takeovers are dropped |

**What is not shown:**
- **That the gain is specific to careless corrections.** On the hex peg, discarding also gains 2.9 points with a
  careful operator, and the difference between the two gains is not significant (p 0.19).
- **That grading helps once the robot asks.** It adds nothing there (interaction −9.3), even though the score reaches
  0.85 in that arm (section 6.1).
- **That it works with real people.** All results use synthetic operators, whose careless takeovers are longer partly
  by how the model defines them.
- **Novices, and other settings.** A novice's careless state is almost its normal state, and only one discard share
  (40 %) and one warm-up were tested.
- **That the hex gain holds once α is limited.** It was measured with the mean action on policies that fail alone in
  training (section 3.10). The last campaign tests it again (Q2).

**Other scores, for comparison:**
- **The critics' comparison** (operator action against the robot's) sits at chance, AUROC 0.42–0.48.
- **Jerk** separates even better, at 0.85–0.89. This is circular, because the simulated careless operator is defined
  partly by jerky motion.
- **Of what the behavioural score drops on the hex peg,** 68 % is careless, against a base rate of 38 %.

**Why the score never helped without imitation on the cuboid:** careless corrections cost nothing there, so there was
nothing to win back. On the hex peg, carelessness costs keep everything 6.9 AULC points without imitation (10 of 12
pairs, p 0.003). The last campaign's Q5 tests whether grading wins that back.

---

## 7. The last campaign (phase 4)

### 7.1 Its goals

It runs on the hex peg with the hex study's operators, demonstrations and evaluation, so every run pairs with its
hex-study counterpart. Spec: `docs/extension_phase4.md`.

| Question | Asks |
|---|---|
| Q1 | Does the temperature limit (α at most 0.01) keep an imitating policy reliable when it acts alone in training? |
| Q2 | Does grading still help imitation once α is limited? |
| Q3 | At the same operator time (the controller, section 2.4), does asking beat random requests? Does controlled asking save operator time against the geometric signal? |
| Q4 | Does the full method (controlled asking, graded imitation, the limit) save operator time without a loss of learning? |
| Q5 | Without imitation, where careless corrections cost the learner: does the perfect filter, the score's discard, re-weighting or the outcome filter help? |
| Q6 | Without imitation, does the full method (controlled asking + the score's discard) save operator time? What does each part add? |
| Q7 | With 2, 5, 10 or 20 critic updates per environment step (UTD), how do HIL-SERL and the ensemble change? Which gains more? At 20, does the ensemble learn better and over-estimate less (REDQ)? |
| Q8 | What does the Bernoulli mask's keep probability (0.7, 0.8, none) do to learning, to asking against random requests, and to the critics' disagreement? |

It also runs keep everything again, as in the hex study, to check that the two campaigns can be compared.

### 7.2 How a run stops: a fixed budget

- **The budget:** every run trains exactly 20 000 environment steps.
- **The convergence test:** it still runs every 2 000 steps, but only records its would-be stop
  (`converge_mode: observe`).
- **Only two things end a run early:**
  - **Numerical divergence (NaN):** the run is retrained once from scratch. If it diverges again, it is a technical
    failure, and its pair is left out and listed.
  - **A wall-clock cap of 8 hours** (16 hours for the UTD ladder): this only catches hung runs, which are retrained,
    never resumed.
- **Why not stop at convergence:** a lucky pass could stop a run early, and comparing arms "at the stop" mixed how
  fast a run learned with when the test happened to pass.

### 7.3 How long it runs

About 13 days, two runs side by side, 300 runs plus an 8-run smoke test, at least 200 GB free:

| Part | Time | Ready after |
|---|---|---|
| Smoke test, the limit and the controller (careless and careful), the pipeline's sampled-action test | ≈ 3 days | day 3 (Q1–Q4) |
| Grading and AQI without imitation | ≈ 2½ days | day 5½ (Q5–Q6) |
| Bernoulli mask | ≈ 1½ days | day 7 (Q8) |
| UTD 5, 10, 20 | ≈ 1 + 1½–2 + 3 days | day 13 (Q7) |

- **Interim reports:** one follows each part. A campaign cut short therefore still answers the most important
  questions first.
- **Least certain estimate:** the UTD-20 runs.
- **Status:** the campaign is running on the second machine as of 10 December. Its code must not change while it runs.

### 7.4 Scoring every arm with sampled actions afterwards

**What the pipeline's own test covers:** 5 arms (60 runs): keep everything, imitate, imitate + discard and AQI with the
cap, plus imitate with careful operators.

**Changing the 5-pose test to sampled actions** is not possible for this campaign:
- **For the running campaign:** its code can't change mid-campaign.
- **For past runs:** the network weights are gone. The cuboid weights were never kept, and the hex study's were
  deleted on 7 December.

**Prepared on 10 December:** `examples/sampled_ruler.py --study phase4-all` scores the end checkpoint of all 25 arms
of the five main campaigns.
- **Status:** not committed, not part of the running pipeline.
- **How it scores:** with the mean and with sampled actions, from the 9 poses and from 12 training starts.
- **No double work:** it starts from a copy of the pipeline's test folder, so nothing is scored twice.
- **Time:** about 5–10 hours with 4 side by side.
- **What it can't give:** only the end of training can be scored, because the earlier checkpoints are pruned. So there
  is no sampled AULC.

**How to run it after the campaign:** `handoff/phase4/HANDOFF_sampled_all.md`, with the patch
`handoff/phase4/sampled_all_2026-12-10.patch`. Details are in `docs/sampled_ruler.md`, section "Every arm of
phase 4".

**Keep the campaign's run folders** on the second machine until this has run.

---

## 8. Decisions still open

These were asked on 10 December. The first one was settled on 16 December.

- **Intervention panel in the summary deck: done (16 Dec).** Every learning-curve page shows the intervention rate,
  pages 16, 24 and 59 as a fourth panel (the numbering of 16 Dec; they were 15, 23 and 57). The notes of every
  learning-curve page say why the rate stays above zero even for HIL-SERL (section 5). Every evaluation panel also
  marks its checkpoints with dots. Since 17 Dec the per-tier graphs are a hidden appendix of the deck (slides 68–87,
  reached with "Per tier →" on each averaged graph), and slide 63, "Does the average hide a tier?", shows the main
  results per tier. From page 63 on, the deck's pages are one higher than in this file.
- **Thesis Fig. 6.10 and the deck's page 7.**
  - Fig. 6.10 could get the intervention panel too.
  - Page 7 itself could get one sentence on why the rate stays above zero (so far only the notes say it).
- **The convergence rule.** 5/5 twice, zero intervention in training, both, or the sustained evaluation threshold of
  section 4.6.
- **Last-checkpoint success for the cuboid studies**, next to the best window.
- **Thesis graph labels:** Figs. 6.5 and 6.6 still say "operator decides", and Fig. 6.3 says "fixed ensemble"
  (`learning_curves.py`). The deck says "geometric signal" and "modified".
- **The sampled-action tool:** whether to commit it and push it to GitHub once the campaign has finished, or to apply
  only the patch on the second machine.
