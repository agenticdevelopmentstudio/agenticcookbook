--- draft-1.md
+++ draft.md
@@ -78,7 +78,7 @@
 
 ### Task size
 
-- **task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a couple of days: each backlog item or task too big for that SHOULD be broken into smaller tasks, and no task estimated at a week or more SHOULD be left unsplit, since a task of a week or more has not been broken down enough. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches)
+- **task-sized-hours-to-a-few-days**: A task SHOULD be small enough to finish in hours to a few days: each backlog item or task too big for that SHOULD be broken into smaller tasks at planning or refinement, and no task estimated at a week or more SHOULD be left unsplit, since a task of a week or more has not been broken down enough. (claims: refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches)
 - **split-unestimable-tasks**: A task whose duration cannot be estimated, because the work behind it has not been thought through, SHOULD be broken into smaller tasks. (claims: large-chunky-tasks-hide-design, linear-break-up-large-estimates)
 - **story-fits-one-iteration**: A user story above the tasks SHOULD be small enough to finish within one iteration. (claims: stories-small-enough-for-an-iteration, pbi-done-within-one-sprint, stories-few-person-weeks)
 - **work-package-within-eighty-hours**: In a work breakdown structure, a lowest-level work package SHOULD be no more than about 80 hours of effort. (claims: wbs-eighty-hour-heuristic, asana-eight-eighty-rule)
@@ -195,7 +195,7 @@
 - Two tasks, or two work breakdown structure elements, whose scope overlaps.
 - Stories split by architectural layer instead of into vertical slices.
 - Sizes set by someone other than the people who will do the work.
-- A backlog item or task too big to finish in hours to a couple of days, including one of a week or more, or one that cannot be estimated, left unsplit; a story too big for one iteration; a WBS work package over about 80 hours or one reporting period.
+- A backlog item or task too big to finish in hours to a few days, including one of a week or more, or one that cannot be estimated, left unsplit; a story too big for one iteration; a WBS work package over about 80 hours or one reporting period.
 - A task that is not specific, not clear enough for its assignee to perform, states no outcome, does not serve its story, has a title that does not say what it is, or names a vague verb such as "think" instead of a visible action.
 - A task with no done test, or one whose criteria are not measurable pass/fail statements.
 - A task with no time expectation.
@@ -208,7 +208,7 @@
 - Every backlog item bigger than a task is broken into smaller tasks, and each piece of broken-down work has a responsible person or team.
 - The breakdown covers the whole scope with no two tasks overlapping; where a WBS is used, each work package's activities add up to its work; and each story is split into vertical slices.
 - Each task was sized by the people who will do it.
-- No backlog item or task too big for hours to a couple of days is left unsplit, every unestimable task was split, every story fits one iteration, and every WBS work package is within about 80 hours and one reporting period.
+- No backlog item or task too big for hours to a few days is left unsplit, every unestimable task was split, every story fits one iteration, and every WBS work package is within about 80 hours and one reporting period.
 - Every task is specific and clear to its assignee, states its outcome, serves its story, has a title that states it, names a visible action, carries a pass/fail done test the team agrees on, and has a time expectation.
 - Assignment is decided close to when work begins, every started task has exactly one assignee, and the backlog is ordered.
 - Where the project uses milestones, every task is linked to the milestone it serves.
@@ -222,7 +222,7 @@
 - `tasks-do-not-overlap`: no two tasks of the breakdown overlap in scope.
 - `split-into-vertical-slices`: each story or backlog item is split into vertical slices, not by architectural layer.
 - `doers-size-their-tasks`: every task's size was set by the people who will do it.
-- `task-sized-hours-to-a-few-days`: every backlog item or task too big to finish in hours to a couple of days is broken into smaller tasks, and none, including any task estimated at a week or more, is left unsplit.
+- `task-sized-hours-to-a-few-days`: every backlog item or task too big to finish in hours to a few days is broken into smaller tasks, and none, including any task estimated at a week or more, is left unsplit.
 - `split-unestimable-tasks`: no task whose duration cannot be estimated is left unsplit.
 - `story-fits-one-iteration`: every user story fits within one iteration.
 - `work-package-within-eighty-hours`: where a WBS is used, every lowest-level work package is about 80 hours of effort or less.
@@ -253,7 +253,7 @@
 
 The method owners agree on the shape of a breakdown. The Scrum Guide has refinement break items into smaller, more precise ones with a description, order and size, and has the Developers who do the work size it and own their plan. The NASA WBS Handbook defines all of a project's work as a predominantly product-oriented structure, project management included, and ties responsibility for each piece of it to organisations by integrating the WBS with the organisational structure. PRINCE2 hands work to a team as a work package. Asana's WBS guide gives each work package an owner. GitHub's sub-issues, Jira's links and Linear's estimates are the trackers' forms of the same practice. The rule against overlap comes from the WBS rule that elements do not overlap in scope, lest work be duplicated and responsibility blur, and from Wake, for whom a specific task keeps other tasks from overlapping.
 
-Small tasks rest on heuristics, not studies. DORA and Spolsky independently give hours to a couple of days, with a week as too big; the Scrum Guide says decomposition into items of one day or less is often done; SAFe and INVEST bound stories at an iteration; the WBS 80-hour rule bounds a work package, which is coarser than a task. The sources agree on "small" but not on one number, so the size rules are SHOULDs; rather than leave the number as an open question for the owner, the guideline settles on the sources' range of hours to a couple of days.
+Small tasks rest on heuristics, not studies. Spolsky gives 2 to 16 hours a task and DORA no more than a few days a feature, both with a week as too big; the Scrum Guide says decomposition into items of one day or less is often done; SAFe and INVEST bound stories at an iteration; the WBS 80-hour rule bounds a work package, which is coarser than a task. The sources agree on "small" but not on one number, so the size rules are SHOULDs; rather than leave the number as an open question for the owner, the guideline settles on the sources' range of hours to a few days.
 
 Wording rules come from Wake's SMART tasks, Linear's method and GTD's next action, and the done test from the Scrum Guide's Definition of Done, the Kanban Guide's definition of when an item is started and finished, and the acceptance criteria of Scrum Alliance and Atlassian. One owner per started task comes from Linear, which assigns an issue to one person at a time for clear ownership. GitHub allows up to ten assignees, so single ownership is a team practice, not a tool constraint. Cohn and Scrum.org advise choosing the owner when the work begins: Cohn prefers to decide who works on a task close to when it begins, and a Scrum.org trainer warns that pre-assigning tasks undermines self-management. The Scrum Guide orders the backlog, and Linear makes priority an optional property, so an ordered backlog does not need a priority on every item. GTD's Waiting For list, which keeps items waiting on someone or something else apart from the rest, is the personal-method counterpart of marking a task as blocked. It is also the counterpart of a blocked task's note naming whom or what it waits on.
 
