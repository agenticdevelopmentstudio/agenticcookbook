# Write brief: milestone-scheduling

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/routing.md (what the rules settled; below).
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

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: rules.md, `consider-tracking-more-often-than-reported` (and every part that carries it): the rule is at SHOULD ("SHOULD consider tracking…"). Its only claim, `consider-tracking-finer-than-reporting`, has a `trust.basis` that says "GAO's wording is 'should consider', an option to weigh, which supports MAY, not SHOULD". The prior claim was also marked contradicted in strength because the claim "supports MAY". The routing says to write the replacement "at the strength research.md says they support". So the rule outruns its claim, which breaks criteria 2 and 3. The same strength shows up as a requirement in three other parts: a-build-must-establish.md ("tracking progress more often than it is reported was considered"), a-complete-review-must-establish.md (the status-date bullet: "and tracking progress more often than it is reported was considered") and what-a-reviewer-looks-for.md ("or no thought given to tracking progress more often than it is reported"). Fix: write the rule at MAY, e.g. "A team MAY track progress in the schedule more often than it reports it, for example weekly when the reporting period is monthly. (claim: consider-tracking-finer-than-reporting)". Reword the build-bar line to "where the team tracks more often than it reports, …" (or a neutral statement), take the clause out of the review bar and drop it from the reviewer focus. Also update the rationale sentence that explains the rewrite: it should say the rule is now a MAY. I checked every other rule for this class against its claims' `trust.basis` and found one more, `at-risk-milestone-names-its-risk`, below.
- R1.2: rules.md, `at-risk-milestone-names-its-risk`: the rule is SHOULD, and it cites `github-status-updates`. That claim's `trust.basis` says the update message "is optional ('can also contain'), so it supports naming a reason as a permitted practice, not a required one". Naming the risk is exactly the practice this rule requires, so its weakest cited claim supports only MAY for it (criterion 3). Fix: drop `github-status-updates` from this rule's citation. `schedule-narrative-explains-changes`, `variance-root-cause-and-impact`, `linear-project-health-updates` and the PRINCE2 claims carry the SHOULD. The claim stays cited by `identify-at-risk-or-blocked-milestones` and `status-update-carries-status-and-target-date`, where it supports carrying a status. The other choice is to lower the rule to MAY.
- R1.3: rules.md, `status-update-carries-status-and-target-date` and `explain-every-milestone-date-change`: two rules require the same practice, which is a finding under criterion 5 (merge). The first requires each status update to carry "the status of the target date". The second requires each status update to "give the status of the key milestone dates, the finish date included". The target ship date is the finish date, and both rules cite `schedule-narrative-explains-changes` for it. The bars repeat the overlap: the review bar's "carries a status and the status of the target date" is a separate bullet from "every change to a key milestone date … is explained". Fix: in `status-update-carries-status-and-target-date`, keep only the update's own status (On track, At risk, Off track) and the optional milestone date, and leave the date's status to `explain-every-milestone-date-change`. If the two rules are merged instead, record the merged-away name in renames.json. Both are SHOULD, so the strength does not change. Bring the build-bar, review-bar and reviewer-focus lines into line with whichever fix is chosen.
- R1.4: rationale.md, paragraphs 2, 5 and 6: the rationale mangles rule names and carries history that this research does not hold.
    - (a) Old rule names were overwritten by the new ones, so three sentences say nothing:
      - "required one in `check-chains-for-cycles`; … and the rule is `check-chains-for-cycles`": the old rule was `check-chains-by-topological-sort`.
      - "Two rules were kept word for word from projectteam's checks …: `status-update-carries-status-and-target-date` and …": the old rule was `milestone-has-status-and-target-date`.
      - "`consider-tracking-more-often-than-reported` was contradicted too … so the rule is now `consider-tracking-more-often-than-reported`": the old rule was `track-more-often-than-reported`.
    - (b) Paragraph 5 ("An earlier second check found twelve claims supported only in part …", including "GAO does not call either a 'common error'" and "Microsoft Project's cancel option (not stated as the default)") is carried from the current text. Nothing in this topic's research.json or second-check.md records it. The brief says to write from the research alone, never the old text (source fidelity).
    - (c) Paragraph 6 still lists "The owner's open questions" as the frame, but owner-list.md has no splits and no open questions.
    - Fix: name each old rule by its old name (as renames.json maps them), cut the earlier-second-check list down to what this research's second check found (the Jira flag and rolling wave, already stated), and say the open questions were settled by the routing, in one sentence.
- R1.5: intro.md and rationale.md, the reference to the project-record-linking guideline; artifact.json `related`: both parts name "the general convention for linking project records by its own guideline" and "the project-record-linking guideline" in plain text. That guideline exists in the cookbook (`adc.guideline.planning.project-management.project-record-linking`, id `23e55c7c-c16e-40d1-88a0-4b51148d2660`), but neither part links it and `related` leaves it out (criterion 6; cross-recipe-consistency). Fix: link it in both parts as `[adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660)` and add the UUID to `related`.
- R1.6: what-a-reviewer-looks-for.md, the cycle bullet: "(earlier, no topological-sort check over the exported links)" gives the reviewer the old value of the `cycle-check-method` slot as something to look for. That reads as a rule fixing the slot's value, which criterion 5 makes a finding. Fix: delete the parenthetical, leaving "no check over the links by the team's `cycle-check-method`".

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- R1.4(b): the "earlier second check" paragraph is a sentence of the topic's own base text (current.md, Rationale), already marked in the draft as the earlier research's second check, not this one's; the lossless gate (cookr roles lossless) requires every base sentence to survive, and a base sentence of the topic is never obsolete, so it is kept as history and no rule rests on it (the rest of R1.4, old rule names and the open-questions sentence, is fixed)

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`critical-chain-is-an-option`: where the team schedules by critical chain instead of critical path, the schedule is built around keeping resources at a constant utilisation." (moved to ['a-build-must-establish', 'rationale']): judged fail by independent judge (opus): Lost: critical chain built around keeping resources at a constant utilisation; the a-build-must-establish line now says resource based with buffers, and rationale reports the constant-utilisation description only as the earlier text the research does not hold. No rule or part carries it.
- L2.2: Lossless failure: "`blocked-milestone-has-issue-or-concern`: no milestone is blocked without a corresponding issue or concern." (moved to ['a-build-must-establish', 'rationale']): the matched clause drops its negation; the word(s) 'without' (in 'each blocked milestone is recorded as blocked by a corresponding issue')
- L2.3: Lossless failure: "The dependency chains hold no cycle, as shown by a topological sort of the exported links, and any cycle found was reported.": judged fail by independent judge (opus): Says more: 'any cycle found was reported' (report-the-cycle-found) and the chains holding no cycle as a requirement (milestone-chains-have-no-cycles) go beyond the prior quote, which only says the chains are checked by a topological sort; both are still in a-complete-review-must-establish.
- L2.4: Lossless failure: "Every update is taken against a valid status date, on a regular cadence, and progress is tracked more often than it is reported." (moved to ['a-complete-review-must-establish', 'rationale']): judged fail by independent judge (opus): Lost: 'progress is tracked more often than it is reported' is dropped from the review bar; rationale only reports it became consider-tracking-more-often-than-reported, a conditional MAY (also its a-build-must-establish line); no rule or part requires it. Status date and cadence are kept.
- L2.5: Lossless failure: "Jira does not stop one being made and Atlassian's advice is to detect it afterwards, while Microsoft Project offers to cancel the action, so a topological sort the team runs itself is the dependable check." (moved to ['rationale']): judged fail by independent judge (opus): Lost: rationale now only reports that the earlier text concluded a team-run topological sort is the dependable check and says no source fixes the method; no rule or part asserts the conclusion (slots lists the sort as one option). The Jira and Microsoft Project facts are kept.
- L2.6: Lossless failure: "**link-milestones-by-logic-not-fixed-dates**: Milestones and the activities between them SHOULD be sequenced by logic links, each activity having at least one predecessor and one successor, rather than placed by fixed dates. (claims: sequence-with-logic, missing-logic-justified, hard-constraints-defeat-cpm, github-define-blocked-by-and-one-target-date, linear-project-dependencies, jira-plan-dependencies)" (moved to ['link-milestones-by-logic-not-fixed-dates']): the matched clause drops its negation (in 'so that milestone dates are calculated through the logic.')
- L2.7: Lossless failure: "**critical-chain-is-an-option**: A team MAY schedule by critical chain, which centres on keeping resources at a constant utilisation, instead of by critical path, which centres on the activities. (claim: critical-path-vs-critical-chain)" (moved to ['critical-chain-is-an-option']): judged fail by independent judge (opus): Lost: critical chain as centring on keeping resources at a constant utilisation; the rule now says resource based with buffers, and rationale reports the old description only as unsupported by the research. No rule or part carries it.
- L2.8: Lossless failure: "**estimate-without-padding**: Activity durations SHOULD be estimated for most likely conditions, with no padding or margin for risk inside them. (claim: risk-margin-not-padding)" (moved to ['estimate-without-padding']): the matched clause drops the word(s) 'without' (in 'with no padding')
- L2.9: Lossless failure: "**explain-every-milestone-date-change**: Each status update SHOULD give the status of the key milestone dates, the finish date included, and explain any change to them. (claim: schedule-narrative-explains-changes)" (moved to ['at-risk-milestone-names-its-risk', 'intro']): judged fail by independent judge (opus): Lost: at-risk-milestone-names-its-risk and intro do not ask each status update for the status of the key milestone dates and the finish date at SHOULD; the rule explain-every-milestone-date-change, its a-build-must-establish line and the a-complete-review-must-establish lines carry it.
- L2.10: Lossless failure: "**commit-after-uncertainty-narrows**: A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made. (claim: commit-after-cone-narrows)" (moved to ['commit-after-uncertainty-narrows']): the matched clause drops the word(s) 'after' (in 'A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made.')
- L2.11: Lossless failure: "A cycle in the dependency chains; no topological-sort check over the exported links; a failed check that does not name its cycle.": judged fail by independent judge (opus): Says more: 'a cycle in the dependency chains' (milestone-chains-have-no-cycles) and 'a failed check that does not name its cycle' (report-the-cycle-found) are requirements the prior check-chains-by-topological-sort quote lacks; only the missing topological-sort check follows the rule.
- L2.12: Lossless failure: "A schedule left without regular updates, or progress tracked no more often than it is reported.": judged fail by independent judge (opus): Says more: 'a schedule left without regular updates' is a requirement the prior track-more-often-than-reported quote lacks (it is update-on-a-regular-cadence, now in what-a-reviewer-looks-for); only the tracking-frequency clause follows the rule.

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: lossless.json / a-build-must-establish.md, the base build line "`link-milestones-by-logic-not-fixed-dates`: every activity and milestone is joined by logic links, each activity with a predecessor and a successor." (moved to `a-build-must-establish`). This round's gate still fails on it: `cookr roles lossless --base f7736c6943a7d03f4426f4cf02638d12b705ddf8 cookbook/guidelines/planning/project-management/milestone-scheduling` (cookr run as instructed) exits 1 with one failure: "the matched clause drops its negation (in 'and milestone dates come from that logic.')". The judged pass with pin `03b20f11…` is current, but `_judge` fails the entry before the verdict is read. This is the same class as L2.6: the gate reads the "not" in the rule name `link-milestones-by-logic-not-fixed-dates` as a negation, and the target unit's label is stripped. L2.6 was fixed by quoting that sentence word for word in rationale. This entry, the build line, was not quoted, so it is the second instance of the class and the only one still failing. No other base sentence trips this way: the gate reports this as its only failure. Fix: quote this build line word for word in rationale.md, beside the earlier rule wording of `link-milestones-by-logic-not-fixed-dates` that is already quoted, so that the sentence survives verbatim. Then re-run `cookr roles lossless` until it exits 0. Note: commit b8ef94f1 says "roles lossless passes", but against the committed folder it does not.
- R3.2: rationale.md, the new paragraph "Four rules keep their earlier meaning, reworded or with more citations." This is wrong for one of the four. `estimate-without-padding` is neither reworded nor more cited: the next sentences say it is kept "word for word, still on the claim risk-margin-not-padding". The other three are right: `link-milestones-by-logic-not-fixed-dates` is reworded and cites more claims, `commit-after-uncertainty-narrows` adds early-commitments-sabotage-projects, and `explain-every-milestone-date-change` is reworded by the merge. Fix: "Four rules keep their earlier meaning; three are reworded or cite more claims, and `estimate-without-padding` is unchanged."
