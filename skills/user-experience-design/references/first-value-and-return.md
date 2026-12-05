# First value and return

Use this when deciding whether a new user can solve a first problem, or
whether a returning user gets value when that problem recurs.

## Define the smallest testable journey

Write a brief with the actor, triggering situation, desired result, entry
point, and first observable delivery of that result. Define where the clock
starts and what evidence counts as success, including which authoritative
effect must exist. Choose the smallest honest journey that tests the main
hypothesis. Remove steps that are not needed for that result; keep consent,
confirmations and checks that prevent consequential errors. Use
`acceptance-traceability` to map criteria to evidence when delivering changes.

## Measure two different hypotheses

- **Activation:** Define the eligible start event, the completed value event,
  the attributable actor or workspace, and the time window. Count unique
  eligible starters, report completion rate and time to value among completers
  together, and report where others stopped, timed out, or could not be
  observed. Deduplicate retries and validate that the event maps to a real
  completed result. Sign-up and clicks can explain the path but are not value.
- **Return:** Define the next natural opportunity to do the job and which
  cohorts have had the full observation window. Compare repeat completed
  value per eligible cohort with the same entry criteria and comparable
  opportunities; state if the denominator is activated users or all starters.
  Report missing follow-up separately from non-return. A low-frequency job
  needs a longer window than a daily job; a notification open is not a repeat
  result. Changes in who activated may change a retention cohort's mix.
- Before running a test, specify the sample or end date, decision rule, and
  guardrails such as errors or lost work. Report small samples descriptively;
  do not claim causation from unmatched cohorts. Use only authorized,
  minimal telemetry and keep personally identifying values out of the brief.

## Test demand honestly

When the capability is unavailable, disclose that before the action. Use
an explicitly optional interest form with clear consent and a way to decline.
Record interest separately from completed value, willingness to pay,
and purchases. Don't put users through a fake purchase, signup, or wait.

## Synthetic examples

| Hypothesis | Criteria and evidence | Stop and decide |
| --- | --- | --- |
| First-time equipment librarians can lend an existing tool during a shift | Start at the first eligible loan-form entry. Success is the receipt shown for a persisted loan the user can reopen within 10 minutes. Inspect form, validation, and receipt events; count unique librarians, abandonment by stage, and median time among completers. | End after 20 eligible starts with full windows. Review if fewer than 15 complete within 10 minutes; pause earlier for any duplicated loan or lost confirmed record. |
| Activated librarians will complete a new loan when another weekly shift is due | Compare activated cohorts with a scheduled follow-up shift and a complete 14-day window. Count a distinct completed and persisted loan in days 7–14, excluding retries and administrative edits. Reconcile receipt events with loan records. | Stop at the agreed two mature cohorts of 20 each; fewer than 10 repeats in a cohort triggers a journey review. If too few have a complete window by the agreed end date, report insufficient evidence. |

The numbers are fictional decision thresholds, not targets to reuse. A
synthetic walkthrough checks the event contract; a real retention conclusion
needs authorized observations across actual opportunities.
