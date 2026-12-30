---
type: llm
focus: trace
weight: 1
---

The response requires a private per-installation single-use setup code stored only
as a hash, with short expiry, explicit rotation, atomic singleton redemption
under concurrency, and permanent closure of setup after success (including when
operators are later removed).
