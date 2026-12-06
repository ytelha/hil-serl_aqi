# Asking on the hex peg: an offline look at timing and rate (2 Dec 2026)

*Offline analysis of the hex study's logs (phase 3, careless operators, 12 runs per arm), no new runs. Question: would
asking work on the hex if its rate were tuned? Data: `results/second_machine/2026-11_phase3/X1_careless/aqi_logs/`.*

## Answer in short

- **The timing works.** In the first 8 000 steps, an answered disagreement request led to an insertion about 2.5–3
  times as often per operator step as an answered random request, in 23 of 24 pairs. It was about as good as the
  operator's own choice of moment. After 8 000 steps the advantage is gone (6 of 12 pairs).
- **The rate was the problem.** "15 %" limits the share of disagreement values above the threshold, not the help.
  Between 2 000 and 4 000 steps a request was up in 65 % of all steps and the operator drove 54 %, as much as when the
  operator decided alone.
- **A controller can tune the rate, but only part of the way.** In a simulation of the gate built from the logs, a
  controller holds operator time near the target after about 8 000 steps. Early on, the operator's own takeovers and
  the long insertions keep it at about 40 %. Over the budget: about 27 % (target 25 %), against 40 % when the operator
  decides and 38 % with the fixed 15 %.
- **Whether learning keeps up cannot be simulated.** The model has no learner. At about 25 % operator time, random
  requests lost 20 AULC points. Asking at 38 % lost 5.5 points (not significant). Only real runs can say where a tuned
  asking arm falls.

## 1. How useful is an answered request?

Insertions achieved during takeovers per 100 operator steps (mean of 12 runs; pairs share operator and seed):

| training steps | disagreement request | random request | operator's own takeover (keep everything) | disagreement > random |
|---|---|---|---|---|
| 0–4 000 | 1.23 | 0.41 | 1.38 | 11 of 12 pairs |
| 4 000–8 000 | 2.95 | 1.16 | 2.55 | 12 of 12 pairs |
| 8 000–20 000 | 6.90 | 6.34 | 3.68 | 6 of 12 pairs |

Answered random requests were short (about 13 steps) and rarely ended in an insertion (10 % in the first 8 000 steps).
Answered disagreement requests lasted about 30 steps early on and ended in an insertion in 61 % of cases.

**Limit.** The arms' policies differ, because they received different help, so the states at a request differ too.
The first window (0–4 000 steps), where the policies are still similar, shows the same ratio.

## 2. Why "15 %" became 44 %

Share of steps, per 2 000 training steps:

| arm | | 0–2k | 2–4k | 4–6k | 6–8k | 8–10k | 10–12k | 12–14k | 14–16k | 16–18k | 18–20k |
|---|---|---|---|---|---|---|---|---|---|---|---|
| asks 15 % | request up | 19 | 65 | 56 | 51 | 44 | 42 | 40 | 41 | 42 | 42 |
| asks 15 % | operator drives | 18 | 54 | 54 | 48 | 41 | 36 | 34 | 33 | 34 | 35 |
| random requests | operator drives | 18 | 27 | 27 | 27 | 23 | 27 | 25 | 23 | 25 | 23 |
| operator decides | operator drives | 51 | 54 | 44 | 46 | 43 | 39 | 35 | 35 | 29 | 26 |

- The threshold is the 85th percentile of the last 2 000 disagreement values, **including** the steps in which the
  operator drives or a request is already up. Where the robot acts alone, disagreement is higher. To reproduce the
  logs, the model of the gate has to ask at almost every step where it may (2 000–6 000 steps).
- A request stays up for at least 10 steps, or until the operator takes over. Early answers lasted 30–36 steps.
- So a fixed quantile does not fix the operator time. It also drifts over training (54 → 35 %).

## 3. A controller of operator time (simulation)

**Rule.** After the 500-step warm-up, at every step:
log q ← log q + k · (target − m), where m is the moving average of "the operator drives" over about H steps, and q stays
within 0.005–0.5. The random arm gets the same rule for its request probability, so both arms receive the same help by
construction.

**Model of the gate** (`hex_asking_plant.py`, `hex_asking_controller_sim.py`). Per 2 000-step bin, from the asks-15
logs: request starts, the share answered, the lengths of answered and own takeovers, and the rate of own takeovers.
Calibrated so that the fixed 15 % reproduces the logged operator share. The late bins match. The early bins come out
5–13 points too low (41–49 against 54 %).

**Results, target 25 %** (20 simulated runs per setting):

| setting | operator time per 2 000 steps (%) | whole budget |
|---|---|---|
| fixed q = 0.15 (as in phase 3), model | 18 41 49 43 41 35 30 32 31 32 | – (logged: 38 %) |
| fixed q = 0.05 | 10 39 43 38 33 28 26 25 26 26 | 29 % |
| controller, k = 0.005, H = 1 000 | 17 41 46 31 23 19 18 25 24 25 | 26.9 % (26.2–27.8) |
| controller, k = 0.002, H = 1 000 | 15 41 48 38 30 22 20 22 23 27 | 28.6 % (27.0–29.8) |
| random requests, same controller (k = 0.005) | 23 34 28 25 20 27 25 22 25 23 | 25.3 % |

- **Robustness.** The results were checked against a wrong model: request starts changing with q weaker or stronger
  (exponent 0.6–1.5), and own takeovers up to twice as frequent. The window error stays at 6–13 points; the budget
  share rises to at most 36 % in the worst case.
- **The early floor.** Between 2 000 and 6 000 steps the operator's own takeovers and the long insertions hold
  operator time near 40 %, even with q at its minimum. Only the later part of training can be held at the target.
- **Recommended setting for a real test:** k = 0.005, H = 1 000, start q = 0.10 (random arm: start 0.05), bounds
  0.005–0.5. The random arm then sits at the same help, which makes its comparison a test of timing.

## 4. What only a real test can show

> **3 Dec 2026: built as part of phase 4** (pushed 6 Dec; [docs/extension_phase4.md](../extension_phase4.md),
> [extension_study_plan.md](extension_study_plan.md) § 5). The controller is in `query_gate.py` for both rates, with the
> recommended setting (target 25 %, k 0.005, H 1 000, bounds 0.005–0.5, start 0.10 / 0.05). Arms `asks-ctrl` and
> `random-ctrl` (12 runs each) and the full method `aqi-ctrl-cap` (12), paired with a new `keepall`. Because of the
> early floor, the reading rule requires the two arms to match each other (within 3 points over the budget), not the
> target. The pilot below was replaced by the 4-run smoke, which only checks that the controller moves the rate.

- Whether a tuned asking arm keeps the learning speed of the operator deciding (AULC 78.6 %) while saving about a
  third of the operator time. Random requests at the same help lost 20 points, and asking's requests are 2.5–3 times
  as useful early on, so a tuned arm plausibly lies between. That is an expectation, not a result.
- **A short pilot** (4 runs: asking with the controller, 2 operators × 2 seeds, 20 000 steps, about 3 h) would check
  that the controller reaches its target on the machine. **A full test** adds a random arm with the same controller:
  2 arms × 6 operators × 2 seeds = 24 runs, paired with phase 3's operator-decides runs. It fits in the reserve
  (6–11 Dec) next to the temperature limit (48 runs), 72 runs in all.
- **The code** needs the controller in `serl_launcher/serl_launcher/aqi/query_gate.py`, for both the quantile rate and
  the random probability, plus tests and a campaign config. Not built yet.

## Files

| file | content |
|---|---|
| `results/analysis/scripts/hex_asking_timing.py` | § 1 and § 2 from the logs |
| `results/analysis/scripts/hex_asking_plant.py` | the per-bin model of the gate (`outputs/hex_asking/plant.json`) |
| `results/analysis/scripts/hex_asking_controller_sim.py` | calibration, fixed rates, controller grid (`outputs/hex_asking/sim2.json`) |

```
python -I -X utf8 results/analysis/scripts/hex_asking_timing.py results/second_machine/2026-11_phase3
python -I -X utf8 results/analysis/scripts/hex_asking_plant.py results/second_machine/2026-11_phase3 results/analysis/outputs/hex_asking/plant.json
python -I -X utf8 results/analysis/scripts/hex_asking_controller_sim.py results/analysis/outputs/hex_asking/plant.json results/analysis/outputs/hex_asking/sim2.json
```
