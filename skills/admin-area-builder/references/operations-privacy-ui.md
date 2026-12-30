# Operations, privacy, UI, and evidence

## Domain modules

Split the admin area by cohesive domain capability, not by widget or table. Each
module owns its routes/screens, commands/queries, validation, permissions,
audit, metrics, and tests. Reuse shared contracts for session, scope, audit, and
errors instead of copying rules. Separate routine operations from
configuration, maintenance, and destructive actions, and make each screen's
primary intent obvious.

## Real metrics and deduplication

Every dashboard number must trace to a real query or event stream. Record its
source, window, timezone, scope, refresh/freshness, and whether it is exact or
estimated. Do not hardcode placeholder values or treat a successful write as
proof of a downstream count.

Avoid double counting from joins, retries, webhooks, or duplicate events. Use
stable event/entity keys and idempotency or deduplication in the query or
pipeline; reconcile totals against the source and scope by tenant. Show loading,
empty, stale, partial, and unavailable states. Test with known synthetic
fixtures, including duplicate events and out-of-window records.

## LGPD and privacy

Minimize personal data, restrict sensitive fields by role, mask or redact in
lists, logs, exports, analytics, URLs, and errors, and keep secrets out of all
of them. Support access, correction, export, and deletion workflows with an
auditable path, and define retention. Do not invent legal bases, consent text,
or retention periods; ask for unresolved policy decisions. Use synthetic data
in fixtures, screenshots, and evaluation evidence. Keep audit retention and
personal-data deletion requirements explicitly reconciled.

## Operational readiness

Cover health/readiness, expand/contract migrations with rollback/forward plan,
backup and restore verification, least-privilege runtime access, timeouts and
rate limits, idempotent jobs with bounded retries and dead-letter handling,
metrics/logs/traces, runbooks, rollout/rollback, and admin offboarding.
Bootstrap and recovery must not depend on the service being recovered.

## Responsive and accessible UI

Verify keyboard navigation, focus visibility, accessible names, contrast,
touch targets, zoom/narrow viewports, and no hidden primary actions. Tables need
a usable small-screen presentation (for example scrollable regions or card
rows) without losing actions or context. Cover loading, empty, validation,
permission-denied, conflict, success, and failure states; handle session expiry
and step-up without silent data loss. Use the project's design system and
`accessibility-gate`; do not introduce a new palette or component kit.

## Concurrency and validation

Server-side validation is authoritative. Use optimistic concurrency
(version/revision or conditional write) for editable records, unique constraints
for invariants, and idempotency keys for retried commands. Stale edits conflict
instead of overwriting. Test concurrent setup redemption, invite revoke versus
accept, last-admin changes, duplicate metric events, bulk partial failures, and
simultaneous edits on the same record using real local persistence where
available.

## Evidence plan

Map each acceptance criterion to automated tests, request/trace evidence,
screenshots or interaction checks, and local command output. Include negative
paths: unauthorized, cross-tenant, last-admin, expired/rotated/replayed setup
and invites, duplicate metrics, stale concurrent edits, and denied sensitive
actions. Report what ran, what did not, and why. A green build or endpoint list
is not acceptance evidence. Redact logs, use synthetic data, and state that a
review-only request did not modify the repository.
