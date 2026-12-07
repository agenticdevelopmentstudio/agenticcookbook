# Write brief: task-breakdown

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/task-breakdown/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/task-breakdown/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: rules.md, `break-down-assign-and-prioritize-tasks`, `task-sized-hours-to-a-few-days` and `split-large-estimates` (criterion 5, unmerged overlap): all three require the same practice. Work bigger than hours to a couple of days, or estimated at a week or more, is split into smaller tasks. `break-down-assign-and-prioritize-tasks` says to "break each backlog item too big to finish in hours to a couple of days into smaller tasks". `task-sized-hours-to-a-few-days` says that "a task of a week or more has not been broken down enough". `split-large-estimates` says that "a task estimated at a week or more SHOULD be broken into smaller tasks". All three are SHOULD and cite overlapping claims (`small-tasks-hours-to-days`, `not-small-enough-is-the-pitfall`, `linear-break-up-large-estimates`, `decompose-to-one-day-or-less`). The name `break-down-assign-and-prioritize-tasks` also promises assigning and prioritising, and the rule requires neither (rule-ownership-and-strength `overpromising-name-renamed-with-alias`). Fix: merge the three into one SHOULD rule, for example `task-sized-hours-to-a-few-days`. It should say that work too big to finish in hours to a couple of days, including anything estimated at a week or more, is broken into smaller tasks. It should cite the union of the three rules' claims in one citation. Map `break-down-assign-and-prioritize-tasks` and `split-large-estimates` to the survivor in renames.json and in artifact.json `rule_aliases`. Then collapse their lines in `## A build must establish` into the survivor's one line, and update `## What a reviewer looks for` and `## A complete review must establish` to match.
- R1.2: rules.md, `blocked-task-references-blocker` and `blocker-states-reason` (criterion 5, unmerged overlap): both require the same practice, a brief statement on the blocked task of what blocks it. `blocked-task-references-blocker` says it "SHOULD clearly define what blocks it: the someone or something else it is waiting on", citing `blocker-note-states-reason` and `jira-flag-with-reason`. `blocker-states-reason` says it "SHOULD carry, on the item itself, a brief note with enough text to name the cause of the block", citing the same two claims. The how-to (`handling-a-blocked-task` step 4, "Add a brief note on the task naming the cause and whom or what it waits on") already treats them as one step. `blocker-links-the-blocking-item` is the narrower carve-out (the blocker is a tracked item, so it is recorded as a "blocked by" link), and it stays as its own rule. Fix: merge `blocker-states-reason` into `blocked-task-references-blocker` at SHOULD. The merged rule requires a brief note on the task that names the cause and whom or what it waits on, and it cites the union of their claims. Map `blocker-states-reason` to `blocked-task-references-blocker` in renames.json and in `rule_aliases`. Then drop its build-bar line, and merge its wording in the reviewer-focus and review-bar parts.
- R1.3: artifact.json `related` and intro.md (criterion 6; cross-recipe-consistency): the intro says that "milestones themselves and the general record-linking convention are covered elsewhere", but `related` lists only `steel-thread-first` and `spec-driven-development`. The sibling topics the text defers to, and those whose rules the blocker rules parallel, are missing. They are `milestone-scheduling` (023d4c91-d797-4e82-880c-a4ad7906a54a), `project-record-linking` (23e55c7c-c16e-40d1-88a0-4b51148d2660; its `blocked-record-names-its-blocker` matches `blocker-links-the-blocking-item`) and `dependency-tracking` (3f978ba7-c8c1-4b53-8fda-12e5a6966b75; its `record-blocker-reason` and `keep-resolved-dependency-blockers` parallel `blocker-states-reason` and `keep-resolved-blockers`). Fix: add the three UUIDs to `related`, and name each in the intro's "covered elsewhere" sentence as a `[rdid](cookbook:<uuid>)` link (rule-ownership-and-strength `one-home-per-concept`).
- R1.4: breaking-work-into-tasks.md step 6 (cross-recipe-consistency, `same-wording-same-provision`): "A todo still waiting in the backlog" uses "todo", a word from the old team text. The rest of the guideline, including the rule this step implements (`defer-assignment-until-work-starts`), says "task". Fix: write "A task still waiting in the backlog".

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: rationale.md, the merge paragraph ("Rules that required the same practice are merged …") and the "Three rules came word for word …" paragraph (cross-recipe-consistency; completeness: the text says something false): the draft's prose is correct, but the guideline folder does not carry it. Turning the draft into the folder rewrote every backticked rule name that `rule_aliases` maps, so the shipped rationale names each merged-away or replaced rule by its survivor and contradicts itself. There are three instances. (1) "`task-sized-hours-to-a-few-days` absorbs `task-sized-hours-to-a-few-days` and `task-sized-hours-to-a-few-days`": the draft has `break-down-assign-and-prioritize-tasks` and `split-large-estimates`. (2) "`blocked-task-references-blocker` absorbs `blocked-task-references-blocker`": the draft has `blocker-states-reason`. (3) "Three rules came word for word from the projectteam's checks, at MUST: `defer-assignment-until-work-starts`, …" and then "… so `defer-assignment-until-work-starts` replaces it": the draft has `task-has-assignee-and-priority`, so the shipped text says that a rule replaces itself. These two paragraphs are the only lines of the folder that differ from draft.md. Fix: name each retired rule in the rationale so the alias rewrite does not touch it. For example, write it without code formatting ("the former break-down-assign-and-prioritize-tasks rule"), or in quotes, or in whatever form cookr leaves alone. Then confirm that the folder's rationale.md reads as draft.md does: `break-down-assign-and-prioritize-tasks`, `split-large-estimates`, `blocker-states-reason` and `task-has-assignee-and-priority` must each appear under its own name.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "Order the backlog, as a ranked list or by the tracker's priority levels, and give each todo an assignee and a priority.": judged fail by independent judge (opus): Says more than the prior task-has-assignee-and-priority check: it also orders the backlog, as a ranked list or by the tracker's priority levels, which the prior quote lacks (that content is carried in the artifact by rule backlog-is-kept-ordered and step 6).
- L3.2: Lossless failure: "The 100% rule and the 80-hour rule come from Wikipedia's summary of the PMI standard, and PRINCE2 from the PRINCE2 wiki, because the primary texts could not be fetched." (moved to ['rationale']): the matched clause drops the number(s) 100% (in "the no-overlap rule and the 80-hour rule come from Wikipedia's summary of the PMI standard")
- L3.3: Lossless failure: "The research contradicts the first as a check on every todo (assignment is advised when work begins, Scrum orders the backlog rather than labelling priority, and Linear allows "No priority"), and finds no source stating the other two; trackers only offer existing milestones to pick.": judged fail by independent judge (opus): Says more than the three prior check quotes: the research's verdict (assignment advised when work begins, Scrum orders rather than labels priority, Linear allows No priority, no source for the other two, trackers only offer existing milestones). The new rationale carries all of it except 'no source stating' blocked-task-references-blocker, which the new research revised to holding it only as a recommendation.
- L3.4: Lossless failure: "**task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a couple of days; a task of a week or more has not been broken down enough. (claims: small-tasks-hours-to-days, decompose-to-one-day-or-less, not-small-enough-is-the-pitfall)" (moved to ['rationale']): judged fail by independent judge (opus): The only target, rationale, carries the old SHOULD only as an informative quote of earlier wording, so the requirement level is lost there; the requirement is carried by rule task-sized-hours-to-a-few-days (and its a-build-must-establish line), which none of the targets name.
- L3.5: Lossless failure: "**split-large-estimates**: A task estimated at a week or more SHOULD be broken into smaller tasks. (claims: linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall)" (moved to ['rationale']): judged fail by independent judge (opus): The only target, rationale, carries the old SHOULD only as an informative quote of earlier wording, so the requirement level is lost there; the requirement is carried by rule task-sized-hours-to-a-few-days ('including any task estimated at a week or more'), which none of the targets name.
- L3.6: Lossless failure: "A blocked task not identified, not marked as blocked where the tracker allows it, left without action, with no "blocked by" link where it waits on a tracked item, with no specific blocker, or with no note giving the reason; resolved blocker notes discarded." (moved to ['what-a-reviewer-looks-for']): the matched clause drops its negation (in 'resolved blocker notes discarded.')

## Round 4 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R4.1: `cookbook/guidelines/planning/project-management/task-breakdown/rationale.md`, the "Three rules came word for word …" paragraph, the sentence added this round: "step 6 now keeps the ordering and leaves a waiting task without an assignee or a priority of its own." This describes step 6 wrongly. Step 6 (breaking-work-into-tasks.md) says a waiting task "is not yet given an assignee, and its priority field may stay empty". It also still lets the backlog be ordered "by the tracker's priority levels", and a task ordered that way does have a priority. `defer-assignment-until-work-starts` says the same: a waiting task "needs neither an assignee nor a priority of its own". The rationale says step 6 removes the priority, but step 6 only allows the field to stay empty. This is the only instance in the changed text. Fix: reword the clause to match step 6, e.g. "step 6 now keeps the ordering, gives a waiting task no assignee yet, and lets its priority field stay empty." Leave the quoted earlier step unchanged, because that quote is what clears L3.1.
