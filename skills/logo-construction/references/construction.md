# Constructions the checker can measure

The procedure, including the command, is in [SKILL.md](../SKILL.md).
Thresholds are in [tolerances.json](tolerances.json). The lock is
[check_construction.py](../scripts/check_construction.py).

A claim file sets `exact_grid` to true or false and lists `claims`.
`require_viewbox`, `forbid_text`, and `forbid_images` default to true.
`alignments` and `optical` default to empty. Theta in a golden spiral is
radians. User units only: no `px`, `mm`, or percent in the attributes the
checker reads. A `DOCTYPE` or an `ENTITY` is refused before parsing. Expand
transforms and `use` elements first. Outline live text before the master is
final.

The self-test fails if `phi_relative` grows large enough that 13/8 counts as
φ. Leave that file alone to make a story pass.

## What a passing claim means

The checker compares the numbers in the claim with the rule for that kind.
When a field is an element id, that attribute is read from the SVG. A radius,
sample, side, or point written as a number is not compared with the path.
A pass does not prove the drawing contains that construction. The mark still
has to survive the surfaces in the brief. The checker does not see a story
you forgot to file, and it does not judge taste.

The popular Fibonacci-circle overlay on the Apple logo was drawn after the
mark. Rob Janoff has said the original was drawn by hand. The bite is there
so the shape still reads as an apple at small size. David Cole's measurement,
reported by Fast Company and Gizmodo in June 2013, showed those circles do
not stay on φ. Leave that logo alone. On your own mark, a failed measurement
leaves the explanation.

## Systems

File the system you actually built.

### Freehand

`{"kind": "freehand", "reason": "one sentence"}`. Use this when the mark is
drawn by eye. A freehand file carries no golden-ratio story.

### Ratio

`{"kind": "ratio", "left": 2, "right": 1, "expect": "sqrt2"}`.

`left` and `right` may be numbers or `{"id": "frame", "axis": "y"}`. The axis
is `x` or `y`. The measured value is `left / right`.

Named expects: `phi`, `sqrt2`, `sqrt3`, `sqrt5`, `half`, `third`, `quarter`,
or a plain number. `phi` uses `phi_relative`. Every other expect uses
`construction_relative`.

φ = (1 + √5) / 2. A golden rectangle is this claim on its two sides. A √5
rectangle is a different frame. Building φ from a √5 diagonal is allowed
when the filed sides then match φ. Filing the √5 frame itself as φ fails.

### Fibonacci radii

`{"kind": "fibonacci_radii", "radii": [8, 13, 21]}` or `"ids"` of circles.

The sizes, sorted, must be one scale of a contiguous Fibonacci run
(1, 1, 2, 3, 5, 8, 13, 21, …). 10, 20, 30, 50 passes because it is
10 × (1, 2, 3, 5). It still fails a `phi` claim: 5/3, 3/2, and 2 are not φ.
8/5 and 13/8 are Fibonacci pairs, and they also fail a `phi` claim.

Two equal radii fail this kind. Equality is a ratio claim of 1. A run of
three may start with the two equal Fibonacci 1s, so 8, 8, 16 passes as
1, 1, 2.

A radius that doubles each step (1, 2, 4, 8) is a ratio of 2. File that
ratio. It is not a Fibonacci run.

### Golden spiral and the quarter-circle spiral

Golden spiral, theta in radians:

```text
r(theta) = a * phi ** (2 * theta / pi)
```

At a quarter turn, theta = pi / 2 and the radius is a × φ.
`{"kind": "golden_spiral", "start": 10, "samples": [{"theta": 0, "radius": 10}]}`.
The samples are points on the drawn mass. A spiral that sits in the margin
and does not touch the mark is not filed.

The quarter-circle spiral is different. Draw squares whose sides are a
Fibonacci run and put a quarter-circle in each square. The first two squares
are the same size, so the first quarter-turn does not grow. File those radii
as `fibonacci_radii`. Filing them as `golden_spiral` fails, because the
golden spiral grows by φ on that same quarter-turn.

### Vesica

Two circles of equal radius whose centers are one radius apart. The lens
height is radius × √3.
`{"kind": "vesica", "a": "left", "b": "right"}` on circle ids.
The sample [vesica.svg](../fixtures/vesica.svg) is this system and nothing
else.

### Tangent circles

External tangent: the center distance equals the sum of the radii. Internal
tangent: the center distance equals the absolute difference.
`{"kind": "tangent_circles", "a": "hull", "b": "sun", "mode": "external"}`.

### G1 curve ends

The outgoing cubic direction is `P1 - P0`. The incoming direction at the
other end is `P3 - P2`. The factor of 3 in the derivative cancels.
`{"kind": "tangent_vectors", "a": [1, 0], "b": [2, 0]}`.
Parallel vectors that point the same way pass. A corner fails. Opposed
directions fail.

The checker stops at G1. A curvature claim stays out of the reply until you
have measured both radii of curvature and shown they match. Say that the
checker did not verify that part.

### Superellipse

`|x / a| ^ n + |y / b| ^ n = 1`.
`n = 2` is an ellipse. `n = 4` is a common squircle.
`{"kind": "superellipse", "a": 1, "b": 1, "n": 4, "points": [[1, 0]]}`.
The point `[1, 0]` sits on the curve for every n. The unit-circle corner,
where x and y are both half of √2, misses the n=4 squircle. The self-test
locks that difference.
The points are samples of the container you drew.

On iOS, iPadOS, and macOS, deliver a full-bleed square. The system applies
the mask. Keep the main mass centered, and use Apple's current production
grid when the icon ships there. Do not draw the mask into the asset.
[App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons).

### Pentagon

In a regular pentagon the diagonal equals the side times φ.
`{"kind": "pentagon_diagonal", "side": 10, "diagonal": 16.18034}`.
Use it when the mark is five-fold. This claim uses `phi_relative`.

### Root rectangles

The long side equals the short side times √2, √3, or √5.
`{"kind": "root_rectangle", "width": 100, "height": 141.421, "root": 2}`.
√2 is the A-series page ratio. It is not φ.

### Rotation

`{"kind": "rotation", "cx": 0, "cy": 0, "order": 2, "points": [[1, 0], [-1, 0]]}`.
Every point, turned by 360/order degrees, lands on another filed point.
File one point per step. The self-test uses the six vertices of a hexagon.

### Harmonic circles

On a square of side S, radii S/2, S/3, and S/4 are the ratio 6:4:3. File
three ratio claims (`half`, `third`, `quarter`) against S. This is a
whole-number set. It is not φ.

### Optical alignment

An alignment means the curve and the flat should look the same size.

```json
{
  "exact_grid": false,
  "alignments": [{"id": "sun", "curve": "sun", "flat": "cap"}],
  "optical": [{"id": "sun", "amount": 0.02, "reason": "looked at 24px"}]
}
```

`curve` and `flat` are ids, or `{"size": 102, "center": 50}`. The checker
requires the curve to be larger than the flat, the centers to share the
axis, and the note's amount to match `(curve - flat) / flat`. The reason
names the size you looked at.

`exact_grid: true` cannot carry an alignment. A curve that merely shares the
flat's measured size fails, because the eye reads the curve as smaller.
Amounts outside `overshoot_default_min` and `overshoot_default_max` still
pass when the note matches, and the checker prints a warning.

## Modules, clear space, booleans

Clear space is one named module: the cap height, or the symbol width. A φ
pad is a ratio claim on those two lengths, and it still has to fit the
smallest surface. A 16px favicon rarely has room for a φ pad. Use one module
there.

Expand strokes to fills before a boolean union, difference, or intersection.
Record the operation in the delivery note. The checker measures the resulting
outline through the claims above. It does not replay the boolean.

## Surfaces

Confirm these pages again when the icon ships. The limits below are the ones
read for this skill.

Android adaptive icon, from the current design guide: each layer is 108 dp
by 108 dp, the outer 18 dp is reserved for the mask and for motion, and the
logo stays inside the central 66 dp (at least 48 dp). Ship foreground,
background, and, when themed icons matter, a monochrome layer. Leave the mask
and the shadow out of the asset.
[Adaptive icons](https://developer.android.com/develop/ui/compose/system/icon_design_adaptive).

Apple: a full-bleed square, system mask, centered mass, current production
grid. The link is in the superellipse section.

When the deliverable includes a store listing icon, read that store's current
spec and export its size too.

Print, when the printer has not given a minimum: keep a positive feature at
or above 0.25 mm at the printed size. Replace that default with the printer's
number when you have it.

A website tab still gets a look at 16px, including when a generator emits
more files.
