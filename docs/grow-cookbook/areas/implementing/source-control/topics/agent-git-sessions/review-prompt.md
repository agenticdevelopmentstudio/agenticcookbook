You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-30. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/implementing/source-control/agent-git-sessions/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/implementing/source-control/agent-git-sessions/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/diff-2.md (the diff from the previous draft).

Run cookbook-project exactly as `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions <command>`: for example
`/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions guidelines roles check cookbook/guidelines/implementing/source-control/agent-git-sessions`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (one line that says what the
   new text covers and when it applies, as conventions.md has it), `tags`,
   `platforms` and `related` to match the new guideline. The summary has no
   size limit (cookbook-project cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookbook-project guidelines bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

The findings still open, to rule on:
- R1.1: `rules.md`, `no-force-push-without-permission`: the MUST NOT outruns its claims. `pg-git-force-loses-commits` says "use it with care"; `pg-claude-force-push-blocked` is one tool's default in one mode; `pg-github-blocks-force` covers protected branches only. No cited source prohibits a force push in words, and the rule covers every branch, every agent and leased pushes. `rationale.md` (Strength) admits that no vendor states the duty to ask. By `strength-follows-evidence`, a tool convention gives SHOULD, and `no-rewrite-of-shared-commits` is already SHOULD NOT on the same kind of evidence (`pg-claude-amend-blocked`, from the same blocked-by-default list). I checked the other three MUST NOTs: `no-destructive-command-without-permission` and `leave-changes-of-others` each cite a vendor's worded prohibition, and `no-secrets-in-pushed-work` is labelled a safety duty, so this is the only instance. Fix: make it SHOULD NOT and carry that through `intro.md`, `rationale.md` and `a-complete-review-must-establish.md` (move it into the SHOULD line of its group); or, if it is meant as a safety duty, label it as one in the rule, as `no-secrets-in-pushed-work` is, and say so in the rationale.
- R1.2: `examples.md`, "An approved force push that fails if someone else has pushed in the meantime": the example does not do what it says. `expected=$(git rev-parse origin/feature/search)` is read on the line before the push, so any fetch since the agent last looked has already moved it, and the lease then matches the other person's commit. I ran this sequence in a scratch repository, with a second clone pushing and then a fetch in the first: the push succeeded and dropped the other commit. This is the bare lease's weakness (`pg-git-lease-background-fetch`) that `lease-when-force-is-approved` exists to avoid, and the comment "the tip the agent last reviewed" is not true of the command. Fix: record the expected commit when the remote tip is reviewed, before the rewrite, and show the rewrite between that line and the push; or use `--force-with-lease --force-if-includes`.
- R1.3: `rules.md`, `clean-up-after-landing`: "and not before" forbids what other parts of the guideline allow, and the claims do not carry it for abandoned work. `automatic-cleanup-spares-unlanded-work` lets an unlanded worktree be removed after a snapshot, the `worktree-retention` slot has the oldest worktrees cleaned up at the limit whether or not they landed, and `bp-github-delete-merged-branches` covers "merged or closed work". As written, a rejected or abandoned branch can never be removed, even when the user asks. The same overstatement is in `intro.md` ("remove a worktree or branch only when its work is shown to have landed") and in the `summary` in `artifact.json` ("removed only once the work is shown to have landed"). The `clean-up-after-landing` line of `a-build-must-establish.md` ("neither remains after that") also fails a session whose user declined the deletion under `confirm-deletions-by-name`. Fix: keep the rule to removing landed work after the combined result is checked; state that unlanded work is removed only when the user asks for it by name or the clean-up tool has saved a snapshot; and match the intro, the summary and the bar line.
- R1.4: `rules.md`, `start-from-clean-status`: it has the agent see changes already in the checkout "committed separately" without naming a permission. Those changes belong to the user or to another live session. The rules beside it, `commit-small-and-often` and `push-before-session-ends`, both defer to `commit-and-push-permission`; this one does not, and that slot's values ("every edit, each finished increment") describe the agent's own work, so no setting covers committing someone else's. The same gap is in `running-a-session-from-start-to-clean-up.md` step 1 ("they go in a commit of their own before the agent edits those files") and in `commit-before-integrating`, which also asks for commits without naming the setting. Fix: have the agent ask the owner of the existing changes before committing them, unless the team's setting covers it; say in the slot whether it covers changes the agent did not make; and name the setting in `commit-before-integrating`.
- R1.5: `rules.md`, `check-before-discarding`: the checks it names cannot show what `git stash drop` or `git stash clear` would lose, though `no-destructive-command-without-permission` lists both as discarding commands. `git status` reports the working tree, not the contents of a stash (confirmed: after a stash it prints nothing). An agent could keep this rule and its line in `a-build-must-establish.md` and still discard a stash unseen. Fix: limit the `git status` check to commands that discard working-tree changes, state that for a stash the entry itself is looked at first, and correct the bar line to match.
- R1.6: `rules.md`, `push-before-session-ends` and `commit-small-and-often`, with `intro.md`: they conflict with a neighbour the intro sends the reader to, and nothing resolves it. `adc.guideline.implementing.code-quality.atomic-commits` says the build MUST pass and existing tests MUST still pass before committing. This guideline asks for unfinished work to be committed and pushed before a session ends. When that work does not build, an agent keeping both must leave it uncommitted, which is the loss this guideline is meant to prevent. Fix here: say what the agent does with work worth keeping that does not pass (for example, tell the user and ask) and name the conflict in the rationale. For the orchestrator, sibling `atomic-commits`: `must-pass-build-and-tests-before-commit` needs a carve-out for saving work on a session's own branch. The same class, sibling `adc.guideline.implementing.security.agent-guardrails`: `human-in-the-loop` makes confirmation of deletes a MUST, while `confirm-deletions-by-name` is a SHOULD here; the strength here matches its claims, so the overlap is that sibling's to scope.
- R1.7: `rationale.md`, Pushing: "practitioners report that agents, which change many files quickly, make those accidents more likely" overstates the evidence. Only `ev-gitbutler-explicit-selection` says this, and research.json records it as uncorroborated, from a "vendor blog with a product to sell; reasoning, not data". `ev-steinberger-commit-own-files` gives a rule, not a report about likelihood. Fix: attribute it to one vendor's argument.
- R1.8: `rules.md` and `rationale.md`, `push-to-own-branch-only`: the evidence against the rule is not disclosed. The rationale says only that it "rests on one host's limit on its own agent", but `ks-claude-push-allowed-default` records that Claude Code's auto mode allows pushes to any branch of the repository, the default branch included. The rationale mentions this only as allowing "pushes". The rule also has no exception for a push the user asks for, unlike the neighbouring rules, so a merge made locally, which `commit-before-integrating` allows, cannot be pushed to its target branch. Fix: state the opposite default in the rationale, and add "unless the user asks for another branch" to the rule.
- R1.9: `rules.md`, separate requirements bundled in one rule (`must-not-bundle-behaviors-into-one-requirement`, `one-requirement-per-rule`), so that one half can be kept and the other broken: `set-up-worktree-before-use` (supply the ignored files before building; do not symlink dependencies), `start-from-clean-status` (work on a feature branch; start with a clean status; commit existing changes separately), `commit-small-and-often` (commit in increments; do not rely on checkpoints) and `account-for-ci-on-unfinished-push` (find out whether CI starts; hold or skip unwanted runs). Fix: split out each part that has its own claim and can be tested alone, with its own line in `a-build-must-establish.md`, or reduce the rule to the one outcome it requires.
- R1.10: `a-build-must-establish.md`, `leave-changes-of-others`: the line asks for more than the rule. The rule forbids the agent to revert others' changes; the line requires every such change to be "still there", which fails when the user or another session removed its own change. Fix: "the session reverted no change it did not make, or the user explicitly asked for it".

1. Rule on every open finding above, in `## Rulings`, one line each:
   `- <id>: fixed|disputed-accepted|routed|open — <reason>`.
   - `fixed`: the change resolves it.
   - `disputed-accepted`: the author disputed it in disputes.md and is
     right. A dispute you reject is `open`, with why.
   - `routed`: the finding belongs to a named sibling topic and was recorded
     in that sibling's write-brief.md if it has not passed stage 4, or in its
     integrate.md if it has. Name the sibling in the reason.
   - `open`: it still stands.
2. Raise a new finding only on text the diff shows changed this round, or for
   a factual error against a cited claim (name the claim). Nothing else is
   reviewed again.
3. Never ask to reverse a fix an earlier round asked for unless you cite the
   claim that makes that fix wrong.
A new finding names every instance of its class in the changed text. A rule
returned to its team (left out) and the choice on a real split are never
findings (criteria 5); an unmerged overlap and a merge above the lower
strength are.

Then lint the artifact, `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions guidelines lint cookbook/guidelines/implementing/source-control/agent-git-sessions`, and include its
result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/review.md:
- `# Review: agent-git-sessions`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the lint's result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.
