import errno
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


if __name__ == "__main__":
    unittest.main()
