---
name: verified-simplification
description: >-
  Simplify existing code with before and after behavior checks. Use only when
  the user explicitly asks to simplify, shrink or deduplicate code, such as
  “enxuga esse código” or “simplifica sem mudar o resultado”. Not for features,
  fixes or reviews.
---

# Verified simplification

Accept a reduction when you can show which maintenance burden disappeared
and which observable behaviors still hold. A valid outcome is leaving a
candidate alone.

## 1. Bound the work

Read project rules and inspect local changes. Protect other people's work.
For an audit, return candidates and verification plans without editing.
For implementation, identify the requested area, its entry points and the
behaviors the user singled out. For broad requests, group by capability and
work through independently verifiable slices. Track outstanding slices.

Treat named behaviors as required coverage. Omission alone gives no permission
to drop other features. Check external consumers, configuration, plugin
registration, old saved data and scheduled jobs before declaring code unused.
If a requested subset implies a breaking removal, confirm that scope first.
Keep bug fixes and new features separate from equivalence work.

## 2. Establish a reference before touching production code

Find semantic duplicates by tracing the same output field, persisted change
or event backwards through different callers. Rewrite each candidate mentally
as `preconditions → decision → effects`. Compare equivalent expressions across
languages and layers, including inverted guards and defaults. Check which
parts would change together under a concrete policy change. Two similar
loops can share a decision while requiring different failure handling.

For each affected entry point record a compact row:

`scenario | initial state + input | observable result + effects | check | before | after`

- Use existing contract tests where adequate. Fill gaps with characterization
  tests or a repeatable local probe through the public interface. Cover a
  normal case, a boundary that distinguishes similar paths and a failure.
- Observe what callers rely on: error type or exit code, output ordering,
  persisted state, emitted events and forbidden effects. For a retry, count
  writes. For a denial, assert that nothing was written.
- Run against the actual starting tree, including relevant uncommitted edits.
  Save expected results independently of the candidate. Use isolated fixtures
  and fake external effects. Reset state between runs. Fix clocks and seeds
  where useful; normalize only documented incidental differences.
- For each proposed merge, construct a distinguishing input: exact cutoff,
  missing versus empty, repeated ID, or a failure after one successful write.
  If two paths diverge, freeze each path's own result. Compare old and new
  versions of the **same** entry point. Never require different callers to
  produce identical results just to make consolidation convenient.
- Check sensitivity: would the check fail if the suspected redundant step
  vanished but mattered? Try a deliberately wrong result in an isolated probe
  when practical. A success status alone rarely tests the contract.

If the reference conflicts with the spec, fails inconsistently or cannot run,
record the evidence and leave that path untouched until resolved. Continue
independent, covered work. Never infer equivalence from two failed runs.

## 3. Reduce one source of complexity at a time

Start with a specific claim, such as “both routes encode the same rounding
rule” or “this private wrapper only forwards a call.” Look for a counterexample:
different rounding dates, exception translation, retries, cleanup, permissions
or a transaction boundary. Keep the distinction if it matters.

Prefer deleting a proven redundant step, deriving duplicate state or merging
one shared decision. Preserve public entry points where callers depend on
them. Avoid replacing straightforward branches with a configurable framework.
For changes primarily about module ownership and dependency direction, use
`untangle-codebase` if available. For a finding from `redundancy-review`,
recheck both cited locations at the current revision before editing. A review
alone grants no permission to change code.

After each edit replay the same inputs, expectations and comparison rules.
On a mismatch, isolate the first differing observation. Repair the candidate
or undo only your own affected edits and rerun. Never refresh the baseline,
loosen assertions or remove tests to accept a difference. If the check itself
was wrong, correct it against the original implementation and restart the slice.

## 4. Close with evidence

Run the broader project checks. Compare the maintenance cost before and after:
count independent rule definitions, state copies or steps a caller must take.
Include new helpers and dependencies in the accounting. Reject reductions that
only move complexity, obscure intent or violate required performance budgets.
Report accepted changes, retained distinctions, checks and uncovered cases.
Limit equivalence claims to the scenarios actually exercised.

For a reduction request, give a compact measured comparison where available:
production lines added/deleted separately from tests, independent definitions
of the targeted rule, and branches or indirections on the affected path.
Count moved logic and inspect new files. Explain a larger diff when it buys
a single owner or protects behavior. Report token usage only from recorded
usage for comparable runs; source lines cannot establish model cost.
Where available, use `testing-standard` for the full project gate and
`task-completion` to distinguish verified slices from pending work.

### Example: two importers

Two importers trim fields and parse the same row format. One skips duplicate
IDs; the other rejects the batch. Replay `[A, A]` against empty storage:
the first must leave one row, the second must report the duplicate and leave
zero. Also compare a valid batch and a malformed final row. Share parsing
only if the checks agree for that step. Keep the commit policies visible.
A test comparing just the first parsed row would miss a partial write.
