**I’d test one small change: show the last hour of the recovery-bed queue beside the current count.** The decision for the shift lead is whether to check staffed recovery-bed availability at the next huddle. The experiment can run with a paper prototype before anyone changes the simulator.

### Outcome

A shift lead recognizes a **growing wait for staffed recovery beds at least one 30-minute update earlier** than with the current count alone. They can explain what prompted the check and avoid escalating a queue that clears on its own.

### Scope

I replayed the simulator’s seeded, all-six-intervention scenario and counted patients who were ready for recovery but had not yet started it. It contains two useful test cases. Each column is 30 simulated minutes after the previous one. [Simulator model at the tested revision](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts)

| Replay | First count | +30 min | +60 min | +90 min | +120 min |
|---|---:|---:|---:|---:|---:|
| Growing queue | 1 | 2 | **3** | 4 | 4 |
| Short-lived queue | 0 | 1 | **2** | 0 | 0 |

At the bold checkpoint, the current-count card says **“3 waiting for recovery.”** The proposed card adds one line: **“1 an hour ago · 2 half an hour ago · 3 now.”** Both versions reveal the same counts one update at a time. Future counts stay hidden. The short-lived case matters because it also rises twice: a cue that makes every increase feel urgent could waste a shift lead’s attention.

### Evaluation

Give **six shift leads** the two paper replays. Randomly assign three to the current-count card and three to the trend card. Vary which replay they see first. At each update, ask the same neutral question: *“What, if anything, would you check now, and why?”* Record the first update where they name staffed recovery-bed availability and explain their reasoning.

**Proposed pass criteria for this first trial:**

- On the growing queue, the trend group’s median recognition time is **at least one update earlier** than the current-count group’s.
- At least **two of three** trend-card users identify the recovery-bed queue and explain the sustained rise without prompting.
- On the short-lived queue, **no more trend-card users escalate** than current-count users. Score a routine availability check separately from calling for extra staffing.

A pass would justify prototyping that single history line in the simulator. If both groups recognize the bottleneck equally early, or the trend prompts more unnecessary escalations, I’d stop there. **The proposal is ready for your review. Engineering has not started.**