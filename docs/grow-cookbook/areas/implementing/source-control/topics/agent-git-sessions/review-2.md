# Review: agent-git-sessions

## Findings

none

## Checked

- Citations, by script: all 43 rules end with one citation; every cited id exists in research.json and is named by a verdict; every claim is cited by at least one rule; no `-prior` claim is cited; every verdict still has its rule under its own name, so no renames.json is needed.
- Bars, by script: the build bar has one line for each of the 43 rules, in the rules' order; the review bar names every rule. `roles check` reports `ok: true` with no findings.
- New and split rules against their claims' quotes: `no-symlinked-dependencies`, `work-on-feature-branch`, `commit-existing-changes-separately`, `no-checkpoints-in-place-of-commits`, `ask-about-work-that-does-not-pass`, `no-amend-of-other-commits`, `cover-what-a-deny-rule-misses` and `keep-unlanded-work-unless-asked` are all SHOULD or SHOULD NOT and follow from what they cite. The rationale says so where a step is inferred: asking about work that does not pass, and reading a stash entry first.
- Strength: three MUST NOT rules remain, two on a vendor's worded prohibition and one labelled as a safety duty. The intro, the rationale and the review bar say the same.
- Examples, run in a scratch repository: with the tip recorded before the rewrite, a push by a second clone followed by a fetch in the first left the lease refusing (`stale info`); with the remote unchanged the push went through. `git stash show -p --include-untracked` showed both the tracked and the untracked content of an entry while `git status --short` printed nothing.
- Unlanded work: the summary, intro, `clean-up-after-landing`, `keep-unlanded-work-unless-asked`, `automatic-cleanup-spares-unlanded-work`, the `worktree-retention` slot and how-to step 7 agree with each other.
- Slots: both are still declared and named by their rules, and no rule fixes a value. The rules that depend on `commit-and-push-permission` are the ones the review bar lists for it.

## Rulings

- R1.1: fixed — the rule is SHOULD NOT; the intro, the rationale (Strength) and the review bar's SHOULD line for the group follow it.
- R1.2: fixed — the expected commit is recorded and reviewed before the rebase, and the push uses it afterwards; run in a scratch repository, the push is refused after another clone's push and a fetch.
- R1.3: fixed — "and not before" is gone; `keep-unlanded-work-unless-asked` allows removal the user asks for by name and leaves tool clean-up to its own rule; the summary, intro and bar line match, and the bar allows for a removal the user did not confirm.
- R1.4: fixed — `commit-existing-changes-separately` needs the owner's agreement or a setting that covers such changes, the slot states whether it does, how-to step 1 asks first, and `commit-before-integrating` names the setting.
- R1.5: fixed — `git status` is limited to working-tree changes, each stash entry is read before a drop or clear, and the bar line and an example match.
- R1.6: fixed — `ask-about-work-that-does-not-pass` has the agent tell the user and ask, and the rationale names the conflict with atomic-commits; the sibling halves are recorded in the write-brief.md of `atomic-commits` and of `agent-guardrails`.
- R1.7: fixed — the likelihood claim is attributed to one vendor whose product addresses the problem, as reasoning and not data.
- R1.8: fixed — the rationale states Claude Code's opposite default, the default branch included, and the rule and its bar line except a branch the user asks for.
- R1.9: fixed — the first three rules are split, each part with its own claim and bar line, and `account-for-ci-on-unfinished-push` is reduced to one outcome; `no-rewrite-of-shared-commits` and `enforce-git-limits-outside-the-prompt` were split the same way.
- R1.10: fixed — the bar line now reads "the session reverted no change it did not make, or the user explicitly asked for it".

## Lint

`cookbook-project guidelines lint`: "adc.guideline.implementing.source-control.agent-git-sessions: no formatting problem", exit 0. No errors and no warnings.

lint: clean

verdict: pass
