# Testing, delivery and operations

Use this guide when a change needs verification, a project is preparing to release, or an operator needs to understand, monitor or recover a running website.

## 1. Turn acceptance criteria into observable checks

For each important behavior, record the actor, starting state, action and expected result. Identify the cheapest check that proves the claim and any real boundary that the check leaves open. Start with the journeys, failures or data changes that would affect a release.

| Check | What its result can establish |
| --- | --- |
| Formatting, lint or type check | The revision meets the configured static rules. |
| Unit or component | The behavior of the unit under the supplied inputs, dependencies and rendering assumptions. |
| Integration | The interaction between the components and services the check actually uses. |
| Browser with fixtures | The user path and UI behavior against controlled responses. |
| Deployed browser or provider check | The named scenario worked on the checked revision, in the recorded environment and configuration. |
| Field measurement or operational drill | The measured behavior within the observed period, dataset, load and drill scope. |

Derive actual verification commands from the target repository. Where permission or access limits apply, record which checks remain open and why.

**Done when** each acceptance criterion names its evidence level, success outcome and relevant uncovered boundary.

## 2. Verify what ran

For an automated check, record the revision, workflow or command, and result. For a live check, also record the environment, deployment identifier and configuration mode. Use a short dated link or note instead of copying raw logs or personal data.

Read the jobs or steps behind a green workflow when trigger filters, draft mode, cache behavior or fixture credentials can change its scope. Use a vocabulary that preserves the difference between observed and reported evidence, unknown state, an unrun check, and a check blocked by an unmet prerequisite. File a verification issue for each launch-relevant gap when existing work does not already cover it. Tie the issue to the originating change and specify who can perform the check.

**Done when** every claimed result traces to a run or observation, and each required open check has a next action and an owner or an explicit ownership gap.

## 3. Define promotion and rollback

Describe the delivery path from commit to running service:

1. Record the required checks and which ones block promotion. Account for the exact revision and any environment prerequisites.
2. Identify what is built and promoted, its immutable identifier when available, and which identity can build, deploy, migrate and operate it.
3. For a data change, define rollout order, required schema state, compatible app versions and whether recovery needs a data procedure.
4. Specify readiness and a small functional check against the intended deployment. Check the serving revision when a healthy previous release could answer the same URL.
5. Define rollback signals, who can act, what artifacts and state can be restored, and how to prove traffic and functionality recovered.

An example release gate is an expected revision, a completed schema prerequisite, and one real write-and-read scenario, with a record of what to do when any of those checks fails.

**Done when** a reviewer can name what is being released, prove the blocking checks apply to it, and explain how to recover from a failed rollout.

## 4. Define what an operator needs during an incident

Pick symptoms that map to user outcomes, such as a contact form that accepts messages without forwarding them. For each symptom, choose a signal, threshold or query, responsible person, and first action. Include application, background job, and provider signals for affected journeys. Preserve only the correlation fields needed to connect requests and events. Keep private request data and credential values out of the evidence.

Verify the signal where the operator will use it. If alert delivery is itself important, check for failed delivery and choose a fallback channel when practical. Record the failure and response path in an operator note or runbook.

**Done when** an operator can find the affected revision and request, tell which boundary failed, and act on the alert.

## 5. Exercise the recovery that the system needs

List every stateful part of the service and its recovery method. Separate a code or traffic rollback from restoring stored data. For backups, verify that an artifact was created, can be read, and can restore representative data to a suitable destination. Record what the drill includes, which parts are excluded, observed downtime or duration, and expected data loss. Confirm objectives for recovery time and tolerated data loss with the project when they matter.

A database restore can recover tables while leaving uploaded files, identity accounts, permissions, and provider state to separate procedures. Test the checks needed to call the overall system usable. For a static site, deploying a previous artifact and verifying the key pages may cover the whole recovery need.

**Done when** each stateful dependency has a recovery owner and either evidence from a bounded drill or a gap recorded in the [draft backlog](../backlog.template.json).
