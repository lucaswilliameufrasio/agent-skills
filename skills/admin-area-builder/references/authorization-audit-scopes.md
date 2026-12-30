# Authorization, scopes, and audit

Authorize where the effect happens. Treat the UI as a convenience layer and
every request, job, export, and download as independently checked.

## Action matrix

For each administrative capability, record: actor role, action, resource,
scope (global or tenant), freshness/step-up requirement, audit event, and
denial behavior. Check at least:

- reads and lists, including search, filters, counts, and related records;
- creates, edits, deletes, bulk actions, imports, and exports;
- membership, role, invite, and ownership changes;
- configuration, policy, and feature changes;
- support/impersonation, credentials, and destructive maintenance.

Check object-level ownership on every record, not only route-level role. A
client-supplied tenant id, role id, or owner id is untrusted input. Derive the
scope from the authenticated actor's memberships or validate it server-side on
every request. Cross-tenant access is denied by default; global access needs a
distinct permission and produces a global-scope audit event.

## Last-admin invariant

The last active administrator for a scope (global or tenant) cannot be removed,
demoted, disabled, or deleted. Enforce the check in the same transaction as the
mutation with locking/conditional update or a database constraint; a separate
count followed by write loses under concurrency. Two admins removing each other
simultaneously must not leave the scope with zero active admins. Return a clear
conflict error and document the supported recovery path. Apply the invariant to
every path that changes admin status: single edit, bulk action, invite
acceptance, account deletion, and role sync.

## Invitations

- Bind each invite to the intended scope, role, and (where applicable) identity.
- Store only a hash of a high-entropy, expiring, single-use token; never expose
  the raw token in logs or list responses.
- Revocation takes effect immediately for pending invites. Resend rotates the
  token and invalidates the old one.
- Acceptance is atomic: a revoked, expired, already-accepted, or mismatched
  invite fails without creating or escalating access. Acceptance cannot grant a
  role or scope broader than the invitation.
- Audit issue, resend, revoke, accept, expire, and failed acceptance.

## Audit events

Write append-only events for bootstrap, sign-in and step-up, membership, role,
invite, configuration/policy, support/impersonation, export, destructive actions,
and denied sensitive attempts. Include actor, action, target type/id, scope,
outcome, timestamp, request/correlation id, and a safe before/after summary.
Redact secrets, tokens, passwords, setup codes, and unnecessary personal data.
Keep retention and tamper resistance explicit. Prefer writing the event in the
same transaction as the effect; when using an outbox or async writer, make
delivery durable and reconcile gaps instead of silently dropping events.

## Negative tests

- An authenticated user without the permission is denied on the server even
  when the UI would hide the action.
- A tenant admin cannot read, count, export, or mutate another tenant's records
  by changing ids or filters.
- Concurrent removal/demotion of the last two admins leaves one active admin.
- Revoked and expired invites fail; resend invalidates the old token; accepted
  invite cannot be replayed or escalated.
- Denied sensitive attempts produce an audit event without leaking the attempted
  secret or another tenant's data.
