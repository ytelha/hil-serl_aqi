# Data inventory — every dataset, where it lives, what it supports

*Created 2026-11-09.* Use this file when writing the thesis: every number in the thesis and the decks should trace to
a row here.

**The data home is `results/` at the repo root.**
- It is **git-ignored**: the GitHub repo is public, and the data stays private.
- **So back it up yourself** (OneDrive or an external disk). It is about 4.3 GB (14 Nov).
- Originals as received are in `results/_received/`, with SHA-256 checksums in
  `results/_received/SHA256SUMS.txt`.

```
results/
  _received/                      originals exactly as received (+ SHA256SUMS.txt)
  first_machine/                  campaigns/ (raw runs of the valid campaigns), campaign reports, W&B export, the ablation
  second_machine/
    2026-10_new_stack_and_careless_operator/   runs (slim), agent reports, curated summaries
    2026-11_comprehensive_study/  the full export of the comprehensive study
  cluster/                        RWTH CLAIX campaigns
  analysis/                       the scripts behind the deck and the reports, with their outputs
```

"Slim" means without network weights (`checkpoint_*`, `certified`), demonstrations, W&B folders and per-step logs.
Everything an analysis reads is kept:
- reports;
- `cells.csv`;
- ruler results (`eval_runs/*/cell.json`, `trials.jsonl`);
- training records (`episodes.jsonl`, `convergence_evals.jsonl`);
- takeover logs (`aqi_logs/*/segments.jsonl`);
- logs and configs.

---

## 1. First training machine

Old stack: asynchronous learner, about 0.45 updates per step, finding F3.

**Raw run folders since 14 Nov:** `results/first_machine/campaigns/` holds the 15 valid campaigns from
`first_machine_runs_slim_2026-11-14.tgz`. Its `README.md` lists each campaign's caveats and the 18 campaigns left out,
with the reasons (cylinder-ruler bug, aborted, smoke tests, confounded). The tgz itself (857 MB, SHA-256
`c07a7188…35e7a4`) is **not copied**: it stays in `%USERPROFILE%\OneDrive\`. Keep it; it is the only complete copy.
On 15 Nov the three left-out quality-replay campaigns (`rq2_quality_replayonly*`, confounded, not used in the thesis)
were extracted from it into `results/first_machine/left_out_extract/runs/`, only so that their per-run records can be
listed in `rq2_quality_replay_and_qa_log.md`.

| dataset | stored in | contents | supports |
|---|---|---|---|
| **Raw runs of every valid campaign** (A1–A4, B1, B2, C4, C5, D1–D3, C11, demonstration probe, novice test, ladder) | `results/first_machine/campaigns/<campaign>/` | `campaign.json`, `checkpoints/` (episodes), `eval_runs/` (ruler), `aqi_logs/` (takeovers), `logs/`, `report/` | everything below; the bundled reports are byte-identical to these runs' `report/` |
| **Novice test (36 runs, 4–5 Nov)** | `…/campaigns/quality_novice_ablation/` | report `report/novice_ablation.md` | the imitation loss collapses the novice, not the score: `docs/thesis/first_machine_novice_test_and_ladder.md` |
| **Ladder (27 runs, 5–6 Nov) and stage 0** | `…/campaigns/synthetic_suite/` | `report.md`, `report_cells.csv`, `stage0/` | rotation control and one update per step remove the slow start: same doc |
| Teacher dependency, geometric and policy oracle | `results/first_machine/campaign_reports/rq1_geometric/`, `rq1_policy_oracle/` | dependency reports, plots | teacher dependency (ICC 0.60 / 0.99); deck page 19 |
| Structural ablation: HIL-SERL, first ensemble, critics' score in training | `…/rq3_structural/` | reports, quality audit | deck pages 20, 24 |
| Ensemble convergence: fixed ensemble vs HIL-SERL | `…/rq4_convergence/` | reports | deck pages 20–21 |
| Quality diagnostics | `…/quality_on_rq4_diag/`, `…/quality_behavioral/` | reports, audits | thesis quality chapter (early audits) |
| Asking: validity and first experiment | `…/active_validity/`, `…/active_effect/` | reports, plots, audits | deck page 22 |
| Asking rate (108 runs) | `…/active_ratematch/` | reports (two baselines), plots, quality audit with `segments.csv` | deck page 23, backup 39, the counterfactual AUROC 0.15 (page 24) |
| Index of the campaigns above | `…/campaign_reports/RESULTS_INDEX_from_presentation_bundle.md` | configs, headline numbers | — |
| W&B export (campaigns B1 structural ablation, B2 ensemble convergence, C3, D1 active validity, D2 first asking experiment) | `results/first_machine/wandb_export/` (identical copy of `wandb_analysis/`, which the figure scripts read) | `analysis/episodes.csv.gz`, `learner.csv.gz`, `runs.csv`, raw exports, scripts | page 21 learning curves, backup 40 (same setup in three campaigns), backup 43 (first success) |
| **Ensemble-fix ablation (96 runs, Nov 2026)** | `results/first_machine/2026-11_ensemble_fix_ablation/`: the whole run folder, slim; originals in `results/_received/`: `ensemble_fix_ablation_slim_2026-11-13.tgz` and the report received earlier as `%USERPROFILE%\OneDrive\report\` | `campaign.json`, `checkpoints/` (episodes, convergence evaluations), `eval_runs/` (ruler per checkpoint), `aqi_logs/`, `logs/`, `report/` (dependency report, plots, score audit) | `docs/thesis/ensemble_fix_ablation_results.md`; scripts `ablation_analysis.py` (report) and `ablation_full_analysis.py` (run folder) |
| Code snapshot of the first machine, 31 Oct | `results/_received/first_machine_code.tgz` | its source tree | what that machine ran (patches 0001–0010, 0014–0016, local features) |
| Quality oracle (90 runs) | `results/first_machine/campaigns/aqi_oracle_quality/` (since 14 Nov) | raw runs and report; numbers in `docs/thesis/aqi_oracle_quality_results_and_qa_log.md` | deck page 25, backups 51–52. Checked against the raw runs on 14 Nov: the report matches; the backup's 86.0 and 95.5 % were rounded-tier means and are now 85.8 and 95.7 %; the takeovers the filter kept (expert about 110 per run, not 200) are counted in these runs' own logs |

The asking-rate report was also received as `%USERPROFILE%\OneDrive\active_ratematch_report\`; it is identical to
the copy above.

## 2. Second training machine, October 2026

New stack and the sometimes-careless operator; 24–29 Oct, 58 runs.

| dataset | stored in | contents | supports |
|---|---|---|---|
| All run folders, slim | `results/second_machine/2026-10_new_stack_and_careless_operator/runs/` | `inconsistent_operator/` (Q1_validity_new, headroom_diagnostic_new, two_arm_pilot_new, two_arm_confirm_new, stage0, reports, status files); `synthetic_suite/` (S_smoke, stage0) | quality scores (page 26, backups 47–49), rescue and tolerance (backups 43–44) |
| The machine's own agent records | `…/automation/` | decisions, proposals, validation, logs | how the run went (`docs/thesis/second_machine_synthesis.md`) |
| Summaries made for the deck | `…/curated_summaries/` | `cells.csv`, dependency reports, stage-0 results, the agent's status reports | the same slides |
| Result archives as delivered | `results/_received/inconsistent_operator_*_LSPEM499_2026-10-2*.tgz` | 4 archives (24, 25, 26, 29 Oct) | originals |
| **The complete archive** with weights, demos, `.venv` and W&B: 95.7 GB | **not copied:** `%USERPROFILE%\Downloads\AQI_HIL_SERL_complete_2026-10-29.zip` and its extracted folder | everything | only needed to re-run evaluations. Its file list with SHA-256 per file is kept in `results/_received/second_machine_complete_archive_index/MANIFEST.json`. **Move the zip to an external disk.** |
| Documentation subset of that archive (914 MB) | not copied: `%USERPROFILE%\Downloads\AQI_HIL_SERL_documentation_2026-10-29.zip` | repo and earlier archives, contained in the complete archive | — |

## 3. Second training machine, November 2026: the comprehensive study

5–9 Nov, 168 runs plus 8 smoke runs.

| dataset | stored in | contents | supports |
|---|---|---|---|
| Full export | `results/second_machine/2026-11_comprehensive_study/` | reports, plots, `report_cells.csv`, ruler results, `episodes.jsonl`, `convergence_evals.jsonl`, takeover logs, compacted logs, run status, the machine's one local patch | `docs/thesis/comprehensive_study_results.md` |
| Original zip | `results/_received/AQI-HIL-SERL-study-results-2026-11-09_065159.zip` | as received | — |
| Slim working copy for the deck | `presentation_bundle/results/study/` | reports, cells, audits, plots, `cell.json`, analysis scripts | Siemens deck page 27 (figure `r_study`: success against help from `report_cells.csv`, AUROCs from §4 of the results doc) and backup 50 (tables of §3–4) |

Re-run the study's own report with
`python examples/synthetic_suite.py --suite study --root results/second_machine/2026-11_comprehensive_study report`.

## 3b. Second training machine, November 2026: the final study

15–19 Nov, 168 runs (two campaigns × 7 arms × 12) plus 6 smoke runs; asking × grading on the same operators.

| dataset | stored in | contents | supports |
|---|---|---|---|
| Full export (slim: no weights, demos, W&B) | `results/second_machine/2026-11_final_study/final/` | `RUN_STATUS.md`, `AGENT_REPORT.md`, `report.md`, `report_cells.csv`, per campaign (`F0_smoke`, `F1_hard` = harder, 3 demos; `F2_standard` = 6 demos): `checkpoints/` (episodes, convergence), `eval_runs/` (ruler per checkpoint), `aqi_logs/` (takeovers with the careless label), `logs/`, `report/` (dependency, score audits incl. robot-asked takeovers) | `docs/thesis/final_study_results.md` |
| Original zip | `results/_received/hil-serl_aqi_final_results_2026-11-19_145847.zip` (SHA-256 `e7e22402…8d634` in `SHA256SUMS.txt`) | as received | — |
| Analysis | `results/second_machine/2026-11_final_study/analysis/final_study_analysis.md` and `.json` | arms, budgets, the 2 × 2 factorial, controls, ICC; made by `results/analysis/scripts/final_study_analysis.py` | the results doc and the thesis |

## 3c. Second training machine, November 2026: the careful-operator control (extension study, phase 0)

19–20 Nov, 24 runs: the final study's keepall with the same operators, seeds and demonstrations, operators never
careless (`F3_careful_hard`, `F4_careful_standard`; commit a290c12, run as d2679fb).

| dataset | stored in | contents | supports |
|---|---|---|---|
| Full export (slim) | `results/second_machine/2026-11_careful_control/final_careful/` | `CAREFUL_RUN.md`, `report.md`, `report_cells.csv`, `unattended.out` (input-hash check), per campaign `checkpoints/`, `eval_runs/`, `aqi_logs/`, `logs/` | `docs/thesis/careful_control_results.md` |
| Original zip | `results/_received/hil-serl_aqi_final_careful_results_2026-11-20_101642.zip` (SHA-256 `d4ead547…33fc1c` in `SHA256SUMS.txt`) | as received | — |
| Analysis | `results/second_machine/2026-11_careful_control/analysis/careful_control_analysis.md` and `.json` | careful − careless keepall, careful − perfect filter, arms, ICC; made by `results/analysis/scripts/careful_control_analysis.py` (pairs with the final study's runs) | the results doc; thesis ch. 6 RQ4 ("What carelessness costs"), RQ1, ch. 7, abstract |

## 3d. Second training machine, November 2026: extension study, phases 0–2

20–23 Nov, unattended (commit bbba45f), 116 new runs: phase 0 repeated the careful control with the same
configuration and seeds (`F3`, `F4`, 24 runs; the analysis puts them next to the first control and the final
study); phase 1 the imitation twins (`F5_bc_standard` 48 runs, `F6_bc_careful_standard`
12 runs); phase 2 the harder-task screen (`screen/`), pilots on the hex peg (`P1_hex` 12 runs, `P4_hexwide`
12 runs; P4 was interrupted and resumed by the machine's own Claude, see `RECOVERY_REPORT.md`) and the smoke
test of the chosen task (`S4_hexwide`, 8 runs). Five runs diverged numerically (NaN in the learner) and are left
out of every comparison.

| dataset | stored in | contents | supports |
|---|---|---|---|
| Overview | `results/second_machine/2026-11_extension_0-2/README.md` | what each folder holds, results in brief, every run at the bottom (generated) | — |
| Twins (phases 0–1) | `results/second_machine/2026-11_extension_0-2/final_twins/` | `TWINS_RUN.md`, `report.md`, `report_cells.csv`, per campaign `checkpoints/`, `eval_runs/`, `aqi_logs/`, `logs/` | `docs/thesis/extension_0_2_results.md` (phases 0, 1) |
| Harder task (phase 2) | `results/second_machine/2026-11_extension_0-2/extension/` | `screen/`, `P1_hex/`, `P4_hexwide/`, `S4_hexwide/`, `DECISION.md` + `decision.json` (pilot rule), `RUN_STATUS.md`, `RECOVERY_PLAN.md`, `RECOVERY_REPORT.md`, `_recovery/` (modified copies used to resume P4) | `docs/thesis/extension_0_2_results.md` (phase 2) |
| Pipeline log | `results/second_machine/2026-11_extension_0-2/extension_pipeline/` | `PIPELINE_STATUS.md`, recovery report and plan, the failed first start (20 Nov 16:01) | caveats of the results doc |
| Original zip | `results/_received/hil-serl_aqi_extension_0-2_results_2026-11-23_012305.zip` (SHA-256 `e0e09be0…2b5a700` in `SHA256SUMS.txt`) | as received | — |
| Analysis | `results/second_machine/2026-11_extension_0-2/analysis/extension_0_2_analysis.md` and `.json` | NaN census, rerun noise (phase 0 vs the first control), imitation contrasts, pilot tables, final-study sensitivity without the NaN runs; made by `results/analysis/scripts/extension_0_2_analysis.py` | the results doc; thesis ch. 6 RQ1 ("A harder task"), RQ4 ("Imitation gives grading its lever", `tab:r-imitation`), RQ5 corrected numbers, ch. 7, abstract |

## 3e. Second training machine, 24 Nov – 1 Dec 2026: extension study, phase 3 (received 1 Dec)

The main study on the hex peg from the wider start range (spec `docs/extension_phase3.md`, commit `543cc53`):
`X0_probe` (2 runs), `X_smoke` (8), `X1_careless` (144), `X2_careful` (72).

| dataset | stored in | contents | supports |
|---|---|---|---|
| Original archive | `results/_received/phase3_results_20261201_0700.zip` (SHA-256 `b5d7c769…9fb6105f` in `SHA256SUMS.txt`) | as received; 4 797 files, 889 MB; data only, no weights or demonstrations | — |
| Results | `results/second_machine/2026-11_phase3/` | `RUN_STATUS.md`, `AGENT_NOTES.md`, per campaign `checkpoints/` (logs, no weights), `eval_runs/`, `aqi_logs/`, `logs/`, `report/`; `X0_probe/PROBE.md`, `X_smoke/SMOKE.md` | `docs/thesis/phase3_results.md` |
| Reading note | `…/2026-11_phase3/READ_FIRST.md` | what is wrong in the machine's `PHASE3_REPORT.md` and what to use instead | — |
| Analysis | `…/2026-11_phase3/analysis/` | `phase3_full_analysis.json`, `phase3_full_runs.csv`, `corrected_official/`, `phase3_speed_effort.json`, `phase3_timecourse.json`, `phase3_temperature_check.json`; scripts `results/analysis/scripts/phase3_*.py` | `phase3_results.md` §§ 2–5, figures in `docs/thesis/figures/phase3_fig*.svg` |
| **Still only on the second machine** | `runs/phase3/` there | each run's best-window and last three checkpoints | the sampled-action test (§ 3g): **do not delete** |

Summary of everything received from 10 to 26 Nov, with every run listed: `presentation_bundle/output/results_since_10_november.md`.

## 3f. Update-ratio pilot (ran 1–2 Dec 2026, received 2 Dec)

HIL-SERL's two critics against the 10-critic ensemble at 2 and at 20 critic updates per environment step (REDQ's
claim; spec `docs/utd_pilot.md`): `U0_smoke` (4 runs), `U1_main` (24), standard cuboid, careful operators. It runs
on the second machine; its launcher started it on 1 Dec at 18:06, right after the sampled-action test (§ 3g). All 28 runs are valid.
Results: [utd_pilot_results.md](utd_pilot_results.md).

| dataset | stored in | supports |
|---|---|---|
| Original archive | `results/_received/utd_pilot_results_20261202_1909.tgz` (SHA-256 `a2054769…62e8ff` in `SHA256SUMS.txt`) | — |
| Unpacked runs | `results/second_machine/2026-12_utd_pilot/` (`RUN_STATUS.md`, `UTD_REPORT.md`, `utd_runs.csv`, per campaign `checkpoints/`, `eval_runs/` with the critics' bias in `cell.json`, `U0_smoke/SMOKE.md`) | [utd_pilot_results.md](utd_pilot_results.md); graph `figures/curves/U1.png`, thesis figure `thesis/figures/plots/curves_pilot_redq.pdf`; run records via `run_tables.py` (campaigns `U1`, `U0`); Sec. 6.2 (RQ2), review point 7 |

## 3g. Sampled-action ruler test (ran 1 Dec 2026, 13:04–18:06; received 2 Dec)

120 finished phase-3 policies (`keepall`, `hilserl`, `bc`, `bc-discard`, `aqi`; careless and careful operators), each
scored with its most likely action and with sampled actions, from the ruler's 9 poses and from 12 training starts:
5 040 trials, no training (spec `docs/sampled_ruler.md`). It reads the checkpoints in the second machine's
`runs/phase3/` (§ 3e). All 240 scorings are valid. Results: [sampled_ruler_results.md](sampled_ruler_results.md).

| dataset | stored in | supports |
|---|---|---|
| Original archive | `results/_received/sampled_ruler_20261201_1806.tgz` (SHA-256 `4c5b567f…7e23b4` in `SHA256SUMS.txt`) | — |
| Unpacked test | `results/second_machine/2026-12_sampled_ruler/` (`runs/sampled_ruler/`: `scores/`, `recorded/`, `STATUS.md`, logs; `results/sampled_ruler/`: `SAMPLED_RULER_REPORT.md`, `sampled_ruler.json`, `sampled_ruler_runs.json`); my recomputation in `analysis/sampled_ruler_check.json` (`results/analysis/scripts/sampled_ruler_check.py`); figure `figures/sampled_ruler.png` (`sampled_ruler_figure.py`) | [sampled_ruler_results.md](sampled_ruler_results.md); `phase3_results.md` § 4 (randomness, not the starts); the decision on the reserve runs |

## 4. RWTH cluster (CLAIX)

| dataset | stored in | supports |
|---|---|---|
| Method test, 26 Sep | `results/cluster/cluster_method_test/` | findings F4, F7 (`handoff/FINDINGS_cluster_method_test.md`) |
| Counterfactual score study, 29 Sep | `results/cluster/cf_study/` | better-grounded critic scores below chance (`docs/counterfactual_score_study.md`) |
| Small E2HiL campaign, 5 Nov | `results/cluster/e2hil_small_claix/` | failed technically: rendering stall at step 201, no result |

## 5. The analysis behind the numbers

Scripts and their saved outputs are in `results/analysis/scripts/` and `results/analysis/outputs/`.

| script | computes | used for |
|---|---|---|
| `run_tables.py` | per-run records of every campaign, and (since 2026-11-20) each campaign's budget, stop rule, update ratio, warm start, kept and scored checkpoints and ruler, read from the runs' own files; with `--docs a.md,b.md` it writes only those documents | the "Every run" sections and the "Budget and measurement" paragraphs of all results documents; the campaign table in `docs/thesis/training_budget_and_measurement.md` |
| `careful_control_analysis.py` | careful − careless keep-everything, careful − perfect filter, ICC | `docs/thesis/careful_control_results.md`, thesis ch. 6 RQ4 |
| `run_tables.py`: steps to convergence (1 Dec) | for every run, arm and comparison of every campaign; records: `results/analysis/outputs/steps_to_convergence_runs.csv` (one row per run record) and `steps_to_convergence_contrasts.csv` | `docs/thesis/steps_to_convergence.md`, every results document |
| `verify_steps_to_convergence.py` | recalculates these records from the raw files without `run_tables.py` (1 Dec: 1 576 run records and 130 comparisons, no difference) | check only |
| `learning_curves.py` (1 Dec; needs matplotlib, so run it with `python -E -P -X utf8`) | 52 learning-curve graphs from the raw runs: `docs/thesis/figures/curves/` (PNG, PDF, `index.json`), copies in `presentation_bundle/figures/curves/`, the plotted numbers in `results/analysis/outputs/curves/*.csv`, and the thesis graphs in `thesis/figures/plots/curves_*.pdf`. Afterwards run `run_tables.py`, which puts the graphs into the results documents | `docs/thesis/learning_curves.md`, every results document, thesis ch. 6 (figures 6.2, 6.3 and 6.5–6.10) |
| `verify_thesis_hex.py` (1 Dec) | compares the hex-study tables of the thesis and the convergence columns of two older tables, cell by cell, with the raw runs, and the score table with the saved audits (1 Dec: 346 values, no difference; it finds deliberately wrong numbers) | check only |
| `phase3_audit_by_arm.py`, `score_audit_cuboid_by_arm.py` (1 Dec; run with `python -E -P -X utf8`) | the behavioural score's AUROC within a run, arm by arm (unchanged audit script): hex peg → `…/2026-11_phase3/analysis/phase3_audit_by_arm.{json,md}` (also before and after step 8 000, and what the filters dropped); cuboid → `results/analysis/outputs/score_audit_cuboid_by_arm.csv` | `phase3_results.md` § 3, thesis § 6.6 and § 6.7 |
| `extension_0_2_analysis.py` | NaN census (learner logs), phase-0 rerun noise, imitation contrasts (phase 1), hex pilots, final study without the diverged runs | `docs/thesis/extension_0_2_results.md`, thesis ch. 6 RQ1, RQ4, RQ5 |
| `recompute_no_novice.py` | results for experts and intermediates (ICC, sign tests, convergence, help) from each campaign's `dependency.json` | deck pages 20–23, backup 39 |
| `ei_details.py` | worst operators, paired help | page 23 notes, backup 39 |
| `careless_cells.py` | discard vs re-weight, perfect filter, keep-all | page 26, backups 47, 49 |
| `audit_compare.py`, outputs `audit_ei/`, `audit_all/` | score AUROCs with and without novices | page 26 chart, backup 48, `docs/learn/06_quality_scores.md` |
| `ratematch_audit_ei.py` | critics' comparison against success: AUROC 0.15 on 5 790 corrections | page 24 |
| `first_success.py`, `first_success_hil.py`, `clock_time_ei.py`, `train_time_split.py`, `steps_ratio_ei2.py` | first unaided success, time-outs, clock time per run | backup 43 |
| `why_inconsistent.py` | the same setup in three campaigns; run-to-run spread | backup 40 |
| `why_ratematch.py`, `why_ratematch_b.py` | why asking won on page 23: references, takeover timing | page 23 notes. Part B of `why_ratematch.py` stops with an error, because the first asking experiment has no `segments.csv` |
| `verify_p21.py` | every run behind page 22, by tier | page 22 |
| `study_analysis.py`, `study_budget.py`, `hiril_requests.py` | comprehensive study: speed, effort, ruler at fixed budgets, HiRIL's requests | `docs/thesis/comprehensive_study_results.md` |
| `ablation_analysis.py` | ensemble-fix ablation: paired success, steps and operator share against the first version and HIL-SERL | `docs/thesis/ensemble_fix_ablation_results.md` |
| `ablation_full_analysis.py` | ensemble-fix ablation from the run folder: last checkpoint, stability, ruler at fixed budgets, first unaided success, the low runs | `docs/thesis/ensemble_fix_ablation_results.md` §2 |
| `archive_data.py` | builds this `results/` folder | — |
| `examples/novice_ablation_report.py` (repo, fixed 14 Nov); outputs `outputs/first_machine_campaigns/novice_ablation_report_fixed.*`, `oracle_campaign_dropped_by_arm_fixed.md` | the novice test's table and what each arm of the perfect-score campaign dropped, with "would" for arms whose filters only logged | backup 51, `docs/thesis/first_machine_novice_test_and_ladder.md` |
| `fm_inventory.py`, `fm_validity.py`, `fm_check_numbers.py`; outputs in `outputs/first_machine_campaigns/` | the first machine's archive: runs per campaign, crashes and bugs, per-arm tier means from the raw runs | `results/first_machine/campaigns/README.md`; the check of deck page 25 and backup 51 |
| `run_tables.py` (15 Nov) | every run of every campaign (25 campaigns, 846 runs): ruler, last checkpoint, ruler per checkpoint, how the run ended, steps, help, takeovers, first success without help, what the filters dropped or only flagged; per campaign a noise check (paired wins/losses, sign and Wilcoxon tests, the result without the most extreme pair, seed spread). Crashed runs never enter a contrast | the "Every run" section at the end of 350 .md files (15 Nov): every results doc in `docs/`, all copies and reports in `presentation_bundle/`, every campaign's README and report in `results/`, the second machine's agent reports. Not covered: `results/_received/` (originals), per-run READMEs, the code snapshot `automation/validation/d191f9d`, the cluster score study (no run folders here), the deck generators' note inputs. Re-run after new data or after a report or deck rebuild: `python -I results/analysis/scripts/run_tables.py .` |

**Paths.** The scripts keep the paths they ran with. Translate them like this:

| path in the script | now in |
|---|---|
| `%USERPROFILE%\Downloads\AQI_HIL_SERL_complete_2026-10-29\repo\runs\…` | `results/second_machine/2026-10_new_stack_and_careless_operator/runs/…` |
| `…\scratchpad\study_results\study` | `results/second_machine/2026-11_comprehensive_study` |
| `…\scratchpad\ei_logs` | the expert and intermediate runs of `…/runs/inconsistent_operator/two_arm_confirm_new/aqi_logs/` |
| `presentation_bundle/results/<campaign>` | unchanged; also in `results/first_machine/campaign_reports/<campaign>` |

**The audit for experts and intermediates** was made with:

```bash
python examples/inconsistent_operator_audit.py --log_root <folder with the 24 exp*/int* runs of two_arm_confirm_new/aqi_logs> --out <dir>
```

## 6. Other material you gave me (not data, kept where it is)

| what | where |
|---|---|
| your edited versions of the Siemens deck | `presentation_bundle/output/_backup/` (every version since 5 Nov, 21:36); current: `presentation_bundle/output/AQI-HIL-SERL_Siemens_short_updated.pptx` |
| deck generators | `presentation_bundle/output/_siemens/` (short deck), `presentation_bundle/output/_build/` (long deck) |
| thesis LaTeX draft | `thesis/` at the repo root since 15 Nov (git-excluded via `.git/info/exclude`, never pushed); the old copy in `%USERPROFILE%\OneDrive\Downloads\Thesis+Starter+Kit++(Status+24.03.25)\…\50 Thesis\20_MA_Thesis_LaTeX` is frozen |
| papers and planning documents | `%USERPROFILE%\OneDrive\Work Computer\` |

## 7. Gaps — what is not here yet

- Phase 3's checkpoints (§ 3e): only on the second machine; keep them (a reserve-run analysis may need them).

- ~~The first machine's raw run folders~~: complete since 14 Nov (`results/first_machine/campaigns/`).
- ~~The ensemble-fix ablation's run folders~~: complete since 14 Nov.
- Network weights of any machine: not kept anywhere in `results/`. Only needed to re-run a ruler.
