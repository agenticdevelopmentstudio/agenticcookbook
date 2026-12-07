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
summary: "Find delivery dependencies in planning; give each an owner, need-by date, type and status; flag blocked ones and escalate early."
platforms: []
tags:
  - dependency-tracking
  - project-management
  - blockers
  - escalation
  - raid-log
depends-on: []
related:
  - a55182ef-3144-407c-b64a-6377f37f5c63
  - f264cc0b-45d3-4593-a437-7371610c5a8a
  - 023d4c91-d797-4e82-880c-a4ad7906a54a
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
references:
  - https://www.apm.org.uk/media/yppd2ddw/interdependencies-fusion-point-guidance.pdf
  - https://www.essex.ac.uk/staff/strategic-project-delivery/dependency-management
  - https://www.atlassian.com/agile/project-management/raid-log
  - https://www.atlassian.com/agile/project-management/project-management-dependencies
  - https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/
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
  - https://framework.scaledagile.com/pi-planning/
  - https://framework.scaledagile.com/pi-objectives/
  - https://framework.scaledagile.com/art-sync/
  - https://less.works/less/framework/coordination-and-integration.html
  - https://less.works/less/framework/coordination-and-integration
  - https://less.works/less/structure/feature-teams
  - https://scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://kanbanguides.org/the-kanban-guide/2025.5/
  - https://prince2.wiki/Manage_by_exception
  - https://prince2.wiki/principles/manage-by-exception/
  - https://prince2.wiki/practices/progress/
  - https://www.infoq.com/articles/blockers-defects-process-improvement
  - https://www.infoq.com/articles/blockers-defects-process-improvement/
  - https://teamtopologies.com/key-concepts
  - https://dora.dev/capabilities/loosely-coupled-teams/
  - https://www.hanssamios.com/dokuwiki/troy_magennis_-_solving_the_hairy_problem_of_team_dependencies
  - https://learn.microsoft.com/en-us/archive/blogs/ericgu/taking-on-dependencies
  - https://arxiv.org/html/2504.21437v3
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Dependency Tracking

Find the delivery dependencies a team waits on during planning, with the teams that know of them, test each assumed delivery until it is a stated dependency, and record each one with an agreed owner, a need-by date, a type and a status, the type and the status taken from the team's own short preset lists. Review them at regular points, flag a blocked or at-risk one where everyone can see it, link it to the work it holds up, plan for it arriving late, and escalate one the team cannot resolve through a named forum or by exception, or as soon as it is forecast to miss its need-by date; where possible, organise teams so the dependency is not there to track.

This guideline covers how any delivery team identifies, records, reviews, flags and escalates its delivery dependencies: what it waits on from other teams, vendors, approvals, tasks and decisions, inside or outside its control. It does not cover software dependencies such as libraries and operating-system frameworks, the ordering of milestones and the critical path, which belong to milestone scheduling ([adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a)), the blocked tasks inside a team's own work, which belong to task breakdown ([adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a)), or the general convention for linking project records, which belongs to project record linking ([adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660)). Following it means keeping every MUST rule below, of which this version has none, and keeping each SHOULD rule or stating why a dependency record departs from it, with each slot below filled by the team's own setting.

## Rules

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

## Slots

- `dependency-type-vocabulary`: the scheme a dependency's type is taken from, named by `dependency-has-type-and-status`; it takes one type scheme or a combination, such as internal, intra and external, inward and outward, mandatory and discretionary, finish-to-start and the other sequencing types, or the team's own list.
- `dependency-status-vocabulary`: the short preset list a dependency's status is taken from, named by `dependency-status-values`; it takes a list that holds a value marking a dependency as blocked, such as a RAID log's Monitoring, In review, In progress and Blocked, the trackers' health set On track, At risk and Off track plus Blocked, Jira's single Impediment flag beside the item's own status, or the team's own list.
- `dependency-review-cadence`: the regular points at which the team reviews its dependencies, named by `review-dependencies-at-regular-points`; it takes a set of events, such as status meetings, steering reviews, sprint planning and reviews, or the Daily Scrum, a fixed interval, continuous review, or a combination of these.
- `blocked-dependency-escalation-threshold`: the point at which a blocked dependency the team cannot resolve locally is escalated, named by `escalate-unresolved-blocked-dependency`; it takes a tolerance, such as a number of days blocked or a deviation from the plan's dates, set per project or stage by those the team escalates to, a named forum's next meeting, such as an ART Sync, or a combination of these.

## Recording and tracking a dependency

This section is informative: it shows one way to keep the rules, not a required method.

1. In planning, ask the other teams, stakeholders and partners what the work waits on; they know of hidden dependencies. SAFe's PI Planning does this for a whole release train, and its planning board shows feature delivery dates against their dependencies. Capture the dependencies other projects raise on the team as well.
2. Write each dependency as a statement, in the APM form: "We are dependent on X to deliver Y on date Z in order for us to deliver AA". Agree the date with X, including whether X has the resources to meet it. A delivery the team only assumes, such as a vendor's feature by a certain date, gets an owner who verifies it until it can be written in this form.
3. Record the dependency in one place the team already reads: a RAID log, which keeps risks, assumptions, issues and dependencies in one list, or the tracker's blocked-by and blocking links. APM's guidance also documents the dependency's source and specification, and has the two sides sign off an agreement of commitments and responsibility.
4. Give it an owner, and send it to the owner of the other project or team so it is confirmed there and appears in their dependency log too.
5. Give it a type from the team's `dependency-type-vocabulary`, and set its status from the team's preset list, its `dependency-status-vocabulary`. A tracker's single-select field holds such a list, and a date field holds the need-by date. GitHub recommends automating updates so the project stays current.
6. Review the dependencies at the meetings the team already holds: status meetings, steering reviews, sprint planning, the Daily Scrum. The sources name no cadence, so the team's `dependency-review-cadence` names it.
7. When one is blocked, flag it where the team will see it, note why, and count the days it stays blocked. When it cannot be cleared locally, take it to the forum the method names, or straight to the other team, once it reaches the team's `blocked-dependency-escalation-threshold`. Keep the note once the block is cleared.
8. When a plan shows a dependency forecast to miss its need-by date, escalate it then, without waiting for the date to pass. Until a delivery is in a form the team can evaluate, plan the work as if it may arrive late, broken or incomplete.

How the tools compare:

- **GitHub Issues** links issues as blocked by and blocking, and shows a Blocked icon on project boards and the Issues page.
- **Linear** shows blockers with an orange flag and blocked work with a red flag in the issue sidebar, and moves the relation to Related once the blocker is resolved. A project's health icon shows a missed update, and turns grey when the project stays overdue. Its project dependencies draw blocking relationships on the timeline, a violated one in red.
- **Jira** marks a blocked item with the Flagged field, whose one value is Impediment, visible to everyone in the space, with an optional comment. Jira Plans treats work-item links as Blocks dependencies, draws an off-track dependency in red on its dependencies view and program board, calculating off-track from the schedule, and can show only the off-track ones.
- **Azure Boards** Delivery Plans link dependent work with predecessor and successor links, mark a scheduling conflict red, and advise addressing red indicators promptly.
- **A RAID log** records an owner, a due date and a status for each entry by hand, but links nothing.
- No tracker gives a dependency its own owner, need-by date or status; these come from the item's or the project's fields. Linear's and GitHub's health values (On track, At risk, Off track) apply to projects, not to single dependencies.

## Examples

This section is informative; the entries below are illustrations, not a format the guideline requires.

A dependency statement:

> We are dependent on the identity team to deliver the token-refresh endpoint on 2026-12-15 in order for us to deliver offline sign-in.

The same dependency as a RAID-log entry:

| Category | Description | Internal or external | Owner | Confirmed by | Need-by | Status | Blocked because | Days blocked |
|---|---|---|---|---|---|---|---|---|
| Dependency | Identity team delivers the token-refresh endpoint | External | Priya (mobile) | Sam (identity), in the identity team's log | 2026-12-15 | Blocked | Waiting on security review | 4 days |

The blocked item it holds up, in a tracker: the offline sign-in issue is "blocked by" the token-refresh issue, carries the board's Blocked icon, and is linked to the release milestone it affects.

## What a reviewer looks for

Checks that the plan's dependencies were found in planning with the teams that hold them, including those other projects raised, that each is marked internal or external, and that each assumed delivery was tested until it was stated as a dependency. Checks that every dependency has a type and a status, taken from the team's `dependency-type-vocabulary` and `dependency-status-vocabulary`, an agreed owner, a confirmation from the other side, and a need-by date agreed with its source. Checks that statuses come from a short preset list that can mark a dependency blocked, that each status is tracked for the dependency's whole life and reviewed at regular points, at the team's `dependency-review-cadence`, that dependencies appear in the normal status reports and their changes reach the people affected, and that no status is stale. Above all, checks that every blocked or at-risk dependency is flagged where the team can see it and linked to the issues, milestones and deliverables it holds up, that a blocked dependency's record says why it is blocked, that resolved blockers are kept, that a dependency threatening the project is handled as a risk with a plan and reviewed against milestones, that a blocked dependency the team cannot clear has been escalated through a named forum or by exception once it reached the team's `blocked-dependency-escalation-threshold`, that a dependency forecast to miss its need-by date was escalated then, not after the date, and that the plan does not rely on a delivery the team cannot yet evaluate.

## A complete review must establish

- No rule is a MUST in this version: `dependency-has-type-and-status`, that every dependency has a type and a status, and `blocked-dependency-linked-to-affected-work`, that every blocked or at-risk dependency is linked to the issues, milestones and deliverables it holds up, are SHOULD rules, each kept or its departure stated.
- Each SHOULD rule is kept or its departure is stated: `identify-dependencies-during-planning`, `map-internal-and-external-dependencies`, `test-assumed-dependency`, `dependency-has-type-and-status`, `dependency-owner-agreed-on-both-sides`, `dependency-confirmed-by-other-side`, `dependency-has-need-by-date`, `need-by-date-agreed-with-source`, `dependency-status-values`, `track-dependency-availability-and-status`, `review-dependencies-at-regular-points`, `stale-status-is-a-signal`, `include-dependencies-in-status-reports`, `report-dependency-changes`, `flag-at-risk-or-blocked-dependencies`, `blocked-dependency-linked-to-affected-work`, `record-blocker-reason`, `keep-resolved-dependency-blockers`, `at-risk-dependency-logged-as-risk`, `at-risk-dependency-reviewed-against-milestones`, `escalate-unresolved-blocked-dependency`, `escalate-when-forecast-to-miss-need-by-date`, `plan-for-late-dependency-delivery`, `reduce-dependencies-before-tracking`.
- For `reduce-dependencies-before-tracking`, the team structure was considered for dependencies it could remove; the check asks no more than the rule, so it does not require that any one dependency was removed.
- Each rule that names a slot was checked against the team's setting of it: `dependency-has-type-and-status` against `dependency-type-vocabulary`, `dependency-status-values` against `dependency-status-vocabulary`, `review-dependencies-at-regular-points` against `dependency-review-cadence`, and `escalate-unresolved-blocked-dependency` against `blocked-dependency-escalation-threshold`.
- Each MAY rule is noted where it was used: `count-days-dependency-blocked`, `analyse-resolved-blockers`, `coordinate-directly-with-the-other-team`, `rescope-to-remove-difficult-dependency`.

## A build must establish

- `identify-dependencies-during-planning`: the dependencies were identified in planning with the other teams, stakeholders and partners, inbound ones included.
- `map-internal-and-external-dependencies`: each dependency is recorded and marked internal or external.
- `test-assumed-dependency`: each assumed delivery has an owner verifying it, until it is stated as a dependency with its source and need-by date.
- `dependency-has-type-and-status`: every dependency has a type, from the team's `dependency-type-vocabulary`, a source, a specification, a timeline and a status.
- `dependency-owner-agreed-on-both-sides`: each dependency has an agreed owner of its management actions.
- `dependency-confirmed-by-other-side`: each dependency was communicated to the other side's owner, who confirmed it and tracks it in its own log.
- `dependency-has-need-by-date`: each dependency carries a need-by date.
- `need-by-date-agreed-with-source`: each need-by date was agreed with the dependency's source.
- `dependency-status-values`: each status comes from the team's `dependency-status-vocabulary`, a short preset list that includes a blocked value.
- `track-dependency-availability-and-status`: each dependency's status is tracked for its whole life.
- `review-dependencies-at-regular-points`: the dependencies are reviewed at regular points, at the team's `dependency-review-cadence`.
- `stale-status-is-a-signal`: a dependency whose status update is overdue is treated as stale, and its status is reconciled before it is relied on again.
- `include-dependencies-in-status-reports`: dependencies appear in the standard status reports.
- `report-dependency-changes`: each change to a dependency reached the people it affects.
- `flag-at-risk-or-blocked-dependencies`: each blocked or at-risk dependency is visibly flagged.
- `blocked-dependency-linked-to-affected-work`: each blocked or at-risk dependency is linked to the issues, milestones and deliverables it holds up.
- `record-blocker-reason`: each blocked dependency's record says why it is blocked.
- `count-days-dependency-blocked`: where used, each blocked dependency's record counts its days blocked.
- `keep-resolved-dependency-blockers`: the records of resolved dependency blockers are kept.
- `analyse-resolved-blockers`: where used, resolved blockers are clustered by cause.
- `at-risk-dependency-logged-as-risk`: each dependency threatening the project is on the risk log as a risk with a management plan.
- `at-risk-dependency-reviewed-against-milestones`: each dependency threatening the project is reviewed for its effect on milestones.
- `escalate-unresolved-blocked-dependency`: each blocked dependency the team could not resolve was escalated through a named forum or by exception, once it reached the team's `blocked-dependency-escalation-threshold`.
- `escalate-when-forecast-to-miss-need-by-date`: each dependency forecast to miss its need-by date was escalated when the forecast showed it, not after the date.
- `coordinate-directly-with-the-other-team`: where used, the team coordinated directly with the team it depends on.
- `plan-for-late-dependency-delivery`: the plan does not rely on a delivery before it can be evaluated, and allows for it arriving late, broken or incomplete.
- `reduce-dependencies-before-tracking`: the teams and their technical architecture are organised to minimise the dependencies between teams.
- `rescope-to-remove-difficult-dependency`: where used, the re-scoping and the dependency it removed are recorded.

## Rationale

This section is informative.

The usual failures with dependencies are that a dependency is never identified, that nobody agrees who owns it, and that what is needed, and by when, cannot be pinned down early. The rules answer each in turn: find dependencies in planning with the people who know of them, agree an owner and have the other side confirm the dependency, and state a need-by date agreed with the source. A dependency is easily confused with an assumption, and one obvious to some people is invisible to others, which is why an assumed delivery is tested until it can be stated as a dependency. A blocked dependency's reason rests on the practitioners and on Jira's flag comment, so it is a recommendation; the count of days blocked is an option, so that it matches task breakdown's `blocker-records-dates`; and keeping resolved blockers is a recommendation, because Leopold and Magennis say it emphatically ("DON'T THROW THE BLOCKER POST-ITS AWAY!"), which matches task breakdown's `keep-resolved-blockers`. A record nobody updates goes stale, which is why the rules ask for regular review, a preset status list and a stale status treated as a warning. The trackers all link a blocked item to its blocker and flag it visibly, which is the basis of the flagging rule.

Most rules are recommendations because the sources are: APM, the University of Essex and Atlassian write "should", "needs" and "consider", and none makes any field mandatory for every dependency. The earlier text held two MUST rules, each kept with no exception: `dependency-has-type-and-status`: every dependency has a type and a status; `blocked-dependency-linked-to-affected-work`: every blocked or at-risk dependency is linked to the milestones or todos it affects. The two MUST rules were the prior text kept for the owner: the research supports a type and status on each dependency, and a link from a blocked dependency to the work it affects, only at SHOULD, and whether they stay must-hold checks was the owner's decision, which the routing has now settled at SHOULD, so both are written afresh from the research at SHOULD. A second check found several claims only partly supported by their quotes, among them the RAID-log fields, the internal-and-external classes, the Azure Boards and Jira Plans markers and the regular-review points, which is a further reason no rule here is a MUST; review "when a change is proposed" and an intermediate class between projects of one organisation are left out of the rules because their quotes do not hold them.

Several other questions the previous version left open for the owner are now settled by the research: which status vocabulary a dependency uses (the trackers' On track, At risk and Off track for projects, plus Blocked, or another set) is the team's own `dependency-status-vocabulary` setting; what a dependency's type means (internal or external, inward or outward, mandatory or discretionary, or what it is on) is the team's own `dependency-type-vocabulary` setting; when a blocked or at-risk dependency is escalated (at a review cadence, once its need-by date is forecast to be missed, or at a named forum) is answered by `escalate-when-forecast-to-miss-need-by-date` for a forecast miss and by the team's `blocked-dependency-escalation-threshold` for a blocked one; and whether a dependency at risk is also entered in the risk register or stays only in the dependency record is answered by `at-risk-dependency-logged-as-risk`, which registers it on the risk log ([adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63)). No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples. The internal-or-external mark of `map-internal-and-external-dependencies` classifies a dependency by whether it is under the team's control; the type the team's `dependency-type-vocabulary` gives it may use that scheme or another.

Escalating a dependency once it is forecast to miss its need-by date follows PRINCE2's exception, which arises when a deviation beyond tolerance is forecast, and the trackers that mark an off-track, conflicting or violated dependency in red before the date passes. The advice to plan for a late, broken or incomplete delivery rests on one Microsoft engineer's account from 2008, which notes that most teams assume the opposite; a second check found its quote does not hold the advice to scout the delivery through intermediate drops, so the rule leaves that out and stands at SHOULD only. An interview study of 17 interviews at two fintech companies, a preliminary qualitative result, found dependencies on support functions and external entities to be the main sources of delay, which is why the mapping rule names support functions beside vendors.

The advice to remove dependencies rather than manage them comes from LeSS, Team Topologies and DORA, which organise teams so they do not wait on each other; LeSS reads a felt need for a Scrum of Scrums as a sign of unnecessary dependency. APM limits re-scoping a project to remove a dependency to extreme circumstances. A practitioner teaching model, reported second-hand and naming no study, holds that each added team dependency lowers the chance of on-time completion; the research uses it for that direction only.

The PMBOK Guide, ISO 21502 and ISO 31000 could not be read, so no rule rests on them. PRINCE2 was reached only through secondary sources, APM's quotation of it and prince2.wiki, which the internal-and-external and escalation rules use. The Scrum Guide has no dependency record; it treats a blocker as an impediment. The Kanban Guide requires items in the workflow to be actively managed, unblocking blocked work included.

## References

This section is informative; every reference below is informative, and none is normative.

- APM / INCOSE UK Systems Thinking SIG, *Interdependencies: fusion point guidance*: https://www.apm.org.uk/media/yppd2ddw/interdependencies-fusion-point-guidance.pdf
- University of Essex, *Dependency management*: https://www.essex.ac.uk/staff/strategic-project-delivery/dependency-management
- Atlassian, *RAID log* and *Project management dependencies*: https://www.atlassian.com/agile/project-management/raid-log, https://www.atlassian.com/agile/project-management/project-management-dependencies
- IEEE Computer Society, *How to Properly Map Out Project Dependencies For Better Management*: https://www.computer.org/publications/tech-news/trends/mapping-project-dependencies/
- GitHub Docs, *Creating issue dependencies*, *Best practices for Projects* and *Sharing project updates*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies, https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects, https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/sharing-project-updates
- Linear Docs, *Issue properties*, *Initiative and project updates* and *Project dependencies*: https://linear.app/docs/issue-property, https://linear.app/docs/initiative-and-project-updates, https://linear.app/docs/project-dependencies
- Atlassian Support, Jira *Flag a work item* and Jira Plans dependencies: https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/, https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/what-is-the-dependencies-report-in-advanced-roadmaps/, https://support.atlassian.com/jira-software-cloud/docs/view-and-manage-dependencies-on-the-program-board/
- Microsoft Learn, *Track dependencies in Delivery Plans* (Azure Boards): https://learn.microsoft.com/en-us/azure/devops/boards/plans/track-dependencies
- Scaled Agile, *PI Planning*, *PI Objectives* and *ART Sync*: https://framework.scaledagile.com/pi-planning/, https://framework.scaledagile.com/pi-objectives/, https://framework.scaledagile.com/art-sync/
- LeSS, *Coordination and integration* and *Feature teams*: https://less.works/less/framework/coordination-and-integration.html, https://less.works/less/structure/feature-teams
- *The Scrum Guide*: https://scrumguides.org/scrum-guide.html
- *The Kanban Guide*: https://kanbanguides.org/english/, and its May 2025 edition: https://kanbanguides.org/the-kanban-guide/2025.5/
- PRINCE2 Wiki, *Manage by exception* and *Progress*: https://prince2.wiki/Manage_by_exception, https://prince2.wiki/principles/manage-by-exception/, https://prince2.wiki/practices/progress/
- Leopold and Magennis, *Blockers and defects* (InfoQ): https://www.infoq.com/articles/blockers-defects-process-improvement
- Team Topologies, *Key concepts*: https://teamtopologies.com/key-concepts
- DORA, *Loosely coupled teams*: https://dora.dev/capabilities/loosely-coupled-teams/
- Notes on Troy Magennis, *Solving the hairy problem of team dependencies*: https://www.hanssamios.com/dokuwiki/troy_magennis_-_solving_the_hairy_problem_of_team_dependencies
- Eric Gunnerson, *Taking on dependencies*: https://learn.microsoft.com/en-us/archive/blogs/ericgu/taking-on-dependencies
- Tkalich, Klotins and Moe, *Identifying Critical Dependencies in Large-Scale Continuous Software Engineering*: https://arxiv.org/html/2504.21437v3

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | Renamed record-blocker-reason-and-duration to record-blocker-reason and escalate-blocked-dependency-before-milestone to escalate-unresolved-blocked-dependency, names that match their rules |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: dependency-tracking rules written from cited research, reviewed in 3 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
