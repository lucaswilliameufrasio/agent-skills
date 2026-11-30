---
name: logo-construction
description: >-
  Construct or review a logo for the surfaces it must survive, and check
  geometry and trust. Use for logo, logotipo, criação de logo, wordmark, app
  icon, or favicon. Asks where it will be used before drawing.
---

# Construct the logo

Build or review a logo, wordmark, lettermark, symbol, app icon, or favicon.
A new mark is vectors. A mark the user already has is diagnosed before any
redraw. Talk in the language of the user. Then check the construction claims
and the surfaces where the mark has to survive.

Geometry is a construction you can measure. People call some of these systems
sacred geometry. That nickname adds no test. A passing claim means the filed
numbers agree with that kind. An id is read from the file. A number written
in the claim is not checked against the drawing. A pass does not mean the
mark is good. The surfaces decide that.

A generated bitmap may be a sketch. The master is an SVG you can rebuild.
A trace of a new sketch is redrawn before it ships. A trace of a mark they
already have keeps the symbol they named. The review section says what else
may stay.

## When this is the wrong skill

| Need | Skill |
| --- | --- |
| The product's visual system | `design-system-definition` |
| UI from references the user chose | `reference-driven-design` |
| Flows and screens | `user-experience-design` |

Another company's mark stays untouched. A reference the user brings is a
constraint: what to avoid, or a mood they name. Draw original geometry. The
user's own mark is in scope when they ask for a critique or a revision.

## 1. Learn the job before drawing

Do not draw a finished mark until you can name what it stands for and every
place it will be seen.

When the user already said both, restate them in two lines and continue.

When either one is missing, ask in one message, in the user's language, and
wait. Ask only for the missing facts:

- the name, spelled as it must appear
- each surface, with the smallest and the largest
- what the mark must stay away from
- colors and backgrounds already decided
- whether this extends a mark they already have
- which files they need back

A missing preference gets a stated default: one-color symbol, the name set in
a font whose license you have read, an SVG master, no dimensional render, and
no icon package, until the user names a surface that needs more.

Lock the brief in one sentence. Example, for a fictional booth: "A one-color
symbol and the word Silt Ferry, for a 16px favicon, a 24px navigation mark,
and a 40mm printed ticket." Use the user's name and surfaces.

"Decide for me" answers who chooses the direction. It does not answer where
the mark will be used. "Do not ask" does not supply a manual, a symbol, or a
surface that was not in the message. Say what is missing and wait.

## Review a mark they already have

When the user sends or describes an existing logo and wants a critique or a
soberer version, review it before any redraw. Wait for the picture or the
description. A diagnosis of a mark you have not seen is a guess. Say so.

Judge the category they named. Money, credentials, health, and legal work
punish the signals of an informal online pitch: glow, gold gradients, fake
seals, texture, drop shadows, and extra symbols. A company that operates in
a plainspoken way gets a plain silhouette. A luxury or mystical treatment
belongs in the reply only when the user asked for that character.

Answer in this order:

1. Diagnosis. What still identifies the mark. What, in this specific drawing,
   reads as crowded, decorative, or hard to trust. Tie each negative reading
   to a visible part.
2. Three to five changes, in priority order. The first changes remove the
   untrustworthy signals. Later changes are polish.
3. One sober direction, in words. Name the symbol that must stay, the parts
   that leave, the ink, and the smallest size. Do not generate an image.
4. A prompt for the user's own image model, when they will use one for the
   next study. Name the symbol that stays, one ink, a flat background, and
   the bans: extra symbols, glow, texture, gold, 3D, mockups, and a second
   idea. Say the picture is a study to redraw as SVG.

A more elaborate or model-generated version fails when it adds parts. Prefer
removal. Keep one required symbol. Two required symbols survive only when
both still read at the smallest size. Otherwise one of them becomes the
silhouette and the other leaves.

A written manual counts only when they gave it to you. Its symbol, the
variants it names, and its clear-space module are then the brief. Each
surface uses the variant that manual assigns. File a ratio only when the
manual states that ratio and the drawing matches. A prohibition in the
manual wins over a flourish they ask for in the same message.

A stair-step file of that mark is a trace. The rebuild keeps the named
symbol. A bar, frame, or caption in the trace that nobody named is not part
of the mark. When they gave you no manual, say so. Do not invent official
colors, a module, or a construction to fill the gap.

After they accept a direction, continue at step 2. Skip the three-silhouette
pitch on a review they already decided.

## 2. Pick a direction

Show two or three black silhouettes at the proportions of the smallest
surface. Ask which one to construct. When the user already told you to
choose, choose one, say why in one sentence, and build that one.

Reduce the chosen direction until removing another part changes what the
smallest size reads as. One or two moves on a wordmark are enough: a cut, a
ligature, or a terminal. Read the font license before outlining letters. When
logo use is unclear, draw the letters or pick a face whose license you have
read.

## 3. Declare one construction

Choose one system from [construction](references/construction.md) because the
mark needs it. Otherwise file a `freehand` claim and leave ratio stories out
of the reply.

Write the centers, radii, and ratios into a claim file next to the SVG.
Thresholds live in [tolerances.json](references/tolerances.json). Run, from
this skill's directory:

```bash
python3 scripts/check_construction.py mark.svg claim.json
```

`python3 scripts/check_construction.py --self-test` checks the checker.

A failing claim is rewritten or the drawing changes. Leave the tolerance file
alone. φ, a Fibonacci run, and a golden spiral are three different claims.
File only the one you built.

The sample pair [fixtures/vesica.svg](fixtures/vesica.svg) and
[fixtures/vesica.json](fixtures/vesica.json) is a vesica that passes. It is
not a default style.

## 4. Correct the eye

When a curve and a flat are meant to look the same size, the curve is drawn
a little larger. File that pair under `alignments`, set `exact_grid` to
false, and add an optical note with the measured amount and the size you
looked at. The checker compares the note to the drawing.

A spiral, a pentagon, or a golden section that the checker rejects comes out
of the explanation.

## 5. Prove the surfaces

Look at the mark on every surface in the brief:

- one ink, and the reversed version, when the brief includes them
- the smallest size, as a raster (resvg when it is installed; when it is missing, say the raster proof did not run)
- grayscale, so a second color has to earn its place
- the platform safe area when the surface is an app icon
- the printed minimum feature when the surface is print

Platform numbers and the print default are in the construction reference.
Re-read the current platform page when an app-store icon ships.

Negative space that disappears at the smallest size is not part of the idea
you describe.

## 6. Deliver

Deliver the master SVG, the claim file, the checker output, and the files
those surfaces need. State the clear-space module. State the checks that
ran and the checks that did not.

The toolbox is [tools](references/tools.md). Use the smallest set the brief
earns. When the user hands you the long list, name the programs you left
unused and the one-line reason.

Show the mark on its surfaces, not only on an empty artboard.

## Example of the reasoning

Fictional brief, already complete: Silt Ferry, a one-boat ticket booth.
Surfaces: a 16px favicon, 24px in the navigation, a 40mm ticket in one ink,
and a reversed version.

Step 1 restates that and asks nothing else. The chosen silhouette is a sail
made from a vesica: two equal circles whose centers are one radius apart.
The claim uses kind `vesica`, and `exact_grid` is true because no curve is
being matched to a letter. The checker confirms the lens height equals the
radius times the square root of 3. The wordmark is a second file. Its round
letters overshoot the flat caps, so that file carries an alignment and
`exact_grid` is false.

A Fibonacci quarter-circle spiral and a golden spiral were not the
construction, so the reply does not mention them. Tools for this brief: the
SVG, the checker, a license-checked face for the word, and a raster proof at
16px and at the ticket size. The sail shape is not a default. The next brief
starts again at step 1.

## Before handing it over

- The use and the surfaces are restated, or you are still waiting on that answer.
- A review names parts that are actually in the mark, orders three to five changes, and generates no image.
- A manual is used only when they gave it. An unnamed bar or frame in a trace is not shipped as part of the mark.
- Every ratio story in the reply has a claim the checker passed.
- The smallest surface was looked at, or you said it was not.
- The file list matches the surfaces, and the unused programs are named when a long toolbox was offered.
