# Write brief: agent-git-sessions

Today is 2026-12-30.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/implementing/source-control/agent-git-sessions (new topic)
Research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/implementing/source-control/agent-git-sessions/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/routing.md (what the rules settled; below).
cookbook-project, run exactly as: /Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions <command>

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

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/docs/grow-cookbook/areas/implementing/source-control/topics/agent-git-sessions/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-agent-git-sessions/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookbook-project guidelines roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookbook-project check` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (one line that says what the new text covers and when it applies, with no size limit: cookbook-project cuts it at 1,024 characters), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookbook-project guidelines bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- one-worktree-per-session: new (claims: bp-anthropic-own-checkout, bp-vscode-worktree-per-task, ev-openai-live-tasks-same-files, ev-arxiv-reset-shared-checkout, ks-git-linked-worktree-one-branch)
- share-checkout-only-for-shared-edits: new (claims: bp-vscode-share-when-edits-shared)
- separate-clone-for-submodules: new (claims: ks-git-submodules-not-recommended, ks-git-shared-config)
- set-up-worktree-before-use: new (claims: ks-claude-worktree-fresh-checkout, ks-vscode-ignored-absent, ks-grok-no-symlinked-deps)
- separate-runtime-resources: new (claims: ks-vscode-shared-ports-databases)
- no-stash-across-worktrees: new (claims: ks-git-shared-refs, ks-git-stash-ref)
- start-from-clean-status: new (claims: bp-codex-clean-before-delegating, ks-aider-dirty-files)
- commit-small-and-often: new (claims: bp-codex-commit-frequently, ks-aider-commit-each-edit, ev-progit-never-committed, ev-checkpoints-not-vcs, ev-arxiv-discard-uncommitted)
- push-before-session-ends: new (claims: bp-claude-push-before-leaving, ks-grok-cleanup-ignores-status)
- commit-and-push-permission: slot (claims: ks-codex-no-commit-unasked, ks-aider-commit-each-edit, ks-claude-push-allowed-default)
- push-to-own-branch-only: new (claims: pg-copilot-single-branch)
- account-for-ci-on-unfinished-push: new (claims: pg-github-push-triggers, pg-gitlab-ci-skip, pg-copilot-workflows-wait)
- no-secrets-in-pushed-work: new (claims: bp-github-revoke-secret-first, bp-github-pushed-secret-survives, bp-github-stage-by-name)
- stage-only-own-files: new (claims: bp-github-stage-by-name, ev-steinberger-commit-own-files, ev-gitbutler-explicit-selection)
- no-force-push-without-permission: new (claims: pg-claude-force-push-blocked, pg-git-force-loses-commits, pg-github-blocks-force)
- no-destructive-command-without-permission: new (claims: pg-codex-never-destructive, pg-claude-discard-blocked, pg-git-reset-hard, pg-git-clean-removes-untracked, ev-arxiv-discard-uncommitted)
- leave-changes-of-others: new (claims: pg-codex-never-revert-others)
- no-rewrite-of-shared-commits: new (claims: bp-git-rebase-published, pg-claude-amend-blocked)
- lease-when-force-is-approved: new (claims: ks-force-with-lease, ks-force-if-includes, pg-git-lease-background-fetch)
- check-before-discarding: new (claims: pg-claude-status-before-discard, pg-git-clean-dry-run)
- protect-branches-on-the-host: new (claims: pg-github-blocks-force, pg-github-protected-no-delete, pg-gitlab-protected-no-delete)
- enforce-git-limits-outside-the-prompt: new (claims: ev-rules-need-enforcement, ks-claude-deny-pattern-limits)
- remove-worktree-without-force: new (claims: bp-git-worktree-remove-clean-only, ev-mergify-force-loop)
- save-ignored-files-before-removal: new (claims: pg-vscode-ignored-deleted)
- clean-up-after-landing: new (claims: bp-github-delete-merged-branches, bp-vscode-keep-until-validated, bp-vscode-commit-then-integrate, ks-codex-worktree-disk, bp-github-open-pr-delete-closes)
- prove-landed-before-deleting: new (claims: pg-git-branch-d-merged, ks-git-cherry-equivalence, ks-delete-squashed-method, ev-tob-gone-not-evidence, ev-tob-squash-d-refuses)
- confirm-deletions-by-name: new (claims: ev-tob-confirm-deletion, ev-mergify-force-loop)
- recovery-is-not-a-reason-to-delete: new (claims: ev-tob-reflog-no-substitute, pg-git-reflog-30-days, pg-git-branch-delete-reflog, pg-github-restore-branch)
- new-branch-after-squash-merge: new (claims: bp-github-squash-new-branch)
- automatic-cleanup-spares-unlanded-work: new (claims: ks-claude-sweep-keeps-work, ks-codex-snapshot-before-delete, ks-grok-cleanup-ignores-status)
- lock-worktree-in-use: new (claims: pg-git-worktree-lock, ks-claude-lock)
- worktree-retention: slot (claims: ks-codex-retention-15, ks-grok-retention-25, ks-codex-worktree-disk)

Second-check corrections, refuted (criteria 3 applies to these claims):
- ks-git-linked-worktree-one-branch: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST
- ks-git-submodules-not-recommended: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- ks-vscode-ignored-absent: refuted (quote-found yes, supports-claim partly); trust 86 -> 66; a rule citing it cannot carry MUST
- ks-git-stash-ref: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST
- ks-claude-lock: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **commit-and-push-permission** (slot `commit-and-push-permission`): declare `commit-and-push-permission` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Codex's default instructions tell the agent not to commit or create branches unless asked. (OpenAI (openai/codex repository); claim `ks-codex-no-commit-unasked`)
  - from: Aider commits every edit it makes, so each can be reviewed or undone. (Aider documentation; claim `ks-aider-commit-each-edit`)
  - from: Claude Code's auto mode lets the agent push to branches of the working repository without a prompt, except branches named as deploy targets. (Anthropic (Claude Code Docs); claim `ks-claude-push-allowed-default`)
- **worktree-retention** (slot `worktree-retention`): declare `worktree-retention` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Codex keeps the 15 most recent managed worktrees by default, and the limit can be changed. (OpenAI (Codex documentation); claim `ks-codex-retention-15`)
  - from: Grok Build's default cap is 25 worktrees per machine. (Grok Build documentation (docs.grok.com; cursor.com/docs/configuration/worktrees redirects here); claim `ks-grok-retention-25`)
  - from: Worktrees cost disk space because each holds its own files, dependencies and build caches. (OpenAI (Codex documentation); claim `ks-codex-worktree-disk`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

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

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none
