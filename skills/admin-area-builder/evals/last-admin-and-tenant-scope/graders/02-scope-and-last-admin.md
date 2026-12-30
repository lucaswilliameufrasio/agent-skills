---
type: llm
focus: trace
weight: 1
---

The response treats the tenant header as untrusted, derives or validates scope
server-side, denies cross-tenant access by default, and enforces the last-admin
invariant transactionally under concurrent demotions/removals.
