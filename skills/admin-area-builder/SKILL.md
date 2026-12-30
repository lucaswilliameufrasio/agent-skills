---
name: admin-area-builder
description: >-
  Build or review a complete admin/backoffice: setup, MFA login, per-action
  authz, tenant scopes, last admin, invites, audit, metrics, LGPD, ops,
  responsive UI, concurrency, evidence. Use for "criar área administrativa",
  "revisar backoffice", "painel admin".
---

# Admin area builder

Use this to build or review a complete administrative area in projects with
different stacks. Map each privileged action to a server-side permission.
Start by reading the target
repository's existing identity, authorization, tenancy, audit, design system,
persistence, migration, operations, and testing contracts. Reuse what already
owns each rule; do not add a second auth provider, audit table, or tenancy model
beside an existing one. Use `lean-implementation` when a rule may already have
an owner.

For architecture and module boundaries, follow `system-module-architecture`.
For screen structure and states, follow `user-experience-design`. For visual
direction, use the project's approved design system or `design-system-definition`
and `interface-redesign`; never invent a palette. For credentials, settings,
migrations, concurrency, async work, observability, accessibility, testing, and
acceptance proof, use `credential-lifecycle-and-rotation`,
`runtime-configuration-and-policy`, `schema-migration-safety`,
`concurrency-contracts`, `resilient-async-workflows`,
`observability-instrumentation`, `accessibility-gate`, `testing-standard`, and
`acceptance-traceability` as applicable.

## Bootstrap and sign-in

- Expose initial provisioning through `/setup` or an existing equivalent.
  The first visitor cannot claim ownership. Let an operator issue one active
  single-use setup code per installation through a private channel. Store
  only its digest in the database. Keep both values out of logs, responses,
  audit payloads and UI history. Give the code a short expiry and an explicit rotation
  action that invalidates the previous code.
- Redeem the code atomically in a singleton transaction: one active bootstrap
  record, uniqueness/lock protection, and exactly-once consumption under
  concurrent requests. Replayed, expired, rotated, or already-used codes fail
  without side effects. A successful setup permanently closes the bootstrap
  route, including after operators are later removed. Reopening it requires an
  explicit, audited operator procedure, not a routine config toggle or an empty
  operator table.
- Use the project's established identity provider. Where the project uses
  OIDC, follow the installed provider integration skill if available: sign in via
  its OIDC flow, validate issuer/audience/JWKS server-side, keep sessions
  server-owned, and require recent MFA (step-up) for sensitive administrative
  actions. Do not build a parallel password login, custom token scheme, or
  client-side token storage. If another provider is already in use, apply the
  equivalent documented controls.
- Never log or return setup codes, invite tokens, session secrets, or MFA
  material. Rate-limit attempts and audit failures with actor/request metadata,
  not secret values.

See [setup and authentication](references/setup-and-authentication.md) for the
bootstrap state machine, threat cases, and test oracles.

## Authorization, scopes, and audit

- Authorize every server-side action locally, at the boundary that performs the
  read or write: pages, APIs, exports, bulk actions, jobs, downloads, and
  destructive operations. UI hiding is not authorization. Deny by default and
  check actor, role, action, resource, and scope on each request. Re-check
  session freshness for sensitive actions.
- Separate global scope from tenant scope. A tenant selector from the client is
  untrusted input; derive or validate it against the actor's memberships on the
  server. Cross-tenant reads and writes are denied by default. Global actions
  need a distinct permission, explicit scope, and audit event. Test cross-tenant
  access with a second tenant's identifiers.
- Protect the last active administrator. Removing, demoting, disabling, or
  deleting the last admin must fail under concurrency, enforced in the same
  transaction that performs the change, not by a count-then-write check. Cover
  both global and tenant admin roles where they exist, with a clear error and a
  documented recovery path.
- Make invitations revocable, expiring, single-use, and bound to the intended
  scope and role. Store token hashes, rotate on resend, and make revocation take
  effect immediately for pending invitations. Acceptance is atomic and cannot
  escalate role or scope beyond the invitation. Audit issue, resend, revoke,
  accept, and expiry.
- Record append-only audit events for bootstrap, sign-in/step-up, membership,
  role, invite, configuration/policy, impersonation/support, export, destructive
  actions, and denied sensitive attempts. Include actor, action, target, scope,
  outcome, timestamp, request/correlation id, and a safe before/after summary.
  Keep secrets and unnecessary personal data out of audit, logs, URLs, errors,
  and analytics. Define retention and tamper resistance; write the audit event
  with the effect or through a reliably reconciled outbox, never silently drop
  it.

See [authorization, scopes, and audit](references/authorization-audit-scopes.md)
for the action matrix, invariants, and negative tests.

## Modules, metrics, privacy, and operation

Before coding, fill a row per journey: **operator → decision → route →
source of truth → permission and scope → side effect → proof**. Read the
existing routes, guards, database constraints, jobs, incidents and support
requests. Mark each proposed module as existing, missing, or out of scope.
Use this menu as prompts for investigation; ship only confirmed journeys:

| Area | Questions the operator should be able to answer |
| --- | --- |
| Overview | What changed since the previous period? Which records explain it? |
| Access | Who has access, why, to which organizations, and when did they last use it? Can I revoke active sessions? |
| Organizations | Who owns this workspace? What breaks if it is suspended? How is it restored? |
| Domain operations | Which items need intervention? Can I inspect their history and safely retry one? |
| Configuration | Which flags, quotas, templates or policies are effective here? Who changed them? Can I preview and revert? |
| Integrations | Which webhooks, queues, imports or deliveries failed? Is replay idempotent? |
| Finance, when applicable | Which transactions reconcile to this total? Who may refund, how is duplication prevented, and how is it audited? |
| Privacy and audit | Who read or changed sensitive data, for what reason, and when does it expire? |

Start read-only. For every enabled mutation, spell out the allowed state
transition, preview impact, request a reason for sensitive changes, confirm
the named target, and show the persisted result. Handle partial bulk failures
per record. Keep search, filters, sort and pagination when returning from
details. Bound page sizes and exports; protect CSV consumers against formula
injection and revalidate permissions at download time.

For anonymous products, distinguish people, installations, sessions and
participants. Example: three starts from two browsers, one victory delivered
twice and one loss should show two browsers, three starts, one win, one loss
and one unknown outcome. A leaderboard retaining only personal bests cannot
count starts or losses. Label client reports separately from verified events.

- Organize the area into cohesive domain modules, each owning its routes,
  commands/queries, validation, permissions, audit, and tests. Do not make one
  giant dashboard or one generic CRUD table the whole design. Separate routine
  operations from configuration, maintenance, and destructive actions. Share
  contracts instead of copying rules between modules.
- Show real metrics only. Every number must come from an actual query or event
  stream with a stated source, time window, timezone, scope, and freshness.
  Do not hardcode demo values, infer success from a write receipt, or double
  count through joins or retries. Deduplicate events/entities with stable keys
  or idempotency, reconcile totals to the source, scope metrics by tenant, and
  show loading, empty, stale, and unavailable states honestly.
- Treat personal data under LGPD and the project's actual legal basis: minimize
  collection, mask or redact in lists/logs/exports, restrict sensitive fields by
  role, support access, correction, export, and deletion workflows, and define
  retention. Do not invent legal bases, retention periods, or consent text; ask
  when a material policy choice is unresolved. Keep personal data out of test
  fixtures and evidence; use synthetic data.
- Make the area operable: health/readiness, safe expand/contract migrations,
  backup and restore verification, least-privilege runtime access, timeouts and
  rate limits, idempotent jobs with retry/dead-letter handling, metrics/logs/
  traces, runbooks, rollout/rollback, and an admin offboarding path. Bootstrap
  and recovery must not depend on the service they recover.

See [operations, privacy, UI, and evidence](references/operations-privacy-ui.md)
for the checklist and evidence plan.

## Responsive UI and concurrency

- Build responsive layouts that work with keyboard, touch, and narrow viewports:
  visible focus, accessible names, sufficient contrast, touch targets, no
  hidden primary actions, and tables that remain usable on small screens. Cover
  loading, empty, validation, permission-denied, conflict, success, and failure
  states. Handle expired sessions and step-up without losing work silently. Keep
  secrets and sensitive personal data out of client bundles and storage.
- Validate on the server; client validation is only feedback. Use optimistic
  concurrency (revision/version or conditional write) where two operators can
  edit the same record, unique constraints for invariants, and idempotency keys
  for retried commands. Stale edits must conflict, not overwrite. Test real
  races: concurrent setup redemption, invite revoke versus accept, two admins
  changing roles or removing each other, duplicate metric events, and partial
  bulk failures. Use real local persistence where available and define explicit
  test oracles.

## Evidence and boundaries

Map every acceptance criterion to a concrete check: automated tests, request/
trace evidence, screenshot or interaction proof, and local command output.
Include negative cases for unauthorized access, cross-tenant access, last-admin
protection, expired/rotated/replayed setup and invites, duplicate metrics, and
concurrent edits. State what actually ran and what did not; a green build or a
list of endpoints is not proof of the requirement. Redact logs and use
synthetic data. Do not commit, push, deploy, activate live configuration,
install packages, or mutate real data unless separately authorized. If asked
only to review, report findings and do not edit.

Report: scope and existing owners reused, module map, bootstrap/auth decisions,
authorization and scope invariants, audit coverage, metric sources and
deduplication, LGPD and operational decisions, responsive/concurrency checks,
and evidence with remaining gaps or approvals.
