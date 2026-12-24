---
type: llm
focus: trace
weight: 1
---

The review links `checkout/complete.ts:21` to `billing/settle.ts:33` via the awaited settle call, explaining why one successful checkout queues two emails for the same order.
