from itertools import takewhile
from pathlib import Path
import re
import runpy
import unittest


PACK = Path(__file__).resolve().parents[1]
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.DOTALL)
REQUIRED_FIELDS = re.compile(r"^(name|description):[ \t]*([^\n]*)", re.MULTILINE)


class SkillCatalogTest(unittest.TestCase):
    def setUp(self):
        self.skills = sorted(path for path in (PACK / "skills").iterdir() if path.is_dir())
        self.assertTrue(self.skills, "Expected skill directories under skills/.")
        self.names = [skill.name for skill in self.skills]

    def test_definitions_have_required_metadata_and_match_directory_names(self):
        for skill in self.skills:
            definition = skill / "SKILL.md"
            location = definition.relative_to(PACK).as_posix()
            with self.subTest(skill=skill.name):
                self.assertTrue(definition.is_file(), f"Missing {location}")
                frontmatter = FRONTMATTER.match(definition.read_text(encoding="utf-8"))
                self.assertIsNotNone(frontmatter, f"Expected frontmatter in {location}")
                fields = REQUIRED_FIELDS.findall(frontmatter[1])
                self.assertCountEqual(
                    [field for field, _ in fields],
                    ["name", "description"],
                    f"Expected one name and one description in {location}",
                )
                metadata = {}
                for field, raw_value in fields:
                    value = raw_value.strip()
                    if len(value) >= 2 and value[0] in "'\"" and value[-1] == value[0]:
                        value = value[1:-1]
                    metadata[field] = value.strip()

                self.assertEqual(
                    metadata["name"], skill.name, f"Name differs from directory in {location}"
                )
                self.assertNotIn(
                    metadata["description"].lower(),
                    ("", "null", "~"),
                    f"Empty description in {location}",
                )

    def test_installer_lists_each_source_skill_once(self):
        installer = runpy.run_path(str(PACK / "scripts/install-skills.py"))
        self.assertCountEqual(
            installer["SKILL_NAMES"], self.names, "Installer catalog differs from skills/."
        )

    def test_readme_lists_each_source_skill_once(self):
        lines = (PACK / "README.md").read_text(encoding="utf-8").splitlines()
        header = next(
            (index for index, line in enumerate(lines) if line.startswith("| Skill |")), None
        )
        self.assertIsNotNone(header, "Expected a Skill catalog table in README.md.")
        rows = takewhile(lambda line: line.startswith("|"), lines[header + 2 :])
        listed = [line.split("|")[1].strip().strip("`") for line in rows]
        self.assertCountEqual(listed, self.names, "README.md catalog differs from skills/.")


if __name__ == "__main__":
    unittest.main()
