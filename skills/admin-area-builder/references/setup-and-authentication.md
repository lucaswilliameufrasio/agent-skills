# Setup and authentication

Use this reference when designing or reviewing the bootstrap path and admin
sign-in. Adapt names and storage to the target stack; preserve the invariants.

## Bootstrap model

Keep one durable bootstrap record (or equivalent singleton row) that owns the
closed/open state, setup code hash, expiry, rotation counter, and consumption
timestamp. The route is available only while the project is genuinely unclaimed
and that record allows setup.

Required invariants:

1. **Per-operator single-use code.** Generate a high-entropy code with a vetted
   random source, show it once through a secure channel, and store only a
   cryptographic hash with a slow/appropriate verifier. Never store or log the
   plaintext code.
2. **Expiry and rotation.** Codes expire after a short, configured window.
   Rotating a code invalidates the previous hash immediately. Rate-limit
   redemption attempts and record failures without the submitted code.
3. **Singleton transaction.** Redemption verifies hash, expiry, open state, and
   unused state and marks the code consumed in one transaction protected by a
   uniqueness constraint or row lock. Two concurrent redemptions must produce
   one success and one conflict; a lost response must not allow replay.
4. **Permanent close.** A successful setup permanently closes the bootstrap
   route. It stays closed even if all operators are later removed, disabled, or
   deleted. Do not reopen it automatically when the admin table is empty or via
   an ordinary feature flag. An explicit recovery procedure must be separately
   authorized, audited, and documented.
5. **No default credentials.** Do not ship a default admin password, predictable
   setup code, seed account, or unauthenticated "create first admin" endpoint.

State machine: closed -> open (explicit provisioning) -> consumed/closed.
Rejected transitions: consumed -> open, expired/rotated -> accepted,
concurrent redeem -> two successes.

## Sign-in and recent MFA

Use the project's existing identity provider rather than inventing another
authentication protocol. Follow the installed identity provider integration
skill if available. In general:

- Complete OIDC authorization code with PKCE through a server-owned callback;
  validate state/nonce, issuer, audience, signature, and key set.
- Keep sessions server-owned with secure, http-only, same-site cookies or the
  provider's documented session mechanism. Do not place access/refresh tokens in
  browser storage.
- Require recent MFA or step-up for sensitive actions (bootstrap, role changes,
  invite revocation, destructive operations, exports, policy publication). A
  valid session alone is not enough when the action needs fresh assurance.
- Reject stale, replayed, wrong-audience, or wrong-issuer tokens. Handle logout,
  revocation, and session expiry with a safe return to sign-in.

If the project does not use OIDC, apply equivalent documented controls with its
provider. Do not install a provider or change the auth stack without
authorization.

## Review checks and test oracles

- Two simultaneous setup redemptions: exactly one succeeds; the other gets a
  clear consumed/conflict error.
- Expired, rotated, malformed, and replayed codes fail with no operator or
  session created.
- After setup succeeds, the route returns closed/not-found even if operators are
  removed later; only the documented recovery path can reopen it.
- Setup codes, invite tokens, and session material never appear in logs,
  responses, audit payloads, or UI history.
- Sensitive actions require recent MFA; an old session or a session without MFA
  is denied and audited.
- Provider failure or missing configuration shows an explicit unavailable state,
  not a fallback login or bypass.
