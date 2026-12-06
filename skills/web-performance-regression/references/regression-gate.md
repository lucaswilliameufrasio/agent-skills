# Keep a reproducible web performance gate

Use existing tooling when it can measure the required routes and interactions.
For a new setup, pin a compatible Lighthouse runner and browser, and lock any
test dependencies with the app's package manager. Build the app and serve it
as production code with test data and dependencies. Test access-controlled
pages with test credentials via the project's existing login fixture. Never
send local or authenticated reports to a public collector.

## Navigation budgets

[Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md)
can run locally using `lhci collect` followed by `lhci assert`, with neither
upload nor hosted CI. Start from the settings below if they fit. Replace the
example server command, readiness pattern, URLs and budgets with the app's
actual build contract; use `staticDistDir` instead of the server command for
a static build when appropriate. Store the file and a test entry point in the
app. For different mobile and desktop treatments, run separate configs and
retain reports by profile rather than aggregating them together.

```js
// lighthouserc.cjs — example for an app with a local production-mode preview.
module.exports = {
  ci: {
    collect: {
      startServerCommand: 'npm run preview',
      startServerReadyPattern: 'Local:',
      url: ['http://127.0.0.1:4173/'],
      numberOfRuns: 3,
      settings: { onlyCategories: ['performance'] },
    },
    assert: {
      assertions: {
        'largest-contentful-paint': ['error', { maxNumericValue: 2500, aggregationMethod: 'median' }],
        'cumulative-layout-shift': ['error', { maxNumericValue: 0.1, aggregationMethod: 'median' }],
        'total-blocking-time': ['error', { maxNumericValue: 250, aggregationMethod: 'median' }],
        'categories:performance': ['error', { minScore: 0.9, aggregationMethod: 'median' }],
      },
    },
  },
}
```

These are example **lab** budgets. Calibrate the score floor and per-metric
headroom using the project's goals and observed run variability, and freeze
them before comparing changes. Record runner health and repeat only for a
documented invalid measurement or to extend a fixed sample; don't retry until
one run passes. When a baseline already fails a target, retain the failing
target and identify the known failure separately. A tool upgrade should be
compared on the same revision before mixing old and new results.

Check that each expected route and profile yields the planned number of fresh,
finite measurements with no runtime error. Assert a route-specific marker in
the built app or a corresponding browser check; an HTTP 200 can still render
an SPA fallback, sign-in redirect or error shell. A failed run or missing audit
must fail the gate or explicitly block the result, never become zero.

## Interaction budgets

Drive a physical browser input via the project's runner, such as a locator
click/tap or key press, and assert the visible response and expected state.
In a fresh page, install the [web-vitals](https://github.com/GoogleChrome/web-vitals)
collector or a browser tracing equivalent before the interaction. Use
`onINP` with `reportAllChanges: true` for a bounded journey or collect at the
appropriate lifecycle boundary. Wait for a finite measurement from the
reached journey, then apply an explicit millisecond budget. Run independent
samples and record which action(s) contribute; label this scripted lab INP.
If the metric is unsupported or no sample arrives, fail with that reason.
Track late visual shifts where the journey reveals new content. Measure
network-to-result latency separately when asynchronous completion matters.

For each fixed issue, reproduce a known-bad revision or introduce a small
local mutation that affects the targeted metric while the journey still
works. Verify the gate rejects it for that assertion. Remove only that
mutation and rerun the complete gate on the final build. Keep reports and
traces as local artifacts and publish only scoped, sanitized summaries or
approved artifacts. For scheduled or remote execution use the project's
established policy; the local command is usable on its own.
