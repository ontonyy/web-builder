#!/usr/bin/env python3
"""Install the skill pack and a snapshot of its shared guides in a project."""

import argparse
from pathlib import Path
import shutil
import sys
import tempfile


HOST_DIRECTORIES = {"codex": ".agents", "claude": ".claude"}
SKILL_NAMES = (
    "web-builder-deliver",
    "web-builder-project-planning",
    "web-builder-design-content",
    "web-builder-frontend-discovery",
    "web-builder-architecture-backend-data",
    "web-builder-identity-security-privacy",
    "web-builder-integrations-ai",
    "web-builder-testing-delivery-operations",
)


def reference_files(guides):
    files = sorted(path for path in guides.rglob("*") if path.is_file())
    if not files or any(path.is_symlink() for path in guides.rglob("*")):
        raise ValueError(f"Expected regular files under {guides}")
    return files


def existing_differences(destination, source, guides, files):
    if destination.is_symlink():
        return ["The installed bundle is a symbolic link."]
    if not destination.is_dir():
        return ["Expected an installed skill directory."]

    wanted = {Path("SKILL.md"): source}
    wanted.update({Path("references") / file.relative_to(guides): file for file in files})
    existing = {
        path.relative_to(destination): path
        for path in destination.rglob("*")
        if path.is_symlink() or path.is_file()
    }
    differences = []
    for relative in sorted(wanted.keys() | existing.keys()):
        source_file = wanted.get(relative)
        installed_file = existing.get(relative)
        if installed_file is None:
            reason = "Missing file"
        elif installed_file.is_symlink():
            reason = "Symbolic link"
        elif source_file is None:
            reason = "Unexpected file"
        elif installed_file.read_bytes() != source_file.read_bytes():
            reason = "Modified file"
        else:
            continue
        differences.append(f"{reason} {relative.as_posix()}")
    return differences


def install(project, hosts, source_root):
    guides = source_root / "guides"
    files = reference_files(guides)
    sources = {name: source_root / "skills" / name / "SKILL.md" for name in SKILL_NAMES}
    if any(not path.is_file() or path.is_symlink() for path in sources.values()):
        raise ValueError("Skill definitions are missing or contain symbolic links.")

    pending = []
    unchanged = []
    for host in hosts:
        parent = project / HOST_DIRECTORIES[host]
        destination_root = parent / "skills"
        for directory in (parent, destination_root):
            if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
                raise ValueError(f"Expected a regular directory at {directory}")
        for name, source in sources.items():
            destination = destination_root / name
            if destination.exists() or destination.is_symlink():
                differences = existing_differences(destination, source, guides, files)
                if differences:
                    details = "\n".join(f"  {difference}" for difference in differences)
                    raise ValueError(
                        f"Existing skill differs at {destination}.\n{details}\n"
                        f"Move the existing bundle outside {destination_root}, then rerun the installer."
                    )
                unchanged.append(destination)
            else:
                pending.append((destination, source))

    pending_roots = dict.fromkeys(destination.parent for destination, _ in pending)
    for destination_root in pending_roots:
        probe_parent = next(
            (
                directory
                for directory in (destination_root, destination_root.parent)
                if directory.is_dir()
            ),
            project,
        )
        try:
            with tempfile.TemporaryDirectory(prefix=".web-builder-", dir=probe_parent):
                pass
        except OSError as error:
            raise ValueError(
                f"Cannot write skill destination {destination_root} ({error.strerror})."
            ) from error

    for destination, source in pending:
        parent = destination.parent
        parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".web-builder-", dir=parent) as temp:
            bundle = Path(temp) / destination.name
            bundle.mkdir()
            shutil.copyfile(source, bundle / "SKILL.md")
            shutil.copytree(guides, bundle / "references")
            if destination.exists() or destination.is_symlink():
                raise ValueError(f"Destination appeared during installation: {destination}")
            bundle.rename(destination)
        print(f"Installed {destination.relative_to(project)}")

    for destination in unchanged:
        print(f"Already installed {destination.relative_to(project)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="Existing project directory")
    parser.add_argument("--host", choices=("codex", "claude", "both"), default="both")
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if not project.is_dir():
        parser.error(f"--project is not an existing directory: {args.project}. Pass an existing project path or use mktemp -d for a demo.")
    hosts = tuple(HOST_DIRECTORIES) if args.host == "both" else (args.host,)
    try:
        install(project, hosts, Path(__file__).resolve().parents[1])
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
