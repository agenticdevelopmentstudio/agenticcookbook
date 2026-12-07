# Routing: milestone-scheduling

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
