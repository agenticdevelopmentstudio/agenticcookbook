# Write brief: task-breakdown

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown (existing topic, its current text in A/topics/task-breakdown/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- break-down-assign-and-prioritize-tasks: supported (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates)
- work-has-a-responsible-owner: supported (claims: nasa-ram-assigns-responsibility, prince2-work-package-assigns-products, asana-work-package-owner)
- breakdown-covers-all-scope: supported (claims: wbs-hundred-percent-rule, nasa-wbs-defines-all-work, nasa-wbs-includes-project-management)
- work-package-activities-add-up: supported (claims: wbs-activities-add-up)
- split-into-vertical-slices: supported (claims: split-vertically-not-by-layer, safe-story-vertical-slice, wbs-outcomes-not-actions)
- doers-size-their-tasks: supported (claims: developers-size-the-work, doers-estimate-their-tasks, decompose-to-one-day-or-less, developers-own-the-sprint-backlog)
- task-sized-hours-to-a-few-days: supported (claims: decompose-to-one-day-or-less, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches)
- split-large-estimates: supported (claims: linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall)
- split-unestimable-tasks: supported (claims: large-chunky-tasks-hide-design, linear-break-up-large-estimates)
- story-fits-one-iteration: supported (claims: stories-small-enough-for-an-iteration, pbi-done-within-one-sprint, stories-few-person-weeks)
- work-package-within-eighty-hours: supported (claims: wbs-eighty-hour-heuristic, asana-eight-eighty-rule)
- work-package-within-one-reporting-period: supported (claims: wbs-reporting-period-heuristic)
- tasks-specific-and-actionable: supported (claims: task-specific-enough-to-understand, linear-issue-clear-for-assignee)
- task-states-its-outcome: supported (claims: linear-task-defined-outcome)
- task-serves-its-story: supported (claims: smart-task-relevant)
- task-title-states-the-task: supported (claims: task-title-states-the-task)
- task-names-visible-action: supported (claims: next-action-physical-and-visible)
- task-has-done-test: supported (claims: task-has-a-done-test, kanban-define-started-and-finished, scrum-definition-of-done)
- done-test-is-pass-fail: supported (claims: acceptance-criteria-pass-fail, acceptance-criteria-measurable-not-vague)
- task-has-time-expectation: supported (claims: smart-task-time-boxed)
- started-task-has-one-owner: supported (claims: single-accountable-owner, assign-when-work-begins, github-assignees)
- backlog-is-kept-ordered: supported (claims: backlog-is-ordered, linear-priority-levels, github-priority-field)
- task-has-assignee-and-priority: contradicted (claims: task-has-assignee-and-priority-prior, assign-when-work-begins, pre-assigning-undermines-self-management, linear-priority-optional, single-accountable-owner, backlog-is-ordered)
- link-tasks-to-milestones: supported (claims: github-milestones-track-goal, github-milestones-group-issues, nasa-tasks-and-milestones-from-wbs, linear-issue-in-one-project, sprint-goal-links-the-work)
- task-milestone-must-exist: unsupported (claims: task-milestone-must-exist-prior)
- identify-blocked-tasks-and-blockers: supported (claims: daily-scrum-identifies-impediments, kanban-review-active-items, linear-relations-remove-blockers)
- mark-blocked-tasks: supported (claims: github-blocked-icon, jira-flag-marks-blocked, linear-relations-remove-blockers)
- remove-identified-blockers: supported (claims: kanban-unblock-blocked-work, scrum-master-removes-impediments, linear-relations-remove-blockers)
- blocker-links-the-blocking-item: supported (claims: trackers-record-blocked-by-links, github-define-blocked-by, jira-blocked-by-link, linear-relations-remove-blockers)
- blocker-states-reason: supported (claims: jira-flag-with-reason, blocker-note-states-reason)
- blocker-records-dates: supported (claims: blocker-note-records-dates)
- keep-resolved-blockers: supported (claims: keep-resolved-blockers-for-clustering)
- blocked-task-references-blocker: contradicted (claims: blocked-task-references-blocker-prior, github-define-blocked-by, jira-flag-with-reason, blocker-note-states-reason)
- tasks-do-not-overlap: new (claims: wbs-no-overlap, task-specific-enough-to-understand)
- defer-assignment-until-work-starts: new (claims: assign-when-work-begins, pre-assigning-undermines-self-management)
- blocker-names-whom-or-what-it-waits-on: new (claims: waiting-for-names-whom, trackers-record-blocked-by-links, blocker-note-states-reason)

Second-check corrections, refuted (criteria 3 applies to these claims):
- pre-assigning-undermines-self-management: refuted (quote-found yes, supports-claim partly); trust 60 -> 40; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **task-has-assignee-and-priority** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Cohn prefers delaying who works on a task until close to when the work begins, rather than allocating all tasks at sprint planning. (Mountain Goat Software; claim `assign-when-work-begins`)
  - from: Scrum.org: pre-assigning tasks undermines self-management and adaptability; let team members pull work when ready. (Scrum.org; claim `pre-assigning-undermines-self-management`)
  - from: Linear makes priority an optional property of an issue. (Linear Docs; claim `linear-priority-optional`)
  - from: Linear assigns each issue to a single person at a time, for clear ownership and responsibility. (Linear Docs; claim `single-accountable-owner`)
  - from: The Scrum Guide defines the Product Backlog as an ordered list. (scrumguides.org; claim `backlog-is-ordered`)
- **blocked-task-references-blocker** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitHub's best practices recommend clearly defining which issues are blocked by, or blocking, other issues. (GitHub Docs; claim `github-define-blocked-by`)
  - from: Jira lets a comment be added when flagging a work item, to give the reason, as an option rather than a requirement. (Atlassian Support; claim `jira-flag-with-reason`)
  - from: Magennis and Leopold: a common technique is to put a brief reason on the blocked work ticket. (InfoQ; claim `blocker-note-states-reason`)

## Leave out

- **task-milestone-must-exist** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "**task-milestone-must-exist**: A todo's milestone MUST pass this check: no todo is assigned to a nonexistent milestone (claim: task-milestone-must-exist-prior)"

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- lossless moved[1], moved[21], moved[27] ("hours to a couple of days" in the build line, the old break-down rule and the old size rule): not restored, now `revised`. `not-small-enough-is-the-pitfall` (DORA: features take "no more than a few days", and only over a week is too big) is cited by **task-sized-hours-to-a-few-days**, so a couple-of-days bound would forbid what a cited claim allows. `small-tasks-hours-to-days`, `decompose-to-one-day-or-less` and `dora-small-batches` give hours, so the range the claims support together is hours to a few days. The week-or-more limit and the breakdown of too-big items are kept.
- lossless moved[54] (DORA "hours to a couple of days"): not restored, now `revised`. The rationale gives DORA's figure as its claims state it: `dora-small-batches` (batches completed in hours) and `not-small-enough-is-the-pitfall` (no more than a few days, over a week too big). Spolsky's figure (`small-tasks-hours-to-days`) is still given as hours to a couple of days.
- lossless moved[16] ("the number the guideline settles on is an open question for the owner"): not restored as open, now `revised`. owner-list.md and routing.md list no split, slot or open question. `small-tasks-hours-to-days`, `decompose-to-one-day-or-less`, `not-small-enough-is-the-pitfall` and `dora-small-batches` together settle hours to a few days, and the rationale says so.
- lossless moved[18] ("GitLab's DRIs"): not restored, now `revised`. research.json has no source, claim or citation for GitLab or DRIs. Single ownership rests on `single-accountable-owner` and `github-assignees`, and choosing the owner when work begins rests on `assign-when-work-begins` and `pre-assigning-undermines-self-management`.
- lint suppress-unsupported-confidence (the rationale's "which leaves the owner no open question on it"): kept. The clause is what carries moved[16]'s content past the 80% overlap bar, and it is supported: owner-list.md records no open question, and the cited size claims settle the range.
- lint named-rules (multi-clause bullets in task-sized-hours-to-a-few-days, backlog-is-kept-ordered and blocked-task-references-blocker): not split. Each bullet requires one practice. The MAY in backlog-is-kept-ordered is the carve-out that `linear-priority-optional` and `backlog-is-ordered` support for an ordered backlog. Review round 3 passed these rules as written.
- lint citation-fit (`wbs-outcomes-not-actions` on split-into-vertical-slices): kept. The verdict in research.json names that claim as supporting the rule.
