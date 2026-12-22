# Deliver, capture and resume website work

Start from the user's intended outcome. Use the [project workflows](README.md) to plan a new project or reconcile an existing backlog. Use the [topic map](topics/README.md) to trace a scoped issue through the boundaries it actually crosses.

## Set up the work

- On a new project, record intended users, constraints and the first visible outcome. Draft the milestone and issues in dependency order. Keep the existing brief and backlog formats as the working plans.
- On a takeover or resume, identify the requested repository, branch or snapshot, and current issue or milestone. Compare saved work with the current tracker, source and checks. A closed issue or merged change and a required check each have their own status. Preserve completed work in the history and assign remaining proof to the appropriate backlog item.
- For a scoped issue, follow one user, operator or developer journey across its actual dependencies. Read applicable decisions and select only the topic guides needed. For a full capture, record all seven topics, including a reason for anything that is outside the chosen repository or remains unknown.

## Record proof and decisions

For each material fact, record its source, revision or snapshot, environment and evidence status. Use the source project's labels when it defines them. Keep one fact per evidence entry so an agent can distinguish a code fact, a plan and a running-system result. Where project documentation quotes a result from another environment, preserve the original scope and whether it was observed or reported.

Record a check's result separately from its evidence status. Record a skipped applicable check as `not-run`, an unmet prerequisite as `blocked`, and an inapplicable check as `not-applicable` with a reason. Keep the project's canonical decision or issue as the owner of the record and link to it from the checkpoint. Refresh the next action and blockers at each handoff.

## Keep the evidence usable

- Use the [checkpoint schema](delivery-checkpoint.schema.json) for the slice or capture summary. Use JSON Lines for collections of independently referenced facts and source entries when loading the full collection would add noise. Use JSON for the checkpoint and its dataset references.
- For a topic run whose approved evidence needs a report and reproducible counts, follow [topic analysis](topic-analysis.md) and link the private snapshot from the checkpoint.
- Keep project-identifying records in the project's approved private store. For local work in this pack's checkout, `.web-builder/private/` is Git-ignored and can hold a checkpoint with pointers to an approved private register. Use the register for the durable source copies. Treat access to source records and export of derived guidance as separate decisions.
- Save a transferable pattern with its applicability, procedure and evidence to check. Leave out project identifiers, original links and distinctive values. Link to the [pattern collection](delivery-patterns.json) and use the [fictional checkpoint](examples/delivery-checkpoint.json) to review the format.

The handoff is ready when the next session can identify the intended revision, current scope, supporting evidence, unresolved checks and the next action. For instructions or tooling, verify the entry point works in a clean environment and that its local links resolve.

## Trace an acceptance check

For behavior that crosses layers, start from the user action and write down the normal entry point, caller identity, state changes, persisted data, and observable result. Open the implementation and tests at the pinned revision. For workflows that span repositories, capture each revision and dirty state independently. Check untracked files before concluding a prior test or artifact is absent.

Use one rendered or request-level check for the complete scoped outcome. Put fixtures at provider boundaries and record which boundary each check substitutes. Use a focused adapter check where provider response shape or failure handling determines the user-visible result. A test definition, local result and hosted result support different claims. Record the command, environment and outcome of each check that ran, and state what observation remains for checks that are unrun or blocked.
