from contextlib import redirect_stdout
import errno
from io import StringIO
from pathlib import Path
import runpy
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


if __name__ == "__main__":
    unittest.main()
