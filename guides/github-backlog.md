# Plan and publish a GitHub backlog

Use this when the user wants a plan for a repository that uses GitHub Issues and Milestones. The [backlog template](backlog.template.json) captures the plan before any tracker changes.

## 1. Read the target

1. Confirm the repository owner and name. If the project spans repositories, record the target for each issue and link dependencies across those repositories.
2. Read open and relevant closed issues, existing milestones, labels, and issue templates. Search by user outcome and affected area as well as by proposed title.
3. For each matching issue, compare acceptance criteria and current evidence. Choose **keep** for an existing item that covers the work, **revise** for a specific edit, and **add** for a distinct outcome. Keep an unresolved environment check visible even when the implementation issue is closed.
4. Record any read or permission gap. With partial visibility, draft the changes and flag the duplicate or milestone check that the user or a later session must verify.

The review is ready when the target is identifiable and each item has an action, a reason, and a link if it reuses an existing tracker item.

## 2. Show the proposed batch

- A milestone names an outcome, its exit criteria, and any dependencies. Reuse an existing milestone when it already represents the same outcome. If its exit criteria need a change, show that change in the draft.
- An issue states the user or operational outcome, scope, dependencies, acceptance criteria, and the verification method and environment. Use the repository's existing label vocabulary. Suggest new labels separately when they would aid triage.
- Use local IDs to connect items in the draft. Include existing issue numbers for context. List open decisions and any changes whose eligibility depends on them.
- Show a short summary of proposed additions and edits, plus references to items kept as they are. Ask the user to request publication when they want the batch applied.

The draft is ready when someone can review each proposed write without opening a new issue. A milestone's open and closed issue counts can help track progress. Its exit criteria and verification evidence determine readiness. [About milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones)

## 3. Publish the requested subset

1. Recheck the target and proposed additions against current tracker state. If an equivalent item appeared or a proposed edit changed since review, surface the difference before applying that item.
2. Resolve or create milestones before creating issues that use them. GitHub supports milestones in the repository's Issues area and can associate issues with an existing milestone. [Create milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/creating-and-editing-milestones-for-issues-and-pull-requests) · [Associate issues](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/associating-milestones-with-issues-and-pull-requests)
3. Use a configured GitHub tool or the UI to create and revise only the requested items. Resolve local draft IDs to real issue links as they become available. Add dependency links after both issues exist. Preserve existing issue text outside the approved edits. [Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue)
4. Read back the saved items and check title, milestone, dependencies and the intended change. Return the links and list items still pending. If a batch partially succeeds, retain the successful IDs and resume from the missing items after rechecking the tracker.

When write access is unavailable, the reviewed batch remains usable as copy-ready issue and milestone text.
