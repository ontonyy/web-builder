# Builder pilot protocol

Run one session with each of two builders. Each builder starts from the [Web Builder README](../README.md) and uses the pack for a real task on their own website or project. Where available, use an existing-site change for one session and a setup or planning task for the other. Get approval separately before contacting builders.

## Run a session

1. Before the session, agree on the task, an observable acceptance check, and the earliest output the builder would consider useful. Write these down before opening the README. A useful output is something the builder can use to move the task forward, such as a working part of a change or a project-specific plan the builder can act on. Record the builder’s usual setup steps and the context they typically supply for comparable work.
2. Record the Web Builder revision, target project starting revision or state, host and version, and any pre-existing setup. Start the clock when the builder opens the README. Give them the README and agreed task. Let them choose how to proceed from there. Record help requests and any guidance supplied, with the time and phase.
3. During setup, record the commands and outcomes. Mark setup complete when the builder has installed the pack and successfully invoked a task-appropriate skill in a fresh session in the target project. Capture what confirmed the invocation. During the task phase, mark the first output the builder confirms is useful, and log repeated explanations, wrong assumptions, and rework as they happen.
4. At the end of the session, run the agreed acceptance check on the final artifact or diff when possible. Record the result or why the check was skipped. Keep only evidence approved for sharing, such as a sanitized command, a diff reference, or a short observation. Copy the results template once per builder.

## Record the measures

Use elapsed `mm:ss` from opening the README for event times. Elapsed time includes setup, troubleshooting, and help during the session. For counts, enter `0` when the relevant phase was fully observed and no events occurred. Enter `Unmeasured` when observation was incomplete or the phase never started. If useful, keep partial observations in the event log.

| Measure | What to record |
|---|---|
| Setup completion | `Complete`, `Incomplete`, or `Unmeasured`. Include the elapsed time and invocation evidence when complete. For incomplete setup, record the last step and blocker. Note any help separately in the log. |
| Time to first useful output | Elapsed time at the first qualifying output, with a description, evidence, and why the builder could use it. Use `Not reached` if the observed session ended before any output qualified, or `Unmeasured` if the event or timing could not be established. |
| Repeated explanations | During the task, count each requirement or fact the builder has to supply again because the agent missed or dropped it. Count a fact once per turn and record the earlier and repeated explanation. |
| Wrong assumptions | During the task, count each distinct claim or decision contradicted by the agreed task or actual project. Record the assumption and the evidence that corrected it. |
| Rework | Count each distinct correction to work already produced because of a mistake or missed requirement. Record what had to be redone and why. Record active correction time if tracked, or `Unmeasured` if it was missed. One incident can contribute to more than one measure. |
| Task acceptance | `Pass` if all agreed criteria were observed, `Fail` if a check found an unmet criterion, `Not run` if the check was skipped, or `Unmeasured` if the result could not be established. Include the check, actual result or reason, and evidence. |

## Results template

```markdown
### Builder session

- Builder ID and date:
- Web Builder revision, host and version:
- Target project starting revision or state and pre-existing setup:
- Task and agreed acceptance check:
- Earliest useful output agreed with the builder:
- Usual workflow, setup steps, and recurring context:
- Session end (elapsed time and reason):

| Measure | Result | Observation or evidence |
|---|---|---|
| Setup completion | | |
| Time to first useful output | | |
| Repeated explanations | | |
| Wrong assumptions | | |
| Rework count and active correction time | | |
| Task acceptance | | |

| Elapsed time | Phase | Event and evidence |
|---|---|---|
| | Setup or task | Command, invocation, help request or guidance, output, or friction. |

- Final artifact or diff reference:
```

## Choose bounded tasks

Fill this in with each builder before the session. Choose work already present in the builder’s real site or an immediate setup or planning need they actually have. The examples below show suitable boundaries. Replace their sample details with the builder’s own project and confirm the acceptance check with them.

| Builder | Task type | Starting state | One-session outcome | Acceptance check | Earliest useful output |
|---|---|---|---|---|---|
| | Existing-site change | Site URL or repository and revision, plus the relevant page or component | One small content or UI change that fits a single session | State the exact page or behavior to inspect, the expected result, and any content or behavior to preserve. Name the preview, test, or direct inspection used to check it. | A preview or artifact the builder could use to review the requested change. |
| | Setup or planning | Real project brief, repository state, or setup blocker | One concrete setup decision or a short plan for a bounded next slice | List the required setup outcome or plan contents and how the builder will judge each item against their project. | A working setup step or a project-specific plan the builder could act on. |

Keep the outcome small enough to check within the scheduled session. Avoid tasks whose success depends on waiting for another person, deployment, credentials the builder cannot access, or a broad redesign. If a candidate cannot be checked in-session, narrow it or record which acceptance criterion will remain unverified. Do not invent project details before the builder selects the real task.

## Fictional completed example

### Builder A · 2026-12-14

- **Environment** · Web Builder `abc1234` (fictional), Codex CLI 0.177.3. Existing community garden site at revision `def5678`, with Codex already available and no Web Builder skills installed.
- **Task and check** · Update Saturday hours to `10:00–14:00`. In a local preview, confirm the home page and Visit page both show the new hours and the Sunday hours remain unchanged.
- **Earliest useful output** · A preview of either page showing the new Saturday hours.
- **Usual workflow** · Start the local preview, find both page templates, and tell the agent which hours and pages must stay in sync.
- **Session end** · `14:20`, after the builder checked both pages in the local preview.

| Measure | Result | Observation or evidence |
|---|---|---|
| Setup completion | Complete at `04:10` | Codex opened the installed delivery guide in a fresh session. The builder used the README without assistance. |
| Time to first useful output | `08:40` | The builder could inspect the new Saturday hours in the home-page preview. |
| Repeated explanations | `0` | The full task phase was observed. The builder supplied each requirement once. |
| Wrong assumptions | `1` | The agent assumed the home page and Visit page shared a template. The Visit page preview still showed the old hours. |
| Rework count and active correction time | `1` correction, time `Unmeasured` | The agent revised the initial diff to update the separate Visit page template. The observer recorded the correction but did not time it. |
| Task acceptance | Pass | Both pages showed `10:00–14:00` for Saturday, and both retained their original Sunday hours. |

| Elapsed time | Phase | Event and evidence |
|---|---|---|
| `02:35` | Setup | `python3 scripts/install-skills.py --host codex --project ../garden-site` exited successfully. |
| `04:10` | Setup | In a fresh session, `$web-builder-deliver` opened `.agents/skills/web-builder-deliver/references/delivery.md`. |
| `08:40` | Task | Builder confirmed the home-page preview was useful. |
| `10:15` | Task | The Visit page preview exposed the shared-template assumption. The agent inspected the second template and revised the diff. |
| `14:20` | Task | Builder checked Saturday and Sunday hours in both previews against the acceptance check. |

**Final artifact** · Fictional diff `def5678..fed4321`, touching `index.html` and `visit.html`.
