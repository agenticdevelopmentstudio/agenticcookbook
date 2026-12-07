# Write brief: task-breakdown

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, **task-sized-hours-to-a-few-days**, and every place that repeats its bound: the rule's text sets the bound at "hours to a couple of days", which is narrower than the rule's own name ("a few days"), than research.md's summary ("to pieces of hours to a few days") and than the DORA claim it cites (`not-small-enough-is-the-pitfall`: "individual features take no more than a few days to develop"); only Spolsky's 2 to 16 hours gives "a couple of days". The rationale then misattributes the narrower figure to DORA. Every instance: (1) `rules.md` task-sized-hours-to-a-few-days, "small enough to finish in hours to a couple of days"; (2) `a-build-must-establish.md` line `task-sized-hours-to-a-few-days`, "too big to finish in hours to a couple of days"; (3) `a-complete-review-must-establish.md` bullet 4, "too big for hours to a couple of days"; (4) `what-a-reviewer-looks-for.md` bullet 6, "too big to finish in hours to a couple of days"; (5) `rationale.md` paragraph 2, "DORA and Spolsky independently give hours to a couple of days" and "settles on the sources' range of hours to a couple of days". Fix: write the bound as "hours to a few days" in (1) to (4), the range the cited claims jointly support and the rule's name states (Scrum's one day or less and Spolsky's 2 to 16 hours fall inside it; DORA's week stays the outer limit), and in (5) attribute the figures correctly: Spolsky 2 to 16 hours, DORA no more than a few days, both with a week as too big, so the sources' range is hours to a few days.
- R1.2: Sibling `issue-tracking` (routed there, criteria 7): its rule **every-issue-has-one-owner** ("Each issue SHOULD be assigned to exactly one person at all times until it is closed", claim `issue-has-one-owner`, a Spolsky quote about bugs) contradicts this guideline's **defer-assignment-until-work-starts** and its how-to step 6 ("A task still waiting in the backlog has no assignee yet") for any task tracked as an issue, as this guideline's own GitHub sub-issue and Linear examples are; task-breakdown's research contradicted the very practice of assigning every todo up front. Cookbook-compliance `must-not-contradict-applicable-guidelines` / `must-satisfy-all-applicable-guidelines-together`. Fix (in issue-tracking): narrow **every-issue-has-one-owner** to what its claim supports, a defect or bug report, or carve out a backlog task not yet started, linking to [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a); task-breakdown's text needs no change for this one.

## Lost sentences in the draft before round 2

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json (a `moved` or `follows` entry, or, for a deliberate drop, a `dropped` entry whose reason names its evidence).

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is a `dropped` entry whose reason names the claims that refute it or leave it unsupported, never added uncovered.

- "DORA and Spolsky independently give hours to a couple of days, with a week as too big; the Scrum Guide says decomposition into items of one day or less is often done; SAFe and INVEST bound stories at an iteration; the WBS 80-hour rule bounds a work package, which is coarser than a task."

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`task-sized-hours-to-a-few-days`: every task fits in hours to a couple of days, and none is a week or more." (moved to ['task-sized-hours-to-a-few-days', 'a-build-must-establish']): judged fail by independent judge (opus): The size bound is loosened: the old sentence bounds a task at hours to a couple of days, while task-sized-hours-to-a-few-days and every part (a-build-must-establish, a-complete-review-must-establish, what-a-reviewer-looks-for, rationale) now say hours to a few days; no rule or part of this artifact carries the couple-of-days bound. The week-or-more limit is kept.
- L2.2: Lossless failure: "The NASA WBS Handbook defines all of a project's work as a product-oriented structure and ties responsibility for it to organisations through a Responsibility Assignment Matrix." (moved to ['rationale', 'breakdown-covers-all-scope', 'work-has-a-responsible-owner']): judged fail by independent judge (opus): The rationale keeps the product-oriented WBS and responsibility tied to organisations, but the mechanism named, a Responsibility Assignment Matrix, is lost: the rationale now says by integrating the WBS with the organisational structure, and no rule or part of this artifact mentions a RAM.
- L2.3: Lossless failure: "DORA and Spolsky independently give hours to a couple of days, with a week as too big; the Scrum Guide says decomposition into items of one day or less is often done; SAFe and INVEST bound stories at an iteration; the WBS 80-hour rule bounds a work package, which is coarser than a task." (moved to ['rationale']): judged fail by independent judge (opus): Scrum Guide, SAFe/INVEST and WBS 80-hour bounds and the week-too-big point are kept, but the statement that DORA and Spolsky independently give hours to a couple of days is not: the rationale now gives Spolsky 2 to 16 hours and DORA a few days, and no rule or part carries a couple-of-days bound or the word independently.
- L2.4: Lossless failure: "The sources agree on "small" but not on one number, so the size rules are SHOULDs, and the number the guideline settles on is an open question for the owner." (moved to ['rationale', 'task-sized-hours-to-a-few-days']): judged fail by independent judge (opus): The rationale keeps that sources agree on small but not one number, so the size rules are SHOULDs; lost is that the number is an open question for the owner: the rationale now settles it at hours to a few days, and no rule or part carries the open question.
- L2.5: Lossless failure: "One owner per piece of work comes from Linear and GitLab's DRIs; Cohn and Scrum.org advise choosing the owner when the work begins." (moved to ['rationale', 'started-task-has-one-owner', 'defer-assignment-until-work-starts']): judged fail by independent judge (opus): Cohn and Scrum.org advising choosing the owner when work begins is kept, but the GitLab DRI source for one owner is lost, and one owner per piece of work is narrowed to one owner per started task; started-task-has-one-owner covers only started tasks, work-has-a-responsible-owner asks for a person or team, not one owner, and no rule or part mentions GitLab's DRIs.
- L2.6: Lossless failure: "**break-down-assign-and-prioritize-tasks**: Planning SHOULD break each backlog item too big to finish in hours to a couple of days into smaller tasks. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-sub-issues-break-down-work)" (moved to ['task-sized-hours-to-a-few-days']): judged fail by independent judge (opus): The size bound is loosened: the old sentence bounds a task at hours to a couple of days, while task-sized-hours-to-a-few-days and every part (a-build-must-establish, a-complete-review-must-establish, what-a-reviewer-looks-for, rationale) now say hours to a few days; no rule or part of this artifact carries the couple-of-days bound. The breakdown at planning is kept (now planning or refinement).
- L2.7: Lossless failure: "**task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a couple of days; a task of a week or more has not been broken down enough. (claims: small-tasks-hours-to-days, decompose-to-one-day-or-less, not-small-enough-is-the-pitfall)" (moved to ['task-sized-hours-to-a-few-days']): judged fail by independent judge (opus): The size bound is loosened: the old sentence bounds a task at hours to a couple of days, while task-sized-hours-to-a-few-days and every part (a-build-must-establish, a-complete-review-must-establish, what-a-reviewer-looks-for, rationale) now say hours to a few days; no rule or part of this artifact carries the couple-of-days bound. The week-or-more limit is kept.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.1: The couple-of-days bound is not restored because round 1's accepted finding R1.1 replaced it: the rule cites `not-small-enough-is-the-pitfall` (DORA: "individual features take no more than a few days to develop", only "longer than a week" is too big), so a bound of a couple of days would forbid what a cited claim allows. Only `small-tasks-hours-to-days` (Spolsky, 2 to 16 hours) gives a couple of days. The rule's own name, research.md ("hours to a few days") and the claims together support hours to a few days. The rationale still gives Spolsky's 2 to 16 hours as hours to a couple of days. The week-or-more limit is kept, as the judge notes.
- L2.6: Same evidence as L2.1: the couple-of-days bound was replaced by R1.1 because `not-small-enough-is-the-pitfall` puts the limit at a few days. The breakdown of each too-big backlog item into smaller tasks at planning is carried in **task-sized-hours-to-a-few-days**, at SHOULD.
- L2.7: Same evidence as L2.1: R1.1 replaced "hours to a couple of days" with "hours to a few days" because `not-small-enough-is-the-pitfall` allows a few days and the rule cites it. The week-or-more limit and "has not been broken down enough" are kept in **task-sized-hours-to-a-few-days**.
- L2.3: Restored in the rationale: the word "independently", Spolsky's figure as hours to a couple of days, and the week as too big. What is not restored is the claim that DORA gives hours to a couple of days. That attribution is false by `not-small-enough-is-the-pitfall`, whose quote says "no more than a few days", and R1.1 found it to be a misattribution. The rationale attributes each figure to its own source.
- L2.4: Restored in the rationale: the sources agree on "small" but not on one number, so the size rules are SHOULDs. What is not restored is that the number "is an open question for the owner". That clause describes the guideline's own process, not a practice, and it no longer holds: owner-list.md lists no real splits and no open questions, and routing.md lists no slots. R1.1 then fixed the range as the one the cited claims jointly support.
- L2.5: Restored in the rationale: one owner per piece of work comes from Linear (`single-accountable-owner`), and Cohn and Scrum.org advise choosing the owner when the work begins. What is not restored is "GitLab's DRIs". research.json has no claim, citation or source naming GitLab or a directly responsible individual, so the attribution rests on no researched source.

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "`task-sized-hours-to-a-few-days`: every task fits in hours to a couple of days, and none is a week or more." (moved to ['task-sized-hours-to-a-few-days', 'a-build-must-establish']): judged fail by independent judge (opus): The size bound is loosened: the old sentence bounds a task at hours to a couple of days, while task-sized-hours-to-a-few-days and every part (a-build-must-establish, a-complete-review-must-establish, what-a-reviewer-looks-for, rationale) now say hours to a few days; no rule or part of this artifact carries the couple-of-days bound. The week-or-more limit is kept.
- L3.2: Lossless failure: "DORA and Spolsky independently give hours to a couple of days, with a week as too big; the Scrum Guide says decomposition into items of one day or less is often done; SAFe and INVEST bound stories at an iteration; the WBS 80-hour rule bounds a work package, which is coarser than a task." (moved to ['rationale']): judged fail by independent judge (opus): Kept: Spolsky and DORA independently, a week as too big, Spolsky's hours to a couple of days, the Scrum Guide's one day or less, SAFe/INVEST at an iteration and the WBS 80-hour bound. Lost: that DORA gives hours to a couple of days; the rationale now gives DORA no more than a few days (as its quote says), and no rule or part carries a couple-of-days bound for DORA.
- L3.3: Lossless failure: "The sources agree on "small" but not on one number, so the size rules are SHOULDs, and the number the guideline settles on is an open question for the owner." (moved to ['rationale', 'task-sized-hours-to-a-few-days']): ['rationale', 'task-sized-hours-to-a-few-days'] holds 73% of its content words; at least 80% needed
- L3.4: Lossless failure: "One owner per piece of work comes from Linear and GitLab's DRIs; Cohn and Scrum.org advise choosing the owner when the work begins." (moved to ['rationale', 'started-task-has-one-owner', 'defer-assignment-until-work-starts']): judged fail by independent judge (opus): The rationale keeps one owner per piece of work from Linear and Cohn and Scrum.org advising choosing the owner when work begins, but GitLab's DRIs as a source of single ownership is lost; no rule or part of this artifact mentions GitLab or DRIs (its reference line is dropped as unsupported).
- L3.5: Lossless failure: "**break-down-assign-and-prioritize-tasks**: Planning SHOULD break each backlog item too big to finish in hours to a couple of days into smaller tasks. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-sub-issues-break-down-work)" (moved to ['task-sized-hours-to-a-few-days']): judged fail by independent judge (opus): The size bound is loosened: the old sentence bounds a task at hours to a couple of days, while task-sized-hours-to-a-few-days and every part (a-build-must-establish, a-complete-review-must-establish, what-a-reviewer-looks-for, rationale) now say hours to a few days; no rule or part of this artifact carries the couple-of-days bound. The breakdown at planning is kept (now planning or refinement).
- L3.6: Lossless failure: "**task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a couple of days; a task of a week or more has not been broken down enough. (claims: small-tasks-hours-to-days, decompose-to-one-day-or-less, not-small-enough-is-the-pitfall)" (moved to ['task-sized-hours-to-a-few-days']): judged fail by independent judge (opus): The size bound is loosened: the old sentence bounds a task at hours to a couple of days, while task-sized-hours-to-a-few-days and every part (a-build-must-establish, a-complete-review-must-establish, what-a-reviewer-looks-for, rationale) now say hours to a few days; no rule or part of this artifact carries the couple-of-days bound. The week-or-more limit is kept.
