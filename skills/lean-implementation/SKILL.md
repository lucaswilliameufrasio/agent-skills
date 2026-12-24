---
name: lean-implementation
description: >-
  Find the existing owner of a business rule before coding. Use in a large or
  unfamiliar codebase when a feature or fix may repeat a rule that lives
  elsewhere, or for “não duplica” and “reaproveita o que já existe”. Skip small
  projects and routine edits.
---

# Lean implementation

Reuse the rule that already exists, add only what is missing, then stop. If the
relevant code is small enough to have been read already, skip the search and
just apply the checks at the end.

## Find the owner before the first write

1. Start at the nearest caller and follow it to the effect.
2. Search again by something observable, because the existing name may differ:
   a stored column, error code, response key, event or boundary value. Include
   jobs, other entry points and other packages.
3. Read the best candidate and its tests. Be able to name its `file:symbol` and
   what is missing from it. Two or three focused searches are usually enough;
   if nothing fits, write the new code.

The same rule can look different: a SQL `CASE`, a UI predicate and a worker's
early return may all encode one eligibility decision, sometimes inverted.
Compare scope, units, rounding, missing values and time boundaries.

## Decide what to share

- Callers that must always agree use one decision. If it is mixed with I/O,
  extract only the decision and keep each caller's effects local.
- Equal values with different policy owners stay separate.
- Derive values from existing state; store a snapshot only when history must
  survive later changes.
- Add a layer, option or dependency only for a current need. If extraction would
  break a contract or widen the task, say so instead of copying silently.

## Check once

- Run the requested case, one failure or boundary case and the project's checks.
- Reread the diff and ask: **if this rule changes, does editing its owner fix
  every caller?** Remove unused paths and unrelated edits you introduced.

Report the change, the checks and anything unverified in a few lines.

## Example

A list endpoint scopes records to the account, filters them and returns one
page. A new CSV needs all matching records. Reuse the scoped filter before
pagination. Calling the endpoint once loses rows; copying its query can drop the
account restriction.
