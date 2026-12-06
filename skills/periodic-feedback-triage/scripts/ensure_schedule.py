#!/usr/bin/env python3
"""Check or ensure one recurring feedback job on the shared OpenCode service."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys


ROUTE = "/api/experimental/automation"
JOB_ID = re.compile(r"aut_[A-Za-z0-9_-]+")
SESSION_ID = re.compile(r"ses_[A-Za-z0-9_-]+")
KEY = re.compile(r"[a-z0-9][a-z0-9-]{0,79}")


class ScheduleError(Exception):
    """An operator must resolve a scheduling conflict or unavailable dependency."""


def api(method, path, payload=None):
    command = ["opencode", "api", method, path]
    if payload is not None:
        command.extend(["--data", json.dumps(payload)])
    try:
        response = subprocess.run(command, text=True, capture_output=True, check=True, timeout=15)
        return json.loads(response.stdout)["data"]
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        # The CLI may attach request content or credentials to errors.
        raise ScheduleError(f"Coordinator request failed: {method} {path}.") from None


def load_profile(path):
    profile = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(profile, dict):
        raise ScheduleError("Profile must be a JSON object.")
    fields = ("key", "directory", "session", "every", "tz", "prompt_file")
    if any(not isinstance(profile.get(field), str) or not profile[field].strip() for field in fields):
        raise ScheduleError("Profile requires key, directory, session, every, tz and prompt_file.")
    if not KEY.fullmatch(profile["key"]) or not SESSION_ID.fullmatch(profile["session"]):
        raise ScheduleError("Invalid inbox key or session ID.")
    directory = Path(profile["directory"])
    if not directory.is_absolute() or not directory.is_dir():
        raise ScheduleError("Use the coordinator's absolute, existing project directory.")
    profile["directory"] = str(directory.resolve())
    legacy = profile.get("legacy_ids", [])
    if not isinstance(legacy, list) or not all(isinstance(i, str) and JOB_ID.fullmatch(i) for i in legacy):
        raise ScheduleError("legacy_ids must be a list of automation IDs.")
    profile["legacy_ids"] = set(legacy)
    return profile


def matching_jobs(name, known_ids, jobs):
    if not isinstance(jobs, list):
        raise ScheduleError("Coordinator returned an invalid inventory.")
    matches = []
    for job in jobs:
        if not isinstance(job, dict) or not isinstance(job.get("id"), str) or not JOB_ID.fullmatch(job["id"]):
            raise ScheduleError("Coordinator returned an invalid job.")
        if job.get("name") != name and job["id"] not in known_ids:
            continue
        if job.get("status") not in ("active", "paused", "done"):
            raise ScheduleError("Matching job has an unknown status.")
        if job["status"] != "done" or job.get("running") is True:
            matches.append(job)
    return matches


def summary(result, job=None):
    report = {"result": result}
    if job is not None:
        action = job.get("action") or {}
        target = action.get("to") or {}
        report.update(id=job["id"], status=job["status"], trigger=job.get("trigger"),
                      session=target.get("session") or job.get("sessionID"))
    return report


def remember(receipt, pending, job_id):
    temporary = receipt.with_suffix(".tmp")
    temporary.write_text(job_id + "\n", encoding="utf-8")
    temporary.replace(receipt)
    pending.unlink(missing_ok=True)


def ensure(profile, profile_path, state, apply):
    key = profile["key"]
    name = f"feedback-triage:{key}"
    pending = state / f"{key}.pending"
    receipt = state / f"{key}.id"
    known_ids = profile["legacy_ids"].copy()
    jobs = api("GET", ROUTE)
    if receipt.exists():
        job_id = receipt.read_text(encoding="utf-8").strip()
        if not JOB_ID.fullmatch(job_id):
            raise ScheduleError("Saved receipt is invalid; reconcile it with the coordinator.")
        known_ids.add(job_id)
    matches = matching_jobs(name, known_ids, jobs)
    if receipt.exists() and not any(job["id"] == job_id for job in jobs):
        raise ScheduleError("Saved job is missing from the coordinator; reconcile before starting.")
    active = [job for job in matches if job["status"] == "active" or job.get("running") is True]
    if len(active) > 1:
        raise ScheduleError("Multiple active or running jobs: " + ", ".join(job["id"] for job in active))
    if active:
        job = active[0]
        if job["status"] != "active":
            raise ScheduleError(f"Existing job is still draining: {job['id']}.")
        if pending.exists() and job.get("name") != name:
            raise ScheduleError("A creation is unconfirmed and a legacy job is active; reconcile both.")
        if apply:
            remember(receipt, pending, job["id"])
        return summary("existing", job)
    if matches:
        raise ScheduleError("Paused job(s) already cover this inbox: " + ", ".join(job["id"] for job in matches))
    if pending.exists():
        raise ScheduleError("Previous creation is unconfirmed; reconcile it before starting again.")
    if not apply:
        return summary("available")

    session = api("GET", f"/api/session/{profile['session']}")
    if session.get("id") != profile["session"] or session.get("location", {}).get("directory") != profile["directory"]:
        raise ScheduleError("Target session is not in the configured coordinator directory.")
    prompt = (profile_path.parent / profile["prompt_file"]).read_text(encoding="utf-8").strip()
    if not prompt:
        raise ScheduleError("The triage prompt is empty.")
    with pending.open("x", encoding="utf-8") as marker:
        marker.write("creation not yet confirmed\n")
        marker.flush()
        os.fsync(marker.fileno())
    created = api("POST", ROUTE, {
        "sessionID": profile["session"],
        "name": name,
        "trigger": {"type": "every", "every": profile["every"], "tz": profile["tz"]},
        "action": {"type": "prompt", "prompt": prompt, "to": {"session": profile["session"]}},
    })
    observed = [job for job in matching_jobs(name, known_ids, api("GET", ROUTE))
                if job["status"] == "active" or job.get("running") is True]
    if len(observed) != 1 or observed[0]["id"] != created.get("id") or observed[0]["status"] != "active":
        raise ScheduleError("Creation was not confirmed by inventory; reconcile before retrying.")
    remember(receipt, pending, observed[0]["id"])
    return summary("created", observed[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("--apply", action="store_true", help="create if absent; reuse an existing active job")
    args = parser.parse_args()
    os.umask(0o077)
    try:
        profile_path = args.profile.resolve()
        profile = load_profile(profile_path)
        state = Path.home() / ".local/state/periodic-feedback-triage"
        state.mkdir(parents=True, mode=0o700, exist_ok=True)
        with (state / "coordinator.lock").open("a", encoding="utf-8") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise ScheduleError("Another scheduling request holds the coordinator lock.") from None
            result = ensure(profile, profile_path, state, args.apply)
        print(json.dumps(result))
        return 0
    except ScheduleError as error:
        print(str(error), file=sys.stderr)
    except (OSError, ValueError, TypeError, AttributeError):
        print("Profile, coordinator response, or local state is invalid or unavailable.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
