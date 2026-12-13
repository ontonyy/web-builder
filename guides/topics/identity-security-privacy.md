# Identity, security, and privacy

Use this guide for accounts, sessions, permissions, sensitive data, storage, and defensive review. Select one flow, identify what it protects, and trace it across browser, server, storage, and providers.

## 1. Map identity and access

1. Name the actors, protected actions, and resources. Record how a provider identity maps to a local account and what makes a session valid.
2. Build an access matrix for each protected operation in scope. Cover anonymous requests, rightful owners, other users or tenants, and roles with narrower or higher privilege. Decide what happens after a role is revoked or a session expires.
3. Identify the component that enforces access at the resource boundary. Use interface visibility to communicate capabilities and enforce the decision on the server. If sensitive actions need fresh proof, define which actions and how that proof binds to the current session.
4. Define outcomes for provider unavailability, rejected credentials, and partial completion. For work spanning remote and local state, record what succeeded and what needs reconciliation.

**Complete when** each protected action has an enforcement point, an expected allowed and denied outcome, and a defined failure path.

## 2. Follow sensitive data through its lifecycle

- For each in-scope category, record why it is collected, where it is stored, who can view or export it, and which outside services receive it. Include logs, derived records, uploads, and backups when they hold the data.
- Assign an owner to retention, deletion, and disclosure rules. Track legal or policy approval as its own evidence. When legacy records or dependencies change the outcome, name the affected records and the expected residual state.
- For uploaded files, define ownership, access policy, size and media limits, temporary access lifetime, and cleanup. Treat container configuration and individual object behavior as distinct verification targets.
- For erasure or provider cleanup, distinguish the point at which the application hides or removes the record from the point at which remote cleanup is complete. Record how retries and failure status work.

**Complete when** every sensitive data category touched by the flow has an owner, access rules, and a documented deletion or retention outcome.

## 3. Verify the boundary

Use synthetic users, records, and files in an authorized environment. Check expected access and expected denial, including role changes and ownership mismatches. Check error responses and logs for unnecessary data. For browser controls, verify them with the actual dependencies in the intended environment when release depends on them.

Record checks with role, revision, environment, result, and evidence. Keep release blockers and accepted exceptions explicit. Carry any missing provider or deployment check into the backlog as a concrete verification task.

**Complete when** the release reviewer can distinguish checked behavior, configuration awaiting evidence, and policy decisions awaiting approval.
