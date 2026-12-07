---
id: f77eeffe-2699-4028-9195-4bfc23c75e91
title: "Issue Tracking"
type: guideline
version: 1.0.3
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Track issues to close: triage each in the team's time, severity apart from priority, one owner per defect, escalate by severity, record and verify the fix."
platforms: []
tags:
  - issue-tracking
  - triage
  - severity
  - escalation
  - project-management
depends-on: []
related:
  - 2041fbd9-d210-485e-9a3a-b2d8295ed924
  - 86671e07-24b3-476c-88be-91ed8f83eb30
  - a55182ef-3144-407c-b64a-6377f37f5c63
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
  - f264cc0b-45d3-4593-a437-7371610c5a8a
references:
  - https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html
  - https://firefox-source-docs.mozilla.org/bug-mgmt/guides/severity.html
  - https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html
  - https://firefox-source-docs.mozilla.org/bug-mgmt/guides/bug-types.html
  - https://wiki.mozilla.org/BMO/UserGuide/BugFields
  - https://bugzilla.readthedocs.io/en/latest/using/understanding.html
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses
  - https://linear.app/docs/triage
  - https://linear.app/docs/issue-property
  - https://support.atlassian.com/jira/kb/best-practices-on-using-the-resolution-field-in-jira-cloud/
  - https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/
  - https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/
  - https://confluence.atlassian.com/servicedeskcloud/managing-problems-with-your-it-service-desk-817562149.html
  - https://www.atlassian.com/itsm/problem-management
  - https://developers.google.com/issue-tracker/concepts/issues
  - https://developers.google.com/issue-tracker/references/glossary-of-fields
  - https://www.kubernetes.dev/docs/guide/issue-triage/
  - https://handbook.gitlab.com/handbook/product-development/how-we-work/issue-triage/
  - https://gcc.gnu.org/bugs/management.html
  - https://www.prince2.wiki/management-products/issue-register/
  - https://www.prince2.wiki/practices/issues/
  - https://www.prince2.wiki/principles/manage-by-exception/
  - https://scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://opensource.guide/best-practices/
  - https://www.joelonsoftware.com/2000/11/08/painless-bug-tracking/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Issue Tracking

Keep every project issue in one tracker and triage each new one promptly: a named triager gives a defect one owner and assesses its severity by impact, apart from its priority. Track its status to a closed state, escalate critical issues and issues left unresolved too long by a documented path, and close each issue with a recorded resolution reason, a link to the fixing change and a confirmed fix.

This guideline covers project issues and defects from report to close, for any delivery team and any tracker. A team conforms to it when its tracker, its triage and its closes meet the rules below. Production incidents are covered by [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924), security vulnerability triage by [adc.guideline.reviewing.security.vulnerability-prioritization](cookbook:86671e07-24b3-476c-88be-91ed8f83eb30), risks that have not happened by [adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63), and the general convention for linking project records by [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660). When a task tracked as an issue is assigned is left to [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a), which leaves a task in the backlog unassigned until work on it starts; the one-owner rule here covers defects.

## Rules

### Recording issues

- **one-tracker-everyone-uses**: Every project beyond a weekend project SHOULD keep its issues in one tracker or issue register that everyone on the team uses, with filing kept light enough that people do not go around it. (claims: bug-database-everyone-uses, avoid-extra-fields, prince2-issue-register)
- **issue-covers-more-than-defects**: The tracker MAY hold as an issue anything that could affect the project or that the team needs to discuss, not only a defect: a feature, a task or an idea, or a problem, a concern, an opportunity, a request for change or something off-specification, raised by anyone at any time. (claims: prince2-issue-broad, issue-tracks-more-than-bugs)
- **issue-records-minimum-fields**: An issue record SHOULD carry at least a unique identifier, a description, its current status and the decisions and actions taken on it; a defect's record SHOULD also name its owner, and its description SHOULD give the steps to reproduce it, what was expected and what was seen instead. (claims: prince2-issue-register, spolsky-three-things, issue-has-one-owner, tracker-status-workflows)
- **defect-has-severity-every-issue-has-status**: Every issue SHOULD carry a status from the tracker's defined set, and every defect SHOULD carry a severity; a task or an enhancement MAY carry none. (claims: triage-sets-severity-on-every-defect, task-may-have-no-severity, tracker-status-workflows)
- **keep-priority-scale-small**: A tracker's fields and priority levels SHOULD be kept few, as Linear's five fixed priority values are, because extra fields and finer levels make issues harder to file and to rank for little return. (claims: avoid-extra-fields, linear-priority-five-levels)
- **link-issues-to-related-records**: An issue SHOULD be linked to the records that raised it or relate to it, such as the issues and pull requests that mention it, or the incidents a problem record gathers. (claim: references-between-records)

### Triage

- **identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: reviewed and categorized by its kind, its owning area and its priority so that it can be actioned, by its own area or another, and, when it is a defect, given a severity by its impact. (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect)
- **triage-has-a-named-owner**: Someone SHOULD be explicitly responsible for triaging new issues, a named person or a rotation, so that every new issue is seen and prioritized. (claim: triage-has-named-owner)
- **triage-new-issues-promptly**: A new issue SHOULD be triaged, or be under active investigation, within the team's `triage-time-limit` of being filed, and until then be visibly marked as awaiting triage, by a label or by an unset field that triagers look for. (claims: triage-within-time-bound, untriaged-is-visible)
- **every-defect-has-one-owner**: Each defect SHOULD be assigned to exactly one person at all times until it is closed. (claim: issue-has-one-owner)

### Severity

- **severity-kept-apart-from-priority**: An issue's severity (its impact) and its priority (the order in which it is fixed) SHOULD be kept in separate fields, because one field for both conflates impact with scheduling. (claims: severity-separate-from-priority, severity-describes-impact, jira-priority-conflates-severity)
- **define-issue-severity-levels**: A project SHOULD define its severity scale, the team's `issue-severity-scale`, as a small set of levels, each described by user impact, data loss and whether a workaround exists, and SHOULD define it apart from the severity of production incidents. (claims: severity-levels-defined, prince2-severity-scale, issue-severity-apart-from-incident-severity)
- **severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by the triagers and engineers who assess the issue, not by the person who filed it. (claim: severity-set-by-assessor)
- **severity-change-needs-rationale**: A project MAY require each change to an issue's severity to carry a comment giving the reason for it. (claim: severity-change-needs-rationale)
- **assign-higher-severity-when-unsure**: An issue that falls between two severity levels SHOULD be given the higher one. (claim: higher-severity-when-unsure)
- **severity-informs-priority**: An issue's severity SHOULD be an input to its priority, and a project MAY tie the priorities it allows to each severity. (claim: severity-informs-priority)
- **mark-regressions-explicitly**: A regression SHOULD be marked as one, in its own field or in its summary, apart from its severity. (claim: regressions-marked-explicitly)

### Tracking and escalation

- **track-resolution-status**: An issue's status SHOULD move through a defined workflow from open to a closed state, and the issue SHOULD be actively managed on the way: reviewed regularly, kept from ageing unnecessarily and its blockers removed. (claims: tracker-status-workflows, scrum-impediments-removed, kanban-active-management, review-issues-regularly)
- **flag-stale-issues**: An issue that goes without activity for the team's `stale-issue-age` MAY be flagged as stale, and closed if nothing changes. (claims: stale-issues-flagged, stale-auto-close)
- **escalate-critical-issues**: An issue at the most severe level SHOULD get the immediate attention of everyone who can reasonably help, and be raised beyond its assignee, to release management or the area's product and engineering managers, as Mozilla notifies Release Management of its S1 and S2 bugs. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, transparent-with-significant-issues)
- **critical-issue-owned-or-escalated**: An issue at the most severe level SHOULD be assigned to one owner within the team's `critical-issue-assignment-time`, or else be escalated. (claims: escalate-critical-full-attention, linear-sla-by-priority)
- **escalation-path-documented**: A project SHOULD agree on its escalation process and write it down as part of planning how it will manage issues. (claims: escalation-procedure-documented, prince2-severity-to-role)
- **escalation-level-set-by-severity**: An issue SHOULD be escalated to the level of authority its severity names, and SHOULD be escalated to the level above only when it exceeds the tolerance agreed for the level below. (claims: prince2-severity-to-role, critical-notifies-beyond-assignee, prince2-manage-by-exception)
- **escalate-unresolved-after-time-limit**: A severe issue still open past the team's `severe-issue-review-point` SHOULD be reviewed by management or have its staying open justified. (claims: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception)

### Resolving issues

- **resolved-issue-references-resolution**: When an issue is resolved, how it was resolved, with the decision taken and its rationale, SHOULD be recorded on the issue itself, so that no closed issue reads as unresolved. (claims: jira-resolution-field-unresolved, prince2-issue-register, prince2-decision-rationale-recorded)
- **record-resolution-reason**: A closed issue SHOULD record why it closed as one reason from a fixed set, such as fixed, won't fix, duplicate, cannot reproduce, by design or, for an ITIL problem with a documented root cause and workaround, known error. (claims: resolution-reason-from-fixed-set, itil-known-error)
- **link-fix-change-to-issue**: The change that fixes an issue SHOULD be linked to the issue, as a GitHub pull request or commit with a closing keyword, or a Jira commit, branch or pull request carrying the issue key, does. (claim: link-fix-to-issue)
- **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter or a named verifier, before the issue is closed. (claims: verify-resolution, only-opener-closes)
- **tell-reporter-the-resolution**: Once an issue is resolved, the person who raised it MAY be told how it was resolved. (claims: tell-reporter-the-outcome, only-opener-closes)

### Closing without a fix

- **close-duplicates-linking-canonical**: A duplicate issue SHOULD be closed with a link to the original issue and its reporter told. (claims: close-duplicates-link-canonical, tracker-duplicate-closes-to-original)
- **close-unplanned-work-definitively**: Work the team will not do SHOULD be closed as not planned, won't fix or canceled, with an explanation, rather than left open. (claims: close-as-not-planned, close-unwanted-honestly)
- **close-unanswered-info-requests**: An issue whose reporter was asked for missing information, such as steps to reproduce, and did not answer within the team's `info-request-wait` MAY be closed as incomplete. (claims: close-unanswered-info-requests, spolsky-three-things)
- **keep-closed-issues-as-history**: Closed issues SHOULD remain in the tracker, searchable, as a historical record for lessons learned. (claims: closed-issues-kept-searchable, lessons-from-resolved-issues)

## Slots

- `triage-time-limit`: how long a new issue may wait, from the day it was filed, before it is triaged or under active investigation; it takes a duration, such as a number of days or weeks.
- `issue-severity-scale`: the ordered severity levels the team grades issues on, each with its description of impact, such as user impact, data loss and whether a workaround exists; it takes a named, ordered set of levels, such as S1 to S4, 1 to 5 or minor to critical, with each level's description.
- `stale-issue-age`: how long an issue may go without activity before it is flagged as stale; it takes a duration, such as a number of days or months.
- `critical-issue-assignment-time`: how long an issue at the most severe level may go without an owner before it is escalated; it takes a duration, such as a number of hours or business days.
- `info-request-wait`: how long a reporter who was asked for missing information may go without answering before the issue may be closed as incomplete; it takes a duration, such as a number of days or months.
- `severe-issue-review-point`: the point past which a severe issue still open is reviewed by management or its staying open justified; it takes a point in the release cycle, such as its end, or a duration from filing, such as a time limit set by the issue's priority or severity.

## Triaging a new issue

1. Take the issue from the untriaged queue (a `needs-triage` label, an issue with no priority yet, or a triage inbox such as Linear's).
2. Decide what kind of issue it is and which area owns it. A production incident goes to the incident process, and a security vulnerability to vulnerability triage.
3. If it repeats an existing issue, close it as a duplicate with a link to the original and tell its reporter.
4. If it is a defect, assess its severity from its impact on the team's `issue-severity-scale`, giving it the higher level when it falls between two, and mark it if it is a regression. Set its priority in its own field.
5. If it is a defect, assign it to one owner; a task waiting in the backlog is assigned when work on it starts, as [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a) has it. A critical issue gets an owner within the team's `critical-issue-assignment-time`, or is escalated by the documented path to the level its severity names.
6. If the team will not do the work, close it as not planned and explain why.
7. If a defect report lacks what triage needs, such as steps to reproduce, ask its reporter, and close it as incomplete if no answer comes within the team's `info-request-wait`.

Do all of this within the team's `triage-time-limit` of the issue being filed.

## Closing an issue

1. Confirm the fix, by the reporter or a named verifier.
2. Link the fixing change to the issue: a closing keyword in the pull request or commit, or the issue key in the commit message.
3. Set the resolution reason from the tracker's fixed set, and record how the issue was resolved.
4. Close the issue and leave it in the tracker. Tell its reporter how it was resolved, where the project does so.

## Examples

This part is informative. A severity scale, here Mozilla's, which levels by impact, breadth, data loss and workaround (the scale a project adopts is its own, its `issue-severity-scale`):

| Level | Meaning |
|-------|---------|
| S1 (Catastrophic) | Blocks development or testing, may affect more than 25% of users, causes data loss, and has no workaround |
| S2 (Serious) | Major functionality severely impaired, or high impact with no satisfactory workaround |
| S3 (Normal) | Blocks non-critical functionality, or a workaround exists |
| S4 (Small/Trivial) | Minor or cosmetic, with low or no impact on users |

A defect's record, with severity and priority in separate fields:

```text
ID:          PROJ-412
Title:       Export drops the last row of every report
Kind:        defect
Severity:    S2 (no satisfactory workaround)
Priority:    set by triage
Status:      In Progress
Owner:       one named person
Next step:   fix in review; target date 2026-12-05
Description: Steps to reproduce, what was expected, what was seen instead
```

A pull request description that links the fix and closes the issue on merge, on GitHub:

```text
Fixes #412
```

## What a reviewer looks for

- Issues kept outside the team's one tracker, or a tracker so heavy to file in that people go around it.
- An issue record missing its identifier, description, status or the decisions and actions taken, a defect's record naming no owner, or a defect report without steps to reproduce, the expected result and the actual one.
- A defect with no severity, or an issue with no status.
- An issue that names none of the records that raised it.
- One field standing for both severity and priority, a severity scale with undefined levels, an issue between two levels given the lower one, or a regression not marked as one.
- Severity set by the reporter, or changed with no reason given where the project requires one.
- New issues that no named person or rotation triages, untriaged issues that look the same as triaged ones, or issues left untriaged past the team's `triage-time-limit`.
- A defect with no owner or more than one, or a critical issue left without an owner past the team's `critical-issue-assignment-time` and not escalated.
- No written escalation process, an escalation sent to a level its severity does not name, or a severe issue open past the team's `severe-issue-review-point` and neither reviewed nor justified.
- A closed issue with no resolution reason, no record of how it was resolved, no link to the fixing change, or no confirmation of the fix.
- A duplicate closed without a link to the original, not-planned work left open, or closed issues deleted.

## A complete review must establish

- The project keeps its issues in one tracker everyone uses, and every issue reviewed carries the minimum fields, a status and, for a defect, a severity.
- Severity and priority are separate fields, severity follows the team's `issue-severity-scale` and was set by an assessor rather than the reporter, an issue between two levels got the higher one, and every regression is marked as one.
- Every new issue reviewed was triaged within the team's `triage-time-limit` by a named triager or rotation, was marked as awaiting triage until then, and every defect among them has exactly one owner.
- Every critical issue reviewed got immediate attention, was raised beyond its assignee, and was owned within the team's `critical-issue-assignment-time` or escalated.
- The escalation process is written down, every escalation went to the level of authority its severity names, and every severe issue open past the team's `severe-issue-review-point` was reviewed or its staying open justified.
- Every closed issue reviewed records a resolution reason from the fixed set and how it was resolved, links its fixing change where there is one, and had its fix confirmed before it closed.
- Every duplicate reviewed links its original, not-planned work is closed with an explanation, and closed issues remain in the tracker.

## A build must establish

- `one-tracker-everyone-uses`: the project's issues are kept in one tracker that everyone uses, and filing in it is light.
- `issue-covers-more-than-defects`: where the tracker holds issues other than defects, they are matters that could affect the project, raised by any stakeholder.
- `issue-records-minimum-fields`: every issue record carries its identifier, description, status and the decisions and actions taken, and every defect's record names its owner and gives steps to reproduce, expected and actual results.
- `defect-has-severity-every-issue-has-status`: every issue carries a status, and every defect a severity.
- `keep-priority-scale-small`: the tracker has few fields and few priority levels.
- `link-issues-to-related-records`: every issue links the records that raised it or relate to it.
- `identify-assess-severity-and-triage`: every new issue is categorized by kind, owning area and priority, and every new defect is given a severity by its impact.
- `triage-has-a-named-owner`: a named person or rotation is responsible for triaging new issues.
- `triage-new-issues-promptly`: new issues are triaged within the team's `triage-time-limit` and marked as awaiting triage until then.
- `every-defect-has-one-owner`: every defect stays owned by exactly one person at all times until it closes.
- `severity-kept-apart-from-priority`: severity and priority are separate fields.
- `define-issue-severity-levels`: the team's `issue-severity-scale` is defined, small, described by impact, and apart from incident severity.
- `severity-set-by-assessor-not-reporter`: severity is set by whoever assesses the issue, not its reporter.
- `severity-change-needs-rationale`: where the project requires it, every severity change carries a comment giving the reason.
- `assign-higher-severity-when-unsure`: every issue between two severity levels has the higher one.
- `severity-informs-priority`: every issue's priority takes its severity into account.
- `mark-regressions-explicitly`: every regression is marked as one, apart from its severity.
- `track-resolution-status`: every issue's status moves through a defined workflow to a closed state, and its blockers are worked on.
- `flag-stale-issues`: where the project flags stale issues, an issue with no activity for the team's `stale-issue-age` is flagged.
- `escalate-critical-issues`: every critical issue gets immediate attention and is raised beyond its assignee.
- `critical-issue-owned-or-escalated`: every critical issue is owned within the team's `critical-issue-assignment-time` or escalated.
- `escalation-path-documented`: the escalation process is written down.
- `escalation-level-set-by-severity`: every escalation goes to the level of authority the issue's severity names.
- `escalate-unresolved-after-time-limit`: every severe issue open past the team's `severe-issue-review-point` is reviewed by management or its staying open justified.
- `resolved-issue-references-resolution`: every resolved issue records how it was resolved.
- `record-resolution-reason`: every closed issue records a resolution reason from a fixed set.
- `link-fix-change-to-issue`: every fixing change is linked to its issue.
- `verify-resolution-before-close`: every fix is confirmed by the reporter or a named verifier before its issue closes.
- `tell-reporter-the-resolution`: where the project tells the person who raised an issue, each resolution is communicated to them.
- `close-duplicates-linking-canonical`: every duplicate is closed with a link to the original issue and its reporter told.
- `close-unplanned-work-definitively`: work the team will not do is closed as not planned, with an explanation.
- `close-unanswered-info-requests`: where the project closes issues as incomplete, it does so only after the team's `info-request-wait` has passed with no answer.
- `keep-closed-issues-as-history`: closed issues remain in the tracker.

## Rationale

This part is informative. Triage is the regular step that reviews new issues and categorizes them by kind, owning area and priority or severity so that they can be actioned; Kubernetes and GitLab describe it the same way, and Mozilla and Linear give it an explicit owner, often a rotation. Mozilla counts a defect as triaged only once it has a severity, so that no critical issue is missed, and lets tasks and enhancements carry a severity of N/A. Every tracker the research covered builds a status workflow into every issue, and the Scrum and Kanban guides make removing blockers part of the method. Spolsky states the one-owner rule for bugs, and Google Issue Tracker carries a single assignee per issue; when a task is assigned is the subject of [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a).

Severity records impact and is an input to priority. Bugzilla and Google Issue Tracker carry severity and priority as separate fields, while Jira's default scheme has only a priority field whose levels are described by impact, so one field carries both. Mozilla's four levels and GitLab's four share the same criteria (user impact, data loss and whether a workaround exists), and PRINCE2 leaves the scale to each project, which is why the rules ask for a defined scale but leave the scale to the team. Mozilla says severity should not be set by people filing bugs. Mozilla and GCC mark a regression in its own field or its summary, apart from its severity, and GitLab gives the higher severity to an issue between two levels.

Mozilla and Kubernetes give the most severe issues the immediate attention of everyone who can help, and Mozilla and GitLab raise them beyond the assignee: Mozilla notifies Release Management and the component's triage owner of S1 and S2 bugs, and GitLab asks whether to escalate to a product or engineering manager. PRINCE2 has a project write down its issue management approach when it starts, route each issue by its severity to a named level of authority, and escalate to the level above only when an issue exceeds the tolerance agreed for the level below. Mozilla reviews S1 and S2 bugs still open at the end of the release cycle, GitLab asks for a justification when an issue stays open past its target, and Linear ties time limits to priority. The time limits differ by source (Mozilla's two business days for an S1 owner, Linear's example 24 hour SLA for Urgent), so the rules leave them to the project.

Jira, GitHub and Google Issue Tracker record why an issue closed from a fixed set of reasons, and in Jira an issue with no resolution reads as Unresolved. GitHub and Jira link the fixing change to the issue. Google's Verifier and Bugzilla's QA Contact confirm a fix, and Spolsky sends a resolved bug back to the person who opened it to confirm. Kubernetes, GitLab, GCC, GitHub and Linear close a duplicate against its original, and Mozilla, Kubernetes and GCC close an issue whose reporter never supplies the information asked for, after waits that differ (none stated, 20 days, three months), so the rules leave the wait to the team, as they leave the point past which a severe issue is reviewed. The link from an issue to the records that raised it follows the general linking convention of [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660).

The evidence is practice consensus, not measurement: no source gives an effect size for any triage practice. The escalation process rests on PRINCE2 alone, read through prince2.wiki, a secondary summary, and the higher severity for an issue between two levels on GitLab alone. ITIL's known error is known here through Atlassian.

## References

This part is informative. Every reference below is informative.

- Mozilla, [Triage for Bugzilla](https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html), [Defect Severity](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/severity.html), [Priority Definitions](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html), [Bug Types](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/bug-types.html) and [BMO/UserGuide/BugFields](https://wiki.mozilla.org/BMO/UserGuide/BugFields)
- Bugzilla project, [Understanding a Bug](https://bugzilla.readthedocs.io/en/latest/using/understanding.html)
- GitHub, [Closing an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue), [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue), [Marking issues or pull requests as a duplicate](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate), [About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues) and [About issue statuses](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses)
- Linear, [Triage](https://linear.app/docs/triage) and [Issue properties](https://linear.app/docs/issue-property)
- Atlassian, [Best practices on using the resolution field in Jira Cloud](https://support.atlassian.com/jira/kb/best-practices-on-using-the-resolution-field-in-jira-cloud/), [What are work item statuses, priorities, and resolutions?](https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/) and [Reference work items in your development spaces](https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/)
- Atlassian, [Managing problems with your IT service desk](https://confluence.atlassian.com/servicedeskcloud/managing-problems-with-your-it-service-desk-817562149.html) and [Problem management](https://www.atlassian.com/itsm/problem-management)
- Google, [Issues](https://developers.google.com/issue-tracker/concepts/issues) and [Glossary of Fields](https://developers.google.com/issue-tracker/references/glossary-of-fields)
- Kubernetes, [Issue Triage Guidelines](https://www.kubernetes.dev/docs/guide/issue-triage/)
- GitLab, [Issue Triage](https://handbook.gitlab.com/handbook/product-development/how-we-work/issue-triage/)
- GNU Project, [GCC Bugzilla management](https://gcc.gnu.org/bugs/management.html)
- prince2.wiki, [Issue Register](https://www.prince2.wiki/management-products/issue-register/), [Issues](https://www.prince2.wiki/practices/issues/) and [Manage by Exception](https://www.prince2.wiki/principles/manage-by-exception/) (a secondary summary of PRINCE2)
- Ken Schwaber and Jeff Sutherland, [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- Kanban Guides, [The Kanban Guide](https://kanbanguides.org/english/)
- Open Source Guides, [Best Practices for Maintainers](https://opensource.guide/best-practices/)
- Joel Spolsky, [Painless Bug Tracking](https://www.joelonsoftware.com/2000/11/08/painless-bug-tracking/)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.3 | 2026-11-24 | Mike Fullerton | Sibling guidelines risk-tracking and project-record-linking cross-referenced by UUID link |
| 1.0.2 | 2026-11-24 | Mike Fullerton | The intro defines specialist finding, the term link-issues-to-findings uses |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: issue-tracking rules written from cited research, reviewed in 2 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
