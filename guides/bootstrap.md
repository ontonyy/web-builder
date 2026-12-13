# Bootstrap a website

Use this guide when the project starts with an idea, brief, or empty repository. Return a project brief and a reviewable backlog for the first usable release.

## 1. Understand the outcome

Read the request and supplied material. Capture who uses the site, what each group needs to do, what would make the release worthwhile, and any fixed constraints. Include the intended publishing and support owners when they are known.

Ask for decisions that change the plan. For example, ask whether visitors need to send an enquiry through the site or whether a link to an existing contact channel meets the goal. Note reversible assumptions and proceed with the sections they leave unaffected.

**Done when** the brief names the audience, outcomes, first release boundary, constraints, and questions that still affect scope.

## 2. Check which topics apply

Open the [topic map](topics/README.md). Mark each topic as applicable, deferred, inapplicable, or unknown. Record the reason when a topic falls outside the first release or needs a decision. Load the individual guide for each applicable topic.

For example, a small information site could need responsive navigation, content ownership, discoverability, and a deployment check. Accounts and payments may be inapplicable. If it later takes bookings, revisit availability, personal data, notifications, and provider verification.

**Done when** all seven topics have a disposition and each unknown has a next step or a decision owner.

## 3. Choose a proportionate starting architecture

Compare the approaches that meet the confirmed needs. A static site can serve stable content. A CMS can suit frequent edits by people who work outside the codebase. An application can support accounts, workflows, and shared state. Check the editing workflow, hosting and maintenance burden, integrations, and requirements that would make migration costly. Recommend one approach with its conditions and document unresolved constraints.

**Done when** the team can explain which requirements drive the starting architecture and what would trigger reconsideration.

## 4. Draft milestones and issues

Use [Project planning](topics/project-planning.md) to turn the first usable outcomes into milestones. Group related work that shares an owner, outcome and acceptance check. Add a separate issue when work can proceed independently, crosses an ownership boundary, or has its own release check. Use topics to classify the issues you need. Include verification of the deployed experience where release acceptance depends on external systems or configuration. Keep speculative or later requests visible as proposals or deferred work.

Record the result with the [project brief template](project-brief.template.json) and [backlog template](backlog.template.json). Summarize the first slice, the decisions the user still needs to make, and the issues that can begin independently. For tracker use, follow the [GitHub backlog walkthrough](github-backlog.md), including its review step.

**Done when** each milestone has an observable outcome, every issue has checkable acceptance criteria, planned verification, and any prerequisites, and the user can review the first release as one coherent batch.
