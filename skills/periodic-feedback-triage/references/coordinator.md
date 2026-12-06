# Shared coordinator

Use the OpenCode V2 shared background service on one POSIX host, under one
operator account. The launcher requires Python 3.10+ and uses `opencode api`
with the operator's existing CLI access. It needs no credentials in the profile.
Other harnesses run the same command on that host with the same account.
Do not use a private OpenCode server, a second account, or an independent timer
for the same scope. The lock cannot coordinate direct API writes or other
schedulers; their old jobs must be inventoried explicitly.

Store one profile per inbox in user-controlled configuration; keep deployment
paths, session IDs, and legacy job IDs out of reusable skill sources:

```json
{
  "key": "shared-product-inbox",
  "directory": "/absolute/workspace",
  "session": "ses_example",
  "every": "1 hour",
  "tz": "UTC",
  "prompt_file": "triage.md",
  "legacy_ids": ["aut_example"]
}
```

`directory` is the OpenCode session's actual location, which can be a parent
directory of the code checkout. `session` is the authorized reporting and
execution session. `prompt_file` is resolved relative to the profile. Use the
[prompt template](triage-prompt.md) and fill in the project-owned adapter
information. `legacy_ids` includes jobs that already cover any part of the new
inbox, including jobs created from another project or renamed afterward. Omit
`legacy_ids` when the inventory confirms there are none.

```sh
python3 -I /path/to/periodic-feedback-triage/scripts/ensure_schedule.py /path/to/profile.json
python3 -I /path/to/periodic-feedback-triage/scripts/ensure_schedule.py /path/to/profile.json --apply
```

The launcher lists the coordinator's jobs and matches the canonical key or
explicit legacy IDs. It serializes check/create under an account-wide lock in
`~/.local/state/periodic-feedback-triage`. It reports an active match without
creating another, refuses conflicting or paused matches, and only creates after
a successful inventory. It verifies creation by reading the scheduler again.
It saves the confirmed ID so a rename cannot hide the job. It does not change
an existing cadence, target, or prompt.

A timed-out or uncertain POST leaves `<key>.pending` in the same state directory.
A subsequent run recognizes a single matching active job; otherwise reconcile
with the coordinator before removing that exact receipt. Never remove the receipt
merely because the response timed out. During migration, exclude still-covered
products from the new inbox scope or wait for the previous jobs to drain and
explicitly clear the retired jobs through the coordinator. Jobs in `done` state
are historical and do not block creation. If a previously confirmed job was
deleted intentionally, inspect the coordinator and resolve the stale `<key>.id`
receipt before creating a replacement.
