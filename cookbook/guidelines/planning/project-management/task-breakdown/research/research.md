# task-breakdown: research

Researched 2026-12-06. Every finding names the claim in `research.json` that holds its source, quote and score. Apple, Android and Windows have no bearing on this topic.

## Best practices

- **Cover all the scope.** The WBS 100% rule says the breakdown includes all the work in the project scope, project management included (wbs-hundred-percent-rule). The rule holds at the activity level too: the activities in a work package add up to all the work needed to finish it (wbs-activities-add-up). Elements are best named as outcomes, not actions (wbs-outcomes-not-actions).
- **No overlap.** WBS elements must not overlap in scope, or work is duplicated and responsibility blurs (wbs-no-overlap). Wake makes the same point for tasks: a specific task keeps other tasks from overlapping (task-specific-enough-to-understand).
- **Specific and actionable.** A task is specific enough that everyone understands what it involves (task-specific-enough-to-understand), and clear enough for its assignee to perform while giving teammates context (linear-issue-clear-for-assignee). Its title states the task directly (task-title-states-the-task), it describes a clear, defined outcome (linear-task-defined-outcome), and it is relevant to the story it serves (smart-task-relevant). GTD's next action is a physical, visible step (next-action-physical-and-visible).
- **A done test.** The team agrees what "done" means for a task (task-has-a-done-test). Acceptance criteria are pass/fail, never partly met (acceptance-criteria-pass-fail), and are quantified into a definitive threshold where possible (acceptance-criteria-measurable-not-vague).
- **A time expectation.** A task is time-boxed, even without a formal estimate, so people know when to seek help (smart-task-time-boxed). Stories stay at most a few person-weeks, and for some teams a few person-days (stories-few-person-weeks).
- **Blocked work names what it waits on.** GTD's Waiting For list holds what you wait on from someone or something else (waiting-for-names-whom).

## Known solutions

- **Trackers break work down.** GitHub sub-issues break larger work into tasks (github-sub-issues-break-down-work), and GitHub's best practices recommend splitting a large issue so people can work in parallel (github-break-large-issues). Linear reads a large estimate as uncertainty and recommends breaking the issue up (linear-break-up-large-estimates).
- **Owners.** Linear assigns an issue to one person at a time for clear ownership (single-accountable-owner). GitHub assignees show who is working on an issue, and the tool allows up to ten (github-assignees). Asana's WBS guide gives each work package an owner, a due date and a status (asana-work-package-owner).
- **Priority.** Linear offers No priority, Low, Medium, High and Urgent (linear-priority-levels), and makes priority optional (linear-priority-optional). GitHub suggests a single-select Low/Medium/High field (github-priority-field).
- **Milestones.** GitHub milestones track groups of issues (github-milestones-group-issues), and GitHub recommends milestones or labels to show how small issues fit the larger goal (github-milestones-track-goal). A Linear project groups issues toward an outcome or date, one project per issue (linear-issue-in-one-project).
- **Blocked work.** GitHub records "blocked by" links (trackers-record-blocked-by-links), shows a Blocked icon (github-blocked-icon), and recommends clearly defining what blocks what (github-define-blocked-by). Jira flags a blocked item (jira-flag-marks-blocked), offers an optional reason comment on the flag (jira-flag-with-reason), and has "is blocked by" and "blocks" links (jira-blocked-by-link). Linear marks issues blocked or blocking to help remove blockers (linear-relations-remove-blockers).
- **Size heuristics for work packages.** The 80-hour rule of thumb caps a lowest-level work package at 80 hours of effort (wbs-eighty-hour-heuristic), and Asana's 8/80 rule says the same (asana-eight-eighty-rule). A second rule of thumb keeps it within one reporting period (wbs-reporting-period-heuristic).

## Platform guidelines

The method owners and agencies whose guides govern work breakdown:

- **Scrum Guide.** Refinement breaks Product Backlog items into smaller, more precise items with order and size (refinement-breaks-down-and-sizes). The Developers who do the work size it (developers-size-the-work), and the Sprint Backlog is their plan (developers-own-the-sprint-backlog). Planning often decomposes items to one day or less, at the Developers' discretion (decompose-to-one-day-or-less). An item is ready when it can be Done within one Sprint (pbi-done-within-one-sprint). The Product Backlog is ordered (backlog-is-ordered). The Sprint Goal ties the selected items and the plan together (sprint-goal-links-the-work). The Daily Scrum identifies impediments (daily-scrum-identifies-impediments), and the Scrum Master causes their removal (scrum-master-removes-impediments). The Definition of Done gives a shared understanding of what was completed (scrum-definition-of-done).
- **Kanban Guide.** The Definition of Workflow defines when work items are started and finished (kanban-define-started-and-finished). Items are managed actively, including unblocking blocked work (kanban-unblock-blocked-work), and members commonly review active items regularly (kanban-review-active-items).
- **SAFe.** Stories are kept small enough to finish in one iteration (stories-small-enough-for-an-iteration), as small vertical slices of system behavior (safe-story-vertical-slice).
- **NASA WBS Handbook.** A WBS defines all the work for project completion (nasa-wbs-defines-all-work), including enabling effort such as project management (nasa-wbs-includes-project-management). Integrating the WBS with the organization assigns each piece of work to a responsible organization (nasa-ram-assigns-responsibility). Tasks and milestones are identified for each lowest-level element (nasa-tasks-and-milestones-from-wbs).
- **PRINCE2.** A work package assigns responsibility for creating products to a team manager or team member (prince2-work-package-assigns-products). This comes from a public summary because AXELOS's manual is paywalled.

PMI's WBS practice standard, ISO 21502 and the GAO Schedule Assessment Guide refused automated fetches. Their content is not cited except where the 100% rule is reproduced (wbs-hundred-percent-rule).

## The expert's view

- **Let the doers estimate.** Spolsky says only the programmer who will write the code can schedule it, and schedules written by management and handed down fail (doers-estimate-their-tasks).
- **Keep tasks small.** Spolsky's rule of thumb is 2 to 16 hours per task, and a one-week task is not broken down enough (small-tasks-hours-to-days). DORA names "not small enough" as the pitfall: features take no more than a few days, and anything over a week is too big (not-small-enough-is-the-pitfall). Work sliced to hours can be tested and deployed in under an hour (dora-small-batches).
- **A chunky task hides missing design.** A big task means the work has not been thought through, so its length cannot be known (large-chunky-tasks-hide-design).
- **Split vertically, not by layer.** Splitting by architectural layer is a common mistake that fails at independent and valuable (split-vertically-not-by-layer).
- **Assign when work starts.** Cohn prefers to decide who works on a task close to when it begins, not at planning (assign-when-work-begins). A Scrum.org trainer warns that pre-assigning tasks undermines self-management and adaptability, and advises letting people pull work when ready (pre-assigning-undermines-self-management).
- **Record blockers and learn from them.** Teams commonly put a brief reason on a blocked ticket (blocker-note-states-reason). Some also record the start and resolved dates (blocker-note-records-dates). Resolved blocker notes are kept, not thrown away, and are clustered by cause to improve the process (keep-resolved-blockers-for-clustering).

Three rules in the brief carried MUST and are recorded as prior claims. Every todo carrying both an assignee and a priority is contradicted: the sources defer assignment and make priority optional (task-has-assignee-and-priority-prior). A blocked todo referencing its blocker is contradicted at MUST: the sources recommend it or offer it as an option (blocked-task-references-blocker-prior). No source speaks to a todo being assigned to a nonexistent milestone (task-milestone-must-exist-prior).
