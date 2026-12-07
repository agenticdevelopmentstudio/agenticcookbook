---
id: 3f978ba7-c8c1-4b53-8fda-12e5a6966b75
title: "Dependency Tracking"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Find delivery dependencies in planning, agree each one's owner and need-by date with its source, keep status current, flag blocks, escalate forecast misses."
platforms: []
tags:
  - dependency-tracking
  - project-management
  - blockers
  - escalation
  - need-by-date
depends-on: []
related:
  - a55182ef-3144-407c-b64a-6377f37f5c63
  - f264cc0b-45d3-4593-a437-7371610c5a8a
  - 023d4c91-d797-4e82-880c-a4ad7906a54a
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
references:
  - https://www.apm.org.uk/media/yppd2ddw/interdependencies-fusion-point-guidance.pdf
  - https://www.nttdata.com/en-gb/insights/blog/dependencies-disrupters-or-enablers
  - https://projectone.com/?p=6475
  - https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/
  - https://scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://kanbanguides.org/the-kanban-guide/2025.5/
  - https://framework.scaledagile.com/pi-planning/
  - https://framework.scaledagile.com/pi-objectives/
  - https://framework.scaledagile.com/art-sync/
  - https://less.works/less/framework/coordination-and-integration
  - https://less.works/less/structure/feature-teams
  - https://prince2.wiki/Manage_by_exception
  - https://prince2.wiki/practices/progress/
  - https://prince2.wiki/principles/manage-by-exception/
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/sharing-project-updates
  - https://linear.app/docs/issue-property
  - https://linear.app/docs/initiative-and-project-updates
  - https://linear.app/docs/project-dependencies
  - https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/
  - https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/
  - https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/
  - https://support.atlassian.com/jira-software-cloud/docs/view-and-manage-dependencies-on-the-program-board/
  - https://learn.microsoft.com/en-us/azure/devops/boards/plans/track-dependencies
  - https://www.infoq.com/articles/blockers-defects-process-improvement/
  - https://dora.dev/capabilities/loosely-coupled-teams/
  - https://teamtopologies.com/key-concepts
  - https://learn.microsoft.com/en-us/archive/blogs/ericgu/taking-on-dependencies
  - https://www.hanssamios.com/dokuwiki/troy_magennis_-_solving_the_hairy_problem_of_team_dependencies
  - https://arxiv.org/html/2504.21437v3
  - https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Dependency Tracking

Identify the delivery dependencies a team waits on, and the outward ones other projects raise on it, while it plans, test each assumed delivery until it is stated as a dependency, and document each one with its type, source, specification, status, an agreed owner and a need-by date agreed with its source, all in one place. Review them at regular points the team sets. Flag a blocked or at-risk one where everyone working on the affected work can see it, link it to the work it holds up, and plan for it arriving late. Escalate one the team cannot resolve through a named forum or by exception once it passes the team's threshold, or as soon as it is forecast to miss its need-by date. Where possible, organise teams so fewer dependencies exist and the dependency is not there to track.

This guideline covers how any delivery team identifies, records, reviews, flags and escalates its delivery dependencies: what it waits on from other teams, vendors, support functions, tasks and decisions, inside or outside its control, and the outward dependencies other projects raise on it. It does not cover software dependencies such as libraries and operating-system frameworks; milestone dependency chains, cycle detection and the critical path, which belong to milestone scheduling ([adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a)); the blocked tasks inside a team's own work, which belong to task breakdown ([adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a)); the general convention for linking project records, which belongs to project record linking ([adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660)); or running the risk register a threatened dependency is logged in, which belongs to risk tracking ([adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63)). Following it means keeping every MUST rule below, of which this version has none, and keeping each SHOULD rule or stating why a dependency record departs from it, with each slot below filled by the team's own setting.

## Rules

### Finding and recording dependencies

- **identify-dependencies-during-planning**: A team SHOULD identify its dependencies while it plans its work, jointly with the people who plan and engineer it and across the teams involved, covering both the dependencies already known and those likely to arise, and both the inward ones it waits on and the outward ones other projects raise on it (claims: safe-pi-planning-dependencies, apm-joint-identification, govs002-plan-collated-with-interdependencies, projectone-identify-in-planning, ntt-identify-early, apm-document-type-source-spec-timeline)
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
- **keep-resolved-dependency-blockers**: The record of a resolved dependency blocker SHOULD be kept, not thrown away (claims: leopold-keep-resolved-blockers, linear-blocked-by-flags)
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

## Slots

- `dependency-type-vocabulary`: the scheme a dependency's type is taken from, named by `dependency-has-type-and-status`; the team states it as one type scheme or a combination, such as PRINCE2's internal and external, MSP's internal, intra and external, inward and outward, or the team's own list, chosen for the boundary the team draws.
- `dependency-status-vocabulary`: the preset values a dependency's status is set from, named by `dependency-status-values`; the team states it as a list or flag set that can mark a dependency blocked or at risk, such as GitHub's Blocked marker, the On track, At risk and Off track health of GitHub Projects or Linear where each dependency is tracked as its own project, Jira's Impediment flag beside the item's own status, a red, amber and green status, or the team's own list.
- `dependency-review-cadence`: the points at which the team reviews its dependencies, named by `review-dependencies-at-regular-points`; the team states it as a set of events, such as sprint planning and reviews or the Daily Scrum, a fixed interval, such as weekly or every two weeks, continuous review, or a combination of these.
- `blocked-dependency-escalation-threshold`: the point past which a blocked dependency the team cannot resolve is escalated, named by `escalate-unresolved-blocked-dependency`; the team states it as a tolerance set by the level the team escalates to, such as a number of days blocked or a time beyond plan per project or stage, the next meeting of a named forum, such as an ART Sync, or a combination of these.

## Recording and tracking a dependency

This section is informative: it shows one way to keep the rules, not a required method.

1. In planning, work through what the plan waits on with the people who plan and engineer the work and with the other teams involved, and capture the outward dependencies other projects raise on the team as well. SAFe's PI Planning does this across a release train, and its planning board shows feature delivery dates against their dependencies.
2. Write each dependency as a statement, in the APM form: "We are dependent on X to deliver Y on date Z in order for us to deliver AA". Agree the date with X, including whether X has the resources to meet it, and have X sign off the commitments.
3. Record the dependency in the one place the team already reads, such as its tracker's blocked-by and blocking links or a dependency log, with its type from the team's `dependency-type-vocabulary`, its source, specification, owner and need-by date.
4. Set its status from the team's `dependency-status-vocabulary`, and monitor each dependency from agreement to fulfilment, reviewing it at the points the team's `dependency-review-cadence` names. A team that chooses to can also mark a missed status update as overdue.
5. When one is blocked, flag it where the team sees it, link it to the work it holds up, note why, and count the days it stays blocked, such as with a tick mark at each daily stand-up. Keep the note once the block clears.
6. When a block cannot be cleared locally, take it to the forum the method names once it passes the team's `blocked-dependency-escalation-threshold`; the team may also go straight to the other team at any point. When a plan shows a dependency forecast to miss its need-by date, escalate it then, without waiting for the date.
7. Until a delivery is in a form the team can evaluate, plan the work as if it may arrive late, broken or incomplete.
8. Close the dependency once its delivery has been received and accepted.

How the tools compare:

- **GitHub** links issues as blocked by and blocking, and shows a Blocked icon on project boards and the Issues page. Its project status updates carry a status such as On track or At risk, with start and target dates.
- **Linear** shows a blocking issue with an orange flag and a blocked issue with a red flag in the issue sidebar, and keeps the relation under Related once the blocker is resolved. Its project updates carry a health of On track, At risk or Off track, mark an overdue update with a dashed outline on the project's icon, and turn that icon grey when the project stays overdue for an extended period. Its project dependencies draw blocking relationships on the timeline, a violated one in red.
- **Jira** marks a blocked item with the Flagged field, whose one value is Impediment, colours its card yellow, and takes an optional comment giving the reason. Its plans draw a dependency arrow in red when the dependency is off track.
- **Azure Boards** Delivery Plans link work across teams by predecessor and successor, and mark a successor scheduled before its predecessor with red conflict indicators.
- Linear's and GitHub's health values (On track, At risk, and Linear's Off track) apply to projects, not to single dependencies.
- No two of these share a status set, which is why the status vocabulary is a slot.

## Examples

This section is informative; the entries below are illustrations, not a format the guideline requires.

A dependency statement:

> We are dependent on the identity team to deliver the token-refresh endpoint on 2026-12-15 in order for us to deliver offline sign-in.

The same dependency as a dependency-log entry:

| Description | Type | Source | Owner | Agreed by | Need-by | Status | Blocked because | Days blocked |
|---|---|---|---|---|---|---|---|---|
| Identity team delivers the token-refresh endpoint | External | Identity team | Priya (mobile) | Sam (identity) | 2026-12-15 | Blocked | Waiting on security review | 4 days |

The blocked item it holds up, in a tracker: the offline sign-in issue is "blocked by" the token-refresh issue, carries the board's Blocked icon, and is linked to the release milestone it threatens.

## What a reviewer looks for

Checks that the plan's dependencies were found in planning with the people and teams who know of them, including the outward ones other projects raised on the team, that each is marked internal or external, and that each assumed delivery was tested until it was stated as a dependency. Checks that every dependency is documented in one place with its type, from the team's `dependency-type-vocabulary`, its source, specification and status, an agreed accountable owner, the supplier's agreement, and a need-by date agreed with its source. Checks that statuses come from the team's preset list, its `dependency-status-vocabulary`, which can mark a dependency blocked or at risk, that each status is tracked for the dependency's whole life and reviewed at regular points, at the team's `dependency-review-cadence`, that dependencies appear in the normal status reports and their changes reach the people affected, and that no status is stale, left unreviewed past the team's cadence, with an overdue update shown where the team marks one. Above all, checks that every blocked or at-risk dependency is flagged where the team can see it and linked to the issues, milestones and deliverables it holds up, that a blocked dependency's record says why it is blocked, that resolved blockers are kept, that a dependency threatening the project is handled as a risk with a plan and reviewed for its effect on milestones and on the deliverables that wait on it, that a blocked dependency the team cannot clear has been escalated through a named forum or by exception once it passed the team's `blocked-dependency-escalation-threshold`, that a dependency forecast to miss its need-by date was escalated then, not after the date, and that the plan does not rely on a delivery the team cannot yet evaluate.

## A complete review must establish

- No rule is a MUST in this version, so no departure fails the review on its own.
- Each SHOULD rule is kept or its departure is stated: `identify-dependencies-during-planning`, `map-internal-and-external-dependencies`, `test-assumed-dependency`, `dependency-has-type-and-status`, `keep-one-source-of-truth-for-a-dependency`, `dependency-owner-agreed-on-both-sides`, `dependency-confirmed-by-other-side`, `dependency-has-need-by-date`, `need-by-date-agreed-with-source`, `dependency-status-values`, `review-dependencies-at-regular-points`, `include-dependencies-in-status-reports`, `report-dependency-changes`, `flag-at-risk-or-blocked-dependencies`, `blocked-dependency-linked-to-affected-work`, `record-blocker-reason`, `keep-resolved-dependency-blockers`, `at-risk-dependency-logged-as-risk`, `at-risk-dependency-reviewed-against-milestones`, `escalate-unresolved-blocked-dependency`, `escalate-when-forecast-to-miss-need-by-date`, `define-how-teams-interact-on-a-dependency`, `plan-for-late-dependency-delivery`, `minimise-dependencies-between-teams`.
- For `minimise-dependencies-between-teams`, the team structure, its work components and its architecture were considered for dependencies the team could remove; the check asks no more than the rule, so it does not require that any one dependency was removed.
- Each rule that names a slot was checked against the team's setting of it: `dependency-has-type-and-status` against `dependency-type-vocabulary`, `dependency-status-values` against `dependency-status-vocabulary`, `review-dependencies-at-regular-points` against `dependency-review-cadence`, and `escalate-unresolved-blocked-dependency` against `blocked-dependency-escalation-threshold`.
- Each MAY rule is noted where it was used: `stale-status-is-a-signal`, `close-dependency-when-delivery-accepted`, `count-days-dependency-blocked`, `analyse-resolved-blockers`, `coordinate-directly-with-the-other-team`, `rescope-to-remove-difficult-dependency`.

## A build must establish

- `identify-dependencies-during-planning`: the dependencies were identified in planning, jointly with the people who plan and engineer the work and across the teams involved, likely ones and the outward ones other projects raise on the team included.
- `map-internal-and-external-dependencies`: every dependency the work waits on is defined and marked internal or external.
- `test-assumed-dependency`: each assumed delivery was tested until it is stated as who delivers what, by which date, for what.
- `dependency-has-type-and-status`: every dependency has a type, from the team's `dependency-type-vocabulary`, a source, a specification, a timeline given as its need-by date, and a status.
- `keep-one-source-of-truth-for-a-dependency`: each dependency's data is held in one place, linked by one link type.
- `dependency-owner-agreed-on-both-sides`: each dependency has one agreed, accountable owner on the side that needs it.
- `dependency-confirmed-by-other-side`: each dependency's supplier was consulted and agreed to it before the team relied on it.
- `dependency-has-need-by-date`: each dependency carries a need-by date.
- `need-by-date-agreed-with-source`: each need-by date was agreed with the dependency's source as achievable.
- `dependency-status-values`: each status comes from the team's `dependency-status-vocabulary`.
- `review-dependencies-at-regular-points`: the dependencies are reviewed at the team's `dependency-review-cadence`, each dependency's status is tracked for its whole life, from agreement to fulfilment, and changes to it are controlled.
- `stale-status-is-a-signal`: where used, a dependency whose status update is overdue is visibly marked as overdue.
- `include-dependencies-in-status-reports`: the team's standard status reports include its dependencies, with their risks, issues and needed decisions.
- `report-dependency-changes`: each change or delay to a dependency reached those delivering it and those it affects.
- `close-dependency-when-delivery-accepted`: where used, the closed dependency's input had been received and accepted.
- `flag-at-risk-or-blocked-dependencies`: each blocked or at-risk dependency is visibly flagged.
- `blocked-dependency-linked-to-affected-work`: each blocked or at-risk dependency is linked to the work and milestones it holds up.
- `record-blocker-reason`: each blocked dependency's record says briefly why it is blocked.
- `count-days-dependency-blocked`: where used, each blocked dependency's record counts its days blocked.
- `keep-resolved-dependency-blockers`: the records of resolved dependency blockers are kept.
- `analyse-resolved-blockers`: where used, resolved blockers are clustered by cause with their days blocked tallied.
- `at-risk-dependency-logged-as-risk`: each dependency under uncertainty is a risk with a management plan, on the risk register.
- `at-risk-dependency-reviewed-against-milestones`: each dependency threatening the project was reviewed for its effect on milestones and on the deliverables that wait on it.
- `escalate-unresolved-blocked-dependency`: each blocked dependency the team could not resolve was escalated once it passed the team's `blocked-dependency-escalation-threshold`.
- `escalate-when-forecast-to-miss-need-by-date`: each dependency forecast to miss its need-by date was escalated when the forecast showed it, not after the date.
- `coordinate-directly-with-the-other-team`: where used, the team coordinated directly with the team it depends on, or through a scout.
- `define-how-teams-interact-on-a-dependency`: the two teams on each dependency have named how they interact over it.
- `plan-for-late-dependency-delivery`: the plan does not rely on a delivery before it can be evaluated, and allows for it arriving late, broken or incomplete.
- `minimise-dependencies-between-teams`: the teams, work components and architecture are organised to minimise the dependencies between teams.
- `rescope-to-remove-difficult-dependency`: where used, the re-scope removed the difficult dependency.

## Rationale

This section is informative.

The usual failures with dependencies are that a dependency is never identified, that nobody agrees who owns it, and that what is needed, and by when, cannot be pinned down early: practitioners name identifying the dependency, agreeing who owns it, and specifying exactly what it is and when it is needed as the usual difficulties. Dependencies found late are harder to manage, and those never identified or tracked become disrupters. The rules answer each in turn: identify dependencies in planning with the people who know of them, test assumptions until they are stated as dependencies, agree an accountable owner, have the supplier agree, and state a need-by date agreed with the source. The evidence is professional-body guidance from APM and INCOSE UK, the UK government's GovS 002 standard, and consultancy articles from NTT DATA and Project One, which match each other; GovS 002 speaks at portfolio level, so its planning and reporting clauses are applied to a team by analogy. APM's guidance also documents the dependency's source and specification, and has the two sides sign off an agreement of commitments and responsibility.

The "must" wording in the research comes only from two consultancy articles, NTT DATA ("every dependency must have an owner") and Project One (an "achievable and agreed delivery date", regular monitoring), and from one practitioner SIG, APM / INCOSE UK, which disclaims an official APM position. No standard or method owner matches it as a mandate, and no primary source fixes the fields of a dependency record, so no rule is a MUST. GovS 002, APM and the trackers write "should" or describe their own features, and the practitioners' blocker techniques are offered as options, which is why counting days blocked and clustering resolved blockers are permissions. A blocked dependency's reason rests on the practitioners and on Jira's flag comment, so it is a recommendation; the count of days blocked is an option, which matches task breakdown's `blocker-records-dates` ([adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a)); and keeping resolved blockers is a recommendation, because Leopold and Magennis say it emphatically ("DON'T THROW THE BLOCKER POST-ITS AWAY!"), which matches task breakdown's `keep-resolved-blockers`. A second check found three claims only partly held by their quotes: Jira's flag, Linear's staleness markers and Team Topologies' interaction modes; rules citing them stay at SHOULD or below.

The trackers all link a blocked item to what blocks it and mark trouble visibly, which is the basis of the flagging and linking rules, but none shares a status set, and the methods leave the review cadence open, so the status vocabulary and the review cadence are slots. APM's guidance gives PRINCE2's two types, MSP's three and an inward and outward scheme, and says different labels suit a different boundary; no source fixes a type vocabulary, so the type vocabulary is a slot too. GovS 002 and PRINCE2 set escalation by tolerances that the levels above fix per project or stage, and PRINCE2 gives only examples, its one-month tolerance an illustration, so the escalation threshold is a slot. The internal-or-external mark of `map-internal-and-external-dependencies` classifies a dependency by whether it is under the team's control; the type the team's `dependency-type-vocabulary` gives it may use that scheme or another. A record nobody updates goes stale, which is why the rules ask for regular review and a preset status list; marking an overdue update rests on one tool's optional feature, Linear's, so it is a permission. The Kanban Guide has items in the workflow actively managed, unblocking blocked work included. Escalating a dependency once it is forecast to miss its need-by date follows PRINCE2's exception, which arises when a deviation beyond tolerance is forecast, and the trackers that mark an off-track, conflicting or violated dependency in red before the date passes, which Azure Boards advises acting on promptly.

The advice to plan for a late, broken or incomplete delivery rests on one Microsoft engineer's archived account from about 2008 and on Project One's warning never to assume on-time delivery. An interview study of 17 interviews at two fintech companies, a preliminary qualitative result, found dependencies on support functions and external entities to be the main sources of delay, which is why the mapping rule names support functions beside outside entities. The advice to minimise dependencies comes from GovS 002, LeSS and DORA; a practitioner teaching model attributed to Troy Magennis, reported second-hand and naming no study, holds that each added team dependency lowers (halves, in its words) the chance of on-time completion; the research uses it for that direction only. Keeping one source of truth rests on GitHub's and Azure Boards' best-practice pages, closing on acceptance on a single consultancy article stated as a permission, and naming the teams' interaction mode on Team Topologies alone.

The PMBOK Guide, ISO 21502 and ISO 31000 could not be read, so no rule rests on them. The PRINCE2 manual could not be read either: PRINCE2 was reached only through secondary sources, APM's quotation of it and prince2.wiki, which the internal-and-external and escalation rules use. The Scrum Guide has no dependency record and does not mention dependencies; it treats a blocker, such as a blocked dependency, as an impediment.

## References

This section is informative; every reference below is informative, and none is normative.

- APM / INCOSE UK Systems Thinking SIG, *Fusion Point Guidance: Interdependency Management*: https://www.apm.org.uk/media/yppd2ddw/interdependencies-fusion-point-guidance.pdf
- NTT DATA UK, *Dependencies: Disrupters or Enablers?*: https://www.nttdata.com/en-gb/insights/blog/dependencies-disrupters-or-enablers
- Project One, *Dependencies and PMO*: https://projectone.com/?p=6475
- UK Government, *Government Functional Standard GovS 002: Project delivery*: https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/
- *The Scrum Guide*: https://scrumguides.org/scrum-guide.html
- *The Kanban Guide*: https://kanbanguides.org/english/, and its May 2025 edition: https://kanbanguides.org/the-kanban-guide/2025.5/
- Scaled Agile, *PI Planning*, *PI Objectives* and *ART Sync*: https://framework.scaledagile.com/pi-planning/, https://framework.scaledagile.com/pi-objectives/, https://framework.scaledagile.com/art-sync/
- LeSS, *Coordination and Integration* and *Feature Teams*: https://less.works/less/framework/coordination-and-integration, https://less.works/less/structure/feature-teams
- PRINCE2 Wiki, *Manage by exception* and *Progress*: https://prince2.wiki/Manage_by_exception, https://prince2.wiki/principles/manage-by-exception/, https://prince2.wiki/practices/progress/
- GitHub Docs, *Creating issue dependencies*, *Best practices for Projects* and *Sharing project updates*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies, https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects, https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/sharing-project-updates
- Linear Docs, *Issue properties*, *Initiative and project updates* and *Project dependencies*: https://linear.app/docs/issue-property, https://linear.app/docs/initiative-and-project-updates, https://linear.app/docs/project-dependencies
- Atlassian Support, Jira *Flag a work item* and Jira Plans dependencies: https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/, https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/view-and-manage-dependencies-on-the-program-board/
- Microsoft Learn, *Track dependencies in Delivery Plans* (Azure Boards): https://learn.microsoft.com/en-us/azure/devops/boards/plans/track-dependencies
- Magennis and Leopold, *Using Blocker Clustering, Defect Clustering, and Prioritization for Process Improvement* (InfoQ): https://www.infoq.com/articles/blockers-defects-process-improvement/
- DORA, *Loosely coupled teams*: https://dora.dev/capabilities/loosely-coupled-teams/
- Team Topologies, *Key Concepts*: https://teamtopologies.com/key-concepts
- Eric Gunnerson, *Taking on dependencies*: https://learn.microsoft.com/en-us/archive/blogs/ericgu/taking-on-dependencies
- Hans Samios, notes on Troy Magennis, *Solving the Hairy Problem of Team Dependencies*: https://www.hanssamios.com/dokuwiki/troy_magennis_-_solving_the_hairy_problem_of_team_dependencies
- IEEE Computer Society, *How to Properly Map Out Project Dependencies For Better Management*: https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/
- Tkalich, Klotins and Moe, *Identifying Critical Dependencies in Large-Scale Continuous Software Engineering*: https://arxiv.org/html/2504.21437v3

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | Renamed record-blocker-reason-and-duration to record-blocker-reason and escalate-blocked-dependency-before-milestone to escalate-unresolved-blocked-dependency, names that match their rules |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: dependency-tracking rules written from cited research, reviewed in 3 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
