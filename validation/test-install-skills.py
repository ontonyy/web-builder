from contextlib import redirect_stderr, redirect_stdout
import errno
from io import StringIO
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


PACK = Path(__file__).resolve().parents[1]
INSTALLER = PACK / "scripts/install-skills.py"
installer = runpy.run_path(str(INSTALLER))
install_pack = installer["install"]


def run_both_hosts(project):
    args = [str(INSTALLER), "--host", "both", "--project", str(project)]
    with mock.patch.object(sys, "argv", args), redirect_stdout(StringIO()) as stdout:
        with redirect_stderr(StringIO()) as stderr:
            status = installer["main"]()
    return status, stdout.getvalue(), stderr.getvalue()


class InstallerCliTest(unittest.TestCase):
    def test_selected_hosts_install_and_reinstall_in_paths_with_spaces(self):
        sources = list((PACK / "skills").glob("*/SKILL.md"))
        guides = PACK / "guides"
        references = {
            Path("references") / path.relative_to(guides): path.read_bytes()
            for path in guides.rglob("*")
            if path.is_file()
        }
        targets = {
            "codex": (".agents",),
            "claude": (".claude",),
            "both": (".agents", ".claude"),
        }

        with tempfile.TemporaryDirectory() as temp:
            for host, roots in targets.items():
                with self.subTest(host=host):
                    project = Path(temp) / f"{host} site"
                    project.mkdir()
                    bundles = {
                        Path(root) / "skills" / source.parent.name: source
                        for root in roots
                        for source in sources
                    }
                    expected_files = {}
                    for bundle, source in bundles.items():
                        expected_files[bundle / "SKILL.md"] = source.read_bytes()
                        for relative, data in references.items():
                            expected_files[bundle / relative] = data

                    command = [
                        sys.executable, str(INSTALLER), "--host", host, "--project", str(project)
                    ]
                    for action in ("Installed", "Already installed"):
                        with self.subTest(action=action):
                            result = subprocess.run(command, capture_output=True, text=True)
                            self.assertEqual(result.returncode, 0, result.stderr)
                            self.assertEqual(result.stderr, "")
                            self.assertCountEqual(
                                result.stdout.splitlines(), [f"{action} {bundle}" for bundle in bundles]
                            )
                            self.assertCountEqual([path.name for path in project.iterdir()], roots)
                            installed_files = {
                                path.relative_to(project) for path in project.rglob("*") if path.is_file()
                            }
                            self.assertEqual(installed_files, set(expected_files))
                            for path, data in expected_files.items():
                                self.assertEqual((project / path).read_bytes(), data, str(path))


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
                status, output, error = run_both_hosts(project)

            self.assertEqual(status, 1, error)
            self.assertEqual(output, "")
            self.assertIn(str(protected), error)
            self.assertIn("Permission denied", error)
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

            status, output, message = run_both_hosts(project)

            self.assertEqual(status, 1, message)
            self.assertEqual(output, "")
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

            with mock.patch.object(shutil, "copytree", copy_with_failure):
                status, output, error = run_both_hosts(project)

            self.assertEqual(status, 1, error)
            self.assertIn("Injected staging failure", error)
            self.assertEqual(output.splitlines(), [f"Installed {completed.relative_to(project)}"])
            self.assertEqual(list(codex_root.iterdir()), [completed])
            installed_guide = completed / "references/delivery.md"
            guide_bytes = (PACK / "guides/delivery.md").read_bytes()
            self.assertEqual(installed_guide.read_bytes(), guide_bytes)
            self.assertEqual(existing_file.read_bytes(), original_bytes)

            status, output, error = run_both_hosts(project)
            self.assertEqual(status, 0, error)
            self.assertEqual(error, "")
            retry_lines = output.splitlines()
            for bundle in (completed, existing_file.parent):
                self.assertIn(f"Already installed {bundle.relative_to(project)}", retry_lines)
            self.assertEqual(installed_guide.read_bytes(), guide_bytes)
            self.assertEqual(existing_file.read_bytes(), original_bytes)

            # A second retry validates every bundle against the source pack.
            status, output, error = run_both_hosts(project)
            expected = {
                f"Already installed {Path(host_root) / 'skills' / source.parent.name}"
                for host_root in (".agents", ".claude")
                for source in (PACK / "skills").glob("*/SKILL.md")
            }
            self.assertEqual(status, 0, error)
            self.assertEqual(error, "")
            self.assertCountEqual(output.splitlines(), expected)


if __name__ == "__main__":
    unittest.main()
