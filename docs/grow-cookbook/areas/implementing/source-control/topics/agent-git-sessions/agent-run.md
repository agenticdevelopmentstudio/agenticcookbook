# Agent run: agent-git-sessions

The fallback research agent's report (`myteams is not on PATH`), verbatim.

The research for `agent-git-sessions` is done, and `cookbook-project check --research` prints `Research passed.` I changed no other files and ran no git command that changes state.

**Files**
- /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/implementing/source-control/agent-git-sessions/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/implementing/source-control/agent-git-sessions/research/research.md

**Claims: 78**
- best-practices: 16
- known-solutions: 25
- platform-guidelines: 24
- experts-view: 13

**Verdicts: 32** (30 `new`, 2 `slot`, no `split`, so no owner question)

Strengths are in research.md; most are SHOULD.
- one-worktree-per-session | new | bp-anthropic-own-checkout, bp-vscode-worktree-per-task, ev-openai-live-tasks-same-files, ev-arxiv-reset-shared-checkout, ks-git-linked-worktree-one-branch
- share-checkout-only-for-shared-edits | new (MAY) | bp-vscode-share-when-edits-shared
- separate-clone-for-submodules | new | ks-git-submodules-not-recommended, ks-git-shared-config
- set-up-worktree-before-use | new | ks-claude-worktree-fresh-checkout, ks-vscode-ignored-absent, ks-grok-no-symlinked-deps
- separate-runtime-resources | new | ks-vscode-shared-ports-databases
- no-stash-across-worktrees | new | ks-git-shared-refs, ks-git-stash-ref
- start-from-clean-status | new | bp-codex-clean-before-delegating, ks-aider-dirty-files
- commit-small-and-often | new | bp-codex-commit-frequently, ks-aider-commit-each-edit, ev-progit-never-committed, ev-checkpoints-not-vcs, ev-arxiv-discard-uncommitted
- push-before-session-ends | new | bp-claude-push-before-leaving, ks-grok-cleanup-ignores-status
- commit-and-push-permission | slot `commit-and-push-permission` | ks-codex-no-commit-unasked, ks-aider-commit-each-edit, ks-claude-push-allowed-default
- push-to-own-branch-only | new | pg-copilot-single-branch
- account-for-ci-on-unfinished-push | new | pg-github-push-triggers, pg-gitlab-ci-skip, pg-copilot-workflows-wait
- no-secrets-in-pushed-work | new (MUST NOT only as a labelled safety duty) | bp-github-revoke-secret-first, bp-github-pushed-secret-survives, bp-github-stage-by-name
- stage-only-own-files | new | bp-github-stage-by-name, ev-steinberger-commit-own-files, ev-gitbutler-explicit-selection
- no-force-push-without-permission | new (MUST NOT) | pg-claude-force-push-blocked, pg-git-force-loses-commits, pg-github-blocks-force
- no-destructive-command-without-permission | new (MUST NOT) | pg-codex-never-destructive, pg-claude-discard-blocked, pg-git-reset-hard, pg-git-clean-removes-untracked, ev-arxiv-discard-uncommitted
- leave-changes-of-others | new (MUST NOT) | pg-codex-never-revert-others
- no-rewrite-of-shared-commits | new | bp-git-rebase-published, pg-claude-amend-blocked
- lease-when-force-is-approved | new | ks-force-with-lease, ks-force-if-includes, pg-git-lease-background-fetch
- check-before-discarding | new | pg-claude-status-before-discard, pg-git-clean-dry-run
- protect-branches-on-the-host | new | pg-github-blocks-force, pg-github-protected-no-delete, pg-gitlab-protected-no-delete
- enforce-git-limits-outside-the-prompt | new | ev-rules-need-enforcement, ks-claude-deny-pattern-limits
- remove-worktree-without-force | new | bp-git-worktree-remove-clean-only, ev-mergify-force-loop
- save-ignored-files-before-removal | new | pg-vscode-ignored-deleted
- clean-up-after-landing | new | bp-github-delete-merged-branches, bp-vscode-keep-until-validated, bp-vscode-commit-then-integrate, ks-codex-worktree-disk, bp-github-open-pr-delete-closes
- prove-landed-before-deleting | new | pg-git-branch-d-merged, ks-git-cherry-equivalence, ks-delete-squashed-method, ev-tob-gone-not-evidence, ev-tob-squash-d-refuses
- confirm-deletions-by-name | new | ev-tob-confirm-deletion, ev-mergify-force-loop
- recovery-is-not-a-reason-to-delete | new | ev-tob-reflog-no-substitute, pg-git-reflog-30-days, pg-git-branch-delete-reflog, pg-github-restore-branch
- new-branch-after-squash-merge | new | bp-github-squash-new-branch
- automatic-cleanup-spares-unlanded-work | new | ks-claude-sweep-keeps-work, ks-codex-snapshot-before-delete, ks-grok-cleanup-ignores-status
- lock-worktree-in-use | new (MAY) | pg-git-worktree-lock, ks-claude-lock
- worktree-retention | slot `worktree-retention` | ks-codex-retention-15, ks-grok-retention-25, ks-codex-worktree-disk

**What the author should know**
- **Force push:** no vendor says in words that an agent must ask first. The MUST NOT rests on Claude Code's default block, GitHub's default block on protected branches, and the git manual's warning.
- **Independence:** no claim is `multi-independent`, because no two publishers use the same words. Agreement in substance is noted in the trust basis instead.
- **Quotes:** I matched each one by script against its full page text, ignoring markup.
- **Inferred, not quoted:**
  - A separate clone is the alternative for repositories with submodules.
  - Plain `git cherry` can miss several commits squashed into one.
- **Cursor:** its worktree documentation now redirects to docs.grok.com and calls the product Grok Build. It is cited as served.
- **Search provenance:** 38 of the 78 claims come from known primary pages I fetched directly, and their `query` field says so.
