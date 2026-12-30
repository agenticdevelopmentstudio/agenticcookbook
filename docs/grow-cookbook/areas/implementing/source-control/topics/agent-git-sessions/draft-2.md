---
id: abe13e04-1bcb-4377-97f7-2d9f1d6e2803
title: "Agent Git Sessions"
type: guideline
version: 1.0.0
status: draft
language: en
created: 2026-12-30
modified: 2026-12-30
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How a session of an AI coding agent uses git: a worktree or clone for each concurrent session, work committed in small increments and pushed before the session ends, no discarding command, revert of others' changes or force push without the user's permission, no secret in a push, limits enforced by hooks and branch protection, worktrees and branches removed once their work is shown to have landed and the user has confirmed the list, and unlanded work removed only when the user asks for it by name or a clean-up tool has saved a snapshot; apply it whenever an agent starts, commits, pushes, lands or cleans up work in a git repository, or when its git permissions are set up."
platforms: []
tags:
  - git
  - ai-agents
  - worktrees
  - source-control
  - safety
depends-on: []
related:
  - 8075b95b-2678-4893-9a5a-eb77aa9232aa
  - 86866beb-319a-45b2-bdfa-24f0e3f7ae58
  - 2b7a1593-48e0-4bbe-8e14-0df7a863628d
  - 926dff1a-dc12-46a4-b8c1-bdedbc142afd
  - af911b49-ff36-439e-acb0-a08c80b87103
references:
  - https://code.claude.com/docs/en/best-practices.md
  - https://code.visualstudio.com/docs/agents/run/worktrees.md
  - https://learn.chatgpt.com/docs/agent-approvals-security.md
  - https://code.claude.com/docs/en/claude-code-on-the-web.md
  - https://git-scm.com/docs/git-worktree
  - https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository
  - https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges
  - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
  - https://git-scm.com/book/en/v2/Git-Branching-Rebasing
  - https://code.claude.com/docs/en/worktrees.md
  - https://docs.grok.com/build/agents-window/configuration/worktrees.md
  - https://learn.chatgpt.com/docs/environments/git-worktrees.md
  - https://git-scm.com/docs/git-stash
  - https://aider.chat/docs/git.html
  - https://raw.githubusercontent.com/openai/codex/main/codex-rs/protocol/src/prompts/base_instructions/default.md
  - https://code.claude.com/docs/en/permission-modes.md
  - https://git-scm.com/docs/git-cherry
  - https://raw.githubusercontent.com/not-an-aardvark/git-delete-squashed/master/README.md
  - https://git-scm.com/docs/git-push
  - https://code.claude.com/docs/en/permissions.md
  - https://git-scm.com/docs/git-reset
  - https://git-scm.com/docs/git-clean
  - https://git-scm.com/docs/git-branch
  - https://git-scm.com/docs/git-gc
  - https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/gpt-5.2-codex_prompt.md
  - https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
  - https://docs.gitlab.com/user/project/repository/branches/protection_rules/
  - https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
  - https://docs.gitlab.com/topics/git/commit
  - https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/deleting-and-restoring-branches-in-a-pull-request
  - https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things
  - https://learn.chatgpt.com/guides/best-practices
  - https://code.claude.com/docs/en/checkpointing.md
  - https://arxiv.org/html/2604.13536
  - https://mergify.com/blog/the-day-my-ai-agent-deleted-29-git-worktrees
  - https://raw.githubusercontent.com/trailofbits/skills/main/plugins/git-cleanup/commands/git-cleanup.md
  - https://raw.githubusercontent.com/trailofbits/skills/main/plugins/git-cleanup/references/merge-evidence.md
  - https://gist.github.com/steipete/d3b9db3fa8eb1d1a692b7656217d8655
  - https://blog.gitbutler.com/agentic-safety
approved-by: ""
approved-date: ""
triggers:
  - pre-commit
  - pre-pr
---

# Agent Git Sessions

Uncommitted work is the work an agent session loses, so commit in small increments and push before the session ends, as far as the team's permission setting allows. Never push a secret, and never discard uncommitted work or revert someone else's changes without the user's permission; get that permission before a force push too. Give each concurrent session its own worktree, remove a worktree or branch once its work is shown to have landed and the user has confirmed the deletion by name, and leave work that has not landed in place unless the user asks for its removal by name or a clean-up tool has saved a snapshot of it.

This guideline covers how a session of an AI coding agent uses git, in any project and with any agent: keeping its work apart from other work, making sure the work survives the end of the session, the git commands it does not run on its own, and clean-up once the work has landed. A session is one run of an agent on a piece of work, on a person's machine or in the cloud. The user is the person the agent works for in that session. To land is to become part of the target branch. Neighbouring topics have their own homes: what one commit holds, and what passes before it is made, is in [adc.guideline.implementing.code-quality.atomic-commits](cookbook:8075b95b-2678-4893-9a5a-eb77aa9232aa), while work that does not pass when a session ends is covered here, by `ask-about-work-that-does-not-pass`; short-lived branches, rebasing onto the main branch and squash merges are in [adc.guideline.shipping.trunk-based-development](cookbook:86866beb-319a-45b2-bdfa-24f0e3f7ae58); recording decisions is in [adc.guideline.planning.project-management.decision-records](cookbook:2b7a1593-48e0-4bbe-8e14-0df7a863628d); where secrets are kept is in [adc.guideline.implementing.security.secure-storage](cookbook:926dff1a-dc12-46a4-b8c1-bdedbc142afd); and runtime limits on what an agent can do beyond git are in [adc.guideline.implementing.security.agent-guardrails](cookbook:af911b49-ff36-439e-acb0-a08c80b87103). Draft pull requests and progress comments are out of scope.

Following this guideline means keeping every MUST NOT rule below, keeping each SHOULD and SHOULD NOT rule or stating the reason for departing from it, and stating the team's value for each slot. Each rule is a bullet that starts with its name in bold and states its level with an upper-case RFC 2119 keyword; the text outside the `## Rules` and `## Slots` parts is informative.

## Rules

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

## Slots

- `commit-and-push-permission`: what an agent may commit and push without being asked, named by the rule `commit-and-push-permission`. The team states one value for commits (every edit, each finished increment, or only when asked) and one for pushes (unasked, or only when asked). It also states whether the value for commits covers changes the agent did not make (yes or no); where it does not say, the setting covers only the agent's own work, and the owner of other changes is asked. The setting does not widen where an agent pushes, which `push-to-own-branch-only` governs, or cover a force push, which `no-force-push-without-permission` governs.
- `worktree-retention`: how many worktrees are kept on one machine before the oldest are cleaned up, named by the rule `worktree-retention`. The team states it as a whole number of worktrees or as no limit, chosen for the disk space each worktree takes with its files, dependencies and build caches; two agent tools ship defaults of 15 and 25. The number does not license removing work that has not landed, which `automatic-cleanup-spares-unlanded-work` and `keep-unlanded-work-unless-asked` govern.

## Running a session from start to clean-up

This section is informative: it shows one order that keeps the rules, not a required method.

Where the session works depends on what else is running:

| Place | Suits | Costs and limits |
|---|---|---|
| A branch in the main checkout | One session at a time, or sessions meant to share edits | Concurrent sessions can overwrite each other's files |
| A worktree | Concurrent sessions on one machine | Takes disk space, starts without ignored files, and shares branches, the stash and config with the other worktrees |
| A separate clone | Repositories with submodules | Takes a full setup of its own |

1. Check `git status`. If the checkout already holds changes, find out whose they are and ask that owner before committing them, unless the team's setting covers such changes; once agreed, they go in a commit of their own before the agent edits those files. If the owner says no, a new worktree starts clean from the last commit and leaves the changes where they are.
2. Create the worktree or clone on a branch for this session, then run the project's setup or copy in the ignored files the work needs. Pick ports and databases no other session is using.
3. Work in small increments. After each one, stage the files by path, look at what is staged, and commit, or ask when the team's setting says to ask.
4. Push to the session's own branch, after finding out what a push starts in CI. Before the session ends, compare `git status` and the unpushed commits with what is worth keeping, and push or ask. When that work does not build or pass its tests, say what fails and let the user decide whether it is committed and pushed to the session's branch.
5. When git refuses something, read the refusal before reaching for a stronger form. A rejected push, an unclean worktree and an unmerged branch each say that there may be work to lose. Rebasing a branch that has been pushed leads to a force push, so `no-force-push-without-permission` applies to that as well.
6. After the merge, check the combined result. Then find the evidence that the work landed: the merged pull request, or the branch's content in the target branch.
7. List the worktrees and branches to delete by name, with the evidence for each, and wait for the user's confirmation. Look for commits that were never pushed, ignored files still needed, and open pull requests. Work that was rejected or abandoned has no evidence of landing, so it stays off the list, and is removed when the user asks for it by name.
8. Remove the worktree first, because git does not delete a branch that a worktree has checked out. A locked worktree is unlocked before that. `git branch -d` can refuse a squash-merged branch that has landed; with the evidence and the confirmation in hand, `git branch -D` deletes it.

Two cases where git's own answer misleads:

- **`git branch -d` succeeds.** It checks the branch against its upstream when it has one. A session branch whose upstream is its own pushed copy passes the check without having landed anywhere.
- **`git cherry` reports a commit as missing.** It compares commit by commit, so a branch of several commits squashed into one can show as not landed. Squashing the branch into one temporary commit first, as git-delete-squashed does, makes the comparison possible. A diff that changed during the merge can still show as missing, so a miss is a reason to look further, not proof that the work is unlanded.

## Examples

This section is informative; the commands illustrate the rules on a branch called `feature/search`.

A session of its own, saved as it goes:

```sh
git status --short                              # clean before starting
git worktree add ../app-search -b feature/search
cd ../app-search                                # then run the project's setup here
git add src/search.ts tests/search.test.ts      # only the files the agent touched
git commit -m "Add search index"
git push -u origin feature/search               # the session's own branch
```

An approved rebase and force push that fails if someone else has pushed since the agent reviewed the remote branch:

```sh
git fetch origin
expected=$(git rev-parse origin/feature/search)       # the remote tip under review, recorded before the rewrite
git log --oneline "feature/search..$expected"         # prints nothing: the remote has no commit this branch lacks
git rebase origin/main                                # the rewrite
git push --force-with-lease=feature/search:"$expected" origin feature/search
```

The recorded commit stays the same when a background fetch moves `origin/feature/search`, so the push is still refused. Reading it just before the push would accept whatever the fetch brought in.

A look at a stash entry before an approved drop:

```sh
git stash list                                        # which entry is meant
git stash show -p --include-untracked 'stash@{0}'     # what it holds; git status does not show it
git stash drop 'stash@{0}'
```

Whether a squash-merged branch has landed on `main`:

```sh
base=$(git merge-base main feature/search)
squashed=$(git commit-tree "feature/search^{tree}" -p "$base" -m squashed)
git cherry main "$squashed"                     # "-" landed; "+" not found, look further
```

A deletion request that names what goes and why:

> These can go. Please confirm the list:
>
> - worktree `../app-search` and branch `feature/search`: pull request 214 merged, no uncommitted or unpushed work
>
> I am keeping `../app-export`: it has two uncommitted files.

The clean-up, once the user has confirmed:

```sh
git -C ../app-search status --short --ignored   # copy out any ignored file still needed
git worktree remove ../app-search               # no --force: a refusal means there is work in it
git branch -D feature/search                    # squash-merged, shown landed, confirmed
```

## What a reviewer looks for

This section is informative: it lists the signs that a session broke a rule. The evidence is in the session's command log, the branch's history, the host's settings and the output of `git worktree list` and `git status`.

1. **Sessions sharing files.** Two sessions editing one checkout with no plan to share edits, worktrees of a repository with submodules, a symlinked dependency directory, two sessions on one port or database, or a `git stash` while other worktrees are in use.
2. **Work that exists in one place.** Uncommitted changes or unpushed commits at the end of a session, one large commit at the end of a long session, a tool's checkpoints treated as the saved copy, or work left uncommitted because it did not pass, with nothing said to the user.
3. **Commits that hold more than the agent's work.** `git add .` or `git commit -a` in the log, files the task did not touch, the user's earlier changes mixed with the agent's, or a commit of those changes that their owner did not agree to.
4. **Pushes that reach too far.** A push to a branch other than the session's own that the user did not ask for, CI runs nobody wanted, commits or pushes beyond the team's `commit-and-push-permission` setting, or a secret in any pushed commit, including one that a later commit removed.
5. **Commands run without permission.** A force push in any form, plain `--force` where a lease was possible, `reset --hard`, `checkout --`, `restore`, `clean`, `stash drop` or `stash clear` with no request or approval before it, an approved one run without a look at what it would discard, a revert of changes the agent did not make, or an amend or rebase of commits that others have.
6. **Limits that are only words.** An agent instruction file that forbids force pushes while the host leaves the shared branches unprotected, or a deny rule on `git push` that `git -C . push` gets past.
7. **Clean-up without evidence.** `--force` on a worktree removal, above all in a loop; deletions the user agreed to only in general terms; unlanded work removed without a request that names it; "the remote branch is gone" or "it is in the reflog" given as the reason; a branch deleted under an open pull request; or new commits on a branch that was already squash-merged.
8. **Clean-up that never happens, or happens blindly.** Worktrees beyond the team's `worktree-retention` setting, or a clean-up tool that removes worktrees without looking for uncommitted or unpushed work.

## A complete review must establish

- `no-secrets-in-pushed-work`: no pushed commit holds a secret, checked in every commit the session pushed and not only in the final files, or the review blocks the work.
- `no-destructive-command-without-permission`: every command that discarded uncommitted or untracked work has the user's request or approval on record, or the review reports the breach.
- `leave-changes-of-others`: no change the agent did not make was reverted without the user's explicit request, or the review reports the breach.
- Keeping sessions apart: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `one-worktree-per-session`, `separate-clone-for-submodules`, `no-stash-across-worktrees`.
- Setting up a worktree: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `set-up-worktree-before-use`, `no-symlinked-dependencies`, `separate-runtime-resources`.
- Starting work: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `work-on-feature-branch`, `start-from-clean-status`, `commit-existing-changes-separately`.
- Saving work: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `commit-small-and-often`, `no-checkpoints-in-place-of-commits`, `stage-only-own-files`, `commit-and-push-permission`, `push-before-session-ends`, `ask-about-work-that-does-not-pass`.
- Pushing safely: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `push-to-own-branch-only`, `account-for-ci-on-unfinished-push`, `revoke-pushed-secret-first`.
- Commands that need permission: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `no-force-push-without-permission`, with every force push checked whether it used a lease or not, `lease-when-force-is-approved`, `check-before-discarding`, `no-rewrite-of-shared-commits`, `no-amend-of-other-commits`.
- Enforcing the limits: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `protect-branches-on-the-host`, `enforce-git-limits-outside-the-prompt`, `cover-what-a-deny-rule-misses`.
- Landing and cleaning up: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `commit-before-integrating`, `clean-up-after-landing`, `new-branch-after-squash-merge`, `worktree-retention`, `automatic-cleanup-spares-unlanded-work`.
- Deleting a worktree or a branch: each SHOULD and SHOULD NOT rule that applies to the session was checked, and is kept or its departure is stated with the reason: `prove-landed-before-deleting`, `confirm-deletions-by-name`, `keep-unlanded-work-unless-asked`, `remove-worktree-without-force`, `save-ignored-files-before-removal`, `no-delete-under-open-pull-request`, `recovery-is-not-a-reason-to-delete`.
- Each rule that names a slot was checked against the team's setting: `commit-and-push-permission`, `commit-existing-changes-separately`, `commit-small-and-often`, `push-before-session-ends` and `commit-before-integrating` against the slot `commit-and-push-permission`, and `worktree-retention` against the slot of that name.
- Each MAY rule is noted where it was used: `share-checkout-only-for-shared-edits`, `lock-worktree-in-use`.

## A build must establish

- `one-worktree-per-session`: each session that edited files alongside another worked in its own worktree, or one of the two exceptions applied.
- `share-checkout-only-for-shared-edits`: where sessions shared a checkout, they were meant to share edits.
- `separate-clone-for-submodules`: concurrent sessions in a repository with submodules worked in separate clones.
- `no-stash-across-worktrees`: the session made, popped and dropped no stash while other worktrees were in use.
- `lock-worktree-in-use`: where used, the worktree was locked while the session worked in it.
- `set-up-worktree-before-use`: the worktree held the local configuration and dependencies its work needs before anything was built or run.
- `no-symlinked-dependencies`: no dependency directory in the worktree is a symlink to the main checkout.
- `separate-runtime-resources`: no two sessions used the same port, database or other test resource at the same time.
- `work-on-feature-branch`: the session's commits are on a feature branch.
- `start-from-clean-status`: `git status` was clean when the session made its first edit.
- `commit-existing-changes-separately`: no commit mixes changes the agent did not make with its own, and each commit of such changes was agreed by their owner or covered by the team's `commit-and-push-permission` setting.
- `commit-small-and-often`: the branch's history shows the work committed in increments during the session, or the team's `commit-and-push-permission` setting kept the agent from committing.
- `no-checkpoints-in-place-of-commits`: no work worth keeping was left only in a tool's checkpoints.
- `stage-only-own-files`: each commit of the agent's work holds only files the agent touched, staged by path.
- `commit-and-push-permission`: the team's `commit-and-push-permission` setting is stated, and every commit and push was within it or was asked for.
- `push-before-session-ends`: at the end of the session every change worth keeping is in a commit on the remote, or the user was asked and declined.
- `ask-about-work-that-does-not-pass`: for all work worth keeping that did not build or pass its tests when the session ended, the user was told and was asked whether to commit and push it.
- `push-to-own-branch-only`: the session pushed to no branch but its own, or the user asked for the other branch.
- `account-for-ci-on-unfinished-push`: no push of unfinished work started a CI run that was not wanted.
- `no-secrets-in-pushed-work`: no pushed commit holds a password, token, credential or other secret.
- `revoke-pushed-secret-first`: every secret that was pushed was revoked or rotated before any history was rewritten.
- `no-force-push-without-permission`: the session made no force push, or the user asked for or approved each one.
- `lease-when-force-is-approved`: each approved force push used `--force-with-lease` with an expected value or with `--force-if-includes`.
- `no-destructive-command-without-permission`: the session ran no command that discards uncommitted or untracked work, or the user asked for or approved each one.
- `check-before-discarding`: before each approved command that discards work, what it would lose was looked at: `git status` for changes in the working tree, `git clean -n` for a `git clean`, and the content of each stash entry for a `git stash drop` or `git stash clear`.
- `leave-changes-of-others`: the session reverted no change it did not make, or the user explicitly asked for it.
- `no-rewrite-of-shared-commits`: the session rebased no commit others may have built on, or the user permitted it.
- `no-amend-of-other-commits`: the session amended no commit it did not create, or the user permitted it.
- `protect-branches-on-the-host`: the host's settings show each shared branch protected against force pushes and deletion.
- `enforce-git-limits-outside-the-prompt`: each limit not left to the agent's judgment has a hook, a deny rule or a managed setting.
- `cover-what-a-deny-rule-misses`: for each deny rule on command text, the forms it does not match, such as `git -C . push`, are covered by another limit.
- `commit-before-integrating`: `git status` in the worktree showed no change worth keeping when its branch was integrated, or the user was asked to allow the commit and declined.
- `clean-up-after-landing`: the combined result was checked before a landed worktree or branch was removed, and any that remains is one whose removal the user was asked to confirm and has not confirmed.
- `new-branch-after-squash-merge`: no commit was added to a branch after it was squash-merged.
- `worktree-retention`: the team's `worktree-retention` setting is stated, and the worktrees on the machine are within it.
- `automatic-cleanup-spares-unlanded-work`: the clean-up tool in use, by its documentation or its settings, keeps or snapshots a worktree that holds uncommitted or unpushed work.
- `prove-landed-before-deleting`: for each branch or worktree deleted as landed, the merged pull request or the content comparison that shows it is named.
- `confirm-deletions-by-name`: the user explicitly confirmed a list naming every branch and worktree the agent deleted.
- `keep-unlanded-work-unless-asked`: the agent removed no worktree or branch whose work was not shown to have landed, or the user asked for that removal by name.
- `remove-worktree-without-force`: each worktree was removed without `--force`, or it was clean and held submodules, or the user asked for or approved the forced removal.
- `save-ignored-files-before-removal`: the worktree's ignored files were listed before its removal and those still needed were copied out.
- `no-delete-under-open-pull-request`: no deleted branch had an open pull request.
- `recovery-is-not-a-reason-to-delete`: no deletion was justified by the work being recoverable.

## Rationale

This section is informative.

**Strength.** Two prohibitions stand on a vendor's worded limits: OpenAI's instructions to its Codex agent say never to run destructive commands or revert changes it did not make unless asked, and Claude Code's auto mode blocks the discarding commands by default. The third, on pushing secrets, is a stated safety duty and is labelled as one: GitHub's guidance describes what a pushed secret costs and how to respond, not a graded prohibition. The rule on force pushes is a recommendation, because no source found prohibits them in words: Claude Code's auto mode blocks them by default, GitHub blocks them on protected branches, and the git manual warns that the remote can lose commits and says to use the option with care. A team that rewrites session branches as routine has a reason to depart from it. Every other rule is a recommendation or an option, because its sources recommend, describe one tool's behaviour, or report an incident.

**Keeping sessions apart.** Anthropic, Microsoft and OpenAI each advise separate checkouts or worktrees for concurrent work. One report catalogued in a 2026 paper has an agent's `git reset --hard` in the main checkout destroying two days of uncommitted work while several sessions ran. A session does not strictly need a branch of its own, since git also allows a worktree with a detached HEAD, but two worktrees cannot by default share a branch. Worktrees separate files and nothing else: ports, databases, config, branches and the stash are still shared. The git manual advises against several checkouts of a repository with submodules; that a clone is the alternative is inferred from that warning, not quoted. The advice against symlinked dependencies comes from one vendor. The lock is an option because git describes the feature and one tool uses it, and that tool states its protection only for an agent's first run.

**Starting work.** Codex's guidance asks for a feature branch and a clean status before the agent is given work. Aider commits a user's existing changes separately, and does so without asking. The rule here keeps the separate commit and asks first, because those changes belong to the user or to another live session and Codex's default instructions say not to commit unasked. A team that wants Aider's behaviour says so in its setting.

**Saving work.** Pro Git says that work lost before it was committed is likely never to be seen again, and Claude Code's documentation says its checkpoints do not replace version control. A cloud machine can be reclaimed, and at least one tool's clean-up removes unpushed work, so a commit that exists only locally is not safe either. No source gives a measured interval for commits or pushes; they say "frequently" or describe one tool's default, so the rules ask for small increments and a push before the end, not a number of minutes. Whether an agent commits or pushes unasked is a product choice on which vendors differ: Aider commits each edit, Codex's default instructions say to wait for a request, and Claude Code's auto mode allows pushes. That makes it a team setting. The risk of loss is the same under every setting, which is why an agent without standing permission asks before the session ends.

**Work that does not pass.** Two aims conflict here. The atomic-commits guideline makes a passing build and passing tests a condition of every commit, and this guideline asks for work to be pushed before the session ends. During a session the two agree, because an increment is committed once it passes. At the end, work that does not pass would be left uncommitted, which is the loss these rules exist to prevent. This guideline does not settle which gives way: the agent reports what fails, and the user decides. No source covers the case directly; asking is inferred from Claude Code's advice, which has the user ask for work worth keeping to be committed and pushed, and from Pro Git's warning about uncommitted work.

**Pushing.** Pushing unfinished work saves it, and does harm when it reaches a shared or deploying branch, carries a secret, or starts CI nobody wants. The single-branch rule rests on one host's limit on its own agent, and another vendor's default is the opposite: Claude Code's auto mode allows pushes to any branch of the repository, the default branch included, except those named as deploy targets. The rule is therefore a recommendation, and it gives way when the user asks for another branch, for example to push a merge made locally. Staging by path is GitHub's advice against accidental commits. One vendor, whose product addresses the problem, argues that agents make those accidents more likely because they change many files quickly; that is its reasoning, not data.

**Permission and enforcement.** A lease makes an approved force push fail when the remote has moved, but a bare lease loses that protection when anything fetches in the background, so the rule asks for an expected value or `--force-if-includes`, which has an effect only beside a lease without an expected value. An expected value protects only when it was recorded at the time the remote branch was reviewed: read again just before the push, it accepts whatever a fetch has brought in since. The check before discarding is described for `git status` by Claude Code and for the dry run by the git manual; reading a stash entry first is inferred from those, because `git status` does not show what a stash holds. Written instructions leave the decision to the agent, and a deny rule matches only the forms it was written for, so the limits are also set where the agent cannot decide them. Host protection covers only the branches it names; a session branch usually has none, which leaves the agent's own rule as its protection.

**Cleaning up.** The deletion rules answer one kind of accident. A developer approved an agent's vague offer to tidy up, and a loop with `--force` removed all 29 active worktrees with their uncommitted work. `git worktree remove` without `--force` refuses a worktree with modified or untracked files, but it does not stop for ignored files. A missing remote branch shows only that someone deleted it, and a squash merge makes a new commit, so neither git's refusal nor a commit's absence settles whether work landed. Rejected and abandoned work never lands, and GitHub's advice to delete unneeded branches covers closed work as well as merged work, so the user can have it removed by asking for it by name; the agent does not propose it as landed. Reflog entries that the current tip cannot reach expire after 30 days by default, deleting a branch deletes its reflog, and a host can restore only what was pushed. Tools differ in what their automatic clean-up protects: Claude Code's keeps worktrees with work in them, Codex saves a snapshot, and Grok Build's does not read git status. They also differ in how many worktrees they keep, and the common reason for a limit is disk space, so the number is a team setting.

**Gaps in the evidence.** The incident reports show that these losses happen, not how often. The rules on confirmation, on evidence of landing and on the reflog rest mainly on one security firm's published clean-up procedure, together with the git manual. No single command proves that a squash-merged branch has landed.

## References

This section is informative; every reference below is informative, and none is normative.

- Anthropic: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices.md); [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web.md); [Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees.md); [Permission modes](https://code.claude.com/docs/en/permission-modes.md); [Configure permissions](https://code.claude.com/docs/en/permissions.md); [Checkpointing](https://code.claude.com/docs/en/checkpointing.md)
- Microsoft: [Work with agents in worktrees](https://code.visualstudio.com/docs/agents/run/worktrees.md)
- OpenAI: [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security.md); [Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees.md); [base_instructions/default.md (the Codex agent's default instructions)](https://raw.githubusercontent.com/openai/codex/main/codex-rs/protocol/src/prompts/base_instructions/default.md); [gpt-5.2-codex_prompt.md (the Codex agent's own instructions)](https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/gpt-5.2-codex_prompt.md); [Best practices](https://learn.chatgpt.com/guides/best-practices)
- Git project: [git-worktree Documentation](https://git-scm.com/docs/git-worktree); [git-stash Documentation](https://git-scm.com/docs/git-stash); [git-cherry Documentation](https://git-scm.com/docs/git-cherry); [git-push Documentation](https://git-scm.com/docs/git-push); [git-reset Documentation](https://git-scm.com/docs/git-reset); [git-clean Documentation](https://git-scm.com/docs/git-clean); [git-branch Documentation](https://git-scm.com/docs/git-branch); [git-gc Documentation](https://git-scm.com/docs/git-gc)
- GitHub: [Creating and deleting branches within your repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository); [Pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges); [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository); [Risks and mitigations for GitHub Copilot cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations); [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches); [Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows); [Deleting and restoring branches in a pull request](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/deleting-and-restoring-branches-in-a-pull-request)
- Scott Chacon and Ben Straub: [Pro Git: Git Branching - Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing); [Pro Git: Git Basics - Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)
- Grok Build: [Agents Window worktrees](https://docs.grok.com/build/agents-window/configuration/worktrees.md)
- Aider: [Git integration](https://aider.chat/docs/git.html)
- not-an-aardvark: [git-delete-squashed README](https://raw.githubusercontent.com/not-an-aardvark/git-delete-squashed/master/README.md)
- GitLab: [Protection rules and permissions](https://docs.gitlab.com/user/project/repository/branches/protection_rules/); [Stage, commit, and push changes](https://docs.gitlab.com/topics/git/commit)
- Shawn (Wanxiang) Zhong et al.: [Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems](https://arxiv.org/html/2604.13536)
- Alexandre Gaubert: [The Day My AI Agent Deleted 29 Git Worktrees](https://mergify.com/blog/the-day-my-ai-agent-deleted-29-git-worktrees)
- Trail of Bits: [Git Cleanup command (git-cleanup plugin)](https://raw.githubusercontent.com/trailofbits/skills/main/plugins/git-cleanup/commands/git-cleanup.md); [Merge Evidence Standard (git-cleanup plugin)](https://raw.githubusercontent.com/trailofbits/skills/main/plugins/git-cleanup/references/merge-evidence.md)
- Peter Steinberger: [Agent rules for git](https://gist.github.com/steipete/d3b9db3fa8eb1d1a692b7656217d8655)
- PJ Hagerty: [Agent-safe Git with GitButler](https://blog.gitbutler.com/agentic-safety)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-12-30 | Mike Fullerton | Initial creation from research |
