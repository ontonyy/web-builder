from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


PACK = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
CODE_SPAN = re.compile(r"(`+).*?\1")
LINK = re.compile(r"(?<!\\)\[[^]]*\]\([ \t]*(<[^>]+>|[^ \t)]+)(?:[ \t]+[^)]*)?\)")
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$")


def markdown_lines(document):
    fence = ""
    for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if marker and not fence:
            fence = marker[1]
        elif marker and marker[1].startswith(fence) and not marker[2].strip():
            fence = ""
        elif not fence:
            yield number, line


def heading_ids(document):
    used = set()
    for _, line in markdown_lines(document):
        heading = HEADING.match(line)
        if heading:
            base = re.sub(r"[^\w -]", "", heading[1].lower()).strip().replace(" ", "-")
            slug = base
            suffix = 0
            while slug in used:
                suffix += 1
                slug = f"{base}-{suffix}"
            used.add(slug)
    return used


def broken_local_links(project):
    for document in sorted(project.rglob("*.md")):
        source = document.relative_to(project).as_posix()
        for number, line in markdown_lines(document):
            for destination in LINK.findall(CODE_SPAN.sub("", line)):
                link = destination.strip("<>")
                parts = urlsplit(link)
                if parts.scheme or parts.netloc:
                    continue

                target = (document.parent / unquote(parts.path)).resolve() if parts.path else document
                location = f"{source}:{number}"
                if target != project and project not in target.parents:
                    yield f"{location} links outside the installed project at {link}"
                elif not target.exists():
                    yield f"{location} links to missing path {link}"
                elif parts.fragment and target.suffix.lower() == ".md" and target.is_file():
                    if unquote(parts.fragment) not in heading_ids(target):
                        yield f"{location} links to missing heading {link}"


class InstalledLinksTest(unittest.TestCase):
    def test_links_resolve_from_installed_bundles_for_both_hosts(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp).resolve()
            subprocess.run(
                [sys.executable, str(PACK / "scripts/install-skills.py"), "--host", "both", "--project", temp],
                check=True,
                stdout=subprocess.PIPE,
                text=True,
            )
            for host in (".agents", ".claude"):
                self.assertTrue(list((project / host / "skills").glob("*/SKILL.md")), host)
            failures = list(broken_local_links(project))
            if failures:
                self.fail("\n".join(failures))

    def test_reports_the_source_and_target_of_a_broken_local_link(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp).resolve()
            bundle = project / ".agents/skills/example"
            bundle.mkdir(parents=True)
            (bundle / "Guide File.md").write_text("# Start Here\n", encoding="utf-8")
            (bundle / "SKILL.md").write_text(
                "[Missing](references/missing.md)\n"
                "[Missing heading](Guide%20File.md#absent)\n"
                "[Working link](<Guide File.md#start-here>)\n"
                "[External link](https://example.com)\n"
                "`[Inline example](file-not-installed.md)`\n"
                "```text\n[Fenced example](file-not-installed.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(
                list(broken_local_links(project)),
                [
                    ".agents/skills/example/SKILL.md:1 links to missing path references/missing.md",
                    ".agents/skills/example/SKILL.md:2 links to missing heading Guide%20File.md#absent",
                ],
            )


if __name__ == "__main__":
    unittest.main()
