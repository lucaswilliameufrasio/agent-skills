---
name: project-naming
description: >-
  Name a software project from the user's persistent name catalog: check used
  and reserved names, local and GitHub conflicts, and public registries, then
  rank up to five candidates. Update the catalog only after the user confirms.
---

# Project naming

Use this when the user asks to name a project, suggests a name, or asks whether a name is free.

The catalog is the only source of truth. Do not keep a second list in memory, a skill, or a new file. A suggested name is not reserved.

## Find the catalog

1. If `PROJECT_NAMES_CATALOG` is set, use that `catalog.json`.
2. Otherwise look for an existing catalog whose `source_of_truth` is `catalog.json` and whose entries have `slug`, `status`, and `public`.
3. If none exists, say so and stop. Do not invent a catalog.

Read the catalog's own maintenance notes before editing it.

## Workflow

1. Understand what the software does, who runs it, and whether it needs a CLI name, a package name, or a public brand.
2. Read the catalog. Prefer entries whose `recommended_for` matches the purpose.
3. Exclude `IN_USE`, `RESERVED`, `CONFLICT`, and `ARCHIVED`. Treat `UNVERIFIED` as not ready to recommend.
4. Check the user's local checkouts and GitHub repositories, including private and archived ones, for the slug and the display name.
5. Keep the candidates whose meaning and recommended use fit the project. Separate a sourced historical or dictionary meaning from a creative software association.
6. Check the relevant public registries for the slug: GitHub login, crates.io, npm, PyPI, and domains when a public brand is intended. Record trademarks as unchecked unless a real trademark search was done.
7. Rank at most five suggestions. Do not include a name that is used, reserved, or in conflict.
8. For each suggestion, explain the association, the sourced meaning, and any public conflict.
9. Recommend one primary choice and say why it fits better than the others.
10. After the user confirms the choice, or asks to create the project with that name, update that catalog entry: status, project, repository if it exists, and `last_checked`. Then run the catalog's validator and regenerate its Markdown views.

## Rules

- Do not invent an indigenous etymology. If the catalog marks a meaning `UNVERIFIED`, say that.
- Ecosystem availability and public availability are different. A free package name does not make a used project name available.
- Do not offer a reserved name for another project.
- If the catalog search command exists, use it. Otherwise filter `catalog.json` directly.
- Write the reply in the user's language. Keep catalog fields in the language the catalog already uses.
