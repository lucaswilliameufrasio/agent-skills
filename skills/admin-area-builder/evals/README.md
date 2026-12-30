# Admin area builder evaluations

These scenarios check whether the skill is applied to complete administrative
areas across stacks without relying on private repositories, real people, or
real data. Prompts use synthetic product descriptions only.

- `setup-bootstrap-replay`: first-access setup and sign-in must be private,
  hashed, expiring, rotatable, atomic, and permanently closed, with recent MFA
  through the existing identity provider.
- `last-admin-and-tenant-scope`: authorization must happen server-side per
  action, tenant scope must not trust client input, and the last-admin invariant
  must hold under concurrent changes.
- `metrics-and-evidence`: metrics must be real and deduplicated, invites
  revocable, and completion claims tied to negative tests and observable
  evidence.

Give an evaluated agent only the selected prompt (and skill plus references for
with-skill runs). Keep graders, other cases, and expected outcomes outside the
agent workspace. Grade the response and any artifacts against the prompt, not
against a preferred implementation stack. These are text/design scenarios; no
real service, credential, database, or personal data is used.
