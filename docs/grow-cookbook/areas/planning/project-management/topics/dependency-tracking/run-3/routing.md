# Routing: dependency-tracking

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
