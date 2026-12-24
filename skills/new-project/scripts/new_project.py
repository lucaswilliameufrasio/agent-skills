#!/usr/bin/env python3
"""Create a project with its official CLI and prove that the CLI did it.

  new_project.py list
  new_project.py plan   STACK DIR [-- CLI OPTIONS]
  new_project.py create STACK DIR [-- CLI OPTIONS]
  new_project.py verify DIR

Options after `--` replace the catalog defaults. Commands run through mise when
it is installed, so a tool missing from PATH is no reason to write files by hand.
Exit codes: 0 ok, 1 the CLI or a check failed, 2 invalid request.
"""

import datetime
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

STACKS = json.loads(Path(__file__).with_name("stacks.json").read_text(encoding="utf-8"))
RECORD = ".scaffold"
TIMEOUT_SECONDS = 1200
AGENT_CONFIG = (".claude", ".codex", ".cursor", ".gemini", ".opencode", ".mcp.json", "opencode.json",
                "AGENTS.md", "CLAUDE.md", ".vscode/tasks.json")


class Invalid(Exception):
    pass


class Failed(Exception):
    pass


def with_tools(tools, command):
    """Prefix a command with mise, or require its program on PATH."""
    if tools and shutil.which("mise"):
        return ["mise", "exec", *tools, "--", *command]
    if shutil.which(command[0]) is None:
        raise Failed(f"'{command[0]}' is not installed. Install it or ask the user; do not write the project by hand.")
    return command


def run(command, cwd):
    print(f"$ {' '.join(command)}", flush=True)
    # No stdin: a CLI that wants to ask something fails instead of hanging.
    try:
        result = subprocess.run(command, cwd=cwd, stdin=subprocess.DEVNULL, timeout=TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired as exc:
        raise Failed(f"no result after {TIMEOUT_SECONDS}s: {' '.join(command)}") from exc
    if result.returncode != 0:
        raise Failed(f"exit code {result.returncode}: {' '.join(command)}")


def get_stack(name):
    if name not in STACKS:
        raise Invalid(f"unknown stack '{name}'. Available: {', '.join(STACKS)}")
    return STACKS[name]


def build_command(stack, target, options):
    pattern = stack.get("name_pattern", r"[a-z0-9][a-z0-9._-]*")
    if re.fullmatch(pattern, target.name) is None:
        raise Invalid(f"directory name '{target.name}' must match {pattern}")
    for flag, meaning in stack.get("requires", {}).items():
        given = bool(options) if flag == "*" else any(o == flag or o.startswith(flag + "=") for o in options)
        if not given:
            raise Invalid(f"missing after `--`: {meaning}")
    command = []
    for part in stack["command"]:
        command.append(part.replace("{name}", target.name))
    return command + (options or stack["defaults"])


def missing_files(stack, target):
    missing = []
    for relative in stack["expect"]:
        if not (target / relative).exists():
            missing.append(relative)
    return missing


def create(name, target, options):
    stack = get_stack(name)
    command = build_command(stack, target, options)
    if target.exists() and (not target.is_dir() or any(target.iterdir())):
        raise Invalid(f"{target} already exists and is not empty")
    if not target.parent.is_dir():
        raise Invalid(f"parent directory {target.parent} does not exist")
    for step in stack.get("before", []):
        run(with_tools(stack["tools"], step), target.parent)
    cwd = target.parent
    if stack.get("inside"):
        target.mkdir(exist_ok=True)
        cwd = target
    run(with_tools(stack["tools"], command), cwd)
    missing = missing_files(stack, target)
    if missing:
        raise Failed(f"the CLI finished without creating: {', '.join(missing)}. Its template may have changed; "
                     f"check {stack['docs']} and update stacks.json.")
    if stack["tools"] and shutil.which("mise"):
        run(["mise", "use", "--pin", "--path", str(target / "mise.toml"), *stack["tools"]], target.parent)
    record = {
        "stack": name,
        "command": command,
        "created": datetime.date.today().isoformat(),
    }
    (target / RECORD).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"\ncreated {target}")
    generated = [entry for entry in AGENT_CONFIG if (target / entry).exists()]
    if generated:
        print(f"read before trusting, the CLI wrote agent configuration: {', '.join(generated)}")
    if stack.get("bare"):
        print("This CLI only creates the manifest. Follow references/go-and-rust.md for the rest.")
    print(f"next: new_project.py verify {target}")


def verify(target):
    record = target / RECORD
    if not record.is_file():
        raise Invalid(f"{record} not found: this project was not created by this script")
    stack = get_stack(json.loads(record.read_text(encoding="utf-8"))["stack"])
    missing = missing_files(stack, target)
    if missing:
        raise Failed(f"missing: {', '.join(missing)}")
    # The project's own mise.toml pins the versions; trust only that file.
    pinned = (target / "mise.toml").is_file() and shutil.which("mise")
    if pinned:
        run(["mise", "trust", "--quiet", str(target / "mise.toml")], target)
    for check in stack["checks"]:
        if pinned:
            run(["mise", "exec", "--", *check], target)
        else:
            run(with_tools([], check), target)
    print(f"\nverified {target}: {len(stack['checks'])} check(s) passed")
    if "not_checked" in stack:
        print(f"not checked: {stack['not_checked']}")


def main(argv):
    options = []
    if "--" in argv:
        split = argv.index("--")
        options = argv[split + 1:]
        argv = argv[:split]
    try:
        if argv == ["list"]:
            for name, stack in STACKS.items():
                print(f"{name:18} {stack['title']}")
        elif len(argv) == 3 and argv[0] == "plan":
            stack = get_stack(argv[1])
            command = build_command(stack, Path(argv[2]).resolve(), options)
            print(f"tools:   {', '.join(stack['tools']) or 'from PATH'}")
            print(f"command: {' '.join(command)}")
            print(f"docs:    {stack['docs']}")
        elif len(argv) == 3 and argv[0] == "create":
            create(argv[1], Path(argv[2]).resolve(), options)
        elif len(argv) == 2 and argv[0] == "verify":
            verify(Path(argv[1]).resolve())
        else:
            print(__doc__, file=sys.stderr)
            return 2
    except Invalid as exc:
        print(f"invalid: {exc}", file=sys.stderr)
        return 2
    except Failed as exc:
        print(f"failed: {exc}\nShow this error to the user and stop. Do not recreate the project by hand.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
