import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import closeout


CLI = Path(__file__).with_name("closeout.py")


class CloseoutTest(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.record_path = self.root / "session-1.json"
        self.artifact = self.root / "page.html"
        self.artifact.write_text("<h1>Draft</h1>", encoding="utf-8")
        self.item = {"id": "preview", "criterion": "Preview the case with keyboard input"}
        self.record = {
            "version": 1,
            "task_id": "landing",
            "intent": "complete",
            "artifacts": ["page.html"],
            "requirements": [self.item],
        }

    def run_cli(self, command, input_data=None):
        return subprocess.run(
            [sys.executable, "-I", str(CLI), "--root", str(self.root), *command],
            input=input_data, text=True, capture_output=True, check=False,
        )

    def save(self):
        self.record_path.write_text(json.dumps(self.record), encoding="utf-8")

    def mark_passed(self):
        self.save()
        result = self.run_cli(["snapshot", str(self.record_path)])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.item["result"] = {"outcome": "passed", "snapshot": result.stdout.strip(), "evidence": "capture A"}

    def audit(self):
        self.save()
        result = self.run_cli(["audit", str(self.record_path)])
        return result.returncode, json.loads(result.stdout)

    def stop(self, session_id="session-1", active=False, event="Stop", require_record=False):
        command = ["stop", str(self.root)]
        if require_record:
            command.append("--require-record")
        result = self.run_cli(command, json.dumps({
            "hook_event_name": event, "session_id": session_id, "stop_hook_active": active,
        }))
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_current_evidence_allows_completion_but_edit_requires_reverification(self):
        self.mark_passed()
        code, report = self.audit()
        self.assertEqual(code, 0)
        self.assertTrue(report["complete_eligible"])
        self.assertEqual(self.stop(), {})
        self.artifact.write_text("<h1>Changed</h1>", encoding="utf-8")
        code, report = self.audit()
        self.assertEqual(code, 1)
        self.assertEqual(report["gaps"], [{"id": "preview", "status": "stale"}])

    def test_reports_each_kind_of_missing_evidence(self):
        self.record["requirements"] += [
            {"id": outcome, "criterion": "Verify this result", "result": {"outcome": outcome}}
            for outcome in ("failed", "skipped", "assumed", "passed")
        ]
        code, report = self.audit()
        self.assertEqual(code, 1)
        self.assertEqual(
            [gap["status"] for gap in report["gaps"]],
            ["omitted", "failed", "skipped", "assumed", "unverified"],
        )

    def test_changed_criterion_invalidates_evidence_and_exclusion_needs_provenance(self):
        self.mark_passed()
        self.item["criterion"] = "Preview the case with voice control"
        self.assertEqual(self.audit()[1]["gaps"][0]["status"], "stale")
        self.item["scope"] = "deferred"
        self.assertEqual(self.audit()[1]["gaps"][0]["status"], "unconfirmed_exclusion")
        self.item["scope_ref"] = "user explicitly deferred voice-control preview"
        self.assertEqual(self.audit()[0], 0)

    def test_stop_requests_at_most_one_continuation_and_allows_blocked_or_cancelled(self):
        self.save()
        output = self.stop()
        self.assertEqual(output["decision"], "block")
        self.assertIn("preview (omitted)", output["reason"])
        self.assertNotIn("decision", self.stop(active=True))
        for intent in ("partial", "blocked"):
            self.record["intent"] = intent
            self.save()
            self.assertIn("preview (omitted)", self.stop()["systemMessage"])
        for intent in ("active", "cancelled"):
            self.record["intent"] = intent
            self.save()
            self.assertEqual(self.stop(), {})

    def test_missing_or_invalid_records_never_confirm_success_or_load_other_sessions(self):
        self.save()
        self.assertIn("no task record", self.stop(session_id="session-2")["systemMessage"])
        self.assertIn("unsupported", self.stop(session_id="../session-1")["systemMessage"])
        self.assertIn("unsupported", self.stop(event="SessionEnd")["systemMessage"])
        self.record_path.write_text("{", encoding="utf-8")
        self.assertIn("invalid", self.stop()["systemMessage"])

    def test_start_supplies_session_file_and_required_record_retry_is_bounded(self):
        result = self.run_cli(["start", str(self.root)], json.dumps({
            "hook_event_name": "SessionStart", "session_id": "session-1",
            "transcript_path": "unknown-and-unused",
        }))
        self.assertIn(str(self.record_path), json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])
        self.assertFalse(self.record_path.exists())
        self.assertEqual(self.stop(require_record=True)["decision"], "block")
        self.assertNotIn("decision", self.stop(active=True, require_record=True))

    def test_refuses_unsafe_artifact_paths_without_reading_contents(self):
        for path in ("../outside.txt", ".env.local", ".git/config"):
            with self.subTest(path=path):
                self.record["artifacts"] = [path]
                self.assertFalse(self.audit()[1]["complete_eligible"])
                self.assertIsNotNone(self.audit()[1]["snapshot_error"])

    def test_unresolvable_artifact_is_reported_as_a_snapshot_error(self):
        with patch.object(Path, "resolve", side_effect=RuntimeError("symlink resolution failed")):
            report = closeout.audit(self.record, self.root)
        self.assertFalse(report["complete_eligible"])
        self.assertEqual(report["snapshot_error"], "could not resolve a closeout path")

    def test_json_decoder_depth_error_is_reported_as_an_invalid_record(self):
        self.save()
        event = {"hook_event_name": "Stop", "session_id": "session-1", "stop_hook_active": False}
        with patch.object(json, "loads", side_effect=RecursionError):
            output = closeout.stop_hook(event, self.root, self.root)
        self.assertIn("invalid or unreadable task record", output["systemMessage"])


if __name__ == "__main__":
    unittest.main()
