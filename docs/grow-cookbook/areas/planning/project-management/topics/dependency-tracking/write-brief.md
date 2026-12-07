# Write brief: dependency-tracking

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/current.md)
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

- R1.1: `rules.md`, `track-dependency-availability-and-status` and `review-dependencies-at-regular-points`: two rules require the same practice and are left separate (criteria 5, merge; rule-ownership-and-strength `overlapping-rules-merge-at-lower-strength`). Both require a team to keep watching each dependency's status over time, and both cite `ntt-review-regularly`; the research states them as one practice ("Review dependencies regularly, because their status changes (ntt-review-regularly). Monitor fulfilment once work is under way (projectone-regular-monitoring)", research.md, "Review and report"). Monitoring a dependency "throughout its life" is the same activity as reviewing it at the points a cadence sets; the cadence rule is the narrower case and binds. Fix: merge them into one SHOULD rule that monitors each dependency's progress and status from agreement to fulfilment at the points the team's `dependency-review-cadence` sets, and controls the changes made to it. Cite the union of the two citations (`apm-monitor-throughout-life`, `projectone-regular-monitoring`, `ntt-review-regularly`, `azure-regular-review`, `kanban-guide-unblock-and-review`). Keep the survivor's name as the one the slot names, and point the `dependency-review-cadence` line in `## Slots` at it. Add the merged-away name to renames.json and update `a-build-must-establish.md`, `a-complete-review-must-establish.md` (the SHOULD list and the slot line) and `what-a-reviewer-looks-for.md` to match.
- R1.2: `rules.md`, `dependency-has-type-and-status` ("its timeline") and `dependency-has-need-by-date`: the same field is required twice under two names (criteria 5, merge; recipe-quality cross-recipe-consistency `must-adopt-established-terms`, no synonyms for one concept). The research equates APM's "timeline" with the date the dependency is needed by. `apm-agree-timelines-with-source` agrees the timeline "through specifying when required". research.md line 11 reads "Agree the timeline with the dependency's source", which is the guideline's `need-by-date-agreed-with-source`. The guideline's own example row has a Need-by column and no separate Timeline. Every instance: `rules.md` `dependency-has-type-and-status`; `intro.md` ("type, source, specification, timeline, status, … and a need-by date"); `a-build-must-establish.md` `dependency-has-type-and-status` line; `what-a-reviewer-looks-for.md` ("its source, specification, timeline and status … and a need-by date"); `recording-and-tracking-a-dependency.md` step 3 ("specification, timeline, owner and need-by date"). Fix: take "timeline" out of `dependency-has-type-and-status` and leave the date to `dependency-has-need-by-date`, or state in that rule that the dependency's timeline is its need-by date. Make the same change in each listed place.
- R1.3: `rules.md`, `stale-status-is-a-signal`: the SHOULD outruns its only claim (criteria 2 and 3). `linear-update-staleness` (trust 52, which the second check refuted as only partly supported) describes an optional feature of one tool: "Admins can enable update reminders"; Linear marks an overdue project update. The research says this is not a convention: "Only Linear makes a stale update visible on its own" (research.md, "How they compare"). One tool's optional feature is neither a mandating source nor a shared tool convention, so it supports a permission (rule-ownership-and-strength `strength-follows-evidence`). The sibling [risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63) holds the same Linear feature at MAY in `flag-overdue-risk-reviews`, so the two topics also disagree on one piece of evidence (cross-recipe-consistency). I checked every other rule for this class: SHOULD resting only on one tool's optional feature. `stale-status-is-a-signal` is the only instance. The flagging and linking rules rest on a convention all four trackers share, and the other single-claim SHOULD rules cite claims that state advice. Fix: lower the rule to MAY. Move it from the SHOULD list to the MAY list in `a-complete-review-must-establish.md`, write its `a-build-must-establish.md` line as "where used", and soften the matching sentence in `rationale.md` ("a stale status treated as a warning sign") and in `what-a-reviewer-looks-for.md` ("that an overdue update shows").
- R1.4: `rationale.md`, third paragraph: one sentence repeats what the paragraph has already said. "No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples." The preceding sentences already give the reason for each of the four slots, PRINCE2's per-project tolerances and the one-month example. Fix: delete the sentence.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`identify-dependencies-during-planning`: the dependencies were identified in planning with the other teams, stakeholders and partners, inbound ones included.": judged fail by independent judge (opus): The reason's evidence is true for stakeholders and partners, but research claim apm-document-type-source-spec-timeline documents interdependencies typed inward or outward, which supports recording the dependencies others place on the team; no rule or part carries capturing them (slots names inward and outward only as a type label).
- L2.2: Lossless failure: "`map-internal-and-external-dependencies`: each dependency is recorded and marked internal or external." (moved to ['rationale']): judged fail by independent judge (opus): Lost: the requirement that each dependency is marked internal or external; rationale only describes the mark informatively, and the map-internal-and-external-dependencies rule and the build bar now ask only that internal and external dependencies are defined. No rule or part carries the marking requirement.
- L2.3: Lossless failure: "`test-assumed-dependency`: each assumed delivery has an owner verifying it, until it is stated as a dependency with its source and need-by date." (moved to ['test-assumed-dependency', 'a-build-must-establish', 'dependency-owner-agreed-on-both-sides']): judged fail by independent judge (opus): Kept: testing until stated as who delivers what by which date (test-assumed-dependency, build bar). Lost: the owner who verifies the assumed delivery; dependency-owner-agreed-on-both-sides gives an owner only to a dependency, and no rule or part gives an assumption an owner.
- L2.4: Lossless failure: "`dependency-status-values`: each status comes from the team's `dependency-status-vocabulary`, a short preset list that includes a blocked value." (moved to ['slots', 'rationale']): judged fail by independent judge (opus): Kept: status from the team's dependency-status-vocabulary, a preset list (slots). Lost: that the list is short, and the requirement of a blocked value is weakened to a list that can mark blocked or at risk. No rule or part says short; slots carries only the weakened blocked-or-at-risk form.
- L2.5: Lossless failure: "`track-dependency-availability-and-status`: each dependency's status is tracked for its whole life." (moved to ['what-a-reviewer-looks-for']): 'what-a-reviewer-looks-for' holds 57% of its content words; at least 80% needed
- L2.6: Lossless failure: "`at-risk-dependency-reviewed-against-milestones`: each dependency threatening the project is reviewed for its effect on milestones." (moved to ['intro']): judged fail by independent judge (opus): The intro does not mention reviewing a threatening dependency against milestones. The content is carried by the rule at-risk-dependency-reviewed-against-milestones, its a-build-must-establish item and what-a-reviewer-looks-for (reviewed against milestones).
- L2.7: Lossless failure: "`rescope-to-remove-difficult-dependency`: where used, the re-scoping and the dependency it removed are recorded." (moved to ['a-build-must-establish']): judged fail by independent judge (opus): Lost: that the re-scoping and the dependency it removed are recorded; the build bar now checks only that the re-scope removed the dependency. No rule or part requires the record (the review bar only notes where a MAY rule was used).
- L2.8: Lossless failure: "Each SHOULD rule is kept or its departure is stated: `identify-dependencies-during-planning`, `map-internal-and-external-dependencies`, `test-assumed-dependency`, `dependency-has-type-and-status`, `dependency-owner-agreed-on-both-sides`, `dependency-confirmed-by-other-side`, `dependency-has-need-by-date`, `need-by-date-agreed-with-source`, `dependency-status-values`, `track-dependency-availability-and-status`, `review-dependencies-at-regular-points`, `stale-status-is-a-signal`, `include-dependencies-in-status-reports`, `report-dependency-changes`, `flag-at-risk-or-blocked-dependencies`, `blocked-dependency-linked-to-affected-work`, `record-blocker-reason`, `keep-resolved-dependency-blockers`, `at-risk-dependency-logged-as-risk`, `at-risk-dependency-reviewed-against-milestones`, `escalate-unresolved-blocked-dependency`, `escalate-when-forecast-to-miss-need-by-date`, `plan-for-late-dependency-delivery`, `reduce-dependencies-before-tracking`." (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): Every listed SHOULD rule is still kept or its departure stated under its current or aliased name, except stale-status-is-a-signal, which is now a MAY rule noted only where used. No rule or part carries it at SHOULD; a-complete-review-must-establish lists it among the MAY rules.
- L2.9: Lossless failure: "| Category | Description | Internal or external | Owner | Confirmed by | Need-by | Status | Blocked because | Days blocked |" (moved to ['examples', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Kept: Description, Owner, Need-by, Status, Blocked because, Days blocked, and Internal or external as a Type column; Confirmed by as Agreed by. Lost: the Category column (the RAID-log category); no rule or part carries it.
- L2.10: Lossless failure: "| Dependency | Identity team delivers the token-refresh endpoint | External | Priya (mobile) | Sam (identity), in the identity team's log | 2026-12-15 | Blocked | Waiting on security review | 4 days |" (moved to ['examples']): judged fail by independent judge (opus): Kept: the description, External type, owner, need-by date, status, reason and days blocked. Lost: that the identity team holds the dependency in its own log, and the Dependency category; no rule or part carries either.
- L2.11: Lossless failure: "Find the delivery dependencies a team waits on during planning, with the teams that know of them, test each assumed delivery until it is a stated dependency, and record each one with an agreed owner, a need-by date, a type and a status, the type and the status taken from the team's own short preset lists." (moved to ['intro', 'slots', 'recording-and-tracking-a-dependency']): judged fail by independent judge (opus): Kept: identify in planning with the teams involved (recording step 1), test assumptions, record an agreed owner, need-by date, type and status from the team's vocabularies (intro, slots). Lost: that the preset lists are short; no rule or part says short.
- L2.12: Lossless failure: "A record nobody updates goes stale, which is why the rules ask for regular review, a preset status list and a stale status treated as a warning." (moved to ['rationale']): judged fail by independent judge (opus): Kept: regular review and a preset status list answer a stale record. Lost: a stale status treated as a warning is weakened to a permission to mark an overdue update (rationale, stale-status-is-a-signal at MAY); no rule or part carries it at the old strength.
- L2.13: Lossless failure: "No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples." (moved to ['rationale', 'slots']): the matched clause drops its negation (in 'so the type vocabulary is a slot too.') | the word(s) 'only' (in 'GovS 002 and PRINCE2 set escalation by tolerances that the levels above fix per project')
- L2.14: Lossless failure: "Capture the dependencies other projects raise on the team as well.": judged fail by independent judge (opus): The reason is not true: research claim apm-document-type-source-spec-timeline has the project evaluate and document its interdependencies typed inward or outward, which supports capturing the dependencies others place on the team; no rule or part carries capturing them.
- L2.15: Lossless failure: "Record the dependency in one place the team already reads: a RAID log, which keeps risks, assumptions, issues and dependencies in one list, or the tracker's blocked-by and blocking links." (moved to ['recording-and-tracking-a-dependency', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Kept: record it in the one place the team already reads, such as the tracker's blocked-by and blocking links. Lost: the RAID log as that place and its description as one list of risks, assumptions, issues and dependencies; no rule or part mentions a RAID log.
- L2.16: Lossless failure: "Give it a type from the team's `dependency-type-vocabulary`, and set its status from the team's preset list, its `dependency-status-vocabulary`." (moved to ['rationale']): judged fail by independent judge (opus): The rationale explains the type and status vocabularies as slots but does not carry the instruction to give each dependency a type and set its status from them. Carried by recording-and-tracking-a-dependency steps 3 and 4, dependency-has-type-and-status and dependency-status-values.
- L2.17: Lossless failure: "When one is blocked, flag it where the team will see it, note why, and count the days it stays blocked." (moved to ['recording-and-tracking-a-dependency']): judged fail by independent judge (opus): Kept: flag it where the team sees it and note why. Weakened: counting the days blocked is now only 'if the team chooses' (an unkeyed instruction dropped to MAY); only count-days-dependency-blocked (MAY) carries it.
- L2.18: Lossless failure: "**Linear** shows blockers with an orange flag and blocked work with a red flag in the issue sidebar, and moves the relation to Related once the blocker is resolved." (moved to ['recording-and-tracking-a-dependency']): judged fail by independent judge (opus): Kept: orange flag for a blocker, red for blocked work, the relation kept under Related once resolved. Lost: that the flags show in the issue sidebar; no part carries it.
- L2.19: Lossless failure: "**Jira** marks a blocked item with the Flagged field, whose one value is Impediment, visible to everyone in the space, with an optional comment." (moved to ['recording-and-tracking-a-dependency']): judged fail by independent judge (opus): Kept: the Flagged field with its one value Impediment and the optional comment. Lost: that the flag is visible to everyone in the space; no part says so of Jira (flag-at-risk-or-blocked-dependencies only asks for visibility to those on the affected work in general).
- L2.20: Lossless failure: "IEEE Computer Society, *How to Properly Map Out Project Dependencies For Better Management*: https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/": judged fail by independent judge (opus): The reason names no accepted evidence: research.json does not list the IEEE Computer Society article as unreadable or unverified, no claim id is named, and absence from the sources is not one of the accepted grounds.
- L2.21: Lossless failure: "Atlassian Support, Jira *Flag a work item* and Jira Plans dependencies: https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/, https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/view-and-manage-dependencies-on-the-program-board/" (moved to ['references']): judged fail by independent judge (opus): Kept: the Flag a work item and dependencies-report URLs. Lost: the configure-dependencies and program-board URLs; no part carries them.
- L2.22: Lossless failure: "Scaled Agile, *PI Planning*, *PI Objectives* and *ART Sync*: https://framework.scaledagile.com/pi-planning/, https://framework.scaledagile.com/pi-objectives/, https://framework.scaledagile.com/art-sync/" (moved to ['references']): judged fail by independent judge (opus): Kept: PI Planning and ART Sync. Lost: the PI Objectives page and URL; no part carries it.
- L2.23: Lossless failure: "*The Kanban Guide*: https://kanbanguides.org/english/, and its May 2025 edition: https://kanbanguides.org/the-kanban-guide/2025.5/" (moved to ['references']): judged fail by independent judge (opus): Kept: the May 2025 edition. Lost: the kanbanguides.org/english/ URL; no part carries it.
- L2.24: Lossless failure: "PRINCE2 Wiki, *Manage by exception* and *Progress*: https://prince2.wiki/Manage_by_exception, https://prince2.wiki/principles/manage-by-exception/, https://prince2.wiki/practices/progress/" (moved to ['references']): judged fail by independent judge (opus): Kept: the principles/manage-by-exception and practices/progress URLs. Lost: the https://prince2.wiki/Manage_by_exception URL; no part carries it.
- L2.25: Lossless failure: "**identify-dependencies-during-planning**: A team SHOULD identify its dependencies during planning, together with the other teams, stakeholders and partners who know of hidden ones, and including the inbound dependencies other projects raise (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)": judged fail by independent judge (opus): True for stakeholders, partners and the invalid claim ids, but research claim apm-document-type-source-spec-timeline (interdependencies typed inward or outward) supports recording the dependencies other projects place on the team, and no rule or part carries that.
- L2.26: Lossless failure: "**map-internal-and-external-dependencies**: A team SHOULD map each dependency it waits on, such as another team completing a component, an approval, a support function, a vendor or a decision from above, and mark whether it is internal, under the team's control, or external, beyond it (claims: internal-and-external-dependency-classes, dependency-examples-team-approval-vendor, support-functions-and-external-entities-main-delay)" (moved to ['map-internal-and-external-dependencies', 'rationale']): judged fail by independent judge (opus): Kept: every dependency the team waits on is defined, internal and external alike, with support functions and outside entities. Lost: marking each dependency internal or external; rationale only describes the mark informatively, and no rule or part requires it.
- L2.27: Lossless failure: "**test-assumed-dependency**: A delivery the team assumes another party will make SHOULD be given an owner who verifies the assumption and tests it until it is defined as a dependency, stated as what a named source delivers by the date the team needs it, rather than left assumed and taken as known to everyone (claims: test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows)" (moved to ['test-assumed-dependency', 'intro']): judged fail by independent judge (opus): Kept: the assumption is tested until stated as who delivers what by which date, rather than assumed. Lost: the owner who verifies the assumption, and that it is not to be taken as known to everyone; no rule or part carries either.
- L2.28: Lossless failure: "**dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification, its timeline and its status (claims: document-dependency-type-source-timeline, raid-entry-owner-due-date-status, internal-and-external-dependency-classes, dependency-type-taxonomies-vary)" (moved to ['dependency-has-type-and-status']): judged fail by independent judge (opus): Kept: type from the vocabulary, source, specification and status. Lost from the target: the timeline; it is carried by dependency-has-need-by-date (and the intro's need-by date).
- L2.29: Lossless failure: "**dependency-confirmed-by-other-side**: Each dependency SHOULD be communicated to the owner of the other project or team, so that the other side confirms it and tracks it in its own dependency log (claim: other-side-confirms-dependency)" (moved to ['dependency-confirmed-by-other-side', 'rationale', 'dependency-owner-agreed-on-both-sides']): judged fail by independent judge (opus): Kept: the other side is consulted and agrees to the dependency before the team relies on it. Lost: that the other side tracks it in its own dependency log; no rule or part carries it.
- L2.30: Lossless failure: "**track-dependency-availability-and-status**: A team SHOULD keep tracking each dependency's status throughout the project lifecycle (claims: manage-dependencies-throughout-lifecycle, raid-entry-owner-due-date-status, tracker-health-on-track-at-risk-off-track)" (moved to ['track-dependency-availability-and-status']): 'track-dependency-availability-and-status' holds 73% of its content words; at least 80% needed
- L2.31: Lossless failure: "**review-dependencies-at-regular-points**: A team SHOULD review its dependencies at the regular points its `dependency-review-cadence` sets (claims: review-dependencies-regularly, kanban-guide-unblock-and-review, linear-update-reminders-and-staleness)" (moved to ['review-dependencies-at-regular-points']): the matched clause drops its SHOULD (in 'at the points its `dependency-review-cadence` sets')
- L2.32: Lossless failure: "**include-dependencies-in-status-reports**: Dependencies SHOULD be included in the team's standard status reports (claim: communicate-dependency-changes)" (moved to ['include-dependencies-in-status-reports']): judged fail by independent judge (opus): The rule now has progress reports cover only the risks, issues and decisions dependencies carry, not the dependencies themselves. what-a-reviewer-looks-for carries the full check that dependencies appear in progress reports.
- L2.33: Lossless failure: "**at-risk-dependency-reviewed-against-milestones**: A dependency assessed as a risk to the project, or threatened such as by lateness, SHOULD be reviewed for its effect on the project's milestones and on the deliverables that wait on it (claim: threats-reviewed-against-milestones)" (moved to ['intro', 'at-risk-dependency-reviewed-against-milestones']): judged fail by independent judge (opus): Kept: review for schedule implications on milestones. Lost: review of its effect on the deliverables that wait on it; no rule or part carries it (blocked-dependency-linked-to-affected-work only links the work).
- L2.34: Lossless failure: "**escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-manage-by-exception, azure-delivery-plans-dependency-conflicts, jira-plans-off-track-dependencies, linear-project-dependency-violated)" (moved to ['escalate-when-forecast-to-miss-need-by-date']): judged fail by independent judge (opus): Weakened: the rule adds 'clearly' forecast, a condition the old rule lacked. a-build-must-establish, what-a-reviewer-looks-for and recording-and-tracking-a-dependency step 6 carry the unqualified forecast trigger.
- L2.35: Lossless failure: "`dependency-review-cadence`: the regular points at which the team reviews its dependencies, named by `review-dependencies-at-regular-points`; it takes a set of events, such as status meetings, steering reviews, sprint planning and reviews, or the Daily Scrum, a fixed interval, continuous review, or a combination of these." (moved to ['slots', 'intro']): judged fail by independent judge (opus): Kept: the review points as events, a fixed interval, continuous review or a combination. Lost: status meetings and steering reviews as example events; no rule or part names them.
- L2.36: Lossless failure: "Checks that the plan's dependencies were found in planning with the teams that hold them, including those other projects raised, that each is marked internal or external, and that each assumed delivery was tested until it was stated as a dependency." (moved to ['what-a-reviewer-looks-for', 'rationale']): judged fail by independent judge (opus): Kept: found in planning with the teams who know of them, internal and external, assumptions tested. Lost: inbound dependencies other projects raised, and the check that each is marked internal or external; no rule or part carries either.
- L2.37: Lossless failure: "Checks that statuses come from a short preset list that can mark a dependency blocked, that each status is tracked for the dependency's whole life and reviewed at regular points, at the team's `dependency-review-cadence`, that dependencies appear in the normal status reports and their changes reach the people affected, and that no status is stale." (moved to ['what-a-reviewer-looks-for', 'intro', 'stale-status-is-a-signal']): ['what-a-reviewer-looks-for', 'intro', 'stale-status-is-a-signal'] holds 79% of its content words; at least 80% needed

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `what-a-reviewer-looks-for.md`, third sentence: "statuses come from the team's preset list, its `dependency-status-vocabulary`, which can mark a dependency blocked". This check asks more than any rule or the slot. `dependency-status-values` asks only that a status comes from the vocabulary. The `dependency-status-vocabulary` line in `slots.md` accepts any list or flag set "that can mark a dependency blocked or at risk". The slot's own example of Linear's On track, At risk and Off track health has no blocked value (claim `linear-health-values`). The author's dispute L2.4 also says that no claim requires a blocked value. A team that uses the Linear health set keeps every rule and the slot, but it would still fail this check. This is the only instance in the changed text: the build line for `dependency-status-values` and the slot line were not changed and do not require a blocked value. Fix: write "which can mark a dependency blocked or at risk", which matches the slot, or drop the clause.
- R3.2: `intro.md` scope against the outward dependencies added this round: the scope sentence says the guideline covers "its delivery dependencies: what it waits on from other teams, vendors, support functions, tasks and decisions". The opening paragraph says "Identify the delivery dependencies a team waits on". The changed text now also asks for the outward dependencies other projects raise on the team, so the rules reach past the stated scope (recipe-quality completeness and cross-recipe-consistency: the scope must match what the rules cover). This happens in four places: `rules.md` `identify-dependencies-during-planning` ("the outward ones other projects raise on it"), its line in `a-build-must-establish.md`, step 1 of `recording-and-tracking-a-dependency.md`, and the first sentence of `what-a-reviewer-looks-for.md`. Within the rule itself, "the dependencies its work needs" also sits badly with "the outward ones other projects raise on it". Fix: widen the scope sentence and the opening paragraph of `intro.md` to cover the outward dependencies other projects raise on the team. In `identify-dependencies-during-planning`, write "identify its dependencies" in place of "the dependencies its work needs". This keeps the rule's citation of `apm-document-type-source-spec-timeline`, whose quote has the project document its interdependencies with a type of inward or outward.

Disputes so far (disputes.md):

- L2.1: The lost "stakeholders and partners" in the identify-dependencies-during-planning build line has no claim to stand on; safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning and ntt-identify-early speak of the people who plan and engineer the work and the teams involved, never stakeholders or partners. The inward/outward part is carried, citing apm-document-type-source-spec-timeline.
- L2.3: No claim gives an assumed delivery an owner who verifies it; apm-test-assumption, apm-dependency-statement and projectone-never-assume-on-time support testing the assumption until it is stated as who delivers what by when, which test-assumed-dependency carries.
- L2.4: No claim requires the status list to be short or to hold a blocked value; linear-health-values has On track, At risk and Off track only, and jira-flag and github-issue-dependencies set no list size, so dependency-status-values keeps only the preset list.
- L2.7: apm-rescope-extreme supports re-scoping to remove a difficult dependency but says nothing of recording the re-scoping or the dependency removed, and no other claim does.
- L2.8: stale-status-is-a-signal cannot be held at SHOULD; its only claim, linear-update-staleness, was refuted in part by the second check and describes one tool's optional feature (Linear's update reminders), so under rule R1.3 it supports only MAY.
- L2.9: The RAID log and its category column rest on Atlassian's RAID-log articles, which research.json lists as unreadable, so no claim can carry them.
- L2.10: That the identity team keeps the dependency in its own log rests on the University of Essex page research.json lists as unreadable, and the Dependency category on the unreadable Atlassian RAID-log articles.
- L2.11: No claim requires the type or status lists to be short; apm-msp-three-dependency-types and linear-health-values give lists and call for no brevity.
- L2.12: Treating a stale status as a warning at SHOULD rests only on linear-update-staleness, refuted in part by the second check and one tool's optional feature, so it supports only the MAY rule the rationale now explains.
- L2.15: Recording the dependency in a RAID log rests on Atlassian's RAID-log articles, listed unreadable in research.json; the one place the team already reads is carried by keep-one-source-of-truth-for-a-dependency.
- L2.19: jira-flag supports the Flagged field, its one value Impediment and the optional comment, but neither it nor any other claim says the flag is visible to everyone in the space.
- L2.25: The prior identify-dependencies-during-planning wording named stakeholders and partners, which no claim names (see L2.1); the rest is carried by the current rule.
- L2.27: The prior test-assumed-dependency wording gave the assumption an owner who verifies it and spoke of it being taken as known to everyone; no claim supports either (projectone-never-assume-on-time is about on-time delivery).
- L2.29: That the other side tracks the dependency in its own log rests on the University of Essex page research.json lists as unreadable; consultation and agreement are carried by dependency-confirmed-by-other-side citing projectone-supplier-agrees and apm-signoff-agreement.
- L2.35: No claim names status meetings or steering reviews as review points; azure-regular-review, scrum-guide-impediments, kanban-guide-unblock-and-review and ntt-review-regularly give sprint events, the Daily Scrum, continuous or interval review, so the dependency-review-cadence slot keeps those forms only.

## Lossless entries failed before round 4

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "**dependency-status-values**: A dependency's status SHOULD be taken from the team's `dependency-status-vocabulary`, a short preset list of values, one of which marks the dependency as blocked (claims: tracker-health-on-track-at-risk-off-track, raid-entry-owner-due-date-status, jira-flag-impediment, linear-blocked-by-flags, github-issue-dependencies-blocked-icon, status-vocabularies-vary)" (dropped: Prior rule wording. Research claims github-issue-dependencies, github-project-status-updates and linear-health-values support setting a status from preset values; no claim requires the list to be short or to hold a blocked value, the RAID-log statuses rest on the unreadable Atlassian articles, and its cited ids are not research claims.): judged fail by independent judge (opus): The reason's evidence is not all true: it says the rule's cited ids are not research claims, but linear-blocked-by-flags is a current research claim; the rest holds (no claim requires a short list or a blocked value, and the RAID statuses rest on the unreadable Atlassian articles).

## Round 4 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- lossless escalate-unresolved-blocked-dependency (reaches vs passes): the claims support passing, not reaching; prince2-exception-forecast escalates when a forecast deviates beyond tolerance, govs002-tolerances needs no escalation within tolerance, and prince2-mbe-time-tolerance escalates only beyond the tolerance, so step 6 and what-a-reviewer-looks-for were changed to passes/passed and the entry is marked revised naming those claims.
- lossless what-a-reviewer-looks-for (short preset list): no claim requires a short status list; linear-health-values, jira-flag, github-issue-dependencies and github-project-status-updates set no list size (as L2.4 and L2.11), so the entry is marked revised naming those claims rather than restoring 'short'.
- lossless a-build-must-establish line for escalate-unresolved-blocked-dependency (reached vs passed): the claims support passing the threshold, not reaching it; prince2-exception-forecast escalates when a forecast deviates beyond tolerance, govs002-tolerances needs no escalation within tolerance, and prince2-mbe-time-tolerance escalates only beyond the tolerance, so the entry is marked revised naming those claims.
- lossless recording-and-tracking-a-dependency escalation step (reached vs passed): the claims support passing the threshold, not reaching it; prince2-exception-forecast escalates when a forecast deviates beyond tolerance, govs002-tolerances needs no escalation within tolerance, and prince2-mbe-time-tolerance escalates only beyond the tolerance, so the entry is marked revised naming those claims.
- lossless what-a-reviewer-looks-for 'Above all' sentence (reached vs passed): the claims support passing the threshold, not reaching it; prince2-exception-forecast escalates when a forecast deviates beyond tolerance, govs002-tolerances needs no escalation within tolerance, and prince2-mbe-time-tolerance escalates only beyond the tolerance, so the entry is marked revised naming those claims.
- lossless rationale Kanban Guide sentence (requires vs has): kanban-guide-unblock-and-review lists unblocking blocked work only as one form active management 'can take', so no claim supports saying the guide requires it; the entry is marked revised naming that claim.
- lossless keep-resolved-dependency-blockers prior rule: the sentence is carried at SHOULD by the rule keep-resolved-dependency-blockers (citing leopold-keep-resolved-blockers) and its a-build-must-establish line, so the entry now targets those two rather than what-a-reviewer-looks-for and keep-one-source-of-truth-for-a-dependency.
- lossless dependency-status-values prior rule (dropped reason): corrected the reason, which wrongly said none of the rule's cited ids is a research claim; linear-blocked-by-flags is a current claim but requires no short list, and the other five cited ids are not research claims.
