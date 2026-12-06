# 08 — One training step, end to end

*Written 2026-11-28. Every statement is checked against the code; line numbers refer to `examples/train_aqi_rlpd.py`
unless another file is named. The figures are in [`figures/`](figures/) and are regenerated with
`python docs/learn/figures/make_training_step_figures.py`. An interactive version, where you can click through the
step for each method, loop and situation, is [`training_step_explorer.html`](training_step_explorer.html)
(published privately at https://claude.ai/artifact/Gfz7QP1oVX3ZxDjNxDmPAC).*

This part follows **one environment step** from the camera image to a gradient update and back. It then covers the
end of an episode, one learner step, the two ways of running the actor and the learner (asynchronous and with a fixed
update ratio), where the data is stored, how grading changes the data (discard, re-weight, imitate), and where the
hardware makes a difference. The last two sections explain why the first and second machine disagreed in October.

**How to read it.** Read § 1 (the words) first: most confusion comes from mixing up "step", "learner step" and
"gradient step". Then § 2–4 in order, one process at a time. § 5 puts the two processes side by side in time.

---

## 1. Two processes, one simulator, and the words for their steps

A training run is **two separate Python processes** started by `run_campaign.py`, both running
`train_aqi_rlpd.py`. One is started with `--actor`, the other with `--learner`.

- **The actor** owns the simulator and the synthetic operator. It runs the policy, collects transitions and ships them
  to the learner.
- **The learner** owns the replay buffers and does all the training. It sends new network weights back to the actor.

The two talk through **agentlace**, a small library on top of ZeroMQ, over two local ports (5588 for data and
requests, 5589 for the weight broadcast; `AQI_TRAINER_PORT` moves them when two runs share a machine). With the fixed
update ratio they also share one small file, `learner_progress.json`.

```mermaid
flowchart LR
  subgraph ACTOR["Actor process  (--actor)"]
    SIM["Simulator<br/>MuJoCo, 10 Hz control<br/>2 cameras 128×128 + 19 state values"]
    OP["Synthetic operator<br/>watches the task, takes over,<br/>corrects, hands back"]
    POL["Policy π on the GPU<br/>a_robot ~ π(·|s)"]
    GATE["Asking gate<br/>σ_Q of the critics"]
    SEG["Takeover segments<br/>(scored at episode end<br/>in grading modes)"]
    QON["online queue"]
    QINT["intervention queue"]
  end
  subgraph LEARNER["Learner process  (--learner)"]
    BON["Online replay buffer<br/>(RAM)"]
    BINT["Demo + intervention buffer<br/>(RAM)"]
    BATCH["Batch 128 + 128"]
    UPD["Gradient steps<br/>critic, actor, temperature"]
  end
  SIM -- "s" --> POL
  POL -- "a_robot" --> OP
  POL -. "(s, a_robot)" .-> GATE
  GATE -. "request" .-> OP
  OP -- "executed action" --> SIM
  SIM -- "every transition" --> QON
  SIM -- "takeover transitions" --> QINT
  SIM -. "takeovers (grading)" .-> SEG
  SEG -. "kept takeovers + weights" .-> QINT
  QON == "episode end:<br/>client.update()" ==> BON
  QINT == "episode end" ==> BINT
  BON --> BATCH
  BINT --> BATCH
  BATCH --> UPD
  UPD == "weights every<br/>50 learner steps" ==> POL
```

The words, used strictly from here on:

| word | what it is | in numbers |
|---|---|---|
| **environment step** | one control step of the robot: one action, 0.1 s of simulated time (50 physics steps of 2 ms), one new observation | budgets, checkpoints and all curves count these |
| **episode** | from a reset to the insertion or to the time limit | at most 300 environment steps |
| **gradient step** | one optimiser update of *one* network (critic, actor or temperature) on one batch of 256 transitions | the unit REDQ counts |
| **learner step** | one pass of the learner loop: `cta_ratio − 1` critic-only gradient steps, then one step of critic, actor and temperature together | `cta_ratio` = 2 everywhere so far, so 2 critic + 1 actor + 1 temperature gradient steps |
| **update ratio U** | learner steps per environment step | asynchronous: whatever the GPU manages; fixed: `utd_ratio` = 1 per *stored* transition, i.e. 1.00–1.06 per environment step (see § 5) |

So the critics make $G = U \cdot \text{cta\_ratio}$ gradient steps per environment step and the actor makes $U$.
In every campaign since 24 October that is $G = 1 \cdot 2 = 2$ for the critics and 1 for the actor.

---

## 2. One environment step on the actor

The actor's loop is `actor()` (line 730); one iteration is one environment step (`for step in pbar`, line 1007).
The order below is the order of the code.

**① Wait for the learner** (fixed ratio only; line 1011, `serl_launcher/utils/update_ratio.py`). The actor reads
`learner_progress.json`, which holds the learner's count of online learner steps. It goes on only when the learner
has made U learner steps for every environment step of every episode it has already shipped, *except the newest one*.
So the learner trains on episode k while the actor collects episode k+1, and neither runs ahead. In the asynchronous
loop there is no wait: the simulator sleeps instead, so that each step takes 0.1 s of wall-clock time (10 Hz, as on a
real robot).

**② The policy picks an action** (line 1027).
- **The observation** is two 128×128 colour images (cameras `wrist_1`, `wrist_2`) and 19 state values: tool pose 6,
  velocity 6, force 3, torque 3, gripper 1.
- **The policy network** runs on the actor's share of the GPU (20 % of its memory). Each image goes through a frozen,
  pretrained ResNet-10 and a learned spatial-embedding layer; a small MLP turns the result into a Gaussian over the
  6 action values (move and rotate the tool).
- **The action.** The actor *samples* `a_robot` from that Gaussian, which is the exploration noise. In the first
  200 steps of a run it takes random actions instead.

**③ The critics judge the action** (line 1037, `aqi/runtime.py` `observe_step`). Plain HIL-SERL and E2HiL skip this.
- **In every ensemble mode** the actor also runs the 10 critics on (s, a_robot):
$$\mu_Q = \frac{1}{K}\sum_k Q_k(s, a_{\text{robot}}), \qquad \sigma_Q = \sqrt{\frac{1}{K}\sum_k \big(Q_k(s, a_{\text{robot}}) - \mu_Q\big)^2}$$
- **Logged, never used** in the plain ensemble and the grading modes: σ_Q goes to the logs and no request is made.
- **In the asking modes** (active, AQI) the gate keeps the last 2 000 values of σ_Q and raises a request when the
  current value is above their 85th percentile (asks 15 %). The rules around it:
  - the request stays up for up to 30 steps until the operator takes over;
  - after a request there is a 5-step cool-down;
  - nothing is asked in the first 500 steps.

  The request is passed to the operator (`env.notify_request`, line 1057).

**④ The operator decides, the simulator steps** (line 1072). The action goes to the environment through the
synthetic operator's wrapper.
- **The operator watches** its own trouble signal z_task: drifting away from the hole, stalling, hovering, too much
  force, a twist.
- **It stays out:** the robot's action is executed.
- **It takes over:** its motor model computes a correction a_H (skill-dependent speed and noise), and that replaces
  a_robot. The environment reports the replacement in `info["intervene_action"]` (line 1095).
- **A careless operator** has a hidden condition per takeover: in 40 % of takeovers it is inattentive, and that
  persists. Its corrections are then worse.
- **The simulator** integrates 50 physics steps of 2 ms and renders the two images. The reward is 1 on the step that
  inserts the peg and 0 otherwise. The episode ends on insertion or after 300 steps.

**⑤ One transition is built** (line 1108):

| field | value | stored as |
|---|---|---|
| `observations` | s: 2 images + 19 state values | images uint8, 2 × 48 KiB |
| `actions` | the **executed** action: a_robot, or a_H during a takeover | 6 floats |
| `next_observations` | s′ | images shared with the next transition (see § 6) |
| `rewards` | 1 if this step inserted the peg, else 0 | float |
| `masks` | 1 − done: 0 ends the bootstrap in the critic target | float |
| `dones` | insertion or time limit | bool |
| `labels` (E2HiL only) | 1 robot step, 2 takeover step, 3 careless takeover step | diagnostics, never in a loss |
| `q_int`, `quality_weight`, `intervention_mask` (grading modes) | zeros for now; filled at the episode end for kept takeovers | floats |

**⑥ Routing** (lines 1128–1144).
- **Every transition** goes into the **online queue**, robot steps and takeover steps alike. The critics therefore see
  every step that was executed, whoever chose it.
- **A takeover step** (`already_intervened`) also goes into the **intervention queue**:
  - immediately in HIL-SERL, the plain ensemble and the asking modes;
  - in the grading modes (quality, AQI) only at the episode end. Until then it waits in the open takeover segment
    (`runtime.py` `record_transition`), because it can only be scored once the episode is over.
- **Nothing has left the actor yet.** Both queues are in its own memory (`QueuedDataStore(50000)`, line 2399).

In the AQI modes the step is also written to `aqi_logs/<run>/steps.jsonl`: σ_Q, μ_Q, the request, both actions and
the reward.

---

## 3. The end of an episode

When `done` is true (line 1251):

```mermaid
flowchart TD
  T["takeover segment<br/>(consecutive takeover steps)"] --> M{"grading mode?"}
  M -- "no: HIL-SERL, ensemble, asking" --> Q["already in the intervention queue<br/>step by step"]
  M -- "yes: quality, AQI" --> S["score it:<br/>B = z(ΔV) − z(T) − z(F_peak)"]
  S --> W{"quality warm-up<br/>(first 1 000 steps)?"}
  W -- "yes" --> K0["keep, weight 0, priority as a demo"]
  W -- "no" --> F{"filter of the arm"}
  F -- "discard: B below the 40 % line<br/>of the last 200 scores" --> D["dropped: not sent<br/>(its steps stay in the online buffer)"]
  F -- "random 40 % / perfect filter" --> D
  F -- "kept" --> A["attach q_int = max(B, 0) and<br/>w = clip(σ(γB), 0.05, 1)"]
  A --> QI["intervention queue"]
  K0 --> QI
```

1. **Grading** (`aqi.end_episode`, line 1253). Every takeover segment of the episode gets one behavioural score,
$$B = z(\Delta V) - z(T) - z(F_{\text{peak}}),$$
   where ΔV is the critics' mean value at the end of the takeover minus at its start, T its length, and F_peak its
   peak force. Each term is standardised against the run's earlier takeovers, and a higher B is better. What happens
   next depends on the arm (§ 7). The survivors go into the intervention queue with their fields filled in.
2. **Records.** One line goes to `episodes.jsonl`: takeovers, operator steps, success, length, and careless takeovers
   when the operator can be careless. Episode statistics go to W&B through the learner (`client.request("send-stats")`).
3. **Shipping** (`client.update()`, line 1454). Both queues travel over ZeroMQ into the learner's two buffers. **The
   learner sees new data only now, one episode at a time.** With the fixed ratio, the actor records how many steps it
   has shipped (`actor_note_sent`).
4. **Mini-evaluation**, every 2 000 steps after the first success without help (line 1388). The policy alone runs
   5 fixed start poses. Two passes of ≥ 60 % in a row stop the run under the stop rule. Under the fixed budget they
   are only recorded in `WOULD_STOP.json`.
5. **Divergence check.** If the learner wrote `DIVERGED.json`, the actor stops (line 1458). Otherwise the environment
   is reset.

---

## 4. One learner step

The learner (`learner()`, line 1576) starts by filling its buffers:
- the **demo + intervention buffer** gets the operator's 6 demonstrations (`--demo_path`);
- the **online buffer** starts empty.

It waits until 100 online transitions have arrived (line 1788) and sends its first weights. Then it loops; one
iteration is one learner step.

```mermaid
flowchart TD
  W{"fixed ratio:<br/>already U updates per<br/>received env step?"} -- "yes: wait" --> W
  W -- "no" --> B1["batch: 128 online + 128 demo/takeover<br/>random crop ±4 px"]
  B1 --> C["critic gradient step<br/>(cta_ratio − 1 times, each on a fresh batch)"]
  C --> B2["fresh batch"]
  B2 --> F["critic + actor + temperature<br/>gradient steps"]
  F --> T["target critics move 0.5 % toward the critics<br/>(after every critic step)"]
  T --> P{"every 50 learner steps"}
  P -- "yes" --> PUB["broadcast the weights to the actor"]
  P --> K["learner_progress.json · learner_metrics.jsonl (every 100–200)<br/>NaN guard · checkpoints"]
  PUB --> K
  K --> W
```

**The batch** (line 1804; `MemoryEfficientReplayBuffer.sample`).
- **Two halves.** 128 transitions are drawn uniformly from the online buffer and 128 from the demo + intervention
  buffer: RLPD's symmetric sampling, 256 in all.
- **Re-weight arms** draw the second half with probability proportional to a priority instead (§ 7), and attach
  importance weights for the critic loss.
- **Augmentation.** Each image gets a random crop with 4 px padding, a fresh one for every update.

![One batch of 256 transitions](figures/fig08_3_batch.svg)

**The critic gradient step** (`agents/continuous/sac.py` `critic_loss_fn`).
1. For each transition, sample $a' \sim \pi(\cdot \mid s')$ and evaluate the **target** critics $\bar Q_j(s', a')$:
   slowly moving copies of the critics.
2. Form the target:
$$y = r + \gamma \, m \, \min_{j \in \mathcal{M}_k} \bar Q_j(s', a'), \qquad \gamma = 0.97, \quad m = 1 - \text{done}.$$
   - HIL-SERL takes the minimum of its 2 critics, the same target for both.
   - The ensemble gives every critic k its own random subset $\mathcal{M}_k$ of M = 2 of the K = 10 critics
     (`per_member_targets`).
3. Compute the loss, the squared error. In the ensemble each critic counts only the transitions its persistent
   bootstrap mask gives it (keep probability 0.8 per transition and critic, stored in the buffer):
$$L_Q = \frac{\sum_{k,i} b_{ki} \, w_i \, \big(Q_k(s_i, a_i) - y_{ki}\big)^2}{\sum_{k,i} b_{ki} \, w_i}$$
   Here $b_{ki}$ is the bootstrap mask and $w_i$ the importance weight (1 except in the re-weight arm).
4. Take one Adam step on the critic weights (learning rate 3·10⁻⁴), then move the target critics 0.5 % toward the
   critics: $\bar\theta \leftarrow 0.995\,\bar\theta + 0.005\,\theta$.

**The full gradient step**, on a fresh batch: the critic again, then the actor and the temperature (`policy_loss_fn`,
`temperature_loss_fn`).
- **Actor.** It maximises the critics' mean value of its own fresh action $\tilde a \sim \pi(\cdot \mid s)$, plus
  entropy:
$$L_\pi = -\frac{1}{N}\sum_i \Big(\frac{1}{K}\sum_k Q_k(s_i, \tilde a_i) - \alpha \log \pi(\tilde a_i \mid s_i)\Big).$$
- **E2HiL** uses the minimum over its 2 critics. Only states whose entropy influence lies between the 5th and 90th
  percentile of the batch enter this loss.
- **Imitation arms** add a weighted imitation term over the takeover transitions in the batch:
$$L_\pi \mathrel{+}= \lambda_{BC} \, \frac{\sum_i w_i \, m_i \, \big(-\log \pi(a_i \mid s_i)\big)}{\sum_i w_i \, m_i}, \qquad \lambda_{BC} = 0.1.$$
  Here $m_i$ is 1 for a takeover step and 0 otherwise, and $w_i$ is the imitation weight. Demonstrations have
  $w = 0$, so they are not imitated.
- **Temperature.** α moves so that the policy's entropy approaches its target.

That is **one learner step: 2 critic, 1 actor and 1 temperature gradient step** (with `cta_ratio` 2).

**Afterwards** (lines 1869–1901):
- **Fixed ratio.** The learner writes its update count to `learner_progress.json`. It then pauses while it already has
  U learner steps per environment step received (`learner_wait`), so it never runs ahead of the data.
- **Weights.** Every 50 learner steps it broadcasts its weights (line 1877). A background thread on the actor swaps
  them in (`update_params`, line 806). The actor never trains.
- **Metrics.** Every 100–200 steps a row goes to `learner_metrics.jsonl` (losses, mean predicted Q, update count),
  and the NaN guard checks the core metrics.
- **Checkpoints.** One after every 1 000 or 2 000 environment steps (fixed budget), or every 1 000 learner steps
  (older campaigns).

---

## 5. Asynchronous versus fixed update ratio

The two loops differ only in **who waits for whom**.

**Asynchronous (the original HIL-SERL loop; all first-machine campaigns until late October).**
- The actor runs at 10 Hz of wall-clock time, as a real robot would.
- The learner loops as fast as its GPU allows and samples whatever is in the buffers.
- So **the learner steps per environment step are set by the hardware and by the method's cost**:
  - about 0.45 on the first machine's laptop GPU;
  - 2.5–2.7 on the cluster's H100;
  - for E2HiL, whose update costs about twice as much, about 1.3 on the H100.

**Fixed update ratio (`utd_ratio: 1`; every campaign since 24 October, and every second-machine campaign).**
- The simulator runs without pacing.
- The actor waits for the learner (step ①) and the learner waits for data.
- Every run gets **one learner step per stored transition** on any machine. The image buffer also stores one padding
  frame per episode, so that is 1.00–1.06 learner steps per environment step (measured in all 216 runs of phase 3;
  shorter episodes give slightly more); the hardware only changes how long
  it takes.

```mermaid
sequenceDiagram
  participant A as Actor
  participant F as learner_progress.json
  participant L as Learner
  Note over A: episode k (steps 1…T)
  A->>L: client.update(): episode k (T transitions)
  Note over L: may now make U·T more learner steps
  loop each env step of episode k+1
    A->>F: read update count
    alt learner has finished every episode before k
      A->>A: env step
    else
      A-->>A: wait (poll every 20 ms)
    end
  end
  loop learner steps on episodes ≤ k
    L->>L: batch → gradient steps
    L->>F: write update count
    L-->>A: weights (every 50 learner steps)
  end
  A->>L: client.update(): episode k+1
```

![Steps over wall-clock time](figures/fig08_1_timeline.svg)

How to read the figure:
- **Top left, the first machine asynchronously.** The learner (orange) climbs at less than half the slope of the
  environment steps (blue). Every environment step got about 0.45 learner steps, and the weights reached the actor
  only every ~110 environment steps (50 learner steps ÷ 0.45).
- **Top right, the H100.** The same code makes about 2.6 learner steps per environment step and refreshes the actor's
  weights every ~19 environment steps.
- **Bottom, the fixed ratio.**
  - The blue line climbs in stairs: the actor runs an episode fast, then waits until the learner has caught up.
  - The orange line ends where the blue one was one episode earlier.
  - A faster GPU (bottom right) gives exactly the same picture with less wall-clock time.

| | asynchronous | fixed ratio U = 1 |
|---|---|---|
| environment steps per second | 10 (paced, like a real robot) | whatever the slower side allows |
| learner steps per environment step | hardware and method dependent (0.45 … 2.7) | 1 per stored transition (1.00–1.06) |
| actor's policy lags the learner by | 50 learner steps = 50/U env steps (110 on the laptop, 19 on the H100) | at most one episode of data, weights every 50 env steps |
| two machines, same seed | learn different amounts per step | learn the same amount per step (bitwise equal results are still not guaranteed, § 8) |
| methods with a costlier update (E2HiL) | get fewer updates per step: a confound | the same updates per step, they just take longer |
| real robot | the only possible way (the robot cannot wait) | needs a robot that may pause between steps |

That last row matters for the outlook. On the real UR5 the robot cannot wait for the learner, so there the update
ratio will again depend on the lab's GPU.

![Gradient updates per environment step](figures/fig08_2_updates.svg)

---

## 6. Where the data lives

| what | where | holds | written when | size |
|---|---|---|---|---|
| online queue, intervention queue | actor RAM (`QueuedDataStore(50000)`) | the current episode's transitions | every step | ≤ 300 transitions, ≈ 57 MiB with s and s′ images |
| online replay buffer | learner RAM (`MemoryEfficientReplayBufferDataStore`, 200 000 slots) | every executed step, robot and takeover | at each episode end | ≈ 96 KiB per step: 10 000 steps ≈ 0.9 GiB, 20 000 ≈ 1.9 GiB |
| demo + intervention buffer | learner RAM (`QualityAware…` in grading modes) | 6 demos + takeovers, with q_int, weight, priority | at start (demos), at each episode end | small: demos are a few hundred steps |
| bootstrap masks | inside both buffers | 10 keep/drop bits per transition (ensemble only) | when the transition is inserted | negligible |
| `learner_progress.json` | run folder | the learner's online update count | after every learner step (fixed ratio) | bytes |
| `episodes.jsonl` | run folder | one line per episode | episode end | small |
| `aqi_logs/<run>/steps.jsonl`, segments | run folder | per step: σ_Q, μ_Q, request, both actions; per takeover: score, filter, weight | every step / episode end | tens of MB per run |
| `learner_metrics.jsonl`, `env_checkpoints.jsonl` | run folder | learner losses and Q; which learner step is which env step | every 100–200 learner steps; at each env-step checkpoint | small |
| `checkpoint_<learner step>/` | run folder (disk) | all weights, target weights, optimiser state | every 1 000 or 2 000 env steps | large; pruned to the best window and the last three after scoring |
| `WOULD_STOP.json`, `DIVERGED.json`, `convergence_evals.jsonl` | run folder | the would-be stop; the NaN record; the mini-evaluations | when they happen | bytes |

**How the online buffer saves memory** (`data/memory_efficient_replay_buffer.py`). A transition's s′ is the next
transition's s, so each camera frame is stored only once. A transition's observation is read from the previous slot
when it is sampled (`pack_obs_and_next_obs`). That halves the image memory: about 96 KiB per step instead of 192.

**Nothing is kept after the run** except the files above. The buffers live only in the learner's memory; the
`buffer/*.pkl` dumps of the original HIL-SERL are off in every campaign (`buffer_period: 0`).

---

## 7. Grading: discard, re-weight, imitate

All three act on the **takeover segments**, after the score B of § 3, and only in the grading modes (quality, AQI).
None of them changes the online buffer: **a takeover's steps always stay in the online half of every batch**, whatever
the grading does.

| use of the score | where in the code | what it changes | arms (examples) |
|---|---|---|---|
| **keep everything** | `quality_filters: []`, `per_eta: 0`, `bc_loss_weight: 0` | nothing; the score is only logged | `keepall` |
| **discard** | `runtime.py` `_discard`: `score_filter` | a takeover whose B is below the 40th percentile of the last 200 scores never enters the intervention buffer | `beh-discard`, `drop-hind`, `bc-discard` |
| **random discard** | `random_filter` | 40 % of takeovers dropped at random: the control for discard | `bc-random` |
| **perfect filter** | `oracle_filter` | drops exactly the careless takeovers (reads the label): the ceiling | `perfect-filter`, `bc-perfect` |
| **re-weight** | `QualityAwareReplayBufferDataStore`, `per_eta > 0` | keeps every takeover but replays the good ones more often in the demo half of the batch | `beh-reweight`, `reweight-hind` |
| **imitate** | `sac.py` `policy_loss_fn`, `bc_loss_weight` 0.1 | adds the imitation term of § 4 for the kept takeovers, each with weight w | `bc`, `bc-discard`, AQI in phase 3 |

**Re-weight in numbers.** The priority of a transition in the demo + intervention buffer is
$$p_i = \big(\varepsilon + |\delta| + \eta \cdot \max(q_i, 0)\big)^{\alpha}, \qquad P(i) = \frac{p_i}{\sum_j p_j}.$$
- **The constants.** ε = 0.05 and η = 1; |δ| is fixed at its initial value (0.1 in the re-weight arms; the TD error
  is never fed back); α = 0.6.
- **The score.** q is B divided by the running mean of the positive scores (`per_standardize`).
- **Demonstrations and takeovers with B ≤ 0** have q = 0, so they share the lowest priority.
- **Importance weights.** Because the draw is no longer uniform, the critic loss gets weights
  $w_i = (N \cdot P(i))^{-\beta} / \max_j w_j$ with β = 0.5.

**Imitate in numbers.** The weight is $w = \operatorname{clip}(\sigma(\gamma B), 0.05, 1)$.
- With **γ = 0**, as in every `bc` arm since phase 1, every kept takeover gets w = 0.5. Imitation is then uniform,
  and the score decides only through a filter.
- With the default **γ = 2**, good takeovers weigh up to 1 and bad ones down to 0.05.

![What a takeover's score changes](figures/fig08_4_weights.svg)

**Why this matters for the results.** Discarding a careless takeover without imitation changes little: its steps are
still in the online buffer, and off-policy learning uses them as valid data either way. Imitation is the lever:
- it copies the operator's actions, so careless corrections now teach the wrong move;
- a filter in front of it decides what is copied.

That is the mechanism behind "imitation gives grading its lever" in the thesis (Ch. 6, RQ4).

**New on 1 Dec 2026 (phase 3): imitation and the temperature.** The imitation loss makes the policy very certain, so its
entropy falls far below SAC's target. The temperature loss then raises α. In all 108 imitation runs of phase 3, α ended
more than 50 times higher than in any run without imitation, and the robot almost stopped solving training episodes
alone. The ruler did not show it, because it runs the deterministic policy (`argmax`). Whether the temperature causes
it is still open: [`../thesis/phase3_results.md`](../thesis/phase3_results.md) § 4. Phase 3 also shows that carelessness
can cost something without imitation.

---

## 8. Where the hardware makes a difference

| place | what depends on the hardware | effect |
|---|---|---|
| asynchronous loop | the learner's speed (GPU) | **learning per environment step**: 0.45 vs 2.6 learner steps per step, so the same configuration learns about six times more per step on the H100; the actor's weights are also older on a slow GPU (110 vs 19 env steps) |
| method cost in the asynchronous loop | E2HiL's update costs twice as much | half the learner steps per environment step on the same GPU: a confound between methods |
| fixed ratio | the slower of simulator (CPU, rendering) and learner (GPU) | **only wall-clock time**: the same learning per environment step on every machine |
| GPU memory | the learner gets 60 %, the actor 20 % of the GPU (`gpu.mem_*`) | the 8 GB laptop GPU runs one cell at a time; the 32 GB RTX 5090 runs two side by side (each with half the shares) |
| RAM | the replay buffers | ≈ 1–2 GiB per cell for 10 000–20 000 steps; never a limit so far |
| the ruler and the mini-evaluation | CPU and EGL rendering (the policy alone, up to 300 steps per trial) | wall-clock: early checkpoints fail every trial and run to the limit; the cluster's EGL rendering stalled at step 201 |
| floating-point numerics | GPU kernels are not bitwise deterministic | the same seed does not reproduce exactly, on one machine or across two; runs of the two machines are never pooled |

The hardware:
- **first machine:** a ThinkPad P16 laptop with an RTX PRO 2000 Blackwell laptop GPU (8 GB), 20 CPU threads, 30 GB RAM;
- **second machine:** an RTX 5090 (32 GB) with 24 CPU threads;
- **cluster:** CLAIX H100 nodes, used for a short speed test only.

---

## 9. Why the first and the second machine differed in October

The two machines did not differ because one GPU is faster. **They ran different platforms in different loops:**

1. **September – October, first machine:**
   - the original platform: the operator could not undo a twist, there was no orientation box or channel, and the
     rolling stop rule;
   - the **asynchronous** loop at about 0.45 learner steps per environment step (0.9 critic gradient steps), because
     the laptop GPU sets the pace.
2. **From late October, second machine:** started directly on the new stack:
   - rotation control, the orientation box and channel, the mini-evaluation stop;
   - **the fixed ratio of 1** (2 critic gradient steps per environment step).

   It never ran the asynchronous loop.

So a slow start or a failing ensemble on the first machine could come from the platform *or* from too few updates per
step, and the second machine changed both at once. Two campaigns on the first machine separated them:

- **The ladder** (HIL-SERL, the same 3 operators; [`thesis/first_machine_novice_test_and_ladder.md`](../thesis/first_machine_novice_test_and_ladder.md)).
  It added the changes one at a time and measured the environment steps to the first success without help:
  - original platform: 18 275;
  - + rotation control: 7 118;
  - box, channel and mini-evaluation stop, still asynchronous: 6 800–9 200;
  - **+ one learner step per environment step** (`L5_full`): **4 464**, and the ruler rose from 63 to 97 %.

  Rotation control removed most of the slow start, and the fixed ratio did the rest.
- **The ensemble-fix ablation** (96 runs, new stack, fixed ratio, on the *first* machine). Every arm reached 96–100 %,
  as on the second machine. On the same platform and ratio the two machines agree, so the laptop GPU itself was not
  the problem.

Compute was also ruled out as the cause of the first ensemble's failure. On the old stack the 10-critic ensemble and
HIL-SERL both ran at about 0.45 learner steps per environment step, so neither got more updates than the other.

**What still differs between the machines:** wall-clock time (the 5090 is faster and runs two cells side by side) and
bitwise reproducibility (§ 8). That is why every results document keeps the two machines apart.

---

## 10. Check yourself

1. In a fixed-ratio campaign with `cta_ratio` 2, how many critic gradient steps does one environment step pay for? How
   many in the update-ratio pilot's g20 arms? *(2; 20.)*
2. A takeover is dropped by the score filter. Does the critic ever train on its steps? *(Yes: they are in the online
   buffer; only the intervention buffer loses them.)*
3. Why can the learner never be more than about one episode behind the actor with the fixed ratio? *(The actor waits
   until all but the newest shipped episode are trained on.)*
4. Why did E2HiL get fewer updates than HIL-SERL in the asynchronous loop on the same GPU? *(Its update costs twice as
   much, and the loop gives each method whatever the GPU manages in 0.1 s per step.)*
5. In the `bc` arms, what does the behavioural score change if there is no filter? *(Nothing: γ = 0 gives every kept
   takeover w = 0.5.)*
6. Why does the real UR5 bring the hardware dependence back? *(A real robot cannot pause for the learner, so the loop
   is asynchronous again.)*

---

## Code map

| step | file and place |
|---|---|
| actor loop | `examples/train_aqi_rlpd.py` `actor()` (730), loop at 1007 |
| wait for the learner | `train_aqi_rlpd.py:1011`, `serl_launcher/utils/update_ratio.py` `actor_wait`, `learner_wait` |
| policy action | `train_aqi_rlpd.py:1027`; network `serl_launcher/utils/launcher.py` `make_sac_pixel_agent` |
| σ_Q and the gate | `serl_launcher/aqi/runtime.py` `observe_step`; `aqi/uncertainty.py` `q_stats_single`; `aqi/query_gate.py` |
| operator takeover | `train_aqi_rlpd.py:1072–1106`; operator in `examples/synthetic_operator_env.py`, wrapper `_wrap_synthetic_operator` (576) |
| simulator, reward | `franka_sim/franka_sim/envs/panda_peg_insert_gym_env.py`; `examples/experiments/sim_peg_insertion/wrapper.py` `SimPegRewardWrapper` |
| transition and routing | `train_aqi_rlpd.py:1108–1144`; segments `runtime.py` `record_transition` |
| episode end, scores, filters | `train_aqi_rlpd.py:1251–1263`; `runtime.py` `end_episode`, `_discard`; `aqi/quality.py` `behavioral_q`, `apply_segment_score` |
| shipping | `train_aqi_rlpd.py:1454` `client.update()`; buffers registered at 1604–1605 |
| buffers | `serl_launcher/data/data_store.py` (`MemoryEfficientReplayBufferDataStore`, `QualityAwareReplayBufferDataStore`); `data/memory_efficient_replay_buffer.py` |
| learner loop | `train_aqi_rlpd.py` `learner()` (1576), iterators 1804, loop with `cta_online` at 1843, full step 1865 |
| losses | `serl_launcher/agents/continuous/sac.py` `critic_loss_fn`, `policy_loss_fn`, `temperature_loss_fn`, `update` |
| weights to the actor | `train_aqi_rlpd.py:1877` `publish_network`, actor callback 806 |
| checkpoints, guard, metrics | `train_aqi_rlpd.py:1886–1927`; `serl_launcher/utils/run_guard.py` |
| configuration | `examples/experiments/config.py` (batch 256, `cta_ratio` 2, discount 0.97, 200 000 slots, weights every 50); `examples/experiments/sim_peg_insertion/config.py` (cameras, 300-step episodes, 200 random steps) |
