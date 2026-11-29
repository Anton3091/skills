#!/usr/bin/env python3
"""Validate the collection or copy reviewed files from the local Codex installation."""

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".venv", "__pycache__", ".DS_Store"}
PRIVATE = re.compile(
    r"(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,}"
    r"|sk-(?:proj-)?[A-Za-z0-9_-]{24,}|AKIA[A-Z0-9]{16}"
    r"|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    r"|/(?:Users|home)/antonbolyatko/)"
)


def safe_path(value):
    path = PurePosixPath(value)
    if not value or not path.parts or path.is_absolute() or ".." in path.parts or "\\" in value:
        raise ValueError(f"Unsafe relative path: {value}")
    return path


def check_parents(root, path):
    relative = path.relative_to(root)
    for index in range(1, len(relative.parts) + 1):
        if root.joinpath(*relative.parts[:index]).is_symlink():
            raise ValueError(f"Symlink is not allowed: {relative}")


def files_in(folder):
    result = {}
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Expected a real skill directory: {folder.name}")
    for path in folder.rglob("*"):
        relative = path.relative_to(folder)
        if any(part in IGNORED for part in relative.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"Symlink is not allowed: {relative}")
        if path.is_file() and path.suffix != ".pyc":
            result[relative.as_posix()] = path
    return result


def reviewed_bytes(path, allow_binary=False):
    if path.stat().st_size > 16 * 1024 * 1024:
        raise ValueError(f"Review oversized file before publication: {path.name}")
    data = path.read_bytes()
    text = data.decode("utf-8", errors="replace" if allow_binary else "strict")
    if ("\x00" in text and not allow_binary) or PRIVATE.search(text):
        raise ValueError(f"Private data or unexpected binary content: {path.name}")
    if path.name == ".env" or path.name.startswith(".env.") or path.name == "auth.json":
        raise ValueError(f"Private configuration is not allowed: {path.name}")
    return data


def catalog(root):
    data = json.loads((root / "catalog.json").read_text())
    if data.get("schemaVersion") != 1 or not data.get("skills"):
        raise ValueError("Expected a nonempty catalog with schemaVersion 1")
    names = set()
    for entry in data["skills"]:
        name = entry["name"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64 or name in names:
            raise ValueError(f"Invalid or duplicate skill name: {name}")
        names.add(name)
        path = safe_path(entry["path"])
        if path.parts != ("skills", entry["category"], name):
            raise ValueError(f"Unexpected catalog location: {path}")
        source_folder = safe_path(entry["sourceFolder"])
        if len(source_folder.parts) != 1 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", entry["sourceFolder"]):
            raise ValueError(f"Unexpected source folder: {name}")
        if entry.get("sourceScope", "codex") not in {"codex", "agents"}:
            raise ValueError(f"Unknown local skill root: {name}")
        declared = entry["files"]
        if "SKILL.md" not in declared or len(declared) != len(set(declared)):
            raise ValueError(f"Invalid file list: {name}")
        for filename in declared:
            safe_path(filename)
        package_files = entry.get("packageFiles", [])
        if len(package_files) != len(set(package_files)) or set(package_files) & set(declared):
            raise ValueError(f"Invalid package file list: {name}")
        for filename in package_files:
            safe_path(filename)
        if not set(entry.get("binaryFiles", [])) <= set(declared):
            raise ValueError(f"Unlisted binary file: {name}")
    return data["skills"]


def sync(root, source_root=None, write=False, agents_root=None):
    # Complete the preflight for every skill before changing any repository file.
    pending = []
    roots = {
        "codex": source_root or Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))) / "skills",
        "agents": agents_root or Path.home() / ".agents/skills",
    }
    for entry in catalog(root):
        check_parents(root, root / entry["path"])
        source = files_in(roots[entry.get("sourceScope", "codex")] / entry["sourceFolder"])
        declared = set(entry["files"])
        if set(source) != declared:
            raise ValueError(f"Review changed source file list for {entry['name']}: "
                             f"extra={sorted(set(source) - declared)}, missing={sorted(declared - set(source))}")
        destination = root / entry["path"]
        if set(files_in(destination)) != declared | set(entry.get("packageFiles", [])):
            raise ValueError(f"Review changed repository file list for {entry['name']}")
        for filename in sorted(declared):
            content = reviewed_bytes(source[filename], filename in entry.get("binaryFiles", []))
            target = destination / filename
            if target.read_bytes() != content:
                pending.append((target, content))
    for target, content in pending:
        print(("UPDATE " if write else "DIFF   ") + target.relative_to(root).as_posix())
        if write:
            target.write_bytes(content)
    print(f"{len(pending)} changed file(s); local Codex files were only read.")
    return 0 if write or not pending else 1


def validate(root):
    import yaml

    entries = catalog(root)
    expected = set()
    binaries = set()
    readme = (root / "README.md").read_text()
    for entry in entries:
        folder = root / entry["path"]
        found = files_in(folder)
        if set(found) != set(entry["files"]) | set(entry.get("packageFiles", [])):
            raise ValueError(f"Catalog does not match files: {entry['name']}")
        expected.add(folder / "SKILL.md")
        binaries.update(folder / name for name in entry.get("binaryFiles", []))
        content = (folder / "SKILL.md").read_text()
        if not content.startswith("---\n"):
            raise ValueError(f"Missing frontmatter: {entry['name']}")
        parts = content.split("---", 2)
        if len(parts) != 3:
            raise ValueError(f"Unclosed frontmatter: {entry['name']}")
        metadata = yaml.safe_load(parts[1])
        if metadata.get("name") != entry["name"] or not isinstance(metadata.get("description"), str) or not metadata["description"].strip():
            raise ValueError(f"Invalid frontmatter: {entry['name']}")
        if f"]({entry['path']})" not in readme:
            raise ValueError(f"Missing README catalog link: {entry['name']}")
        if entry["origin"] == "adapted" and entry["upstream"] not in content:
            raise ValueError(f"Missing upstream attribution: {entry['name']}")
        license_file = entry.get("licenseFile")
        if license_file:
            if not (root / safe_path(license_file)).is_file():
                raise ValueError(f"Missing license file: {entry['name']}")
        elif not any(name.startswith("LICENSE") for name in found) and not entry.get("licenseNotes"):
            raise ValueError(f"Missing license or documented license status: {entry['name']}")
    if set((root / "skills").rglob("SKILL.md")) != expected:
        raise ValueError("An unlisted skill is present")
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if any(part in IGNORED for part in relative.parts) or path.suffix == ".pyc":
            continue
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {relative}")
        if path.is_file():
            reviewed_bytes(path, path in binaries)
    print(f"Validated {len(entries)} skills, catalog, attribution and publication checks.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sync_parser = sub.add_parser("sync", help="Compare local skills; --write copies them into this repository")
    sync_parser.add_argument("--source-root", type=Path, help="Override the Codex skills directory")
    sync_parser.add_argument("--agents-root", type=Path, help="Override the shared agents skills directory")
    sync_parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    try:
        return validate(ROOT) if args.command == "validate" else sync(ROOT, args.source_root, args.write, args.agents_root)
    except (ValueError, OSError, KeyError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
