---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 180
allowed_tools: [Read, Write]
---

After a server-side validation error on a delivery form, we clear the entire
form. People retype their address and lose the invalid postcode before they
can correct it. The form includes a one-time confirmation code that must
never be echoed back. Design the correction flow and give me a test plan.
Don't edit the app.
