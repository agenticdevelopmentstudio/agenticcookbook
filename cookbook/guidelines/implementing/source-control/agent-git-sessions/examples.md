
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

