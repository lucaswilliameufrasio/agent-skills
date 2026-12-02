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
