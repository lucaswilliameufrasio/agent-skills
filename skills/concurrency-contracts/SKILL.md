---
name: concurrency-contracts
description: >-
  Specify and test concurrent operation safety and progress. Use for races,
  stale reads, lost updates, starvation, linearizability, eventual consistency,
  and deterministic interleaving tests.
---

# Concurrency contracts

Start from a caller-visible outcome that can go wrong under overlap. Scope the
contract by operation, resource or key, authority, and observer. Name what a
successful response means and which reads, updates, timeouts, retries,
cancellations, and failures the contract covers.

## Choose the guarantee

- **Safety:** Write the invariant or sequential rules, with inputs, states,
  outputs, effects and allowed conflicts. “At most one successful claim of
  this tool” is a safety property. Distinguish an atomic update at one store
  from the guarantees across its caches, replicas, and external effects.
- **Linearizability:** Use when each covered operation must appear to take
  effect at one point between invocation and response, consistent with the
  sequential spec and real-time precedence. Operations that overlap can be
  ordered either way if the spec permits; a read started after a successful
  write returns cannot observe pre-write state unless an intervening operation
  accounts for it. Identify a candidate commit point and the scope of any
  authoritative reads. A transaction, lock, or successful load test alone does
  not prove this property. A timed-out write may have taken effect; specify
  how to reconcile an unknown outcome.
- **Eventual consistency:** When stale views are acceptable, say where,
  what should converge once writes stop and communication recovers, and how
  to reconcile conflicts. Specify bounded staleness or read-your-writes only
  if required and supported. Keep stronger safeguards at authority boundaries
  that need them, such as preventing double claims.
- **Liveness:** Name what must eventually advance (some operation, each
  admitted operation, or a particular key) and under what assumptions:
  scheduling fairness, dependency recovery, availability, bounded intake,
  and cancellation. A deadlock-free system can still starve one caller.
  State whether progress means success or an allowed terminal result. If a
  deadline is required, specify what happens on expiration separately from
  eventual progress.

## Verify at the contract boundary

1. Record a history of invocations and responses with operation IDs, arguments,
   outcomes and observable effects. Use an ordered trace, or capture only
   precedence you can establish across clocks. Preserve unresolved operations
   in the history; elapsed client wait alone cannot classify remote effects.
2. Force schedules with barriers, explicit steps or a controllable clock:
   overlap competing writes, observe a read after a completed write, or pause
   work just before commitment and induce a relevant failure. Avoid sleeps as
   the only proof of overlap. Exercise actual adapters locally when qualifying
   an implementation. Compare short histories against a sequential reference
   or enumerate allowed outcomes for a tightly scoped scenario.
3. Assert the interleaving or event occurred before checking results. Keep
   a negative control that violates the property under the same schedule.
   For progress, exercise a named caller under the assumptions, including
   contention or recovery, and verify its allowed terminal result. A bounded
   run can exhibit a failure or support a specific scenario; it cannot prove
   liveness or linearizability for all schedules.

Report the chosen guarantee, scope, assumptions, covered schedules, evidence
and what remains unproven. Use `resilient-async-workflows` for delivery and
retry lifecycles, `runtime-configuration-and-policy` for versioned
publication, and `testing-standard` for test policy.

## Local synthetic case

Two callers both see a tool as available before either completes a claim. The
authoritative claim must permit a single winner; a read begun after both
responses must show that winner. The browse list may be eventually consistent
and display “availability last checked,” while the claim still uses the
authoritative state. A losing caller gets a conflict; that is a terminal
result and does not promise a future successful reservation.

From the repository root, run
`python3 skills/concurrency-contracts/evals/check_claim_schedule.py`. This
steps one overlapping history, checks a deliberately broken write path, and
rejects a history missing the competing operation. It is a simulator of the
example, not a checker for production code or arbitrary histories.
