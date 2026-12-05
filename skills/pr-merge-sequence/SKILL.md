---
name: pr-merge-sequence
description: >-
  Merge one or more GitHub PRs in order with a normal merge, rebasing and
  revalidating each branch first. Use when asked to merge PRs, sequence merges,
  or rebase PR branches.
---

# PR merge sequence

Use this workflow when several open pull requests must be merged without letting later PRs drift behind the base branch.

## Before changing branches

1. Confirm the repository, current branch, and `git status`. Preserve any unrelated local work; do not reset or discard it.
2. List the requested PRs and inspect their base/head branches, draft state, mergeability, latest commit, checks, reviews, inline threads, and unresolved findings.
3. Read applicable repository instructions and the user's merge/rebase preferences. Before rebasing, follow `git-delivery`'s base-refresh procedure: safely update the local base with `git pull --rebase`, verify it against its upstream, and stop if it cannot be updated safely. Fetching alone is not the same as updating the local base.
4. Do not mark a draft ready or merge any PR until the user has authorized that state change.

## Rebase and merge loop

1. Before every feature/bugfix PR merge, refresh and verify the local base using the procedure above, then run `git rebase <updated-local-base>` on the feature branch, even if it appears already current; Git may report that no changes are needed. Rewriting published history requires authorization; if the head changed, push only when authorized, using `--force-with-lease` with the expected remote SHA, never plain `--force`. If a rebase conflicts or would overwrite unexpected work, stop and reconcile rather than dropping commits. Run the complete applicable gate on the resulting head; an old SHA's checks do not validate a changed head.
2. For the next PR in the user-specified order, verify its remote head matches the rebased commit, all required checks are green, and no unresolved valid review finding remains. Inspect new comments after each push/rebase; reply and resolve findings according to the user's established workflow. Do not dismiss a security finding merely to get a green review.
3. Merge with a normal merge commit (for GitHub CLI, `gh pr merge <number> --merge`). Never use squash or rebase merge when the user requires normal merge commits.
4. After each merge, update the local base with the same safe pull procedure and repeat the rebase/validation loop for the next requested feature/bugfix. Do not validate all branches against an old base and then merge the batch without refreshing it. Check for another base update before merging; if it moved, repeat the local-base pull, rebase, and validation before merging.
5. Repeat until the requested sequence is complete. Do not merge unrelated PRs just because they are open or green.

## Release branches are not feature branches

Discover the release workflow before applying the rebase loop. In a Gitflow
project that promotes `develop` through a release branch, do not rebase the
release onto `main` merely to satisfy a feature-branch freshness rule. Prepare
the release from the updated development branch under the project's policy.

If that policy requires reconciling direct commits on `main` by rebasing
`develop` onto `main`, do so before creating the release, not by patching only
the release. Inspect divergence, exclusive release fixes, other worktrees and
collaborators first. Rewriting a shared development branch requires explicit
authorization, fresh validation, and a safe lease; do not recreate branches,
discard commits, or bypass protection automatically. This is a conditional
workflow, not a universal requirement for projects that use different release
or back-merge policies.

## Clean up after each merge

Once a PR is confirmed merged, remove what it leaves behind, using plain Git so
the cleanup does not depend on the hosting API, its rate limit, or the
repository's auto-delete setting:

```sh
git fetch --prune <remote>                               # fresh base, drop stale refs
git merge-base --is-ancestor <head-sha> <remote>/<base>  # merged? stop if not
git worktree remove <worktree-path>                      # if the branch had one
git branch -d <branch>                                   # see below before any -D
git ls-remote --heads <remote> <branch>                  # still there, at which SHA?
git push --force-with-lease=<branch>:<head-sha> <remote> --delete <branch>
git fetch --prune <remote>                               # drop the deleted ref
```

`<head-sha>` is the PR head that was merged. Delete the remote branch only if it
still exists and `git ls-remote` shows exactly that SHA; the lease makes the push
fail if someone pushed to it after the merge, and that is a blocker to report,
not something to retry with a plain delete. `git branch -d` compares with the
branch's upstream or the current `HEAD`, so it can refuse a merged branch when
run from another checkout; use `-D` only when the local branch tip is exactly
`<head-sha>` and the ancestry check above passed, otherwise keep it and report.

Use the repository's real remote name, which is not always `origin`. Remove
only the merged PR's own head branch and the worktree created for it: never the
base, a release or protected branch, a branch checked out in another worktree,
or a branch belonging to someone else. Check `git worktree list` and the
worktree's `git status` first; a worktree with uncommitted or unpushed work is
a blocker to report, not something to force-remove. If a check fails or the
merge cannot be verified, keep the branch and report why. A head branch from a
fork lives on the fork's remote; delete it there only when that remote is the
user's own. Afterwards, `git worktree list`, `git branch --list <branch>`, and
`git ls-remote --heads <remote> <branch>` should all show the branch gone.

## Stop conditions

For explicitly confirmed billing-blocked Actions, use
`actions-billing-local-validation` to complete equivalent local checks under
the repository's approved substitution policy. Do not retry billing failures
in a loop or bypass protection; real failures still block.

Pause before merging if a required check fails or is still running, a new actionable finding is unresolved, the PR is not mergeable, the head changed unexpectedly, or the rebase has conflicts. Report the concrete blocker and next safe action. A false positive should be explained with evidence and resolved; a valid finding should be fixed, tested, pushed, and re-reviewed.

## Finish

Verify each requested PR's merged state and merge commit, confirm all surviving branches include the latest base, confirm every merged branch and its worktree are gone locally and on the remote, and report the final heads/checks. If the work included merges, preserve the sequence in the project progress record when the user requested that record be maintained.
