# Review vocabulary

Name a defect precisely enough that someone can test it. These terms are a
lens for review, not a style to impose: report a term only when the evidence
supports it, and say what would confirm it when it does not. Do not duplicate
the [state matrix](../../user-experience-design/references/screen-states.md),
the accessibility criteria in `accessibility-gate`, or the reading measure in
[psychology and heuristics](../../design-system-definition/references/psychology-and-heuristics.md);
point to them instead.

## Terms with an observable test

| Term | What to look at | Test |
| --- | --- | --- |
| Optical alignment | A round icon, glyph or uppercase label beside text can look off even when boxes are centered. | Compare the rendered edges at 1×, not the bounding boxes; capture before and after. |
| Measure | Prose much wider than the project's reading measure tires the reader. | Compare characters per line at the widest viewport against that measure; treat a large deviation as a prompt to check, not an automatic failure. |
| Tabular numerals | Counters, prices and timers change width and jitter. | Toggle values (0 → 1111) and check column alignment; `font-variant-numeric: tabular-nums`. |
| Spacing rhythm | Arbitrary gaps break grouping. | Compare computed gaps against the project scale (for example 4/8 px); list off-scale values. |
| Concentric radii | Nested corners look wrong when the inner radius ignores the padding. | Inner radius ≈ outer − padding; measure both. |
| Interaction states | Hover, focus, active and disabled must be distinguishable. | Capture each state; keyboard-focus every control and verify the ring. |
| Target size | Small destructive or mobile controls invite mistaps. | Measure the hit area; expect ≥44 px where the project uses that floor (WCAG 2.2 minimum is 24 px). |
| Contrast | Low-contrast metadata or placeholder text is common. | Compute the ratio against the actual surface: ≥4.5:1 text, ≥3:1 large text and essential cues. |
| Screen states | Empty, loading, error, success and overflow are often missing or share the wrong styling. | Reach each state; check it has its own copy, next step and semantics. |
| Visible label | Placeholder-only fields lose their identity once filled. | Type into the field and confirm a persistent label remains; an accessible name alone does not help sighted users. |
| Status semantics | A polite status can be missed when the failure is urgent. | Inspect `role`/`aria-live`; reserve assertive announcements for urgent messages that justify interrupting, and associate field validation with the field. |
| Destructive separation | Delete next to a frequent action, with the same shape, invites misclicks. | Measure the gap and compare styling; check whether a confirmation or undo actually exists. |
| Truncation and overflow | Long names break rows or hide the action. | Fill with long and empty content; check wrapping, clamping and the action's visibility. |
| Information scent | A label that names a control the screen does not have sends the reader searching. | Check every referenced control exists in that state, or give the action in the copy. |

## Terms from other domains

The origin of a term does not decide where it belongs. Map it to the interface
analogue and test the behaviour it names:

| Game term | Interface analogue | Test |
| --- | --- | --- |
| Coyote time | Temporal grace window after the normal opportunity ends (for example a control that changes state). | When the design defines a window, verify the action is accepted inside it; do not require rejection afterwards as a rule. |
| Hitstop | Brief pause that makes a confirmation land. | The response is perceivable without blocking the next action. |
| Impact frame | One-frame flash or pause on a committed action. | Confirmation is noticeable at gameplay speed and respects reduced motion. |
| Perceived latency | Feedback before the real result. | First visible signal within the agreed budget, completion indicated separately. |

## Calibration

State the evidence for each finding: screenshot, measurement, or state reached.
Mark what the evidence cannot show (a dialog that exists but was not triggered,
a theme that was not rendered) as unverified instead of asserting it. Prefer
one precise, testable finding over several restatements of the same symptom.
