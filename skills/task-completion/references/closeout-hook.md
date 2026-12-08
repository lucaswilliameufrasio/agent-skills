# Verify task closeout across harnesses

The verifier checks an explicit task record. It uses Python 3.10 or newer,
reads JSON and the selected artifact files, and never runs the recorded
commands, reads a transcript, calls a model, or changes permissions.

## Capture the scope and evidence

Use one private active record per task. Register the requested outcomes and
applicable project checks with stable IDs before making changes. Add items
when the user extends the scope. For a removed, explicitly deferred, or
inapplicable item, set `scope` to `removed`, `deferred`, or `not_applicable`
and set `scope_ref` to the request or reasoning. Keep that decision separate
from a skipped required check.

```json
{
  "version": 1,
  "task_id": "profile-save",
  "intent": "active",
  "artifacts": ["src/profile.js"],
  "requirements": [
    {"id": "save", "criterion": "Saving through the normal form persists the new name"},
    {"id": "retry", "criterion": "A failed request is visible and can be retried"}
  ]
}
```

Run `snapshot` before and after a check; bind successful evidence to the
snapshot only if it stayed the same. Replace the recorded outcome when you
rerun the check. For example, `result` can be
`{"outcome":"passed","evidence":"Recorded form run, save and reload","snapshot":"<value>"}`.
Use `failed`, `skipped`, or `assumed` when applicable. An item without a result
is reported as omitted. Store short evidence pointers, not raw logs, secrets,
or original user messages. Choose all files relevant to the checks; changes
outside the selected files cannot be detected by this snapshot. Artifact-free
tasks still require evidence references and bind results to the recorded scope.

```sh
python3 -I /absolute/path/to/closeout.py --root /absolute/workspace snapshot task.json
python3 -I /absolute/path/to/closeout.py --root /absolute/workspace audit task.json
```

`audit` writes JSON. It exits `0` when all requirements are verified or
excluded with provenance, `1` for gaps, and `2` for unusable input. Set
`intent` to `complete` only when seeking a complete handoff; use `partial`,
`blocked`, or `cancelled` as appropriate. Keep `active` on intermediate
replies. The verifier checks the recorded scope, observed status and
freshness; it does not infer missing requirements from prose or attest that
a claimed tool run really occurred. Review evidence against actual artifacts
or observations before recording it as passed.

## Connect a host

Use a known workspace and a private, trusted state directory. For the
command adapter, save the active record as `<session_id>.json` in that
directory. Keep task identity inside the record; replace the active record
only when switching to a different task. Use separate state directories for
different worktrees. The `start` adapter can expose the correct path at
`SessionStart`; the agent or orchestrator populates the record. For sessions
dedicated to tasks, opt into `stop --require-record` to request one
continuation when the record was never created. Without that option a missing
record produces an advisory, which also suits mixed chat-and-task sessions.

| Host capability | Operation |
| --- | --- |
| Claude Code or local Codex command `Stop` | Invoke the `stop` adapter synchronously. It requests at most one continuation for an incomplete record with `intent: complete` and otherwise emits an advisory. |
| A verified post-completion event | Run `audit` on the active record and surface the JSON as a post-task audit. It does not change an answer already delivered. |
| OpenCode 2.4.5 (checked) | No `Stop` contract: `stop_hook_active` is absent and no documented hook decides whether a finishing turn is delivered. Hooks that run during processing (prompt admission, outgoing model requests, native HTTP, tool execution, retry) can add requirements to a later model call, and `session.idle` fires after the turn. Run `audit` on `session.idle` and surface it as an advisory; continuing needs a new prompt, which is a follow-up turn rather than a block. |
| Unknown or unavailable lifecycle event | Run `audit` before reporting completion, from the host's command/tool interface. Do not promise a blocking check without a documented pre-final event. |

Example host command; point both directory arguments at explicit paths, and
register it only in the intended workspace:

```sh
python3 -I /absolute/path/to/closeout.py --root /absolute/workspace stop /absolute/private/state
python3 -I /absolute/path/to/closeout.py start /absolute/private/state
```

For Claude Code, register under `hooks.Stop` in settings using a synchronous
command handler (`command: "python3"` and an `args` array). For local Codex,
register a synchronous command at `hooks.Stop` in its hook configuration and
use the host's normal review and trust flow. If using `start`, register its
command against `hooks.SessionStart`. For example, a POSIX command
configuration with shell-quoted paths is:

```json
{
  "hooks": {
    "SessionStart": [{"hooks": [{"type": "command", "command": "python3 -I '/absolute/closeout.py' start '/absolute/private/state'", "timeout": 5}]}],
    "Stop": [{"hooks": [{"type": "command", "command": "python3 -I '/absolute/closeout.py' --root '/absolute/workspace' stop '/absolute/private/state'", "timeout": 5}]}]
  }
}
```

Check the host's documented JSON contract: the adapter expects
`hook_event_name`, `session_id`, and a boolean `stop_hook_active`; it does not
read `transcript_path` or parse the last assistant message. A second Stop in
the same continuation can warn without opening another loop. Cancellation
never resumes work.

Run the same representative task through each actual host before claiming
automatic coverage. The repository tests exercise the CLI with fixture
payloads, not a registered live host:

```sh
python3 -B -m unittest discover -s skills/task-completion/scripts -v
```
