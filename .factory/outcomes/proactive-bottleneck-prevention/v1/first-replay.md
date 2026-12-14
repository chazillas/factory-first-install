# Can the shift lead tell which queue will grow?

**First discovery finding · Synthetic replay · December 14, 2026**

A scheduled handoff helps identify growing queues. It leaves many long waits undetected. The next question is whether a warning can identify patients likely to keep waiting when the count stays flat.

[Commission and pre-specified screen](https://github.com/chazillas/factory-first-install/blob/e975a26610eb001aa84a7ad334dce16a6152d6be/.factory/outcomes/proactive-bottleneck-prevention/v1/commission.md) · [Simulator revision](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts)

## Two identical displays

Both examples showed 0, 1, 2 waiting and 20 of 20 places occupied at the decision point. The count at the last reveal and the prior hour of queue history could not distinguish them.

| Simulated hour | Handoffs already due within an hour | Waiting 30 minutes later | Waiting 60 minutes later |
|---|---:|---:|---:|
| 131 | 1 | 2 | 3 |
| 302 | 0 | 0 | 0 |

The first case had one patient whose preceding stage had already ended. Its known handoff interval placed that arrival about 41 minutes ahead. These examples generated the hypothesis and were excluded from the comparison below.

## Results across 200 additional runs

The replay produced 1,441 crossings to two people waiting. At 535 of them the queue reached at least three at the one-hour mark. Each warning is a retrospective decision at a crossing. Precision is the fraction of warnings followed by growth. Recall is the fraction of growth cases that received a warning.

| Rule | True warnings | False warnings | Missed growth | Correctly quiet | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| Warn at every crossing | 535 | 906 | 0 | 0 | 37.1% | 100% |
| Warn after two consecutive rises | 85 | 172 | 450 | 734 | 33.1% | 15.9% |
| Warn for one or more incoming handoffs | 535 | 340 | 0 | 566 | 61.1% | 100% |

These simple rules approximate information available to the lead. The table measures no human responses. The handoff rule removed 566 of 906 false warnings (62.5%) relative to warning at every crossing. Of its 340 false warnings, 74 had a temporary spike at the half-hour sample. The one-hour definition counts those as false warnings.

**Same visible history and occupancy.** Among 101 matched crossings in 73 runs, 38 of 60 with a handoff grew and 0 of 41 without one grew. Only 6 of the 41 quiet cases had cleared completely after an hour.

## Why a quiet forecast can be misleading

The model uses fixed delays of three hours after surgery and ten hours after diagnosis for direct medical admissions to recovery. With these settings, everyone arriving in the next hour has already completed the preceding stage. A queue of two cannot grow without another arrival. This explains the perfect recall for this narrow endpoint. A hospital may have unscheduled arrivals, changing staffing and uncertain timing. This comparison establishes a simple benchmark for this simulator only.

An exploratory follow-up tracked the same two waiting episodes through the next hour. Across the 566 quiet crossings, both were still waiting in 357 cases, one was waiting in 141 and neither was waiting in 68. That leaves 498 cases (88.0%) with at least one original wait still unresolved. These are observations at crossings, not unique people or avoidable delays.

## Recommendation for discovery

Keep separate estimates for **new pressure** and **unresolved waits**. Test the shift lead’s decision to request a capacity check using expected demand, elapsed recovery times and estimated openings. Require an explanation of what changed and which assumption is uncertain. A handoff count alone cannot identify an available bed or determine the cause of a delay.

On a new set of runs, compare simple rules and a learned estimate at equal warning volume. Measure whether either of the two waiting patients is still waiting after an hour, how often the queue grows, lead time, missed cases and repeated interruptions. Also examine earlier forecasts before the queue reaches two. Check sensitivity to timing uncertainty and the model’s advance scheduling of urgent cases. Test whether a feasible, human-approved action would change total waiting without transferring delays elsewhere before claiming prevention.

## Reproduction notes

Used the pinned TypeScript model in memory with all six interventions and the seed series in the commission. Counted a queue episode when ready time ≤ sample time < start time and occupancy when start time ≤ sample time < finish time. Identified incoming demand only after the preceding stage had ended, adding the applicable fixed handoff interval and counting arrivals strictly after the decision and up to 60 minutes later. A separate recount from the recorded recovery events verified the growth and matched totals and tracked the original waiting episodes. No fitted model, staff notifications or intervention were tested. Engineering and prototype approval remain separate.
