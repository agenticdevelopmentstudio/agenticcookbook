# Routing: dependency-tracking

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **dependency-has-type-and-status** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Each dependency is documented with its type, source, specification and timeline. (Association for Project Management; claim `document-dependency-type-source-timeline`)
  - from: A RAID log tracks dependencies alongside risks, assumptions and issues, each entry with a description, an owner, a due date and a status, one example status being Blocked. (Atlassian; claim `raid-entry-owner-due-date-status`)
  - from: Delivery dependencies are classified by whether they are under the team's control: internal ones inside the project and external ones beyond it, such as another project's product or a decision from above, with some guidance adding an intermediate class between projects of one organisation. (Association for Project Management; IEEE Computer Society; University of Essex; claim `internal-and-external-dependency-classes`)
- **blocked-dependency-linked-to-affected-work** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitHub's own project guidance recommends clearly defining which issues are blocked by, or blocking, other issues. (GitHub Docs; claim `github-projects-define-blockers`)
  - from: GitHub Issues records blocked-by and blocking links between issues and marks blocked issues with a Blocked icon on project boards and the Issues page. (GitHub Docs; claim `github-issue-dependencies-blocked-icon`)
  - from: Linear marks issues as blocked by or blocking other issues, shows them with an orange or red flag, and moves the relation under Related once the blocker is resolved. (Linear Docs; claim `linear-blocked-by-flags`)
  - from: Azure Boards Delivery Plans link dependent work with predecessor / successor links across teams, mark scheduling conflicts red, and recommend addressing red indicators promptly. (Microsoft Learn; claim `azure-delivery-plans-dependency-conflicts`)
  - from: A threat to a dependency, such as lateness, is fed into risk management and reviewed for its effect on milestones and on the deliverables that wait on it. (Association for Project Management; University of Essex; claim `threats-reviewed-against-milestones`)

## Leave out

none

## Slots

- **dependency-type-vocabulary** (slot `dependency-type-vocabulary`): declare `dependency-type-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Sources classify dependencies by different type schemes (internal / intra / external, inward / outward, mandatory / discretionary, finish-to-start and the other sequencing types), so no one type vocabulary is standard. (Association for Project Management; IEEE Computer Society; Atlassian; claim `dependency-type-taxonomies-vary`)
  - from: Delivery dependencies are classified by whether they are under the team's control: internal ones inside the project and external ones beyond it, such as another project's product or a decision from above, with some guidance adding an intermediate class between projects of one organisation. (Association for Project Management; IEEE Computer Society; University of Essex; claim `internal-and-external-dependency-classes`)
- **dependency-status-vocabulary** (slot `dependency-status-vocabulary`): declare `dependency-status-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Tools and practice articles use different status vocabularies for tracked items (a RAID log's Monitoring / In review / In progress / Blocked, a health set, Jira's single Impediment flag), so no one vocabulary is standard. (Atlassian; GitHub Docs; Atlassian Support; claim `status-vocabularies-vary`)
  - from: Trackers give project-level status updates a health value from a short set such as On track, At risk and Off track. (GitHub Docs; Linear Docs; claim `tracker-health-on-track-at-risk-off-track`)
- **dependency-review-cadence** (slot `dependency-review-cadence`): declare `dependency-review-cadence` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Dependencies are reviewed at regular points such as status meetings, steering reviews, sprint planning and reviews, and again when a change is proposed. (University of Essex; Atlassian; Microsoft Learn; claim `review-dependencies-regularly`)
  - from: The Kanban Guide makes unblocking blocked work and keeping items from ageing part of actively managing the workflow, with active items reviewed continuously, at regular intervals, or both. (Kanban Guides; claim `kanban-guide-unblock-and-review`)
  - from: Linear reminds owners to post updates on a configurable cadence and marks a project whose update is overdue, turning its health icon grey when it stays overdue; a RAID log not updated regularly must have its outdated statuses reconciled before it is useful again. (Linear Docs; Atlassian; claim `linear-update-reminders-and-staleness`)
- **blocked-dependency-escalation-threshold** (slot `blocked-dependency-escalation-threshold`): declare `blocked-dependency-escalation-threshold` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: PRINCE2 sets the tolerance that triggers escalation per project and per level, giving only examples, not a fixed value. (prince2.wiki; claim `prince2-tolerances-set-per-project`)
  - from: SAFe's ART Sync is the escalation point for cross-team impediments that teams cannot resolve locally. (Scaled Agile Framework; claim `safe-art-sync-escalation-point`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
