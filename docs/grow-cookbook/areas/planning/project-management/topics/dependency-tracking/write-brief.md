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
