# Design system record (template)

Adapt headings and language to the repository. Keep it short enough that an
agent reads it fully before every interface task. Give user-supplied references
a short label unless the user asks to cite or preserve the original.

```markdown
# Design system

Source of truth for interface work. Record what the decision helps users do
and what evidence supports it; record its implementation in tokens below.

## Reference board
Brand relation: existing brand the user named, or new product. A new product lists external references and the two directions compared. Tokens do not come from another product's palette.

| Ref | Source label or approved link | Role and user benefit | What to adapt or leave out | Consulted |
| --- | --- | --- | --- | --- |
| A | <label or approved source> | <transferable trait and what it improves> | <trade-off or evidence gap> | YYYY-MM-DD |

Conflicts resolved: <trait> — followed <ref> because <role/decision>.
If the direction was open: <candidate captures, shared data, task, observed
trade-off, chosen direction>.

## Identity layer
Moves that come from the product, not from a reference.
| Move | Source in the product | Job | Where it may appear |
| --- | --- | --- | --- |
| <e.g. ink underline on current place> | <name / domain / voice> | <marks current place> | <nav, tabs; max one per region> |

## Tokens
Implemented in: <path to CSS variables / theme config>

| Token | Value | From | Notes |
| --- | --- | --- | --- |
| color.bg | | A | |
| color.identity | | identity | |
| color.text | | A | contrast vs bg: x:1 |
| space.unit | | B | |
| radius.control | | B | |
| font.body | | B | size/line-height/weight |

## Components
### <Component>
- Anatomy:
- Variants and sizes:
- States: default, hover, focus, pressed, disabled, loading, error, empty

### <Screen> state matrix
- Shown by the reference: <states>
- Designed from the traits: first use, no results, one, many, overflow, long/missing content, loading, refresh, error, no permission, completion (each: verified with evidence / not applicable (why) / pending)
- From: <ref>

## Rules
MUST
1. <signature move, where it applies and how a reviewer can check it>

MUST NOT
1. <observed failure pattern and the context in which it causes harm>

## Surfaces
| Surface | Carries over | Adapts |
| --- | --- | --- |
| web app | | |
| back office | | |
| mobile | | |

## Accessibility deviations from references
- <what changed, why, by how much>

## Review checklist
- [ ] Every color, size, radius, and shadow comes from a token.
- [ ] Signature and identity moves are present, each doing its job.
- [ ] No MUST NOT pattern appears.
- [ ] Compared the intended traits side by side at a comparable viewport; recorded deliberate deviations.
- [ ] Contrast, focus, labels, targets, and reduced motion checked.
- [ ] The first read supports the task and state; craft, interaction, and accessibility evidence are separate.

## Change log
- YYYY-MM-DD: <change and reason>
```
