# Web accessibility gate

## Automated scan with Playwright and axe

Install `@axe-core/playwright` as a dev dependency. Scan the rendered page after
the state you care about is visible, and assert only on blocking severities.

```ts
import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const blocking = (violations) =>
	violations
		.filter((violation) => violation.impact === 'serious' || violation.impact === 'critical')
		.map((violation) => `${violation.id}: ${violation.help}`);

test('sign-in has no serious violations', async ({ page }) => {
	await page.goto('/login');
	await expect(page.getByRole('button', { name: /entrar/i })).toBeVisible();
	const results = await new AxeBuilder({ page })
		.withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
		.analyze();
	expect(blocking(results.violations)).toEqual([]);
});
```

Traps that waste a run:

- **Axe needs a browser context.** With raw `playwright`, `browser.newPage()`
  fails with "Please use browser.newContext()". Create a context first.
- Scan **after** the dialog opens or the validation error appears; scanning on
  load misses conditional content.
- Run the same journey at a small viewport (around 390 px) and at desktop width.
  Responsive rules can change colors, hide labels and reorder controls.
- Axe checks the DOM, not the visual result after CSS animations. Wait for the
  element to be visible, not just attached.
- Contrast failures point at a selector; the fix is usually the shared token
  behind it, not that one element.

## Compute contrast on the real background

Do not trust a design token in isolation. Take the foreground and the effective
background from the failing node and compute the ratio. The bundled
[`scripts/contrast.mjs`](../scripts/contrast.mjs) prints the ratio and a darker
or lighter shade that reaches the target:

```sh
# run from this skill's directory; the script ships with the skill, not with the project
node scripts/contrast.mjs '#607a72' '#f6f7f2'
```

Targets: 4.5:1 for body text, 3:1 for text at 24 px or 18.66 px bold, and 3:1
for meaningful non-text boundaries such as input borders and focus indicators.

When several screens share the color, fix the token once and re-scan every
journey, because the same hex can sit on more than one background.

## Framework coverage

- **Svelte:** the compiler emits `a11y_*` warnings, and `svelte-check` surfaces
  them. Make the check fail on warnings (`--fail-on-warnings`) so they block.
  Linters that only parse `<script>` blocks do not cover the template; the
  runtime scan does.
- **React/Vue/Angular:** lint plugins cover some template rules, but they do not
  render. Keep the browser scan for the real tree.
- **Design systems:** scan one page per component variant (button, input, dialog,
  table, toast) rather than every route, then scan each journey once.

## Keyboard and screen reader pass

Automation does not catch focus order, traps or announcements. Walk the journey:

1. Tab from the first focusable element to the end; confirm order follows the
   visual order and every stop has a visible focus indicator.
2. Open and close every dialog; focus moves in, is contained, and returns to the
   trigger.
3. Submit an invalid form; the error is announced and linked to its field.
4. Complete the journey with the screen reader (NVDA/JAWS on Windows, VoiceOver
   on macOS, Orca on Linux) and note the announcements for the primary action.

Record which browser and screen reader were used; results differ.

## Where to put the gate

- Keep one automated test per journey, in the existing E2E suite, so it runs
  with the same fixtures and server.
- Add the manual pass to the delivery checklist, not to a test that pretends to
  automate it.
- Store screenshots at both widths under the repository's evidence directory.
