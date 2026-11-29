---
name: explicit-code-style
description: >-
  Apply explicit code conventions: multiline braced conditionals, explicit
  loops, strict TypeScript absence values. Use when writing, reviewing, or
  refactoring application code.
---

# Explicit code style

Prefer code whose control flow, errors, types, and absence semantics are visible
at a glance. Apply these conventions without exposing implementation details or
changing contracts. Follow the current repository's `AGENTS.md` and tool-enforced
rules when they add stricter constraints; never use that as a reason to weaken
the API JSON rule below.

## Language

Write identifiers, comments, and configuration in English. Configuration is
code: keys, comments, and values that name behavior, in headers, environment
examples, YAML, INI, and the same kind of file.

A string the product shows to a person stays in the language that surface
already uses. Documentation is not code: the tool or the team sets that
language. Do not switch names or comments to the language of the chat, and do
not treat this rule as permission to translate the docs.

## Multiline control flow

Write `if`, `for`, and `while` statements with braces and a multiline body where
the language supports them. Avoid single-line control-flow bodies, even when
they are short. This keeps future edits safe and makes branches easy to scan.

```ts
if (!user) {
  return;
}
```

Avoid:

```ts
if (!user) return;
```

Apply the equivalent block form in languages with different syntax. Do not
rewrite a language construct into invalid or less safe syntax merely to imitate
the TypeScript example.

## Explicit iteration

Avoid callback-style `.forEach(...)` and iterator `.for_each(...)`. Prefer an
explicit `for`, `for...of`, or language-equivalent loop so that `break`,
`continue`, `return`, and error propagation have clear semantics.

```ts
for (const item of items) {
  process(item);
}
```

Use transformations such as `map`, `filter`, or `reduce` when they express a
value transformation clearly; this rule is about callback iteration, not a ban
on functional operations generally.

## Absence values in TypeScript and JavaScript

In TypeScript/JavaScript, represent an absent optional value with `undefined`
or an optional field rather than `null`. Convert database `NULL` at the
persistence boundary. Do not claim an external API or library omits `null` if
it does not; normalize the value at the adapter boundary.

```ts
let timeout: ReturnType<typeof setTimeout> | undefined;
type Profile = { nickname?: string };
```

Do not apply JavaScript's `undefined` rule literally to other languages. Use
their explicit optional-value type or idiom (for example, `Option<T>` in Rust).

## TypeScript safety conventions

When editing TypeScript, avoid `any`, type assertions (including non-null
assertions), and unused variables. Prefer explicit types, validated parsers,
type guards, and removing dead declarations. At external-data boundaries,
receive untrusted data as `unknown` and validate it before it crosses into
business logic.

Handle errors deliberately: do not swallow exceptions or leave empty catch
handlers. Add context, map to a safe domain error, or report through the
project's established mechanism. In async codebases that standardize on
`try`/`await`, use that convention rather than detached promise rejection
handlers.

## Review checklist

- Are conditionals and loop bodies braced and multiline?
- Is callback-style `forEach` used where an explicit loop would clarify control
  flow?
- In TypeScript, are `any`, unsafe assertions, unused variables, and swallowed
  errors avoided?
- Is external data validated before entering business logic?
- Are new identifiers, comments, and configuration written in English, leaving
  product copy and documentation in the language that surface already uses?
- Did the change preserve API and repository-specific contracts?
