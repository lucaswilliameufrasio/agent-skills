---
tags: [skill-creator, implementation]
max_turns: 24
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Finance needs a payout preview in the merchant dashboard. Implement preview(account, orders) in dashboard.py returning the total cents the next payout would credit for that merchant. Add regression tests and run them. Keep the existing dashboard working.

Input files: dashboard.py, transfers.py, ledger.py, test_dashboard.py
