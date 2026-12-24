---
name: lean-implementation
description: >-
  Use before writing code for features, endpoints, scripts, helpers or bug
  fixes, including “implementa”, “adiciona” and “corrige”. Find existing
  business rules and prevent duplicate logic and speculative layers.
---

# Lean implementation

Keep the next change easy to make. A useful test: if a business rule changes
tomorrow, where would someone edit it, and what could they forget?

## Before editing

1. Name the requested outcome with one concrete input and result. Identify a
   failure or boundary that would make an apparently working solution wrong.
   Keep this mental for routine edits. Respect analysis-only requests.
2. **Before the first write**, search the available project for an existing
   solution. Start from the nearest caller and follow it to the effect.
   Search again by an observable clue: a stored column, error code, response
   key, event or boundary value. Include background jobs and other entry
   points. Read the candidate and its tests; matching names alone are weak
   evidence. For a new project follow its required scaffold and check the
   generated facilities. With only a snippet, state the search limit.
3. Find who already decides the rule. For a bug, reproduce it there. For a
   feature, identify the smallest missing decision or effect. If configuration
   or an existing call already delivers the outcome, verify that path first.

For a nontrivial change, be able to name the existing `file:symbol`, what
it guarantees and the missing behavior. If no candidate fits, identify
the mismatch. Do this in the working context; skip a separate design document.

### Detect disguised duplicates

Compare inputs, decisions and observable effects side by side. A SQL `CASE`,
a UI predicate and a worker's early return may encode the same eligibility
rule with opposite polarity. Check tenant scope, units, rounding, missing
values, time boundaries and who may see the result. Reuse the authoritative
decision at a safe boundary. Keep enforcement on the server even when the
client previews it. Avoid coupling packages through private imports.

If the only implementation mixes the rule with I/O, extract just the shared
decision where both callers can reach it. Keep caller-specific effects local.
When extraction would expand scope or change contracts, explain the constraint.

## Choose what to share

| Evidence | Action |
| --- | --- |
| Two callers must always agree, including on failures | Put the decision in one place and exercise both callers. |
| Same calculation today, different policy owners or lifetimes | Keep the policies separate. Share only a stable operation if useful. |
| A value is completely determined by existing state | Derive it when needed. Store a snapshot when history must survive later changes. |
| A proposed layer only forwards arguments | Call the existing operation directly unless the layer enforces a real boundary. |
| An option has no current consumer | Leave it out. Revisit when a caller needs a different result. |

Try the proposed abstraction against the actual call sites. If callers need
flags to undo each other's defaults, move those choices back to the callers.
A single caller can still justify isolation for transactions, resource cleanup,
authorization, platform integration or an independently testable policy.

## Implement and check

- Follow the project's dependency direction. Keep parsing near input, policy
  with its owner and writes visible. Preserve distinctions such as missing,
  empty, zero and false. Avoid maintaining a second copy of canonical data.
- Prefer a supported project or platform facility. For tricky formats or
  security-sensitive work, use a maintained implementation. Explain any new
  dependency by the concrete requirement existing tools cannot meet.
- Exercise the requested result and the failure case. For a fix, show the
  regression check failing before and passing after where feasible. Check
  existing consumers of changed shared code and run required project checks.
- Review the diff as a future maintainer. For every new decision, ask:
  **if the policy changes, does updating its owner fix every caller?**
  Where practical, vary the owner in an isolated test and observe the new
  path. Matching outputs today can hide a copied formula. Trace each new
  service, interface, flag or dependency to a current responsibility.
- Inspect the diff for avoidable work: remove unused paths you introduced,
  unrelated edits and redundant conversions. Keep clear names, types,
  diagnostics and safeguards. Recheck after edits. Stop when the task is met.

Report the observable change, checks run and remaining uncertainty. Mention
a design choice only when it affects future use or maintenance.

When available, apply `explicit-code-style` to new code and `testing-standard`
to verification. For a separate review, give `redundancy-review` the diff
and its base. Keep unrelated cleanup out of the feature. Use `task-completion`
to report what shipped and what remains unverified. These companions are optional.

## Example: add a download

The list endpoint already scopes records to the current account, filters them
and returns one page. The requested CSV includes **all matching records**.
Reuse the scoped filter before pagination, preserve ordering and stream rows
through the platform CSV writer. Calling the paginated endpoint once silently
loses data; copying its query risks dropping the account restriction.

Check with a second page, a foreign account and a field containing a comma.
One format needs no exporter registry. A request to clean up the entire
existing export subsystem is a separate refactoring task.
