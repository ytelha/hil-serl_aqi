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
| Teacher dependency, geometric and policy-oracle demonstrations (takeovers geometric in both) | `results/first_machine/campaign_reports/rq1_geometric/`, `rq1_policy_oracle/` | dependency reports, plots | teacher dependency (ICC 0.60 / 0.99); deck page 19 |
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

## 3h. Second training machine, 7–20 Dec 2026: extension study, phase 4, the last campaign (received 20 Dec)

The temperature limit, the operator-time controller, learning without imitation and the critic ensemble (spec
`docs/extension_phase4.md`, commit `ee8cf91`, clean tree). The campaigns are `Y_smoke` (8 runs), `Y1_careless` (84),
`Y2_careful` (12), `Y3_no_imitation` (72), `Y4_mask` (48) and `Y5_update_rate` (84). They use phase 3's operators,
demonstrations and ruler (byte-identical). The sampled-action test ran on Y1's and Y2's end checkpoints. All 300 main
runs are valid. Results: [phase4_results.md](phase4_results.md).

| dataset | stored in | contents | supports |
|---|---|---|---|
| Original archive | `results/_received/phase4_results_20261220_0217.tgz` (SHA-256 `6cc888ff…dee8ab888` in `SHA256SUMS.txt`) | as received; 7 693 members, 1.43 GB; data only, no weights or demonstrations | — |
| Results | `results/second_machine/2026-12_phase4/` | `RUN_STATUS.md`, `PHASE4_REPORT.md` (lacks phase 3), `phase4_runs.csv`, per campaign `checkpoints/` (logs, no weights), `eval_runs/` (ruler, the critics' bias in `cell.json`), `aqi_logs/`, `logs/`, `operators/`, `inputs_from.json` (input hashes), `diverged/` (three first attempts); `Y_smoke/SMOKE.md`; `sampled/` (sampled-action test) | `docs/thesis/phase4_results.md` |
| Reading note | `…/2026-12_phase4/READ_FIRST.md` | what the machine's report lacks and what to use instead | — |
| Analysis | `…/2026-12_phase4/analysis/` | `official_with_phase3/` (the official script rerun with phase 3 attached: use this report), `phase4_full_analysis.{md,json}` and `phase4_full_runs.csv` (independent check, `results/analysis/scripts/phase4_full_analysis.py`) | `phase4_results.md` §§ 2–6; graphs `figures/curves/P4-a` … `P4-i`; run records via `run_tables.py` (campaigns `P4`, `YS`) |
| Analysis with every arm's sampled scores | `…/2026-12_phase4/analysis/official_with_phase3_sampled_all/` | the official script rerun with `--sampled` pointing at § 3i (21 Dec): same contrasts and run table, the sampled section lists all 25 arms | `phase4_results.md` § 4 |
| **Still only on the second machine** | `runs/phase4/` there | each run's checkpoints (weights); the sampled-action scoring of every arm used them on 20–21 Dec (§ 3i) | **keep until the thesis is submitted** |

## 3i. Sampled-action scoring of every phase-4 arm (ran 20–21 Dec 2026, 22:59–01:00; received 21 Dec)

The end checkpoint of all 300 phase-4 runs (25 arms), each scored with its most likely action and with sampled
actions, from the ruler's 9 poses and from 12 training starts: 12 600 trials, no training (spec `docs/sampled_ruler.md`,
"Every arm of phase 4"; commit `77f0eb9`, prompt `handoff/phase4/PROMPT_sampled_all.md`). The 60 runs the pipeline had
scored on 10 Dec were kept unchanged, 240 were new. Exit 0, all 600 scorings valid. Only the archive arrived here: its
`.sha256` from the second machine and `sampled_all_SUMMARY.txt` stayed in that machine's Downloads folder, so the hash
below is the one computed on receipt. Results: [phase4_results.md](phase4_results.md) § 4.

| dataset | stored in | contents | supports |
|---|---|---|---|
| Original archive | `results/_received/sampled_all_20261221_0100.tgz` (SHA-256 `15f5ea33…b5f4c8f2` in `SHA256SUMS.txt`) | as received; 4 230 members, 1 MB; scores only, no weights | — |
| Unpacked scoring | `results/second_machine/2026-12_phase4_sampled_all/` | `runs/phase4_sampled_all/`: `scores/<campaign>/<run>/<mode>/` (`trials.jsonl`, `cell.json`), `recorded/`, `grid_*.json`, `jobs.json`, `source.json`, `STATUS.md`, `tests.out`, logs; `results/phase4/sampled_all/`: `SAMPLED_RULER_REPORT.md`, `sampled_ruler.json`, `sampled_ruler_runs.json` | `phase4_results.md` § 4; thesis § 6.8 |
| My recomputation | `…/2026-12_phase4_sampled_all/analysis/sampled_all_check.json` (`results/analysis/scripts/sampled_all_check.py`) | every number of the machine's report, recounted from the trials; the recorded scores against the local phase-4 copy (300 of 300 equal) | `phase4_results.md` § 4 |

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
| `learning_curves.py` (1 Dec; needs matplotlib, so run it with `python -E -P -X utf8`) | 62 learning-curve graphs from the raw runs (since 20 Dec, with phase 4's `P4-a` … `P4-i`; render with `--no-thesis` to leave the thesis graphs alone): `docs/thesis/figures/curves/` (PNG, PDF, `index.json`), copies in `presentation_bundle/figures/curves/`, the plotted numbers in `results/analysis/outputs/curves/*.csv`, and the thesis graphs in `thesis/figures/plots/curves_*.pdf`. Afterwards run `run_tables.py`, which puts the graphs into the results documents | `docs/thesis/learning_curves.md`, every results document, thesis ch. 6 (figures 6.2, 6.3 and 6.5–6.10) |
| `verify_thesis_hex.py` (1 Dec; updated 21 Dec) | compares the hex-study tables of the thesis and the convergence columns of two older tables, cell by cell, with the raw runs, and the score table with the saved audits; since 21 Dec also the hex-study columns of the five-row AQI table and the ranges in "Two pictures of the same runs" (21 Dec: 310 values, no difference; it finds deliberately wrong numbers) | check only |
| `verify_thesis_phase4.py` (21 Dec; `python -I -X utf8 … [repo]`, seconds) | the follow-up study's numbers in chapters 6 and 7: every cell of the planned-comparisons table (difference, pairs, Holm p, bold), the follow-up columns of the AQI table and the numbers in the paragraphs on validity, critic updates, bias, mask, asking, grading, AQI, the temperature limit and the sampled-action test, from the official analysis, `phase4_full_analysis` and the two sampled-action checks (21 Dec: 285 values, no difference; it finds deliberately wrong numbers). Not checked: steps to convergence, the cuboid pilot, the linear model of the early help | check only |
| `phase3_audit_by_arm.py`, `score_audit_cuboid_by_arm.py` (1 Dec; run with `python -E -P -X utf8`) | the behavioural score's AUROC within a run, arm by arm (unchanged audit script): hex peg → `…/2026-11_phase3/analysis/phase3_audit_by_arm.{json,md}` (also before and after step 8 000, and what the filters dropped); cuboid → `results/analysis/outputs/score_audit_cuboid_by_arm.csv` | `phase3_results.md` § 3, thesis § 6.6 and § 6.7 |
| `extension_0_2_analysis.py` | NaN census (learner logs), phase-0 rerun noise, imitation contrasts (phase 1), hex pilots, final study without the diverged runs | `docs/thesis/extension_0_2_results.md`, thesis ch. 6 RQ1, RQ4, RQ5 |
| `phase4_full_analysis.py` (20 Dec; `python -I -X utf8 … <phase4> <phase3> <out>`, about 2.5 min) | independent check of phase 4 (imports nothing from `examples/`): ruler recount from the trials, one grid, command lines per arm, the limit, update rate and mask, all 48 pre-registered contrasts and about 33 exploratory ones, operator steps by window, takeover triggers, unaided success, the critics' bias | `docs/thesis/phase4_results.md` |
| `sampled_all_check.py` (21 Dec; `python -I -X utf8 … <unpacked scoring> <phase4> <out.json>`, seconds) | independent check of the sampled-action scoring of every phase-4 arm (imports nothing from `examples/`): the four conditions per run and arm, the effects with exact Wilcoxon p, the repeat of the recorded ruler scores, the recorded scores against the local phase-4 copy, one set of training starts, Holm over the 25 arms, the steps per success by tier | `docs/thesis/phase4_results.md` § 4 |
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

## 5b. The summary-of-findings deck (6 Dec 2026, revised 8 Dec 2026, edited by the user 9 Dec 2026, revised 16, 17 and 21 Dec 2026)

The deck covers everything learned from September to 20 Dec in 74 visible slides in the WZL template, plus a hidden appendix of 27 slides with the results per operator tier (101 in the file; 69 before the user's edits of 9 Dec, 64 until the score table was added on 10 Dec, 65 until 16 Dec; the user then removed the last-campaign slide, and the revision of 16 Dec added two, the one of 17 Dec the per-tier overview and the appendix, the one of 21 Dec the follow-up study's seven slides and seven per-tier pages):
- operator dependency;
- the critic ensemble;
- asking for help;
- grading corrections;
- AQI with E2HiL and HiRIL;
- what the evaluation does not show;
- a table of each method in each setting.

Every result slide carries the graph, a setting card and a result card. Verdicts (better, no change, worse, mixed or open) are given only to the thesis's own changes and their configurations: the critic ensemble (warm start, K, M, UTD), asking for help (gate, rate) and grading (scores, filters, imitation), and AQI as their combination. Everything else carries a neutral grey finding tag instead, such as DEPENDENT, DEPENDS, NO EFFECT or BLIND SPOT: operator dependency, the validity of a score, the cost of a careless operator, the platforms, the published baselines E2HiL and HiRIL, and the evaluation (rule of 7 Dec 2026). In the table of each method in each setting, these cells are dark grey. Background slides carry a context tag. Original-platform slides have a grey setting header and are never pooled with the revised platform. Phase 4, the follow-up study, was added on 21 Dec (see below).

**Revision of 8 Dec 2026**, after the user's comments in the PDF of the first version (that commented PDF is kept unchanged, `presentation_bundle/output/AQI-HIL-SERL_Summary_of_findings.pdf`; the build of 7 Dec is in `_summary/backup_2026-12-07/`):
- The ensemble is called "modified", never "fixed": the ensemble ablation showed that the first ensemble already matches HIL-SERL and the modifications change nothing at the end. The first ensemble results of the original platform (two slides) and the critics' comparison as a replay priority and as a score (three slides) were removed. Only the ensemble ablation and the later ensemble experiments remain.
- Operator dependency is judged DEPENDENT everywhere: where success is equal (revised cuboid), the dependency shows in training time and operator effort. A new slide shows how one intermediate seed at 48 % sets the ICC with pre-training to 0.
- Asking is judged by task and threshold (DEPENDS in the overview). The rolling stop rule, the operator-time controller and "original" are spelled out on the slides.
- A new slide shows how a score enters learning (correction buffer, discard, re-weight priority and the imitation loss). The scores slide gives every formula.
- Grading without imitation on the cuboid is judged BETTER in the comprehensive study (AULC +3.9 to +5.2, n.s.; computed for the slide, exploratory). The comprehensive study discarded the lowest 20 %, not 40 % (`B_quality.yaml`, `quality_drop_fraction 0.2`); the first version said 40 %.
- The perfect-score slide shows experts and intermediates only (novices are on the novice-test slide): operator steps −65 % (10 of 12 pairs, p 0.039), computed for the slide.
- Everything about the sampled-action test was removed, including its slide.

**The user's edits of 9 Dec 2026.** From 8 Dec on, the user edits the pptx in PowerPoint. Before every revision the user's current version is copied to `presentation_bundle/output/_user_versions/` (dated), and changes are made in that version, never by rebuilding over it. The user deleted five slides: the critics' disagreement as a jam detector, the perfect score with imitation, the novice test, the score with and without imitation, and careless corrections on the hex peg without imitation. The user also removed the blind-spot card of the overview, the context bar of the setup slide, three statistics lines of the measures slide, the conclusion bar of the first dependency slide, and the setting, result and controller footnote of the hex timing slide (its graph moved to the middle). Changed texts: the overview table, three conclusion bars, one title and the scores slide. On 9 Dec the ensemble of every asking slide was spelled out (pages 27, 28, 30), page 28 says that the operator takes over only when asked, and page 30 gives the operator steps as a median (−19 %). The generator carries all of this: a rebuild gives the user's deck (same text, notes and positions); the deleted slides stay in the code behind `SHOW_REMOVED = False` in `deck.py`. The generator before these changes is in `_summary/backup_2026-12-09_generator/`.

**UTD and the geometric signal (9 Dec 2026, at the user's request).** Every setting card names the UTD of its runs (critic gradient updates per environment step; one learner step = 2 critic updates + 1 actor update): 2 on the revised platform, about 0.9 to 1.3 on the original platform, whose asynchronous learner made 0.44 to 0.66 learner steps per environment step (measured per campaign; not fixed); the notes' Settings line explains it. "Operator decides" became "geometric signal" on slides, notes and graph legends: the synthetic operator takes over when its geometric risk signal fires (setup slide 6 and its notes give the channels and thresholds), and in asking arms the robot's request replaces that signal. The "update-ratio pilot" is now the "UTD pilot". The overview table (slide 59) and the register carry no UTD (no room). Generator before this change: `_summary/backup_2026-12-09b_before_utd/`.

**Score use specified (10 Dec 2026, at the user's request).** Every grading and AQI slide now says which score an arm used, whether it discards or re-weights, and whether it imitates, AQI included. A new slide 38 lists this per study, verified in the campaign configs: on the original platform the perfect score (simulator truth) re-weighted replay and weighted imitation, with the hard filters (failed episodes, force-limit breaches); the comprehensive study discarded 20 % or re-weighted, without imitation; the final study discarded 40 %, with no re-weighting and no imitation, also in AQI (asks 15 % + discard 40 %); the imitation campaign and the hex study imitated (0.1, equal weights) and discarded 40 %, the hex study's AQI included (asks 15 % + imitate + discard). No AQI arm of the revised platform re-weights. Slides from 38 on moved down by one; the tables below use the new numbers. The doubled "How to read" in 25 notes was fixed, the overview title says five findings (five cards). Generator before this change: `_summary/backup_2026-12-10_before_grading_spec/`.

**Explanations, per-tier results and checkpoints (16 Dec 2026, at the user's request and after the user's 11 comments in the pptx).** The user's changes since 10 Dec were kept: the last-campaign slide removed, the overview table's fourth answer, the conclusion bar of the first asking slide, the title of the score table, one line less on the careless-operator slide, two table heights, and the 11 comments. Added: slide 8, how training success and evaluation success are calculated; slide 39, the four ways a score can act (hard filter, discard, re-weight, imitation) on five example takeovers; the meaning of every number on the overview cards and a card "How to read the numbers"; "(robot time)" and "(human effort)" in the overview table; the two kinds of success on the ladder slide; why requests are held (slow operators answered too few 10-step requests: experts about 77 %, intermediates 47 %, novices 2–9 %). Every learning-curve graph marks the evaluated checkpoints with dots. The speaker notes of every slide explain it in plain words, explain each result line, give the numbers per operator tier, define the names and measures on the slide and link the documents (links work while the deck stays in `presentation_bundle/output/`). The per-tier graphs are a separate file (see the table). The 2 × 2 card of the final study now says that the interaction is the full difference of the differences, as computed, not a half-sum. "Not started" became "running" for the last campaign. Page numbers in the dated paragraphs are those of their day. The user's version before this revision: `_user_versions/AQI-HIL-SERL_Summary_of_findings_user_2026-12-16_2226.pptx`.

**Per-tier appendix and overview (17 Dec 2026, at the user's request).** The per-tier pages moved from the separate file into the deck as a hidden appendix (slides 68–87: contents, then one page per averaged graph). The slideshow skips them. A grey "Per tier →" button at the top right of each of the 19 averaged graphs jumps to its page, and "← Back to page N" returns. A new visible slide 63, "Does the average hide a tier?" (`g_tier_overview`, numbers in `gen/tier_overview.json`), shows eight main results over all runs and per tier: all point the same way in every tier. The two results without an overall effect are in its notes. From slide 63 on, every page is one higher than on 16 Dec. The PDF is exported from a copy with the hidden slides unhidden, because PowerPoint leaves hidden slides out of a PDF and drops the links to them. There the appendix prints at the end and the 40 buttons are page links. The user's version before this revision: `_user_versions/AQI-HIL-SERL_Summary_of_findings_2026-12-16_2332_before_tier_appendix.pptx`.

**The follow-up study (21 Dec 2026, at the user's request).** The follow-up study (phase 4, 300 runs, 7–20 Dec) is in the deck: seven new learning-curve slides, each with a per-tier page in the appendix. Slide 25: more critic updates on the hex peg, UTD 2 to 20 (MIXED: the ensemble leads up to UTD 10, two critics catch up at 20). 26: the ensemble's data mask (NO CHANGE). 37: operator time held at 25 % by the controller; asking beats random requests (+16.5 AULC) and saves 37 % of the operator steps (BETTER). 51: graded imitation with the temperature limit (+4.9, n.s.; BETTER). 52: grading without imitation on the hex peg, every filter including the perfect one (NO CHANGE). 60: AQI with the controller, with and without imitation (−37 % operator steps; BETTER). 66: the temperature limit lifts the imitating robots' training success without help from 1–3 % to 30–43 % (BETTER). Updated: the overview cards and the five answers (slides 3–4), the timeline (about 1 700 runs, the follow-up study as its last stage), the verdict of the hex timing slide (OPEN → MIXED: the rate failed, and held at 25 % asking saved operator time), the gate table, the score table, the four section summaries (rows of the follow-up study instead of the open rows), the table of each method in each setting (new rows for the temperature limit and the UTD; no "open" cells left), the open questions (three points settled, four mechanisms open) and the register. The notes, explanations and glossary (temperature limit, outcome filter, follow-up study) cover every new slide and link [phase4_results.md](phase4_results.md). The sampled-action results stay out of the deck (the user's rule of 8 Dec). The new build was merged into the user's deck shape by shape: shapes that neither the user nor the generator changed are the user's, byte for byte; replaced shapes keep the user's ids, so the 8 comment threads keep their anchors. From slide 25 on, pages moved by up to 13; the tables below use the numbers of 21 Dec. The user's version before this revision: `_user_versions/AQI-HIL-SERL_Summary_of_findings_2026-12-21_1248_before_follow_up.pptx`; the generator before it: `_summary/backup_2026-12-21_before_follow_up/`.

| what | where |
|---|---|
| deck | `presentation_bundle/output/AQI-HIL-SERL_Summary_of_findings.pptx` (the user's working file; local, never pushed). Earlier user versions: `presentation_bundle/output/_user_versions/` |
| PDF copy | `presentation_bundle/output/AQI-HIL-SERL_Summary_of_findings_revised_2026-12-21.pdf` (101 pages, the appendix at the end, made from the user's deck; the PDFs of 16 and 17 Dec are superseded; the PDFs of 8, 9 and 10 Dec are superseded; the first version's PDF, with the user's comments, is kept unchanged next to it) |
| speaker notes | `presentation_bundle/output/AQI-HIL-SERL_Summary_of_findings_speaker_notes.md`. For each slide: what is compared, the settings, how to read it, the result, the limits; since 16 Dec also a plain explanation, every result line explained, the per-tier numbers, the names and measures on the slide, and clickable sources |
| per-tier pages | hidden appendix of the deck, slides 75–101 (a contents page, then one page per averaged learning-curve graph, split by operator tier, with a table per tier). The separate file of 16 Dec (`…_per_tier.pptx` and `.pdf`) is superseded; `build_summary.py --companion` still builds it. The main slides' notes name the page |
| generator | `presentation_bundle/output/_summary/`: `make_figs.py`, `deck.py`, `part1.py`–`part4.py`, `notes_explain.py`, `notes_more.py`, `build_summary.py` (see below) |

The generator files:
- `make_figs.py` writes the graphs to `gen/*.png`. It also writes `gen/runs.json`, which lists the runs, operators and seeds behind every curve, and `gen/tiers.json` with the per-tier graphs' numbers (`gen/t_*.png`).
- `deck.py` holds the slide building blocks.
- `part1.py`–`part3.py` build the sections; `part4.py` builds the per-tier pages.
- `notes_explain.py` holds the plain explanation of every slide and of each result line; `notes_more.py` adds it to the notes, with the per-tier lines, the glossary of names and measures, and the source links.
- `build_summary.py` builds the deck and writes the notes file. It also checks for campaign IDs, RQ numbers, "logged", over-long titles and slides without notes. It refuses to write over an existing deck unless `--overwrite` is given: build into a new file and compare it with the user's deck first.

To rebuild, run these from `presentation_bundle/output/_summary`. Matplotlib is a user install, so don't use `-I`. `make_figs.py graphs` redraws only the bar and dot graphs.

```bash
python -E -P -X utf8 make_figs.py
python -E -P -X utf8 build_summary.py <new file>.pptx
```

**Where each graph's numbers come from.**
- **Learning curves (`c_*`)** are drawn from the raw runs by the thesis's own code, `results/analysis/scripts/learning_curves.py`. They use the same data and rules as `figures/curves/` (mean ± 1 SD over the runs; a stopped run keeps its last value). Only the size and type are larger.
- **Other graphs (`g_*`)** take their numbers from thesis ch. 6 and from the documents named in the tables below.
- **Text-only slides** take their numbers from the same documents and thesis ch. 6–7:
  - the overview and setup (slides 3–8; slide 8 shows how training success and evaluation success are calculated);
  - the section summaries (18, 27, 38, 53, 63);
  - the four explanation slides of grading (40–43; slide 42 sketches the four ways a score can act: hard filter, discard, re-weight, imitation; slide 43, which study used which score and how, comes from the campaign configs in `examples/campaigns/`);
  - the table of each method in each setting (69);
  - the open questions (71);
  - the campaign register (73–74).
- **The last-campaign slide**, which followed [../extension_phase4.md](../extension_phase4.md), was removed by the user between 10 and 16 Dec.

Learning curves (`c_*`):

| slides | campaign | run folders in `results/` | results document |
|---|---|---|---|
| 12 | dependency with policy-oracle demonstrations (takeovers by the geometric oracle) | `first_machine/campaigns/po_rq1_campaign/` | thesis § 6.1 |
| 14 | ladder | `first_machine/campaigns/synthetic_suite/L0_original` … `L5_full` | [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md) |
| 15, 22, 33, 46, 55 | final study | `second_machine/2026-11_final_study/final/F1_hard`, `F2_standard` | [final_study_results.md](final_study_results.md), corrected in [extension_0_2_results.md](extension_0_2_results.md) (two NaN runs) |
| 16 | hex pilot, wider start | `second_machine/2026-11_extension_0-2/extension/P4_hexwide/` | [extension_0_2_results.md](extension_0_2_results.md) |
| 20 | ensemble ablation | `first_machine/2026-11_ensemble_fix_ablation/` | [ensemble_fix_ablation_results.md](ensemble_fix_ablation_results.md) |
| 21, 32 | comprehensive study A | `second_machine/2026-11_comprehensive_study/A_consistent/` | [comprehensive_study_results.md](comprehensive_study_results.md) |
| 45, 61 | comprehensive study B | `second_machine/2026-11_comprehensive_study/B_quality/` | the same; the AULC of slide 45 was computed for the slide |
| 24 | UTD pilot | `second_machine/2026-12_utd_pilot/U1_main/` | [utd_pilot_results.md](utd_pilot_results.md) |
| 30 | first asking experiment | `first_machine/campaigns/active_effect/` | thesis § 6.5 |
| 31 | asking rate | `first_machine/campaigns/active_ratematch/` | [first_machine_asking_rate_results_and_qa_log.md](first_machine_asking_rate_results_and_qa_log.md) |
| 47 | careful-operator control | the final study's folders + `second_machine/2026-11_careful_control/final_careful/F3_careful_hard`, `F4_careful_standard` | [careful_control_results.md](careful_control_results.md) |
| 48, 49 | imitation twins | `F2_standard` + `second_machine/2026-11_extension_0-2/final_twins/F4_careful_standard`, `F5_bc_standard`, `F6_bc_careful_standard` | [extension_0_2_results.md](extension_0_2_results.md) |
| 23, 35, 50, 58, 62, 65 | hex study | `second_machine/2026-11_phase3/X1_careless`, `X2_careful` | [phase3_results.md](phase3_results.md) |
| 25, 26, 37, 51, 52, 60, 66 | follow-up study (slide 66 also the hex study's two imitation arms) | `second_machine/2026-12_phase4/Y1_careless`, `Y2_careful`, `Y3_no_imitation`, `Y4_mask`, `Y5_update_rate` (66 also `2026-11_phase3/X1_careless`) | [phase4_results.md](phase4_results.md) |

Other graphs (`g_*`) and figures:

| slide | graph | numbers from |
|---|---|---|
| 10 | `g_tiers`: success per tier, original platform | `first_machine/campaign_reports/rq1_geometric/`, `rq1_policy_oracle/`; thesis fig. 6.1 |
| 11 | `g_icc_pretrain`: seed success per tier without and with pre-training, ICC(1,1) step by step | the same reports (27 trials per seed) |
| 13 | `g_ladder`: steps to the first success without help | [first_machine_novice_test_and_ladder.md](first_machine_novice_test_and_ladder.md) |
| 17 | `g_hex_tiers`: AULC of experts and intermediates | [phase3_results.md](phase3_results.md) |
| 34 | `g_rate`: success against operator time | thesis fig. 6.4 |
| 36 | `g_hex_timing`: insertions per 100 operator steps, three windows | [hex_asking_offline.md](hex_asking_offline.md) |
| 44 | `g_scores`: AUROC of six scores against the careless label | `results/analysis/outputs/audit_ei/` (`audit_compare.py`), [comprehensive_study_results.md](comprehensive_study_results.md) § 4, [final_study_results.md](final_study_results.md) |
| 56 | `g_final_effort`: success, steps and operator steps | [final_study_results.md](final_study_results.md); HIL-SERL 97.3 % without the two NaN runs ([extension_0_2_results.md](extension_0_2_results.md)) |
| 57, 59 | `g_hex_contrasts`, `g_hex_steps`: the hex study's contrasts and AULC step by step | [phase3_results.md](phase3_results.md) § 2 |
| 70 | `g_tier_overview`: eight main results over all runs and per operator tier | `gen/tiers.json` (the runs of the learning curves; final study and hex study); `make_figs.py overview` redraws it |

## 6. Other material you gave me (not data, kept where it is)

| what | where |
|---|---|
| your edited versions of the Siemens deck | `presentation_bundle/output/_backup/` (every version since 5 Nov, 21:36); current: `presentation_bundle/output/AQI-HIL-SERL_Siemens_short_updated.pptx` |
| deck generators | `presentation_bundle/output/_siemens/` (short deck), `presentation_bundle/output/_build/` (long deck), `presentation_bundle/output/_summary/` (summary of findings, 6 Dec, § 5b) |
| thesis LaTeX draft | `thesis/` at the repo root since 15 Nov (git-excluded via `.git/info/exclude`, never pushed); the old copy in `%USERPROFILE%\OneDrive\Downloads\Thesis+Starter+Kit++(Status+24.03.25)\…\50 Thesis\20_MA_Thesis_LaTeX` is frozen |
| papers and planning documents | `%USERPROFILE%\OneDrive\Work Computer\` |

## 7. Gaps — what is not here yet

- Phase 3's checkpoints (§ 3e): only on the second machine; keep them (a reserve-run analysis may need them).

- ~~The first machine's raw run folders~~: complete since 14 Nov (`results/first_machine/campaigns/`).
- ~~The ensemble-fix ablation's run folders~~: complete since 14 Nov.
- Network weights of any machine: not kept anywhere in `results/`. Only needed to re-run a ruler.
