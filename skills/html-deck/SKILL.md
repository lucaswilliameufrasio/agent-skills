---
name: html-deck
description: >-
  Build and verify a portable HTML slide deck that opens from disk, keeps one
  deciding fact per slide, credits every image, and prints one page per slide.
  Use for a deck the recipient edits or forwards.
---

# Portable HTML deck

A deck is a document people forward, print and read without you. Build it so it
opens from `file:`, then verify what the recipient will actually do with it.

Two branches of the evidence apply, and a deck needs both. The **legibility**
branch — hierarchy, measure, contrast, targets, reduced motion — keeps text
readable; a deck can pass all of it and still be dull. The **persuasion**
branch decides whether anyone reads the second slide: visual appeal is judged in
about 50 ms and stays consistent with longer viewing (Lindgaard et al. 2006), a
sentence assertion with visual evidence beats a topic headline with bullets for
comprehension and recall (Garner & Alley), and words plus relevant pictures beat
words alone (Mayer's multimedia principle). Attractive presentation raises
perceived usability (aesthetic-usability effect), and in Fogg et al.'s study of
2,684 participants, "design look" was the most frequently mentioned factor,
appearing in 46.1% of the 2,440 comments analysed. See
[psychology and heuristics](../design-system-definition/references/psychology-and-heuristics.md)
for the principles, and treat a text-only deck as unfinished, not restrained.

## Plan before the markup

1. **One deciding fact per slide.** Name it in one sentence. If a slide has two
   facts, split it. People remember the first, the last and the peak
   (serial position, peak-end), so the takeaway opens and the decision closes.
2. **Three visual pillars, tied to the content.** For example: a restrained
   palette, one type family per role, a single accent. Say what each pillar
   does for the reader. Record them at the top of the stylesheet so a later
   edit cannot drift. This is the art-direction pass, at deck scale.
3. **Two layers:** the deck shell (stage, slide, navigation, counter) and the
   content. The shell never changes between slides; the content always does.
4. **Name the delivery shape:** opened from disk, projected, printed, or all
   three. Printing is the path that breaks first.
5. **Assertion, not topic.** Write the headline as a full sentence that states
   the claim ("Pedido e estoque usam o mesmo registro"), never a label ("Recursos
   da plataforma"). The sentence is what the audience remembers and what
   the slide must prove.
6. **One visual per slide that carries the claim.** A photo of the real thing,
   a diagram of the flow, a chart of the measured values, or two large numbers
   — not decoration and not a bullet list with a background image. The picture
   is the evidence; the words are the caption. If you cannot draw the claim,
   the claim is not ready.
7. **Scale contrast.** One element must be much larger than everything else on
   the slide — the headline, a number, or the image. Six identical frames with
   equal-weight text read as a document, and a document is what people skim.
8. **Variety across the deck.** Alternate a full-bleed image, a split with a
   diagram, a comparison of two panels, and a big-number slide. Repetition of
   the same layout is what makes a deck feel generated.
9. **Write like a person.** Second person, short sentences, no policy voice
   (Mayer's personalization principle). "Você confirma o pedido e só depois
   descobre que faltou estoque" beats "a fragmentação operacional é o problema".

### What a legible but dull deck looks like

It passes every mechanical check and nobody reads it. The signs, all seen in
one real deck: headlines that label topics instead of stating claims; every
slide a bullet list or a table; no image, diagram or chart anywhere; identical
cards repeated; a single accent used only on a 12 px eyebrow; a type scale
where nothing is much larger than anything else. Fix these before adding more
polish — more shadow, gradient or motion does not replace evidence on the
slide.

## Match the deck to who receives it

The same product needs different decks for different rooms. The variable is not
the job title, it is **how much this specific room will engage with the argument**
(Elaboration Likelihood Model, Petty & Cacioppo, 1986): with high involvement and
ability people process the argument; with low involvement they lean on cues —
the person, the visual, the number. Mayer's boundary conditions point the same
way, for the principles where expertise moderation was observed (modality,
redundancy): the effect shrinks for an audience that already knows the material.
And a first impression of visual appeal forms within about 50 ms (Lindgaard et
al., 2006), before any argument is read, so appearance sets the terms on which
the argument is received — it does not replace the argument.

Ask two questions before the outline:

1. **Can this room reject the proposal?** (authority)
2. **Will they evaluate the argument in the time we have?** (involvement and
   ability)

- **Both** — claim, evidence, limit, decision. Diagrams and measured numbers
  carry it.
- **Can reject, cannot evaluate** (a board approving a technical choice in ten
  minutes): open with the cue, then a short decision-ready block — the claim, the
  number that matters, the limit, the ask. Do not hand them the full argument.
- **Can evaluate, cannot reject** (a first meeting with a technical buyer): give
  the claim and the evidence anyway. They are the highest-elaboration reader in
  the chain, and they will be asked later.

Mixed rooms are the normal case, so **sequence** instead of averaging: open with
the framing everyone needs (product, number, action), then deepen the evidence
for the people who will evaluate. Each group finds its route; the deck still has
one spine.

## Evidence before structure

Two rules come from getting this wrong:

1. **Documents tell intent, not state.** A README, an ADR or a plan says what the
   project means to do and how to start it; it does not prove a capability exists.
   For that, run the product or use a real capture. When the document and the
   product disagree, the product wins and the divergence is a finding to report.
2. **Label a mockup or do not show it.** A concept mockup is legitimate when it is
   visibly marked as a proposal. A fabricated screenshot presented as the real
   product is not, and neither is a capture that was never taken. If the product
   cannot be shown, cut the slide or use a diagram; do not put an
   "evidence unavailable" note on an external deck.

## Build

- No build step and no external font or script. Decide the delivery contract
  first: either a **folder** (one HTML plus its images) that is forwarded
  whole, or a **single file** with every image inlined as a data URI. State
  which one the deck is; a folder sent as one HTML file loses its images.
  Give each `img` a `width` and `height` so the layout does not jump.
- Tokens first: palette roles, a three-step type scale (display, body,
  caption), spacing steps. Everything else uses them (`var(--…)`); no stray
  hex values or one-off font sizes.
- Prose stops at a readable measure — roughly 45–75 characters for continuous
  Latin-script text. Tables, charts and image stages may use the full width.
  Say which regions are allowed to be wide.
- One isolating cue per slide (Von Restorff): the accent marks the deciding
  fact. If everything is accented, nothing is.
- Group by space before you add a border (Gestalt). Keep related values next
  to their labels.
- Controls: arrow keys plus visible buttons, at least 44 px (project guidance
  for frequent touch actions; WCAG 2.2 SC 2.5.8 asks for 24 × 24 CSS px with
  stated exceptions such as spacing and inline links), with a focus ring
  visible on the stage colour. Ship a skip link that is the first tab stop.
- Motion: honour `prefers-reduced-motion`; nothing flashes more than three
  times per second.
- Print: `break-after: page` per slide, navigation and skip link hidden, and
  every slide forced visible. A4 or Letter, with margins in millimetres.

## Brand tokens

Take the palette, the type, and the logo from this product's own design
system, theme file, or press kit, and record the path. Do not invent a palette
for a product that already has one, and do not recolour the logo. Do not borrow
those tokens from a different product. If the user has not said this deck
belongs to an existing brand and the product has no approved system, follow the
new-product rule in `design-system-definition` instead of a house or stock
palette.

- **Check the brand accent as text before using it.** A saturated brand colour
  often passes as a graphic cue and fails as type. If it is below 4.5:1 on the
  slide surface, keep it in the cue (rule, chart, logo) and use a variant of
  the same hue for text that measures 4.5:1 **against that surface** — darker
  on a light slide, lighter on a dark one. Check the colour you actually use,
  not the one you started from, and state which is which in the deck's notes.
- **A dark product gets a dark deck.** Map the slide surface to the product's
  surface token and the ink to its text token, instead of forcing a light
  theme onto it.
- **One accent per deck.** If the product's system already names a single
  action colour, use that one and nothing else.

## Images and other people's work

Credit every image where it appears, not only in a colophon. For each one
record **source, author or owner, licence, and the modification you made**.
This is the same per-item provenance rule the game collection applies to
assets: unknown rights do not ship, and attribution travels with the file
because the file is what gets forwarded.

- Author it yourself when you can, and say so.
- Generated or painted material still needs the tool and the prompt or source
  recorded.
- Charts drawn from your own measurements say so, and name the measured values
  in the caption or the accessible description.
- Do not put a private product's screenshot, URL or name in a public deck.

## QR codes

A QR code is worth adding **only when the deck has a stable public URL**. A
code holding a `file://` path decodes correctly and is still useless: the path
exists on your machine, and a phone will not open it.

When there is a URL: put the URL as visible text beside the code (the code is
not readable by everyone, and a printed page cannot be tapped), keep the quiet
zone, use dark modules on a light field, and print it at a size that scans from
reading distance — about 20 mm for a short URL, larger for a long one. Count the
modules: a 21-module code at 1 mm per module is 21 mm plus the quiet zone.

## Verify before you hand it over

Run these against the built file and keep the numbers:

1. Open from `file:`: zero console errors, zero failed requests, images
   loaded (`naturalWidth > 0`).
2. Keyboard: arrows, Home and End change slide; counter and hash follow; the
   page does not scroll unexpectedly.
3. Focus: first tab is the skip link; buttons show a focus ring.
4. Contrast, computed from the rendered colours: 4.5:1 body text, 3:1 large
   text and essential cues. Aim higher for captions you want read.
5. Measure: characters per line inside 45–75 for prose.
6. Narrow and zoom: 320 CSS px and 200% text with no horizontal overflow and
   no clipped element.
7. Busiest slide at the smallest supported size and the largest supported
   text — the deck equivalent of the game HUD check.
8. Brand accent as text meets 4.5:1 on the slide surface, or a same-hue
   variant that does is used for type while the brand colour stays in the cue.
9. Grayscale: hierarchy still leads the eye without colour.
10. Print: one page per slide, navigation hidden, text extractable from the PDF.
11. QR, if used: decode the printed code back to the exact URL.
12. **First impression, one second:** look at the cover for about a second and
    say what the deck promises and what the product is. If the honest answer is
    "a document", the deck is unfinished.
13. **No bullet wall:** count the slides whose only content is bullets or a
    table. A deck made mostly of those fails the visual rule even when every
    contrast and measure number passes.

Record what could not be verified — a human reading test, the recipient's own
format, and projection on a real projector usually cannot be checked here.
Say plainly that the checklist is a floor: passing it does not make a deck
interesting, and the first-impression and variety checks are the ones a person
still has to judge.
