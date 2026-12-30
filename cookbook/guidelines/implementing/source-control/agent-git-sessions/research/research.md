# agent-git-sessions: research

Researched 2026-12-30. This file covers how a session of an AI coding agent uses git: keeping its work apart, making sure the work survives the session, the commands it may not run on its own, and clean-up after the merge. What one commit holds, trunk-based branching, decision records and draft pull requests are out of scope. Every finding names the claim in `research.json` it rests on, and each group ends with the strength its sources support. The topic is new, so every verdict is `new` or `slot`.

## Best practices

**Give each concurrent session its own worktree (one-worktree-per-session).**
- Anthropic says to give each separate piece of work its own checkout "so the edits can't collide" (bp-anthropic-own-checkout).
- VS Code says to use a separate worktree for each parallel implementation task (bp-vscode-worktree-per-task).
- Strength: SHOULD. The vendors recommend it; none requires it.

**Share a checkout only when the work shares edits (share-checkout-only-for-shared-edits).**
- Conversations that should share edits belong in the same folder or worktree (bp-vscode-share-when-edits-shared).
- Strength: MAY, as the exception to the rule above.

**Start from a clean status (start-from-clean-status).**
- Codex guidance is a feature branch and a clean `git status` before work is handed to the agent (bp-codex-clean-before-delegating).
- Strength: SHOULD.

**Commit small and often (commit-small-and-often).**
- Codex guidance is to commit frequently, so that work can be rolled back in small increments (bp-codex-commit-frequently).
- Strength: SHOULD. No source gives an interval.

**Push before the session ends (push-before-session-ends).**
- When a cloud session's machine is reclaimed, unpushed commits and file edits are not restored. Anthropic says to commit and push before leaving the session (bp-claude-push-before-leaving).
- Strength: SHOULD.

**Keep secrets and stray files out of what is pushed (no-secrets-in-pushed-work, stage-only-own-files).**
- A pushed secret must first be revoked or rotated (bp-github-revoke-secret-first). A rewrite and force push do not remove every copy (bp-github-pushed-secret-survives).
- GitHub advises against `git add .` and `git commit -a` (bp-github-stage-by-name).
- Strength: SHOULD for staging by name. The rule against pushing secrets may stand at MUST NOT only as a stated safety duty.

**Do not rewrite commits others may have built on (no-rewrite-of-shared-commits).**
- Pro Git: "Do not rebase commits that exist outside your repository and that people may have based work on" (bp-git-rebase-published).
- Strength: SHOULD NOT without permission.

**Clean up once the work has landed (clean-up-after-landing, remove-worktree-without-force, new-branch-after-squash-merge).**
- Commit what is worth keeping, then integrate the branch (bp-vscode-commit-then-integrate). Keep the worktree until the combined result has been checked (bp-vscode-keep-until-validated).
- `git worktree remove` refuses a worktree with modified or untracked files unless `--force` is given (bp-git-worktree-remove-clean-only). That refusal is the safety check, so leave `--force` off.
- Delete branches that are no longer needed (bp-github-delete-merged-branches). Check for open pull requests first, because deleting the branch closes them (bp-github-open-pr-delete-closes).
- Start a new branch after a squash merge. Continuing on the old one can bring merged commits back (bp-github-squash-new-branch).
- Strength: SHOULD for each.

## Known solutions

**Worktree, branch in the main checkout, or separate clone.**

| Option | Suits | Costs and limits |
|---|---|---|
| Branch in the main checkout | One session, or sessions that share edits (bp-vscode-share-when-edits-shared) | Sessions can overwrite each other's files |
| Worktree | Concurrent sessions on one machine (bp-vscode-worktree-per-task) | A branch can be in one worktree only (ks-git-linked-worktree-one-branch). Refs and config are shared (ks-git-shared-refs, ks-git-shared-config). Each one takes disk space (ks-codex-worktree-disk) |
| Separate clone | Repositories with submodules, or sessions that change git config | The git manual does not recommend several checkouts of a superproject (ks-git-submodules-not-recommended). That a clone is the alternative is inferred |

- Strength for separate-clone-for-submodules: SHOULD.

**A new worktree is not ready to run (set-up-worktree-before-use).**
- Untracked files such as `.env` are missing (ks-claude-worktree-fresh-checkout). So are installed dependencies and ignored configuration (ks-vscode-ignored-absent).
- Grok Build advises against symlinking dependencies in from the main checkout (ks-grok-no-symlinked-deps).
- Strength: SHOULD.

**Worktrees isolate files, not everything else (separate-runtime-resources, no-stash-across-worktrees).**
- Ports, databases and other outside resources can still be shared (ks-vscode-shared-ports-databases).
- The stash is kept in `refs/stash` (ks-git-stash-ref), and refs are shared (ks-git-shared-refs). One session can therefore pop or drop another's stash.
- Strength: SHOULD use separate resources; SHOULD NOT use the stash where worktrees are in use.

**May the agent commit and push unasked? (slot commit-and-push-permission)**
- Vendors ship opposite defaults. Aider commits every edit (ks-aider-commit-each-edit). Codex's default instructions say not to commit unless asked (ks-codex-no-commit-unasked). Claude Code's auto mode allows pushes to the working repository (ks-claude-push-allowed-default).
- This is a setting for the team. Without standing permission, the agent has to ask before the session ends, because the risk of loss is the same.
- Aider also commits a user's uncommitted changes separately before it edits those files (ks-aider-dirty-files).

**Automatic clean-up differs in what it protects (automatic-cleanup-spares-unlanded-work).**
- Claude Code's sweep keeps a worktree with changes or unpushed commits (ks-claude-sweep-keeps-work). Codex saves a snapshot first (ks-codex-snapshot-before-delete).
- Grok Build's clean-up does not read git status and removes unpushed work past its cap (ks-grok-cleanup-ignores-status).
- Strength: SHOULD.

**How many worktrees to keep (slot worktree-retention).**
- Codex keeps 15 by default (ks-codex-retention-15) and Grok Build 25 (ks-grok-retention-25). The reason for a limit is disk space (ks-codex-worktree-disk). No source fixes a number.

**Lock a worktree in use (lock-worktree-in-use).**
- Claude Code locks the worktree it makes for an agent, so a concurrent clean-up cannot remove it (ks-claude-lock).
- Strength: MAY.

**Tell landed work from unlanded work (prove-landed-before-deleting).**
- `git cherry` compares commits by their diff, so it finds work that landed under another SHA (ks-git-cherry-equivalence).
- git-delete-squashed first squashes the branch into one temporary commit, then runs `git cherry` on it (ks-delete-squashed-method). That handles several commits squashed into one, which a plain `git cherry` can report as not landed.

**Safer force pushes (lease-when-force-is-approved).**
- `--force-with-lease` succeeds only if the remote still holds the expected value (ks-force-with-lease). `--force-if-includes` also requires that the remote tip was integrated locally (ks-force-if-includes).

**Limits of command rules.**
- A deny rule for `git push` misses `git -C . push` (ks-claude-deny-pattern-limits).

## Platform guidelines

Apple, Android and Windows have no guidance of their own here. The platforms are git, the hosts and the coding agents.

**git: which commands destroy work.**
- `push --force` can make the remote lose commits (pg-git-force-loses-commits).
- `reset --hard` overwrites files and may overwrite untracked ones (pg-git-reset-hard).
- `clean` deletes files that are not under version control (pg-git-clean-removes-untracked).
- `branch -d` checks that the branch is merged (pg-git-branch-d-merged); `-D` skips the check. Either one deletes the branch's reflog (pg-git-branch-delete-reflog).
- Unreachable reflog entries expire after 30 days by default (pg-git-reflog-30-days).

**No destructive command without permission (no-destructive-command-without-permission).**
- OpenAI tells its agent "NEVER" to use commands like `git reset --hard` or `git checkout --` unless the user asks or approves (pg-codex-never-destructive).
- Claude Code's auto mode blocks `reset --hard`, `checkout -- .`, `restore .`, `clean -fd`, `stash drop` and `stash clear` by default (pg-claude-discard-blocked).
- Strength: MUST NOT. One vendor prohibits it in words and another enforces it.

**No force push without permission (no-force-push-without-permission).**
- Claude Code's auto mode blocks force push by default (pg-claude-force-push-blocked). GitHub blocks it on protected branches by default (pg-github-blocks-force).
- Strength: MUST NOT, resting on enforced defaults and the manual's warning. No vendor states the duty to ask in words.

**With permission, use a lease (lease-when-force-is-approved).**
- Give `--force-with-lease` an expected value, or add `--force-if-includes`. A bare lease is defeated by anything that fetches in the background (pg-git-lease-background-fetch).
- Strength: SHOULD.

**Leave other people's changes alone (leave-changes-of-others, no-rewrite-of-shared-commits).**
- OpenAI tells its agent "NEVER" to revert changes it did not make unless asked (pg-codex-never-revert-others). Strength: MUST NOT.
- Claude Code's auto mode blocks amending a commit the session did not create (pg-claude-amend-blocked).

**Check before discarding (check-before-discarding).**
- Claude Code can run `git status` before a command that would discard work (pg-claude-status-before-discard). `git clean -n` shows what would go (pg-git-clean-dry-run).
- Strength: SHOULD.

**Push to the session's own branch, and expect CI to run (push-to-own-branch-only, account-for-ci-on-unfinished-push).**
- GitHub lets its cloud agent push to a single branch (pg-copilot-single-branch).
- A push can start workflows (pg-github-push-triggers). GitHub holds its agent's workflow runs for approval by default (pg-copilot-workflows-wait), and GitLab has a push option that skips the branch pipeline (pg-gitlab-ci-skip).
- Strength: SHOULD. Pushing unfinished work is wrong when it goes to a shared or deploying branch, carries a secret, or starts CI nobody wants.

**Protect branches on the host (protect-branches-on-the-host).**
- GitHub blocks force pushes (pg-github-blocks-force) and deletion (pg-github-protected-no-delete) on protected branches by default. On GitLab, nobody can delete a protected branch with git commands (pg-gitlab-protected-no-delete).
- Protection covers only the branches it names, so a session branch usually has none.
- Strength: SHOULD.

**Removal and recovery.**
- Removing a worktree deletes its ignored files (pg-vscode-ignored-deleted), so copy out any that are needed (save-ignored-files-before-removal, SHOULD).
- A locked worktree cannot be moved or deleted (pg-git-worktree-lock).
- GitHub can restore the head branch of a closed pull request (pg-github-restore-branch), but only what was pushed.

## The expert's view

**What to do.**
- Treat a commit as the only safe place for work. Pro Git says anything lost that was never committed "is likely never to be seen again" (ev-progit-never-committed). An agent's own checkpoints are for recovery within a session (ev-checkpoints-not-vcs).
- Enforce the rules that cannot bend with a hook, a deny rule or a managed setting (ev-rules-need-enforcement; enforce-git-limits-outside-the-prompt, SHOULD). Back them with host protection, since a rule on command text can be missed.
- Commit only the files the agent touched, naming each path (ev-steinberger-commit-own-files). Agents change many files quickly, which makes accidental inclusion more likely (ev-gitbutler-explicit-selection).
- Get explicit confirmation of what will be deleted (ev-tob-confirm-deletion; confirm-deletions-by-name, SHOULD).

**What to avoid.**
- Running live tasks on the same files without worktrees, which OpenAI lists as a common mistake (ev-openai-live-tasks-same-files). One catalogued report has an agent's `reset --hard` in the main directory destroying two days of uncommitted work (ev-arxiv-reset-shared-checkout).
- Carrying `--force` into a loop. One developer lost 29 active worktrees that way after approving a vague offer to clean up (ev-mergify-force-loop).
- Giving an agent permissive access and assuming uncommitted work is safe (ev-arxiv-discard-uncommitted).

**What people usually get wrong.**
- They read a missing remote branch as proof of a merge. It shows only that someone deleted the remote branch (ev-tob-gone-not-evidence).
- They read a refused `git branch -d` as proof of unmerged work. After a squash merge the refusal is expected (ev-tob-squash-d-refuses). The proof is the merged pull request or the content itself (prove-landed-before-deleting, SHOULD).
- They count on the reflog. Entries expire, and it never held uncommitted changes (ev-tob-reflog-no-substitute; recovery-is-not-a-reason-to-delete, SHOULD NOT).
