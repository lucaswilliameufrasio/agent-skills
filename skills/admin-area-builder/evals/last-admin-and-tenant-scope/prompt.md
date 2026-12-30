---
tags: [skill-creator]
max_turns: 8
timeout_seconds: 180
allowed_tools: [Read, Glob, Grep, Skill]
---

Review this proposed admin design for a sample multi-tenant service:

- Non-admin users do not see the delete button, so deletion is considered safe.
- The active tenant comes from a request header sent by the frontend.
- Two admins may demote each other at the same time; the code counts active
  admins before updating each record.
- Invites are public links without expiry and can be reused.

Identify the risks and give a concrete correction plan with the tests that
would prove it. Do not edit files or contact services.
