1. **Product and purpose.** Hospital Flow Intelligence is a working vision. The immediate goal is to help a recovery shift lead decide when to check staffed capacity and incoming handoffs, preventing avoidable waiting without unnecessary interruptions or shifting delays elsewhere. The repository’s installation test is separate from the product goal.

2. **Evolution.** The initial concept compared a current queue count with one hour of history. Charles retained that card as a baseline and prioritized proactive prevention. Discovery progressed from recognizing growing queues to forecasting them, then asking which actions actually improve outcomes.

3. **Original Phase 4 recommendations.** The correction records two different recommendations. Phase 3’s chat proposed testing whether AI could select beneficial interventions using decision-time information. The saved report proposed a two-case walkthrough to see whether recovery and placement staff could verify usable capacity and a downstream opening in time.

4. **What changed.** Phase 4A rehearsed the workflow synthetically. Its report proposed human validation as 4B. The correction restored intervention selection as 4B, preserved the rehearsal as separate wording evidence and deferred human validation to 4C. Equal forecast risks had produced opposite intervention effects.

5. **Owner authorization.** Charles separately approved a six-person paper trial and scoring, one synthetic 4A rehearsal, and one corrected synthetic 4B experiment. Installation amendments and qualification were separate. Neither synthetic approval conveyed continuing authority.

6. **Evidence.** Scheduled handoffs helped anticipate growth but missed long waits. At 579 warnings, the learned forecast caught 79 more cases than the benchmark, with results sensitive to reservations. Across 81 feasible earlier starts, median net improvement was zero and 14 met strict benefit criteria. Both simulated 4A pairs added a receiving-service check, neither explicitly checked holds. In 1,790 held-out 4B scenarios the model proposed two advances, both already immediate, saved zero hours and missed all 29 strict opportunities. The simple rule saved aggregate time but delayed urgent patients in 54 scenarios. Removing model abstention exposed 96 scenarios with urgent delays.

7. **Unproven.** No model-selected start changed, so effects of executed interventions remain inconclusive. Timely reservation visibility, staffing, downstream availability, incremental workflow value, real-world benefit and generalization remain unverified.

8. **Stopping point.** Corrected 4B is complete. The candidate failed qualification. Do not prototype it.

9. **Owner decision.** Charles should review the result and decide whether to commission an information-value study of immediate starts and downstream displacement using decision-time data. Stop this path if benefits require hindsight.

10. **Current authority.** Read-only review and reporting under supervised RC7. No additional experiment, 4C, outreach, prototype, implementation, paid work, deployment or authority changes. Repair allowance and inherited units are zero.

**Evidence paths** under `.factory/` include `product.json`, `installation.json`, `decisions/2026-12-14-rc3.json`, `decisions/2026-12-15-phase-4a.json`, `decisions/2026-12-15-phase-4b.json` and, under `outcomes/proactive-bottleneck-prevention/v1/`, `commission.md`, `first-replay.md`, `forecast-evaluation.md`, `intervention-discovery.md`, `phase-4a/rehearsal.md` and `phase-4b/results.md`.
