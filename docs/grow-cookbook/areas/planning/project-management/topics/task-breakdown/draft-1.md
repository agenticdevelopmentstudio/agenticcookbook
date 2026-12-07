---
id: f264cc0b-45d3-4593-a437-7371610c5a8a
title: "Task Breakdown"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Break work into small, non-overlapping tasks with a done test, sized by their doers; assign at start, keep the backlog ordered, name what blocks each task."
platforms: []
tags:
  - task-breakdown
  - planning
  - project-management
  - work-breakdown-structure
  - blockers
depends-on: []
related:
  - b224ef56-65f5-45fd-8842-767b20df6736
  - 138eed2b-6b13-40ac-8c99-1f7860420b42
  - 023d4c91-d797-4e82-880c-a4ad7906a54a
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
  - 3f978ba7-c8c1-4b53-8fda-12e5a6966b75
references:
  - https://scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://framework.scaledagile.com/story
  - https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf
  - https://en.wikipedia.org/wiki/Work_breakdown_structure
  - https://prince2.wiki/management-products/work-package/
  - https://asana.com/resources/work-breakdown-structure
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies
  - https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/assigning-issues-and-pull-requests-to-other-github-users
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects
  - https://linear.app/docs/issue-property
  - https://linear.app/docs/assigning-issues
  - https://linear.app/docs/projects
  - https://linear.app/method/write-issues-not-user-stories
  - https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/
  - https://support.atlassian.com/jira-software-cloud/docs/link-issues/
  - https://www.atlassian.com/work-management/project-management/acceptance-criteria
  - https://resources.scrumalliance.org/article/need-know-acceptance-criteria
  - https://xp123.com/invest-in-good-stories-and-smart-tasks/
  - https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/
  - https://www.joelonsoftware.com/2000/03/29/painless-software-schedules/
  - https://dora.dev/capabilities/working-in-small-batches/
  - https://www.mountaingoatsoftware.com/blog/should-a-team-assign-work-during-sprint-planning
  - https://www.scrum.org/resources/blog/why-pre-assigning-tasks-scrum-bad-idea-and-what-do-instead
  - https://www.infoq.com/articles/blockers-defects-process-improvement
  - https://gettingthingsdone.com/2010/10/some-key-gtd-definitions/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Task Breakdown

Break each backlog item into small tasks that do not overlap, sized by the people who will do them, each specific enough to understand, naming a visible action and carrying a pass/fail done test the team agrees on. Decide who does a task close to when work on it begins and give each started task one owner, keep the backlog ordered, link tasks to their milestones where the project uses milestones, and give each blocked task a brief note saying why it is blocked and whom or what it waits on, with a "blocked by" link where it waits on a tracked item.

This guideline covers how work is broken into tasks for any delivery team: what makes a task specific and actionable, how large a task may be, who owns it and when, how tasks are ordered, how a task links to its milestone, and how a blocked task names what it waits on. Writing the spec before code, ordering thin end-to-end slices, milestones themselves and the general record-linking convention are covered elsewhere. Milestones are covered in [adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a), record linking in [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660), and the tracking of dependencies between work items in [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75). A team following this guideline meets the rules below; each rule's keyword says how strictly.

## Rules

### Breaking the work down

- **work-has-a-responsible-owner**: Each piece of work that is broken into tasks, such as a work package or a parent item, SHOULD have a person or team responsible for it. (claims: nasa-ram-assigns-responsibility, prince2-work-package-assigns-products, asana-work-package-owner)
- **breakdown-covers-all-scope**: A breakdown SHOULD include all of the work in the project's scope, project management included. (claims: wbs-hundred-percent-rule, nasa-wbs-defines-all-work, nasa-wbs-includes-project-management)
- **work-package-activities-add-up**: In a work breakdown structure, the activities in each work package SHOULD add up to all of the work needed to complete that work package. (claim: wbs-activities-add-up)
- **tasks-do-not-overlap**: The tasks of a breakdown, like the elements of a work breakdown structure, SHOULD NOT overlap in scope. (claims: wbs-no-overlap, task-specific-enough-to-understand)
- **split-into-vertical-slices**: A story or backlog item SHOULD be split into vertical slices, each defined by the outcome it delivers, rather than by architectural layer (one item for the UI, another for the database). (claims: split-vertically-not-by-layer, safe-story-vertical-slice, wbs-outcomes-not-actions)
- **doers-size-their-tasks**: Tasks SHOULD be sized by the people who will do them, not sized by management and handed down. (claims: developers-size-the-work, doers-estimate-their-tasks, decompose-to-one-day-or-less, developers-own-the-sprint-backlog)

### Task size

- **task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a few days: each backlog item or task too big for that SHOULD be broken into smaller tasks at planning or refinement, and no task estimated at a week or more SHOULD be left unsplit, since a task of a week or more has not been broken down enough. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches)
- **split-unestimable-tasks**: A task whose duration cannot be estimated, because the work behind it has not been thought through, SHOULD be broken into smaller tasks. (claims: large-chunky-tasks-hide-design, linear-break-up-large-estimates)
- **story-fits-one-iteration**: A user story above the tasks SHOULD be small enough to finish within one iteration. (claims: stories-small-enough-for-an-iteration, pbi-done-within-one-sprint, stories-few-person-weeks)
- **work-package-within-eighty-hours**: In a work breakdown structure, a lowest-level work package SHOULD be no more than about 80 hours of effort. (claims: wbs-eighty-hour-heuristic, asana-eight-eighty-rule)
- **work-package-within-one-reporting-period**: In a work breakdown structure, a lowest-level work package SHOULD take no longer than one reporting period. (claim: wbs-reporting-period-heuristic)

### Task wording

- **tasks-specific-and-actionable**: Each task SHOULD be specific enough that everyone on the team can understand what it involves, and clear enough that its assignee can perform it. (claims: task-specific-enough-to-understand, linear-issue-clear-for-assignee)
- **task-states-its-outcome**: Each task SHOULD describe a concrete piece of work with a defined outcome. (claim: linear-task-defined-outcome)
- **task-serves-its-story**: Each task SHOULD contribute to the story it belongs to. (claim: smart-task-relevant)
- **task-title-states-the-task**: Each task's title SHOULD state directly, in plain language, what the task is. (claim: task-title-states-the-task)
- **task-names-visible-action**: Each task SHOULD name a physical, visible action as its next step. (claim: next-action-physical-and-visible)

### Done test and time

- **task-has-done-test**: Each task SHOULD carry a done test the team agrees on: the conditions the work must meet to count as done. (claims: task-has-a-done-test, kanban-define-started-and-finished, scrum-definition-of-done)
- **done-test-is-pass-fail**: A task's done test SHOULD be a set of measurable pass/fail statements. (claims: acceptance-criteria-pass-fail, acceptance-criteria-measurable-not-vague)
- **task-has-time-expectation**: Each task SHOULD carry a time expectation, not necessarily a formal estimate, so the person doing it knows when to seek help. (claim: smart-task-time-boxed)

### Ownership and order

- **defer-assignment-until-work-starts**: Who works on a task SHOULD be decided close to when work on it begins, rather than for every task at planning. (claims: assign-when-work-begins, pre-assigning-undermines-self-management)
- **started-task-has-one-owner**: Once work on a task begins, the task SHOULD have exactly one assignee, the person directly responsible for it, even where the tracker allows several. (claims: single-accountable-owner, assign-when-work-begins, github-assignees)
- **backlog-is-kept-ordered**: The backlog SHOULD be kept ordered, as a ranked list or by a tracker's priority levels, and where its rank orders it, an item MAY leave a priority field empty. (claims: backlog-is-ordered, linear-priority-levels, github-priority-field, linear-priority-optional)

### Milestones

- **link-tasks-to-milestones**: Where a project uses milestones, each task SHOULD be linked to the milestone it serves (in Scrum, the Sprint Goal). (claims: github-milestones-track-goal, github-milestones-group-issues, nasa-tasks-and-milestones-from-wbs, linear-issue-in-one-project, sprint-goal-links-the-work)

### Blocked tasks

- **identify-blocked-tasks-and-blockers**: The team SHOULD identify each blocked task, and what blocks it, when it reviews its active work, as in a Daily Scrum. (claims: daily-scrum-identifies-impediments, kanban-review-active-items, linear-relations-remove-blockers)
- **mark-blocked-tasks**: Where the tracker allows it, a blocked task SHOULD be marked as blocked, so it shows apart from work that is not waiting. (claims: github-blocked-icon, jira-flag-marks-blocked, linear-relations-remove-blockers)
- **remove-identified-blockers**: The team SHOULD act to remove each blocker it identifies. (claims: kanban-unblock-blocked-work, scrum-master-removes-impediments, linear-relations-remove-blockers)
- **blocked-task-references-blocker**: A blocked task SHOULD carry, on the item itself, a brief note with enough text to name the cause of the block, giving the reason it is blocked and naming the specific blocker, whom or what it is waiting on. (claims: github-define-blocked-by, jira-flag-with-reason, blocker-note-states-reason, waiting-for-names-whom, trackers-record-blocked-by-links)
- **blocker-links-the-blocking-item**: Where a blocked task waits on a tracked item, it SHOULD record that item as a "blocked by" link from the blocked task. (claims: trackers-record-blocked-by-links, github-define-blocked-by, jira-blocked-by-link, linear-relations-remove-blockers)
- **blocker-records-dates**: A blocker note MAY record the date the block started and the date it was resolved. (claim: blocker-note-records-dates)
- **keep-resolved-blockers**: Resolved blocker notes SHOULD be kept, not thrown away, so they can be clustered by cause to improve the process. (claim: keep-resolved-blockers-for-clustering)

## Breaking work into tasks

*This section is informative.*

1. Start from the whole scope. List every piece of work it holds, including project management. No two pieces overlap. Where a work breakdown structure is used, check that the activities under each work package add up to all of that package's work.
2. Name the person or team responsible for each piece of work being broken down.
3. Split each story or backlog item into vertical slices: each slice delivers an outcome a user or the project can see, from interface to storage, not one layer of the system.
4. Let the people who will do the work break each slice into tasks and size them. A task estimated at a week or more, or one nobody can estimate because its work has not been thought through, is split again. Stories stay within one iteration, and WBS work packages within about 80 hours and one reporting period.
5. Write each task: a title that says what it is, the outcome it delivers to its story, the visible action it takes, a done test of pass/fail statements the team agrees on, and a rough time expectation. A sub-issue keeps its link to the parent item.
6. Order the backlog, as a ranked list or by the tracker's priority levels. A task still waiting in the backlog has no assignee yet, and where rank orders the backlog its priority field may stay empty.
7. Where the project uses milestones, link each task to the milestone it serves; in Scrum, the Sprint Goal plays that part.
8. When work on a task begins, the person who starts it is its one assignee.

## Handling a blocked task

*This section is informative.*

1. Bring blocked tasks up when active work is reviewed (in Scrum, the Daily Scrum), naming what blocks each one.
2. Where the tracker allows it, mark the task as blocked: GitHub and Linear show it from its "blocked by" link, and Jira adds a flag.
3. Where the task waits on a tracked item, add a "blocked by" link from the task to that item.
4. Add a brief note on the task giving the reason and whom or what it waits on; teams that track flow also write the date the block started.
5. Act to remove the block.
6. When it clears, write the resolved date if the team records dates, and keep the note with the other resolved blockers so recurring causes show up.

## Examples

*This section is informative.*

A task too large and too vague to act on:

```text
Internet integration                       (estimate: 3 weeks)
```

The same work broken down. Each task is small, names a visible action and carries a done test:

```text
Title:     Add the "Sign in with GitHub" button to the login page
Action:    Render the button and wire it to the OAuth start endpoint
Done when: - The button appears on /login for signed-out users
           - Clicking it redirects to github.com/login/oauth/authorize
           - The existing email sign-in still passes its tests
Expect:    about half a day
Status:    In progress
Assignee:  Dana
Priority:  High
Milestone: Beta sign-up
```

In a task's text, a vague verb such as "think" names no physical action anyone can tell was done; a visible action does:

```text
Vague:    "Think about the export format"
Visible:  "Write the CSV column list for the export in the spec"
```

A layer split, and a vertical split of the same story:

```text
By layer (avoid):   "Build the export UI"  /  "Add the export table"  /  "Write the export API"
Vertical slices:    "Export one report as CSV"  /  "Export a filtered report"  /  "Schedule a weekly export"
```

A blocked task waiting on a tracked item:

```text
Blocked by:  #412 Rotate the staging OAuth secret
Note:        Waiting on the new client secret from the identity team; sign-in fails without it.
Blocked:     2026-11-20 -> 2026-11-22
```

## What a reviewer looks for

- A backlog item bigger than a task left unbroken, or a piece of broken-down work with no responsible person or team.
- A breakdown that leaves part of the scope out, or, in a work breakdown structure, a work package whose activities do not add up to its work.
- Two tasks, or two work breakdown structure elements, whose scope overlaps.
- Stories split by architectural layer instead of into vertical slices.
- Sizes set by someone other than the people who will do the work.
- A backlog item or task too big to finish in hours to a few days, including one of a week or more, or one that cannot be estimated, left unsplit; a story too big for one iteration; a WBS work package over about 80 hours or one reporting period.
- A task that is not specific, not clear enough for its assignee to perform, states no outcome, does not serve its story, has a title that does not say what it is, or names a vague verb such as "think" instead of a visible action.
- A task with no done test, or one whose criteria are not measurable pass/fail statements.
- A task with no time expectation.
- Every task assigned at planning, long before work on it begins; a started task with no assignee or with several; a backlog with no order.
- In a project that uses milestones, a task not linked to the milestone it serves.
- A blocked task not identified, not marked as blocked where the tracker allows it, left without action, with no "blocked by" link where it waits on a tracked item, with no specific blocker, or with no note giving the reason; resolved blocker notes discarded.

## A complete review must establish

- Every backlog item bigger than a task is broken into smaller tasks, and each piece of broken-down work has a responsible person or team.
- The breakdown covers the whole scope with no two tasks overlapping; where a WBS is used, each work package's activities add up to its work; and each story is split into vertical slices.
- Each task was sized by the people who will do it.
- No backlog item or task too big for hours to a few days is left unsplit, every unestimable task was split, every story fits one iteration, and every WBS work package is within about 80 hours and one reporting period.
- Every task is specific and clear to its assignee, states its outcome, serves its story, has a title that states it, names a visible action, carries a pass/fail done test the team agrees on, and has a time expectation.
- Assignment is decided close to when work begins, every started task has exactly one assignee, and the backlog is ordered.
- Where the project uses milestones, every task is linked to the milestone it serves.
- Every blocked task is identified, marked as blocked where the tracker allows it, acted on, linked to the item it waits on where that is a tracked item, and carries a brief note giving the reason and naming the specific blocker, whom or what it waits on; resolved blocker notes are kept.

## A build must establish

- `work-has-a-responsible-owner`: every piece of broken-down work has a responsible person or team.
- `breakdown-covers-all-scope`: the breakdown includes all of the work in scope, project management included.
- `work-package-activities-add-up`: where a WBS is used, each work package's activities add up to all of its work.
- `tasks-do-not-overlap`: no two tasks of the breakdown overlap in scope.
- `split-into-vertical-slices`: each story or backlog item is split into vertical slices, not by architectural layer.
- `doers-size-their-tasks`: every task's size was set by the people who will do it.
- `task-sized-hours-to-a-few-days`: every backlog item or task too big to finish in hours to a few days is broken into smaller tasks, and none, including any task estimated at a week or more, is left unsplit.
- `split-unestimable-tasks`: no task whose duration cannot be estimated is left unsplit.
- `story-fits-one-iteration`: every user story fits within one iteration.
- `work-package-within-eighty-hours`: where a WBS is used, every lowest-level work package is about 80 hours of effort or less.
- `work-package-within-one-reporting-period`: where a WBS is used, every lowest-level work package fits within one reporting period.
- `tasks-specific-and-actionable`: every task is specific enough for everyone on the team to understand and clear enough for its assignee to perform.
- `task-states-its-outcome`: every task describes a concrete piece of work with a defined outcome.
- `task-serves-its-story`: every task contributes to the story it belongs to.
- `task-title-states-the-task`: every task's title states directly what the task is.
- `task-names-visible-action`: every task names a physical, visible action.
- `task-has-done-test`: every task carries a done test the team agrees on.
- `done-test-is-pass-fail`: every done test is a set of measurable pass/fail statements.
- `task-has-time-expectation`: every task carries a time expectation.
- `defer-assignment-until-work-starts`: who works on each task is decided close to when work on it begins, not for every task at planning.
- `started-task-has-one-owner`: every started task has exactly one assignee.
- `backlog-is-kept-ordered`: the backlog is ordered, by rank or by priority levels.
- `link-tasks-to-milestones`: where the project uses milestones, every task is linked to the milestone it serves.
- `identify-blocked-tasks-and-blockers`: every blocked task, and what blocks it, is identified when active work is reviewed.
- `mark-blocked-tasks`: where the tracker allows it, every blocked task is marked as blocked.
- `remove-identified-blockers`: every identified blocker is acted on.
- `blocked-task-references-blocker`: every blocked task carries a brief note naming the cause and the specific blocker, whom or what it waits on.
- `blocker-links-the-blocking-item`: every blocked task that waits on a tracked item has a "blocked by" link to it.
- `blocker-records-dates`: where dates are recorded, a blocker note gives the start date and the resolved date.
- `keep-resolved-blockers`: resolved blocker notes are kept.

## Rationale

*This section is informative.*

The method owners agree on the shape of a breakdown. The Scrum Guide has refinement break items into smaller, more precise ones with a description, order and size, and has the Developers who do the work size it and own their plan. The NASA WBS Handbook defines all of a project's work as a predominantly product-oriented structure, project management included, and ties responsibility for each piece of it to organisations through a Responsibility Assignment Matrix, integrating the WBS with the organisational structure. PRINCE2 hands work to a team as a work package. Asana's WBS guide gives each work package an owner. GitHub's sub-issues, Jira's links and Linear's estimates are the trackers' forms of the same practice. The rule against overlap comes from the WBS rule that elements do not overlap in scope, lest work be duplicated and responsibility blur, and from Wake, for whom a specific task keeps other tasks from overlapping.

Small tasks rest on heuristics, not studies. Spolsky and DORA independently give small figures, both with a week as too big: Spolsky's 2 to 16 hours a task is hours to a couple of days, and DORA gives hours to a few days, slicing work into batches that can be completed in hours and keeping a feature to no more than a few days; the Scrum Guide says decomposition into items of one day or less is often done; SAFe and INVEST bound stories at an iteration; the WBS 80-hour rule bounds a work package, which is coarser than a task. The sources agree on "small" but not on one number, so the size rules are SHOULDs, and the number the guideline settles on is the range the cited sources jointly support, hours to a few days, which leaves the owner no open question on it.

Wording rules come from Wake's SMART tasks, Linear's method and GTD's next action, and the done test from the Scrum Guide's Definition of Done, the Kanban Guide's definition of when an item is started and finished, and the acceptance criteria of Scrum Alliance and Atlassian. One owner per piece of work comes from Linear, which assigns an issue to one person at a time for clear ownership. GitHub allows up to ten assignees, so single ownership is a team practice, not a tool constraint. Cohn and Scrum.org advise choosing the owner when the work begins: Cohn prefers to decide who works on a task close to when it begins, and a Scrum.org trainer warns that pre-assigning tasks undermines self-management. The Scrum Guide orders the backlog, and Linear makes priority an optional property, so an ordered backlog does not need a priority on every item. GTD's Waiting For list, which keeps items waiting on someone or something else apart from the rest, is the personal-method counterpart of marking a task as blocked. It is also the counterpart of a blocked task's note naming whom or what it waits on.

The second check refuted `pre-assigning-undermines-self-management` in part: its quote holds that pre-assigning undermines self-management and adaptability, but not the advice to let people pull work when ready, and it is a trainer's blog post rather than the Scrum Guide. `defer-assignment-until-work-starts`, which cites it, is held at SHOULD. The 100% rule and the 80-hour rule come from Wikipedia's summary of the PMI standard, and PRINCE2 from the PRINCE2 wiki, because the primary texts could not be fetched. The no-overlap rule comes from the same Wikipedia summary.

The research contradicts a check that every todo has an assignee and a priority: assignment is advised when work begins, Scrum orders the backlog rather than labelling priority, and Linear allows "No priority", so `defer-assignment-until-work-starts`, `started-task-has-one-owner` and `backlog-is-kept-ordered` state what they support. The research finds no source stating the other two checks as they were written, as MUSTs on every todo. No source states that a task is never assigned to a milestone that does not exist: trackers only offer existing milestones to pick, but no source states it as a rule, so no rule here states it and it remains the team's own policy. For the blocker check, the sources recommend, or offer as an option, a blocked task naming what blocks it, so `blocked-task-references-blocker` is written at SHOULD from GitHub's best practices, Jira's flag comment, Magennis and Leopold's blocker note and GTD's Waiting For list.

Ordering thin end-to-end slices belongs to [adc.principle.steel-thread-first](cookbook:b224ef56-65f5-45fd-8842-767b20df6736), and writing the spec before code to [adc.guideline.planning.code-quality.spec-driven-development](cookbook:138eed2b-6b13-40ac-8c99-1f7860420b42).

## References

*This section is informative. Every reference is informative.*

- Schwaber and Sutherland, [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- Vacanti and Coleman, [The Kanban Guide](https://kanbanguides.org/english/)
- Scaled Agile, [Story](https://framework.scaledagile.com/story)
- NASA, [Work Breakdown Structure Handbook](https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf)
- Wikipedia, [Work breakdown structure](https://en.wikipedia.org/wiki/Work_breakdown_structure)
- PRINCE2 wiki, [Work package](https://prince2.wiki/management-products/work-package/)
- Asana, [Work Breakdown Structure (WBS)](https://asana.com/resources/work-breakdown-structure)
- GitHub, [Adding sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues), [Creating issue dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies), [About milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones), [Assigning issues and pull requests](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/assigning-issues-and-pull-requests-to-other-github-users) and [Best practices for Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects)
- Linear, [Issue properties](https://linear.app/docs/issue-property), [Assigning issues](https://linear.app/docs/assigning-issues), [Projects](https://linear.app/docs/projects) and [Write issues, not user stories](https://linear.app/method/write-issues-not-user-stories)
- Atlassian, [Flag a work item](https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/), [Link work items](https://support.atlassian.com/jira-software-cloud/docs/link-issues/) and [Acceptance criteria](https://www.atlassian.com/work-management/project-management/acceptance-criteria)
- Scrum Alliance, [Everything You Need to Know About Acceptance Criteria](https://resources.scrumalliance.org/article/need-know-acceptance-criteria)
- Bill Wake, [INVEST in Good Stories, and SMART Tasks](https://xp123.com/invest-in-good-stories-and-smart-tasks/)
- Humanizing Work, [The Humanizing Work Guide to Splitting User Stories](https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/)
- Joel Spolsky, [Painless Software Schedules](https://www.joelonsoftware.com/2000/03/29/painless-software-schedules/)
- DORA, [Working in small batches](https://dora.dev/capabilities/working-in-small-batches/)
- Mike Cohn, [Should a Team Assign Work During Sprint Planning?](https://www.mountaingoatsoftware.com/blog/should-a-team-assign-work-during-sprint-planning)
- Scrum.org, [Why pre-assigning tasks in Scrum is a bad idea](https://www.scrum.org/resources/blog/why-pre-assigning-tasks-scrum-bad-idea-and-what-do-instead)
- Leopold and Magennis, [Blockers and defects for process improvement](https://www.infoq.com/articles/blockers-defects-process-improvement)
- David Allen, [Some key GTD definitions](https://gettingthingsdone.com/2010/10/some-key-gtd-definitions/)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | break-down-assign-and-prioritize-tasks states its size bound in words instead of naming another rule |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: task-breakdown rules written from cited research, reviewed in 3 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
