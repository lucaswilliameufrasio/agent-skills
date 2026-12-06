import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).with_name("ensure_schedule.py")
FAKE_CLI = """import json, os, sys, time
from pathlib import Path

root = Path(os.environ["HOME"])
method, path = sys.argv[2:4]
inventory = root / "jobs.json"
if method == "GET" and path.endswith("/automation"):
    print(json.dumps({"data": json.loads(inventory.read_text())}))
elif method == "GET" and path.startswith("/api/session/"):
    print(json.dumps({"data": {"id": "ses_fixture", "location": {"directory": str(root)}}}))
elif method == "POST":
    with (root / "posts").open("a") as posts:
        posts.write("POST\\n")
    scenario = os.environ.get("SCENARIO")
    if scenario == "unconfirmed":
        sys.exit(1)
    if scenario == "hold":
        for _ in range(150):
            if (root / "release").exists():
                break
            time.sleep(.02)
        else:
            sys.exit(1)
    payload = json.loads(sys.argv[5])
    assert payload["sessionID"] == "ses_fixture"
    assert payload["action"]["to"] == {"session": "ses_fixture"}
    job = dict(payload, id="aut_created", status="active")
    inventory.write_text(json.dumps([job]))
    if scenario == "lost-response":
        sys.exit(1)
    print(json.dumps({"data": job}))
else:
    sys.exit(1)
"""


class ScheduleTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        fake = self.root / "opencode"
        fake.write_text(f"#!{sys.executable}\n{FAKE_CLI}")
        fake.chmod(0o700)
        self.env = dict(os.environ, HOME=str(self.root), PATH=f"{self.root}{os.pathsep}{os.environ['PATH']}")
        self.inventory = self.root / "jobs.json"
        self.inventory.write_text("[]")
        self.profile = self.root / "profile.json"
        self.profile.write_text(json.dumps({
            "key": "central-inbox",
            "directory": str(self.root),
            "session": "ses_fixture",
            "every": "1 hour",
            "tz": "UTC",
            "prompt_file": "triage.md",
            "legacy_ids": ["aut_old", "aut_other_old"],
        }))
        (self.root / "triage.md").write_text("Triage the synthetic inbox.")
        self.command = [sys.executable, "-I", str(SCRIPT), str(self.profile)]

    def run_launcher(self, *args, ok=True):
        result = subprocess.run([*self.command, *args], env=self.env, text=True, capture_output=True, timeout=10)
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertEqual(result.returncode, 1, result.stderr)
        return result.stderr

    def test_checks_without_creating_and_remembers_renamed_job(self):
        self.assertEqual(self.run_launcher()["result"], "available")
        self.assertFalse((self.root / "posts").exists())
        self.assertEqual(self.run_launcher("--apply")["result"], "created")
        job = json.loads(self.inventory.read_text())[0]
        job["name"] = "New name"
        self.inventory.write_text(json.dumps([job]))
        self.assertEqual(self.run_launcher("--apply")["id"], "aut_created")
        self.assertEqual((self.root / "posts").read_text(), "POST\n")

    def test_reuses_legacy_id_and_refuses_conflict_or_paused(self):
        old = {"id": "aut_old", "name": "Legacy from another project", "status": "active"}
        self.inventory.write_text(json.dumps([old]))
        self.assertEqual(self.run_launcher("--apply")["id"], "aut_old")
        other = {"id": "aut_other_old", "name": "Second schedule", "status": "active"}
        self.inventory.write_text(json.dumps([old, other]))
        self.assertIn("Multiple active", self.run_launcher("--apply", ok=False))
        old["status"] = "paused"
        old["running"] = False
        self.inventory.write_text(json.dumps([old]))
        self.assertIn("Paused", self.run_launcher("--apply", ok=False))
        self.assertFalse((self.root / "posts").exists())

    def test_reconciles_a_created_job_after_losing_the_response(self):
        self.env["SCENARIO"] = "lost-response"
        self.assertIn("Coordinator request failed", self.run_launcher("--apply", ok=False))
        self.assertEqual(self.run_launcher("--apply")["result"], "existing")
        self.assertEqual((self.root / "posts").read_text(), "POST\n")

    def test_unconfirmed_creation_blocks_retry(self):
        self.env["SCENARIO"] = "unconfirmed"
        self.run_launcher("--apply", ok=False)
        self.assertIn("unconfirmed", self.run_launcher("--apply", ok=False))
        self.assertEqual((self.root / "posts").read_text(), "POST\n")

    def test_concurrent_launchers_cannot_both_create(self):
        self.env["SCENARIO"] = "hold"
        process = subprocess.Popen([*self.command, "--apply"], env=self.env, stdout=subprocess.PIPE, text=True)
        try:
            deadline = time.monotonic() + 3
            while not (self.root / "posts").exists() and time.monotonic() < deadline:
                time.sleep(.01)
            self.assertTrue((self.root / "posts").exists())
            self.assertIn("holds the coordinator lock", self.run_launcher("--apply", ok=False))
        finally:
            (self.root / "release").touch()
            output, _ = process.communicate(timeout=5)
        self.assertEqual(json.loads(output)["result"], "created")
        self.assertEqual(self.run_launcher("--apply")["result"], "existing")
        self.assertEqual((self.root / "posts").read_text(), "POST\n")


if __name__ == "__main__":
    unittest.main()
