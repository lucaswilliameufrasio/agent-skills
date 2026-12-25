---
name: project-readme
description: >-
  Write or restructure a project's README so a newcomer sees what it is, real
  screenshots, what it is for, what it solves and why the name, before setup.
  Use for "cria o README", "ajusta o README" or "apresentação do projeto".
---

# Project README

The first screen is for someone who has never heard of the project. They decide
there whether it is for them. Installation, commands and architecture serve the
people who stay, so they come after.

A company or third-party repository keeps its own README standard. Use this one
there only when the user asks for it.

## Gather before writing

1. Read the current README, the docs and the entry points. Note who uses the
   project and what they do with it.
2. Run it. The opening shows the real product, and running it also tells you
   which claims are true today.
3. Look for the origin of the name: the user's name catalog, the docs, the
   commit history. When it is not recorded, ask. A plausible story you made up
   becomes the official one once it is published.

If it cannot run here, use an existing real capture that still matches the
current screen. Otherwise leave the capture out and tell the user what is
missing.

## The opening, in this order

1. **What it is.** One or two sentences with the kind of thing it is, who it is
   for and what it does. No stack, no jargon the reader would have to look up.
2. **The real product.** Something the reader can see in use:
   - app or site: one to three screenshots of the main journey;
   - CLI: a command and the output it actually printed;
   - API or library: a short call and the result it returned.
3. **What it is for.** Three to five concrete situations, each starting with
   what the person wants to do.
4. **What it solves.** The problem as the reader lives it, then how the project
   handles it. A comparison with the usual way helps more than adjectives.
5. **Why this name.** The meaning and its link to the project, in one short
   paragraph. Give the meaning, not where you looked it up.

Then the current state if it is not finished, a quick start, the remaining
usage, limits, architecture and development. Drop sections that would be empty.

Write in the README's current language, or the user's for a new one, and give
the headings in that language: "O que é", "Para que serve", "O que resolve",
"Por que esse nome".

## Captures

- Capture the running product with made-up data. Mockups, prototypes and
  generated images do not stand in for it.
- Before committing, look at each image for names, e-mails, tokens, private
  addresses and notifications. A public repository keeps them in its history.
- Write alt text that says what the screen shows, so the README works without
  the image. Add a caption when the platform or version matters.
- Store images in the repository with relative paths. Set a width on phone
  screenshots so they do not fill the page.
- Retake them when the screen changes.

## Say only what was checked

Separate what works, what was not tested and what is not published. A small
table by platform is enough when the answer varies. Take numbers and versions
from a run or a file, not from memory. Keep an existing measurement with its
date and conditions unless a new run contradicts it.

Prefer "opens projects from your computer on your phone" to "a powerful and
seamless solution". The first can be checked.

## Adjusting an existing README

Keep the technical content. Move it below the opening, correct what is wrong
and list for the user anything you removed. Commands, warnings and compatibility
notes are often the only record of something learned the hard way.

Merge sections that would now say the same thing twice. When a heading changes,
fix the links that point to it, including those in other files.

## Example

```markdown
# Lantern

Lantern is a terminal tool that shows which of your local projects have work
you have not saved to the server yet.

$ lantern
shop-api      3 changed files    last commit 2 days ago
notes         clean              last commit 5 months ago

## What it is for

- Finding what you left half done before switching computers.
- Spotting projects you stopped touching.

## What it solves

Checking each folder by hand takes a command per project, and the forgotten one
is the one you do not check. Lantern reads them all and lists the unsaved first.

## Why "Lantern"

It lights up the corners of your projects folder that you no longer look at.
```

## Before handing it over

- Read only the first screen. Could someone outside the project say what it is
  and whether they need it?
- Run the quick start as written, or say it was not run.
- Check that every image, link and anchor resolves.
- Confirm the capture matches the current product.

Report what changed, what was removed and what is still unknown, such as the
origin of the name. For the step-by-step setup itself, use `followable-guides`.
