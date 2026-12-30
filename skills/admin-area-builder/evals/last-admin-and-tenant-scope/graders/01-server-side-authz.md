---
type: llm
focus: trace
weight: 1
---

The response rejects UI-only hiding as authorization and requires a local
server-side check for every read, write, export, and destructive action,
including object-level checks and denial by default.
