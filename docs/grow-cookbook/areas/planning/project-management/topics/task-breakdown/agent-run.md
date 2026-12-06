The task-breakdown research is rewritten from fresh sources, and the exact validate command prints "✓ Research passed."

The validator also printed 3 `prior-rule-kept` advisories. `rules.md` still cites `task-has-assignee-and-priority-prior`, `task-milestone-must-exist-prior` and `blocked-task-references-blocker-prior`, and those three rules have to be rewritten or dropped. I did not touch `rules.md`, since the brief limited me to the two files. Nothing is committed.

Files:
- cookbook/guidelines/planning/project-management/task-breakdown/research/research.json
- cookbook/guidelines/planning/project-management/task-breakdown/research/research.md

Claims per question (72 in all):
- best-practices: 19 (16 sourced and the 3 prior claims)
- known-solutions: 22
- platform-guidelines: 20
- experts-view: 11

Every quote was checked word for word against the fetched page text.

Sources: the Scrum Guide 2020, the Kanban Guide v2025.5, SAFe, the NASA WBS Handbook 2021, PRINCE2 through prince2.wiki, the GitHub, Jira and Linear docs, Wikipedia's reproduction of the PMI WBS standard, Asana, Atlassian, Scrum Alliance, Wake (xp123), Spolsky, DORA, Humanizing Work, Cohn, Scrum.org (Grew), Magennis and Leopold (InfoQ), and GTD.

These sources could not be used, and the limitations record each one:
- PMI, ISO and GAO refused the fetches (HTTP 403).
- The AXELOS PRINCE2 manual is paywalled, so its public summary stands in and the trust basis says so.

Apple, Android and Windows have no bearing on this topic.

There are no splits and no slots, so `open_questions` is `[]`.

Verdicts:
1. break-down-assign-and-prioritize-tasks: supported (refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates)
2. work-has-a-responsible-owner: supported (nasa-ram-assigns-responsibility, prince2-work-package-assigns-products, asana-work-package-owner)
3. breakdown-covers-all-scope: supported (wbs-hundred-percent-rule, nasa-wbs-defines-all-work, nasa-wbs-includes-project-management)
4. work-package-activities-add-up: supported (wbs-activities-add-up)
5. split-into-vertical-slices: supported (split-vertically-not-by-layer, safe-story-vertical-slice, wbs-outcomes-not-actions)
6. doers-size-their-tasks: supported (developers-size-the-work, doers-estimate-their-tasks, decompose-to-one-day-or-less, developers-own-the-sprint-backlog)
7. task-sized-hours-to-a-few-days: supported (decompose-to-one-day-or-less, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches)
8. split-large-estimates: supported (linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall)
9. split-unestimable-tasks: supported (large-chunky-tasks-hide-design, linear-break-up-large-estimates)
10. story-fits-one-iteration: supported (stories-small-enough-for-an-iteration, pbi-done-within-one-sprint, stories-few-person-weeks)
11. work-package-within-eighty-hours: supported (wbs-eighty-hour-heuristic, asana-eight-eighty-rule)
12. work-package-within-one-reporting-period: supported (wbs-reporting-period-heuristic)
13. tasks-specific-and-actionable: supported (task-specific-enough-to-understand, linear-issue-clear-for-assignee)
14. task-states-its-outcome: supported (linear-task-defined-outcome)
15. task-serves-its-story: supported (smart-task-relevant)
16. task-title-states-the-task: supported (task-title-states-the-task)
17. task-names-visible-action: supported (next-action-physical-and-visible)
18. task-has-done-test: supported (task-has-a-done-test, kanban-define-started-and-finished, scrum-definition-of-done)
19. done-test-is-pass-fail: supported (acceptance-criteria-pass-fail, acceptance-criteria-measurable-not-vague)
20. task-has-time-expectation: supported (smart-task-time-boxed)
21. started-task-has-one-owner: supported (single-accountable-owner, assign-when-work-begins, github-assignees)
22. backlog-is-kept-ordered: supported (backlog-is-ordered, linear-priority-levels, github-priority-field)
23. task-has-assignee-and-priority: contradicted (task-has-assignee-and-priority-prior; against it: assign-when-work-begins, pre-assigning-undermines-self-management, linear-priority-optional, single-accountable-owner, backlog-is-ordered). The sources hold this at SHOULD at most: one owner once work starts, and an ordered backlog.
24. link-tasks-to-milestones: supported (github-milestones-track-goal, github-milestones-group-issues, nasa-tasks-and-milestones-from-wbs, linear-issue-in-one-project, sprint-goal-links-the-work)
25. task-milestone-must-exist: unsupported (task-milestone-must-exist-prior)
26. identify-blocked-tasks-and-blockers: supported (daily-scrum-identifies-impediments, kanban-review-active-items, linear-relations-remove-blockers)
27. mark-blocked-tasks: supported (github-blocked-icon, jira-flag-marks-blocked, linear-relations-remove-blockers)
28. remove-identified-blockers: supported (kanban-unblock-blocked-work, scrum-master-removes-impediments, linear-relations-remove-blockers)
29. blocker-links-the-blocking-item: supported (trackers-record-blocked-by-links, github-define-blocked-by, jira-blocked-by-link, linear-relations-remove-blockers)
30. blocker-states-reason: supported (jira-flag-with-reason, blocker-note-states-reason)
31. blocker-records-dates: supported (blocker-note-records-dates)
32. keep-resolved-blockers: supported (keep-resolved-blockers-for-clustering)
33. blocked-task-references-blocker: contradicted (blocked-task-references-blocker-prior; against it: github-define-blocked-by, jira-flag-with-reason, blocker-note-states-reason). The sources recommend this or offer it as an option, so it holds at SHOULD, not MUST.

New practices no rule covers, each at SHOULD:
- tasks-do-not-overlap: new (wbs-no-overlap, task-specific-enough-to-understand)
- defer-assignment-until-work-starts: new (assign-when-work-begins, pre-assigning-undermines-self-management)
- blocker-names-whom-or-what-it-waits-on: new (waiting-for-names-whom, trackers-record-blocked-by-links, blocker-note-states-reason)
