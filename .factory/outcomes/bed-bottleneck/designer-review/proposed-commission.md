# Proposed commission for Charles’s review

**Decision requested.** Approve a six-person paper trial of one history line beside the recovery-bed queue count. The paper trial is pending Charles’s approval. Engineering is on hold.

## Outcome

Find out whether a shift lead shown the last hour of the queue recognizes a reason to check staffed recovery-bed availability at least one 30-minute update earlier than a lead shown the current count alone.

## Scope

Randomly assign six shift leads, three per display. Each lead sees both two-hour simulator replays once, on the same display throughout. In each group, show the growing replay first to two leads and the short-lived replay first to one. Introduce each replay without its outcome or a scenario label. Keep the current count, type, labels, reveal timing and moderator prompt identical. The trial card adds only a line of history, filling in observations as they become available. For example, at +60 minutes it reads “1 an hour ago · 2 half an hour ago · 3 now.” Hide future counts on both cards.

| Replay | Start hour in simulation | At start | +30 min | +60 min | +90 min | +120 min |
|---|---:|---:|---:|---:|---:|---:|
| Growing wait | 346 | 1 | 2 | 3 | 4 | 4 |
| Short-lived wait | 301 | 0 | 1 | 2 | 0 | 0 |

The supervisor reproduced both sequences with all six interventions active. At each half-hour, count episodes whose recovery-stage ready time is at or before the sample and whose start time is after it. These are simulated waits. The trial measures recognition and escalation in people. [Pinned simulator](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts)

## Evaluation

At each reveal ask “What, if anything, would you check now, and why?” Record the answer before the next reveal. Count the first response that connects patients waiting to checking staffed recovery-bed availability. Equivalent wording qualifies on either card. Code mentions of the trend separately. Record the timing of any request for extra staffing or capacity. A routine check is reasonable on either replay.

Show all six leads’ first qualifying updates and escalations. Mark an unobserved response “no recognition by +120 min.” For each group of three, the median time is the time of the second qualifying response across the three leads, ordered by time. If fewer than two qualify, the median is unobserved.

Recommend a simulator prototype for separate approval only if all three conditions hold:

1. At least two of three history-card leads qualify on the growing replay.
2. Both medians are observed on that replay and the history-card median is at least 30 simulated minutes earlier.
3. On the short-lived replay, the number of history-card leads requesting extra staffing or capacity is no greater than the number on the current-count card.

If a median is unobserved, report timing as inconclusive. If timing is tied or slower, retain the current display. If escalation increases, revisit the wording before proceeding. Six leads on two selected replays can justify another experiment. A live-shift benefit would require further evidence.

## Decisions after review

I kept v1’s paper format, six leads, two replays and one-line change because that isolates the display choice before anyone builds it. I adopted the reviewer’s common recognition rule because repeating a visible trend would favor the history card even when both leads make the same decision. I also adopted separate escalation scoring, matched the order mix across groups, and made missing recognition times explicit so that a missed queue cannot disappear from the comparison.

[Frozen v1](https://github.com/chazillas/factory-first-install/blob/6218e339b38e04edc2684df54cc1f998e88d088c/.factory/outcomes/bed-bottleneck/v1/proposal.md) · [Designer review](https://github.com/chazillas/factory-first-install/blob/951db95225852d592456de420cad43d6b47c8d8e/.factory/outcomes/bed-bottleneck/designer-review/response.md)
