---
id: 023d4c91-d797-4e82-880c-a4ad7906a54a
title: "Milestone Scheduling"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Define milestones as key events linked by logic, check chains for cycles, find the critical path, hold contingency, status on a date, explain date changes."
platforms: []
tags:
  - milestones
  - scheduling
  - critical-path
  - project-management
  - planning
depends-on: []
related:
  - 3f978ba7-c8c1-4b53-8fda-12e5a6966b75
  - f264cc0b-45d3-4593-a437-7371610c5a8a
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
references:
  - https://www.gao.gov/assets/d1689G.pdf
  - https://www.nasa.gov/pdf/420297main_NASA-SP-2010-3403.pdf
  - https://apm.org.uk/resources/what-is-project-management/what-is-scheduling-in-project-management/
  - https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/sharing-project-updates
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects
  - https://linear.app/docs/project-milestones
  - https://linear.app/docs/project-dependencies
  - https://linear.app/docs/use-cycles
  - https://linear.app/docs/initiative-and-project-updates
  - https://support.atlassian.com/jira-software-cloud/docs/what-are-dependencies-in-advanced-roadmaps
  - https://support.atlassian.com/jira-software-cloud/docs/troubleshoot-warnings-on-your-timeline-in-advanced-roadmaps
  - https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/
  - https://support.atlassian.com/jira/kb/how-to-identify-cyclic-issue-links-or-loops-in-jira/
  - https://support.microsoft.com/en-us/article/49988375-7b43-4e55-abeb-d21e6ed9bff8
  - https://docs.python.org/3/library/graphlib.html
  - https://en.wikipedia.org/wiki/Topological_sorting
  - https://en.wikipedia.org/wiki/Critical_path_method
  - https://en.wikipedia.org/wiki/Critical_chain_project_management
  - https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.dag_longest_path.html
  - https://www.scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://www.peoplecert.org/news-and-announcements/prince2-7-issues
  - http://prince2.wiki/practices/progress/
  - https://framework.scaledagile.com/PI-planning
  - https://framework.scaledagile.com/roadmap
  - https://basecamp.com/shapeup/1.2-chapter-03
  - https://www.joelonsoftware.com/2007/10/26/evidence-based-scheduling/
  - https://www.construx.com/wp-content/uploads/2019/02/CxWhitePaper_ConeOfUncertainty.pdf
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Milestone Scheduling

Define each milestone as a zero-duration key event, link milestones and the work between them by logic rather than fixed dates, keep the dependency chains free of cycles and find the critical path. Take status against a status date, keep a baseline, explain every change to a milestone date, and name the issue or risk behind every blocked or at-risk milestone.

This guideline covers how a delivery team defines milestones, sequences the work between them, sets their target dates, keeps the schedule current, checks the dependency chains for cycles, finds the critical path, holds contingency, forecasts and commits to dates, and accounts for milestones that are at risk or blocked. Delivery dependencies on other teams are covered by [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75), tasks and their blockers by [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a), and the general convention for linking project records by its own guideline, [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660). A team following this guideline meets the rules below; each rule's keyword says how strictly.

## Rules

### Defining milestones

- **define-and-sequence-milestones**: Planning SHOULD define the project's milestones, put them in sequence and record the dependency chains between them. (claims: sequence-with-logic, milestones-are-zero-duration-key-events, github-milestones-due-date-progress, github-projects-roadmap-dates, linear-milestones-optional-date, linear-project-dependencies, jira-plan-dependencies, safe-roadmap-commit-near-forecast-far)
- **track-milestone-progress**: Each milestone's progress SHOULD be tracked, for example as the completion of the work linked to it. (claims: github-milestones-due-date-progress, linear-milestones-optional-date, safe-roadmap-commit-near-forecast-far)
- **milestone-marks-a-key-event**: A milestone SHOULD mark a key event or stage of the project as a point in time with no duration. (claims: milestones-are-zero-duration-key-events, linear-milestones-optional-date)
- **milestone-has-completion-criteria**: Each milestone SHOULD have clear conditions for its completion. (claim: milestone-has-clear-completion-conditions)
- **schedule-has-start-and-finish-milestones**: The schedule SHOULD include a milestone for the project's start and one for its finish, with no work begun before the start milestone and all of the project's scope completed before the finish milestone. (claims: start-and-finish-milestones, sequence-with-logic)
- **work-is-not-a-milestone**: Work SHOULD be scheduled as activities leading to a milestone, not represented as milestones, since recorded progress on work held as a milestone cannot forecast the dates of key events. (claims: work-as-milestones-cannot-forecast, milestones-are-zero-duration-key-events)
- **keep-milestones-few**: A schedule SHOULD NOT carry so many milestones that the activity sequences most likely to delay them become hard to identify. (claim: too-many-milestones-mask-work)
- **document-standard-milestones**: Where a team uses a standard set of milestones, it MAY document each with a description, completion criteria, a reference to its place in the work breakdown and the authority that decides it is reached. (claim: standard-milestones-documented-with-criteria)
- **one-place-for-the-target-date**: A target ship date SHOULD be tracked in a single place, not spread across several fields, with every level of schedule reporting drawn from a single schedule dataset rather than from separate sources. (claims: github-define-blocked-by-and-one-target-date, single-schedule-dataset)

### Sequencing by logic

- **link-milestones-by-logic-not-fixed-dates**: Milestones and the activities between them SHOULD be sequenced by logic links, each activity having at least one predecessor and one successor, rather than placed by fixed dates, so that milestone dates are calculated through the logic. (claims: sequence-with-logic, milestone-dates-calculated-from-logic, missing-logic-justified, hard-constraints-defeat-cpm, avoid-hard-date-constraints, linear-project-dependencies, jira-plan-dependencies, github-define-blocked-by-and-one-target-date)
- **justify-missing-logic**: An activity other than the start and finish milestones that has no predecessor or no successor MUST be justified in the schedule documentation. (claim: missing-logic-justified)
- **no-hard-constraints-in-the-baseline**: The baseline schedule and the official status updates SHOULD NOT carry hard date constraints. (claims: avoid-hard-date-constraints, hard-constraints-defeat-cpm, constrained-dates-look-like-calendars)
- **justify-unavoidable-hard-constraints**: A hard date constraint that cannot be avoided MUST be justified in the schedule's basis document by the event outside the schedule that controls it. (claim: justify-unavoidable-hard-constraint)

### Cycles and the critical path

- **milestone-chains-have-no-cycles**: The dependency chains between milestones MUST have no cycles. (claims: assess-network-for-circular-logic, ms-project-refuses-circular-dependency, topological-order-iff-acyclic)
- **check-chains-for-cycles**: A milestone plan's dependency chains SHOULD be checked for cycles by the team's `cycle-check-method`, a check that passes only when the links hold no cycle. (claims: assess-network-for-circular-logic, topological-order-iff-acyclic, topological-sort-detects-cycles, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency)
- **report-the-cycle-found**: A cycle check that fails SHOULD report the cycle it found, by the milestones or links in it. (claims: topological-order-iff-acyclic, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency)
- **identify-the-critical-path**: Once its chains are acyclic, the schedule SHOULD identify its critical path: the longest-duration path through the logic-linked activities, which sets the earliest finish date. (claims: critical-path-is-longest-path, cpm-needs-activities-durations-dependencies, topological-sort-detects-cycles)
- **critical-chain-is-an-option**: A team MAY schedule by critical chain, a resource-based approach that pools time taken out of task estimates into buffers, instead of by critical path, which centres on the activities. (claims: critical-path-vs-critical-chain, critical-chain-uses-buffers)

### Contingency

- **hold-explicit-schedule-contingency**: The schedule SHOULD hold explicit contingency, a reserve of time for known risks and uncertainty, as separate contingency activities that can be monitored. (claims: schedule-contingency-is-explicit, risk-margin-not-padding)
- **estimate-without-padding**: Activity durations SHOULD be estimated for most likely conditions, with no padding or margin for risk inside them. (claim: risk-margin-not-padding)
- **float-is-not-contingency**: Total float, a value calculated from the network logic, SHOULD NOT be counted as schedule contingency. (claim: float-is-not-contingency)
- **contingency-under-change-control**: Allocating schedule contingency SHOULD follow a formal change process, so that its use is tracked, transparent and traceable. (claim: contingency-under-change-control)
- **size-contingency-by-risk-analysis**: A team MAY size its contingency with a schedule risk analysis: a statistical simulation of the schedule's risks that gives the reserve of time needed for a chosen level of confidence and identifies the high-priority risks; expert judgment, rules of thumb, a percentage of duration and the expected value of risk impacts are other ways to size it. (claims: schedule-risk-analysis-sizes-contingency, margin-sizing-methods-vary)

### Taking status

- **status-against-a-status-date**: Each schedule update SHOULD be taken against a stated status date, with every date before it an actual and every date after it a forecast. (claim: status-date-separates-actual-from-remaining)
- **status-date-is-not-view-or-save-date**: The date on which the schedule is viewed and its latest save date SHOULD NOT be used as its status date. (claim: status-date-not-view-date)
- **reforecast-work-left-before-the-status-date**: An incomplete task or milestone SHOULD NOT be left un-progressed before the status date: each is shown as actually started with a completion forecast, actually completed, or re-forecast to a new start or completion date. (claim: reforecast-work-left-before-status-date)
- **update-on-a-regular-cadence**: The schedule SHOULD be updated regularly, at a cadence set by the project's duration, complexity and risk. (claims: update-cadence-by-duration-complexity-risk, linear-update-reminders, kanban-unblock-and-review, schedules-are-halfhearted)
- **consider-tracking-more-often-than-reported**: A team MAY track progress in the schedule more often than it reports it, for example weekly when the reporting period is monthly. (claim: consider-tracking-finer-than-reporting)

### Milestone status and date changes

- **keep-a-baseline-and-report-variance**: The team SHOULD keep a baseline schedule under change control and monitor each forecast against it, to reveal where a forecast milestone date differs from its baseline date and whether that variance affects downstream work. (claim: baseline-and-variance)
- **find-variance-cause-and-impact**: A significant schedule variance SHOULD be analysed for its root cause and its impact on project completion, so that corrective action can be planned. (claim: variance-root-cause-and-impact)
- **explain-every-milestone-date-change**: Each status update SHOULD carry a status, such as On track, At risk or Off track, give the status of the key milestone dates, the finish date included, and explain any change to them, while a date on an individual milestone stays optional. (claims: schedule-narrative-explains-changes, linear-project-health-updates, github-status-updates, linear-milestones-optional-date)
- **document-schedule-changes**: Every change made to the schedule during statusing SHOULD be documented, and each salient change justified along with its likely effect on later activities. (claim: schedule-narrative-explains-changes)

### At-risk and blocked milestones

- **identify-at-risk-or-blocked-milestones**: Each status update SHOULD identify the milestones that are at risk or blocked, from the late and overdue work, off-track dependencies, blocking links and flags that statusing and the tracker show. (claims: regular-updates-reveal-late-work, jira-plan-dependencies, jira-timeline-warnings, jira-flag-impediment, github-issue-dependencies, linear-project-dependencies, linear-project-health-updates, github-status-updates)
- **act-on-blocked-milestones**: The team SHOULD raise what blocks a milestone when it reviews its active work, and act to remove it. (claims: kanban-unblock-and-review, scrum-impediments)
- **at-risk-milestone-names-its-risk**: A status update that reports a milestone at risk SHOULD name the risk or concern that puts it at risk. (claims: schedule-narrative-explains-changes, variance-root-cause-and-impact, linear-project-health-updates, prince2-highlight-reports-issues, prince2-issue-includes-concern)
- **blocked-milestone-has-issue-or-concern**: A blocked milestone SHOULD be recorded as blocked by the issue that blocks it, through a blocked-by link or a flag, where an issue is anything that could affect the project, a problem or a concern included; a comment giving the reason is suggested but not required. (claims: github-define-blocked-by-and-one-target-date, jira-flag-impediment, github-issue-dependencies, prince2-issue-includes-concern)

### Forecasting and committing to dates

- **forecast-dates-from-history-as-ranges**: A forecast milestone date SHOULD be drawn from the team's history, its cycle times or its past estimate accuracy, and given as an elapsed time or a date paired with a probability. (claims: kanban-sle-forecast, evidence-based-scheduling)
- **forecast-charts-do-not-replace-empiricism**: A team MAY forecast progress with burn-down, burn-up or cumulative flow charts, used alongside inspection of the work actually done and not in place of it. (claim: scrum-forecasting-practices)
- **commit-after-uncertainty-narrows**: A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made. (claims: commit-after-cone-narrows, early-commitments-sabotage-projects)
- **commit-near-term-forecast-later**: A roadmap MAY commit the next increment and present the increments after it only as forecasts. (claim: safe-roadmap-commit-near-forecast-far)
- **plan-near-term-in-detail**: A team MAY plan its near-term work in greater, discrete detail than its long-term work. (claim: rolling-wave-near-term-detail)
- **fix-the-date-flex-the-scope**: A team MAY fix the time a piece of work gets, as an appetite or a fixed-length Sprint or cycle, and vary its scope to fit, planning against a goal rather than deriving the date from a fixed scope. (claims: fixed-time-variable-scope, estimates-versus-appetites, scrum-sprint-fixed-length, scrum-product-goal-target, linear-cycles-not-releases)

## Slots

- `cycle-check-method`: how the team checks its milestone dependency chains for cycles, named by `check-chains-for-cycles`; no source fixes it. It takes a topological sort of the dependency links exported from the tracker, a sort that completes only when the links hold no cycle (the team's earlier setting); the tracker's own check as a link is made, as Microsoft Project refuses a circular link; an after-the-fact scan of the exported links that prints each cycle found, as Atlassian advises for Jira; or the team's own method.

## Building a milestone schedule

*This section is informative.*

1. List the key events the project has to reach: its start, its finish, and the events between them, such as a decision, a release or a hand-over. Each one is a point in time, not a stretch of work, with clear conditions for its completion. Where the team keeps a standard set, each entry carries its description, completion criteria, place in the work breakdown and deciding authority.
2. Put the work in as activities that lead to the milestones, each with a most-likely duration and no padding. The near term can be planned in more detail than the work further out.
3. Link the activities and milestones by logic: GitHub's "blocked by" dependencies, Linear's end-to-start project dependencies, or Jira plan dependencies. Every activity has a predecessor and a successor; any that lacks one is explained in the schedule's notes.
4. Leave the dates to the logic. Working copies take a hard constraint when the team is testing float or resources; the baseline and the official updates carry none, except one tied to an outside event that is named in the basis document.
5. Run the team's `cycle-check-method` over the links; with a topological sort, export the links and run the cycle check below. Fix every cycle it reports, then run it again.
6. Compute the critical path, add the contingency as its own activities, and record the target ship date in one field. Float is not counted as contingency.
7. Save the result as the baseline. From then on a date moves only through the team's change control, and so does any use of the contingency.

## Checking the chains and finding the critical path

*This section is informative.*

A topological sort orders the milestones so that every one comes after the milestones it depends on. A complete order exists only when the graph has no cycle, so the sort is the cycle check: Python's `graphlib.TopologicalSorter` raises `CycleError`, and its second argument is one cycle, listed with the same node first and last. This is one value a team can set for `cycle-check-method`. Trackers differ here: Jira does not stop a cyclic link being made, and Atlassian's advice is to export the links and scan them; Microsoft Project cannot calculate dates across a loop and offers to cancel the action that would make one.

With the graph acyclic, the critical path is its longest path by duration. NetworkX's `dag_longest_path` computes it from durations on the links.

## Taking a status update

*This section is informative.*

1. Pick the status date: the date the update is as of, never simply today or the last save.
2. Record actual starts and finishes up to that date, and forecast everything after it. Nothing incomplete is left sitting before the status date; it is re-forecast.
3. Read what the update shows: work complete, in progress or late, overdue open items, off-track dependencies and flagged items, and the current critical path.
4. Mark each milestone's status, using the tracker's own vocabulary (Linear's On track, At risk or Off track; a GitHub Projects status update; a Jira flag).
5. For each blocked milestone, name the issue or concern that blocks it; for each at-risk one, name the risk. Raise the blocked ones at the next review of active work.
6. Compare each forecast milestone date with its baseline date and say whether a slip reaches later work. For a significant variance, find its root cause and its impact on completion.
7. Write the update's narrative: the status of the key dates and the finish date, each change to them and why, and its likely effect.

## Examples

*This section is informative.*

A cycle check over the exported milestone links, followed by the critical path:

```python
from graphlib import TopologicalSorter, CycleError
import networkx as nx

# milestone -> the milestones it depends on
depends_on = {
    "api-freeze": {"start"},
    "docs-ready": {"api-freeze"},
    "beta": {"api-freeze"},
    "launch": {"beta", "docs-ready"},
}

try:
    order = list(TopologicalSorter(depends_on).static_order())
except CycleError as err:
    raise SystemExit(f"cycle in milestone chain: {' -> '.join(err.args[1])}")

# durations, in working days, of the work on each link
days = {("start", "api-freeze"): 15, ("api-freeze", "docs-ready"): 5,
        ("api-freeze", "beta"): 10, ("beta", "launch"): 5, ("docs-ready", "launch"): 3}
g = nx.DiGraph()
for (a, b), d in days.items():
    g.add_edge(a, b, days=d)
print(nx.dag_longest_path(g, weight="days"))   # ['start', 'api-freeze', 'beta', 'launch']
```

Had `start` also depended on `launch`, the sort would have stopped with `cycle in milestone chain: api-freeze -> docs-ready -> launch -> start -> api-freeze` (graphlib lists each milestone followed by one that depends on it, starting from whichever node it reaches first).

A status update for one milestone:

```text
Status date:  2026-11-20
Milestone:    Beta
Status:       At risk
Baseline:     2026-12-01    Forecast: 2026-12-05 (+4 days)
Risk:         R-14 Load tests may fail on the new storage tier; mitigation in progress
Change:       Forecast moved 4 days after the API freeze slipped; launch still holds inside its contingency
```

A milestone given as work, and the same plan done as events with the work between them:

```text
As work (avoid):   "Build the export service"  (milestone, 3 weeks)
As events:         start -> [build export service, 15 days] -> Export service live (milestone)
```

## What a reviewer looks for

- Milestones that are not defined or sequenced, with no recorded dependency chains between them, or that span a stretch of work instead of marking an event.
- A milestone whose progress is not tracked, or with no clear conditions for its completion.
- A schedule with no start or finish milestone, work represented as milestones, or so many milestones that the work driving them is hard to see.
- A target ship date held in more than one field, or schedule reports drawn from separate sources rather than one schedule dataset.
- Milestones or activities placed by fixed dates rather than linked by logic, or an activity with no predecessor or successor and no stated reason.
- Hard date constraints in the baseline or an official status update, or an unavoidable one with no outside event named in the basis document.
- A cycle in the dependency chains; no check over the links by the team's `cycle-check-method`; a failed check that does not name its cycle.
- No critical path identified, or one that is not the longest path through the logic.
- No explicit contingency, risk margin padded into durations, or contingency that is not its own activity; float counted as contingency; contingency spent outside change control.
- An update with no status date, or one that uses the viewing date or the save date as its status date; incomplete work left un-progressed before the status date.
- A schedule left without regular updates.
- A status update with no status, or with no status of the key milestone dates and the finish date.
- No baseline under change control, or forecasts not compared with it; a significant variance with no root cause or impact found.
- A changed milestone date, or a salient schedule change, with no explanation or effect stated.
- An at-risk or blocked milestone not identified; a blocked milestone not recorded as blocked by its corresponding issue or concern, or not raised and acted on; an at-risk milestone whose risk is not named.
- A forecast given as one firm date with no basis in the team's history or no probability, or a commitment made before the decisions that narrow the estimate.

## A complete review must establish

- Every milestone is defined as a key event with no duration and sequenced, and the dependency chains between milestones are recorded; each milestone's progress is tracked and its completion conditions are clear; the schedule has start and finish milestones; work is not represented as milestones; the milestones are few enough that the work driving them is visible.
- Each target ship date is tracked in one place, and schedule reporting comes from one schedule dataset.
- Every activity and milestone is linked by logic, with each missing link justified, and the baseline and official updates carry no unjustified hard date constraint.
- The dependency chains hold no cycle, as shown by the team's `cycle-check-method` over the links, and any cycle found was reported.
- The critical path is identified as the longest path through the acyclic logic.
- Contingency is explicit, held as separate activities, not counted from float and allocated through change control, and durations carry no padding.
- Every update is taken against a valid status date, on a regular cadence, with no incomplete work left un-progressed before it.
- Every status update carries a status and the status of the key milestone dates, the finish date included, while a milestone's own date stays optional.
- A baseline is kept under change control, each forecast is compared with it, each significant variance is traced to its root cause and impact, and every change to a key milestone date, and every salient schedule change, is explained.
- Every at-risk or blocked milestone is identified; every blocked one is recorded as blocked by a corresponding issue or concern and is raised and acted on; every at-risk one names its risk.
- Forecast dates are drawn from history and carry a probability, and no date is committed before the uncertainty in its estimate has narrowed.

## A build must establish

- `define-and-sequence-milestones`: the milestones are defined, sequenced and linked by recorded dependency chains.
- `track-milestone-progress`: each milestone's progress is tracked.
- `milestone-marks-a-key-event`: each milestone marks a key event or stage and has no duration.
- `milestone-has-completion-criteria`: each milestone has clear conditions for its completion.
- `schedule-has-start-and-finish-milestones`: the schedule has a start milestone and a finish milestone, with no work before the start and all scope done by the finish.
- `work-is-not-a-milestone`: no work is represented as a milestone.
- `keep-milestones-few`: the milestones are few enough that the activity sequences driving them stay easy to identify.
- `document-standard-milestones`: where a standard set of milestones is used and documented, each entry has a description, completion criteria, a work-breakdown reference and a deciding authority.
- `one-place-for-the-target-date`: each target ship date is tracked in one place, and every level of schedule reporting comes from one schedule dataset.
- `link-milestones-by-logic-not-fixed-dates`: every activity and milestone is joined by logic links, each activity with a predecessor and a successor, and milestone dates come from that logic.
- `justify-missing-logic`: every activity missing a predecessor or successor, other than the start and finish milestones, is justified in the schedule documentation.
- `no-hard-constraints-in-the-baseline`: the baseline and the official status updates carry no hard date constraint.
- `justify-unavoidable-hard-constraints`: every unavoidable hard date constraint names its controlling outside event in the basis document.
- `milestone-chains-have-no-cycles`: the dependency chains between milestones hold no cycle.
- `check-chains-for-cycles`: the dependency links pass the team's `cycle-check-method`.
- `report-the-cycle-found`: a failed cycle check names the cycle it found.
- `identify-the-critical-path`: the critical path is identified as the longest-duration path through the acyclic logic.
- `critical-chain-is-an-option`: where the team schedules by critical chain instead of critical path, the schedule is resource based, with time taken out of task estimates held in buffers.
- `hold-explicit-schedule-contingency`: contingency is held as separate, monitored contingency activities.
- `estimate-without-padding`: activity durations are most-likely estimates with no risk margin inside them.
- `float-is-not-contingency`: no total float is counted as schedule contingency.
- `contingency-under-change-control`: each allocation of schedule contingency went through a formal change process.
- `size-contingency-by-risk-analysis`: where a schedule risk analysis is run, it gives the contingency for a stated level of confidence and lists the high-priority risks.
- `status-against-a-status-date`: each update states its status date, with actuals before it and forecasts after it.
- `status-date-is-not-view-or-save-date`: no update uses the viewing date or the latest save date as its status date.
- `reforecast-work-left-before-the-status-date`: no incomplete task or milestone sits un-progressed before the status date; each is started, completed or re-forecast.
- `update-on-a-regular-cadence`: the schedule is updated on a regular cadence suited to the project's duration, complexity and risk.
- `consider-tracking-more-often-than-reported`: where the team tracks progress more often than it reports it, progress is tracked in the schedule at that finer interval.
- `keep-a-baseline-and-report-variance`: a baseline is kept under change control and each forecast milestone date is compared with its baseline date and its downstream effect.
- `find-variance-cause-and-impact`: each significant variance has its root cause and its impact on completion stated.
- `explain-every-milestone-date-change`: each status update carries a status, gives the status of the key milestone dates, the finish date included, and explains each change to them; a milestone's own date stays optional.
- `document-schedule-changes`: every change made during statusing is documented, and each salient one is justified with its likely effect.
- `identify-at-risk-or-blocked-milestones`: each status update identifies the at-risk and blocked milestones.
- `act-on-blocked-milestones`: each blocked milestone is raised when active work is reviewed and acted on.
- `at-risk-milestone-names-its-risk`: every milestone reported at risk names the risk or concern behind it.
- `blocked-milestone-has-issue-or-concern`: each blocked milestone is recorded as blocked by a corresponding issue or concern, through a blocked-by link or a flag.
- `forecast-dates-from-history-as-ranges`: each forecast milestone date is drawn from the team's history and paired with a probability.
- `forecast-charts-do-not-replace-empiricism`: where burn-down, burn-up or cumulative flow charts forecast progress, the work actually done is inspected as well.
- `commit-after-uncertainty-narrows`: no milestone date is committed before the decisions that narrow its estimate are made.
- `commit-near-term-forecast-later`: where a roadmap commits only the next increment, the later increments are marked as forecasts.
- `plan-near-term-in-detail`: where the team plans by rolling wave, the near-term work is planned in more discrete detail than the long-term work.
- `fix-the-date-flex-the-scope`: where the time is fixed, the scope is what varies to fit it.

## Rationale

*This section is informative.*

Most of the practice comes from the US Government Accountability Office's Schedule Assessment Guide (GAO-16-89G), a primary government standard for schedule quality: milestones as zero-duration events, logic links over fixed dates, the critical path, the status date, explicit contingency, the baseline and the narrative that explains each date change. NASA's Schedule Management Handbook independently states most of the same practice: zero-duration milestones, logic for every activity, explicit margin that float does not count towards, a single status date and baseline comparison. The UK's Association for Project Management states the same logic and critical-path practice independently. GAO is written for large government programmes; the rules carry most of its practice at SHOULD, and its schedule risk analysis is a MAY, since few software teams run one, and NASA lists several other ways to size margin. Where GAO itself says "must", the rules do too: an activity missing logic and an unavoidable hard constraint must each be justified. Both apply only on a departure from the SHOULD rules, so they do not make those rules absolute.

The cycle rule and the two justification rules, `justify-missing-logic` and `justify-unavoidable-hard-constraints`, are the MUSTs. A loop makes an activity its own predecessor, so no date can be computed across it: GAO says so, Microsoft Project cannot calculate dates across one, and a complete topological order exists if and only if the graph has no cycle. The trackers differ on how a cycle is caught. The earlier wording drew a conclusion from that difference:

Jira does not stop one being made and Atlassian's advice is to detect it afterwards, while Microsoft Project offers to cancel the action, so a topological sort the team runs itself is the dependable check.

The slot verdict on the earlier rule named "check-chains-by-topological-sort" replaced that conclusion: the claims jira-cyclic-links-detected-after and ms-project-refuses-circular-dependency keep the tracker facts, but no source fixes the method, so the check is now the team's `cycle-check-method`, with that sort as its earlier setting, and the rule is `check-chains-for-cycles`. The earlier review bar and reviewer list named the sort too; their earlier wording was:

The dependency chains hold no cycle, as shown by a topological sort of the exported links, and any cycle found was reported.

A cycle in the dependency chains; no topological-sort check over the exported links; a failed check that does not name its cycle.

By the same slot verdict, both now name the team's `cycle-check-method` in place of the topological sort; the cycle itself and the unreported cycle stay, as `milestone-chains-have-no-cycles` and `report-the-cycle-found`, both supported.

The trackers supply the moving parts. GitHub milestones carry a due date and a completion percentage, GitHub issue dependencies record what blocks what, and GitHub Projects status updates carry a status, dates and a message. Linear milestones show completion and make a date optional, its project dependencies are end-to-start, and its project updates carry a health indicator and text on challenges. Jira plans mark dependencies at risk, warn of overdue work, and flag blocked items. The Kanban Guide and the Scrum Guide add the forecasting and the handling of impediments: Kanban's service level expectation pairs an elapsed time with a probability drawn from cycle-time history, and the Scrum Guide counts burn charts as useful but no substitute for empiricism. McConnell's cone of uncertainty warns against committing early; SAFe commits one increment and forecasts the next two.

The earlier wording described critical chain by resource utilisation, in its rule and in its build line, word for word, as follows. **critical-chain-is-an-option**: A team MAY schedule by critical chain, which centres on keeping resources at a constant utilisation, instead of by critical path, which centres on the activities. (claim: critical-path-vs-critical-chain)

`critical-chain-is-an-option`: where the team schedules by critical chain instead of critical path, the schedule is built around keeping resources at a constant utilisation.

The supported verdict on `critical-chain-is-an-option` rests on the claims critical-path-vs-critical-chain and critical-chain-uses-buffers, and neither source says critical chain keeps resources at a constant utilisation: they hold only that it is resource based and pools time taken out of task estimates into buffers, so the rule and its build line now say that.

Four rules keep their earlier meaning, reworded or with more citations. The earlier wording of the first was, word for word, as follows. **link-milestones-by-logic-not-fixed-dates**: Milestones and the activities between them SHOULD be sequenced by logic links, each activity having at least one predecessor and one successor, rather than placed by fixed dates. (claims: sequence-with-logic, missing-logic-justified, hard-constraints-defeat-cpm, github-define-blocked-by-and-one-target-date, linear-project-dependencies, jira-plan-dependencies)

Its supported verdict keeps it as `link-milestones-by-logic-not-fixed-dates`, which adds, by the claim milestone-dates-calculated-from-logic, that milestone dates are calculated through the logic, and cites avoid-hard-date-constraints as well. The earlier wording of the second was, word for word, as follows. **estimate-without-padding**: Activity durations SHOULD be estimated for most likely conditions, with no padding or margin for risk inside them. (claim: risk-margin-not-padding)

Its supported verdict keeps `estimate-without-padding` word for word, still on the claim risk-margin-not-padding. The earlier wording of the third was, word for word, as follows. **commit-after-uncertainty-narrows**: A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made. (claim: commit-after-cone-narrows)

Its supported verdict keeps `commit-after-uncertainty-narrows` word for word, now citing the claim early-commitments-sabotage-projects beside commit-after-cone-narrows. The earlier wording of the fourth was, word for word, as follows. **explain-every-milestone-date-change**: Each status update SHOULD give the status of the key milestone dates, the finish date included, and explain any change to them. (claim: schedule-narrative-explains-changes)

The contradicted verdict on the earlier rule named "milestone-has-status-and-target-date" merged that rule into `explain-every-milestone-date-change`, which still asks each status update for the status of the key milestone dates, the finish date included, and an explanation of any change to them, and now also asks for a status such as On track, At risk or Off track, by the claims linear-project-health-updates and github-status-updates, while a milestone's own date stays optional by linear-milestones-optional-date.

The earlier wording of the blocked milestone's build line was a must-hold check:

`blocked-milestone-has-issue-or-concern`: no milestone is blocked without a corresponding issue or concern.

The contradicted verdict on `blocked-milestone-has-issue-or-concern` replaced it: by the claims github-issue-dependencies, jira-flag-impediment and prince2-issue-includes-concern, each blocked milestone is recorded as blocked by a corresponding issue or concern, through a blocked-by link or a flag, at SHOULD.

The earlier review bar and reviewer list required progress to be tracked more often than it is reported; their earlier wording was:

Every update is taken against a valid status date, on a regular cadence, and progress is tracked more often than it is reported.

A schedule left without regular updates, or progress tracked no more often than it is reported.

The contradicted verdict on the earlier rule named "track-more-often-than-reported" replaced that requirement: the claim consider-tracking-finer-than-reporting says only that managers should consider tracking more often than they report, so it is now the MAY `consider-tracking-more-often-than-reported`, and neither bar requires it; the status date and the regular cadence stay, under `status-against-a-status-date` and `update-on-a-regular-cadence`.

An earlier second check found twelve claims supported only in part, and their trust was lowered: logic sequencing (no source says it lets progress be measured), hard constraints and the status date (GAO does not call either a "common error"), Microsoft Project's cancel option (not stated as the default), the critical-chain buffers, the risk-analysis inputs, GitHub's status values, Spolsky's evidence-based scheduling and his remark on halfhearted schedules, the Product Goal as a contrast to dated milestones, Linear cycles as "not a milestone", and the FAA example of standard milestones. No rule citing them carries MUST, and the rules are worded to what the quotes hold. This research's second check found two claims supported only in part: Jira's flag (its quote does not say "impediment") and rolling-wave planning (its quote holds only the near-term detail). Neither carries a MUST, and `plan-near-term-in-detail` says only what the quote holds.

Two rules were kept word for word from projectteam's checks for the owner to decide: the earlier rule named "milestone-has-status-and-target-date" and `blocked-milestone-has-issue-or-concern`. No source makes either a must-hold check. Linear and GitHub make a milestone's date optional and GAO asks for the status of key milestones; the trackers let a blocked item carry a reason but do not require one. The earlier text's open questions for the owner were whether these two stay as must-hold checks or become SHOULDs, whether a target date is a committed date or a forecast from the logic (GAO keeps hard constraints out of the baseline), whether the at-risk case joins the blocked case in one rule, which status vocabulary the cookbook names, whether it names an update cadence, and whether fixing the date and flexing the scope stays as an option beside critical-path scheduling. The routing has settled them, and this topic's owner list holds no split and no open question. Both rules were contradicted and are rewritten at SHOULD from the claims: the first is merged into `explain-every-milestone-date-change`, which asks each status update for a status and the status of the key milestone dates, the finish date included, and leaves a milestone's own date optional; the second is a SHOULD that a blocked milestone is recorded as blocked by its issue or concern. The earlier rule named "track-more-often-than-reported" was contradicted too: GAO says only that managers should consider tracking more often than they report, so the rule is now `consider-tracking-more-often-than-reported`, a MAY.

Delivery dependencies on other teams belong to [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75), tasks and their blockers to [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a), and the links between project records to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660), all in `planning/project-management`.

## References

*This section is informative. Every reference is informative.*

- US Government Accountability Office, [Schedule Assessment Guide: Best Practices for Project Schedules (GAO-16-89G)](https://www.gao.gov/assets/d1689G.pdf)
- National Aeronautics and Space Administration, [NASA Schedule Management Handbook (NASA/SP-2010-3403)](https://www.nasa.gov/pdf/420297main_NASA-SP-2010-3403.pdf)
- Association for Project Management, [What is scheduling in project management?](https://apm.org.uk/resources/what-is-project-management/what-is-scheduling-in-project-management/)
- GitHub, [About milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones), [Customizing the roadmap layout](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout), [Creating issue dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies), [Sharing project updates](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/sharing-project-updates) and [Best practices for Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects)
- Linear, [Project milestones](https://linear.app/docs/project-milestones), [Project dependencies](https://linear.app/docs/project-dependencies), [Cycles](https://linear.app/docs/use-cycles) and [Initiative and project updates](https://linear.app/docs/initiative-and-project-updates)
- Atlassian, [What are dependencies in plans](https://support.atlassian.com/jira-software-cloud/docs/what-are-dependencies-in-advanced-roadmaps), [Troubleshoot warnings on your timeline](https://support.atlassian.com/jira-software-cloud/docs/troubleshoot-warnings-on-your-timeline-in-advanced-roadmaps), [Flag a work item](https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/) and [How to identify cyclic issue links or loops in Jira](https://support.atlassian.com/jira/kb/how-to-identify-cyclic-issue-links-or-loops-in-jira/)
- Microsoft, [Circular dependencies in Project](https://support.microsoft.com/en-us/article/49988375-7b43-4e55-abeb-d21e6ed9bff8)
- Python, [graphlib: Functionality to operate with graph-like structures](https://docs.python.org/3/library/graphlib.html)
- Wikipedia, [Topological sorting](https://en.wikipedia.org/wiki/Topological_sorting), [Critical path method](https://en.wikipedia.org/wiki/Critical_path_method) and [Critical chain project management](https://en.wikipedia.org/wiki/Critical_chain_project_management)
- NetworkX, [dag_longest_path](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.dag_longest_path.html)
- Schwaber and Sutherland, [The Scrum Guide](https://www.scrumguides.org/scrum-guide.html)
- kanbanguides.org, [The Kanban Guide](https://kanbanguides.org/english/)
- PeopleCert, [PRINCE2 7 issues](https://www.peoplecert.org/news-and-announcements/prince2-7-issues)
- prince2.wiki, [Progress (PRINCE2 practice)](http://prince2.wiki/practices/progress/)
- Scaled Agile, [PI Planning](https://framework.scaledagile.com/PI-planning) and [Roadmap](https://framework.scaledagile.com/roadmap)
- Ryan Singer, [Shape Up: Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03)
- Joel Spolsky, [Evidence Based Scheduling](https://www.joelonsoftware.com/2007/10/26/evidence-based-scheduling/)
- Steve McConnell, [The Cone of Uncertainty](https://www.construx.com/wp-content/uploads/2019/02/CxWhitePaper_ConeOfUncertainty.pdf)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: milestone-scheduling rules written from cited research, reviewed in 2 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
