#!/usr/bin/env python3
"""Audit one explicit task record; never run commands or read a transcript."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}")
MAX_RECORD_BYTES = 256 * 1024
MAX_ARTIFACT_BYTES = 64 * 1024 * 1024
INTENTS = {"active", "complete", "partial", "blocked", "cancelled"}
SCOPES = {"required", "removed", "deferred", "not_applicable"}
OUTCOMES = {"passed", "failed", "skipped", "assumed"}


def read_json(stream):
    data = stream.read(MAX_RECORD_BYTES + 1)
    if len(data) > MAX_RECORD_BYTES:
        raise ValueError("JSON input exceeds the closeout limit")
    try:
        value = json.loads(data)
    except RecursionError as exc:
        raise ValueError("closeout JSON is nested too deeply") from exc
    if not isinstance(value, dict):
        raise ValueError("closeout JSON must be an object")
    return value


def text(value):
    return isinstance(value, str) and bool(value.strip())


def choose(value, choices):
    return isinstance(value, str) and value in choices


def identifier(value):
    return isinstance(value, str) and IDENTIFIER.fullmatch(value) is not None


def load_record(path):
    with path.open("rb") as stream:
        record = read_json(stream)
    if type(record.get("version")) is not int or record["version"] != 1:
        raise ValueError("expected closeout record version 1")
    if not identifier(record.get("task_id")) or not choose(record.get("intent"), INTENTS):
        raise ValueError("invalid task_id or closing intent")
    items = record.get("requirements")
    if not isinstance(items, list) or (not items and record["intent"] != "cancelled"):
        raise ValueError("register the applicable requirements before auditing")
    seen = set()
    for item in items:
        if not isinstance(item, dict) or not identifier(item.get("id")) or not text(item.get("criterion")):
            raise ValueError("each requirement needs an ID and observable criterion")
        if item["id"] in seen or not choose(item.get("scope", "required"), SCOPES):
            raise ValueError("duplicate requirement ID or invalid scope")
        seen.add(item["id"])
        result = item.get("result")
        if result is not None and (
            not isinstance(result, dict) or not choose(result.get("outcome"), OUTCOMES)
        ):
            raise ValueError("invalid requirement result")
    return record


def resolve_path(path):
    try:
        return path.resolve()
    except RuntimeError as exc:
        # Python 3.10–3.12 reports symbolic link loops as RuntimeError.
        raise ValueError("could not resolve a closeout path") from exc


def snapshot(record, root):
    """Hash the scope and selected files, ignoring changing notes and results."""
    digest = hashlib.sha256()
    scope = [
        [item["id"], item["criterion"], item.get("scope", "required"), item.get("scope_ref")]
        for item in record["requirements"]
    ]
    digest.update(json.dumps([record["task_id"], scope], sort_keys=True).encode("utf-8"))
    files = record.get("artifacts", [])
    if not isinstance(files, list) or not all(text(name) for name in files):
        raise ValueError("artifacts must be a list of file paths")
    if len(files) != len(set(files)):
        raise ValueError("artifact paths must be unique")
    total = 0
    for name in sorted(files):
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts or relative == Path("."):
            raise ValueError("artifact paths must be relative to the workspace")
        path = resolve_path(root / relative)
        if not path.is_relative_to(root):
            raise ValueError("artifact resolves outside the workspace")
        parts = (*relative.parts, *path.relative_to(root).parts)
        if any(part.lower() == ".git" or part.lower().startswith(".env") for part in parts):
            raise ValueError("Git state and environment files are not audit artifacts")
        if not path.is_file():
            raise ValueError("an audit artifact is missing or is not a regular file")
        with path.open("rb") as stream:
            contents = stream.read(MAX_ARTIFACT_BYTES - total + 1)
        total += len(contents)
        if total > MAX_ARTIFACT_BYTES:
            raise ValueError("selected artifacts exceed the fingerprint limit")
        digest.update(json.dumps(name).encode("utf-8"))
        digest.update(hashlib.sha256(contents).digest())
    return digest.hexdigest()


def status(item, revision):
    scope = item.get("scope", "required")
    if scope != "required":
        return scope if text(item.get("scope_ref")) else "unconfirmed_exclusion"
    result = item.get("result")
    if result is None:
        return "omitted"
    outcome = result["outcome"]
    if outcome != "passed":
        return outcome
    if not text(result.get("evidence")) or not text(result.get("snapshot")):
        return "unverified"
    if revision is None or result["snapshot"] != revision:
        return "stale"
    return "verified"


def audit(record, root):
    try:
        revision = snapshot(record, root)
        snapshot_error = None
    except (OSError, ValueError) as exc:
        revision = None
        snapshot_error = str(exc) if isinstance(exc, ValueError) else "could not read an audit artifact"
    rows = [{"id": item["id"], "status": status(item, revision)} for item in record["requirements"]]
    accepted = (SCOPES - {"required"}) | {"verified"}
    gaps = [row for row in rows if row["status"] not in accepted]
    return {
        "task_id": record["task_id"],
        "intent": record["intent"],
        "snapshot": revision,
        "snapshot_error": snapshot_error,
        "complete_eligible": bool(rows) and not gaps and snapshot_error is None,
        "requirements": rows,
        "gaps": gaps,
    }


def record_for_session(event, state_dir):
    if not identifier(event.get("session_id")):
        raise ValueError("missing or invalid session ID")
    directory = resolve_path(state_dir)
    path = directory / f"{event['session_id']}.json"
    if path.is_symlink():
        raise ValueError("session records cannot be symbolic links")
    return path


def start_hook(event, state_dir):
    if event.get("hook_event_name") != "SessionStart":
        return {"systemMessage": "Closeout: expected a SessionStart event."}
    path = record_for_session(event, state_dir)
    return {
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": (
                f"Closeout record for this session: {path}. For an active task, "
                "register the requested outcomes before work; record current evidence "
                "and closing intent before handing off. Follow the task-completion workflow."
            ),
        }
    }


def stop_hook(event, state_dir, root, require_record=False):
    if event.get("hook_event_name") != "Stop" or not identifier(event.get("session_id")):
        return {"systemMessage": "Closeout: unsupported event or missing session ID."}
    path = record_for_session(event, state_dir)
    can_continue = event.get("stop_hook_active") is False
    try:
        record = load_record(path)
    except FileNotFoundError:
        if require_record and can_continue:
            return {
                "decision": "block",
                "reason": "Closeout record missing. Record the active task scope and "
                "actual evidence before declaring completion; do not invent proof.",
            }
        return {"systemMessage": "Closeout unverified: no task record for this session."}
    except (OSError, ValueError):
        return {"systemMessage": "Closeout unverified: invalid or unreadable task record."}
    if record["intent"] in {"active", "cancelled"}:
        return {}
    report = audit(record, root)
    if report["complete_eligible"]:
        return {}
    gaps = ", ".join(f"{row['id']} ({row['status']})" for row in report["gaps"][:12])
    extra = len(report["gaps"]) - 12
    if extra > 0:
        gaps += f", plus {extra} more"
    warning = "Closeout unverified: " + (gaps or "artifact snapshot unavailable") + "."
    if record["intent"] != "complete" or not can_continue:
        return {"systemMessage": warning}
    return {
        "decision": "block",
        "reason": warning + " Complete only authorized missing work and reverify. "
        "If it cannot be finished, record partial or blocked and report the gaps.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="workspace root")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("snapshot", "audit"):
        commands.add_parser(name).add_argument("record", type=Path)
    commands.add_parser("start").add_argument("state_dir", type=Path)
    stop = commands.add_parser("stop")
    stop.add_argument("state_dir", type=Path)
    stop.add_argument("--require-record", action="store_true", help="request one continuation if no record exists")
    args = parser.parse_args(argv)
    try:
        root = resolve_path(args.root)
        if args.command == "stop":
            print(json.dumps(stop_hook(read_json(sys.stdin.buffer), args.state_dir, root, args.require_record)))
            return 0
        if args.command == "start":
            print(json.dumps(start_hook(read_json(sys.stdin.buffer), args.state_dir)))
            return 0
        record = load_record(args.record)
        if args.command == "snapshot":
            print(snapshot(record, root))
            return 0
        report = audit(record, root)
        print(json.dumps(report, indent=2))
        return 0 if report["complete_eligible"] else 1
    except (OSError, ValueError):
        message = "Closeout input is invalid or unavailable; no completion verdict was produced."
        if args.command in {"start", "stop"}:
            print(json.dumps({"systemMessage": message}))
            return 0
        print(message, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
