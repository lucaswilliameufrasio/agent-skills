---
name: user-experience-design
description: >-
  Design and verify user journeys: first value, return use, one job per
  screen, navigation, screen states, feedback, perceived speed, and recovery.
  Use for onboarding, activation, retention, or when building or reviewing
  screens and flows.
---

# Design the user experience

Visual polish does not rescue a confusing product. This skill covers what the
user goes through: which screen does which job, how they move between them,
what every screen shows in every situation, how the app answers each action,
and how fast it feels. It works on web, mobile, desktop, and terminal apps.

It contributes no visual style. Colors, type, and components come from the
project's design system (see [which skill to use](#which-skill-to-use)).

The order is the method: **job → structure → states → interaction → speed →
proof**. Do not lay out a screen before its job and its states are known.

## 1. Start from the user's job

For each screen or flow in scope, write down from the code, the product docs,
or the request:

- who uses it, the one thing they came to do, and how they arrive (link, menu,
  notification, deep link, search);
- what they need to see to decide, what they can do next, and which states
  have no action;
- what "done" looks like, and where they go next;
- how often they do it, and what a mistake would cost them.

When the request covers a whole system or a new feature area, map actors and
journeys with `system-module-architecture` first, then return here for each
screen.

For onboarding, activation, or retention, use
[first value and return](references/first-value-and-return.md) to turn the job
into an observable result and test first use separately from repeat use.

## 2. Structure: one job per screen

A screen that does everything is the most common failure of generated
interfaces. Signs:

- unrelated actions compete visually without clear scope;
- create, browse, edit, configure, and delete forms on the same page;
- tabs or accordions used to hide jobs that should be separate places;
- settings and destructive actions next to everyday tasks;
- a page that has to scroll through sections nobody needs at the same time;
- no URL, route, or back step for a place the user clearly went to.

Split when the intent, permission, risk, frequency, or lifecycle differs. Use
the lightest container that fits the job:

| Job | Container |
| --- | --- |
| Find and pick among many items | list or search screen; filters and sort stay on it |
| Compare records or act in bulk | table or aligned list; keep comparable values and the identifying field visible |
| Move work through meaningful stages | board or grouped list; preserve stages and offer an alternative to drag |
| Look at one item and act on it | detail screen with its own URL or route |
| Short, interrupting task that returns to the same place (rename, confirm, quick add) | dialog, sheet, or inline edit |
| Long creation with dependent steps | dedicated page or a stepped flow with saved progress |
| Rare configuration | settings area, grouped by topic, out of the daily path |
| Destructive or irreversible action | its own confirmation step, apart from frequent actions |
| See what changed and where to investigate | monitor with meaningful exceptions, freshness, and a direct path to affected records |

Use [screen patterns](../design-system-definition/references/screen-patterns.md)
for the trade-offs, density, and narrow alternatives. A single job can span
closely related regions: for example, a run's steps and its recovery action.
If this or the task-based review guide below is missing locally, load
`design-system-definition` by name and read the guide from its skill
directory. If the companion is unavailable, use the table above. Check
whether the layout still exposes essential facts and actions with sparse
and dense data, long labels, and a narrow viewport.

Do not over-split either: steps the user always does together, with the same
data in view, belong on one screen. A wizard for a three-field form is worse
than the form.

Navigation rules:

- The user can always tell where they are, how they got there, and how to go
  back. Back returns to the previous place with its scroll, filters, and
  selection intact. Implement the offset with `scroll-restoration`.
- State the user would share or come back to (filters, tab, selected item,
  page) lives in the URL or the platform's equivalent.
- Mutually exclusive overlays and modes are one state value, not several
  booleans (see `single-state-enum`).
- Top-level choices stay few; the rest is reached through the screens above.
- Give links and actions **information scent**: name the destination or result
  in the user's vocabulary. Reveal secondary details on demand, while keeping
  the primary action and prerequisites, costs, and risks visible when they
  matter. Test from the entry point with a goal and no instructions on where
  to click; record the first choice, wrong turns and whether the user arrives.

When asked to build the "single screen for everything", explain the competing
jobs, propose the split, and build the smallest coherent set of screens. Ask
only when the split changes a product decision.

## 3. States: design every one, not just the full screen

A screen designed only with a comfortable amount of sample data is unfinished.
Before building, inventory the states for every screen and shared component
with the [state matrix](references/screen-states.md). Mark rows **designed
and verified** when the evidence supports them, **not applicable** with the
reason, or **pending** until verified. At minimum, think through:

- **amount:** first use with nothing, nothing matching a search or filter,
  everything cleared, exactly one, a few, many with paging, and more than the
  layout was drawn for;
- **content:** long names, missing optional fields, missing images, other
  languages, large text settings;
- **time:** first load, reload over existing data, saving, slow, offline,
  stale data;
- **failure:** a recoverable error with retry, a fatal error, a validation
  error, partial success in a batch;
- **access:** no permission, read-only, signed out, expired session;
- **done:** the updated state is visible after a small action; provide a
  lasting result or receipt if users need it for a later decision.

Each empty state says what is missing and offers the next useful action. The
first-use empty state, the "no results" state, and the "all done" state are
three different screens with different copy and actions.

Model combinations that change the action or first read: for example, setup
complete with a stalled queue, or stale data while a previously visible
exception might still matter. Mark a state verified only when representative
evidence covers the claimed behavior and layout (step 6).

## 4. Interaction and feedback

- Acknowledge input immediately. Show progress when a wait is perceptible.
  Use a skeleton for a first load when the structure is predictable, existing
  content for a refresh, and determinate progress when the system knows how
  much work remains. For long work, let users leave or cancel where supported.
- Keep the previous content visible while a filter, sort, or page loads;
  replacing a list with a spinner on every keystroke loses the user's place.
- Reserve space for content that loads late so the layout does not jump.
- Treat optimistic changes as pending until authoritative confirmation. Use
  them only for low-risk, reversible changes. Follow the
  [slow and failed operations contract](references/perceived-performance.md#slow-and-failed-operations)
  for rejection, retry, and partial availability.
- Prefer undo to a confirmation dialog when the action is reversible. Keep
  confirmation for what cannot be undone, and name what will be lost.
- A disabled control says why it is disabled and what enables it. Do not
  disable the submit button as the only form validation.
- Forms: ask only for what the job needs; validate when someone can act on
  the result rather than on the first keystroke. Place errors next to the
  field and add a linked summary when errors can be scattered. After a failed
  submit, keep entered values, including invalid ones the user needs to
  correct. Clear only fields whose values must not be retained or returned;
  explain what needs re-entry. Protect unsaved changes on navigation.
- Move focus on purpose: to the new screen's heading after navigation, into a
  dialog when it opens, back to the trigger when it closes, to the first error
  after a failed submit.
- Every action works by keyboard (and screen reader or switch on mobile);
  frequent users get shortcuts for frequent actions.

## 5. Perceived speed

Make the app feel fast by starting work before the user waits for it. Measure
first: know which navigation or action is slow and where the time goes
(`performance-optimization` owns finding real bottlenecks).

**Prefetch on intent** loads the data or code for a likely next screen when
the user shows intent (pointer resting on a link, focus on it, the press
starting, the item scrolling into view), so the screen is ready when they
arrive. Use it for navigation to read-only screens the user is likely to open,
such as list → detail or the next step of a flow. Do not use it for anything
with side effects, for costly or rate-limited requests, or on metered
connections. Details, signals, framework hooks, and limits are in
[perceived performance](references/perceived-performance.md).

Other techniques in that reference: stale-while-revalidate caching, skeletons
that match the real layout, optimistic updates, keeping previous data during
transitions, loading the code for the next route ahead of time, and rendering
the first screen before secondary panels.

A technique that hides slowness is not a fix for a slow backend; report the
slow call as well.

## 6. Prove it on the real app

- Drive each journey end to end on the running app, as the user would,
  including the back button and a reload in the middle.
- Verify every applicable matrix row with a fixture or real data. Inspect
  captures for distinct layouts and states that change the primary decision
  or action, at applicable sizes in
  [Wide canvas and reading measure](../design-system-definition/references/psychology-and-heuristics.md#wide-canvas-and-reading-measure).
  Reference shared evidence only for equivalent behavior and layout; use
  automated checks for repeatable assertions. Use the project's verification
  path or the workflow in `create-verification-skill`. Native desktop apps
  follow `desktop-visual-qa`.
- Walk the main journey by keyboard only.
- Check whether the screen makes the right question easy to answer using the
  [task-based review](../design-system-definition/references/visual-comparison.md#review-with-a-task).
  If the guide is unavailable, state a realistic goal without naming where to
  click, write down the expected result, and walk the task. Record wrong
  turns and whether the result matched. Report the walkthrough separately
  from observed user behavior and screenshot regression.
- For prefetching, show in the network or request log that hovering or focusing
  fetches the target once, that navigation then uses it, and that no request
  with side effects was prefetched.
- Report each screen with its matrix: designed and verified, not applicable
  (why), or pending. Do not call a screen done while rows are pending.

## Which skill to use

Not every agent or harness knows which skill fits which part of interface work.
Use this table, and name the skill you used in the report:

| Need | Skill |
| --- | --- |
| Actors, journeys, and modules for a new system or feature area | `system-module-architecture` |
| Web feature structure, data sources, validated API calls | `web-capability-architecture` |
| Evaluate or adapt reference screens | `reference-driven-design` |
| Compare directions and define the system, with or without references | `design-system-definition` |
| A logo, wordmark, app icon, or favicon | `logo-construction` |
| Restyle every screen of an existing app | `interface-redesign` |
| One state value for overlays and modes | `single-state-enum` |
| Scroll offset when leaving a list and coming back | `scroll-restoration` |
| Pagination, error bodies, and API shape behind a screen | `http-api-conventions` |
| A slow screen or endpoint, measured | `performance-optimization` |
| The server-side safety or progress guarantee behind a race | `concurrency-contracts` |
| A repeatable way to drive the real app and capture evidence | `create-verification-skill` |
| Native desktop screenshots and interaction checks | `desktop-visual-qa` |
| Proving the delivery meets each request | `acceptance-traceability` |

The hierarchy and craft gates and the ethical limits on engagement in
[psychology and heuristics](../design-system-definition/references/psychology-and-heuristics.md)
apply to every screen; if that file is not installed, read it from the
agent-skills collection.

## Guardrails

- Never fill a screen with invented items, counts, people, or reviews to make
  it look complete. Use real data, fixtures clearly marked as fixtures in tests
  and demos, or an honest empty state.
- No dark patterns: no fake urgency, confirmshaming, hidden cancel or opt-out,
  pre-ticked consent, or endless feeds added to raise time spent.
- Never prefetch side effects. An optimistic display follows an explicit user
  action; it cannot authorize a write, claim completion, or count as value
  delivered.
- Preserve existing routes, deep links, and persisted state when restructuring;
  redirect old URLs instead of breaking them.
- A screen structure change that alters what users can do is a product
  decision; state it and get agreement before removing a path users rely on.
