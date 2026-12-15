# Hospital Flow Intelligence | Can AI tell when an earlier start will help?

**Corrected Phase 4B · December 15, 2026 · Synthetic discovery only**

**Decision: do not advance this model.** The AI picked two moves in 1,790 held-out situations. Both targeted people already due to start immediately. It changed no starts, saved zero hours and missed all 29 opportunities meeting the strict standard. We cannot establish how well it would perform when it actually changes a schedule.

[Owner scope and correction](https://github.com/chazillas/factory-first-install/blob/bfbc8aa3ab68319fc328b9cb12ea3b2755afbf5a/.factory/decisions/2026-12-15-phase-4b.json) · [Frozen protocol](https://github.com/chazillas/factory-first-install/blob/bfbc8aa3ab68319fc328b9cb12ea3b2755afbf5a/.factory/outcomes/proactive-bottleneck-prevention/v1/phase-4b/protocol.md) · [Decision lock](https://github.com/chazillas/factory-first-install/blob/8469166d82db30c2090aaa513328d2e93608dcd5/.factory/evidence/recovery-4b-20261215-01/locked.csv) · [Outcomes](https://github.com/chazillas/factory-first-install/blob/8675e2d7bdb5baefa83bb9eca4111d2974339460/.factory/evidence/recovery-4b-20261215-01/outcomes.csv) · [Full metrics](https://github.com/chazillas/factory-first-install/blob/8675e2d7bdb5baefa83bb9eca4111d2974339460/.factory/evidence/recovery-4b-20261215-01/metrics.json) · [Independent calculation checks](https://github.com/chazillas/factory-first-install/blob/8675e2d7bdb5baefa83bb9eca4111d2974339460/.factory/evidence/recovery-4b-20261215-01/audit.json) · [Reproduction and column guide](reproduce.md)

## Two new cases for the product discussion

These were selected after scoring for illustration. The two forecasts matched exactly at recorded precision. Both checks were at 10 a.m. with 18 of 20 places occupied, no recovery queue, two arrivals due within an hour and all four next-service slots occupied. The snapshots differed in other respects. Neither case was used for training.

| Simulation | 4167 | 4815 |
|---|---:|---:|
| Predicted chance of at least two waiting at 11 | 63.56% | 63.56% |
| People waiting at the next service at 10 | 11 | 5 |
| Actual recovery queue at 11 under existing plan | 2 | 2 |
| Predicted net time saved by advancing first arrival | 12.07 h | 2.16 h |
| Predicted displacement risk for that move | 53.5% | 53.3% |
| Locked AI decision | Seek confirmation | Seek confirmation |
| If advanced, recovery hours saved | 3.65 | 3.92 |
| If advanced, change in downstream waiting | −30.45 h | +5.14 h |
| Combined waiting | **34.10 h saved** | **1.21 h added** |
| Urgent episodes with a longer wait | 0 | 8 |
| Episodes finishing later | 0 | 50 |

The model recognized risk in both and declined both moves. It did not separate them. The second move would have improved recovery by more than the first while worsening the combined result. Neither move delayed another recovery start. The harm arose downstream.

## Held-out test

The AI was a learned tree-based policy. It predicted the queue, estimated the effects of advancing either of the first two arrivals, and kept the original plan or requested confirmation when thresholds ruled out action. A request caused no simulated change. The pressure label compares incoming demand with visible vacancies. It cannot verify the cause of a constraint. No staff were involved.

The pinned model generated 4,000 training months and 2,000 separate test months. The first eligible hour in each yielded 3,624 training and 1,790 test situations. The other 376 and 210 had no qualifying opportunity. One decision per month kept interventions from overlapping. Test schedules were generated in batch, but only check-time features reached the selector. No seed, future release, latent reservation or future result was used as a predictor. We committed all variants’ recommendations before replaying counterfactuals. A separate Python implementation verified all baseline recovery and downstream schedules for 5,455 eligible scenario-variant rows and evaluated 10,910 options.

**Forecasting.** Of 428 queues reaching at least two waiting at +60 minutes, the model flagged 249, missed 179 and produced 87 false positives. Precision was 74.1%, recall 58.2% and ROC AUC 0.901 at the selected decision points (0.5 classification threshold). This sample and model differ from Phase 2. A correct forecast need not imply a beneficial action.

### What each policy achieved

Totals below sum independent scenarios. They are neither a monthly savings estimate nor a measure of hospital performance. A strict win reduces combined waiting without any other delayed recovery start, longer downstream wait or later completion. A positive number in the net column is less waiting. Urgent cases count scenarios in which at least one urgent episode waited longer at either stage.

| Policy | Proposed | Changed starts | Strict wins | Missed strict opportunities | Net patient-hours saved | Urgent cases |
|---|---:|---:|---:|---:|---:|---:|
| Original plan | 0 | 0 | 0 | 29 | 0 | 0 |
| Simple demand rule | 606 | 216 | 15 | 14 | 715.33 | 54 |
| AI with abstention | 2 | 0 | 0 | 29 | 0 | 0 |
| Same AI without abstention | 1,292 | 299 | 22 | 7 | 1,377.55 | 96 |
| Strict hindsight ceiling | 29 | 29 | 29 | 0 | 584.09 | 0 |
| Hindsight maximizing combined time alone | 249 | 249 | 29 | 0 | 2,470.17 | 107 |

Hindsight knows future outcomes. Its strict ceiling is lower than several aggregate savings totals because it rejects moves that shift delay to someone else. It is limited to this sample and two choices.

- The simple rule proposed advancing the first arrival when known arrivals exceeded visible vacancies. It made 390 ineffective proposals. Waiting fell in 56 scenarios and rose in 30. The rule reduced aggregate downstream waiting by 435.49 hours yet increased waiting for 272 urgent episodes.
- The AI kept 498 plans and abstained 1,290 times. Of the 29 strict opportunities, four were in the keep group and 25 in the abstention group. Both proposals (4867 and 5880) had zero baseline wait for each of the two arrivals. Neither tested the effect of an actual schedule change.
- Removing abstention led to 993 ineffective proposals, 94 net improvements and 44 net deteriorations. Of the 299 actual moves, 277 displaced some delay. Downstream waiting fell by 798.96 hours overall. Across 96 scenarios, 381 urgent episodes had additional waiting of 128.78 hours summed without offsetting gains. Abstention avoided that exposure and forfeited 22 strict wins.
- Estimated gains for the two choices tied at recorded precision in 1,690 of 1,790 situations. Ties favored the first arrival. The model often failed to differentiate the alternatives. Only 99 of 7,248 training options were strict wins. Sparse examples and limited features are possible explanations, not established causes.

## Qualification and robustness

The model **failed to qualify**. The frozen protocol specifies inconclusive evidence for insufficient proposals and failure for clearly nonpositive results. Both apply here. The observed policy did no better than the unchanged plan and was worse than the simple rule on combined time. The effect of moves it would actually execute remains inconclusive. No meaningful claim of safety follows from zero changes.

| Frozen check | Observed |
|---|---|
| At least 200 cases and 20 AI proposals | 1,790 cases, only 2 proposals |
| Positive lower bound versus usual plan | Zero difference, 95% paired interval [0, 0] hours per case |
| Positive lower bound versus rule | −0.400 hours per case, interval [−0.687, −0.159] |
| No extra urgent delays and no aggregate downstream increase | Zero observed for AI, no moves executed |
| Positive benefit under both sensitivities | Zero in both |

Intervals use 5,000 paired bootstrap samples of eligible months and describe variation within this generator only. The model’s operating threshold was held fixed throughout.

| Simulation conditions | Eligible | Strict opportunities | AI proposals / changed | AI hours saved | Rule hours saved | AI without abstention, hours saved / urgent cases |
|---|---:|---:|---:|---:|---:|---:|
| Original schedule | 1,790 | 29 | 2 / 0 | 0 | 715.33 | 1,377.55 / 96 |
| Next service closes at 20:00 | 1,790 | 129 | 2 / 0 | 0 | 873.46 | 1,791.16 / 73 |
| Recovery priority advantage reduced to six hours | 1,875 | 9 | 3 / 0 | 0 | 225.85 | 445.44 / 80 |
| Original with hindsight protection of all other recovery starts | 1,790 | 29 | 2 / 0 | 0 | 362.53 | 918.00 / 34 |

All 1,790 later-closing checks matched the original seed and hour. The priority sensitivity shared 1,641 checks with the original. Its remaining observations reflect changed eligibility. Each policy is compared with its own operating plan. Later hours here change a simulator assumption. Cost and staffing are outside the model.

## Next decision for Charles

Keep the product goal. Reject this selector for prototyping. Before a new model, test whether better decision-time information can distinguish a genuine opportunity from an apparent vacancy. Start by asking which arrivals would already start immediately and whether the next service has a usable window. Compare a simple rule and a model with the same information and intervention budget. A separate information-value test could show how much difference better reservation and release estimates might make. Never provide hidden future truth to a prospective policy. If benefits require hindsight, stop this path.

The simulation only tests two earlier recovery starts with the existing capacities. Its batch scheduler can encode future priority indirectly in visible occupancy. It does not model actual staffing, compatibility, authorization, effort or consequences outside the modeled pathways. No intervention recommendation, hospital benefit, staff validation or product implementation is established. Phase 4C, engineering, prototype and deployment remain deferred.
