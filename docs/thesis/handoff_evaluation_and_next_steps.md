# Handoff evaluation + quality-score verdict + active-part kickoff (2026-09-30)

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Asking: validity of the critics' disagreement:** 9 runs, all with a result. Ruler by tier: expert 99 %, intermediate 89 %, novice 56 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 8 of 9 valid runs converged; median by tier: expert 35 225, intermediate 32 894, novice 24 878. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Asking: first experiment (fixed threshold):** 72 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: random requests vs operator decides (fixed ensemble) (-22.0 pp, 2/13/3). Driven by a single pair (shrinks or reverses without it): robot asks vs operator decides (fixed ensemble) (-7.4 pp, 5/8/5). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 40 of 72 valid runs converged; robot asks vs operator decides (fixed ensemble) later in 14 of 18 pairs (p 0.031); robot asks, louder trigger vs operator decides (fixed ensemble) later in 15 of 18 pairs (p < 0.001); 2 of 4 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 22 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).

**Learning curves** (how to read them: [learning_curves.md](learning_curves.md))

![Asking: validity of the critics' disagreement, by operator skill](figures/curves/D1.png)

*Asking: validity of the critics' disagreement, by operator skill (first machine, original platform; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Asking: first experiment (fixed threshold)](figures/curves/D2.png)

*Asking: first experiment (fixed threshold) (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*
<!-- RUNS-SUMMARY END -->

<!-- status-2026-11-27 -->
> **Record of 30 Sep 2026, kept as written.** Its next steps were carried out or superseded; the current state is in `README.md` of this folder.

**Author of this note:** on-machine session, at the thesis author's request.
**Scope:** (1) evaluate the `handoff/` experiment bundle against the real repo/data;
(2) finish the quality-score testing; (3) start verifying/evaluating the **active
part (ensemble disagreement)**. The handoff's own experiment plan is treated as a
*hint only*, per the author's instruction.

> **One-line result:** the quality-score thread is **finished with a clean negative
> result** — no replay-priority intervention score survives the leakage/difficulty
> checks — and the one signal that *does* survive is **ensemble disagreement σ_Q**,
> so the thesis energy now moves to the **active gate** (a validity run is already
> launched).

---

## 1. Is the handoff helpful? (evaluation)

The `handoff/` bundle (10 patches) is **already applied and verified** on this
machine ([docs/handoff_implementation_summary.md](handoff_implementation_summary.md))
— code, configs, docs and tests are live. It is a well-designed, pre-registered
program. Verdict per piece, against the two goals (finish quality; start active):

| piece | serves | verdict |
|---|---|---|
| **0003** quality-signal audit + `quality_behavioral_terms` | quality validity (RQ2) | **Essential** — it is what settled the behavioral-score question below |
| **0010** CF diagnostics + **simulator ground truth** (`op_z_task`, true lateral/jam) | quality labels **and** the active-gate label | **Essential** — the only timing-free label; drives the active run |
| **0005** quality scores v2 (`hindsight`/`progress`/`outcome`/`uniform`) + configs | quality alternatives | **High**, but see §2 — most fail the audit; keep `uniform` as a control |
| **0002** named `arms:` + `rq4_attribution_sweep.yaml` | infra + RQ4 attribution | **Essential enabler** |
| **0007** roster fix + `roster_audit.py` | reproducibility (F1) | **Ran it** — all campaigns clean (§2) |
| **0001** E2HiL, **0004** HiRIL baselines | ultimate goal (vs prior HiL methods) | **Later**; HiRIL blocked on a trigger decision (F2) |
| **0006/0008/0009** cluster/comments/reuse | infra | enablers |

**Net:** helpful, but as *tools + labels*, not as a rigid plan. The single most
valuable contribution is the **leakage audit (0003) + ground truth (0010)**, which
turned an ambiguous quality result into a decisive one.

---

## 2. Stage-0 verification (read-only) — what was run and found

### 2.1 Roster audit (F1) — PASS
`roster_audit.py` on `rq4_ensemble_convergence`, `quality_behavioral_diag`,
`quality_on_rq4_diag`: **all consistent** (0 cells trained against a different
operator than their demos; 0 roster rewrites). So RQ4 and the quality diagnostics
are valid at the operator level — no F1 corruption.

### 2.2 Quality-signal audit — the behavioral score was TIMING LEAKAGE
`quality_signal_audit.py --campaign runs/quality_behavioral_diag` (1106 segments,
252 from successful episodes). AUROC vs episode success, with the leakage-clean
column = takeovers the operator actually **handed back** (not ended by the `d_max`
cap or the episode end):

| score | all | **clean (handback only)** | time-strat | window-clean | verdict |
|---|---|---|---|---|---|
| `a_hat` (counterfactual) | 0.148 | 0.147 | 0.170 | 0.170 | **inverted** (confirms RQ4 §11) |
| **B = behavioral** z(dV)−z(t)−z(F) | 0.725 | **0.499** | 0.714 | 0.680 | **leakage — no clean signal** |
| B without `t_int` | 0.632 | 0.490 | 0.654 | 0.522 | no clean signal |
| `d_value` | 0.640 | 0.526 | 0.674 | 0.523 | mostly leakage |
| `a_hind` (hindsight) | 0.628 | — | — | **0.521** | difficulty, not quality (r=−0.81 with V(onset)) |
| `d_progress_post` | 0.472 | 0.417 | — | 0.481 | noise |
| `-t_int` alone | 0.704 | 0.558 | 0.684 | 0.731 | timing |
| `-start_step` (time only) | **0.825** | 0.694 | 0.568 | 0.807 | **pure timing beats every score** |
| **`σ_Q` (ensemble disagreement)** | **0.827** | **0.849** | **0.812** | **0.803** | **survives — the standout** |

**Why the behavioral score failed:** 61% of takeovers end exactly at the tier-fixed
`d_max` cap; `t_int / cap = 0.80` for every tier; `corr(mean t_int, cap) = 1.00`.
So `t_int` just re-encodes the operator's tier and *when* in the episode the
takeover happened, and late takeovers fail. On the clean subset the behavioral
score is **0.499 = a coin flip**. The earlier "AUROC 0.78" was a timing artifact of
the synthetic operator's handback rule.

**The one exception:** `σ_Q` stays at **0.849 on the clean subset** and holds under
time- and difficulty-stratification — it is *not* a timing artifact.

---

## 3. Verdict on the quality part (finished)

**RQ2 (which intervention property predicts help/harm): answered — negatively, and
that is a legitimate thesis result.** On this task + synthetic operator, **no tested
replay-priority quality score carries information about intervention value once
timing and state-difficulty are controlled for:**
- counterfactual Q-gap `A_hat` — *inverted* (off-distribution asymmetry, RQ4 §11–12);
- behavioral composite — *timing leakage* (clean 0.499);
- hindsight — *state difficulty*, not correction quality (r=−0.81 with V(onset), window-clean 0.52);
- progress — *noise* (0.47).

So prioritising replay by any of these is not expected to help — consistent with
RQ2/RQ3's empirical losses. **Recommendation:** do **not** launch the large
`rq5_quality_score_ext` / `rq5_quality_imitation` SR campaigns as headline results;
if run at all, run them only to *demonstrate the null* (and keep the `uniform`
machinery control to show the PER machinery itself is neutral). The quality story
for the thesis is the **diagnosis + the negative result**, already documented in
[critic_ensemble.md §4.2](critic_ensemble.md) and the rq2/rq3/rq4 logs.

---

## 4. Active part (ensemble disagreement) — kicked off

The audit hands us the pivot on a plate: **σ_Q is the only intervention-time signal
that predicts outcome without leakage (clean AUROC 0.849).** σ_Q is exactly the
**active gate's trigger**, so this is where the operator-dependence reduction should
come from — and it aligns with the thesis's ultimate goal (active querying + the
ensemble).

### 4.1 What was launched
`examples/campaigns/active_validity.yaml` → `runs/active_validity`
(`active_val.service`, OOM-protected, wandb off):
- `active` mode, **`trigger_terms: [uncertainty]`** (pure σ_Q), `combiner: max`,
  `query_behavior: continue` (request is a cue → clean autonomous SR);
- the **RQ4 fixed-ensemble base** (K=8, M=1, per-member, warm-start 5000, LR 1.5e-4)
  so σ_Q is epistemic;
- **`quality_cf_diag: true`** → logs the **simulator ground truth** (`op_z_task`,
  true lateral error, jam) per step = a **timing-free** label, unlike episode success;
- 3 operators/tier × 3 tiers × 1 seed = **9 cells**.

### 4.2 The question it answers (RQ3, validity)
Does the disagreement trigger σ_Q — and the full acquisition score A(s_t) — actually
fire when the operator is **genuinely in trouble** (ground truth), not merely late in
the episode? Measured as AUROC/ECE of σ_Q and A(s_t) vs the ground-truth trouble
label, pooled + per tier + time-stratified.

### 4.3 Caveats to keep honest
- The 0.849 above is vs **episode success** (survives stratification, but still not
  the physical label). The launched run fixes this by logging the **ground truth**.
- σ_Q's per-tier means are nearly flat (0.010/0.009/0.009) yet its AUROC is high →
  its power is **within-episode/temporal**, not a skill-tier effect. The
  ground-truth, time-stratified audit will show whether that is real signal.
- **Gate-direction check:** higher σ_Q correlated with success here; the gate
  `g(σ_Q)=1/(1+(σ_Q/σ_ref)²)` *down*-weights high σ_Q. Whether the request/using
  direction is correct must be checked against the ground truth (possible inversion,
  flagged in [critic_ensemble.md §4.2](critic_ensemble.md)).

### 4.4 Next actions (active)
1. **Build the active audit** (analogue of `quality_signal_audit.py`): read the
   per-step σ_Q, A(s_t), request flag and the `gt_*` fields from
   `runs/active_validity/aqi_logs/*/steps.jsonl`; report AUROC/ECE of σ_Q and A(s_t)
   vs ground-truth trouble, per tier + time-stratified, and the request precision/recall.
2. **Read it early** — the signal accrues from the first post-warmup episodes, so we
   can judge validity before the 9 cells finish.
3. **If valid → the active training effect:** `active` vs `logged` vs `aqi` on the
   fixed base (ICC, novice SR, intervention rate). If not valid → that is the RQ3
   answer and we report it.

---

## 5. Monitoring & control

```bash
systemctl --user status active_val.service          # active-validity run
tail -f runs/active_validity.out
find runs/active_validity/checkpoints -maxdepth 2 -name .done | wc -l   # done/9
systemctl --user stop active_val.service            # stop
```

## 6. Files
- Audit output: `runs/quality_behavioral_diag/report/quality_audit/summary.md`.
- Active run: `examples/campaigns/active_validity.yaml` → `runs/active_validity/`.
- Quality verdict context: [critic_ensemble.md §4.2/§7](critic_ensemble.md),
  [thesis/rq4_ensemble_convergence_and_qa_log.md](thesis/rq4_ensemble_convergence_and_qa_log.md) §11–§12.
- Handoff tools: `examples/{quality_signal_audit,cf_score_analysis,roster_audit}.py`.

---

## 7. Quality score — consolidated verdicts (everything, in one place)

The complete, final position on the intervention-quality score, across RQ2/RQ3/RQ4
and the 2026-09-30 leakage audit:

| score / claim | measured | verdict |
|---|---|---|
| **counterfactual** `A_hat = μQ(a_H) − μQ(a_robot)` | AUROC 0.175 (all), 0.147 (clean) | **inverted** — off-policy critic under-values the off-distribution `a_H`; 64% of `A_hat` negative (RQ4 §11) |
| standardising / warm-up / IS / EMA on `A_hat` | still inert / still hurts | rescaling cannot fix a signal that isn't there (RQ2 §7/§18) |
| **behavioral** `z(dV) − z(t_int) − z(f_peak)` | 0.78 live → **0.499 clean** | **timing leakage**, not signal — `t_int ≈ 0.80·d_max(tier)`, `corr(t_int,cap)=1.00`; pure time beats it (RQ4 §12 CORRECTED) |
| behavioral without `t_int` | 0.490 clean | no signal |
| **hindsight** (n-step advantage over V) | 0.52 window-clean, r=−0.81 with V(onset) | measures **state difficulty**, not correction quality |
| **progress** (Δ insertion depth) | 0.47 | **noise** |
| `d_value` | 0.526 clean | mostly leakage |
| quality-prioritised replay (RQ3, extended) | SR 50.9% vs hilserl 84%, ICC 0.887, paired p=0.006 | **hurts** and is the most operator-dependent arm |
| **overall RQ2 answer** | — | **No tested replay-priority intervention score predicts help/harm once timing and state-difficulty are controlled.** A legitimate negative thesis result. |
| **the exception: `σ_Q`** (ensemble disagreement) | clean AUROC **0.849**, time-strat 0.812, diff-strat 0.791 | **survives every leakage/difficulty control** → the active gate is where the signal is |

**Consequences for the thesis writeup:**
- Report the quality thread as **diagnosis → negative result** (the score is the
  problem, not the critic or the rescaling). Sources: [critic_ensemble.md §4.2](critic_ensemble.md),
  rq2/rq3/rq4 logs, and this audit.
- Do **not** present the behavioral score as a fix (it's leakage). The RQ4 §12
  correction banner now says so.
- The large `rq5_quality_score_ext` / `rq5_quality_imitation` SR campaigns are
  **not worth running as headline results**; if run, only to demonstrate the null,
  keeping the `uniform` machinery control. This is the "treat the handoff plan as a
  hint" call — skip the expensive quality SR grid, pivot the compute to the active
  part.

---

## 8. Active learning — the plan (what to run to get an evaluable result)

The audit makes the active gate the obvious next focus, and σ_Q's survival is the
positive lead the whole project has been missing. The plan mirrors the quality
program's discipline (cheap validity gate → payoff campaign), but on the trigger.

### A1 — Trigger validity (**RUNNING**: `active_validity.yaml`, `runs/active_validity`)
Does σ_Q / the acquisition score `A(s_t)` fire when the operator is **physically in
trouble**, using the simulator ground truth (`op_z_task`, `gt_lat_err_mm`,
`gt_jammed`) as a **timing-free** label — the thing the quality audit lacked?
- `active` mode, `trigger_terms: [uncertainty]`, `quality_cf_diag: true`, RQ4 base,
  9 cells (3 ops/tier × 1 seed).
- **Analyzer (built, ready):** `examples/active_signal_audit.py` — reads the per-step
  `steps.jsonl` (`sigma_q`, `a_score`, `request`, `gt_*`, `op_z_task`) and reports
  AUROC of σ_Q / `A(s_t)` vs the physical trouble and the operator's own trouble
  estimate, **per tier + time-stratified**, plus request **precision/recall** and a
  **gate-direction** check (AUROC < 0.5 ⇒ the gate is inverted).
- **Read it early** — σ_Q accrues from the first post-warm-up episodes; run
  `./.venv/bin/python examples/active_signal_audit.py --campaign runs/active_validity`
  as soon as a couple of cells have `steps.jsonl`.

**Go/no-go (commit before looking):** the trigger is **valid** if AUROC(σ_Q,
physical trouble) ≥ 0.65 pooled, ≥ 0.60 time-stratified, and > 0.55 in ≥ 2/3 tiers,
in the **correct direction**. If AUROC < 0.5, the gate is inverted — flip the
request direction / the gate `g(σ_Q)` before A3 (this is the open concern flagged in
[critic_ensemble.md §4.2](critic_ensemble.md)).

### A2 — Gate calibration / direction (same data, no new run)
From A1's output: is the **request** well-targeted (precision/recall vs trouble), and
is `g(σ_Q)=1/(1+(σ_Q/σ_ref)²)` pointing the right way? If σ_Q is *positively*
associated with trouble, the current gate (which down-weights high σ_Q in the quality
path) is backwards; the **request** path (ask when σ_Q high) is the correct use and is
what A3 tests. Decide the τ_A threshold from the precision/recall table.

### A3 — Trigger training effect (**PREPARED, gated**: `active_effect.yaml`)
Does gating interventions by σ_Q **reduce operator-dependence / help the novice
tier** vs no gate? This is the active analogue of RQ4's parity result and the
thesis's RQ3/RQ5 payoff.
- Arms: `logged` (operator's own monitor, no gate) vs `active` (σ_Q gate). RQ4 base,
  **36 cells** (3 ops/tier × 2 seeds). `quality_cf_diag` stays on to grow the trigger
  audit sample.
- Endpoints: autonomous SR + **ICC** + per-tier gradient (does the gate flatten
  operator dependence, especially the weak novice tier?); **intervention rate** +
  request precision/recall (is help better-targeted?).
- **Launch only if A1 passes.** Command in the config header (wandb online, group
  `active_effect`).

### A4 — (Could) threshold / behaviour ablation
τ_A sweep and `query_behavior: continue` vs `pause`, if A3 shows an effect and time
allows. Uses the `arms:` infra (patch 0002).

### The mode ladder (ultimate goal, later)
Once the gate is validated and its effect measured, the full thesis comparison is the
ladder on the fixed base: `hilserl` → `logged` → `active` → `aqi`, plus the external
baselines `e2hil` / `hiril` (handoff 0001/0004). Since quality is dead, `aqi` is
expected to ≈ `active` (the gate carries it); run it to confirm, not to hope.

### What to run, in order

| step | what | cost | gate |
|---|---|---|---|
| **now** | `active_signal_audit.py` on `runs/active_validity` as cells land | minutes | — |
| A1 | let `active_validity` finish (9 cells) | ~hrs | trigger valid? |
| A3 | launch `active_effect.yaml` (36 cells) | ~day | only if A1 passes |
| A4 | τ_A / query-behaviour ablation | ~day | only if A3 shows an effect |
| ladder | `hilserl/logged/active/aqi` (+ e2hil/hiril) | multi-day | for the final chapter |

**Next experiment right now:** nothing new to launch — `active_validity` is running;
the immediate action is to **run `active_signal_audit.py`** on it the moment
`steps.jsonl` appears, apply the A1 go/no-go, and (if it passes) launch
`active_effect.yaml`.

### New files created for the active part
- `examples/active_signal_audit.py` — the trigger-validity analyzer (AUROC/ECE/
  precision-recall of σ_Q & `A(s_t)` vs ground truth).
- `examples/campaigns/active_validity.yaml` — A1 (running).
- `examples/campaigns/active_effect.yaml` — A3 (prepared, gated on A1).

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-02); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:D1 START -->
### Every run: Asking: validity of the critics' disagreement

*9 runs, 9 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.60 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 20 (range 16–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| active (`active`) | 9 | 81 % | 26 %–100 % | 91 % | – | 9 % | 23 038 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| active (`active`) | 9 | 8 | 32 894 | 23 382–38 179 | ≥ 32 950 | expert 35 225 (2/3), intermediate 32 894 (3/3), novice 24 878 (3/3) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `active_exp00_s0` | expert | 0 | 96 % | 100 % | `02000010000030979989` (1 000–19 394) | converged at 31 606 (mini-eval) | 31 606 | 31 607 | 16 % | 433 | 15 715 | 433 takeovers logged; 96 % requested; 238 flagged by the filters but kept (this mode only logs them); by outcome_filter 205, safety_veto 33 |
| `active_exp01_s0` | expert | 0 | 100 % | 100 % | `000000000000040298999999` (1 000–23 282) | budget reached, not converged | not converged (> 40 000) | 39 989 | 17 % | 575 | 23 272 | 575 takeovers logged; 94 % requested; 239 flagged by the filters but kept (this mode only logs them); by outcome_filter 193, safety_veto 46 |
| `active_exp02_s0` | expert | 0 | 100 % | 100 % | `000000000001000778999` (1 000–20 934) | converged at 35 225 (mini-eval) | 35 225 | 35 226 | 15 % | 432 | 25 258 | 432 takeovers logged; 95 % requested; 272 flagged by the filters but kept (this mode only logs them); by outcome_filter 222, safety_veto 50 |
| `active_int00_s0` | intermediate | 0 | 74 % | 89 % | `00000000000000208758` (1 000–19 674) | converged at 32 894 (mini-eval) | 32 894 | 32 895 | 8 % | 196 | 25 776 | 196 takeovers logged; 79 % requested; 155 flagged by the filters but kept (this mode only logs them); by outcome_filter 124, safety_veto 31 |
| `active_int01_s0` | intermediate | 0 | 96 % | 67 % | `00000000000200365668996` (1 000–22 212) | converged at 38 179 (mini-eval) | 38 179 | 38 180 | 8 % | 268 | 14 496 | 268 takeovers logged; 88 % requested; 197 flagged by the filters but kept (this mode only logs them); by outcome_filter 174, safety_veto 23 |
| `active_int02_s0` | intermediate | 0 | 96 % | 100 % | `00000000000001000989` (1 000–19 440) | converged at 32 554 (mini-eval) | 32 554 | 32 555 | 5 % | 129 | 25 548 | 129 takeovers logged; 70 % requested; 116 flagged by the filters but kept (this mode only logs them); by outcome_filter 104, safety_veto 12 |
| `active_nov00_s0` | novice | 0 | 81 % | 100 % | `0000000000000949` (1 000–15 342) | converged at 23 382 (mini-eval) | 23 382 | 23 383 | 4 % | 59 | 19 056 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % requested; 55 flagged by the filters but kept (this mode only logs them); by outcome_filter 43, safety_veto 12 |
| `active_nov01_s0` | novice | 0 | 59 % | 89 % | `0001200000000000000448` (1 000–21 844) | converged at 37 835 (mini-eval) | 37 835 | 37 836 | 4 % | 83 | 21 963 | 83 takeovers logged; 30 % requested; 80 flagged by the filters but kept (this mode only logs them); by outcome_filter 71, safety_veto 9 |
| `active_nov02_s0` | novice | 0 | 26 % | 78 % | `0000000000000007` (1 000–15 945) | converged at 24 878 (mini-eval) | 24 878 | 24 879 | 3 % | 43 | 23 038 | best window and last checkpoint differ by 52 pp; 43 takeovers logged; 30 % requested; 43 flagged by the filters but kept (this mode only logs them); by outcome_filter 37, safety_veto 6 |

<!-- RUNS:D1 END -->

<!-- RUNS:D2 START -->
### Every run: Asking: first experiment (fixed threshold)

*72 runs, 72 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves:** at the top of this document.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 40 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; asynchronous learner, about 0.61 learner updates per environment step (checkpoint steps are learner steps, not environment steps); active, active-loud, logged, random start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 22 (range 15–24) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. With the asynchronous learner, checkpoint steps cannot be mapped exactly to environment steps; no success-at-a-budget curve is reported for this campaign.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| operator decides (fixed ensemble) (`logged`) | 18 | 78 % | 4 %–100 % | 85 % | 7 % | 54 % | 18 330 |
| robot asks (`active`) | 18 | 71 % | 0 %–100 % | 77 % | 37 % | 9 % | 24 473 |
| robot asks, louder trigger (`active-loud`) | 18 | 64 % | 7 %–100 % | 67 % | 33 % | 7 % | 29 626 |
| random requests (`random`) | 18 | 56 % | 0 %–100 % | 72 % | 26 % | 12 % | 22 538 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| robot asks vs operator decides (fixed ensemble) | 18 | 5 / 8 / 5 | -7.4 pp | 0.581 | 0.443 | -2.0 pp (dropped exp00 s1: -100.0 pp) | driven by one pair: without it the difference shrinks or reverses |
| robot asks, louder trigger vs operator decides (fixed ensemble) | 18 | 4 / 11 / 3 | -14.6 pp | 0.118 | 0.071 | -10.9 pp (dropped int01 s0: -77.8 pp) | within noise: smaller than the seed-to-seed spread |
| random requests vs operator decides (fixed ensemble) | 18 | 2 / 13 / 3 | -22.0 pp | 0.007 | 0.027 | -17.4 pp (dropped exp02 s1: -100.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| robot asks vs random requests | 18 | 9 / 8 / 1 | +14.6 pp | 1.000 | 0.371 | +9.6 pp (dropped exp02 s0: +100.0 pp) | within noise: smaller than the seed-to-seed spread |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| robot asks vs operator decides (fixed ensemble) | exp00 s0: 100/100, exp00 s1: 0/100, exp01 s0: 56/74, exp01 s1: 100/100, exp02 s0: 100/85, exp02 s1: 100/100, int00 s0: 59/100, int00 s1: 96/96, int01 s0: 33/85, int01 s1: 100/78, int02 s0: 96/89, int02 s1: 56/89, nov00 s0: 67/67, nov00 s1: 37/85, nov01 s0: 89/11, nov01 s1: 52/4, nov02 s0: 85/89, nov02 s1: 48/56 |
| robot asks, louder trigger vs operator decides (fixed ensemble) | exp00 s0: 100/100, exp00 s1: 85/100, exp01 s0: 19/74, exp01 s1: 100/100, exp02 s0: 11/85, exp02 s1: 93/100, int00 s0: 96/100, int00 s1: 63/96, int01 s0: 7/85, int01 s1: 85/78, int02 s0: 67/89, int02 s1: 89/89, nov00 s0: 33/67, nov00 s1: 67/85, nov01 s0: 41/11, nov01 s1: 63/4, nov02 s0: 63/89, nov02 s1: 63/56 |
| random requests vs operator decides (fixed ensemble) | exp00 s0: 100/100, exp00 s1: 89/100, exp01 s0: 70/74, exp01 s1: 89/100, exp02 s0: 0/85, exp02 s1: 0/100, int00 s0: 100/100, int00 s1: 63/96, int01 s0: 67/85, int01 s1: 0/78, int02 s0: 59/89, int02 s1: 33/89, nov00 s0: 56/67, nov00 s1: 74/85, nov01 s0: 93/11, nov01 s1: 59/4, nov02 s0: 4/89, nov02 s1: 56/56 |
| robot asks vs random requests | exp00 s0: 100/100, exp00 s1: 0/89, exp01 s0: 56/70, exp01 s1: 100/89, exp02 s0: 100/0, exp02 s1: 100/0, int00 s0: 59/100, int00 s1: 96/63, int01 s0: 33/67, int01 s1: 100/0, int02 s0: 96/59, int02 s1: 56/33, nov00 s0: 67/56, nov00 s1: 37/74, nov01 s0: 89/93, nov01 s1: 52/59, nov02 s0: 85/4, nov02 s1: 48/56 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). Left out: none.

| arm | valid runs | converged | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|
| operator decides (fixed ensemble) (`logged`) | 18 | 15 | 30 394 | 21 797–39 516 | ≥ 30 806 | expert 29 630 (6/6), intermediate 29 376 (5/6), novice 30 883 (4/6) |
| robot asks (`active`) | 18 | 10 | 35 089 | 27 651–35 739 | ≥ 35 435 | expert > 40 000 (1/6), intermediate 32 658 (5/6), novice 34 412 (4/6) |
| robot asks, louder trigger (`active-loud`) | 18 | 5 | > 40 000 | 31 433–38 405 | ≥ 38 188 | expert > 40 000 (0/6), intermediate 36 134 (4/6), novice > 40 000 (1/6) |
| random requests (`random`) | 18 | 10 | 37 632 | 22 201–38 479 | ≥ 35 482 | expert > 40 000 (1/6), intermediate 36 644 (4/6), novice 33 507 (5/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| robot asks vs operator decides (fixed ensemble) | 18 | 4 / 14 / 0 | 8 / 3 | −4 629 | 0.031 | 0.038 | −3 905, p 0.049 (dropped exp01 s0: −16 930) | consistent: holds pair by pair and without the most extreme pair |
| robot asks, louder trigger vs operator decides (fixed ensemble) | 18 | 1 / 15 / 2 | 13 / 3 | −7 382 | < 0.001 | < 0.001 | −6 746, p < 0.001 (dropped nov02 s0: −18 203) | consistent: holds pair by pair and without the most extreme pair |
| random requests vs operator decides (fixed ensemble) | 18 | 5 / 12 / 1 | 8 / 3 | −4 676 | 0.143 | 0.040 | −3 880, p 0.210 (dropped nov02 s0: −18 203) | suggestive, not significant |
| robot asks vs random requests | 18 | 7 / 5 / 6 | 8 / 8 | +47 | 0.774 | 1.000 | +892, p 0.549 (dropped nov02 s1: −14 313) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000002147658999999` (1 000–23 760) | converged at 39 516 (mini-eval) | 39 516 | 39 517 | 61 % | 750 | 15 766 | 750 takeovers logged; 551 flagged by the filters but kept (this mode only logs them); by outcome_filter 372, safety_veto 179 |
| `logged_exp00_s1` | expert | 1 | 100 % | 100 % | `00000000000000236468999` (1 000–22 695) | converged at 37 182 (mini-eval) | 37 182 | 37 183 | 66 % | 746 | 21 566 | 746 takeovers logged; 588 flagged by the filters but kept (this mode only logs them); by outcome_filter 419, safety_veto 169 |
| `logged_exp01_s0` | expert | 0 | 74 % | 89 % | `0000000000162398` (1 000–15 946) | converged at 23 070 (mini-eval) | 23 070 | 23 071 | 58 % | 412 | 15 547 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 412 takeovers logged; 357 flagged by the filters but kept (this mode only logs them); by outcome_filter 262, safety_veto 95 |
| `logged_exp01_s1` | expert | 1 | 100 % | 100 % | `000000001020206088999` (1 000–20 109) | converged at 32 030 (mini-eval) | 32 030 | 32 031 | 59 % | 581 | 19 130 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 581 takeovers logged; 469 flagged by the filters but kept (this mode only logs them); by outcome_filter 329, safety_veto 140 |
| `logged_exp02_s0` | expert | 0 | 85 % | 100 % | `00000000200401599` (1 000–16 777) | converged at 25 041 (mini-eval) | 25 041 | 25 042 | 56 % | 432 | 11 194 | 432 takeovers logged; 338 flagged by the filters but kept (this mode only logs them); by outcome_filter 247, safety_veto 91 |
| `logged_exp02_s1` | expert | 1 | 100 % | 100 % | `000000000017476999` (1 000–17 918) | converged at 27 229 (mini-eval) | 27 229 | 27 230 | 60 % | 529 | 14 365 | 529 takeovers logged; 397 flagged by the filters but kept (this mode only logs them); by outcome_filter 278, safety_veto 119 |
| `logged_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000100010110007999` (1 000–18 340) | converged at 28 352 (mini-eval) | 28 352 | 28 353 | 55 % | 349 | 22 362 | 349 takeovers logged; 307 flagged by the filters but kept (this mode only logs them); by outcome_filter 219, safety_veto 88 |
| `logged_int00_s1` | intermediate | 1 | 96 % | 100 % | `000000000101075989` (1 000–17 844) | converged at 26 923 (mini-eval) | 26 923 | 26 924 | 57 % | 343 | 15 535 | 343 takeovers logged; 296 flagged by the filters but kept (this mode only logs them); by outcome_filter 209, safety_veto 87 |
| `logged_int01_s0` | intermediate | 0 | 85 % | 100 % | `00000000000048689` (1 000–16 617) | converged at 25 004 (mini-eval) | 25 004 | 25 005 | 51 % | 277 | 11 850 | 277 takeovers logged; 255 flagged by the filters but kept (this mode only logs them); by outcome_filter 177, safety_veto 78 |
| `logged_int01_s1` | intermediate | 1 | 78 % | 78 % | `000000000000000052306777` (1 000–23 500) | budget reached, not converged | not converged (> 40 000) | 39 736 | 54 % | 468 | 32 846 | 468 takeovers logged; 446 flagged by the filters but kept (this mode only logs them); by outcome_filter 343, safety_veto 103 |
| `logged_int02_s0` | intermediate | 0 | 89 % | 78 % | `00001000000300063987` (1 000–19 396) | converged at 31 005 (mini-eval) | 31 005 | 31 006 | 51 % | 357 | 21 953 | 357 takeovers logged; 308 flagged by the filters but kept (this mode only logs them); by outcome_filter 224, safety_veto 84 |
| `logged_int02_s1` | intermediate | 1 | 89 % | 100 % | `00021000000054003699` (1 000–19 160) | converged at 30 401 (mini-eval) | 30 401 | 30 402 | 57 % | 386 | 17 531 | 386 takeovers logged; 332 flagged by the filters but kept (this mode only logs them); by outcome_filter 229, safety_veto 103 |
| `logged_nov00_s0` | novice | 0 | 67 % | 100 % | `00000000000008549` (1 000–16 697) | converged at 25 186 (mini-eval) | 25 186 | 25 187 | 41 % | 162 | 19 764 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 162 takeovers logged; 153 flagged by the filters but kept (this mode only logs them); by outcome_filter 135, safety_veto 18 |
| `logged_nov00_s1` | novice | 1 | 85 % | 100 % | `00000000000000007599` (1 000–19 049) | converged at 30 387 (mini-eval) | 30 387 | 30 388 | 48 % | 216 | 26 586 | 216 takeovers logged; 208 flagged by the filters but kept (this mode only logs them); by outcome_filter 182, safety_veto 26 |
| `logged_nov01_s0` | novice | 0 | 11 % | 0 % | `001020000000000000000000` (1 000–23 467) | budget reached, not converged | not converged (> 40 000) | 39 714 | 51 % | 308 | – | no success without help in training; 308 takeovers logged; 307 flagged by the filters but kept (this mode only logs them); by safety_veto 47, outcome_filter 260 |
| `logged_nov01_s1` | novice | 1 | 4 % | 0 % | `000000000000010000000000` (1 000–23 499) | budget reached, not converged | not converged (> 40 000) | 39 993 | 52 % | 309 | – | no success without help in training; 309 takeovers logged; 308 flagged by the filters but kept (this mode only logs them); by outcome_filter 275, safety_veto 33 |
| `logged_nov02_s0` | novice | 0 | 89 % | 100 % | `0000000000026699` (1 000–15 182) | converged at 21 797 (mini-eval) | 21 797 | 21 798 | 50 % | 164 | 12 458 | 164 takeovers logged; 150 flagged by the filters but kept (this mode only logs them); by outcome_filter 121, safety_veto 29 |
| `logged_nov02_s1` | novice | 1 | 56 % | 89 % | `00010000000100005258` (1 000–19 464) | converged at 31 379 (mini-eval) | 31 379 | 31 380 | 46 % | 225 | 26 567 | best window and last checkpoint differ by 33 pp; 225 takeovers logged; 224 flagged by the filters but kept (this mode only logs them); by outcome_filter 183, safety_veto 41 |
| `active_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000001398999999` (1 000–20 072) | converged at 32 878 (mini-eval) | 32 878 | 32 879 | 19 % | 514 | 18 356 | 514 takeovers logged; 95 % requested; 228 flagged by the filters but kept (this mode only logs them); by outcome_filter 176, safety_veto 52 |
| `active_exp00_s1` | expert | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 070) | budget reached, not converged | not converged (> 40 000) | 39 890 | 14 % | 463 | – | never solved a ruler pose; no success without help in training; 463 takeovers logged; 97 % requested; 438 flagged by the filters but kept (this mode only logs them); by safety_veto 41, outcome_filter 397 |
| `active_exp01_s0` | expert | 0 | 56 % | 89 % | `00000000000000000433348` (1 000–22 785) | budget reached, not converged | not converged (> 40 000) | 39 829 | 9 % | 267 | 38 112 | best window and last checkpoint differ by 33 pp; 267 takeovers logged; 95 % requested; 256 flagged by the filters but kept (this mode only logs them); by outcome_filter 204, safety_veto 52 |
| `active_exp01_s1` | expert | 1 | 100 % | 100 % | `000000000030201368779999` (1 000–23 140) | budget reached, not converged | not converged (> 40 000) | 39 967 | 15 % | 473 | 26 649 | 473 takeovers logged; 95 % requested; 214 flagged by the filters but kept (this mode only logs them); by outcome_filter 151, safety_veto 63 |
| `active_exp02_s0` | expert | 0 | 100 % | 100 % | `000000000000000039999999` (1 000–23 174) | budget reached, not converged | not converged (> 40 000) | 39 998 | 16 % | 510 | 26 643 | 510 takeovers logged; 95 % requested; 232 flagged by the filters but kept (this mode only logs them); by outcome_filter 176, safety_veto 56 |
| `active_exp02_s1` | expert | 1 | 100 % | 100 % | `000000000000003986998999` (1 000–23 150) | budget reached, not converged | not converged (> 40 000) | 40 000 | 14 % | 415 | 24 473 | 415 takeovers logged; 95 % requested; 233 flagged by the filters but kept (this mode only logs them); by outcome_filter 161, safety_veto 72 |
| `active_int00_s0` | intermediate | 0 | 59 % | 89 % | `000000000000000358` (1 000–17 859) | converged at 29 153 (mini-eval) | 29 153 | 29 154 | 5 % | 114 | 26 215 | 114 takeovers logged; 72 % requested; 109 flagged by the filters but kept (this mode only logs them); by outcome_filter 97, safety_veto 12 |
| `active_int00_s1` | intermediate | 1 | 96 % | 89 % | `000000000000017377998` (1 000–20 669) | converged at 34 439 (mini-eval) | 34 439 | 34 440 | 9 % | 244 | 19 250 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 244 takeovers logged; 83 % requested; 200 flagged by the filters but kept (this mode only logs them); by outcome_filter 171, safety_veto 29 |
| `active_int01_s0` | intermediate | 0 | 33 % | 100 % | `00000000100000000001009` (1 000–22 735) | budget reached, not converged | not converged (> 40 000) | 39 952 | 7 % | 233 | 39 095 | best window and last checkpoint differ by 67 pp; 233 takeovers logged; 86 % requested; 207 flagged by the filters but kept (this mode only logs them); by outcome_filter 186, safety_veto 21 |
| `active_int01_s1` | intermediate | 1 | 100 % | 100 % | `0000000000101008999` (1 000–18 614) | converged at 30 087 (mini-eval) | 30 087 | 30 088 | 10 % | 235 | 23 909 | 235 takeovers logged; 86 % requested; 186 flagged by the filters but kept (this mode only logs them); by safety_veto 33, outcome_filter 153 |
| `active_int02_s0` | intermediate | 0 | 96 % | 100 % | `00100000000000000989` (1 000–19 623) | converged at 32 604 (mini-eval) | 32 604 | 32 605 | 8 % | 196 | 30 015 | 196 takeovers logged; 83 % requested; 166 flagged by the filters but kept (this mode only logs them); by outcome_filter 149, safety_veto 17 |
| `active_int02_s1` | intermediate | 1 | 56 % | 78 % | `00000000000030121087` (1 000–19 799) | converged at 32 711 (mini-eval) | 32 711 | 32 712 | 11 % | 261 | 30 392 | 261 takeovers logged; 84 % requested; 233 flagged by the filters but kept (this mode only logs them); by outcome_filter 209, safety_veto 24 |
| `active_nov00_s0` | novice | 0 | 67 % | 89 % | `000000000000004000288` (1 000–20 774) | converged at 35 739 (mini-eval) | 35 739 | 35 740 | 4 % | 86 | 23 456 | 86 takeovers logged; 27 % requested; 82 flagged by the filters but kept (this mode only logs them); by outcome_filter 73, safety_veto 9 |
| `active_nov00_s1` | novice | 1 | 37 % | 0 % | `00000000000000000012700` (1 000–22 760) | budget reached, not converged | not converged (> 40 000) | 39 969 | 4 % | 96 | 4 132 | best window and last checkpoint differ by 37 pp; falls back after learning (2 checkpoints at least 4 poses below the best so far); 96 takeovers logged; 20 % requested; 93 flagged by the filters but kept (this mode only logs them); by outcome_filter 88, safety_veto 5 |
| `active_nov01_s0` | novice | 0 | 89 % | 89 % | `00001000000000301888` (1 000–19 626) | converged at 33 084 (mini-eval) | 33 084 | 33 085 | 5 % | 68 | 2 750 | 68 takeovers logged; 31 % requested; 64 flagged by the filters but kept (this mode only logs them); by outcome_filter 49, safety_veto 15 |
| `active_nov01_s1` | novice | 1 | 52 % | 22 % | `0000000000000000392` (1 000–18 310) | converged at 29 478 (mini-eval) | 29 478 | 29 479 | 5 % | 71 | 23 116 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 71 takeovers logged; 31 % requested; 66 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 55 |
| `active_nov02_s0` | novice | 0 | 85 % | 89 % | `000000000000001788` (1 000–17 428) | converged at 27 651 (mini-eval) | 27 651 | 27 652 | 3 % | 60 | 25 034 | 60 takeovers logged; 27 % requested; 58 flagged by the filters but kept (this mode only logs them); by outcome_filter 52, safety_veto 6 |
| `active_nov02_s1` | novice | 1 | 48 % | 44 % | `00000000000000010454334` (1 000–22 737) | budget reached, not converged | not converged (> 40 000) | 39 951 | 3 % | 80 | 22 658 | 80 takeovers logged; 39 % requested; 78 flagged by the filters but kept (this mode only logs them); by outcome_filter 70, safety_veto 8 |
| `active-loud_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000000002069998999` (1 000–23 114) | budget reached, not converged | not converged (> 40 000) | 39 992 | 16 % | 498 | 22 047 | 498 takeovers logged; 96 % requested; 301 flagged by the filters but kept (this mode only logs them); by outcome_filter 243, safety_veto 58 |
| `active-loud_exp00_s1` | expert | 1 | 85 % | 78 % | `000000000000000101005887` (1 000–23 089) | budget reached, not converged | not converged (> 40 000) | 40 000 | 12 % | 364 | 34 630 | 364 takeovers logged; 95 % requested; 267 flagged by the filters but kept (this mode only logs them); by safety_veto 61, outcome_filter 206 |
| `active-loud_exp01_s0` | expert | 0 | 19 % | 22 % | `00000000000000000000032` (1 000–22 699) | budget reached, not converged | not converged (> 40 000) | 39 937 | 6 % | 175 | 35 619 | 175 takeovers logged; 93 % requested; 169 flagged by the filters but kept (this mode only logs them); by outcome_filter 150, safety_veto 19 |
| `active-loud_exp01_s1` | expert | 1 | 100 % | 100 % | `000000000000321337498999` (1 000–23 233) | budget reached, not converged | not converged (> 40 000) | 39 990 | 16 % | 472 | 29 807 | 472 takeovers logged; 96 % requested; 295 flagged by the filters but kept (this mode only logs them); by outcome_filter 226, safety_veto 69 |
| `active-loud_exp02_s0` | expert | 0 | 11 % | 11 % | `00000000000000000010201` (1 000–22 726) | budget reached, not converged | not converged (> 40 000) | 40 000 | 7 % | 196 | – | no success without help in training; 196 takeovers logged; 92 % requested; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 150, safety_veto 42 |
| `active-loud_exp02_s1` | expert | 1 | 93 % | 100 % | `00000000000000000008799` (1 000–22 979) | budget reached, not converged | not converged (> 40 000) | 39 998 | 9 % | 282 | 35 010 | 282 takeovers logged; 95 % requested; 214 flagged by the filters but kept (this mode only logs them); by outcome_filter 188, safety_veto 26 |
| `active-loud_int00_s0` | intermediate | 0 | 96 % | 89 % | `00000000000000020998` (1 000–19 235) | converged at 31 760 (mini-eval) | 31 760 | 31 761 | 6 % | 175 | 28 802 | 175 takeovers logged; 80 % requested; 150 flagged by the filters but kept (this mode only logs them); by outcome_filter 139, safety_veto 11 |
| `active-loud_int00_s1` | intermediate | 1 | 63 % | 33 % | `00000000000000301401863` (1 000–22 877) | budget reached, not converged | not converged (> 40 000) | 39 936 | 6 % | 211 | 29 006 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 211 takeovers logged; 79 % requested; 188 flagged by the filters but kept (this mode only logs them); by outcome_filter 172, safety_veto 16 |
| `active-loud_int01_s0` | intermediate | 0 | 7 % | 0 % | `00020000000000000000000` (1 000–22 660) | budget reached, not converged | not converged (> 40 000) | 39 900 | 5 % | 149 | – | no success without help in training; 149 takeovers logged; 73 % requested; 149 flagged by the filters but kept (this mode only logs them); by outcome_filter 136, safety_veto 13 |
| `active-loud_int01_s1` | intermediate | 1 | 85 % | 100 % | `00000000001000001689` (1 000–19 348) | converged at 31 919 (mini-eval) | 31 919 | 31 920 | 9 % | 204 | 25 347 | 204 takeovers logged; 84 % requested; 193 flagged by the filters but kept (this mode only logs them); by safety_veto 31, outcome_filter 162 |
| `active-loud_int02_s0` | intermediate | 0 | 67 % | 100 % | `00000000000000000000099` (1 000–22 046) | converged at 38 405 (mini-eval) | 38 405 | 38 406 | 7 % | 190 | 34 203 | best window and last checkpoint differ by 33 pp; 190 takeovers logged; 74 % requested; 172 flagged by the filters but kept (this mode only logs them); by outcome_filter 149, safety_veto 23 |
| `active-loud_int02_s1` | intermediate | 1 | 89 % | 100 % | `100000000000002010789` (1 000–20 378) | converged at 33 863 (mini-eval) | 33 863 | 33 864 | 8 % | 217 | 21 065 | 217 takeovers logged; 79 % requested; 192 flagged by the filters but kept (this mode only logs them); by outcome_filter 171, safety_veto 21 |
| `active-loud_nov00_s0` | novice | 0 | 33 % | 11 % | `00000000000011000002341` (1 000–22 589) | budget reached, not converged | not converged (> 40 000) | 39 839 | 4 % | 98 | 36 911 | 98 takeovers logged; 19 % requested; 96 flagged by the filters but kept (this mode only logs them); by outcome_filter 88, safety_veto 8 |
| `active-loud_nov00_s1` | novice | 1 | 67 % | 78 % | `00000000000000100477` (1 000–19 295) | converged at 31 433 (mini-eval) | 31 433 | 31 434 | 4 % | 75 | 26 211 | 75 takeovers logged; 23 % requested; 74 flagged by the filters but kept (this mode only logs them); by outcome_filter 66, safety_veto 8 |
| `active-loud_nov01_s0` | novice | 0 | 41 % | 78 % | `00000100000000000000227` (1 000–22 620) | budget reached, not converged | not converged (> 40 000) | 39 979 | 3 % | 81 | 39 379 | best window and last checkpoint differ by 37 pp; 81 takeovers logged; 21 % requested; 81 flagged by the filters but kept (this mode only logs them); by outcome_filter 77, safety_veto 4 |
| `active-loud_nov01_s1` | novice | 1 | 63 % | 67 % | `00000000000000011256476` (1 000–22 757) | budget reached, not converged | not converged (> 40 000) | 39 907 | 4 % | 90 | 23 837 | 90 takeovers logged; 27 % requested; 89 flagged by the filters but kept (this mode only logs them); by outcome_filter 76, safety_veto 13 |
| `active-loud_nov02_s0` | novice | 0 | 63 % | 67 % | `00000000000000000050836` (1 000–22 598) | budget reached, not converged | not converged (> 40 000) | 39 719 | 3 % | 85 | 29 445 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 85 takeovers logged; 24 % requested; 81 flagged by the filters but kept (this mode only logs them); by outcome_filter 72, safety_veto 9 |
| `active-loud_nov02_s1` | novice | 1 | 63 % | 78 % | `00000000000000000000557` (1 000–22 714) | budget reached, not converged | not converged (> 40 000) | 39 990 | 3 % | 83 | 32 114 | 83 takeovers logged; 17 % requested; 83 flagged by the filters but kept (this mode only logs them); by safety_veto 6, outcome_filter 77 |
| `random_exp00_s0` | expert | 0 | 100 % | 100 % | `000000000000099999` (1 000–17 187) | converged at 26 676 (mini-eval) | 26 676 | 26 677 | 18 % | 402 | 19 207 | 402 takeovers logged; 98 % requested; 284 flagged by the filters but kept (this mode only logs them); by outcome_filter 246, safety_veto 38 |
| `random_exp00_s1` | expert | 1 | 89 % | 89 % | `000000000000003154778798` (1 000–23 276) | budget reached, not converged | not converged (> 40 000) | 39 948 | 19 % | 616 | 21 253 | 616 takeovers logged; 97 % requested; 549 flagged by the filters but kept (this mode only logs them); by outcome_filter 485, safety_veto 64 |
| `random_exp01_s0` | expert | 0 | 70 % | 89 % | `000000000000000001028298` (1 000–23 073) | budget reached, not converged | not converged (> 40 000) | 39 993 | 19 % | 608 | 32 624 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 608 takeovers logged; 97 % requested; 566 flagged by the filters but kept (this mode only logs them); by outcome_filter 511, safety_veto 55 |
| `random_exp01_s1` | expert | 1 | 89 % | 89 % | `000000000000000100100978` (1 000–23 224) | budget reached, not converged | not converged (> 40 000) | 39 733 | 18 % | 602 | 35 778 | 602 takeovers logged; 97 % requested; 568 flagged by the filters but kept (this mode only logs them); by outcome_filter 528, safety_veto 40 |
| `random_exp02_s0` | expert | 0 | 0 % | 0 % | `000000000000000000000000` (1 000–23 056) | budget reached, not converged | not converged (> 40 000) | 39 900 | 17 % | 586 | – | never solved a ruler pose; no success without help in training; 586 takeovers logged; 98 % requested; 586 flagged by the filters but kept (this mode only logs them); by outcome_filter 551, safety_veto 35 |
| `random_exp02_s1` | expert | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 188) | budget reached, not converged | not converged (> 40 000) | 39 778 | 17 % | 580 | – | never solved a ruler pose; no success without help in training; 580 takeovers logged; 97 % requested; 578 flagged by the filters but kept (this mode only logs them); by outcome_filter 551, safety_veto 27 |
| `random_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000000000000000720999` (1 000–21 750) | converged at 36 786 (mini-eval) | 36 786 | 36 787 | 13 % | 364 | 22 538 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 364 takeovers logged; 87 % requested; 339 flagged by the filters but kept (this mode only logs them); by outcome_filter 302, safety_veto 37 |
| `random_int00_s1` | intermediate | 1 | 63 % | 78 % | `000000000000120111467` (1 000–20 741) | converged at 34 738 (mini-eval) | 34 738 | 34 739 | 13 % | 358 | 21 018 | 358 takeovers logged; 87 % requested; 355 flagged by the filters but kept (this mode only logs them); by outcome_filter 312, safety_veto 43 |
| `random_int01_s0` | intermediate | 0 | 67 % | 100 % | `0000000001300000099` (1 000–18 760) | converged at 30 588 (mini-eval) | 30 588 | 30 589 | 14 % | 322 | 23 134 | best window and last checkpoint differ by 33 pp; 322 takeovers logged; 89 % requested; 308 flagged by the filters but kept (this mode only logs them); by outcome_filter 272, safety_veto 36 |
| `random_int01_s1` | intermediate | 1 | 0 % | 0 % | `000000000000000000000000` (1 000–23 054) | budget reached, not converged | not converged (> 40 000) | 39 992 | 12 % | 432 | – | never solved a ruler pose; no success without help in training; 432 takeovers logged; 88 % requested; 425 flagged by the filters but kept (this mode only logs them); by safety_veto 33, outcome_filter 392 |
| `random_int02_s0` | intermediate | 0 | 59 % | 100 % | `00000000000002011442709` (1 000–22 910) | budget reached, not converged | not converged (> 40 000) | 39 878 | 13 % | 381 | 20 429 | best window and last checkpoint differ by 41 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 381 takeovers logged; 88 % requested; 373 flagged by the filters but kept (this mode only logs them); by outcome_filter 340, safety_veto 33 |
| `random_int02_s1` | intermediate | 1 | 33 % | 89 % | `0000000000000000000018` (1 000–21 586) | converged at 36 502 (mini-eval) | 36 502 | 36 503 | 15 % | 357 | 31 835 | best window and last checkpoint differ by 56 pp; 357 takeovers logged; 88 % requested; 350 flagged by the filters but kept (this mode only logs them); by outcome_filter 293, safety_veto 57 |
| `random_nov00_s0` | novice | 0 | 56 % | 89 % | `000100000000078` (1 000–14 790) | converged at 22 201 (mini-eval) | 22 201 | 22 202 | 3 % | 45 | 19 817 | best window and last checkpoint differ by 33 pp; 45 takeovers logged; 22 % requested; 44 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 3 |
| `random_nov00_s1` | novice | 1 | 74 % | 89 % | `000000000000000105488` (1 000–20 726) | converged at 34 893 (mini-eval) | 34 893 | 34 894 | 5 % | 87 | 27 896 | 87 takeovers logged; 32 % requested; 85 flagged by the filters but kept (this mode only logs them); by outcome_filter 78, safety_veto 7 |
| `random_nov01_s0` | novice | 0 | 93 % | 89 % | `00001000000000010008898` (1 000–22 055) | converged at 38 479 (mini-eval) | 38 479 | 38 480 | 6 % | 89 | 23 544 | 89 takeovers logged; 44 % requested; 81 flagged by the filters but kept (this mode only logs them); by outcome_filter 71, safety_veto 10 |
| `random_nov01_s1` | novice | 1 | 59 % | 100 % | `00000000000000024079` (1 000–19 394) | converged at 32 121 (mini-eval) | 32 121 | 32 122 | 5 % | 74 | 25 619 | best window and last checkpoint differ by 41 pp; 74 takeovers logged; 32 % requested; 68 flagged by the filters but kept (this mode only logs them); by outcome_filter 59, safety_veto 9 |
| `random_nov02_s0` | novice | 0 | 4 % | 0 % | `00000000000000000010000` (1 000–22 623) | budget reached, not converged | not converged (> 40 000) | 39 850 | 4 % | 85 | 22 220 | 85 takeovers logged; 36 % requested; 85 flagged by the filters but kept (this mode only logs them); by outcome_filter 73, safety_veto 12 |
| `random_nov02_s1` | novice | 1 | 56 % | 100 % | `00000000000100069` (1 000–16 523) | converged at 25 687 (mini-eval) | 25 687 | 25 688 | 4 % | 64 | 19 955 | best window and last checkpoint differ by 44 pp; 64 takeovers logged; 33 % requested; 64 flagged by the filters but kept (this mode only logs them); by outcome_filter 59, safety_veto 5 |

<!-- RUNS:D2 END -->
