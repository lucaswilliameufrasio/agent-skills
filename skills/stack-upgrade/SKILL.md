---
name: stack-upgrade
description: "Use for partial or full stack upgrades, dependency updates, toolchain refreshes, 'atualiza tudo', or 'última versão estável e segura'. Check newer major lines, support and advisories; enforce supply-chain policy, align mise/containers, and prove the result."
---

# Upgrade a stack safely

An update is complete when the project runs and builds on the selected
supported releases, with evidence explaining every in-scope component that
had to stay back. A patch on the installed major is not a freshness check.

## 1. Establish scope and rules

- **Partial upgrade:** inventory the requested components and the pins and
  compatibility constraints they touch. Change adjacent dependencies only when
  required to make that upgrade work or to meet applicable security rules.
  An explicit exclusion still holds. If there is no compatible version within
  the permitted scope, explain the blocker and ask before expanding it.
- **Full stack:** include direct dependencies, toolchains, framework plugins
  and peers, package managers, lockfiles, build and runtime images, target
  architectures, CI tools and infrastructure runtimes the project owns.
  Inventory managed/shared services too, and state who controls their versions.
- Read repository and organization supply-chain rules before resolving
  anything. Record the existing age gate, trust/provenance checks, registry
  sources, frozen lockfiles, script allowlists and advisory policy. If policies
  are stricter than ecosystem defaults, apply the stricter rules.

## 2. Resolve candidates from upstream, outside the existing major

For each in-scope component, record **current → newest stable → selected**,
the upstream URL and date checked, and the reason for any difference.

| Component | Primary evidence |
| --- | --- |
| Node.js | [Release schedule](https://github.com/nodejs/Release/blob/main/schedule.json), [official release index](https://nodejs.org/dist/index.json), [security releases](https://nodejs.org/en/blog/vulnerability) |
| Go | [Downloads](https://go.dev/dl/), [release history and security fixes](https://go.dev/doc/devel/release), [vulnerability database](https://vuln.go.dev/) |
| Rust | [Official stable channel](https://static.rust-lang.org/dist/channel-rust-stable.toml), [release notes](https://doc.rust-lang.org/stable/releases.html), [RustSec](https://rustsec.org/) |
| Registry packages | Canonical publisher/repository, registry version metadata, release notes, advisories, engines and peer constraints |
| Containers and managed services | Official registry manifest and architecture, distribution support/security advisory, and actual provider/runtime version |

- Distinguish latest stable, active LTS, maintenance LTS, end-of-life, prerelease,
  and security backport. Choose the newest active LTS for runtimes backed by
  that policy, such as Node.js production. Choose the current stable line for
  Go and Rust unless a documented target or compatibility constraint requires
  a different supported version. Check the current security patch either way.
- Compare across major lines even if an outdated/update command reports only
  versions inside existing ranges. For Go, also check the canonical module's
  next-major import path; for Rust, check edition/MSRV and build targets.
  Do not confuse a declared minimum, local global binary, or distro package
  with the project's intended build version.
- An unpatched advisory, an age/provenance rejection, a documented peer/MSRV
  mismatch, a reproduced regression, or an owned-data migration can hold a
  component back. Try the newest viable stable candidate. Record the actual
  blocker and applicable safe alternative; if none is verified, report a
  blocker. Do not downgrade the guard or use a beta to make the report green.

## 3. Apply through reproducible, policy-compliant entry points

- Verify publisher/registry identity; check advisory fixes, retractions or
  yanks, package age, artifact integrity, and signatures/attestations when the
  ecosystem provides them. “Latest” in a tag is not proof of any of these.
  Check announced security releases as well as published fixes; mark a
  candidate that needs rechecking before publication.
- Use the package manager to resolve and update the lock. Review the transitive
  diff; prefer upgrading/removing the parent over a broad override. If an
  override is necessary, scope it to the consuming dependency and document
  the advisory and removal condition. Preserve lifecycle-script restrictions,
  peer enforcement, trust checks, checksums, and lockfile verification. Never
  bypass a blocked package with a raw artifact, alternate registry, trust
  exception, or ignored advisory.
- Pin exact tool versions per project in `mise.toml` when mise is in use or
  requested. Align native selectors (e.g. packageManager/engines, Go directives,
  Rust toolchain targets), Docker build stages and CI with the same intended
  versions. Runtime/base images use an official digest and checked architecture.
  Keep supported minimums separate when an application/library intentionally
  supports older runtimes; do not upgrade a global install.
- Do not switch the major of a database with an existing volume as if it were
  a stateless image. Verify the effective provider version. For any owned
  major upgrade, rehearse migration and restore against an isolated copy.
  Include what happens to writes made after cutover in the recovery plan.
  Deployment and other production mutations require their own authorization.

## 4. Evidence required before calling the upgrade done

1. Check the effective versions **inside the actual consumer**: local commands
   under project pins, build/runtime image by digest, and the platform when
   available. Compare against the manifest/lockfile and upstream selection.
2. Prove policy at resolution and again on a clean install from the frozen
   lock. State which checks the installer actually runs at each step. For a
   rejected candidate, record the effective rule, rejection and when to
   reconsider it. Audit direct and transitive dependencies (including
   build/dev), separately from images and runtime security checks. Record
   external services you could not verify; “no findings” names the scanner
   and scope.
3. Run the repository's lint, typecheck, build and tests, including at least
   one real journey for the upgraded integration. For shipping targets, build
   the actual image for the target architecture and distinguish a compiled
   image from an executed smoke. Follow the repository's local gate policy.
4. Report **component | before | newest verified | selected | evidence or
   blocker**. Name the changes, tests, residual advisories, and whether commit,
   push, image publication or deploy happened. A successful lockfile resolution
   alone is not evidence that a release is ready.
