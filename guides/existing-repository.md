# Review an existing website repository

Use this guide to take over a project, plan a milestone, or handle one issue. Start with the requested outcome. Expand the review when a dependency crosses the boundary of the work.

## 1. Set the scope

- **Takeover or milestone**. Record the intended users and outcome, the repositories and deployment targets in scope, the current milestone or release if there is one, and who can make release decisions. Build a full project map for that scope.
- **Focused issue**. Record the issue, desired behavior, intended branch or revision, and affected journey. Trace the relevant code, decisions, checks, and immediate dependencies. Expand the review when the requested change touches another owner, service, contract, or data boundary.

Use the [project brief template](project-brief.template.json) if the goal or scope needs a durable handoff.
If you are resuming a saved draft, use the [delivery checkpoint](delivery.md#set-up-the-work) to recheck the tracker, revision and verification before picking the next issue.

**Complete when** you can name what the user wants, what you examined, and what you still need to learn. Ask about missing information only when it changes the proposed work or its acceptance criteria.

## 2. Map what exists

1. Read the repository instructions and documentation index. Find the manifests, entry points, build and test commands, configuration keys, and deployment workflows relevant to the scope. Follow the [topic map](topics/README.md) to trace a particular area.
2. Follow the user journey across the interface, server boundary, data, and providers that it actually uses. Record who owns decisions at each boundary. For a takeover, include background work and operations alongside user-facing flows.
3. Identify the revisions separately. A local checkout, a branch, a CI run, and a deployed artifact may refer to different versions. Capture the revision and environment beside each claim they support.
4. Compare the implementation with the issue, decision record, tests, and deployment evidence. Record a disagreement with its sources and the check that would resolve it. Where access is missing, name the inaccessible source and the work that can proceed without it.

**Complete when** the map covers every boundary needed for the requested outcome. Each material claim has a source or a stated evidence gap.

## 3. Reconcile the backlog

1. Search for open and closed issues and milestones that cover the goal. Compare their acceptance criteria, dependencies, and links to work already completed.
2. Give each proposed item a disposition. **Keep** an existing item when it covers the outcome. **Revise** it when scope, acceptance criteria, or dependencies need updating. **Add** an issue when the outcome or remaining work is distinct. Record partial overlap, the canonical issue to work from, and where the residual work belongs.
3. Reconcile checks separately from implementation. A closed issue can have a remaining deployment or provider check. Reuse an existing verification issue when it covers that check. Connect any release-critical check to the outcome it gates.
4. Order the work by prerequisites. For each milestone, name a visible outcome and how to verify it. Use the [backlog template](backlog.template.json) and show which existing tracker items each planned change affects.

**Complete when** every proposed item has a reason, a clear scope, acceptance criteria, and a verification method. The draft identifies unknowns that could change the order. For review and publication, see the [GitHub backlog walkthrough](github-backlog.md).

## 4. Handle a selected issue when requested

Confirm the affected path and intended change against the issue and repository rules. When the request is to implement it, work through the normal entry point for the feature and preserve caller behavior outside scope. Use the project's verification workflow for the affected behavior. Record the revision, environment, commands or manual checks, and results actually obtained. When the request is to review or plan, return the evidence and proposed next action.

**Complete when** another person can identify what changed or is proposed, what the evidence establishes, and any verification still needed.
