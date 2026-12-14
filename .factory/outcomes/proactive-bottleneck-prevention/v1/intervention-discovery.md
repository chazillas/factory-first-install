# Phase 3 discovery | When would an earlier recovery start help?

**Decision for Charles.** Keep the forecast as a way to find cases for review. Test whether a recovery shift lead and a placement coordinator can verify a usable place and a downstream opening in time. Hold the simulator prototype and engineering for a separate decision.

The same predicted queue risk led to opposite results when we tried to act. Changing the next service’s operating hours also changed the number of favorable cases. These are exploratory simulations using the [Phase 2 test months](https://github.com/chazillas/factory-first-install/blob/8c11f37b54407b14d0f1fc50e519f691fc46bc49/.factory/outcomes/proactive-bottleneck-prevention/v1/forecast-evaluation.md) and [pinned hospital model](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts). No staff participated.

## Two cases to walk through

At 10 a.m. in each case, 18 of 20 recovery places were occupied. Nobody was waiting. Two people were due within an hour. The forecast estimated a 74% chance that at least two would be waiting one hour later. The forecast did not estimate the benefit of moving anyone.

| What we reconstructed | Run 712, hour 178 | Run 720, hour 202 |
|---|---:|---:|
| First and second arrivals, minutes from check | 22 and 54 | 24 and 52 |
| Recovery wait removed for first arrival | 4 h 08 min | 1 h 13 min |
| Ready for next service under original plan, next day | 10:13 p.m. | 6:16 p.m. |
| Ready if recovery starts on arrival, next day | 6:05 p.m. | 5:03 p.m. |
| Downstream waiting change across all episodes | +5.00 patient-hours | −24.31 patient-hours |
| Combined waiting change across all episodes | **+52 patient-minutes** | **−25.52 patient-hours** |
| Other episodes finishing later | 21 | 0 |

The next service closes at 6 p.m. in this model. Run 712 still missed that cutoff. Three urgent episodes experienced longer downstream waits. Run 720 crossed the cutoff and shifted the subsequent schedule. The 25.52 hours are the total across the simulated population. The first patient’s own journey ended about 52 minutes earlier. Exact future readiness and downstream effects were available only in hindsight.

The simulator also reserves places for urgent arrivals in advance. In both examples the urgent arrivals corresponding to the empty places had yet to complete the preceding stage at warning time. A lead relying on confirmed handoffs could not infer those reservations from that information alone.

## What could be established from the warnings?

Of 579 early warnings from the learned forecast, 509 met the Phase 2 endpoint. At the first actual wait in those 509 windows, every place was occupied 225 times. In 284 windows at least one place was idle and allocated by the simulator to a future urgent arrival. In 108 of those 284, none of the arrivals tied to those idle places had completed their preceding stage at the check. Those are reconstructed schedule constraints. The model has no direct evidence of staffing gaps, bed cleaning, actual clinical holds or delays in transport.

### From a warning to a possible intervention

I screened all 579 warnings, including false positives, using two conditions observable in this simulator at the time of the check. At least one place appeared empty and the earliest planned arrival was at least 15 minutes away. The 15 minutes is a response-time assumption to test.

| Filter or retrospective result | Windows |
|---|---:|
| Both conditions met | 192 |
| First scheduled arrival actually had to wait | 116 |
| Immediate start could fit within 20 places while preserving every other recovery start | 81 |
| Total recovery plus downstream waiting decreased | 34 |
| Total decreased, aggregate downstream waiting did not rise and no urgent wait increased | 18 |
| Total decreased and nobody waited longer downstream or finished later | **14** |

For those 81 possible moves, combined waiting fell in 34, stayed level in 35 and rose in 12. The median net improvement was zero. In 60 moves total downstream waiting increased. In 12 at least one urgent episode waited longer downstream. These last two counts overlap. The strict screen is an analyst-selected test of displacement. It requires hindsight. **14 of 192 is neither a predicted success rate for staff nor a validated selection rule.**

### Compare the options

- **Usual schedule.** Keep the original assignment as the reference. A confirmation alone changes no simulated wait.
- **Earlier review.** Check whether an apparent opening is staffed, ready and protected. Resolve conflicting information with the owner and update one existing request. This is the proposed workflow to validate. The model has no staff response process.
- **Earlier start.** In the idealized case, move only the next arrival into recovery immediately when capacity permits, protecting every other recovery start. Rerun the next service. Even with perfect knowledge, many moves shift the delay downstream. The placement team retains control of priorities and assignments.

| Assumed time needed before first arrival | Reviews with an apparent opening | Earlier starts that fit | Met strict screen |
|---|---:|---:|---:|
| 5 minutes | 318 | 127 | 16 |
| 10 minutes | 250 | 99 | 14 |
| 15 minutes | 192 | 81 | 14 |
| 30 minutes | 75 | 33 | 4 |

At the same initial budget of 579 warnings, the Phase 2 simple balance rule yielded 113 eligible reviews, 37 feasible moves and 6 strict results at 15 minutes. The learned approach generated 79 more reviews to find 8 additional strict results. The human review workload differs. Neither method was optimized to predict the effect of acting.

**Calendar sensitivity.** Of the 14 strict results, 12 moved readiness from after closing into the next service’s working hours. Among all 24 moves crossing that boundary, 12 failed the strict screen. Replaying both the reference and each move with the next service closing at 8 p.m. instead of 6 p.m. yielded 30 strict results among the same 81 moves. This tests dependence on the calendar. The labor, cost and feasibility of longer operating hours are absent from the model.

## Smallest next test | A paired workflow walkthrough

Use cases 712 and 720 with one recovery shift lead and one placement coordinator. Ask them to work independently first. Reveal only the information visible at 10 a.m., then ask them to reconcile their answers together. Keep the outcomes hidden until decisions are recorded. No live assignment changes.

1. Ask each person what they would check today, who can confirm a usable place, where a hold appears, and what would change their plan. Record source, owner, timestamp and elapsed time to a decision. Treat unknowns as unknowns.
2. Introduce one proposed message. “Two arrivals are due within an hour. Two places appear open. Can placement confirm whether either is staffed and available for the first arrival, and whether the next service can receive the patient in time?” Record what they could resolve, whether it duplicates an existing request, who could authorize a change and what they would do if data conflict.
3. Reveal the two outcomes. Ask which facts could realistically have been known and which depended on hindsight. Capture an example of an existing local response and its typical duration. The walkthrough tests feasibility and duplication. It cannot establish patient benefit.

| Information needed | Candidate source and owner to verify | Current model |
|---|---|---|
| Next arrivals and uncertainty | Originating unit’s handoff record, sending lead | Fixed intervals after a completed stage |
| Usable staffed place, assignment, hold reason and expiry | Placement board and staffing roster, placement coordinator and receiving lead | Occupancy and synthetic priority order only |
| Room ready and transport status | Turnover and transport records, respective coordinators | Absent |
| Next service’s availability and expected ready time | Receiving service’s schedule and confirmation | Fixed calendar and simulated durations |
| Acknowledgement, action, resolution and staff effort | Existing coordination log, designated owner | Absent |

**Decision after the walkthrough.** Advance to a separate proposal for retrospective validation only if the responsible people can identify a timely, authorized action and the records needed to evaluate it. Otherwise narrow the data gap or move the decision earlier. If the existing workflow already handles the case effectively, stop. For subsequent evaluation, compare equal review workloads and measure combined patient waiting, urgent and downstream delays, time to resolution, staff minutes, repeat interruptions and the fraction resolved before arrival. Charles reviews the evidence before prototype or engineering work.

AdventHealth describes Mission Control as coordinating capacity and transfers. The local recovery workflow and access to its data remain unverified. AHRQ’s Lakeview case illustrates why a room’s readiness status merits separate confirmation. [AdventHealth Mission Control](https://www.adventhealth.com/news/mission-control-5-years-smarter-faster-patient-care) · [AHRQ Lakeview case](https://www.ahrq.gov/practiceimprovement/systemdesign/leancasestudies/lean-case1.html)

## Audit notes

- Reused the Phase 2 early warning rankings on 300 held-out runs, seeds ending in -forecast-701 through -forecast-1000. Verified 11,584 eligible snapshots, 771 outcomes, 579 learned flags and 509 correct flags. Reconstructed recovery allocations and replayed the pinned source against all 180,000 episode records. These data are exploratory reuse of the same runs.
- A first wait is the earliest arrival that waits in the next hour. The intervention targets only the first scheduled arrival, even when a later arrival would be the first to wait. Restricting the screen to 15 minutes until that first scheduled arrival is stricter than requiring 15 minutes to the first wait.
- The fit calculation treats places as interchangeable. Advance the first arrival’s start to its ready time, preserve its duration, leave all other recovery intervals unchanged and check that no interval exceeds 20 concurrent occupants. This can require reassignment of place identities and assumes compatibility. It gives an optimistic feasibility bound for this specific move. No hold was released in practice.
- Each change is replayed separately against its own original schedule, including the six-hour handoff, next service’s four slots, operating hours and urgent priority. Compare all 600 episodes through completion, including waits outside opening hours and beyond day 30. Downstream waiting is elapsed time from recovery finish plus the fixed handoff to the downstream start. The combined change sums recovery and downstream wait differences. The strict check also rejects a later completion for any episode. The 81 experiments came from 68 runs. Effects overlap and must never be added as a monthly savings estimate.
- These synthetic comparisons depend on fixed service behavior and idealized future knowledge. They provide no validated authority to change bed assignments, staffing, discharge decisions or clinical priorities.
