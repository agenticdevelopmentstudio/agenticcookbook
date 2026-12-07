
### Finding and recording dependencies

- **identify-dependencies-during-planning**: A team SHOULD identify the dependencies its work needs while it plans that work, jointly with the people who plan and engineer it and across the teams involved, covering both the dependencies already known and those likely to arise, and both the inward ones it waits on and the outward ones other projects raise on it (claims: safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning, ntt-identify-early, apm-document-type-source-spec-timeline)
- **map-internal-and-external-dependencies**: A team SHOULD define every dependency its work waits on, both the internal ones between activities under its own control and the external ones beyond that control, such as another project's product, a support function, an outside entity or a programme decision, and mark each one as internal or external (claims: apm-prince2-internal-external, govs002-define-dependencies, tkalich-support-functions-external-delay)
- **test-assumed-dependency**: An assumption that another party will deliver SHOULD be tested and detailed until it is defined as a dependency, stated as who delivers what, by which date, for what the team must deliver, rather than assumed to arrive on time (claims: apm-test-assumption, apm-dependency-statement, projectone-never-assume-on-time)
- **dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification, its timeline, which is the need-by date `dependency-has-need-by-date` requires, and its current status (claims: apm-document-type-source-spec-timeline, apm-msp-three-dependency-types, ntt-review-regularly, ntt-risk-drives-rag-escalation)
- **keep-one-source-of-truth-for-a-dependency**: Each dependency's data SHOULD be kept in one place, linked to its work by one link type used consistently, so that a changed date is updated in one location (claims: github-single-source-of-truth, azure-consistent-link-types)

### Owners and need-by dates

- **dependency-owner-agreed-on-both-sides**: Each dependency SHOULD have one clear, accountable owner, with its ownership agreed, on the side that needs its input, who manages it and works with the supplier to get it delivered (claims: ntt-owner-and-date, projectone-consumer-owns, apm-common-difficulties)
- **dependency-confirmed-by-other-side**: The team or person who will produce a dependency's input SHOULD be consulted and agree to the dependency, signing off its commitments, responsibility and accountability, before the team relies on it (claims: projectone-supplier-agrees, apm-signoff-agreement)
- **dependency-has-need-by-date**: Each dependency SHOULD carry a need-by date, the date by which the team needs its input to keep to plan (claims: apm-dependency-statement, ntt-owner-and-date, projectone-required-by-date)
- **need-by-date-agreed-with-source**: A dependency's need-by date SHOULD be agreed with the dependency's source, which confirms that the date is achievable, resources included, before the dependency counts as agreed (claims: apm-agree-timelines-with-source, projectone-date-agreed-supplier-consumer)

### Keeping status current

- **dependency-status-values**: A dependency's status SHOULD be set from the values the team's `dependency-status-vocabulary` lists (claims: github-issue-dependencies, github-project-status-updates, linear-health-values, jira-flag, ntt-risk-drives-rag-escalation)
- **review-dependencies-at-regular-points**: A team SHOULD keep tracking each dependency's progress and status throughout its lifecycle in the project, from when it is agreed until it is fulfilled, controlling the changes made to it, and SHOULD review its dependencies at the regular points its `dependency-review-cadence` sets (claims: apm-monitor-throughout-life, projectone-regular-monitoring, ntt-review-regularly, azure-regular-review, kanban-guide-unblock-and-review)
- **stale-status-is-a-signal**: A dependency whose status update is overdue MAY be marked as overdue where the team sees it, as a sign that its status may no longer be current (claim: linear-update-staleness)
- **include-dependencies-in-status-reports**: Dependencies SHOULD be included in the team's standard status reports, covering the risks and issues they carry and the decisions they need (claims: govs002-report-risks-interdependencies, ntt-risk-drives-rag-escalation)
- **report-dependency-changes**: A change or delay to a dependency SHOULD be communicated to those delivering it and those it affects, with what the change means for their work (claims: ntt-communicate-with-impacted, projectone-communicate-impact-of-changes)
- **close-dependency-when-delivery-accepted**: A dependency MAY be closed once it is fulfilled and its input has been received and accepted by the team that needed it (claim: projectone-close-on-acceptance)

### Blocked dependencies

- **flag-at-risk-or-blocked-dependencies**: A blocked or at-risk dependency, such as one a plan marks off track, SHOULD be flagged where everyone working on the affected work can see it, such as by a blocked-by link with a Blocked icon or flag on the board, a Jira Impediment flag, a red off-track, conflict or violated marker on the plan, or a red note on the blocked item (claims: github-issue-dependencies, linear-blocked-by-flags, jira-flag, jira-plans-off-track, azure-dependency-conflicts-flagged, linear-project-dependency-violated, leopold-red-blocker-reason)
- **blocked-dependency-linked-to-affected-work**: A blocked or at-risk dependency SHOULD be linked to the work it holds up, by a blocked-by or blocking link or a predecessor and successor link, including the milestones whose schedule it threatens (claims: github-projects-define-blockers, github-issue-dependencies, linear-blocked-by-flags, azure-dependency-conflicts-flagged, apm-review-against-milestones)
- **record-blocker-reason**: A blocked dependency's record SHOULD give a brief reason for the block, with enough text to recall its cause (claims: leopold-red-blocker-reason, jira-flag)
- **count-days-dependency-blocked**: A blocked dependency's record MAY count the days it stays blocked, such as by adding a tick mark at each daily stand-up (claim: leopold-count-days-blocked)
- **keep-resolved-dependency-blockers**: The record of a resolved dependency blocker SHOULD be kept rather than thrown away (claims: leopold-keep-resolved-blockers, linear-blocked-by-flags)
- **analyse-resolved-blockers**: A team MAY cluster its resolved dependency blockers by internal and external cause, then by what they have in common, tallying the days blocked in each cluster (claim: leopold-cluster-blockers)

### At-risk dependencies

- **at-risk-dependency-logged-as-risk**: A dependency under uncertainty, or threatened such as by lateness, SHOULD be acknowledged as a source of risk with a management plan, such as mitigation or contingency, with the threats to it registered on the risk log, the risk register that [adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63) keeps, and its documented risk driving its status and escalation (claims: apm-risk-with-management-plan, ntt-risk-drives-rag-escalation, apm-review-against-milestones)
- **at-risk-dependency-reviewed-against-milestones**: A threat to a dependency, such as it being late or off-spec, SHOULD be reviewed for its effect on the project's milestones, their schedule implications included, and on the deliverables that wait on it (claims: apm-review-against-milestones, apm-dependency-statement)

### Escalating and coordinating

- **escalate-unresolved-blocked-dependency**: A blocked dependency the team cannot resolve SHOULD be escalated once it passes the team's `blocked-dependency-escalation-threshold`, through the delivery hierarchy or a named forum, such as SAFe's ART Sync, the level above as PRINCE2 raises an exception, or the Scrum Master as an impediment (claims: safe-art-sync-escalation, govs002-escalate-unresolved, scrum-guide-impediments, kanban-guide-unblock-and-review, prince2-exception-forecast, govs002-tolerances, prince2-tolerances-set-above, prince2-mbe-time-tolerance)
- **escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-exception-forecast, azure-address-red-promptly, jira-plans-off-track, linear-project-dependency-violated)
- **coordinate-directly-with-the-other-team**: A team MAY coordinate a dependency directly with the team it depends on, by talking with that team or by sending a scout who monitors the interface, specifying, testing and watching its intermediate drops, and reports back (claims: less-just-talk-and-scouts, gunnerson-scout-the-component)
- **define-how-teams-interact-on-a-dependency**: Two teams joined by a dependency SHOULD define how they work together over it, by naming their interaction mode, such as collaborating, one providing a service to the other, or one assisting the other (claim: team-topologies-define-interaction)
- **plan-for-late-dependency-delivery**: A team SHOULD plan for what another group delivers to it arriving late, broken or lacking important functionality, taking no dependency on that delivery until it is in a form the team can evaluate for utility and quality (claims: gunnerson-plan-for-late, projectone-never-assume-on-time)

### Reducing dependencies

- **minimise-dependencies-between-teams**: Teams, their work components and their architecture SHOULD be organised to minimise the dependencies between them, so that each team can complete its work without fine-grained coordination outside the team (claims: govs002-minimise-dependencies, dora-loosely-coupled, less-feature-teams-minimise, magennis-each-dependency-halves)
- **rescope-to-remove-difficult-dependency**: In extreme circumstances, a project MAY be re-scoped to remove a difficult dependency, for example by bringing its delivery within the project's control (claim: apm-rescope-extreme)

