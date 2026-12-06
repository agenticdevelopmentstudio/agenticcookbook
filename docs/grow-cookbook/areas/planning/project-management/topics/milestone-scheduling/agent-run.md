I researched milestone-scheduling and wrote both files. The validate command prints `Research passed.`

Files (new; they replace the earlier research):
- cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.json
- cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.md
research.md has only the four required headings, in order. It names claim ids and carries no trust scores or independence values. Nothing is committed.

Claims per question (71 total, including 4 prior-text claims at trust 0):
- best-practices: 33 (3 of them prior claims)
- known-solutions: 22 (1 prior claim)
- platform-guidelines: 10
- experts-view: 6

Validation passed with two `prior-rule-kept` warnings. The current rules.md still cites the prior claims for milestone-has-status-and-target-date and blocked-milestone-has-issue-or-concern. The writer stage clears these when it rewrites the rules; they are not research failures.

Verdicts (rule, verdict, claim ids):
- define-and-sequence-milestones, supported: sequence-with-logic, milestones-are-zero-duration-key-events, github-milestones-due-date-progress, github-projects-roadmap-dates, linear-milestones-optional-date, linear-project-dependencies, jira-plan-dependencies, safe-roadmap-commit-near-forecast-far
- track-milestone-progress, supported: github-milestones-due-date-progress, linear-milestones-optional-date, safe-roadmap-commit-near-forecast-far
- milestone-marks-a-key-event, supported: milestones-are-zero-duration-key-events
- schedule-has-start-and-finish-milestones, supported: start-and-finish-milestones, sequence-with-logic
- work-is-not-a-milestone, supported: work-as-milestones-cannot-forecast, milestones-are-zero-duration-key-events
- keep-milestones-few, supported: too-many-milestones-mask-work
- document-standard-milestones, supported: standard-milestones-documented-with-criteria
- one-place-for-the-target-date, supported: github-define-blocked-by-and-one-target-date, single-schedule-dataset
- link-milestones-by-logic-not-fixed-dates, supported: sequence-with-logic, milestone-dates-calculated-from-logic, missing-logic-justified, hard-constraints-defeat-cpm, avoid-hard-date-constraints, linear-project-dependencies, jira-plan-dependencies, github-define-blocked-by-and-one-target-date
- justify-missing-logic, supported: missing-logic-justified
- no-hard-constraints-in-the-baseline, supported: avoid-hard-date-constraints, hard-constraints-defeat-cpm, constrained-dates-look-like-calendars
- justify-unavoidable-hard-constraints, supported: justify-unavoidable-hard-constraint
- milestone-chains-have-no-cycles, supported: assess-network-for-circular-logic, ms-project-refuses-circular-dependency, topological-order-iff-acyclic
- check-chains-by-topological-sort, slot (cycle-check-method): assess-network-for-circular-logic, topological-order-iff-acyclic, topological-sort-detects-cycles, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency, check-chains-by-topological-sort-prior
- report-the-cycle-found, supported: topological-order-iff-acyclic, jira-cyclic-links-detected-after, ms-project-refuses-circular-dependency
- identify-the-critical-path, supported: critical-path-is-longest-path, cpm-needs-activities-durations-dependencies, topological-sort-detects-cycles
- critical-chain-is-an-option, supported: critical-path-vs-critical-chain, critical-chain-uses-buffers
- hold-explicit-schedule-contingency, supported: schedule-contingency-is-explicit, risk-margin-not-padding
- estimate-without-padding, supported: risk-margin-not-padding
- size-contingency-by-risk-analysis, supported: schedule-risk-analysis-sizes-contingency, margin-sizing-methods-vary
- status-against-a-status-date, supported: status-date-separates-actual-from-remaining
- status-date-is-not-view-or-save-date, supported: status-date-not-view-date
- update-on-a-regular-cadence, supported: update-cadence-by-duration-complexity-risk, linear-update-reminders, kanban-unblock-and-review, schedules-are-halfhearted
- track-more-often-than-reported, contradicted (GAO says "should consider", which supports MAY): track-more-often-than-reported-prior, consider-tracking-finer-than-reporting
- milestone-has-status-and-target-date, contradicted (supported at SHOULD, not MUST; Linear makes milestone dates optional): milestone-has-status-and-target-date-prior, linear-milestones-optional-date, schedule-narrative-explains-changes, github-status-updates, linear-project-health-updates
- keep-a-baseline-and-report-variance, supported: baseline-and-variance
- explain-every-milestone-date-change, supported: schedule-narrative-explains-changes, linear-project-health-updates
- document-schedule-changes, supported: schedule-narrative-explains-changes
- identify-at-risk-or-blocked-milestones, supported: regular-updates-reveal-late-work, jira-plan-dependencies, jira-timeline-warnings, jira-flag-impediment, github-issue-dependencies, linear-project-dependencies, linear-project-health-updates, github-status-updates
- act-on-blocked-milestones, supported: kanban-unblock-and-review, scrum-impediments
- at-risk-milestone-names-its-risk, supported: schedule-narrative-explains-changes, variance-root-cause-and-impact, linear-project-health-updates, github-status-updates, prince2-highlight-reports-issues
- blocked-milestone-has-issue-or-concern, contradicted (supported at SHOULD, not MUST; no tracker requires a reason, and Jira only suggests one): blocked-milestone-has-issue-or-concern-prior, github-define-blocked-by-and-one-target-date, jira-flag-impediment, github-issue-dependencies, prince2-issue-includes-concern
- forecast-dates-from-history-as-ranges, supported: kanban-sle-forecast, evidence-based-scheduling
- forecast-charts-do-not-replace-empiricism, supported: scrum-forecasting-practices
- commit-after-uncertainty-narrows, supported: commit-after-cone-narrows, early-commitments-sabotage-projects
- commit-near-term-forecast-later, supported: safe-roadmap-commit-near-forecast-far
- fix-the-date-flex-the-scope, supported: fixed-time-variable-scope, estimates-versus-appetites, scrum-sprint-fixed-length, scrum-product-goal-target, linear-cycles-not-releases
- milestone-has-completion-criteria, new (SHOULD; GAO): milestone-has-clear-completion-conditions
- float-is-not-contingency, new (SHOULD NOT; GAO and NASA): float-is-not-contingency
- contingency-under-change-control, new (SHOULD; GAO): contingency-under-change-control
- find-variance-cause-and-impact, new (SHOULD; NASA): variance-root-cause-and-impact
- reforecast-work-left-before-the-status-date, new (SHOULD; NASA and GAO): reforecast-work-left-before-status-date
- plan-near-term-in-detail, new (MAY; rolling wave, GAO and NASA): rolling-wave-near-term-detail

There are no splits, so open_questions is empty.

Gaps recorded under limitations:
- PMI: the pages returned 403, so the PMBOK Guide is not quoted.
- ISO 21502: paywalled. Its public preview shows only the table of contents.
- Not reached: ISO 31000 and LeSS.
- PRINCE2: covered only by a PeopleCert article and prince2.wiki, a secondary source.
- Cycle handling: no GitHub or Linear page says whether they refuse cyclic dependencies.
- NASA handbook: the 2010 edition was read because the 2020 PDF was too large to fetch.
