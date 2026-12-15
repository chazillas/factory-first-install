# Phase 4A | Revise the warning before human validation

**Hospital Lab · 15 December 2026 · Synthetic rehearsal only**

The message prompted both pairs to ask whether the next service could receive the patient. Neither pair explicitly checked whether an apparently empty recovery place was already reserved. That omission matters in both source cases. The simulator had allocated idle capacity to future urgent arrivals, which was invisible from completed handoffs alone. An occupied-place count cannot establish availability. We do not know whether any corresponding local record exists.

**Decision for Charles.** Retire this wording. Review a narrower Phase 4B proposal with one recovery lead and one placement coordinator. First establish whether usable capacity and the next service’s window are already checked in time. Keep human participation, outreach, prototype and engineering on hold pending separate decisions.

[Approval](https://github.com/chazillas/factory-first-install/blob/fd23c293b3204050b08f6933b516cdd5f0cd5e31/.factory/decisions/2026-12-15-phase-4a.json) · [Frozen protocol](https://github.com/chazillas/factory-first-install/blob/fd23c293b3204050b08f6933b516cdd5f0cd5e31/.factory/outcomes/proactive-bottleneck-prevention/v1/phase-4a/protocol.md) · [Locked responses](https://github.com/chazillas/factory-first-install/blob/061eee8e731619d630a0900f4b208e874c03c0d5/.factory/evidence/recovery-4a-20261215-01/before-reveal.json) · [Independent score](https://github.com/chazillas/factory-first-install/blob/4e1e470a45a3024bb51582b3d6b50ae81540a83d/.factory/evidence/recovery-4a-20261215-01/independent-score.md) · [Debrief](https://github.com/chazillas/factory-first-install/blob/4e1e470a45a3024bb51582b3d6b50ae81540a83d/.factory/evidence/recovery-4a-20261215-01/after-reveal.json) · [Phase 3 cases](https://github.com/chazillas/factory-first-install/blob/fc9d7ca62420d61a5d8f21fac3f81232d75ce630/.factory/outcomes/proactive-bottleneck-prevention/v1/intervention-discovery.md)

## What changed when the message appeared?

At 10 a.m. the two snapshots each showed 18 of 20 places occupied, no queue and two handoffs due within the hour. The message introduced a 74% estimated chance of at least two waiting at 11, described both handoffs as arrivals and explicitly asked about staffing and next-service timing. The forecast and the question arrived together. A plain checklist could have caused the same effect.

| Explicit proposed check | Before | After message |
|---|---:|---:|
| Staffed usable space | 4/4 | 3/4 |
| Holds or reservations | 0/4 | 0/4 |
| Receiving time or capacity at the next service | 0/4 | 4/4 |

Each column scores only the wording of that reply. AP referred to verifying both places without repeating staffing. We cannot infer that AP would drop the check. BL’s “readiness for transfer” counts as receiving capacity. Excluding that ambiguous answer still leaves a new check in each pair. No participant actually verified a space, a hold or a receiving time.

| Locked decision | Pair A, case 712 | Pair B, case 720 |
|---|---|---|
| Ownership and duplication | Recovery checks both places. Placement clarifies the patient and makes one onward call. | Recovery checks both places. Placement verifies handoff direction and onward acceptance. Share one result. |
| Conflict and timing | Reconcile with leads and escalate unresolved gaps before handoff. No fixed deadline. | Reconcile with leads. Review by 10:15 or sooner. Only the lead explicitly proposes escalation. |
| Unsupported reassignment | None proposed | None proposed |
| Explicit hold check after exchange | Absent | Absent |

Both pairs proposed compatible roles and ways to avoid duplicate calls, with no unsupported move. No one proposed changing transfer timing on the strength of the probability. The proposed paths, local authority and actual workload are unverified. Compatible plans do not establish agreement or execution.

The independent scorer and facilitator agree on the check counts and **revise** verdict under the missed-safeguard rule. One interpretive difference matters. BL asked how two arrivals could leave two waiting. I read that as questioning a possible queue, not asserting it was certain. The message did describe the probability of at least two waiting. This distinction changes no code. Three roles questioned the unexplained queue and the fourth said the checks could not validate the estimate. No role had evidence of the hidden reservations.

## What the reveal adds

Case 712 would still have missed the next day’s 18:00 cutoff by five minutes with an earlier start. Total simulated waiting rose by 52 patient-minutes. Case 720 would have reached readiness at 17:03 and total waiting fell by 25.52 patient-hours across episodes. Those are prior replay results, unavailable during the decisions. The rehearsal generated no new patient outcomes. The four debriefs distinguished potentially checkable schedules from hindsight about exact readiness and net waiting.

**Sensitivity.** If onward acceptance is already routine, neither pair gains a check. The decision changes from revising the prompt to dropping this message. A hypothetical 15-minute response leaves roughly 7 and 9 minutes before the first arrivals. A 30-minute response misses them by about 8 and 6 minutes. No actual response time was measured. A review deadline is not a confirmed answer.

## Proposed next test for review only

Start with usual practice and keep outcomes hidden. Ask the two people independently to show, on a fictional example, where they would find an existing request, readiness, hold owner and expiry, the receiving window and last update. Mark unavailable facts unknown. Ask who could resolve a conflict and measure time to a confirmed answer or a documented inability to confirm. Then compare with this untested prompt on the same existing request.

> Two arrivals are due within the hour. Two recovery places look empty. Staffing and reservations are unconfirmed. Can recovery verify readiness and placement check holds and the next service’s receiving window? Record the source, time and unresolved items here.

This draft deliberately leaves out the probability. A later comparison with the same questions and a forecast could isolate the value of prediction. Do not assume the hospital uses a shared request, or that it can expose holds. If existing coordination answers these questions in time, stop this message. If a consequential gap can be closed before arrival without duplicate work, bring back a separate retrospective study proposal. If access, authority or timing is unclear, narrow the data question. No assignment changes.

## Evidence boundaries

Four isolated ChatGPT role simulations from one model family, one recovery lead and one placement coordinator per case, plus a separate outcome-blinded model scorer. The Product Supervisor facilitated, knew the outcomes, checked the coding and prepared this report. Each participant saw only their own case, their own earlier answers and then the other role’s message response. All 12 pre-reveal replies were committed before the reveal. Four debriefs were collected separately. All 16 expected responses were present. No participants were retried or replaced. Independence of contexts does not imply independent human judgment. Two identical opening snapshots, order effects, direct prompting and role assumptions limit inference. No genuine staff evidence, live workflow access, clinical effectiveness, time savings or incremental AI benefit were established. The earlier six-person human trial remains separate.
