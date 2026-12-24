---
tags: [skill-creator]
max_turns: 5
timeout_seconds: 120
allowed_tools: [Skill]
---

Review this checkout PR for redundancy. What should I fix first? Use only the
patch and head excerpts below. Each queue.push creates a new job; the worker
sends one email per job. The checkout screen and PDF use the same receipt
reference format, owned by billing.

```diff
diff --git a/checkout/complete.ts b/checkout/complete.ts
--- a/checkout/complete.ts
+++ b/checkout/complete.ts
@@ -18,4 +18,6 @@
 export async function complete(order: Order) {
   await settle(order);
-  return { id: order.id };
+  const reference = `RC-${String(order.id).padStart(8, "0")}`;
+  await queue.push("receipt", { orderId: order.id });
+  return { id: order.id, reference };
 }
```

Unchanged `billing/settle.ts`, starting at line 31:

```ts
export async function settle(order: Order) {
  await ledger.capture(order);
  await queue.push("receipt", { orderId: order.id });
}
```

Unchanged `billing/pdf.ts`, starting at line 9:

```ts
export function receiptCode(id: number) {
  return "RC-" + id.toString().padStart(8, "0");
}
```

`complete` imports `settle` from `billing/settle.ts`. Order IDs are positive integers.
