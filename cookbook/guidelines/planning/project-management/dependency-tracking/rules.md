
### Finding and recording dependencies

- **identify-dependencies-during-planning**: A team SHOULD identify its dependencies during planning, together with the other teams, stakeholders and partners who know of hidden ones, and including the inbound dependencies other projects raise (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)
- **map-internal-and-external-dependencies**: A team SHOULD map each dependency it waits on, such as another team completing a component, an approval, a support function, a vendor or a decision from above, and mark whether it is internal, under the team's control, or external, beyond it (claims: internal-and-external-dependency-classes, dependency-examples-team-approval-vendor, support-functions-and-external-entities-main-delay)
- **test-assumed-dependency**: A delivery the team assumes another party will make SHOULD be given an owner who verifies the assumption and tests it until it is defined as a dependency, stated as what a named source delivers by the date the team needs it, rather than left assumed and taken as known to everyone (claims: test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows)
- **dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification, its timeline and its status (claims: document-dependency-type-source-timeline, raid-entry-owner-due-date-status, internal-and-external-dependency-classes, dependency-type-taxonomies-vary)

### Owners and need-by dates

- **dependency-owner-agreed-on-both-sides**: Each dependency SHOULD have agreed ownership of its management actions, with an owner who tracks its progress (claims: dependency-has-agreed-owner, raid-entry-owner-due-date-status, apm-common-difficulties)
- **dependency-confirmed-by-other-side**: Each dependency SHOULD be communicated to the owner of the other project or team, so that the other side confirms it and tracks it in its own dependency log (claim: other-side-confirms-dependency)
- **dependency-has-need-by-date**: Each dependency SHOULD carry the date by which it is needed (claims: dependency-statement-with-need-by-date, raid-entry-owner-due-date-status, apm-common-difficulties)
- **need-by-date-agreed-with-source**: A dependency's need-by date SHOULD be agreed with the dependency's source, to confirm that the date is achievable, resources included (claim: agree-need-by-date-with-source)

### Keeping status current

- **dependency-status-values**: A dependency's status SHOULD be taken from the team's `dependency-status-vocabulary`, a short preset list of values, one of which marks the dependency as blocked (claims: tracker-health-on-track-at-risk-off-track, raid-entry-owner-due-date-status, jira-flag-impediment, linear-blocked-by-flags, github-issue-dependencies-blocked-icon, status-vocabularies-vary)
- **track-dependency-availability-and-status**: A team SHOULD keep tracking each dependency's status throughout the project lifecycle (claims: manage-dependencies-throughout-lifecycle, raid-entry-owner-due-date-status, tracker-health-on-track-at-risk-off-track)
- **review-dependencies-at-regular-points**: A team SHOULD review its dependencies at the regular points its `dependency-review-cadence` sets (claims: review-dependencies-regularly, kanban-guide-unblock-and-review, linear-update-reminders-and-staleness)
- **stale-status-is-a-signal**: A dependency whose status update is overdue SHOULD be treated as a sign that its record is stale, and its status reconciled before the record is relied on again (claim: linear-update-reminders-and-staleness)
- **include-dependencies-in-status-reports**: Dependencies SHOULD be included in the team's standard status reports (claim: communicate-dependency-changes)
- **report-dependency-changes**: A change to a dependency SHOULD be pushed to the people it affects (claim: communicate-dependency-changes)

### Blocked dependencies

- **flag-at-risk-or-blocked-dependencies**: A blocked or at-risk dependency, such as one a plan marks off track, SHOULD be flagged where everyone working on the affected work can see it, such as by a blocked-by link with a Blocked icon or flag on the board, a Jira Impediment flag, a red off-track or conflict marker on a plan, or a red mark on the blocked item (claims: github-issue-dependencies-blocked-icon, linear-blocked-by-flags, jira-flag-impediment, jira-plans-off-track-dependencies, azure-delivery-plans-dependency-conflicts, leopold-red-blocker-sticker-days-blocked)
- **blocked-dependency-linked-to-affected-work**: A blocked or at-risk dependency SHOULD be linked to the work it holds up, such as the issues, milestones and deliverables waiting on it, by a blocked-by or blocking link or a predecessor and successor link (claims: github-projects-define-blockers, github-issue-dependencies-blocked-icon, linear-blocked-by-flags, azure-delivery-plans-dependency-conflicts, threats-reviewed-against-milestones)
- **record-blocker-reason**: A blocked dependency's record SHOULD give a brief reason why it is blocked (claims: leopold-red-blocker-sticker-days-blocked, jira-flag-impediment)
- **count-days-dependency-blocked**: A blocked dependency's record MAY count the days it has stayed blocked (claim: leopold-red-blocker-sticker-days-blocked)
- **keep-resolved-dependency-blockers**: The records of a dependency's resolved blockers SHOULD be kept, not thrown away (claim: leopold-red-blocker-sticker-days-blocked)
- **analyse-resolved-blockers**: A team MAY cluster its resolved dependency blockers by internal and external causes, then by what they have in common, tallying their blocked days, to find which kinds of blocker recur and cost most (claim: cluster-blockers-internal-external)

### At-risk dependencies

- **at-risk-dependency-logged-as-risk**: A dependency assessed as a risk to the project, or threatened such as by lateness, SHOULD be registered on the risk log and acknowledged as a source of risk with a management plan, such as mitigation or contingency (claims: at-risk-dependency-entered-as-risk, threats-reviewed-against-milestones)
- **at-risk-dependency-reviewed-against-milestones**: A dependency assessed as a risk to the project, or threatened such as by lateness, SHOULD be reviewed for its effect on the project's milestones and on the deliverables that wait on it (claim: threats-reviewed-against-milestones)

### Escalating and coordinating

- **escalate-unresolved-blocked-dependency**: A blocked dependency the team cannot resolve locally SHOULD be escalated once it reaches the team's `blocked-dependency-escalation-threshold`, through a named forum or by exception, such as SAFe's ART Sync, the next management level as PRINCE2 escalates an exception, or the Scrum Master for an impediment (claims: safe-art-sync-escalation-point, prince2-manage-by-exception, scrum-guide-impediments, kanban-guide-unblock-and-review, prince2-tolerances-set-per-project)
- **escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-manage-by-exception, azure-delivery-plans-dependency-conflicts, jira-plans-off-track-dependencies, linear-project-dependency-violated)
- **coordinate-directly-with-the-other-team**: A team MAY coordinate a dependency directly with the team it depends on, by talking to that team or by sending a scout to monitor the interface and report back (claim: less-just-talk-and-scouts)
- **plan-for-late-dependency-delivery**: A team SHOULD plan for what another group delivers to it arriving late, broken or lacking important functionality, taking no dependency on that delivery until it is in a form the team can evaluate for utility and quality (claim: gunnerson-plan-for-late-dependency)

### Reducing dependencies

- **reduce-dependencies-before-tracking**: Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams before the dependencies that remain are tracked, so that each can complete its work without waiting on another (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)
- **rescope-to-remove-difficult-dependency**: In extreme circumstances, a project MAY be re-scoped to remove a difficult dependency, for example by bringing its delivery within the project's control (claim: rescope-to-remove-dependencies)

