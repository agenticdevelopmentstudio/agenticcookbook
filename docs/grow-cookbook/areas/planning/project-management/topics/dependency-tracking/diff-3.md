--- draft-2.md
+++ draft.md
@@ -30,11 +30,14 @@
   - https://projectone.com/?p=6475
   - https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/
   - https://scrumguides.org/scrum-guide.html
+  - https://kanbanguides.org/english/
   - https://kanbanguides.org/the-kanban-guide/2025.5/
   - https://framework.scaledagile.com/pi-planning/
+  - https://framework.scaledagile.com/pi-objectives/
   - https://framework.scaledagile.com/art-sync/
   - https://less.works/less/framework/coordination-and-integration
   - https://less.works/less/structure/feature-teams
+  - https://prince2.wiki/Manage_by_exception
   - https://prince2.wiki/practices/progress/
   - https://prince2.wiki/principles/manage-by-exception/
   - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies
@@ -44,7 +47,9 @@
   - https://linear.app/docs/initiative-and-project-updates
   - https://linear.app/docs/project-dependencies
   - https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/
+  - https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/
   - https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/
+  - https://support.atlassian.com/jira-software-cloud/docs/view-and-manage-dependencies-on-the-program-board/
   - https://learn.microsoft.com/en-us/azure/devops/boards/plans/track-dependencies
   - https://www.infoq.com/articles/blockers-defects-process-improvement/
   - https://dora.dev/capabilities/loosely-coupled-teams/
@@ -52,6 +57,7 @@
   - https://learn.microsoft.com/en-us/archive/blogs/ericgu/taking-on-dependencies
   - https://www.hanssamios.com/dokuwiki/troy_magennis_-_solving_the_hairy_problem_of_team_dependencies
   - https://arxiv.org/html/2504.21437v3
+  - https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/
 approved-by: "approve-artifact v2.0.0"
 approved-date: "2026-11-24"
 triggers: []
@@ -67,10 +73,10 @@
 
 ### Finding and recording dependencies
 
-- **identify-dependencies-during-planning**: A team SHOULD identify the dependencies its work needs while it plans that work, jointly with the people who plan and engineer it and across the teams involved, covering both the dependencies already known and those likely to arise (claims: safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning, ntt-identify-early)
-- **map-internal-and-external-dependencies**: A team SHOULD define every dependency its work waits on, both the internal ones between activities under its own control and the external ones beyond that control, such as another project's product, a support function, an outside entity or a programme decision (claims: apm-prince2-internal-external, govs002-define-dependencies, tkalich-support-functions-external-delay)
+- **identify-dependencies-during-planning**: A team SHOULD identify the dependencies its work needs while it plans that work, jointly with the people who plan and engineer it and across the teams involved, covering both the dependencies already known and those likely to arise, and both the inward ones it waits on and the outward ones other projects raise on it (claims: safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning, ntt-identify-early, apm-document-type-source-spec-timeline)
+- **map-internal-and-external-dependencies**: A team SHOULD define every dependency its work waits on, both the internal ones between activities under its own control and the external ones beyond that control, such as another project's product, a support function, an outside entity or a programme decision, and mark each one as internal or external (claims: apm-prince2-internal-external, govs002-define-dependencies, tkalich-support-functions-external-delay)
 - **test-assumed-dependency**: An assumption that another party will deliver SHOULD be tested and detailed until it is defined as a dependency, stated as who delivers what, by which date, for what the team must deliver, rather than assumed to arrive on time (claims: apm-test-assumption, apm-dependency-statement, projectone-never-assume-on-time)
-- **dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification and its current status (claims: apm-document-type-source-spec-timeline, apm-msp-three-dependency-types, ntt-review-regularly, ntt-risk-drives-rag-escalation)
+- **dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification, its timeline, which is the need-by date `dependency-has-need-by-date` requires, and its current status (claims: apm-document-type-source-spec-timeline, apm-msp-three-dependency-types, ntt-review-regularly, ntt-risk-drives-rag-escalation)
 - **keep-one-source-of-truth-for-a-dependency**: Each dependency's data SHOULD be kept in one place, linked to its work by one link type used consistently, so that a changed date is updated in one location (claims: github-single-source-of-truth, azure-consistent-link-types)
 
 ### Owners and need-by dates
@@ -83,9 +89,9 @@
 ### Keeping status current
 
 - **dependency-status-values**: A dependency's status SHOULD be set from the values the team's `dependency-status-vocabulary` lists (claims: github-issue-dependencies, github-project-status-updates, linear-health-values, jira-flag, ntt-risk-drives-rag-escalation)
-- **review-dependencies-at-regular-points**: A team SHOULD monitor each dependency's progress and status from when it is agreed until it is fulfilled, at the points its `dependency-review-cadence` sets, and control the changes made to it (claims: apm-monitor-throughout-life, projectone-regular-monitoring, ntt-review-regularly, azure-regular-review, kanban-guide-unblock-and-review)
+- **review-dependencies-at-regular-points**: A team SHOULD keep tracking each dependency's progress and status throughout its lifecycle in the project, from when it is agreed until it is fulfilled, controlling the changes made to it, and SHOULD review its dependencies at the regular points its `dependency-review-cadence` sets (claims: apm-monitor-throughout-life, projectone-regular-monitoring, ntt-review-regularly, azure-regular-review, kanban-guide-unblock-and-review)
 - **stale-status-is-a-signal**: A dependency whose status update is overdue MAY be marked as overdue where the team sees it, as a sign that its status may no longer be current (claim: linear-update-staleness)
-- **include-dependencies-in-status-reports**: A team's progress reports SHOULD cover the risks and issues its dependencies carry and the decisions they need (claims: govs002-report-risks-interdependencies, ntt-risk-drives-rag-escalation)
+- **include-dependencies-in-status-reports**: Dependencies SHOULD be included in the team's standard status reports, covering the risks and issues they carry and the decisions they need (claims: govs002-report-risks-interdependencies, ntt-risk-drives-rag-escalation)
 - **report-dependency-changes**: A change or delay to a dependency SHOULD be communicated to those delivering it and those it affects, with what the change means for their work (claims: ntt-communicate-with-impacted, projectone-communicate-impact-of-changes)
 - **close-dependency-when-delivery-accepted**: A dependency MAY be closed once it is fulfilled and its input has been received and accepted by the team that needed it (claim: projectone-close-on-acceptance)
 
@@ -101,12 +107,12 @@
 ### At-risk dependencies
 
 - **at-risk-dependency-logged-as-risk**: A dependency under uncertainty, or threatened such as by lateness, SHOULD be acknowledged as a source of risk with a management plan, such as mitigation or contingency, with the threats to it registered on the risk log, the risk register that [adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63) keeps, and its documented risk driving its status and escalation (claims: apm-risk-with-management-plan, ntt-risk-drives-rag-escalation, apm-review-against-milestones)
-- **at-risk-dependency-reviewed-against-milestones**: A threat to a dependency, such as it being late or off-spec, SHOULD be reviewed for its schedule implications on the project's milestones (claim: apm-review-against-milestones)
+- **at-risk-dependency-reviewed-against-milestones**: A threat to a dependency, such as it being late or off-spec, SHOULD be reviewed for its effect on the project's milestones, their schedule implications included, and on the deliverables that wait on it (claims: apm-review-against-milestones, apm-dependency-statement)
 
 ### Escalating and coordinating
 
 - **escalate-unresolved-blocked-dependency**: A blocked dependency the team cannot resolve SHOULD be escalated once it passes the team's `blocked-dependency-escalation-threshold`, through the delivery hierarchy or a named forum, such as SAFe's ART Sync, the level above as PRINCE2 raises an exception, or the Scrum Master as an impediment (claims: safe-art-sync-escalation, govs002-escalate-unresolved, scrum-guide-impediments, kanban-guide-unblock-and-review, prince2-exception-forecast, govs002-tolerances, prince2-tolerances-set-above, prince2-mbe-time-tolerance)
-- **escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is clearly forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-exception-forecast, azure-address-red-promptly, jira-plans-off-track, linear-project-dependency-violated)
+- **escalate-when-forecast-to-miss-need-by-date**: A dependency SHOULD be escalated as soon as it is forecast to miss its need-by date, such as when a plan or timeline marks it off track, in conflict or violated, rather than only once the date has passed (claims: prince2-exception-forecast, azure-address-red-promptly, jira-plans-off-track, linear-project-dependency-violated)
 - **coordinate-directly-with-the-other-team**: A team MAY coordinate a dependency directly with the team it depends on, by talking with that team or by sending a scout who monitors the interface, specifying, testing and watching its intermediate drops, and reports back (claims: less-just-talk-and-scouts, gunnerson-scout-the-component)
 - **define-how-teams-interact-on-a-dependency**: Two teams joined by a dependency SHOULD define how they work together over it, by naming their interaction mode, such as collaborating, one providing a service to the other, or one assisting the other (claim: team-topologies-define-interaction)
 - **plan-for-late-dependency-delivery**: A team SHOULD plan for what another group delivers to it arriving late, broken or lacking important functionality, taking no dependency on that delivery until it is in a form the team can evaluate for utility and quality (claims: gunnerson-plan-for-late, projectone-never-assume-on-time)
@@ -127,11 +133,11 @@
 
 This section is informative: it shows one way to keep the rules, not a required method.
 
-1. In planning, work through what the plan waits on with the people who plan and engineer the work and with the other teams involved. SAFe's PI Planning does this across a release train, and its planning board shows feature delivery dates against their dependencies.
+1. In planning, work through what the plan waits on with the people who plan and engineer the work and with the other teams involved, and capture the outward dependencies other projects raise on the team as well. SAFe's PI Planning does this across a release train, and its planning board shows feature delivery dates against their dependencies.
 2. Write each dependency as a statement, in the APM form: "We are dependent on X to deliver Y on date Z in order for us to deliver AA". Agree the date with X, including whether X has the resources to meet it, and have X sign off the commitments.
 3. Record the dependency in the one place the team already reads, such as its tracker's blocked-by and blocking links or a dependency log, with its type from the team's `dependency-type-vocabulary`, its source, specification, owner and need-by date.
 4. Set its status from the team's `dependency-status-vocabulary`, and monitor each dependency from agreement to fulfilment, reviewing it at the points the team's `dependency-review-cadence` names. A team that chooses to can also mark a missed status update as overdue.
-5. When one is blocked, flag it where the team sees it, link it to the work it holds up, note why, and, if the team chooses, count the days it stays blocked. Keep the note once the block clears.
+5. When one is blocked, flag it where the team sees it, link it to the work it holds up, note why, and count the days it stays blocked, such as with a tick mark at each daily stand-up. Keep the note once the block clears.
 6. When a block cannot be cleared locally, take it to the forum the method names once it reaches the team's `blocked-dependency-escalation-threshold`; the team may also go straight to the other team at any point. When a plan shows a dependency forecast to miss its need-by date, escalate it then, without waiting for the date.
 7. Until a delivery is in a form the team can evaluate, plan the work as if it may arrive late, broken or incomplete.
 8. Close the dependency once its delivery has been received and accepted.
@@ -139,7 +145,7 @@
 How the tools compare:
 
 - **GitHub** links issues as blocked by and blocking, and shows a Blocked icon on project boards and the Issues page. Its project status updates carry a status such as On track or At risk, with start and target dates.
-- **Linear** shows a blocking issue with an orange flag and a blocked issue with a red flag, and keeps the relation under Related once the blocker is resolved. Its project updates carry a health of On track, At risk or Off track, mark an overdue update with a dashed outline on the project's icon, and turn that icon grey when the project stays overdue for an extended period. Its project dependencies draw blocking relationships on the timeline, a violated one in red.
+- **Linear** shows a blocking issue with an orange flag and a blocked issue with a red flag in the issue sidebar, and keeps the relation under Related once the blocker is resolved. Its project updates carry a health of On track, At risk or Off track, mark an overdue update with a dashed outline on the project's icon, and turn that icon grey when the project stays overdue for an extended period. Its project dependencies draw blocking relationships on the timeline, a violated one in red.
 - **Jira** marks a blocked item with the Flagged field, whose one value is Impediment, colours its card yellow, and takes an optional comment giving the reason. Its plans draw a dependency arrow in red when the dependency is off track.
 - **Azure Boards** Delivery Plans link work across teams by predecessor and successor, and mark a successor scheduled before its predecessor with red conflict indicators.
 - Linear's and GitHub's health values (On track, At risk, and Linear's Off track) apply to projects, not to single dependencies.
@@ -163,7 +169,7 @@
 
 ## What a reviewer looks for
 
-Checks that the plan's dependencies were identified in planning with the people and teams who know of them, internal and external alike, and that each assumed delivery was tested until it was stated as a dependency. Checks that every dependency is documented in one place with its type, from the team's `dependency-type-vocabulary`, its source, specification and status, an agreed accountable owner, the supplier's agreement, and a need-by date agreed with its source. Checks that each status comes from the team's `dependency-status-vocabulary`, that each dependency is monitored from agreement to fulfilment at the team's `dependency-review-cadence`, that an overdue update shows where the team marks one, and that dependencies appear in progress reports and their changes reach the people affected. Above all, checks that every blocked or at-risk dependency is flagged where the team can see it and linked to the issues, milestones and deliverables it holds up, that a blocked dependency's record says why it is blocked, that resolved blockers are kept, that a dependency threatening the project is handled as a risk with a plan and reviewed against milestones, that a blocked dependency the team cannot clear has been escalated through a named forum or by exception once it reached the team's `blocked-dependency-escalation-threshold`, that a dependency forecast to miss its need-by date was escalated then, not after the date, and that the plan does not rely on a delivery the team cannot yet evaluate.
+Checks that the plan's dependencies were found in planning with the people and teams who know of them, including the outward ones other projects raised on the team, that each is marked internal or external, and that each assumed delivery was tested until it was stated as a dependency. Checks that every dependency is documented in one place with its type, from the team's `dependency-type-vocabulary`, its source, specification and status, an agreed accountable owner, the supplier's agreement, and a need-by date agreed with its source. Checks that statuses come from the team's preset list, its `dependency-status-vocabulary`, which can mark a dependency blocked, that each status is tracked for the dependency's whole life and reviewed at regular points, at the team's `dependency-review-cadence`, that dependencies appear in the normal status reports and their changes reach the people affected, and that no status is stale, left unreviewed past the team's cadence, with an overdue update shown where the team marks one. Above all, checks that every blocked or at-risk dependency is flagged where the team can see it and linked to the issues, milestones and deliverables it holds up, that a blocked dependency's record says why it is blocked, that resolved blockers are kept, that a dependency threatening the project is handled as a risk with a plan and reviewed for its effect on milestones and on the deliverables that wait on it, that a blocked dependency the team cannot clear has been escalated through a named forum or by exception once it reached the team's `blocked-dependency-escalation-threshold`, that a dependency forecast to miss its need-by date was escalated then, not after the date, and that the plan does not rely on a delivery the team cannot yet evaluate.
 
 ## A complete review must establish
 
@@ -175,19 +181,19 @@
 
 ## A build must establish
 
-- `identify-dependencies-during-planning`: the dependencies were identified in planning, jointly with the people who plan and engineer the work and across the teams involved, likely ones included.
-- `map-internal-and-external-dependencies`: every dependency the work waits on is defined, internal and external ones alike.
+- `identify-dependencies-during-planning`: the dependencies were identified in planning, jointly with the people who plan and engineer the work and across the teams involved, likely ones and the outward ones other projects raise on the team included.
+- `map-internal-and-external-dependencies`: every dependency the work waits on is defined and marked internal or external.
 - `test-assumed-dependency`: each assumed delivery was tested until it is stated as who delivers what, by which date, for what.
-- `dependency-has-type-and-status`: every dependency has a type, from the team's `dependency-type-vocabulary`, a source, a specification and a status.
+- `dependency-has-type-and-status`: every dependency has a type, from the team's `dependency-type-vocabulary`, a source, a specification, a timeline given as its need-by date, and a status.
 - `keep-one-source-of-truth-for-a-dependency`: each dependency's data is held in one place, linked by one link type.
 - `dependency-owner-agreed-on-both-sides`: each dependency has one agreed, accountable owner on the side that needs it.
 - `dependency-confirmed-by-other-side`: each dependency's supplier was consulted and agreed to it before the team relied on it.
 - `dependency-has-need-by-date`: each dependency carries a need-by date.
 - `need-by-date-agreed-with-source`: each need-by date was agreed with the dependency's source as achievable.
 - `dependency-status-values`: each status comes from the team's `dependency-status-vocabulary`.
-- `review-dependencies-at-regular-points`: each dependency's progress and status are monitored from agreement to fulfilment at the team's `dependency-review-cadence`, and changes to it are controlled.
+- `review-dependencies-at-regular-points`: the dependencies are reviewed at the team's `dependency-review-cadence`, each dependency's status is tracked for its whole life, from agreement to fulfilment, and changes to it are controlled.
 - `stale-status-is-a-signal`: where used, a dependency whose status update is overdue is visibly marked as overdue.
-- `include-dependencies-in-status-reports`: progress reports cover the dependencies' risks, issues and needed decisions.
+- `include-dependencies-in-status-reports`: the team's standard status reports include its dependencies, with their risks, issues and needed decisions.
 - `report-dependency-changes`: each change or delay to a dependency reached those delivering it and those it affects.
 - `close-dependency-when-delivery-accepted`: where used, the closed dependency's input had been received and accepted.
 - `flag-at-risk-or-blocked-dependencies`: each blocked or at-risk dependency is visibly flagged.
@@ -197,7 +203,7 @@
 - `keep-resolved-dependency-blockers`: the records of resolved dependency blockers are kept.
 - `analyse-resolved-blockers`: where used, resolved blockers are clustered by cause with their days blocked tallied.
 - `at-risk-dependency-logged-as-risk`: each dependency under uncertainty is a risk with a management plan, on the risk register.
-- `at-risk-dependency-reviewed-against-milestones`: each threat to a dependency was reviewed for its effect on milestones.
+- `at-risk-dependency-reviewed-against-milestones`: each dependency threatening the project was reviewed for its effect on milestones and on the deliverables that wait on it.
 - `escalate-unresolved-blocked-dependency`: each blocked dependency the team could not resolve was escalated once it passed the team's `blocked-dependency-escalation-threshold`.
 - `escalate-when-forecast-to-miss-need-by-date`: each dependency forecast to miss its need-by date was escalated when the forecast showed it, not after the date.
 - `coordinate-directly-with-the-other-team`: where used, the team coordinated directly with the team it depends on, or through a scout.
@@ -214,7 +220,7 @@
 
 The "must" wording in the research comes only from two consultancy articles, NTT DATA ("every dependency must have an owner") and Project One (an "achievable and agreed delivery date", regular monitoring), and from one practitioner SIG, APM / INCOSE UK, which disclaims an official APM position. No standard or method owner matches it as a mandate, and no primary source fixes the fields of a dependency record, so no rule is a MUST. GovS 002, APM and the trackers write "should" or describe their own features, and the practitioners' blocker techniques are offered as options, which is why counting days blocked and clustering resolved blockers are permissions. A blocked dependency's reason rests on the practitioners and on Jira's flag comment, so it is a recommendation; the count of days blocked is an option, which matches task breakdown's `blocker-records-dates` ([adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a)); and keeping resolved blockers is a recommendation, because Leopold and Magennis say it emphatically ("DON'T THROW THE BLOCKER POST-ITS AWAY!"), which matches task breakdown's `keep-resolved-blockers`. A second check found three claims only partly held by their quotes: Jira's flag, Linear's staleness markers and Team Topologies' interaction modes; rules citing them stay at SHOULD or below.
 
-The trackers all link a blocked item to what blocks it and mark trouble visibly, which is the basis of the flagging and linking rules, but none shares a status set, and the methods leave the review cadence open, so the status vocabulary and the review cadence are slots. APM's guidance gives PRINCE2's two types, MSP's three and an inward and outward scheme, and says different labels suit a different boundary, so the type vocabulary is a slot too. GovS 002 and PRINCE2 set escalation by tolerances that the levels above fix per project or stage, and PRINCE2's one-month example is an illustration, so the escalation threshold is a slot. The internal-or-external mark of `map-internal-and-external-dependencies` classifies a dependency by whether it is under the team's control; the type the team's `dependency-type-vocabulary` gives it may use that scheme or another. A record nobody updates goes stale, which is why the rules ask for regular review and a preset status list; marking an overdue update rests on one tool's optional feature, Linear's, so it is a permission. The Kanban Guide has items in the workflow actively managed, unblocking blocked work included. Escalating a dependency once it is forecast to miss its need-by date follows PRINCE2's exception, which arises when a deviation beyond tolerance is forecast, and the trackers that mark an off-track, conflicting or violated dependency in red before the date passes, which Azure Boards advises acting on promptly.
+The trackers all link a blocked item to what blocks it and mark trouble visibly, which is the basis of the flagging and linking rules, but none shares a status set, and the methods leave the review cadence open, so the status vocabulary and the review cadence are slots. APM's guidance gives PRINCE2's two types, MSP's three and an inward and outward scheme, and says different labels suit a different boundary; no source fixes a type vocabulary, so the type vocabulary is a slot too. GovS 002 and PRINCE2 set escalation by tolerances that the levels above fix per project or stage, and PRINCE2 gives only examples, its one-month tolerance an illustration, so the escalation threshold is a slot. The internal-or-external mark of `map-internal-and-external-dependencies` classifies a dependency by whether it is under the team's control; the type the team's `dependency-type-vocabulary` gives it may use that scheme or another. A record nobody updates goes stale, which is why the rules ask for regular review and a preset status list; marking an overdue update rests on one tool's optional feature, Linear's, so it is a permission. The Kanban Guide has items in the workflow actively managed, unblocking blocked work included. Escalating a dependency once it is forecast to miss its need-by date follows PRINCE2's exception, which arises when a deviation beyond tolerance is forecast, and the trackers that mark an off-track, conflicting or violated dependency in red before the date passes, which Azure Boards advises acting on promptly.
 
 The advice to plan for a late, broken or incomplete delivery rests on one Microsoft engineer's archived account from about 2008 and on Project One's warning never to assume on-time delivery. An interview study of 17 interviews at two fintech companies, a preliminary qualitative result, found dependencies on support functions and external entities to be the main sources of delay, which is why the mapping rule names support functions beside outside entities. The advice to minimise dependencies comes from GovS 002, LeSS and DORA; a practitioner teaching model attributed to Troy Magennis, reported second-hand and naming no study, holds that each added team dependency lowers (halves, in its words) the chance of on-time completion; the research uses it for that direction only. Keeping one source of truth rests on GitHub's and Azure Boards' best-practice pages, closing on acceptance on a single consultancy article stated as a permission, and naming the teams' interaction mode on Team Topologies alone.
 
@@ -229,19 +235,20 @@
 - Project One, *Dependencies and PMO*: https://projectone.com/?p=6475
 - UK Government, *Government Functional Standard GovS 002: Project delivery*: https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/
 - *The Scrum Guide*: https://scrumguides.org/scrum-guide.html
-- *The Kanban Guide*, its May 2025 edition: https://kanbanguides.org/the-kanban-guide/2025.5/
-- Scaled Agile, *PI Planning* and *ART Sync*: https://framework.scaledagile.com/pi-planning/, https://framework.scaledagile.com/art-sync/
+- *The Kanban Guide*: https://kanbanguides.org/english/, and its May 2025 edition: https://kanbanguides.org/the-kanban-guide/2025.5/
+- Scaled Agile, *PI Planning*, *PI Objectives* and *ART Sync*: https://framework.scaledagile.com/pi-planning/, https://framework.scaledagile.com/pi-objectives/, https://framework.scaledagile.com/art-sync/
 - LeSS, *Coordination and Integration* and *Feature Teams*: https://less.works/less/framework/coordination-and-integration, https://less.works/less/structure/feature-teams
-- PRINCE2 Wiki, *Progress* and *Manage by exception*: https://prince2.wiki/practices/progress/, https://prince2.wiki/principles/manage-by-exception/
+- PRINCE2 Wiki, *Manage by exception* and *Progress*: https://prince2.wiki/Manage_by_exception, https://prince2.wiki/principles/manage-by-exception/, https://prince2.wiki/practices/progress/
 - GitHub Docs, *Creating issue dependencies*, *Best practices for Projects* and *Sharing project updates*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies, https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects, https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/sharing-project-updates
 - Linear Docs, *Issue properties*, *Initiative and project updates* and *Project dependencies*: https://linear.app/docs/issue-property, https://linear.app/docs/initiative-and-project-updates, https://linear.app/docs/project-dependencies
-- Atlassian Support, *Flag a work item* and *What is the dependencies view in your plan?*: https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/, https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/
+- Atlassian Support, Jira *Flag a work item* and Jira Plans dependencies: https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/, https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/view-and-manage-dependencies-on-the-program-board/
 - Microsoft Learn, *Track dependencies in Delivery Plans* (Azure Boards): https://learn.microsoft.com/en-us/azure/devops/boards/plans/track-dependencies
 - Magennis and Leopold, *Using Blocker Clustering, Defect Clustering, and Prioritization for Process Improvement* (InfoQ): https://www.infoq.com/articles/blockers-defects-process-improvement/
 - DORA, *Loosely coupled teams*: https://dora.dev/capabilities/loosely-coupled-teams/
 - Team Topologies, *Key Concepts*: https://teamtopologies.com/key-concepts
 - Eric Gunnerson, *Taking on dependencies*: https://learn.microsoft.com/en-us/archive/blogs/ericgu/taking-on-dependencies
 - Hans Samios, notes on Troy Magennis, *Solving the Hairy Problem of Team Dependencies*: https://www.hanssamios.com/dokuwiki/troy_magennis_-_solving_the_hairy_problem_of_team_dependencies
+- IEEE Computer Society, *How to Properly Map Out Project Dependencies For Better Management*: https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/
 - Tkalich, Klotins and Moe, *Identifying Critical Dependencies in Large-Scale Continuous Software Engineering*: https://arxiv.org/html/2504.21437v3
 
 ## Change History
