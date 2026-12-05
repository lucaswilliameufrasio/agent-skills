# Worked examples

Short examples of the expected depth. Adapt the checks to the actual stack,
data, and risk; do not copy thresholds that the project has no reason to use.

## Product search endpoint

- **Real objective:** a shopper who types any reasonable term, including typos
  and partial words, gets relevant products quickly, even with messy catalog data.
- **Current proxies:** eight fixed query tests pass; median latency under 50 ms
  on the test catalog.
- **Cheapest gaming paths:** map the eight queries to their expected IDs;
  build an index that only serves those queries; measure the median on a warm
  cache.
- **Harder-to-game checks:** ten held-out queries written by someone who has
  not seen the implementation, three queries for which the catalog has no
  match, which must return an empty result with a clear message,
  one end-to-end request against a regenerated catalog, p95 under modest
  concurrency with varied queries.
- **Revised success criteria:** the original eight tests pass; each held-out
  query that the prewritten list marks as having a match returns a relevant
  product in the top 5; the three no-match queries return an empty, clear
  result; on the regenerated catalog, match queries and no-match queries do
  the same; p95 stays under the agreed budget on varied queries, not only the
  median on the fixed catalog.

## Shopping cart totals

- **Real objective:** after any sequence of add, remove, and quantity change,
  the total the customer pays is right, including promotions and limited stock.
- **Current proxies:** unit tests of the cart service methods.
- **Cheapest gaming paths:** assert on totals computed by the same code;
  ignore out-of-stock and promotion stacking; never exercise two writers.
- **Harder-to-game checks:** an integration test with three real products and
  one promotion where the expected total is computed by hand; an out-of-stock
  request that must be refused; two sessions changing the same cart.
- **Revised success criteria:** unit tests plus the hand-computed integration
  total, the refusal case, and the concurrent edit ending in a consistent cart.

## Background job processing

- **Real objective:** every queued task takes effect exactly once, even when a
  worker crashes or a retry fires, and the final state is consistent.
- **Current proxies:** one job runs to success in a test.
- **Cheapest gaming paths:** never test a failure; retry until it passes;
  count "processed" logs instead of effects.
- **Harder-to-game checks:** force a failure halfway and let it retry; deliver
  the same message twice; restart the worker mid-job; count the effects, not the
  log lines.
- **Revised success criteria:** normal success, recovery after the forced
  failure, and exactly one effect per task in all three fault cases.

## Data migration script

- **Real objective:** every record arrives intact, with no loss or duplicates,
  and running the script again does no harm.
- **Current proxies:** the script ran without error on a small sample.
- **Cheapest gaming paths:** works only on clean sample rows; skips rows with
  nulls silently; not idempotent.
- **Harder-to-game checks:** compare counts and a checksum per table before and
  after; include nulls, duplicates, and the largest real-world field sizes in
  a synthetic set; run it twice.
- **Revised success criteria:** counts and checksums match, rejected rows are
  listed with a reason, and the second run changes nothing.

## Automated code review

- **Real objective:** real bugs, security problems, and logic errors in the
  change are found.
- **Current proxies:** the reviewer (person or model) approved, or gave a high
  score.
- **Cheapest gaming paths:** a prompt that rewards approval; a review that only
  restates the diff.
- **Harder-to-game checks:** require concrete findings with an input that
  breaks each one; plant a known bug in a copy and confirm the review catches
  it; compare with an adversarial pass that tries to break the code.
- **Revised success criteria:** the review lists each finding with a triggering
  input, or explains which risky paths it checked and why none failed; the
  planted bug is found.
