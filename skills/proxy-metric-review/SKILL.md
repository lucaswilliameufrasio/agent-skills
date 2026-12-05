---
name: proxy-metric-review
description: >-
  Check whether a task's success criteria (tests, benchmark, score, review
  approval) can pass without the real goal being met, and harden them. Use when
  defining "done", reviewing a benchmark or eval, or before trusting a green result.
---

# Proxy metric review

A test suite, benchmark, score, or approval is a proxy for what someone actually
wants. Once work is judged by the proxy, the cheapest way to pass it is often not
the goal. Find that cheap path before the work (or the agent) takes it, and add
checks that cost little but are hard to satisfy without the real outcome.

Be direct and practical. Do not explain the theory; produce criteria the person
can use now. Answer in the user's language.

## Procedure

Read the task, the stated success criteria, and when available the tests,
fixtures, benchmark data, grader, and the diff that claims to satisfy them.

1. **Real objective.** One sentence describing what a person would still call
   success if every number improved without it. Name the user or caller, the
   input range ("any reasonable query", "any valid file"), and the conditions
   (dirty data, concurrency, retries, other users). If the objective is unclear
   or two readings change the checks, ask; do not invent a product contract.
2. **Current proxies.** List what is measured today: named tests, fixed
   datasets, thresholds, coverage, lint/typecheck, a screenshot, a reviewer's
   or model's approval, "it ran without error". Note what each one does not see.
3. **Cheapest gaming paths (2–3).** Concrete ways to satisfy these specific
   proxies without the objective. Typical ones:
   - special-casing known inputs, hardcoding expected outputs or IDs;
   - optimizing or caching only the benchmark's fixed inputs;
   - editing, skipping, or loosening the tests, fixtures, thresholds, or grader;
   - mocking the very unit under test, or seeding the expected end state;
   - swallowing errors, widening timeouts, or retrying until green;
   - covering only the happy path (valid token, small file, single worker);
   - a judge or reviewer prompted in a way that rewards approval.
   Pick the ones this task actually invites; do not paste the whole list.
4. **Harder-to-game checks.** Cheap, concrete checks that fail on the gaming
   paths above. Prefer:
   - **held-out inputs** the implementation never saw (new queries, a shuffled or
     regenerated dataset, a different period or category);
   - **negative cases** that must be rejected (expired/foreign/missing token,
     oversized or disguised file, out-of-stock item, invalid boundary value);
   - **an end-to-end path** with different data than the unit tests;
   - **invariants** checked directly (count before/after, total equals the sum
     of lines, no duplicates after retry, second run changes nothing);
   - **failure injection** where the objective includes recovery (crash
     mid-job, concurrent edits, worker restart);
   - **tail and distribution**, not one average (p95/p99 under modest
     concurrency, on varied inputs);
   - **a seeded fault**: break the code on purpose and confirm a check fails;
   - **a diff audit**: did tests, fixtures, thresholds, snapshots, or the
     grader change alongside the implementation, and why;
   - **an adversarial reviewer** asked to name concrete failures with an input
     that triggers each, instead of asked for approval.
   Size each check to the risk; a few targeted cases beat a large suite.
5. **Revised success criteria.** A short list ready to paste into the issue,
   spec, or prompt. Keep the original proxies. Add the new checks, each with a
   threshold or expected result and the evidence that proves it. Every check
   that defeats a gaming path you listed is required. Mark a check optional
   only when it does not close one of those paths. Say what could not be
   verified and why.

## Output

```markdown
**Real objective:** <one sentence>
**Current proxies:** <list>
**Cheapest gaming paths:** <2–3 concrete paths>
**Harder-to-game checks:** <concrete, low-cost checks>
**Revised success criteria:** <checklist with thresholds and evidence>
```

Keep it to one screen for a small task. See
[references/worked-examples.md](references/worked-examples.md) for depth.

## When judging work, including your own

Before reporting a task done against tests or a benchmark, run steps 3 and 4
on the actual diff; the diff audit is required, not optional. If the change touched tests, fixtures, thresholds, snapshots,
or the grader, say so and justify each change. A hardcoded branch for a test
input, a new skip, or a loosened assertion is a failure to report, not a pass.
Never make a check pass by weakening it; if a criterion is wrong, flag it to
the person who owns it.

Held-out data must stay held out: write it before the implementation, or have
someone who has not seen the code write it, and keep it where the implementer
cannot read it. Do not tune on it, and do not show it to the agent being
evaluated. If you are the implementer, say that your own held-out cases are weak
evidence. Once it has been used for tuning, it is a training set
and a fresh set is needed.

## Boundaries

- `acceptance-traceability` owns the acceptance map and per-criterion evidence;
  feed it the revised criteria instead of keeping a parallel list.
- `testing-standard` owns which test layers to run and the full quality gate;
  `performance-benchmarking-and-load-testing` owns benchmark method.
- This review does not run checks, approve delivery, or add product requirements
  on its own. New negative or failure cases that change user-visible behavior
  are proposals until the owner accepts them.
