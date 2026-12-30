
### Keeping sessions apart

- **one-worktree-per-session**: Each agent session that edits files while another session works in the same repository SHOULD work in its own worktree, except where `share-checkout-only-for-shared-edits` or `separate-clone-for-submodules` applies; git by default refuses to add a worktree on a branch another worktree has checked out (claims: bp-anthropic-own-checkout, bp-vscode-worktree-per-task, ev-openai-live-tasks-same-files, ev-arxiv-reset-shared-checkout, ks-git-linked-worktree-one-branch)
- **share-checkout-only-for-shared-edits**: Related sessions MAY work in the same checkout or worktree when they are meant to share edits (claim: bp-vscode-share-when-edits-shared)
- **separate-clone-for-submodules**: Concurrent sessions in a repository with submodules SHOULD each use a separate clone rather than a worktree, because git's submodule support in worktrees is incomplete, and worktrees also share one repository config by default (claims: ks-git-submodules-not-recommended, ks-git-shared-config)
- **no-stash-across-worktrees**: An agent SHOULD NOT use `git stash` in a repository where other worktrees are in use, because all worktrees share one stash and one session can pop or drop another's (claims: ks-git-shared-refs, ks-git-stash-ref)
- **lock-worktree-in-use**: A worktree that a session is working in MAY be locked with `git worktree lock`, so that a concurrent clean-up does not remove it (claims: pg-git-worktree-lock, ks-claude-lock)

### Setting up a worktree

- **set-up-worktree-before-use**: A new worktree SHOULD be given the untracked and ignored files its work needs, such as `.env`, local configuration and installed dependencies, before the session builds or runs anything in it (claims: ks-claude-worktree-fresh-checkout, ks-vscode-ignored-absent)
- **no-symlinked-dependencies**: The dependencies in a worktree SHOULD NOT be symlinked from the main checkout, because that can cause problems in the main checkout (claim: ks-grok-no-symlinked-deps)
- **separate-runtime-resources**: Concurrent sessions SHOULD use separate test resources, such as ports and databases, or run conflicting checks one at a time (claim: ks-vscode-shared-ports-databases)

### Starting work

- **work-on-feature-branch**: An agent SHOULD do its work on a feature branch (claim: bp-codex-clean-before-delegating)
- **start-from-clean-status**: An agent SHOULD start its work with a clean `git status` (claim: bp-codex-clean-before-delegating)
- **commit-existing-changes-separately**: Uncommitted changes the agent did not make SHOULD be committed separately before the agent edits the same files, once their owner has agreed to that commit or where `commit-and-push-permission` covers such changes (claims: ks-aider-dirty-files, ks-codex-no-commit-unasked)

### Saving work

- **commit-small-and-often**: An agent SHOULD commit its work in small increments as it goes, as far as `commit-and-push-permission` allows (claims: bp-codex-commit-frequently, ks-aider-commit-each-edit, ev-progit-never-committed, ev-arxiv-discard-uncommitted)
- **no-checkpoints-in-place-of-commits**: An agent SHOULD NOT count on its tool's checkpoints in place of commits (claim: ev-checkpoints-not-vcs)
- **stage-only-own-files**: When it commits its own work, an agent SHOULD stage only the files it touched, each by its path, and not with `git add .` or `git commit -a` (claims: bp-github-stage-by-name, ev-steinberger-commit-own-files, ev-gitbutler-explicit-selection)
- **commit-and-push-permission**: An agent SHOULD commit and push without being asked only as far as the team's `commit-and-push-permission` setting allows (claims: ks-codex-no-commit-unasked, ks-aider-commit-each-edit, ks-claude-push-allowed-default)
- **push-before-session-ends**: Before a session ends, the agent SHOULD have committed and pushed the work worth keeping, asking the user first where `commit-and-push-permission` or `ask-about-work-that-does-not-pass` requires it (claims: bp-claude-push-before-leaving, ks-grok-cleanup-ignores-status)
- **ask-about-work-that-does-not-pass**: When work worth keeping does not build or pass its tests as a session is about to end, the agent SHOULD tell the user so and ask whether to commit and push it to the session's own branch (claims: bp-claude-push-before-leaving, ev-progit-never-committed)

### Pushing safely

- **push-to-own-branch-only**: An agent SHOULD push only to its own session's branch, unless the user asks for another branch (claim: pg-copilot-single-branch)
- **account-for-ci-on-unfinished-push**: A push of unfinished work SHOULD NOT start CI runs the team does not want; GitLab's `git push -o ci.skip` skips them, and a host setting can hold an agent's workflow runs for approval (claims: pg-github-push-triggers, pg-gitlab-ci-skip, pg-copilot-workflows-wait)
- **no-secrets-in-pushed-work**: Safety duty, not graded on evidence: an agent MUST NOT push a commit that holds a secret, such as a password, token or credential, because a pushed secret may stay accessible elsewhere even after a history rewrite and a force push (claims: bp-github-revoke-secret-first, bp-github-pushed-secret-survives)
- **revoke-pushed-secret-first**: When a secret has been pushed, it SHOULD be revoked or rotated first, before any rewrite of history (claims: bp-github-revoke-secret-first, bp-github-pushed-secret-survives)

### Commands that need permission

- **no-force-push-without-permission**: An agent SHOULD NOT force push, with a lease or without one, unless the user has asked for it or approved it (claims: pg-claude-force-push-blocked, pg-git-force-loses-commits, pg-github-blocks-force)
- **lease-when-force-is-approved**: An approved force push SHOULD use `--force-with-lease`, with an expected value or together with `--force-if-includes`, and not plain `--force` (claims: ks-force-with-lease, ks-force-if-includes, pg-git-lease-background-fetch)
- **no-destructive-command-without-permission**: An agent MUST NOT run a git command that discards uncommitted or untracked work, such as `git reset --hard`, `git checkout -- <path>`, `git restore .`, `git clean -fd`, `git stash drop` or `git stash clear`, unless the user has asked for it or approved it (claims: pg-codex-never-destructive, pg-claude-discard-blocked, pg-git-reset-hard, pg-git-clean-removes-untracked)
- **check-before-discarding**: Before it runs an approved command that discards work, an agent SHOULD look at what would be lost: with `git status` for changes in the working tree, with `git clean -n` before a `git clean`, and by reading each stash entry before a `git stash drop` or `git stash clear`, because `git status` does not show what a stash holds (claims: pg-claude-status-before-discard, pg-git-clean-dry-run, pg-claude-discard-blocked)
- **leave-changes-of-others**: An agent MUST NOT revert existing changes it did not make unless the user explicitly asks for it (claim: pg-codex-never-revert-others)
- **no-rewrite-of-shared-commits**: Without the user's permission, an agent SHOULD NOT rebase commits that exist outside the repository and that others may have based work on (claim: bp-git-rebase-published)
- **no-amend-of-other-commits**: Without the user's permission, an agent SHOULD NOT amend a commit its session did not create (claim: pg-claude-amend-blocked)

### Enforcing the limits

- **protect-branches-on-the-host**: The repository's shared branches SHOULD be protected on its host against force pushes and deletion (claims: pg-github-blocks-force, pg-github-protected-no-delete, pg-gitlab-protected-no-delete)
- **enforce-git-limits-outside-the-prompt**: A git limit the team does not want left to the agent's judgment SHOULD be enforced by a hook, a deny rule or a managed setting as well as written in the agent's instructions (claim: ev-rules-need-enforcement)
- **cover-what-a-deny-rule-misses**: Where a deny rule matches the text of a git command, the forms it does not match, such as `git -C . push`, SHOULD be covered by another limit (claims: ks-claude-deny-pattern-limits, ev-rules-need-enforcement)

### Landing and cleaning up

- **commit-before-integrating**: The changes worth keeping in a worktree SHOULD be committed before its branch is merged or put through the team's pull request workflow, asking the user first where `commit-and-push-permission` requires it (claims: bp-vscode-commit-then-integrate, ks-codex-no-commit-unasked)
- **clean-up-after-landing**: Once a session's work has landed and the combined result has been checked, its worktree and branch SHOULD be removed, as far as the user confirms under `confirm-deletions-by-name` (claims: bp-github-delete-merged-branches, bp-vscode-keep-until-validated, ks-codex-worktree-disk, ev-tob-confirm-deletion)
- **new-branch-after-squash-merge**: Work that continues after a squash merge SHOULD start on a new branch, not on the branch that was merged (claim: bp-github-squash-new-branch)
- **worktree-retention**: The number of worktrees kept on a machine SHOULD stay within the team's `worktree-retention` setting (claims: ks-codex-retention-15, ks-grok-retention-25, ks-codex-worktree-disk)
- **automatic-cleanup-spares-unlanded-work**: Automatic clean-up of worktrees SHOULD keep a worktree that holds changed or untracked files or unpushed commits, or save a snapshot of its work before deleting it (claims: ks-claude-sweep-keeps-work, ks-codex-snapshot-before-delete, ks-grok-cleanup-ignores-status)

### Deleting a worktree or a branch

- **prove-landed-before-deleting**: Before an agent deletes a branch or worktree as landed, it SHOULD show that the work landed, by its merged pull request or by finding its content in the target branch, as `git cherry` does, and not infer it from a missing remote branch or from whether `git branch -d` succeeds or refuses (claims: pg-git-branch-d-merged, ks-git-cherry-equivalence, ks-delete-squashed-method, ev-tob-gone-not-evidence, ev-tob-squash-d-refuses)
- **confirm-deletions-by-name**: Before an agent deletes branches or worktrees, it SHOULD name each one to the user and get explicit confirmation of that list (claims: ev-tob-confirm-deletion, ev-mergify-force-loop)
- **keep-unlanded-work-unless-asked**: An agent SHOULD NOT remove a worktree or branch whose work is not shown to have landed unless the user asks for that removal by name; automatic clean-up by a tool follows `automatic-cleanup-spares-unlanded-work` instead (claims: bp-vscode-keep-until-validated, ev-tob-confirm-deletion, ks-codex-snapshot-before-delete)
- **remove-worktree-without-force**: An agent SHOULD remove a worktree with `git worktree remove` and no `--force`, except a clean worktree with submodules, which git removes only with it; when git refuses because the worktree holds modified or untracked files, forcing the removal discards them, so `no-destructive-command-without-permission` applies (claims: bp-git-worktree-remove-clean-only, ev-mergify-force-loop)
- **save-ignored-files-before-removal**: Before a worktree is removed, the ignored files in it that are still needed SHOULD be copied out, because removal deletes them (claim: pg-vscode-ignored-deleted)
- **no-delete-under-open-pull-request**: A branch SHOULD NOT be deleted while a pull request from it is open, because deleting the branch closes the pull request (claim: bp-github-open-pr-delete-closes)
- **recovery-is-not-a-reason-to-delete**: An agent SHOULD NOT give the reflog, or the host's option to restore a branch, as a reason to delete work that has not been shown to have landed (claims: ev-tob-reflog-no-substitute, pg-git-reflog-30-days, pg-git-branch-delete-reflog, pg-github-restore-branch)

