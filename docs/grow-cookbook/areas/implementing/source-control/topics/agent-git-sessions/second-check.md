## bp-anthropic-own-checkout
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in the page word for word and says what the claim says.

## bp-vscode-worktree-per-task
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page holds the sentence word for word, scoped to parallel implementation tasks as the claim is.

## ev-openai-live-tasks-same-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is one item in the "Common mistakes" list, introduced as mistakes to avoid when first using Codex.

## ev-arxiv-reset-shared-checkout
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Report R (43) in the paper's catalogue; the same sentence opens "Claude Code ran git reset --hard origin/main", which the recorded quote leaves out. Extending the quote to include it would make it self-sufficient.

## ks-git-linked-worktree-one-branch
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The refusal by default is supported, but "so each session needs its own branch" is not: the same page documents worktrees with a detached HEAD, "not associated with any branch". The claim should stop at the refusal, or say a session needs its own branch or a detached HEAD.
- correction: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST

## bp-vscode-share-when-edits-shared
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page holds the sentence word for word and it carries the claim.

## ks-git-submodules-not-recommended
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The BUGS section says submodule support is incomplete and that multiple checkouts of a superproject are NOT recommended. It says nothing about using a separate clone instead; that last clause is the researcher's inference.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## ks-git-shared-config
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The effect on other sessions follows directly from the file being shared. The page excepts core.bare and core.worktree, and extensions.worktreeConfig changes the default.

## ks-claude-worktree-fresh-checkout
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in "Copy gitignored files into worktrees" word for word; a .worktreeinclude file can copy such files in.

## ks-vscode-ignored-absent
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The absence of ignored files by default is supported, but "project setup has to be run there" is too strong. The next sentence says "Run your project's setup or configure which ignored files to copy", so running setup is one of two options.
- correction: refuted (quote-found yes, supports-claim partly); trust 86 -> 66; a rule citing it cannot carry MUST

## ks-grok-no-symlinked-deps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are on the page and match the claim's strength (does not recommend, can cause issues).

## ks-vscode-shared-ports-databases
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page holds both sentences word for word; the quote says worktrees can still share these resources, as the claim does.

## ks-git-shared-refs
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The same sentence continues with the exceptions refs/bisect/, refs/rewritten/ and refs/worktree/, which are the claim's three prefixes. Branches and refs/stash are not named there but fall under refs/.

## ks-git-stash-ref
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The cited git-stash page supports only that the latest stash is stored in refs/stash. It does not say that worktrees share that ref or that one session can drop another's stash; https://git-scm.com/docs/git-worktree (REFS) is the source for sharing and should be cited too.
- correction: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

## bp-codex-clean-before-delegating
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: First bullet of the "Version control" section, word for word apart from code formatting.

## ks-aider-dirty-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The surrounding sentences concern files that already have uncommitted changes and say this keeps the user's edits separate from aider's; --no-dirty-commits turns it off.

## bp-codex-commit-frequently
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in the "Version control" section word for word.

## ks-aider-commit-each-edit
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence reads "This makes it easy to undo or review aider's changes", which carries the second half of the claim; --no-auto-commits turns it off.

## ev-progit-never-committed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word and the claim keeps its "likely".

## ev-checkpoints-not-vcs
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote sits under the heading "Not a replacement for version control", and the next sentence says to keep using version control for commits, branches and history. The source speaks only of Claude Code's checkpoints.

## ev-arxiv-discard-uncommitted
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence begins "Permissive project access has allowed agents to ..." and ends "and discard uncommitted work", which is the claim.

## bp-claude-push-before-leaving
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is under "Not restored", in the item "Unpushed commits and file edits", for a reclaimed VM.

## ks-grok-cleanup-ignores-status
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page holds the sentence. It also names three conditions under which a cleanup pass skips a worktree; git status is not one of them.

## ks-codex-no-commit-unasked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is in the default base instructions file word for word apart from code formatting.

## ks-claude-push-allowed-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is in the "Allowed by default" list, and the next sentence excludes a non-default branch whose name marks it as a deploy target, which the classifier judges on its own terms. The push's content is still checked against the other rules.

## pg-copilot-single-branch
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word.

## pg-github-push-triggers
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The description of the push event holds the quote; that unfinished work can start CI follows directly, where a workflow is configured for push.

## pg-gitlab-ci-skip
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the example command; the table on the same page says ci.skip "Skips the pipeline for this push. Only affects branch pipelines, not merge request pipelines", which would be a better quote.

## pg-copilot-workflows-wait
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence continues "and a user with write access to the repository clicks the Approve and run workflows button"; the page says it can be configured otherwise, which "by default" covers.

## bp-github-revoke-secret-first
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The instruction to revoke or rotate first is word for word, and the page separately says that only rewriting history and force pushing may leave the data accessible elsewhere.

## bp-github-pushed-secret-survives
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page lists other clones or forks, cached views reachable by commit hash, and pull requests that reference the commits. The source says "may still be accessible".

## bp-github-stage-by-name
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The same bullet goes on to say to use git add filename to stage files individually, in the section on avoiding accidental commits.

## ev-steinberger-commit-own-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The gist's bullet reads "Keep commits atomic: commit only the files you touched and list each path explicitly."

## ev-gitbutler-explicit-selection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The preceding sentence identifies the risk as "accidentally committing more than you meant to".

## pg-claude-force-push-blocked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Force push" is an item in the "Blocked by default" list for the auto mode classifier.

## pg-git-force-loses-commits
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in the --force option's description word for word.

## pg-github-blocks-force
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word.

## pg-codex-never-destructive
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word apart from bold and code formatting. The file is the prompt for one model, gpt-5.2-codex.

## pg-claude-discard-blocked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The item is in the "Blocked by default" list, with stash drop and stash clear named.

## pg-git-reset-hard
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence opens the --hard description; the claim keeps its "may" for untracked files.

## pg-git-clean-removes-untracked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: First sentence of the DESCRIPTION; the page adds that ignored files are removed only with -x.

## pg-codex-never-revert-others
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is in the gpt-5.2-codex prompt file word for word.

## bp-git-rebase-published
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The book gives it as the one-line rule under "The Perils of Rebasing".

## pg-claude-amend-blocked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The item is in the "Blocked by default" list; a separate item also covers amending a commit that has already been pushed.

## ks-force-with-lease
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are in the --force-with-lease description word for word.

## ks-force-if-includes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page adds that the option is a no-op without --force-with-lease, or when an explicit expected value is given; "also" in the claim fits that ancillary role.

## pg-git-lease-background-fetch
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence concerns the option supplied "without an expected value", and the next paragraph says the protection is "trivially defeated" by a background process updating refs.

## pg-claude-status-before-discard
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence continues that it shows the classifier whether staged, modified or untracked work is present.

## pg-git-clean-dry-run
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is the description of -n / --dry-run word for word.

## pg-github-protected-no-delete
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word, and the page also says "By default, you cannot delete a protected branch."

## pg-gitlab-protected-no-delete
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence says users with at least the Maintainer role can delete one from the UI or API, which the claim's "with git commands" leaves room for.

## ev-rules-need-enforcement
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence says CLAUDE.md is for guidelines, which Claude may decide do not apply. The source speaks of Claude; the claim says "the agent".

## ks-claude-deny-pattern-limits
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page's table repeats it: Bash(git push *) stops git push origin main but not git -C . push origin main.

## bp-git-worktree-remove-clean-only
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are in the remove command's description word for word.

## ev-mergify-force-loop
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote shows the forced loop; the article's opening gives the rest: "all 29 of my active worktrees were gone, along with every uncommitted change in them". The clean-up was the agent's own offer, which the user approved with "Yeah go ahead".

## pg-vscode-ignored-deleted
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page holds the sentence word for word and tells users to copy out ignored files they need before confirming cleanup.

## bp-github-delete-merged-branches
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word.

## bp-vscode-keep-until-validated
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page holds the sentence word for word; it is advice to the user, not a description of what VS Code does by itself.

## bp-vscode-commit-then-integrate
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word apart from a link on "merge the worktree branch".

## ks-codex-worktree-disk
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are in the "Worktree cleanup" section.

## bp-github-open-pr-delete-closes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word; the page also says to merge or close the pull request before deleting the branch.

## pg-git-branch-d-merged
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page gives -D as the shortcut for --delete --force, and says --force with -d allows deleting the branch "irrespective of its merged status".

## ks-git-cherry-equivalence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence says git-cherry therefore detects commits copied by git-cherry-pick, git-am or git-rebase.

## ks-delete-squashed-method
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The README's Details section holds it, with links and code formatting removed.

## ev-tob-gone-not-evidence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The table row holds both sentences word for word apart from code formatting.

## ev-tob-squash-d-refuses
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The preceding sentence supplies the rest: refusal is "the expected outcome for a squash-merged branch", because "git compares shas, and a squash produced a new one".

## ev-tob-confirm-deletion
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is the command's stated core principle, in bold.

## ev-tob-reflog-no-substitute
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The row answers the argument "It's recoverable from reflog" and ends "Recovery is not a substitute for evidence." That the reflog never held uncommitted changes is implied by the source, not stated in those words.

## pg-git-reflog-30-days
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the entry for gc.reflogExpireUnreachable; reachable entries default to 90 days.

## pg-git-branch-delete-reflog
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in the DESCRIPTION, about the -d and -D options.

## pg-github-restore-branch
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence opens the section on restoring a deleted branch.

## bp-github-squash-new-branch
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page goes on: "This can make merge conflicts more likely and can force you to resolve the same conflicts more than once."

## ks-claude-sweep-keeps-work
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is the first case in the list of worktrees the sweep leaves in place; the page adds that gitignored files do not count.

## ks-codex-snapshot-before-delete
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word, limited to Codex-managed worktrees as the claim is.

## pg-git-worktree-lock
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The preceding sentence covers pruning (it prevents the administrative files "from being pruned automatically"). The same page says move and remove will act on a locked worktree when --force is given twice.

## ks-claude-lock
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The claim drops the source's time limit. The sentence says concurrent cleanup can't remove the worktree "during the agent's first run, before any resume", so the protection is not stated for later runs.
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## ks-codex-retention-15
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says "You can change this limit or turn off automatic deletion in settings".

## ks-grok-retention-25
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the page word for word.
