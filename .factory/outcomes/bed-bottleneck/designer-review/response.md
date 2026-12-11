## Product Designer review for Charles

**I’d approve the paper trial with one change to how recognition is scored.** A shift lead who says “I’d check which staffed recovery beds will open before the next huddle, because three patients are waiting” has recognized the operational issue. A lead who reads “one, two, three” aloud has read the card. Give credit for the first response on either display. Record use of the history separately.

### Outcome

Test whether keeping the last hour of counts visible helps a shift lead identify a reason to check staffed recovery-bed availability **at least one 30-minute update earlier**. The unit of evidence is the first decision the lead makes and explains in their own words. The two replays can support a first design decision. They cannot establish that leads will recognize bottlenecks earlier on a live shift.

### Scope

Keep the single history line, the current-count comparison, and both replays. The pinned simulator models a “Recovery and staffed beds” stage. The recorded counts represent patients ready for that stage who have yet to start it. With all six interventions active, the growing sequence was **1, 2, 3, 4, 4** and the short-lived sequence was **0, 1, 2, 0, 0**. Both rise twice. At the third update, a lead can reasonably check bed availability in either case. The later zero tells the reviewer how the second queue resolved. The lead could not know that when deciding. The simulator supplies the stimulus. Recognition time and escalation require participant observations. [Pinned simulator](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts)

Use the six leads already proposed. Randomly assign three to each display and use the same mix of replay orders in each arm. Each lead sees each replay once. Keep the current count, label, typography, prompts, and reveal timing identical. Add only the history line, filling it as observations become available. Keep future values and scenario names hidden. The current-count group can recall earlier values just as a shift lead might. That makes the question precise: does keeping the history in view help?

### Evaluation and decision

At each reveal, ask **“What, if anything, would you check now, and why?”** Record the response before showing the next value. Apply the same scoring rule to both groups. A qualifying response identifies recovery-bed availability as something to check and connects that check to patients waiting. Accept equivalent language. Record a request for extra staffing or capacity as a separate escalation. On the short-lived replay, a routine check before the queue clears is a reasonable response.

Keep all six participants in the results. Show each person’s first qualifying update or “no recognition by +120 min,” plus any escalation and its timing. Report the group medians only when observed. A lead who never identifies the issue has no observed recognition time.

Advance the history line to a simulator prototype only if **at least two of three trend-card leads qualify on the growing replay, both group medians are observable and the trend median is at least one reveal earlier, and no more trend-card leads escalate on the short-lived replay than current-count leads**. If a median is unobserved, report the individual outcomes and call the timing comparison inconclusive. If the timing is tied, keep the current card. If escalation increases, revisit how the history line reads before proceeding. With three people per arm, a pass earns a prototype and a fresh test. No participant result is available yet.

### Reviewer identity

I loaded **Paul, the Master of Timeless Design**. The plugin ID is `gpt-f6d801f230b37415a3e9e688cd8f1642`, and the cloud plugin identifier is `Plugin_41d3650c8f008191a7de703d0ec923ec`. The resolved package was `skill://Plugin_41d3650c8f008191a7de703d0ec923ec/instructions`. I read `skill://Plugin_41d3650c8f008191a7de703d0ec923ec/instructions/SKILL.md`. The installed bundle version was `0.2.1+bundle.c96fb75bdd76436675e0ae0abca4f2ba`. I reviewed the [frozen proposal](https://github.com/chazillas/factory-first-install/blob/6218e339b38e04edc2684df54cc1f998e88d088c/.factory/outcomes/bed-bottleneck/v1/proposal.md) and [original request](https://github.com/chazillas/factory-first-install/blob/6218e339b38e04edc2684df54cc1f998e88d088c/.factory/outcomes/bed-bottleneck/v1/request.md).