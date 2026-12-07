# Write brief: milestone-scheduling

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling (existing topic, its current text in A/topics/milestone-scheduling/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/renames.json,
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
- define-and-sequence-milestones: supported (claims: sequence-with-logic, milestones-are-zero-duration-key-events, github-milestones-due-date-progress, github-projects-roadmap-dates, linear-milestones-optional-date, linear-project-dependencies, jira-plan-dependencies, safe-roadmap-commit-near-forecast-far)
- track-milestone-progress: supported (claims: github-milestones-due-date-progress, linear-milestones-optional-date, safe-roadmap-commit-near-forecast-far)
- milestone-marks-a-key-event: supported (claims: milestones-are-zero-duration-key-events)
- schedule-has-start-and-finish-milestones: supported (claims: start-and-finish-milestones, sequence-with-logic)
- work-is-not-a-milestone: supported (claims: work-as-milestones-cannot-forecast, milestones-are-zero-duration-key-events)
- keep-milestones-few: supported (claims: too-many-milestones-mask-work)
- document-standard-milestones: supported (claims: standard-milestones-documented-with-criteria)
- one-place-for-the-target-date: supported (claims: github-define-blocked-by-and-one-target-date, single-schedule-dataset)
- link-milestones-by-logic-not-fixed-dates: supported (claims: sequence-with-logic, milestone-dates-calculated-from-logic, missing-logic-justified, hard-constraints-defeat-cpm, avoid-hard-date-constraints, linear-project-dependencies, jira-plan-dependencies, github-define-blocked-by-and-one-target-date)
- justify-missing-logic: supported (claims: missing-logic-justified)
- no-hard-constraints-in-the-baseline: supported (claims: avoid-hard-date-constraints, hard-constraints-defeat-cpm, constrained-dates-look-like-calendars)
- justify-unavoidable-hard-constraints: supported (claims: justify-unavoidable-hard-constraint)
- milestone-chains-have-no-cycles: supported (claims: assess-network-for-circular-logic, ms-project-refuses-circular-dependency, topological-order-iff-acyclic)
- check-chains-by-topological-sort: slot (claims: assess-network-for-circular-logic, topological-order-iff-acyclic, topological-sort-detects-cycles, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency, check-chains-by-topological-sort-prior)
- report-the-cycle-found: supported (claims: topological-order-iff-acyclic, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency)
- identify-the-critical-path: supported (claims: critical-path-is-longest-path, cpm-needs-activities-durations-dependencies, topological-sort-detects-cycles)
- critical-chain-is-an-option: supported (claims: critical-path-vs-critical-chain, critical-chain-uses-buffers)
- hold-explicit-schedule-contingency: supported (claims: schedule-contingency-is-explicit, risk-margin-not-padding)
- estimate-without-padding: supported (claims: risk-margin-not-padding)
- size-contingency-by-risk-analysis: supported (claims: schedule-risk-analysis-sizes-contingency, margin-sizing-methods-vary)
- status-against-a-status-date: supported (claims: status-date-separates-actual-from-remaining)
- status-date-is-not-view-or-save-date: supported (claims: status-date-not-view-date)
- update-on-a-regular-cadence: supported (claims: update-cadence-by-duration-complexity-risk, linear-update-reminders, kanban-unblock-and-review, schedules-are-halfhearted)
- track-more-often-than-reported: contradicted (claims: track-more-often-than-reported-prior, consider-tracking-finer-than-reporting)
- milestone-has-status-and-target-date: contradicted (claims: milestone-has-status-and-target-date-prior, linear-milestones-optional-date, schedule-narrative-explains-changes, github-status-updates, linear-project-health-updates)
- keep-a-baseline-and-report-variance: supported (claims: baseline-and-variance)
- explain-every-milestone-date-change: supported (claims: schedule-narrative-explains-changes, linear-project-health-updates)
- document-schedule-changes: supported (claims: schedule-narrative-explains-changes)
- identify-at-risk-or-blocked-milestones: supported (claims: regular-updates-reveal-late-work, jira-plan-dependencies, jira-timeline-warnings, jira-flag-impediment, github-issue-dependencies, linear-project-dependencies, linear-project-health-updates, github-status-updates)
- act-on-blocked-milestones: supported (claims: kanban-unblock-and-review, scrum-impediments)
- at-risk-milestone-names-its-risk: supported (claims: schedule-narrative-explains-changes, variance-root-cause-and-impact, linear-project-health-updates, github-status-updates, prince2-highlight-reports-issues)
- blocked-milestone-has-issue-or-concern: contradicted (claims: blocked-milestone-has-issue-or-concern-prior, github-define-blocked-by-and-one-target-date, jira-flag-impediment, github-issue-dependencies, prince2-issue-includes-concern)
- forecast-dates-from-history-as-ranges: supported (claims: kanban-sle-forecast, evidence-based-scheduling)
- forecast-charts-do-not-replace-empiricism: supported (claims: scrum-forecasting-practices)
- commit-after-uncertainty-narrows: supported (claims: commit-after-cone-narrows, early-commitments-sabotage-projects)
- commit-near-term-forecast-later: supported (claims: safe-roadmap-commit-near-forecast-far)
- fix-the-date-flex-the-scope: supported (claims: fixed-time-variable-scope, estimates-versus-appetites, scrum-sprint-fixed-length, scrum-product-goal-target, linear-cycles-not-releases)
- milestone-has-completion-criteria: new (claims: milestone-has-clear-completion-conditions)
- float-is-not-contingency: new (claims: float-is-not-contingency)
- contingency-under-change-control: new (claims: contingency-under-change-control)
- find-variance-cause-and-impact: new (claims: variance-root-cause-and-impact)
- reforecast-work-left-before-the-status-date: new (claims: reforecast-work-left-before-status-date)
- plan-near-term-in-detail: new (claims: rolling-wave-near-term-detail)

Second-check corrections, refuted (criteria 3 applies to these claims):
- jira-flag-impediment: refuted (quote-found yes, supports-claim partly); trust 75 -> 55; a rule citing it cannot carry MUST
- rolling-wave-near-term-detail: refuted (quote-found yes, supports-claim partly); trust 75 -> 55; a rule citing it cannot carry MUST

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

- **track-more-often-than-reported** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Program managers should consider tracking progress in the schedule more often than they report it. (U.S. Government Accountability Office; claim `consider-tracking-finer-than-reporting`)
- **milestone-has-status-and-target-date** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Linear project milestones mark stages of a project and track progress; giving a milestone a date is optional. (Linear Docs; claim `linear-milestones-optional-date`)
  - from: Every change made during statusing should be documented and salient ones justified with their effect on later work, and the update's narrative should give the status of key milestone dates, including the finish, and explain any change to them. (U.S. Government Accountability Office; claim `schedule-narrative-explains-changes`)
  - from: GitHub project status updates carry a status such as On track or At risk, start and target dates, and a message. (GitHub Docs; claim `github-status-updates`)
  - from: Linear project updates carry a health of On track, At risk or Off track and cover progress, delays and target-date changes. (Linear Docs; claim `linear-project-health-updates`)
- **blocked-milestone-has-issue-or-concern** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitHub's own best practice is to define which issues are blocked by or blocking others and to keep a target ship date in one place rather than spread across fields. (GitHub Docs; claim `github-define-blocked-by-and-one-target-date`)
  - from: Jira flags a blocked work item as an impediment and lets the user add a comment giving the reason, which it suggests but does not require. (Atlassian Support; claim `jira-flag-impediment`)
  - from: GitHub records blocked-by and blocking links between issues and marks blocked issues so bottlenecks can be found. (GitHub Docs; claim `github-issue-dependencies`)
  - from: PRINCE2 7 defines an issue broadly as anything that could affect the project, including a problem or a concern. (PeopleCert; claim `prince2-issue-includes-concern`)

## Leave out

none

## Slots

- **check-chains-by-topological-sort** (slot `cycle-check-method`): declare `cycle-check-method` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: A schedule network should be assessed for circular logic, which cannot validly exist: an activity cannot have its successor also be its predecessor. (U.S. Government Accountability Office; claim `assess-network-for-circular-logic`)
  - from: A complete topological order exists only when the dependency graph has no cycle; Python's graphlib raises CycleError carrying the cycle as a list of nodes. (Python documentation; claim `topological-order-iff-acyclic`)
  - from: Kahn's topological sort fails exactly when the graph has a cycle, and topological sorting is the basis of scheduling jobs by dependency and of linear-time critical path algorithms. (Wikipedia; claim `topological-sort-detects-cycles`)
  - from: Jira does not say it prevents cyclic issue links; its knowledge base detects them afterwards by scanning an exported CSV of links and printing each cycle found, so the link can be removed. (Atlassian Support; claim `jira-cyclic-links-detected-after`)
  - from: Microsoft Project cannot calculate dates for tasks in a circular dependency; its Planning Wizard offers to cancel the link, and shows 'Circular' while one exists. (Microsoft Support; claim `ms-project-refuses-circular-dependency`)
  - the old value, which returns as the team's setting: "**check-chains-by-topological-sort**: A milestone plan's dependency chains SHOULD be checked for cycles by a topological sort of the dependency links exported from the tracker, a sort that completes only when the links hold no cycle. (claims: topological-order-iff-acyclic, assess-network-for-circular-logic, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency)"

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: Informative how-to text that states a SHOULD rule as absolute (guideline-formatting `informative-text-not-normative-sounding`; cross-consistency with the rules' keywords). Every instance: (1) `taking-a-status-update.md` step 1, "never simply today or the last save", restates `status-date-is-not-view-or-save-date`, a SHOULD NOT, as "never"; (2) `building-a-milestone-schedule.md` step 7, "From then on a date moves only through the team's change control, and so does each allocation of contingency", restates `keep-a-baseline-and-report-variance` and `contingency-under-change-control`, both SHOULD, as "only". The builder skill compiles these parts, so a builder reads a stronger requirement than the rule sets. Fix: reword without the absolutes, e.g. step 1 "the date the update is as of, rather than today or the last save"; step 7 "From then on a date moves through the team's change control, and so does each allocation of contingency."

## Lost sentences in the draft before round 2

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json in this same turn (a `moved` entry, with `follows` when it left with a rule the routing returned or replaced, or with `revised` naming the claim ids for a research-backed partial change; a `follows` entry; or, for a deliberate drop, a `dropped` entry whose reason names its evidence), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "Pick the status date: the date the update is as of, never simply today or the last save."

## Lossless entries failed before round 2

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "From then on a date moves only through the team's change control." (moved to ['building-a-milestone-schedule']): the matched clause drops the word(s) 'only' (in "From then on a date moves through the team's change control")

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- L-status-date ("Pick the status date: the date the update is as of, never simply today or the last save."): R1.1 removed "never simply" on purpose, because the rule this step restates, status-date-is-not-view-or-save-date, is SHOULD NOT, and its claim status-date-not-view-date supports only "should not". Step 1 of taking-a-status-update keeps the sentence as "rather than today or the last save", and lossless.json records it as `moved` with `revised` naming status-date-not-view-date.
- L-change-control ("From then on a date moves only through the team's change control."): R1.1 removed "only" on purpose, because the rules this step restates, keep-a-baseline-and-report-variance and contingency-under-change-control, are SHOULD, and their claims baseline-and-variance and contingency-under-change-control support only "should". Step 7 of building-a-milestone-schedule keeps the rest of the sentence, and its lossless.json entry now has `revised` naming those claims.
