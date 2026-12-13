# Integrations and AI

Use this guide when a website calls an external service, receives provider events, runs background work, or uses a model. Start with the one user or operator outcome that the integration must support.

## 1. Draw the boundary

List each call between the browser, application, worker, and provider. For each call, identify:

- **Purpose and authority** — who initiates it, who may perform it, and which system decides the resulting business state.
- **Data** — fields sent, fields retained, and what records the provider can access. Identify credentials by purpose and environment. Keep credential values and real personal data out of planning artifacts.
- **Contract and operating limits** — input and response shape, timeout, relevant quotas, and provider capabilities required in each environment.
- **Failure** — what the user sees, whether the action might have succeeded, and how the application can check or recover.

Compare implementing the capability locally, using a provider, and deferring it where those are real options. Consider maintenance, data exposure, pricing assumptions, and an exit path. Use the existing application's provider boundary when it satisfies the contract.

**Done when** every external interaction has an owner, an environment, a data boundary, and a failure outcome.

## 2. Choose when the work completes

Use a synchronous call when the current decision requires the response and a bounded wait is acceptable. For example, an address suggestion can offer manual entry when the provider is unavailable. Persist only the result the user confirms.

Use durable background work when the application can accept a request before the external action finishes. Record the intent alongside the state change in the same transaction, or use an equivalent mechanism that prevents either from being committed alone. Track pending, completed and failed delivery as distinct outcomes. Define what happens when two workers claim the same job, a worker stops after sending but before recording completion, or the provider exceeds the retry window.

Set attempt limits and backoff. Choose an idempotency key for retriable actions where the downstream system supports it. If the result is uncertain, reconcile against provider state before repeating an action that can charge, notify, or otherwise affect a user. For managed runtimes, verify that the worker can actually run between requests and recover on restart.

**Done when** the user-facing result and each recovery decision are defined for timeout, duplicate delivery, interrupted work, and permanent failure.

## 3. Apply the relevant provider branch

| Branch | Decisions and acceptance checks |
| --- | --- |
| **Email and notifications** | Define which preference controls which events. Account for invitations, receipts, reminders and marketing separately when relevant. Determine what provider acceptance means and how delayed, failed or duplicate delivery appears. |
| **Webhooks** | Verify authenticity according to the provider contract at the receiver. Store accepted event identity before processing, deduplicate repeats, and apply only valid state transitions. Treat out-of-order events and events with no local match as explicit cases. |
| **Payments** | Track checkout, authoritative payment confirmation, fulfillment and reconciliation separately. A browser returning to a success page may only establish that the redirect worked. Check repeated, delayed, cancelled and unmatched events where the provider supports them. |
| **Identity, files, messaging or other services** | Define the provider’s authority, constraints and fallback for each feature. Include callback or access permissions and the data lifecycle. Use [Identity, security and privacy](identity-security-privacy.md) when a provider receives sensitive data or controls access. |

**Done when** each chosen branch supplies at least one success criterion and a check for the failure with the greatest user impact.

## 4. Apply the AI branch when a model is involved

For **product AI**, define the user-facing decision, eligibility and feature exposure. Specify allowed input fields, provider data handling, output shape, and how the application checks an output before displaying or acting on it. If the model calls tools, state which data and actions each tool can access. Enforce those permissions in the application and route consequential actions through the product's required approval step. Give the user a fallback when a model result is unavailable or invalid.

For **engineering AI**, define its own purpose, permissions, change review and budget. Keep operational automation and product evaluation separate. Set usage ceilings, decide what happens at a ceiling, and specify who can review or disable the workflow.

Use a small evaluation set with synthetic or approved inputs. Describe expected behavior for a normal request, missing context, an invalid output, and a proposed action beyond the tool's scope. Record the model and configuration when comparing results. Verify live provider behavior separately when it matters.

**Done when** model inputs, permissions, output checks, fallback, evaluation cases, and spending limits are defined for each AI use.

## 5. Verify the provider and hand off

Run the contract checks authorized for the project. Mocked responses can verify application decisions, while a provider sandbox can verify specific protocol and configuration details. A deployed check confirms that the intended revision and environment can complete the relevant interaction. Record the environment, configuration mode, revision, scenario, result and evidence for each check. Use synthetic data for provider checks when possible. Keep unresolved scenarios in the [draft backlog](../backlog.template.json) with the specific evidence needed and any release dependency.

**Done when** each launch-critical interaction has a dated result from the intended environment or a visible unresolved check with an owner.
