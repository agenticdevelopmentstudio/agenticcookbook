# milestone-scheduling: research

Researched 2026-12-06. Every finding names the claim in `research.json` that holds its source, quote and score. Apple, Android and Windows have no bearing on this topic.

## Best practices

What is current best practice for this topic?

- **A milestone is a key event with no duration.** GAO and NASA both define a milestone as a point in time with no duration that marks a key event (milestones-are-zero-duration-key-events). Every schedule has a start milestone and a finish milestone (start-and-finish-milestones). Each milestone has clear conditions for completion (milestone-has-clear-completion-conditions). If work is modelled as a milestone, recorded progress can no longer forecast key dates (work-as-milestones-cannot-forecast). Too many milestones hide the work most likely to delay them (too-many-milestones-mask-work). An organization may document its standard milestones with a description, completion criteria and a decision authority (standard-milestones-documented-with-criteria).
- **Sequence by logic, not by dates.** Every activity and milestone except the start and finish has a predecessor and a successor (sequence-with-logic), and milestone dates are calculated from that logic (milestone-dates-calculated-from-logic). Missing logic must be justified (missing-logic-justified). Hard date constraints stay out of the baseline and official status updates (avoid-hard-date-constraints), because they distort the critical path and every later date (hard-constraints-defeat-cpm). A constraint that cannot be avoided must be justified by a controlling event outside the schedule (justify-unavoidable-hard-constraint).
- **No circular logic.** The network is checked for circular logic, which cannot exist in a valid schedule (assess-network-for-circular-logic).
- **Know the critical path.** The schedule identifies its critical path, the longest logic-linked path, which sets the earliest finish (critical-path-is-longest-path).
- **Explicit contingency.** Margin is held as separate, named contingency activities (schedule-contingency-is-explicit), and activity estimates carry no padding (risk-margin-not-padding). GAO sizes contingency by schedule risk analysis (schedule-risk-analysis-sizes-contingency). NASA allows several sizing methods, from expert judgment to probabilistic analysis (margin-sizing-methods-vary). Float is not contingency (float-is-not-contingency), and spending contingency goes through change control (contingency-under-change-control).
- **Status against a status date.** Each update is taken against one status date that divides actual from remaining work (status-date-separates-actual-from-remaining). The view date and the save date are not the status date (status-date-not-view-date). Incomplete work is never left sitting before the status date; it is re-forecast (reforecast-work-left-before-status-date).
- **Regular updates.** Cadence follows the project's duration, complexity and risk, and neither standard fixes one interval (update-cadence-by-duration-complexity-risk). Regular updates show what is complete, in progress or late (regular-updates-reveal-late-work). GAO only says managers should *consider* tracking more often than they report (consider-tracking-finer-than-reporting).
- **Baseline and variance.** The current schedule is compared with a baseline to reveal variance and its downstream effect (baseline-and-variance), and a significant variance is traced to its root cause and impact (variance-root-cause-and-impact). Changes made during statusing are documented, and the narrative explains every change to a key milestone date (schedule-narrative-explains-changes). All reporting comes from one schedule dataset (single-schedule-dataset).

## Known solutions

What solutions, patterns, libraries and tools already exist, and how do they compare?

- **GitHub.** Milestones show a due date, a completion percentage and the open and closed items (github-milestones-due-date-progress). The Projects roadmap lays items out by start and target date fields (github-projects-roadmap-dates). Issue dependencies record blocked-by links and mark blocked issues (github-issue-dependencies). Status updates carry On track or At risk, dates and an optional message (github-status-updates).
- **Linear.** Project milestones track progress, and their dates are optional (linear-milestones-optional-date). Project dependencies are end-to-start, and a violated one shows in red (linear-project-dependencies). Project updates carry an On track, At risk or Off track health and cover delays and target-date changes (linear-project-health-updates). Reminders prompt updates at a cadence the team sets (linear-update-reminders). Cycles are repeating 1–8 week time boxes not tied to releases (linear-cycles-not-releases).
- **Jira.** Plan dependencies turn red when the lead-in item puts the dependent at risk (jira-plan-dependencies), and the timeline warns when an item passes its due or end date (jira-timeline-warnings). A blocked item can be flagged, and a reason comment is suggested but optional (jira-flag-impediment). Jira does not prevent cyclic links; its knowledge base finds them afterwards from an exported CSV (jira-cyclic-links-detected-after).
- **Microsoft Project.** It cannot calculate a circular schedule, cancels the link that would create one, and shows "Circular" while one exists (ms-project-refuses-circular-dependency).
- **Cycle checking.** A complete topological order exists only when the graph has no cycle. Python's graphlib raises CycleError and reports the cycle as a list of nodes (topological-order-iff-acyclic). Kahn's sort fails exactly when there is a cycle, and topological sorting underlies both dependency scheduling and critical path algorithms (topological-sort-detects-cycles). Tools differ on when they check: Microsoft Project checks at entry, while Jira's check is an after-the-fact export scan. Neither GitHub's nor Linear's documentation says either way.
- **Critical path and critical chain.** CPM needs activities, durations and dependencies, and finds the longest path (cpm-needs-activities-durations-dependencies). Critical chain is a resource-based alternative (critical-path-vs-critical-chain). It pools time taken out of task estimates into buffers, and it equals the critical path when resources are unlimited (critical-chain-uses-buffers).
- **Rolling wave.** The near term is planned in discrete detail and later work stays at a summary level (rolling-wave-near-term-detail).
- **Fixed time, variable scope.** Shape Up fixes the appetite and varies the scope (fixed-time-variable-scope).

## Platform guidelines

What do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?

The platforms here are the method owners and the trackers. Apple, Android and Windows have no bearing.

- **GitHub's best practices.** Define what blocks what, and keep a target ship date in one place, not spread across fields (github-define-blocked-by-and-one-target-date).
- **Scrum Guide.** Sprints are fixed length, one month or less (scrum-sprint-fixed-length). The Product Goal is a target to plan against (scrum-product-goal-target). Burn-downs, burn-ups and cumulative flows help but do not replace empiricism (scrum-forecasting-practices). Impediments are identified at the Daily Scrum, and the Scrum Master causes their removal (scrum-impediments).
- **Kanban Guide.** A service level expectation forecasts an item's elapsed time with a probability, based on historical cycle time (kanban-sle-forecast). Members unblock blocked work and commonly review active items regularly (kanban-unblock-and-review).
- **PRINCE2.** An issue is anything that could affect the project, a concern included (prince2-issue-includes-concern), from a PeopleCert article. Highlight reports summarize progress and issues, and a forecast breach of tolerance is an exception (prince2-highlight-reports-issues), from a secondary source.
- **SAFe.** The roadmap commits the next increment and forecasts the following ones, with milestones to track progress (safe-roadmap-commit-near-forecast-far).
- **Python runtime.** graphlib's topological sorter reports the cycle it finds (topological-order-iff-acyclic).
- **Not reached.** PMI's PMBOK pages returned 403. ISO 21502 is paywalled, and its public preview shows only the table of contents (7.6 Schedule management, 7.6.4 Controlling the schedule). ISO 31000 and LeSS were not reached. No claim rests on any of them.

## The expert's view

If we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

- **Do not commit before the uncertainty narrows.** Commit once decisions have narrowed the cone of uncertainty (commit-after-cone-narrows). Committing too early sabotages predictability, and it is a common mistake (early-commitments-sabotage-projects).
- **Forecast from history, as a range.** Evidence-based scheduling runs each person's estimate history through a Monte Carlo simulation to give a distribution of ship dates, not a single date (evidence-based-scheduling). The Kanban SLE reaches the same result independently (kanban-sle-forecast).
- **Do not turn the schedule into a calendar.** Fixing milestone dates by constraint makes the schedule a calendar, and management may not see that the key dates are already behind (constrained-dates-look-like-calendars).
- **Choose time or scope.** An estimate starts from a design and ends with a number. An appetite starts from a number and ends with a design (estimates-versus-appetites).
- **Schedules are neglected.** Most software schedules are halfhearted attempts (schedules-are-halfhearted). That is one practitioner's observation, not a study.
