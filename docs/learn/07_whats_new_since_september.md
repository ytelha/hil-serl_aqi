# 07 — What changed since September: the new stack, the campaigns, where the results stand

<!-- RUNS-SUMMARY START -->
> **Run-by-run check** (every run of these campaigns is listed at the end, under [Every run (per-run records)](#every-run-per-run-records); generated from the raw runs by `results/analysis/scripts/run_tables.py`):
>
> - **Asking: rate sweep:** 108 runs, all with a result. Success differences that hold pair by pair and without the most extreme pair: asks 55 % vs operator decides (fixed ensemble) (+13.2 pp, 13/3/2); asks 55 % vs operator decides (fixed ensemble) (experts and intermediates) (+19.1 pp, 9/1/2); asks 55 % vs HIL-SERL (experts and intermediates) (+13.3 pp, 8/1/3). Driven by a single pair (shrinks or reverses without it): asks 10 % vs operator decides (fixed ensemble) (-4.1 pp, 9/7/2); asks 55 % vs HIL-SERL (+8.0 pp, 10/4/4); asks 30 % vs random, as asks 30 % (+4.9 pp, 10/5/3). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 69 of 108 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 35 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Perfect quality score (oracle), with and without asking:** 90 runs, 1 without a result (1 crashed, no result). Driven by a single pair (shrinks or reverses without it): perfect score (+ hard filters + imitation) vs operator decides, keep everything (-5.8 pp, 9/6/3); asks 30 % + perfect score vs asks 30 % (-4.1 pp, 7/4/7). The other 5 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 34 of 89 valid runs converged; asks 30 % + perfect score vs operator decides, keep everything later in 15 of 18 pairs (p < 0.001); asks 30 % + perfect score vs asks 30 % later in 9 of 18 pairs (p 0.004); 5 of 7 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Novice test: score, filters and imitation one at a time:** 36 runs, 1 without a result (1 crashed, no result). Success differences that hold pair by pair and without the most extreme pair: score + imitation vs keep everything (-57.4 pp, 0/6/0); imitation only vs keep everything (-52.5 pp, 0/6/0). Driven by a single pair (shrinks or reverses without it): hard filters only vs keep everything (+13.3 pp, 3/2/0). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 12 of 35 valid runs converged; 5 of 5 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner; ruler 9 trials × 20 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Ladder: HIL-SERL from the original platform to the new stack:** 27 runs, all with a result. Driven by a single pair (shrinks or reverses without it): + one update per step (new stack) vs + mini-evaluation (+34.6 pp, 3/0/0); new stack without channel vs + one update per step (new stack) (-9.9 pp, 0/1/2); new stack with rolling stop vs + one update per step (new stack) (-3.7 pp, 1/1/1). The other 3 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 26 of 27 valid runs converged; 4 of 4 comparisons show no clear difference; 2 not compared (different stop rules or caps). *Budget and measurement:* cap 30 000 env steps, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Ensemble-fix ablation (new stack):** 96 runs, all with a result. Driven by a single pair (shrinks or reverses without it): warm start + LR/2 vs first ensemble (K 10, M 2) (-4.0 pp, 3/5/4); fixed ensemble (all four) vs first ensemble (K 10, M 2) (-4.0 pp, 2/5/5); with warm start vs HIL-SERL (+3.1 pp, 4/2/6); HIL-SERL with warm start vs HIL-SERL (-3.7 pp, 4/3/5). The other 5 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: with warm start vs first ensemble (K 10, M 2): first success without help sooner in 12 of 12 pairs (p < 0.001); with warm start vs HIL-SERL: first success without help sooner in 10 of 12 pairs (p 0.039); HIL-SERL with warm start vs HIL-SERL: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 96 of 96 valid runs converged; first ensemble (K 10, M 2) vs HIL-SERL sooner in 6 of 12 pairs (p 0.031); with warm start vs HIL-SERL sooner in 9 of 12 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Sometimes-careless operator: discard vs re-weight, confirmation:** 36 runs, all with a result. All 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 40 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 14 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Comprehensive study A: ensembles and asking (consistent experts and intermediates):** 96 runs, all with a result. Driven by a single pair (shrinks or reverses without it): ensemble K 8 (operator decides) vs HIL-SERL (+4.9 pp, 5/1/6). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 96 of 96 valid runs converged; 9 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Comprehensive study B: grading with a 20 % careless expert, E2HiL, HiRIL:** 72 runs, 1 without a result (1 crashed after 193 steps, no result). Success differences that hold pair by pair and without the most extreme pair: HiRIL vs ensemble, keep everything (-21.4 pp, 0/8/1). The other 8 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 67 of 71 valid runs converged; HiRIL vs ensemble, keep everything later in 9 of 9 pairs (p 0.004); HiRIL vs HIL-SERL later in 9 of 9 pairs (p 0.004); 7 of 9 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Final study, harder campaign (3 demonstrations): asking x grading:** 84 runs, all with a result. All 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: asks 15 % vs ensemble, keep everything: first success without help later in 11 of 12 pairs (p 0.006); AQI (asks + discard) vs ensemble, keep everything: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 84 of 84 valid runs converged; asks 15 % vs ensemble, keep everything later in 10 of 12 pairs (p 0.012); AQI (asks + discard) vs ensemble, keep everything later in 11 of 12 pairs (p 0.006); asks 15 % vs random requests sooner in 8 of 12 pairs (p 0.039); 4 of 7 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Final study, standard campaign (6 demonstrations): asking x grading:** 84 runs, all with a result; 2 diverged numerically (NaN in the learner), left out of every comparison: hilserl_exp00_s1, random-15_nov00_s1. All 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: AQI (asks + discard) vs ensemble, keep everything: first success without help later in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 82 of 82 valid runs converged; asks 15 % vs ensemble, keep everything later in 9 of 12 pairs (p 0.021); asks 15 % vs random requests sooner in 7 of 11 pairs (p 0.016); ensemble, keep everything vs HIL-SERL sooner in 8 of 11 pairs (p 0.039); 4 of 7 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful-operator control, harder campaign (3 demonstrations):** 36 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything vs careless operator, keep everything (+4.9 pp, 5/3/4); careful operator, keep everything vs careless operator, perfect filter (+3.7 pp, 5/4/3). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful-operator control, standard campaign (6 demonstrations):** 36 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything vs careless operator, perfect filter (+4.9 pp, 4/2/6). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 36 of 36 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careful operator, keep everything (first run) (-4.9 pp, 4/4/4). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study:** 48 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careful operator, keep everything (rerun) vs careless operator, keep everything (+3.1 pp, 2/3/7). The other 2 success comparisons: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 48 of 48 valid runs converged; 3 of 3 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Imitation on the standard task (phase 1): learning from corrections with and without imitating them:** 108 runs, all with a result. Driven by a single pair (shrinks or reverses without it): careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out (+6.8 pp, 6/1/5). The other 7 success comparisons: within noise or no difference. Speed differences with sign test p < 0.05: careless, imitate all vs careless, keep everything (no imitation): first success without help sooner in 11 of 12 pairs (p 0.006); careful, imitate all vs careful, keep everything (no imitation): first success without help sooner in 11 of 12 pairs (p 0.006); careful, imitate all vs careless, imitate, perfect filter: first success without help sooner in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 108 of 108 valid runs converged; careless, imitate all vs careless, keep everything (no imitation) sooner in 8 of 12 pairs (p 0.039); careful, imitate all vs careful, keep everything (no imitation) sooner in 10 of 12 pairs (p 0.012); 6 of 8 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 7 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Harder-task pilot: hex peg (phase 2):** 12 runs, all with a result; 1 diverged numerically (NaN in the learner), left out of every comparison: keepall_int00_s0. Driven by a single pair (shrinks or reverses without it): ensemble, imitate all vs ensemble, keep everything (-25.9 pp, 0/3/0). The other 1 success comparison: within noise or no difference. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 11 of 11 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 9 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Harder-task pilot: hex peg from a wider start range (phase 2):** 12 runs, all with a result; 2 diverged numerically (NaN in the learner), left out of every comparison: hilserl_int00_s0, keepall_int00_s0. Driven by a single pair (shrinks or reverses without it): ensemble, keep everything vs HIL-SERL (+22.2 pp, 2/1/0); ensemble, imitate all vs ensemble, keep everything (-21.0 pp, 1/2/0). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 9 of 10 valid runs converged; 2 of 2 comparisons show no clear difference. *Budget and measurement:* cap 30 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 10 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Smoke test of the new arms on the hex peg from a wider start range (phase 2):** 8 runs, all with a result. Ruler by tier: intermediate 72 %. *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 4 of 8 valid runs converged; median by tier: intermediate > 7 571. *Budget and measurement:* cap 8 000 env steps, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row; ruler 9 trials × 8 checkpoints, evaluation success = best window of 3 (see `docs/thesis/training_budget_and_measurement.md`).
> - **Phase 3: main study on the hex peg, careless and careful operators:** 216 runs, all with a result. AULC differences that hold pair by pair and without the most extreme pair: careless: imitate, discard lowest 40 % vs careless: imitate all (+9.6 pp, 9/1/2); careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out (+14.1 pp, 10/1/1); careless: imitate all vs careful: imitate all (-10.0 pp, 1/9/2); careless: asks 15 % vs careless: random requests (+14.5 pp, 11/1/0); careful: imitate all vs careful: keep everything (+7.2 pp, 9/1/2); careless: keep everything vs careful: keep everything (-6.9 pp, 1/10/1); careless: asks 15 % + imitate all vs careless: imitate all (+5.6 pp, 10/2/0); careful: AQI vs careful: HIL-SERL (+21.6 pp, 12/0/0). Driven by a single pair (shrinks or reverses without it): careful: E2HiL vs careful: HIL-SERL (+3.5 pp, 7/2/3). The other 11 AULC comparisons: within noise or no difference. Speed differences with sign test p < 0.05: careless: asks 15 % vs careless: random requests: first success without help sooner in 10 of 12 pairs (p 0.039); careless: imitate all vs careless: keep everything: first success without help sooner in 10 of 12 pairs (p 0.039); careless: keep everything vs careful: keep everything: first success without help later in 10 of 12 pairs (p 0.039); careful: AQI vs careful: HIL-SERL: first success without help sooner in 12 of 12 pairs (p < 0.001). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 214 of 216 valid runs converged; careless: asks 15 % vs careless: random requests sooner in 8 of 12 pairs (p 0.039); careful: AQI vs careful: HIL-SERL sooner in 11 of 12 pairs (p < 0.001); 18 of 20 comparisons show no clear difference. *Budget and measurement:* fixed budget of 20 000 env steps for every run; ruler 9 trials per checkpoint, every 2 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
> - **Phase 4: temperature limit, operator-time controller, learning without imitation, critic ensemble:** 300 runs, all with a result. AULC differences that hold pair by pair and without the most extreme pair: controlled asking vs controlled random requests (+16.5 pp, 11/0/1); AQI with imitation (limit) vs ensemble, keep everything (+10.2 pp, 10/1/1); AQI with imitation (limit) vs AQI without imitation (+13.3 pp, 11/1/0); ensemble, keep everything vs HIL-SERL, UTD 2 (+8.9 pp, 10/2/0); controlled asking, mask 0.7 vs controlled random requests (+18.9 pp, 12/0/0). Driven by a single pair (shrinks or reverses without it): no imitation: perfect filter vs ensemble, keep everything (-4.6 pp, 4/7/1). The other 21 AULC comparisons: within noise or no difference. Speed differences with sign test p < 0.05: imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit: first success without help sooner in 10 of 12 pairs (p 0.039); controlled asking vs controlled random requests: first success without help sooner in 12 of 12 pairs (p < 0.001); AQI with imitation (limit) vs ensemble, keep everything: first success without help sooner in 11 of 12 pairs (p 0.006); AQI with imitation (limit) vs AQI without imitation: first success without help sooner in 12 of 12 pairs (p < 0.001); ensemble, UTD 20 vs ensemble, keep everything: first success without help later in 10 of 12 pairs (p 0.039); ensemble, keep everything vs HIL-SERL, UTD 2: first success without help sooner in 10 of 12 pairs (p 0.039); ensemble, no mask vs ensemble, keep everything: first success without help later in 11 of 12 pairs (p 0.006); controlled asking, mask 0.7 vs controlled random requests: first success without help sooner in 10 of 12 pairs (p 0.039). *Steps to convergence* (`docs/thesis/steps_to_convergence.md`): 300 of 300 valid runs converged; imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit sooner in 8 of 12 pairs (p 0.039); controlled asking vs controlled random requests sooner in 10 of 12 pairs (p 0.002); AQI with imitation (limit) vs ensemble, keep everything sooner in 9 of 12 pairs (p 0.004); AQI without imitation vs ensemble, keep everything later in 7 of 12 pairs (p 0.016); AQI with imitation (limit) vs AQI without imitation sooner in 11 of 12 pairs (p < 0.001); ensemble, UTD 20 vs HIL-SERL, UTD 20 later in 9 of 12 pairs (p 0.021); ensemble, UTD 20 vs ensemble, keep everything later in 9 of 12 pairs (p 0.021); ensemble, keep everything vs HIL-SERL, UTD 2 sooner in 8 of 12 pairs (p 0.039); controlled asking, mask 0.7 vs controlled random requests sooner in 11 of 12 pairs (p < 0.001); 18 of 27 comparisons show no clear difference. *Budget and measurement:* fixed budget of 20 000 env steps for every run; ruler 9 trials per checkpoint, every 2 000 env steps; AULC = mean success on one common grid (see `docs/thesis/training_budget_and_measurement.md`).
<!-- RUNS-SUMMARY END -->

*Added 2026-11-08; updated 2026-11-10 with the latest runs on both machines (the comprehensive study and the
ensemble-fix ablation) and the data home `results/`; **updated 2026-11-27** with the final study, the careful-operator
control and extension phases 0–2 (§ 4), and phase 3, which is running (§ 2.6); **corrected 2026-12-07:** the teacher
dependency (§ 2.1, § 4).
Everything since 10 Nov is also summarised in one file: `presentation_bundle/output/results_since_10_november.md`. Parts 01–05 were written on 29 September. Read this part
after part 02. Every item points to the file or the doc that holds the details.*

---

## 1. New in the code: the "new stack" and the operator model

The **new stack** is the set of switches the second machine has run since October, and both machines ran in
November. All of them are off by default, so older campaigns stay reproducible.

| feature | what it does | switch | code |
|---|---|---|---|
| rotation control | the synthetic operator also turns the tool back to an insertable orientation, and pushes only once position *and* orientation are aligned | `--synthetic_rotation_control` | `aqi/operator_model.py` |
| orientation box | the environment limits how far the tool can tilt and twist (±0.1 / ±0.1 / ±0.4 rad), as on the real robot | campaign config | `examples/experiments/sim_peg_insertion/config.py`, `wrapper.py` |
| twist channel | the operator's monitor also reacts to tilt or yaw errors, so a twisted but centred peg is taken over before it jams | `--synthetic_orientation_monitor` | `aqi/operator_gate.py` (`MonitoringSignal`) |
| mini-eval stop rule | a run stops when a small autonomous test (5 poses, every 2 000 steps) passes ≥ 0.6 twice in a row; independent of how often the operator helped | `--converge_mode eval` | `examples/train_aqi_rlpd.py` |
| **fixed update ratio** | exactly one learner update per robot step; the actor waits for the learner. Without it the ratio depends on the GPU (about 0.45 on the first machine) | `--utd_ratio 1` | `serl_launcher/utils/update_ratio.py` |
| takeover channels | logs which monitor channel caused each takeover and how it ended (logging only) | `--log_takeover_channels` | `train_aqi_rlpd.py` |
| sometimes-careless operator | a hidden careful / careless state per takeover, logged as ground truth (see part 06) | `--synthetic_inconsistent`, `--synthetic_bad_share`, `--synthetic_bad_persistence` | `aqi/operator_model.py` |
| discard filters | drop the lowest-scored share of takeovers after a warm-up; also by the hidden label (perfect filter) or at random (control) | `quality_filters: score_filter / oracle_filter / random_filter`, `quality_drop_fraction` | `aqi/runtime.py` → `_discard` |
| quality oracle | a takeover score from the simulator's truth (trouble removed, jam, outcome): a ceiling, not deployable | `quality_score_mode: oracle` | `aqi/quality.py` → `oracle_q` |
| OR arm, held requests, smooth hand-over | the operator may step in unasked while the robot asks; a request stays on until answered; operator and robot actions are blended at the hand-over | `--synthetic_request_or`, `--synthetic_request_hold_steps`, `--synthetic_handover_steps` | `train_aqi_rlpd.py`, `aqi/operator_gate.py` |
| shorter ruler | skip the pre-training checkpoints and score only the newest 8: 36 % of the ruler time, no score changed on 57 runs | `eval: skip_pretrain`, `newest: 8` in the campaign config; re-score a finished campaign with `examples/ruler_reselect.py --skip_pretrain --newest 8` | `examples/ruler_select.py` (patch 0037; the first machine doesn't have it) |
| E2HiL and HiRIL on the new stack | both baselines run with rotation control, the twist channel, the mini-eval stop and the fixed ratio, also with the careless operator | E2HiL: mode `e2hil`; HiRIL: its own trainer | `examples/train_hiril.py`; docs `e2hil_baseline.md`, `hiril_baseline.md` |
| synthetic-operator test suite | one driver for ladders, pilots, the careless-operator experiments and the comprehensive study, including the export of results | `examples/synthetic_suite.py --suite …` | `docs/synthetic_suite.md` |

**Exercise:** for each row, open the file and find where the switch is read. Then explain in one sentence why it is
off by default.

## 2. What ran, and what came out — in time order

All numbers are for **experts and intermediates**. Since 8 November the novice is out of every result except the
teacher dependency. **Compare methods only within one campaign** (§3).

### 2.1 First machine, old stack (September–October)

Asynchronous learner (about 0.45 updates per step), an operator that couldn't turn the peg.

| campaign | question | result | read it as |
|---|---|---|---|
| teacher dependency | does the robot inherit its teacher? | in 3 of 5 configurations: ICC 0.60 with geometric operators, 0.99 with policy-oracle demonstrations, 0.66 for HIL-SERL in the asking-rate campaign; not with 5 seeds (0.30) or demo pre-training (0.00). All three tiers; this result keeps the novice | holds for the old stack with novices. The 0.99 campaign used the policy oracle for the demonstrations only (every takeover was geometric), and it also drew other operators and could stop earlier, so its wider gap is not explained |
| first vs fixed ensemble | can 8–10 critics learn as well as 2? | the first version: 79 vs 92 %, but 3 wins, 3 losses (p = 1.0); it converged later in 7 of 8 pairs. The fixed version: 95 vs 89 %, p = 0.18 | the first version's main problem was slower convergence, not lower success |
| first asking experiment | does asking at the right time help? | a fifth of the help, but 75 vs 91 % success; random timing only 56 % | asking about 1 step in 10 was too little |
| asking rate | how often should the robot ask? | asking in the 55 % most uncertain steps: 94 % against the fixed ensemble's 75 % (p = 0.021) and HIL-SERL's 81 % (p = 0.039), with the same help | a within-campaign result on the old stack, against references that were weak in that campaign; **not replicated on the new stack** (§2.4) |
| grading with the critics' comparison | does the counterfactual advantage grade corrections? | no: AUROC 0.15 (inverted), −5 points in training | confirmed by every later test |
| quality oracle | would a perfect score help? | 85.8 → 94.1 % (operator decides) and 95.7 → 100 % (robot asks) | three things changed at once; for novices the novice test settled it (§2.4b) |

Docs: [`thesis/first_machine_latest_experiments_guide.md`](../thesis/first_machine_latest_experiments_guide.md),
[`thesis/active_ratematch_results_and_qa_log.md`](../thesis/active_ratematch_results_and_qa_log.md),
[`thesis/aqi_oracle_quality_results_and_qa_log.md`](../thesis/aqi_oracle_quality_results_and_qa_log.md).

### 2.2 Second machine, new stack (24–29 October, 58 runs)

| campaign | result |
|---|---|
| operator alone | rotation control: twisted-cuboid rescue 10–13 → 100 %. The expert tolerates 8° of yaw; at a takeover the peg is off by about 21° |
| training starts sooner | first success without help after about 4 300 instead of 16 600–20 300 steps. Five settings changed at once; the first machine's ladder attributed the gain later (§2.4b) |
| careless operator (40 %), scores | behavioural score 0.70 within a run, length 0.69, hindsight 0.65; outcome, progress and the critics' comparison at about chance (part 06) |
| careless operator, training | discard vs re-weight by the behavioural score: 93 vs 94 % success, and no difference in speed (5 sooner, 2 later, 5 ties of 12 pairs, p = 0.45; corrected 5 Dec 2026: the earlier "10 of 12 pairs, p = 0.039" counted differences below 1 000 steps) |

Docs: [`thesis/second_machine_latest_experiments_guide.md`](../thesis/second_machine_latest_experiments_guide.md),
[`thesis/second_machine_synthesis.md`](../thesis/second_machine_synthesis.md),
[`thesis/inconsistent_operator_results_and_qa_log.md`](../thesis/inconsistent_operator_results_and_qa_log.md).

### 2.3 RWTH cluster

- **Counterfactual study, 29 September:** better-grounded critic scores all rank below chance against the
  simulator's truth ([`counterfactual_score_study.md`](../counterfactual_score_study.md)).
- **Small E2HiL campaign, 5 November:** failed technically (a rendering stall at step 201). No result.

### 2.4 The latest runs: both machines on the new stack (November)

| | first machine: ensemble-fix ablation | second machine: comprehensive study |
|---|---|---|
| runs | 96: 8 arms × 6 operators × 2 seeds | 168: Study A (critics, asking) 96, Study B (grading, 20 % careless expert) 72 |
| what came back | the report, then the slim run folder (13 Nov) | the full export |
| details | [`thesis/ensemble_fix_ablation_results.md`](../thesis/ensemble_fix_ablation_results.md) | [`thesis/comprehensive_study_results.md`](../thesis/comprehensive_study_results.md) |

**Both together** ([`thesis/latest_runs_both_machines.md`](../thesis/latest_runs_both_machines.md)):

1. **The task is at the ceiling.**
   - Every method reaches about 90–99 % on the ruler within about 6 000–9 000 steps.
   - There is no teacher dependency left (ICC ≈ 0).
   - Final success no longer separates methods; speed and human effort do.
2. **The machines agree.** HIL-SERL reaches 93.5 % with 39 % help on both. With one update per step, the level no
   longer depends on the machine.
3. **Ensembles.**
   - Any number of critics (4, 8, 10, 16) matches HIL-SERL, and converges faster.
   - The first version no longer fails, so no part of the fix is needed for the final policy (96–100 % at the last
     checkpoint in every arm).
   - The warm start is the one change that makes ensembles faster: 78 against 42 % (first version) and 23 % (HIL-SERL)
     on the ruler after 4 000 steps. De-pessimisation adds nothing, and the warm start slows plain HIL-SERL.
   - Ensembles need slightly less help (10 of 12 pairs, p = 0.039).
4. **Asking does not replicate.** Asking at 40–70 % gives the same success as the operator deciding, with more help
   (45–56 vs 38 %); random requests do as well.
5. **Grading.**
   - With a 20 % careless expert the behavioural score reaches 0.76 within a run, which is "valid". Hindsight reaches
     0.74, and the score keeps 0.72 without its length term.
   - No training gain is visible at the ceiling.
   - The critics' comparison stays at chance against carelessness. In the ablation it points the wrong way whenever
     the critics are optimistic (one-critic target or warm start).
6. **Baselines.**
   - E2HiL: same success, probably slower (later in 7 of 8 pairs, not significant; one E2HiL run crashed).
   - HiRIL: not fairly tested. Its requests last 2.7 steps on average, and the operator answered only 7.5 % of them.
7. **Measurement problems found:**
   - the ruler's 3-checkpoint window meets the early stop badly: a policy still unstable at the stop scores low;
   - one E2HiL run crashed and was counted as finished.

### 2.4b First machine, early November: the novice test and the ladder

Found on 14 Nov in the first machine's full run folder; until then the docs called both "not run". Details:
[`thesis/first_machine_novice_test_and_ladder.md`](../thesis/first_machine_novice_test_and_ladder.md).

| campaign | question | result | read it as |
|---|---|---|---|
| novice test (4–5 Nov, novices only, 6 runs per arm) | which part of the perfect-score arms collapses the novice? | imitation alone: 13 %; score + imitation without filters: 8 %; score as replay priority only: 68 %; filters only: 80 %; ensemble extended: 65 % | **imitating a novice's corrections** collapses the novice, not grading them |
| ladder (5–6 Nov, HIL-SERL, 3 runs per setting) | which new-stack change removes the slow start? | first unaided success 18 275 steps (original) → 7 118 (+ rotation control) → 4 464 (full stack with one update per step); the box and the stopping rule don't speed learning | the operator who can turn the peg can rescue (7–13 → 70–100 %), and one update per step does the rest |

### 2.5 Still open

| what | status on 27 Nov |
|---|---|
| raw run folders of the first machine's older campaigns (above all the quality oracle) | done 14 Nov: the 15 valid campaigns are in `results/first_machine/campaigns/` |
| a measure that isn't at the ceiling, and a harder task | done: the hex peg from a wider start range (phase 2) and a fixed budget with the area under the learning curve as the primary measure (phase 3) |
| novice test | **ran 4–5 Nov** (found 14 Nov): the imitation loss collapses the novice, not the score; see [`thesis/first_machine_novice_test_and_ladder.md`](../thesis/first_machine_novice_test_and_ladder.md) |
| phase 3 results | done 1 Dec (§ 2.6). **Sampled-action test, 1 Dec** ([results](../thesis/sampled_ruler_results.md)): with sampled actions the finished imitation policies fall from 88–100 % to 10–26 % on training's own starts, the others stay at 100 %, and the starts themselves cost nothing. So the policy's randomness explains the gap. Open: does the rising temperature cause it? A test would limit the temperature (reserve runs) |
| does the ensemble allow many critic updates per step (REDQ)? | **tested 1–2 Dec** (24 runs, [results](../thesis/utd_pilot_results.md)): at 20 instead of 2 critic updates per step, both learn faster, HIL-SERL's two critics most (AULC 57 → 84 %); their over-estimation does not grow. So this reason for the ensemble does not apply here; more updates per step help either way |
| HiRIL with requests an operator can answer | not planned; a limitation of the thesis |
| porting AQI to the lab's real UR5 | planned; waiting for the lab's repo |

### 2.5b A new metric for every study: steps to convergence (1 Dec)

*Steps to convergence* is the environment step at which a run first met its own stop rule (in phase 3: its would-be
stop). It is now in the records of every campaign and explained in
[steps_to_convergence.md](../thesis/steps_to_convergence.md). Three things to remember:
1. **Always give the number of converged runs.** Older averages used only the runs that converged and hid the slow ones:
   the first ensemble's 37 795 steps become at least 42 880 when its 5 runs that did not converge count with their
   cap.
2. **Small differences are ties.** The mini-evaluation runs about every 2 000 steps and cannot end a run before about
   step 5 000, so differences below 1 000 steps mean little.
3. **It complements AULC.** Steps to convergence says when a run first became good enough to stop. AULC says how good
   it was over the whole training. In phase 3, grading raises AULC but does not make convergence consistently faster.

### 2.5c Learning curves for every study (1 Dec)

[learning_curves.md](../thesis/learning_curves.md) shows every campaign as curves, in the style of the HIL-SERL and
REDQ papers. Each results document shows its own graphs, and chapter 6 has eight of them. How to read them:
1. **Line and band:** the mean over the runs ± 1 standard deviation. The band shows how much the runs differ. It is
   not a significance test, so use the paired tests for that.
2. **Running averages:** training success, intervention rate and episode time are averages over the last 20 episodes.
   Every episode counts equally, so the intervention rate differs from the operator time.
3. **Stopped runs** keep their last value, and a line turns pale once half of its runs have stopped.
4. **Evaluation and training show different policies:** the ruler takes the most likely action, training samples its
   actions. With imitation, the two curves can look completely different (§ 2.6).

### 2.6 Phase 3 of the extension study (24 Nov – 1 Dec, analysed)

*The thesis calls this study "the hex study" (chapter 6, § 6.4; the blind spot is § 6.8).*


The main study on the hex peg from the wider start range, on the second machine
([spec](../extension_phase3.md), [plan](../thesis/extension_study_plan.md) § 0). **Results:
[phase3_results.md](../thesis/phase3_results.md).** All 216 main runs are valid. What to remember:
1. **Grading works under imitation on a second task:** +9.6 AULC points over imitating everything, +14.1 over a random
   discard.
2. **Asking saved nothing on hex,** and asking and grading do not add up. A weak score is **not** the reason: in AQI
   its AUROC is 0.85. The score depends on imitation: 0.81–0.85 with it, 0.52–0.64 without. The audits' 0.76 and
   0.60 mix both (*The score, arm by arm*, in the results document).
3. **E2HiL had no effect.**
4. **The ruler has a blind spot.** It runs the deterministic policy. All 108 imitation runs lose nearly all unaided
   success in training while SAC's temperature rises more than 50-fold. Figure 3 there shows it. Be ready to explain
   the difference between the deterministic and the sampled policy.
5. **Read "better" with the measure's direction:** more operator steps is worse. The machine's report got this wrong.

The design:
- **Operators:** 3 experts and 3 intermediates, each in a careful and a sometimes-careless version. No novices: their
  careful and careless corrections differ least.
- **Arms:** HIL-SERL, E2HiL (and its mask alone), keep everything, imitate all, imitate + discard by the score,
  imitate + random discard, imitate + perfect filter, asking 15 %, random requests, asking + imitation, AQI.
- **Measurement:** every run trains exactly 20 000 steps, with checkpoints every 2 000 environment steps; the primary
  measure is the area under the learning curve; a divergence guard restarts a run once if its learner goes NaN.
- **New code:** `serl_launcher/utils/run_guard.py` (fixed budget, checkpoints on environment steps, divergence guard,
  local learner metrics), `examples/phase3_analysis.py` (the fixed contrasts), `tools/run_phase3_unattended.sh` and
  `tools/phase3_watchdog.sh`.

### 2.7 Phase 4, the last campaign (7–20 Dec, analysed 20 Dec)

Phase 3's task, operators, demonstrations and ruler again, on the second machine
([spec](../extension_phase4.md)). **Results: [phase4_results.md](../thesis/phase4_results.md).** All 300 main runs
are valid. What to remember:
1. **The temperature limit works.** With SAC's temperature held at 0.01, the imitation policies act alone in training
   again: 30–43 % of the late episodes instead of 1–3 %. Sampled actions no longer hurt them. They are still slow
   (30–48 steps per insertion against 10). The geometric operator therefore still steps in on most late episodes.
2. **Asking's timing beats chance.** A new controller gave asking and random requests the same operator time (about
   25 % of the steps). Asking learned faster: +16.5 AULC points, 11 of 12 pairs better. Be ready for the question
   "was it the timing or the early help?" Asking spends a little more operator time early. Allowing for it leaves
   about 14 points (§ 5 of the results).
3. **Asking saves operator time:** 37 % fewer operator steps than the operator deciding alone, and the same learning
   speed. The full method with imitation also saves 37 % and learns faster (+10.2). Phase 3's "asking saves nothing"
   came from a fixed request rate whose operator time was not controlled.
4. **Grading:** with the limit, its AULC gain over imitating all (+4.9) is not significant. It still makes the robot
   act alone more often. Without imitation nothing helps, not even a perfect filter. A careless correction is still a
   true transition for the critics. Only imitation copies the careless action.
5. **The ensemble:** two critics gain more from extra critic updates per step (69.8 → 80.7 AULC from 2 to 20) than
   the ensemble (78.7 → 85.3 at 10, then 71.3 at 20). At 20 the ensemble over-estimates less, as REDQ says, but it
   starts slower. Masks of 0.7 and 0.8 do the same, and without a mask learning tends to be slower.

The design:
- **Campaigns:** with imitation and the limit (Y1, careless; Y2, careful), without imitation (Y3: every way of using
  the corrections, and AQI without imitation), the mask (Y4) and the update rate (Y5). 12 runs per arm, fixed budget
  of 20 000 steps, as in phase 3.
- **New code:** `--temperature_max` (the limit), the operator-time controller in the asking gate (target 25 %),
  `--cta_ratio` for 5, 10 and 20 critic updates, the mask's keep probability, the critics' bias on the ruler,
  `examples/phase4_analysis.py`, `tools/run_phase4_unattended.sh`.

## 3. Five lessons that change how you read every result

1. **On the first machine a seed doesn't fix a run (finding F3).**
   - The robot acts in real time while the learner updates as fast as the GPU allows. Small timing differences
     change which network acts in which episode.
   - The fixed ensemble with the operator deciding scored **95, 91 and 75 %** in three campaigns with identical
     settings. The same operator and seed moved by 16.5 points on average.
   - So: compare methods only within one campaign, run by run with the same operator and seed. Never pool machines.
   - With the fixed update ratio, both machines now give the same level (§2.4). Still run each comparison on one
     machine.
2. **The synthetic novice is too weak.**
   - It answers 2–9 of 100 ten-step requests: it would take over at step 14.
   - 97 % of its takeovers lie in failed episodes.
   - Its careless state hardly differs from its normal one.
   - So it drives several "novice" results, and it is left out of the results.
3. **Change one thing at a time.**
   - The quality-oracle runs changed the score, the outcome filter and the imitation loss together.
   - The move to the new stack changed five settings together.
   - The fixed ensemble changed four.
   - Each time, the effect is real but not attributed. The ablation then showed that on the new stack none of the four
     is needed, and *why* the old stack needed them is still open.
4. **A better operator made the task easy, so measure speed and effort.**
   - When every method reaches 90–99 %, final success can't show a difference.
   - What still differs is how fast the robot learns and how much the person has to help.
   - The next campaigns need a measure for that, such as ruler success at fixed step budgets, and a harder task.
   - Also: a ruler that averages 3 checkpoints punishes runs that stop right after they learned.
5. **Check that the test can work before reading its result.**
   - HiRIL "lost" because its operator couldn't answer requests that short.
   - The novice "collapsed" partly because a filter removed its corrections.
   - One E2HiL run crashed but counted as finished.
   - Look at how much help each arm actually got, and whether every run produced a result.

## 4. How the thesis story changed

| question | old stack (first machine, Sept–Oct) | new stack (both machines, Nov) |
|---|---|---|
| Does the robot inherit its teacher? | in three of five configurations, with novices; widest with policy-oracle demonstrations (cause not tested) | not with experts and intermediates: ICC ≈ 0 |
| Can many critics learn? | the fixed version matches HIL-SERL | every version matches HIL-SERL, and faster |
| Does asking help? | asking more often beat the operator's own judgement, within one campaign | no gain at the ceiling; it costs more help |
| Can a score grade corrections? | the critics' comparison fails | the behavioural score detects carelessness (valid); the critics' comparison fails; no training gain at the ceiling |

**The final study (15–19 Nov, 168 runs) settles the last questions** ([results](../thesis/final_study_results.md)).
Every operator was careless in 40 % of its takeovers, a stronger novice (s = 0.3) joined, and one campaign had only
3 demonstrations:
- every arm still ends at 91–95 %, and the operator no longer matters (ICC ≈ 0, also for the novice);
- asking in the 15 % most uncertain steps cuts the operator's share from 43 to 25 % and their steps by about a
  quarter, at the same success, but the robot trains about 30 % longer;
- asking beats random requests at the same rate (sooner, fewer operator steps): the timing of the critics'
  disagreement matters, the first significant result for it;
- grading changes nothing, and neither does the perfect filter: careless corrections still cost nothing;
- asking + grading = asking; against HIL-SERL it needs about half the operator steps at the same success and speed.

**The careful-operator control (19–20 Nov, 24 runs) measures what the carelessness cost**
([results](../thesis/careful_control_results.md)). It is the final study's keep-everything arm again, with the same
operators, seeds and demonstrations, but the operator is never careless:
- **Success:** the same (96.8 against 93.5 %, 7 better / 4 worse / 13 equal, p 0.55).
- **Training length:** the same (12 / 12).
- **Operator steps:** the same (11 / 13).
- **Only the start:** a hint that the careful runs start faster (+15 points after 4 000 steps, p 0.064).

Why it costs nothing:
- a careless takeover fails its own episode more often;
- but a learner that does not imitate the corrections treats the careless action as ordinary data about a bad action;
- and a dropped correction still sits in the online buffer.

So grading had nothing to recover. The open question, tested next, is what happens when the learner *does* imitate
the corrections.

**Extension study, phases 0–2 (20–23 Nov, 116 new runs) answers it**
([results](../thesis/extension_0_2_results.md)):
- **Imitation is the lever.** With careful operators, imitating the corrections (weight 0.1) stops training 2 000
  steps sooner and needs about 1 650 fewer operator steps, at the same success.
- **Under imitation, carelessness costs reliability:** after 8 000 steps the careless operator's runs are 15 points
  behind the careful operator's (p 0.016), and the last checkpoint reaches 85 against 100 %.
- **Grading now works:** discarding the lowest-scored 40 % recovers most of it (+13 points after 8 000 steps against
  imitating everything) and beats discarding a random 40 % (+15 points, p 0.031). Best arm: careless operator +
  imitation + discard, 97.5 % success with 35 % fewer operator steps than keeping everything without imitation.
- **No filter returns the operator's time:** even the perfect filter needs 470 more operator steps than a careful
  operator, because a careless takeover costs that time while it happens.
- **The careful control replicates** (same success; a small effort cost of carelessness, 3–4 points of operator share).
  Running the same configuration twice moves single pairs by about 7 points of success and 1 200 steps, so only pooled,
  paired tests count.
- **On a hex peg the operator matters again:** a novice at skill 0.15 needs about twice the training of an
  intermediate. The chosen task for the main study is the hex peg from a wider start range.
- **Five runs diverged numerically** (NaN in the learner: the policy freezes, nobody takes over, the budget runs out).
  Two were in the final study; without them HIL-SERL reaches 97.3 % (not 93.2 %) and the conclusions stay the same.

## 5. Where to look now

| you want | open |
|---|---|
| **everything since 10 Nov, every run listed** | `presentation_bundle/output/results_since_10_november.md` |
| the plan to submission, and phase 3 | [`thesis/extension_study_plan.md`](../thesis/extension_study_plan.md) § 0, [`extension_phase3.md`](../extension_phase3.md) |
| the runs of 10 Nov (comprehensive study, ensemble-fix ablation) | [`thesis/latest_runs_both_machines.md`](../thesis/latest_runs_both_machines.md) |
| **every dataset, where it is, which slide or claim it supports** | [`thesis/data_inventory.md`](../thesis/data_inventory.md); the data itself in `results/` at the repo root (git-ignored) |
| the scripts behind the deck numbers | `results/analysis/scripts/` (outputs in `results/analysis/outputs/`) |
| **everything learned so far, as slides (6 Dec)** | `presentation_bundle/output/AQI-HIL-SERL_Summary_of_findings.pptx` (73 slides; PDF and speaker notes next to it); generator `presentation_bundle/output/_summary/build_summary.py`; sources of every graph in [`thesis/data_inventory.md`](../thesis/data_inventory.md) § 5b |
| the mid-term deck | the newest `presentation_bundle/output/*Siemens_short*.pptx`; generator `presentation_bundle/output/_siemens/build_sie.py`. The long WZL version: `presentation_bundle/output/AQI-HIL-SERL_Midterm_Telha.pptx`, generator `presentation_bundle/output/_build/build_deck.py` (results up to 4 Nov). Both corrected on 7 Dec (teacher dependency) |
| both machines in one file, to present | [`thesis/presentation_summary_both_machines.md`](../thesis/presentation_summary_both_machines.md) (written before the November runs) |
| every question you were asked, with the answer's location | [`thesis/questions_index.md`](../thesis/questions_index.md) |
| one training iteration and the statistics (ICC, sign test) with numbers | [`thesis/training_iteration_and_statistics.md`](../thesis/training_iteration_and_statistics.md) |
| the hub of all thesis docs | [`thesis/README.md`](../thesis/README.md) |

## 6. Check yourself

- Why does grading the corrections help only when the learner imitates them? Use the careful-operator control and
  phase 1 in your answer.
- Phase 3 uses the area under the learning curve as its primary measure, not the success at the end of the budget.
  Why, given who the operators are?
- Name the switches of the new stack, and say which of them made training start sooner. (Trick question: the gain
  isn't attributed yet; say why.)
- Why can't you compare the fixed ensemble's 75 % on the asking-rate slide with its 91 % on the slide before?
- The asking-rate result was significant on the old stack but not on the new one. Give two reasons that could explain
  this, and one experiment that would tell them apart.
- The first ensemble version no longer fails. What can you now say about the four changes of the fix, and what can't
  you say?
- Why did HiRIL get only 8 % help, and why does that make its result unusable?
- What measure would you use when every method reaches 95 %, and how would you compute it from the checkpoints?
- The campaign with policy-oracle demonstrations gave ICC 0.99, the geometric one 0.60. Name the three things that
  differ between the two campaigns, and say why the wider gap can't be put down to the oracle. Where in the run
  folders do you check each one? (Answer: [`rq1_oracle_setup_and_qa_log.md`](../thesis/rq1_oracle_setup_and_qa_log.md),
  correction of 7 Dec: the actor logs, `operators.csv`, `--converge_min_steps`.)

---

## Every run (per-run records)

Generated from the raw run folders in `results/` by `results/analysis/scripts/run_tables.py` (2026-12-20); do not edit by hand, re-run the script. For each campaign: the arms, a noise check (are the differences larger than the run-to-run noise?), every pair, and a table of the individual runs (cells) with what happened in each.

<!-- RUNS:D3 START -->
### Every run: Asking: rate sweep

*108 runs, 108 with a ruler result; first machine, original platform. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Asking: how often the robot asks](../thesis/figures/curves/D3-a.png)

*Asking: how often the robot asks (first machine, original platform; 18 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Asking at 30 % against random requests](../thesis/figures/curves/D3-b.png)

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

<!-- RUNS:LAD START -->
### Every run: Ladder: HIL-SERL from the original platform to the new stack

*27 runs, 27 with a ruler result; first machine; L0-L4 asynchronous learner, L5 and X_* one update per step. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Ladder: HIL-SERL from the original to the revised platform](../thesis/figures/curves/LAD-a.png)

*Ladder: HIL-SERL from the original to the revised platform (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped. The ruler is drawn over learner updates, because the asynchronous learner's checkpoints cannot be placed on environment steps.*

![Ladder: the revised platform without one change](../thesis/figures/curves/LAD-b.png)

*Ladder: the revised platform without one change (first machine; 3 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6; one learner update per environment step (synchronous, fixed update ratio); no warm start. Checkpoints are saved every 1 000 learner steps and the newest 25 are kept. The ruler scores the newest kept checkpoints: 8 (range 5–14) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on. **The settings differ between the campaign's folders** (the paragraph above gives the most common): `L0_original`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 12 scored; `L1_rotation`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 6 scored; `L2_box`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 7 scored; `L3_channel`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, asynchronous learner, newest 25 checkpoints kept, 6 scored; `L4_evalconv`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, asynchronous learner, newest 25 checkpoints kept, 5 scored; `L5_full`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, one update per step, newest 25 checkpoints kept, 10 scored; `X_nobox`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, one update per step, newest 25 checkpoints kept, 7 scored; `X_nochannel`: cap 30 000, stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row, one update per step, newest 25 checkpoints kept, 10 scored; `X_noeval`: cap 30 000, stops when ≥ 0.9 of the last 20 training episodes succeed without help, confirmed by a 5-pose mini-evaluation ≥ 0.6, one update per step, newest 25 checkpoints kept, 11 scored.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| original (`L0_original`) | 3 | 72 % | 56 %–93 % | 81 % | – | 55 % | 18 276 |
| + rotation control (`L1_rotation`) | 3 | 73 % | 52 %–89 % | 93 % | – | 47 % | 7 119 |
| + one update per step (new stack) (`L5_full`) | 3 | 98 % | 93 %–100 % | 96 % | – | 38 % | 4 465 |
| + mini-evaluation (`L4_evalconv`) | 3 | 63 % | 30 %–93 % | 63 % | – | 41 % | 7 595 |
| new stack without box (`X_nobox`) | 3 | 95 % | 85 %–100 % | 89 % | – | 41 % | 4 643 |
| new stack without channel (`X_nochannel`) | 3 | 88 % | 63 %–100 % | 100 % | – | 38 % | 7 247 |
| new stack with rolling stop (`X_noeval`) | 3 | 94 % | 85 %–100 % | 100 % | – | 44 % | 3 867 |
| + box (`L2_box`) | 3 | 75 % | 63 %–93 % | 100 % | – | 38 % | 9 210 |
| + channel (`L3_channel`) | 3 | 94 % | 89 %–96 % | 100 % | – | 39 % | 6 812 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| + rotation control vs original | 3 | 1 / 2 / 0 | +1.2 pp | 1.000 | 1.000 | -9.3 pp (dropped exp00 s0: +22.2 pp) | no difference: under 3 pp on average |
| + one update per step (new stack) vs original | 3 | 3 / 0 / 0 | +25.9 pp | 0.250 | 0.250 | +20.4 pp (dropped nov00 s0: +37.0 pp) | not distinguishable |
| + one update per step (new stack) vs + mini-evaluation | 3 | 3 / 0 / 0 | +34.6 pp | 0.250 | 0.250 | +16.7 pp (dropped int00 s0: +70.4 pp) | driven by one pair: without it the difference shrinks or reverses |
| new stack without box vs + one update per step (new stack) | 3 | 0 / 1 / 2 | -2.5 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s0: -7.4 pp) | no difference: under 3 pp on average |
| new stack without channel vs + one update per step (new stack) | 3 | 0 / 1 / 2 | -9.9 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s0: -29.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| new stack with rolling stop vs + one update per step (new stack) | 3 | 1 / 1 / 1 | -3.7 pp | 1.000 | 1.000 | +1.9 pp (dropped int00 s0: -14.8 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| + rotation control vs original | 3 | 3 / 0 / 0 | +10 752 | 0.250 |
| + one update per step (new stack) vs original | 3 | 3 / 0 / 0 | +12 560 | 0.250 |
| + one update per step (new stack) vs + mini-evaluation | 3 | 3 / 0 / 0 | +6 172 | 0.250 |
| new stack without box vs + one update per step (new stack) | 3 | 1 / 2 / 0 | −646 | 1.000 |
| new stack without channel vs + one update per step (new stack) | 3 | 1 / 2 / 0 | −1 650 | 1.000 |
| new stack with rolling stop vs + one update per step (new stack) | 3 | 2 / 1 / 0 | −277 | 1.000 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| + rotation control vs original | exp00 s0: 89/67, int00 s0: 78/93, nov00 s0: 52/56 |
| + one update per step (new stack) vs original | exp00 s0: 100/67, int00 s0: 100/93, nov00 s0: 93/56 |
| + one update per step (new stack) vs + mini-evaluation | exp00 s0: 100/93, int00 s0: 100/30, nov00 s0: 93/67 |
| new stack without box vs + one update per step (new stack) | exp00 s0: 100/100, int00 s0: 100/100, nov00 s0: 85/93 |
| new stack without channel vs + one update per step (new stack) | exp00 s0: 100/100, int00 s0: 100/100, nov00 s0: 63/93 |
| new stack with rolling stop vs + one update per step (new stack) | exp00 s0: 100/100, int00 s0: 85/100, nov00 s0: 96/93 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: at least 90 % of the last 20 training episodes solved without help, confirmed by a mini-evaluation of at least 60 %; or, in other folders, mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| original (`L0_original`) | 3 | 2 | 0 | 26 795 | 23 189–26 795 | ≥ 26 661 | expert 23 189 (1/1), intermediate 26 795 (1/1), novice > 30 000 (0/1) |
| + rotation control (`L1_rotation`) | 3 | 3 | 0 | 11 875 | 10 945–17 305 | 13 375 | expert 10 945 (1/1), intermediate 11 875 (1/1), novice 17 305 (1/1) |
| + one update per step (new stack) (`L5_full`) | 3 | 3 | 0 | 9 189 | 8 525–10 492 | 9 402 | expert 9 189 (1/1), intermediate 8 525 (1/1), novice 10 492 (1/1) |
| + mini-evaluation (`L4_evalconv`) | 3 | 3 | 0 | 10 798 | 9 689–22 425 | 14 304 | expert 10 798 (1/1), intermediate 9 689 (1/1), novice 22 425 (1/1) |
| new stack without box (`X_nobox`) | 3 | 3 | 1 | 6 642 | 5 544–10 029 | 7 405 | expert 5 544 (1/1), intermediate 6 642 (1/1), novice 10 029 (1/1) |
| new stack without channel (`X_nochannel`) | 3 | 3 | 0 | 9 278 | 7 660–10 100 | 9 013 | expert 7 660 (1/1), intermediate 9 278 (1/1), novice 10 100 (1/1) |
| new stack with rolling stop (`X_noeval`) | 3 | 3 | 0 | 10 314 | 7 961–12 014 | 10 096 | expert 7 961 (1/1), intermediate 12 014 (1/1), novice 10 314 (1/1) |
| + box (`L2_box`) | 3 | 3 | 0 | 14 394 | 11 878–16 246 | 14 173 | expert 11 878 (1/1), intermediate 14 394 (1/1), novice 16 246 (1/1) |
| + channel (`L3_channel`) | 3 | 3 | 0 | 13 346 | 12 466–13 609 | 13 140 | expert 12 466 (1/1), intermediate 13 609 (1/1), novice 13 346 (1/1) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 300 or 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| + rotation control vs original | 3 | 3 / 0 / 0 | 0 / 1 | +13 286 | 0.250 | 0.250 | +12 470, p 0.500 (dropped int00 s0: +14 920) | not distinguishable |
| + one update per step (new stack) vs original | 3 | – | – | – | – | – | – | not compared: different stop rules |
| + one update per step (new stack) vs + mini-evaluation | 3 | 3 / 0 / 0 | 0 / 0 | +4 902 | 0.250 | 0.250 | +1 386, p 0.500 (dropped nov00 s0: +11 933) | not distinguishable |
| new stack without box vs + one update per step (new stack) | 3 | 2 / 0 / 1 | 0 / 0 | +1 997 | 0.500 | 0.500 | +1 173, p 1.000 (dropped exp00 s0: +3 645) | not distinguishable |
| new stack without channel vs + one update per step (new stack) | 3 | 1 / 0 / 2 | 0 / 0 | +389 | 1.000 | 1.000 | −180, p 1.000 (dropped exp00 s0: +1 529) | not distinguishable |
| new stack with rolling stop vs + one update per step (new stack) | 3 | – | – | – | – | – | – | not compared: different stop rules |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; checkpoint steps are learner steps, and the asynchronous learner of the original platform made about 0.45 updates per environment step)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `L0_original/hilserl_exp00_s0` | expert | 0 | 67 % | 100 % | `00000015279` (1 000–10 149) | converged at 23 189 (mini-eval) | 23 189 | 23 190 | 65 % | 470 | 18 276 | best window and last checkpoint differ by 33 pp |
| `L0_original/hilserl_int00_s0` | intermediate | 0 | 93 % | 100 % | `000000200889` (1 000–11 753) | converged at 26 795 (mini-eval) | 26 795 | 26 796 | 49 % | 301 | 21 535 |  |
| `L0_original/hilserl_nov00_s0` | novice | 0 | 56 % | 44 % | `00000001000474` (1 000–13 155) | budget reached, not converged | not converged (> 30 000) | 29 887 | 51 % | 235 | 11 728 |  |
| `L1_rotation/hilserl_exp00_s0` | expert | 0 | 89 % | 100 % | `00699` (1 000–4 694) | converged at 10 945 (mini-eval) | 10 945 | 10 946 | 50 % | 208 | 7 119 |  |
| `L1_rotation/hilserl_int00_s0` | intermediate | 0 | 78 % | 100 % | `009399` (1 000–5 049) | converged at 11 875 (mini-eval) | 11 875 | 11 876 | 46 % | 136 | 4 977 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `L1_rotation/hilserl_nov00_s0` | novice | 0 | 52 % | 78 % | `00071167` (1 000–7 472) | converged at 17 305 (mini-eval) | 17 305 | 17 306 | 46 % | 127 | 7 187 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `L5_full/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `0000499999` (1 000–9 180) | converged at 9 189 (mini-eval) | 9 189 | 9 190 | 37 % | 148 | 5 173 |  |
| `L5_full/hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `001299999` (1 000–8 518) | converged at 8 525 (mini-eval) | 8 525 | 8 526 | 30 % | 74 | 4 465 |  |
| `L5_full/hilserl_nov00_s0` | novice | 0 | 93 % | 89 % | `00020037988` (1 000–10 216) | converged at 10 492 (mini-eval) | 10 492 | 10 493 | 46 % | 74 | 4 220 |  |
| `L4_evalconv/hilserl_exp00_s0` | expert | 0 | 93 % | 100 % | `01799` (1 000–4 738) | converged at 10 798 (mini-eval) | 10 798 | 10 799 | 32 % | 158 | 6 669 |  |
| `L4_evalconv/hilserl_int00_s0` | intermediate | 0 | 30 % | 0 % | `00800` (1 000–4 130) | converged at 9 689 (mini-eval) | 9 689 | 9 690 | 48 % | 106 | 7 595 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `L4_evalconv/hilserl_nov00_s0` | novice | 0 | 67 % | 89 % | `0000000198` (1 000–9 835) | converged at 22 425 (mini-eval) | 22 425 | 22 426 | 42 % | 152 | 18 112 |  |
| `X_nobox/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `009999` (1 000–5 268) | converged at 5 544 (mini-eval) | 5 544 | 5 545 | 41 % | 91 | 3 315 |  |
| `X_nobox/hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `0004999` (1 000–6 625) | converged at 6 642 (mini-eval) | 6 642 | 6 643 | 40 % | 68 | 4 643 |  |
| `X_nobox/hilserl_nov00_s0` | novice | 0 | 85 % | 67 % | `0000000896` (1 000–9 804) | converged at 10 029 (mini-eval) | 10 029 | 10 030 | 42 % | 68 | 7 839 |  |
| `X_nochannel/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `00099969` (1 000–7 530) | converged at 7 660 (mini-eval) | 7 660 | 7 661 | 45 % | 143 | 3 581 |  |
| `X_nochannel/hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000001999` (1 000–9 169) | converged at 9 278 (mini-eval) | 9 278 | 9 279 | 32 % | 94 | 7 247 |  |
| `X_nochannel/hilserl_nov00_s0` | novice | 0 | 63 % | 100 % | `0000000089` (1 000–9 868) | converged at 10 100 (mini-eval) | 10 100 | 10 101 | 37 % | 59 | 7 980 | best window and last checkpoint differ by 37 pp |
| `X_noeval/hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `03089999` (1 000–7 949) | converged at 7 961 (mini-eval) | 7 961 | 7 962 | 40 % | 144 | 3 556 |  |
| `X_noeval/hilserl_int00_s0` | intermediate | 0 | 85 % | 100 % | `0000000686599` (1 000–12 005) | converged at 12 014 (mini-eval) | 12 014 | 12 015 | 47 % | 141 | 7 267 |  |
| `X_noeval/hilserl_nov00_s0` | novice | 0 | 96 % | 100 % | `00010007899` (1 000–10 297) | converged at 10 314 (mini-eval) | 10 314 | 10 315 | 44 % | 70 | 3 867 |  |
| `L2_box/hilserl_exp00_s0` | expert | 0 | 93 % | 100 % | `000799` (1 000–5 116) | converged at 11 878 (mini-eval) | 11 878 | 11 879 | 34 % | 175 | 8 384 |  |
| `L2_box/hilserl_int00_s0` | intermediate | 0 | 70 % | 100 % | `1000199` (1 000–6 229) | converged at 14 394 (mini-eval) | 14 394 | 14 395 | 39 % | 150 | 9 210 |  |
| `L2_box/hilserl_nov00_s0` | novice | 0 | 63 % | 100 % | `0010359` (1 000–6 993) | converged at 16 246 (mini-eval) | 16 246 | 16 247 | 42 % | 117 | 10 437 | best window and last checkpoint differ by 37 pp |
| `L3_channel/hilserl_exp00_s0` | expert | 0 | 89 % | 100 % | `000699` (1 000–5 383) | converged at 12 466 (mini-eval) | 12 466 | 12 467 | 38 % | 205 | 6 812 |  |
| `L3_channel/hilserl_int00_s0` | intermediate | 0 | 96 % | 100 % | `010899` (1 000–5 884) | converged at 13 609 (mini-eval) | 13 609 | 13 610 | 33 % | 132 | 5 074 |  |
| `L3_channel/hilserl_nov00_s0` | novice | 0 | 96 % | 100 % | `000899` (1 000–5 694) | converged at 13 346 (mini-eval) | 13 346 | 13 347 | 46 % | 99 | 10 463 |  |

<!-- RUNS:LAD END -->

<!-- RUNS:ABL START -->
### Every run: Ensemble-fix ablation (new stack)

*96 runs, 96 with a ruler result; first machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Ensemble-fix ablation: main arms](../thesis/figures/curves/ABL-a.png)

*Ensemble-fix ablation: main arms (first machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Ensemble-fix ablation: the other changes](../thesis/figures/curves/ABL-b.png)

*Ensemble-fix ablation: the other changes (first machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); ens-fix, ens-wu, ens-wu-lr, hilserl-wu start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 12 are kept. The ruler scores the newest kept checkpoints (warm-start checkpoints not excluded): 10 (range 6–12) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| first ensemble (K 10, M 2) (`ens`) | 12 | 95 % | 74 %–100 % | 96 % | 4 % | 35 % | 4 838 |
| with M 1 (`ens-m1`) | 12 | 97 % | 81 %–100 % | 100 % | 4 % | 36 % | 4 699 |
| with K 8 (`ens-k8`) | 12 | 96 % | 63 %–100 % | 99 % | 2 % | 35 % | 4 502 |
| with warm start (`ens-wu`) | 12 | 97 % | 89 %–100 % | 97 % | 7 % | 38 % | 3 412 |
| warm start + LR/2 (`ens-wu-lr`) | 12 | 91 % | 67 %–100 % | 98 % | 2 % | 35 % | 3 818 |
| fixed ensemble (all four) (`ens-fix`) | 12 | 91 % | 67 %–100 % | 99 % | 13 % | 38 % | 4 415 |
| HIL-SERL (`hilserl`) | 12 | 94 % | 67 %–100 % | 100 % | 13 % | 39 % | 5 273 |
| HIL-SERL with warm start (`hilserl-wu`) | 12 | 90 % | 44 %–100 % | 96 % | 15 % | 38 % | 6 269 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| with M 1 vs first ensemble (K 10, M 2) | 12 | 2 / 3 / 7 | +1.2 pp | 1.000 | 0.812 | -1.0 pp (dropped exp00 s1: +25.9 pp) | no difference: under 3 pp on average |
| with K 8 vs first ensemble (K 10, M 2) | 12 | 3 / 4 / 5 | +0.6 pp | 1.000 | 0.953 | +4.0 pp (dropped int02 s1: -37.0 pp) | no difference: under 3 pp on average |
| with warm start vs first ensemble (K 10, M 2) | 12 | 2 / 4 / 6 | +1.2 pp | 0.688 | 0.938 | -1.0 pp (dropped exp00 s1: +25.9 pp) | no difference: under 3 pp on average |
| warm start + LR/2 vs first ensemble (K 10, M 2) | 12 | 3 / 5 / 4 | -4.0 pp | 0.727 | 0.445 | -1.3 pp (dropped int02 s0: -33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | 12 | 2 / 5 / 5 | -4.0 pp | 0.453 | 0.375 | -1.3 pp (dropped int02 s1: -33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 4 / 2 / 6 | +1.9 pp | 0.688 | 0.844 | -1.0 pp (dropped exp02 s0: +33.3 pp) | no difference: under 3 pp on average |
| with warm start vs HIL-SERL | 12 | 4 / 2 / 6 | +3.1 pp | 0.688 | 0.562 | +0.3 pp (dropped exp02 s0: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| fixed ensemble (all four) vs HIL-SERL | 12 | 4 / 4 / 4 | -2.2 pp | 1.000 | 0.711 | +0.7 pp (dropped int02 s1: -33.3 pp) | no difference: under 3 pp on average |
| HIL-SERL with warm start vs HIL-SERL | 12 | 4 / 3 / 5 | -3.7 pp | 1.000 | 1.000 | +1.0 pp (dropped int01 s0: -55.6 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| with M 1 vs first ensemble (K 10, M 2) | 12 | 6 / 6 / 0 | −105 | 1.000 |
| with K 8 vs first ensemble (K 10, M 2) | 12 | 7 / 5 / 0 | +158 | 0.774 |
| with warm start vs first ensemble (K 10, M 2) | 12 | 12 / 0 / 0 | +1 597 | < 0.001 |
| warm start + LR/2 vs first ensemble (K 10, M 2) | 12 | 8 / 4 / 0 | +871 | 0.388 |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | 12 | 6 / 6 / 0 | +398 | 1.000 |
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 6 / 6 / 0 | +472 | 1.000 |
| with warm start vs HIL-SERL | 12 | 10 / 2 / 0 | +2 069 | 0.039 |
| fixed ensemble (all four) vs HIL-SERL | 12 | 9 / 3 / 0 | +870 | 0.146 |
| HIL-SERL with warm start vs HIL-SERL | 12 | 2 / 10 / 0 | −1 075 | 0.039 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| with M 1 vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 81/100, exp02 s1: 96/100, int00 s0: 89/100, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 93/93, int02 s0: 100/100, int02 s1: 100/100 |
| with K 8 vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 96/100, int00 s0: 96/100, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 100/93, int02 s0: 96/100, int02 s1: 63/100 |
| with warm start vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 89/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 93/93, int02 s0: 96/100, int02 s1: 89/100 |
| warm start + LR/2 vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 96/100, exp02 s1: 100/100, int00 s0: 70/100, int00 s1: 100/78, int01 s0: 96/100, int01 s1: 100/93, int02 s0: 67/100, int02 s1: 67/100 |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | exp00 s0: 100/100, exp00 s1: 100/74, exp01 s0: 100/100, exp01 s1: 74/100, exp02 s0: 89/100, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 78/78, int01 s0: 100/100, int01 s1: 100/93, int02 s0: 96/100, int02 s1: 67/100 |
| first ensemble (K 10, M 2) vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 74/100, exp01 s0: 100/89, exp01 s1: 100/100, exp02 s0: 100/67, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 78/96, int01 s0: 100/100, int01 s1: 93/85, int02 s0: 100/85, int02 s1: 100/100 |
| with warm start vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 89/89, exp01 s1: 100/100, exp02 s0: 100/67, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 100/96, int01 s0: 100/100, int01 s1: 93/85, int02 s0: 96/85, int02 s1: 89/100 |
| fixed ensemble (all four) vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 74/100, exp02 s0: 89/67, exp02 s1: 100/100, int00 s0: 93/100, int00 s1: 78/96, int01 s0: 100/100, int01 s1: 100/85, int02 s0: 96/85, int02 s1: 67/100 |
| HIL-SERL with warm start vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/100, exp02 s0: 63/67, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/96, int01 s0: 44/100, int01 s1: 100/85, int02 s0: 100/85, int02 s1: 70/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| first ensemble (K 10, M 2) (`ens`) | 12 | 12 | 1 | 7 064 | 5 519–9 025 | 7 214 | expert 7 176 (6/6), intermediate 6 613 (6/6) |
| with M 1 (`ens-m1`) | 12 | 12 | 1 | 8 038 | 5 873–11 696 | 8 341 | expert 6 710 (6/6), intermediate 9 752 (6/6) |
| with K 8 (`ens-k8`) | 12 | 12 | 3 | 6 750 | 5 294–8 160 | 6 825 | expert 6 168 (6/6), intermediate 7 364 (6/6) |
| with warm start (`ens-wu`) | 12 | 12 | 4 | 6 289 | 5 007–8 670 | 6 466 | expert 6 289 (6/6), intermediate 6 586 (6/6) |
| warm start + LR/2 (`ens-wu-lr`) | 12 | 12 | 6 | 6 130 | 5 009–8 932 | 6 224 | expert 5 464 (6/6), intermediate 6 474 (6/6) |
| fixed ensemble (all four) (`ens-fix`) | 12 | 12 | 5 | 6 421 | 5 009–10 470 | 6 953 | expert 5 382 (6/6), intermediate 7 382 (6/6) |
| HIL-SERL (`hilserl`) | 12 | 12 | 1 | 8 612 | 5 736–12 586 | 8 435 | expert 7 276 (6/6), intermediate 9 476 (6/6) |
| HIL-SERL with warm start (`hilserl-wu`) | 12 | 12 | 0 | 9 538 | 7 389–12 693 | 9 771 | expert 9 112 (6/6), intermediate 9 538 (6/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| with M 1 vs first ensemble (K 10, M 2) | 12 | 1 / 6 / 5 | 0 / 0 | −1 127 | 0.125 | 0.109 | −778, p 0.219 (dropped int00 s0: −4 963) | suggestive, not significant |
| with K 8 vs first ensemble (K 10, M 2) | 12 | 5 / 2 / 5 | 0 / 0 | +389 | 0.453 | 0.297 | +181, p 0.688 (dropped exp01 s1: +2 677) | not distinguishable |
| with warm start vs first ensemble (K 10, M 2) | 12 | 5 / 2 / 5 | 0 / 0 | +749 | 0.453 | 0.156 | +577, p 0.688 (dropped exp02 s1: +2 639) | not distinguishable |
| warm start + LR/2 vs first ensemble (K 10, M 2) | 12 | 6 / 1 / 5 | 0 / 0 | +990 | 0.125 | 0.078 | +736, p 0.219 (dropped exp02 s1: +3 787) | suggestive, not significant |
| fixed ensemble (all four) vs first ensemble (K 10, M 2) | 12 | 3 / 4 / 5 | 0 / 0 | +262 | 1.000 | 0.578 | +28, p 0.688 (dropped exp01 s1: +2 827) | not distinguishable |
| first ensemble (K 10, M 2) vs HIL-SERL | 12 | 6 / 0 / 6 | 0 / 0 | +1 220 | 0.031 | 0.031 | +778, p 0.062 (dropped int00 s1: +6 093) | consistent: holds pair by pair and without the most extreme pair |
| with warm start vs HIL-SERL | 12 | 9 / 0 / 3 | 0 / 0 | +1 969 | 0.004 | 0.004 | +1 792, p 0.008 (dropped int00 s1: +3 916) | consistent: holds pair by pair and without the most extreme pair |
| fixed ensemble (all four) vs HIL-SERL | 12 | 6 / 1 / 5 | 0 / 0 | +1 482 | 0.125 | 0.078 | +1 095, p 0.219 (dropped int00 s1: +5 745) | suggestive, not significant |
| HIL-SERL with warm start vs HIL-SERL | 12 | 2 / 8 / 2 | 0 / 0 | −1 336 | 0.109 | 0.131 | −867, p 0.180 (dropped exp01 s0: −6 497) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ens_exp00_s0` | expert | 0 | 100 % | 100 % | `05099999` (1 000–7 093) | converged at 7 145 (mini-eval) | 7 145 | 7 146 | 33 % | 104 | 2 156 | 104 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 14 |
| `ens_exp00_s1` | expert | 1 | 74 % | 100 % | `0202389` (1 000–6 985) | converged at 6 984 (mini-eval) | 6 984 | 6 985 | 28 % | 81 | 4 973 | 81 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 9 |
| `ens_exp01_s0` | expert | 0 | 100 % | 78 % | `009997` (1 000–5 508) | converged at 5 519 (mini-eval) | 5 519 | 5 520 | 38 % | 84 | 3 516 | 84 takeovers logged; 9 flagged by the filters but kept (this mode only logs them); by safety_veto 9 |
| `ens_exp01_s1` | expert | 1 | 100 % | 100 % | `000036999` (1 000–8 540) | converged at 8 555 (mini-eval) | 8 555 | 8 556 | 36 % | 138 | 6 555 | 138 takeovers logged; 31 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 16 |
| `ens_exp02_s0` | expert | 0 | 100 % | 100 % | `00009999` (1 000–7 199) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 36 % | 114 | 5 205 | 114 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 5 |
| `ens_exp02_s1` | expert | 1 | 100 % | 100 % | `0016999999` (1 000–9 020) | converged at 9 025 (mini-eval) | 9 025 | 9 026 | 35 % | 131 | 5 011 | 131 takeovers logged; 39 flagged by the filters but kept (this mode only logs them); by outcome_filter 24, safety_veto 15 |
| `ens_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000999` (1 000–6 659) | converged at 6 733 (mini-eval) | 6 733 | 6 734 | 22 % | 46 | 4 704 | 46 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 7 |
| `ens_int00_s1` | intermediate | 1 | 78 % | 78 % | `0103867` (1 000–6 181) | converged at 6 493 (mini-eval) | 6 493 | 6 494 | 37 % | 67 | 4 485 | 67 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 20, safety_veto 7 |
| `ens_int01_s0` | intermediate | 0 | 100 % | 100 % | `030031999` (1 000–8 624) | converged at 8 633 (mini-eval) | 8 633 | 8 634 | 34 % | 75 | 6 633 | 75 takeovers logged; 40 flagged by the filters but kept (this mode only logs them); by outcome_filter 27, safety_veto 13 |
| `ens_int01_s1` | intermediate | 1 | 93 % | 100 % | `0017799` (1 000–6 050) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 39 % | 65 | 4 093 | 65 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 9 |
| `ens_int02_s0` | intermediate | 0 | 100 % | 100 % | `000999` (1 000–5 874) | converged at 6 066 (mini-eval) | 6 066 | 6 067 | 44 % | 61 | 3 897 | 61 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 12 |
| `ens_int02_s1` | intermediate | 1 | 100 % | 100 % | `011009999` (1 000–8 067) | converged at 8 076 (mini-eval) | 8 076 | 8 077 | 38 % | 88 | 6 070 | 88 takeovers logged; 34 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 18 |
| `ens-m1_exp00_s0` | expert | 0 | 100 % | 100 % | `050088999` (1 000–8 817) | converged at 8 831 (mini-eval) | 8 831 | 8 832 | 27 % | 114 | 4 827 | 114 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 13 |
| `ens-m1_exp00_s1` | expert | 1 | 100 % | 100 % | `0102999` (1 000–6 800) | converged at 6 825 (mini-eval) | 6 825 | 6 826 | 35 % | 108 | 4 803 | 108 takeovers logged; 36 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 19 |
| `ens-m1_exp01_s0` | expert | 0 | 100 % | 100 % | `004999` (1 000–5 760) | converged at 5 873 (mini-eval) | 5 873 | 5 874 | 49 % | 120 | 3 746 | 120 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by safety_veto 10, outcome_filter 7 |
| `ens-m1_exp01_s1` | expert | 1 | 100 % | 100 % | `0000059999` (1 000–9 737) | converged at 9 743 (mini-eval) | 9 743 | 9 744 | 28 % | 131 | 5 742 | 131 takeovers logged; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 14, safety_veto 14 |
| `ens-m1_exp02_s0` | expert | 0 | 81 % | 100 % | `0003499` (1 000–6 325) | converged at 6 390 (mini-eval) | 6 390 | 6 391 | 45 % | 112 | 4 353 | 112 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 2 |
| `ens-m1_exp02_s1` | expert | 1 | 96 % | 100 % | `0000989` (1 000–6 586) | converged at 6 595 (mini-eval) | 6 595 | 6 596 | 39 % | 108 | 4 595 | 108 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 11 |
| `ens-m1_int00_s0` | intermediate | 0 | 89 % | 100 % | `003000809879` (1 000–11 433) | converged at 11 696 (mini-eval) | 11 696 | 11 697 | 28 % | 87 | 7 476 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 87 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 31, safety_veto 11 |
| `ens-m1_int00_s1` | intermediate | 1 | 100 % | 100 % | `00300099999` (1 000–10 131) | converged at 10 131 (mini-eval) | 10 131 | 10 132 | 33 % | 90 | 6 086 | 90 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 28, safety_veto 14 |
| `ens-m1_int01_s0` | intermediate | 0 | 100 % | 100 % | `00000099999` (1 000–10 746) | converged at 10 978 (mini-eval) | 10 978 | 10 979 | 37 % | 108 | 6 826 | 108 takeovers logged; 51 flagged by the filters but kept (this mode only logs them); by outcome_filter 30, safety_veto 21 |
| `ens-m1_int01_s1` | intermediate | 1 | 93 % | 100 % | `0009889` (1 000–6 407) | converged at 6 414 (mini-eval) | 6 414 | 6 415 | 38 % | 66 | 4 412 | 66 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 8 |
| `ens-m1_int02_s0` | intermediate | 0 | 100 % | 100 % | `0030099999` (1 000–9 210) | converged at 9 372 (mini-eval) | 9 372 | 9 373 | 45 % | 107 | 3 304 | 107 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 19 |
| `ens-m1_int02_s1` | intermediate | 1 | 100 % | 100 % | `00279999` (1 000–7 197) | converged at 7 244 (mini-eval) | 7 244 | 7 245 | 33 % | 67 | 2 393 | 67 takeovers logged; 34 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 11 |
| `ens-k8_exp00_s0` | expert | 0 | 100 % | 100 % | `008999` (1 000–5 276) | converged at 5 294 (mini-eval) | 5 294 | 5 295 | 37 % | 84 | 3 287 | 84 takeovers logged; 37 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 14 |
| `ens-k8_exp00_s1` | expert | 1 | 100 % | 100 % | `01069999` (1 000–7 737) | converged at 7 744 (mini-eval) | 7 744 | 7 745 | 30 % | 107 | 3 728 | 107 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 4, safety_veto 11 |
| `ens-k8_exp01_s0` | expert | 0 | 100 % | 100 % | `1009999` (1 000–6 408) | converged at 6 459 (mini-eval) | 6 459 | 6 460 | 38 % | 104 | 4 436 | 104 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 9 |
| `ens-k8_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (1 000–5 853) | converged at 5 878 (mini-eval) | 5 878 | 5 879 | 33 % | 89 | 3 873 | 89 takeovers logged; 16 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 7 |
| `ens-k8_exp02_s0` | expert | 0 | 100 % | 100 % | `009999` (1 000–5 493) | converged at 5 525 (mini-eval) | 5 525 | 5 526 | 44 % | 95 | 3 526 | 95 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 5 |
| `ens-k8_exp02_s1` | expert | 1 | 96 % | 100 % | `0001899` (1 000–6 704) | converged at 7 156 (mini-eval) | 7 156 | 7 157 | 30 % | 90 | 4 938 | 90 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 7 |
| `ens-k8_int00_s0` | intermediate | 0 | 96 % | 100 % | `00000899` (1 000–7 898) | converged at 8 160 (mini-eval) | 8 160 | 8 161 | 35 % | 85 | 5 955 | 85 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 4 |
| `ens-k8_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000999` (1 000–6 333) | converged at 6 336 (mini-eval) | 6 336 | 6 337 | 27 % | 53 | 4 329 | 53 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 4 |
| `ens-k8_int01_s0` | intermediate | 0 | 100 % | 100 % | `00002999` (1 000–7 774) | converged at 7 799 (mini-eval) | 7 799 | 7 800 | 28 % | 64 | 5 791 | 64 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 11 |
| `ens-k8_int01_s1` | intermediate | 1 | 100 % | 100 % | `000009999` (1 000–8 040) | converged at 8 048 (mini-eval) | 8 048 | 8 049 | 35 % | 75 | 6 046 | 75 takeovers logged; 31 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 13 |
| `ens-k8_int02_s0` | intermediate | 0 | 96 % | 100 % | `0005899` (1 000–6 920) | converged at 6 928 (mini-eval) | 6 928 | 6 929 | 46 % | 79 | 4 923 | 79 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 13 |
| `ens-k8_int02_s1` | intermediate | 1 | 63 % | 89 % | `0005098` (1 000–6 509) | converged at 6 573 (mini-eval) | 6 573 | 6 574 | 40 % | 70 | 4 569 | 70 takeovers logged; 32 flagged by the filters but kept (this mode only logs them); by outcome_filter 24, safety_veto 8 |
| `ens-wu_exp00_s0` | expert | 0 | 100 % | 100 % | `000000299989` (2 000–12 024) | converged at 7 019 (mini-eval) | 7 019 | 7 020 | 39 % | 105 | 1 789 | 105 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 2 |
| `ens-wu_exp00_s1` | expert | 1 | 100 % | 100 % | `00000001999` (1 000–10 094) | converged at 5 105 (mini-eval) | 5 105 | 5 106 | 34 % | 69 | 3 103 | 69 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 11, safety_veto 10 |
| `ens-wu_exp01_s0` | expert | 0 | 89 % | 100 % | `0000007699` (1 000–9 999) | converged at 5 007 (mini-eval) | 5 007 | 5 008 | 36 % | 76 | 1 660 | 76 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 8 |
| `ens-wu_exp01_s1` | expert | 1 | 100 % | 100 % | `000000004999` (1 000–11 153) | converged at 6 192 (mini-eval) | 6 192 | 6 193 | 29 % | 80 | 4 192 | 80 takeovers logged; 12 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 5 |
| `ens-wu_exp02_s0` | expert | 0 | 100 % | 100 % | `000004899999` (2 000–12 177) | converged at 7 208 (mini-eval) | 7 208 | 7 209 | 33 % | 101 | 2 367 | 101 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 9 |
| `ens-wu_exp02_s1` | expert | 1 | 100 % | 100 % | `000000006999` (1 000–11 338) | converged at 6 386 (mini-eval) | 6 386 | 6 387 | 35 % | 94 | 4 351 | 94 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 11 |
| `ens-wu_int00_s0` | intermediate | 0 | 93 % | 100 % | `000002077799` (1 000–11 044) | converged at 6 055 (mini-eval) | 6 055 | 6 056 | 37 % | 62 | 4 054 | 62 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 8 |
| `ens-wu_int00_s1` | intermediate | 1 | 100 % | 100 % | `000000209999` (3 000–13 660) | converged at 8 670 (mini-eval) | 8 670 | 8 671 | 38 % | 82 | 4 448 | 82 takeovers logged; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 16 |
| `ens-wu_int01_s0` | intermediate | 0 | 100 % | 100 % | `000000069999` (2 000–12 110) | converged at 7 118 (mini-eval) | 7 118 | 7 119 | 34 % | 63 | 2 180 | 63 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 13 |
| `ens-wu_int01_s1` | intermediate | 1 | 93 % | 100 % | `000000267799` (2 000–12 200) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 45 % | 78 | 2 415 | 78 takeovers logged; 49 flagged by the filters but kept (this mode only logs them); by outcome_filter 37, safety_veto 12 |
| `ens-wu_int02_s0` | intermediate | 0 | 96 % | 100 % | `00000003899` (1 000–10 718) | converged at 5 730 (mini-eval) | 5 730 | 5 731 | 38 % | 61 | 3 721 | 61 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 4 |
| `ens-wu_int02_s1` | intermediate | 1 | 89 % | 67 % | `00000031996` (1 000–10 819) | converged at 5 890 (mini-eval) | 5 890 | 5 891 | 60 % | 79 | 3 847 | 79 takeovers logged; 42 flagged by the filters but kept (this mode only logs them); by safety_veto 13, outcome_filter 29 |
| `ens-wu-lr_exp00_s0` | expert | 0 | 100 % | 100 % | `00000007999` (1 000–10 673) | converged at 5 690 (mini-eval) | 5 690 | 5 691 | 44 % | 95 | 3 690 | 95 takeovers logged; 44 flagged by the filters but kept (this mode only logs them); by outcome_filter 36, safety_veto 8 |
| `ens-wu-lr_exp00_s1` | expert | 1 | 100 % | 100 % | `0000000999` (1 000–9 988) | converged at 5 009 (mini-eval) | 5 009 | 5 010 | 40 % | 82 | 2 860 | 82 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 9 |
| `ens-wu-lr_exp01_s0` | expert | 0 | 100 % | 100 % | `000005899999` (2 000–12 050) | converged at 7 097 (mini-eval) | 7 097 | 7 098 | 39 % | 126 | 2 067 | 126 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 18 |
| `ens-wu-lr_exp01_s1` | expert | 1 | 100 % | 100 % | `010000329999` (1 000–11 258) | converged at 6 267 (mini-eval) | 6 267 | 6 268 | 31 % | 87 | 4 264 | 87 takeovers logged; 12 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 5 |
| `ens-wu-lr_exp02_s0` | expert | 0 | 96 % | 89 % | `00000108998` (1 000–10 160) | converged at 5 185 (mini-eval) | 5 185 | 5 186 | 35 % | 72 | 3 161 | 72 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 5 |
| `ens-wu-lr_exp02_s1` | expert | 1 | 100 % | 100 % | `00000006999` (1 000–10 233) | converged at 5 238 (mini-eval) | 5 238 | 5 239 | 32 % | 71 | 2 965 | 71 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 8 |
| `ens-wu-lr_int00_s0` | intermediate | 0 | 70 % | 89 % | `00000001298` (1 000–10 934) | converged at 5 992 (mini-eval) | 5 992 | 5 993 | 23 % | 43 | 3 946 | 43 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 13 |
| `ens-wu-lr_int00_s1` | intermediate | 1 | 100 % | 100 % | `000000008999` (1 000–11 637) | converged at 6 648 (mini-eval) | 6 648 | 6 649 | 30 % | 58 | 4 627 | 58 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by safety_veto 6, outcome_filter 11 |
| `ens-wu-lr_int01_s0` | intermediate | 0 | 96 % | 100 % | `000000000899` (3 000–13 699) | converged at 8 932 (mini-eval) | 8 932 | 8 933 | 36 % | 86 | 6 746 | 86 takeovers logged; 53 flagged by the filters but kept (this mode only logs them); by safety_veto 16, outcome_filter 37 |
| `ens-wu-lr_int01_s1` | intermediate | 1 | 100 % | 100 % | `000000029999` (1 000–11 147) | converged at 6 300 (mini-eval) | 6 300 | 6 301 | 38 % | 62 | 4 227 | 62 takeovers logged; 26 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 11 |
| `ens-wu-lr_int02_s0` | intermediate | 0 | 67 % | 100 % | `00000000099` (1 000–10 337) | converged at 5 376 (mini-eval) | 5 376 | 5 377 | 38 % | 57 | 3 352 | best window and last checkpoint differ by 33 pp; 57 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 5 |
| `ens-wu-lr_int02_s1` | intermediate | 1 | 67 % | 100 % | `000000001099` (1 000–11 848) | converged at 6 953 (mini-eval) | 6 953 | 6 954 | 39 % | 67 | 4 940 | best window and last checkpoint differ by 33 pp; 67 takeovers logged; 26 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 12 |
| `ens-fix_exp00_s0` | expert | 0 | 100 % | 100 % | `000000001999` (1 000–11 407) | converged at 6 423 (mini-eval) | 6 423 | 6 424 | 42 % | 114 | 4 419 | 114 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 14 |
| `ens-fix_exp00_s1` | expert | 1 | 100 % | 100 % | `0000005999` (1 000–9 974) | converged at 5 009 (mini-eval) | 5 009 | 5 010 | 37 % | 77 | 2 401 | 77 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 5, safety_veto 15 |
| `ens-fix_exp01_s0` | expert | 0 | 100 % | 100 % | `00000099999` (1 000–10 028) | converged at 5 037 (mini-eval) | 5 037 | 5 038 | 44 % | 92 | 1 632 | 92 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 9 |
| `ens-fix_exp01_s1` | expert | 1 | 74 % | 100 % | `00000023299` (1 000–10 685) | converged at 5 728 (mini-eval) | 5 728 | 5 729 | 38 % | 88 | 3 718 | 88 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 11 |
| `ens-fix_exp02_s0` | expert | 0 | 89 % | 100 % | `0000009789` (1 000–9 990) | converged at 5 020 (mini-eval) | 5 020 | 5 021 | 35 % | 70 | 2 783 | 70 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 2, safety_veto 11 |
| `ens-fix_exp02_s1` | expert | 1 | 100 % | 100 % | `000000038999` (5 000–15 460) | converged at 10 470 (mini-eval) | 10 470 | 10 471 | 30 % | 138 | 6 457 | 138 takeovers logged; 44 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 19 |
| `ens-fix_int00_s0` | intermediate | 0 | 93 % | 100 % | `000000000799` (2 000–12 766) | converged at 7 922 (mini-eval) | 7 922 | 7 923 | 35 % | 80 | 5 803 | 80 takeovers logged; 33 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 19 |
| `ens-fix_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000005399` (1 000–11 816) | converged at 6 841 (mini-eval) | 6 841 | 6 842 | 34 % | 65 | 4 827 | 65 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 14 |
| `ens-fix_int01_s0` | intermediate | 0 | 100 % | 100 % | `000002279999` (4 000–14 799) | converged at 9 891 (mini-eval) | 9 891 | 9 892 | 34 % | 90 | 5 851 | 90 takeovers logged; 33 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 10 |
| `ens-fix_int01_s1` | intermediate | 1 | 100 % | 100 % | `000000509999` (1 000–11 410) | converged at 6 419 (mini-eval) | 6 419 | 6 420 | 24 % | 50 | 4 411 | 50 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 5 |
| `ens-fix_int02_s0` | intermediate | 0 | 96 % | 89 % | `00000008998` (1 000–10 070) | converged at 5 083 (mini-eval) | 5 083 | 5 084 | 48 % | 67 | 2 780 | 67 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 7 |
| `ens-fix_int02_s1` | intermediate | 1 | 67 % | 100 % | `000000008099` (4 000–14 432) | converged at 9 590 (mini-eval) | 9 590 | 9 591 | 49 % | 118 | 7 440 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 118 takeovers logged; 59 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 18 |
| `hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `00006999` (1 000–7 230) | converged at 7 242 (mini-eval) | 7 242 | 7 243 | 39 % | 131 | 5 236 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `00006999` (1 000–7 300) | converged at 7 310 (mini-eval) | 7 310 | 7 311 | 43 % | 140 | 5 311 |  |
| `hilserl_exp01_s0` | expert | 0 | 89 % | 100 % | `0008699` (1 000–6 160) | converged at 6 196 (mini-eval) | 6 196 | 6 197 | 44 % | 114 | 4 194 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 100 % | `0000199999` (1 000–9 757) | converged at 9 775 (mini-eval) | 9 775 | 9 776 | 27 % | 130 | 5 753 |  |
| `hilserl_exp02_s0` | expert | 0 | 67 % | 100 % | `0508099` (1 000–6 230) | converged at 6 246 (mini-eval) | 6 246 | 6 247 | 45 % | 113 | 4 240 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp02_s1` | expert | 1 | 100 % | 100 % | `000006999` (1 000–8 974) | converged at 9 102 (mini-eval) | 9 102 | 9 103 | 36 % | 139 | 1 482 |  |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `000059999` (1 000–8 046) | converged at 8 123 (mini-eval) | 8 123 | 8 124 | 33 % | 76 | 6 058 |  |
| `hilserl_int00_s1` | intermediate | 1 | 96 % | 100 % | `000000001899` (2 000–12 577) | converged at 12 586 (mini-eval) | 12 586 | 12 587 | 39 % | 136 | 10 586 |  |
| `hilserl_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000486999` (1 000–9 724) | converged at 9 951 (mini-eval) | 9 951 | 9 952 | 34 % | 89 | 5 749 |  |
| `hilserl_int01_s1` | intermediate | 1 | 85 % | 100 % | `0000101779` (1 000–9 814) | converged at 9 825 (mini-eval) | 9 825 | 9 826 | 37 % | 96 | 7 821 |  |
| `hilserl_int02_s0` | intermediate | 0 | 85 % | 100 % | `000959` (1 000–5 690) | converged at 5 736 (mini-eval) | 5 736 | 5 737 | 49 % | 71 | 3 728 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int02_s1` | intermediate | 1 | 100 % | 100 % | `0000002999` (1 000–9 106) | converged at 9 127 (mini-eval) | 9 127 | 9 128 | 42 % | 101 | 2 806 |  |
| `hilserl-wu_exp00_s0` | expert | 0 | 100 % | 100 % | `000020699999` (6 000–16 613) | converged at 11 674 (mini-eval) | 11 674 | 11 675 | 35 % | 182 | 5 376 |  |
| `hilserl-wu_exp00_s1` | expert | 1 | 100 % | 100 % | `000000009999` (4 000–14 555) | converged at 9 829 (mini-eval) | 9 829 | 9 830 | 34 % | 139 | 5 797 |  |
| `hilserl-wu_exp01_s0` | expert | 0 | 100 % | 100 % | `000000002999` (7 000–17 466) | converged at 12 693 (mini-eval) | 12 693 | 12 694 | 50 % | 261 | 6 288 |  |
| `hilserl-wu_exp01_s1` | expert | 1 | 100 % | 100 % | `000000005999` (3 000–13 123) | converged at 8 394 (mini-eval) | 8 394 | 8 395 | 42 % | 158 | 6 334 |  |
| `hilserl-wu_exp02_s0` | expert | 0 | 63 % | 89 % | `000000012188` (3 000–13 070) | converged at 8 347 (mini-eval) | 8 347 | 8 348 | 39 % | 139 | 6 250 |  |
| `hilserl-wu_exp02_s1` | expert | 1 | 100 % | 100 % | `000000509999` (3 000–13 277) | converged at 8 311 (mini-eval) | 8 311 | 8 312 | 41 % | 134 | 4 197 |  |
| `hilserl-wu_int00_s0` | intermediate | 0 | 100 % | 100 % | `000000319999` (4 000–14 270) | converged at 9 391 (mini-eval) | 9 391 | 9 392 | 29 % | 75 | 7 376 |  |
| `hilserl-wu_int00_s1` | intermediate | 1 | 100 % | 100 % | `000004088999` (2 000–12 224) | converged at 7 389 (mini-eval) | 7 389 | 7 390 | 48 % | 85 | 3 267 |  |
| `hilserl-wu_int01_s0` | intermediate | 0 | 44 % | 67 % | `000020000066` (5 000–15 986) | converged at 11 217 (mini-eval) | 11 217 | 11 218 | 32 % | 102 | 9 185 |  |
| `hilserl-wu_int01_s1` | intermediate | 1 | 100 % | 100 % | `000000962999` (4 000–14 428) | converged at 9 466 (mini-eval) | 9 466 | 9 467 | 30 % | 85 | 5 427 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-wu_int02_s0` | intermediate | 0 | 100 % | 100 % | `000004208999` (4 000–14 586) | converged at 9 611 (mini-eval) | 9 611 | 9 612 | 37 % | 94 | 7 591 |  |
| `hilserl-wu_int02_s1` | intermediate | 1 | 70 % | 100 % | `000000043379` (5 000–15 696) | converged at 10 927 (mini-eval) | 10 927 | 10 928 | 44 % | 115 | 8 781 |  |

<!-- RUNS:ABL END -->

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

<!-- RUNS:CSA START -->
### Every run: Comprehensive study A: ensembles and asking (consistent experts and intermediates)

*96 runs, 96 with a ruler result; second machine, new stack. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Comprehensive study: ensemble size](../thesis/figures/curves/CSA-a.png)

*Comprehensive study: ensemble size (second machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Comprehensive study: asking](../thesis/figures/curves/CSA-b.png)

*Comprehensive study: asking (second machine, new stack; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); asks-40, asks-55, asks-70, ens-k16, ens-k4, ens-k8, random-55 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 12 are kept. The ruler scores the newest 8 kept checkpoints after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 8 (range 5–8) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. Only the newest checkpoints are kept, so success after a fixed number of environment steps exists only from the first scored checkpoint on.

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 12 | 94 % | 67 %–100 % | 100 % | 6 % | 39 % | 5 460 |
| ensemble K 4 (`ens-k4`) | 12 | 97 % | 63 %–100 % | 98 % | 0 % | 38 % | 4 016 |
| ensemble K 8 (operator decides) (`ens-k8`) | 12 | 98 % | 81 %–100 % | 100 % | 0 % | 38 % | 4 751 |
| ensemble K 16 (`ens-k16`) | 12 | 95 % | 48 %–100 % | 99 % | 0 % | 37 % | 4 247 |
| asks 40 % (`asks-40`) | 12 | 97 % | 89 %–100 % | 98 % | 2 % | 45 % | 4 458 |
| asks 55 % (`asks-55`) | 12 | 93 % | 67 %–100 % | 99 % | 11 % | 52 % | 3 745 |
| asks 70 % (`asks-70`) | 12 | 98 % | 89 %–100 % | 100 % | 2 % | 56 % | 4 533 |
| random, as asks 55 % (`random-55`) | 12 | 98 % | 89 %–100 % | 97 % | 2 % | 47 % | 4 624 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble K 4 vs HIL-SERL | 12 | 5 / 1 / 6 | +3.4 pp | 0.219 | 0.406 | +7.1 pp (dropped int01 s1: -37.0 pp) | within noise: smaller than the seed-to-seed spread |
| ensemble K 8 (operator decides) vs HIL-SERL | 12 | 5 / 1 / 6 | +4.9 pp | 0.219 | 0.250 | +2.4 pp (dropped int02 s1: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| ensemble K 16 vs HIL-SERL | 12 | 5 / 2 / 5 | +1.5 pp | 0.453 | 0.438 | +6.4 pp (dropped int01 s0: -51.9 pp) | no difference: under 3 pp on average |
| asks 40 % vs ensemble K 8 (operator decides) | 12 | 1 / 6 / 5 | -1.5 pp | 0.125 | 0.219 | -3.4 pp (dropped int01 s0: +18.5 pp) | no difference: under 3 pp on average |
| asks 55 % vs ensemble K 8 (operator decides) | 12 | 0 / 5 / 7 | -5.9 pp | 0.062 | 0.062 | -3.4 pp (dropped int00 s0: -33.3 pp) | within noise: smaller than the seed-to-seed spread |
| asks 70 % vs ensemble K 8 (operator decides) | 12 | 1 / 3 / 8 | -0.3 pp | 0.625 | 0.875 | -2.0 pp (dropped int01 s0: +18.5 pp) | no difference: under 3 pp on average |
| random, as asks 55 % vs ensemble K 8 (operator decides) | 12 | 1 / 3 / 8 | -0.3 pp | 0.625 | 0.875 | -2.0 pp (dropped int01 s0: +18.5 pp) | no difference: under 3 pp on average |
| asks 55 % vs random, as asks 55 % | 12 | 1 / 6 / 5 | -5.6 pp | 0.125 | 0.094 | -3.4 pp (dropped int00 s0: -29.6 pp) | within noise: smaller than the seed-to-seed spread |
| asks 55 % vs HIL-SERL | 12 | 4 / 4 / 4 | -0.9 pp | 1.000 | 0.969 | +2.0 pp (dropped int00 s0: -33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| ensemble K 4 vs HIL-SERL | 12 | 9 / 3 / 0 | +1 293 | 0.146 |
| ensemble K 8 (operator decides) vs HIL-SERL | 12 | 9 / 3 / 0 | +835 | 0.146 |
| ensemble K 16 vs HIL-SERL | 12 | 7 / 5 / 0 | +1 065 | 0.774 |
| asks 40 % vs ensemble K 8 (operator decides) | 12 | 6 / 6 / 0 | −378 | 1.000 |
| asks 55 % vs ensemble K 8 (operator decides) | 12 | 7 / 5 / 0 | +204 | 0.774 |
| asks 70 % vs ensemble K 8 (operator decides) | 12 | 7 / 5 / 0 | −286 | 0.774 |
| random, as asks 55 % vs ensemble K 8 (operator decides) | 12 | 7 / 5 / 0 | −132 | 0.774 |
| asks 55 % vs random, as asks 55 % | 12 | 7 / 5 / 0 | +337 | 0.774 |
| asks 55 % vs HIL-SERL | 12 | 8 / 4 / 0 | +1 039 | 0.388 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble K 4 vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/81, exp02 s0: 100/89, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 63/100, int02 s0: 100/100, int02 s1: 100/67 |
| ensemble K 8 (operator decides) vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/81, exp02 s0: 100/89, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 81/100, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 100/67 |
| ensemble K 16 vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/89, exp01 s1: 100/81, exp02 s0: 100/89, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 48/100, int01 s1: 93/100, int02 s0: 100/100, int02 s1: 100/67 |
| asks 40 % vs ensemble K 8 (operator decides) | exp00 s0: 96/100, exp00 s1: 89/100, exp01 s0: 89/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/81, int01 s1: 96/100, int02 s0: 96/100, int02 s1: 96/100 |
| asks 55 % vs ensemble K 8 (operator decides) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 85/100, exp01 s1: 96/100, exp02 s0: 100/100, exp02 s1: 93/100, int00 s0: 67/100, int00 s1: 100/100, int01 s0: 81/81, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 89/100 |
| asks 70 % vs ensemble K 8 (operator decides) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 96/100, exp02 s1: 100/100, int00 s0: 100/100, int00 s1: 89/100, int01 s0: 100/81, int01 s1: 93/100, int02 s0: 100/100, int02 s1: 100/100 |
| random, as asks 55 % vs ensemble K 8 (operator decides) | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, exp02 s0: 100/100, exp02 s1: 100/100, int00 s0: 96/100, int00 s1: 100/100, int01 s0: 100/81, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 93/100 |
| asks 55 % vs random, as asks 55 % | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 85/100, exp01 s1: 96/100, exp02 s0: 100/100, exp02 s1: 93/100, int00 s0: 67/96, int00 s1: 100/100, int01 s0: 81/100, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 89/93 |
| asks 55 % vs HIL-SERL | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 85/89, exp01 s1: 96/81, exp02 s0: 100/89, exp02 s1: 93/100, int00 s0: 67/100, int00 s1: 100/100, int01 s0: 81/100, int01 s1: 100/100, int02 s0: 100/100, int02 s1: 89/67 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 12 | 12 | 1 | 7 640 | 5 148–11 103 | 7 804 | expert 6 972 (6/6), intermediate 8 228 (6/6) |
| ensemble K 4 (`ens-k4`) | 12 | 12 | 4 | 7 688 | 5 004–10 383 | 7 463 | expert 6 482 (6/6), intermediate 8 654 (6/6) |
| ensemble K 8 (operator decides) (`ens-k8`) | 12 | 12 | 2 | 7 440 | 5 016–12 717 | 8 125 | expert 7 096 (6/6), intermediate 8 049 (6/6) |
| ensemble K 16 (`ens-k16`) | 12 | 12 | 5 | 7 866 | 5 088–9 303 | 7 157 | expert 5 321 (6/6), intermediate 8 632 (6/6) |
| asks 40 % (`asks-40`) | 12 | 12 | 1 | 6 834 | 5 118–10 334 | 7 618 | expert 6 614 (6/6), intermediate 7 994 (6/6) |
| asks 55 % (`asks-55`) | 12 | 12 | 7 | 5 828 | 5 003–12 061 | 6 924 | expert 5 636 (6/6), intermediate 6 912 (6/6) |
| asks 70 % (`asks-70`) | 12 | 12 | 4 | 6 558 | 5 046–10 581 | 7 073 | expert 5 735 (6/6), intermediate 7 230 (6/6) |
| random, as asks 55 % (`random-55`) | 12 | 12 | 5 | 7 316 | 5 143–10 559 | 7 286 | expert 5 559 (6/6), intermediate 8 125 (6/6) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble K 4 vs HIL-SERL | 12 | 4 / 3 / 5 | 0 / 0 | +341 | 1.000 | 0.375 | −43, p 1.000 (dropped int00 s1: +4 565) | not distinguishable |
| ensemble K 8 (operator decides) vs HIL-SERL | 12 | 3 / 4 / 5 | 0 / 0 | −321 | 1.000 | 0.812 | +125, p 1.000 (dropped int02 s1: −5 227) | not distinguishable |
| ensemble K 16 vs HIL-SERL | 12 | 4 / 2 / 6 | 0 / 0 | +647 | 0.688 | 0.219 | +380, p 1.000 (dropped exp02 s1: +3 578) | not distinguishable |
| asks 40 % vs ensemble K 8 (operator decides) | 12 | 5 / 3 / 4 | 0 / 0 | +508 | 0.727 | 0.461 | +844, p 0.453 (dropped int00 s1: −3 197) | not distinguishable |
| asks 55 % vs ensemble K 8 (operator decides) | 12 | 7 / 1 / 4 | 0 / 0 | +1 201 | 0.070 | 0.055 | +871, p 0.125 (dropped exp00 s1: +4 832) | suggestive, not significant |
| asks 70 % vs ensemble K 8 (operator decides) | 12 | 5 / 0 / 7 | 0 / 0 | +1 052 | 0.062 | 0.062 | +669, p 0.125 (dropped exp00 s1: +5 267) | suggestive, not significant |
| random, as asks 55 % vs ensemble K 8 (operator decides) | 12 | 5 / 1 / 6 | 0 / 0 | +839 | 0.219 | 0.156 | +449, p 0.375 (dropped exp00 s1: +5 135) | not distinguishable |
| asks 55 % vs random, as asks 55 % | 12 | 3 / 2 / 7 | 0 / 0 | +362 | 1.000 | 0.625 | +99, p 1.000 (dropped int00 s1: +3 251) | not distinguishable |
| asks 55 % vs HIL-SERL | 12 | 5 / 2 / 5 | 0 / 0 | +880 | 0.453 | 0.688 | +472, p 0.688 (dropped int00 s1: +5 359) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_exp00_s0` | expert | 0 | 96 % | 100 % | `00100899` (1 000–7 561) | converged at 7 451 (mini-eval) | 7 451 | 7 452 | 37 % | 105 | 5 448 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `0001999` (1 000–6 589) | converged at 6 493 (mini-eval) | 6 493 | 6 494 | 42 % | 118 | 4 493 |  |
| `hilserl_exp01_s0` | expert | 0 | 89 % | 100 % | `0000879` (1 000–6 232) | converged at 6 197 (mini-eval) | 6 197 | 6 198 | 41 % | 106 | 4 164 |  |
| `hilserl_exp01_s1` | expert | 1 | 81 % | 100 % | `00002949` (1 000–7 871) | converged at 7 790 (mini-eval) | 7 790 | 7 791 | 42 % | 139 | 5 788 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_exp02_s0` | expert | 0 | 89 % | 100 % | `009699` (1 000–5 065) | converged at 5 148 (mini-eval) | 5 148 | 5 149 | 45 % | 91 | 2 273 |  |
| `hilserl_exp02_s1` | expert | 1 | 100 % | 100 % | `00000999` (2 000–8 953) | converged at 8 890 (mini-eval) | 8 890 | 8 891 | 40 % | 157 | 6 866 |  |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `00003999` (2 000–8 016) | converged at 7 957 (mini-eval) | 7 957 | 7 958 | 38 % | 87 | 5 927 |  |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `00249999` (5 000–11 380) | converged at 11 103 (mini-eval) | 11 103 | 11 104 | 32 % | 108 | 7 102 |  |
| `hilserl_int01_s0` | intermediate | 0 | 100 % | 100 % | `20589999` (2 000–8 600) | converged at 8 498 (mini-eval) | 8 498 | 8 499 | 35 % | 77 | 4 441 |  |
| `hilserl_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (4 000–10 028) | converged at 9 954 (mini-eval) | 9 954 | 9 955 | 39 % | 101 | 7 946 |  |
| `hilserl_int02_s0` | intermediate | 0 | 100 % | 100 % | `0001999` (1 000–6 667) | converged at 6 677 (mini-eval) | 6 677 | 6 678 | 32 % | 60 | 4 645 |  |
| `hilserl_int02_s1` | intermediate | 1 | 67 % | 100 % | `06104909` (1 000–7 548) | converged at 7 490 (mini-eval) | 7 490 | 7 491 | 45 % | 86 | 5 472 | best window and last checkpoint differ by 33 pp; falls back after learning (3 checkpoints at least 4 poses below the best so far) |
| `ens-k4_exp00_s0` | expert | 0 | 100 % | 100 % | `00348999` (7 000–13 330) | converged at 8 266 (mini-eval) | 8 266 | 8 267 | 32 % | 120 | 6 256 | 120 takeovers logged; 17 flagged by the filters but kept (this mode only logs them); by outcome_filter 8, safety_veto 9 |
| `ens-k4_exp00_s1` | expert | 1 | 100 % | 78 % | `05599997` (6 000–12 320) | converged at 7 134 (mini-eval) | 7 134 | 7 135 | 43 % | 127 | 1 947 | 127 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 2, safety_veto 19 |
| `ens-k4_exp01_s0` | expert | 0 | 100 % | 100 % | `694999` (6 000–10 103) | converged at 5 004 (mini-eval) | 5 004 | 5 005 | 49 % | 96 | 1 109 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 96 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by safety_veto 14 |
| `ens-k4_exp01_s1` | expert | 1 | 100 % | 100 % | `00799999` (7 000–13 799) | converged at 8 596 (mini-eval) | 8 596 | 8 597 | 29 % | 123 | 4 574 | 123 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 16 |
| `ens-k4_exp02_s0` | expert | 0 | 100 % | 100 % | `129999` (6 000–10 130) | converged at 5 009 (mini-eval) | 5 009 | 5 010 | 43 % | 82 | 2 517 | 82 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 1 |
| `ens-k4_exp02_s1` | expert | 1 | 100 % | 100 % | `010999` (6 000–10 894) | converged at 5 829 (mini-eval) | 5 829 | 5 830 | 42 % | 99 | 3 807 | 99 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 15 |
| `ens-k4_int00_s0` | intermediate | 0 | 100 % | 100 % | `10009999` (8 000–14 222) | converged at 9 067 (mini-eval) | 9 067 | 9 068 | 38 % | 98 | 5 035 | 98 takeovers logged; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 6 |
| `ens-k4_int00_s1` | intermediate | 1 | 100 % | 100 % | `0001999` (6 000–11 520) | converged at 6 538 (mini-eval) | 6 538 | 6 539 | 24 % | 50 | 4 447 | 50 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by outcome_filter 8, safety_veto 5 |
| `ens-k4_int01_s0` | intermediate | 0 | 100 % | 100 % | `10379999` (7 000–13 358) | converged at 8 241 (mini-eval) | 8 241 | 8 242 | 41 % | 86 | 4 226 | 86 takeovers logged; 29 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 11 |
| `ens-k4_int01_s1` | intermediate | 1 | 63 % | 100 % | `003269` (6 000–10 681) | converged at 5 939 (mini-eval) | 5 939 | 5 940 | 40 % | 65 | 3 664 | best window and last checkpoint differ by 37 pp; 65 takeovers logged; 27 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 10 |
| `ens-k4_int02_s0` | intermediate | 0 | 100 % | 100 % | `59999999` (8 000–14 831) | converged at 9 545 (mini-eval) | 9 545 | 9 546 | 34 % | 90 | 3 332 | 90 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 11, safety_veto 9 |
| `ens-k4_int02_s1` | intermediate | 1 | 100 % | 100 % | `01008999` (9 000–15 158) | converged at 10 383 (mini-eval) | 10 383 | 10 384 | 43 % | 114 | 8 135 | 114 takeovers logged; 52 flagged by the filters but kept (this mode only logs them); by outcome_filter 40, safety_veto 12 |
| `ens-k8_exp00_s0` | expert | 0 | 100 % | 100 % | `00379999` (9 000–15 470) | converged at 10 248 (mini-eval) | 10 248 | 10 249 | 42 % | 187 | 6 243 | 187 takeovers logged; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 23, safety_veto 18 |
| `ens-k8_exp00_s1` | expert | 1 | 100 % | 100 % | `63113999` (9 000–15 551) | converged at 10 332 (mini-eval) | 10 332 | 10 333 | 33 % | 140 | 4 206 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 140 takeovers logged; 34 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 27 |
| `ens-k8_exp01_s0` | expert | 0 | 100 % | 100 % | `01899999` (6 000–12 421) | converged at 7 287 (mini-eval) | 7 287 | 7 288 | 38 % | 113 | 1 727 | 113 takeovers logged; 30 flagged by the filters but kept (this mode only logs them); by safety_veto 15, outcome_filter 15 |
| `ens-k8_exp01_s1` | expert | 1 | 100 % | 100 % | `0020999` (6 000–11 972) | converged at 6 905 (mini-eval) | 6 905 | 6 906 | 44 % | 122 | 4 894 | 122 takeovers logged; 21 flagged by the filters but kept (this mode only logs them); by outcome_filter 10, safety_veto 11 |
| `ens-k8_exp02_s0` | expert | 0 | 100 % | 100 % | `079999` (6 000–10 159) | converged at 5 016 (mini-eval) | 5 016 | 5 017 | 46 % | 91 | 2 017 | 91 takeovers logged; 13 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 1 |
| `ens-k8_exp02_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 550) | converged at 5 520 (mini-eval) | 5 520 | 5 521 | 40 % | 97 | 3 485 | 97 takeovers logged; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 20, safety_veto 5 |
| `ens-k8_int00_s0` | intermediate | 0 | 100 % | 100 % | `00006999` (6 000–12 575) | converged at 7 453 (mini-eval) | 7 453 | 7 454 | 29 % | 68 | 5 454 | 68 takeovers logged; 20 flagged by the filters but kept (this mode only logs them); by safety_veto 9, outcome_filter 11 |
| `ens-k8_int00_s1` | intermediate | 1 | 100 % | 100 % | `00049999` (6 000–12 224) | converged at 7 137 (mini-eval) | 7 137 | 7 138 | 23 % | 47 | 5 128 | 47 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 5, safety_veto 9 |
| `ens-k8_int01_s0` | intermediate | 0 | 81 % | 100 % | `00000499` (7 000–13 879) | converged at 8 815 (mini-eval) | 8 815 | 8 816 | 34 % | 81 | 6 809 | 81 takeovers logged; 45 flagged by the filters but kept (this mode only logs them); by safety_veto 9, outcome_filter 36 |
| `ens-k8_int01_s1` | intermediate | 1 | 100 % | 100 % | `00066999` (7 000–13 750) | converged at 8 645 (mini-eval) | 8 645 | 8 646 | 45 % | 105 | 4 609 | 105 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 25, safety_veto 13 |
| `ens-k8_int02_s0` | intermediate | 0 | 100 % | 100 % | `00299999` (6 000–12 593) | converged at 7 428 (mini-eval) | 7 428 | 7 429 | 39 % | 76 | 3 409 | 76 takeovers logged; 14 flagged by the filters but kept (this mode only logs them); by safety_veto 7, outcome_filter 7 |
| `ens-k8_int02_s1` | intermediate | 1 | 100 % | 100 % | `06087999` (11 000–17 842) | converged at 12 717 (mini-eval) | 12 717 | 12 718 | 43 % | 145 | 6 562 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 145 takeovers logged; 64 flagged by the filters but kept (this mode only logs them); by safety_veto 26, outcome_filter 38 |
| `ens-k16_exp00_s0` | expert | 0 | 100 % | 100 % | `00199999` (7 000–13 137) | converged at 7 995 (mini-eval) | 7 995 | 7 996 | 41 % | 140 | 5 993 | 140 takeovers logged; 22 flagged by the filters but kept (this mode only logs them); by outcome_filter 7, safety_veto 15 |
| `ens-k16_exp00_s1` | expert | 1 | 100 % | 100 % | `019999` (6 000–10 612) | converged at 5 569 (mini-eval) | 5 569 | 5 570 | 49 % | 122 | 3 513 | 122 takeovers logged; 35 flagged by the filters but kept (this mode only logs them); by outcome_filter 18, safety_veto 17 |
| `ens-k16_exp01_s0` | expert | 0 | 100 % | 100 % | `009999` (6 000–10 200) | converged at 5 088 (mini-eval) | 5 088 | 5 089 | 30 % | 66 | 2 591 | 66 takeovers logged; 10 flagged by the filters but kept (this mode only logs them); by outcome_filter 3, safety_veto 7 |
| `ens-k16_exp01_s1` | expert | 1 | 100 % | 100 % | `005999` (6 000–10 236) | converged at 5 132 (mini-eval) | 5 132 | 5 133 | 41 % | 85 | 2 612 | 85 takeovers logged; 15 flagged by the filters but kept (this mode only logs them); by outcome_filter 4, safety_veto 11 |
| `ens-k16_exp02_s0` | expert | 0 | 100 % | 100 % | `000999` (6 000–10 385) | converged at 5 330 (mini-eval) | 5 330 | 5 331 | 35 % | 85 | 3 268 | 85 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 12, safety_veto 7 |
| `ens-k16_exp02_s1` | expert | 1 | 100 % | 100 % | `100999` (6 000–10 412) | converged at 5 312 (mini-eval) | 5 312 | 5 313 | 36 % | 74 | 3 304 | 74 takeovers logged; 19 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 10 |
| `ens-k16_int00_s0` | intermediate | 0 | 100 % | 100 % | `34099999` (8 000–14 468) | converged at 9 303 (mini-eval) | 9 303 | 9 304 | 39 % | 96 | 2 803 | 96 takeovers logged; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 15 |
| `ens-k16_int00_s1` | intermediate | 1 | 100 % | 100 % | `00679999` (8 000–14 150) | converged at 8 991 (mini-eval) | 8 991 | 8 992 | 29 % | 77 | 4 981 | 77 takeovers logged; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 11, safety_veto 7 |
| `ens-k16_int01_s0` | intermediate | 0 | 48 % | 89 % | `00000328` (6 000–12 913) | converged at 8 004 (mini-eval) | 8 004 | 8 005 | 30 % | 68 | 5 959 | best window and last checkpoint differ by 41 pp; 68 takeovers logged; 23 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 4 |
| `ens-k16_int01_s1` | intermediate | 1 | 93 % | 100 % | `00754889` (8 000–14 298) | converged at 9 152 (mini-eval) | 9 152 | 9 153 | 39 % | 93 | 5 129 | 93 takeovers logged; 40 flagged by the filters but kept (this mode only logs them); by outcome_filter 20, safety_veto 20 |
| `ens-k16_int02_s0` | intermediate | 0 | 100 % | 100 % | `00004999` (6 000–12 538) | converged at 7 738 (mini-eval) | 7 738 | 7 739 | 36 % | 73 | 5 532 | 73 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 27, safety_veto 11 |
| `ens-k16_int02_s1` | intermediate | 1 | 100 % | 100 % | `00006999` (7 000–13 077) | converged at 8 273 (mini-eval) | 8 273 | 8 274 | 37 % | 74 | 6 096 | 74 takeovers logged; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 27, safety_veto 11 |
| `asks-40_exp00_s0` | expert | 0 | 96 % | 100 % | `00008989` (8 000–14 434) | converged at 9 376 (mini-eval) | 9 376 | 9 377 | 53 % | 262 | 7 357 | 262 takeovers logged; 97 % requested; 114 flagged by the filters but kept (this mode only logs them); by outcome_filter 96, safety_veto 18 |
| `asks-40_exp00_s1` | expert | 1 | 89 % | 100 % | `04095699` (7 000–13 150) | converged at 8 051 (mini-eval) | 8 051 | 8 052 | 51 % | 227 | 4 035 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 227 takeovers logged; 98 % requested; 66 flagged by the filters but kept (this mode only logs them); by outcome_filter 36, safety_veto 30 |
| `asks-40_exp01_s0` | expert | 0 | 89 % | 78 % | `00897` (6 000–9 975) | converged at 5 118 (mini-eval) | 5 118 | 5 119 | 52 % | 136 | 1 281 | 136 takeovers logged; 98 % requested; 26 flagged by the filters but kept (this mode only logs them); by outcome_filter 13, safety_veto 13 |
| `asks-40_exp01_s1` | expert | 1 | 100 % | 100 % | `0106999` (6 000–11 696) | converged at 6 641 (mini-eval) | 6 641 | 6 642 | 50 % | 186 | 4 641 | 186 takeovers logged; 98 % requested; 56 flagged by the filters but kept (this mode only logs them); by outcome_filter 45, safety_veto 11 |
| `asks-40_exp02_s0` | expert | 0 | 100 % | 100 % | `3029999` (6 000–11 440) | converged at 6 421 (mini-eval) | 6 421 | 6 422 | 53 % | 165 | 4 332 | 165 takeovers logged; 96 % requested; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 12, safety_veto 16 |
| `asks-40_exp02_s1` | expert | 1 | 100 % | 100 % | `0018999` (6 000–11 681) | converged at 6 587 (mini-eval) | 6 587 | 6 588 | 50 % | 178 | 4 584 | 178 takeovers logged; 98 % requested; 41 flagged by the filters but kept (this mode only logs them); by outcome_filter 32, safety_veto 9 |
| `asks-40_int00_s0` | intermediate | 0 | 100 % | 100 % | `0006999` (6 000–11 367) | converged at 6 361 (mini-eval) | 6 361 | 6 362 | 37 % | 87 | 4 317 | 87 takeovers logged; 93 % requested; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 17, safety_veto 7 |
| `asks-40_int00_s1` | intermediate | 1 | 100 % | 100 % | `10399999` (9 000–15 480) | converged at 10 334 (mini-eval) | 10 334 | 10 335 | 38 % | 154 | 6 317 | 154 takeovers logged; 92 % requested; 74 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 62 |
| `asks-40_int01_s0` | intermediate | 0 | 100 % | 100 % | `40018999` (8 000–14 067) | converged at 8 963 (mini-eval) | 8 963 | 8 964 | 37 % | 130 | 6 955 | 130 takeovers logged; 89 % requested; 62 flagged by the filters but kept (this mode only logs them); by outcome_filter 50, safety_veto 12 |
| `asks-40_int01_s1` | intermediate | 1 | 96 % | 100 % | `0013899` (6 000–11 175) | converged at 6 219 (mini-eval) | 6 219 | 6 220 | 42 % | 87 | 4 155 | 87 takeovers logged; 93 % requested; 50 flagged by the filters but kept (this mode only logs them); by safety_veto 9, outcome_filter 41 |
| `asks-40_int02_s0` | intermediate | 0 | 96 % | 100 % | `00949899` (6 000–12 160) | converged at 7 026 (mini-eval) | 7 026 | 7 027 | 37 % | 81 | 2 800 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 81 takeovers logged; 90 % requested; 29 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 14 |
| `asks-40_int02_s1` | intermediate | 1 | 96 % | 100 % | `00209899` (9 000–15 447) | converged at 10 314 (mini-eval) | 10 314 | 10 315 | 37 % | 134 | 8 310 | 134 takeovers logged; 85 % requested; 54 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 43 |
| `asks-55_exp00_s0` | expert | 0 | 100 % | 100 % | `10399999` (11 000–17 135) | converged at 12 061 (mini-eval) | 12 061 | 12 062 | 60 % | 342 | 8 003 | 342 takeovers logged; 97 % requested; 160 flagged by the filters but kept (this mode only logs them); by outcome_filter 124, safety_veto 36 |
| `asks-55_exp00_s1` | expert | 1 | 100 % | 100 % | `009999` (6 000–10 563) | converged at 5 500 (mini-eval) | 5 500 | 5 501 | 56 % | 146 | 3 467 | 146 takeovers logged; 100 % requested; 28 flagged by the filters but kept (this mode only logs them); by outcome_filter 14, safety_veto 14 |
| `asks-55_exp01_s0` | expert | 0 | 85 % | 89 % | `009688` (6 000–10 863) | converged at 5 771 (mini-eval) | 5 771 | 5 772 | 60 % | 166 | 3 755 | 166 takeovers logged; 94 % requested; 20 flagged by the filters but kept (this mode only logs them); by outcome_filter 5, safety_veto 15 |
| `asks-55_exp01_s1` | expert | 1 | 96 % | 100 % | `019989` (6 000–10 012) | converged at 5 046 (mini-eval) | 5 046 | 5 047 | 53 % | 137 | 2 221 | 137 takeovers logged; 99 % requested; 38 flagged by the filters but kept (this mode only logs them); by safety_veto 12, outcome_filter 26 |
| `asks-55_exp02_s0` | expert | 0 | 100 % | 100 % | `008999` (6 000–10 093) | converged at 5 003 (mini-eval) | 5 003 | 5 004 | 56 % | 133 | 1 175 | 133 takeovers logged; 92 % requested; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 15, safety_veto 9 |
| `asks-55_exp02_s1` | expert | 1 | 93 % | 100 % | `008799` (6 000–10 914) | converged at 5 886 (mini-eval) | 5 886 | 5 887 | 59 % | 151 | 3 833 | 151 takeovers logged; 99 % requested; 24 flagged by the filters but kept (this mode only logs them); by outcome_filter 9, safety_veto 15 |
| `asks-55_int00_s0` | intermediate | 0 | 67 % | 100 % | `001099` (6 000–10 336) | converged at 5 287 (mini-eval) | 5 287 | 5 288 | 49 % | 78 | 3 284 | best window and last checkpoint differ by 33 pp; 78 takeovers logged; 83 % requested; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 19, safety_veto 6 |
| `asks-55_int00_s1` | intermediate | 1 | 100 % | 100 % | `000999` (6 000–10 818) | converged at 5 744 (mini-eval) | 5 744 | 5 745 | 45 % | 89 | 3 736 | 89 takeovers logged; 92 % requested; 35 flagged by the filters but kept (this mode only logs them); by safety_veto 14, outcome_filter 21 |
| `asks-55_int01_s0` | intermediate | 0 | 81 % | 100 % | `00004499` (7 000–13 066) | converged at 8 284 (mini-eval) | 8 284 | 8 285 | 44 % | 126 | 6 181 | 126 takeovers logged; 90 % requested; 52 flagged by the filters but kept (this mode only logs them); by outcome_filter 38, safety_veto 14 |
| `asks-55_int01_s1` | intermediate | 1 | 100 % | 100 % | `00006999` (6 000–12 070) | converged at 7 069 (mini-eval) | 7 069 | 7 070 | 47 % | 115 | 3 065 | 115 takeovers logged; 91 % requested; 27 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 19 |
| `asks-55_int02_s0` | intermediate | 0 | 100 % | 100 % | `0029999` (6 000–11 700) | converged at 6 755 (mini-eval) | 6 755 | 6 756 | 48 % | 90 | 4 704 | 90 takeovers logged; 86 % requested; 39 flagged by the filters but kept (this mode only logs them); by outcome_filter 29, safety_veto 10 |
| `asks-55_int02_s1` | intermediate | 1 | 89 % | 100 % | `00093699` (9 000–15 725) | converged at 10 686 (mini-eval) | 10 686 | 10 687 | 48 % | 147 | 8 667 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 147 takeovers logged; 88 % requested; 75 flagged by the filters but kept (this mode only logs them); by safety_veto 28, outcome_filter 47 |
| `asks-70_exp00_s0` | expert | 0 | 100 % | 100 % | `01001999` (8 000–14 581) | converged at 9 451 (mini-eval) | 9 451 | 9 452 | 66 % | 264 | 7 447 | 264 takeovers logged; 97 % requested; 55 flagged by the filters but kept (this mode only logs them); by outcome_filter 37, safety_veto 18 |
| `asks-70_exp00_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 125) | converged at 5 065 (mini-eval) | 5 065 | 5 066 | 62 % | 134 | 2 981 | 134 takeovers logged; 94 % requested; 14 flagged by the filters but kept (this mode only logs them); by outcome_filter 6, safety_veto 8 |
| `asks-70_exp01_s0` | expert | 0 | 100 % | 100 % | `0108999` (6 000–11 244) | converged at 6 146 (mini-eval) | 6 146 | 6 147 | 63 % | 175 | 4 143 | 175 takeovers logged; 97 % requested; 18 flagged by the filters but kept (this mode only logs them); by outcome_filter 2, safety_veto 16 |
| `asks-70_exp01_s1` | expert | 1 | 100 % | 100 % | `0040999` (6 000–11 574) | converged at 6 487 (mini-eval) | 6 487 | 6 488 | 62 % | 171 | 4 486 | 171 takeovers logged; 96 % requested; 43 flagged by the filters but kept (this mode only logs them); by outcome_filter 21, safety_veto 22 |
| `asks-70_exp02_s0` | expert | 0 | 96 % | 100 % | `207989` (6 000–10 113) | converged at 5 046 (mini-eval) | 5 046 | 5 047 | 63 % | 129 | 2 612 | 129 takeovers logged; 97 % requested; 26 flagged by the filters but kept (this mode only logs them); by outcome_filter 14, safety_veto 12 |
| `asks-70_exp02_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 360) | converged at 5 324 (mini-eval) | 5 324 | 5 325 | 63 % | 135 | 3 322 | 135 takeovers logged; 97 % requested; 38 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 22 |
| `asks-70_int00_s0` | intermediate | 0 | 100 % | 100 % | `0062999` (6 000–11 845) | converged at 6 768 (mini-eval) | 6 768 | 6 769 | 47 % | 91 | 4 749 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 91 takeovers logged; 92 % requested; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 16, safety_veto 9 |
| `asks-70_int00_s1` | intermediate | 1 | 89 % | 100 % | `004699` (6 000–10 937) | converged at 5 906 (mini-eval) | 5 906 | 5 907 | 52 % | 81 | 3 890 | 81 takeovers logged; 95 % requested; 29 flagged by the filters but kept (this mode only logs them); by safety_veto 11, outcome_filter 18 |
| `asks-70_int01_s0` | intermediate | 0 | 100 % | 100 % | `00000999` (8 000–14 676) | converged at 9 785 (mini-eval) | 9 785 | 9 786 | 53 % | 143 | 7 782 | 143 takeovers logged; 91 % requested; 57 flagged by the filters but kept (this mode only logs them); by outcome_filter 41, safety_veto 16 |
| `asks-70_int01_s1` | intermediate | 1 | 93 % | 100 % | `0000799` (6 000–11 629) | converged at 6 629 (mini-eval) | 6 629 | 6 630 | 50 % | 102 | 4 581 | 102 takeovers logged; 95 % requested; 36 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 28 |
| `asks-70_int02_s0` | intermediate | 0 | 100 % | 100 % | `05200999` (6 000–12 740) | converged at 7 693 (mini-eval) | 7 693 | 7 694 | 50 % | 102 | 5 662 | 102 takeovers logged; 95 % requested; 37 flagged by the filters but kept (this mode only logs them); by outcome_filter 24, safety_veto 13 |
| `asks-70_int02_s1` | intermediate | 1 | 100 % | 100 % | `00799999` (9 000–15 794) | converged at 10 581 (mini-eval) | 10 581 | 10 582 | 44 % | 132 | 6 324 | 132 takeovers logged; 92 % requested; 50 flagged by the filters but kept (this mode only logs them); by safety_veto 21, outcome_filter 29 |
| `random-55_exp00_s0` | expert | 0 | 89 % | 78 % | `00014987` (9 000–15 202) | converged at 10 125 (mini-eval) | 10 125 | 10 126 | 54 % | 328 | 4 055 | 328 takeovers logged; 98 % requested; 82 flagged by the filters but kept (this mode only logs them); by outcome_filter 57, safety_veto 25 |
| `random-55_exp00_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 248) | converged at 5 197 (mini-eval) | 5 197 | 5 198 | 55 % | 159 | 3 185 | 159 takeovers logged; 99 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 56, safety_veto 14 |
| `random-55_exp01_s0` | expert | 0 | 100 % | 100 % | `03699999` (6 000–12 238) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 55 % | 224 | 5 193 | 224 takeovers logged; 96 % requested; 53 flagged by the filters but kept (this mode only logs them); by outcome_filter 39, safety_veto 14 |
| `random-55_exp01_s1` | expert | 1 | 100 % | 100 % | `006999` (6 000–10 725) | converged at 5 666 (mini-eval) | 5 666 | 5 667 | 52 % | 187 | 3 643 | 187 takeovers logged; 97 % requested; 42 flagged by the filters but kept (this mode only logs them); by outcome_filter 34, safety_veto 8 |
| `random-55_exp02_s0` | expert | 0 | 100 % | 100 % | `002999` (6 000–10 500) | converged at 5 452 (mini-eval) | 5 452 | 5 453 | 52 % | 171 | 3 415 | 171 takeovers logged; 96 % requested; 52 flagged by the filters but kept (this mode only logs them); by outcome_filter 42, safety_veto 10 |
| `random-55_exp02_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 444) | converged at 5 411 (mini-eval) | 5 411 | 5 412 | 54 % | 167 | 3 374 | 167 takeovers logged; 99 % requested; 43 flagged by the filters but kept (this mode only logs them); by outcome_filter 28, safety_veto 15 |
| `random-55_int00_s0` | intermediate | 0 | 96 % | 89 % | `00202998` (6 000–12 778) | converged at 7 686 (mini-eval) | 7 686 | 7 687 | 39 % | 119 | 5 673 | 119 takeovers logged; 91 % requested; 35 flagged by the filters but kept (this mode only logs them); by outcome_filter 26, safety_veto 9 |
| `random-55_int00_s1` | intermediate | 1 | 100 % | 100 % | `00029999` (8 000–14 123) | converged at 8 995 (mini-eval) | 8 995 | 8 996 | 42 % | 152 | 6 996 | 152 takeovers logged; 90 % requested; 85 flagged by the filters but kept (this mode only logs them); by safety_veto 17, outcome_filter 68 |
| `random-55_int01_s0` | intermediate | 0 | 100 % | 100 % | `00004999` (7 000–13 556) | converged at 8 564 (mini-eval) | 8 564 | 8 565 | 44 % | 152 | 6 559 | 152 takeovers logged; 93 % requested; 70 flagged by the filters but kept (this mode only logs them); by outcome_filter 56, safety_veto 14 |
| `random-55_int01_s1` | intermediate | 1 | 100 % | 100 % | `00069999` (6 000–12 532) | converged at 7 426 (mini-eval) | 7 426 | 7 427 | 38 % | 127 | 5 420 | 127 takeovers logged; 94 % requested; 50 flagged by the filters but kept (this mode only logs them); by safety_veto 8, outcome_filter 42 |
| `random-55_int02_s0` | intermediate | 0 | 100 % | 100 % | `007999` (6 000–10 175) | converged at 5 143 (mini-eval) | 5 143 | 5 144 | 34 % | 66 | 2 124 | 66 takeovers logged; 89 % requested; 25 flagged by the filters but kept (this mode only logs them); by outcome_filter 22, safety_veto 3 |
| `random-55_int02_s1` | intermediate | 1 | 93 % | 100 % | `00316889` (9 000–15 678) | converged at 10 559 (mini-eval) | 10 559 | 10 560 | 42 % | 159 | 6 499 | 159 takeovers logged; 91 % requested; 74 flagged by the filters but kept (this mode only logs them); by safety_veto 20, outcome_filter 54 |

<!-- RUNS:CSA END -->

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

<!-- RUNS:FH START -->
### Every run: Final study, harder campaign (3 demonstrations): asking x grading

*84 runs, 84 with a ruler result; second machine, revised platform; 2 experts, 2 intermediates, 2 novices (s = 0.3), every operator careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Final study, harder campaign: asking](../thesis/figures/curves/FH-a.png)

*Final study, harder campaign: asking (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Final study, harder campaign: grading and AQI](../thesis/figures/curves/FH-b.png)

*Final study, harder campaign: grading and AQI (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); aqi-15, asks-15, beh-discard, keepall, perfect-filter, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 9 (range 5–13) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 91 % | 67 %–100 % | 96 % | 9 % | 45 % | 3 590 |
| asks 15 % (`asks-15`) | 12 | 93 % | 67 %–100 % | 100 % | 7 % | 25 % | 6 724 |
| discard lowest 40 % (`beh-discard`) | 12 | 95 % | 70 %–100 % | 100 % | 7 % | 47 % | 4 049 |
| AQI (asks + discard) (`aqi-15`) | 12 | 90 % | 63 %–100 % | 100 % | 20 % | 25 % | 6 346 |
| perfect filter (`perfect-filter`) | 12 | 92 % | 70 %–100 % | 94 % | 4 % | 44 % | 4 169 |
| random requests (`random-15`) | 12 | 94 % | 56 %–100 % | 96 % | 4 % | 26 % | 8 354 |
| HIL-SERL (`hilserl`) | 12 | 97 % | 70 %–100 % | 100 % | 0 % | 48 % | 5 540 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 4 / 5 / 3 | +1.9 pp | 1.000 | 0.797 | -1.0 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |
| discard lowest 40 % vs ensemble, keep everything | 12 | 4 / 2 / 6 | +3.7 pp | 0.688 | 0.656 | +6.7 pp (dropped int00 s0: -29.6 pp) | within noise: smaller than the seed-to-seed spread |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 3 / 5 / 4 | -0.9 pp | 0.727 | 0.789 | +2.4 pp (dropped int00 s1: -37.0 pp) | no difference: under 3 pp on average |
| perfect filter vs ensemble, keep everything | 12 | 5 / 5 / 2 | +1.2 pp | 1.000 | 0.826 | -1.7 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |
| asks 15 % vs random requests | 12 | 1 / 5 / 6 | -1.2 pp | 0.219 | 0.406 | -5.4 pp (dropped exp00 s0: +44.4 pp) | no difference: under 3 pp on average |
| ensemble, keep everything vs HIL-SERL | 12 | 2 / 4 / 6 | -5.6 pp | 0.688 | 0.344 | -3.0 pp (dropped exp00 s0: -33.3 pp) | within noise: smaller than the seed-to-seed spread |
| AQI (asks + discard) vs HIL-SERL | 12 | 3 / 5 / 4 | -6.5 pp | 0.727 | 0.297 | -3.7 pp (dropped int00 s1: -37.0 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 11 / 0 | −2 756 | 0.006 |
| discard lowest 40 % vs ensemble, keep everything | 12 | 6 / 6 / 0 | +213 | 1.000 |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 2 / 10 / 0 | −2 700 | 0.039 |
| perfect filter vs ensemble, keep everything | 12 | 5 / 7 / 0 | −317 | 0.774 |
| asks 15 % vs random requests | 12 | 9 / 3 / 0 | +1 381 | 0.146 |
| ensemble, keep everything vs HIL-SERL | 12 | 8 / 4 / 0 | +1 238 | 0.388 |
| AQI (asks + discard) vs HIL-SERL | 12 | 5 / 7 / 0 | −1 462 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| asks 15 % vs ensemble, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 93/96, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 93/100, nov00 s0: 100/74, nov00 s1: 81/96, nov01 s0: 67/100, nov01 s1: 81/100 |
| discard lowest 40 % vs ensemble, keep everything | exp00 s0: 89/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 96/96, int00 s0: 70/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/74, nov00 s1: 81/96, nov01 s0: 100/100, nov01 s1: 100/100 |
| AQI (asks + discard) vs ensemble, keep everything | exp00 s0: 100/67, exp00 s1: 67/85, exp01 s0: 100/74, exp01 s1: 93/96, int00 s0: 100/100, int00 s1: 63/100, int01 s0: 100/100, int01 s1: 96/100, nov00 s0: 100/74, nov00 s1: 96/96, nov01 s0: 100/100, nov01 s1: 67/100 |
| perfect filter vs ensemble, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 70/100, int00 s1: 78/100, int01 s0: 100/100, int01 s1: 89/100, nov00 s0: 96/74, nov00 s1: 96/96, nov01 s0: 85/100, nov01 s1: 93/100 |
| asks 15 % vs random requests | exp00 s0: 100/56, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 93/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 93/96, nov00 s0: 100/100, nov00 s1: 81/96, nov01 s0: 67/81, nov01 s1: 81/100 |
| ensemble, keep everything vs HIL-SERL | exp00 s0: 67/100, exp00 s1: 85/100, exp01 s0: 74/96, exp01 s1: 96/96, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/96, int01 s1: 100/100, nov00 s0: 74/100, nov00 s1: 96/70, nov01 s0: 100/100, nov01 s1: 100/100 |
| AQI (asks + discard) vs HIL-SERL | exp00 s0: 100/100, exp00 s1: 67/100, exp01 s0: 100/96, exp01 s1: 93/96, int00 s0: 100/100, int00 s1: 63/100, int01 s0: 100/96, int01 s1: 96/100, nov00 s0: 100/100, nov00 s1: 96/70, nov01 s0: 100/100, nov01 s1: 67/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 12 | 5 | 6 720 | 5 061–12 666 | 7 268 | expert 5 160 (4/4), intermediate 8 560 (4/4), novice 6 773 (4/4) |
| asks 15 % (`asks-15`) | 12 | 12 | 0 | 10 045 | 7 424–11 671 | 9 781 | expert 8 783 (4/4), intermediate 10 964 (4/4), novice 10 168 (4/4) |
| discard lowest 40 % (`beh-discard`) | 12 | 12 | 1 | 6 447 | 5 141–9 870 | 6 834 | expert 6 165 (4/4), intermediate 6 447 (4/4), novice 7 298 (4/4) |
| AQI (asks + discard) (`aqi-15`) | 12 | 12 | 0 | 9 182 | 7 857–14 340 | 9 926 | expert 8 182 (4/4), intermediate 10 152 (4/4), novice 10 264 (4/4) |
| perfect filter (`perfect-filter`) | 12 | 12 | 2 | 7 244 | 5 076–9 709 | 7 237 | expert 6 648 (4/4), intermediate 8 152 (4/4), novice 7 435 (4/4) |
| random requests (`random-15`) | 12 | 12 | 0 | 11 473 | 7 478–17 766 | 12 023 | expert 10 377 (4/4), intermediate 11 473 (4/4), novice 13 876 (4/4) |
| HIL-SERL (`hilserl`) | 12 | 12 | 0 | 8 169 | 7 109–12 677 | 8 873 | expert 8 314 (4/4), intermediate 7 746 (4/4), novice 8 499 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 10 / 1 | 0 / 0 | −2 514 | 0.012 | 0.019 | −2 258, p 0.021 (dropped exp01 s0: −5 332) | consistent: holds pair by pair and without the most extreme pair |
| discard lowest 40 % vs ensemble, keep everything | 12 | 5 / 3 / 4 | 0 / 0 | +433 | 0.727 | 0.461 | +38, p 1.000 (dropped nov00 s1: +4 785) | not distinguishable |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 1 / 11 / 0 | 0 / 0 | −2 659 | 0.006 | 0.005 | −2 407, p 0.012 (dropped nov01 s1: −5 428) | consistent: holds pair by pair and without the most extreme pair |
| perfect filter vs ensemble, keep everything | 12 | 3 / 4 / 5 | 0 / 0 | +30 | 1.000 | 0.812 | −240, p 0.688 (dropped int00 s0: +3 007) | not distinguishable |
| asks 15 % vs random requests | 12 | 8 / 1 / 3 | 0 / 0 | +2 242 | 0.039 | 0.012 | +1 798, p 0.070 (dropped nov00 s0: +7 126) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, keep everything vs HIL-SERL | 12 | 8 / 2 / 2 | 0 / 0 | +1 605 | 0.109 | 0.160 | +1 063, p 0.180 (dropped exp00 s1: +7 564) | suggestive, not significant |
| AQI (asks + discard) vs HIL-SERL | 12 | 2 / 8 / 2 | 0 / 0 | −1 054 | 0.109 | 0.322 | −510, p 0.180 (dropped int01 s0: −7 032) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 67 % | 100 % | `000099` (6 000–10 751) | converged at 5 758 (mini-eval) | 5 758 | 5 759 | 47 % | 93 | 3 719 | best window and last checkpoint differ by 33 pp; 93 takeovers logged; 47 % careless |
| `keepall_exp00_s1` | expert | 1 | 85 % | 100 % | `002599` (6 000–10 120) | converged at 5 113 (mini-eval) | 5 113 | 5 114 | 34 % | 59 | 3 077 | 59 takeovers logged; 46 % careless |
| `keepall_exp01_s0` | expert | 0 | 74 % | 67 % | `04776` (6 000–9 996) | converged at 5 061 (mini-eval) | 5 061 | 5 062 | 55 % | 94 | 2 277 | 94 takeovers logged; 29 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `000899` (6 000–10 265) | converged at 5 207 (mini-eval) | 5 207 | 5 208 | 48 % | 87 | 1 770 | 87 takeovers logged; 30 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `073997999` (6 000–14 349) | converged at 9 145 (mini-eval) | 9 145 | 9 146 | 39 % | 90 | 2 954 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 41 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000155999` (6 000–13 110) | converged at 7 975 (mini-eval) | 7 975 | 7 976 | 31 % | 67 | 3 944 | 67 takeovers logged; 40 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `008899999` (6 000–14 788) | converged at 9 572 (mini-eval) | 9 572 | 9 573 | 36 % | 86 | 2 381 | 86 takeovers logged; 36 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00004999` (6 000–12 363) | converged at 7 378 (mini-eval) | 7 378 | 7 379 | 46 % | 80 | 5 312 | 80 takeovers logged; 24 % careless |
| `keepall_nov00_s0` | novice | 0 | 74 % | 89 % | `000758` (6 000–10 760) | converged at 5 790 (mini-eval) | 5 790 | 5 791 | 58 % | 62 | 3 730 | 62 takeovers logged; 18 % careless |
| `keepall_nov00_s1` | novice | 1 | 96 % | 100 % | `00000308899` (6 000–17 722) | converged at 12 666 (mini-eval) | 12 666 | 12 667 | 48 % | 110 | 10 623 | 110 takeovers logged; 58 % careless |
| `keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0155999` (6 000–11 121) | converged at 6 061 (mini-eval) | 6 061 | 6 062 | 46 % | 56 | 4 050 | 56 takeovers logged; 34 % careless |
| `keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `02029999` (6 000–12 643) | converged at 7 485 (mini-eval) | 7 485 | 7 486 | 52 % | 75 | 3 461 | 75 takeovers logged; 41 % careless |
| `asks-15_exp00_s0` | expert | 0 | 100 % | 100 % | `000010999` (6 000–13 725) | converged at 8 657 (mini-eval) | 8 657 | 8 658 | 28 % | 163 | 6 612 | 163 takeovers logged; 82 % requested; 33 % careless |
| `asks-15_exp00_s1` | expert | 1 | 100 % | 100 % | `001090999` (6 000–13 880) | converged at 8 909 (mini-eval) | 8 909 | 8 910 | 26 % | 147 | 6 837 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 147 takeovers logged; 83 % requested; 44 % careless |
| `asks-15_exp01_s0` | expert | 0 | 100 % | 100 % | `0103979999` (6 000–15 554) | converged at 10 393 (mini-eval) | 10 393 | 10 394 | 27 % | 190 | 6 376 | 190 takeovers logged; 87 % requested; 37 % careless |
| `asks-15_exp01_s1` | expert | 1 | 93 % | 100 % | `00108889` (6 000–12 402) | converged at 7 424 (mini-eval) | 7 424 | 7 425 | 31 % | 130 | 3 350 | 130 takeovers logged; 85 % requested; 42 % careless |
| `asks-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `0001059999` (6 000–16 846) | converged at 11 671 (mini-eval) | 11 671 | 11 672 | 23 % | 137 | 7 527 | 137 takeovers logged; 53 % requested; 45 % careless |
| `asks-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000798999` (6 000–16 397) | converged at 11 269 (mini-eval) | 11 269 | 11 270 | 22 % | 139 | 7 165 | 139 takeovers logged; 58 % requested; 43 % careless |
| `asks-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000699989` (6 000–15 567) | converged at 10 658 (mini-eval) | 10 658 | 10 659 | 22 % | 123 | 6 521 | 123 takeovers logged; 54 % requested; 39 % careless |
| `asks-15_int01_s1` | intermediate | 1 | 93 % | 100 % | `01001799` (6 000–12 604) | converged at 7 646 (mini-eval) | 7 646 | 7 647 | 26 % | 88 | 5 560 | 88 takeovers logged; 64 % requested; 22 % careless |
| `asks-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0000068999` (6 000–15 695) | converged at 10 640 (mini-eval) | 10 640 | 10 641 | 27 % | 106 | 8 604 | 106 takeovers logged; 46 % requested; 18 % careless |
| `asks-15_nov00_s1` | novice | 1 | 81 % | 100 % | `000006499` (6 000–14 370) | converged at 9 349 (mini-eval) | 9 349 | 9 350 | 23 % | 81 | 7 319 | 81 takeovers logged; 47 % requested; 52 % careless |
| `asks-15_nov01_s0` | novice | 0 | 67 % | 100 % | `0000000099` (6 000–15 818) | converged at 11 063 (mini-eval) | 11 063 | 11 064 | 21 % | 82 | 8 810 | best window and last checkpoint differ by 33 pp; 82 takeovers logged; 40 % requested; 29 % careless |
| `asks-15_nov01_s1` | novice | 1 | 81 % | 100 % | `000019499` (6 000–14 834) | converged at 9 697 (mini-eval) | 9 697 | 9 698 | 26 % | 108 | 5 691 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 108 takeovers logged; 45 % requested; 39 % careless |
| `beh-discard_exp00_s0` | expert | 0 | 89 % | 100 % | `011699` (6 000–10 194) | converged at 5 141 (mini-eval) | 5 141 | 5 142 | 55 % | 92 | 2 525 | 92 takeovers logged; 48 % careless; 29 dropped (55 % of them careless); by score_filter 29 |
| `beh-discard_exp00_s1` | expert | 1 | 100 % | 100 % | `0008999` (6 000–11 430) | converged at 6 317 (mini-eval) | 6 317 | 6 318 | 48 % | 105 | 4 314 | 105 takeovers logged; 40 % careless; 31 dropped (61 % of them careless); by score_filter 31 |
| `beh-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `0249999` (6 000–11 127) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 49 % | 100 | 4 009 | 100 takeovers logged; 27 % careless; 28 dropped (29 % of them careless); by score_filter 28 |
| `beh-discard_exp01_s1` | expert | 1 | 96 % | 100 % | `01199899` (6 000–12 120) | converged at 7 164 (mini-eval) | 7 164 | 7 165 | 46 % | 122 | 1 043 | 122 takeovers logged; 40 % careless; 40 dropped (52 % of them careless); by score_filter 40 |
| `beh-discard_int00_s0` | intermediate | 0 | 70 % | 100 % | `0001199` (6 000–11 327) | converged at 6 335 (mini-eval) | 6 335 | 6 336 | 42 % | 62 | 4 309 | 62 takeovers logged; 53 % careless; 20 dropped (60 % of them careless); by score_filter 20 |
| `beh-discard_int00_s1` | intermediate | 1 | 100 % | 100 % | `00099999` (6 000–12 817) | converged at 7 641 (mini-eval) | 7 641 | 7 642 | 35 % | 64 | 3 638 | 64 takeovers logged; 42 % careless; 22 dropped (68 % of them careless); by score_filter 22 |
| `beh-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `0007999` (6 000–11 634) | converged at 6 559 (mini-eval) | 6 559 | 6 560 | 35 % | 58 | 4 529 | 58 takeovers logged; 34 % careless; 14 dropped (71 % of them careless); by score_filter 14 |
| `beh-discard_int01_s1` | intermediate | 1 | 100 % | 100 % | `0009999` (6 000–11 172) | converged at 6 095 (mini-eval) | 6 095 | 6 096 | 38 % | 58 | 4 089 | 58 takeovers logged; 22 % careless; 16 dropped (38 % of them careless); by score_filter 16 |
| `beh-discard_nov00_s0` | novice | 0 | 100 % | 100 % | `0110999` (6 000–11 766) | converged at 6 716 (mini-eval) | 6 716 | 6 717 | 56 % | 73 | 4 687 | 73 takeovers logged; 15 % careless; 23 dropped (22 % of them careless); by score_filter 23 |
| `beh-discard_nov00_s1` | novice | 1 | 81 % | 100 % | `00014499` (6 000–12 800) | converged at 7 881 (mini-eval) | 7 881 | 7 882 | 56 % | 85 | 3 697 | 85 takeovers logged; 53 % careless; 31 dropped (58 % of them careless); by score_filter 31 |
| `beh-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `1319999999` (6 000–15 072) | converged at 9 870 (mini-eval) | 9 870 | 9 871 | 49 % | 91 | 3 704 | 91 takeovers logged; 33 % careless; 33 dropped (55 % of them careless); by score_filter 33 |
| `beh-discard_nov01_s1` | novice | 1 | 100 % | 100 % | `0005999` (6 000–11 253) | converged at 6 278 (mini-eval) | 6 278 | 6 279 | 55 % | 63 | 4 187 | 63 takeovers logged; 30 % careless; 17 dropped (47 % of them careless); by score_filter 17 |
| `aqi-15_exp00_s0` | expert | 0 | 100 % | 100 % | `000089999` (6 000–13 087) | converged at 7 985 (mini-eval) | 7 985 | 7 986 | 28 % | 140 | 5 985 | 140 takeovers logged; 82 % requested; 39 % careless; 49 dropped (35 % of them careless); by score_filter 49 |
| `aqi-15_exp00_s1` | expert | 1 | 67 % | 100 % | `000009099` (6 000–13 319) | converged at 8 378 (mini-eval) | 8 378 | 8 379 | 30 % | 149 | 6 278 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 149 takeovers logged; 90 % requested; 43 % careless; 57 dropped (49 % of them careless); by score_filter 57 |
| `aqi-15_exp01_s0` | expert | 0 | 100 % | 100 % | `001147999` (6 000–13 479) | converged at 8 670 (mini-eval) | 8 670 | 8 671 | 27 % | 133 | 6 415 | 133 takeovers logged; 82 % requested; 30 % careless; 37 dropped (35 % of them careless); by score_filter 37 |
| `aqi-15_exp01_s1` | expert | 1 | 93 % | 100 % | `00052799` (6 000–12 885) | converged at 7 857 (mini-eval) | 7 857 | 7 858 | 26 % | 121 | 5 821 | 121 takeovers logged; 87 % requested; 40 % careless; 38 dropped (42 % of them careless); by score_filter 38 |
| `aqi-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `0001308999` (6 000–16 450) | converged at 11 314 (mini-eval) | 11 314 | 11 315 | 24 % | 144 | 9 309 | 144 takeovers logged; 58 % requested; 42 % careless; 40 dropped (48 % of them careless); by score_filter 40 |
| `aqi-15_int00_s1` | intermediate | 1 | 63 % | 100 % | `000000089` (6 000–13 755) | converged at 8 989 (mini-eval) | 8 989 | 8 990 | 25 % | 100 | 6 929 | best window and last checkpoint differ by 37 pp; 100 takeovers logged; 69 % requested; 37 % careless; 25 dropped (52 % of them careless); by score_filter 25 |
| `aqi-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `000018099999` (6 000–19 599) | converged at 14 340 (mini-eval) | 14 340 | 14 341 | 22 % | 169 | 8 053 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 169 takeovers logged; 63 % requested; 30 % careless; 54 dropped (46 % of them careless); by score_filter 54 |
| `aqi-15_int01_s1` | intermediate | 1 | 96 % | 100 % | `003900899` (6 000–13 860) | converged at 8 769 (mini-eval) | 8 769 | 8 770 | 28 % | 103 | 6 762 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 103 takeovers logged; 64 % requested; 32 % careless; 38 dropped (39 % of them careless); by score_filter 38 |
| `aqi-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0000109999` (6 000–15 484) | converged at 10 453 (mini-eval) | 10 453 | 10 454 | 21 % | 102 | 4 105 | 102 takeovers logged; 59 % requested; 18 % careless; 34 dropped (26 % of them careless); by score_filter 34 |
| `aqi-15_nov00_s1` | novice | 1 | 96 % | 100 % | `0002209899` (6 000–15 060) | converged at 10 074 (mini-eval) | 10 074 | 10 075 | 23 % | 101 | 5 997 | 101 takeovers logged; 50 % requested; 56 % careless; 30 dropped (63 % of them careless); by score_filter 30 |
| `aqi-15_nov01_s0` | novice | 0 | 100 % | 100 % | `010589999` (6 000–14 500) | converged at 9 374 (mini-eval) | 9 374 | 9 375 | 24 % | 80 | 3 210 | 80 takeovers logged; 41 % requested; 30 % careless; 19 dropped (63 % of them careless); by score_filter 19 |
| `aqi-15_nov01_s1` | novice | 1 | 67 % | 100 % | `00000240099` (6 000–17 735) | converged at 12 913 (mini-eval) | 12 913 | 12 914 | 21 % | 111 | 10 838 | best window and last checkpoint differ by 33 pp; 111 takeovers logged; 48 % requested; 38 % careless; 37 dropped (57 % of them careless); by score_filter 37 |
| `perfect-filter_exp00_s0` | expert | 0 | 100 % | 100 % | `0419999` (6 000–11 280) | converged at 6 210 (mini-eval) | 6 210 | 6 211 | 49 % | 99 | 4 211 | 99 takeovers logged; 44 % careless; 33 dropped (100 % of them careless); by oracle_filter 33 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `04199999` (6 000–12 191) | converged at 7 086 (mini-eval) | 7 086 | 7 087 | 40 % | 105 | 1 894 | 105 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `068999` (6 000–10 209) | converged at 5 076 (mini-eval) | 5 076 | 5 077 | 52 % | 96 | 2 274 | 96 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `00699999` (6 000–12 579) | converged at 7 260 (mini-eval) | 7 260 | 7 261 | 32 % | 89 | 971 | 89 takeovers logged; 31 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_int00_s0` | intermediate | 0 | 70 % | 100 % | `0028199` (6 000–11 187) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 44 % | 63 | 4 127 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 63 takeovers logged; 52 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `perfect-filter_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000399` (6 000–13 397) | converged at 8 333 (mini-eval) | 8 333 | 8 334 | 34 % | 76 | 6 326 | 76 takeovers logged; 37 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `000799999` (6 000–13 156) | converged at 7 971 (mini-eval) | 7 971 | 7 972 | 37 % | 73 | 3 929 | 73 takeovers logged; 38 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s1` | intermediate | 1 | 89 % | 100 % | `001006789` (6 000–13 898) | converged at 8 840 (mini-eval) | 8 840 | 8 841 | 34 % | 79 | 6 822 | 79 takeovers logged; 24 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_nov00_s0` | novice | 0 | 96 % | 100 % | `00129899` (6 000–12 318) | converged at 7 227 (mini-eval) | 7 227 | 7 228 | 46 % | 68 | 5 226 | 68 takeovers logged; 16 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 96 % | 44 % | `000069984` (6 000–14 473) | converged at 9 709 (mini-eval) | 9 709 | 9 710 | 50 % | 98 | 7 577 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 98 takeovers logged; 55 % careless; 45 dropped (100 % of them careless); by oracle_filter 45 |
| `perfect-filter_nov01_s0` | novice | 0 | 85 % | 100 % | `082599` (6 000–10 168) | converged at 5 355 (mini-eval) | 5 355 | 5 356 | 57 % | 59 | 2 216 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_nov01_s1` | novice | 1 | 93 % | 89 % | `00006898` (6 000–12 494) | converged at 7 643 (mini-eval) | 7 643 | 7 644 | 51 % | 78 | 5 537 | 78 takeovers logged; 40 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `random-15_exp00_s0` | expert | 0 | 56 % | 67 % | `00002546` (6 000–12 468) | converged at 7 478 (mini-eval) | 7 478 | 7 479 | 27 % | 151 | 5 457 | 151 takeovers logged; 93 % requested; 36 % careless |
| `random-15_exp00_s1` | expert | 1 | 100 % | 100 % | `000209999` (6 000–14 644) | converged at 9 750 (mini-eval) | 9 750 | 9 751 | 28 % | 216 | 5 577 | 216 takeovers logged; 94 % requested; 49 % careless |
| `random-15_exp01_s0` | expert | 0 | 100 % | 100 % | `00010109999` (6 000–17 085) | converged at 12 281 (mini-eval) | 12 281 | 12 282 | 29 % | 272 | 10 034 | 272 takeovers logged; 94 % requested; 41 % careless |
| `random-15_exp01_s1` | expert | 1 | 100 % | 100 % | `0033999999` (6 000–16 193) | converged at 11 004 (mini-eval) | 11 004 | 11 005 | 28 % | 247 | 4 752 | 247 takeovers logged; 92 % requested; 40 % careless |
| `random-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `0000004999` (6 000–16 136) | converged at 11 048 (mini-eval) | 11 048 | 11 049 | 24 % | 189 | 9 049 | 189 takeovers logged; 60 % requested; 39 % careless |
| `random-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `00000999999` (6 000–17 030) | converged at 11 870 (mini-eval) | 11 870 | 11 871 | 22 % | 183 | 7 820 | 183 takeovers logged; 57 % requested; 40 % careless |
| `random-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `00000040999` (6 000–18 940) | converged at 13 844 (mini-eval) | 13 844 | 13 845 | 22 % | 228 | 9 762 | 228 takeovers logged; 70 % requested; 33 % careless |
| `random-15_int01_s1` | intermediate | 1 | 96 % | 100 % | `0000009989` (6 000–16 178) | converged at 11 076 (mini-eval) | 11 076 | 11 077 | 22 % | 177 | 9 053 | 177 takeovers logged; 66 % requested; 34 % careless |
| `random-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0010030217999` (6 000–22 913) | converged at 17 766 (mini-eval) | 17 766 | 17 767 | 24 % | 260 | 13 741 | 260 takeovers logged; 46 % requested; 30 % careless |
| `random-15_nov00_s1` | novice | 1 | 96 % | 100 % | `0000006899` (6 000–15 466) | converged at 10 409 (mini-eval) | 10 409 | 10 410 | 27 % | 166 | 8 401 | 166 takeovers logged; 43 % requested; 54 % careless |
| `random-15_nov01_s0` | novice | 0 | 81 % | 89 % | `00203202778` (6 000–18 050) | converged at 13 225 (mini-eval) | 13 225 | 13 226 | 29 % | 195 | 4 992 | 195 takeovers logged; 37 % requested; 30 % careless |
| `random-15_nov01_s1` | novice | 1 | 100 % | 100 % | `000070999999` (6 000–19 748) | converged at 14 528 (mini-eval) | 14 528 | 14 529 | 26 % | 187 | 8 307 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 187 takeovers logged; 43 % requested; 35 % careless |
| `hilserl_exp00_s0` | expert | 0 | 100 % | 100 % | `00699999` (2 000–8 060) | converged at 7 929 (mini-eval) | 7 929 | 7 930 | 38 % | 114 | 3 874 |  |
| `hilserl_exp00_s1` | expert | 1 | 100 % | 100 % | `0079999999` (2 000–12 724) | converged at 12 677 (mini-eval) | 12 677 | 12 678 | 45 % | 196 | 4 477 |  |
| `hilserl_exp01_s0` | expert | 0 | 96 % | 100 % | `02199899` (1 000–7 150) | converged at 7 319 (mini-eval) | 7 319 | 7 320 | 59 % | 154 | 1 830 |  |
| `hilserl_exp01_s1` | expert | 1 | 96 % | 100 % | `00030899` (2 000–8 791) | converged at 8 699 (mini-eval) | 8 699 | 8 700 | 40 % | 141 | 6 687 |  |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `12009999` (2 000–8 151) | converged at 8 183 (mini-eval) | 8 183 | 8 184 | 44 % | 90 | 6 142 |  |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000189999` (2 000–12 350) | converged at 12 136 (mini-eval) | 12 136 | 12 137 | 33 % | 110 | 8 075 |  |
| `hilserl_int01_s0` | intermediate | 0 | 96 % | 100 % | `00009989` (1 000–7 362) | converged at 7 308 (mini-eval) | 7 308 | 7 309 | 58 % | 98 | 5 301 |  |
| `hilserl_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (1 000–7 178) | converged at 7 109 (mini-eval) | 7 109 | 7 110 | 39 % | 73 | 3 090 |  |
| `hilserl_nov00_s0` | novice | 0 | 100 % | 100 % | `00009999` (1 000–7 880) | converged at 7 832 (mini-eval) | 7 832 | 7 833 | 53 % | 81 | 5 779 |  |
| `hilserl_nov00_s1` | novice | 1 | 70 % | 100 % | `00000199` (2 000–8 893) | converged at 8 843 (mini-eval) | 8 843 | 8 844 | 60 % | 99 | 6 839 |  |
| `hilserl_nov01_s0` | novice | 0 | 100 % | 100 % | `00889999` (2 000–8 240) | converged at 8 155 (mini-eval) | 8 155 | 8 156 | 47 % | 80 | 4 000 |  |
| `hilserl_nov01_s1` | novice | 1 | 100 % | 100 % | `015696999` (2 000–10 393) | converged at 10 281 (mini-eval) | 10 281 | 10 282 | 55 % | 118 | 6 064 |  |

<!-- RUNS:FH END -->

<!-- RUNS:FS START -->
### Every run: Final study, standard campaign (6 demonstrations): asking x grading

*84 runs, 84 with a ruler result; second machine, revised platform; 2 experts, 2 intermediates, 2 novices (s = 0.3), every operator careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Final study, standard campaign: asking](../thesis/figures/curves/FS-a.png)

*Final study, standard campaign: asking (second machine, revised platform; runs per line: HIL-SERL 11, ensemble, keep everything 12, asks 15 % 12, random requests 11). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Final study, standard campaign: grading and AQI](../thesis/figures/curves/FS-b.png)

*Final study, standard campaign: grading and AQI (second machine, revised platform; runs per line: HIL-SERL 11, ensemble, keep everything 12, discard lowest 40 % 12, perfect filter 12, AQI (asks + discard) 12). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); aqi-15, asks-15, beh-discard, keepall, perfect-filter, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 9 (range 6–16) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| asks 15 % (`asks-15`) | 12 | 95 % | 63 %–100 % | 97 % | 4 % | 25 % | 6 347 |
| discard lowest 40 % (`beh-discard`) | 12 | 94 % | 67 %–100 % | 100 % | 4 % | 46 % | 4 253 |
| AQI (asks + discard) (`aqi-15`) | 12 | 96 % | 67 %–100 % | 100 % | 0 % | 27 % | 6 246 |
| perfect filter (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |
| random requests (`random-15`) | 12 | 89 % | 0 %–100 % | 92 % | 2 % | 25 % | 8 199 |
| HIL-SERL (`hilserl`) | 12 | 90 % | 0 %–100 % | 89 % | 0 % | 40 % | 6 530 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 3 / 8 | -0.6 pp | 0.625 | 0.875 | -4.7 pp (dropped nov01 s0: +44.4 pp) | no difference: under 3 pp on average |
| discard lowest 40 % vs ensemble, keep everything | 12 | 1 / 5 / 6 | -1.5 pp | 0.219 | 0.406 | -5.7 pp (dropped nov01 s0: +44.4 pp) | no difference: under 3 pp on average |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 2 / 3 / 7 | -0.3 pp | 1.000 | 0.875 | -4.4 pp (dropped nov01 s0: +44.4 pp) | no difference: under 3 pp on average |
| perfect filter vs ensemble, keep everything | 12 | 1 / 4 / 7 | -3.4 pp | 0.375 | 0.625 | -7.7 pp (dropped nov01 s0: +44.4 pp) | within noise: smaller than the seed-to-seed spread |
| asks 15 % vs random requests | 11 | 1 / 3 / 7 | -1.7 pp | 0.625 | 0.375 | -0.7 pp (dropped exp00 s0: -11.1 pp) | no difference: under 3 pp on average |
| ensemble, keep everything vs HIL-SERL | 11 | 3 / 2 / 6 | -2.4 pp | 1.000 | 0.875 | +1.9 pp (dropped nov01 s0: -44.4 pp) | no difference: under 3 pp on average |
| AQI (asks + discard) vs HIL-SERL | 11 | 2 / 2 / 7 | -2.7 pp | 1.000 | 1.000 | +0.4 pp (dropped exp01 s1: -33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 3 / 9 / 0 | −1 968 | 0.146 |
| discard lowest 40 % vs ensemble, keep everything | 12 | 5 / 7 / 0 | −134 | 0.774 |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 2 / 10 / 0 | −2 124 | 0.039 |
| perfect filter vs ensemble, keep everything | 12 | 5 / 7 / 0 | −259 | 0.774 |
| asks 15 % vs random requests | 11 | 8 / 3 / 0 | +2 716 | 0.227 |
| ensemble, keep everything vs HIL-SERL | 11 | 8 / 3 / 0 | +2 252 | 0.227 |
| AQI (asks + discard) vs HIL-SERL | 11 | 6 / 5 / 0 | −87 | 1.000 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| asks 15 % vs ensemble, keep everything | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 63/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 100/56, nov01 s1: 93/96 |
| discard lowest 40 % vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 96/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 67/100, int00 s1: 93/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 89/100, nov00 s1: 93/100, nov01 s0: 100/56, nov01 s1: 96/96 |
| AQI (asks + discard) vs ensemble, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 67/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 85/100, int01 s1: 96/100, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 100/56, nov01 s1: 100/96 |
| perfect filter vs ensemble, keep everything | exp00 s0: 78/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 93/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 67/100, nov01 s0: 100/56, nov01 s1: 74/96 |
| asks 15 % vs random requests | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 63/70, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/96, nov01 s0: 100/100, nov01 s1: 93/96 |
| ensemble, keep everything vs HIL-SERL | exp00 s0: 100/96, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/89, int01 s1: 100/93, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 56/100, nov01 s1: 96/100 |
| AQI (asks + discard) vs HIL-SERL | exp00 s0: 100/96, exp01 s0: 100/100, exp01 s1: 67/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 85/89, int01 s1: 96/93, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 100/100, nov01 s1: 100/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 2 diverged (NaN).

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| asks 15 % (`asks-15`) | 12 | 12 | 0 | 9 575 | 7 646–11 856 | 9 795 | expert 9 237 (4/4), intermediate 10 448 (4/4), novice 10 250 (4/4) |
| discard lowest 40 % (`beh-discard`) | 12 | 12 | 1 | 7 614 | 5 045–9 336 | 7 477 | expert 6 916 (4/4), intermediate 6 850 (4/4), novice 8 362 (4/4) |
| AQI (asks + discard) (`aqi-15`) | 12 | 12 | 0 | 8 772 | 7 535–10 893 | 8 855 | expert 8 576 (4/4), intermediate 8 772 (4/4), novice 8 824 (4/4) |
| perfect filter (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |
| random requests (`random-15`) | 11 | 11 | 0 | 11 118 | 8 780–13 918 | 11 073 | expert 9 787 (4/4), intermediate 11 910 (4/4), novice 11 118 (3/3) |
| HIL-SERL (`hilserl`) | 11 | 11 | 0 | 10 409 | 7 288–20 040 | 10 961 | expert 8 089 (3/3), intermediate 9 976 (4/4), novice 11 424 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| asks 15 % vs ensemble, keep everything | 12 | 1 / 9 / 2 | 0 / 0 | −2 320 | 0.021 | 0.004 | −2 047, p 0.039 (dropped int00 s1: −5 313) | consistent: holds pair by pair and without the most extreme pair |
| discard lowest 40 % vs ensemble, keep everything | 12 | 3 / 3 / 6 | 0 / 0 | −2 | 1.000 | 0.844 | +235, p 1.000 (dropped nov01 s0: −2 605) | not distinguishable |
| AQI (asks + discard) vs ensemble, keep everything | 12 | 1 / 6 / 5 | 0 / 0 | −1 380 | 0.125 | 0.047 | −1 056, p 0.219 (dropped nov01 s0: −4 946) | suggestive, not significant |
| perfect filter vs ensemble, keep everything | 12 | 5 / 2 / 5 | 0 / 0 | +484 | 0.453 | 0.469 | +843, p 0.219 (dropped int00 s1: −3 458) | not distinguishable |
| asks 15 % vs random requests | 11 | 7 / 0 / 4 | 0 / 0 | +1 447 | 0.016 | 0.016 | +1 107, p 0.031 (dropped nov01 s1: +4 847) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, keep everything vs HIL-SERL | 11 | 8 / 1 / 2 | 0 / 0 | +3 465 | 0.039 | 0.008 | +2 409, p 0.070 (dropped int00 s1: +14 027) | consistent: holds pair by pair and without the most extreme pair |
| AQI (asks + discard) vs HIL-SERL | 11 | 6 / 1 / 4 | 0 / 0 | +2 154 | 0.125 | 0.078 | +1 279, p 0.219 (dropped int00 s1: +10 912) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `000499999` (6 000–14 453) | converged at 9 259 (mini-eval) | 9 259 | 9 260 | 47 % | 153 | 2 538 | 153 takeovers logged; 35 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02999999` (6 000–12 471) | converged at 7 254 (mini-eval) | 7 254 | 7 255 | 37 % | 99 | 2 972 | 99 takeovers logged; 41 % careless |
| `keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `00186999` (6 000–12 022) | converged at 6 897 (mini-eval) | 6 897 | 6 898 | 42 % | 107 | 4 894 | 107 takeovers logged; 25 % careless |
| `keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 297) | converged at 5 489 (mini-eval) | 5 489 | 5 490 | 46 % | 92 | 3 353 | 92 takeovers logged; 34 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 89 % | `00109998` (6 000–12 211) | converged at 7 144 (mini-eval) | 7 144 | 7 145 | 44 % | 72 | 5 140 | 72 takeovers logged; 50 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0060999` (6 000–11 073) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 40 % | 55 | 4 010 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 55 takeovers logged; 42 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 600) | converged at 7 450 (mini-eval) | 7 450 | 7 451 | 43 % | 76 | 3 441 | 76 takeovers logged; 37 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00048999` (6 000–12 340) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 23 % | 47 | 2 421 | 47 takeovers logged; 17 % careless |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `000799999` (6 000–14 590) | converged at 9 381 (mini-eval) | 9 381 | 9 382 | 40 % | 82 | 5 369 | 82 takeovers logged; 13 % careless |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `020147999` (6 000–14 661) | converged at 9 533 (mini-eval) | 9 533 | 9 534 | 50 % | 91 | 3 424 | 91 takeovers logged; 52 % careless |
| `keepall_nov01_s0` | novice | 0 | 56 % | 100 % | `000069` (6 000–10 996) | converged at 5 947 (mini-eval) | 5 947 | 5 948 | 48 % | 54 | 3 944 | best window and last checkpoint differ by 44 pp; 54 takeovers logged; 35 % careless |
| `keepall_nov01_s1` | novice | 1 | 96 % | 100 % | `011019899` (6 000–13 283) | converged at 8 219 (mini-eval) | 8 219 | 8 220 | 45 % | 78 | 6 205 | 78 takeovers logged; 40 % careless |
| `asks-15_exp00_s0` | expert | 0 | 89 % | 100 % | `00012969` (6 000–12 423) | converged at 7 646 (mini-eval) | 7 646 | 7 647 | 27 % | 118 | 5 606 | 118 takeovers logged; 86 % requested; 37 % careless |
| `asks-15_exp00_s1` | expert | 1 | 100 % | 100 % | `001109999` (6 000–14 683) | converged at 9 600 (mini-eval) | 9 600 | 9 601 | 30 % | 180 | 7 574 | 180 takeovers logged; 83 % requested; 44 % careless |
| `asks-15_exp01_s0` | expert | 0 | 100 % | 100 % | `002139999` (6 000–14 408) | converged at 9 581 (mini-eval) | 9 581 | 9 582 | 25 % | 153 | 5 286 | 153 takeovers logged; 84 % requested; 35 % careless |
| `asks-15_exp01_s1` | expert | 1 | 100 % | 100 % | `000119999` (6 000–13 994) | converged at 8 893 (mini-eval) | 8 893 | 8 894 | 33 % | 175 | 6 876 | 175 takeovers logged; 78 % requested; 37 % careless |
| `asks-15_int00_s0` | intermediate | 0 | 63 % | 78 % | `000005287` (6 000–14 561) | converged at 9 569 (mini-eval) | 9 569 | 9 570 | 20 % | 96 | 7 546 | 96 takeovers logged; 57 % requested; 44 % careless |
| `asks-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `0000199989` (6 000–16 480) | converged at 11 326 (mini-eval) | 11 326 | 11 327 | 27 % | 156 | 2 140 | 156 takeovers logged; 51 % requested; 38 % careless |
| `asks-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `00001999` (6 000–12 880) | converged at 7 837 (mini-eval) | 7 837 | 7 838 | 24 % | 78 | 5 819 | 78 takeovers logged; 59 % requested; 36 % careless |
| `asks-15_int01_s1` | intermediate | 1 | 100 % | 100 % | `00410799999` (6 000–17 141) | converged at 11 856 (mini-eval) | 11 856 | 11 857 | 22 % | 146 | 7 842 | 146 takeovers logged; 47 % requested; 33 % careless |
| `asks-15_nov00_s0` | novice | 0 | 100 % | 100 % | `0000188999` (6 000–16 222) | converged at 11 098 (mini-eval) | 11 098 | 11 099 | 25 % | 112 | 7 055 | 112 takeovers logged; 45 % requested; 18 % careless |
| `asks-15_nov00_s1` | novice | 1 | 100 % | 100 % | `0000084999` (6 000–16 797) | converged at 11 656 (mini-eval) | 11 656 | 11 657 | 23 % | 122 | 7 635 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 122 takeovers logged; 46 % requested; 61 % careless |
| `asks-15_nov01_s0` | novice | 0 | 100 % | 100 % | `003287999` (6 000–14 470) | converged at 9 403 (mini-eval) | 9 403 | 9 404 | 23 % | 86 | 2 977 | 86 takeovers logged; 49 % requested; 29 % careless |
| `asks-15_nov01_s1` | novice | 1 | 93 % | 89 % | `000308988` (6 000–14 113) | converged at 9 071 (mini-eval) | 9 071 | 9 072 | 24 % | 75 | 4 972 | 75 takeovers logged; 43 % requested; 41 % careless |
| `beh-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `00004999` (6 000–12 154) | converged at 7 139 (mini-eval) | 7 139 | 7 140 | 44 % | 118 | 5 096 | 118 takeovers logged; 37 % careless; 28 dropped (68 % of them careless); by score_filter 28 |
| `beh-discard_exp00_s1` | expert | 1 | 96 % | 100 % | `019989` (6 000–10 145) | converged at 5 045 (mini-eval) | 5 045 | 5 046 | 51 % | 87 | 2 358 | 87 takeovers logged; 46 % careless; 23 dropped (57 % of them careless); by score_filter 23 |
| `beh-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `208999999` (6 000–14 404) | converged at 9 150 (mini-eval) | 9 150 | 9 151 | 44 % | 155 | 1 813 | 155 takeovers logged; 36 % careless; 47 dropped (43 % of them careless); by score_filter 47 |
| `beh-discard_exp01_s1` | expert | 1 | 100 % | 100 % | `0008999` (6 000–11 736) | converged at 6 693 (mini-eval) | 6 693 | 6 694 | 49 % | 126 | 4 662 | 126 takeovers logged; 40 % careless; 40 dropped (65 % of them careless); by score_filter 40 |
| `beh-discard_int00_s0` | intermediate | 0 | 67 % | 100 % | `0000099` (6 000–11 233) | converged at 6 231 (mini-eval) | 6 231 | 6 232 | 48 % | 68 | 4 216 | best window and last checkpoint differ by 33 pp; 68 takeovers logged; 51 % careless; 23 dropped (65 % of them careless); by score_filter 23 |
| `beh-discard_int00_s1` | intermediate | 1 | 93 % | 100 % | `0005889` (6 000–11 342) | converged at 6 293 (mini-eval) | 6 293 | 6 294 | 42 % | 66 | 4 291 | 66 takeovers logged; 41 % careless; 25 dropped (68 % of them careless); by score_filter 25 |
| `beh-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `00039999` (6 000–12 476) | converged at 7 406 (mini-eval) | 7 406 | 7 407 | 38 % | 67 | 5 381 | 67 takeovers logged; 42 % careless; 18 dropped (72 % of them careless); by score_filter 18 |
| `beh-discard_int01_s1` | intermediate | 1 | 100 % | 100 % | `01019999` (6 000–13 000) | converged at 7 823 (mini-eval) | 7 823 | 7 824 | 39 % | 78 | 3 751 | 78 takeovers logged; 23 % careless; 33 dropped (27 % of them careless); by score_filter 33 |
| `beh-discard_nov00_s0` | novice | 0 | 89 % | 100 % | `000458699` (6 000–13 012) | converged at 7 884 (mini-eval) | 7 884 | 7 885 | 47 % | 75 | 3 872 | 75 takeovers logged; 15 % careless; 24 dropped (29 % of them careless); by score_filter 24 |
| `beh-discard_nov00_s1` | novice | 1 | 93 % | 100 % | `000477799` (6 000–14 450) | converged at 9 336 (mini-eval) | 9 336 | 9 337 | 48 % | 91 | 5 321 | 91 takeovers logged; 52 % careless; 39 dropped (59 % of them careless); by score_filter 39 |
| `beh-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `000422999` (6 000–13 700) | converged at 8 552 (mini-eval) | 8 552 | 8 553 | 46 % | 75 | 4 407 | 75 takeovers logged; 29 % careless; 23 dropped (43 % of them careless); by score_filter 23 |
| `beh-discard_nov01_s1` | novice | 1 | 96 % | 100 % | `011787989` (6 000–13 320) | converged at 8 171 (mini-eval) | 8 171 | 8 172 | 51 % | 83 | 4 157 | 83 takeovers logged; 43 % careless; 24 dropped (46 % of them careless); by score_filter 24 |
| `aqi-15_exp00_s0` | expert | 0 | 100 % | 100 % | `0000060999` (6 000–15 233) | converged at 10 203 (mini-eval) | 10 203 | 10 204 | 26 % | 152 | 8 181 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 152 takeovers logged; 88 % requested; 36 % careless; 43 dropped (37 % of them careless); by score_filter 43 |
| `aqi-15_exp00_s1` | expert | 1 | 100 % | 100 % | `001199999` (6 000–14 520) | converged at 9 389 (mini-eval) | 9 389 | 9 390 | 30 % | 167 | 2 734 | 167 takeovers logged; 92 % requested; 42 % careless; 60 dropped (45 % of them careless); by score_filter 60 |
| `aqi-15_exp01_s0` | expert | 0 | 100 % | 100 % | `00000999` (6 000–12 547) | converged at 7 762 (mini-eval) | 7 762 | 7 763 | 28 % | 120 | 5 741 | 120 takeovers logged; 92 % requested; 30 % careless; 39 dropped (28 % of them careless); by score_filter 39 |
| `aqi-15_exp01_s1` | expert | 1 | 67 % | 100 % | `00313099` (6 000–12 542) | converged at 7 535 (mini-eval) | 7 535 | 7 536 | 29 % | 137 | 5 480 | best window and last checkpoint differ by 33 pp; 137 takeovers logged; 88 % requested; 40 % careless; 42 dropped (60 % of them careless); by score_filter 42 |
| `aqi-15_int00_s0` | intermediate | 0 | 100 % | 100 % | `000007999` (6 000–13 116) | converged at 8 034 (mini-eval) | 8 034 | 8 035 | 28 % | 106 | 6 029 | 106 takeovers logged; 58 % requested; 40 % careless; 27 dropped (37 % of them careless); by score_filter 27 |
| `aqi-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `000069999` (6 000–14 146) | converged at 9 128 (mini-eval) | 9 128 | 9 129 | 26 % | 114 | 7 125 | 114 takeovers logged; 60 % requested; 37 % careless; 37 dropped (41 % of them careless); by score_filter 37 |
| `aqi-15_int01_s0` | intermediate | 0 | 85 % | 100 % | `000100689` (6 000–13 429) | converged at 8 471 (mini-eval) | 8 471 | 8 472 | 22 % | 85 | 6 413 | 85 takeovers logged; 58 % requested; 36 % careless; 24 dropped (42 % of them careless); by score_filter 24 |
| `aqi-15_int01_s1` | intermediate | 1 | 96 % | 100 % | `000008989` (6 000–13 887) | converged at 9 072 (mini-eval) | 9 072 | 9 073 | 26 % | 111 | 6 914 | 111 takeovers logged; 62 % requested; 32 % careless; 40 dropped (38 % of them careless); by score_filter 40 |
| `aqi-15_nov00_s0` | novice | 0 | 100 % | 100 % | `000136999` (6 000–14 475) | converged at 9 426 (mini-eval) | 9 426 | 9 427 | 25 % | 93 | 7 416 | 93 takeovers logged; 56 % requested; 15 % careless; 28 dropped (29 % of them careless); by score_filter 28 |
| `aqi-15_nov00_s1` | novice | 1 | 100 % | 100 % | `000109999` (6 000–13 283) | converged at 8 221 (mini-eval) | 8 221 | 8 222 | 27 % | 82 | 4 209 | 82 takeovers logged; 50 % requested; 51 % careless; 31 dropped (52 % of them careless); by score_filter 31 |
| `aqi-15_nov01_s0` | novice | 0 | 100 % | 100 % | `0100989999` (6 000–16 027) | converged at 10 893 (mini-eval) | 10 893 | 10 894 | 25 % | 107 | 6 888 | 107 takeovers logged; 44 % requested; 36 % careless; 37 dropped (38 % of them careless); by score_filter 37 |
| `aqi-15_nov01_s1` | novice | 1 | 100 % | 100 % | `000007999` (6 000–13 134) | converged at 8 124 (mini-eval) | 8 124 | 8 125 | 28 % | 90 | 6 080 | 90 takeovers logged; 47 % requested; 46 % careless; 30 dropped (57 % of them careless); by score_filter 30 |
| `perfect-filter_exp00_s0` | expert | 0 | 78 % | 100 % | `046489` (6 000–11 000) | converged at 6 011 (mini-eval) | 6 011 | 6 012 | 57 % | 107 | 3 954 | 107 takeovers logged; 41 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `0109999` (6 000–11 077) | converged at 5 948 (mini-eval) | 5 948 | 5 949 | 48 % | 95 | 3 949 | 95 takeovers logged; 43 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `02469999` (6 000–12 264) | converged at 7 044 (mini-eval) | 7 044 | 7 045 | 35 % | 108 | 2 800 | 108 takeovers logged; 25 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 229) | converged at 5 166 (mini-eval) | 5 166 | 5 167 | 46 % | 88 | 3 132 | 88 takeovers logged; 31 % careless; 19 dropped (100 % of them careless); by oracle_filter 19 |
| `perfect-filter_int00_s0` | intermediate | 0 | 93 % | 89 % | `000008898` (6 000–13 170) | converged at 8 102 (mini-eval) | 8 102 | 8 103 | 40 % | 87 | 6 103 | 87 takeovers logged; 43 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_int00_s1` | intermediate | 1 | 100 % | 100 % | `007889999` (6 000–14 586) | converged at 9 471 (mini-eval) | 9 471 | 9 472 | 28 % | 69 | 5 436 | 69 takeovers logged; 39 % careless; 27 dropped (100 % of them careless); by oracle_filter 27 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `0030999` (6 000–11 395) | converged at 6 585 (mini-eval) | 6 585 | 6 586 | 40 % | 62 | 4 542 | 62 takeovers logged; 39 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (6 000–12 027) | converged at 6 963 (mini-eval) | 6 963 | 6 964 | 29 % | 53 | 4 961 | 53 takeovers logged; 17 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_nov00_s0` | novice | 0 | 100 % | 100 % | `0015999` (6 000–11 492) | converged at 6 660 (mini-eval) | 6 660 | 6 661 | 45 % | 58 | 4 589 | 58 takeovers logged; 19 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 67 % | 89 % | `00004198` (6 000–12 760) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 60 % | 86 | 3 757 | 86 takeovers logged; 53 % careless; 39 dropped (100 % of them careless); by oracle_filter 39 |
| `perfect-filter_nov01_s0` | novice | 0 | 100 % | 100 % | `01189999` (6 000–12 115) | converged at 7 299 (mini-eval) | 7 299 | 7 300 | 52 % | 75 | 2 968 | 75 takeovers logged; 29 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_nov01_s1` | novice | 1 | 74 % | 100 % | `0001299` (6 000–11 687) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 59 % | 73 | 4 638 | 73 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `random-15_exp00_s0` | expert | 0 | 100 % | 100 % | `0000199999` (6 000–16 679) | converged at 11 434 (mini-eval) | 11 434 | 11 435 | 28 % | 260 | 7 407 | 260 takeovers logged; 91 % requested; 22 % careless |
| `random-15_exp00_s1` | expert | 1 | 100 % | 100 % | `000000999` (6 000–13 852) | converged at 8 780 (mini-eval) | 8 780 | 8 781 | 27 % | 192 | 6 759 | 192 takeovers logged; 89 % requested; 45 % careless |
| `random-15_exp01_s0` | expert | 0 | 100 % | 100 % | `010009999` (6 000–14 426) | converged at 9 374 (mini-eval) | 9 374 | 9 375 | 29 % | 201 | 7 348 | 201 takeovers logged; 95 % requested; 38 % careless |
| `random-15_exp01_s1` | expert | 1 | 100 % | 100 % | `0000007999` (6 000–15 336) | converged at 10 200 (mini-eval) | 10 200 | 10 201 | 27 % | 219 | 8 199 | 219 takeovers logged; 92 % requested; 42 % careless |
| `random-15_int00_s0` | intermediate | 0 | 70 % | 100 % | `00001111199` (6 000–17 380) | converged at 12 277 (mini-eval) | 12 277 | 12 278 | 22 % | 183 | 10 273 | 183 takeovers logged; 65 % requested; 40 % careless |
| `random-15_int00_s1` | intermediate | 1 | 100 % | 100 % | `00000004999` (6 000–17 496) | converged at 12 421 (mini-eval) | 12 421 | 12 422 | 24 % | 211 | 10 374 | 211 takeovers logged; 56 % requested; 42 % careless |
| `random-15_int01_s0` | intermediate | 0 | 100 % | 100 % | `0000003999` (6 000–15 570) | converged at 10 462 (mini-eval) | 10 462 | 10 463 | 22 % | 170 | 8 455 | 170 takeovers logged; 62 % requested; 29 % careless |
| `random-15_int01_s1` | intermediate | 1 | 100 % | 100 % | `0000699999` (6 000–16 775) | converged at 11 542 (mini-eval) | 11 542 | 11 543 | 22 % | 195 | 7 535 | 195 takeovers logged; 67 % requested; 34 % careless |
| `random-15_nov00_s0` | novice | 0 | 96 % | 100 % | `0000433899` (6 000–15 250) | converged at 10 274 (mini-eval) | 10 274 | 10 275 | 27 % | 150 | 6 184 | 150 takeovers logged; 53 % requested; 29 % careless |
| `random-15_nov00_s1` | novice | 1 | 0 % | 0 % | `00000000000000` (6 000–34 888) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 768 | 24 % | 437 | – | never solved a ruler pose; no success without help in training; 437 takeovers logged; 45 % requested; 38 % careless |
| `random-15_nov01_s0` | novice | 0 | 100 % | 100 % | `0000046999` (6 000–16 219) | converged at 11 118 (mini-eval) | 11 118 | 11 119 | 26 % | 147 | 9 117 | 147 takeovers logged; 50 % requested; 35 % careless |
| `random-15_nov01_s1` | novice | 1 | 96 % | 100 % | `000000128989` (6 000–19 012) | converged at 13 918 (mini-eval) | 13 918 | 13 919 | 28 % | 185 | 11 919 | 185 takeovers logged; 47 % requested; 36 % careless |
| `hilserl_exp00_s0` | expert | 0 | 96 % | 89 % | `02044998` (2 000–8 151) | converged at 8 089 (mini-eval) | 8 089 | 8 090 | 43 % | 123 | 6 061 |  |
| `hilserl_exp00_s1` | expert | 1 | 0 % | 0 % | `0000000000000000` (2 000–29 977) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 875 | 4 % | 70 | – | never solved a ruler pose; no success without help in training |
| `hilserl_exp01_s0` | expert | 0 | 100 % | 100 % | `00279999` (1 000–7 410) | converged at 7 288 (mini-eval) | 7 288 | 7 289 | 52 % | 139 | 1 736 |  |
| `hilserl_exp01_s1` | expert | 1 | 100 % | 100 % | `006099999` (2 000–10 596) | converged at 10 409 (mini-eval) | 10 409 | 10 410 | 34 % | 128 | 6 381 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int00_s0` | intermediate | 0 | 100 % | 100 % | `020999999` (2 000–9 197) | converged at 9 081 (mini-eval) | 9 081 | 9 082 | 37 % | 77 | 4 852 |  |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `00000000006999` (2 000–19 918) | converged at 20 040 (mini-eval) | 20 040 | 20 041 | 41 % | 224 | 7 484 |  |
| `hilserl_int01_s0` | intermediate | 0 | 89 % | 100 % | `000019699` (2 000–9 347) | converged at 9 412 (mini-eval) | 9 412 | 9 413 | 41 % | 92 | 7 285 |  |
| `hilserl_int01_s1` | intermediate | 1 | 93 % | 100 % | `000069799` (2 000–10 676) | converged at 10 540 (mini-eval) | 10 540 | 10 541 | 44 % | 110 | 6 530 |  |
| `hilserl_nov00_s0` | novice | 0 | 100 % | 100 % | `000039999` (2 000–9 851) | converged at 9 864 (mini-eval) | 9 864 | 9 865 | 49 % | 101 | 3 563 |  |
| `hilserl_nov00_s1` | novice | 1 | 100 % | 100 % | `0065598999` (2 000–11 827) | converged at 11 683 (mini-eval) | 11 683 | 11 684 | 43 % | 108 | 7 631 |  |
| `hilserl_nov01_s0` | novice | 0 | 100 % | 78 % | `0004989997` (2 000–11 168) | converged at 11 164 (mini-eval) | 11 164 | 11 165 | 47 % | 98 | 7 082 |  |
| `hilserl_nov01_s1` | novice | 1 | 100 % | 100 % | `0000002999` (2 000–12 821) | converged at 12 997 (mini-eval) | 12 997 | 12 998 | 47 % | 117 | 10 908 |  |

<!-- RUNS:FS END -->

<!-- RUNS:CH START -->
### Every run: Careful-operator control, harder campaign (3 demonstrations)

*36 runs, 36 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Careful-operator control, harder campaign](../thesis/figures/curves/CH.png)

*Careful-operator control, harder campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 7 (range 5–11) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 91 % | 67 %–100 % | 96 % | 9 % | 45 % | 3 590 |
| careful operator, keep everything (`keepall-careful`) | 12 | 96 % | 74 %–100 % | 100 % | 6 % | 41 % | 3 401 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 92 % | 70 %–100 % | 94 % | 4 % | 44 % | 4 169 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 5 / 3 / 4 | +4.9 pp | 0.727 | 0.320 | +2.4 pp (dropped exp00 s0: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 5 / 4 / 3 | +3.7 pp | 1.000 | 0.453 | +1.3 pp (dropped int00 s0: +29.6 pp) | driven by one pair: without it the difference shrinks or reverses |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 5 / 2 | +1.2 pp | 1.000 | 0.826 | -1.7 pp (dropped exp00 s0: +33.3 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 7 / 5 / 0 | +470 | 0.774 |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 8 / 4 / 0 | +788 | 0.388 |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 7 / 0 | −317 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything vs careless operator, keep everything | exp00 s0: 100/67, exp00 s1: 96/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 93/100, int01 s1: 100/100, nov00 s0: 100/74, nov00 s1: 74/96, nov01 s0: 100/100, nov01 s1: 89/100 |
| careful operator, keep everything vs careless operator, perfect filter | exp00 s0: 100/100, exp00 s1: 96/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/70, int00 s1: 100/78, int01 s0: 93/100, int01 s1: 100/89, nov00 s0: 100/96, nov00 s1: 74/96, nov01 s0: 100/85, nov01 s1: 89/93 |
| careless operator, perfect filter vs careless operator, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 70/100, int00 s1: 78/100, int01 s0: 100/100, int01 s1: 89/100, nov00 s0: 96/74, nov00 s1: 96/96, nov01 s0: 85/100, nov01 s1: 93/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 5 | 6 720 | 5 061–12 666 | 7 268 | expert 5 160 (4/4), intermediate 8 560 (4/4), novice 6 773 (4/4) |
| careful operator, keep everything (`keepall-careful`) | 12 | 12 | 4 | 6 421 | 5 066–9 320 | 6 562 | expert 6 224 (4/4), intermediate 6 180 (4/4), novice 7 466 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 7 244 | 5 076–9 709 | 7 237 | expert 6 648 (4/4), intermediate 8 152 (4/4), novice 7 435 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 5 / 3 / 4 | 0 / 0 | +706 | 0.727 | 0.461 | +261, p 1.000 (dropped nov00 s1: +5 601) | not distinguishable |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 6 / 2 / 4 | 0 / 0 | +675 | 0.289 | 0.250 | +1 097, p 0.125 (dropped nov01 s0: −3 965) | not distinguishable |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 3 / 4 / 5 | 0 / 0 | +30 | 1.000 | 0.812 | −240, p 0.688 (dropped int00 s0: +3 007) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 67 % | 100 % | `000099` (6 000–10 751) | converged at 5 758 (mini-eval) | 5 758 | 5 759 | 47 % | 93 | 3 719 | best window and last checkpoint differ by 33 pp; 93 takeovers logged; 47 % careless |
| `keepall_exp00_s1` | expert | 1 | 85 % | 100 % | `002599` (6 000–10 120) | converged at 5 113 (mini-eval) | 5 113 | 5 114 | 34 % | 59 | 3 077 | 59 takeovers logged; 46 % careless |
| `keepall_exp01_s0` | expert | 0 | 74 % | 67 % | `04776` (6 000–9 996) | converged at 5 061 (mini-eval) | 5 061 | 5 062 | 55 % | 94 | 2 277 | 94 takeovers logged; 29 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `000899` (6 000–10 265) | converged at 5 207 (mini-eval) | 5 207 | 5 208 | 48 % | 87 | 1 770 | 87 takeovers logged; 30 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `073997999` (6 000–14 349) | converged at 9 145 (mini-eval) | 9 145 | 9 146 | 39 % | 90 | 2 954 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 41 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000155999` (6 000–13 110) | converged at 7 975 (mini-eval) | 7 975 | 7 976 | 31 % | 67 | 3 944 | 67 takeovers logged; 40 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `008899999` (6 000–14 788) | converged at 9 572 (mini-eval) | 9 572 | 9 573 | 36 % | 86 | 2 381 | 86 takeovers logged; 36 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00004999` (6 000–12 363) | converged at 7 378 (mini-eval) | 7 378 | 7 379 | 46 % | 80 | 5 312 | 80 takeovers logged; 24 % careless |
| `keepall_nov00_s0` | novice | 0 | 74 % | 89 % | `000758` (6 000–10 760) | converged at 5 790 (mini-eval) | 5 790 | 5 791 | 58 % | 62 | 3 730 | 62 takeovers logged; 18 % careless |
| `keepall_nov00_s1` | novice | 1 | 96 % | 100 % | `00000308899` (6 000–17 722) | converged at 12 666 (mini-eval) | 12 666 | 12 667 | 48 % | 110 | 10 623 | 110 takeovers logged; 58 % careless |
| `keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0155999` (6 000–11 121) | converged at 6 061 (mini-eval) | 6 061 | 6 062 | 46 % | 56 | 4 050 | 56 takeovers logged; 34 % careless |
| `keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `02029999` (6 000–12 643) | converged at 7 485 (mini-eval) | 7 485 | 7 486 | 52 % | 75 | 3 461 | 75 takeovers logged; 41 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `01099999` (6 000–12 470) | converged at 7 219 (mini-eval) | 7 219 | 7 220 | 37 % | 109 | 1 436 | 109 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 96 % | 100 % | `007989` (6 000–10 080) | converged at 5 066 (mini-eval) | 5 066 | 5 067 | 40 % | 79 | 3 029 | 79 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `219999` (6 000–10 394) | converged at 5 248 (mini-eval) | 5 248 | 5 249 | 43 % | 90 | 1 571 | 90 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `01399999` (6 000–12 469) | converged at 7 200 (mini-eval) | 7 200 | 7 201 | 38 % | 107 | 3 141 | 107 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `005999` (6 000–10 723) | converged at 5 645 (mini-eval) | 5 645 | 5 646 | 43 % | 57 | 3 640 | 57 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0105999` (6 000–11 034) | converged at 6 018 (mini-eval) | 6 018 | 6 019 | 30 % | 50 | 3 977 | 50 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 93 % | 100 % | `0102799` (6 000–11 581) | converged at 6 501 (mini-eval) | 6 501 | 6 502 | 37 % | 64 | 4 496 | 64 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `0018999` (6 000–11 461) | converged at 6 341 (mini-eval) | 6 341 | 6 342 | 28 % | 47 | 4 341 | 47 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `008999` (6 000–10 264) | converged at 5 254 (mini-eval) | 5 254 | 5 255 | 49 % | 61 | 3 163 | 61 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 74 % | 100 % | `0003749` (6 000–11 955) | converged at 7 065 (mini-eval) | 7 065 | 7 066 | 42 % | 59 | 5 024 | 59 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `000552999` (6 000–14 336) | converged at 9 320 (mini-eval) | 9 320 | 9 321 | 52 % | 95 | 1 969 | 95 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 89 % | 100 % | `00000789` (6 000–12 950) | converged at 7 866 (mini-eval) | 7 866 | 7 867 | 54 % | 83 | 5 867 | 83 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 100 % | 100 % | `0419999` (6 000–11 280) | converged at 6 210 (mini-eval) | 6 210 | 6 211 | 49 % | 99 | 4 211 | 99 takeovers logged; 44 % careless; 33 dropped (100 % of them careless); by oracle_filter 33 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `04199999` (6 000–12 191) | converged at 7 086 (mini-eval) | 7 086 | 7 087 | 40 % | 105 | 1 894 | 105 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `068999` (6 000–10 209) | converged at 5 076 (mini-eval) | 5 076 | 5 077 | 52 % | 96 | 2 274 | 96 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `00699999` (6 000–12 579) | converged at 7 260 (mini-eval) | 7 260 | 7 261 | 32 % | 89 | 971 | 89 takeovers logged; 31 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_int00_s0` | intermediate | 0 | 70 % | 100 % | `0028199` (6 000–11 187) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 44 % | 63 | 4 127 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 63 takeovers logged; 52 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `perfect-filter_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000399` (6 000–13 397) | converged at 8 333 (mini-eval) | 8 333 | 8 334 | 34 % | 76 | 6 326 | 76 takeovers logged; 37 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `000799999` (6 000–13 156) | converged at 7 971 (mini-eval) | 7 971 | 7 972 | 37 % | 73 | 3 929 | 73 takeovers logged; 38 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s1` | intermediate | 1 | 89 % | 100 % | `001006789` (6 000–13 898) | converged at 8 840 (mini-eval) | 8 840 | 8 841 | 34 % | 79 | 6 822 | 79 takeovers logged; 24 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_nov00_s0` | novice | 0 | 96 % | 100 % | `00129899` (6 000–12 318) | converged at 7 227 (mini-eval) | 7 227 | 7 228 | 46 % | 68 | 5 226 | 68 takeovers logged; 16 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 96 % | 44 % | `000069984` (6 000–14 473) | converged at 9 709 (mini-eval) | 9 709 | 9 710 | 50 % | 98 | 7 577 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 98 takeovers logged; 55 % careless; 45 dropped (100 % of them careless); by oracle_filter 45 |
| `perfect-filter_nov01_s0` | novice | 0 | 85 % | 100 % | `082599` (6 000–10 168) | converged at 5 355 (mini-eval) | 5 355 | 5 356 | 57 % | 59 | 2 216 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_nov01_s1` | novice | 1 | 93 % | 89 % | `00006898` (6 000–12 494) | converged at 7 643 (mini-eval) | 7 643 | 7 644 | 51 % | 78 | 5 537 | 78 takeovers logged; 40 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |

<!-- RUNS:CH END -->

<!-- RUNS:CS START -->
### Every run: Careful-operator control, standard campaign (6 demonstrations)

*36 runs, 36 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful runs never careless, final-study runs careless in 40 % of their takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Careful-operator control, standard campaign](../thesis/figures/curves/CS.png)

*Careful-operator control, standard campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 8 (range 6–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| careful operator, keep everything (`keepall-careful`) | 12 | 98 % | 81 %–100 % | 99 % | 0 % | 40 % | 4 015 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 2 / 1 / 9 | +1.5 pp | 1.000 | 0.750 | -0.7 pp (dropped nov01 s0: +25.9 pp) | no difference: under 3 pp on average |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 4 / 2 / 6 | +4.9 pp | 0.688 | 0.312 | +2.4 pp (dropped nov00 s1: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 1 / 4 / 7 | -3.4 pp | 0.375 | 0.625 | -7.7 pp (dropped nov01 s0: +44.4 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 3 / 9 / 0 | −144 | 0.146 |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 7 / 5 / 0 | +115 | 0.774 |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 7 / 0 | −259 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything vs careless operator, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 89/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/100, nov01 s0: 81/56, nov01 s1: 100/96 |
| careful operator, keep everything vs careless operator, perfect filter | exp00 s0: 100/78, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 89/100, int00 s0: 100/93, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/67, nov01 s0: 81/100, nov01 s1: 100/74 |
| careless operator, perfect filter vs careless operator, keep everything | exp00 s0: 78/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 93/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 100/100, nov00 s1: 67/100, nov01 s0: 100/56, nov01 s1: 74/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| careful operator, keep everything (`keepall-careful`) | 12 | 12 | 4 | 7 354 | 5 004–10 456 | 7 379 | expert 5 618 (4/4), intermediate 6 910 (4/4), novice 9 084 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything vs careless operator, keep everything | 12 | 5 / 3 / 4 | 0 / 0 | +96 | 0.727 | 0.844 | +308, p 0.453 (dropped nov01 s1: −2 237) | not distinguishable |
| careful operator, keep everything vs careless operator, perfect filter | 12 | 3 / 5 / 4 | 0 / 0 | −388 | 0.727 | 0.641 | −77, p 1.000 (dropped nov01 s1: −3 805) | not distinguishable |
| careless operator, perfect filter vs careless operator, keep everything | 12 | 5 / 2 / 5 | 0 / 0 | +484 | 0.453 | 0.469 | +843, p 0.219 (dropped int00 s1: −3 458) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `000499999` (6 000–14 453) | converged at 9 259 (mini-eval) | 9 259 | 9 260 | 47 % | 153 | 2 538 | 153 takeovers logged; 35 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02999999` (6 000–12 471) | converged at 7 254 (mini-eval) | 7 254 | 7 255 | 37 % | 99 | 2 972 | 99 takeovers logged; 41 % careless |
| `keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `00186999` (6 000–12 022) | converged at 6 897 (mini-eval) | 6 897 | 6 898 | 42 % | 107 | 4 894 | 107 takeovers logged; 25 % careless |
| `keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 297) | converged at 5 489 (mini-eval) | 5 489 | 5 490 | 46 % | 92 | 3 353 | 92 takeovers logged; 34 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 89 % | `00109998` (6 000–12 211) | converged at 7 144 (mini-eval) | 7 144 | 7 145 | 44 % | 72 | 5 140 | 72 takeovers logged; 50 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0060999` (6 000–11 073) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 40 % | 55 | 4 010 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 55 takeovers logged; 42 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 600) | converged at 7 450 (mini-eval) | 7 450 | 7 451 | 43 % | 76 | 3 441 | 76 takeovers logged; 37 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00048999` (6 000–12 340) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 23 % | 47 | 2 421 | 47 takeovers logged; 17 % careless |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `000799999` (6 000–14 590) | converged at 9 381 (mini-eval) | 9 381 | 9 382 | 40 % | 82 | 5 369 | 82 takeovers logged; 13 % careless |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `020147999` (6 000–14 661) | converged at 9 533 (mini-eval) | 9 533 | 9 534 | 50 % | 91 | 3 424 | 91 takeovers logged; 52 % careless |
| `keepall_nov01_s0` | novice | 0 | 56 % | 100 % | `000069` (6 000–10 996) | converged at 5 947 (mini-eval) | 5 947 | 5 948 | 48 % | 54 | 3 944 | best window and last checkpoint differ by 44 pp; 54 takeovers logged; 35 % careless |
| `keepall_nov01_s1` | novice | 1 | 96 % | 100 % | `011019899` (6 000–13 283) | converged at 8 219 (mini-eval) | 8 219 | 8 220 | 45 % | 78 | 6 205 | 78 takeovers logged; 40 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `02959999` (6 000–12 139) | converged at 7 104 (mini-eval) | 7 104 | 7 105 | 48 % | 132 | 1 545 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 132 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `026999` (6 000–10 452) | converged at 5 344 (mini-eval) | 5 344 | 5 345 | 32 % | 74 | 3 340 | 74 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `027999` (6 000–10 120) | converged at 5 004 (mini-eval) | 5 004 | 5 005 | 40 % | 81 | 1 889 | 81 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 89 % | 100 % | `000789` (6 000–11 000) | converged at 5 892 (mini-eval) | 5 892 | 5 893 | 37 % | 94 | 3 887 | 94 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000999` (6 000–12 670) | converged at 7 603 (mini-eval) | 7 603 | 7 604 | 42 % | 90 | 5 601 | 90 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0003999` (6 000–11 314) | converged at 6 217 (mini-eval) | 6 217 | 6 218 | 42 % | 68 | 4 216 | 68 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `000899999` (6 000–14 650) | converged at 9 352 (mini-eval) | 9 352 | 9 353 | 35 % | 84 | 5 314 | 84 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000999` (6 000–10 728) | converged at 5 686 (mini-eval) | 5 686 | 5 687 | 37 % | 57 | 3 676 | 57 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00036999` (6 000–12 850) | converged at 7 719 (mini-eval) | 7 719 | 7 720 | 40 % | 70 | 3 677 | 70 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `0000088999` (6 000–15 505) | converged at 10 433 (mini-eval) | 10 433 | 10 434 | 36 % | 85 | 4 143 | 85 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 81 % | 89 % | `00000688` (6 000–12 812) | converged at 7 735 (mini-eval) | 7 735 | 7 736 | 53 % | 84 | 5 725 | 84 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `0000539999` (6 000–15 666) | converged at 10 456 (mini-eval) | 10 456 | 10 457 | 37 % | 75 | 6 434 | 75 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 78 % | 100 % | `046489` (6 000–11 000) | converged at 6 011 (mini-eval) | 6 011 | 6 012 | 57 % | 107 | 3 954 | 107 takeovers logged; 41 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `0109999` (6 000–11 077) | converged at 5 948 (mini-eval) | 5 948 | 5 949 | 48 % | 95 | 3 949 | 95 takeovers logged; 43 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `02469999` (6 000–12 264) | converged at 7 044 (mini-eval) | 7 044 | 7 045 | 35 % | 108 | 2 800 | 108 takeovers logged; 25 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 229) | converged at 5 166 (mini-eval) | 5 166 | 5 167 | 46 % | 88 | 3 132 | 88 takeovers logged; 31 % careless; 19 dropped (100 % of them careless); by oracle_filter 19 |
| `perfect-filter_int00_s0` | intermediate | 0 | 93 % | 89 % | `000008898` (6 000–13 170) | converged at 8 102 (mini-eval) | 8 102 | 8 103 | 40 % | 87 | 6 103 | 87 takeovers logged; 43 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_int00_s1` | intermediate | 1 | 100 % | 100 % | `007889999` (6 000–14 586) | converged at 9 471 (mini-eval) | 9 471 | 9 472 | 28 % | 69 | 5 436 | 69 takeovers logged; 39 % careless; 27 dropped (100 % of them careless); by oracle_filter 27 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `0030999` (6 000–11 395) | converged at 6 585 (mini-eval) | 6 585 | 6 586 | 40 % | 62 | 4 542 | 62 takeovers logged; 39 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (6 000–12 027) | converged at 6 963 (mini-eval) | 6 963 | 6 964 | 29 % | 53 | 4 961 | 53 takeovers logged; 17 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_nov00_s0` | novice | 0 | 100 % | 100 % | `0015999` (6 000–11 492) | converged at 6 660 (mini-eval) | 6 660 | 6 661 | 45 % | 58 | 4 589 | 58 takeovers logged; 19 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 67 % | 89 % | `00004198` (6 000–12 760) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 60 % | 86 | 3 757 | 86 takeovers logged; 53 % careless; 39 dropped (100 % of them careless); by oracle_filter 39 |
| `perfect-filter_nov01_s0` | novice | 0 | 100 % | 100 % | `01189999` (6 000–12 115) | converged at 7 299 (mini-eval) | 7 299 | 7 300 | 52 % | 75 | 2 968 | 75 takeovers logged; 29 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_nov01_s1` | novice | 1 | 74 % | 100 % | `0001299` (6 000–11 687) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 59 % | 73 | 4 638 | 73 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |

<!-- RUNS:CS END -->

<!-- RUNS:TH START -->
### Every run: Careful operator, harder campaign: rerun (phase 0) next to the first run and the final study

*48 runs, 48 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful = never careless, final study = careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Careful-operator control and its rerun, harder campaign](../thesis/figures/curves/TH.png)

*Careful-operator control and its rerun, harder campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, keepall-careful-1, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 7 (range 5–11) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 91 % | 67 %–100 % | 96 % | 9 % | 45 % | 3 590 |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 91 % | 33 %–100 % | 100 % | 7 % | 39 % | 2 920 |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 96 % | 74 %–100 % | 100 % | 6 % | 41 % | 3 401 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 92 % | 70 %–100 % | 94 % | 4 % | 44 % | 4 169 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 6 / 4 / 2 | +0.0 pp | 0.754 | 0.682 | +6.1 pp (dropped int00 s0: -66.7 pp) | no difference: under 3 pp on average |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 4 / 4 / 4 | -4.9 pp | 1.000 | 0.750 | +0.7 pp (dropped int00 s0: -66.7 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 3 / 3 / 6 | -1.2 pp | 1.000 | 1.000 | +2.0 pp (dropped int00 s0: -37.0 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 7 / 5 / 0 | +570 | 0.774 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 7 / 5 / 0 | +99 | 0.774 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 7 / 5 / 0 | +887 | 0.774 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | exp00 s0: 100/67, exp00 s1: 100/85, exp01 s0: 100/74, exp01 s1: 100/96, int00 s0: 33/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 81/100, nov00 s0: 89/74, nov00 s1: 100/96, nov01 s0: 96/100, nov01 s1: 93/100 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | exp00 s0: 100/100, exp00 s1: 100/96, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 33/100, int00 s1: 100/100, int01 s0: 100/93, int01 s1: 81/100, nov00 s0: 89/100, nov00 s1: 100/74, nov01 s0: 96/100, nov01 s1: 93/89 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 33/70, int00 s1: 100/78, int01 s0: 100/100, int01 s1: 81/89, nov00 s0: 89/96, nov00 s1: 100/96, nov01 s0: 96/85, nov01 s1: 93/93 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 5 | 6 720 | 5 061–12 666 | 7 268 | expert 5 160 (4/4), intermediate 8 560 (4/4), novice 6 773 (4/4) |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 12 | 4 | 6 846 | 5 005–8 398 | 6 557 | expert 5 038 (4/4), intermediate 6 720 (4/4), novice 7 678 (4/4) |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 12 | 4 | 6 421 | 5 066–9 320 | 6 562 | expert 6 224 (4/4), intermediate 6 180 (4/4), novice 7 466 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 7 244 | 5 076–9 709 | 7 237 | expert 6 648 (4/4), intermediate 8 152 (4/4), novice 7 435 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 3 / 2 / 7 | 0 / 0 | +711 | 1.000 | 0.312 | +271, p 1.000 (dropped nov00 s1: +5 551) | not distinguishable |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 3 / 3 / 6 | 0 / 0 | +5 | 1.000 | 0.844 | −196, p 1.000 (dropped exp00 s0: +2 214) | not distinguishable |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 6 / 2 / 4 | 0 / 0 | +681 | 0.289 | 0.547 | +1 005, p 0.125 (dropped nov01 s0: −2 887) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 67 % | 100 % | `000099` (6 000–10 751) | converged at 5 758 (mini-eval) | 5 758 | 5 759 | 47 % | 93 | 3 719 | best window and last checkpoint differ by 33 pp; 93 takeovers logged; 47 % careless |
| `keepall_exp00_s1` | expert | 1 | 85 % | 100 % | `002599` (6 000–10 120) | converged at 5 113 (mini-eval) | 5 113 | 5 114 | 34 % | 59 | 3 077 | 59 takeovers logged; 46 % careless |
| `keepall_exp01_s0` | expert | 0 | 74 % | 67 % | `04776` (6 000–9 996) | converged at 5 061 (mini-eval) | 5 061 | 5 062 | 55 % | 94 | 2 277 | 94 takeovers logged; 29 % careless |
| `keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `000899` (6 000–10 265) | converged at 5 207 (mini-eval) | 5 207 | 5 208 | 48 % | 87 | 1 770 | 87 takeovers logged; 30 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `073997999` (6 000–14 349) | converged at 9 145 (mini-eval) | 9 145 | 9 146 | 39 % | 90 | 2 954 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 41 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000155999` (6 000–13 110) | converged at 7 975 (mini-eval) | 7 975 | 7 976 | 31 % | 67 | 3 944 | 67 takeovers logged; 40 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `008899999` (6 000–14 788) | converged at 9 572 (mini-eval) | 9 572 | 9 573 | 36 % | 86 | 2 381 | 86 takeovers logged; 36 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00004999` (6 000–12 363) | converged at 7 378 (mini-eval) | 7 378 | 7 379 | 46 % | 80 | 5 312 | 80 takeovers logged; 24 % careless |
| `keepall_nov00_s0` | novice | 0 | 74 % | 89 % | `000758` (6 000–10 760) | converged at 5 790 (mini-eval) | 5 790 | 5 791 | 58 % | 62 | 3 730 | 62 takeovers logged; 18 % careless |
| `keepall_nov00_s1` | novice | 1 | 96 % | 100 % | `00000308899` (6 000–17 722) | converged at 12 666 (mini-eval) | 12 666 | 12 667 | 48 % | 110 | 10 623 | 110 takeovers logged; 58 % careless |
| `keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0155999` (6 000–11 121) | converged at 6 061 (mini-eval) | 6 061 | 6 062 | 46 % | 56 | 4 050 | 56 takeovers logged; 34 % careless |
| `keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `02029999` (6 000–12 643) | converged at 7 485 (mini-eval) | 7 485 | 7 486 | 52 % | 75 | 3 461 | 75 takeovers logged; 41 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `029999` (6 000–10 130) | converged at 5 005 (mini-eval) | 5 005 | 5 006 | 39 % | 78 | 2 574 | 78 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 133) | converged at 5 044 (mini-eval) | 5 044 | 5 045 | 30 % | 67 | 2 965 | 67 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `02699999` (6 000–12 365) | converged at 7 210 (mini-eval) | 7 210 | 7 211 | 35 % | 109 | 1 826 | 109 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `019999` (6 000–10 104) | converged at 5 031 (mini-eval) | 5 031 | 5 032 | 33 % | 70 | 2 945 | 70 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 33 % | 100 % | `00009` (6 000–9 980) | converged at 5 232 (mini-eval) | 5 232 | 5 233 | 38 % | 51 | 2 305 | best window and last checkpoint differ by 67 pp; 51 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `13989999` (6 000–12 600) | converged at 7 385 (mini-eval) | 7 385 | 7 386 | 34 % | 70 | 1 046 | 70 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `0007999` (6 000–11 092) | converged at 6 175 (mini-eval) | 6 175 | 6 176 | 35 % | 57 | 4 102 | 57 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 81 % | 100 % | `10006499` (6 000–12 350) | converged at 7 266 (mini-eval) | 7 266 | 7 267 | 31 % | 58 | 2 895 | 58 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 89 % | 100 % | `0012699` (6 000–11 541) | converged at 6 577 (mini-eval) | 6 577 | 6 578 | 44 % | 61 | 4 532 | 61 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `00014999` (6 000–12 197) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 43 % | 59 | 2 705 | 59 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 96 % | 100 % | `000085899` (6 000–13 336) | converged at 8 242 (mini-eval) | 8 242 | 8 243 | 47 % | 77 | 6 235 | 77 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 93 % | 100 % | `000009799` (6 000–13 200) | converged at 8 398 (mini-eval) | 8 398 | 8 399 | 53 % | 89 | 6 327 | 89 takeovers logged |
| `keepall-careful-1/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `01099999` (6 000–12 470) | converged at 7 219 (mini-eval) | 7 219 | 7 220 | 37 % | 109 | 1 436 | 109 takeovers logged |
| `keepall-careful-1/keepall_exp00_s1` | expert | 1 | 96 % | 100 % | `007989` (6 000–10 080) | converged at 5 066 (mini-eval) | 5 066 | 5 067 | 40 % | 79 | 3 029 | 79 takeovers logged |
| `keepall-careful-1/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `219999` (6 000–10 394) | converged at 5 248 (mini-eval) | 5 248 | 5 249 | 43 % | 90 | 1 571 | 90 takeovers logged |
| `keepall-careful-1/keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `01399999` (6 000–12 469) | converged at 7 200 (mini-eval) | 7 200 | 7 201 | 38 % | 107 | 3 141 | 107 takeovers logged |
| `keepall-careful-1/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `005999` (6 000–10 723) | converged at 5 645 (mini-eval) | 5 645 | 5 646 | 43 % | 57 | 3 640 | 57 takeovers logged |
| `keepall-careful-1/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0105999` (6 000–11 034) | converged at 6 018 (mini-eval) | 6 018 | 6 019 | 30 % | 50 | 3 977 | 50 takeovers logged |
| `keepall-careful-1/keepall_int01_s0` | intermediate | 0 | 93 % | 100 % | `0102799` (6 000–11 581) | converged at 6 501 (mini-eval) | 6 501 | 6 502 | 37 % | 64 | 4 496 | 64 takeovers logged |
| `keepall-careful-1/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `0018999` (6 000–11 461) | converged at 6 341 (mini-eval) | 6 341 | 6 342 | 28 % | 47 | 4 341 | 47 takeovers logged |
| `keepall-careful-1/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `008999` (6 000–10 264) | converged at 5 254 (mini-eval) | 5 254 | 5 255 | 49 % | 61 | 3 163 | 61 takeovers logged |
| `keepall-careful-1/keepall_nov00_s1` | novice | 1 | 74 % | 100 % | `0003749` (6 000–11 955) | converged at 7 065 (mini-eval) | 7 065 | 7 066 | 42 % | 59 | 5 024 | 59 takeovers logged |
| `keepall-careful-1/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `000552999` (6 000–14 336) | converged at 9 320 (mini-eval) | 9 320 | 9 321 | 52 % | 95 | 1 969 | 95 takeovers logged |
| `keepall-careful-1/keepall_nov01_s1` | novice | 1 | 89 % | 100 % | `00000789` (6 000–12 950) | converged at 7 866 (mini-eval) | 7 866 | 7 867 | 54 % | 83 | 5 867 | 83 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 100 % | 100 % | `0419999` (6 000–11 280) | converged at 6 210 (mini-eval) | 6 210 | 6 211 | 49 % | 99 | 4 211 | 99 takeovers logged; 44 % careless; 33 dropped (100 % of them careless); by oracle_filter 33 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `04199999` (6 000–12 191) | converged at 7 086 (mini-eval) | 7 086 | 7 087 | 40 % | 105 | 1 894 | 105 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `068999` (6 000–10 209) | converged at 5 076 (mini-eval) | 5 076 | 5 077 | 52 % | 96 | 2 274 | 96 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `00699999` (6 000–12 579) | converged at 7 260 (mini-eval) | 7 260 | 7 261 | 32 % | 89 | 971 | 89 takeovers logged; 31 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_int00_s0` | intermediate | 0 | 70 % | 100 % | `0028199` (6 000–11 187) | converged at 6 138 (mini-eval) | 6 138 | 6 139 | 44 % | 63 | 4 127 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 63 takeovers logged; 52 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `perfect-filter_int00_s1` | intermediate | 1 | 78 % | 100 % | `000000399` (6 000–13 397) | converged at 8 333 (mini-eval) | 8 333 | 8 334 | 34 % | 76 | 6 326 | 76 takeovers logged; 37 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `000799999` (6 000–13 156) | converged at 7 971 (mini-eval) | 7 971 | 7 972 | 37 % | 73 | 3 929 | 73 takeovers logged; 38 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_int01_s1` | intermediate | 1 | 89 % | 100 % | `001006789` (6 000–13 898) | converged at 8 840 (mini-eval) | 8 840 | 8 841 | 34 % | 79 | 6 822 | 79 takeovers logged; 24 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `perfect-filter_nov00_s0` | novice | 0 | 96 % | 100 % | `00129899` (6 000–12 318) | converged at 7 227 (mini-eval) | 7 227 | 7 228 | 46 % | 68 | 5 226 | 68 takeovers logged; 16 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 96 % | 44 % | `000069984` (6 000–14 473) | converged at 9 709 (mini-eval) | 9 709 | 9 710 | 50 % | 98 | 7 577 | best window and last checkpoint differ by 52 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 98 takeovers logged; 55 % careless; 45 dropped (100 % of them careless); by oracle_filter 45 |
| `perfect-filter_nov01_s0` | novice | 0 | 85 % | 100 % | `082599` (6 000–10 168) | converged at 5 355 (mini-eval) | 5 355 | 5 356 | 57 % | 59 | 2 216 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `perfect-filter_nov01_s1` | novice | 1 | 93 % | 89 % | `00006898` (6 000–12 494) | converged at 7 643 (mini-eval) | 7 643 | 7 644 | 51 % | 78 | 5 537 | 78 takeovers logged; 40 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |

<!-- RUNS:TH END -->

<!-- RUNS:TS START -->
### Every run: Careful operator, standard campaign: rerun (phase 0) next to the first run and the final study

*48 runs, 48 with a ruler result; second machine, revised platform; the final study's operators, seeds and demonstrations (2 experts, 2 intermediates, 2 novices at s = 0.3); careful = never careless, final study = careless in 40 % of its takeovers. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Careful-operator control and its rerun, standard campaign](../thesis/figures/curves/TS.png)

*Careful-operator control and its rerun, standard campaign (second machine, revised platform; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); keepall, keepall-careful, keepall-careful-1, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 8 (range 5–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 99 % | 96 %–100 % | 99 % | 0 % | 41 % | 4 828 |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 98 % | 81 %–100 % | 99 % | 0 % | 40 % | 4 015 |
| careless operator, perfect filter (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 2 / 3 / 7 | +3.1 pp | 1.000 | 1.000 | -0.7 pp (dropped nov01 s0: +44.4 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 2 / 2 / 8 | +1.5 pp | 1.000 | 0.625 | -0.0 pp (dropped nov01 s0: +18.5 pp) | no difference: under 3 pp on average |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 4 / 3 / 5 | +6.5 pp | 1.000 | 0.219 | +4.0 pp (dropped nov00 s1: +33.3 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 6 / 6 / 0 | −308 | 1.000 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 5 / 7 / 0 | −163 | 0.774 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 6 / 6 / 0 | −48 | 1.000 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 96/100, exp01 s1: 96/100, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 96/100, nov00 s1: 100/100, nov01 s0: 100/56, nov01 s1: 100/96 |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 96/100, exp01 s1: 96/89, int00 s0: 100/100, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 96/100, nov00 s1: 100/100, nov01 s0: 100/81, nov01 s1: 100/100 |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | exp00 s0: 100/78, exp00 s1: 100/100, exp01 s0: 96/100, exp01 s1: 96/100, int00 s0: 100/93, int00 s1: 100/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 96/100, nov00 s1: 100/67, nov01 s0: 100/100, nov01 s1: 100/74 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless operator, keep everything (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| careful operator, keep everything (rerun) (`keepall-careful`) | 12 | 12 | 2 | 7 108 | 5 001–10 030 | 7 472 | expert 5 649 (4/4), intermediate 7 663 (4/4), novice 9 054 (4/4) |
| careful operator, keep everything (first run) (`keepall-careful-1`) | 12 | 12 | 4 | 7 354 | 5 004–10 456 | 7 379 | expert 5 618 (4/4), intermediate 6 910 (4/4), novice 9 084 (4/4) |
| careless operator, perfect filter (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careful operator, keep everything (rerun) vs careless operator, keep everything | 12 | 4 / 5 / 3 | 0 / 0 | +3 | 1.000 | 0.910 | +375, p 1.000 (dropped nov01 s0: −4 083) | not distinguishable |
| careful operator, keep everything (rerun) vs careful operator, keep everything (first run) | 12 | 2 / 3 / 7 | 0 / 0 | −93 | 1.000 | 0.625 | +165, p 1.000 (dropped int01 s1: −2 927) | not distinguishable |
| careful operator, keep everything (rerun) vs careless operator, perfect filter | 12 | 2 / 4 / 6 | 0 / 0 | −481 | 0.688 | 0.562 | −236, p 1.000 (dropped nov01 s1: −3 174) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `000499999` (6 000–14 453) | converged at 9 259 (mini-eval) | 9 259 | 9 260 | 47 % | 153 | 2 538 | 153 takeovers logged; 35 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02999999` (6 000–12 471) | converged at 7 254 (mini-eval) | 7 254 | 7 255 | 37 % | 99 | 2 972 | 99 takeovers logged; 41 % careless |
| `keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `00186999` (6 000–12 022) | converged at 6 897 (mini-eval) | 6 897 | 6 898 | 42 % | 107 | 4 894 | 107 takeovers logged; 25 % careless |
| `keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 297) | converged at 5 489 (mini-eval) | 5 489 | 5 490 | 46 % | 92 | 3 353 | 92 takeovers logged; 34 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 89 % | `00109998` (6 000–12 211) | converged at 7 144 (mini-eval) | 7 144 | 7 145 | 44 % | 72 | 5 140 | 72 takeovers logged; 50 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0060999` (6 000–11 073) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 40 % | 55 | 4 010 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 55 takeovers logged; 42 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 600) | converged at 7 450 (mini-eval) | 7 450 | 7 451 | 43 % | 76 | 3 441 | 76 takeovers logged; 37 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00048999` (6 000–12 340) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 23 % | 47 | 2 421 | 47 takeovers logged; 17 % careless |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `000799999` (6 000–14 590) | converged at 9 381 (mini-eval) | 9 381 | 9 382 | 40 % | 82 | 5 369 | 82 takeovers logged; 13 % careless |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `020147999` (6 000–14 661) | converged at 9 533 (mini-eval) | 9 533 | 9 534 | 50 % | 91 | 3 424 | 91 takeovers logged; 52 % careless |
| `keepall_nov01_s0` | novice | 0 | 56 % | 100 % | `000069` (6 000–10 996) | converged at 5 947 (mini-eval) | 5 947 | 5 948 | 48 % | 54 | 3 944 | best window and last checkpoint differ by 44 pp; 54 takeovers logged; 35 % careless |
| `keepall_nov01_s1` | novice | 1 | 96 % | 100 % | `011019899` (6 000–13 283) | converged at 8 219 (mini-eval) | 8 219 | 8 220 | 45 % | 78 | 6 205 | 78 takeovers logged; 40 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `0008999` (6 000–11 369) | converged at 6 260 (mini-eval) | 6 260 | 6 261 | 40 % | 86 | 4 256 | 86 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02799999` (6 000–12 251) | converged at 7 108 (mini-eval) | 7 108 | 7 109 | 39 % | 118 | 2 392 | 118 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 96 % | 100 % | `359899` (6 000–10 121) | converged at 5 001 (mini-eval) | 5 001 | 5 002 | 49 % | 92 | 1 078 | 92 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `02899` (6 000–9 847) | converged at 5 038 (mini-eval) | 5 038 | 5 039 | 39 % | 80 | 2 421 | 80 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `300439999` (6 000–13 389) | converged at 8 245 (mini-eval) | 8 245 | 8 246 | 39 % | 92 | 6 233 | 92 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `00002999` (6 000–12 167) | converged at 7 067 (mini-eval) | 7 067 | 7 068 | 29 % | 54 | 5 061 | 54 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 154) | converged at 7 081 (mini-eval) | 7 081 | 7 082 | 41 % | 74 | 2 276 | 74 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000519999` (6 000–13 829) | converged at 8 613 (mini-eval) | 8 613 | 8 614 | 27 % | 68 | 4 595 | 68 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 96 % | 89 % | `02000998` (6 000–12 196) | converged at 7 109 (mini-eval) | 7 109 | 7 110 | 54 % | 75 | 5 097 | 75 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `000019999` (6 000–13 374) | converged at 8 284 (mini-eval) | 8 284 | 8 285 | 42 % | 68 | 6 281 | 68 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0007889999` (6 000–15 142) | converged at 10 030 (mini-eval) | 10 030 | 10 031 | 41 % | 84 | 6 011 | 84 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `040079999` (6 000–14 970) | converged at 9 825 (mini-eval) | 9 825 | 9 826 | 46 % | 92 | 5 711 | 92 takeovers logged |
| `keepall-careful-1/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `02959999` (6 000–12 139) | converged at 7 104 (mini-eval) | 7 104 | 7 105 | 48 % | 132 | 1 545 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 132 takeovers logged |
| `keepall-careful-1/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `026999` (6 000–10 452) | converged at 5 344 (mini-eval) | 5 344 | 5 345 | 32 % | 74 | 3 340 | 74 takeovers logged |
| `keepall-careful-1/keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `027999` (6 000–10 120) | converged at 5 004 (mini-eval) | 5 004 | 5 005 | 40 % | 81 | 1 889 | 81 takeovers logged |
| `keepall-careful-1/keepall_exp01_s1` | expert | 1 | 89 % | 100 % | `000789` (6 000–11 000) | converged at 5 892 (mini-eval) | 5 892 | 5 893 | 37 % | 94 | 3 887 | 94 takeovers logged |
| `keepall-careful-1/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `00000999` (6 000–12 670) | converged at 7 603 (mini-eval) | 7 603 | 7 604 | 42 % | 90 | 5 601 | 90 takeovers logged |
| `keepall-careful-1/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0003999` (6 000–11 314) | converged at 6 217 (mini-eval) | 6 217 | 6 218 | 42 % | 68 | 4 216 | 68 takeovers logged |
| `keepall-careful-1/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `000899999` (6 000–14 650) | converged at 9 352 (mini-eval) | 9 352 | 9 353 | 35 % | 84 | 5 314 | 84 takeovers logged |
| `keepall-careful-1/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000999` (6 000–10 728) | converged at 5 686 (mini-eval) | 5 686 | 5 687 | 37 % | 57 | 3 676 | 57 takeovers logged |
| `keepall-careful-1/keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00036999` (6 000–12 850) | converged at 7 719 (mini-eval) | 7 719 | 7 720 | 40 % | 70 | 3 677 | 70 takeovers logged |
| `keepall-careful-1/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `0000088999` (6 000–15 505) | converged at 10 433 (mini-eval) | 10 433 | 10 434 | 36 % | 85 | 4 143 | 85 takeovers logged |
| `keepall-careful-1/keepall_nov01_s0` | novice | 0 | 81 % | 89 % | `00000688` (6 000–12 812) | converged at 7 735 (mini-eval) | 7 735 | 7 736 | 53 % | 84 | 5 725 | 84 takeovers logged |
| `keepall-careful-1/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `0000539999` (6 000–15 666) | converged at 10 456 (mini-eval) | 10 456 | 10 457 | 37 % | 75 | 6 434 | 75 takeovers logged |
| `perfect-filter_exp00_s0` | expert | 0 | 78 % | 100 % | `046489` (6 000–11 000) | converged at 6 011 (mini-eval) | 6 011 | 6 012 | 57 % | 107 | 3 954 | 107 takeovers logged; 41 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `0109999` (6 000–11 077) | converged at 5 948 (mini-eval) | 5 948 | 5 949 | 48 % | 95 | 3 949 | 95 takeovers logged; 43 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `02469999` (6 000–12 264) | converged at 7 044 (mini-eval) | 7 044 | 7 045 | 35 % | 108 | 2 800 | 108 takeovers logged; 25 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 229) | converged at 5 166 (mini-eval) | 5 166 | 5 167 | 46 % | 88 | 3 132 | 88 takeovers logged; 31 % careless; 19 dropped (100 % of them careless); by oracle_filter 19 |
| `perfect-filter_int00_s0` | intermediate | 0 | 93 % | 89 % | `000008898` (6 000–13 170) | converged at 8 102 (mini-eval) | 8 102 | 8 103 | 40 % | 87 | 6 103 | 87 takeovers logged; 43 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_int00_s1` | intermediate | 1 | 100 % | 100 % | `007889999` (6 000–14 586) | converged at 9 471 (mini-eval) | 9 471 | 9 472 | 28 % | 69 | 5 436 | 69 takeovers logged; 39 % careless; 27 dropped (100 % of them careless); by oracle_filter 27 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `0030999` (6 000–11 395) | converged at 6 585 (mini-eval) | 6 585 | 6 586 | 40 % | 62 | 4 542 | 62 takeovers logged; 39 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (6 000–12 027) | converged at 6 963 (mini-eval) | 6 963 | 6 964 | 29 % | 53 | 4 961 | 53 takeovers logged; 17 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_nov00_s0` | novice | 0 | 100 % | 100 % | `0015999` (6 000–11 492) | converged at 6 660 (mini-eval) | 6 660 | 6 661 | 45 % | 58 | 4 589 | 58 takeovers logged; 19 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 67 % | 89 % | `00004198` (6 000–12 760) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 60 % | 86 | 3 757 | 86 takeovers logged; 53 % careless; 39 dropped (100 % of them careless); by oracle_filter 39 |
| `perfect-filter_nov01_s0` | novice | 0 | 100 % | 100 % | `01189999` (6 000–12 115) | converged at 7 299 (mini-eval) | 7 299 | 7 300 | 52 % | 75 | 2 968 | 75 takeovers logged; 29 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_nov01_s1` | novice | 1 | 74 % | 100 % | `0001299` (6 000–11 687) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 59 % | 73 | 4 638 | 73 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |

<!-- RUNS:TS END -->

<!-- RUNS:IM START -->
### Every run: Imitation on the standard task (phase 1): learning from corrections with and without imitating them

*108 runs, 108 with a ruler result; second machine, revised platform, cuboid, 6 demonstrations; the final study's operators, seeds and demonstrations; careless = 40 % of takeovers; imitation weight 0.1, every kept correction weighted the same (gamma 0). Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Imitation on the cuboid, careless and careful operators](../thesis/figures/curves/IM-a.png)

*Imitation on the cuboid, careless and careful operators (second machine, revised platform, cuboid, 6 demonstrations; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*

![Imitation on the cuboid: grading with careless operators](../thesis/figures/curves/IM-b.png)

*Imitation on the cuboid: grading with careless operators (second machine, revised platform, cuboid, 6 demonstrations; 12 runs per line). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); bc, bc-careful, bc-discard, bc-perfect, bc-random, beh-discard, keepall, keepall-careful, perfect-filter start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000): 7 (range 5–10) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the cuboid, 1 attempt each, deterministic policy; grid `d0721170`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| careless, keep everything (no imitation) (`keepall`) | 12 | 96 % | 56 %–100 % | 99 % | 0 % | 42 % | 3 692 |
| careless, imitate all (`bc`) | 12 | 93 % | 74 %–100 % | 85 % | 11 % | 34 % | 1 959 |
| careful, keep everything (no imitation) (`keepall-careful`) | 12 | 99 % | 96 %–100 % | 99 % | 0 % | 41 % | 4 828 |
| careful, imitate all (`bc-careful`) | 12 | 94 % | 70 %–100 % | 100 % | 6 % | 24 % | 1 586 |
| careless, imitate, discard lowest 40 % (`bc-discard`) | 12 | 98 % | 85 %–100 % | 98 % | 2 % | 32 % | 2 095 |
| careless, imitate, perfect filter (`bc-perfect`) | 12 | 95 % | 56 %–100 % | 97 % | 6 % | 31 % | 2 304 |
| careless, imitate, random 40 % out (`bc-random`) | 12 | 91 % | 52 %–100 % | 92 % | 6 % | 34 % | 1 834 |
| careless, discard (no imitation) (`beh-discard`) | 12 | 94 % | 67 %–100 % | 100 % | 4 % | 46 % | 4 253 |
| careless, perfect filter (no imitation) (`perfect-filter`) | 12 | 93 % | 67 %–100 % | 98 % | 15 % | 45 % | 4 248 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | 12 | 1 / 6 / 5 | -3.4 pp | 0.125 | 0.281 | -7.1 pp (dropped nov01 s0: +37.0 pp) | within noise: smaller than the seed-to-seed spread |
| careful, imitate all vs careful, keep everything (no imitation) | 12 | 2 / 4 / 6 | -4.9 pp | 0.688 | 0.250 | -2.7 pp (dropped int00 s1: -29.6 pp) | within noise: smaller than the seed-to-seed spread |
| careful, imitate all vs careless, imitate all | 12 | 5 / 2 / 5 | +1.5 pp | 0.453 | 0.812 | +3.4 pp (dropped int00 s1: -18.5 pp) | no difference: under 3 pp on average |
| careless, imitate, discard lowest 40 % vs careless, imitate all | 12 | 7 / 1 / 4 | +4.9 pp | 0.070 | 0.109 | +3.7 pp (dropped int01 s0: +18.5 pp) | within noise: smaller than the seed-to-seed spread |
| careless, imitate, perfect filter vs careless, imitate all | 12 | 5 / 2 / 5 | +2.2 pp | 0.453 | 0.484 | +5.4 pp (dropped int00 s1: -33.3 pp) | no difference: under 3 pp on average |
| careless, imitate, random 40 % out vs careless, imitate all | 12 | 4 / 3 / 5 | -1.9 pp | 1.000 | 1.000 | +1.7 pp (dropped nov00 s1: -40.7 pp) | no difference: under 3 pp on average |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | 12 | 6 / 1 / 5 | +6.8 pp | 0.125 | 0.188 | +3.0 pp (dropped nov00 s1: +48.1 pp) | driven by one pair: without it the difference shrinks or reverses |
| careful, imitate all vs careless, imitate, perfect filter | 12 | 3 / 2 / 7 | -0.6 pp | 1.000 | 1.000 | +1.7 pp (dropped nov00 s0: -25.9 pp) | no difference: under 3 pp on average |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | 12 | 11 / 1 / 0 | +1 730 | 0.006 |
| careful, imitate all vs careful, keep everything (no imitation) | 12 | 11 / 1 / 0 | +2 541 | 0.006 |
| careful, imitate all vs careless, imitate all | 12 | 8 / 4 / 0 | +501 | 0.388 |
| careless, imitate, discard lowest 40 % vs careless, imitate all | 12 | 3 / 9 / 0 | +99 | 0.146 |
| careless, imitate, perfect filter vs careless, imitate all | 12 | 5 / 7 / 0 | +97 | 0.774 |
| careless, imitate, random 40 % out vs careless, imitate all | 12 | 6 / 6 / 0 | +55 | 1.000 |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | 12 | 5 / 7 / 0 | +44 | 0.774 |
| careful, imitate all vs careless, imitate, perfect filter | 12 | 10 / 2 / 0 | +404 | 0.039 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | exp00 s0: 89/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 89/100, int01 s0: 81/100, int01 s1: 100/100, nov00 s0: 93/100, nov00 s1: 93/100, nov01 s0: 93/56, nov01 s1: 74/96 |
| careful, imitate all vs careful, keep everything (no imitation) | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/96, exp01 s1: 100/96, int00 s0: 100/100, int00 s1: 70/100, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 74/96, nov00 s1: 96/100, nov01 s0: 100/100, nov01 s1: 89/100 |
| careful, imitate all vs careless, imitate all | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 70/89, int01 s0: 100/81, int01 s1: 100/100, nov00 s0: 74/93, nov00 s1: 96/93, nov01 s0: 100/93, nov01 s1: 89/74 |
| careless, imitate, discard lowest 40 % vs careless, imitate all | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/100, int00 s1: 100/89, int01 s0: 100/81, int01 s1: 85/100, nov00 s0: 96/93, nov00 s1: 100/93, nov01 s0: 100/93, nov01 s1: 89/74 |
| careless, imitate, perfect filter vs careless, imitate all | exp00 s0: 100/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 93/100, int00 s0: 100/100, int00 s1: 56/89, int01 s0: 100/81, int01 s1: 100/100, nov00 s0: 100/93, nov00 s1: 93/93, nov01 s0: 100/93, nov01 s1: 96/74 |
| careless, imitate, random 40 % out vs careless, imitate all | exp00 s0: 96/89, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 96/100, int00 s1: 100/89, int01 s0: 67/81, int01 s1: 100/100, nov00 s0: 93/93, nov00 s1: 52/93, nov01 s0: 96/93, nov01 s1: 89/74 |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | exp00 s0: 100/96, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/100, int00 s0: 100/96, int00 s1: 100/100, int01 s0: 100/67, int01 s1: 85/100, nov00 s0: 96/93, nov00 s1: 100/52, nov01 s0: 100/96, nov01 s1: 89/89 |
| careful, imitate all vs careless, imitate, perfect filter | exp00 s0: 100/100, exp00 s1: 100/100, exp01 s0: 100/100, exp01 s1: 100/93, int00 s0: 100/100, int00 s1: 70/56, int01 s0: 100/100, int01 s1: 100/100, nov00 s0: 74/100, nov00 s1: 96/93, nov01 s0: 100/100, nov01 s1: 89/96 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| careless, keep everything (no imitation) (`keepall`) | 12 | 12 | 2 | 7 199 | 5 489–9 533 | 7 475 | expert 7 076 (4/4), intermediate 7 130 (4/4), novice 8 800 (4/4) |
| careless, imitate all (`bc`) | 12 | 12 | 8 | 5 224 | 5 032–9 253 | 6 042 | expert 5 128 (4/4), intermediate 5 132 (4/4), novice 7 650 (4/4) |
| careful, keep everything (no imitation) (`keepall-careful`) | 12 | 12 | 2 | 7 108 | 5 001–10 030 | 7 472 | expert 5 649 (4/4), intermediate 7 663 (4/4), novice 9 054 (4/4) |
| careful, imitate all (`bc-careful`) | 12 | 12 | 10 | 5 103 | 5 006–7 385 | 5 472 | expert 5 034 (4/4), intermediate 5 103 (4/4), novice 5 186 (4/4) |
| careless, imitate, discard lowest 40 % (`bc-discard`) | 12 | 12 | 7 | 5 538 | 5 021–7 192 | 6 009 | expert 6 088 (4/4), intermediate 5 339 (4/4), novice 6 294 (4/4) |
| careless, imitate, perfect filter (`bc-perfect`) | 12 | 12 | 8 | 5 134 | 5 018–7 213 | 5 790 | expert 6 074 (4/4), intermediate 5 086 (4/4), novice 6 221 (4/4) |
| careless, imitate, random 40 % out (`bc-random`) | 12 | 12 | 6 | 6 274 | 5 020–9 532 | 6 566 | expert 5 072 (4/4), intermediate 6 274 (4/4), novice 8 200 (4/4) |
| careless, discard (no imitation) (`beh-discard`) | 12 | 12 | 1 | 7 614 | 5 045–9 336 | 7 477 | expert 6 916 (4/4), intermediate 6 850 (4/4), novice 8 362 (4/4) |
| careless, perfect filter (no imitation) (`perfect-filter`) | 12 | 12 | 2 | 6 812 | 5 166–9 471 | 6 991 | expert 5 980 (4/4), intermediate 7 532 (4/4), novice 6 980 (4/4) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careless, imitate all vs careless, keep everything (no imitation) | 12 | 8 / 1 / 3 | 0 / 0 | +1 433 | 0.039 | 0.012 | +1 200, p 0.070 (dropped exp00 s0: +3 997) | consistent: holds pair by pair and without the most extreme pair |
| careful, imitate all vs careful, keep everything (no imitation) | 12 | 10 / 1 / 1 | 0 / 0 | +1 999 | 0.012 | 0.014 | +1 738, p 0.021 (dropped nov01 s0: +4 877) | consistent: holds pair by pair and without the most extreme pair |
| careful, imitate all vs careless, imitate all | 12 | 3 / 1 / 8 | 0 / 0 | +569 | 0.625 | 0.250 | +243, p 1.000 (dropped nov00 s0: +4 162) | not distinguishable |
| careless, imitate, discard lowest 40 % vs careless, imitate all | 12 | 2 / 3 / 7 | 0 / 0 | +33 | 1.000 | 0.812 | −349, p 0.625 (dropped nov00 s0: +4 232) | not distinguishable |
| careless, imitate, perfect filter vs careless, imitate all | 12 | 2 / 2 / 8 | 0 / 0 | +251 | 1.000 | 0.625 | −87, p 1.000 (dropped nov00 s0: +3 979) | not distinguishable |
| careless, imitate, random 40 % out vs careless, imitate all | 12 | 0 / 3 / 9 | 0 / 0 | −524 | 0.250 | 0.250 | −367, p 0.500 (dropped int00 s0: −2 256) | not distinguishable |
| careless, imitate, discard lowest 40 % vs careless, imitate, random 40 % out | 12 | 4 / 3 / 5 | 0 / 0 | +557 | 1.000 | 0.219 | +198, p 1.000 (dropped nov00 s0: +4 511) | not distinguishable |
| careful, imitate all vs careless, imitate, perfect filter | 12 | 2 / 0 / 10 | 0 / 0 | +318 | 0.500 | 0.500 | +150, p 1.000 (dropped exp00 s0: +2 166) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `000499999` (6 000–14 453) | converged at 9 259 (mini-eval) | 9 259 | 9 260 | 47 % | 153 | 2 538 | 153 takeovers logged; 35 % careless |
| `keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02999999` (6 000–12 471) | converged at 7 254 (mini-eval) | 7 254 | 7 255 | 37 % | 99 | 2 972 | 99 takeovers logged; 41 % careless |
| `keepall_exp01_s0` | expert | 0 | 100 % | 100 % | `00186999` (6 000–12 022) | converged at 6 897 (mini-eval) | 6 897 | 6 898 | 42 % | 107 | 4 894 | 107 takeovers logged; 25 % careless |
| `keepall_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 297) | converged at 5 489 (mini-eval) | 5 489 | 5 490 | 46 % | 92 | 3 353 | 92 takeovers logged; 34 % careless |
| `keepall_int00_s0` | intermediate | 0 | 100 % | 89 % | `00109998` (6 000–12 211) | converged at 7 144 (mini-eval) | 7 144 | 7 145 | 44 % | 72 | 5 140 | 72 takeovers logged; 50 % careless |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `0060999` (6 000–11 073) | converged at 6 013 (mini-eval) | 6 013 | 6 014 | 40 % | 55 | 4 010 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 55 takeovers logged; 42 % careless |
| `keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 600) | converged at 7 450 (mini-eval) | 7 450 | 7 451 | 43 % | 76 | 3 441 | 76 takeovers logged; 37 % careless |
| `keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `00048999` (6 000–12 340) | converged at 7 115 (mini-eval) | 7 115 | 7 116 | 23 % | 47 | 2 421 | 47 takeovers logged; 17 % careless |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `000799999` (6 000–14 590) | converged at 9 381 (mini-eval) | 9 381 | 9 382 | 40 % | 82 | 5 369 | 82 takeovers logged; 13 % careless |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `020147999` (6 000–14 661) | converged at 9 533 (mini-eval) | 9 533 | 9 534 | 50 % | 91 | 3 424 | 91 takeovers logged; 52 % careless |
| `keepall_nov01_s0` | novice | 0 | 56 % | 100 % | `000069` (6 000–10 996) | converged at 5 947 (mini-eval) | 5 947 | 5 948 | 48 % | 54 | 3 944 | best window and last checkpoint differ by 44 pp; 54 takeovers logged; 35 % careless |
| `keepall_nov01_s1` | novice | 1 | 96 % | 100 % | `011019899` (6 000–13 283) | converged at 8 219 (mini-eval) | 8 219 | 8 220 | 45 % | 78 | 6 205 | 78 takeovers logged; 40 % careless |
| `bc_exp00_s0` | expert | 0 | 89 % | 89 % | `094798` (6 000–10 027) | converged at 5 262 (mini-eval) | 5 262 | 5 263 | 45 % | 87 | 1 788 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 87 takeovers logged; 51 % careless |
| `bc_exp00_s1` | expert | 1 | 100 % | 100 % | `099999` (6 000–10 150) | converged at 5 130 (mini-eval) | 5 130 | 5 131 | 44 % | 95 | 1 322 | 95 takeovers logged; 43 % careless |
| `bc_exp01_s0` | expert | 0 | 100 % | 100 % | `089999` (6 000–10 100) | converged at 5 032 (mini-eval) | 5 032 | 5 033 | 31 % | 75 | 1 722 | 75 takeovers logged; 33 % careless |
| `bc_exp01_s1` | expert | 1 | 100 % | 100 % | `079999` (6 000–10 172) | converged at 5 127 (mini-eval) | 5 127 | 5 128 | 33 % | 71 | 1 487 | 71 takeovers logged; 34 % careless |
| `bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `029999` (6 000–10 083) | converged at 5 186 (mini-eval) | 5 186 | 5 187 | 27 % | 44 | 1 936 | 44 takeovers logged; 45 % careless |
| `bc_int00_s1` | intermediate | 1 | 89 % | 78 % | `009967` (6 000–10 088) | converged at 5 079 (mini-eval) | 5 079 | 5 080 | 24 % | 39 | 2 340 | 39 takeovers logged; 26 % careless |
| `bc_int01_s0` | intermediate | 0 | 81 % | 33 % | `045893` (6 000–10 033) | converged at 5 283 (mini-eval) | 5 283 | 5 284 | 25 % | 39 | 1 982 | best window and last checkpoint differ by 48 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 39 takeovers logged; 36 % careless |
| `bc_int01_s1` | intermediate | 1 | 100 % | 100 % | `279999` (6 000–10 045) | converged at 5 052 (mini-eval) | 5 052 | 5 053 | 25 % | 41 | 1 220 | 41 takeovers logged; 20 % careless |
| `bc_nov00_s0` | novice | 0 | 93 % | 89 % | `084498898` (6 000–14 250) | converged at 9 253 (mini-eval) | 9 253 | 9 254 | 31 % | 70 | 2 350 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 70 takeovers logged; 16 % careless |
| `bc_nov00_s1` | novice | 1 | 93 % | 78 % | `00389887` (6 000–12 898) | converged at 7 915 (mini-eval) | 7 915 | 7 916 | 40 % | 72 | 3 681 | 72 takeovers logged; 58 % careless |
| `bc_nov01_s0` | novice | 0 | 93 % | 89 % | `00655898` (6 000–12 214) | converged at 7 386 (mini-eval) | 7 386 | 7 387 | 40 % | 67 | 2 429 | 67 takeovers logged; 28 % careless |
| `bc_nov01_s1` | novice | 1 | 74 % | 67 % | `0053686` (6 000–11 642) | converged at 6 796 (mini-eval) | 6 796 | 6 797 | 43 % | 67 | 4 684 | 67 takeovers logged; 34 % careless |
| `keepall-careful/keepall_exp00_s0` | expert | 0 | 100 % | 100 % | `0008999` (6 000–11 369) | converged at 6 260 (mini-eval) | 6 260 | 6 261 | 40 % | 86 | 4 256 | 86 takeovers logged |
| `keepall-careful/keepall_exp00_s1` | expert | 1 | 100 % | 100 % | `02799999` (6 000–12 251) | converged at 7 108 (mini-eval) | 7 108 | 7 109 | 39 % | 118 | 2 392 | 118 takeovers logged |
| `keepall-careful/keepall_exp01_s0` | expert | 0 | 96 % | 100 % | `359899` (6 000–10 121) | converged at 5 001 (mini-eval) | 5 001 | 5 002 | 49 % | 92 | 1 078 | 92 takeovers logged |
| `keepall-careful/keepall_exp01_s1` | expert | 1 | 96 % | 100 % | `02899` (6 000–9 847) | converged at 5 038 (mini-eval) | 5 038 | 5 039 | 39 % | 80 | 2 421 | 80 takeovers logged |
| `keepall-careful/keepall_int00_s0` | intermediate | 0 | 100 % | 100 % | `300439999` (6 000–13 389) | converged at 8 245 (mini-eval) | 8 245 | 8 246 | 39 % | 92 | 6 233 | 92 takeovers logged |
| `keepall-careful/keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `00002999` (6 000–12 167) | converged at 7 067 (mini-eval) | 7 067 | 7 068 | 29 % | 54 | 5 061 | 54 takeovers logged |
| `keepall-careful/keepall_int01_s0` | intermediate | 0 | 100 % | 100 % | `00489999` (6 000–12 154) | converged at 7 081 (mini-eval) | 7 081 | 7 082 | 41 % | 74 | 2 276 | 74 takeovers logged |
| `keepall-careful/keepall_int01_s1` | intermediate | 1 | 100 % | 100 % | `000519999` (6 000–13 829) | converged at 8 613 (mini-eval) | 8 613 | 8 614 | 27 % | 68 | 4 595 | 68 takeovers logged |
| `keepall-careful/keepall_nov00_s0` | novice | 0 | 96 % | 89 % | `02000998` (6 000–12 196) | converged at 7 109 (mini-eval) | 7 109 | 7 110 | 54 % | 75 | 5 097 | 75 takeovers logged |
| `keepall-careful/keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `000019999` (6 000–13 374) | converged at 8 284 (mini-eval) | 8 284 | 8 285 | 42 % | 68 | 6 281 | 68 takeovers logged |
| `keepall-careful/keepall_nov01_s0` | novice | 0 | 100 % | 100 % | `0007889999` (6 000–15 142) | converged at 10 030 (mini-eval) | 10 030 | 10 031 | 41 % | 84 | 6 011 | 84 takeovers logged |
| `keepall-careful/keepall_nov01_s1` | novice | 1 | 100 % | 100 % | `040079999` (6 000–14 970) | converged at 9 825 (mini-eval) | 9 825 | 9 826 | 46 % | 92 | 5 711 | 92 takeovers logged |
| `bc-careful/bc_exp00_s0` | expert | 0 | 100 % | 100 % | `099999` (6 000–10 132) | converged at 5 040 (mini-eval) | 5 040 | 5 041 | 25 % | 67 | 1 524 | 67 takeovers logged |
| `bc-careful/bc_exp00_s1` | expert | 1 | 100 % | 100 % | `049999` (6 000–10 062) | converged at 5 006 (mini-eval) | 5 006 | 5 007 | 19 % | 60 | 1 484 | 60 takeovers logged |
| `bc-careful/bc_exp01_s0` | expert | 0 | 100 % | 100 % | `09399999` (6 000–12 425) | converged at 7 229 (mini-eval) | 7 229 | 7 230 | 18 % | 75 | 1 353 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 75 takeovers logged |
| `bc-careful/bc_exp01_s1` | expert | 1 | 100 % | 100 % | `739999` (6 000–10 065) | converged at 5 027 (mini-eval) | 5 027 | 5 028 | 12 % | 41 | 1 147 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 41 takeovers logged |
| `bc-careful/bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `098999` (6 000–10 152) | converged at 5 105 (mini-eval) | 5 105 | 5 106 | 15 % | 29 | 1 549 | 29 takeovers logged |
| `bc-careful/bc_int00_s1` | intermediate | 1 | 70 % | 100 % | `057649` (6 000–10 251) | converged at 5 259 (mini-eval) | 5 259 | 5 260 | 17 % | 30 | 2 670 | 30 takeovers logged |
| `bc-careful/bc_int01_s0` | intermediate | 0 | 100 % | 100 % | `099999` (6 000–10 077) | converged at 5 055 (mini-eval) | 5 055 | 5 056 | 23 % | 33 | 2 082 | 33 takeovers logged |
| `bc-careful/bc_int01_s1` | intermediate | 1 | 100 % | 100 % | `099999` (6 000–10 099) | converged at 5 101 (mini-eval) | 5 101 | 5 102 | 25 % | 49 | 1 308 | 49 takeovers logged |
| `bc-careful/bc_nov00_s0` | novice | 0 | 74 % | 100 % | `09929` (6 000–9 847) | converged at 5 091 (mini-eval) | 5 091 | 5 092 | 25 % | 36 | 2 075 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 36 takeovers logged |
| `bc-careful/bc_nov00_s1` | novice | 1 | 96 % | 100 % | `717989` (6 000–10 032) | converged at 5 218 (mini-eval) | 5 218 | 5 219 | 40 % | 52 | 1 623 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 52 takeovers logged |
| `bc-careful/bc_nov01_s0` | novice | 0 | 100 % | 100 % | `097999` (6 000–10 103) | converged at 5 153 (mini-eval) | 5 153 | 5 154 | 33 % | 47 | 1 868 | 47 takeovers logged |
| `bc-careful/bc_nov01_s1` | novice | 1 | 89 % | 100 % | `01009699` (6 000–12 381) | converged at 7 385 (mini-eval) | 7 385 | 7 386 | 41 % | 66 | 2 237 | 66 takeovers logged |
| `bc-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `398999` (6 000–10 084) | converged at 5 103 (mini-eval) | 5 103 | 5 104 | 40 % | 74 | 1 960 | 74 takeovers logged; 50 % careless; 16 dropped (88 % of them careless); by score_filter 16 |
| `bc-discard_exp00_s1` | expert | 1 | 100 % | 100 % | `09999999` (6 000–12 336) | converged at 7 192 (mini-eval) | 7 192 | 7 193 | 34 % | 100 | 1 335 | 100 takeovers logged; 41 % careless; 29 dropped (62 % of them careless); by score_filter 29 |
| `bc-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `07399999` (6 000–12 170) | converged at 7 072 (mini-eval) | 7 072 | 7 073 | 27 % | 90 | 2 194 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 90 takeovers logged; 29 % careless; 12 dropped (58 % of them careless); by score_filter 12 |
| `bc-discard_exp01_s1` | expert | 1 | 100 % | 100 % | `079999` (6 000–10 083) | converged at 5 055 (mini-eval) | 5 055 | 5 056 | 35 % | 82 | 1 642 | 82 takeovers logged; 29 % careless; 16 dropped (69 % of them careless); by score_filter 16 |
| `bc-discard_int00_s0` | intermediate | 0 | 100 % | 100 % | `069999` (6 000–10 040) | converged at 5 075 (mini-eval) | 5 075 | 5 076 | 28 % | 40 | 2 004 | 40 takeovers logged; 40 % careless; 6 dropped (50 % of them careless); by score_filter 6 |
| `bc-discard_int00_s1` | intermediate | 1 | 100 % | 100 % | `019999` (6 000–10 066) | converged at 5 091 (mini-eval) | 5 091 | 5 092 | 27 % | 47 | 2 890 | 47 takeovers logged; 34 % careless; 14 dropped (71 % of them careless); by score_filter 14 |
| `bc-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `00889999` (6 000–12 200) | converged at 7 166 (mini-eval) | 7 166 | 7 167 | 37 % | 78 | 2 422 | 78 takeovers logged; 36 % careless; 19 dropped (74 % of them careless); by score_filter 19 |
| `bc-discard_int01_s1` | intermediate | 1 | 85 % | 89 % | `089598` (6 000–10 573) | converged at 5 587 (mini-eval) | 5 587 | 5 588 | 18 % | 29 | 3 555 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 29 takeovers logged; 28 % careless; 4 dropped (50 % of them careless); by score_filter 4 |
| `bc-discard_nov00_s0` | novice | 0 | 96 % | 89 % | `064998` (6 000–10 050) | converged at 5 021 (mini-eval) | 5 021 | 5 022 | 29 % | 40 | 2 811 | 40 takeovers logged; 8 % careless; 3 dropped (0 % of them careless); by score_filter 3 |
| `bc-discard_nov00_s1` | novice | 1 | 100 % | 100 % | `00678999` (6 000–12 126) | converged at 7 153 (mini-eval) | 7 153 | 7 154 | 43 % | 73 | 1 356 | 73 takeovers logged; 58 % careless; 20 dropped (70 % of them careless); by score_filter 20 |
| `bc-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `6395999` (6 000–11 920) | converged at 7 099 (mini-eval) | 7 099 | 7 100 | 35 % | 57 | 2 187 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 57 takeovers logged; 33 % careless; 17 dropped (71 % of them careless); by score_filter 17 |
| `bc-discard_nov01_s1` | novice | 1 | 89 % | 100 % | `007789` (6 000–10 244) | converged at 5 490 (mini-eval) | 5 490 | 5 491 | 36 % | 40 | 1 396 | 40 takeovers logged; 40 % careless; 10 dropped (70 % of them careless); by score_filter 10 |
| `bc-perfect_exp00_s0` | expert | 0 | 100 % | 100 % | `39899999` (6 000–12 327) | converged at 7 206 (mini-eval) | 7 206 | 7 207 | 29 % | 106 | 1 613 | 106 takeovers logged; 42 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `bc-perfect_exp00_s1` | expert | 1 | 100 % | 100 % | `199999` (6 000–10 139) | converged at 5 091 (mini-eval) | 5 091 | 5 092 | 35 % | 78 | 1 763 | 78 takeovers logged; 49 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `bc-perfect_exp01_s0` | expert | 0 | 100 % | 100 % | `24099999` (6 000–12 160) | converged at 7 056 (mini-eval) | 7 056 | 7 057 | 26 % | 95 | 2 186 | 95 takeovers logged; 28 % careless; 10 dropped (100 % of them careless); by oracle_filter 10 |
| `bc-perfect_exp01_s1` | expert | 1 | 93 % | 100 % | `569799` (6 000–10 090) | converged at 5 018 (mini-eval) | 5 018 | 5 019 | 28 % | 65 | 1 508 | 65 takeovers logged; 34 % careless; 11 dropped (100 % of them careless); by oracle_filter 11 |
| `bc-perfect_int00_s0` | intermediate | 0 | 100 % | 100 % | `06999` (6 000–10 000) | converged at 5 074 (mini-eval) | 5 074 | 5 075 | 26 % | 36 | 2 423 | 36 takeovers logged; 44 % careless; 13 dropped (100 % of them careless); by oracle_filter 13 |
| `bc-perfect_int00_s1` | intermediate | 1 | 56 % | 67 % | `900096` (6 000–10 029) | converged at 5 169 (mini-eval) | 5 169 | 5 170 | 34 % | 47 | 1 689 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 47 takeovers logged; 34 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `bc-perfect_int01_s0` | intermediate | 0 | 100 % | 100 % | `082999` (6 000–10 143) | converged at 5 099 (mini-eval) | 5 099 | 5 100 | 23 % | 37 | 2 446 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 37 takeovers logged; 32 % careless; 12 dropped (100 % of them careless); by oracle_filter 12 |
| `bc-perfect_int01_s1` | intermediate | 1 | 100 % | 100 % | `669999` (6 000–10 116) | converged at 5 072 (mini-eval) | 5 072 | 5 073 | 21 % | 38 | 1 210 | 38 takeovers logged; 21 % careless; 2 dropped (100 % of them careless); by oracle_filter 2 |
| `bc-perfect_nov00_s0` | novice | 0 | 100 % | 100 % | `019999` (6 000–10 243) | converged at 5 274 (mini-eval) | 5 274 | 5 275 | 30 % | 41 | 2 647 | 41 takeovers logged; 10 % careless; 2 dropped (100 % of them careless); by oracle_filter 2 |
| `bc-perfect_nov00_s1` | novice | 1 | 93 % | 100 % | `0236979` (6 000–11 919) | converged at 7 168 (mini-eval) | 7 168 | 7 169 | 37 % | 61 | 2 571 | 61 takeovers logged; 59 % careless; 30 dropped (100 % of them careless); by oracle_filter 30 |
| `bc-perfect_nov01_s0` | novice | 0 | 100 % | 100 % | `00999` (6 000–9 969) | converged at 5 044 (mini-eval) | 5 044 | 5 045 | 45 % | 54 | 2 859 | 54 takeovers logged; 35 % careless; 17 dropped (100 % of them careless); by oracle_filter 17 |
| `bc-perfect_nov01_s1` | novice | 1 | 96 % | 100 % | `10998989` (6 000–12 095) | converged at 7 213 (mini-eval) | 7 213 | 7 214 | 41 % | 69 | 2 859 | 69 takeovers logged; 36 % careless; 25 dropped (100 % of them careless); by oracle_filter 25 |
| `bc-random_exp00_s0` | expert | 0 | 96 % | 89 % | `039898` (6 000–10 279) | converged at 5 242 (mini-eval) | 5 242 | 5 243 | 41 % | 84 | 2 532 | 84 takeovers logged; 52 % careless; 29 dropped (55 % of them careless); by random_filter 29 |
| `bc-random_exp00_s1` | expert | 1 | 100 % | 100 % | `048999` (6 000–10 062) | converged at 5 046 (mini-eval) | 5 046 | 5 047 | 24 % | 56 | 1 870 | 56 takeovers logged; 45 % careless; 21 dropped (43 % of them careless); by random_filter 21 |
| `bc-random_exp01_s0` | expert | 0 | 100 % | 100 % | `038999` (6 000–10 132) | converged at 5 098 (mini-eval) | 5 098 | 5 099 | 30 % | 66 | 1 980 | 66 takeovers logged; 38 % careless; 27 dropped (22 % of them careless); by random_filter 27 |
| `bc-random_exp01_s1` | expert | 1 | 100 % | 100 % | `008999` (6 000–10 065) | converged at 5 020 (mini-eval) | 5 020 | 5 021 | 39 % | 86 | 2 104 | 86 takeovers logged; 29 % careless; 31 dropped (19 % of them careless); by random_filter 31 |
| `bc-random_int00_s0` | intermediate | 0 | 96 % | 67 % | `09983296` (6 000–12 211) | converged at 7 442 (mini-eval) | 7 442 | 7 443 | 38 % | 74 | 1 788 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 74 takeovers logged; 50 % careless; 31 dropped (42 % of them careless); by random_filter 31 |
| `bc-random_int00_s1` | intermediate | 1 | 100 % | 100 % | `01578999` (6 000–12 248) | converged at 7 248 (mini-eval) | 7 248 | 7 249 | 32 % | 71 | 1 653 | 71 takeovers logged; 38 % careless; 31 dropped (42 % of them careless); by random_filter 31 |
| `bc-random_int01_s0` | intermediate | 0 | 67 % | 100 % | `021549` (6 000–10 268) | converged at 5 300 (mini-eval) | 5 300 | 5 301 | 28 % | 41 | 1 627 | best window and last checkpoint differ by 33 pp; 41 takeovers logged; 37 % careless; 12 dropped (42 % of them careless); by random_filter 12 |
| `bc-random_int01_s1` | intermediate | 1 | 100 % | 89 % | `099998` (6 000–10 097) | converged at 5 189 (mini-eval) | 5 189 | 5 190 | 20 % | 35 | 1 541 | 35 takeovers logged; 23 % careless; 11 dropped (9 % of them careless); by random_filter 11 |
| `bc-random_nov00_s0` | novice | 0 | 93 % | 100 % | `686238799` (6 000–14 319) | converged at 9 532 (mini-eval) | 9 532 | 9 533 | 41 % | 96 | 1 798 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 96 takeovers logged; 17 % careless; 42 dropped (19 % of them careless); by random_filter 42 |
| `bc-random_nov00_s1` | novice | 1 | 52 % | 67 % | `00104356` (6 000–12 910) | converged at 7 920 (mini-eval) | 7 920 | 7 921 | 38 % | 64 | 3 742 | 64 takeovers logged; 58 % careless; 28 dropped (61 % of them careless); by random_filter 28 |
| `bc-random_nov01_s0` | novice | 0 | 96 % | 89 % | `04194998` (6 000–12 150) | converged at 7 273 (mini-eval) | 7 273 | 7 274 | 34 % | 59 | 1 620 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 59 takeovers logged; 32 % careless; 23 dropped (39 % of them careless); by random_filter 23 |
| `bc-random_nov01_s1` | novice | 1 | 89 % | 100 % | `000496929` (6 000–13 369) | converged at 8 481 (mini-eval) | 8 481 | 8 482 | 38 % | 71 | 4 026 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 71 takeovers logged; 38 % careless; 31 dropped (52 % of them careless); by random_filter 31 |
| `beh-discard_exp00_s0` | expert | 0 | 100 % | 100 % | `00004999` (6 000–12 154) | converged at 7 139 (mini-eval) | 7 139 | 7 140 | 44 % | 118 | 5 096 | 118 takeovers logged; 37 % careless; 28 dropped (68 % of them careless); by score_filter 28 |
| `beh-discard_exp00_s1` | expert | 1 | 96 % | 100 % | `019989` (6 000–10 145) | converged at 5 045 (mini-eval) | 5 045 | 5 046 | 51 % | 87 | 2 358 | 87 takeovers logged; 46 % careless; 23 dropped (57 % of them careless); by score_filter 23 |
| `beh-discard_exp01_s0` | expert | 0 | 100 % | 100 % | `208999999` (6 000–14 404) | converged at 9 150 (mini-eval) | 9 150 | 9 151 | 44 % | 155 | 1 813 | 155 takeovers logged; 36 % careless; 47 dropped (43 % of them careless); by score_filter 47 |
| `beh-discard_exp01_s1` | expert | 1 | 100 % | 100 % | `0008999` (6 000–11 736) | converged at 6 693 (mini-eval) | 6 693 | 6 694 | 49 % | 126 | 4 662 | 126 takeovers logged; 40 % careless; 40 dropped (65 % of them careless); by score_filter 40 |
| `beh-discard_int00_s0` | intermediate | 0 | 67 % | 100 % | `0000099` (6 000–11 233) | converged at 6 231 (mini-eval) | 6 231 | 6 232 | 48 % | 68 | 4 216 | best window and last checkpoint differ by 33 pp; 68 takeovers logged; 51 % careless; 23 dropped (65 % of them careless); by score_filter 23 |
| `beh-discard_int00_s1` | intermediate | 1 | 93 % | 100 % | `0005889` (6 000–11 342) | converged at 6 293 (mini-eval) | 6 293 | 6 294 | 42 % | 66 | 4 291 | 66 takeovers logged; 41 % careless; 25 dropped (68 % of them careless); by score_filter 25 |
| `beh-discard_int01_s0` | intermediate | 0 | 100 % | 100 % | `00039999` (6 000–12 476) | converged at 7 406 (mini-eval) | 7 406 | 7 407 | 38 % | 67 | 5 381 | 67 takeovers logged; 42 % careless; 18 dropped (72 % of them careless); by score_filter 18 |
| `beh-discard_int01_s1` | intermediate | 1 | 100 % | 100 % | `01019999` (6 000–13 000) | converged at 7 823 (mini-eval) | 7 823 | 7 824 | 39 % | 78 | 3 751 | 78 takeovers logged; 23 % careless; 33 dropped (27 % of them careless); by score_filter 33 |
| `beh-discard_nov00_s0` | novice | 0 | 89 % | 100 % | `000458699` (6 000–13 012) | converged at 7 884 (mini-eval) | 7 884 | 7 885 | 47 % | 75 | 3 872 | 75 takeovers logged; 15 % careless; 24 dropped (29 % of them careless); by score_filter 24 |
| `beh-discard_nov00_s1` | novice | 1 | 93 % | 100 % | `000477799` (6 000–14 450) | converged at 9 336 (mini-eval) | 9 336 | 9 337 | 48 % | 91 | 5 321 | 91 takeovers logged; 52 % careless; 39 dropped (59 % of them careless); by score_filter 39 |
| `beh-discard_nov01_s0` | novice | 0 | 100 % | 100 % | `000422999` (6 000–13 700) | converged at 8 552 (mini-eval) | 8 552 | 8 553 | 46 % | 75 | 4 407 | 75 takeovers logged; 29 % careless; 23 dropped (43 % of them careless); by score_filter 23 |
| `beh-discard_nov01_s1` | novice | 1 | 96 % | 100 % | `011787989` (6 000–13 320) | converged at 8 171 (mini-eval) | 8 171 | 8 172 | 51 % | 83 | 4 157 | 83 takeovers logged; 43 % careless; 24 dropped (46 % of them careless); by score_filter 24 |
| `perfect-filter_exp00_s0` | expert | 0 | 78 % | 100 % | `046489` (6 000–11 000) | converged at 6 011 (mini-eval) | 6 011 | 6 012 | 57 % | 107 | 3 954 | 107 takeovers logged; 41 % careless; 31 dropped (100 % of them careless); by oracle_filter 31 |
| `perfect-filter_exp00_s1` | expert | 1 | 100 % | 100 % | `0109999` (6 000–11 077) | converged at 5 948 (mini-eval) | 5 948 | 5 949 | 48 % | 95 | 3 949 | 95 takeovers logged; 43 % careless; 28 dropped (100 % of them careless); by oracle_filter 28 |
| `perfect-filter_exp01_s0` | expert | 0 | 100 % | 100 % | `02469999` (6 000–12 264) | converged at 7 044 (mini-eval) | 7 044 | 7 045 | 35 % | 108 | 2 800 | 108 takeovers logged; 25 % careless; 16 dropped (100 % of them careless); by oracle_filter 16 |
| `perfect-filter_exp01_s1` | expert | 1 | 100 % | 100 % | `000999` (6 000–10 229) | converged at 5 166 (mini-eval) | 5 166 | 5 167 | 46 % | 88 | 3 132 | 88 takeovers logged; 31 % careless; 19 dropped (100 % of them careless); by oracle_filter 19 |
| `perfect-filter_int00_s0` | intermediate | 0 | 93 % | 89 % | `000008898` (6 000–13 170) | converged at 8 102 (mini-eval) | 8 102 | 8 103 | 40 % | 87 | 6 103 | 87 takeovers logged; 43 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |
| `perfect-filter_int00_s1` | intermediate | 1 | 100 % | 100 % | `007889999` (6 000–14 586) | converged at 9 471 (mini-eval) | 9 471 | 9 472 | 28 % | 69 | 5 436 | 69 takeovers logged; 39 % careless; 27 dropped (100 % of them careless); by oracle_filter 27 |
| `perfect-filter_int01_s0` | intermediate | 0 | 100 % | 100 % | `0030999` (6 000–11 395) | converged at 6 585 (mini-eval) | 6 585 | 6 586 | 40 % | 62 | 4 542 | 62 takeovers logged; 39 % careless; 24 dropped (100 % of them careless); by oracle_filter 24 |
| `perfect-filter_int01_s1` | intermediate | 1 | 100 % | 100 % | `00008999` (6 000–12 027) | converged at 6 963 (mini-eval) | 6 963 | 6 964 | 29 % | 53 | 4 961 | 53 takeovers logged; 17 % careless; 3 dropped (100 % of them careless); by oracle_filter 3 |
| `perfect-filter_nov00_s0` | novice | 0 | 100 % | 100 % | `0015999` (6 000–11 492) | converged at 6 660 (mini-eval) | 6 660 | 6 661 | 45 % | 58 | 4 589 | 58 takeovers logged; 19 % careless; 9 dropped (100 % of them careless); by oracle_filter 9 |
| `perfect-filter_nov00_s1` | novice | 1 | 67 % | 89 % | `00004198` (6 000–12 760) | converged at 7 991 (mini-eval) | 7 991 | 7 992 | 60 % | 86 | 3 757 | 86 takeovers logged; 53 % careless; 39 dropped (100 % of them careless); by oracle_filter 39 |
| `perfect-filter_nov01_s0` | novice | 0 | 100 % | 100 % | `01189999` (6 000–12 115) | converged at 7 299 (mini-eval) | 7 299 | 7 300 | 52 % | 75 | 2 968 | 75 takeovers logged; 29 % careless; 20 dropped (100 % of them careless); by oracle_filter 20 |
| `perfect-filter_nov01_s1` | novice | 1 | 74 % | 100 % | `0001299` (6 000–11 687) | converged at 6 651 (mini-eval) | 6 651 | 6 652 | 59 % | 73 | 4 638 | 73 takeovers logged; 40 % careless; 29 dropped (100 % of them careless); by oracle_filter 29 |

<!-- RUNS:IM END -->

<!-- RUNS:PH START -->
### Every run: Harder-task pilot: hex peg (phase 2)

*12 runs, 12 with a ruler result; second machine, revised platform, hex peg (3 mm clearance, yaw alignment); careful operators: one intermediate, one novice at s = 0.15 (chosen by the operator screen); 6 demonstrations. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Harder-task pilot: hex peg](../thesis/figures/curves/PH.png)

*Harder-task pilot: hex peg (second machine, revised platform, hex peg (3 mm clearance, yaw alignment); runs per line: HIL-SERL 4, ensemble, keep everything 3, ensemble, imitate all 4). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); bc, keepall start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 9 (range 6–14) per run, with 9 trials each (9 start poses (lateral offsets -16 to +16 mm in 4 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `e4befdc2`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 4 | 97 % | 93 %–100 % | 100 % | 6 % | 40 % | 5 698 |
| ensemble, keep everything (`keepall`) | 4 | 75 % | 0 %–100 % | 75 % | 50 % | 32 % | 6 240 |
| ensemble, imitate all (`bc`) | 4 | 81 % | 44 %–100 % | 72 % | 24 % | 33 % | 3 126 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 1 / 0 / 2 | +2.5 pp | 1.000 | 1.000 | +0.0 pp (dropped nov00 s1: +7.4 pp) | no difference: under 3 pp on average |
| ensemble, imitate all vs ensemble, keep everything | 3 | 0 / 3 / 0 | -25.9 pp | 0.250 | 0.250 | -11.1 pp (dropped nov00 s1: -55.6 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 1 / 2 / 0 | −2 274 | 1.000 |
| ensemble, imitate all vs ensemble, keep everything | 3 | 3 / 0 / 0 | +6 484 | 0.250 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble, keep everything vs HIL-SERL | int00 s1: 100/100, nov00 s0: 100/100, nov00 s1: 100/93 |
| ensemble, imitate all vs ensemble, keep everything | int00 s1: 93/100, nov00 s0: 85/100, nov00 s1: 44/100 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 1 diverged (NaN).

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 4 | 4 | 0 | 12 018 | 7 804–18 586 | 12 607 | intermediate 10 914 (2/2), novice 14 300 (2/2) |
| ensemble, keep everything (`keepall`) | 3 | 3 | 0 | 10 253 | 8 097–22 369 | 13 573 | intermediate 8 097 (1/1), novice 16 311 (2/2) |
| ensemble, imitate all (`bc`) | 4 | 4 | 2 | 7 617 | 5 130–22 975 | 10 835 | intermediate 5 141 (2/2), novice 16 528 (2/2) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 2 / 1 / 0 | 0 / 0 | +635 | 1.000 | 1.000 | +7 130, p 0.500 (dropped nov00 s0: −12 355) | not distinguishable |
| ensemble, imitate all vs ensemble, keep everything | 3 | 1 / 0 / 2 | 0 / 0 | +837 | 1.000 | 1.000 | −218, p 1.000 (dropped int00 s1: +2 945) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_int00_s0` | intermediate | 0 | 96 % | 100 % | `01700899` (1 000–7 800) | converged at 7 804 (mini-eval) | 7 804 | 7 805 | 37 % | 76 | 5 704 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `hilserl_int00_s1` | intermediate | 1 | 100 % | 100 % | `00017979999` (2 000–14 263) | converged at 14 023 (mini-eval) | 14 023 | 14 024 | 36 % | 129 | 5 693 |  |
| `hilserl_nov00_s0` | novice | 0 | 100 % | 100 % | `115889999` (2 000–10 100) | converged at 10 014 (mini-eval) | 10 014 | 10 015 | 40 % | 79 | 3 708 |  |
| `hilserl_nov00_s1` | novice | 1 | 93 % | 100 % | `0000000006979` (2 000–18 696) | converged at 18 586 (mini-eval) | 18 586 | 18 587 | 46 % | 156 | 12 344 |  |
| `keepall_int00_s0` | intermediate | 0 | 0 % | 0 % | `00000000000000` (6 000–34 875) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 960 | 3 % | 42 | – | never solved a ruler pose; no success without help in training; 42 takeovers logged |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `000006999` (6 000–13 183) | converged at 8 097 (mini-eval) | 8 097 | 8 098 | 41 % | 83 | 6 088 | 83 takeovers logged |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00000392088999` (6 000–27 504) | converged at 22 369 (mini-eval) | 22 369 | 22 370 | 44 % | 179 | 16 241 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 179 takeovers logged |
| `keepall_nov00_s1` | novice | 1 | 100 % | 100 % | `0000689999` (6 000–15 420) | converged at 10 253 (mini-eval) | 10 253 | 10 254 | 39 % | 72 | 6 240 | 72 takeovers logged |
| `bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `509999` (6 000–10 122) | converged at 5 130 (mini-eval) | 5 130 | 5 131 | 21 % | 39 | 2 666 | 39 takeovers logged |
| `bc_int00_s1` | intermediate | 1 | 93 % | 100 % | `075979` (6 000–10 070) | converged at 5 152 (mini-eval) | 5 152 | 5 153 | 39 % | 60 | 1 839 | 60 takeovers logged |
| `bc_nov00_s0` | novice | 0 | 85 % | 67 % | `06242043785896` (6 000–27 778) | converged at 22 975 (mini-eval) | 22 975 | 22 976 | 37 % | 178 | 3 587 | falls back after learning (3 checkpoints at least 4 poses below the best so far); 178 takeovers logged |
| `bc_nov00_s1` | novice | 1 | 44 % | 22 % | `010006332` (6 000–14 831) | converged at 10 082 (mini-eval) | 10 082 | 10 083 | 36 % | 77 | 3 691 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 77 takeovers logged |

<!-- RUNS:PH END -->

<!-- RUNS:PHW START -->
### Every run: Harder-task pilot: hex peg from a wider start range (phase 2)

*12 runs, 12 with a ruler result; second machine, revised platform, hex peg, start range ±25 mm and ±0.2 rad; careful operators: one intermediate, one novice at s = 0.15; 6 demonstrations. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Harder-task pilot: hex peg, wider start range](../thesis/figures/curves/PHW.png)

*Harder-task pilot: hex peg, wider start range (second machine, revised platform, hex peg, start range ±25 mm and ±0.2 rad; runs per line: HIL-SERL 3, ensemble, keep everything 3, ensemble, imitate all 4). Mean over the runs ± 1 standard deviation. Stopped runs keep their last value; a line turns pale once half of its runs have stopped.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 30 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); bc, keepall start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (hilserl) every kept checkpoint: 10 (range 6–16) per run, with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `581ae531`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 4 | 50 % | 0 %–96 % | 42 % | 67 % | 28 % | 4 709 |
| ensemble, keep everything (`keepall`) | 4 | 67 % | 0 %–100 % | 72 % | 67 % | 35 % | 8 383 |
| ensemble, imitate all (`bc`) | 4 | 76 % | 52 %–100 % | 81 % | 33 % | 39 % | 3 892 |

**Noise check** (pairs = same operator and seed in both arms; mean difference of ruler success in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 2 / 1 / 0 | +22.2 pp | 1.000 | 0.750 | +0.0 pp (dropped nov00 s0: +66.7 pp) | driven by one pair: without it the difference shrinks or reverses |
| ensemble, imitate all vs ensemble, keep everything | 3 | 1 / 2 / 0 | -21.0 pp | 1.000 | 0.500 | -7.4 pp (dropped int00 s1: -48.1 pp) | driven by one pair: without it the difference shrinks or reverses |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 0 / 3 / 0 | −3 799 | 0.250 |
| ensemble, imitate all vs ensemble, keep everything | 3 | 3 / 0 / 0 | +4 729 | 0.250 |

**Pair by pair** (ruler success in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| ensemble, keep everything vs HIL-SERL | int00 s1: 100/96, nov00 s0: 100/33, nov00 s1: 67/70 |
| ensemble, imitate all vs ensemble, keep everything | int00 s1: 52/100, nov00 s0: 67/100, nov00 s1: 85/67 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: 2 diverged (NaN).

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| HIL-SERL (`hilserl`) | 3 | 3 | 0 | 11 486 | 6 722–12 490 | 10 233 | intermediate 11 486 (1/1), novice 9 606 (2/2) |
| ensemble, keep everything (`keepall`) | 3 | 3 | 0 | 12 420 | 8 843–16 370 | 12 544 | intermediate 8 843 (1/1), novice 14 395 (2/2) |
| ensemble, imitate all (`bc`) | 4 | 3 | 1 | 6 986 | 5 558–7 415 | ≥ 12 382 | intermediate 6 486 (2/2), novice > 18 278 (1/2) |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| ensemble, keep everything vs HIL-SERL | 3 | 1 / 2 / 0 | 0 / 0 | −2 312 | 1.000 | 0.500 | −618, p 1.000 (dropped nov00 s0: −5 698) | not distinguishable |
| ensemble, imitate all vs ensemble, keep everything | 3 | 2 / 1 / 0 | 1 / 0 | −1 494 | 1.000 | 1.000 | +6 549, p 0.500 (dropped nov00 s0: −17 580) | not distinguishable |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hilserl_int00_s0` | intermediate | 0 | 0 % | 0 % | `0000000000000000` (2 000–30 003) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 890 | 10 % | 112 | – | never solved a ruler pose; no success without help in training |
| `hilserl_int00_s1` | intermediate | 1 | 96 % | 100 % | `0000089989` (2 000–11 575) | converged at 11 486 (mini-eval) | 11 486 | 11 487 | 33 % | 115 | 2 987 |  |
| `hilserl_nov00_s0` | novice | 0 | 33 % | 0 % | `0000090` (1 000–6 565) | converged at 6 722 (mini-eval) | 6 722 | 6 723 | 37 % | 47 | 4 709 | best window and last checkpoint differ by 33 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_nov00_s1` | novice | 1 | 70 % | 67 % | `0000201586` (2 000–12 454) | converged at 12 490 (mini-eval) | 12 490 | 12 491 | 32 % | 75 | 8 394 |  |
| `keepall_int00_s0` | intermediate | 0 | 0 % | 0 % | `00000000000000` (6 000–33 858) | budget reached, not converged; DIVERGED: the learner's losses became NaN (technical failure) | – (diverged (NaN)) | 29 952 | 9 % | 106 | – | interrupted and resumed from checkpoint 27 000, which already held NaN weights; never solved a ruler pose; no success without help in training; 106 takeovers logged |
| `keepall_int00_s1` | intermediate | 1 | 100 % | 100 % | `001099989` (6 000–14 000) | converged at 8 843 (mini-eval) | 8 843 | 8 844 | 40 % | 93 | 4 741 | 93 takeovers logged |
| `keepall_nov00_s0` | novice | 0 | 100 % | 100 % | `00000689999` (6 000–17 582) | converged at 12 420 (mini-eval) | 12 420 | 12 421 | 42 % | 103 | 8 383 | 103 takeovers logged |
| `keepall_nov00_s1` | novice | 1 | 67 % | 89 % | `000200011198` (6 000–20 735) | converged at 16 370 (mini-eval) | 16 370 | 16 371 | 48 % | 145 | 14 363 | interrupted and resumed from checkpoint 20 000 (fresh replay buffer); 145 takeovers logged |
| `bc_int00_s0` | intermediate | 0 | 100 % | 100 % | `03099989` (6 000–12 211) | converged at 7 415 (mini-eval) | 7 415 | 7 416 | 45 % | 98 | 2 768 | 98 takeovers logged |
| `bc_int00_s1` | intermediate | 1 | 52 % | 56 % | `010365` (6 000–10 294) | converged at 5 558 (mini-eval) | 5 558 | 5 559 | 37 % | 58 | 3 452 | 58 takeovers logged |
| `bc_nov00_s0` | novice | 0 | 67 % | 89 % | `20093345639458` (6 000–34 903) | budget reached, not converged | not converged (> 30 000) | 29 792 | 38 % | 247 | 5 515 | falls back after learning (7 checkpoints at least 4 poses below the best so far); 247 takeovers logged |
| `bc_nov00_s1` | novice | 1 | 85 % | 78 % | `0088757` (6 000–11 354) | converged at 6 557 (mini-eval) | 6 557 | 6 558 | 37 % | 49 | 4 332 | 49 takeovers logged |

<!-- RUNS:PHW END -->

<!-- RUNS:SHW START -->
### Every run: Smoke test of the new arms on the hex peg from a wider start range (phase 2)

*8 runs, 8 with a ruler result; second machine, revised platform; one sometimes-careless intermediate (40 %), seed 0, cap 8 000 steps. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

*Note:* smoke test: checks that every new arm type runs, not a result.

**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): cap 8 000 environment steps; the run stops when the 5-pose mini-evaluation succeeds in ≥ 0.6 of its poses 2 times in a row (checked every 2 000 environment steps); one learner update per environment step (synchronous, fixed update ratio); aqi, asks-15-bc, asks-30, bc-discard, bc-outcome, bc-perfect, bc-reweight start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). Checkpoints are saved every 1 000 learner steps and the newest 8 plus every 2 000-th learner step up to 17 000 are kept. The ruler scores every kept checkpoint after the warm start (learner step > 5 000); for arms without a warm start (e2hil) every kept checkpoint: 8 (range 5–8) per run, with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy; grid `581ae531`). *Evaluation success* = the best mean over 3 consecutive scored checkpoints (27 trials); *last checkpoint* = the last scored one. *Success after N environment steps* = the newest scored checkpoint at or before N (a stopped run keeps its last score). Kept checkpoints are every 2 000 learner steps, so for the warm-started arms they fall 1 000 environment steps before the even budgets (their 'after 4 000' is read at 3 000).

**Arms** (ruler = best window of three checkpoints; seed spread = median over operators of max − min ruler success across that operator's seeds)

| arm | runs | ruler mean | ruler min–max | last checkpoint mean | seed spread | help | first success without help (median) |
|---|---|---|---|---|---|---|---|
| aqi (`aqi`) | 1 | 67 % | 67 %–67 % | 89 % | – | 20 % | – |
| asks-15-bc (`asks-15-bc`) | 1 | 63 % | 63 %–63 % | 67 % | – | 15 % | 7 452 |
| asks-30 (`asks-30`) | 1 | 33 % | 33 %–33 % | 100 % | – | 33 % | 7 627 |
| bc-discard (`bc-discard`) | 1 | 93 % | 93 %–93 % | 100 % | – | 50 % | 3 651 |
| bc-outcome (`bc-outcome`) | 1 | 52 % | 52 %–52 % | 33 % | – | 35 % | 2 252 |
| bc-perfect (`bc-perfect`) | 1 | 78 % | 78 %–78 % | 67 % | – | 38 % | 2 670 |
| bc-reweight (`bc-reweight`) | 1 | 96 % | 96 %–96 % | 100 % | – | 50 % | 5 028 |
| e2hil (`e2hil`) | 1 | 93 % | 93 %–93 % | 100 % | – | 50 % | 5 013 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row. A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) |
|---|---|---|---|---|---|---|---|
| aqi (`aqi`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| asks-15-bc (`asks-15-bc`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| asks-30 (`asks-30`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| bc-discard (`bc-discard`) | 1 | 0 | 0 | > 8 000 | – | ≥ 8 000 | intermediate > 8 000 (0/1) |
| bc-outcome (`bc-outcome`) | 1 | 1 | 1 | 5 203 | 5 203–5 203 | 5 203 | intermediate 5 203 (1/1) |
| bc-perfect (`bc-perfect`) | 1 | 1 | 1 | 5 352 | 5 352–5 352 | 5 352 | intermediate 5 352 (1/1) |
| bc-reweight (`bc-reweight`) | 1 | 1 | 0 | 7 142 | 7 142–7 142 | 7 142 | intermediate 7 142 (1/1) |
| e2hil (`e2hil`) | 1 | 1 | 0 | 7 050 | 7 050–7 050 | 7 050 | intermediate 7 050 (1/1) |

**Individual runs (cells)**, one row per operator and seed (ruler at every checkpoint: one digit per checkpoint = poses solved out of 9, in checkpoint order; *steps* = environment steps of training; *help* = share of training steps under operator control; warm-started runs count the 5 000 warm-start updates in their checkpoint steps)

| run | tier | seed | ruler | last ckpt | ruler per checkpoint (first–last ckpt step) | how it ended | steps to convergence | steps | help | takeovers | first success without help | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `aqi_int00_s0` | intermediate | 0 | 67 % | 89 % | `00006738` (6 000–12 992) | budget reached, not converged | not converged (> 8 000) | 7 958 | 20 % | 76 | – | falls back after learning (1 checkpoint at least 4 poses below the best so far); no success without help in training; 76 takeovers logged; 63 % requested; 49 % careless; 16 dropped (50 % of them careless); by score_filter 16 |
| `asks-15-bc_int00_s0` | intermediate | 0 | 63 % | 67 % | `00003476` (6 000–12 872) | budget reached, not converged | not converged (> 8 000) | 7 842 | 15 % | 65 | 7 452 | 65 takeovers logged; 68 % requested; 51 % careless |
| `asks-30_int00_s0` | intermediate | 0 | 33 % | 100 % | `00000009` (6 000–12 784) | budget reached, not converged | not converged (> 8 000) | 7 974 | 33 % | 97 | 7 627 | best window and last checkpoint differ by 67 pp; 97 takeovers logged; 61 % requested; 43 % careless |
| `bc-discard_int00_s0` | intermediate | 0 | 93 % | 100 % | `08897789` (6 000–12 949) | budget reached, not converged | not converged (> 8 000) | 7 904 | 50 % | 106 | 3 651 | 106 takeovers logged; 40 % careless; 30 dropped (60 % of them careless); by score_filter 30 |
| `bc-outcome_int00_s0` | intermediate | 0 | 52 % | 33 % | `55433` (6 000–9 933) | converged at 5 203 (mini-eval) | 5 203 | 5 204 | 35 % | 48 | 2 252 | 48 takeovers logged; 50 % careless; 27 dropped (67 % of them careless); by outcome_filter 27 |
| `bc-perfect_int00_s0` | intermediate | 0 | 78 % | 67 % | `059666` (6 000–10 283) | converged at 5 352 (mini-eval) | 5 352 | 5 353 | 38 % | 52 | 2 670 | 52 takeovers logged; 50 % careless; 18 dropped (100 % of them careless); by oracle_filter 18 |
| `bc-reweight_int00_s0` | intermediate | 0 | 96 % | 100 % | `0692899` (6 000–11 888) | converged at 7 142 (mini-eval) | 7 142 | 7 143 | 50 % | 82 | 5 028 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 82 takeovers logged; 45 % careless |
| `e2hil_int00_s0` | intermediate | 0 | 93 % | 100 % | `00014799` (1 000–7 068) | converged at 7 050 (mini-eval) | 7 050 | 7 051 | 50 % | 83 | 5 013 |  |

<!-- RUNS:SHW END -->

<!-- RUNS:P3 START -->
### Every run: Phase 3: main study on the hex peg, careless and careful operators

*216 runs, 216 with a ruler result; second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 3 experts and 3 intermediates x 2 seeds per arm; X1 = sometimes careless (40 % of takeovers), X2 = never careless, with X1's operators, demonstrations and ruler (copied, checked by hash); 6 demonstrations. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Phase 3, careless operators: grading with imitation](../thesis/figures/curves/P3-a.png)

*Phase 3, careless operators: grading with imitation (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3: careless and careful operators, with and without imitation](../thesis/figures/curves/P3-b.png)

*Phase 3: careless and careful operators, with and without imitation (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: asking](../thesis/figures/curves/P3-c.png)

*Phase 3, careless operators: asking (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: asking, grading and AQI](../thesis/figures/curves/P3-d.png)

*Phase 3, careless operators: asking, grading and AQI (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: E2HiL](../thesis/figures/curves/P3-e.png)

*Phase 3, careless operators: E2HiL (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careful operators](../thesis/figures/curves/P3-f.png)

*Phase 3, careful operators (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 3, careless operators: what the ruler does not show](../thesis/figures/curves/P3-g.png)

*Phase 3, careless operators: what the ruler does not show (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation. Temperature: geometric mean and spread on a log axis.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 20 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); aqi, aqi-careful, asks-15, asks-15-bc, bc, bc-careful, bc-discard, bc-discard-careful, bc-perfect, bc-random, keepall, keepall-careful, random-15 start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). A checkpoint is saved every 2 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy, no operator; grid `581ae531`). *AULC* = mean success over one grid for every run: the checkpoints every 2 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy. The export kept the DIVERGED.json and .crashed files of four first attempts next to their successful retries (random-15_exp01_s0, random-15_int02_s0, careful e2hil_int00_s0 and hilserl_int01_s0); all four retries are valid.

**Arms** (means over the runs; AULC and success at the end from the ruler, i.e. the deterministic policy without an operator; *help* = operator share of all training steps; *unaided in training* = last 6 000 steps, stochastic policy)

| arm | runs | AULC | AULC min–max | success at the end | seed spread (AULC) | operator steps until the would-be stop | runs without one | help | unaided in training | final temperature |
|---|---|---|---|---|---|---|---|---|---|---|
| careless: imitate all (`bc`) | 12 | 82.7 % | 62 %–100 % | 93.8 % | 11 % | 2 503 | 0 | 46 % | 1 % | 0.0780 |
| careless: imitate, discard lowest 40 % (`bc-discard`) | 12 | 92.3 % | 82 %–100 % | 98.5 % | 6 % | 2 659 | 0 | 44 % | 3 % | 0.0889 |
| careless: imitate, random 40 % out (`bc-random`) | 12 | 78.2 % | 41 %–98 % | 92.6 % | 18 % | 3 705 | 1 | 45 % | 1 % | 0.0696 |
| careful: imitate all (`bc-careful`) | 12 | 92.7 % | 83 %–100 % | 99.1 % | 2 % | 1 909 | 0 | 38 % | 2 % | 0.0994 |
| careless: keep everything (`keepall`) | 12 | 78.6 % | 69 %–90 % | 100.0 % | 4 % | 3 796 | 0 | 40 % | 81 % | 0.0007 |
| careless: asks 15 % (`asks-15`) | 12 | 73.1 % | 61 %–81 % | 99.7 % | 8 % | 3 903 | 0 | 38 % | 52 % | 0.0007 |
| careless: random requests (`random-15`) | 12 | 58.6 % | 30 %–72 % | 99.7 % | 16 % | 2 928 | 0 | 25 % | 66 % | 0.0007 |
| careless: HIL-SERL (`hilserl`) | 12 | 71.9 % | 34 %–90 % | 100.0 % | 23 % | 4 441 | 0 | 42 % | 75 % | 0.0008 |
| careless: AQI (`aqi`) | 12 | 88.6 % | 72 %–98 % | 95.4 % | 3 % | 2 772 | 1 | 35 % | 0 % | 0.1079 |
| careless: E2HiL (`e2hil`) | 12 | 72.3 % | 49 %–84 % | 98.8 % | 14 % | 4 597 | 0 | 45 % | 69 % | 0.0007 |
| careful: HIL-SERL (`hilserl-careful`) | 12 | 72.5 % | 52 %–86 % | 99.7 % | 10 % | 3 634 | 0 | 36 % | 78 % | 0.0007 |
| careful: E2HiL (`e2hil-careful`) | 12 | 76.0 % | 50 %–90 % | 95.7 % | 11 % | 3 552 | 0 | 36 % | 77 % | 0.0007 |
| careless: E2HiL's mask only (`e2hil-mean`) | 12 | 65.4 % | 34 %–89 % | 99.7 % | 27 % | 5 304 | 0 | 44 % | 75 % | 0.0008 |
| careful: keep everything (`keepall-careful`) | 12 | 85.5 % | 72 %–94 % | 97.5 % | 6 % | 2 934 | 0 | 35 % | 80 % | 0.0007 |
| careless: imitate, perfect filter (`bc-perfect`) | 12 | 90.6 % | 77 %–100 % | 99.1 % | 9 % | 2 394 | 0 | 45 % | 2 % | 0.0951 |
| careless: asks 15 % + imitate all (`asks-15-bc`) | 12 | 88.2 % | 58 %–98 % | 95.4 % | 2 % | 2 585 | 0 | 33 % | 0 % | 0.0904 |
| careful: AQI (`aqi-careful`) | 12 | 94.1 % | 89 %–99 % | 99.4 % | 4 % | 2 029 | 0 | 36 % | 2 % | 0.1162 |
| careful: imitate, discard lowest 40 % (`bc-discard-careful`) | 12 | 95.6 % | 82 %–100 % | 99.4 % | 2 % | 1 731 | 0 | 38 % | 2 % | 0.1033 |


**Noise check** (pairs = same operator and seed in both arms; mean difference of AULC in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference; two seeds of one operator are not independent operators, see the results document for the test on the six operator means)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 9 / 1 / 2 | +9.6 pp | 0.021 | 0.010 | +7.8 pp (dropped int00 s0: +30.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 12 | 10 / 1 / 1 | +14.1 pp | 0.012 | 0.016 | +11.1 pp (dropped int02 s1: +46.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate all vs careful: imitate all | 12 | 1 / 9 / 2 | -10.0 pp | 0.021 | 0.014 | -7.9 pp (dropped int01 s0: -33.3 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: asks 15 % vs careless: keep everything | 12 | 4 / 8 / 0 | -5.5 pp | 0.388 | 0.104 | -3.5 pp (dropped exp01 s1: -26.7 pp) | within noise: smaller than the seed-to-seed spread |
| careless: asks 15 % vs careless: random requests | 12 | 11 / 1 / 0 | +14.5 pp | 0.006 | 0.003 | +11.6 pp (dropped int01 s1: +46.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: AQI vs careless: HIL-SERL | 12 | 9 / 3 / 0 | +16.7 pp | 0.146 | 0.006 | +12.5 pp (dropped exp02 s1: +62.2 pp) | within noise: smaller than the seed-to-seed spread |
| careless: E2HiL vs careless: HIL-SERL | 12 | 4 / 7 / 1 | +0.4 pp | 0.549 | 0.717 | -2.5 pp (dropped exp02 s1: +32.2 pp) | no difference: under 3 pp on average |
| careful: E2HiL vs careful: HIL-SERL | 12 | 7 / 2 / 3 | +3.5 pp | 0.180 | 0.301 | +0.8 pp (dropped exp01 s0: +33.3 pp) | driven by one pair: without it the difference shrinks or reverses |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 7 / 4 / 1 | +6.9 pp | 0.549 | 0.268 | +3.8 pp (dropped exp00 s1: +41.1 pp) | within noise: smaller than the seed-to-seed spread |
| careless: imitate all vs careless: keep everything | 12 | 7 / 4 / 1 | +4.1 pp | 0.549 | 0.183 | +2.2 pp (dropped exp02 s1: +24.4 pp) | within noise: smaller than the seed-to-seed spread |
| careful: imitate all vs careful: keep everything | 12 | 9 / 1 / 2 | +7.2 pp | 0.021 | 0.004 | +6.5 pp (dropped int00 s1: +15.6 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careful: keep everything | 12 | 1 / 10 / 1 | -6.9 pp | 0.012 | 0.003 | -5.5 pp (dropped int01 s0: -22.2 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 8 / 2 / 2 | +7.9 pp | 0.109 | 0.014 | +6.4 pp (dropped int01 s0: +24.4 pp) | within noise: smaller than the seed-to-seed spread |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 7 / 4 / 1 | +1.8 pp | 0.549 | 0.582 | +0.3 pp (dropped int00 s0: +17.8 pp) | no difference: under 3 pp on average |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 4 / 6 / 2 | -0.4 pp | 0.754 | 0.824 | +0.7 pp (dropped int02 s0: -12.2 pp) | no difference: under 3 pp on average |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 10 / 2 / 0 | +5.6 pp | 0.039 | 0.088 | +3.7 pp (dropped int01 s0: +25.6 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: AQI vs careless: asks 15 % + imitate all | 12 | 3 / 5 / 4 | +0.4 pp | 0.727 | 0.484 | -2.6 pp (dropped int02 s1: +33.3 pp) | no difference: under 3 pp on average |
| careless: AQI vs careless: imitate, discard lowest 40 % | 12 | 4 / 8 / 0 | -3.7 pp | 0.388 | 0.109 | -2.4 pp (dropped int01 s0: -17.8 pp) | within noise: smaller than the seed-to-seed spread |
| careful: AQI vs careful: HIL-SERL | 12 | 12 / 0 / 0 | +21.6 pp | < 0.001 | < 0.001 | +19.9 pp (dropped exp01 s0: +40.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careless: HIL-SERL | 12 | 8 / 3 / 1 | +6.7 pp | 0.227 | 0.123 | +4.0 pp (dropped exp02 s1: +35.6 pp) | within noise: smaller than the seed-to-seed spread |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 5 / 7 / 0 | +476 | 0.774 |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 11 | 7 / 4 / 0 | +311 | 0.549 |
| careless: imitate all vs careful: imitate all | 12 | 5 / 7 / 0 | −1 288 | 0.774 |
| careless: asks 15 % vs careless: keep everything | 12 | 7 / 5 / 0 | −402 | 0.774 |
| careless: asks 15 % vs careless: random requests | 12 | 10 / 2 / 0 | +3 294 | 0.039 |
| careless: AQI vs careless: HIL-SERL | 11 | 8 / 3 / 0 | +2 795 | 0.227 |
| careless: E2HiL vs careless: HIL-SERL | 12 | 4 / 8 / 0 | +379 | 0.388 |
| careful: E2HiL vs careful: HIL-SERL | 12 | 4 / 8 / 0 | −154 | 0.388 |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 6 / 6 / 0 | +1 555 | 1.000 |
| careless: imitate all vs careless: keep everything | 12 | 10 / 2 / 0 | +2 032 | 0.039 |
| careful: imitate all vs careful: keep everything | 12 | 8 / 4 / 0 | +1 449 | 0.388 |
| careless: keep everything vs careful: keep everything | 12 | 2 / 10 / 0 | −1 871 | 0.039 |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 9 / 3 / 0 | +760 | 0.146 |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 4 / 8 / 0 | −283 | 0.388 |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 5 / 7 / 0 | −811 | 0.774 |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 7 / 5 / 0 | +177 | 0.774 |
| careless: AQI vs careless: asks 15 % + imitate all | 11 | 7 / 4 / 0 | −417 | 0.549 |
| careless: AQI vs careless: imitate, discard lowest 40 % | 11 | 4 / 7 / 0 | −265 | 0.549 |
| careful: AQI vs careful: HIL-SERL | 12 | 12 / 0 / 0 | +3 443 | < 0.001 |
| careless: keep everything vs careless: HIL-SERL | 12 | 7 / 5 / 0 | +897 | 0.774 |

**Pair by pair** (AULC in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | exp00 s0: 98/90, exp00 s1: 96/92, exp01 s0: 100/100, exp01 s1: 97/90, exp02 s0: 97/90, exp02 s1: 88/94, int00 s0: 97/67, int00 s1: 89/80, int01 s0: 90/62, int01 s1: 82/82, int02 s0: 88/78, int02 s1: 88/67 |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | exp00 s0: 98/76, exp00 s1: 96/86, exp01 s0: 100/98, exp01 s1: 97/89, exp02 s0: 97/84, exp02 s1: 88/84, int00 s0: 97/89, int00 s1: 89/62, int01 s0: 90/48, int01 s1: 82/94, int02 s0: 88/88, int02 s1: 88/41 |
| careless: imitate all vs careful: imitate all | exp00 s0: 90/92, exp00 s1: 92/96, exp01 s0: 100/100, exp01 s1: 90/100, exp02 s0: 90/90, exp02 s1: 94/90, int00 s0: 67/88, int00 s1: 80/88, int01 s0: 62/96, int01 s1: 82/83, int02 s0: 78/100, int02 s1: 67/90 |
| careless: asks 15 % vs careless: keep everything | exp00 s0: 80/90, exp00 s1: 61/80, exp01 s0: 80/89, exp01 s1: 62/89, exp02 s0: 76/84, exp02 s1: 79/70, int00 s0: 70/71, int00 s1: 70/73, int01 s0: 70/69, int01 s1: 77/72, int02 s0: 81/80, int02 s1: 72/76 |
| careless: asks 15 % vs careless: random requests | exp00 s0: 80/72, exp00 s1: 61/70, exp01 s0: 80/71, exp01 s1: 62/48, exp02 s0: 76/69, exp02 s1: 79/60, int00 s0: 70/60, int00 s1: 70/48, int01 s0: 70/61, int01 s1: 77/30, int02 s0: 81/67, int02 s1: 72/48 |
| careless: AQI vs careless: HIL-SERL | exp00 s0: 93/87, exp00 s1: 93/80, exp01 s0: 87/90, exp01 s1: 92/73, exp02 s0: 98/80, exp02 s1: 97/34, int00 s0: 86/90, int00 s1: 84/50, int01 s0: 72/67, int01 s1: 84/61, int02 s0: 86/90, int02 s1: 91/61 |
| careless: E2HiL vs careless: HIL-SERL | exp00 s0: 79/87, exp00 s1: 76/80, exp01 s0: 84/90, exp01 s1: 72/73, exp02 s0: 80/80, exp02 s1: 67/34, int00 s0: 80/90, int00 s1: 59/50, int01 s0: 78/67, int01 s1: 63/61, int02 s0: 81/90, int02 s1: 49/61 |
| careful: E2HiL vs careful: HIL-SERL | exp00 s0: 90/86, exp00 s1: 78/61, exp01 s0: 86/52, exp01 s1: 50/72, exp02 s0: 73/70, exp02 s1: 80/80, int00 s0: 89/80, int00 s1: 70/70, int01 s0: 74/80, int01 s1: 72/70, int02 s0: 80/79, int02 s1: 70/70 |
| careless: E2HiL vs careless: E2HiL's mask only | exp00 s0: 79/89, exp00 s1: 76/34, exp01 s0: 84/80, exp01 s1: 72/46, exp02 s0: 80/86, exp02 s1: 67/79, int00 s0: 80/61, int00 s1: 59/42, int01 s0: 78/80, int01 s1: 63/63, int02 s0: 81/80, int02 s1: 49/44 |
| careless: imitate all vs careless: keep everything | exp00 s0: 90/90, exp00 s1: 92/80, exp01 s0: 100/89, exp01 s1: 90/89, exp02 s0: 90/84, exp02 s1: 94/70, int00 s0: 67/71, int00 s1: 80/73, int01 s0: 62/69, int01 s1: 82/72, int02 s0: 78/80, int02 s1: 67/76 |
| careful: imitate all vs careful: keep everything | exp00 s0: 92/94, exp00 s1: 96/80, exp01 s0: 100/90, exp01 s1: 100/92, exp02 s0: 90/90, exp02 s1: 90/90, int00 s0: 88/80, int00 s1: 88/72, int01 s0: 96/91, int01 s1: 83/80, int02 s0: 100/84, int02 s1: 90/81 |
| careless: keep everything vs careful: keep everything | exp00 s0: 90/94, exp00 s1: 80/80, exp01 s0: 89/90, exp01 s1: 89/92, exp02 s0: 84/90, exp02 s1: 70/90, int00 s0: 71/80, int00 s1: 73/72, int01 s0: 69/91, int01 s1: 72/80, int02 s0: 80/84, int02 s1: 76/81 |
| careless: imitate, perfect filter vs careless: imitate all | exp00 s0: 90/90, exp00 s1: 100/92, exp01 s0: 100/100, exp01 s1: 100/90, exp02 s0: 93/90, exp02 s1: 92/94, int00 s0: 79/67, int00 s1: 87/80, int01 s0: 87/62, int01 s1: 77/82, int02 s0: 98/78, int02 s1: 84/67 |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | exp00 s0: 98/90, exp00 s1: 96/100, exp01 s0: 100/100, exp01 s1: 97/100, exp02 s0: 97/93, exp02 s1: 88/92, int00 s0: 97/79, int00 s1: 89/87, int01 s0: 90/87, int01 s1: 82/77, int02 s0: 88/98, int02 s1: 88/84 |
| careless: imitate, discard lowest 40 % vs careful: imitate all | exp00 s0: 98/92, exp00 s1: 96/96, exp01 s0: 100/100, exp01 s1: 97/100, exp02 s0: 97/90, exp02 s1: 88/90, int00 s0: 97/88, int00 s1: 89/88, int01 s0: 90/96, int01 s1: 82/83, int02 s0: 88/100, int02 s1: 88/90 |
| careless: asks 15 % + imitate all vs careless: imitate all | exp00 s0: 93/90, exp00 s1: 93/92, exp01 s0: 88/100, exp01 s1: 98/90, exp02 s0: 98/90, exp02 s1: 96/94, int00 s0: 83/67, int00 s1: 84/80, int01 s0: 88/62, int01 s1: 88/82, int02 s0: 92/78, int02 s1: 58/67 |
| careless: AQI vs careless: asks 15 % + imitate all | exp00 s0: 93/93, exp00 s1: 93/93, exp01 s0: 87/88, exp01 s1: 92/98, exp02 s0: 98/98, exp02 s1: 97/96, int00 s0: 86/83, int00 s1: 84/84, int01 s0: 72/88, int01 s1: 84/88, int02 s0: 86/92, int02 s1: 91/58 |
| careless: AQI vs careless: imitate, discard lowest 40 % | exp00 s0: 93/98, exp00 s1: 93/96, exp01 s0: 87/100, exp01 s1: 92/97, exp02 s0: 98/97, exp02 s1: 97/88, int00 s0: 86/97, int00 s1: 84/89, int01 s0: 72/90, int01 s1: 84/82, int02 s0: 86/88, int02 s1: 91/88 |
| careful: AQI vs careful: HIL-SERL | exp00 s0: 92/86, exp00 s1: 98/61, exp01 s0: 92/52, exp01 s1: 99/72, exp02 s0: 99/70, exp02 s1: 93/80, int00 s0: 90/80, int00 s1: 89/70, int01 s0: 92/80, int01 s1: 94/70, int02 s0: 97/79, int02 s1: 93/70 |
| careless: keep everything vs careless: HIL-SERL | exp00 s0: 90/87, exp00 s1: 80/80, exp01 s0: 89/90, exp01 s1: 89/73, exp02 s0: 84/80, exp02 s1: 70/34, int00 s0: 71/90, int00 s1: 73/50, int01 s0: 69/67, int01 s1: 72/61, int02 s0: 80/90, int02 s1: 76/61 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none. *Ruler check*: the first checkpoint from which the ruler solves at least 8 of its 9 poses twice in a row; it does not depend on the stop rule (the runs train their whole budget), but it uses the deterministic policy.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) | ruler check: reached | ruler check: median |
|---|---|---|---|---|---|---|---|---|---|
| careless: imitate all (`bc`) | 12 | 12 | 7 | 5 251 | 5 066–10 477 | 6 242 | expert 5 760 (6/6), intermediate 5 232 (6/6) | 10 of 12 (1 already at the first checkpoint) | 5 000 |
| careless: imitate, discard lowest 40 % (`bc-discard`) | 12 | 12 | 5 | 6 268 | 5 017–9 921 | 6 660 | expert 5 428 (6/6), intermediate 6 874 (6/6) | 12 of 12 (2 already at the first checkpoint) | 4 000 |
| careless: imitate, random 40 % out (`bc-random`) | 12 | 11 | 1 | 7 386 | 5 844–11 865 | ≥ 8 931 | expert 7 270 (6/6), intermediate 8 852 (5/6) | 10 of 12 | 7 000 |
| careful: imitate all (`bc-careful`) | 12 | 12 | 9 | 5 144 | 5 015–7 277 | 5 637 | expert 5 228 (6/6), intermediate 5 134 (6/6) | 12 of 12 (3 already at the first checkpoint) | 4 000 |
| careless: keep everything (`keepall`) | 12 | 12 | 2 | 8 354 | 5 265–9 218 | 7 899 | expert 7 429 (6/6), intermediate 8 766 (6/6) | 12 of 12 | 7 000 |
| careless: asks 15 % (`asks-15`) | 12 | 12 | 0 | 9 276 | 7 324–10 824 | 9 138 | expert 9 276 (6/6), intermediate 9 004 (6/6) | 12 of 12 | 8 000 |
| careless: random requests (`random-15`) | 12 | 12 | 0 | 10 872 | 9 432–17 185 | 11 915 | expert 10 034 (6/6), intermediate 13 514 (6/6) | 12 of 12 | 10 000 |
| careless: HIL-SERL (`hilserl`) | 12 | 12 | 1 | 9 349 | 5 048–16 813 | 9 833 | expert 9 024 (6/6), intermediate 9 525 (6/6) | 12 of 12 | 7 000 |
| careless: AQI (`aqi`) | 12 | 11 | 8 | 5 268 | 5 037–11 493 | ≥ 7 394 | expert 5 238 (6/6), intermediate 7 768 (5/6) | 12 of 12 | 4 000 |
| careless: E2HiL (`e2hil`) | 12 | 12 | 0 | 9 240 | 7 397–13 853 | 9 878 | expert 8 838 (6/6), intermediate 10 075 (6/6) | 12 of 12 | 8 000 |
| careful: HIL-SERL (`hilserl-careful`) | 12 | 12 | 0 | 8 706 | 6 290–12 507 | 9 022 | expert 9 172 (6/6), intermediate 8 706 (6/6) | 12 of 12 | 8 000 |
| careful: E2HiL (`e2hil-careful`) | 12 | 12 | 1 | 8 320 | 5 423–13 828 | 8 685 | expert 7 700 (6/6), intermediate 9 060 (6/6) | 12 of 12 | 6 000 |
| careless: E2HiL's mask only (`e2hil-mean`) | 12 | 12 | 0 | 10 794 | 6 592–17 033 | 11 018 | expert 7 439 (6/6), intermediate 13 274 (6/6) | 12 of 12 | 8 000 |
| careful: keep everything (`keepall-careful`) | 12 | 12 | 5 | 6 380 | 5 019–9 718 | 6 723 | expert 5 334 (6/6), intermediate 7 740 (6/6) | 12 of 12 | 5 000 |
| careless: imitate, perfect filter (`bc-perfect`) | 12 | 12 | 7 | 5 360 | 5 010–8 686 | 6 174 | expert 5 130 (6/6), intermediate 5 939 (6/6) | 12 of 12 (4 already at the first checkpoint) | 4 000 |
| careless: asks 15 % + imitate all (`asks-15-bc`) | 12 | 12 | 6 | 5 748 | 5 018–13 094 | 6 513 | expert 5 736 (6/6), intermediate 6 318 (6/6) | 11 of 12 (1 already at the first checkpoint) | 4 000 |
| careful: AQI (`aqi-careful`) | 12 | 12 | 11 | 5 107 | 5 003–7 416 | 5 352 | expert 5 018 (6/6), intermediate 5 183 (6/6) | 12 of 12 (2 already at the first checkpoint) | 4 000 |
| careful: imitate, discard lowest 40 % (`bc-discard-careful`) | 12 | 12 | 8 | 5 356 | 5 006–7 722 | 5 897 | expert 5 078 (6/6), intermediate 5 666 (6/6) | 12 of 12 (7 already at the first checkpoint) | 2 000 |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 3 / 5 / 4 | 0 / 0 | −418 | 0.727 | 0.461 | −31, p 1.000 (dropped int02 s1: −4 677) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 12 | 7 / 1 / 4 | 0 / 1 | +2 271 | 0.070 | 0.109 | +1 216, p 0.125 (dropped int01 s0: +13 880) | suggestive, not significant |
| careless: imitate all vs careful: imitate all | 12 | 1 / 3 / 8 | 0 / 0 | −605 | 0.625 | 0.625 | −174, p 1.000 (dropped int01 s0: −5 340) | not distinguishable |
| careless: asks 15 % vs careless: keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −1 239 | 0.070 | 0.016 | −986, p 0.125 (dropped exp01 s1: −4 027) | suggestive, not significant |
| careless: asks 15 % vs careless: random requests | 12 | 8 / 1 / 3 | 0 / 0 | +2 776 | 0.039 | 0.008 | +2 368, p 0.070 (dropped int01 s1: +7 263) | consistent: holds pair by pair and without the most extreme pair |
| careless: AQI vs careless: HIL-SERL | 12 | 7 / 3 / 2 | 1 / 0 | +2 439 | 0.344 | 0.105 | +1 607, p 0.508 (dropped exp02 s1: +11 589) | not distinguishable |
| careless: E2HiL vs careless: HIL-SERL | 12 | 3 / 5 / 4 | 0 / 0 | −44 | 0.727 | 0.742 | −543, p 0.453 (dropped exp02 s1: +5 438) | not distinguishable |
| careful: E2HiL vs careful: HIL-SERL | 12 | 3 / 3 / 6 | 0 / 0 | +336 | 1.000 | 0.688 | −126, p 1.000 (dropped exp01 s0: +5 422) | not distinguishable |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 5 / 5 / 2 | 0 / 0 | +1 140 | 1.000 | 0.322 | +529, p 1.000 (dropped exp00 s1: +7 869) | not distinguishable |
| careless: imitate all vs careless: keep everything | 12 | 7 / 1 / 4 | 0 / 0 | +1 657 | 0.070 | 0.016 | +1 468, p 0.125 (dropped int02 s1: +3 741) | suggestive, not significant |
| careful: imitate all vs careful: keep everything | 12 | 6 / 2 / 4 | 0 / 0 | +1 086 | 0.289 | 0.055 | +814, p 0.453 (dropped int00 s1: +4 073) | not distinguishable |
| careless: keep everything vs careful: keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −1 176 | 0.070 | 0.039 | −984, p 0.125 (dropped exp02 s1: −3 291) | suggestive, not significant |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 3 / 2 / 7 | 0 / 0 | +68 | 1.000 | 0.812 | +277, p 0.625 (dropped exp00 s0: −2 227) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 1 / 3 / 8 | 0 / 0 | −486 | 0.625 | 0.625 | −210, p 1.000 (dropped int02 s1: −3 522) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 0 / 4 / 8 | 0 / 0 | −1 022 | 0.125 | 0.125 | −686, p 0.250 (dropped int02 s1: −4 719) | suggestive, not significant |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 2 / 2 / 8 | 0 / 0 | −271 | 1.000 | 1.000 | +418, p 1.000 (dropped int02 s1: −7 850) | not distinguishable |
| careless: AQI vs careless: asks 15 % + imitate all | 12 | 3 / 4 / 5 | 1 / 0 | −881 | 1.000 | 0.297 | −334, p 1.000 (dropped int02 s1: −6 906) | not distinguishable |
| careless: AQI vs careless: imitate, discard lowest 40 % | 12 | 4 / 3 / 5 | 1 / 0 | −734 | 1.000 | 0.688 | +115, p 0.688 (dropped int02 s1: −10 079) | not distinguishable |
| careful: AQI vs careful: HIL-SERL | 12 | 11 / 0 / 1 | 0 / 0 | +3 670 | < 0.001 | < 0.001 | +3 321, p 0.002 (dropped exp01 s0: +7 500) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careless: HIL-SERL | 12 | 6 / 2 / 4 | 0 / 0 | +1 934 | 0.289 | 0.148 | +1 337, p 0.453 (dropped exp02 s1: +8 503) | not distinguishable |

*The same comparisons with the ruler check* (first of two checkpoints in a row with at least 8 of 9 poses solved; every run has the same checkpoints, so equal values tie; *not converged* = never reached it):

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| careless: imitate, discard lowest 40 % vs careless: imitate all | 12 | 5 / 3 / 4 | 0 / 2 | +3 833 | 0.727 | 0.125 | +2 545, p 1.000 (dropped int00 s0: +18 000) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careless: imitate, random 40 % out | 12 | 8 / 1 / 3 | 0 / 2 | +4 667 | 0.039 | 0.023 | +3 636, p 0.070 (dropped int01 s0: +16 000) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate all vs careful: imitate all | 12 | 2 / 6 / 4 | 2 / 0 | −4 333 | 0.289 | 0.062 | −3 273, p 0.453 (dropped int00 s0: −16 000) | not distinguishable |
| careless: asks 15 % vs careless: keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −1 667 | 0.070 | 0.047 | −1 273, p 0.125 (dropped exp01 s1: −6 000) | suggestive, not significant |
| careless: asks 15 % vs careless: random requests | 12 | 9 / 2 / 1 | 0 / 0 | +2 833 | 0.065 | 0.016 | +2 364, p 0.109 (dropped int01 s1: +8 000) | suggestive, not significant |
| careless: AQI vs careless: HIL-SERL | 12 | 9 / 2 / 1 | 0 / 0 | +3 833 | 0.065 | 0.022 | +3 091, p 0.109 (dropped exp02 s1: +12 000) | suggestive, not significant |
| careless: E2HiL vs careless: HIL-SERL | 12 | 3 / 6 / 3 | 0 / 0 | +0 | 0.508 | 0.820 | −545, p 0.289 (dropped exp02 s1: +6 000) | not distinguishable |
| careful: E2HiL vs careful: HIL-SERL | 12 | 5 / 2 / 5 | 0 / 0 | +833 | 0.453 | 0.469 | +364, p 0.688 (dropped exp01 s0: +6 000) | not distinguishable |
| careless: E2HiL vs careless: E2HiL's mask only | 12 | 4 / 4 / 4 | 0 / 0 | +833 | 1.000 | 0.438 | +182, p 1.000 (dropped exp00 s1: +8 000) | not distinguishable |
| careless: imitate all vs careless: keep everything | 12 | 5 / 5 / 2 | 2 / 0 | −2 000 | 1.000 | 0.553 | −1 091, p 1.000 (dropped int00 s0: −12 000) | not distinguishable |
| careful: imitate all vs careful: keep everything | 12 | 7 / 2 / 3 | 0 / 0 | +1 000 | 0.180 | 0.148 | +727, p 0.289 (dropped int02 s0: +4 000) | suggestive, not significant |
| careless: keep everything vs careful: keep everything | 12 | 0 / 7 / 5 | 0 / 0 | −1 333 | 0.016 | 0.016 | −1 091, p 0.031 (dropped exp02 s1: −4 000) | consistent: holds pair by pair and without the most extreme pair |
| careless: imitate, perfect filter vs careless: imitate all | 12 | 7 / 1 / 4 | 0 / 2 | +4 167 | 0.070 | 0.031 | +3 273, p 0.125 (dropped int00 s0: +14 000) | suggestive, not significant |
| careless: imitate, discard lowest 40 % vs careless: imitate, perfect filter | 12 | 2 / 5 / 5 | 0 / 0 | −333 | 0.453 | 0.812 | +0, p 0.688 (dropped exp00 s1: −4 000) | not distinguishable |
| careless: imitate, discard lowest 40 % vs careful: imitate all | 12 | 2 / 5 / 5 | 0 / 0 | −500 | 0.453 | 0.453 | −364, p 0.688 (dropped exp00 s1: −2 000) | not distinguishable |
| careless: asks 15 % + imitate all vs careless: imitate all | 12 | 5 / 1 / 6 | 1 / 2 | +3 167 | 0.219 | 0.094 | +2 182, p 0.375 (dropped int00 s0: +14 000) | not distinguishable |
| careless: AQI vs careless: asks 15 % + imitate all | 12 | 2 / 5 / 5 | 0 / 1 | +500 | 0.453 | 0.594 | −909, p 0.219 (dropped int02 s1: +16 000) | not distinguishable |
| careless: AQI vs careless: imitate, discard lowest 40 % | 12 | 4 / 4 / 4 | 0 / 0 | −167 | 1.000 | 0.883 | +182, p 1.000 (dropped exp01 s0: −4 000) | not distinguishable |
| careful: AQI vs careful: HIL-SERL | 12 | 10 / 0 / 2 | 0 / 0 | +3 500 | 0.002 | 0.002 | +3 091, p 0.004 (dropped exp01 s0: +8 000) | consistent: holds pair by pair and without the most extreme pair |
| careless: keep everything vs careless: HIL-SERL | 12 | 7 / 2 / 3 | 0 / 0 | +2 167 | 0.180 | 0.094 | +1 636, p 0.289 (dropped exp02 s1: +8 000) | suggestive, not significant |

**Individual runs (cells)**, one row per operator and seed (*ruler per grid point*: one digit per checkpoint = poses solved out of 9, from the first environment-step checkpoint to the end; *help* = operator share of all training steps; *unaided in training* = share of the episodes in the last 6 000 steps solved without a takeover by the stochastic policy)

| run | tier | seed | AULC | success at the end | ruler per grid point | how it ended | steps to convergence | ruler check | help | takeovers | first success without help | unaided in training | final temperature | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `bc_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 066 | 5 066 | 4 000 | 48 % | 433 | 2 310 | 0 % | 0.0949 | 433 takeovers logged; 25 % careless |
| `bc_exp00_s1` | expert | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 6 731 | 6 731 | 4 000 | 54 % | 443 | 4 606 | 0 % | 0.0873 | 443 takeovers logged; 39 % careless |
| `bc_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 6 262 | 6 262 | ≤ 2 000 | 49 % | 394 | 4 252 | 0 % | 0.0842 | 394 takeovers logged; 42 % careless |
| `bc_exp01_s1` | expert | 1 | 90.0 % | 96.3 % | `4987999998` (2 000–20 000) | whole budget; would-be stop at 5 151 | 5 151 | 4 000 | 47 % | 386 | 2 765 | 0 % | 0.0842 | 386 takeovers logged; 40 % careless |
| `bc_exp02_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 245 | 7 245 | 4 000 | 46 % | 405 | 2 725 | 2 % | 0.0895 | 405 takeovers logged; 34 % careless |
| `bc_exp02_s1` | expert | 1 | 94.4 % | 100.0 % | `5899999999` (2 000–20 000) | whole budget; would-be stop at 5 258 | 5 258 | 4 000 | 52 % | 411 | 3 252 | 0 % | 0.0879 | 411 takeovers logged; 38 % careless |
| `bc_int00_s0` | intermediate | 0 | 66.7 % | 66.7 % | `0748779576` (2 000–20 000) | whole budget; would-be stop at 5 161 | 5 161 | not reached | 48 % | 253 | 1 860 | 0 % | 0.0673 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 253 takeovers logged; 45 % careless |
| `bc_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `1854999999` (2 000–20 000) | whole budget; would-be stop at 5 220 | 5 220 | 10 000 | 44 % | 233 | 2 806 | 4 % | 0.0725 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 233 takeovers logged; 43 % careless |
| `bc_int01_s0` | intermediate | 0 | 62.2 % | 88.9 % | `3346457996` (2 000–20 000) | whole budget; would-be stop at 10 477 | 10 477 | 16 000 | 38 % | 211 | 8 380 | 0 % | 0.0738 | 211 takeovers logged; 34 % careless |
| `bc_int01_s1` | intermediate | 1 | 82.2 % | 100.0 % | `0398999999` (2 000–20 000) | whole budget; would-be stop at 7 922 | 7 922 | 6 000 | 38 % | 205 | 5 898 | 7 % | 0.0726 | 205 takeovers logged; 37 % careless |
| `bc_int02_s0` | intermediate | 0 | 77.8 % | 92.6 % | `2279898898` (2 000–20 000) | whole budget; would-be stop at 5 167 | 5 167 | 8 000 | 44 % | 225 | 2 194 | 4 % | 0.0613 | 225 takeovers logged; 43 % careless |
| `bc_int02_s1` | intermediate | 1 | 66.7 % | 81.5 % | `0793667679` (2 000–20 000) | whole budget; would-be stop at 5 244 | 5 244 | not reached | 49 % | 243 | 2 588 | 0 % | 0.0606 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 243 takeovers logged; 57 % careless |
| `bc-discard_exp00_s0` | expert | 0 | 97.8 % | 100.0 % | `9799999999` (2 000–20 000) | whole budget; would-be stop at 7 289 | 7 289 | 6 000 | 43 % | 386 | 2 547 | 4 % | 0.1090 | 386 takeovers logged; 23 % careless; 149 dropped (40 % of them careless); by score_filter 149 |
| `bc-discard_exp00_s1` | expert | 1 | 95.6 % | 100.0 % | `8699999999` (2 000–20 000) | whole budget; would-be stop at 5 221 | 5 221 | 6 000 | 47 % | 385 | 2 955 | 0 % | 0.1020 | 385 takeovers logged; 38 % careless; 132 dropped (74 % of them careless); by score_filter 132 |
| `bc-discard_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 032 | 5 032 | ≤ 2 000 | 49 % | 406 | 2 001 | 0 % | 0.1062 | 406 takeovers logged; 42 % careless; 148 dropped (80 % of them careless); by score_filter 148 |
| `bc-discard_exp01_s1` | expert | 1 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 078 | 5 078 | 4 000 | 47 % | 392 | 2 825 | 0 % | 0.1032 | 392 takeovers logged; 40 % careless; 141 dropped (77 % of them careless); by score_filter 141 |
| `bc-discard_exp02_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 7 313 | 7 313 | 4 000 | 45 % | 385 | 1 865 | 3 % | 0.1074 | 385 takeovers logged; 35 % careless; 151 dropped (68 % of them careless); by score_filter 151 |
| `bc-discard_exp02_s1` | expert | 1 | 87.8 % | 92.6 % | `0999999898` (2 000–20 000) | whole budget; would-be stop at 5 635 | 5 635 | 4 000 | 44 % | 373 | 3 618 | 0 % | 0.1082 | 373 takeovers logged; 36 % careless; 135 dropped (73 % of them careless); by score_filter 135 |
| `bc-discard_int00_s0` | intermediate | 0 | 96.7 % | 100.0 % | `8997999999` (2 000–20 000) | whole budget; would-be stop at 5 017 | 5 017 | ≤ 2 000 | 41 % | 227 | 2 307 | 3 % | 0.0773 | 227 takeovers logged; 43 % careless; 84 dropped (67 % of them careless); by score_filter 84 |
| `bc-discard_int00_s1` | intermediate | 1 | 88.9 % | 100.0 % | `0998999999` (2 000–20 000) | whole budget; would-be stop at 6 417 | 6 417 | 4 000 | 42 % | 230 | 4 367 | 0 % | 0.0783 | 230 takeovers logged; 43 % careless; 87 dropped (70 % of them careless); by score_filter 87 |
| `bc-discard_int01_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 120 | 6 120 | 4 000 | 41 % | 233 | 4 042 | 0 % | 0.0755 | 233 takeovers logged; 32 % careless; 83 dropped (57 % of them careless); by score_filter 83 |
| `bc-discard_int01_s1` | intermediate | 1 | 82.2 % | 100.0 % | `0687989999` (2 000–20 000) | whole budget; would-be stop at 9 542 | 9 542 | 10 000 | 45 % | 223 | 5 200 | 15 % | 0.0710 | 223 takeovers logged; 35 % careless; 86 dropped (64 % of them careless); by score_filter 86 |
| `bc-discard_int02_s0` | intermediate | 0 | 87.8 % | 96.3 % | `3988889899` (2 000–20 000) | whole budget; would-be stop at 7 332 | 7 332 | 4 000 | 41 % | 222 | 2 700 | 0 % | 0.0600 | 222 takeovers logged; 42 % careless; 94 dropped (66 % of them careless); by score_filter 94 |
| `bc-discard_int02_s1` | intermediate | 1 | 87.8 % | 92.6 % | `3699999898` (2 000–20 000) | whole budget; would-be stop at 9 921 | 9 921 | 6 000 | 41 % | 221 | 3 488 | 14 % | 0.0682 | 221 takeovers logged; 55 % careless; 90 dropped (73 % of them careless); by score_filter 90 |
| `bc-random_exp00_s0` | expert | 0 | 75.6 % | 100.0 % | `0188789999` (2 000–20 000) | whole budget; would-be stop at 8 834 | 8 834 | 6 000 | 49 % | 406 | 6 737 | 0 % | 0.0902 | 406 takeovers logged; 23 % careless; 169 dropped (22 % of them careless); by random_filter 169 |
| `bc-random_exp00_s1` | expert | 1 | 85.6 % | 100.0 % | `0699989999` (2 000–20 000) | whole budget; would-be stop at 7 165 | 7 165 | 6 000 | 49 % | 398 | 3 102 | 5 % | 0.0756 | 398 takeovers logged; 38 % careless; 166 dropped (42 % of them careless); by random_filter 166 |
| `bc-random_exp01_s0` | expert | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 7 375 | 7 375 | 4 000 | 45 % | 367 | 3 121 | 2 % | 0.0760 | 367 takeovers logged; 41 % careless; 155 dropped (36 % of them careless); by random_filter 155 |
| `bc-random_exp01_s1` | expert | 1 | 88.9 % | 92.6 % | `1999999988` (2 000–20 000) | whole budget; would-be stop at 7 109 | 7 109 | 4 000 | 49 % | 391 | 2 262 | 0 % | 0.0736 | 391 takeovers logged; 40 % careless; 164 dropped (39 % of them careless); by random_filter 164 |
| `bc-random_exp02_s0` | expert | 0 | 84.4 % | 100.0 % | `6179899999` (2 000–20 000) | whole budget; would-be stop at 7 397 | 7 397 | 8 000 | 45 % | 372 | 2 106 | 0 % | 0.0778 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 372 takeovers logged; 35 % careless; 155 dropped (40 % of them careless); by random_filter 155 |
| `bc-random_exp02_s1` | expert | 1 | 84.4 % | 100.0 % | `0979699999` (2 000–20 000) | whole budget; would-be stop at 5 844 | 5 844 | 12 000 | 50 % | 413 | 3 810 | 0 % | 0.0857 | 413 takeovers logged; 38 % careless; 172 dropped (34 % of them careless); by random_filter 172 |
| `bc-random_int00_s0` | intermediate | 0 | 88.9 % | 100.0 % | `1899998999` (2 000–20 000) | whole budget; would-be stop at 7 262 | 7 262 | 4 000 | 49 % | 253 | 2 291 | 0 % | 0.0623 | 253 takeovers logged; 45 % careless; 107 dropped (42 % of them careless); by random_filter 107 |
| `bc-random_int00_s1` | intermediate | 1 | 62.2 % | 77.8 % | `6014798867` (2 000–20 000) | whole budget; would-be stop at 11 865 | 11 865 | 12 000 | 39 % | 206 | 2 263 | 0 % | 0.0628 | falls back after learning (2 checkpoints at least 4 poses below the best so far); 206 takeovers logged; 41 % careless; 91 dropped (42 % of them careless); by random_filter 91 |
| `bc-random_int01_s0` | intermediate | 0 | 47.8 % | 74.1 % | `0211667767` (2 000–20 000) | whole budget; no would-be stop | not converged (> 20 000) | not reached | 40 % | 207 | – | 0 % | 0.0554 | no success without help in training; 207 takeovers logged; 34 % careless; 91 dropped (35 % of them careless); by random_filter 91 |
| `bc-random_int01_s1` | intermediate | 1 | 94.4 % | 96.3 % | `9798899998` (2 000–20 000) | whole budget; would-be stop at 10 010 | 10 010 | 6 000 | 43 % | 233 | 3 594 | 0 % | 0.0650 | 233 takeovers logged; 36 % careless; 100 dropped (35 % of them careless); by random_filter 100 |
| `bc-random_int02_s0` | intermediate | 0 | 87.8 % | 100.0 % | `7947889999` (2 000–20 000) | whole budget; would-be stop at 7 695 | 7 695 | 10 000 | 38 % | 211 | 3 479 | 6 % | 0.0567 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 211 takeovers logged; 42 % careless; 93 dropped (51 % of them careless); by random_filter 93 |
| `bc-random_int02_s1` | intermediate | 1 | 41.1 % | 70.4 % | `0214065487` (2 000–20 000) | whole budget; would-be stop at 6 615 | 6 615 | not reached | 50 % | 255 | 4 529 | 0 % | 0.0539 | 255 takeovers logged; 54 % careless; 107 dropped (55 % of them careless); by random_filter 107 |
| `careful/bc_exp00_s0` | expert | 0 | 92.2 % | 100.0 % | `5699999999` (2 000–20 000) | whole budget; would-be stop at 7 050 | 7 050 | 6 000 | 40 % | 422 | 2 647 | 0 % | 0.1079 | 422 takeovers logged |
| `careful/bc_exp00_s1` | expert | 1 | 95.6 % | 100.0 % | `5999999999` (2 000–20 000) | whole budget; would-be stop at 5 054 | 5 054 | 4 000 | 40 % | 422 | 1 597 | 2 % | 0.1112 | 422 takeovers logged |
| `careful/bc_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 150 | 5 150 | ≤ 2 000 | 34 % | 389 | 2 251 | 2 % | 0.1130 | 389 takeovers logged |
| `careful/bc_exp01_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 305 | 5 305 | ≤ 2 000 | 39 % | 421 | 3 253 | 0 % | 0.1129 | 421 takeovers logged |
| `careful/bc_exp02_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 126 | 7 126 | 4 000 | 37 % | 402 | 2 359 | 0 % | 0.1135 | 402 takeovers logged |
| `careful/bc_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 015 | 5 015 | 4 000 | 37 % | 414 | 2 394 | 0 % | 0.1150 | 414 takeovers logged |
| `careful/bc_int00_s0` | intermediate | 0 | 87.8 % | 96.3 % | `0899999899` (2 000–20 000) | whole budget; would-be stop at 5 132 | 5 132 | 4 000 | 37 % | 239 | 1 872 | 3 % | 0.0880 | 239 takeovers logged |
| `careful/bc_int00_s1` | intermediate | 1 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 5 124 | 5 124 | 6 000 | 39 % | 251 | 3 096 | 0 % | 0.0870 | 251 takeovers logged |
| `careful/bc_int01_s0` | intermediate | 0 | 95.6 % | 92.6 % | `7999999799` (2 000–20 000) | whole budget; would-be stop at 5 137 | 5 137 | 4 000 | 37 % | 243 | 1 614 | 4 % | 0.0891 | 243 takeovers logged |
| `careful/bc_int01_s1` | intermediate | 1 | 83.3 % | 100.0 % | `0678999999` (2 000–20 000) | whole budget; would-be stop at 7 277 | 7 277 | 8 000 | 38 % | 227 | 1 694 | 6 % | 0.0884 | 227 takeovers logged |
| `careful/bc_int02_s0` | intermediate | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 076 | 5 076 | ≤ 2 000 | 41 % | 237 | 3 020 | 3 % | 0.0818 | 237 takeovers logged |
| `careful/bc_int02_s1` | intermediate | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 202 | 5 202 | 4 000 | 41 % | 237 | 2 375 | 0 % | 0.0845 | 237 takeovers logged |
| `keepall_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 428 | 5 428 | 4 000 | 42 % | 378 | 3 137 | 81 % | 0.0006 | 378 takeovers logged; 23 % careless |
| `keepall_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 398 | 8 398 | 6 000 | 53 % | 403 | 6 382 | 68 % | 0.0007 | 403 takeovers logged; 39 % careless |
| `keepall_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 7 618 | 7 618 | 4 000 | 49 % | 390 | 3 400 | 71 % | 0.0007 | 390 takeovers logged; 42 % careless |
| `keepall_exp01_s1` | expert | 1 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 5 265 | 5 265 | 4 000 | 53 % | 438 | 3 240 | 60 % | 0.0007 | 438 takeovers logged; 42 % careless |
| `keepall_exp02_s0` | expert | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 240 | 7 240 | 6 000 | 49 % | 380 | 5 178 | 68 % | 0.0007 | 380 takeovers logged; 35 % careless |
| `keepall_exp02_s1` | expert | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 310 | 8 310 | 8 000 | 53 % | 408 | 6 269 | 62 % | 0.0009 | 408 takeovers logged; 38 % careless |
| `keepall_int00_s0` | intermediate | 0 | 71.1 % | 100.0 % | `0019999999` (2 000–20 000) | whole budget; would-be stop at 8 897 | 8 897 | 8 000 | 33 % | 171 | 6 895 | 92 % | 0.0006 | 171 takeovers logged; 39 % careless |
| `keepall_int00_s1` | intermediate | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 8 636 | 8 636 | 8 000 | 26 % | 158 | 6 607 | 94 % | 0.0006 | 158 takeovers logged; 38 % careless |
| `keepall_int01_s0` | intermediate | 0 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 9 218 | 9 218 | 8 000 | 30 % | 162 | 7 198 | 92 % | 0.0006 | 162 takeovers logged; 31 % careless |
| `keepall_int01_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 8 208 | 8 208 | 8 000 | 27 % | 148 | 6 199 | 96 % | 0.0007 | 148 takeovers logged; 32 % careless |
| `keepall_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 588 | 8 588 | 6 000 | 34 % | 167 | 6 571 | 93 % | 0.0006 | 167 takeovers logged; 40 % careless |
| `keepall_int02_s1` | intermediate | 1 | 75.6 % | 100.0 % | `1049999999` (2 000–20 000) | whole budget; would-be stop at 8 985 | 8 985 | 8 000 | 35 % | 168 | 6 944 | 92 % | 0.0006 | 168 takeovers logged; 56 % careless |
| `asks-15_exp00_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 901 | 7 901 | 6 000 | 46 % | 672 | 5 883 | 24 % | 0.0006 | 672 takeovers logged; 81 % requested; 31 % careless |
| `asks-15_exp00_s1` | expert | 1 | 61.1 % | 100.0 % | `0100999999` (2 000–20 000) | whole budget; would-be stop at 10 572 | 10 572 | 10 000 | 40 % | 539 | 8 526 | 40 % | 0.0008 | 539 takeovers logged; 81 % requested; 36 % careless |
| `asks-15_exp01_s0` | expert | 0 | 80.0 % | 96.3 % | `1099999989` (2 000–20 000) | whole budget; would-be stop at 9 259 | 9 259 | 6 000 | 45 % | 607 | 5 216 | 20 % | 0.0006 | 607 takeovers logged; 82 % requested; 42 % careless |
| `asks-15_exp01_s1` | expert | 1 | 62.2 % | 100.0 % | `0011999999` (2 000–20 000) | whole budget; would-be stop at 9 292 | 9 292 | 10 000 | 46 % | 583 | 7 115 | 40 % | 0.0007 | 583 takeovers logged; 80 % requested; 45 % careless |
| `asks-15_exp02_s0` | expert | 0 | 75.6 % | 100.0 % | `0159899999` (2 000–20 000) | whole budget; would-be stop at 10 824 | 10 824 | 8 000 | 44 % | 590 | 4 583 | 22 % | 0.0007 | 590 takeovers logged; 84 % requested; 38 % careless |
| `asks-15_exp02_s1` | expert | 1 | 78.9 % | 100.0 % | `0099899999` (2 000–20 000) | whole budget; would-be stop at 8 121 | 8 121 | 6 000 | 43 % | 546 | 3 966 | 40 % | 0.0007 | 546 takeovers logged; 79 % requested; 40 % careless |
| `asks-15_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0029799999` (2 000–20 000) | whole budget; would-be stop at 8 513 | 8 513 | 12 000 | 34 % | 336 | 6 512 | 72 % | 0.0006 | 336 takeovers logged; 44 % requested; 48 % careless |
| `asks-15_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0018999999` (2 000–20 000) | whole budget; would-be stop at 7 324 | 7 324 | 8 000 | 32 % | 316 | 5 316 | 75 % | 0.0006 | 316 takeovers logged; 41 % requested; 40 % careless |
| `asks-15_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0207999999` (2 000–20 000) | whole budget; would-be stop at 10 649 | 10 649 | 10 000 | 33 % | 292 | 8 588 | 69 % | 0.0007 | 292 takeovers logged; 46 % requested; 36 % careless |
| `asks-15_int01_s1` | intermediate | 1 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 9 922 | 9 922 | 8 000 | 32 % | 313 | 5 887 | 73 % | 0.0006 | 313 takeovers logged; 41 % requested; 35 % careless |
| `asks-15_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 791 | 7 791 | 6 000 | 33 % | 311 | 5 783 | 78 % | 0.0007 | 311 takeovers logged; 50 % requested; 44 % careless |
| `asks-15_int02_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0038999999` (2 000–20 000) | whole budget; would-be stop at 9 494 | 9 494 | 8 000 | 34 % | 290 | 5 473 | 78 % | 0.0007 | 290 takeovers logged; 43 % requested; 50 % careless |
| `random-15_exp00_s0` | expert | 0 | 72.2 % | 100.0 % | `0209999999` (2 000–20 000) | whole budget; would-be stop at 10 051 | 10 051 | 8 000 | 27 % | 482 | 8 039 | 59 % | 0.0007 | 482 takeovers logged; 86 % requested; 25 % careless |
| `random-15_exp00_s1` | expert | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 018 | 10 018 | 8 000 | 27 % | 470 | 7 992 | 54 % | 0.0008 | 470 takeovers logged; 86 % requested; 37 % careless |
| `random-15_exp01_s0` | expert | 0 | 71.1 % | 100.0 % | `0109999999` (2 000–20 000) | whole budget; would-be stop at 9 868; retried: the first attempt diverged (NaN within 100 learner steps) | 9 868 | 8 000 | 27 % | 467 | 7 865 | 63 % | 0.0007 | 467 takeovers logged; 87 % requested; 40 % careless |
| `random-15_exp01_s1` | expert | 1 | 47.8 % | 100.0 % | `0000079999` (2 000–20 000) | whole budget; would-be stop at 14 022 | 14 022 | 14 000 | 27 % | 463 | 12 013 | 53 % | 0.0009 | 463 takeovers logged; 90 % requested; 43 % careless |
| `random-15_exp02_s0` | expert | 0 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 9 529 | 9 529 | 8 000 | 27 % | 467 | 7 524 | 60 % | 0.0006 | 467 takeovers logged; 87 % requested; 35 % careless |
| `random-15_exp02_s1` | expert | 1 | 60.0 % | 100.0 % | `0000999999` (2 000–20 000) | whole budget; would-be stop at 10 897 | 10 897 | 10 000 | 27 % | 481 | 8 889 | 59 % | 0.0007 | 481 takeovers logged; 86 % requested; 40 % careless |
| `random-15_int00_s0` | intermediate | 0 | 60.0 % | 100.0 % | `0000999999` (2 000–20 000) | whole budget; would-be stop at 14 098 | 14 098 | 10 000 | 22 % | 316 | 5 762 | 79 % | 0.0007 | 316 takeovers logged; 50 % requested; 48 % careless |
| `random-15_int00_s1` | intermediate | 1 | 47.8 % | 100.0 % | `0000079999` (2 000–20 000) | whole budget; would-be stop at 13 672 | 13 672 | 14 000 | 22 % | 324 | 11 610 | 66 % | 0.0005 | 324 takeovers logged; 56 % requested; 41 % careless |
| `random-15_int01_s0` | intermediate | 0 | 61.1 % | 100.0 % | `0005599999` (2 000–20 000) | whole budget; would-be stop at 10 847 | 10 847 | 12 000 | 22 % | 333 | 8 796 | 75 % | 0.0006 | 333 takeovers logged; 55 % requested; 40 % careless |
| `random-15_int01_s1` | intermediate | 1 | 30.0 % | 100.0 % | `0000000999` (2 000–20 000) | whole budget; would-be stop at 17 185 | 17 185 | 16 000 | 22 % | 329 | 15 140 | 66 % | 0.0005 | 329 takeovers logged; 59 % requested; 35 % careless |
| `random-15_int02_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0105999999` (2 000–20 000) | whole budget; would-be stop at 9 432; retried: the first attempt diverged (NaN within 100 learner steps) | 9 432 | 10 000 | 22 % | 314 | 7 429 | 79 % | 0.0006 | 314 takeovers logged; 47 % requested; 45 % careless |
| `random-15_int02_s1` | intermediate | 1 | 47.8 % | 96.3 % | `0000359899` (2 000–20 000) | whole budget; would-be stop at 13 356 | 13 356 | 14 000 | 23 % | 300 | 11 327 | 79 % | 0.0006 | 300 takeovers logged; 47 % requested; 49 % careless |
| `hilserl_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 6 111 | 6 111 | 6 000 | 51 % | 424 | 4 108 | 64 % | 0.0007 |  |
| `hilserl_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `1098999999` (2 000–20 000) | whole budget; would-be stop at 9 206 | 9 206 | 6 000 | 55 % | 416 | 7 100 | 54 % | 0.0008 |  |
| `hilserl_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 048 | 5 048 | 4 000 | 50 % | 413 | 2 784 | 72 % | 0.0007 |  |
| `hilserl_exp01_s1` | expert | 1 | 73.3 % | 100.0 % | `0408999999` (2 000–20 000) | whole budget; would-be stop at 11 224 | 11 224 | 8 000 | 46 % | 371 | 7 213 | 67 % | 0.0008 |  |
| `hilserl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 841 | 8 841 | 6 000 | 49 % | 415 | 4 823 | 69 % | 0.0007 |  |
| `hilserl_exp02_s1` | expert | 1 | 34.4 % | 100.0 % | `0000040999` (2 000–20 000) | whole budget; would-be stop at 16 813 | 16 813 | 16 000 | 41 % | 335 | 14 763 | 45 % | 0.0009 |  |
| `hilserl_int00_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 598 | 6 598 | 4 000 | 28 % | 157 | 4 527 | 96 % | 0.0007 |  |
| `hilserl_int00_s1` | intermediate | 1 | 50.0 % | 100.0 % | `0500094999` (2 000–20 000) | whole budget; would-be stop at 14 596 | 14 596 | 16 000 | 49 % | 232 | 3 955 | 74 % | 0.0009 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl_int01_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0006999999` (2 000–20 000) | whole budget; would-be stop at 9 492 | 9 492 | 10 000 | 27 % | 148 | 7 486 | 89 % | 0.0007 |  |
| `hilserl_int01_s1` | intermediate | 1 | 61.1 % | 100.0 % | `0005599999` (2 000–20 000) | whole budget; would-be stop at 9 558 | 9 558 | 12 000 | 41 % | 200 | 7 534 | 87 % | 0.0008 |  |
| `hilserl_int02_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 820 | 7 820 | 4 000 | 30 % | 156 | 3 811 | 94 % | 0.0007 |  |
| `hilserl_int02_s1` | intermediate | 1 | 61.1 % | 100.0 % | `0005599999` (2 000–20 000) | whole budget; would-be stop at 12 693 | 12 693 | 12 000 | 39 % | 188 | 10 685 | 90 % | 0.0008 |  |
| `aqi_exp00_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 562 | 5 562 | 4 000 | 43 % | 468 | 3 544 | 0 % | 0.1189 | 468 takeovers logged; 89 % requested; 25 % careless; 182 dropped (51 % of them careless); by score_filter 182 |
| `aqi_exp00_s1` | expert | 1 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 113 | 5 113 | 4 000 | 41 % | 428 | 2 612 | 0 % | 0.1167 | 428 takeovers logged; 93 % requested; 38 % careless; 157 dropped (76 % of them careless); by score_filter 157 |
| `aqi_exp01_s0` | expert | 0 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 5 282 | 5 282 | 6 000 | 34 % | 354 | 2 803 | 2 % | 0.1208 | 354 takeovers logged; 88 % requested; 41 % careless; 117 dropped (74 % of them careless); by score_filter 117 |
| `aqi_exp01_s1` | expert | 1 | 92.2 % | 100.0 % | `3899999999` (2 000–20 000) | whole budget; would-be stop at 5 253 | 5 253 | 4 000 | 37 % | 386 | 2 981 | 0 % | 0.1175 | 386 takeovers logged; 89 % requested; 40 % careless; 144 dropped (78 % of them careless); by score_filter 144 |
| `aqi_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 137 | 5 137 | 4 000 | 41 % | 433 | 1 948 | 0 % | 0.1276 | 433 takeovers logged; 89 % requested; 35 % careless; 162 dropped (72 % of them careless); by score_filter 162 |
| `aqi_exp02_s1` | expert | 1 | 96.7 % | 100.0 % | `7999989999` (2 000–20 000) | whole budget; would-be stop at 5 224 | 5 224 | 4 000 | 40 % | 408 | 2 487 | 0 % | 0.1215 | 408 takeovers logged; 89 % requested; 38 % careless; 155 dropped (74 % of them careless); by score_filter 155 |
| `aqi_int00_s0` | intermediate | 0 | 85.6 % | 92.6 % | `0989899979` (2 000–20 000) | whole budget; would-be stop at 8 881 | 8 881 | 4 000 | 30 % | 204 | 4 577 | 0 % | 0.0985 | 204 takeovers logged; 53 % requested; 41 % careless; 69 dropped (54 % of them careless); by score_filter 69 |
| `aqi_int00_s1` | intermediate | 1 | 84.4 % | 88.9 % | `3989878879` (2 000–20 000) | whole budget; would-be stop at 6 654 | 6 654 | 4 000 | 28 % | 202 | 4 599 | 0 % | 0.1056 | 202 takeovers logged; 50 % requested; 40 % careless; 77 dropped (51 % of them careless); by score_filter 77 |
| `aqi_int01_s0` | intermediate | 0 | 72.2 % | 96.3 % | `0278886899` (2 000–20 000) | whole budget; would-be stop at 11 493 | 11 493 | 8 000 | 25 % | 183 | 7 120 | 0 % | 0.0861 | 183 takeovers logged; 57 % requested; 34 % careless; 48 dropped (29 % of them careless); by score_filter 48 |
| `aqi_int01_s1` | intermediate | 1 | 84.4 % | 85.2 % | `2799989968` (2 000–20 000) | whole budget; would-be stop at 5 037 | 5 037 | 6 000 | 30 % | 195 | 2 712 | 0 % | 0.0992 | 195 takeovers logged; 57 % requested; 34 % careless; 75 dropped (36 % of them careless); by score_filter 75 |
| `aqi_int02_s0` | intermediate | 0 | 85.6 % | 85.2 % | `4799988977` (2 000–20 000) | whole budget; would-be stop at 5 094 | 5 094 | 6 000 | 35 % | 228 | 1 969 | 0 % | 0.0940 | 228 takeovers logged; 54 % requested; 43 % careless; 88 dropped (57 % of them careless); by score_filter 88 |
| `aqi_int02_s1` | intermediate | 1 | 91.1 % | 96.3 % | `5989799989` (2 000–20 000) | whole budget; no would-be stop | not converged (> 20 000) | 4 000 | 32 % | 200 | – | 0 % | 0.0883 | no success without help in training; 200 takeovers logged; 49 % requested; 53 % careless; 62 dropped (71 % of them careless); by score_filter 62 |
| `e2hil_exp00_s0` | expert | 0 | 78.9 % | 100.0 % | `0179999999` (2 000–20 000) | whole budget; would-be stop at 7 397 | 7 397 | 8 000 | 52 % | 418 | 5 385 | 62 % | 0.0008 |  |
| `e2hil_exp00_s1` | expert | 1 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 9 164 | 9 164 | 8 000 | 55 % | 445 | 1 753 | 57 % | 0.0008 |  |
| `e2hil_exp01_s0` | expert | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 8 512 | 8 512 | 6 000 | 53 % | 412 | 4 220 | 56 % | 0.0007 |  |
| `e2hil_exp01_s1` | expert | 1 | 72.2 % | 85.2 % | `0169899599` (2 000–20 000) | whole budget; would-be stop at 9 315 | 9 315 | 8 000 | 56 % | 406 | 1 516 | 45 % | 0.0008 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `e2hil_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 173 | 8 173 | 6 000 | 57 % | 457 | 6 028 | 54 % | 0.0007 |  |
| `e2hil_exp02_s1` | expert | 1 | 66.7 % | 100.0 % | `0006999999` (2 000–20 000) | whole budget; would-be stop at 11 375 | 11 375 | 10 000 | 52 % | 389 | 9 302 | 48 % | 0.0009 |  |
| `e2hil_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 740 | 8 740 | 6 000 | 33 % | 203 | 4 725 | 87 % | 0.0007 |  |
| `e2hil_int00_s1` | intermediate | 1 | 58.9 % | 100.0 % | `0000899999` (2 000–20 000) | whole budget; would-be stop at 12 726 | 12 726 | 10 000 | 36 % | 194 | 8 485 | 89 % | 0.0007 |  |
| `e2hil_int01_s0` | intermediate | 0 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 9 126 | 9 126 | 8 000 | 31 % | 171 | 7 020 | 91 % | 0.0007 |  |
| `e2hil_int01_s1` | intermediate | 1 | 63.3 % | 100.0 % | `0006699999` (2 000–20 000) | whole budget; would-be stop at 9 857 | 9 857 | 12 000 | 38 % | 197 | 7 838 | 78 % | 0.0008 |  |
| `e2hil_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `3079999999` (2 000–20 000) | whole budget; would-be stop at 10 293 | 10 293 | 8 000 | 32 % | 172 | 6 198 | 92 % | 0.0007 |  |
| `e2hil_int02_s1` | intermediate | 1 | 48.9 % | 100.0 % | `0001169999` (2 000–20 000) | whole budget; would-be stop at 13 853 | 13 853 | 14 000 | 46 % | 220 | 11 766 | 75 % | 0.0008 |  |
| `careful/hilserl_exp00_s0` | expert | 0 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 6 652 | 6 652 | 6 000 | 43 % | 404 | 4 651 | 69 % | 0.0006 |  |
| `careful/hilserl_exp00_s1` | expert | 1 | 61.1 % | 100.0 % | `0001999999` (2 000–20 000) | whole budget; would-be stop at 11 239 | 11 239 | 10 000 | 42 % | 380 | 9 232 | 64 % | 0.0008 |  |
| `careful/hilserl_exp01_s0` | expert | 0 | 52.2 % | 100.0 % | `0200099999` (2 000–20 000) | whole budget; would-be stop at 12 507 | 12 507 | 12 000 | 46 % | 424 | 10 489 | 60 % | 0.0008 |  |
| `careful/hilserl_exp01_s1` | expert | 1 | 72.2 % | 100.0 % | `1019999999` (2 000–20 000) | whole budget; would-be stop at 9 788 | 9 788 | 8 000 | 51 % | 451 | 7 746 | 44 % | 0.0008 |  |
| `careful/hilserl_exp02_s0` | expert | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 557 | 8 557 | 8 000 | 39 % | 406 | 6 556 | 69 % | 0.0007 |  |
| `careful/hilserl_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 290 | 6 290 | 6 000 | 47 % | 441 | 4 273 | 68 % | 0.0006 |  |
| `careful/hilserl_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 676 | 8 676 | 6 000 | 23 % | 154 | 4 645 | 96 % | 0.0006 |  |
| `careful/hilserl_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 684 | 10 684 | 8 000 | 28 % | 171 | 6 609 | 91 % | 0.0008 |  |
| `careful/hilserl_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 872; retried: the first attempt diverged (NaN within 100 learner steps) | 7 872 | 6 000 | 29 % | 170 | 3 847 | 94 % | 0.0007 |  |
| `careful/hilserl_int01_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 791 | 9 791 | 8 000 | 26 % | 146 | 5 775 | 94 % | 0.0008 |  |
| `careful/hilserl_int02_s0` | intermediate | 0 | 78.9 % | 96.3 % | `0099999899` (2 000–20 000) | whole budget; would-be stop at 7 467 | 7 467 | 6 000 | 26 % | 150 | 3 419 | 97 % | 0.0006 |  |
| `careful/hilserl_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 736 | 8 736 | 8 000 | 31 % | 171 | 6 533 | 93 % | 0.0007 |  |
| `careful/e2hil_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 564 | 6 564 | 4 000 | 41 % | 409 | 4 519 | 70 % | 0.0007 |  |
| `careful/e2hil_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0098989999` (2 000–20 000) | whole budget; would-be stop at 8 326 | 8 326 | 6 000 | 39 % | 405 | 6 326 | 65 % | 0.0006 |  |
| `careful/e2hil_exp01_s0` | expert | 0 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 7 085 | 7 085 | 6 000 | 42 % | 406 | 4 981 | 59 % | 0.0007 |  |
| `careful/e2hil_exp01_s1` | expert | 1 | 50.0 % | 100.0 % | `0004059999` (2 000–20 000) | whole budget; would-be stop at 13 828 | 13 828 | 14 000 | 43 % | 387 | 11 759 | 62 % | 0.0007 |  |
| `careful/e2hil_exp02_s0` | expert | 0 | 73.3 % | 48.1 % | `0899999409` (2 000–20 000) | whole budget; would-be stop at 5 423 | 5 423 | 4 000 | 48 % | 465 | 3 411 | 42 % | 0.0007 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `careful/e2hil_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 314 | 8 314 | 6 000 | 50 % | 452 | 6 238 | 60 % | 0.0007 |  |
| `careful/e2hil_int00_s0` | intermediate | 0 | 88.9 % | 100.0 % | `0999989999` (2 000–20 000) | whole budget; would-be stop at 7 720; retried: the first attempt diverged (NaN within 100 learner steps) | 7 720 | 4 000 | 29 % | 181 | 5 701 | 94 % | 0.0007 |  |
| `careful/e2hil_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 864 | 10 864 | 8 000 | 29 % | 175 | 6 792 | 91 % | 0.0008 |  |
| `careful/e2hil_int01_s0` | intermediate | 0 | 74.4 % | 100.0 % | `4009999999` (2 000–20 000) | whole budget; would-be stop at 10 361 | 10 361 | 8 000 | 24 % | 153 | 6 311 | 94 % | 0.0007 |  |
| `careful/e2hil_int01_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 044 | 9 044 | 8 000 | 31 % | 184 | 6 991 | 94 % | 0.0007 |  |
| `careful/e2hil_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 616 | 7 616 | 6 000 | 24 % | 139 | 5 595 | 97 % | 0.0007 |  |
| `careful/e2hil_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 077 | 9 077 | 8 000 | 33 % | 176 | 7 005 | 94 % | 0.0006 |  |
| `e2hil-mean_exp00_s0` | expert | 0 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 6 592 | 6 592 | 4 000 | 49 % | 427 | 4 563 | 72 % | 0.0007 |  |
| `e2hil-mean_exp00_s1` | expert | 1 | 34.4 % | 100.0 % | `0000004999` (2 000–20 000) | whole budget; would-be stop at 17 033 | 17 033 | 16 000 | 58 % | 391 | 15 015 | 61 % | 0.0008 |  |
| `e2hil-mean_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 966 | 6 966 | 6 000 | 48 % | 424 | 4 871 | 65 % | 0.0007 |  |
| `e2hil-mean_exp01_s1` | expert | 1 | 45.6 % | 100.0 % | `0000059999` (2 000–20 000) | whole budget; would-be stop at 14 193 | 14 193 | 14 000 | 57 % | 416 | 12 159 | 53 % | 0.0008 |  |
| `e2hil-mean_exp02_s0` | expert | 0 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 6 892 | 6 892 | 6 000 | 49 % | 433 | 4 887 | 61 % | 0.0008 |  |
| `e2hil-mean_exp02_s1` | expert | 1 | 78.9 % | 96.3 % | `0099999989` (2 000–20 000) | whole budget; would-be stop at 7 912 | 7 912 | 6 000 | 55 % | 420 | 5 829 | 56 % | 0.0008 |  |
| `e2hil-mean_int00_s0` | intermediate | 0 | 61.1 % | 100.0 % | `0020899999` (2 000–20 000) | whole budget; would-be stop at 14 277 | 14 277 | 10 000 | 30 % | 168 | 8 108 | 90 % | 0.0007 |  |
| `e2hil-mean_int00_s1` | intermediate | 1 | 42.2 % | 100.0 % | `0000209999` (2 000–20 000) | whole budget; would-be stop at 15 251 | 15 251 | 14 000 | 38 % | 199 | 11 106 | 76 % | 0.0009 |  |
| `e2hil-mean_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 204 | 9 204 | 6 000 | 33 % | 197 | 2 885 | 90 % | 0.0007 |  |
| `e2hil-mean_int01_s1` | intermediate | 1 | 63.3 % | 100.0 % | `0005799999` (2 000–20 000) | whole budget; would-be stop at 14 165 | 14 165 | 12 000 | 42 % | 208 | 10 090 | 89 % | 0.0008 |  |
| `e2hil-mean_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 347 | 7 347 | 6 000 | 31 % | 160 | 3 211 | 94 % | 0.0007 |  |
| `e2hil-mean_int02_s1` | intermediate | 1 | 44.4 % | 100.0 % | `0000319999` (2 000–20 000) | whole budget; would-be stop at 12 383 | 12 383 | 14 000 | 42 % | 196 | 10 173 | 88 % | 0.0008 |  |
| `careful/keepall_exp00_s0` | expert | 0 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 042 | 5 042 | 4 000 | 39 % | 399 | 2 636 | 75 % | 0.0006 | 399 takeovers logged |
| `careful/keepall_exp00_s1` | expert | 1 | 80.0 % | 70.4 % | `0899999919` (2 000–20 000) | whole budget; would-be stop at 7 171 | 7 171 | 4 000 | 45 % | 382 | 2 592 | 65 % | 0.0008 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 382 takeovers logged |
| `careful/keepall_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 515 | 5 515 | 4 000 | 46 % | 430 | 3 501 | 66 % | 0.0007 | 430 takeovers logged |
| `careful/keepall_exp01_s1` | expert | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 154 | 5 154 | 4 000 | 47 % | 430 | 2 824 | 59 % | 0.0007 | 430 takeovers logged |
| `careful/keepall_exp02_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 619 | 5 619 | 4 000 | 49 % | 476 | 3 611 | 59 % | 0.0007 | best window and last checkpoint differ by 89 pp; falls back after learning (1 checkpoint at least 4 poses below the best so far); 476 takeovers logged |
| `careful/keepall_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `1989999999` (2 000–20 000) | whole budget; would-be stop at 5 019 | 5 019 | 4 000 | 47 % | 428 | 1 696 | 71 % | 0.0007 | 428 takeovers logged |
| `careful/keepall_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 106 | 6 106 | 6 000 | 25 % | 152 | 4 100 | 96 % | 0.0007 | 152 takeovers logged |
| `careful/keepall_int00_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 197 | 9 197 | 8 000 | 28 % | 168 | 7 166 | 95 % | 0.0007 | 168 takeovers logged |
| `careful/keepall_int01_s0` | intermediate | 0 | 91.1 % | 100.0 % | `6499999999` (2 000–20 000) | whole budget; would-be stop at 6 654 | 6 654 | 6 000 | 20 % | 128 | 4 646 | 96 % | 0.0007 | 128 takeovers logged |
| `careful/keepall_int01_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0288999999` (2 000–20 000) | whole budget; would-be stop at 9 718 | 9 718 | 6 000 | 25 % | 162 | 5 676 | 94 % | 0.0006 | 162 takeovers logged |
| `careful/keepall_int02_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 254 | 7 254 | 6 000 | 25 % | 138 | 2 907 | 97 % | 0.0007 | 138 takeovers logged |
| `careful/keepall_int02_s1` | intermediate | 1 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 8 227 | 8 227 | 6 000 | 29 % | 159 | 4 209 | 93 % | 0.0006 | 159 takeovers logged |
| `bc-perfect_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 7 293 | 7 293 | 4 000 | 46 % | 417 | 2 197 | 0 % | 0.1087 | 417 takeovers logged; 24 % careless; 89 dropped (100 % of them careless); by oracle_filter 89 |
| `bc-perfect_exp00_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 096 | 5 096 | ≤ 2 000 | 50 % | 410 | 2 332 | 0 % | 0.1121 | 410 takeovers logged; 39 % careless; 147 dropped (100 % of them careless); by oracle_filter 147 |
| `bc-perfect_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 012 | 5 012 | ≤ 2 000 | 46 % | 376 | 2 183 | 0 % | 0.1130 | 376 takeovers logged; 41 % careless; 148 dropped (100 % of them careless); by oracle_filter 148 |
| `bc-perfect_exp01_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 010 | 5 010 | ≤ 2 000 | 45 % | 377 | 1 981 | 0 % | 0.1100 | 377 takeovers logged; 41 % careless; 145 dropped (100 % of them careless); by oracle_filter 145 |
| `bc-perfect_exp02_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 7 355 | 7 355 | 4 000 | 48 % | 399 | 1 783 | 0 % | 0.1171 | 399 takeovers logged; 35 % careless; 136 dropped (100 % of them careless); by oracle_filter 136 |
| `bc-perfect_exp02_s1` | expert | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 164 | 5 164 | 4 000 | 45 % | 369 | 2 863 | 0 % | 0.1150 | 369 takeovers logged; 36 % careless; 128 dropped (100 % of them careless); by oracle_filter 128 |
| `bc-perfect_int00_s0` | intermediate | 0 | 78.9 % | 96.3 % | `0099999989` (2 000–20 000) | whole budget; would-be stop at 5 479 | 5 479 | 6 000 | 44 % | 238 | 3 241 | 0 % | 0.0764 | 238 takeovers logged; 42 % careless; 93 dropped (100 % of them careless); by oracle_filter 93 |
| `bc-perfect_int00_s1` | intermediate | 1 | 86.7 % | 96.3 % | `3995989989` (2 000–20 000) | whole budget; would-be stop at 5 072 | 5 072 | 4 000 | 43 % | 239 | 2 793 | 7 % | 0.0792 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 239 takeovers logged; 43 % careless; 103 dropped (100 % of them careless); by oracle_filter 103 |
| `bc-perfect_int01_s0` | intermediate | 0 | 86.7 % | 100.0 % | `1779999999` (2 000–20 000) | whole budget; would-be stop at 8 279 | 8 279 | 8 000 | 43 % | 237 | 4 230 | 4 % | 0.0740 | 237 takeovers logged; 32 % careless; 75 dropped (100 % of them careless); by oracle_filter 75 |
| `bc-perfect_int01_s1` | intermediate | 1 | 76.7 % | 100.0 % | `1068999999` (2 000–20 000) | whole budget; would-be stop at 8 686 | 8 686 | 8 000 | 41 % | 217 | 4 470 | 7 % | 0.0845 | 217 takeovers logged; 35 % careless; 70 dropped (100 % of them careless); by oracle_filter 70 |
| `bc-perfect_int02_s0` | intermediate | 0 | 97.8 % | 100.0 % | `8989999999` (2 000–20 000) | whole budget; would-be stop at 5 241 | 5 241 | ≤ 2 000 | 43 % | 216 | 2 241 | 0 % | 0.0713 | 216 takeovers logged; 42 % careless; 89 dropped (100 % of them careless); by oracle_filter 89 |
| `bc-perfect_int02_s1` | intermediate | 1 | 84.4 % | 96.3 % | `0789998899` (2 000–20 000) | whole budget; would-be stop at 6 399 | 6 399 | 6 000 | 47 % | 239 | 4 195 | 3 % | 0.0804 | 239 takeovers logged; 56 % careless; 132 dropped (100 % of them careless); by oracle_filter 132 |
| `asks-15-bc_exp00_s0` | expert | 0 | 93.3 % | 100.0 % | `4899999999` (2 000–20 000) | whole budget; would-be stop at 5 079 | 5 079 | 4 000 | 35 % | 388 | 3 058 | 2 % | 0.1043 | 388 takeovers logged; 89 % requested; 23 % careless |
| `asks-15-bc_exp00_s1` | expert | 1 | 93.3 % | 100.0 % | `4999899999` (2 000–20 000) | whole budget; would-be stop at 6 210 | 6 210 | 4 000 | 32 % | 325 | 4 193 | 0 % | 0.1000 | 325 takeovers logged; 89 % requested; 38 % careless |
| `asks-15-bc_exp01_s0` | expert | 0 | 87.8 % | 100.0 % | `0999979999` (2 000–20 000) | whole budget; would-be stop at 6 277 | 6 277 | 4 000 | 35 % | 375 | 4 179 | 0 % | 0.0976 | 375 takeovers logged; 89 % requested; 41 % careless |
| `asks-15-bc_exp01_s1` | expert | 1 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 6 345 | 6 345 | 4 000 | 37 % | 383 | 4 338 | 0 % | 0.0999 | 383 takeovers logged; 89 % requested; 40 % careless |
| `asks-15-bc_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 018 | 5 018 | 4 000 | 38 % | 427 | 2 176 | 0 % | 0.1002 | 427 takeovers logged; 89 % requested; 34 % careless |
| `asks-15-bc_exp02_s1` | expert | 1 | 95.6 % | 100.0 % | `7889999999` (2 000–20 000) | whole budget; would-be stop at 5 262 | 5 262 | 4 000 | 35 % | 371 | 2 624 | 0 % | 0.1001 | 371 takeovers logged; 92 % requested; 36 % careless |
| `asks-15-bc_int00_s0` | intermediate | 0 | 83.3 % | 100.0 % | `0699699999` (2 000–20 000) | whole budget; would-be stop at 5 252 | 5 252 | 6 000 | 32 % | 221 | 2 902 | 0 % | 0.0811 | 221 takeovers logged; 56 % requested; 44 % careless |
| `asks-15-bc_int00_s1` | intermediate | 1 | 84.4 % | 85.2 % | `8876996959` (2 000–20 000) | whole budget; would-be stop at 5 286 | 5 286 | ≤ 2 000 | 27 % | 206 | 1 902 | 0 % | 0.0871 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 206 takeovers logged; 57 % requested; 41 % careless |
| `asks-15-bc_int01_s0` | intermediate | 0 | 87.8 % | 100.0 % | `6886879999` (2 000–20 000) | whole budget; would-be stop at 7 350 | 7 350 | 4 000 | 28 % | 183 | 928 | 3 % | 0.0888 | 183 takeovers logged; 54 % requested; 34 % careless |
| `asks-15-bc_int01_s1` | intermediate | 1 | 87.8 % | 96.3 % | `0989999899` (2 000–20 000) | whole budget; would-be stop at 7 832 | 7 832 | 4 000 | 36 % | 254 | 3 714 | 0 % | 0.0796 | 254 takeovers logged; 59 % requested; 36 % careless |
| `asks-15-bc_int02_s0` | intermediate | 0 | 92.2 % | 100.0 % | `3999899999` (2 000–20 000) | whole budget; would-be stop at 5 150 | 5 150 | 4 000 | 27 % | 181 | 2 747 | 0 % | 0.0832 | 181 takeovers logged; 55 % requested; 43 % careless |
| `asks-15-bc_int02_s1` | intermediate | 1 | 57.8 % | 63.0 % | `0746657494` (2 000–20 000) | whole budget; would-be stop at 13 094 | 13 094 | not reached | 29 % | 198 | 8 740 | 0 % | 0.0622 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 198 takeovers logged; 47 % requested; 53 % careless |
| `careful/aqi_exp00_s0` | expert | 0 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 105 | 5 105 | 4 000 | 38 % | 492 | 3 104 | 5 % | 0.1235 | 492 takeovers logged; 86 % requested; 208 dropped; by score_filter 208 |
| `careful/aqi_exp00_s1` | expert | 1 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 015 | 5 015 | 4 000 | 41 % | 501 | 2 762 | 3 % | 0.1288 | 501 takeovers logged; 81 % requested; 229 dropped; by score_filter 229 |
| `careful/aqi_exp01_s0` | expert | 0 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 007 | 5 007 | 4 000 | 39 % | 487 | 2 213 | 0 % | 0.1287 | 487 takeovers logged; 82 % requested; 209 dropped; by score_filter 209 |
| `careful/aqi_exp01_s1` | expert | 1 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 003 | 5 003 | ≤ 2 000 | 41 % | 501 | 1 896 | 2 % | 0.1295 | 501 takeovers logged; 80 % requested; 216 dropped; by score_filter 216 |
| `careful/aqi_exp02_s0` | expert | 0 | 98.9 % | 100.0 % | `9989999999` (2 000–20 000) | whole budget; would-be stop at 5 022 | 5 022 | ≤ 2 000 | 43 % | 501 | 1 901 | 3 % | 0.1344 | 501 takeovers logged; 78 % requested; 217 dropped; by score_filter 217 |
| `careful/aqi_exp02_s1` | expert | 1 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 748 | 5 748 | 4 000 | 33 % | 417 | 3 733 | 0 % | 0.1282 | 417 takeovers logged; 87 % requested; 197 dropped; by score_filter 197 |
| `careful/aqi_int00_s0` | intermediate | 0 | 90.0 % | 92.6 % | `3989999898` (2 000–20 000) | whole budget; would-be stop at 7 416 | 7 416 | 4 000 | 37 % | 281 | 2 293 | 8 % | 0.1052 | 281 takeovers logged; 49 % requested; 88 dropped; by score_filter 88 |
| `careful/aqi_int00_s1` | intermediate | 1 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 5 391 | 5 391 | 4 000 | 29 % | 225 | 3 342 | 0 % | 0.1106 | 225 takeovers logged; 55 % requested; 70 dropped; by score_filter 70 |
| `careful/aqi_int01_s0` | intermediate | 0 | 92.2 % | 100.0 % | `4799999999` (2 000–20 000) | whole budget; would-be stop at 5 168 | 5 168 | 6 000 | 31 % | 209 | 2 718 | 0 % | 0.1054 | 209 takeovers logged; 58 % requested; 63 dropped; by score_filter 63 |
| `careful/aqi_int01_s1` | intermediate | 1 | 94.4 % | 100.0 % | `5999989999` (2 000–20 000) | whole budget; would-be stop at 5 198 | 5 198 | 4 000 | 32 % | 236 | 3 164 | 6 % | 0.1123 | 236 takeovers logged; 61 % requested; 84 dropped; by score_filter 84 |
| `careful/aqi_int02_s0` | intermediate | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 109 | 5 109 | 4 000 | 38 % | 265 | 2 281 | 3 % | 0.0906 | 265 takeovers logged; 52 % requested; 95 dropped; by score_filter 95 |
| `careful/aqi_int02_s1` | intermediate | 1 | 93.3 % | 100.0 % | `5979999999` (2 000–20 000) | whole budget; would-be stop at 5 041 | 5 041 | 8 000 | 30 % | 211 | 3 042 | 0 % | 0.0977 | 211 takeovers logged; 50 % requested; 67 dropped; by score_filter 67 |
| `careful/bc-discard_exp00_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 7 075 | 7 075 | ≤ 2 000 | 36 % | 380 | 1 761 | 5 % | 0.1091 | 380 takeovers logged; 139 dropped; by score_filter 139 |
| `careful/bc-discard_exp00_s1` | expert | 1 | 97.8 % | 100.0 % | `8899999999` (2 000–20 000) | whole budget; would-be stop at 5 031 | 5 031 | ≤ 2 000 | 37 % | 426 | 2 248 | 1 % | 0.1149 | 426 takeovers logged; 170 dropped; by score_filter 170 |
| `careful/bc-discard_exp01_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 006 | 5 006 | ≤ 2 000 | 37 % | 403 | 1 628 | 4 % | 0.1160 | 403 takeovers logged; 151 dropped; by score_filter 151 |
| `careful/bc-discard_exp01_s1` | expert | 1 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 119 | 5 119 | ≤ 2 000 | 40 % | 420 | 2 007 | 2 % | 0.1179 | 420 takeovers logged; 163 dropped; by score_filter 163 |
| `careful/bc-discard_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `9979999999` (2 000–20 000) | whole budget; would-be stop at 5 038 | 5 038 | ≤ 2 000 | 37 % | 382 | 1 768 | 0 % | 0.1202 | 382 takeovers logged; 141 dropped; by score_filter 141 |
| `careful/bc-discard_exp02_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 7 253 | 7 253 | ≤ 2 000 | 37 % | 405 | 1 305 | 1 % | 0.1206 | 405 takeovers logged; 148 dropped; by score_filter 148 |
| `careful/bc-discard_int00_s0` | intermediate | 0 | 95.6 % | 100.0 % | `5999999999` (2 000–20 000) | whole budget; would-be stop at 5 079 | 5 079 | 4 000 | 37 % | 239 | 2 299 | 0 % | 0.0934 | 239 takeovers logged; 94 dropped; by score_filter 94 |
| `careful/bc-discard_int00_s1` | intermediate | 1 | 97.8 % | 100.0 % | `8899999999` (2 000–20 000) | whole budget; would-be stop at 5 418 | 5 418 | ≤ 2 000 | 37 % | 239 | 3 392 | 0 % | 0.0985 | 239 takeovers logged; 89 dropped; by score_filter 89 |
| `careful/bc-discard_int01_s0` | intermediate | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 293 | 5 293 | 4 000 | 38 % | 231 | 2 191 | 3 % | 0.0965 | 231 takeovers logged; 84 dropped; by score_filter 84 |
| `careful/bc-discard_int01_s1` | intermediate | 1 | 95.6 % | 100.0 % | `9698999999` (2 000–20 000) | whole budget; would-be stop at 5 915 | 5 915 | 6 000 | 40 % | 242 | 3 743 | 3 % | 0.0884 | 242 takeovers logged; 94 dropped; by score_filter 94 |
| `careful/bc-discard_int02_s0` | intermediate | 0 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 6 811 | 6 811 | 4 000 | 42 % | 238 | 4 801 | 3 % | 0.0757 | 238 takeovers logged; 96 dropped; by score_filter 96 |
| `careful/bc-discard_int02_s1` | intermediate | 1 | 82.2 % | 92.6 % | `0688999889` (2 000–20 000) | whole budget; would-be stop at 7 722 | 7 722 | 6 000 | 38 % | 219 | 5 708 | 3 % | 0.0889 | 219 takeovers logged; 77 dropped; by score_filter 77 |

<!-- RUNS:P3 END -->

<!-- RUNS:P4 START -->
### Every run: Phase 4: temperature limit, operator-time controller, learning without imitation, critic ensemble

*300 runs, 300 with a ruler result; second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 3 experts and 3 intermediates x 2 seeds per arm; sometimes careless (40 % of takeovers) except Y2 (never careless); phase 3's operators, demonstrations and ruler (copied, checked by hash); 6 demonstrations; temperature limit 0.01 in the arms marked 'limit'; operator-time controller (target 25 %) in the 'controlled' arms; 2 critic updates per step unless stated. Generated from the raw run folders by `results/analysis/scripts/run_tables.py`; do not edit by hand.*

**Learning curves** (how to read them: [learning_curves.md](../thesis/learning_curves.md))

![Phase 4: asking and random requests at the same operator time](../thesis/figures/curves/P4-a.png)

*Phase 4: asking and random requests at the same operator time (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4, imitation with the temperature limit: grading](../thesis/figures/curves/P4-b.png)

*Phase 4, imitation with the temperature limit: grading (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation. Temperature: geometric mean and spread on a log axis.*

![Phase 4: AQI with and without imitation](../thesis/figures/curves/P4-c.png)

*Phase 4: AQI with and without imitation (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4, without imitation: what to do with careless corrections](../thesis/figures/curves/P4-d.png)

*Phase 4, without imitation: what to do with careless corrections (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: the ensemble's Bernoulli mask](../thesis/figures/curves/P4-e.png)

*Phase 4: the ensemble's Bernoulli mask (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: asking with each mask, and random requests](../thesis/figures/curves/P4-f.png)

*Phase 4: asking with each mask, and random requests (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: the ensemble at 2, 5, 10 and 20 critic updates per step](../thesis/figures/curves/P4-g.png)

*Phase 4: the ensemble at 2, 5, 10 and 20 critic updates per step (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: HIL-SERL at 2, 5, 10 and 20 critic updates per step](../thesis/figures/curves/P4-h.png)

*Phase 4: HIL-SERL at 2, 5, 10 and 20 critic updates per step (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*

![Phase 4: two critics and the ensemble at 2 and 20 critic updates per step (REDQ)](../thesis/figures/curves/P4-i.png)

*Phase 4: two critics and the ensemble at 2 and 20 critic updates per step (REDQ) (second machine, revised platform, hex peg from the wider start range (±25 mm, ±0.2 rad); 12 runs per line). Mean over the runs ± 1 standard deviation.*
**Budget and measurement** (read from the runs' own files; definitions and history in `docs/thesis/training_budget_and_measurement.md`): every run has a fixed budget of 20 000 environment steps and trains its whole budget (no stop rule); the 5-pose mini-evaluation, every 2 000 environment steps, only records where it would have stopped the run (≥ 0.6 of its poses 2 times in a row); one learner update per received transition (the buffer also counts one padding frame per episode, so 1.00–1.06 updates per environment step); aqi-ctrl, aqi-ctrl-cap, asks-ctrl, asks-ctrl-nomask, asks-ctrl-p07, bc-cap, bc-cap-careful, bc-discard-cap, bc-random-cap, discard, discard-random, ens-g10, ens-g20, ens-g5, ens-nomask, ens-p07, keepall, outcome, perfect, random-ctrl, reweight start with 5 000 warm-start updates on the demonstrations (subtracted from learner steps to get environment steps). A checkpoint is saved every 2 000 environment steps, plus one at the end; all are scored with 9 trials each (9 start poses (lateral offsets -24 to +24 mm in 6 mm steps, yaw 0) on the hex, 1 attempt each, deterministic policy, no operator; grid `581ae531`). *AULC* = mean success over one grid for every run: the checkpoints every 2 000 steps before the budget and one at the end (the budget's own checkpoint if the run has it, else the final one; runs that have both are not counted twice). *Success at the end* = mean of the last three grid points. *Unaided in training* = share of the episodes in the last 6 000 steps that the robot solved without a takeover, with the stochastic training policy. The export kept the divergence records of three first attempts that diverged in the first 100 updates (careful bc-cap_int02_s1, ens-p07_int01_s1, hilserl-g5_int02_s0); each was retrained once from scratch and its retry is valid. 46 runs at 10 or 20 critic updates per step have no 'final' checkpoint row (the learner was still busy when the actor finished); their end point is the 20 000-step checkpoint.

**Arms** (means over the runs; AULC and success at the end from the ruler, i.e. the deterministic policy without an operator; *help* = operator share of all training steps; *unaided in training* = last 6 000 steps, stochastic policy)

| arm | runs | AULC | AULC min–max | success at the end | seed spread (AULC) | operator steps until the would-be stop | runs without one | help | unaided in training | final temperature |
|---|---|---|---|---|---|---|---|---|---|---|
| imitate all, limit (`bc-cap`) | 12 | 86.0 % | 70 %–98 % | 98.5 % | 11 % | 2 692 | 0 | 40 % | 30 % | 0.0100 |
| imitate, discard lowest 40 %, limit (`bc-discard-cap`) | 12 | 90.9 % | 78 %–100 % | 100.0 % | 4 % | 2 259 | 0 | 37 % | 43 % | 0.0100 |
| imitate, random 40 % out, limit (`bc-random-cap`) | 12 | 84.8 % | 64 %–98 % | 97.8 % | 11 % | 2 966 | 0 | 41 % | 26 % | 0.0100 |
| careful: imitate all, limit (`bc-cap-careful`) | 12 | 94.0 % | 87 %–100 % | 100.0 % | 4 % | 1 867 | 0 | 29 % | 51 % | 0.0100 |
| controlled random requests (`random-ctrl`) | 12 | 62.8 % | 50 %–80 % | 100.0 % | 8 % | 2 923 | 0 | 26 % | 68 % | 0.0007 |
| controlled asking (`asks-ctrl`) | 12 | 79.3 % | 70 %–94 % | 100.0 % | 8 % | 2 407 | 0 | 26 % | 74 % | 0.0006 |
| ensemble, keep everything (`keepall`) | 12 | 78.7 % | 56 %–90 % | 100.0 % | 6 % | 3 640 | 0 | 41 % | 77 % | 0.0007 |
| AQI with imitation (limit) (`aqi-ctrl-cap`) | 12 | 88.9 % | 68 %–99 % | 97.5 % | 6 % | 1 953 | 0 | 26 % | 33 % | 0.0100 |
| no imitation: discard lowest 40 % (`discard`) | 12 | 76.6 % | 50 %–91 % | 100.0 % | 11 % | 4 095 | 0 | 41 % | 77 % | 0.0007 |
| no imitation: random 40 % out (`discard-random`) | 12 | 76.8 % | 60 %–90 % | 100.0 % | 8 % | 4 177 | 0 | 41 % | 80 % | 0.0007 |
| no imitation: re-weight by the score (`reweight`) | 12 | 76.5 % | 54 %–90 % | 100.0 % | 10 % | 3 596 | 0 | 39 % | 79 % | 0.0007 |
| no imitation: outcome filter (`outcome`) | 12 | 81.6 % | 66 %–90 % | 100.0 % | 4 % | 3 549 | 0 | 40 % | 79 % | 0.0007 |
| no imitation: perfect filter (`perfect`) | 12 | 74.1 % | 48 %–88 % | 99.7 % | 9 % | 4 067 | 0 | 42 % | 77 % | 0.0007 |
| AQI without imitation (`aqi-ctrl`) | 12 | 75.6 % | 66 %–84 % | 100.0 % | 4 % | 2 588 | 0 | 26 % | 73 % | 0.0007 |
| HIL-SERL, UTD 20 (`hilserl-g20`) | 12 | 80.7 % | 69 %–100 % | 100.0 % | 9 % | 3 683 | 0 | 38 % | 83 % | 0.0008 |
| ensemble, UTD 20 (`ens-g20`) | 12 | 71.3 % | 48 %–86 % | 100.0 % | 9 % | 4 782 | 0 | 40 % | 83 % | 0.0007 |
| HIL-SERL, UTD 2 (`hilserl`) | 12 | 69.8 % | 49 %–90 % | 99.7 % | 9 % | 4 294 | 0 | 42 % | 76 % | 0.0007 |
| HIL-SERL, UTD 10 (`hilserl-g10`) | 12 | 79.0 % | 60 %–90 % | 100.0 % | 11 % | 3 741 | 0 | 37 % | 86 % | 0.0008 |
| ensemble, UTD 10 (`ens-g10`) | 12 | 85.3 % | 69 %–97 % | 100.0 % | 9 % | 3 676 | 0 | 36 % | 88 % | 0.0006 |
| ensemble, no mask (`ens-nomask`) | 12 | 69.6 % | 31 %–83 % | 100.0 % | 18 % | 5 223 | 0 | 42 % | 75 % | 0.0007 |
| ensemble, mask 0.7 (`ens-p07`) | 12 | 81.7 % | 64 %–97 % | 99.7 % | 13 % | 3 673 | 0 | 41 % | 77 % | 0.0007 |
| controlled asking, no mask (`asks-ctrl-nomask`) | 12 | 70.6 % | 46 %–88 % | 97.2 % | 18 % | 2 893 | 0 | 26 % | 72 % | 0.0007 |
| controlled asking, mask 0.7 (`asks-ctrl-p07`) | 12 | 81.7 % | 77 %–89 % | 100.0 % | 4 % | 2 354 | 0 | 26 % | 72 % | 0.0006 |
| ensemble, UTD 5 (`ens-g5`) | 12 | 81.9 % | 73 %–90 % | 100.0 % | 9 % | 3 232 | 0 | 36 % | 84 % | 0.0007 |
| HIL-SERL, UTD 5 (`hilserl-g5`) | 12 | 70.4 % | 52 %–89 % | 96.9 % | 7 % | 4 983 | 0 | 42 % | 78 % | 0.0008 |


**Noise check** (pairs = same operator and seed in both arms; mean difference of AULC in percentage points, positive = the first arm is better; *without the most extreme pair* repeats the mean after removing the pair with the largest difference; two seeds of one operator are not independent operators, see the results document for the test on the six operator means)

| contrast | pairs | wins / losses / ties | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 8 / 4 / 0 | +4.9 pp | 0.388 | 0.160 | +3.4 pp (dropped int01 s0: +21.1 pp) | within noise: smaller than the seed-to-seed spread |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 8 / 4 / 0 | +6.1 pp | 0.388 | 0.198 | +4.2 pp (dropped int01 s0: +26.7 pp) | within noise: smaller than the seed-to-seed spread |
| imitate all, limit vs careful: imitate all, limit | 12 | 2 / 9 / 1 | -8.0 pp | 0.065 | 0.014 | -6.8 pp (dropped int01 s0: -21.1 pp) | within noise: smaller than the seed-to-seed spread |
| controlled asking vs controlled random requests | 12 | 11 / 0 / 1 | +16.5 pp | < 0.001 | < 0.001 | +15.6 pp (dropped int01 s1: +26.7 pp) | consistent: holds pair by pair and without the most extreme pair |
| controlled asking vs ensemble, keep everything | 12 | 4 / 7 / 1 | +0.6 pp | 0.549 | 0.597 | -1.6 pp (dropped int01 s1: +24.4 pp) | no difference: under 3 pp on average |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 10 / 1 / 1 | +10.2 pp | 0.012 | 0.014 | +8.4 pp (dropped int01 s1: +30.0 pp) | consistent: holds pair by pair and without the most extreme pair |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 4 / 8 / 0 | -2.0 pp | 0.388 | 0.249 | -1.1 pp (dropped int02 s1: -12.2 pp) | no difference: under 3 pp on average |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 6 / 4 / 2 | -2.1 pp | 0.754 | 0.938 | +1.3 pp (dropped exp01 s1: -40.0 pp) | no difference: under 3 pp on average |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 9 / 3 / 0 | -0.2 pp | 0.146 | 0.368 | +3.3 pp (dropped exp01 s1: -38.9 pp) | no difference: under 3 pp on average |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 3 / 6 / 3 | -2.2 pp | 0.508 | 0.359 | -1.2 pp (dropped int02 s1: -13.3 pp) | no difference: under 3 pp on average |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 7 / 3 / 2 | +2.9 pp | 0.344 | 0.125 | +1.9 pp (dropped int01 s1: +13.3 pp) | no difference: under 3 pp on average |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 4 / 7 / 1 | -4.6 pp | 0.549 | 0.171 | -2.1 pp (dropped int02 s1: -32.2 pp) | driven by one pair: without it the difference shrinks or reverses |
| AQI without imitation vs ensemble, keep everything | 12 | 3 / 9 / 0 | -3.1 pp | 0.146 | 0.135 | -1.8 pp (dropped exp01 s1: -17.8 pp) | within noise: smaller than the seed-to-seed spread |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 4 / 8 / 0 | -1.0 pp | 0.388 | 0.608 | -3.1 pp (dropped exp01 s1: +22.2 pp) | no difference: under 3 pp on average |
| AQI without imitation vs controlled asking | 12 | 3 / 6 / 3 | -3.7 pp | 0.508 | 0.281 | -2.1 pp (dropped exp02 s1: -21.1 pp) | within noise: smaller than the seed-to-seed spread |
| AQI with imitation (limit) vs AQI without imitation | 12 | 11 / 1 / 0 | +13.3 pp | 0.006 | 0.002 | +12.5 pp (dropped int01 s0: +22.2 pp) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 3 / 8 / 1 | -9.4 pp | 0.227 | 0.057 | -7.0 pp (dropped int02 s0: -36.7 pp) | not distinguishable |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 3 / 8 / 1 | -7.4 pp | 0.227 | 0.018 | -6.3 pp (dropped int01 s0: -20.0 pp) | within noise: smaller than the seed-to-seed spread |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 9 / 3 / 0 | +10.9 pp | 0.146 | 0.013 | +9.6 pp (dropped int02 s0: +25.6 pp) | suggestive, not significant |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 10 / 2 / 0 | +8.9 pp | 0.039 | 0.009 | +7.1 pp (dropped int02 s1: +28.9 pp) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 8 / 3 / 1 | +6.3 pp | 0.227 | 0.070 | +4.3 pp (dropped exp01 s1: +27.8 pp) | within noise: smaller than the seed-to-seed spread |
| ensemble, no mask vs ensemble, keep everything | 12 | 4 / 7 / 1 | -9.1 pp | 0.549 | 0.147 | -5.5 pp (dropped int02 s1: -48.9 pp) | within noise: smaller than the seed-to-seed spread |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 7 / 4 / 1 | +3.0 pp | 0.549 | 0.259 | +1.7 pp (dropped int01 s0: +16.7 pp) | no difference: under 3 pp on average |
| controlled asking, no mask vs controlled asking | 12 | 5 / 7 / 0 | -8.6 pp | 0.774 | 0.292 | -5.4 pp (dropped exp02 s1: -44.4 pp) | within noise: smaller than the seed-to-seed spread |
| controlled asking, mask 0.7 vs controlled asking | 12 | 6 / 3 / 3 | +2.4 pp | 0.508 | 0.316 | +3.9 pp (dropped exp02 s1: -14.4 pp) | no difference: under 3 pp on average |
| controlled asking, no mask vs controlled random requests | 12 | 7 / 4 / 1 | +7.9 pp | 0.549 | 0.183 | +5.4 pp (dropped int01 s0: +35.6 pp) | within noise: smaller than the seed-to-seed spread |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 12 / 0 / 0 | +18.9 pp | < 0.001 | < 0.001 | +17.6 pp (dropped exp00 s1: +33.3 pp) | consistent: holds pair by pair and without the most extreme pair |

**Speed check** in environment steps, positive = the first arm was faster: *first success without help* in training (runs that never got there are left out of the pair). The steps until the stop are in the table *Steps to convergence* below.

| contrast | pairs | faster / slower / same | mean difference | sign test p |
|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 9 / 3 / 0 | +1 403 | 0.146 |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 10 / 2 / 0 | +1 431 | 0.039 |
| imitate all, limit vs careful: imitate all, limit | 12 | 4 / 8 / 0 | −1 086 | 0.388 |
| controlled asking vs controlled random requests | 12 | 12 / 0 / 0 | +3 073 | < 0.001 |
| controlled asking vs ensemble, keep everything | 12 | 5 / 7 / 0 | −523 | 0.774 |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 11 / 1 / 0 | +2 244 | 0.006 |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 3 / 9 / 0 | −303 | 0.146 |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 4 / 8 / 0 | −859 | 0.388 |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 7 / 5 / 0 | +104 | 0.774 |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 6 / 6 / 0 | −587 | 1.000 |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 7 / 5 / 0 | +24 | 0.774 |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 4 / 8 / 0 | −1 170 | 0.388 |
| AQI without imitation vs ensemble, keep everything | 12 | 5 / 7 / 0 | −649 | 0.774 |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 6 / 6 / 0 | +210 | 1.000 |
| AQI without imitation vs controlled asking | 12 | 6 / 6 / 0 | −125 | 1.000 |
| AQI with imitation (limit) vs AQI without imitation | 12 | 12 / 0 / 0 | +2 893 | < 0.001 |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 4 / 8 / 0 | −1 574 | 0.388 |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 2 / 10 / 0 | −1 926 | 0.039 |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 7 / 5 / 0 | +1 497 | 0.774 |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 10 / 2 / 0 | +1 848 | 0.039 |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 5 / 7 / 0 | +15 | 0.774 |
| ensemble, no mask vs ensemble, keep everything | 12 | 1 / 11 / 0 | −2 517 | 0.006 |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 6 / 6 / 0 | −399 | 1.000 |
| controlled asking, no mask vs controlled asking | 12 | 6 / 6 / 0 | −537 | 1.000 |
| controlled asking, mask 0.7 vs controlled asking | 12 | 4 / 8 / 0 | −324 | 0.388 |
| controlled asking, no mask vs controlled random requests | 12 | 9 / 3 / 0 | +2 535 | 0.146 |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 10 / 2 / 0 | +2 748 | 0.039 |

**Pair by pair** (AULC in %, first arm / reference, per operator and seed)

| contrast | operator, seed: first arm / reference |
|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | exp00 s0: 100/98, exp00 s1: 87/92, exp01 s0: 90/83, exp01 s1: 94/97, exp02 s0: 100/89, exp02 s1: 98/89, int00 s0: 98/87, int00 s1: 94/76, int01 s0: 91/70, int01 s1: 78/90, int02 s0: 81/87, int02 s1: 80/76 |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | exp00 s0: 100/98, exp00 s1: 87/94, exp01 s0: 90/94, exp01 s1: 94/84, exp02 s0: 100/98, exp02 s1: 98/78, int00 s0: 98/73, int00 s1: 94/84, int01 s0: 91/64, int01 s1: 78/86, int02 s0: 81/87, int02 s1: 80/77 |
| imitate all, limit vs careful: imitate all, limit | exp00 s0: 98/97, exp00 s1: 92/93, exp01 s0: 83/99, exp01 s1: 97/94, exp02 s0: 89/99, exp02 s1: 89/100, int00 s0: 87/87, int00 s1: 76/89, int01 s0: 70/91, int01 s1: 90/97, int02 s0: 87/88, int02 s1: 76/94 |
| controlled asking vs controlled random requests | exp00 s0: 79/61, exp00 s1: 72/50, exp01 s0: 77/71, exp01 s1: 88/80, exp02 s0: 80/80, exp02 s1: 94/79, int00 s0: 73/50, int00 s1: 80/64, int01 s0: 70/51, int01 s1: 80/53, int02 s0: 80/60, int02 s1: 78/53 |
| controlled asking vs ensemble, keep everything | exp00 s0: 79/87, exp00 s1: 72/80, exp01 s0: 77/80, exp01 s1: 88/90, exp02 s0: 80/81, exp02 s1: 94/86, int00 s0: 73/79, int00 s1: 80/80, int01 s0: 70/68, int01 s1: 80/56, int02 s0: 80/79, int02 s1: 78/80 |
| AQI with imitation (limit) vs ensemble, keep everything | exp00 s0: 99/87, exp00 s1: 90/80, exp01 s0: 93/80, exp01 s1: 90/90, exp02 s0: 93/81, exp02 s1: 94/86, int00 s0: 96/79, int00 s1: 88/80, int01 s0: 88/68, int01 s1: 86/56, int02 s0: 82/79, int02 s1: 68/80 |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | exp00 s0: 99/100, exp00 s1: 90/87, exp01 s0: 93/90, exp01 s1: 90/94, exp02 s0: 93/100, exp02 s1: 94/98, int00 s0: 96/98, int00 s1: 88/94, int01 s0: 88/91, int01 s1: 86/78, int02 s0: 82/81, int02 s1: 68/80 |
| no imitation: discard lowest 40 % vs ensemble, keep everything | exp00 s0: 88/87, exp00 s1: 91/80, exp01 s0: 80/80, exp01 s1: 50/90, exp02 s0: 73/81, exp02 s1: 88/86, int00 s0: 70/79, int00 s1: 78/80, int01 s0: 79/68, int01 s1: 62/56, int02 s0: 80/79, int02 s1: 80/80 |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | exp00 s0: 88/87, exp00 s1: 91/87, exp01 s0: 80/90, exp01 s1: 50/89, exp02 s0: 73/62, exp02 s1: 88/80, int00 s0: 70/76, int00 s1: 78/68, int01 s0: 79/76, int01 s1: 62/60, int02 s0: 80/78, int02 s1: 80/70 |
| no imitation: re-weight by the score vs ensemble, keep everything | exp00 s0: 90/87, exp00 s1: 80/80, exp01 s0: 83/80, exp01 s1: 82/90, exp02 s0: 70/81, exp02 s1: 86/86, int00 s0: 76/79, int00 s1: 80/80, int01 s0: 73/68, int01 s1: 54/56, int02 s0: 77/79, int02 s1: 67/80 |
| no imitation: outcome filter vs ensemble, keep everything | exp00 s0: 90/87, exp00 s1: 81/80, exp01 s0: 89/80, exp01 s1: 90/90, exp02 s0: 73/81, exp02 s1: 84/86, int00 s0: 81/79, int00 s1: 80/80, int01 s0: 66/68, int01 s1: 69/56, int02 s0: 90/79, int02 s1: 86/80 |
| no imitation: perfect filter vs ensemble, keep everything | exp00 s0: 87/87, exp00 s1: 78/80, exp01 s0: 88/80, exp01 s1: 78/90, exp02 s0: 77/81, exp02 s1: 79/86, int00 s0: 71/79, int00 s1: 72/80, int01 s0: 70/68, int01 s1: 61/56, int02 s0: 81/79, int02 s1: 48/80 |
| AQI without imitation vs ensemble, keep everything | exp00 s0: 84/87, exp00 s1: 83/80, exp01 s0: 77/80, exp01 s1: 72/90, exp02 s0: 80/81, exp02 s1: 73/86, int00 s0: 80/79, int00 s1: 69/80, int01 s0: 66/68, int01 s1: 69/56, int02 s0: 76/79, int02 s1: 78/80 |
| AQI without imitation vs no imitation: discard lowest 40 % | exp00 s0: 84/88, exp00 s1: 83/91, exp01 s0: 77/80, exp01 s1: 72/50, exp02 s0: 80/73, exp02 s1: 73/88, int00 s0: 80/70, int00 s1: 69/78, int01 s0: 66/79, int01 s1: 69/62, int02 s0: 76/80, int02 s1: 78/80 |
| AQI without imitation vs controlled asking | exp00 s0: 84/79, exp00 s1: 83/72, exp01 s0: 77/77, exp01 s1: 72/88, exp02 s0: 80/80, exp02 s1: 73/94, int00 s0: 80/73, int00 s1: 69/80, int01 s0: 66/70, int01 s1: 69/80, int02 s0: 76/80, int02 s1: 78/78 |
| AQI with imitation (limit) vs AQI without imitation | exp00 s0: 99/84, exp00 s1: 90/83, exp01 s0: 93/77, exp01 s1: 90/72, exp02 s0: 93/80, exp02 s1: 94/73, int00 s0: 96/80, int00 s1: 88/69, int01 s0: 88/66, int01 s1: 86/69, int02 s0: 82/76, int02 s1: 68/78 |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | exp00 s0: 81/81, exp00 s1: 86/87, exp01 s0: 83/82, exp01 s1: 74/82, exp02 s0: 84/69, exp02 s1: 73/87, int00 s0: 61/79, int00 s1: 71/92, int01 s0: 48/70, int01 s1: 56/70, int02 s0: 63/100, int02 s1: 74/70 |
| ensemble, UTD 20 vs ensemble, keep everything | exp00 s0: 81/87, exp00 s1: 86/80, exp01 s0: 83/80, exp01 s1: 74/90, exp02 s0: 84/81, exp02 s1: 73/86, int00 s0: 61/79, int00 s1: 71/80, int01 s0: 48/68, int01 s1: 56/56, int02 s0: 63/79, int02 s1: 74/80 |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | exp00 s0: 81/90, exp00 s1: 87/66, exp01 s0: 82/89, exp01 s1: 82/77, exp02 s0: 69/72, exp02 s1: 87/73, int00 s0: 79/70, int00 s1: 92/72, int01 s0: 70/54, int01 s1: 70/49, int02 s0: 100/74, int02 s1: 70/51 |
| ensemble, keep everything vs HIL-SERL, UTD 2 | exp00 s0: 87/90, exp00 s1: 80/66, exp01 s0: 80/89, exp01 s1: 90/77, exp02 s0: 81/72, exp02 s1: 86/73, int00 s0: 79/70, int00 s1: 80/72, int01 s0: 68/54, int01 s1: 56/49, int02 s0: 79/74, int02 s1: 80/51 |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | exp00 s0: 90/90, exp00 s1: 92/81, exp01 s0: 97/86, exp01 s1: 88/60, exp02 s0: 92/69, exp02 s1: 91/90, int00 s0: 80/74, int00 s1: 70/68, int01 s0: 80/81, int01 s1: 93/81, int02 s0: 81/90, int02 s1: 69/78 |
| ensemble, no mask vs ensemble, keep everything | exp00 s0: 80/87, exp00 s1: 78/80, exp01 s0: 80/80, exp01 s1: 80/90, exp02 s0: 40/81, exp02 s1: 80/86, int00 s0: 80/79, int00 s1: 64/80, int01 s0: 80/68, int01 s1: 59/56, int02 s0: 83/79, int02 s1: 31/80 |
| ensemble, mask 0.7 vs ensemble, keep everything | exp00 s0: 90/87, exp00 s1: 78/80, exp01 s0: 97/80, exp01 s1: 82/90, exp02 s0: 72/81, exp02 s1: 89/86, int00 s0: 77/79, int00 s1: 82/80, int01 s0: 84/68, int01 s1: 64/56, int02 s0: 84/79, int02 s1: 80/80 |
| controlled asking, no mask vs controlled asking | exp00 s0: 88/79, exp00 s1: 73/72, exp01 s0: 87/77, exp01 s1: 80/88, exp02 s0: 78/80, exp02 s1: 50/94, int00 s0: 66/73, int00 s1: 81/80, int01 s0: 87/70, int01 s1: 47/80, int02 s0: 67/80, int02 s1: 46/78 |
| controlled asking, mask 0.7 vs controlled asking | exp00 s0: 89/79, exp00 s1: 83/72, exp01 s0: 88/77, exp01 s1: 82/88, exp02 s0: 88/80, exp02 s1: 80/94, int00 s0: 77/73, int00 s1: 80/80, int01 s0: 79/70, int01 s1: 80/80, int02 s0: 77/80, int02 s1: 78/78 |
| controlled asking, no mask vs controlled random requests | exp00 s0: 88/61, exp00 s1: 73/50, exp01 s0: 87/71, exp01 s1: 80/80, exp02 s0: 78/80, exp02 s1: 50/79, int00 s0: 66/50, int00 s1: 81/64, int01 s0: 87/51, int01 s1: 47/53, int02 s0: 67/60, int02 s1: 46/53 |
| controlled asking, mask 0.7 vs controlled random requests | exp00 s0: 89/61, exp00 s1: 83/50, exp01 s0: 88/71, exp01 s1: 82/80, exp02 s0: 88/80, exp02 s1: 80/79, int00 s0: 77/50, int00 s1: 80/64, int01 s0: 79/51, int01 s1: 80/53, int02 s0: 77/60, int02 s1: 78/53 |

**Steps to convergence** (definition and comparability in `docs/thesis/steps_to_convergence.md`)

The environment step at which a run first met its campaign's stop rule: mini-evaluation of at least 60 % 2 times in a row (recorded only; it does not stop the run). A run that reached its cap without meeting it did *not converge*: it counts as later than every run that did, and with its cap in means and medians (so these are lower bounds, marked `>` or `≥`). The mini-evaluation starts at step 3 000 at the earliest, once the policy has succeeded without help, and then runs about every 2 000 steps, so no run can converge much before step 5 000; *at the earliest check* counts the runs that did so there. Left out: none. *Ruler check*: the first checkpoint from which the ruler solves at least 8 of its 9 poses twice in a row; it does not depend on the stop rule (the runs train their whole budget), but it uses the deterministic policy.

| arm | valid runs | converged | at the earliest check | median | fastest–slowest converged | mean | median by tier (converged / valid) | ruler check: reached | ruler check: median |
|---|---|---|---|---|---|---|---|---|---|
| imitate all, limit (`bc-cap`) | 12 | 12 | 7 | 5 324 | 5 033–10 113 | 6 579 | expert 5 196 (6/6), intermediate 8 030 (6/6) | 12 of 12 (1 already at the first checkpoint) | 5 000 |
| imitate, discard lowest 40 %, limit (`bc-discard-cap`) | 12 | 12 | 10 | 5 118 | 5 031–9 162 | 5 672 | expert 5 096 (6/6), intermediate 5 282 (6/6) | 12 of 12 (3 already at the first checkpoint) | 4 000 |
| imitate, random 40 % out, limit (`bc-random-cap`) | 12 | 12 | 4 | 7 052 | 5 035–12 495 | 7 607 | expert 6 057 (6/6), intermediate 7 629 (6/6) | 12 of 12 (2 already at the first checkpoint) | 6 000 |
| careful: imitate all, limit (`bc-cap-careful`) | 12 | 12 | 9 | 5 408 | 5 013–7 287 | 5 692 | expert 5 074 (6/6), intermediate 5 764 (6/6) | 12 of 12 (3 already at the first checkpoint) | 4 000 |
| controlled random requests (`random-ctrl`) | 12 | 12 | 0 | 11 584 | 7 634–14 240 | 11 203 | expert 9 794 (6/6), intermediate 12 495 (6/6) | 12 of 12 | 12 000 |
| controlled asking (`asks-ctrl`) | 12 | 12 | 0 | 7 806 | 6 490–10 870 | 8 186 | expert 7 407 (6/6), intermediate 8 849 (6/6) | 12 of 12 | 7 000 |
| ensemble, keep everything (`keepall`) | 12 | 12 | 1 | 7 784 | 5 641–11 122 | 7 937 | expert 7 113 (6/6), intermediate 8 104 (6/6) | 12 of 12 | 6 000 |
| AQI with imitation (limit) (`aqi-ctrl-cap`) | 12 | 12 | 9 | 5 350 | 5 082–7 226 | 5 799 | expert 5 296 (6/6), intermediate 5 638 (6/6) | 11 of 12 (1 already at the first checkpoint) | 4 000 |
| no imitation: discard lowest 40 % (`discard`) | 12 | 12 | 1 | 7 936 | 5 156–14 174 | 8 679 | expert 7 199 (6/6), intermediate 8 478 (6/6) | 12 of 12 | 6 000 |
| no imitation: random 40 % out (`discard-random`) | 12 | 12 | 2 | 9 340 | 5 182–12 820 | 8 935 | expert 6 678 (6/6), intermediate 10 301 (6/6) | 12 of 12 | 8 000 |
| no imitation: re-weight by the score (`reweight`) | 12 | 12 | 1 | 7 626 | 5 668–12 127 | 8 248 | expert 6 914 (6/6), intermediate 8 514 (6/6) | 12 of 12 | 8 000 |
| no imitation: outcome filter (`outcome`) | 12 | 12 | 2 | 7 748 | 5 141–11 126 | 7 766 | expert 7 748 (6/6), intermediate 7 696 (6/6) | 12 of 12 | 6 000 |
| no imitation: perfect filter (`perfect`) | 12 | 12 | 0 | 7 718 | 6 916–14 768 | 8 627 | expert 7 327 (6/6), intermediate 8 536 (6/6) | 12 of 12 | 8 000 |
| AQI without imitation (`aqi-ctrl`) | 12 | 12 | 0 | 9 379 | 6 392–11 832 | 9 309 | expert 8 500 (6/6), intermediate 9 903 (6/6) | 12 of 12 | 8 000 |
| HIL-SERL, UTD 20 (`hilserl-g20`) | 12 | 12 | 2 | 7 638 | 5 578–9 605 | 7 850 | expert 7 148 (6/6), intermediate 8 712 (6/6) | 12 of 12 (1 already at the first checkpoint) | 6 000 |
| ensemble, UTD 20 (`ens-g20`) | 12 | 12 | 0 | 9 781 | 6 889–13 962 | 10 079 | expert 8 120 (6/6), intermediate 12 080 (6/6) | 12 of 12 | 8 000 |
| HIL-SERL, UTD 2 (`hilserl`) | 12 | 12 | 1 | 9 001 | 5 492–16 871 | 9 966 | expert 8 582 (6/6), intermediate 11 718 (6/6) | 12 of 12 | 8 000 |
| HIL-SERL, UTD 10 (`hilserl-g10`) | 12 | 12 | 2 | 7 466 | 5 116–11 901 | 7 849 | expert 6 340 (6/6), intermediate 7 894 (6/6) | 12 of 12 | 7 000 |
| ensemble, UTD 10 (`ens-g10`) | 12 | 12 | 2 | 7 700 | 5 320–10 644 | 7 863 | expert 6 632 (6/6), intermediate 9 390 (6/6) | 12 of 12 | 5 000 |
| ensemble, no mask (`ens-nomask`) | 12 | 12 | 0 | 9 372 | 7 713–17 425 | 10 852 | expert 9 372 (6/6), intermediate 10 036 (6/6) | 12 of 12 | 7 000 |
| ensemble, mask 0.7 (`ens-p07`) | 12 | 12 | 3 | 7 608 | 5 106–11 000 | 7 730 | expert 6 505 (6/6), intermediate 8 128 (6/6) | 12 of 12 | 6 000 |
| controlled asking, no mask (`asks-ctrl-nomask`) | 12 | 12 | 0 | 9 752 | 6 960–16 111 | 10 222 | expert 8 525 (6/6), intermediate 10 086 (6/6) | 12 of 12 | 7 000 |
| controlled asking, mask 0.7 (`asks-ctrl-p07`) | 12 | 12 | 0 | 8 158 | 6 319–9 472 | 8 078 | expert 7 635 (6/6), intermediate 8 690 (6/6) | 12 of 12 | 6 000 |
| ensemble, UTD 5 (`ens-g5`) | 12 | 12 | 2 | 7 248 | 5 225–9 214 | 7 237 | expert 6 209 (6/6), intermediate 8 280 (6/6) | 12 of 12 | 6 000 |
| HIL-SERL, UTD 5 (`hilserl-g5`) | 12 | 12 | 0 | 10 757 | 6 266–14 267 | 10 298 | expert 12 281 (6/6), intermediate 8 286 (6/6) | 12 of 12 | 9 000 |

Pairs of the same operator and seed, positive difference = the first arm converges **sooner** (environment steps; a run that did not converge counts with its cap). The sign test uses only which run converged first. Differences below 1 000 steps count as ties: they only show when an episode happened to end. No correction for the number of comparisons.

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 4 / 1 / 7 | 0 / 0 | +906 | 0.375 | 0.312 | +544, p 0.625 (dropped int02 s1: +4 892) | not distinguishable |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 8 / 1 / 3 | 0 / 0 | +1 935 | 0.039 | 0.020 | +1 463, p 0.070 (dropped exp02 s1: +7 128) | consistent: holds pair by pair and without the most extreme pair |
| imitate all, limit vs careful: imitate all, limit | 12 | 0 / 4 / 8 | 0 / 0 | −887 | 0.125 | 0.125 | −524, p 0.250 (dropped int01 s0: −4 880) | suggestive, not significant |
| controlled asking vs controlled random requests | 12 | 10 / 0 / 2 | 0 / 0 | +3 017 | 0.002 | 0.002 | +2 700, p 0.004 (dropped int02 s0: +6 508) | consistent: holds pair by pair and without the most extreme pair |
| controlled asking vs ensemble, keep everything | 12 | 2 / 5 / 5 | 0 / 0 | −249 | 0.453 | 0.469 | −638, p 0.219 (dropped int01 s1: +4 039) | not distinguishable |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 9 / 0 / 3 | 0 / 0 | +2 138 | 0.004 | 0.004 | +1 860, p 0.008 (dropped int01 s1: +5 199) | consistent: holds pair by pair and without the most extreme pair |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 2 / 2 / 8 | 0 / 0 | −127 | 1.000 | 0.875 | +61, p 1.000 (dropped exp01 s0: −2 195) | not distinguishable |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 3 / 3 / 6 | 0 / 0 | −742 | 1.000 | 0.688 | −33, p 1.000 (dropped exp01 s1: −8 533) | not distinguishable |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 7 / 4 / 1 | 0 / 0 | +256 | 0.549 | 0.577 | +923, p 0.344 (dropped exp01 s1: −7 081) | not distinguishable |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 3 / 5 / 4 | 0 / 0 | −311 | 0.727 | 0.461 | −104, p 1.000 (dropped exp02 s1: −2 585) | not distinguishable |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 3 / 2 / 7 | 0 / 0 | +172 | 1.000 | 0.625 | −78, p 1.000 (dropped int02 s0: +2 915) | not distinguishable |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 2 / 4 / 6 | 0 / 0 | −690 | 0.688 | 0.312 | −118, p 1.000 (dropped int02 s1: −6 975) | not distinguishable |
| AQI without imitation vs ensemble, keep everything | 12 | 0 / 7 / 5 | 0 / 0 | −1 372 | 0.016 | 0.016 | −1 121, p 0.031 (dropped exp01 s1: −4 127) | consistent: holds pair by pair and without the most extreme pair |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 2 / 4 / 6 | 0 / 0 | −630 | 0.688 | 0.562 | −213, p 1.000 (dropped exp02 s1: −5 221) | not distinguishable |
| AQI without imitation vs controlled asking | 12 | 2 / 5 / 5 | 0 / 0 | −1 123 | 0.453 | 0.156 | −740, p 0.688 (dropped exp02 s1: −5 342) | not distinguishable |
| AQI with imitation (limit) vs AQI without imitation | 12 | 11 / 0 / 1 | 0 / 0 | +3 510 | < 0.001 | < 0.001 | +3 239, p 0.002 (dropped exp02 s1: +6 487) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 1 / 9 / 2 | 0 / 0 | −2 229 | 0.021 | 0.014 | −1 814, p 0.039 (dropped int02 s0: −6 789) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 1 / 9 / 2 | 0 / 0 | −2 142 | 0.021 | 0.014 | −1 799, p 0.039 (dropped int02 s0: −5 906) | consistent: holds pair by pair and without the most extreme pair |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 7 / 1 / 4 | 0 / 0 | +2 117 | 0.070 | 0.023 | +1 626, p 0.125 (dropped int01 s0: +7 513) | suggestive, not significant |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 8 / 1 / 3 | 0 / 0 | +2 029 | 0.039 | 0.020 | +1 554, p 0.070 (dropped int01 s0: +7 263) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 3 / 3 / 6 | 0 / 0 | −13 | 1.000 | 1.000 | −392, p 1.000 (dropped exp01 s1: +4 148) | not distinguishable |
| ensemble, no mask vs ensemble, keep everything | 12 | 1 / 7 / 4 | 0 / 0 | −2 915 | 0.070 | 0.023 | −2 304, p 0.125 (dropped int02 s1: −9 632) | suggestive, not significant |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 4 / 3 / 5 | 0 / 0 | +208 | 1.000 | 1.000 | +528, p 0.688 (dropped int00 s0: −3 318) | not distinguishable |
| controlled asking, no mask vs controlled asking | 12 | 2 / 7 / 3 | 0 / 0 | −2 037 | 0.180 | 0.098 | −1 401, p 0.289 (dropped int01 s1: −9 028) | suggestive, not significant |
| controlled asking, mask 0.7 vs controlled asking | 12 | 2 / 2 / 8 | 0 / 0 | +108 | 1.000 | 0.875 | +363, p 1.000 (dropped exp02 s1: −2 694) | not distinguishable |
| controlled asking, no mask vs controlled random requests | 12 | 8 / 3 / 1 | 0 / 0 | +980 | 0.227 | 0.465 | +1 524, p 0.109 (dropped exp02 s1: −4 997) | not distinguishable |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 11 / 0 / 1 | 0 / 0 | +3 125 | < 0.001 | < 0.001 | +2 804, p 0.002 (dropped int01 s1: +6 652) | consistent: holds pair by pair and without the most extreme pair |

*The same comparisons with the ruler check* (first of two checkpoints in a row with at least 8 of 9 poses solved; every run has the same checkpoints, so equal values tie; *not converged* = never reached it):

| contrast | pairs | sooner / later / tie | not converged (first arm / reference) | mean difference | sign test p | Wilcoxon p | without the most extreme pair | reading |
|---|---|---|---|---|---|---|---|---|
| imitate, discard lowest 40 %, limit vs imitate all, limit | 12 | 6 / 2 / 4 | 0 / 0 | +500 | 0.289 | 0.641 | +182, p 0.453 (dropped int01 s0: +4 000) | not distinguishable |
| imitate, discard lowest 40 %, limit vs imitate, random 40 % out, limit | 12 | 6 / 1 / 5 | 0 / 0 | +1 833 | 0.125 | 0.125 | +1 091, p 0.219 (dropped int02 s1: +10 000) | suggestive, not significant |
| imitate all, limit vs careful: imitate all, limit | 12 | 1 / 7 / 4 | 0 / 0 | −1 500 | 0.070 | 0.055 | −1 091, p 0.125 (dropped int01 s0: −6 000) | suggestive, not significant |
| controlled asking vs controlled random requests | 12 | 9 / 2 / 1 | 0 / 0 | +2 833 | 0.065 | 0.021 | +2 545, p 0.109 (dropped exp00 s0: +6 000) | suggestive, not significant |
| controlled asking vs ensemble, keep everything | 12 | 3 / 5 / 4 | 0 / 0 | −333 | 0.727 | 0.812 | +182, p 1.000 (dropped exp01 s0: −6 000) | not distinguishable |
| AQI with imitation (limit) vs ensemble, keep everything | 12 | 9 / 2 / 1 | 1 / 0 | +833 | 0.065 | 0.094 | +2 182, p 0.021 (dropped int02 s1: −14 000) | suggestive, not significant |
| AQI with imitation (limit) vs imitate, discard lowest 40 %, limit | 12 | 1 / 3 / 8 | 1 / 0 | −1 333 | 0.625 | 0.500 | −182, p 1.000 (dropped int02 s1: −14 000) | not distinguishable |
| no imitation: discard lowest 40 % vs ensemble, keep everything | 12 | 3 / 4 / 5 | 0 / 0 | −333 | 1.000 | 0.828 | +364, p 1.000 (dropped exp01 s1: −8 000) | not distinguishable |
| no imitation: discard lowest 40 % vs no imitation: random 40 % out | 12 | 5 / 2 / 5 | 0 / 0 | +0 | 0.453 | 0.766 | +727, p 0.219 (dropped exp01 s1: −8 000) | not distinguishable |
| no imitation: re-weight by the score vs ensemble, keep everything | 12 | 2 / 6 / 4 | 0 / 0 | −833 | 0.289 | 0.344 | −1 273, p 0.125 (dropped int01 s0: +4 000) | not distinguishable |
| no imitation: outcome filter vs ensemble, keep everything | 12 | 4 / 2 / 6 | 0 / 0 | +333 | 0.688 | 0.688 | +182, p 1.000 (dropped exp00 s0: +2 000) | not distinguishable |
| no imitation: perfect filter vs ensemble, keep everything | 12 | 1 / 6 / 5 | 0 / 0 | −1 333 | 0.125 | 0.156 | −909, p 0.219 (dropped int02 s1: −6 000) | suggestive, not significant |
| AQI without imitation vs ensemble, keep everything | 12 | 2 / 5 / 5 | 0 / 0 | −1 000 | 0.453 | 0.328 | −545, p 0.688 (dropped exp01 s1: −6 000) | not distinguishable |
| AQI without imitation vs no imitation: discard lowest 40 % | 12 | 4 / 6 / 2 | 0 / 0 | −667 | 0.754 | 0.354 | −364, p 1.000 (dropped exp01 s0: −4 000) | not distinguishable |
| AQI without imitation vs controlled asking | 12 | 4 / 6 / 2 | 0 / 0 | −667 | 0.754 | 0.354 | −364, p 1.000 (dropped exp02 s1: −4 000) | not distinguishable |
| AQI with imitation (limit) vs AQI without imitation | 12 | 9 / 1 / 2 | 1 / 0 | +1 833 | 0.021 | 0.088 | +3 273, p 0.004 (dropped int02 s1: −14 000) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs HIL-SERL, UTD 20 | 12 | 0 / 7 / 5 | 0 / 0 | −2 833 | 0.016 | 0.016 | −2 000, p 0.031 (dropped int02 s0: −12 000) | consistent: holds pair by pair and without the most extreme pair |
| ensemble, UTD 20 vs ensemble, keep everything | 12 | 0 / 8 / 4 | 0 / 0 | −2 167 | 0.008 | 0.008 | −1 636, p 0.016 (dropped int02 s0: −8 000) | consistent: holds pair by pair and without the most extreme pair |
| HIL-SERL, UTD 20 vs HIL-SERL, UTD 2 | 12 | 9 / 2 / 1 | 0 / 0 | +2 667 | 0.065 | 0.016 | +2 182, p 0.109 (dropped exp00 s1: +8 000) | suggestive, not significant |
| ensemble, keep everything vs HIL-SERL, UTD 2 | 12 | 8 / 2 / 2 | 0 / 0 | +2 000 | 0.109 | 0.059 | +1 455, p 0.180 (dropped exp00 s1: +8 000) | suggestive, not significant |
| ensemble, UTD 10 vs HIL-SERL, UTD 10 | 12 | 8 / 2 / 2 | 0 / 0 | +1 833 | 0.109 | 0.043 | +1 455, p 0.180 (dropped exp01 s1: +6 000) | suggestive, not significant |
| ensemble, no mask vs ensemble, keep everything | 12 | 2 / 6 / 4 | 0 / 0 | −2 000 | 0.289 | 0.172 | −1 273, p 0.453 (dropped int02 s1: −10 000) | not distinguishable |
| ensemble, mask 0.7 vs ensemble, keep everything | 12 | 3 / 5 / 4 | 0 / 0 | −167 | 0.727 | 0.797 | −727, p 0.453 (dropped int01 s0: +6 000) | not distinguishable |
| controlled asking, no mask vs controlled asking | 12 | 4 / 4 / 4 | 0 / 0 | −1 167 | 1.000 | 0.445 | −545, p 1.000 (dropped exp02 s1: −8 000) | not distinguishable |
| controlled asking, mask 0.7 vs controlled asking | 12 | 4 / 2 / 6 | 0 / 0 | +667 | 0.688 | 0.531 | +182, p 1.000 (dropped exp01 s0: +6 000) | not distinguishable |
| controlled asking, no mask vs controlled random requests | 12 | 6 / 3 / 3 | 0 / 0 | +1 667 | 0.508 | 0.207 | +1 091, p 0.727 (dropped exp00 s0: +8 000) | not distinguishable |
| controlled asking, mask 0.7 vs controlled random requests | 12 | 9 / 0 / 3 | 0 / 0 | +3 500 | 0.004 | 0.004 | +3 091, p 0.008 (dropped exp00 s0: +8 000) | consistent: holds pair by pair and without the most extreme pair |

**Individual runs (cells)**, one row per operator and seed (*ruler per grid point*: one digit per checkpoint = poses solved out of 9, from the first environment-step checkpoint to the end; *help* = operator share of all training steps; *unaided in training* = share of the episodes in the last 6 000 steps solved without a takeover by the stochastic policy)

| run | tier | seed | AULC | success at the end | ruler per grid point | how it ended | steps to convergence | ruler check | help | takeovers | first success without help | unaided in training | final temperature | what happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `bc-cap_exp00_s0` | expert | 0 | 97.8 % | 100.0 % | `9889999999` (2 000–20 000) | whole budget; would-be stop at 5 200 | 5 200 | ≤ 2 000 | 36 % | 360 | 1 571 | 42 % | 0.0100 | 360 takeovers logged; 24 % careless |
| `bc-cap_exp00_s1` | expert | 1 | 92.2 % | 100.0 % | `5699999999` (2 000–20 000) | whole budget; would-be stop at 5 160 | 5 160 | 6 000 | 41 % | 380 | 2 866 | 37 % | 0.0100 | 380 takeovers logged; 39 % careless |
| `bc-cap_exp01_s0` | expert | 0 | 83.3 % | 100.0 % | `0688989999` (2 000–20 000) | whole budget; would-be stop at 5 033 | 5 033 | 6 000 | 41 % | 360 | 2 975 | 31 % | 0.0100 | 360 takeovers logged; 41 % careless |
| `bc-cap_exp01_s1` | expert | 1 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 192 | 5 192 | 4 000 | 41 % | 364 | 3 142 | 35 % | 0.0100 | 364 takeovers logged; 41 % careless |
| `bc-cap_exp02_s0` | expert | 0 | 88.9 % | 100.0 % | `0998999999` (2 000–20 000) | whole budget; would-be stop at 5 244 | 5 244 | 4 000 | 40 % | 376 | 3 217 | 22 % | 0.0100 | 376 takeovers logged; 35 % careless |
| `bc-cap_exp02_s1` | expert | 1 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 6 470 | 6 470 | 4 000 | 40 % | 359 | 4 416 | 41 % | 0.0100 | 359 takeovers logged; 37 % careless |
| `bc-cap_int00_s0` | intermediate | 0 | 86.7 % | 96.3 % | `2788999899` (2 000–20 000) | whole budget; would-be stop at 8 711 | 8 711 | 6 000 | 42 % | 232 | 6 689 | 19 % | 0.0100 | 232 takeovers logged; 42 % careless |
| `bc-cap_int00_s1` | intermediate | 1 | 75.6 % | 100.0 % | `0288887999` (2 000–20 000) | whole budget; would-be stop at 7 349 | 7 349 | 6 000 | 40 % | 226 | 2 446 | 16 % | 0.0100 | 226 takeovers logged; 44 % careless |
| `bc-cap_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0324999999` (2 000–20 000) | whole budget; would-be stop at 10 113 | 10 113 | 10 000 | 40 % | 226 | 6 021 | 25 % | 0.0100 | 226 takeovers logged; 33 % careless |
| `bc-cap_int01_s1` | intermediate | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 133 | 5 133 | 4 000 | 39 % | 228 | 2 454 | 34 % | 0.0100 | 228 takeovers logged; 34 % careless |
| `bc-cap_int02_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0898989999` (2 000–20 000) | whole budget; would-be stop at 5 403 | 5 403 | 4 000 | 36 % | 201 | 3 256 | 39 % | 0.0100 | 201 takeovers logged; 41 % careless |
| `bc-cap_int02_s1` | intermediate | 1 | 75.6 % | 85.2 % | `1688868896` (2 000–20 000) | whole budget; would-be stop at 9 936 | 9 936 | 6 000 | 47 % | 229 | 7 832 | 18 % | 0.0100 | 229 takeovers logged; 56 % careless |
| `bc-discard-cap_exp00_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 093 | 5 093 | ≤ 2 000 | 33 % | 351 | 2 243 | 56 % | 0.0100 | 351 takeovers logged; 24 % careless; 134 dropped (43 % of them careless); by score_filter 134 |
| `bc-discard-cap_exp00_s1` | expert | 1 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 7 253 | 7 253 | 6 000 | 40 % | 358 | 2 580 | 45 % | 0.0100 | 358 takeovers logged; 39 % careless; 112 dropped (70 % of them careless); by score_filter 112 |
| `bc-discard-cap_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 031 | 5 031 | 4 000 | 36 % | 340 | 1 888 | 48 % | 0.0100 | 340 takeovers logged; 41 % careless; 122 dropped (63 % of them careless); by score_filter 122 |
| `bc-discard-cap_exp01_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 100 | 5 100 | 4 000 | 36 % | 342 | 2 622 | 49 % | 0.0100 | 342 takeovers logged; 42 % careless; 129 dropped (68 % of them careless); by score_filter 129 |
| `bc-discard-cap_exp02_s0` | expert | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 5 135 | 5 135 | ≤ 2 000 | 39 % | 372 | 3 064 | 43 % | 0.0100 | 372 takeovers logged; 35 % careless; 139 dropped (72 % of them careless); by score_filter 139 |
| `bc-discard-cap_exp02_s1` | expert | 1 | 97.8 % | 100.0 % | `8989999999` (2 000–20 000) | whole budget; would-be stop at 5 084 | 5 084 | ≤ 2 000 | 31 % | 300 | 2 070 | 57 % | 0.0100 | 300 takeovers logged; 36 % careless; 107 dropped (72 % of them careless); by score_filter 107 |
| `bc-discard-cap_int00_s0` | intermediate | 0 | 97.8 % | 100.0 % | `7999999999` (2 000–20 000) | whole budget; would-be stop at 5 067 | 5 067 | 4 000 | 37 % | 230 | 1 319 | 43 % | 0.0100 | 230 takeovers logged; 43 % careless; 91 dropped (73 % of them careless); by score_filter 91 |
| `bc-discard-cap_int00_s1` | intermediate | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 535 | 5 535 | 4 000 | 39 % | 233 | 3 529 | 35 % | 0.0100 | 233 takeovers logged; 43 % careless; 87 dropped (68 % of them careless); by score_filter 87 |
| `bc-discard-cap_int01_s0` | intermediate | 0 | 91.1 % | 100.0 % | `5689999999` (2 000–20 000) | whole budget; would-be stop at 9 162 | 9 162 | 6 000 | 37 % | 216 | 3 058 | 45 % | 0.0100 | 216 takeovers logged; 33 % careless; 69 dropped (58 % of them careless); by score_filter 69 |
| `bc-discard-cap_int01_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 5 343 | 5 343 | 8 000 | 40 % | 237 | 3 268 | 39 % | 0.0100 | 237 takeovers logged; 36 % careless; 94 dropped (51 % of them careless); by score_filter 94 |
| `bc-discard-cap_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0469999999` (2 000–20 000) | whole budget; would-be stop at 5 222 | 5 222 | 8 000 | 37 % | 206 | 1 392 | 45 % | 0.0100 | 206 takeovers logged; 42 % careless; 76 dropped (66 % of them careless); by score_filter 76 |
| `bc-discard-cap_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0189999999` (2 000–20 000) | whole budget; would-be stop at 5 044 | 5 044 | 6 000 | 45 % | 237 | 3 006 | 15 % | 0.0100 | 237 takeovers logged; 56 % careless; 96 dropped (79 % of them careless); by score_filter 96 |
| `bc-random-cap_exp00_s0` | expert | 0 | 97.8 % | 100.0 % | `9889999999` (2 000–20 000) | whole budget; would-be stop at 5 228 | 5 228 | ≤ 2 000 | 41 % | 402 | 2 606 | 37 % | 0.0100 | 402 takeovers logged; 22 % careless; 163 dropped (22 % of them careless); by random_filter 163 |
| `bc-random-cap_exp00_s1` | expert | 1 | 94.4 % | 100.0 % | `7798999999` (2 000–20 000) | whole budget; would-be stop at 5 215 | 5 215 | 6 000 | 44 % | 380 | 2 622 | 15 % | 0.0100 | 380 takeovers logged; 39 % careless; 156 dropped (44 % of them careless); by random_filter 156 |
| `bc-random-cap_exp01_s0` | expert | 0 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 7 103 | 7 103 | 4 000 | 42 % | 383 | 2 670 | 25 % | 0.0100 | 383 takeovers logged; 41 % careless; 164 dropped (37 % of them careless); by random_filter 164 |
| `bc-random-cap_exp01_s1` | expert | 1 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 6 886 | 6 886 | 6 000 | 37 % | 338 | 4 849 | 35 % | 0.0100 | 338 takeovers logged; 42 % careless; 143 dropped (39 % of them careless); by random_filter 143 |
| `bc-random-cap_exp02_s0` | expert | 0 | 97.8 % | 100.0 % | `9899899999` (2 000–20 000) | whole budget; would-be stop at 5 035 | 5 035 | ≤ 2 000 | 39 % | 361 | 1 789 | 25 % | 0.0100 | 361 takeovers logged; 37 % careless; 154 dropped (41 % of them careless); by random_filter 154 |
| `bc-random-cap_exp02_s1` | expert | 1 | 77.8 % | 100.0 % | `0089899999` (2 000–20 000) | whole budget; would-be stop at 12 212 | 12 212 | 6 000 | 41 % | 345 | 10 200 | 21 % | 0.0100 | 345 takeovers logged; 38 % careless; 144 dropped (32 % of them careless); by random_filter 144 |
| `bc-random-cap_int00_s0` | intermediate | 0 | 73.3 % | 88.9 % | `5189568789` (2 000–20 000) | whole budget; would-be stop at 7 264 | 7 264 | 6 000 | 43 % | 240 | 2 174 | 39 % | 0.0100 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 240 takeovers logged; 42 % careless; 104 dropped (40 % of them careless); by random_filter 104 |
| `bc-random-cap_int00_s1` | intermediate | 1 | 84.4 % | 100.0 % | `0769999999` (2 000–20 000) | whole budget; would-be stop at 5 475 | 5 475 | 8 000 | 40 % | 228 | 2 424 | 24 % | 0.0100 | 228 takeovers logged; 44 % careless; 99 dropped (47 % of them careless); by random_filter 99 |
| `bc-random-cap_int01_s0` | intermediate | 0 | 64.4 % | 96.3 % | `0016997998` (2 000–20 000) | whole budget; would-be stop at 12 495 | 12 495 | 10 000 | 40 % | 235 | 4 248 | 30 % | 0.0100 | 235 takeovers logged; 32 % careless; 100 dropped (34 % of them careless); by random_filter 100 |
| `bc-random-cap_int01_s1` | intermediate | 1 | 85.6 % | 96.3 % | `2778999899` (2 000–20 000) | whole budget; would-be stop at 9 381 | 9 381 | 8 000 | 41 % | 240 | 5 097 | 25 % | 0.0100 | 240 takeovers logged; 36 % careless; 103 dropped (35 % of them careless); by random_filter 103 |
| `bc-random-cap_int02_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0989898999` (2 000–20 000) | whole budget; would-be stop at 7 994 | 7 994 | 4 000 | 35 % | 202 | 3 796 | 28 % | 0.0100 | 202 takeovers logged; 41 % careless; 87 dropped (49 % of them careless); by random_filter 87 |
| `bc-random-cap_int02_s1` | intermediate | 1 | 76.7 % | 92.6 % | `0797786988` (2 000–20 000) | whole budget; would-be stop at 7 001 | 7 001 | 16 000 | 43 % | 228 | 4 743 | 9 % | 0.0100 | 228 takeovers logged; 56 % careless; 98 dropped (57 % of them careless); by random_filter 98 |
| `careful/bc-cap_exp00_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 085 | 5 085 | 4 000 | 26 % | 333 | 2 040 | 56 % | 0.0100 | 333 takeovers logged |
| `careful/bc-cap_exp00_s1` | expert | 1 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 013 | 5 013 | 4 000 | 29 % | 371 | 1 425 | 48 % | 0.0100 | 371 takeovers logged |
| `careful/bc-cap_exp01_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 063 | 5 063 | ≤ 2 000 | 23 % | 313 | 2 581 | 56 % | 0.0100 | 313 takeovers logged |
| `careful/bc-cap_exp01_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 693 | 5 693 | 4 000 | 25 % | 347 | 3 687 | 46 % | 0.0100 | 347 takeovers logged |
| `careful/bc-cap_exp02_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 062 | 5 062 | ≤ 2 000 | 26 % | 342 | 2 276 | 58 % | 0.0100 | 342 takeovers logged |
| `careful/bc-cap_exp02_s1` | expert | 1 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 7 094 | 7 094 | ≤ 2 000 | 29 % | 348 | 2 438 | 51 % | 0.0100 | 348 takeovers logged |
| `careful/bc-cap_int00_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0799899999` (2 000–20 000) | whole budget; would-be stop at 7 287 | 7 287 | 6 000 | 32 % | 237 | 2 806 | 45 % | 0.0100 | 237 takeovers logged |
| `careful/bc-cap_int00_s1` | intermediate | 1 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 6 060 | 6 060 | 4 000 | 33 % | 227 | 4 023 | 52 % | 0.0100 | 227 takeovers logged |
| `careful/bc-cap_int01_s0` | intermediate | 0 | 91.1 % | 100.0 % | `1999999999` (2 000–20 000) | whole budget; would-be stop at 5 233 | 5 233 | 4 000 | 32 % | 225 | 3 147 | 45 % | 0.0100 | 225 takeovers logged |
| `careful/bc-cap_int01_s1` | intermediate | 1 | 96.7 % | 100.0 % | `7899999999` (2 000–20 000) | whole budget; would-be stop at 5 945 | 5 945 | 4 000 | 28 % | 208 | 3 689 | 53 % | 0.0100 | 208 takeovers logged |
| `careful/bc-cap_int02_s0` | intermediate | 0 | 87.8 % | 100.0 % | `0898999999` (2 000–20 000) | whole budget; would-be stop at 5 187 | 5 187 | 4 000 | 32 % | 198 | 2 189 | 47 % | 0.0100 | 198 takeovers logged |
| `careful/bc-cap_int02_s1` | intermediate | 1 | 94.4 % | 100.0 % | `6898999999` (2 000–20 000) | whole budget; would-be stop at 5 583; retried: the first attempt diverged (NaN within 100 learner steps) | 5 583 | 4 000 | 33 % | 223 | 3 549 | 51 % | 0.0100 | 223 takeovers logged |
| `random-ctrl_exp00_s0` | expert | 0 | 61.1 % | 100.0 % | `0102799999` (2 000–20 000) | whole budget; would-be stop at 10 322 | 10 322 | 12 000 | 26 % | 451 | 8 313 | 61 % | 0.0007 | 451 takeovers logged; 90 % requested; 25 % careless |
| `random-ctrl_exp00_s1` | expert | 1 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 13 098 | 13 098 | 12 000 | 26 % | 456 | 11 079 | 62 % | 0.0006 | 456 takeovers logged; 90 % requested; 38 % careless |
| `random-ctrl_exp01_s0` | expert | 0 | 71.1 % | 100.0 % | `0028999999` (2 000–20 000) | whole budget; would-be stop at 9 265 | 9 265 | 8 000 | 26 % | 456 | 7 226 | 61 % | 0.0007 | 456 takeovers logged; 87 % requested; 40 % careless |
| `random-ctrl_exp01_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 634 | 7 634 | 6 000 | 26 % | 474 | 5 611 | 62 % | 0.0008 | 474 takeovers logged; 84 % requested; 44 % careless |
| `random-ctrl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 10 333 | 10 333 | 6 000 | 26 % | 461 | 6 262 | 65 % | 0.0007 | 461 takeovers logged; 87 % requested; 35 % careless |
| `random-ctrl_exp02_s1` | expert | 1 | 78.9 % | 100.0 % | `0099998999` (2 000–20 000) | whole budget; would-be stop at 8 409 | 8 409 | 6 000 | 26 % | 459 | 6 384 | 64 % | 0.0008 | 459 takeovers logged; 85 % requested; 40 % careless |
| `random-ctrl_int00_s0` | intermediate | 0 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 12 903 | 12 903 | 12 000 | 25 % | 328 | 10 894 | 74 % | 0.0007 | 328 takeovers logged; 46 % requested; 47 % careless |
| `random-ctrl_int00_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0009499999` (2 000–20 000) | whole budget; would-be stop at 12 087 | 12 087 | 12 000 | 25 % | 321 | 8 045 | 75 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 321 takeovers logged; 43 % requested; 40 % careless |
| `random-ctrl_int01_s0` | intermediate | 0 | 51.1 % | 100.0 % | `0000298999` (2 000–20 000) | whole budget; would-be stop at 11 465 | 11 465 | 12 000 | 25 % | 346 | 9 462 | 70 % | 0.0007 | 346 takeovers logged; 54 % requested; 42 % careless |
| `random-ctrl_int01_s1` | intermediate | 1 | 53.3 % | 100.0 % | `0000498999` (2 000–20 000) | whole budget; would-be stop at 12 971 | 12 971 | 12 000 | 25 % | 312 | 10 765 | 75 % | 0.0006 | 312 takeovers logged; 52 % requested; 35 % careless |
| `random-ctrl_int02_s0` | intermediate | 0 | 60.0 % | 100.0 % | `0001899999` (2 000–20 000) | whole budget; would-be stop at 14 240 | 14 240 | 10 000 | 25 % | 316 | 10 035 | 74 % | 0.0006 | 316 takeovers logged; 50 % requested; 44 % careless |
| `random-ctrl_int02_s1` | intermediate | 1 | 53.3 % | 100.0 % | `0000489999` (2 000–20 000) | whole budget; would-be stop at 11 704 | 11 704 | 12 000 | 26 % | 315 | 9 689 | 74 % | 0.0006 | 315 takeovers logged; 52 % requested; 47 % careless |
| `asks-ctrl_exp00_s0` | expert | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 8 584 | 8 584 | 6 000 | 26 % | 393 | 6 392 | 70 % | 0.0007 | 393 takeovers logged; 80 % requested; 22 % careless |
| `asks-ctrl_exp00_s1` | expert | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 7 881 | 7 881 | 8 000 | 26 % | 368 | 5 855 | 69 % | 0.0006 | 368 takeovers logged; 82 % requested; 39 % careless |
| `asks-ctrl_exp01_s0` | expert | 0 | 76.7 % | 100.0 % | `0269799999` (2 000–20 000) | whole budget; would-be stop at 7 437 | 7 437 | 12 000 | 27 % | 398 | 5 426 | 65 % | 0.0006 | 398 takeovers logged; 79 % requested; 42 % careless |
| `asks-ctrl_exp01_s1` | expert | 1 | 87.8 % | 100.0 % | `3968899999` (2 000–20 000) | whole budget; would-be stop at 7 377 | 7 377 | 8 000 | 26 % | 369 | 5 098 | 67 % | 0.0007 | 369 takeovers logged; 80 % requested; 41 % careless |
| `asks-ctrl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 190 | 7 190 | 6 000 | 26 % | 383 | 5 160 | 73 % | 0.0005 | 383 takeovers logged; 81 % requested; 35 % careless |
| `asks-ctrl_exp02_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 6 490 | 6 490 | 4 000 | 27 % | 396 | 4 355 | 71 % | 0.0006 | 396 takeovers logged; 82 % requested; 37 % careless |
| `asks-ctrl_int00_s0` | intermediate | 0 | 73.3 % | 100.0 % | `0129999999` (2 000–20 000) | whole budget; would-be stop at 9 661 | 9 661 | 8 000 | 25 % | 285 | 5 357 | 80 % | 0.0007 | 285 takeovers logged; 38 % requested; 47 % careless |
| `asks-ctrl_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 037 | 8 037 | 6 000 | 25 % | 250 | 6 017 | 79 % | 0.0006 | 250 takeovers logged; 39 % requested; 45 % careless |
| `asks-ctrl_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 870 | 10 870 | 8 000 | 26 % | 265 | 6 771 | 73 % | 0.0007 | 265 takeovers logged; 47 % requested; 32 % careless |
| `asks-ctrl_int01_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 083 | 7 083 | 6 000 | 25 % | 267 | 3 077 | 81 % | 0.0007 | 267 takeovers logged; 44 % requested; 34 % careless |
| `asks-ctrl_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 732 | 7 732 | 6 000 | 25 % | 246 | 5 719 | 81 % | 0.0007 | 246 takeovers logged; 30 % requested; 43 % careless |
| `asks-ctrl_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 9 886 | 9 886 | 8 000 | 26 % | 259 | 7 662 | 76 % | 0.0007 | 259 takeovers logged; 36 % requested; 55 % careless |
| `keepall_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 756 | 6 756 | 6 000 | 45 % | 395 | 4 744 | 73 % | 0.0007 | 395 takeovers logged; 22 % careless |
| `keepall_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `1089999999` (2 000–20 000) | whole budget; would-be stop at 8 434 | 8 434 | 6 000 | 51 % | 384 | 6 328 | 53 % | 0.0007 | 384 takeovers logged; 39 % careless |
| `keepall_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 008 | 7 008 | 6 000 | 49 % | 406 | 5 009 | 64 % | 0.0007 | 406 takeovers logged; 42 % careless |
| `keepall_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 641 | 5 641 | 4 000 | 47 % | 392 | 3 579 | 70 % | 0.0007 | 392 takeovers logged; 40 % careless |
| `keepall_exp02_s0` | expert | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 218 | 7 218 | 6 000 | 50 % | 427 | 5 213 | 53 % | 0.0007 | 427 takeovers logged; 34 % careless |
| `keepall_exp02_s1` | expert | 1 | 85.6 % | 100.0 % | `0698999999` (2 000–20 000) | whole budget; would-be stop at 7 776 | 7 776 | 6 000 | 53 % | 424 | 3 737 | 52 % | 0.0008 | 424 takeovers logged; 38 % careless |
| `keepall_int00_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 7 682 | 7 682 | 6 000 | 34 % | 169 | 5 645 | 91 % | 0.0007 | 169 takeovers logged; 39 % careless |
| `keepall_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 151 | 8 151 | 6 000 | 31 % | 153 | 6 095 | 97 % | 0.0007 | 153 takeovers logged; 39 % careless |
| `keepall_int01_s0` | intermediate | 0 | 67.8 % | 100.0 % | `0019789999` (2 000–20 000) | whole budget; would-be stop at 9 608 | 9 608 | 12 000 | 35 % | 176 | 3 343 | 93 % | 0.0007 | 176 takeovers logged; 32 % careless |
| `keepall_int01_s1` | intermediate | 1 | 55.6 % | 100.0 % | `0000698999` (2 000–20 000) | whole budget; would-be stop at 11 122 | 11 122 | 12 000 | 34 % | 173 | 9 121 | 88 % | 0.0007 | 173 takeovers logged; 34 % careless |
| `keepall_int02_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 8 056 | 8 056 | 6 000 | 29 % | 150 | 4 005 | 95 % | 0.0006 | 150 takeovers logged; 43 % careless |
| `keepall_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 793 | 7 793 | 6 000 | 34 % | 168 | 3 793 | 91 % | 0.0007 | 168 takeovers logged; 56 % careless |
| `aqi-ctrl-cap_exp00_s0` | expert | 0 | 98.9 % | 100.0 % | `8999999999` (2 000–20 000) | whole budget; would-be stop at 5 551 | 5 551 | ≤ 2 000 | 26 % | 335 | 3 538 | 46 % | 0.0100 | 335 takeovers logged; 92 % requested; 23 % careless; 122 dropped (42 % of them careless); by score_filter 122 |
| `aqi-ctrl-cap_exp00_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 082 | 5 082 | 4 000 | 26 % | 351 | 2 910 | 42 % | 0.0100 | 351 takeovers logged; 93 % requested; 38 % careless; 118 dropped (71 % of them careless); by score_filter 118 |
| `aqi-ctrl-cap_exp01_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 7 226 | 7 226 | 4 000 | 25 % | 314 | 2 275 | 62 % | 0.0100 | 314 takeovers logged; 91 % requested; 41 % careless; 113 dropped (73 % of them careless); by score_filter 113 |
| `aqi-ctrl-cap_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 248 | 5 248 | 4 000 | 26 % | 327 | 2 369 | 54 % | 0.0100 | 327 takeovers logged; 94 % requested; 43 % careless; 120 dropped (70 % of them careless); by score_filter 120 |
| `aqi-ctrl-cap_exp02_s0` | expert | 0 | 93.3 % | 100.0 % | `3999999999` (2 000–20 000) | whole budget; would-be stop at 5 120 | 5 120 | 4 000 | 26 % | 337 | 3 118 | 57 % | 0.0100 | 337 takeovers logged; 94 % requested; 36 % careless; 124 dropped (70 % of them careless); by score_filter 124 |
| `aqi-ctrl-cap_exp02_s1` | expert | 1 | 94.4 % | 100.0 % | `4999999999` (2 000–20 000) | whole budget; would-be stop at 5 345 | 5 345 | 4 000 | 25 % | 338 | 2 243 | 44 % | 0.0100 | 338 takeovers logged; 92 % requested; 39 % careless; 124 dropped (65 % of them careless); by score_filter 124 |
| `aqi-ctrl-cap_int00_s0` | intermediate | 0 | 95.6 % | 100.0 % | `5999999999` (2 000–20 000) | whole budget; would-be stop at 5 345 | 5 345 | 4 000 | 26 % | 267 | 2 420 | 27 % | 0.0100 | 267 takeovers logged; 60 % requested; 46 % careless; 105 dropped (56 % of them careless); by score_filter 105 |
| `aqi-ctrl-cap_int00_s1` | intermediate | 1 | 87.8 % | 100.0 % | `0898999999` (2 000–20 000) | whole budget; would-be stop at 5 354 | 5 354 | 4 000 | 26 % | 283 | 2 563 | 18 % | 0.0100 | 283 takeovers logged; 62 % requested; 40 % careless; 105 dropped (52 % of them careless); by score_filter 105 |
| `aqi-ctrl-cap_int01_s0` | intermediate | 0 | 87.8 % | 100.0 % | `5698879999` (2 000–20 000) | whole budget; would-be stop at 7 190 | 7 190 | 6 000 | 26 % | 244 | 947 | 20 % | 0.0100 | 244 takeovers logged; 63 % requested; 31 % careless; 77 dropped (30 % of them careless); by score_filter 77 |
| `aqi-ctrl-cap_int01_s1` | intermediate | 1 | 85.6 % | 96.3 % | `0979899998` (2 000–20 000) | whole budget; would-be stop at 5 923 | 5 923 | 8 000 | 26 % | 259 | 3 807 | 13 % | 0.0100 | 259 takeovers logged; 65 % requested; 35 % careless; 91 dropped (47 % of them careless); by score_filter 91 |
| `aqi-ctrl-cap_int02_s0` | intermediate | 0 | 82.2 % | 100.0 % | `0849899999` (2 000–20 000) | whole budget; would-be stop at 5 160 | 5 160 | 8 000 | 26 % | 206 | 2 465 | 10 % | 0.0100 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 206 takeovers logged; 50 % requested; 42 % careless; 71 dropped (51 % of them careless); by score_filter 71 |
| `aqi-ctrl-cap_int02_s1` | intermediate | 1 | 67.8 % | 74.1 % | `0975767677` (2 000–20 000) | whole budget; would-be stop at 7 047 | 7 047 | not reached | 25 % | 207 | 5 021 | 0 % | 0.0100 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 207 takeovers logged; 52 % requested; 54 % careless; 69 dropped (55 % of them careless); by score_filter 69 |
| `discard_exp00_s0` | expert | 0 | 87.8 % | 100.0 % | `2599999999` (2 000–20 000) | whole budget; would-be stop at 6 978 | 6 978 | 6 000 | 46 % | 384 | 4 958 | 69 % | 0.0007 | 384 takeovers logged; 23 % careless; 164 dropped (31 % of them careless); by score_filter 164 |
| `discard_exp00_s1` | expert | 1 | 91.1 % | 100.0 % | `1999999999` (2 000–20 000) | whole budget; would-be stop at 5 156 | 5 156 | 4 000 | 59 % | 467 | 2 234 | 53 % | 0.0007 | 467 takeovers logged; 37 % careless; 190 dropped (43 % of them careless); by score_filter 190 |
| `discard_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `1098999999` (2 000–20 000) | whole budget; would-be stop at 7 420 | 7 420 | 6 000 | 48 % | 380 | 5 408 | 61 % | 0.0007 | 380 takeovers logged; 41 % careless; 158 dropped (54 % of them careless); by score_filter 158 |
| `discard_exp01_s1` | expert | 1 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 14 174 | 14 174 | 12 000 | 54 % | 370 | 12 137 | 51 % | 0.0007 | 370 takeovers logged; 41 % careless; 127 dropped (63 % of them careless); by score_filter 127 |
| `discard_exp02_s0` | expert | 0 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 10 465 | 10 465 | 8 000 | 43 % | 358 | 8 450 | 55 % | 0.0008 | 358 takeovers logged; 37 % careless; 160 dropped (57 % of them careless); by score_filter 160 |
| `discard_exp02_s1` | expert | 1 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 6 611 | 6 611 | 6 000 | 54 % | 411 | 4 548 | 67 % | 0.0007 | 411 takeovers logged; 38 % careless; 165 dropped (59 % of them careless); by score_filter 165 |
| `discard_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 503 | 8 503 | 8 000 | 30 % | 165 | 6 428 | 93 % | 0.0007 | 165 takeovers logged; 40 % careless; 61 dropped (54 % of them careless); by score_filter 61 |
| `discard_int00_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 7 088 | 7 088 | 8 000 | 35 % | 181 | 5 039 | 94 % | 0.0007 | 181 takeovers logged; 41 % careless; 71 dropped (69 % of them careless); by score_filter 71 |
| `discard_int01_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 11 447 | 11 447 | 6 000 | 32 % | 180 | 5 327 | 91 % | 0.0007 | 180 takeovers logged; 33 % careless; 71 dropped (35 % of them careless); by score_filter 71 |
| `discard_int01_s1` | intermediate | 1 | 62.2 % | 100.0 % | `0012989999` (2 000–20 000) | whole budget; would-be stop at 10 604 | 10 604 | 10 000 | 30 % | 148 | 8 596 | 96 % | 0.0008 | 148 takeovers logged; 32 % careless; 45 dropped (60 % of them careless); by score_filter 45 |
| `discard_int02_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 245 | 7 245 | 6 000 | 30 % | 155 | 1 479 | 96 % | 0.0007 | 155 takeovers logged; 42 % careless; 59 dropped (56 % of them careless); by score_filter 59 |
| `discard_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 452 | 8 452 | 6 000 | 32 % | 166 | 6 326 | 92 % | 0.0006 | 166 takeovers logged; 57 % careless; 72 dropped (76 % of them careless); by score_filter 72 |
| `discard-random_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `2499999999` (2 000–20 000) | whole budget; would-be stop at 5 603 | 5 603 | 6 000 | 45 % | 391 | 3 604 | 74 % | 0.0006 | 391 takeovers logged; 23 % careless; 166 dropped (22 % of them careless); by random_filter 166 |
| `discard-random_exp00_s1` | expert | 1 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 263 | 6 263 | 6 000 | 48 % | 411 | 4 247 | 61 % | 0.0006 | 411 takeovers logged; 39 % careless; 174 dropped (42 % of them careless); by random_filter 174 |
| `discard-random_exp01_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 182 | 5 182 | 4 000 | 51 % | 406 | 3 172 | 73 % | 0.0007 | 406 takeovers logged; 42 % careless; 166 dropped (37 % of them careless); by random_filter 166 |
| `discard-random_exp01_s1` | expert | 1 | 88.9 % | 100.0 % | `0999899999` (2 000–20 000) | whole budget; would-be stop at 7 093 | 7 093 | 4 000 | 51 % | 404 | 2 630 | 61 % | 0.0007 | 404 takeovers logged; 41 % careless; 168 dropped (38 % of them careless); by random_filter 168 |
| `discard-random_exp02_s0` | expert | 0 | 62.2 % | 100.0 % | `0002999999` (2 000–20 000) | whole budget; would-be stop at 11 867 | 11 867 | 10 000 | 52 % | 396 | 9 857 | 57 % | 0.0007 | 396 takeovers logged; 35 % careless; 168 dropped (39 % of them careless); by random_filter 168 |
| `discard-random_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 619 | 8 619 | 6 000 | 42 % | 363 | 6 614 | 70 % | 0.0007 | 363 takeovers logged; 37 % careless; 151 dropped (32 % of them careless); by random_filter 151 |
| `discard-random_int00_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 10 109 | 10 109 | 8 000 | 33 % | 174 | 6 089 | 93 % | 0.0007 | 174 takeovers logged; 39 % careless; 74 dropped (36 % of them careless); by random_filter 74 |
| `discard-random_int00_s1` | intermediate | 1 | 67.8 % | 100.0 % | `0008989999` (2 000–20 000) | whole budget; would-be stop at 12 820 | 12 820 | 8 000 | 32 % | 167 | 8 756 | 95 % | 0.0007 | 167 takeovers logged; 39 % careless; 74 dropped (39 % of them careless); by random_filter 74 |
| `discard-random_int01_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 10 061 | 10 061 | 8 000 | 32 % | 173 | 5 828 | 90 % | 0.0007 | 173 takeovers logged; 31 % careless; 74 dropped (32 % of them careless); by random_filter 74 |
| `discard-random_int01_s1` | intermediate | 1 | 60.0 % | 100.0 % | `0000999999` (2 000–20 000) | whole budget; would-be stop at 10 493 | 10 493 | 10 000 | 29 % | 145 | 8 485 | 96 % | 0.0007 | 145 takeovers logged; 33 % careless; 66 dropped (36 % of them careless); by random_filter 66 |
| `discard-random_int02_s0` | intermediate | 0 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 8 373 | 8 373 | 8 000 | 37 % | 183 | 6 182 | 90 % | 0.0007 | 183 takeovers logged; 43 % careless; 81 dropped (52 % of them careless); by random_filter 81 |
| `discard-random_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 733 | 10 733 | 8 000 | 34 % | 172 | 6 722 | 95 % | 0.0006 | 172 takeovers logged; 55 % careless; 73 dropped (59 % of them careless); by random_filter 73 |
| `reweight_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 668 | 5 668 | 4 000 | 44 % | 395 | 3 640 | 76 % | 0.0006 | 395 takeovers logged; 22 % careless |
| `reweight_exp00_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 079 | 7 079 | 6 000 | 50 % | 416 | 5 071 | 68 % | 0.0007 | 416 takeovers logged; 39 % careless |
| `reweight_exp01_s0` | expert | 0 | 83.3 % | 100.0 % | `1569999999` (2 000–20 000) | whole budget; would-be stop at 6 398 | 6 398 | 8 000 | 46 % | 362 | 4 273 | 77 % | 0.0007 | 362 takeovers logged; 41 % careless |
| `reweight_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 6 749 | 6 749 | 6 000 | 42 % | 337 | 4 727 | 76 % | 0.0007 | 337 takeovers logged; 42 % careless |
| `reweight_exp02_s0` | expert | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 453 | 9 453 | 8 000 | 50 % | 405 | 7 418 | 50 % | 0.0006 | 405 takeovers logged; 34 % careless |
| `reweight_exp02_s1` | expert | 1 | 85.6 % | 100.0 % | `0599999999` (2 000–20 000) | whole budget; would-be stop at 10 361 | 10 361 | 6 000 | 53 % | 399 | 6 165 | 48 % | 0.0008 | 399 takeovers logged; 38 % careless |
| `reweight_int00_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 7 416 | 7 416 | 8 000 | 33 % | 186 | 5 404 | 94 % | 0.0006 | 186 takeovers logged; 40 % careless |
| `reweight_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 836 | 7 836 | 6 000 | 34 % | 191 | 5 769 | 93 % | 0.0007 | 191 takeovers logged; 40 % careless |
| `reweight_int01_s0` | intermediate | 0 | 73.3 % | 100.0 % | `0049899999` (2 000–20 000) | whole budget; would-be stop at 10 064 | 10 064 | 8 000 | 28 % | 146 | 7 933 | 93 % | 0.0006 | 146 takeovers logged; 34 % careless |
| `reweight_int01_s1` | intermediate | 1 | 54.4 % | 100.0 % | `0000499999` (2 000–20 000) | whole budget; would-be stop at 12 127 | 12 127 | 12 000 | 32 % | 168 | 10 106 | 89 % | 0.0007 | 168 takeovers logged; 32 % careless |
| `reweight_int02_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0087999999` (2 000–20 000) | whole budget; would-be stop at 6 633 | 6 633 | 10 000 | 27 % | 142 | 4 627 | 94 % | 0.0006 | 142 takeovers logged; 41 % careless |
| `reweight_int02_s1` | intermediate | 1 | 66.7 % | 100.0 % | `0015999999` (2 000–20 000) | whole budget; would-be stop at 9 191 | 9 191 | 10 000 | 31 % | 164 | 2 531 | 95 % | 0.0007 | 164 takeovers logged; 56 % careless |
| `outcome_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 8 166 | 8 166 | 4 000 | 48 % | 408 | 4 137 | 70 % | 0.0007 | 408 takeovers logged; 24 % careless; 45 dropped (69 % of them careless); by outcome_filter 45 |
| `outcome_exp00_s1` | expert | 1 | 81.1 % | 100.0 % | `0298999999` (2 000–20 000) | whole budget; would-be stop at 7 573 | 7 573 | 6 000 | 52 % | 385 | 5 550 | 63 % | 0.0007 | 385 takeovers logged; 38 % careless; 85 dropped (65 % of them careless); by outcome_filter 85 |
| `outcome_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `2699999999` (2 000–20 000) | whole budget; would-be stop at 7 924 | 7 924 | 6 000 | 48 % | 394 | 3 725 | 69 % | 0.0007 | 394 takeovers logged; 42 % careless; 23 dropped (65 % of them careless); by outcome_filter 23 |
| `outcome_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 446 | 6 446 | 4 000 | 49 % | 410 | 4 447 | 68 % | 0.0007 | 410 takeovers logged; 42 % careless; 24 dropped (67 % of them careless); by outcome_filter 24 |
| `outcome_exp02_s0` | expert | 0 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 8 825 | 8 825 | 8 000 | 46 % | 375 | 6 796 | 65 % | 0.0006 | 375 takeovers logged; 35 % careless; 35 dropped (60 % of them careless); by outcome_filter 35 |
| `outcome_exp02_s1` | expert | 1 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 6 765 | 6 765 | 6 000 | 52 % | 428 | 4 714 | 61 % | 0.0007 | 428 takeovers logged; 38 % careless; 50 dropped (62 % of them careless); by outcome_filter 50 |
| `outcome_int00_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 5 646 | 5 646 | 6 000 | 27 % | 148 | 3 610 | 94 % | 0.0007 | 148 takeovers logged; 42 % careless; 22 dropped (68 % of them careless); by outcome_filter 22 |
| `outcome_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 299 | 7 299 | 6 000 | 28 % | 148 | 5 208 | 97 % | 0.0006 | 148 takeovers logged; 41 % careless; 37 dropped (51 % of them careless); by outcome_filter 37 |
| `outcome_int01_s0` | intermediate | 0 | 65.6 % | 100.0 % | `0005999999` (2 000–20 000) | whole budget; would-be stop at 10 181 | 10 181 | 10 000 | 35 % | 178 | 7 973 | 89 % | 0.0007 | 178 takeovers logged; 33 % careless; 57 dropped (54 % of them careless); by outcome_filter 57 |
| `outcome_int01_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0026999999` (2 000–20 000) | whole budget; would-be stop at 11 126 | 11 126 | 10 000 | 29 % | 152 | 7 119 | 93 % | 0.0006 | 152 takeovers logged; 33 % careless; 37 dropped (27 % of them careless); by outcome_filter 37 |
| `outcome_int02_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 141 | 5 141 | 4 000 | 28 % | 157 | 3 080 | 93 % | 0.0007 | 157 takeovers logged; 42 % careless; 26 dropped (23 % of them careless); by outcome_filter 26 |
| `outcome_int02_s1` | intermediate | 1 | 85.6 % | 100.0 % | `0779999999` (2 000–20 000) | whole budget; would-be stop at 8 094 | 8 094 | 8 000 | 40 % | 194 | 3 956 | 92 % | 0.0007 | 194 takeovers logged; 53 % careless; 50 dropped (56 % of them careless); by outcome_filter 50 |
| `perfect_exp00_s0` | expert | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 971 | 6 971 | 6 000 | 51 % | 445 | 4 907 | 62 % | 0.0007 | 445 takeovers logged; 25 % careless; 99 dropped (100 % of them careless); by oracle_filter 99 |
| `perfect_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 7 271 | 7 271 | 8 000 | 50 % | 393 | 5 135 | 70 % | 0.0007 | 393 takeovers logged; 38 % careless; 135 dropped (100 % of them careless); by oracle_filter 135 |
| `perfect_exp01_s0` | expert | 0 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 6 916 | 6 916 | 6 000 | 48 % | 408 | 4 908 | 68 % | 0.0007 | 408 takeovers logged; 41 % careless; 155 dropped (100 % of them careless); by oracle_filter 155 |
| `perfect_exp01_s1` | expert | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 7 383 | 7 383 | 8 000 | 44 % | 368 | 5 334 | 56 % | 0.0007 | 368 takeovers logged; 42 % careless; 145 dropped (100 % of them careless); by oracle_filter 145 |
| `perfect_exp02_s0` | expert | 0 | 76.7 % | 100.0 % | `0339999999` (2 000–20 000) | whole budget; would-be stop at 9 446 | 9 446 | 8 000 | 49 % | 380 | 7 440 | 66 % | 0.0008 | 380 takeovers logged; 35 % careless; 132 dropped (100 % of them careless); by oracle_filter 132 |
| `perfect_exp02_s1` | expert | 1 | 78.9 % | 100.0 % | `0099998999` (2 000–20 000) | whole budget; would-be stop at 7 515 | 7 515 | 6 000 | 52 % | 426 | 5 510 | 55 % | 0.0008 | 426 takeovers logged; 38 % careless; 156 dropped (100 % of them careless); by oracle_filter 156 |
| `perfect_int00_s0` | intermediate | 0 | 71.1 % | 100.0 % | `0056989999` (2 000–20 000) | whole budget; would-be stop at 8 696 | 8 696 | 10 000 | 37 % | 189 | 6 583 | 90 % | 0.0008 | 189 takeovers logged; 39 % careless; 68 dropped (100 % of them careless); by oracle_filter 68 |
| `perfect_int00_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 7 921 | 7 921 | 8 000 | 33 % | 175 | 5 803 | 94 % | 0.0007 | 175 takeovers logged; 40 % careless; 70 dropped (100 % of them careless); by oracle_filter 70 |
| `perfect_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 376 | 8 376 | 8 000 | 37 % | 185 | 6 337 | 90 % | 0.0007 | 185 takeovers logged; 35 % careless; 64 dropped (100 % of them careless); by oracle_filter 64 |
| `perfect_int01_s1` | intermediate | 1 | 61.1 % | 100.0 % | `0003799999` (2 000–20 000) | whole budget; would-be stop at 11 169 | 11 169 | 12 000 | 35 % | 182 | 9 133 | 90 % | 0.0008 | 182 takeovers logged; 36 % careless; 59 dropped (100 % of them careless); by oracle_filter 59 |
| `perfect_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 088 | 7 088 | 6 000 | 34 % | 174 | 2 834 | 92 % | 0.0006 | 174 takeovers logged; 40 % careless; 68 dropped (100 % of them careless); by oracle_filter 68 |
| `perfect_int02_s1` | intermediate | 1 | 47.8 % | 96.3 % | `0000089989` (2 000–20 000) | whole budget; would-be stop at 14 768 | 14 768 | 12 000 | 38 % | 182 | 10 737 | 92 % | 0.0006 | 182 takeovers logged; 52 % careless; 91 dropped (100 % of them careless); by oracle_filter 91 |
| `aqi-ctrl_exp00_s0` | expert | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 6 392 | 6 392 | 6 000 | 27 % | 402 | 4 389 | 68 % | 0.0006 | 402 takeovers logged; 83 % requested; 22 % careless; 148 dropped (14 % of them careless); by score_filter 148 |
| `aqi-ctrl_exp00_s1` | expert | 1 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 8 764 | 8 764 | 6 000 | 27 % | 396 | 6 762 | 66 % | 0.0007 | 396 takeovers logged; 82 % requested; 38 % careless; 157 dropped (32 % of them careless); by score_filter 157 |
| `aqi-ctrl_exp01_s0` | expert | 0 | 76.7 % | 100.0 % | `0097989999` (2 000–20 000) | whole budget; would-be stop at 8 235 | 8 235 | 10 000 | 26 % | 373 | 6 146 | 72 % | 0.0007 | 373 takeovers logged; 86 % requested; 41 % careless; 145 dropped (35 % of them careless); by score_filter 145 |
| `aqi-ctrl_exp01_s1` | expert | 1 | 72.2 % | 100.0 % | `0407999999` (2 000–20 000) | whole budget; would-be stop at 9 768 | 9 768 | 10 000 | 26 % | 378 | 7 766 | 63 % | 0.0006 | 378 takeovers logged; 81 % requested; 41 % careless; 151 dropped (34 % of them careless); by score_filter 151 |
| `aqi-ctrl_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 483 | 7 483 | 6 000 | 27 % | 389 | 3 133 | 66 % | 0.0006 | 389 takeovers logged; 83 % requested; 35 % careless; 143 dropped (39 % of them careless); by score_filter 143 |
| `aqi-ctrl_exp02_s1` | expert | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 11 832 | 11 832 | 8 000 | 26 % | 359 | 7 817 | 68 % | 0.0007 | 359 takeovers logged; 83 % requested; 37 % careless; 130 dropped (41 % of them careless); by score_filter 130 |
| `aqi-ctrl_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 298 | 9 298 | 6 000 | 25 % | 273 | 7 293 | 82 % | 0.0007 | 273 takeovers logged; 44 % requested; 45 % careless; 93 dropped (52 % of them careless); by score_filter 93 |
| `aqi-ctrl_int00_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0017999999` (2 000–20 000) | whole budget; would-be stop at 10 346 | 10 346 | 10 000 | 25 % | 277 | 5 924 | 69 % | 0.0007 | 277 takeovers logged; 40 % requested; 40 % careless; 89 dropped (52 % of them careless); by score_filter 89 |
| `aqi-ctrl_int01_s0` | intermediate | 0 | 65.6 % | 100.0 % | `0005999999` (2 000–20 000) | whole budget; would-be stop at 11 315 | 11 315 | 10 000 | 25 % | 259 | 1 018 | 76 % | 0.0007 | 259 takeovers logged; 42 % requested; 31 % careless; 96 dropped (34 % of them careless); by score_filter 96 |
| `aqi-ctrl_int01_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 10 742 | 10 742 | 8 000 | 25 % | 266 | 6 730 | 79 % | 0.0006 | 266 takeovers logged; 36 % requested; 34 % careless; 93 dropped (35 % of them careless); by score_filter 93 |
| `aqi-ctrl_int02_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0239999999` (2 000–20 000) | whole budget; would-be stop at 9 460 | 9 460 | 8 000 | 25 % | 248 | 5 380 | 80 % | 0.0007 | 248 takeovers logged; 40 % requested; 43 % careless; 86 dropped (38 % of them careless); by score_filter 86 |
| `aqi-ctrl_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0098899999` (2 000–20 000) | whole budget; would-be stop at 8 073 | 8 073 | 6 000 | 25 % | 253 | 6 042 | 81 % | 0.0007 | 253 takeovers logged; 42 % requested; 55 % careless; 93 dropped (59 % of them careless); by score_filter 93 |
| `hilserl-g20_exp00_s0` | expert | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 6 694 | 6 694 | 6 000 | 47 % | 399 | 4 676 | 72 % | 0.0007 |  |
| `hilserl-g20_exp00_s1` | expert | 1 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 7 086 | 7 086 | 6 000 | 57 % | 429 | 4 892 | 63 % | 0.0008 |  |
| `hilserl-g20_exp01_s0` | expert | 0 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 7 210 | 7 210 | 6 000 | 46 % | 367 | 5 204 | 68 % | 0.0009 |  |
| `hilserl-g20_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 8 702 | 8 702 | 6 000 | 42 % | 360 | 6 698 | 75 % | 0.0008 |  |
| `hilserl-g20_exp02_s0` | expert | 0 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 9 287 | 9 287 | 8 000 | 45 % | 363 | 7 277 | 73 % | 0.0008 |  |
| `hilserl-g20_exp02_s1` | expert | 1 | 86.7 % | 100.0 % | `0789999999` (2 000–20 000) | whole budget; would-be stop at 5 928 | 5 928 | 6 000 | 49 % | 379 | 3 823 | 75 % | 0.0008 |  |
| `hilserl-g20_int00_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 8 065 | 8 065 | 6 000 | 27 % | 144 | 6 059 | 96 % | 0.0007 |  |
| `hilserl-g20_int00_s1` | intermediate | 1 | 92.2 % | 100.0 % | `2999999999` (2 000–20 000) | whole budget; would-be stop at 5 578 | 5 578 | 4 000 | 18 % | 110 | 3 573 | 97 % | 0.0007 |  |
| `hilserl-g20_int01_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 358 | 9 358 | 8 000 | 38 % | 213 | 7 332 | 91 % | 0.0008 |  |
| `hilserl-g20_int01_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 605 | 9 605 | 8 000 | 33 % | 182 | 7 435 | 94 % | 0.0008 |  |
| `hilserl-g20_int02_s0` | intermediate | 0 | 100.0 % | 100.0 % | `9999999999` (2 000–20 000) | whole budget; would-be stop at 7 173 | 7 173 | ≤ 2 000 | 25 % | 135 | 2 358 | 97 % | 0.0007 |  |
| `hilserl-g20_int02_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 9 510 | 9 510 | 8 000 | 26 % | 130 | 5 499 | 97 % | 0.0007 |  |
| `ens-g20_exp00_s0` | expert | 0 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 949 | 7 949 | 6 000 | 43 % | 399 | 5 937 | 77 % | 0.0008 | 399 takeovers logged; 22 % careless |
| `ens-g20_exp00_s1` | expert | 1 | 85.6 % | 100.0 % | `0699989999` (2 000–20 000) | whole budget; would-be stop at 6 889 | 6 889 | 6 000 | 39 % | 330 | 4 844 | 76 % | 0.0007 | 330 takeovers logged; 38 % careless |
| `ens-g20_exp01_s0` | expert | 0 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 8 292 | 8 292 | 6 000 | 37 % | 336 | 4 278 | 80 % | 0.0006 | 336 takeovers logged; 41 % careless |
| `ens-g20_exp01_s1` | expert | 1 | 74.4 % | 100.0 % | `0329899999` (2 000–20 000) | whole budget; would-be stop at 10 250 | 10 250 | 8 000 | 46 % | 380 | 8 173 | 78 % | 0.0008 | 380 takeovers logged; 41 % careless |
| `ens-g20_exp02_s0` | expert | 0 | 84.4 % | 100.0 % | `0679999999` (2 000–20 000) | whole budget; would-be stop at 7 441 | 7 441 | 8 000 | 47 % | 375 | 5 441 | 77 % | 0.0007 | 375 takeovers logged; 35 % careless |
| `ens-g20_exp02_s1` | expert | 1 | 73.3 % | 100.0 % | `0318999999` (2 000–20 000) | whole budget; would-be stop at 10 652 | 10 652 | 8 000 | 53 % | 389 | 4 482 | 64 % | 0.0008 | 389 takeovers logged; 37 % careless |
| `ens-g20_int00_s0` | intermediate | 0 | 61.1 % | 100.0 % | `0001999999` (2 000–20 000) | whole budget; would-be stop at 11 312 | 11 312 | 10 000 | 36 % | 183 | 7 089 | 96 % | 0.0007 | 183 takeovers logged; 40 % careless |
| `ens-g20_int00_s1` | intermediate | 1 | 71.1 % | 100.0 % | `0028999999` (2 000–20 000) | whole budget; would-be stop at 9 119 | 9 119 | 8 000 | 26 % | 142 | 7 112 | 97 % | 0.0006 | 142 takeovers logged; 42 % careless |
| `ens-g20_int01_s0` | intermediate | 0 | 47.8 % | 100.0 % | `0220318999` (2 000–20 000) | whole budget; would-be stop at 12 916 | 12 916 | 14 000 | 40 % | 196 | 6 548 | 83 % | 0.0007 | 196 takeovers logged; 34 % careless |
| `ens-g20_int01_s1` | intermediate | 1 | 55.6 % | 100.0 % | `0000689999` (2 000–20 000) | whole budget; would-be stop at 12 849 | 12 849 | 12 000 | 32 % | 165 | 10 747 | 96 % | 0.0007 | 165 takeovers logged; 32 % careless |
| `ens-g20_int02_s0` | intermediate | 0 | 63.3 % | 100.0 % | `0250779999` (2 000–20 000) | whole budget; would-be stop at 13 962 | 13 962 | 14 000 | 45 % | 215 | 11 890 | 83 % | 0.0006 | 215 takeovers logged; 42 % careless |
| `ens-g20_int02_s1` | intermediate | 1 | 74.4 % | 100.0 % | `0058999999` (2 000–20 000) | whole budget; would-be stop at 9 312 | 9 312 | 8 000 | 38 % | 185 | 7 184 | 95 % | 0.0006 | 185 takeovers logged; 52 % careless |
| `hilserl_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 553 | 6 553 | 4 000 | 47 % | 424 | 4 532 | 71 % | 0.0007 |  |
| `hilserl_exp00_s1` | expert | 1 | 65.6 % | 100.0 % | `0009779999` (2 000–20 000) | whole budget; would-be stop at 8 863 | 8 863 | 14 000 | 47 % | 379 | 6 863 | 67 % | 0.0007 |  |
| `hilserl_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `0999998999` (2 000–20 000) | whole budget; would-be stop at 5 492 | 5 492 | 4 000 | 47 % | 398 | 3 460 | 74 % | 0.0007 |  |
| `hilserl_exp01_s1` | expert | 1 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 8 302 | 8 302 | 8 000 | 51 % | 399 | 6 149 | 46 % | 0.0007 |  |
| `hilserl_exp02_s0` | expert | 0 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 233 | 9 233 | 8 000 | 51 % | 415 | 7 233 | 62 % | 0.0008 |  |
| `hilserl_exp02_s1` | expert | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 9 139 | 9 139 | 8 000 | 46 % | 388 | 7 102 | 59 % | 0.0007 |  |
| `hilserl_int00_s0` | intermediate | 0 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 8 771 | 8 771 | 8 000 | 34 % | 195 | 6 667 | 87 % | 0.0007 |  |
| `hilserl_int00_s1` | intermediate | 1 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 10 228 | 10 228 | 8 000 | 42 % | 207 | 8 221 | 84 % | 0.0008 |  |
| `hilserl_int01_s0` | intermediate | 0 | 54.4 % | 100.0 % | `0022099999` (2 000–20 000) | whole budget; would-be stop at 16 871 | 16 871 | 12 000 | 40 % | 208 | 6 646 | 86 % | 0.0008 |  |
| `hilserl_int01_s1` | intermediate | 1 | 48.9 % | 96.3 % | `0000189989` (2 000–20 000) | whole budget; would-be stop at 13 207 | 13 207 | 12 000 | 35 % | 183 | 11 203 | 92 % | 0.0007 |  |
| `hilserl_int02_s0` | intermediate | 0 | 74.4 % | 100.0 % | `0079969999` (2 000–20 000) | whole budget; would-be stop at 8 449 | 8 449 | 8 000 | 34 % | 184 | 4 237 | 93 % | 0.0007 |  |
| `hilserl_int02_s1` | intermediate | 1 | 51.1 % | 100.0 % | `0000199999` (2 000–20 000) | whole budget; would-be stop at 14 490 | 14 490 | 12 000 | 34 % | 170 | 10 481 | 94 % | 0.0008 |  |
| `hilserl-g10_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 677 | 5 677 | 4 000 | 47 % | 402 | 3 648 | 72 % | 0.0006 |  |
| `hilserl-g10_exp00_s1` | expert | 1 | 81.1 % | 100.0 % | `0298999999` (2 000–20 000) | whole budget; would-be stop at 6 550 | 6 550 | 6 000 | 44 % | 337 | 4 542 | 80 % | 0.0008 |  |
| `hilserl-g10_exp01_s0` | expert | 0 | 85.6 % | 100.0 % | `0879989999` (2 000–20 000) | whole budget; would-be stop at 6 017 | 6 017 | 8 000 | 43 % | 346 | 3 992 | 75 % | 0.0008 |  |
| `hilserl-g10_exp01_s1` | expert | 1 | 60.0 % | 100.0 % | `0010998999` (2 000–20 000) | whole budget; would-be stop at 11 901 | 11 901 | 10 000 | 41 % | 325 | 9 877 | 75 % | 0.0009 |  |
| `hilserl-g10_exp02_s0` | expert | 0 | 68.9 % | 100.0 % | `1007999999` (2 000–20 000) | whole budget; would-be stop at 9 290 | 9 290 | 10 000 | 47 % | 385 | 2 511 | 72 % | 0.0007 |  |
| `hilserl-g10_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 131 | 6 131 | 4 000 | 38 % | 308 | 4 047 | 86 % | 0.0008 |  |
| `hilserl-g10_int00_s0` | intermediate | 0 | 74.4 % | 100.0 % | `0490999999` (2 000–20 000) | whole budget; would-be stop at 7 049 | 7 049 | 10 000 | 27 % | 149 | 5 032 | 97 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-g10_int00_s1` | intermediate | 1 | 67.8 % | 100.0 % | `0106999999` (2 000–20 000) | whole budget; would-be stop at 9 723 | 9 723 | 10 000 | 33 % | 169 | 7 712 | 91 % | 0.0008 |  |
| `hilserl-g10_int01_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0379999999` (2 000–20 000) | whole budget; would-be stop at 10 950 | 10 950 | 8 000 | 39 % | 190 | 4 771 | 92 % | 0.0008 |  |
| `hilserl-g10_int01_s1` | intermediate | 1 | 81.1 % | 100.0 % | `0199999999` (2 000–20 000) | whole budget; would-be stop at 7 882 | 7 882 | 6 000 | 29 % | 163 | 5 854 | 96 % | 0.0007 |  |
| `hilserl-g10_int02_s0` | intermediate | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 116 | 5 116 | 4 000 | 24 % | 124 | 3 084 | 98 % | 0.0007 |  |
| `hilserl-g10_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0089998999` (2 000–20 000) | whole budget; would-be stop at 7 906 | 7 906 | 6 000 | 35 % | 173 | 5 903 | 95 % | 0.0008 |  |
| `ens-g10_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 320 | 5 320 | 4 000 | 42 % | 367 | 3 310 | 83 % | 0.0006 | 367 takeovers logged; 24 % careless |
| `ens-g10_exp00_s1` | expert | 1 | 92.2 % | 100.0 % | `3899999999` (2 000–20 000) | whole budget; would-be stop at 5 660 | 5 660 | 4 000 | 41 % | 352 | 3 656 | 88 % | 0.0006 | 352 takeovers logged; 38 % careless |
| `ens-g10_exp01_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 7 127 | 7 127 | 4 000 | 42 % | 346 | 2 194 | 78 % | 0.0006 | 346 takeovers logged; 40 % careless |
| `ens-g10_exp01_s1` | expert | 1 | 87.8 % | 100.0 % | `0889999999` (2 000–20 000) | whole budget; would-be stop at 7 753 | 7 753 | 4 000 | 51 % | 401 | 5 725 | 67 % | 0.0008 | 401 takeovers logged; 41 % careless |
| `ens-g10_exp02_s0` | expert | 0 | 92.2 % | 100.0 % | `4799999999` (2 000–20 000) | whole budget; would-be stop at 6 338 | 6 338 | 6 000 | 38 % | 341 | 4 182 | 83 % | 0.0006 | 341 takeovers logged; 36 % careless |
| `ens-g10_exp02_s1` | expert | 1 | 91.1 % | 100.0 % | `2899999999` (2 000–20 000) | whole budget; would-be stop at 6 925 | 6 925 | 4 000 | 42 % | 352 | 4 894 | 76 % | 0.0006 | 352 takeovers logged; 37 % careless |
| `ens-g10_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 7 646 | 7 646 | 6 000 | 25 % | 134 | 5 581 | 97 % | 0.0006 | 134 takeovers logged; 46 % careless |
| `ens-g10_int00_s1` | intermediate | 1 | 70.0 % | 100.0 % | `0009999999` (2 000–20 000) | whole budget; would-be stop at 10 133 | 10 133 | 8 000 | 34 % | 178 | 8 124 | 95 % | 0.0007 | 178 takeovers logged; 41 % careless |
| `ens-g10_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 928 | 9 928 | 6 000 | 27 % | 154 | 5 890 | 97 % | 0.0007 | 154 takeovers logged; 32 % careless |
| `ens-g10_int01_s1` | intermediate | 1 | 93.3 % | 100.0 % | `4899999999` (2 000–20 000) | whole budget; would-be stop at 8 027 | 8 027 | 4 000 | 26 % | 146 | 3 981 | 96 % | 0.0006 | 146 takeovers logged; 33 % careless |
| `ens-g10_int02_s0` | intermediate | 0 | 81.1 % | 100.0 % | `0388999999` (2 000–20 000) | whole budget; would-be stop at 8 852 | 8 852 | 6 000 | 28 % | 136 | 4 666 | 96 % | 0.0006 | 136 takeovers logged; 40 % careless |
| `ens-g10_int02_s1` | intermediate | 1 | 68.9 % | 100.0 % | `0008999999` (2 000–20 000) | whole budget; would-be stop at 10 644 | 10 644 | 8 000 | 33 % | 160 | 8 590 | 97 % | 0.0007 | 160 takeovers logged; 55 % careless |
| `ens-nomask_exp00_s0` | expert | 0 | 80.0 % | 100.0 % | `0369999999` (2 000–20 000) | whole budget; would-be stop at 9 504 | 9 504 | 8 000 | 46 % | 390 | 3 122 | 72 % | 0.0007 | 390 takeovers logged; 23 % careless |
| `ens-nomask_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0079999999` (2 000–20 000) | whole budget; would-be stop at 9 234 | 9 234 | 8 000 | 54 % | 410 | 7 231 | 54 % | 0.0007 | 410 takeovers logged; 39 % careless |
| `ens-nomask_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 10 316 | 10 316 | 6 000 | 45 % | 376 | 8 317 | 56 % | 0.0008 | 376 takeovers logged; 41 % careless |
| `ens-nomask_exp01_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 947 | 8 947 | 6 000 | 46 % | 386 | 6 939 | 65 % | 0.0007 | 386 takeovers logged; 40 % careless |
| `ens-nomask_exp02_s0` | expert | 0 | 40.0 % | 100.0 % | `0000009999` (2 000–20 000) | whole budget; would-be stop at 15 537 | 15 537 | 14 000 | 51 % | 384 | 11 448 | 44 % | 0.0008 | 384 takeovers logged; 35 % careless |
| `ens-nomask_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 240 | 9 240 | 6 000 | 52 % | 410 | 5 125 | 66 % | 0.0008 | 410 takeovers logged; 38 % careless |
| `ens-nomask_int00_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 606 | 8 606 | 6 000 | 25 % | 143 | 6 435 | 95 % | 0.0007 | 143 takeovers logged; 43 % careless |
| `ens-nomask_int00_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0007879999` (2 000–20 000) | whole budget; would-be stop at 13 676 | 13 676 | 14 000 | 42 % | 205 | 7 362 | 95 % | 0.0008 | 205 takeovers logged; 40 % careless |
| `ens-nomask_int01_s0` | intermediate | 0 | 80.0 % | 100.0 % | `0198999999` (2 000–20 000) | whole budget; would-be stop at 7 713 | 7 713 | 6 000 | 37 % | 196 | 5 711 | 91 % | 0.0006 | 196 takeovers logged; 34 % careless |
| `ens-nomask_int01_s1` | intermediate | 1 | 58.9 % | 100.0 % | `0000989999` (2 000–20 000) | whole budget; would-be stop at 11 465 | 11 465 | 10 000 | 36 % | 192 | 9 394 | 93 % | 0.0007 | 192 takeovers logged; 34 % careless |
| `ens-nomask_int02_s0` | intermediate | 0 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 8 562 | 8 562 | 6 000 | 32 % | 169 | 4 349 | 93 % | 0.0007 | 169 takeovers logged; 39 % careless |
| `ens-nomask_int02_s1` | intermediate | 1 | 31.1 % | 100.0 % | `0000001999` (2 000–20 000) | whole budget; would-be stop at 17 425 | 17 425 | 16 000 | 42 % | 209 | 15 389 | 74 % | 0.0009 | 209 takeovers logged; 54 % careless |
| `ens-p07_exp00_s0` | expert | 0 | 90.0 % | 100.0 % | `3699999999` (2 000–20 000) | whole budget; would-be stop at 5 776 | 5 776 | 6 000 | 43 % | 361 | 3 724 | 67 % | 0.0007 | 361 takeovers logged; 24 % careless |
| `ens-p07_exp00_s1` | expert | 1 | 77.8 % | 100.0 % | `0097999999` (2 000–20 000) | whole budget; would-be stop at 8 036 | 8 036 | 10 000 | 57 % | 449 | 6 018 | 38 % | 0.0008 | 449 takeovers logged; 38 % careless |
| `ens-p07_exp01_s0` | expert | 0 | 96.7 % | 100.0 % | `6999999999` (2 000–20 000) | whole budget; would-be stop at 5 106 | 5 106 | 4 000 | 52 % | 415 | 2 398 | 71 % | 0.0007 | 415 takeovers logged; 41 % careless |
| `ens-p07_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `2099999999` (2 000–20 000) | whole budget; would-be stop at 7 234 | 7 234 | 6 000 | 52 % | 411 | 5 103 | 52 % | 0.0008 | 411 takeovers logged; 42 % careless |
| `ens-p07_exp02_s0` | expert | 0 | 72.2 % | 100.0 % | `0029999999` (2 000–20 000) | whole budget; would-be stop at 9 542 | 9 542 | 8 000 | 55 % | 419 | 7 513 | 58 % | 0.0007 | 419 takeovers logged; 34 % careless |
| `ens-p07_exp02_s1` | expert | 1 | 88.9 % | 96.3 % | `0999999989` (2 000–20 000) | whole budget; would-be stop at 5 508 | 5 508 | 4 000 | 43 % | 367 | 3 482 | 74 % | 0.0007 | 367 takeovers logged; 37 % careless |
| `ens-p07_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 11 000 | 11 000 | 8 000 | 34 % | 183 | 6 888 | 89 % | 0.0006 | 183 takeovers logged; 40 % careless |
| `ens-p07_int00_s1` | intermediate | 1 | 82.2 % | 100.0 % | `0389999999` (2 000–20 000) | whole budget; would-be stop at 7 460 | 7 460 | 6 000 | 28 % | 157 | 5 396 | 95 % | 0.0006 | 157 takeovers logged; 38 % careless |
| `ens-p07_int01_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 120 | 7 120 | 6 000 | 28 % | 162 | 5 109 | 94 % | 0.0006 | 162 takeovers logged; 31 % careless |
| `ens-p07_int01_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0008779999` (2 000–20 000) | whole budget; would-be stop at 9 717; retried: the first attempt diverged (NaN within 100 learner steps) | 9 717 | 14 000 | 39 % | 187 | 7 706 | 92 % | 0.0007 | 187 takeovers logged; 35 % careless |
| `ens-p07_int02_s0` | intermediate | 0 | 84.4 % | 100.0 % | `0499999999` (2 000–20 000) | whole budget; would-be stop at 7 756 | 7 756 | 6 000 | 28 % | 148 | 5 750 | 95 % | 0.0006 | 148 takeovers logged; 42 % careless |
| `ens-p07_int02_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 499 | 8 499 | 6 000 | 35 % | 183 | 6 313 | 93 % | 0.0007 | 183 takeovers logged; 52 % careless |
| `asks-ctrl-nomask_exp00_s0` | expert | 0 | 87.8 % | 100.0 % | `0899899999` (2 000–20 000) | whole budget; would-be stop at 6 987 | 6 987 | 4 000 | 26 % | 370 | 4 982 | 72 % | 0.0007 | 370 takeovers logged; 81 % requested; 24 % careless |
| `asks-ctrl-nomask_exp00_s1` | expert | 1 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 9 904 | 9 904 | 8 000 | 26 % | 365 | 7 901 | 62 % | 0.0007 | 365 takeovers logged; 84 % requested; 39 % careless |
| `asks-ctrl-nomask_exp01_s0` | expert | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 7 827 | 7 827 | 6 000 | 25 % | 379 | 3 787 | 75 % | 0.0006 | 379 takeovers logged; 83 % requested; 41 % careless |
| `asks-ctrl-nomask_exp01_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 966 | 6 966 | 6 000 | 26 % | 388 | 4 959 | 68 % | 0.0006 | 388 takeovers logged; 79 % requested; 40 % careless |
| `asks-ctrl-nomask_exp02_s0` | expert | 0 | 77.8 % | 100.0 % | `0088999999` (2 000–20 000) | whole budget; would-be stop at 9 223 | 9 223 | 6 000 | 27 % | 381 | 7 223 | 73 % | 0.0007 | 381 takeovers logged; 83 % requested; 35 % careless |
| `asks-ctrl-nomask_exp02_s1` | expert | 1 | 50.0 % | 100.0 % | `0000099999` (2 000–20 000) | whole budget; would-be stop at 13 406 | 13 406 | 12 000 | 26 % | 353 | 7 156 | 63 % | 0.0007 | 353 takeovers logged; 82 % requested; 37 % careless |
| `asks-ctrl-nomask_int00_s0` | intermediate | 0 | 65.6 % | 66.7 % | `0079997099` (2 000–20 000) | whole budget; would-be stop at 9 967 | 9 967 | 8 000 | 25 % | 276 | 5 961 | 71 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 276 takeovers logged; 46 % requested; 45 % careless |
| `asks-ctrl-nomask_int00_s1` | intermediate | 1 | 81.1 % | 100.0 % | `0289999999` (2 000–20 000) | whole budget; would-be stop at 9 601 | 9 601 | 6 000 | 25 % | 285 | 5 592 | 75 % | 0.0006 | 285 takeovers logged; 41 % requested; 40 % careless |
| `asks-ctrl-nomask_int01_s0` | intermediate | 0 | 86.7 % | 100.0 % | `0699999999` (2 000–20 000) | whole budget; would-be stop at 6 960 | 6 960 | 6 000 | 25 % | 293 | 4 868 | 74 % | 0.0006 | 293 takeovers logged; 39 % requested; 36 % careless |
| `asks-ctrl-nomask_int01_s1` | intermediate | 1 | 46.7 % | 100.0 % | `0000078999` (2 000–20 000) | whole budget; would-be stop at 16 111 | 16 111 | 14 000 | 25 % | 279 | 12 102 | 73 % | 0.0007 | 279 takeovers logged; 52 % requested; 35 % careless |
| `asks-ctrl-nomask_int02_s0` | intermediate | 0 | 66.7 % | 100.0 % | `0006999999` (2 000–20 000) | whole budget; would-be stop at 10 206 | 10 206 | 10 000 | 25 % | 248 | 8 194 | 82 % | 0.0006 | 248 takeovers logged; 38 % requested; 43 % careless |
| `asks-ctrl-nomask_int02_s1` | intermediate | 1 | 45.6 % | 100.0 % | `0000059999` (2 000–20 000) | whole budget; would-be stop at 15 509 | 15 509 | 14 000 | 25 % | 245 | 617 | 77 % | 0.0007 | 245 takeovers logged; 49 % requested; 56 % careless |
| `asks-ctrl-p07_exp00_s0` | expert | 0 | 88.9 % | 100.0 % | `0899999999` (2 000–20 000) | whole budget; would-be stop at 7 356 | 7 356 | 4 000 | 27 % | 428 | 5 356 | 65 % | 0.0006 | 428 takeovers logged; 85 % requested; 25 % careless |
| `asks-ctrl-p07_exp00_s1` | expert | 1 | 83.3 % | 100.0 % | `0599898999` (2 000–20 000) | whole budget; would-be stop at 7 111 | 7 111 | 6 000 | 26 % | 388 | 5 110 | 66 % | 0.0007 | 388 takeovers logged; 82 % requested; 38 % careless |
| `asks-ctrl-p07_exp01_s0` | expert | 0 | 87.8 % | 100.0 % | `0799999999` (2 000–20 000) | whole budget; would-be stop at 7 914 | 7 914 | 6 000 | 26 % | 407 | 5 910 | 68 % | 0.0006 | 407 takeovers logged; 81 % requested; 42 % careless |
| `asks-ctrl-p07_exp01_s1` | expert | 1 | 82.2 % | 100.0 % | `0299999999` (2 000–20 000) | whole budget; would-be stop at 6 480 | 6 480 | 6 000 | 27 % | 398 | 4 480 | 65 % | 0.0006 | 398 takeovers logged; 83 % requested; 41 % careless |
| `asks-ctrl-p07_exp02_s0` | expert | 0 | 87.8 % | 100.0 % | `3499999999` (2 000–20 000) | whole budget; would-be stop at 8 578 | 8 578 | 6 000 | 27 % | 391 | 6 560 | 69 % | 0.0006 | 391 takeovers logged; 82 % requested; 35 % careless |
| `asks-ctrl-p07_exp02_s1` | expert | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 9 184 | 9 184 | 6 000 | 26 % | 373 | 7 184 | 66 % | 0.0007 | 373 takeovers logged; 79 % requested; 36 % careless |
| `asks-ctrl-p07_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0159999999` (2 000–20 000) | whole budget; would-be stop at 9 267 | 9 267 | 8 000 | 25 % | 284 | 7 265 | 76 % | 0.0007 | 284 takeovers logged; 40 % requested; 46 % careless |
| `asks-ctrl-p07_int00_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 8 401 | 8 401 | 6 000 | 25 % | 274 | 6 402 | 75 % | 0.0006 | 274 takeovers logged; 39 % requested; 41 % careless |
| `asks-ctrl-p07_int01_s0` | intermediate | 0 | 78.9 % | 100.0 % | `0368999999` (2 000–20 000) | whole budget; would-be stop at 9 472 | 9 472 | 8 000 | 25 % | 290 | 7 470 | 75 % | 0.0007 | 290 takeovers logged; 41 % requested; 36 % careless |
| `asks-ctrl-p07_int01_s1` | intermediate | 1 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 319 | 6 319 | 6 000 | 25 % | 278 | 4 301 | 77 % | 0.0006 | 278 takeovers logged; 42 % requested; 36 % careless |
| `asks-ctrl-p07_int02_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 7 872 | 7 872 | 8 000 | 25 % | 262 | 5 849 | 78 % | 0.0006 | 262 takeovers logged; 44 % requested; 42 % careless |
| `asks-ctrl-p07_int02_s1` | intermediate | 1 | 77.8 % | 100.0 % | `0358999999` (2 000–20 000) | whole budget; would-be stop at 8 980 | 8 980 | 8 000 | 25 % | 279 | 4 894 | 78 % | 0.0006 | 279 takeovers logged; 44 % requested; 52 % careless |
| `ens-g5_exp00_s0` | expert | 0 | 87.8 % | 100.0 % | `3994999999` (2 000–20 000) | whole budget; would-be stop at 5 225 | 5 225 | 4 000 | 49 % | 416 | 2 679 | 74 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far); 416 takeovers logged; 25 % careless |
| `ens-g5_exp00_s1` | expert | 1 | 78.9 % | 100.0 % | `0089999999` (2 000–20 000) | whole budget; would-be stop at 7 089 | 7 089 | 6 000 | 43 % | 367 | 5 090 | 72 % | 0.0007 | 367 takeovers logged; 39 % careless |
| `ens-g5_exp01_s0` | expert | 0 | 80.0 % | 100.0 % | `0199899999` (2 000–20 000) | whole budget; would-be stop at 7 408 | 7 408 | 6 000 | 49 % | 405 | 5 248 | 64 % | 0.0007 | 405 takeovers logged; 42 % careless |
| `ens-g5_exp01_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 6 157 | 6 157 | 4 000 | 41 % | 330 | 4 113 | 84 % | 0.0008 | 330 takeovers logged; 43 % careless |
| `ens-g5_exp02_s0` | expert | 0 | 80.0 % | 100.0 % | `0099999999` (2 000–20 000) | whole budget; would-be stop at 6 261 | 6 261 | 6 000 | 43 % | 374 | 4 145 | 76 % | 0.0007 | 374 takeovers logged; 35 % careless |
| `ens-g5_exp02_s1` | expert | 1 | 90.0 % | 100.0 % | `0999999999` (2 000–20 000) | whole budget; would-be stop at 5 231 | 5 231 | 4 000 | 51 % | 412 | 3 182 | 68 % | 0.0008 | 412 takeovers logged; 38 % careless |
| `ens-g5_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0069999999` (2 000–20 000) | whole budget; would-be stop at 9 214 | 9 214 | 8 000 | 28 % | 153 | 1 786 | 95 % | 0.0007 | 153 takeovers logged; 42 % careless |
| `ens-g5_int00_s1` | intermediate | 1 | 78.9 % | 100.0 % | `0098999999` (2 000–20 000) | whole budget; would-be stop at 8 246 | 8 246 | 6 000 | 25 % | 129 | 6 239 | 97 % | 0.0006 | 129 takeovers logged; 40 % careless |
| `ens-g5_int01_s0` | intermediate | 0 | 73.3 % | 100.0 % | `0039999999` (2 000–20 000) | whole budget; would-be stop at 9 150 | 9 150 | 8 000 | 28 % | 152 | 7 116 | 95 % | 0.0007 | 152 takeovers logged; 33 % careless |
| `ens-g5_int01_s1` | intermediate | 1 | 84.4 % | 100.0 % | `1399999999` (2 000–20 000) | whole budget; would-be stop at 6 784 | 6 784 | 6 000 | 21 % | 121 | 4 785 | 98 % | 0.0007 | 121 takeovers logged; 38 % careless |
| `ens-g5_int02_s0` | intermediate | 0 | 85.6 % | 100.0 % | `2399999999` (2 000–20 000) | whole budget; would-be stop at 7 763 | 7 763 | 6 000 | 26 % | 129 | 3 698 | 96 % | 0.0007 | 129 takeovers logged; 43 % careless |
| `ens-g5_int02_s1` | intermediate | 1 | 76.7 % | 100.0 % | `0087999999` (2 000–20 000) | whole budget; would-be stop at 8 313 | 8 313 | 10 000 | 33 % | 160 | 6 217 | 93 % | 0.0007 | 160 takeovers logged; 55 % careless |
| `hilserl-g5_exp00_s0` | expert | 0 | 66.7 % | 66.7 % | `0087999099` (2 000–20 000) | whole budget; would-be stop at 13 123 | 13 123 | 10 000 | 51 % | 406 | 5 033 | 65 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-g5_exp00_s1` | expert | 1 | 64.4 % | 100.0 % | `0232699999` (2 000–20 000) | whole budget; would-be stop at 13 589 | 13 589 | 12 000 | 47 % | 370 | 5 191 | 67 % | 0.0009 |  |
| `hilserl-g5_exp01_s0` | expert | 0 | 88.9 % | 100.0 % | `0989999999` (2 000–20 000) | whole budget; would-be stop at 11 439 | 11 439 | 4 000 | 47 % | 381 | 2 702 | 74 % | 0.0007 |  |
| `hilserl-g5_exp01_s1` | expert | 1 | 83.3 % | 100.0 % | `0399999999` (2 000–20 000) | whole budget; would-be stop at 6 443 | 6 443 | 6 000 | 59 % | 448 | 4 335 | 61 % | 0.0008 |  |
| `hilserl-g5_exp02_s0` | expert | 0 | 60.0 % | 100.0 % | `0900099999` (2 000–20 000) | whole budget; would-be stop at 13 802 | 13 802 | 12 000 | 46 % | 394 | 3 172 | 72 % | 0.0007 | falls back after learning (3 checkpoints at least 4 poses below the best so far) |
| `hilserl-g5_exp02_s1` | expert | 1 | 52.2 % | 100.0 % | `0001199999` (2 000–20 000) | whole budget; would-be stop at 11 296 | 11 296 | 12 000 | 47 % | 373 | 7 225 | 51 % | 0.0008 |  |
| `hilserl-g5_int00_s0` | intermediate | 0 | 76.7 % | 100.0 % | `0609999999` (2 000–20 000) | whole budget; would-be stop at 8 797 | 8 797 | 8 000 | 24 % | 131 | 6 732 | 95 % | 0.0007 | falls back after learning (1 checkpoint at least 4 poses below the best so far) |
| `hilserl-g5_int00_s1` | intermediate | 1 | 71.1 % | 100.0 % | `0990379999` (2 000–20 000) | whole budget; would-be stop at 6 266 | 6 266 | 4 000 | 39 % | 191 | 4 260 | 92 % | 0.0008 | falls back after learning (2 checkpoints at least 4 poses below the best so far) |
| `hilserl-g5_int01_s0` | intermediate | 0 | 84.4 % | 100.0 % | `3199999999` (2 000–20 000) | whole budget; would-be stop at 6 556 | 6 556 | 6 000 | 34 % | 185 | 4 495 | 94 % | 0.0007 |  |
| `hilserl-g5_int01_s1` | intermediate | 1 | 64.4 % | 100.0 % | `0022999999` (2 000–20 000) | whole budget; would-be stop at 10 218 | 10 218 | 10 000 | 42 % | 204 | 6 016 | 86 % | 0.0008 |  |
| `hilserl-g5_int02_s0` | intermediate | 0 | 75.6 % | 100.0 % | `0059999999` (2 000–20 000) | whole budget; would-be stop at 7 775; retried: the first attempt diverged (NaN within 100 learner steps) | 7 775 | 8 000 | 30 % | 173 | 5 771 | 92 % | 0.0008 |  |
| `hilserl-g5_int02_s1` | intermediate | 1 | 56.7 % | 96.3 % | `0010789899` (2 000–20 000) | whole budget; would-be stop at 14 267 | 14 267 | 12 000 | 42 % | 202 | 10 171 | 89 % | 0.0007 |  |

<!-- RUNS:P4 END -->
