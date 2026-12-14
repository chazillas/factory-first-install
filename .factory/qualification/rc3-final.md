# RC3 installation qualification

14 December 2026 · [chazillas/factory-first-install](https://github.com/chazillas/factory-first-install) · repository 1492781449

**PASS on all nine checks for this existing installation.** The installed [v0.1.0-rc.3 instructions](https://github.com/chazillas/auto-prod-eng-factory/blob/1aad80f6fcf1eb52f8f69bbc25d499a7987c4d58/START-HERE.md) are pinned to `1aad80f6fcf1eb52f8f69bbc25d499a7987c4d58`. The fresh-chat result rests on Charles’s explicit confirmation.

| Check | Result | Evidence |
| --- | --- | --- |
| Hosted execution | [Pass](https://github.com/chazillas/factory-first-install/actions/runs/49382482678) | The hosted job verified the product revision. |
| Product Designer | [Pass](https://github.com/chazillas/factory-first-install/blob/b8ec882dc5eca05d21706cd8384a0732bcadac37/.factory/specialists.json) | Paul’s installed package and the previous supervisor-initiated review were reused. |
| Unattended sandbox | [Pass](https://github.com/chazillas/factory-first-install/blob/e392ffc57cc3626426a8e2ce16823bf3e504f7b8/.factory/qualification/workspace-sandbox-48824984241.json) | The workspace marker probe succeeded after the original runner failure. |
| Ordinary delivery | [Pass](https://github.com/chazillas/factory-first-install/blob/b8ec882dc5eca05d21706cd8384a0732bcadac37/.factory/evidence/rc3-qualification.json) | Both ordinary receipts reconciled, including the failed preflight. |
| Duplicate delivery | [Pass](https://github.com/chazillas/factory-first-install/blob/7f74705f028a3d92c5831306bf3910cc6bfbfb67/.factory/deliveries/7712580209.json) | Two native deliveries reused one verdict. No extra repair, retry, worker or deployment. |
| Local recovery | [Pass](https://github.com/chazillas/factory-first-install/blob/b8ec882dc5eca05d21706cd8384a0732bcadac37/.factory/evidence/rc3-qualification.json) | Both simulated interruption points preserved the claim. Zero additional starts. |
| Independent verification | [Pass](https://github.com/chazillas/factory-first-install/actions/runs/48828086996/job/150136257192) | The earlier replacement candidate passed all 19 presenter links. |
| Staging | [Pass](https://github.com/chazillas/factory-first-install/actions/runs/48828086996/job/150137219532) | The earlier deployment matched the verified candidate. Step 19 reopened during the upgrade. |
| Fresh-chat continuity | [Pass](https://github.com/chazillas/factory-first-install/blob/ef5393325fbad8058a2f776a1d9010e2ca0d58ff/.factory/decisions/2026-12-14-rc3-continuity.json) | Charles confirmed recovery of the product history, discovery evidence, pending decision and authority. |

## Native delivery verification

[Reporter 49382085270](https://github.com/chazillas/factory-first-install/actions/runs/49382085270) posted two identical test comments two minutes apart. [Source 48824984241, attempt 1](https://github.com/chazillas/factory-first-install/actions/runs/48824984241/attempts/1) passed its baseline and skipped claim, repair, verify and stage. The earlier ordinary comment 7627172678 was excluded.

| Receipt on PR #1 | Native delivery record |
| --- | --- |
| [7712523360](https://github.com/chazillas/factory-first-install/pull/1#issuecomment-7712523360) | [1abc5bdc-f7fb-11f1-9c5b-4fed56aafd48](https://github.com/chazillas/factory-first-install/blob/7f74705f028a3d92c5831306bf3910cc6bfbfb67/.factory/deliveries/7712523360.json) |
| [7712580209](https://github.com/chazillas/factory-first-install/pull/1#issuecomment-7712580209) | [62a5f110-f7fb-11f1-96ce-6c8a3ffcd6fe](https://github.com/chazillas/factory-first-install/blob/7f74705f028a3d92c5831306bf3910cc6bfbfb67/.factory/deliveries/7712580209.json) |

Both callbacks completed and reference the [same verdict](https://github.com/chazillas/factory-first-install/blob/e392ffc57cc3626426a8e2ce16823bf3e504f7b8/.factory/verdicts/1492781449-48824984241-1.json), blob `348449eb3ed04ec0d5081f90e481c6cab18ec802`. GitHub recorded 24 runs against the [22-run baseline](https://github.com/chazillas/factory-first-install/blob/e396ed007ceb9991efc6c80a4a36de33952eb5e8/.factory/evidence/rc3-reporter-49382085270.json). Only the reporter and the installation check were added. All six repair runs remained on attempt 1. Browser closure and user receipt of a notification were unobserved.

## Evidence limits and authority

The [synthetic history audit](https://github.com/chazillas/factory-first-install/blob/ef5393325fbad8058a2f776a1d9010e2ca0d58ff/.factory/evidence/rc3-synthetic-history-audit.json) found two prior reports outside the product record. Both failed to show a 30-minute advantage. The blinded groups reached the threshold before history appeared. These simulations cannot establish how staff would respond. The original response tables remain in the owner’s saved files.

Hosted crash recovery, fresh designer import and an independent second-operator walkthrough remain untested. The [owner decision](https://github.com/chazillas/factory-first-install/blob/ef5393325fbad8058a2f776a1d9010e2ca0d58ff/.factory/decisions/2026-12-14-rc3-continuity.json) concerns continuity only.

The [product record](https://github.com/chazillas/factory-first-install/blob/6a3d3940d3829ee54fc09d2faf1212321f4907af/.factory/product.json) remains at Phase 3. Charles still needs to decide whether to proceed with the two-case workflow walkthrough. The repair allowance is zero. Phase 4, prototyping, engineering, implementation and deployment remain on hold.

[Installation](../installation.json) · [Supervisor](../supervisor.json) · [Qualification evidence](../evidence/rc3-qualification.json)
