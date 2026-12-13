#!/usr/bin/env python3
"""Save approved topic evidence as a private, revision-scoped analysis snapshot."""

import argparse
from collections import Counter
import errno
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import subprocess
import tempfile


def git(repo, *arguments):
    return subprocess.run(
        ["git", "-C", str(repo), *arguments],
        check=True, capture_output=True, text=True,
    ).stdout.strip()


def inspect_target(repo, revision):
    root = Path(git(repo, "rev-parse", "--show-toplevel")).resolve()
    commit = git(root, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}")
    return {"repository": str(root), "revision": commit}


def nonempty_string(value):
    return isinstance(value, str) and bool(value.strip())


def validate_record(record, topics, statuses, results):
    required = {"id", "topic", "claim", "status", "source"}
    if not isinstance(record, dict) or not required <= record.keys() <= required | {"check_result"}:
        raise ValueError("expected id, topic, claim, status and source, with optional check_result")
    if not all(nonempty_string(record[key]) for key in ("id", "claim")):
        raise ValueError("id and claim must be nonempty strings")
    if record["topic"] not in topics or record["status"] not in statuses:
        raise ValueError("unknown topic or evidence status")
    if "check_result" in record and record["check_result"] not in results:
        raise ValueError("unknown check_result")
    source = record["source"]
    if not isinstance(source, dict) or source.keys() != {"reference", "revision", "environment"}:
        raise ValueError("source must contain reference, revision and environment")
    if not all(nonempty_string(source[key]) for key in ("reference", "environment")):
        raise ValueError("source reference and environment must be nonempty strings")
    if source["revision"] is not None and not nonempty_string(source["revision"]):
        raise ValueError("source revision must be a nonempty string or null")


def select_evidence(stream, topic, schema):
    topics = schema["properties"]["topics"]["propertyNames"]["enum"]
    statuses = schema["$defs"]["evidence"]["properties"]["status"]["enum"]
    results = schema["$defs"]["check"]["properties"]["result"]["enum"]
    selected = {}
    for number, line in enumerate(stream, start=1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
            validate_record(record, topics, statuses, results)
            if record["topic"] == topic:
                if record["id"] in selected:
                    raise ValueError("duplicate evidence id in selected topic")
                selected[record["id"]] = record
        except ValueError as error:
            raise ValueError(f"Evidence line {number}: {error}") from None
    return [selected[key] for key in sorted(selected)]


def counts(values):
    return dict(sorted(Counter(values).items()))


def summarize(target, topic, evidence):
    return {
        "schema_version": "1.0",
        "target": target,
        "topic": topic,
        "evidence_count": len(evidence),
        "source_count": len({
            (item["source"]["reference"], item["source"]["revision"], item["source"]["environment"])
            for item in evidence
        }),
        "by_status": counts(item["status"] for item in evidence),
        "by_environment": counts(item["source"]["environment"] for item in evidence),
        "by_check_result": counts(item["check_result"] for item in evidence if "check_result" in item),
    }


def markdown(value):
    display = escape(" ".join(value.split()), quote=False)
    specials = "\\`*_[]()|~"
    return "".join("\\" + char if char in specials else char for char in display)


def render_report(summary, evidence):
    target = summary["target"]
    lines = [
        f"# {markdown(summary['topic'].replace('-', ' ').title())}",
        "",
        f"- Repository — {markdown(target['repository'])}",
        f"- Revision — {target['revision']}",
        f"- Selected evidence — {summary['evidence_count']}",
        f"- Distinct sources — {summary['source_count']}",
        "",
        "## Counts",
    ]
    for key, label in (
        ("by_status", "Evidence status"),
        ("by_environment", "Environment"),
        ("by_check_result", "Check result"),
    ):
        breakdown = ", ".join(f"{markdown(name)} ({count})" for name, count in summary[key].items())
        lines.append(f"- {label} — {breakdown or 'None recorded'}")
    lines.extend(["", "## Evidence"])
    if not evidence:
        lines.append("No entries matched this topic.")
    for item in evidence:
        source = item["source"]
        label = f"{item['status']} / {item['check_result']}" if "check_result" in item else item["status"]
        revision = source["revision"] or "revision unavailable"
        lines.extend([
            "",
            f"- **{markdown(item['id'])}** ({label}) — {markdown(item['claim'])}",
            f"  Source — {markdown(source['reference'])} · {markdown(source['environment'])} · {markdown(revision)}",
        ])
    return "\n".join(lines) + "\n"


def require_private_store(store):
    store = store.expanduser().resolve()
    parent = next(directory for directory in (store, *store.parents) if directory.exists())
    try:
        git(parent, "rev-parse", "--show-toplevel")
    except subprocess.CalledProcessError:
        pass
    else:
        try:
            git(parent, "check-ignore", "--no-index", "--", f"{store}/")
        except subprocess.CalledProcessError:
            raise ValueError("Choose a store outside the Git checkout or in a Git-ignored directory.") from None
        if git(parent, "ls-files", "--", f"{store}/"):
            raise ValueError("The chosen store contains tracked files.")
    store.mkdir(mode=0o700, parents=True, exist_ok=True)
    return store


def save_snapshot(store, summary, evidence):
    files = {
        "evidence.jsonl": "".join(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n" for item in evidence),
        "summary.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        "report.md": render_report(summary, evidence),
    }
    digest = sha256(json.dumps(files, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    target = summary["target"]
    repo_name = re.sub(r"[^a-zA-Z0-9._-]", "-", Path(target["repository"]).name)[:48]
    output = store / f"{repo_name}-{target['revision'][:12]}-{summary['topic']}-{digest[:20]}"
    with tempfile.TemporaryDirectory(prefix=".analysis-", dir=store) as temp:
        staged = Path(temp) / "snapshot"
        staged.mkdir(mode=0o700)
        for name, content in files.items():
            path = staged / name
            path.write_text(content, encoding="utf-8")
            path.chmod(0o600)
        if not output.exists() and not output.is_symlink():
            try:
                staged.rename(output)
                return output
            except OSError as error:
                if error.errno not in (errno.EEXIST, errno.ENOTEMPTY):
                    raise
    if output.is_symlink() or any(
        not (output / name).is_file()
        or (output / name).is_symlink()
        or (output / name).read_bytes() != content.encode("utf-8")
        for name, content in files.items()
    ):
        raise ValueError(f"Existing snapshot differs: {output}")
    return output


def main():
    guide_root = Path(__file__).resolve().parents[1]
    schema = json.loads((guide_root / "delivery-checkpoint.schema.json").read_text(encoding="utf-8"))
    topics = schema["properties"]["topics"]["propertyNames"]["enum"]
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    target = commands.add_parser("target", help="Resolve a repository and exact commit without reading its files")
    capture = commands.add_parser("capture", help="Store approved evidence for one topic")
    for command in (target, capture):
        command.add_argument("--repo", type=Path, required=True)
    target.add_argument("--revision", default="HEAD")
    capture.add_argument("--revision", required=True, help="Pin the commit used for the analysis")
    capture.add_argument("--topic", required=True, choices=topics)
    capture.add_argument("--input", type=Path, required=True, help="Approved evidence in JSON Lines format")
    capture.add_argument("--store", type=Path, required=True, help="Private snapshot directory")
    args = parser.parse_args()
    try:
        location = inspect_target(args.repo.expanduser(), args.revision)
        if args.command == "target":
            print(json.dumps(location, indent=2))
        else:
            with args.input.expanduser().open(encoding="utf-8") as stream:
                evidence = select_evidence(stream, args.topic, schema)
            summary = summarize(location, args.topic, evidence)
            print(save_snapshot(require_private_store(args.store), summary, evidence))
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Git could not resolve the target: {error.stderr.strip()}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
