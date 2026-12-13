---
name: reference-driven-design
description: >-
  Find, evaluate, and adapt visual precedents for a new or rejected UI direction.
  A new product needs external references and two compared directions before a
  palette. Another product's look applies only when the user names that existing
  brand.
---

# Reference-driven design

The agent's unaided visual defaults are the problem this skill exists to avoid:
they converge on the same generic product look (centered hero, gradient accent,
three icon cards, one sans-serif, rounded cards with soft shadows). Generic
"design skills" that prescribe a style only replace one default with another.

Assess references by what they make easier to see, understand, or do. Observe
them precisely, turn transferable choices into project rules, and show how the
result applies those choices to this product. If the request is only to evaluate
references, stop at the critique and recommendation.

References alone are not enough: copying one well-made product only produces a
more polished generic. The result needs two layers — the **reference layer**
(structure, density, quality bar) and the **identity layer** (a few moves that
only this product could have, drawn from its name, domain, and voice).

Trace consequential choices to the task, observed reference behavior, the
product's identity, or an approved design rule. A token records a choice;
it does not explain why the choice belongs.

## 1. Find what already governs the look

Read the repository's agent instructions and look for an existing design
document, token files (CSS variables, Tailwind/theme config, design tokens JSON,
platform theme files), and a component library already in use.

The look of one product often lives on another of its surfaces. Before
concluding that nothing exists, look for this product's other surfaces: sibling
repositories, the README's links, the backend repository's docs, and the
running product. Report where you looked.

Those surfaces govern color, type, and components only when the user says this
work belongs to that existing brand. A neighboring product, a company house
style, or a theme used on a previous product does not qualify. References then
fill only what the approved system does not cover.

When the user has not said this product belongs to an existing brand, treat the
brief as a new product. Do not import a palette or a component kit from the
other surfaces. Research external references before choosing a direction.

- **Existing brand.** The user said this work belongs to that brand, and an
  approved system exists. Follow it. New references may only extend it (a new
  component, a new screen type). If a reference contradicts it, ask whether the
  system should change; never mix both silently.
- **New product, or the owner rejected the current look:** continue. The
  outcome can become this product's design system. Scope the record to the
  page when the request is for an isolated public landing page. Do not treat a
  rejected look, or another product's system, as the palette to fall back to.

## 2. Get references before choosing anything

Start with the job and screen pattern. If an unresolved preference matters and
the user has not delegated direction, ask. If direction is delegated, research
the precedents yourself. When no visual reference fits the job, use
`design-system-definition` and distinguish research inputs from project
decisions. Useful places to look:

| Source | Good for | Caveat |
| --- | --- | --- |
| Mobbin, Page Flows | real shipped app flows, web and mobile | captures show what shipped; they do not prove users succeeded |
| Land-book, Supahero, CTA Gallery | public sites, opening sections, page sequence, and calls to action | galleries do not establish conversion or whether the example works on mobile |
| CollectUI, Unsection | a specific component or landing section by category | compare several before picking one |
| Dribbble | visual direction, mood, color, type | many shots are concepts never shipped; check they survive real content |
| Pinterest | mood, color, and type gathered for a job like this one | boards mix unrelated tastes; extract traits from specific pins, and do not copy a pin's identity |
| 21st.dev and other component libraries | implementation of a single component | not a visual direction; check license, dependencies, and accessibility, and do not adopt the kit as the system |
| Products the user already likes | overall feel | take patterns, not their identity |

**When the user supplies no references:** that is not permission to skip the
search or to fall back to a house palette. For a new product, find external
references first, including Dribbble and Pinterest when they have work for this
job, and compare at least two distinct directions before choosing palette or
type. Justify both from this product and this audience. Inspect a concrete
page, section, or recording for each direction. If a source is unavailable, try
another and say which one failed. If you cannot consult any external source,
stop and name the ungrounded decision. Do not fill it with a stock theme, a
sibling product's tokens, or a ready-made component kit, and do not switch the
framework already in the repository.

Accept anything concrete: screenshots, URLs, a Figma frame, an existing screen
of the user's own product. Prefer shipped comparables for workflow, density,
and states. Concept work can be a useful reference for expression, typography,
or materials; a concept shot alone does not show how the interface behaves.

When the user names a product instead of sending images, get real images of it
before extracting anything: official product imagery on its site, app store
screenshots (they show the actual app at high resolution), or public docs.
Marketing renders may be blurred, cropped, or stylized; use only the sharp parts
and say which parts were unreadable. Never extract from memory of what the
product "usually looks like".

For each reference, record its **role**, what it makes easier, and what to
avoid or adapt. A compact board can inform scan density without supplying a
palette; a workflow detail can inform the sequence state → cause → action
without supplying a monitoring dashboard. Distinguish visible judgments from
claims that need interaction, responsive, or accessibility evidence. A single
strong reference is enough when its role is narrow. That does not reduce the
two directions a new product compares before its palette and type are chosen.

For a bounded job, keep a small map: **decision → direct link or capture →
trait to transfer → trait to leave out → how to check the result**. For example,
use a product demo as proof of the offer, leave out the source's carousel, and
check whether the demo's purpose and next action are clear at phone width.
Use one shared type scale, spacing rhythm, action treatment, and voice. A
section reference can settle a local choice without bringing in its own visual
system.

## 3. Extract measurable traits

Look at each reference at full resolution, focusing on the traits in its role.
Write observations as values, not adjectives. "Clean and modern" is not an
observation; "body 14px/20px, 1px #E4E4E7 dividers instead of card shadows,
8px base spacing" is. Use the
[extraction sheet](references/extraction-sheet.md) and cover:

- **Layout:** grid, columns, max content width, alignment, how sections are
  separated (space, rule, background change), density.
- **Spacing:** the base unit and rhythm; estimate pixels from known-size
  elements (text line height, a standard icon, the device width).
- **Typography:** family classification (and the name if identifiable), size
  steps and their ratio, weights in use, case, tracking, numeral style.
- **Color:** background and surface steps, text levels, the accent and where it
  is used, status colors, how much of the screen is colored. Sample real pixel
  values from image files with an available tool; label estimates as estimates.
- **Shape and depth:** radii per element type, borders vs. shadows vs. fills,
  elevation steps.
- **Components:** anatomy and states visible in the reference (buttons, inputs,
  rows, navigation, empty/loading/error if shown).
- **States the reference does not show:** a reference almost always shows one
  comfortable, filled state. Record which states it shows, then design the
  rest anyway from the same traits: fill the
  [state matrix](../user-experience-design/references/screen-states.md)
  for every screen you build (first use, no results, one item, many items, overflow, long or missing content, loading,
  error, no permission, completion). Ask for a reference for a state only when
  the traits do not settle it; never leave it undesigned because the reference
  lacked it.
- **Iconography and imagery:** stroke vs. fill, size, weight; photo,
  illustration, or none.
- **Signature moves:** the few specific choices that make it memorable.
  Identify the mechanic and its purpose; recreate that purpose in the
  product's own visual language.
- **Do not take:** logos, illustrations, brand marks, copy, and the overall
  composition that identifies the source product.

When references disagree on a trait, name the conflict and resolve it by the
roles from step 2; ask the user when the roles do not settle it.

Then define the **identity layer**: 1–3 moves that come from the product itself,
not from any reference. Derive them from the product's name, the object or
ritual in its domain, and its voice (for example a ledger rule, a stamp, a
handwritten mark, a field-guide label). Rules for them:

- each one has a job: mark the current place, confirm an action, express the
  subject, or set a deliberate tone for the audience;
- they are used sparingly, so they stay recognizable; one per screen region is
  usually plenty;
- they must survive the platforms the system will reach (web, mobile, back
  office): prefer moves expressible as color, type, line, and shape over
  custom illustrations;
- if an existing project document contradicts the owner's current request for
  identity, the current request wins; record the change.

Before spreading a new direction, compare genuinely different compositions
with the same data using
[visual comparison](../design-system-definition/references/visual-comparison.md).
If a guide from `design-system-definition` is missing locally, load that
skill by name and read the guide from its skill directory. If the companion
is unavailable, render two different layouts at the same viewport with the same
content and actions. Compare which fact and action users see first, including
at narrow widths, and record the trade-off. If rendering is unavailable, report
both directions as proposals. Do not replace them with a stock layout or a
house palette.
Present role, transfer, and trade-off with the evidence. Use an already
approved direction for bounded changes without reopening the decision.

## 4. Record it as the project's design system

For one isolated public landing page, use the compact record in
[designing a landing page](../design-system-definition/references/landing-page.md).
If the guide is unavailable locally, load `design-system-definition` by name.
If the companion is unavailable, keep the reference map with the offer, proof,
primary action, shared visual choices, and desktop/mobile preview. Use the
full record below when defining a system other screens will inherit.

Write the result where the repository keeps design or documentation (if nothing
exists, propose `docs/design-system.md`) using the
[design system record](references/design-system-record.md):

- a reference board: each reference with a source label, role, and date;
- tokens with values and the reference (or identity) each came from;
- component rules and states, and each screen's state matrix;
- testable signature and identity moves with the screens or states they apply
  to, and what each replaces;
- how the system maps to the other surfaces it may reach (web app, back office,
  mobile): which tokens and moves carry over unchanged and which adapt;
- a short checklist for reviewing new screens.

Put tokens in the stack's native mechanism (CSS custom properties, theme config,
platform theme) so components cannot drift from the record. Point the agent
instructions file (for example `AGENTS.md`) to the record as the source of
truth for interface work, so later sessions follow the same patterns.

Keep links and screenshots available during review. In repository files, use
source labels and extracted decisions for user-supplied references. Include
their original post, URL, or screenshot only when the user asks to preserve
or cite it.

## 5. Build against the record

- Use the project's existing component library and restyle it through tokens; do
  not hand-tune values inside components. On a new product, do not add a
  component library in order to have one.
- Start at the foundation: when screens already use shared tokens or theme
  names, re-point those names to the new values first, so every screen moves
  at once; keep legacy names as aliases until usages are migrated. Then fix the
  shell (navigation, top bar) and shared components, and only then individual
  screens.
- When adopting a component from a library such as 21st.dev, check license,
  dependencies, and accessibility first, then restyle it to the tokens.
- Use real content, an honest empty state, or realistic fixtures explicitly
  labeled in prototypes and tests. Do not present invented metrics,
  testimonials, logos, or people as product evidence.
- Apply the current accessibility criteria for the target platform: contrast
  for text and essential cues, visible focus, labeled controls, usable target
  sizes, and reduced motion. Fix a failure even if it is visible in the
  reference; record the deviation.
- Pass the hierarchy gate and the craft gate in
  [psychology and heuristics](../design-system-definition/references/psychology-and-heuristics.md)
  before calling a screen done. On a wide canvas, also pass the reading measure
  in that file. They are a usability floor, like contrast. If a reference fails
  one, adjust the minimum and record the deviation. Matching a
  flat or kit-like reference is not a reason to ship peer headings, equal
  buttons, identical cards for different jobs, or a wash over the subject. If
  the companion is unavailable, check the captured scan order, grouping,
  readability, and action emphasis directly against the task.

## 6. Compare side by side and close the gap

Capture the implemented screen at a comparable viewport when possible, using
the repository's tooling or an approved browser/screenshot tool. Put both
next to each other and review the transferred traits from the extraction sheet:

1. identify differences that affect the task, the intended effect, or craft;
2. fix them, or record why the difference is intentional;
3. recapture and repeat until no unintended difference remains, or report the
   remaining gaps honestly after a reasonable number of rounds.

Then look at every other screen the change touched, not only the one that
matches the reference. Token swaps create new pairs that nobody chose (a
selected label that was dark on a bright fill is now dark on a dark fill), and
mechanical replacements miss cases. Rerun the project's visual or accessibility
checks and compare their findings with the run before the change; a new finding
is a regression to fix, not noise.

Capture the states the reference does not show (empty, one item, many,
error, loading) with fixtures too, and review them against the same traits.
A screen that matches the reference only when full is not done.

For screens outside every reference's role, use the approved system and a
[pattern suited to the job](../design-system-definition/references/screen-patterns.md).
If making a broader change, record any additional direction or evidence it
needs; do not stretch a dashboard reference to cover a sign-in screen.

Inspect the result for these common defaults. Keep an approach only when it
earns its place in this brief; its appearance in a reference is not enough:

- gradient or accent that draws attention without purpose;
- centered hero with a pill badge above the heading and gradient text;
- a row of three cards with an icon in a rounded square;
- every container as a rounded card with a soft shadow;
- one sans-serif at uniform weights with no size contrast;
- emoji used as interface icons;
- glass or blur effects over content;
- micro-labels in letter-spaced CAPS above every group;
- summary cards tinted by meaning (a green card, a red card, a dark card) or a
  row of colored counters, where the reference uses neutral cards and a cue;
- a monospace font for money or metrics in a non-technical product;
- identical spacing everywhere, with no rhythm between groups;
- generic copy ("Get started", "Unlock the power of…") instead of product
  language;
- decorative color that marks nothing.

## Report

State which references were used and their roles, the identity moves and where
they appear, where the design system was recorded, what was compared (with the screenshots), remaining differences, and
any accessibility deviations from a reference. Do not describe the result as
matching a reference that was not visually compared.

## Guardrails

- Never apply a style from memory or from another skill when the user provided
  references; references win.
- On a new product, never apply a house palette, a sibling product's tokens, or
  a style from another skill, including an opt-in theme the user did not name.
- Take patterns and measurements, not identity. Do not recreate a specific
  product's brand, artwork, or layout signature, even if asked to make it
  "identical"; explain the boundary and offer the pattern-level version.
- Do not install design tools or component libraries without approval. A
  ready-made component kit is not the visual system of a new product. If the
  user approves one library component, restyle it to tokens that came from the
  research.
- Preserve behavior, data, routes, and public contracts when restyling.
