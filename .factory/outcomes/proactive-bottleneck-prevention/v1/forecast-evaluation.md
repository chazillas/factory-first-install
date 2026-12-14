# How much warning does a recovery shift lead get?

**Proactive bottleneck prevention · Discovery phase 2 · Synthetic evidence**

**Recommendation.** Test whether the shift lead can confirm a usable staffed opening before the first expected arrival. Keep a simple demand and capacity estimate as the benchmark. The advantage of a learned forecast depended on the simulator’s reservation policy. Charles’s approval is required before engineering or a simulator prototype.

[Commission](https://github.com/chazillas/factory-first-install/blob/e975a26610eb001aa84a7ad334dce16a6152d6be/.factory/outcomes/proactive-bottleneck-prevention/v1/commission.md) · [First replay](https://github.com/chazillas/factory-first-install/blob/8c46d22fdf28ee390371d04c56bf05fccf048fbb/.factory/outcomes/proactive-bottleneck-prevention/v1/first-replay.md) · [Pinned simulator](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts)

## When nobody is waiting

Among 11,584 eligible hourly checks in 300 held-out simulated months, 771 had two or more people waiting exactly one hour later. At 579 warnings each, the learned forecast caught 79 additional cases and produced 79 fewer false warnings. It missed 262 cases. Its 87.9% precision describes the share of warnings that proved correct. It caught 66.0% of qualifying cases.

For correct learned warnings the median time to the first person waiting was **18.0 minutes**. The median to the first instant with two waiting was **35.4 minutes**. Of the 509 correct warnings, 288 allowed at least 15 minutes before the first wait and 132 allowed at least 30. If a response takes 15 minutes, just 288 of 771 eventual queues (37.4%) had a correct warning with that much lead before anyone waited. That is an opportunity to act. Preventability remains unknown.

**Example.** At hour 178 of run 712, 18 of 20 places were occupied, nobody was waiting, two handoffs were due and no openings from the occupied places were expected in the next hour. The learned forecast flagged the window. The simple capacity rule did not. The two patients started waiting about 22 and 54 minutes later. The scheduler can hold capacity for arrivals that have yet to occur. Confirming that the two apparently open places are usable would be the immediate operational question.

## Equal warning comparisons

Each row pair uses the same test opportunities and warning count. Outcomes are evaluated exactly 60 minutes later. False means that the specified endpoint was absent at that time. A short queue in between could still have mattered.

| Endpoint | Method | Warnings | Correct | False | Missed | Precision | Recall |
|---|---|---:|---:|---:|---:|---:|---:|
| Empty to at least two | Simple balance | 579 | 430 | 149 | 341 | 74.3% | 55.8% |
| Empty to at least two | Learned | 579 | 509 | 70 | 262 | 87.9% | 66.0% |
| Two to at least three | Simple balance | 516 | 458 | 58 | 256 | 88.8% | 64.1% |
| Two to at least three | Learned | 516 | 506 | 10 | 208 | 98.1% | 70.9% |
| At least one of the original two still waiting | Fewest expected openings | 516 | 516 | 0 | 1,209 | 100% | 29.9% |
| At least one of the original two still waiting | Learned | 516 | 516 | 0 | 1,209 | 100% | 29.9% |

At the 2,062 crossings to two waiting, 714 grew and 1,725 had an unresolved original wait. The learned growth warnings gave a median of 24.0 minutes before three were waiting, with 199 of 506 correct warnings giving at least 30 minutes. The simple rule gave 22.8 minutes and 181 of 458. Persistent waits were common enough that reporting just the highest-risk quarter missed most of them. Keep unresolved waits visible to the lead during review and test whether a separate interruption adds value.

Combining all three learned rankings would produce 1,611 flags. Merging simultaneous flags gives 1,407 warning times, of which 168 fall within 60 minutes of the preceding warning in the same run. The simple rankings give 1,452 distinct times and 149 close repeats. These observations motivate testing one updated warning per developing problem, with an explicit reason to interrupt again. The timings describe simulated opportunities, not measured staff workload.

## How much depends on the model of the hospital?

| Early warning test | Total warnings per method | Simple correct | Learned correct |
|---|---:|---:|---:|
| Original scheduling | 579 | 430 | 509 |
| Actual handoffs shifted up to 30 minutes either way | 571 | 360 | 414 |
| Assign only to patients already ready, original forecast | 761 | 738 | 657 |
| Same alternative scheduling, retrained forecast | 761 | 738 | 733 |

The same early model lost precision under handoff uncertainty, from 87.9% to 72.5%. Under the alternative scheduling assumption, even after retraining, it caught five fewer cases than simple balance. For growth after two were waiting, the original forecast went from 506 vs 458 correct to 495 vs 453 under timing uncertainty and 603 vs 615 under alternative scheduling. Retraining under that scheduling yielded 620 vs 615. Persistent-wait rankings continued to tie at the selected budget. These are independent stress tests on the same held-out seeds. Their eligible windows differ.

**Scheduling sensitivity.** The pinned model sorts by readiness with a 12-hour priority advantage before assigning beds. That can reserve an idle place for a future urgent arrival. In a separate offline comparison we kept all upstream events, service durations and capacity fixed, assigning each available recovery place only among patients already ready, retaining the priority advantage within that group. We replayed the downstream stage with the original logic.

Across 300 paired 30-day simulations, average recovery waiting fell from 9,090 to 8,174 patient-hours per month (10.1%). Downstream waiting rose from 2,189 to 2,227 (1.7%). Aggregate urgent recovery waiting rose in one of 300 runs. Mean journeys completed rose from 470.7 to 471.9. Occupied recovery hours rose by 44.5 per simulated month. Totals include waiting accrued through hour 720 and exclude time beyond it. This policy comparison isolates a simulator assumption. It cannot attribute savings to the warnings, establish staffing cost or justify a change to clinical priorities.

## Next discovery decision

Ask the recovery shift lead and bed coordinator to walk through this question using the example above. “Two arrivals are expected within the hour. Can both apparently open places accept them, and who can confirm that in time?” Determine whether a lead can see scheduled handoffs, staffed status, room readiness, holds, and release estimates at that moment. Establish the actual confirmation time, reasons for holds and what action is available if capacity is blocked. The model supplies timing and occupancy but lacks a live roster, cleaning status, operational hold reasons and staff response times. No hospital workflow or live data access has been verified.

Prioritize the smallest test that can measure a change in waiting. Compare usual coordination with an earlier confirmation request in matched situations, holding staffing and priority policy fixed. Track time to confirmation, changes to assignments, total waiting, urgent and downstream delays, interruptions and staff minutes. If confirmation cannot change an assignment in time, move the decision earlier or choose a different action. Bring those findings back before a build decision.

## Audit details

- All six interventions active. Appended "-forecast-" and integers 1 through 1000 to the original seed, with 600 episodes over 30 days per run. Runs 1–500 trained the forecasts and opening estimates, 501–700 selected the simple rules and calibrated probabilities, 701–1000 tested them. The first replay and its seeds were excluded. Observations within a month may be correlated. The synthetic months share the same operating assumptions.
- Hourly checks at hours 1 through 719 require zero waiting and a pending handoff due within an hour. For the second and third endpoints, check every half hour from 1 through 719 when the previous half-hour count was below two and the current count is two. Track the same waiting episodes for persistence. Lead time is from the check to the first crossing of the specified threshold among true warnings. Recounting from episode records verified the primary test labels.
- The study used analyst-selected, retrospective warning budgets of 5% of eligible empty checks and 25% of crossings, rounded to a whole number. Rank within each comparison, breaking ties with a fixed random sequence. This measures ranking at equal volume. A real-time system cannot see a month of future scores. As a separate check a cutoff set on validation data (about 0.591 for the early model) gave 622 warnings, 536 correct, 86 false and 235 misses on the original test runs.
- At each check, use only observed starts, whether a stage has already ended, elapsed times, queue history, recorded priority and known upstream handoffs. Scheduled arrivals derive from completed surgery plus three hours or direct diagnosis plus ten hours. Forecast openings by summing one-hour completion probabilities conditional on elapsed stay for occupied places, using completed training stays and quarter-hour age bins. Future actual openings and starts are excluded from predictors. Advance reservations can still indirectly shape observed occupancy.
- Simple alternatives included inbound count, occupancy, their sum, fewest expected openings, demand less openings with and without occupancy, a priority adjustment, longest wait and recent queue counts. Highest validation hits selected occupancy plus incoming demand minus expected openings for both queue endpoints and fewest expected openings for persistence. The latter tied a priority rule on validation. At the same test budget, inbound count alone caught 141 early events and 369 growth events.
- Separate histogram gradient-boosted classifiers used the prior two queue counts, occupancy, handoffs due within 30 and 60 minutes, urgent counts among pending and waiting patients, longest current wait, expected openings, numbers occupied for at least 23, 24 and 25.7 hours, and cyclic hour of day. Used 100 iterations, nine leaves, rate 0.06, minimum leaf size 30, L2 penalty 2, random state 184 and logistic recalibration on validation scores. The alternative refit used the same training and validation seed split under the alternative allocation rule.
- For timing uncertainty, shift actual handoffs independently by uniform ±30 minutes and reallocate places with the original priority ordering. Use planned handoff times for still-pending arrivals, including overdue handoffs. The base forecast remains fixed. In that stress test early warnings averaged 82.6% predicted risk versus 72.5% observed. Recalibration would be needed before relying on these probabilities.

| Original test endpoint | Mean forecast | Observed frequency | Brier score | Constant validation-rate Brier |
|---|---:|---:|---:|---:|
| Empty to at least two | 6.4% | 6.7% | 0.0196 | 0.0622 |
| Two to at least three | 34.4% | 34.6% | 0.0477 | 0.2276 |
| Original wait persists | 85.1% | 83.7% | 0.0748 | 0.1373 |

Brier score is the average squared error of the forecast probability. Lower is better. Similar average probabilities and observed rates can conceal errors for specific cases.
