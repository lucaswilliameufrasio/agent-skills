---
name: accessibility-gate
description: >-
  Audit and gate accessibility in real journeys on web, mobile and desktop:
  scan representative screens, run manual checks, fix contrast, names, focus
  and input, and keep evidence. Use for WCAG or axe findings, screen readers,
  keyboard and touch targets.
---

# Accessibility gate

Accessibility work fails when it stops at a checklist. A screen is accessible
when a person using a keyboard, a screen reader, zoom or a different input
device can complete the same journey as everyone else. Prove that per platform,
with the evidence the platform actually produces.

This skill covers web at mobile and desktop widths, native mobile apps, and
desktop applications. Read only the reference for the platforms in scope:

- [references/web.md](references/web.md) — Playwright, axe, contrast, keyboard, viewports.
- [references/native-mobile.md](references/native-mobile.md) — Android TalkBack, iOS VoiceOver, touch targets.
- [references/desktop.md](references/desktop.md) — Windows/macOS/Linux desktop accessibility trees and automation.

## 1. Define the gate before touching code

Agree on three things and write them down:

- **Journeys, not screens.** Pick the paths a person must complete: sign in,
  submit a form, read results, recover from an error. Include the empty, error
  and loading states of each. A decorative page passing is not a gate.
- **Platforms and sizes.** Web at a small viewport (around 390 px), a tablet
  and desktop; native mobile at the smallest supported device; desktop at the
  smallest supported window. A layout that only works at one width is a defect.
- **What blocks.** Default: violations with `serious` or `critical` impact,
  keyboard traps, missing accessible names on interactive controls, and text
  below WCAG AA contrast. Decide explicitly whether `moderate` findings block;
  do not silently ignore them.

Record what is out of scope. Automated tools find a minority of problems; say
which journeys were checked manually and which were not.

Expose the whole gate as **one command** (format, lint, type/compiler checks,
unit, end-to-end with the scans, build). Separate scripts invite the mistake of
reporting "lint passed" as if it were the gate. Where hosted CI is disabled,
that single command is the delivery gate and its output is the evidence.

## 2. Establish the current baseline

Run the project's existing checks first and keep their output. Do not add a new
tool that duplicates what already fails.

- Web: the component/compiler checks (for Svelte, `svelte-check` warnings),
  an automated scan on the chosen journeys, and one keyboard pass.
- Native mobile: TalkBack/VoiceOver traversal of the main journey and the
  platform scanner.
- Desktop: the accessibility tree inspector and one keyboard-only pass.

If a lint tool does not inspect templates or view markup, its silence is not
coverage. Move that verification to the runtime gate.

## 3. Scan real rendered pages

Automation is only useful against the real component tree, with real data and
real states.

- Load the actual route with fixtures that exercise one, many and error states.
- Run the scanner after the page settles, and again after opening dialogs,
  expanding conditionals and triggering validation.
- Run the scan at the small and desktop widths, because responsive layouts can
  hide or reorder controls.
- Assert only on the blocking severities defined in step 1, and print the rule
  id, target and help text so a failure is actionable.

The reference for each platform names the concrete tool and the common traps
(axe needs a browser context; native scanners miss custom canvas content).

## 4. Fix the cause, not the symptom

Group findings by root cause. One missing color token or one shared component
usually explains most failures.

- **Contrast:** compute the ratio against the background that is actually
  rendered behind the text, including gradients, overlays and hover states.
  Darken or lighten the token until body text reaches at least 4.5:1 and large
  text at least 3:1. Fix the token so every screen inherits the correction.
- **Names and roles:** every interactive control needs an accessible name that
  describes its action, including icon-only buttons and links. Prefer native
  elements over ARIA; a wrong role is worse than no role.
- **Focus and keyboard:** the order follows the visual order, focus is visible,
  dialogs move focus in and return it, and nothing traps the keyboard.
- **Input and touch:** targets meet the platform minimum, form errors are
  announced and tied to the field, and zoom/reflow does not clip content.
- **Motion and media:** honor reduced-motion, provide captions and transcripts,
  and never autoplay sound.

Do not disable a rule globally to make a gate green. If a finding is a false
positive, narrow the suppression to the element with a comment explaining why.

## 5. Verify and keep evidence

Re-run the exact journey that failed, at every target width and platform, and
store the evidence next to the change:

- the command and its result (pass/fail counts, not just "ok");
- a screenshot of the state at mobile and desktop widths;
- for native and desktop, the screen reader announcement or the accessibility
  tree excerpt that proves the name and role;
- a short note of what was checked manually and what remains unverified.

A green automated scan is not proof of usability. State the gap instead of
claiming full conformance.

Prove the gate bites. In a throwaway branch, inject one known violation that
each layer should catch (an image without alternative text for the compiler,
an interactive `div` for the runtime scan) and confirm the gate fails. Keep the
red output. A gate that was never seen failing may be measuring nothing.

## 6. Report

Use this structure, proportional to the work:

```text
## Escopo
Journeys, platforms, widths, blocking severities.

## Antes
What failed, with rule ids and the affected screens.

## Correções
Root cause per group, token or component changed.

## Evidência
Commands, counts, screenshots, screen-reader notes.

## Fora de cobertura
Journeys or states not verified, and why.
```

Never report "WCAG compliant" or "accessible" without naming the criteria
checked and the evidence. A legal or contractual conformance claim is a separate,
human-owned decision.

## Pitfalls

- Testing only the happy path or only the desktop width.
- Measuring contrast against a guessed background instead of the rendered one.
- Treating an automated scan as the whole gate.
- Adding `aria-*` attributes to broken markup instead of fixing the structure.
- Suppressing a rule across the repository to clear a single finding.
- Declaring success from a local scan without re-running the journey after the fix.
- Trusting a gate that has never been seen failing.
