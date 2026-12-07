You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/task-breakdown`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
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
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

The findings still open, to rule on:
- R1.1: rules.md, `break-down-assign-and-prioritize-tasks`, `task-sized-hours-to-a-few-days` and `split-large-estimates` (criterion 5, unmerged overlap): all three require the same practice. Work bigger than hours to a couple of days, or estimated at a week or more, is split into smaller tasks. `break-down-assign-and-prioritize-tasks` says to "break each backlog item too big to finish in hours to a couple of days into smaller tasks". `task-sized-hours-to-a-few-days` says that "a task of a week or more has not been broken down enough". `split-large-estimates` says that "a task estimated at a week or more SHOULD be broken into smaller tasks". All three are SHOULD and cite overlapping claims (`small-tasks-hours-to-days`, `not-small-enough-is-the-pitfall`, `linear-break-up-large-estimates`, `decompose-to-one-day-or-less`). The name `break-down-assign-and-prioritize-tasks` also promises assigning and prioritising, and the rule requires neither (rule-ownership-and-strength `overpromising-name-renamed-with-alias`). Fix: merge the three into one SHOULD rule, for example `task-sized-hours-to-a-few-days`. It should say that work too big to finish in hours to a couple of days, including anything estimated at a week or more, is broken into smaller tasks. It should cite the union of the three rules' claims in one citation. Map `break-down-assign-and-prioritize-tasks` and `split-large-estimates` to the survivor in renames.json and in artifact.json `rule_aliases`. Then collapse their lines in `## A build must establish` into the survivor's one line, and update `## What a reviewer looks for` and `## A complete review must establish` to match.
- R1.2: rules.md, `blocked-task-references-blocker` and `blocker-states-reason` (criterion 5, unmerged overlap): both require the same practice, a brief statement on the blocked task of what blocks it. `blocked-task-references-blocker` says it "SHOULD clearly define what blocks it: the someone or something else it is waiting on", citing `blocker-note-states-reason` and `jira-flag-with-reason`. `blocker-states-reason` says it "SHOULD carry, on the item itself, a brief note with enough text to name the cause of the block", citing the same two claims. The how-to (`handling-a-blocked-task` step 4, "Add a brief note on the task naming the cause and whom or what it waits on") already treats them as one step. `blocker-links-the-blocking-item` is the narrower carve-out (the blocker is a tracked item, so it is recorded as a "blocked by" link), and it stays as its own rule. Fix: merge `blocker-states-reason` into `blocked-task-references-blocker` at SHOULD. The merged rule requires a brief note on the task that names the cause and whom or what it waits on, and it cites the union of their claims. Map `blocker-states-reason` to `blocked-task-references-blocker` in renames.json and in `rule_aliases`. Then drop its build-bar line, and merge its wording in the reviewer-focus and review-bar parts.
- R1.3: artifact.json `related` and intro.md (criterion 6; cross-recipe-consistency): the intro says that "milestones themselves and the general record-linking convention are covered elsewhere", but `related` lists only `steel-thread-first` and `spec-driven-development`. The sibling topics the text defers to, and those whose rules the blocker rules parallel, are missing. They are `milestone-scheduling` (023d4c91-d797-4e82-880c-a4ad7906a54a), `project-record-linking` (23e55c7c-c16e-40d1-88a0-4b51148d2660; its `blocked-record-names-its-blocker` matches `blocker-links-the-blocking-item`) and `dependency-tracking` (3f978ba7-c8c1-4b53-8fda-12e5a6966b75; its `record-blocker-reason` and `keep-resolved-dependency-blockers` parallel `blocker-states-reason` and `keep-resolved-blockers`). Fix: add the three UUIDs to `related`, and name each in the intro's "covered elsewhere" sentence as a `[rdid](cookbook:<uuid>)` link (rule-ownership-and-strength `one-home-per-concept`).
- R1.4: breaking-work-into-tasks.md step 6 (cross-recipe-consistency, `same-wording-same-provision`): "A todo still waiting in the backlog" uses "todo", a word from the old team text. The rest of the guideline, including the rule this step implements (`defer-assignment-until-work-starts`), says "task". Fix: write "A task still waiting in the backlog".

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/review.md:
- `# Review: task-breakdown`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the /lint-artifact result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.
