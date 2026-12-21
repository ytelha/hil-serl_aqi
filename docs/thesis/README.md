# Thesis hub — start here

Everything you need to **run the study, analyse it, and write it up**, in one place.
If you feel lost, read this page top to bottom; it links to the exact doc, command,
and output for each piece.

> **Where the data is:** every dataset received for the thesis is stored in `results/` at the repo root
> (git-ignored; back it up). **[data_inventory.md](data_inventory.md)** maps each dataset to its source, its folder,
> the slide or claim it supports, and the script that computed the numbers.

## Current state (20 Dec 2026) — read this first

**Phase 4, the last campaign, ran and is analysed** (7–20 Dec, 300 main runs, all valid):
**[phase4_results.md](phase4_results.md)**. The temperature limit works: imitation policies act alone in training
again (30–43 % of late episodes, phase 3: 1–3 %), and sampled actions no longer hurt them. Asking beats random
requests at the same operator time (+16.5 AULC points, 11/0/1). Asking saves 37 % of the operator's steps against the
operator deciding alone, at no loss. The full method with imitation (AQI with the limit and the operator-time
controller) saves 37 % and learns faster (+10.2). With the limit, grading's AULC gain is not significant. Without
imitation no filter helps, not even a perfect one. Two critics gain more from extra critic updates than the
ensemble. Specification [../extension_phase4.md](../extension_phase4.md); data
`results/second_machine/2026-12_phase4/` (read its `READ_FIRST.md`).

**Where the thesis stands.** Chapters 1–7 contain every study up to phase 3, which the thesis calls **the hex study**
(`thesis/`). Chapters 1–7 have 79 of the 80 counted pages; the title page, literature and attachments do not count.
Phase 4, the sampled-action test and the update-ratio pilot are not in it yet. Submission is by the end of December.

**Open:** keep `runs/phase4/` on the second machine until the thesis is submitted: the weights exist only there. Scoring every arm of phase 4 with sampled actions (agreed on 10 Dec; the tool is on GitHub as commit `77f0eb9`, the prompt for the second machine in `handoff/phase4/PROMPT_sampled_all.md`) has not run yet; it reads those folders.

**Everything learned so far, as slides (6 Dec 2026):** `presentation_bundle/output/AQI-HIL-SERL_Summary_of_findings.pptx`
(local, 73 slides in the WZL template, with a PDF and speaker notes next to it). Its sections:
operator dependency, the critic ensemble, asking, grading, AQI with E2HiL and HiRIL, the evaluation's blind spot,
and a table of each method in each setting. Each result slide shows the graph and every setting. Verdicts are given only to the thesis's own changes (ensemble, asking, grading, their configurations, and AQI). Everything else carries a neutral finding tag, for example operator dependency and the published baselines E2HiL and HiRIL.
Where each graph's numbers come from: [data_inventory.md](data_inventory.md) § 5b.

**Reading order:**
1. **What ran since 10 Nov, in one file:** `presentation_bundle/output/results_since_10_november.md` (local; every
   run listed at the end).
2. **The plan to submission:** [extension_study_plan.md](extension_study_plan.md) § 0 (phase 3 design, schedule) and
   § 9 (thesis integration).
3. **Phase 4's results (the last campaign):** [phase4_results.md](phase4_results.md) (specification:
   [../extension_phase4.md](../extension_phase4.md)); **phase 3's:** [phase3_results.md](phase3_results.md)
   (specification: [../extension_phase3.md](../extension_phase3.md)).
4. **How a run is trained, stopped and scored**, and what every reported number means:
   [training_budget_and_measurement.md](training_budget_and_measurement.md).
5. **Where each dataset is and which claim it supports:** [data_inventory.md](data_inventory.md).
6. **How fast each method converged, in every campaign (added 1 Dec 2026):**
   [steps_to_convergence.md](steps_to_convergence.md).
7. **How each method learned, as curves (added 1 Dec 2026):** [learning_curves.md](learning_curves.md), 62 graphs in
   the style of the HIL-SERL and REDQ papers. Each results document shows its own graphs; the thesis has eight.

**The research questions** (thesis chapter 1; the September logs below use an older numbering, noted in each):
RQ1 operator dependency of HIL-SERL; RQ2 the critic ensemble; RQ3 asking for help when the critics disagree; RQ4
measuring and using correction quality; RQ5 both together, and against E2HiL and HiRIL.

**The studies, newest first:**

| when, where | study | results document |
|---|---|---|
| 7–20 Dec, second machine | **extension study phase 4, the last campaign** (308 runs: 300 main + 8 smoke, all valid): the temperature limit and the operator-time controller with imitation, grading and AQI without imitation, the Bernoulli mask (0.7 / 0.8 / none) and 2 / 5 / 10 / 20 critic updates per step for HIL-SERL and the ensemble; phase 3's task and inputs; fixed budget of 20 000 steps | [phase4_results.md](phase4_results.md) (spec [../extension_phase4.md](../extension_phase4.md)) |
| 1 Dec, second machine | **sampled-action ruler test:** 120 finished phase-3 policies scored with the most likely and with sampled actions, from the ruler's poses and from training's own starts; no training; all 240 scorings valid. Sampled actions drop the imitation policies from 88–100 % to 10–26 % in 72 of 72 runs, the others not at all; the starts change nothing | [sampled_ruler_results.md](sampled_ruler_results.md) (spec [../sampled_ruler.md](../sampled_ruler.md)) |
| 1–2 Dec, second machine | **update-ratio pilot:** HIL-SERL's 2 critics and the 10-critic ensemble at 2 and 20 critic updates per environment step (REDQ's claim); standard cuboid, careful operators, 24 runs + 4 smoke runs, all valid. Both learn faster at 20, the two critics most; their over-estimation does not grow | [utd_pilot_results.md](utd_pilot_results.md) (spec [../utd_pilot.md](../utd_pilot.md)) |
| 24 Nov – 1 Dec, second machine | **extension study phase 3** (226 runs): hex peg from the wider start; 3 experts + 3 intermediates, careful and sometimes careless; 12 + 6 arms including E2HiL; fixed budget of 20 000 steps | [phase3_results.md](phase3_results.md) |
| 20–23 Nov, second machine | **extension study phases 0–2** (116 new runs): the careful control again, imitation of the corrections (careless and careful), the harder-task screen and hex pilots | [extension_0_2_results.md](extension_0_2_results.md) |
| 19–20 Nov, second machine | **careful-operator control** (24 runs): the final study's keep-everything arm with operators who are never careless | [careful_control_results.md](careful_control_results.md) |
| 15–19 Nov, second machine | **final study** (168 runs): asking × grading, every operator 40 % careless, a stronger novice, 3 and 6 demonstrations | [final_study_results.md](final_study_results.md) |
| 1–6 Nov, first machine (received 14 Nov) | **novice test and ladder** | [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md) |
| early Nov, first machine | **ensemble-fix ablation** (96 runs) | [ensemble_fix_ablation_results.md](ensemble_fix_ablation_results.md) |
| 5–9 Nov, second machine | **comprehensive study** (168 runs): number of critics, asking rate, quality scores, E2HiL and HiRIL | [comprehensive_study_results.md](comprehensive_study_results.md) |
| 24–29 Oct, second machine | **new stack and the careless operator** (58 cells) | [second_machine_latest_experiments_guide.md](second_machine_latest_experiments_guide.md), [second_machine_synthesis.md](second_machine_synthesis.md) |
| Sep–Oct, first machine | **original platform:** asking rate, perfect grading score, more demonstrations; full history | [first_machine_latest_experiments_guide.md](first_machine_latest_experiments_guide.md), [first_machine_full_history/](first_machine_full_history/) |
| 26 Sep – 5 Nov, RWTH cluster | method test; counterfactual study (abandoned); small E2HiL campaign (failed technically) | [../counterfactual_score_study.md](../counterfactual_score_study.md) § 5, [../e2hil_inconsistent_operator.md](../e2hil_inconsistent_operator.md) |

Summaries written for presentations, each with its date: [latest_runs_both_machines.md](latest_runs_both_machines.md)
(10 Nov), [presentation_summary_both_machines.md](presentation_summary_both_machines.md) (early Nov),
[presenting_the_training_machines.md](presenting_the_training_machines.md) (3 Nov),
[questions_index.md](questions_index.md) (4–5 Nov).

Never pool runs of different machines or platforms: learner updates per environment step and the operator model
differ.

---

## Earlier material (September – October 2026, kept as written; old question numbering)

### The two core files

| file | what it gives you |
|---|---|
| **[experiment_plan.md](experiment_plan.md)** | *what* to run and *why*: RQ1–RQ3 → endpoints → the four experiments (E0–E3) → decision rules → deliverables |
| **[experiment_protocols.md](experiment_protocols.md)** | *how* to run it: copy-paste commands, where results are saved, how to analyse and plot |

Pseudocode for the algorithms chapter: **[../../tex/aqi_hil_serl_algorithms.tex](../../tex/aqi_hil_serl_algorithms.tex)**
(compiles to a 5-page PDF; Alg. 1–6 + notation + ablation tables).

> **Engineering log / failure analysis:** **[rq1_campaign_engineering_log.md](rq1_campaign_engineering_log.md)** — the week-by-week record of every attempt to make the RQ1 campaign yield a valid signal (premise → result → why it failed), with a decision-tree diagram, a summary table, and the root-cause pivot to the policy oracle. Use it for the methodology / lessons-learned chapter or appendix.

> **Ensemble tuning & quality-score findings (RQ2–RQ5) — read in this order:**
> These logs contain the *full reasoning* behind every ensemble/quality design
> decision (the thesis-critical negative and constructive results):
> 1. **[rq2_quality_replay_and_qa_log.md](rq2_quality_replay_and_qa_log.md)** — the original quality-replay study + the "negligible score" critique (§7/§10/§16/§18).
> 2. **[rq3_structural_ablation_and_qa_log.md](rq3_structural_ablation_and_qa_log.md)** — the default 10-critic ensemble **hurts** (SR −18.5 pp, ICC 0.03→0.74); quality replay hurts most.
> 3. **[rq4_ensemble_convergence_and_qa_log.md](rq4_ensemble_convergence_and_qa_log.md)** — the **structural fixes** that recover parity (§2, §7–§10), the quality-signal **diagnostic** (§11), and the **behavioral-score redesign** (§12).
> The distilled, reference version of both topics lives in **[../critic_ensemble.md](../critic_ensemble.md)** — §7 (structural tuning) and §4.2 (quality-score problems). Audit tooling: **[../quality_signal_audit.md](../quality_signal_audit.md)**.

> **AQI active + quality results — START HERE for the Oct-2026 arc:**
> **[active_quality_campaigns_synthesis.md](active_quality_campaigns_synthesis.md)** —
> the master synthesis of every campaign (A active trigger, C quality-gate oracle
> ceiling, demo probe), written on the first machine: **timing helps (use
> `active`)**; its reading that quality filtering hurts operator-independence even at
> the oracle ceiling is **not established**, because the quality arms also ran the hard
> `outcome_filter` and a BC loss (note of 2026-10-31; `../novice_ablation.md` decides).
> Links to the two detailed per-campaign logs below.

> **The second training machine — START HERE for the new stack and the inconsistent operator:**
> **[second_machine_synthesis.md](second_machine_synthesis.md)** — what ran (58 cells on the new stack, 57 of them on the
> cuboid), how the run went gate by gate, what came out, and the plan and campaigns it leaves for the first machine. Details in
> **[new_stack_operator_results_and_qa_log.md](new_stack_operator_results_and_qa_log.md)** (rotation control: cuboid
> rescue 7–13 % → 70–100 %; orientation tolerance; training speed) and
> **[inconsistent_operator_results_and_qa_log.md](inconsistent_operator_results_and_qa_log.md)** (scores against a
> hidden attentive/inattentive label; discard vs re-weight: no difference shown; why the test was weak).

> **Active trigger — the rate-matched frontier (the active half of the thesis):**
> **[active_ratematch_results_and_qa_log.md](active_ratematch_results_and_qa_log.md)** —
> campaign A (108 cells): does σ_Q-timed help beat the engineered monitor at a
> *matched* intervention budget? Headline: `active-q55` dominates the SR-vs-cost
> frontier (+13.2 pp vs `logged`, p=0.021, lifts weak tiers, ICC≈0); honest
> near-nulls on "timing beats chance" (p=0.30) and "beats the no-trigger baseline".
> Includes the quantile-trigger mechanism, the calibration probe, both baselines,
> and the frontier plot.

> **Quality gate — the oracle ceiling (the quality half of the thesis):**
> **[aqi_oracle_quality_results_and_qa_log.md](aqi_oracle_quality_results_and_qa_log.md)** —
> campaign C (90 cells): does a PERFECT simulator-oracle quality score reduce
> operator-dependence on top of σ_Q timing? Its arms raised the ICC (0.18 → 0.93) and
> collapsed the novice tier (65 % → 9–36 %). The log calls this a *paradigm* problem; that
> does **not** follow yet: the quality arms changed three things at once (the oracle score,
> the hard `outcome_filter`, a BC loss of 0.1). The novice test (`../novice_ablation.md`)
> ran on 4–5 Nov and separates them: the imitation loss is the cause
> ([first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md)).

### Start here (the shortest path to a result)

```bash
# 0. one-time shell setup (see protocols for details)
REPO=/home/user/Downloads/hil-serl_aqi; PY="$REPO/.venv/bin/python"; cd "$REPO"

# 1. validate the synthetic operators (gate)
cd "$REPO/examples" && $PY operator_skill.py --mode validate-synthetic --out_dir "$REPO/runs/e0_validation"

# 2. smoke-test the campaign loop, then run E1
cd "$REPO" && $PY examples/run_campaign.py --config examples/campaigns/e1_cylinder.yaml \
    --campaign runs/e1_smoke --methods hilserl,aqi --ops_per_tier 2 --seeds 2
nohup $PY examples/run_campaign.py --config examples/campaigns/e1_cylinder.yaml \
    --campaign runs/e1_cylinder > runs/e1_cylinder.out 2>&1 &

# 3. the report + plots land in runs/e1_cylinder/report/ automatically
```

Full step-by-step (E0–E3, ablations, human study, plotting) → **[experiment_protocols.md](experiment_protocols.md)**.

### Map: thesis chapter → repo doc → artifact

| thesis chapter | read | produces |
|---|---|---|
| Introduction / problem | [../methods.md](../methods.md) §0, [../getting_started.md](../getting_started.md) | — |
| Background (RL, HIL-SERL, ensemble) | [../aqi_walkthrough.md](../aqi_walkthrough.md), [../critic_ensemble.md](../critic_ensemble.md) | — |
| Method: AQI (trigger + quality) | [../aqi_walkthrough.md](../aqi_walkthrough.md), [../critic_ensemble.md](../critic_ensemble.md), [tex](../../tex/aqi_hil_serl_algorithms.tex) | Alg. 1–4 |
| Method: synthetic operators | [../oracle_and_synthetic_operator.md](../oracle_and_synthetic_operator.md), [../operator_skill_assessment.md](../operator_skill_assessment.md) | Alg. 5, E0 table |
| Experimental design | [experiment_plan.md](experiment_plan.md), [../experimental_protocol.md](../experimental_protocol.md), [../dependency_analysis.md](../dependency_analysis.md), [../eval_ruler.md](../eval_ruler.md) | Alg. 6 |
| Implementation / reproducibility | [../architecture.md](../architecture.md), [../campaign_runner.md](../campaign_runner.md), [experiment_protocols.md](experiment_protocols.md) | — |
| Results & analysis | [../dependency_analysis.md](../dependency_analysis.md), [../aqi_analysis.md](../aqi_analysis.md), [experiment_protocols.md](experiment_protocols.md#rq--artifact-map-what-to-cite-in-the-thesis) | all figures |
| Methodology / lessons learned | [rq1_campaign_engineering_log.md](rq1_campaign_engineering_log.md) | RQ1 attempt log + decision-tree diagram |

### Map: RQ → metric → script → figure to cite

| RQ | metric | script | figure |
|---|---|---|---|
| **RQ1** dependency | ICC, $RG_{\text{rel}}$, permutation-$p$, steps-ICC | `run_campaign.py analyze` / `experiment_pipeline.py evaluate` | `icc_by_method.png`, `variance_decomposition.png`, `money_plot.png` |
| **RQ2** usage | AUROC, corr$(q_{\text{int}},\text{outcome})$ | `aqi_analysis.py` | `q_int_by_operator.png` |
| **RQ3** trigger | AUROC + ECE of $A(s_t)$/$P_{\text{fail}}$ | `aqi_analysis.py` | `p_fail_calibration.png` |
| validation | accuracy/QWK/ρ/ICC | `operator_skill.py --mode validate-synthetic` | E0 table |
| quality-signal validity (RQ4 §11–12, RQ5) | AUROC all / clean / time-stratified / post-release, takeover-cap shares | `quality_signal_audit.py` ([doc](../quality_signal_audit.md)) | `report/quality_audit/summary.md`, `<arm>_auroc.png` |

### Where results live

All study outputs go under `runs/<name>/` at the repo root. A campaign folder holds
`report/dependency.{md,json}`, `report/plots/*.png`, per-cell `eval_runs/<cell>/cell.json`
and `checkpoints/<cell>/`, `demos/`, and `operators.csv` — every folder carries a
`README.md` + `manifest.json` describing its conditions. Layout details in
[experiment_protocols.md](experiment_protocols.md#where-a-campaign-saves-everything).
