---
name: web-performance-regression
description: >-
  Audit Core Web Vitals and Lighthouse, rank web bottlenecks by user impact,
  fix and remeasure one at a time, and keep a regression gate in the app.
  Use for poor LCP, INP, CLS, Lighthouse scores or browser performance budgets.
---

# Fix and guard web performance

## 1. Establish comparable evidence

- Pick the important page templates and user journeys, including slow devices,
  entry routes, authenticated states and post-load interactions where they
  matter. Enumerate the route/profile/journey matrix and its limits. Verify
  status, final URL and expected content or state before measuring.
- Read existing CrUX or real-user monitoring (RUM) when available. Record
  URL versus origin, device segment, collection dates and sample coverage.
  The [Core Web Vitals](https://web.dev/articles/vitals) good thresholds are
  LCP ≤ 2,500 ms, INP ≤ 200 ms and CLS ≤ 0.1 at field p75, by device segment.
  Mark missing field data unavailable. CrUX uses a rolling window; compare
  releases with sufficient new samples or release-segmented RUM.
- Run Lighthouse against a production build. Record the build/SHA, browser and
  Lighthouse versions, runner, CPU/network setup, seed data, viewport and cache
  state. Start with three independent sequential runs per configuration,
  retaining each report and reporting median and spread; take more if the
  observed delta is comparable to noise. Separate mobile and desktop, cold
  entry and warm journeys. Keep these settings through the fix loop.
- Navigation Lighthouse measures lab LCP, CLS, TBT and a composite score. TBT
  is diagnostic, not INP. Use scripted real clicks, taps or typing and collect
  browser interaction timing or lab INP for critical actions; include late CLS
  and post-load work in those journeys. Missing measurements stay unverified.

## 2. Rank the bottlenecks before editing

Inventory all observed causes within the audited scope. Deduplicate symptoms
from one cause. For each row record route/profile/action, affected metric and
baseline, trace/report evidence, measured or estimated impact, confidence, fix,
and status. Order by observed user harm: budget miss, affected traffic or
journey importance, and likely recoverable impact. Separate estimates from
measured deltas and use confidence, effort and risk as tiebreakers. Don't add
overlapping Lighthouse savings or compare milliseconds directly with CLS.

Attribution examples: split LCP into server response, discovery/load, and
render delay; trace INP through input delay, processing and presentation;
trace CLS to the element that moved and the change that displaced it.
Inspect the request chain, main-thread trace, styles and code before editing.
Keep low-impact, third-party, out-of-scope and inconclusive findings visible
with their evidence and status.

## 3. Fix, prove and commit one correction at a time

1. Take the highest-impact actionable cause. State the expected improvement
   and guardrails. Make one focused correction that preserves user-visible
   content, accessibility, behavior and the real app entry point.
2. Repeat its measurements against the immediately preceding revision with the
   same settings. Check for regressions and verify the relevant user behavior.
   If the improvement is absent or within noise, diagnose further before
   accepting it. Re-rank the remaining list after a change affects the baseline.
3. Record per-metric before/after and checks. When commits are authorized,
   put each proven correction in its own commit, with its focused regression
   coverage as appropriate. Follow the project's Git and validation rules.
   Attribute any still-red end-state budget to its remaining finding rather
   than claiming the intermediate change passed the full gate.

## 4. Leave the gate and verify the whole scope again

Use the project's existing test stack and keep a repeatable performance command,
route/profile configuration, thresholds and prerequisites under version control
in the target app. Use [local regression gating](references/regression-gate.md)
for a Lighthouse and scripted-interaction setup. Prove that an actual
reintroduced regression fails with a nonzero exit, and that the final build
passes without the mutation. Run the full in-scope matrix and relevant
correctness checks. Wire the command into the project's authorized checks.

Close when the agreed gates pass across the tested scope. An unresolved
failure or inaccessible journey is partial; record the owner/dependency and
evidence needed. Report the ranked findings, per-fix evidence and commit IDs,
the retained command and its failure proof, and separate lab and field
statuses. An all-green lab run cannot certify production Core Web Vitals.
