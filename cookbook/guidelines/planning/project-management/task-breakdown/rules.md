
### Breaking the work down

- **break-down-assign-and-prioritize-tasks**: Planning SHOULD break each backlog item too big to finish in hours to a couple of days into smaller tasks. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall)
- **work-has-a-responsible-owner**: Each piece of work that is broken into tasks, such as a work package or a parent item, SHOULD have a person or team responsible for it. (claims: nasa-ram-assigns-responsibility, prince2-work-package-assigns-products, asana-work-package-owner)
- **breakdown-covers-all-scope**: A breakdown SHOULD include all of the work in the project's scope, project management included. (claims: wbs-hundred-percent-rule, nasa-wbs-defines-all-work, nasa-wbs-includes-project-management)
- **work-package-activities-add-up**: In a work breakdown structure, the activities in each work package SHOULD add up to all of the work needed to complete that work package. (claim: wbs-activities-add-up)
- **tasks-do-not-overlap**: The tasks of a breakdown, like the elements of a work breakdown structure, SHOULD NOT overlap in scope. (claims: wbs-no-overlap, task-specific-enough-to-understand)
- **split-into-vertical-slices**: A story or backlog item SHOULD be split into vertical slices, each defined by the outcome it delivers, rather than by architectural layer (one item for the UI, another for the database). (claims: split-vertically-not-by-layer, safe-story-vertical-slice, wbs-outcomes-not-actions)
- **doers-size-their-tasks**: Tasks SHOULD be sized by the people who will do them, not sized by management and handed down. (claims: developers-size-the-work, doers-estimate-their-tasks, decompose-to-one-day-or-less, developers-own-the-sprint-backlog, refinement-breaks-down-and-sizes)

### Task size

- **task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a couple of days; a task of a week or more has not been broken down enough. (claims: decompose-to-one-day-or-less, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches)
- **split-large-estimates**: A task estimated at a week or more SHOULD be broken into smaller tasks. (claims: linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall)
- **split-unestimable-tasks**: A task whose duration cannot be estimated, because the work behind it has not been thought through, SHOULD be broken into smaller tasks. (claims: large-chunky-tasks-hide-design, linear-break-up-large-estimates)
- **story-fits-one-iteration**: A user story above the tasks SHOULD be small enough to finish within one iteration. (claims: stories-small-enough-for-an-iteration, pbi-done-within-one-sprint, stories-few-person-weeks)
- **work-package-within-eighty-hours**: In a work breakdown structure, a lowest-level work package SHOULD be no more than about 80 hours of effort. (claims: wbs-eighty-hour-heuristic, asana-eight-eighty-rule)
- **work-package-within-one-reporting-period**: In a work breakdown structure, a lowest-level work package SHOULD take no longer than one reporting period. (claim: wbs-reporting-period-heuristic)

### Task wording

- **tasks-specific-and-actionable**: Each task SHOULD be specific enough that everyone on the team can understand what it involves, and clear enough that its assignee can perform it. (claims: task-specific-enough-to-understand, linear-issue-clear-for-assignee)
- **task-states-its-outcome**: Each task SHOULD describe a concrete piece of work with a defined outcome. (claim: linear-task-defined-outcome)
- **task-serves-its-story**: Each task SHOULD contribute to the story it belongs to. (claim: smart-task-relevant)
- **task-title-states-the-task**: Each task's title SHOULD state directly, in plain language, what the task is. (claim: task-title-states-the-task)
- **task-names-visible-action**: Each task's text SHOULD name a physical, visible action, so that anyone can tell it was done, rather than a vague verb such as "think". (claim: next-action-physical-and-visible)
- **task-has-done-test**: Each task SHOULD carry a done test the team agrees on: the conditions the work must meet to count as done. (claims: task-has-a-done-test, scrum-definition-of-done, kanban-define-started-and-finished)
- **done-test-is-pass-fail**: A task's done test SHOULD be a set of measurable pass/fail statements. (claims: acceptance-criteria-pass-fail, acceptance-criteria-measurable-not-vague)
- **task-has-time-expectation**: Each task SHOULD carry a time expectation, not necessarily a formal estimate, so the person doing it knows when to seek help. (claim: smart-task-time-boxed)

### Ownership and order

- **defer-assignment-until-work-starts**: Who works on a task SHOULD be decided close to when work on it begins, rather than every task being assigned at planning, so a task still waiting in the ordered backlog needs neither an assignee nor a priority of its own. (claims: assign-when-work-begins, pre-assigning-undermines-self-management, single-accountable-owner, backlog-is-ordered, linear-priority-optional)
- **started-task-has-one-owner**: Once work on a task begins, the task SHOULD have exactly one assignee, the person directly responsible for it, even where the tracker allows several. (claims: single-accountable-owner, assign-when-work-begins, github-assignees)
- **backlog-is-kept-ordered**: The backlog SHOULD be kept ordered, as a ranked list or by a tracker's priority levels. (claims: backlog-is-ordered, linear-priority-levels, github-priority-field)

### Milestones

- **link-tasks-to-milestones**: Where a project uses milestones, each task SHOULD be linked to the milestone it serves (in Scrum, the Sprint Goal). (claims: nasa-tasks-and-milestones-from-wbs, github-milestones-group-issues, github-milestones-track-goal, linear-issue-in-one-project, sprint-goal-links-the-work)

### Blocked tasks

- **identify-blocked-tasks-and-blockers**: The team SHOULD identify each blocked task, and what blocks it, when it reviews its active work, as in a Daily Scrum. (claims: daily-scrum-identifies-impediments, kanban-review-active-items, linear-relations-remove-blockers)
- **mark-blocked-tasks**: Where the tracker allows it, a blocked task SHOULD be marked as blocked, so it shows apart from work that is not waiting. (claims: github-blocked-icon, jira-flag-marks-blocked, linear-relations-remove-blockers)
- **remove-identified-blockers**: The team SHOULD act to remove each blocker it identifies. (claims: kanban-unblock-blocked-work, scrum-master-removes-impediments, linear-relations-remove-blockers)
- **blocked-task-references-blocker**: A blocked task SHOULD clearly define what blocks it: the someone or something else it is waiting on. (claims: github-define-blocked-by, waiting-for-names-whom, trackers-record-blocked-by-links, blocker-note-states-reason, jira-flag-with-reason)
- **blocker-links-the-blocking-item**: Where a blocked task waits on a tracked item, it SHOULD record that item as a "blocked by" link from the blocked task. (claims: trackers-record-blocked-by-links, github-define-blocked-by, jira-blocked-by-link, linear-relations-remove-blockers)
- **blocker-states-reason**: A blocked task SHOULD carry, on the item itself, a brief note with enough text to name the cause of the block. (claims: blocker-note-states-reason, jira-flag-with-reason)
- **blocker-records-dates**: A blocker note MAY record the date the block started and the date it was resolved. (claim: blocker-note-records-dates)
- **keep-resolved-blockers**: Resolved blocker notes SHOULD be kept, not thrown away, so they can be clustered to improve the process. (claim: keep-resolved-blockers-for-clustering)

