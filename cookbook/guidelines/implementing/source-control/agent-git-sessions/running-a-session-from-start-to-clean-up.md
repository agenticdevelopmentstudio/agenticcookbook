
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

