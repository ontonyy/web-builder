# Architecture, backend, and data

Use this guide for stack choices, API changes, domain behavior, persistence, search, or migrations. Start with one user outcome and trace the data and control flow that delivers it.

## 1. Choose or map the architecture

For an existing system, inspect the manifests, entry points, runtime configuration, and dependency graph. Trace a representative request from its client through the deciding logic to persistence or a provider. Record which boundaries tooling enforces and which rely on conventions or review.

For a new system, compare the simplest workable shape with the next option that solves a specific constraint. A static site may need neither a database nor its own server. A larger application may benefit from one deployable application with distinct modules. Splitting services makes sense when a concrete constraint, such as ownership or deployment independence, justifies the added network and operations work.

**Complete when** the decision names the constraint, alternatives, tradeoffs, which choice was made, and what would justify revisiting it.

## 2. Define behavior and contracts

- Map the actor, resource, state transitions, and side effects. Name the owner of the rules, the data, and each public interface.
- For an API, record the request and response shape, stable error signals, access requirements, and differences between proposed and released operations. Find consumers before changing a promised interface. For generated clients, record the producer version and how to reproduce generation.
- Decide which invariants belong in application logic and which must hold at storage even when the application is bypassed. For writes that may be repeated, define request identity and the result of a replay, a conflicting replay, and a retry while the original is unfinished.
- For search or historical records, state the meaning of absent, filtered, hidden, and stale data. For aggregates, make the tolerated delay or approximation visible. Decide whether history references current data or retains a snapshot, including how updates and erasure affect it.

**Complete when** the typical, rejected, and uncertain outcomes are explicit, and consumers can tell which contracts may change.

## 3. Plan a data change

1. Identify the schema owner, the existing migration order, the application versions that must coexist, and the workloads affected. For a fresh install and an upgrade from real data, follow the corresponding path explicitly.
2. Define handling for old records and unsupported values. Use an additive change before a removal when mixed versions require it. Specify the condition for stopping if the migration encounters unexpected data.
3. Plan rollout and recovery together. Define what can roll back, what must roll forward, and who decides. Give destructive or irreversible steps their own decision and verification criteria.
4. Use code and container checks for the stated rules. Collect separate evidence for hosted permissions, production-like data, repeat attempts, and query behavior where these matter to release.

**Complete when** the change has an owner, a known order, a compatibility path, and a verification plan covering representative old and new states.
