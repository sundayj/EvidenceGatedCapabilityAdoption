# Recovered Codex records from the August PaySpan closeout

19 December 2026 · Exploratory historical audit · **HOLD live execution**

The original August 29 PaySpan Goal ran in Codex CLI 0.151.0 on the host's Ubuntu WSL profile. The coordinator ran with GPT-5.6 Terra / High in recorded turn context. It explicitly dispatched two bounded tasks to GPT-5.6 Luna / Low, and both child threads recorded those settings being applied by the client. This case demonstrates that scoped handoffs and task-sensitive model and effort selection operated together in at least one autonomous EGCA closeout. Provider-side serving configuration remains unverified.

This evidence updates the August findings in the [prior supplement](reasoning-allocation-pay-span-followup-20261218.md) and [published case](../../examples/payspan-delegated-agent-routing-case-study.md). The [original audit](reasoning-allocation-audit-20261218.md) and [two-study plan](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/1ab594d375d073e32c9e9ab1c2a6af389a7c6696/research/README.md) provide the research context.

## Launch and delegation

The contemporaneous planning transcript tied the policy edit to this host's Linux workspace. The Ubuntu profile retained 13 rollouts filed for the local date. The coordinator opened at **13:49:07 UTC** on the policy revision. Its first recorded task started at **13:56:34 UTC** and dispatched the two children before an interruption at 13:56:51 UTC. The reason was recorded as interrupted. The actor and cause remain unknown. The Goal became active and execution resumed at **13:56:58 UTC**. The two children finished during the resumed turn. The coordinator finished at **14:06:55 UTC**, about **10m 21s** after the first task started, including the interruption. The completion event reports **9m 1.610s** for the successful turn, a different measure from timestamp elapsed time. The 2–5 hour estimate located in the planning thread was recorded after the first task began.

| Evidence level | Coordinator | Two implementation-window children |
| --- | --- | --- |
| Recommended | GPT-5.6 Terra / High in the contemporaneous planning record | Lower-cost tiers for bounded work where controls permit |
| Requested | The rollout records delivery of bounded Goal instructions. The operator's exact launch selector or configuration source was not recovered. | Both `spawn_agent` calls explicitly requested GPT-5.6 Luna, Low effort and a three-turn fork. |
| Runtime-resolved | Both initial turn contexts and their collaboration settings record Terra / High. The matching thread-state checkpoint carries the same pair. | Both child turn contexts and matching checkpoint entries record Luna / Low. |
| Applied and observed | Later `thread_settings_applied` events on the same coordinator record Terra / High. The initial turns have recorded execution and usage at the resolved client setting. | Both children have `thread_settings_applied` events before their first turn contexts, with matching execution and usage. |

The spawn task labels, subsecond start times and explicit parent and fork metadata join the two calls to the two child rollouts. The outputs cover tracker and remaining evidence on one side and integration or verification on the other. Both touch transfer or integration questions. The coordinator made the implementation and integration commits. Neither child recorded a commit command. Their recommendations cannot be credited with specific changes or savings from the available records. No per-child fallback or escalation appears in the two matched executions. Eight automatic guardian reviews during the initial implementation window represent a separate runtime role. Two further explicit Luna / Low dispatches belong to a late resumed turn and are outside the initial closeout.

Parent and both explicit child rollout coverage is complete for the initial observed dispatches. The readable local diagnostic log checkpoint begins in September. No provider receipt independently identifies the serving configuration or verifies the effort supplied to inference. Structured usage establishes recorded activity and gives counts, including reasoning tokens. It cannot determine the provider's applied effort label.

### Launch and provider receipt follow-up

The coordinator's native launch record identifies `codex-tui`, Codex CLI 0.151.0 and the `openai` provider label. It binds the 13:49:07 UTC session start to the policy revision and the two original Terra / High turn contexts. Both Luna / Low child launch records bind to their explicit dispatch requests and matching client settings-application events. The native launch record supplies no coordinator command line or requested selector. The linked input history contains no model-setting command, and the four retained Codex shell invocations have neither timestamps nor a matching session identifier.

No provider receipt could be joined to any of the 12 original turn contexts, including eight guardian reviews. Searches used the exact session and turn identifiers in the rollouts, 174 projected turn items, and the source-host diagnostics. A read-only view of the diagnostic database including its write-ahead log covered September 22–30 UTC, with zero August-window rows or matching identifiers. The retained editor logs, shell snapshot and operating-system journal yielded no linked launch or provider record for the window. These checks establish client launch and configuration evidence. Provider-side model and effort, startup flags and any unretained records remain unresolved.

## Reconciliation with Git and validation

| UTC | Recorded action and matching Git evidence |
| --- | --- |
| 13:46:21 | The execution-policy commit supplies the coordinator's starting revision. |
| 14:04:04 | The coordinator's commit receipt matches the E-008 queue-semantics commit `a3dee1e`. |
| 14:04:11 | The coordinator cherry-picked the earlier-authored changes represented by `7323137` and `32decd9`. Their committer times place integration in this run. |
| 14:05:57 | The coordinator's commit receipt matches `e44a63d`, the E-007b and final compatibility evidence entry. |
| 16:30–16:33 | A user asked the same local coordinator to close the tracker. The coordinator's tool output identifies the exact tracker-only repair commit. This corrects the earlier attribution of that repair to the connector. The connector's separate delegation-log policy edit and the final integration merge remain distinct events. |
| 00:03:57 on August 30 | A late turn in the same coordinator rollout made the post-merge tracker status correction. Git contains another revision with the same patch. Count one status correction. |

The recovered tool outputs substantiate the recorded 4 focused API passes, 65 component passes and 61 compatibility passes. The component suite first returned 1 failure and 64 passes. A test-file edit preceded the all-pass rerun. The rerun therefore checked a changed artifact. The tracker follow-up ran the component suite again and wrote the previously missing program gate state. The repair changed the next action to seeking integration approval. The later status correction incorporated the intervening merge. Independent acceptance and production exposure remain unverified.

## Recorded usage through the first completion

| Runtime role | Input | Cached input | Output | Reasoning output | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Coordinator, including interrupted turn | 6,212,452 | 6,034,688 | 19,600 | 7,608 | 6,232,052 |
| First explicit child | 422,793 | 385,792 | 3,031 | 375 | 425,824 |
| Second explicit child | 300,709 | 276,224 | 1,926 | 351 | 302,635 |
| Guardian reviews through completion | 284,636 | 239,616 | 984 | 492 | 285,620 |
| Sum of observed streams | 7,220,590 | 6,936,320 | 25,541 | 8,826 | 7,246,131 |

Cached input is included in input and reasoning output in output. Distinct usage increments reconcile to the reported cumulative counters for each stream. The later tracker repair added **1,373,273 coordinator tokens** by cumulative delta and is outside this table. These are client diagnostic counts. The operator's roughly 4% product usage observation retains its separate unit. Human active time remains unknown.

## Implications for both studies

- **Study 1, EGCA utility.** This is a positive instance of task-sensitive routing at the Codex client. Keep prior work, the interrupted turn, automatic review, user-triggered repair and integration visible in delivery accounting. The evidence supplies no contemporaneous control, clean production exposure or isolated estimate of savings from routing. Phase I keeps its frozen common configuration and contrasts.
- **Study 2, investigation efficiency.** Distinguish the failed check and changed-artifact rerun, the tracker repair, and the status correction from optional repetition. There is some overlap in the subjects the children covered. Its cost and decision value remain unattributed. The late launches and work belong to their own checkpoint. Historical coverage does not identify what an earlier stopping decision would have cost or missed.

The source files were inspected in place. This record publishes sanitized labels, times, aggregate counters and references to revisions already identified in the public case. The investigation made no new agent calls in the historical workspace. **HOLD live execution.**
