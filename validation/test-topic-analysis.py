#!/usr/bin/env python3
"""Exercise the packaged topic-analysis entry point with fictional evidence."""

import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest


PACK = Path(__file__).resolve().parents[1]


def run(*arguments, check=True):
    return subprocess.run(arguments, check=check, capture_output=True, text=True)


class TopicAnalysisTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = self.root / "fictional-schedule"
        self.repo.mkdir()
        run("git", "-C", str(self.repo), "init", "-q")
        (self.repo / ".gitignore").write_text("/private/\n", encoding="utf-8")
        run("git", "-C", str(self.repo), "add", ".gitignore")
        run(
            "git", "-C", str(self.repo), "-c", "user.name=Fictional Tester",
            "-c", "user.email=fictional@example.invalid", "commit", "-qm", "Start fixture",
        )
        self.tool = PACK / "guides/tools/topic-analysis.py"
        self.fixture = PACK / "guides/examples/topic-evidence.jsonl"
        self.store = self.root / "approved-store"
        self.revision = json.loads(self.cli("target", "--repo", self.repo).stdout)["revision"]

    def cli(self, *arguments, check=True):
        return run(sys.executable, self.tool, *arguments, check=check)

    def capture(self, *, input_path=None, store=None, topic="testing-delivery-operations", check=True):
        return self.cli(
            "capture", "--repo", self.repo, "--revision", self.revision,
            "--topic", topic, "--input", input_path or self.fixture,
            "--store", store or self.store, check=check,
        )

    def test_installed_entry_point_filters_and_preserves_provenance(self):
        for host, directory in (("codex", ".agents"), ("claude", ".claude")):
            with self.subTest(host=host):
                project = self.root / host
                project.mkdir()
                run(sys.executable, PACK / "scripts/install-skills.py", "--host", host, "--project", project)
                installed = project / directory / "skills/web-builder-deliver/references"
                self.tool = installed / "tools/topic-analysis.py"
                self.assertTrue((installed / "topic-analysis.md").is_file())
                snapshot = Path(self.capture().stdout.strip())
                evidence = [
                    json.loads(line)
                    for line in (snapshot / "evidence.jsonl").read_text(encoding="utf-8").splitlines()
                ]
                self.assertEqual(["O1", "O2"], [item["id"] for item in evidence])
                self.assertEqual("release-candidate-2", evidence[1]["source"]["revision"])
                summary = json.loads((snapshot / "summary.json").read_text(encoding="utf-8"))
                self.assertEqual(summary["target"], {"repository": str(self.repo.resolve()), "revision": self.revision})
                self.assertEqual(summary["evidence_count"], 2)
                self.assertEqual(summary["source_count"], 2)
                self.assertEqual(summary["by_status"], {"observed": 1, "reported": 1})
                self.assertEqual(summary["by_environment"], {"CI": 1, "preview": 1})
                self.assertEqual(summary["by_check_result"], {"blocked": 1, "passed": 1})
                report = (snapshot / "report.md").read_text(encoding="utf-8")
                self.assertIn("Fictional preview snapshot · preview · release-candidate-2", report)
                self.assertNotIn("Fictional QA issue #39", report)
                self.assertEqual(stat.S_IMODE(snapshot.stat().st_mode), 0o700)

    def test_same_selection_is_reusable_and_changed_evidence_is_separate(self):
        first = Path(self.capture().stdout.strip())
        intake = self.root / "intake.jsonl"
        lines = self.fixture.read_text(encoding="utf-8").splitlines()
        intake.write_text("\n".join(reversed(lines)) + "\n", encoding="utf-8")
        self.assertEqual(Path(self.capture(input_path=intake).stdout.strip()), first)
        intake.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
        changed = Path(self.capture(input_path=intake).stdout.strip())
        self.assertNotEqual(first, changed)
        self.assertTrue((first / "report.md").is_file())
        self.assertTrue((changed / "report.md").is_file())

    def test_resume_keeps_old_capture_when_target_advances(self):
        original = Path(self.capture().stdout.strip())
        original_report = (original / "report.md").read_bytes()
        run(
            "git", "-C", self.repo, "-c", "user.name=Fictional Tester",
            "-c", "user.email=fictional@example.invalid", "commit",
            "--allow-empty", "-qm", "Advance fixture",
        )

        self.assertEqual(Path(self.capture().stdout.strip()), original)
        updated_revision = json.loads(self.cli("target", "--repo", self.repo).stdout)["revision"]
        self.assertNotEqual(updated_revision, self.revision)
        self.revision = updated_revision
        updated = Path(self.capture().stdout.strip())

        self.assertNotEqual(updated, original)
        self.assertEqual((original / "report.md").read_bytes(), original_report)
        summary = json.loads((updated / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["target"]["revision"], updated_revision)

    def test_empty_selection_and_duplicate_input(self):
        empty = Path(self.capture(topic="design-content").stdout.strip())
        self.assertEqual(json.loads((empty / "summary.json").read_text())["evidence_count"], 0)
        lines = self.fixture.read_text(encoding="utf-8")
        intake = self.root / "duplicate.jsonl"
        intake.write_text(lines + lines, encoding="utf-8")
        result = self.capture(input_path=intake, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate evidence id", result.stderr)
        self.assertEqual(list(self.store.iterdir()), [empty])

    def test_store_in_checkout_must_be_ignored(self):
        unignored = self.repo / "shared"
        result = self.capture(store=unignored, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Git-ignored directory", result.stderr)
        self.assertFalse(unignored.exists())
        ignored = self.repo / "private" / "analysis"
        snapshot = Path(self.capture(store=ignored).stdout.strip())
        self.assertEqual(snapshot.parent, ignored.resolve())
        self.assertEqual(run("git", "-C", self.repo, "status", "--short").stdout, "")


if __name__ == "__main__":
    unittest.main()
