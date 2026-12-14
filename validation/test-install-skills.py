from contextlib import redirect_stdout
import errno
from io import StringIO
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest
from unittest import mock


PACK = Path(__file__).resolve().parents[1]
install_pack = runpy.run_path(str(PACK / "scripts/install-skills.py"))["install"]


class InstallerPreflightTest(unittest.TestCase):
    def test_protected_second_host_leaves_both_hosts_without_new_bundles(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            protected = project / ".claude/skills"
            protected.mkdir(parents=True)
            make_temp_directory = tempfile.TemporaryDirectory

            def create_temp_directory(*, prefix, dir):
                if dir == protected:
                    raise PermissionError(errno.EACCES, "Permission denied", protected)
                return make_temp_directory(prefix=prefix, dir=dir)

            with mock.patch.object(tempfile, "TemporaryDirectory", create_temp_directory):
                with self.assertRaises((PermissionError, ValueError)) as caught:
                    install_pack(project, ("codex", "claude"), PACK)

            self.assertIn(str(protected), str(caught.exception))
            self.assertIn("Permission denied", str(caught.exception))
            self.assertFalse((project / ".agents/skills").exists())
            self.assertEqual(list(protected.iterdir()), [])


class InstallerConflictTest(unittest.TestCase):
    def test_conflict_lists_differing_paths_and_preserves_installed_files(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            with redirect_stdout(StringIO()):
                install_pack(project, ("claude",), PACK)

            bundle = project / ".claude/skills/web-builder-deliver"
            modified = bundle / "SKILL.md"
            missing = bundle / "references/delivery.md"
            unexpected = bundle / "local-notes.md"
            modified.write_text("Locally edited skill\n", encoding="utf-8")
            missing.unlink()
            unexpected.write_text("Local notes\n", encoding="utf-8")

            with self.assertRaises(ValueError) as caught:
                install_pack(project, ("codex", "claude"), PACK)

            message = str(caught.exception)
            self.assertIn(str(bundle), message)
            self.assertIn("Modified file SKILL.md", message)
            self.assertIn("Missing file references/delivery.md", message)
            self.assertIn("Unexpected file local-notes.md", message)
            self.assertIn(f"Move the existing bundle outside {bundle.parent}", message)
            self.assertEqual(modified.read_text(encoding="utf-8"), "Locally edited skill\n")
            self.assertFalse(missing.exists())
            self.assertEqual(unexpected.read_text(encoding="utf-8"), "Local notes\n")
            self.assertFalse((project / ".agents/skills").exists())


class InstallerRetryTest(unittest.TestCase):
    def test_retry_after_staged_copy_failure_preserves_completed_bundles(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            with redirect_stdout(StringIO()):
                install_pack(project, ("claude",), PACK)

            existing_file = project / ".claude/skills/web-builder-deliver/SKILL.md"
            original_bytes = existing_file.read_bytes()
            codex_root = project / ".agents/skills"
            completed = codex_root / "web-builder-deliver"
            failed = codex_root / "web-builder-project-planning"
            copytree = shutil.copytree

            def copy_with_failure(source, target, *args, **kwargs):
                target = Path(target)
                if Path(source) == PACK / "guides" and target.parent.name == failed.name:
                    target.mkdir()
                    (target / "partial.md").write_bytes(b"incomplete copy\n")
                    raise OSError(errno.ENOSPC, "Injected staging failure")
                return copytree(source, target, *args, **kwargs)

            hosts = ("codex", "claude")
            with mock.patch.object(shutil, "copytree", copy_with_failure), redirect_stdout(StringIO()):
                with self.assertRaisesRegex(OSError, "Injected staging failure"):
                    install_pack(project, hosts, PACK)

            self.assertEqual(list(codex_root.iterdir()), [completed])
            installed_guide = completed / "references/delivery.md"
            guide_bytes = (PACK / "guides/delivery.md").read_bytes()
            self.assertEqual(installed_guide.read_bytes(), guide_bytes)
            self.assertEqual(existing_file.read_bytes(), original_bytes)

            with redirect_stdout(StringIO()) as retry:
                install_pack(project, hosts, PACK)
            retry_lines = retry.getvalue().splitlines()
            for bundle in (completed, existing_file.parent):
                self.assertIn(f"Already installed {bundle.relative_to(project)}", retry_lines)
            self.assertEqual(installed_guide.read_bytes(), guide_bytes)
            self.assertEqual(existing_file.read_bytes(), original_bytes)

            # A second retry validates every bundle against the source pack.
            with redirect_stdout(StringIO()) as reinstall:
                install_pack(project, hosts, PACK)
            expected = {
                f"Already installed {Path(host_root) / 'skills' / source.parent.name}"
                for host_root in (".agents", ".claude")
                for source in (PACK / "skills").glob("*/SKILL.md")
            }
            self.assertCountEqual(reinstall.getvalue().splitlines(), expected)


if __name__ == "__main__":
    unittest.main()
