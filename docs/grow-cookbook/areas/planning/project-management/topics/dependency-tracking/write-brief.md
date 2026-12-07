# Write brief: dependency-tracking

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/renames.json,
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
- identify-dependencies-during-planning: supported (claims: safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning, ntt-identify-early, apm-document-type-source-spec-timeline)
- map-internal-and-external-dependencies: supported (claims: apm-prince2-internal-external, govs002-define-dependencies, tkalich-support-functions-external-delay)
- test-assumed-dependency: supported (claims: apm-test-assumption, apm-dependency-statement, projectone-never-assume-on-time)
- dependency-has-type-and-status: supported (claims: apm-document-type-source-spec-timeline, apm-msp-three-dependency-types, ntt-review-regularly, ntt-risk-drives-rag-escalation)
- dependency-owner-agreed-on-both-sides: supported (claims: ntt-owner-and-date, projectone-consumer-owns, apm-common-difficulties)
- dependency-confirmed-by-other-side: supported (claims: projectone-supplier-agrees, apm-signoff-agreement)
- dependency-has-need-by-date: supported (claims: apm-dependency-statement, ntt-owner-and-date, projectone-required-by-date)
- need-by-date-agreed-with-source: supported (claims: apm-agree-timelines-with-source, projectone-date-agreed-supplier-consumer)
- dependency-status-values: supported (claims: github-issue-dependencies, github-project-status-updates, linear-health-values, jira-flag, ntt-risk-drives-rag-escalation)
- track-dependency-availability-and-status: supported (claims: apm-monitor-throughout-life, projectone-regular-monitoring, ntt-review-regularly)
- review-dependencies-at-regular-points: supported (claims: azure-regular-review, ntt-review-regularly, kanban-guide-unblock-and-review)
- stale-status-is-a-signal: supported (claims: linear-update-staleness)
- include-dependencies-in-status-reports: supported (claims: govs002-report-risks-interdependencies, ntt-risk-drives-rag-escalation)
- report-dependency-changes: supported (claims: ntt-communicate-with-impacted, projectone-communicate-impact-of-changes)
- flag-at-risk-or-blocked-dependencies: supported (claims: github-issue-dependencies, linear-blocked-by-flags, jira-flag, jira-plans-off-track, azure-dependency-conflicts-flagged, linear-project-dependency-violated, leopold-red-blocker-reason)
- blocked-dependency-linked-to-affected-work: supported (claims: github-projects-define-blockers, github-issue-dependencies, linear-blocked-by-flags, azure-dependency-conflicts-flagged, apm-review-against-milestones)
- record-blocker-reason: supported (claims: leopold-red-blocker-reason, jira-flag)
- count-days-dependency-blocked: supported (claims: leopold-count-days-blocked)
- keep-resolved-dependency-blockers: supported (claims: leopold-keep-resolved-blockers, linear-blocked-by-flags)
- analyse-resolved-blockers: supported (claims: leopold-cluster-blockers)
- at-risk-dependency-logged-as-risk: supported (claims: apm-risk-with-management-plan, ntt-risk-drives-rag-escalation)
- at-risk-dependency-reviewed-against-milestones: supported (claims: apm-review-against-milestones)
- escalate-unresolved-blocked-dependency: supported (claims: safe-art-sync-escalation, govs002-escalate-unresolved, scrum-guide-impediments, kanban-guide-unblock-and-review, prince2-exception-forecast)
- escalate-when-forecast-to-miss-need-by-date: supported (claims: prince2-exception-forecast, azure-address-red-promptly, jira-plans-off-track, linear-project-dependency-violated)
- coordinate-directly-with-the-other-team: supported (claims: less-just-talk-and-scouts, gunnerson-scout-the-component)
- plan-for-late-dependency-delivery: supported (claims: gunnerson-plan-for-late, projectone-never-assume-on-time)
- reduce-dependencies-before-tracking: supported (claims: govs002-minimise-dependencies, dora-loosely-coupled, less-feature-teams-minimise, magennis-each-dependency-halves)
- rescope-to-remove-difficult-dependency: supported (claims: apm-rescope-extreme)
- dependency-type-vocabulary: slot (claims: apm-prince2-internal-external, apm-msp-three-dependency-types, apm-document-type-source-spec-timeline)
- dependency-status-vocabulary: slot (claims: github-issue-dependencies, github-project-status-updates, linear-health-values, jira-flag, ntt-risk-drives-rag-escalation)
- dependency-review-cadence: slot (claims: azure-regular-review, kanban-guide-unblock-and-review, scrum-guide-impediments, linear-update-staleness, ntt-review-regularly)
- blocked-dependency-escalation-threshold: slot (claims: govs002-tolerances, prince2-tolerances-set-above, prince2-mbe-time-tolerance, safe-art-sync-escalation)
- keep-one-source-of-truth-for-a-dependency: new (claims: github-single-source-of-truth, azure-consistent-link-types)
- close-dependency-when-delivery-accepted: new (claims: projectone-close-on-acceptance)
- define-how-teams-interact-on-a-dependency: new (claims: team-topologies-define-interaction)

Second-check corrections, refuted (criteria 3 applies to these claims):
- jira-flag: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- linear-update-staleness: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST
- team-topologies-define-interaction: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST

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

none

## Leave out

none

## Slots

- **dependency-type-vocabulary** (slot `dependency-type-vocabulary`): declare `dependency-type-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: PRINCE2, as quoted by APM / INCOSE UK guidance, classes a dependency as internal (between two activities within the project, under the project manager's control) or external (beyond that control, such as another project's product or a programme decision). (Association for Project Management; claim `apm-prince2-internal-external`)
  - from: Managing Successful Programmes, as quoted by APM / INCOSE UK, uses three dependency types (internal, intra and external), and notes that different labels suit a different boundary, so type schemes vary with the scope chosen. (Association for Project Management; claim `apm-msp-three-dependency-types`)
  - from: Each interdependency is evaluated and documented with its type (such as inward or outward), its source, its specification and its timeline. (Association for Project Management; claim `apm-document-type-source-spec-timeline`)
- **dependency-status-vocabulary** (slot `dependency-status-vocabulary`): declare `dependency-status-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: GitHub issue dependencies mark issues as blocked by or blocking other work and show blocked issues with a Blocked icon on project boards and the Issues page. (GitHub Docs; claim `github-issue-dependencies`)
  - from: GitHub Projects carries a status such as On track or At risk, posted with start and target dates in status updates. (GitHub Docs; claim `github-project-status-updates`)
  - from: Linear's project and initiative updates carry a health of On track, At risk or Off track. (Linear Docs; claim `linear-health-values`)
  - from: Jira flags a work item as important or blocked with a single Impediment value, shows the card in yellow, and lets a comment give the reason for the flag. (Atlassian Support; claim `jira-flag`)
  - from: Each dependency's associated risk is documented and drives its red-amber-green status and escalation. (NTT DATA UK; claim `ntt-risk-drives-rag-escalation`)
- **dependency-review-cadence** (slot `dependency-review-cadence`): declare `dependency-review-cadence` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Azure Boards' best practice is to check dependency status during sprint planning and reviews. (Microsoft Learn; claim `azure-regular-review`)
  - from: The Kanban Guide lists unblocking blocked work as part of actively managing work, and has members review active items regularly, continuously, at intervals or both. (Kanban Guides (kanbanguides.org); claim `kanban-guide-unblock-and-review`)
  - from: The Scrum Guide has the Scrum Master cause impediments to the team's progress to be removed, and the Daily Scrum identify impediments. (Scrum Guides (scrumguides.org); claim `scrum-guide-impediments`)
  - from: Linear can remind owners to post updates at a chosen frequency and marks an overdue update with a dashed outline and long inactivity with a grey icon. (Linear Docs; claim `linear-update-staleness`)
  - from: Dependencies are reviewed regularly because their status changes over time. (NTT DATA UK; claim `ntt-review-regularly`)
- **blocked-dependency-escalation-threshold** (slot `blocked-dependency-escalation-threshold`): declare `blocked-dependency-escalation-threshold` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The standard says managers of work components should be set tolerances within which no escalation is required, covering schedule among other measures. (UK Government (projectdelivery.gov.uk); claim `govs002-tolerances`)
  - from: In PRINCE2 the levels above the project manager set the tolerances, without which every issue would be escalated. (prince2.wiki; claim `prince2-tolerances-set-above`)
  - from: PRINCE2's manage-by-exception example sets a time tolerance per project (such as up to a month late) within which the project manager acts and beyond which the issue is escalated. (prince2.wiki; claim `prince2-mbe-time-tolerance`)
  - from: SAFe's ART Sync is the escalation point for cross-team impediments that teams cannot resolve locally, and manages risks and dependencies. (Scaled Agile Framework; claim `safe-art-sync-escalation`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rationale.md`, second paragraph, first sentence ("No source makes any field or practice mandatory for every dependency, so no rule is a MUST."): this contradicts the research. Four cited quotes say "must": `ntt-owner-and-date` ("every dependency must have an owner"), `projectone-date-agreed-supplier-consumer` ("Dependencies must have an achievable and agreed delivery date"), `projectone-regular-monitoring` ("must regularly monitor the dependencies fulfilment") and `apm-joint-identification` ("SEs and PMs must work together"). The research's own limitation is narrower: "no primary source fixes the fields of a dependency record". Fix: say that the "must" wording comes only from two consultancy articles (NTT DATA, Project One) and one practitioner SIG (APM / INCOSE UK, which disclaims an official APM position), that no standard or method owner matches it as a mandate, and that no primary source fixes a dependency record's fields, so no rule is a MUST.
- R1.2: `rules.md`, `reduce-dependencies-before-tracking` (also named in `a-build-must-establish.md` and `a-complete-review-must-establish.md`): the name overpromises (rule-ownership-and-strength `overpromising-name-renamed-with-alias`). It implies an ordering, minimising dependencies before tracking them, that the rule text and its claims (`govs002-minimise-dependencies`, `dora-loosely-coupled`, `less-feature-teams-minimise`, `magennis-each-dependency-halves`) never state. The review bar has to add a line to undo that reading. No other rule name outruns its text: `dependency-owner-agreed-on-both-sides` matches "with its ownership agreed", and the supplier's side is `dependency-confirmed-by-other-side`. Fix: rename the rule to one that matches its text, such as `minimise-dependencies-between-teams`. Add `"reduce-dependencies-before-tracking": "<new-name>"` to `renames.json`, and update the build-bar line, the review-bar lists and the rule-specific review-bar line.
- R1.3: `rules.md`, `at-risk-dependency-logged-as-risk`, and the scope paragraph in `intro.md`: the rule sends a dependency's threats to "the risk register", but nothing links to [risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63). That sibling guideline is the home of the risk register, and this guideline already lists it in `related` (rule-ownership-and-strength `one-home-per-concept`; cookbook-compliance `should-reference-guideline-inline`). The intro's scope paragraph hands milestone scheduling and record linking to their sibling topics with links, but says nothing about risk handling. This is the only instance: the other sibling concepts used (milestone chains, record linking) are already linked. Fix: in the intro's scope paragraph, add that running the risk register belongs to risk tracking (`[adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63)`), or link it inline in the rule text before the citation.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`identify-dependencies-during-planning`: the dependencies were identified in planning with the other teams, stakeholders and partners, inbound ones included." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 0% of its content words; at least 80% needed
- L2.2: Lossless failure: "`stale-status-is-a-signal`: a dependency whose status update is overdue is treated as stale, and its status is reconciled before it is relied on again." (moved to ['stale-status-is-a-signal']): 'stale-status-is-a-signal' holds 67% of its content words; at least 80% needed
- L2.3: Lossless failure: "`plan-for-late-dependency-delivery`: the plan does not rely on a delivery before it can be evaluated, and allows for it arriving late, broken or incomplete." (moved to ['a-build-must-establish']): the matched clause drops its negation; the word(s) 'before' (in 'and relies on it only once it can be evaluated.')
- L2.4: Lossless failure: "For `reduce-dependencies-before-tracking`, the team structure was considered for dependencies it could remove; the check asks no more than the rule, so it does not require that any one dependency was removed." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 41% of its content words; at least 80% needed
- L2.5: Lossless failure: "The same dependency as a RAID-log entry:" (moved to ['examples']): a lead-in maps to the rules it introduced
- L2.6: Lossless failure: "| Dependency | Identity team delivers the token-refresh endpoint | External | Priya (mobile) | Sam (identity), in the identity team's log | 2026-12-15 | Blocked | Waiting on security review | 4 days |" (moved to ['examples']): the matched clause drops the number(s) 4d (in '| 2026-12-15 | Blocked | Waiting on security review | 4 |')
- L2.7: Lossless failure: "Review them at regular points, flag a blocked or at-risk one where everyone can see it, link it to the work it holds up, plan for it arriving late, and escalate one the team cannot resolve through a named forum or by exception, or as soon as it is forecast to miss its need-by date; where possible, organise teams so the dependency is not there to track." (moved to ['intro']): 'intro' holds 76% of its content words; at least 80% needed
- L2.8: Lossless failure: "It does not cover software dependencies such as libraries and operating-system frameworks, the ordering of milestones and the critical path, which belong to milestone scheduling ([adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a)), the blocked tasks inside a team's own work, which belong to task breakdown ([adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a)), or the general convention for linking project records, which belongs to project record linking ([adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660))." (moved to ['intro']): the matched clause drops the number(s) 4593 (in '[adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660)')
- L2.9: Lossless failure: "The usual failures with dependencies are that a dependency is never identified, that nobody agrees who owns it, and that what is needed, and by when, cannot be pinned down early." (moved to ['rationale']): 'rationale' holds 75% of its content words; at least 80% needed
- L2.10: Lossless failure: "A dependency is easily confused with an assumption, and one obvious to some people is invisible to others, which is why an assumed delivery is tested until it can be stated as a dependency." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 59% of its content words; at least 80% needed
- L2.11: Lossless failure: "A blocked dependency's reason rests on the practitioners and on Jira's flag comment, so it is a recommendation; the count of days blocked is an option, so that it matches task breakdown's `blocker-records-dates`; and keeping resolved blockers is a recommendation, because Leopold and Magennis say it emphatically ("DON'T THROW THE BLOCKER POST-ITS AWAY!"), which matches task breakdown's `keep-resolved-blockers`." (moved to ['rationale']): 'rationale' holds 47% of its content words; at least 80% needed
- L2.12: Lossless failure: "A record nobody updates goes stale, which is why the rules ask for regular review, a preset status list and a stale status treated as a warning." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 6% of its content words; at least 80% needed
- L2.13: Lossless failure: "Most rules are recommendations because the sources are: APM, the University of Essex and Atlassian write "should", "needs" and "consider", and none makes any field mandatory for every dependency." (moved to ['rationale']): 'rationale' holds 40% of its content words; at least 80% needed
- L2.14: Lossless failure: "The earlier text held two MUST rules, each kept with no exception: `dependency-has-type-and-status`: every dependency has a type and a status; `blocked-dependency-linked-to-affected-work`: every blocked or at-risk dependency is linked to the milestones or todos it affects." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 59% of its content words; at least 80% needed
- L2.15: Lossless failure: "The two MUST rules were the prior text kept for the owner: the research supports a type and status on each dependency, and a link from a blocked dependency to the work it affects, only at SHOULD, and whether they stay must-hold checks was the owner's decision, which the routing has now settled at SHOULD, so both are written afresh from the research at SHOULD." (moved to ['rationale']): 'rationale' holds 49% of its content words; at least 80% needed
- L2.16: Lossless failure: "A second check found several claims only partly supported by their quotes, among them the RAID-log fields, the internal-and-external classes, the Azure Boards and Jira Plans markers and the regular-review points, which is a further reason no rule here is a MUST; review "when a change is proposed" and an intermediate class between projects of one organisation are left out of the rules because their quotes do not hold them." (moved to ['rationale']): 'rationale' holds 39% of its content words; at least 80% needed
- L2.17: Lossless failure: "Several other questions the previous version left open for the owner are now settled by the research: which status vocabulary a dependency uses (the trackers' On track, At risk and Off track for projects, plus Blocked, or another set) is the team's own `dependency-status-vocabulary` setting; what a dependency's type means (internal or external, inward or outward, mandatory or discretionary, or what it is on) is the team's own `dependency-type-vocabulary` setting; when a blocked or at-risk dependency is escalated (at a review cadence, once its need-by date is forecast to be missed, or at a named forum) is answered by `escalate-when-forecast-to-miss-need-by-date` for a forecast miss and by the team's `blocked-dependency-escalation-threshold` for a blocked one; and whether a dependency at risk is also entered in the risk register or stays only in the dependency record is answered by `at-risk-dependency-logged-as-risk`, which registers it on the risk log ([adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63))." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 41% of its content words; at least 80% needed
- L2.18: Lossless failure: "No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples." (moved to ['rationale']): the matched clause drops its negation (in 'so the type vocabulary is a slot too.') | the word(s) 'only' (in 'GovS 002 and PRINCE2 set escalation by tolerances that the levels above fix per project')
- L2.19: Lossless failure: "The internal-or-external mark of `map-internal-and-external-dependencies` classifies a dependency by whether it is under the team's control; the type the team's `dependency-type-vocabulary` gives it may use that scheme or another." (moved to ['map-internal-and-external-dependencies']): 'map-internal-and-external-dependencies' holds 56% of its content words; at least 80% needed
- L2.20: Lossless failure: "The advice to plan for a late, broken or incomplete delivery rests on one Microsoft engineer's account from 2008, which notes that most teams assume the opposite; a second check found its quote does not hold the advice to scout the delivery through intermediate drops, so the rule leaves that out and stands at SHOULD only." (moved to ['rationale']): 'rationale' holds 56% of its content words; at least 80% needed
- L2.21: Lossless failure: "An interview study of 17 interviews at two fintech companies, a preliminary qualitative result, found dependencies on support functions and external entities to be the main sources of delay, which is why the mapping rule names support functions beside vendors." (moved to ['rationale']): the matched clause drops the number(s) 17 (in 'A preliminary interview study at two fintech companies found dependencies on support functions and external entities caused the most delay')
- L2.22: Lossless failure: "The advice to remove dependencies rather than manage them comes from LeSS, Team Topologies and DORA, which organise teams so they do not wait on each other; LeSS reads a felt need for a Scrum of Scrums as a sign of unnecessary dependency." (moved to ['rationale']): 'rationale' holds 44% of its content words; at least 80% needed
- L2.23: Lossless failure: "A practitioner teaching model, reported second-hand and naming no study, holds that each added team dependency lowers the chance of on-time completion; the research uses it for that direction only." (moved to ['rationale']): 'rationale' holds 55% of its content words; at least 80% needed
- L2.24: Lossless failure: "The PMBOK Guide, ISO 21502 and ISO 31000 could not be read, so no rule rests on them." (moved to ['rationale']): the matched clause drops the number(s) 21502 (in 'ISO 31000 and the PRINCE2 manual could not be read')
- L2.25: Lossless failure: "PRINCE2 was reached only through secondary sources, APM's quotation of it and prince2.wiki, which the internal-and-external and escalation rules use." (moved to ['rationale']): 'rationale' holds 56% of its content words; at least 80% needed
- L2.26: Lossless failure: "The Kanban Guide requires items in the workflow to be actively managed, unblocking blocked work included." (moved to ['escalate-unresolved-blocked-dependency']): 'escalate-unresolved-blocked-dependency' holds 9% of its content words; at least 80% needed
- L2.27: Lossless failure: "In planning, ask the other teams, stakeholders and partners what the work waits on; they know of hidden dependencies." (moved to ['recording-and-tracking-a-dependency']): 'recording-and-tracking-a-dependency' holds 55% of its content words; at least 80% needed
- L2.28: Lossless failure: "A delivery the team only assumes, such as a vendor's feature by a certain date, gets an owner who verifies it until it can be written in this form." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 47% of its content words; at least 80% needed
- L2.29: Lossless failure: "APM's guidance also documents the dependency's source and specification, and has the two sides sign off an agreement of commitments and responsibility." (moved to ['dependency-confirmed-by-other-side']): 'dependency-confirmed-by-other-side' holds 44% of its content words; at least 80% needed
- L2.30: Lossless failure: "Give it an owner, and send it to the owner of the other project or team so it is confirmed there and appears in their dependency log too." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 0% of its content words; at least 80% needed
- L2.31: Lossless failure: "A tracker's single-select field holds such a list, and a date field holds the need-by date." (moved to ['intro']): 'intro' holds 46% of its content words; at least 80% needed
- L2.32: Lossless failure: "GitHub recommends automating updates so the project stays current." (moved to ['dependency-status-values']): 'dependency-status-values' holds 0% of its content words; at least 80% needed
- L2.33: Lossless failure: "Review the dependencies at the meetings the team already holds: status meetings, steering reviews, sprint planning, the Daily Scrum." (moved to ['slots']): 'slots' holds 57% of its content words; at least 80% needed
- L2.34: Lossless failure: "When it cannot be cleared locally, take it to the forum the method names, or straight to the other team, once it reaches the team's `blocked-dependency-escalation-threshold`." (moved to ['escalate-unresolved-blocked-dependency']): 'escalate-unresolved-blocked-dependency' holds 47% of its content words; at least 80% needed
- L2.35: Lossless failure: "Until a delivery is in a form the team can evaluate, plan the work as if it may arrive late, broken or incomplete." (moved to ['plan-for-late-dependency-delivery']): 'plan-for-late-dependency-delivery' holds 58% of its content words; at least 80% needed
- L2.36: Lossless failure: "Its project dependencies draw blocking relationships on the timeline, a violated one in red." (moved to ['recording-and-tracking-a-dependency']): 'recording-and-tracking-a-dependency' holds 78% of its content words; at least 80% needed
- L2.37: Lossless failure: "**Jira** marks a blocked item with the Flagged field, whose one value is Impediment, visible to everyone in the space, with an optional comment." (moved to ['recording-and-tracking-a-dependency']): 'recording-and-tracking-a-dependency' holds 40% of its content words; at least 80% needed
- L2.38: Lossless failure: "Jira Plans treats work-item links as Blocks dependencies, draws an off-track dependency in red on its dependencies view and program board, calculating off-track from the schedule, and can show only the off-track ones." (moved to ['flag-at-risk-or-blocked-dependencies']): 'flag-at-risk-or-blocked-dependencies' holds 62% of its content words; at least 80% needed
- L2.39: Lossless failure: "**A RAID log** records an owner, a due date and a status for each entry by hand, but links nothing." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 8% of its content words; at least 80% needed
- L2.40: Lossless failure: "No tracker gives a dependency its own owner, need-by date or status; these come from the item's or the project's fields." (moved to ['rationale']): 'rationale' holds 73% of its content words; at least 80% needed
- L2.41: Lossless failure: "Linear's and GitHub's health values (On track, At risk, Off track) apply to projects, not to single dependencies." (moved to ['slots']): the matched clause drops its negation; the number(s) 1 (in 'named by `dependency-status-values`')
- L2.42: Lossless failure: "University of Essex, *Dependency management*: https://www.essex.ac.uk/staff/strategic-project-delivery/dependency-management" (moved to ['intro']): 'intro' holds 40% of its content words; at least 80% needed
- L2.43: Lossless failure: "Atlassian, *RAID log* and *Project management dependencies*: https://www.atlassian.com/agile/project-management/raid-log, https://www.atlassian.com/agile/project-management/project-management-dependencies" (moved to ['at-risk-dependency-logged-as-risk']): 'at-risk-dependency-logged-as-risk' holds 40% of its content words; at least 80% needed
- L2.44: Lossless failure: "IEEE Computer Society, *How to Properly Map Out Project Dependencies For Better Management*: https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/" (moved to ['intro']): 'intro' holds 27% of its content words; at least 80% needed
- L2.45: Lossless failure: "*The Kanban Guide*: https://kanbanguides.org/english/, and its May 2025 edition: https://kanbanguides.org/the-kanban-guide/2025.5/" (moved to ['references']): the matched clause drops the number(s) 2025 (in '2025.5 edition')
- L2.46: Lossless failure: "**identify-dependencies-during-planning**: A team SHOULD identify its dependencies during planning, together with the other teams, stakeholders and partners who know of hidden ones, and including the inbound dependencies other projects raise (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)" (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 5% of its content words; at least 80% needed
- L2.47: Lossless failure: "**test-assumed-dependency**: A delivery the team assumes another party will make SHOULD be given an owner who verifies the assumption and tests it until it is defined as a dependency, stated as what a named source delivers by the date the team needs it, rather than left assumed and taken as known to everyone (claims: test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows)" (moved to ['test-assumed-dependency']): 'test-assumed-dependency' holds 62% of its content words; at least 80% needed
- L2.48: Lossless failure: "**stale-status-is-a-signal**: A dependency whose status update is overdue SHOULD be treated as a sign that its record is stale, and its status reconciled before the record is relied on again (claim: linear-update-reminders-and-staleness)" (moved to ['stale-status-is-a-signal']): 'stale-status-is-a-signal' holds 63% of its content words; at least 80% needed
- L2.49: Lossless failure: "**flag-at-risk-or-blocked-dependencies**: A blocked or at-risk dependency, such as one a plan marks off track, SHOULD be flagged where everyone working on the affected work can see it, such as by a blocked-by link with a Blocked icon or flag on the board, a Jira Impediment flag, a red off-track or conflict marker on a plan, or a red mark on the blocked item (claims: github-issue-dependencies-blocked-icon, linear-blocked-by-flags, jira-flag-impediment, jira-plans-off-track-dependencies, azure-delivery-plans-dependency-conflicts, leopold-red-blocker-sticker-days-blocked)" (moved to ['flag-at-risk-or-blocked-dependencies']): the matched clause drops the number(s) 1 (in 'a red off-track')
- L2.50: Lossless failure: "**analyse-resolved-blockers**: A team MAY cluster its resolved dependency blockers by internal and external causes, then by what they have in common, tallying their blocked days, to find which kinds of blocker recur and cost most (claim: cluster-blockers-internal-external)" (moved to ['analyse-resolved-blockers']): 'analyse-resolved-blockers' holds 77% of its content words; at least 80% needed
- L2.51: Lossless failure: "**at-risk-dependency-logged-as-risk**: A dependency assessed as a risk to the project, or threatened such as by lateness, SHOULD be registered on the risk log and acknowledged as a source of risk with a management plan, such as mitigation or contingency (claims: at-risk-dependency-entered-as-risk, threats-reviewed-against-milestones)" (moved to ['intro']): 'intro' holds 58% of its content words; at least 80% needed
- L2.52: Lossless failure: "**escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-manage-by-exception, azure-delivery-plans-dependency-conflicts, jira-plans-off-track-dependencies, linear-project-dependency-violated)" (moved to ['escalate-when-forecast-to-miss-need-by-date']): the matched clause drops the word(s) 'only' (in 'rather than once the date has passed')
- L2.53: Lossless failure: "**plan-for-late-dependency-delivery**: A team SHOULD plan for what another group delivers to it arriving late, broken or lacking important functionality, taking no dependency on that delivery until it is in a form the team can evaluate for utility and quality (claim: gunnerson-plan-for-late-dependency)" (moved to ['plan-for-late-dependency-delivery']): the matched clause drops its negation; the word(s) 'until' (in 'relying on that delivery only once the team can evaluate it for utility and quality')
- L2.54: Lossless failure: "**reduce-dependencies-before-tracking**: Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams before the dependencies that remain are tracked, so that each can complete its work without waiting on another (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)" (moved to ['minimise-dependencies-between-teams']): 'minimise-dependencies-between-teams' holds 68% of its content words; at least 80% needed
- L2.55: Lossless failure: "`dependency-type-vocabulary`: the scheme a dependency's type is taken from, named by `dependency-has-type-and-status`; it takes one type scheme or a combination, such as internal, intra and external, inward and outward, mandatory and discretionary, finish-to-start and the other sequencing types, or the team's own list." (moved to ['slots']): 'slots' holds 75% of its content words; at least 80% needed
- L2.56: Lossless failure: "`dependency-status-vocabulary`: the short preset list a dependency's status is taken from, named by `dependency-status-values`; it takes a list that holds a value marking a dependency as blocked, such as a RAID log's Monitoring, In review, In progress and Blocked, the trackers' health set On track, At risk and Off track plus Blocked, Jira's single Impediment flag beside the item's own status, or the team's own list." (moved to ['slots']): 'slots' holds 74% of its content words; at least 80% needed
- L2.57: Lossless failure: "Above all, checks that every blocked or at-risk dependency is flagged where the team can see it and linked to the issues, milestones and deliverables it holds up, that a blocked dependency's record says why it is blocked, that resolved blockers are kept, that a dependency threatening the project is handled as a risk with a plan and reviewed against milestones, that a blocked dependency the team cannot clear has been escalated through a named forum or by exception once it reached the team's `blocked-dependency-escalation-threshold`, that a dependency forecast to miss its need-by date was escalated then, not after the date, and that the plan does not rely on a delivery the team cannot yet evaluate." (moved to ['what-a-reviewer-looks-for']): the matched clause drops its negation; the word(s) 'after' (in 'and a need-by date agreed with its source.')

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.1: "other teams, stakeholders and partners" and "inbound ones" are in no claim `identify-dependencies-during-planning` cites (safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning, ntt-identify-early); the build line is written from the rule as it now stands ("jointly with the people who plan and engineer the work and across the teams involved, likely ones included").
- L2.2: "reconciled before it is relied on again" is not in `linear-update-staleness`, the rule's only claim (which marks an overdue update with a dashed outline and inactivity with a grey icon, and which the second check found only partly supported); the rule and its build line say only that the overdue update is marked as a sign its status may no longer be current.
- L2.5: no claim in research.json names a RAID log; the research's limitations record that Atlassian's RAID-log articles could not be read, so the example is labelled a dependency-log entry.
- L2.10: that a dependency "obvious to some people is invisible to others" is in no claim of research.json (the prior `never-assume-everyone-knows` claim is gone, and the University of Essex page failed with a TLS error per the limitations); the testing of assumptions it explains is kept in `test-assumed-dependency` from apm-test-assumption.
- L2.13: it contradicts R1.1 (which the round-2 draft fixed and the review passed) and the research: the University of Essex and Atlassian were not read (limitations) and no claim cites them, and four cited quotes do say "must"; the rationale's second paragraph now states the corrected reason.
- L2.14: it records the prior text's two MUST rules; old text is never evidence (rules 2 to 4 of rule-ownership-and-strength), and both rules now stand at SHOULD from their claims (apm-document-type-source-spec-timeline and ntt-review-regularly; github-projects-define-blockers and apm-review-against-milestones, none of which says "must"), so a reviewer part repeating the old MUSTs would misstate the rules.
- L2.15: it describes the prior text "kept for the owner" and an owner decision; the owner list holds no open questions or splits and no claim records an owner ruling, so the sentence describes a process state that no longer holds.
- L2.16: it reports an earlier second check (RAID-log fields, internal-and-external classes, Azure Boards and Jira Plans markers, review "when a change is proposed"); the current second-check.md refutes only jira-flag, linear-update-staleness and team-topologies-define-interaction, which the rationale now names.
- L2.17: it lists questions "the previous version left open for the owner"; the owner list now has none, and its "mandatory or discretionary" types come from the PMBOK Guide, which the research could not read (limitations); each slot it names is declared in `## Slots` and named by its rule.
- L2.20: the clause on a second check refusing the scouting advice contradicts the current research, where gunnerson-scout-the-component is a claim cited by `coordinate-directly-with-the-other-team`, and "most teams assume the opposite" is not in gunnerson-plan-for-late's quote; the sourced part (one Microsoft engineer's archived account from about 2008) is restored in the rationale.
- L2.22: Team Topologies' only claim (team-topologies-define-interaction) is about defining how teams interact, not removing dependencies, and less-feature-teams-minimise's quote holds no Scrum of Scrums; the rationale names the claims that do hold minimising (govs002-minimise-dependencies, less-feature-teams-minimise, dora-loosely-coupled).
- L2.27: "stakeholders and partners" and "hidden dependencies" are in no claim of research.json; step 1 of the how-to is written from apm-joint-identification and safe-pi-planning-dependencies.
- L2.28: "gets an owner who verifies it" is not in apm-test-assumption, apm-dependency-statement or projectone-never-assume-on-time; `test-assumed-dependency` and how-to step 2 hold the sourced practice.
- L2.30: that the dependency "appears in their dependency log too" rests on the University of Essex page, which the limitations record as unread; `dependency-confirmed-by-other-side` rests on projectone-supplier-agrees and apm-signoff-agreement only.
- L2.31: no claim in research.json mentions a single-select field or a date field.
- L2.32: no claim in research.json holds GitHub recommending automated updates; github-single-source-of-truth is the only GitHub best-practice claim.
- L2.33: "status meetings" and "steering reviews" are in no claim; the review points the research supports (sprint planning and reviews, the Daily Scrum, intervals or continuous review) are the examples of the `dependency-review-cadence` slot.
- L2.37: the restored Jira bullet keeps the Flagged field, its one Impediment value and the optional comment; "visible to everyone in the space" is not in jira-flag's quote, which the second check already found only partly supports its claim.
- L2.38: jira-plans-off-track's quote holds only that the arrow turns red when a dependency is off track; Blocks links, the program board, calculating off-track from the schedule and an off-track-only filter are in no claim.
- L2.39: no claim in research.json describes a RAID log; Atlassian's RAID-log articles could not be read (limitations).
- L2.40: no claim states that trackers give a dependency no owner, need-by date or status of its own; the research's limitation says only that no primary source fixes a dependency record's fields.
- L2.42: the University of Essex page failed with a TLS error (limitations), is not in research.json's sources, and no claim cites it, so it is not a reference of this guideline.
- L2.43: Atlassian's RAID-log and project-dependency articles did not render (limitations), are not in research.json's sources, and no claim cites them.
- L2.44: the IEEE Computer Society article is not in research.json's sources and no claim cites it.
- L2.45: the restored reference names the May 2025 edition; https://kanbanguides.org/english/ is not in research.json's sources (kanban-guide-unblock-and-review cites the 2025.5 URL only).
- L2.46: it is the prior rule's wording citing claims that are not in research.json (identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies); no rule keeps its prior wording, and "stakeholders and partners" and "inbound dependencies other projects raise" are in no current claim.
- L2.47: prior wording citing claims absent from research.json (test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows); "an owner who verifies" and "taken as known to everyone" are in no current claim.
- L2.48: prior wording citing linear-update-reminders-and-staleness, absent from research.json; "reconciled before the record is relied on again" is not in linear-update-staleness (see L2.2).
- L2.50: "to find which kinds of blocker recur and cost most" is not in leopold-cluster-blockers, the rule's only claim; the rest of the sentence is held by the rule.
- L2.54: R1.2 found that minimising dependencies "before the dependencies that remain are tracked" is an ordering none of the rule's claims states, and renamed the rule to `minimise-dependencies-between-teams`; restoring the clause would undo that fix.
- L2.55: "mandatory and discretionary" and "finish-to-start and the other sequencing types" come from the PMBOK Guide, which the research could not read (limitations); no claim holds them, so the slot lists only the schemes apm-prince2-internal-external, apm-msp-three-dependency-types and apm-document-type-source-spec-timeline give.
- L2.56: the RAID log's Monitoring, In review, In progress and Blocked values are in no claim (Atlassian's RAID-log article could not be read, limitations); the slot lists the values github-issue-dependencies, github-project-status-updates, linear-health-values, jira-flag and ntt-risk-drives-rag-escalation give.

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "`identify-dependencies-during-planning`: the dependencies were identified in planning with the other teams, stakeholders and partners, inbound ones included." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 0% of its content words; at least 80% needed
- L3.2: Lossless failure: "`stale-status-is-a-signal`: a dependency whose status update is overdue is treated as stale, and its status is reconciled before it is relied on again." (moved to ['rationale']): 'rationale' holds 50% of its content words; at least 80% needed
- L3.3: Lossless failure: "No rule is a MUST in this version: `dependency-has-type-and-status`, that every dependency has a type and a status, and `blocked-dependency-linked-to-affected-work`, that every blocked or at-risk dependency is linked to the issues, milestones and deliverables it holds up, are SHOULD rules, each kept or its departure stated." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 71% of its content words; at least 80% needed
- L3.4: Lossless failure: "The same dependency as a RAID-log entry:" (moved to ['examples']): a lead-in maps to the rules it introduced
- L3.5: Lossless failure: "A dependency is easily confused with an assumption, and one obvious to some people is invisible to others, which is why an assumed delivery is tested until it can be stated as a dependency." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 59% of its content words; at least 80% needed
- L3.6: Lossless failure: "Most rules are recommendations because the sources are: APM, the University of Essex and Atlassian write "should", "needs" and "consider", and none makes any field mandatory for every dependency." (moved to ['rationale']): 'rationale' holds 50% of its content words; at least 80% needed
- L3.7: Lossless failure: "The earlier text held two MUST rules, each kept with no exception: `dependency-has-type-and-status`: every dependency has a type and a status; `blocked-dependency-linked-to-affected-work`: every blocked or at-risk dependency is linked to the milestones or todos it affects." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 64% of its content words; at least 80% needed
- L3.8: Lossless failure: "The two MUST rules were the prior text kept for the owner: the research supports a type and status on each dependency, and a link from a blocked dependency to the work it affects, only at SHOULD, and whether they stay must-hold checks was the owner's decision, which the routing has now settled at SHOULD, so both are written afresh from the research at SHOULD." (moved to ['rationale']): 'rationale' holds 49% of its content words; at least 80% needed
- L3.9: Lossless failure: "A second check found several claims only partly supported by their quotes, among them the RAID-log fields, the internal-and-external classes, the Azure Boards and Jira Plans markers and the regular-review points, which is a further reason no rule here is a MUST; review "when a change is proposed" and an intermediate class between projects of one organisation are left out of the rules because their quotes do not hold them." (moved to ['rationale']): 'rationale' holds 43% of its content words; at least 80% needed
- L3.10: Lossless failure: "Several other questions the previous version left open for the owner are now settled by the research: which status vocabulary a dependency uses (the trackers' On track, At risk and Off track for projects, plus Blocked, or another set) is the team's own `dependency-status-vocabulary` setting; what a dependency's type means (internal or external, inward or outward, mandatory or discretionary, or what it is on) is the team's own `dependency-type-vocabulary` setting; when a blocked or at-risk dependency is escalated (at a review cadence, once its need-by date is forecast to be missed, or at a named forum) is answered by `escalate-when-forecast-to-miss-need-by-date` for a forecast miss and by the team's `blocked-dependency-escalation-threshold` for a blocked one; and whether a dependency at risk is also entered in the risk register or stays only in the dependency record is answered by `at-risk-dependency-logged-as-risk`, which registers it on the risk log ([adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63))." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 46% of its content words; at least 80% needed
- L3.11: Lossless failure: "The advice to plan for a late, broken or incomplete delivery rests on one Microsoft engineer's account from 2008, which notes that most teams assume the opposite; a second check found its quote does not hold the advice to scout the delivery through intermediate drops, so the rule leaves that out and stands at SHOULD only." (moved to ['rationale']): 'rationale' holds 61% of its content words; at least 80% needed
- L3.12: Lossless failure: "The advice to remove dependencies rather than manage them comes from LeSS, Team Topologies and DORA, which organise teams so they do not wait on each other; LeSS reads a felt need for a Scrum of Scrums as a sign of unnecessary dependency." (moved to ['rationale']): 'rationale' holds 44% of its content words; at least 80% needed
- L3.13: Lossless failure: "In planning, ask the other teams, stakeholders and partners what the work waits on; they know of hidden dependencies." (moved to ['intro']): 'intro' holds 55% of its content words; at least 80% needed
- L3.14: Lossless failure: "Capture the dependencies other projects raise on the team as well." (moved to ['intro']): 'intro' holds 57% of its content words; at least 80% needed
- L3.15: Lossless failure: "A delivery the team only assumes, such as a vendor's feature by a certain date, gets an owner who verifies it until it can be written in this form." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 47% of its content words; at least 80% needed
- L3.16: Lossless failure: "Give it an owner, and send it to the owner of the other project or team so it is confirmed there and appears in their dependency log too." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 0% of its content words; at least 80% needed
- L3.17: Lossless failure: "A tracker's single-select field holds such a list, and a date field holds the need-by date." (moved to ['intro']): 'intro' holds 46% of its content words; at least 80% needed
- L3.18: Lossless failure: "GitHub recommends automating updates so the project stays current." (moved to ['dependency-status-values']): 'dependency-status-values' holds 0% of its content words; at least 80% needed
- L3.19: Lossless failure: "Review the dependencies at the meetings the team already holds: status meetings, steering reviews, sprint planning, the Daily Scrum." (moved to ['slots']): 'slots' holds 57% of its content words; at least 80% needed
- L3.20: Lossless failure: "Jira Plans treats work-item links as Blocks dependencies, draws an off-track dependency in red on its dependencies view and program board, calculating off-track from the schedule, and can show only the off-track ones." (moved to ['flag-at-risk-or-blocked-dependencies']): 'flag-at-risk-or-blocked-dependencies' holds 69% of its content words; at least 80% needed
- L3.21: Lossless failure: "**A RAID log** records an owner, a due date and a status for each entry by hand, but links nothing." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 8% of its content words; at least 80% needed
- L3.22: Lossless failure: "No tracker gives a dependency its own owner, need-by date or status; these come from the item's or the project's fields." (moved to ['rationale']): 'rationale' holds 73% of its content words; at least 80% needed
- L3.23: Lossless failure: "University of Essex, *Dependency management*: https://www.essex.ac.uk/staff/strategic-project-delivery/dependency-management" (moved to ['rationale']): 'rationale' holds 47% of its content words; at least 80% needed
- L3.24: Lossless failure: "Atlassian, *RAID log* and *Project management dependencies*: https://www.atlassian.com/agile/project-management/raid-log, https://www.atlassian.com/agile/project-management/project-management-dependencies" (moved to ['at-risk-dependency-logged-as-risk']): 'at-risk-dependency-logged-as-risk' holds 48% of its content words; at least 80% needed
- L3.25: Lossless failure: "IEEE Computer Society, *How to Properly Map Out Project Dependencies For Better Management*: https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/" (moved to ['intro']): 'intro' holds 27% of its content words; at least 80% needed
- L3.26: Lossless failure: "**identify-dependencies-during-planning**: A team SHOULD identify its dependencies during planning, together with the other teams, stakeholders and partners who know of hidden ones, and including the inbound dependencies other projects raise (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)" (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 5% of its content words; at least 80% needed
- L3.27: Lossless failure: "**stale-status-is-a-signal**: A dependency whose status update is overdue SHOULD be treated as a sign that its record is stale, and its status reconciled before the record is relied on again (claim: linear-update-reminders-and-staleness)" (moved to ['stale-status-is-a-signal']): 'stale-status-is-a-signal' holds 63% of its content words; at least 80% needed
- L3.28: Lossless failure: "**analyse-resolved-blockers**: A team MAY cluster its resolved dependency blockers by internal and external causes, then by what they have in common, tallying their blocked days, to find which kinds of blocker recur and cost most (claim: cluster-blockers-internal-external)" (moved to ['analyse-resolved-blockers']): 'analyse-resolved-blockers' holds 77% of its content words; at least 80% needed
- L3.29: Lossless failure: "**reduce-dependencies-before-tracking**: Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams before the dependencies that remain are tracked, so that each can complete its work without waiting on another (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)" (moved to ['minimise-dependencies-between-teams']): 'minimise-dependencies-between-teams' holds 68% of its content words; at least 80% needed
- L3.30: Lossless failure: "`dependency-type-vocabulary`: the scheme a dependency's type is taken from, named by `dependency-has-type-and-status`; it takes one type scheme or a combination, such as internal, intra and external, inward and outward, mandatory and discretionary, finish-to-start and the other sequencing types, or the team's own list." (moved to ['slots']): 'slots' holds 75% of its content words; at least 80% needed
- L3.31: Lossless failure: "`dependency-status-vocabulary`: the short preset list a dependency's status is taken from, named by `dependency-status-values`; it takes a list that holds a value marking a dependency as blocked, such as a RAID log's Monitoring, In review, In progress and Blocked, the trackers' health set On track, At risk and Off track plus Blocked, Jira's single Impediment flag beside the item's own status, or the team's own list." (moved to ['slots']): 'slots' holds 74% of its content words; at least 80% needed
