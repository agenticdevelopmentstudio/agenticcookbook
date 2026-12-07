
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
- **consider-tracking-more-often-than-reported**: A program manager SHOULD consider tracking progress in the schedule more often than it is reported, for example weekly when the reporting period is monthly. (claim: consider-tracking-finer-than-reporting)

### Milestone status and date changes

- **status-update-carries-status-and-target-date**: Each status update SHOULD carry a status, such as On track, At risk or Off track, and the status of the target date, while a date on an individual milestone stays optional. (claims: github-status-updates, linear-project-health-updates, linear-milestones-optional-date, schedule-narrative-explains-changes)
- **keep-a-baseline-and-report-variance**: The team SHOULD keep a baseline schedule under change control and monitor each forecast against it, to reveal where a forecast milestone date differs from its baseline date and whether that variance affects downstream work. (claim: baseline-and-variance)
- **find-variance-cause-and-impact**: A significant schedule variance SHOULD be analysed for its root cause and its impact on project completion, so that corrective action can be planned. (claim: variance-root-cause-and-impact)
- **explain-every-milestone-date-change**: Each status update SHOULD give the status of the key milestone dates, the finish date included, and explain any change to them. (claims: schedule-narrative-explains-changes, linear-project-health-updates)
- **document-schedule-changes**: Every change made to the schedule during statusing SHOULD be documented, and each salient change justified along with its likely effect on later activities. (claim: schedule-narrative-explains-changes)

### At-risk and blocked milestones

- **identify-at-risk-or-blocked-milestones**: Each status update SHOULD identify the milestones that are at risk or blocked, from the late and overdue work, off-track dependencies, blocking links and flags that statusing and the tracker show. (claims: regular-updates-reveal-late-work, jira-plan-dependencies, jira-timeline-warnings, jira-flag-impediment, github-issue-dependencies, linear-project-dependencies, linear-project-health-updates, github-status-updates)
- **act-on-blocked-milestones**: The team SHOULD raise what blocks a milestone when it reviews its active work, and act to remove it. (claims: kanban-unblock-and-review, scrum-impediments)
- **at-risk-milestone-names-its-risk**: A status update that reports a milestone at risk SHOULD name the risk or concern that puts it at risk. (claims: schedule-narrative-explains-changes, variance-root-cause-and-impact, linear-project-health-updates, github-status-updates, prince2-highlight-reports-issues, prince2-issue-includes-concern)
- **blocked-milestone-has-issue-or-concern**: A blocked milestone SHOULD be recorded as blocked by the issue that blocks it, through a blocked-by link or a flag, where an issue is anything that could affect the project, a problem or a concern included; a comment giving the reason is suggested but not required. (claims: github-define-blocked-by-and-one-target-date, jira-flag-impediment, github-issue-dependencies, prince2-issue-includes-concern)

### Forecasting and committing to dates

- **forecast-dates-from-history-as-ranges**: A forecast milestone date SHOULD be drawn from the team's history, its cycle times or its past estimate accuracy, and given as an elapsed time or a date paired with a probability. (claims: kanban-sle-forecast, evidence-based-scheduling)
- **forecast-charts-do-not-replace-empiricism**: A team MAY forecast progress with burn-down, burn-up or cumulative flow charts, used alongside inspection of the work actually done and not in place of it. (claim: scrum-forecasting-practices)
- **commit-after-uncertainty-narrows**: A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made. (claims: commit-after-cone-narrows, early-commitments-sabotage-projects)
- **commit-near-term-forecast-later**: A roadmap MAY commit the next increment and present the increments after it only as forecasts. (claim: safe-roadmap-commit-near-forecast-far)
- **plan-near-term-in-detail**: A team MAY plan its near-term work in greater, discrete detail than its long-term work. (claim: rolling-wave-near-term-detail)
- **fix-the-date-flex-the-scope**: A team MAY fix the time a piece of work gets, as an appetite or a fixed-length Sprint or cycle, and vary its scope to fit, planning against a goal rather than deriving the date from a fixed scope. (claims: fixed-time-variable-scope, estimates-versus-appetites, scrum-sprint-fixed-length, scrum-product-goal-target, linear-cycles-not-releases)

