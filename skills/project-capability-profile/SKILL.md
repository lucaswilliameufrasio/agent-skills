---
name: project-capability-profile
description: >-
  Build a persistent profile of a project's stack, constraints, and budget,
  then choose tools and skills for that project. Use when starting a repo or
  asked which tools fit it ("quais ferramentas esse projeto precisa"). Refresh
  from the diff.
---

# Project capability profile

Build one profile for the repository in front of you, then reuse it. A 3D
farming game and an HTTP API do not share tools or a visual system. The next
session starts from the profile and the changes since it was written.

Talk to the user in their language. Write the profile in the language the
repository already uses for its docs.

## Read the project

Inspect the repository before naming a stack: manifests, engine or framework
files, docs, assets, and the decision records already there. Record only what
those files support. Mark a guess as a guess.

Capture:

- what the product is, the stack, the platforms, and how far along it is
- constraints already written down, including budget, licences, and paid tools
- capabilities this project needs, and capabilities it does not

## Where it lives

Follow `document-decisions`. Update the repository's existing decision or
agent docs. Do not add a new directory convention when that place already
exists. When no decision doc exists, add one section in the documentation
location the repository already uses, and show the path first if that
location is ambiguous.

The profile is durable project fact. A transient plan stays with
`context-checkpoint`.

Record the date and the commit the profile was read from.

## Choose tools

Select the smallest set that fits this profile and this task. Give each
choice one reason tied to a file or a recorded constraint.

Prefer, in order:

1. An asset, command, or library already in the project.
2. A free asset or tool with a licence the project can use.
3. A procedural approach.
4. A generator the project can run locally.
5. A paid API or service, only after the user approves that spend.

Prefer a CLI, library, or script the project already runs over a new MCP.
Add an MCP when the task needs that capability and the earlier options cannot
provide it.

Before adding a dependency, use `dependency-risk-review` and
`dependency-freshness`. Before a build, buy, or adopt choice, use
`build-vs-buy`.

Do not install a skill, package, or MCP the user has not approved. When the
repository already has a file for MCP servers, name that file in the proposal
and say that the harness may need a new session before it loads. Do not invent
a path. Do not score a tool with a number. A recommendation is adopt, adopt
with a condition, or skip, with the reason.

## Route the work

This skill selects. The skill it names does the work.

- Look and screen behavior: the design skill in this catalog whose
  description matches the request, including `design-system-definition`,
  `reference-driven-design`, `user-experience-design`, and
  `interface-redesign`. Use `logo-construction` for a logo, wordmark, app
  icon, or favicon. Use `control-room-design` only when the user asks for
  that name.
- Native desktop evidence: `desktop-visual-qa`.
- Frame time or latency: `performance-optimization`.
- Proof the running product matches the request: `testing-standard`, plus
  `create-verification-skill` or `acceptance-traceability` when the evidence
  is a journey or a screenshot.
- UI motion: emilkowalski/skills. The install command stays in the catalog
  README.
- Remotion work: remotion-dev/skills, and only when this repository is a
  Remotion project.
- A Three.js browser game: majidmanzarpour/threejs-game-skills.

Leave out a tool whose only reason is that another project used it.

## Refresh

On a later session, read the profile first. Update it from the diff since the
recorded commit, and re-read an area only when that diff touches it or the
profile disagrees with the repository. Say what changed and what stayed.

## Evidence

A change is not finished because it compiles. Do not claim a screenshot, a
frame rate, or a playtest that was not run.

## Example

The sample is fictional and in English. Write the profile in the repository's
language.

Harbor Market is a 3D farming game. The repo has a Godot project file,
stylized low-poly models, and a note that paid generators are off. The
profile records Godot, desktop, stylized low-poly, and no paid services. For
a new crop it recommends the low-poly models already in the repo, then a free
asset with a compatible licence if those models have no crop. It skips a paid
text-to-3D service. It does not recommend a pixel-art tool.

Paper Trail is a 2D RPG. The repo has sprite sheets and a tile map, and no
3D scene. For a new character the profile recommends reusing those sprite
sheets. It does not recommend a 3D modeling MCP.

Ledger is an HTTP API. The repo has an OpenAPI file and no game assets. The
profile recommends the API and testing skills in this catalog. It does not
recommend art tools.

## Before handing it over

- Every recorded fact cites a file, or it is marked unknown.
- Each selected tool has a reason tied to this project.
- A paid service or an unknown install stays unapproved until the user agrees.
- The next session can start from the profile and the diff.
