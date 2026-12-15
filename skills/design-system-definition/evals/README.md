# Design-system-definition evaluations

These synthetic scenarios check the workflow's decisions and ordering. The
rendered triage case additionally exercises a self-contained browser prototype.
Give each agent only the prompt and the assigned version of the skill and its
references. Do not expose graders, expected outcomes, or the other run. Keep
raw paired outputs outside this repository. No live service or credentials
are needed.

The comparison uses the same prompts for the revised and previous versions.
Grade behavior against the case criteria; record what each answer actually
delivers, including usable ideas in the baseline. For rendered output, inspect
first viewports, operate the state controls, and separate task/visual evidence
from statements in the accompanying explanation.

Passing these checks does not establish downstream usability, accessibility
conformance, or automatic activation. Human review of a real product answers
different questions.

[new-product-direction](new-product-direction/prompt.md) checks that a brief
the user did not tie to an existing brand is researched from external
references and is not given a neighboring product's palette. This file does
not record a paired run of that case.

## Paired run — 2026-12-02

An initial revised draft was compared with the previous skill at `2766a4b`.
Each version answered each prompt once. The three proposal pairs were graded
without revealing the version; the rendered pair was inspected and driven
in Chromium at 1440×900 and 320×740.

| Case | Revised draft | Previous version |
| --- | ---: | ---: |
| Board or table | 2/2 | 1/2 |
| Fleet triage | 2/2 | 1/2 |
| Editorial and registration | 2/2 | 1/2 |
| Rendered triage | 2/2 | 1/2 |

The previous renderer had a compact, readable queue. The revised draft
produced two rendered compositions with a shared fixture and clearer
trade-offs, but the chosen composition repeated the oldest job in a tall
summary and cut the second row on a 320×740 first viewport. Both rows were
reachable. This exposed a gap in the criterion and informed the compact
summary guidance in [screen patterns](../references/screen-patterns.md).
In a focused follow-up using that guidance, the second row ended at 504 px
instead of 788 px in the same 320×740 Chromium check. The full row also
remained visible at 1440×900. The follow-up is outside the paired scores.
The current rendered-triage prompt and grader require both jobs' key facts
in the 320×740 first viewport. The paired scores used the earlier
discoverability criterion.

The board grader's non-drag check is relevant when moving tickets is
supported; the prompt now makes that precondition explicit. The recorded
score is from the original prompt. Do not interpret the scores as a measure
of aesthetic quality or as a statistically generalizable improvement.

## Rendered comparison method

Run the previous and revised skill on the same brief and fixtures. Use a
dense board, an operational screen with stale and setup states, and a public
editorial screen with a short returning-user transaction. Compare the chosen
render from each run at the same desktop and narrow viewport. Keep the
prototypes and captures outside the repository.

Score task checks independently from visual judgment: for each pair, try the
actual controls, record whether the required facts fit in view, and inspect
whether the direction feels coherent and specific to the brief. Review
captures under neutral A/B labels before identifying their version where
possible. Record taste differences without counting them as task failures;
one generation per version is a directional check, not a measured population
effect or evidence of the owner's preference.

### Rendered round — 2026-12-03

Compared `2766a4b` and `3f3d80d` on three shared synthetic briefs, with one
generated output per version and brief. The operator, board, and editorial
flows ran from disk in Chromium at 1440×900 and 320×740. Both versions met
the six task checks: finding the busiest stage and opening the blocked item,
reading both delayed jobs before scrolling and switching states, and using
the festival facts and completing the demo RSVP.

The revised runs also provided three alternative compositions. Rendering
the fleet-first alternative showed both affected jobs below the first mobile
viewport, confirming the trade-off of the selected queue-first layout.
One blind reviewer preferred the previous board for density and intact stage
labels, and the revised operational screen for its stale-state hierarchy.
For editorial work, the previous public view made visit facts easier to scan
and the revised RSVP surfaced the form sooner. The reviewer preferred the
previous editorial look slightly. This informed checks for intact labels,
explicit stale data and a separate visual-character comparison when the
layout already works. No participants tested these prototypes.

## Rendered landing page

Use [the Feira em Dia brief](rendered-landing-page/prompt.md) to compare two
versions of `design-system-definition` and `reference-driven-design` together.
Provide the same brief and each version's own companion references, without
the graders or the other prototype. The reference notes are the same offline
inputs in both runs; this case does not test finding live references.

Open the selected HTML from disk at 1440×900 and 390×844. Capture the first
viewport and the full page. Review offer clarity, visual character, and
consistency between sections under neutral labels when practical. Name what
leads the scan, which details could only belong to this product, and where
typography, spacing, or action styling drifts. Separately, use pointer and
keyboard to open the example map and identify booth B12.
Check that the action stays local, the sample is labeled, and the page works
without network requests or horizontal scrolling. Read the decision note to
check what was transferred from each precedent and what was deliberately
left out.

### Paired landing-page run — 2026-12-05

Compared one prototype generated with `c770764` against one with the
revised landing-page workflow. Both passed all three scenario criteria. In
Chromium 159 at 1440×900 and 390×844, both put the offer, price, and primary
action in the first viewport. Pointer and keyboard opened the local example
with booth B12 visible at phone width. Neither page requested network
resources or overflowed horizontally at those sizes.

Both used the supplied precedent notes for specific choices and kept a
coherent visual direction. The revised version used a graph-paper grid and
awning stripes that made the market identity visible in both map views. The
baseline gave the booth codes more emphasis, got to the action earlier on
mobile, and added an entrance marker. The captures support those trade-offs
but show no clear overall improvement. This was one run per version with
offline reference notes and an internal visual review; it did not test live
discovery, automatic skill activation, participant preference, or conversion.
