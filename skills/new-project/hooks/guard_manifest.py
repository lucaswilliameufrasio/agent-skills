#!/usr/bin/env python3
"""Block an agent from hand-writing the manifest that starts a new project.

Reads a pre-tool-use event as JSON on stdin and exits 2 to block. It is an
accident guard, not a security boundary: a script that writes the file from
inside another program is not seen. Set NEW_PROJECT_GUARD=off in the harness
environment to disable it.
"""

import json
import os
from pathlib import Path
import re
import sys
import tempfile

MANIFESTS = ("package.json", "pubspec.yaml", "go.mod", "Cargo.toml", "composer.json", "mix.exs")
FIXTURE_DIRS = {"test", "tests", "__tests__", "testdata", "fixtures", "evals", "examples", "example"}
NAMES = "|".join(re.escape(name) for name in MANIFESTS)
SHELL_WRITE = re.compile(rf"(?:>{{1,2}}\|?|\btee\s+(?:-a\s+)?)\s*[\"']?((?:[^\s\"'|;&<>]*/)?(?:{NAMES}))(?=[\s\"';&|)]|$)")
PATCH_ADD = re.compile(r"^\*\*\* Add File: (.+?)\s*$", re.M)
CHANGE_DIR = re.compile(r"(?:^|[;&|(\n])\s*cd\s+[\"']?([^\s\"';&|)]+)")


def repository_root(directory):
    for candidate in (directory, *directory.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def starts_project(path):
    """True when creating this file would start a project instead of extending one."""
    if path.name not in MANIFESTS or path.exists():
        return False
    if path.is_relative_to(Path(tempfile.gettempdir()).resolve()):
        return False
    root = repository_root(path.parent)
    if root is None:
        return True
    if FIXTURE_DIRS.intersection(path.relative_to(root).parts[:-1]):
        return False
    # A new member of an existing workspace has the same manifest above it.
    directory = path.parent
    while directory != root:
        directory = directory.parent
        if (directory / path.name).exists():
            return False
    return True


def resolve(base, value):
    return Path(os.path.normpath(base / Path(os.path.expandvars(value)).expanduser()))


def written_paths(tool_input, cwd):
    base = Path(cwd)
    for key in ("file_path", "path", "filePath"):
        value = tool_input.get(key)
        if isinstance(value, str) and any(key in tool_input for key in ("content", "file_text")):
            yield resolve(base, value)
    for key in ("command", "patchText", "patch", "input"):
        text = tool_input.get(key)
        if not isinstance(text, str):
            continue
        for match in PATCH_ADD.finditer(text):
            yield resolve(base, match.group(1))
        shell_base = base
        if isinstance(tool_input.get("workdir"), str):
            shell_base = resolve(base, tool_input["workdir"])
        for match in SHELL_WRITE.finditer(text):
            directory = shell_base
            for change in CHANGE_DIR.finditer(text, 0, match.start()):
                directory = resolve(directory, change.group(1))
            yield resolve(directory, match.group(1))


def main():
    if os.environ.get("NEW_PROJECT_GUARD") == "off":
        return 0
    try:
        event = json.load(sys.stdin)
        tool_input = event.get("tool_input") or {}
        blocked = None
        for path in written_paths(tool_input, event.get("cwd") or os.getcwd()):
            if starts_project(path):
                blocked = path
                break
    except (ValueError, OSError, AttributeError, TypeError) as exc:
        # A broken guard must not stop unrelated work.
        print(f"new-project guard skipped: {exc}", file=sys.stderr)
        return 0
    if blocked is None:
        return 0
    print(f"Blocked: writing {blocked} by hand would start a project without its official CLI. "
          "Use the new-project skill (scripts/new_project.py list). If the CLI fails, show the error to the "
          "user and stop. If the user wants a hand-written manifest, ask them to create it or disable this guard.",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
