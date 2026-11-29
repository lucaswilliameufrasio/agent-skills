---
name: ai-jail
description: >-
  Run a coding agent under ai-jail when the user asks for a jailed session.
  Dry-run before saving policy, keep extra grants closed until accepted, and
  treat the jail as an accident guard for a trusted agent.
---

# Run a coding agent under ai-jail

ai-jail wraps one new process tree. It limits accidental damage from a
trusted coding agent. A disposable VM remains the boundary for hostile or
untrusted code. This skill operates the `ai-jail` CLI. Use
`isolated-worker-execution` when designing a worker, runner, or plugin host.
Use `secrets-safety` for any credential the jail can see.

## Decide whether this launch belongs in the jail

Use ai-jail when the user asks to jail, sandbox, or confine a coding-agent
CLI, or names `ai-jail` for that launch.

Leave ordinary builds, tests, and git commands unwrapped. A session that is
already running stays outside the jail until a new command starts under
`ai-jail`. A command sent to another machine runs as that remote account.
That remote work is jailed only when the remote command itself is `ai-jail`.

If `ai-jail` is not on `PATH`, say it is missing and stop. Tap, trust, or
install a package only when the user asks for that install in this turn.

## Inspect the launch before saving policy

Run from the project directory the agent should be allowed to write:

```sh
ai-jail --dry-run -- <harness> [args]
```

`--dry-run` prints the effective confinement and does not save a grant. An
interactive first run can save a project policy. Read that screen with the
user before accepting it. Without a terminal for that review, keep the
non-interactive restricted launch, which saves nothing. Do not add flags
that open the network, a forge token, SSH, or a container socket in order
to skip the review. Do not pass secret values on the command line.

Report which capabilities are closed and which would be open. Keep
credential values and the full generated profile out of public issues,
commits, and chat logs.

## Keep widening grants explicit

These stay closed until the user explicitly accepts them for this launch or
saved policy:

- unrestricted network;
- a host GitHub or forge token with authority beyond one repository;
- SSH keys or an SSH agent, including a selected-key agent that also needs
  unrestricted network;
- a container daemon socket;
- the full parent environment;
- cloud, Kubernetes, or registry credential directories;
- sharing the host home instead of a private home.

The first-run developer preset can preselect the harness login and a full
host GitHub token. Leave that GitHub row closed unless the user accepts it.
When the user wants forge access, prefer the tool's repository-scoped forge
setup over mounting the host token. `--no-agent-state` keeps the harness
logged out. Mounting harness state read-write lets every process in that
launch use those credentials. `--lockdown` is the strict posture and
disables that grant.

A known harness can receive filtered access to its own API host when that
posture is selected. Filtered access is not unrestricted network.

## Respect the platform boundary

On Linux, ai-jail needs the distribution's root-owned `bubblewrap`. A copy
under the user home does not qualify. If user namespaces are blocked, report
that and stop. Leave AppArmor, sysctl, and other kernel policy unchanged
unless the user approves that change separately.

On macOS, the backend is the deprecated sandbox-exec interface. Treat the
result as legacy containment. GPU and display access stay available on the
host. Linux can persist jail-owned dependency caches. macOS cannot express
that mapping. Say which backend is in use when you report the launch.

Every approved capability is usable by every process inside that launch. A
successful dry run, a private home, or a filtered API host does not contain
malware.

## Report the launch

State the harness, project directory, platform backend, whether policy was
saved, and each granted capability. Name anything left closed. If the
binary, user namespaces, or a required grant is missing, say the session
was not started and what the user would have to approve next.
