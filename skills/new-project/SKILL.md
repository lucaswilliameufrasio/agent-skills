---
name: new-project
description: >-
  Start an app, service, site or game with its official CLI instead of writing
  the skeleton by hand. Use for "cria um projeto", "novo app", "scaffold", or
  adding a new app to a monorepo. Covers web, mobile, Go, Rust, Elixir, Laravel.
---

# New project

The official CLI writes the skeleton. You choose the stack, run the script,
prove it works, and only then add product code.

## 1. Settle the stack

Read the repository's rules and decisions first. Ask the user only for what is
still open: the stack, the name, and any value the script says is required.

"Laravel Rust" and "Laravel Go" are full-stack frameworks. They do not mean
Laravel in PHP with a separate Rust or Go API. If the request fits both
readings, ask.

## 2. Create it

Paths are relative to this skill's directory.

```sh
python3 scripts/new_project.py list
python3 scripts/new_project.py plan sveltekit ../my-app
python3 scripts/new_project.py create sveltekit ../my-app
python3 scripts/new_project.py verify ../my-app
```

- `plan` prints the command, the tools and the documentation link. Show it to
  the user when the options are a real choice, such as database or adapter.
- Options after `--` **replace** the defaults, so repeat the ones to keep:
  `create flutter ../my_app -- --org br.com.example --platforms=android,ios`.
  Check them against the CLI's current `--help`, not memory.
- The script runs the current CLI through mise when it is installed. A tool
  missing from `PATH` is not a reason to write files by hand.
- Generators execute third-party code. Run them only for the stack requested.

If `create` fails, show the error and stop. Do not write an equivalent
skeleton, switch stacks, or delete an existing directory to make it pass.

## 3. Read what was generated

- Read any agent configuration the script reports (`AGENTS.md`, `.claude` and
  similar). Keep what applies; remove what conflicts with the user's rules.
- Report what `verify` lists as not checked.
- `.scaffold` records the stack and command. Commit it with the project.

## 4. Add only what the product needs

1. For plain Go or Rust, follow [the base for those](references/go-and-rust.md);
   their CLIs create little more than a manifest.
2. Look for a shared library before writing logging, configuration, HTTP errors
   or an API client. Do not copy these from another project.
3. Keep secrets out of the repository and commit an `.env.example`.
4. Do not add a visual kit, palette or placeholder design. Use
   `design-system-definition` when the user wants the interface.
5. Set up checks with `local-fast-gates` and tests with `testing-standard`.

Commit the untouched skeleton separately from product code, following the
repository's Git rules, so the CLI's output stays reviewable.

## A stack that is not listed

Find its official CLI in the framework's documentation and run that. To make it
permanent, add an entry to `scripts/stacks.json`, then run `create` and `verify`
once for real.

## Enforce it

Instructions get skipped. [The guard](references/guard.md) blocks a
hand-written `package.json`, `pubspec.yaml`, `go.mod`, `Cargo.toml`,
`composer.json` or `mix.exs` that would start a project. It changes the user's
global agent configuration, so install it only when asked.
