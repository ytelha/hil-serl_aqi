# The critic ensemble and Q-value aggregation

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Structural ablation: HIL-SERL, first ensemble, critics' score:** 36 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: first ensemble + critics' score vs HIL-SERL (-35.8 pp, 1/11/0). Driven by a single pair (shrinks or reverses without it): first ensemble (K 10, M 2) vs HIL-SERL (experts and intermediates) (-12.5 pp, 3/3/2). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 26 of 35 valid runs converged; first ensemble (K 10, M 2) vs HIL-SERL later in 11 of 12 pairs (p 0.006); 3 of 4 comparisons show no clear difference. *Budget and measurement:* cap 50 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 16 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Ensemble convergence: fixed ensemble against HIL-SERL:** 36 runs, all with a result. All 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 32 of 36 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 17 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

<!-- status-2026-11-27 -->
> **Status (27 Nov 2026).** On the revised platform every ensemble version matches HIL-SERL; only the warm start speeds it up (ensemble-fix ablation). The counterfactual quality score of § 4.2 was abandoned (`counterfactual_score_study.md`); the studies grade corrections with the behavioural score. Current state: `thesis/README.md`.

A deep-dive into **how many critics each mode trains** and **the three different
ways their Q-values are aggregated** — one for the critic backup, one for the
actor, and one for the AQI trigger. Getting this straight is essential for the
thesis: the *same* ensemble feeds conservative RL updates *and* the epistemic
uncertainty signal that decides when to ask the operator for help.

> **One-line mental model:** the ensemble is used **three times with three
> different reductions** — **min over a random subsample** for the Bellman
> target (conservative), **mean over all K** for the actor (optimistic enough to
> improve the policy), and **standard deviation over all K** for the trigger
> (disagreement = uncertainty).

Source of truth in code:

| concern | file |
|---|---|
| critic defaults, per-mode switches, `AQIConfig` | [`serl_launcher/serl_launcher/aqi/config.py`](../serl_launcher/serl_launcher/aqi/config.py) |
| critic target / actor loss math | [`serl_launcher/serl_launcher/agents/continuous/sac.py`](../serl_launcher/serl_launcher/agents/continuous/sac.py) (and `sac_hybrid_single.py`, `sac_hybrid_dual.py`) |
| ensemble plumbing (K, subsample, bootstrap) | [`serl_launcher/serl_launcher/utils/launcher.py`](../serl_launcher/serl_launcher/utils/launcher.py), [`serl_launcher/serl_launcher/data/replay_buffer.py`](../serl_launcher/serl_launcher/data/replay_buffer.py) |
| $\sigma_Q$, $\mu_Q$, counterfactual advantage | [`serl_launcher/serl_launcher/aqi/uncertainty.py`](../serl_launcher/serl_launcher/aqi/uncertainty.py) |
| active gate / quality scorer | [`serl_launcher/serl_launcher/aqi/query_gate.py`](../serl_launcher/serl_launcher/aqi/query_gate.py), [`serl_launcher/serl_launcher/aqi/quality.py`](../serl_launcher/serl_launcher/aqi/quality.py), [`serl_launcher/serl_launcher/aqi/runtime.py`](../serl_launcher/serl_launcher/aqi/runtime.py) |

---

## 1. How many critics does each mode train?

`--aqi_mode` sets the ensemble size $K$ and whether the extra machinery
(requesting, quality) is active. Everything else is identical between modes so
the comparison is controlled.

| mode | critics $K$ | TD target | active gate ($\sigma_Q$) | quality-weighted replay/loss |
|---|---|---|---|---|
| `hilserl` (baseline) | **2, fixed** | min over the 2 target critics (twin-critic SAC) | – | – |
| `logged` | **10** (default) | REDQ min over a random subsample (default 2) | – | – |
| `active` | **10** | REDQ min over a subsample | ✓ uncertainty (+ selected terms) | – |
| `quality` | **10** | REDQ min over a subsample | – (requests suppressed) | ✓ counterfactual advantage |
| `aqi` (full) | **10** | REDQ min over a subsample | ✓ | ✓ |

Notes for precise wording:

- **`hilserl` is exactly the twin-critic min backup** — two critics, always both,
  no subsampling. The "sample-then-min" idea below applies only to the ensemble
  modes (`logged`, `active`, `quality`, `aqi`).
- **`active`-only still means $K=10$.** "Uncertainty-only trigger" is a choice of
  `trigger_terms=("uncertainty",)` *within* `active` mode — the ensemble size is
  unchanged; only which terms feed the gate changes.
- The knobs are `critic_ensemble_size` ($K$, default 10 for non-`hilserl`) and
  `critic_subsample_size` ($M$, default 2) in
  [`config.py`](../serl_launcher/serl_launcher/aqi/config.py).

> **These defaults were found to HURT on the cuboid task** (the ensemble lowers
> success and raises operator-dependence vs plain `hilserl`). See
> [§7](#7-structural-tuning--making-the-logged-ensemble-converge-rq4) for the
> problem, root cause (min-Q pessimism), and the fix ($M{:}2\to1$, $K{:}10\to8$,
> warm-start, lower LR) that recovers parity.

---

## 2. Use #1 — the Bellman backup: min over a random subsample (REDQ)

The critics are trained toward a **conservative** TD target. With an ensemble of
$K$ target critics $\{Q^{\text{targ}}_i\}_{i=1}^{K}$, each update draws a random
subset $\mathcal{S}\subseteq\{1,\dots,K\}$ of size $M$ and takes the **minimum**
over that subset:

$$
y \;=\; r \;+\; \gamma\,(1-d)\,\min_{i\in\mathcal{S}} Q^{\text{targ}}_i(s',a'),
\qquad a'\sim\pi(\cdot\mid s'),\;\; |\mathcal{S}|=M .
$$

This is the **REDQ** target construction (see [§6](#6-what-redq-means-and-where-it-comes-from)):
keep a large ensemble, but back up against the min of a small random subset.
The min deliberately **underestimates** $Q$, which counteracts the
overestimation bias of bootstrapped value learning; drawing a fresh subset each
step is cheaper than a full min over all $K$ and injects extra target
stochasticity.

> **Caveat (empirical):** on cuboid insertion this min-Q pessimism *under-values
> the risky "press into contact" action* and blocks autonomous convergence.
> Setting $M=1$ (a single random critic, no min) removes it — the main RQ4 fix
> ([§7.2](#72-root-cause--redq-min-q-pessimism)).

In [`sac.py`](../serl_launcher/serl_launcher/agents/continuous/sac.py) the target
is exactly this subsample-min (with a per-member variant, see below):

```python
n_sub = self.config["critic_subsample_size"]           # M (default 2)
subsample_idcs = jax.random.randint(subsample_key,
        (n_ens, n_sub) if per_member else (n_sub,), 0, n_ens)
target_next_min_q = target_next_qs[subsample_idcs].min(axis=1 if per_member else 0)
target_q = batch["rewards"] + discount * batch["masks"] * target_next_min_q
```

- `hilserl` ($K=2$, no subsample flag) reduces to `target_next_qs.min(axis=0)` —
  the ordinary twin-critic min.
- **Per-member targets** (`critic_per_member_targets`, default on for the
  ensemble modes): each member draws its *own* independent min-subsample, so
  targets are **decorrelated** across members. That is what keeps the
  disagreement $\sigma_Q$ a meaningful *epistemic* signal instead of collapsing
  every member onto one shared REDQ target.

### 2.1 Why the ensemble members see different data

For $\sigma_Q$ to measure *epistemic* uncertainty the members must be trained on
*different* data, not just different initializations. Every replay buffer stores a
**persistent** Bernoulli(`critic_bootstrap_p`, default 0.8) mask per
`(transition, member)`, drawn once at insertion
([`replay_buffer.py`](../serl_launcher/serl_launcher/data/replay_buffer.py)), and
member $i$'s TD loss is weighted by its mask:

$$
\mathcal{L}_{\text{critic}}
= \frac{\sum_{i,b} m_{i,b}\,\big(Q_i(s_b,a_b)-y_b\big)^2}
       {\sum_{i,b} m_{i,b}},
\qquad m_{i,b}\sim\text{Bernoulli}(p).
$$

Persistence matters: resampling masks every update over a stream of fresh data is
statistically a no-op, which is why the mask lives *in the buffer with the
transition*. The shared-data ablation `--bootstrap_p=1.0
--per_member_targets=false` recovers the init-diversity-only "deep ensembles"
variant; `hilserl` ignores both.

---

## 3. Use #2 — the actor loss: mean over all K

The policy is improved against the **mean** Q across *all* $K$ critics — not the
min. In [`sac.py`](../serl_launcher/serl_launcher/agents/continuous/sac.py):

```python
predicted_q = predicted_qs.mean(axis=0)                 # mean over K critics
actor_loss  = -jnp.mean(predicted_q - temperature * log_probs)
```

$$
\mathcal{L}_{\text{actor}}
= -\,\mathbb{E}_{s\sim\mathcal{D},\,a\sim\pi_\phi(\cdot\mid s)}
\Big[\; \underbrace{\tfrac{1}{K}\textstyle\sum_{i=1}^{K} Q_i(s,a)}_{\mu_Q(s,a)}
\;-\; \alpha\,\log\pi_\phi(a\mid s)\;\Big].
$$

The mean is **less pessimistic** than the min: the actor should chase genuinely
high-value actions, so aggregating with the mean (while the *critics* stay
conservative via the min-backup) balances "optimistic enough to improve" against
"conservative enough not to exploit overestimation."

| | reduction | rationale |
|---|---|---|
| critic / Bellman target | **min** over random subsample of $M$ | conservative; kills overestimation bias (REDQ) |
| actor gradient | **mean** over all $K$ | less pessimistic; steer policy toward high-value actions |
| trigger $\sigma_Q$ | **std** over all $K$ | measures ensemble disagreement = epistemic uncertainty |

---

## 4. Use #3 — the trigger and quality signals (no gradients)

The *same* forward pass over the ensemble yields the summary statistics AQI uses
to decide **when to ask for help** and **how much to trust a correction**. These
never enter a gradient update — they only drive the gate and the replay/loss
weights ([`uncertainty.py`](../serl_launcher/serl_launcher/aqi/uncertainty.py)):

$$
\mu_Q(s,a)=\frac1K\sum_{i=1}^{K}Q_i(s,a),
\qquad
\sigma_Q(s,a)=\operatorname{std}_i\big(Q_i(s,a)\big).
$$

- **Active gate (requesting).** $\sigma_Q$ is the epistemic-uncertainty term of the
  acquisition score $A(s_t)$ (optionally combined with failure / force / OOD /
  cost terms). The robot requests intervention when $A(s_t)>\tau_A$. See
  [aqi_walkthrough.md](aqi_walkthrough.md) §1 and §3 for the full $A(s_t)$.
- **Quality scoring (usage).** Each received intervention segment is scored by the
  **counterfactual advantage** — how much better the operator's action $a_H$ was
  than what the robot would have done $a_{\text{robot}}$, as judged by the mean
  critic:

$$
\hat{A}(s,a_H)=\mu_Q(s,a_H)-\mu_Q(s,a_{\text{robot}}),
\qquad
q_{\text{int}}=\operatorname{clip}(\hat{A},0,\infty)\cdot g(\sigma_Q).
$$

  $q_{\text{int}}$ becomes the replay priority and imitation weight; the
  disagreement gate $g(\sigma_Q)$ down-weights corrections scored under high
  ensemble disagreement (unreliable $\hat A$). A jumpy/novice operator produces
  many low- or negative-$\hat A$ takeovers, which the quality gate discounts —
  exactly the contrast the study is built to measure.

> The batched counterfactual over a whole intervention segment × $K$ critics is
> the one unbounded GPU allocation in the actor; it is chunked and OOM-guarded in
> [`uncertainty.py`](../serl_launcher/serl_launcher/aqi/uncertainty.py)
> (`counterfactual_advantage_batch_safe`). See
> [aqi_analysis.md](aqi_analysis.md) and the runtime notes.

### 4.1 The two consumers of `q_int` — simultaneous, independently ablatable

In `quality`/`aqi` the same $q_{\text{int}}$ drives **both** downstream uses **at
once** — they are *not* an either/or choice:

- **(A) prioritised replay** — the intervention/demo buffer
  ([`QualityAwareReplayBufferDataStore`](../serl_launcher/serl_launcher/data/data_store.py))
  samples transition $i$ with probability $\propto p_i$, where
  $$p_i=\big(\varepsilon+|\delta_i|+\eta\max(q_{\text{int}},0)\big)^{\alpha}.$$
  Good corrections are **drawn more often** for every gradient update. This changes
  sampling *frequency* only — there is **no importance-sampling re-weighting** of the
  RL loss.
- **(B) weighted BC** — the actor objective gains
  $\lambda_{\text{BC}}\,\dfrac{\sum_i w_i\,\mathrm{NLL}_i}{\sum_i w_i}$ with
  $w_i=\operatorname{clip}(\sigma(\gamma\tilde q),w_{\min},w_{\max})$ (and $w_i=0$ when
  $\hat A<a_{\text{excl}}$), so good corrections are **imitated more strongly** and
  harmful ones not at all.

Both are on together whenever `quality_on` (i.e. `quality` and `aqi`), but each is
**independently ablatable** — exactly how the S6.4 ablations isolate them:

| knob (default) | effect |
|---|---|
| `bc_loss_weight` (0.1) | `0` ⇒ **(B) off**, replay-only |
| `per_eta` (1.0) | `0` ⇒ drop the quality bonus in $p_i$ (plain PER) |
| `priority_sampling` (True) | `False` ⇒ **(A) off**, uniform replay, BC-only |
| `quality_disagreement_gate` (True) | toggles $g(\sigma_Q)$ on $q_{\text{int}}$ |
| `adv_exclude` (0.0) | $\hat A$ below this ⇒ $w_i=0$ (harmful excluded) |
| `use_td_priority` (False) | if `True`, learner refreshes $|\delta_i|$ into $p_i$ |

With `use_td_priority=False` (default) the $|\delta_i|$ term is a constant, so the
replay priority is effectively driven by **quality** $q_{\text{int}}$, not TD-error.

### 4.2 Known problems with the counterfactual-advantage score (important)

The counterfactual-advantage score
$$\hat A(s,a_H)=\mu_Q(s,a_H)-\mu_Q(s,a_{\text{robot}}),\qquad
q_{\text{int}}=\operatorname{clip}(\hat A,0,\infty)\cdot g(\sigma_Q),\qquad
p_i=\big(\varepsilon+|\delta_i|+\eta\,q_{\text{int}}\big)^{\alpha}$$
is **the AQI quality design as originally implemented**, and an extensive audit
found it **does not work on this task** — it is not merely weak but *anti-aligned*
with intervention value. This is a central negative result of the thesis; full
evidence in
[thesis/rq4_ensemble_convergence_and_qa_log.md](thesis/rq4_ensemble_convergence_and_qa_log.md)
§11–§12, [thesis/rq2_quality_replay_and_qa_log.md](thesis/rq2_quality_replay_and_qa_log.md)
§7/§10/§16/§18, and the leakage audit in
[thesis/handoff_evaluation_and_next_steps.md](thesis/handoff_evaluation_and_next_steps.md)
§2–§4. The flaws fall into three groups.

#### A. Flaws in the signal itself (the numerator $\hat A$)

1. **Single-sample, high-variance baseline (the action it compares against).**
   $a_{\text{robot}}$ is **one action randomly sampled** from the stochastic policy
   $\pi(\cdot\mid s)$ — not the mean or the argmax. So $\hat A$ compares the
   operator's action against a *single noisy draw*, and its value is dominated by
   *which* $a_{\text{robot}}$ happened to be sampled rather than by how good $a_H$
   is. The correct baseline is the state value
   $V(s)=\mathbb{E}_{a\sim\pi}[\mu_Q(s,a)]$ (or the argmax action); a one-sample
   estimate of it has high variance and no bias control. This alone makes
   $\hat A$ a noisy estimator of the true advantage.
2. **Off-distribution critic evaluation (the main structural flaw).** $a_H$ is
   *off-distribution* — the policy never takes it, so the off-policy critic has no
   training signal there and **systematically under-values** $\mu_Q(s,a_H)$. Measured:
   $\hat A<0$ for **~64 %** of intervention steps — the critic rates its *own*
   action above the human correction. The critic is only trustworthy *on* its own
   distribution, which is exactly where $a_H$ is not.
3. **Tiny magnitude in sparse-reward units.** $\hat A$ is a *one-step* Q-difference
   between two nearby actions at the same state; with sparse 0/1 reward the Q-values
   are small and the difference is smaller still — measured $q_{\text{int}}\sim10^{-3}$
   (median 0, mean $\approx5\!\times\!10^{-4}$). At a given state two reasonable
   actions have almost identical Q, so the signal is near-zero by construction.
4. **One-step and per-state, not per-outcome.** $\hat A$ scores the action at the
   instant of takeover; it says nothing about whether the intervention actually
   *changed the trajectory* (did the peg get inserted?). The informative label —
   the outcome after the takeover — is exactly what it does not use.
5. **Clipping throws away the majority of the data and the sign.**
   $q_{\text{int}}=\max(\hat A,0)$ discards the ~64 % negative steps, so a *harmful*
   intervention cannot be pushed below baseline, and the surviving ~36 % positives
   are a **biased, noisy subset** (the tail where the single $a_{\text{robot}}$ draw
   happened to be bad).
6. **Circularity / self-selection.** The critic being trained produces the score
   that selects its *own* training data (a feedback loop), and early in training the
   ensemble is noise — so the earliest, most influential priorities are driven by an
   untrained critic.
7. **Independent of critic quality.** Re-running on the **RQ4-fixed** ensemble
   (converged, operator-independent) left $q_{\text{int}}$ unchanged (still
   $\sim10^{-3}$, skill-blind, AUROC still $\approx0.18$). The defect is **intrinsic
   to the formulation**, not a symptom of a bad critic.

#### B. Flaws in how the score is *used* (priority denominator + gate)

8. **Buried by the additive floor.** In $p_i=(\varepsilon+|\delta|+\eta q)^{\alpha}$
   with `use_td_priority=False` the term $|\delta|$ is frozen at
   `per_delta_init`$=1.0$, so $\eta q\sim10^{-3}$ is lost inside $(1.05+q)^{0.6}$ —
   the realised replay boost was $\le\mathbf{1.03\times}$ (effectively **inert**).
9. **The standardisation *denominator* is tiny, noisy and non-stationary (the
   "small values / denominator" flaw).** The `per_standardize` remedy divides $q$ by
   a running scale $s=\overline{q_{+}}$ (the mean of positive $q$). But that
   denominator is itself $\sim10^{-3}$, estimated from the same clipped, noisy tail;
   it is **polluted by immature-critic noise early**, **drifts** as the critic
   changes, and (without an EMA) **never forgets**. Dividing a tiny, noisy numerator
   by a tiny, noisy denominator, $q/s$, is an **unstable ratio** — it can blow a
   meaningless $10^{-3}$ fluctuation up to an $O(1)$ "priority" purely from
   denominator noise, and is not reproducible across seeds / insertion orders. So
   the rescaling does not recover information; it mostly launders noise.
10. **$\alpha$-compression + no importance-sampling correction.** The exponent
    $\alpha=0.6$ compresses whatever spread survives, while the aggressive priorities
    it *does* produce **bias the value target** because there is no IS ($\beta$)
    re-weighting of the RL loss by default — strong prioritisation of a bad signal is
    worse than uniform.
11. **The disagreement gate $g(\sigma_Q)$ is relative, un-warmed, and possibly
    inverted.** $g(\sigma_Q)=1/\!\big(1+(\sigma_Q/\sigma_{\text{ref}})^2\big)$ with
    $\sigma_{\text{ref}}=\overline{\sigma_Q}$ (running mean), so $g\approx0.5$ on
    average and it **cannot** detect a *globally* immature ensemble (there is no
    warm-up on the quality path). Worse, the audit found $\sigma_Q$ *positively*
    associated with success — so the gate, which **down**-weights high $\sigma_Q$,
    may be pointing the **wrong way**.

#### C. Empirical verdicts

- **Anti-predictive.** AUROC$(q_{\text{int}},\text{episode success})=\mathbf{0.175}$
  — far *below* 0.5 — so prioritising replay by $q_{\text{int}}$ preferentially
  up-weights interventions from **failed** episodes. In training, `quality` was the
  **worst** arm (RQ3: SR 50.9 % vs 84 % baseline, ICC 0.887, paired $p=0.006$).
- **Not rescuable by a healthy critic** (flaw 7), nor by any **monotone rescaling**
  (flaws 8–10) — a rescale cannot create discrimination that is not in the raw signal.
- **The "fix" attempts and their verdicts.** Standardisation + warm-up + EMA + IS +
  refresh (RQ2 §18) removed the *instability* but not the inertness. A critic-free
  **behavioral** redesign looked promising live (AUROC 0.78) **but the leakage audit
  overturned it**: on the leakage-clean subset it is **0.499 (a coin flip)** — the
  apparent signal was takeover-*timing* leakage, not quality (handoff doc §2). So
  **no replay-priority intervention score survives** the controls; the counterfactual
  is the worst (inverted), the others are leakage / difficulty / noise.
- **The one survivor** is **ensemble disagreement $\sigma_Q$** (leakage-clean AUROC
  **0.849**), which is the *active-gate* trigger, not a quality score — hence the
  pivot to the active part.

> **Takeaway for the thesis.** Counterfactual-advantage intervention scoring is
> flawed on both sides of the subtraction: it compares the operator's action to a
> **single random policy sample** (not the value baseline), and it evaluates the
> operator's **off-distribution** action under an off-policy critic — yielding a
> signal that is tiny, mostly negative, and anti-aligned with outcome. Dividing that
> tiny signal by an equally tiny, noisy **denominator** does not rescue it. The defect
> is in the **numerator and the baseline**, independent of critic quality or
> rescaling; the signal is salvageable only by changing *what is measured* (an
> outcome/return-based advantage), and even the behavioral surrogate failed a leakage
> audit. The only intervention-time signal that survives is $\sigma_Q$.

---

## 5. End-to-end: one update step

```mermaid
flowchart TD
    ENS["Ensemble of K critics<br/>Q_1(s,a) … Q_K(s,a)"]
    ENS -->|"min over random subsample M"| TARGET["Bellman target y<br/>conservative (REDQ)"]
    ENS -->|"mean over K"| ACTOR["actor loss<br/>μ_Q − α·log π"]
    ENS -->|"std over K"| SIGMA["σ_Q disagreement"]
    SIGMA --> GATE["active gate<br/>A(s_t) &gt; τ_A → request operator"]
    ENS -->|"mean over K: a_H vs a_robot"| ADV["counterfactual Â<br/>→ quality weight q_int"]
```

---

## 6. What "REDQ" means and where it comes from

**REDQ** = *Randomized Ensembled Double Q-learning* (Chen et al., ICLR 2021). Its
core idea, borrowed here for the **target construction**, is:

1. keep an ensemble of $K$ critics;
2. for each TD target, sample a small random subset of size $M$;
3. back up against the **min** over that subset.

So instead of the fixed twin-critic min of SAC, you do a **random-subset min**
from a larger ensemble. In this repo:

- $K=$ `critic_ensemble_size` (default 10 for non-`hilserl` modes),
- $M=$ `critic_subsample_size` (default 2),
- the target is the subset-min at every update step.

Intuition: a **larger $K$** gives a better disagreement/uncertainty signal
$\sigma_Q$; a **small $M$** min keeps the target conservative (reduces
overestimation); and sampling is cheaper than a full min over all $K$. "REDQ-
style" here refers specifically to that target-update pattern (random subset +
min) sitting on top of the ensemble — the rest of the pipeline (actor mean,
$\sigma_Q$ trigger, counterfactual quality) is this project's own.

---

## 7. Structural tuning — making the `logged` ensemble converge (RQ4)

The per-mode defaults in [§1](#1-how-many-critics-does-each-mode-train)
($K=10$, $M=2$, per-member targets, bootstrap 0.8) are the **as-designed** REDQ
ensemble. An empirical study found that, on the cuboid peg-insertion task, this
default ensemble (`logged`) **hurts** relative to plain 2-critic `hilserl`, and a
targeted set of changes **recovers it to parity**. This section documents what was
changed and *why*; full results in
[docs/thesis/rq4_ensemble_convergence_and_qa_log.md](thesis/rq4_ensemble_convergence_and_qa_log.md).

### 7.1 The problem (RQ3)

With the defaults, `logged` (10-critic, uniform replay, no quality) vs plain
`hilserl` (2-critic):

| metric | `hilserl` (plain) | `logged` (default K10/M2) |
|---|---|---|
| mean autonomous SR | 86.7 % | **68.2 %** (−18.5 pp) |
| operator-dependence ICC | 0.027 | **0.743** |
| cells converged | 12/12 | **7/12 (58 %)** |

So the ensemble both **lowers success** and makes the outcome **strongly
operator-dependent**, and ~40 % of runs never reach the autonomous-success bar.

### 7.2 Root cause — REDQ min-Q pessimism

Insertion requires the policy to **press into contact** — a *risky* action. The
conservative **min-over-$M$ target** ([§2](#2-use-1--the-bellman-backup-min-over-a-random-subsample-redq))
systematically **under-values** that action (the worst-case critic in the subset
dominates the backup), so the policy avoids it, hovers, and never inserts
autonomously. The effect is worst for low-skill operators (more/longer
interventions, noisier critic), which is exactly why the **operator-dependence**
(ICC) explodes. A cold random-init ensemble and a high learning rate compound the
instability (the policy oscillates 0↔100 % between checkpoints).

### 7.3 The changes (before → after → why)

Only the `logged`/ensemble arm is changed; `hilserl` stays the untouched 2-critic
baseline. `critic_*` are mode-gated off for `hilserl`; `demo_pretrain` /
`learning_rate` are applied per-arm via the `method_overrides` campaign mechanism
so the baseline remains truly plain.

| parameter | default (RQ3) | **RQ4 fixed** | why |
|---|---|---|---|
| **$M$** `critic_subsample_size` | 2 (min of 2) | **1** (single random critic, **no min**) | *the key lever* — removes the min-Q pessimism that suppresses the "press" action |
| **$K$** `critic_ensemble_size` | 10 | **8** | mild; less compute/GPU + a slightly smaller subsample pool, still a genuine ensemble |
| `learning_rate` | 3e-4 | **1.5e-4** | damp the 0↔100 % checkpoint oscillation (smaller steps overshoot less) |
| `demo_pretrain(_steps)` | off (0) | **5000** | warm-start the cold ensemble on demos so it attempts insertion from step 1 |
| `critic_per_member_targets` | True | True (kept) | decorrelated targets keep $\sigma_Q$ epistemic |
| `critic_bootstrap_p` | 0.8 | 0.8 (kept) | per-member data diversity (bagging) |

With **$M=1$ and per-member targets**, each of the $K$ critics backs up against
**one independently-chosen member** — maximal decorrelation *and* no min-pessimism
(the `min` is over a single element, i.e. identity).

### 7.4 The result (RQ4)

The fixed 8-critic ensemble recovers to **statistical parity** with plain
HIL-SERL:

| metric | `hilserl` (plain) | `logged` default (RQ3) | **`logged` fixed (RQ4)** |
|---|---|---|---|
| mean autonomous SR | 84.2 % | 68.2 % | **82.3 %** (paired $p=0.30$, tie) |
| operator-dependence ICC | 0.000 | 0.743 | **0.000** (dependence eliminated) |
| cells converged | 16/18 | 7/12 | **16/18 (89 %)** |

So the ensemble's operator-dependence and non-convergence were **fixable** (an
artifact of min-Q pessimism + cold start + high LR), **not intrinsic** to using a
critic ensemble — the fixed ensemble even beats plain HIL-SERL on expert /
intermediate operators (remaining weakness: novice stability). *Attribution
caveat:* four factors changed at once; $M{:}2\to1$ is the prime suspect but a
one-factor sweep is future work.

### 7.5 New knobs added for this study

- `--critic_subsample_size` (train + campaign) — independent $M$ override (was
  previously coupled to $K$); clamped to $M\le K$.
- `--quality_score_mode {counterfactual,behavioral}` (see [§4.2](#42-known-problems-with-the-counterfactual-advantage-score-important)).
- `method_overrides:` (campaign YAML) — per-arm overrides so a baseline can opt
  out of a campaign-wide fix (e.g. keep `hilserl` un-pretrained).

---

## 8. Quick reference

- **`hilserl` = 2 critics, twin-critic min, no subsample.** Ensemble modes
  (`logged`/`active`/`quality`/`aqi`) = $K=10$, $M=2$ random-subset min (REDQ).
- **Three aggregations:** min-of-subsample (critic target), mean (actor),
  std (trigger $\sigma_Q$).
- **`active`-only is still $K=10$** — uncertainty-only is a `trigger_terms`
  choice, not a smaller ensemble.
- **Per-member targets + persistent bootstrap masks** decorrelate the members so
  $\sigma_Q$ is genuinely epistemic.
- **$\sigma_Q$ and $\hat A$ carry no gradients** — they drive the request gate and
  the quality-weighted replay/loss only.

### See also

- [aqi_walkthrough.md](aqi_walkthrough.md) — the full acquisition score $A(s_t)$,
  the quality module, and the composable trigger/quality ablations.
- [methods.md](methods.md) — how the modes are used in the operator-dependency
  study.
- [dependency_analysis.md](dependency_analysis.md) — how the trained policies are
  compared.

### Where the evidence lives (reading guide)

Read these in order for the full ensemble + quality-score story:

1. **[thesis/rq3_structural_ablation_and_qa_log.md](thesis/rq3_structural_ablation_and_qa_log.md)** —
   proves the *default* 10-critic ensemble hurts (SR −18.5 pp, ICC 0.03→0.74) and
   that quality replay hurts most; motivates §4.2 and §7 here.
2. **[thesis/rq4_ensemble_convergence_and_qa_log.md](thesis/rq4_ensemble_convergence_and_qa_log.md)** —
   the **structural fixes** (§2, §9 before→after tables = source for §7 here), the
   result (§10), the quality-signal diagnostic (§11), and the **behavioral score
   redesign** (§12 = source for §4.2 here).
3. **[thesis/rq2_quality_replay_and_qa_log.md](thesis/rq2_quality_replay_and_qa_log.md)** —
   the original quality-replay investigation, the "negligible score" diagnosis,
   and the full critique (§7/§10/§16/§18).
4. **[quality_signal_audit.md](quality_signal_audit.md)** — the AUROC/audit tooling
   used to reach the §4.2 verdict.

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:B1 START -->
### Every run: Structural ablation: HIL-SERL, first ensemble, critics' score

*36 runs, 36 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![HIL-SERL, the first ensemble, and the ensemble with the critics' score](thesis/figures/curves/B1.png)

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

<!-- RUNS:B2 START -->
### Every run: Ensemble convergence: fixed ensemble against HIL-SERL

*36 runs, 36 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](thesis/learning_curves.md))

![HIL-SERL and the fixed ensemble](thesis/figures/curves/B2.png)

*HIL-SERL and the fixed ensemble (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.51 learner updates per environment step (checkpoint steps are learner steps, not environment steps); logged start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps) — set in `examples/campaigns/rq4_ensemble_convergence.yaml`, not recorded in this era's run command. Checkpoints are saved every 1 000 learner steps and all of them (no limit in the run command; the trainer keeps up to 100) are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 17 (range 9–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 18 | 84 % | 52 %–100 % | 89 % | 19 % | 52 % | 18 614 |
| fixed ensemble (K 8, M 1, warm start, LR/2) (`logged`) | 18 | 82 % | 4 %–100 % | 89 % | 11 % | 54 % | 20 179 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| fixed ensemble (K 8, M 1, warm start, LR/2) vs HIL-SERL | 18 | 10 / 5 / 3 | -1.9 pp | 0.302 | 0.626 | +3.7 pp (dropped nov02 s0: -96.3 pp) | no difference: under 3 pp on average |
| fixed ensemble (K 8, M 1, warm start, LR/2) vs HIL-SERL (experts and intermediates) | 12 | 7 / 2 / 3 | +6.5 pp | 0.180 | 0.086 | +4.7 pp (dropped int00 s1: +25.9 pp) | within noise: smaller than the seed-to-seed spread |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| fixed ensemble (K 8, M 1, warm start, LR/2) vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/81, exp02 s0: 100/81, exp02 s1: 96/96, int00 s0: 89/100, int00 s1: 89/63, int01 s0: 100/81, int01 s1: 85/96, int02 s0: 85/74, int02 s1: 96/93, nov00 s0: 100/89, nov00 s1: 15/52, nov01 s0: 74/67, nov01 s1: 48/85, nov02 s0: 4/100, nov02 s1: 100/59 |
| fixed ensemble (K 8, M 1, warm start, LR/2) vs HIL-SERL (experts and intermediates) | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/81, exp02 s0: 100/81, exp02 s1: 96/96, int00 s0: 89/100, int00 s1: 89/63, int01 s0: 100/81, int01 s1: 85/96, int02 s0: 85/74, int02 s1: 96/93 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 18 | 16 | 27 100 | 20 487–37 169 | ≥ 29 075 | expert 28 786 (5/6), intermediate 26 088 (6/6), novice 27 934 (5/6) |
| fixed ensemble (K 8, M 1, warm start, LR/2) (`logged`) | 18 | 16 | 33 287 | 25 000–39 509 | ≥ 33 314 | expert 33 900 (6/6), intermediate 32 674 (6/6), novice 31 979 (4/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| fixed ensemble (K 8, M 1, warm start, LR/2) vs HIL-SERL | 18 | 6 / 11 / 1 | 2 / 2 | −4 239 | 0.332 | 0.027 | −3 686, p 0.454 (dropped int02 s1: −13 641) | not distinguishable |
| fixed ensemble (K 8, M 1, warm start, LR/2) vs HIL-SERL (experts and intermediates) | 12 | 4 / 8 / 0 | 0 / 1 | −4 539 | 0.388 | 0.064 | −3 712, p 0.549 (dropped int02 s1: −13 641) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_exp00_s0` | expert | 0 | 96 % | 100 % | `00000084989` (1 000–10 774) | converged at 24 470 (mini-eval) | 24 470 | 24 471 | 64 % | 513 | 16 781 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `000000008685999` (1 000–14 280) | converged at 32 307 (mini-eval) | 32 307 | 32 308 | 60 % | 636 | 20 117 |  |
| `hilserl_exp01_s0` | expert | 0 | 100 % | 100 % | `000000151999` (1 000–11 553) | converged at 26 273 (mini-eval) | 26 273 | 26 274 | 59 % | 491 | 18 127 |  |
| `hilserl_exp01_s1` | expert | 1 | 81 % | 100 % | `000000126589` (1 000–11 730) | converged at 26 692 (mini-eval) | 26 692 | 26 693 | 63 % | 532 | 15 392 |  |
| `hilserl_exp02_s0` | expert | 0 | 81 % | 100 % | `000000000010214499` (1 000–17 680) | budget reached, not converged | not converged (> 40 000) | 39 710 | 62 % | 766 | 28 518 |  |
| `hilserl_exp02_s1` | expert | 1 | 96 % | 100 % | `00003777939899` (1 000–13 633) | converged at 30 880 (mini-eval) | 30 880 | 30 881 | 59 % | 582 | 14 999 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000000036999` (1 000–13 175) | converged at 29 879 (mini-eval) | 29 879 | 29 880 | 47 % | 317 | 15 276 |  |
| `hilserl_int00_s1` | intermediate | 1 | 63 % | 11 % | `000004230791` (1 000–11 207) | converged at 25 605 (mini-eval) | 25 605 | 25 606 | 50 % | 295 | 19 955 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int01_s0` | intermediate | 0 | 81 % | 67 % | `000031316976` (1 000–11 428) | converged at 25 986 (mini-eval) | 25 986 | 25 987 | 48 % | 281 | 17 184 |  |
| `hilserl_int01_s1` | intermediate | 1 | 96 % | 89 % | `000034008998` (1 000–11 489) | converged at 26 191 (mini-eval) | 26 191 | 26 192 | 47 % | 280 | 19 101 |  |
| `hilserl_int02_s0` | intermediate | 0 | 74 % | 100 % | `00100101000071569` (1 000–16 428) | converged at 37 169 (mini-eval) | 37 169 | 37 170 | 61 % | 480 | 14 967 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int02_s1` | intermediate | 1 | 93 % | 100 % | `00010000889` (1 000–10 890) | converged at 24 505 (mini-eval) | 24 505 | 24 506 | 51 % | 291 | 17 486 |  |
| `hilserl_nov00_s0` | novice | 0 | 89 % | 56 % | `0000002007985` (1 000–12 047) | converged at 27 495 (mini-eval) | 27 495 | 27 496 | 42 % | 180 | 22 184 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov00_s1` | novice | 1 | 52 % | 89 % | `000000010000131608` (1 000–17 651) | budget reached, not converged | not converged (> 40 000) | 39 857 | 49 % | 289 | 31 615 | best window and last checkpoint differ by 37 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov01_s0` | novice | 0 | 67 % | 89 % | `000000828` (1 000–8 886) | converged at 20 487 (mini-eval) | 20 487 | 20 488 | 43 % | 148 | 16 087 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov01_s1` | novice | 1 | 85 % | 100 % | `000000000959` (1 000–11 706) | converged at 26 705 (mini-eval) | 26 705 | 26 706 | 39 % | 163 | 22 463 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov02_s0` | novice | 0 | 100 % | 100 % | `0000000000999` (1 000–12 468) | converged at 28 373 (mini-eval) | 28 373 | 28 374 | 40 % | 175 | 23 555 |  |
| `hilserl_nov02_s1` | novice | 1 | 59 % | 100 % | `00000100207169` (1 000–13 599) | converged at 30 328 (mini-eval) | 30 328 | 30 329 | 50 % | 231 | 24 494 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `logged_exp00_s0` | expert | 0 | 100 % | 100 % | `0000000020000070979999` (1 000–21 810) | converged at 36 748 (mini-eval) | 36 748 | 36 749 | 54 % | 661 | 21 589 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 661 takeovers logged; 460 flagged by the filters but kept (this mode only logs them); by outcome_filter 314, safety_veto 146 |
| `logged_exp00_s1` | expert | 1 | 100 % | 100 % | `00000000032017879999` (1 000–19 200) | converged at 31 041 (mini-eval) | 31 041 | 31 042 | 62 % | 626 | 21 114 | 626 takeovers logged; 462 flagged by the filters but kept (this mode only logs them); by outcome_filter 342, safety_veto 120 |
| `logged_exp01_s0` | expert | 0 | 100 % | 100 % | `0000000010327799999999` (1 000–21 346) | converged at 35 673 (mini-eval) | 35 673 | 35 674 | 57 % | 668 | 10 670 | 668 takeovers logged; 425 flagged by the filters but kept (this mode only logs them); by outcome_filter 286, safety_veto 139 |
| `logged_exp01_s1` | expert | 1 | 100 % | 100 % | `000000000000002838999` (1 000–20 642) | converged at 34 278 (mini-eval) | 34 278 | 34 279 | 59 % | 679 | 23 425 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 679 takeovers logged; 522 flagged by the filters but kept (this mode only logs them); by outcome_filter 399, safety_veto 123 |
| `logged_exp02_s0` | expert | 0 | 100 % | 100 % | `000000003004229899999` (1 000–20 312) | converged at 33 521 (mini-eval) | 33 521 | 33 522 | 62 % | 670 | 9 455 | 670 takeovers logged; 501 flagged by the filters but kept (this mode only logs them); by outcome_filter 345, safety_veto 156 |
| `logged_exp02_s1` | expert | 1 | 96 % | 100 % | `00000000000060125989` (1 000–19 238) | converged at 31 207 (mini-eval) | 31 207 | 31 208 | 62 % | 585 | 21 738 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 585 takeovers logged; 478 flagged by the filters but kept (this mode only logs them); by outcome_filter 332, safety_veto 146 |
| `logged_int00_s0` | intermediate | 0 | 89 % | 100 % | `000000000004789699` (1 000–17 374) | converged at 27 278 (mini-eval) | 27 278 | 27 279 | 50 % | 308 | 18 581 | 308 takeovers logged; 225 flagged by the filters but kept (this mode only logs them); by outcome_filter 150, safety_veto 75 |
| `logged_int00_s1` | intermediate | 1 | 89 % | 100 % | `000000000000085658879` (1 000–20 208) | converged at 33 540 (mini-eval) | 33 540 | 33 541 | 52 % | 398 | 19 450 | 398 takeovers logged; 323 flagged by the filters but kept (this mode only logs them); by outcome_filter 228, safety_veto 95 |
| `logged_int01_s0` | intermediate | 0 | 100 % | 100 % | `00010000000016719999` (1 000–19 455) | converged at 31 807 (mini-eval) | 31 807 | 31 808 | 50 % | 352 | 14 239 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 352 takeovers logged; 279 flagged by the filters but kept (this mode only logs them); by outcome_filter 197, safety_veto 82 |
| `logged_int01_s1` | intermediate | 1 | 85 % | 100 % | `00000000000000645358959` (1 000–22 950) | converged at 39 509 (mini-eval) | 39 509 | 39 510 | 55 % | 482 | 21 516 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 482 takeovers logged; 407 flagged by the filters but kept (this mode only logs them); by safety_veto 119, outcome_filter 288 |
| `logged_int02_s0` | intermediate | 0 | 85 % | 89 % | `00000000000000000788` (1 000–19 373) | converged at 31 681 (mini-eval) | 31 681 | 31 682 | 55 % | 381 | 21 634 | 381 takeovers logged; 343 flagged by the filters but kept (this mode only logs them); by outcome_filter 260, safety_veto 83 |
| `logged_int02_s1` | intermediate | 1 | 96 % | 100 % | `00000200000356845099899` (1 000–22 373) | converged at 38 146 (mini-eval) | 38 146 | 38 147 | 57 % | 483 | 17 945 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 483 takeovers logged; 421 flagged by the filters but kept (this mode only logs them); by outcome_filter 304, safety_veto 117 |
| `logged_nov00_s0` | novice | 0 | 100 % | 100 % | `00000000000002999` (1 000–16 255) | converged at 25 000 (mini-eval) | 25 000 | 25 001 | 43 % | 164 | 19 722 | 164 takeovers logged; 153 flagged by the filters but kept (this mode only logs them); by outcome_filter 132, safety_veto 21 |
| `logged_nov00_s1` | novice | 1 | 15 % | 44 % | `000000000010000001000004` (1 000–23 020) | budget reached, not converged | not converged (> 40 000) | 39 975 | 52 % | 304 | 39 933 | 304 takeovers logged; 302 flagged by the filters but kept (this mode only logs them); by outcome_filter 267, safety_veto 35 |
| `logged_nov01_s0` | novice | 0 | 74 % | 78 % | `00110000030014100587` (1 000–19 105) | converged at 30 905 (mini-eval) | 30 905 | 30 906 | 47 % | 218 | 4 214 | 218 takeovers logged; 213 flagged by the filters but kept (this mode only logs them); by outcome_filter 165, safety_veto 48 |
| `logged_nov01_s1` | novice | 1 | 48 % | 89 % | `00000000000000058` (1 000–16 994) | converged at 26 263 (mini-eval) | 26 263 | 26 264 | 46 % | 187 | 20 179 | best window and last checkpoint differ by 41 pp; 187 takeovers logged; 179 flagged by the filters but kept (this mode only logs them); by outcome_filter 156, safety_veto 23 |
| `logged_nov02_s0` | novice | 0 | 4 % | 0 % | `000000000000000000001000` (1 000–23 029) | budget reached, not converged | not converged (> 40 000) | 39 757 | 54 % | 326 | – | no success without help in training; 326 takeovers logged; 322 flagged by the filters but kept (this mode only logs them); by outcome_filter 275, safety_veto 47 |
| `logged_nov02_s1` | novice | 1 | 100 % | 100 % | `00000000000000000999` (1 000–19 963) | converged at 33 053 (mini-eval) | 33 053 | 33 054 | 52 % | 260 | 28 785 | 260 takeovers logged; 254 flagged by the filters but kept (this mode only logs them); by outcome_filter 212, safety_veto 42 |

<!-- RUNS:B2 END -->
