# Proactive recovery-bed bottleneck prevention

**Discovery commission v1 · Active · December 14, 2026**

Charles selected proactive prevention as the next discovery priority. The [history card](https://github.com/chazillas/factory-first-install/blob/ca8f22fed8ce97108983e516455d748447a14742/.factory/outcomes/bed-bottleneck/designer-review/proposed-commission.md) remains a comparison baseline. The earlier paper trial has its own scoring rules. Engineering, a simulator prototype and live interventions require a separate decision.

## Decision for the shift lead

When a recovery queue starts growing, should the shift lead check staffed capacity and incoming handoffs now, or keep monitoring? The aim is to reduce avoidable waiting while limiting unnecessary interruptions and pressure on other units.

A useful warning would state what is happening, what may happen within the next hour, why, how uncertain the estimate is, and who could check the limiting factor. Update or withdraw it when conditions change. The shift lead decides how to respond.

## First discovery question

Can information already available upstream distinguish a queue that grows from one that clears, even when the recent counts and current occupancy match?

In the [pinned model](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts), at simulated hours 131 and 302 with all six interventions active, the queue rose from 0 to 1 to 2 over one hour with all 20 recovery places occupied at the last reading. One hour later, 3 were waiting at the first window and 0 at the second. These two examples informed the hypothesis. Exclude that seed from the new evaluation.

## Exploratory replay protocol

- Use the pinned model in memory, with all six interventions, 600 episodes over 30 days and 200 fresh seed strings formed by appending "-discovery-" and the integer 1 through 200 to the original seed. Preserve the original scheduling logic. Sample every half hour with a full hour of history and follow-up.
- Take each crossing from fewer than two patients waiting at the previous sample to exactly two now. The primary outcome is three or more waiting exactly 60 minutes later. Report the stricter subset with 0, 1, 2 and all 20 places occupied separately. These are provisional operational definitions for a synthetic screen.
- Compare flagging every crossing, flagging only two consecutive increases, and flagging when at least one additional handoff is due in the next hour. Infer handoffs only from a completed preceding stage, its known route and the model’s fixed handoff interval. Exclude future completions, actual future start times and future priority data from the decision.
- Count true warnings, false warnings, misses and correct quiet periods. Report how often a warning was right and what share of growth events it caught. A quiet period with one or two people waiting at +60 falls below the threshold, even if there was a temporary spike. Windows within a run can be correlated.
- A useful signal should separate higher and lower risk within the matched cases. Assess the tradeoff between false warnings and missed growth in the full set before selecting a method. Keep simple rules as benchmarks for any learned forecast.

## Next decisions

1. Compare a forecast using incoming demand and estimated capacity releases with the best simple rule on separate runs, at the same alert volume. Evaluate timing, missed episodes, unnecessary warnings and probability calibration. Include warning opportunities before anyone is waiting.
2. Identify one operational action the shift lead can actually take in time. Check whether the source data exist at decision time and who can act. Explore how changing that action could affect total waiting, downstream delays and staffing burden.
3. Bring the evidence and proposed intervention to Charles before any prototype. The simulator combines medical and surgical patients in one recovery stage. Its fixed capacity and priority scheduling limit what these replays can establish about real operations.
