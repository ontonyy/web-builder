# Practice with the workflows

These fictional drafts use the [working formats](../working-formats.schema.json). They have no publication target.

## Bootstrap

**Prompt:** “We need a simple visitor site. People should find opening hours, directions and a way to contact us on a phone. We have no repository yet.”

Follow [Bootstrap a website](../bootstrap.md). Expect a short brief, a proportionate decision about hosting and content, and a milestone for the public visit journey. Identity and payments can be marked inapplicable. Contact works through a link in this example. A request to collect or store enquiries would require a separate decision and review.

Review the [example brief](bootstrap-brief.json) and [backlog](bootstrap.json). The content issue goes first, and the preview and release evidence follow the outcome it supports.

## Existing repository

**Prompt:** “Prepare the public room schedule for release. Date filtering is already implemented, but the backlog still has a staging check.”

Assume issue #12 is closed with a fixture result, #39 is open for staging QA, and milestone 2 owns the release outcome. Follow [Review an existing repository](../existing-repository.md). Expect the draft to reuse both existing issues, record what the fixture result proves, and leave the outstanding real API check visible.

Review the [example brief](existing-brief.json) and [backlog](existing-repository.json). It keeps the implementation issue, proposes a scoped edit to the QA issue, and adds a distinct accessibility check. The staging and accessibility checks are still marked as unrun.

## Focused follow-up

**Prompt:** “Review the failed-fetch status for keyboard and screen-reader users.”

Start with the accessibility issue and [Design and content](../topics/design-content.md). Trace the status announcement, focus behavior, and retry action. Report source, environment and verification status. The output should stay within the affected interaction and its existing issue.

## Capture topic evidence

Use the [fictional topic evidence](topic-evidence.jsonl) with the [topic analysis workflow](../topic-analysis.md). Selecting `testing-delivery-operations` yields two findings, one passing CI check and one blocked preview check. The tracker entry stays in its own topic.

## Resume from a checkpoint

**Prompt:** “The implementation was merged after we drafted the backlog. Resume the release work and tell me what still needs verification.”

Use the [fictional delivery checkpoint](delivery-checkpoint.json). The tracker and CI records support different facts. Keep the merged change in scope history, leave the failed release check open, and carry the unknown preview state forward.

## Verify a saved-items journey

**Prompt:** “Save a listing from Browse, find it on Saved, remove it, and verify the empty state.”

Exercise both pages through their normal navigation. Supply a listing and an authenticated session at the test boundaries. Check the listing by name on Saved, then remove it through the page and wait for the empty state. If the test replaces the saved-items API responses, add a focused adapter check to show that save and remove each return the updated set for the signed-in user. Record the rendered and adapter checks separately and leave any unrun live-provider check visible.
