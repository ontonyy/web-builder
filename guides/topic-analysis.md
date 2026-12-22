# Run a topic analysis

Use this workflow for a focused analysis of an existing checkout. The topic skill determines what to examine. The capture tool records the approved findings for that topic and produces a reproducible snapshot.

1. Resolve the checkout and pin its commit. Read the target repository's instructions and documentation router. Open the relevant [topic guide](topics/README.md) and define the question the run should answer.
2. Gather only evidence within the authorized scope. Read source from the pinned commit when making a code claim. For a live or tracker claim, record the actual environment, source reference, and revision or snapshot when known.
3. Write one finding per JSON Lines entry in an approved private location. Keep only the details necessary to support the finding. Leave credentials, sensitive payloads, and copies of raw logs in their source systems.
4. Capture one topic at a time. For a question that spans two repositories, run against each pinned checkout and link the two private snapshot paths in the handoff.

## Capture an approved dataset

Run from the Web Builder checkout. In an installed skill, the tool is under `references/tools/topic-analysis.py` next to the shared guides.

```sh
python3 guides/tools/topic-analysis.py target --repo /path/to/target-checkout
```

Set `analysis_revision` to the commit returned by `target` before saving the evidence.

```sh
python3 guides/tools/topic-analysis.py capture \
  --repo /path/to/target-checkout \
  --revision "$analysis_revision" \
  --topic testing-delivery-operations \
  --input /path/to/private/intake.jsonl \
  --store /path/to/approved/private/analysis
```

The input may include records for multiple topics. Use an ID unique within its topic, a topic from the [topic map](topics/README.md), a self-contained `claim`, and an evidence `status` from the [checkpoint schema](delivery-checkpoint.schema.json). The `source` object contains a `reference`, `environment`, and `revision`. Use `null` for an unavailable source revision. An optional `check_result` uses the checkpoint's check vocabulary and describes the outcome of that particular check. For a blocked or unrun check, describe the reason and what proof is still needed in the claim. See the [fictional input](examples/topic-evidence.jsonl) for examples.

The command returns the private snapshot directory. It contains three files.

| File | Contents |
| --- | --- |
| `evidence.jsonl` | Approved records matching the selected topic, ordered by evidence ID |
| `summary.json` | Target checkout and commit, topic, and counts by evidence status, environment, and check result |
| `report.md` | Readable summary and the selected findings with their source references |

The counts describe evidence records. Distinct sources are counted by the combination of reference, revision, and environment. An empty selection produces a zero-count report. Record an explicit unknown or blocked item when the absence of evidence matters to an analysis decision.

The same target and selected records reproduce the same bundle. New or corrected evidence creates a separate bundle so earlier conclusions remain traceable. Point a private delivery checkpoint's `private_register` at the bundle. Keep the approved storage location and its contents private. Within a Git checkout, the tool accepts only a Git-ignored store.

The tool reads Git metadata and transforms the supplied intake. The topic skill and its operator remain responsible for gathering evidence and deciding what the findings support.

## Check the workflow with fictional data

Run `python3 validation/test-topic-analysis.py` from the pack checkout. The test installs the skills in disposable projects and exercises the packaged command with a fictional repository and input.

## Resume a capture

Run `target` again for each repository and compare its revision with the saved snapshot. Check `git status --short` in each worktree for local edits and untracked evidence. If a revision advanced, identify which claims depend on the changed source and verify them before capturing against the new revision. Preserve earlier observations at their original source revision. An explicit historical revision remains available for replay.
