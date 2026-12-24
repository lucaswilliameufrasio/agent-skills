# Manifest guard

`hooks/guard_manifest.py` reads a tool call before it runs and blocks it when it
would create the first manifest of a project by hand.

It allows edits to an existing manifest, commands such as `go mod init`, new
members of a workspace that has the same manifest above them, fixture
directories, and the system temporary directory.

It is an accident guard. It does not see files copied with `cp` or written from
inside another program. An unreadable event is allowed, so a broken guard does
not stop other work.

## Claude Code

Add to `hooks.PreToolUse` in `~/.claude/settings.json`, keeping existing entries:

```json
{
  "matcher": "Write|Bash",
  "hooks": [
    {
      "type": "command",
      "command": "python3 -I \"$HOME/.agents/skills/new-project/hooks/guard_manifest.py\""
    }
  ]
}
```

## OpenCode

Copy `hooks/opencode-plugin.ts` to `~/.config/opencode/plugins/new-project-guard.ts`.
Set `NEW_PROJECT_GUARD_SCRIPT` if the skill is installed somewhere else.

## Check it

In an empty Git repository outside the temporary directory, ask the agent to
write a `package.json`. The call must fail with a message that starts with
`Blocked:`.

To turn it off, set `NEW_PROJECT_GUARD=off` in the harness environment.
