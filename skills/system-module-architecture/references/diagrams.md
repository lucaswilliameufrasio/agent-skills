# Diagrams that answer a question

Use a diagram when a reader must see order, ownership or a failure path that
prose would hide. One diagram answers one question; a second question usually
deserves its own diagram or phase, not more arrows on the first.

## Choose the form

- **Sequence** for who calls whom, in what order, and how failures come back.
- **Flowchart or boundary map** for who owns state and where a request crosses
  a trust or network boundary.
- **ERD or lifecycle** for data shape and allowed transitions.

Order matters in a sequence. Draw guards in the order the code applies them:
an origin check before authentication is a different system from one after it.
When several errors share one return arrow, split the paths if they carry
different bodies, retries or translations.

## Trace every edge to evidence

Derive the diagram from code, contracts or measured behaviour, and keep the
citations beside it (file and line, or the contract section). Every arrow that
was not traced is a hypothesis, not architecture. Re-read the source after each
edit: omissions and reordered guards are the common defects, and layout tools
do not detect them.

Match the visual vocabulary to the meaning. A dashed or "async" style on an
error response tells the reader the wrong thing. If the tool's legend assigns
semantics to line styles, use the style that matches the semantics.

## Keep the source, export the picture

Keep the text or JSON source under version control and treat SVG, PNG or HTML
as exports. Name the source revision next to the export. A text source lets a
reviewer diff the change; a raster image does not.

## Check legibility where it will be read

Measure the effective text size, not the font size in the source. A wide
sequence scaled into a narrow viewport shrinks the text with it:

- A 1,635 px Mermaid sequence at a 390 px viewport renders text at about
  3.4 px; at 768 px it is about 7.1 px. Both are unreadable without zoom.
- An interactive HTML diagram at 1,200 px natural width rendered about 9 px
  at 1,440 px and about 5.4 px at 390 px, with horizontal cropping.

Keep effective text at roughly 12 px or more at the narrowest supported width.
If the diagram cannot fit, split it by phase or provide horizontal scrolling
with a visible affordance. Verify the narrow viewport explicitly; do not infer
it from the desktop render.

## Run a blind read

Ask someone who has not seen the code, and who sees only the diagram, to
answer the questions the diagram exists for: who writes this state, what the
caller receives when validation fails, what happens when a dependency is down.
Ask what looks ambiguous. A reader who cannot answer from the picture found a
gap in the diagram, not in themselves. In practice this catches missing steps
(a session check that only appears in the read path) and misleading styles more
reliably than self-review.

## Text or interactive

Both can be correct. Choose by the cost of the artifact and the reader's job:

- Text (Mermaid or equivalent) is a few kilobytes, diffs cleanly, renders in a
  second and fits a decision document. It has no layout validation, so pair it
  with the blind read and the width check.
- Interactive HTML (for example Archify) validates schema, spacing, viewport
  fit and browser rendering, and adds zoom, routing and export. In exchange,
  the source is a larger coordinate-level file, each artifact is roughly a
  megabyte, layout gates can reject a tall diagram until it is split, and the
  tool still cannot tell that a step is missing.

Use the interactive form when navigation or presenting to non-engineers earns
its cost; otherwise keep the text source and export a still.
