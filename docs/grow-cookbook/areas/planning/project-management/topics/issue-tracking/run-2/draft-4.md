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
summary: "Track issues to close: triage each in the team's time, severity apart from priority, one owner, escalate by severity, record and verify the resolution."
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
references:
  - https://www.atlassian.com/agile/software-development/bug-triage
  - https://raw.githubusercontent.com/kubernetes/community/master/contributors/guide/issue-triage.md
  - https://www.chromium.org/for-testers/bug-reporting-guidelines/triage-best-practices/
  - https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html
  - https://firefox-source-docs.mozilla.org/bug-mgmt/guides/severity.html
  - https://wiki.mozilla.org/BMO/UserGuide/BugFields
  - https://groups.google.com/g/mozilla.tools.bmo/c/uAZpsT_vd64
  - https://www.atlassian.com/blog/development/realigning-priority-categorization-public-bug-repository
  - https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/
  - https://confluence.atlassian.com/servicedeskcloud/configuring-statuses-resolutions-and-priorities-1097176115.html
  - https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/
  - https://www.atlassian.com/itsm/problem-management/process
  - https://linear.app/docs/triage
  - https://linear.app/docs/triage-manage-unplanned-work
  - https://linear.app/docs/issue-property
  - https://developers.google.com/issue-tracker/concepts/issues
  - https://developers.google.com/issue-tracker/references/glossary-of-fields
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues
  - https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects
  - https://docs.github.com/en/rest/issues/issues
  - https://stacks.cdc.gov/view/cdc/78626/cdc_78626_DS1.pdf
  - https://www.peoplecert.org/news-and-announcements/prince2-7-issues
  - https://scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://www.joelonsoftware.com/2000/11/08/painless-bug-tracking/
  - https://api.openalex.org/works/doi:10.1109/tse.2019.2944608
  - https://www.kubernetes.dev/docs/guide/issue-triage/
  - https://handbook.gitlab.com/handbook/product-development/how-we-work/issue-triage/
  - https://gcc.gnu.org/bugs/management.html
  - https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html
  - https://firefox-source-docs.mozilla.org/bug-mgmt/guides/bug-types.html
  - https://bugzilla.readthedocs.io/en/latest/using/understanding.html
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses
  - https://support.atlassian.com/jira/kb/best-practices-on-using-the-resolution-field-in-jira-cloud/
  - https://confluence.atlassian.com/servicedeskcloud/managing-problems-with-your-it-service-desk-817562149.html
  - https://www.atlassian.com/itsm/problem-management
  - https://www.prince2.wiki/management-products/issue-register/
  - https://www.prince2.wiki/practices/issues/
  - https://www.prince2.wiki/principles/manage-by-exception/
  - https://opensource.guide/best-practices/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Issue Tracking

Keep every project issue in one tracker and triage each new one promptly, within the team's stated time: a named triager gives it one owner and assesses its severity by impact, apart from its priority. Track its status to a closed state, escalate critical issues and issues left unresolved too long by a documented path, to the level their severity names, and close each issue with a recorded resolution reason, a link to the fixing change and a confirmed fix.

This guideline covers project issues and defects from report to close, for any delivery team and any tracker. A team conforms to it when its tracker, its triage and its closes meet the rules below, with the values its `## Slots` part names set by the team. Production incidents are covered by [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924), security vulnerability triage by [adc.guideline.reviewing.security.vulnerability-prioritization](cookbook:86671e07-24b3-476c-88be-91ed8f83eb30), risks that have not happened by [adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63), and the general convention for linking project records by [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660).

## Rules

### Recording issues

- **one-tracker-everyone-uses**: Every project beyond a weekend project SHOULD keep its issues in one shared tracker or issue register that everyone on the team uses, with filing kept light enough that people do not go around it (claims: bug-database-everyone-uses, avoid-extra-fields, prince2-issue-register)
- **issue-covers-more-than-defects**: The tracker MAY hold as an issue anything that could affect the project, not only a defect: a feature, a task, an idea, a problem, a concern, an opportunity, a request for change or an off-specification, raised by any team member, stakeholder or external party (claims: prince2-issue-broad, issue-tracks-more-than-bugs)
- **issue-records-minimum-fields**: An issue record SHOULD carry at least a unique identifier, a description, its one owner, its current status and the decisions and actions taken or still required, and a defect's description SHOULD give the steps to reproduce it, what was expected and what was seen instead (claims: prince2-issue-register, spolsky-three-things, issue-has-one-owner, tracker-status-workflows)
- **defect-has-severity-every-issue-has-status**: Every issue SHOULD carry a status from the tracker's defined set, and every defect SHOULD carry a severity, while a task or an enhancement may carry none (claims: triage-sets-severity-on-every-defect, task-may-have-no-severity, tracker-status-workflows)
- **keep-priority-scale-small**: A tracker's fields and priority levels SHOULD be kept few, as Linear's five fixed priority values are, because extra fields and finer levels make issues harder to file and to rank for little return (claims: linear-priority-five-levels, avoid-extra-fields)
- **link-issues-to-related-records**: An issue SHOULD be linked to the records that raised it or relate to it, such as the issues and pull requests that mention it, the incidents behind a problem record, or the bug a regression was regressed by (claims: references-between-records, regressions-marked-explicitly)

### Triage

- **identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: reviewed, categorized by kind, owning area and priority, given a severity assessed by its impact when it is a defect, and organized to be actioned by its own area or another (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect)
- **triage-has-a-named-owner**: Someone SHOULD be explicitly responsible for triaging new issues in each area, a named triage owner or a rotation of triagers, so that every incoming issue has someone who handles it (claim: triage-has-named-owner)
- **triage-new-issues-promptly**: A new issue SHOULD be triaged, or be under active investigation, within the team's `triage-time-limit`, and until then be visibly marked as awaiting triage, by a label or by an unset default value that triagers look for (claims: triage-within-time-bound, untriaged-is-visible)
- **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner, and stay owned by one person at all times until it is closed (claim: issue-has-one-owner)

### Severity

- **severity-kept-apart-from-priority**: An issue's severity (its impact) and its priority (the order in which it is fixed) SHOULD be kept in separate fields, because one field for both, as in Jira's default scheme, conflates impact with scheduling (claims: severity-separate-from-priority, severity-describes-impact, jira-priority-conflates-severity)
- **define-issue-severity-levels**: A project SHOULD grade issue severity on the team's `issue-severity-scale`, each level described by its impact, and keep that scale apart from its production-incident severity levels (claims: severity-levels-defined, prince2-severity-scale, issue-severity-apart-from-incident-severity)
- **severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by the triagers and engineers who assess the issue, not by the person who filed it (claim: severity-set-by-assessor)
- **severity-change-needs-rationale**: A project MAY require each change to an issue's severity, and each first choice of it, to carry a comment giving the reason for it (claim: severity-change-needs-rationale)
- **assign-higher-severity-when-unsure**: An issue that falls between two severity levels SHOULD be given the higher one (claim: higher-severity-when-unsure)
- **severity-informs-priority**: An issue's priority SHOULD be set with its severity as an input, such as by tying the priorities allowed to each severity level (claim: severity-informs-priority)
- **mark-regressions-explicitly**: A regression SHOULD be marked as such, in its own field or in its summary, apart from its severity (claim: regressions-marked-explicitly)

### Tracking and escalation

- **track-resolution-status**: An issue's status SHOULD move through a defined set of statuses from backlog to a closed state, and the issue SHOULD be actively managed on the way: reviewed regularly, kept from ageing and its blockers removed (claims: tracker-status-workflows, scrum-impediments-removed, kanban-active-management, review-issues-regularly)
- **flag-stale-issues**: An issue that sees no activity for the team's `stale-issue-age` MAY be flagged as stale, and closed if nothing changes, so that it does not age unnoticed (claims: stale-issues-flagged, stale-auto-close, kanban-active-management)
- **escalate-critical-issues**: An issue at the most severe level SHOULD get the immediate attention of anyone who can reasonably help, and a notice beyond its assignee, as Mozilla notifies Release Management of its S1 and S2 bugs, and SHOULD NOT be hidden from those steering the project (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, transparent-with-significant-issues)
- **critical-issue-owned-or-escalated**: A critical issue SHOULD be assigned to one owner within the team's `critical-issue-assignment-time`, or else be escalated beyond its triager, so that it is never left without an owner (claims: escalate-critical-full-attention, linear-sla-by-priority, critical-notifies-beyond-assignee, issue-has-one-owner)
- **escalation-path-documented**: A project SHOULD agree on its escalation process, deciding its issue management approach, including that process and the role each severity goes to, and write it down when the project starts, as part of planning how it will manage issues (claims: escalation-procedure-documented, prince2-severity-to-role)
- **escalation-level-set-by-severity**: An issue SHOULD be escalated to the level of authority its severity names, from project support for a minor issue up to release management, product or engineering managers or the project board for a critical one, and to the level above only when it exceeds the tolerance agreed for the lower level (claims: prince2-severity-to-role, critical-notifies-beyond-assignee, prince2-manage-by-exception)
- **escalate-unresolved-after-time-limit**: An issue that stays unresolved after an agreed point, such as the end of the release cycle or a time limit tied to its priority or severity, SHOULD be escalated for review by management or have its staying open justified (claims: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception)

### Resolving issues

- **resolved-issue-references-resolution**: When an issue is resolved, how it was resolved SHOULD be recorded on the issue itself, with the decision, its rationale and the closure date, so that no closed issue reads as unresolved (claims: jira-resolution-field-unresolved, prince2-issue-register, prince2-decision-rationale-recorded)
- **record-resolution-reason**: A closed issue SHOULD record why it closed as one reason from a fixed set, such as done or fixed, won't do or not planned, duplicate, cannot reproduce, intended behavior or, for an ITIL problem with a documented root cause and workaround, known error (claims: resolution-reason-from-fixed-set, itil-known-error)
- **link-fix-change-to-issue**: The change that fixes an issue SHOULD be linked to the issue, as a GitHub pull request or commit with a closing keyword, or a Jira commit, branch or pull request carrying the issue key, does (claim: link-fix-to-issue)
- **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter or a named verifier, before the issue is closed (claims: verify-resolution, only-opener-closes)
- **communicate-resolution-to-stakeholders**: Once an issue is resolved, its reporter MAY be told how it was resolved, including why it was declined or which issue it duplicates (claims: tell-reporter-the-outcome, only-opener-closes)

### Closing without a fix

- **close-duplicates-linking-canonical**: A duplicate issue SHOULD be closed with a link to the original issue, and its reporter told (claims: close-duplicates-link-canonical, tracker-duplicate-closes-to-original)
- **close-unplanned-work-definitively**: Work the team will not do SHOULD be closed as not planned, won't fix or canceled, with an explanation, rather than left open (claims: close-as-not-planned, close-unwanted-honestly)
- **close-unanswered-info-requests**: An issue whose reporter does not answer a request for missing information, such as steps to reproduce, within a wait the project sets MAY be closed as incomplete (claims: close-unanswered-info-requests, spolsky-three-things)
- **keep-closed-issues-as-history**: Closed issues SHOULD remain in the tracker, searchable, as a historical record for lessons learned (claims: closed-issues-kept-searchable, lessons-from-resolved-issues)

## Slots

- `triage-time-limit`: how long a new issue may wait, from the day it was filed, before it is triaged or under active investigation; it takes a duration, such as a number of days or weeks.
- `issue-severity-scale`: the ordered severity levels the team grades issues on, each with its description of impact, such as user impact, data loss and whether a workaround exists; it takes a named, ordered set of levels, such as S1 to S4, 1 to 5 or minor to critical, with each level's description.
- `stale-issue-age`: how long an issue may go without activity before it is flagged as stale; it takes a duration, such as a number of days or months.
- `critical-issue-assignment-time`: how long an issue at the most severe level may go without an owner before it is escalated; it takes a duration, such as a number of hours or business days.

## Triaging a new issue

This section is informative: it shows one way to keep the rules.

1. Take the issue from the untriaged queue (a `needs-triage` label, an issue with no priority yet, or a triage inbox such as Linear's).
2. Decide what kind of issue it is and which area owns it. A production incident goes to the incident process, and a security vulnerability to vulnerability triage.
3. If it repeats an existing issue, close it as a duplicate with a link to the original and tell its reporter.
4. Assess its severity from its impact on the project's defined scale, whoever filed it. Where it falls between two levels, the higher one is given. Whether or not it is a regression is recorded apart from its severity: a regression is marked as such in its own field. Set its priority in its own field.
5. Assign it to one owner. A critical issue gets an owner within the project's stated time, or is escalated by the documented path, to the level its severity names.
6. If a defect lacks steps to reproduce, ask its reporter for them; an issue whose request goes unanswered for the project's wait can be closed as incomplete.
7. If the team will not do the work, close it as not planned and explain why.

## Closing an issue

This section is informative: it shows one way to keep the rules.

1. Confirm the fix, by the reporter or a named verifier, as the project has chosen.
2. Link the fixing change to the issue: a closing keyword in the pull request or commit, or the issue key in the commit message.
3. Set the resolution reason from the tracker's fixed set, and record how the issue was resolved.
4. Close the issue and leave it in the tracker. Tell its reporter how it was resolved, where the project does so.

## Examples

This part is informative. A severity scale, here Mozilla's, which levels by impact, breadth, data loss and workaround (the earlier research found Atlassian using three levels, Critical, Major and Minor; the scale a project adopts is its own choice):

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

One team's slot settings, taken from the values its sources' projects use for themselves:

```text
triage-time-limit:              one week (Mozilla)
issue-severity-scale:           S1 to S4, as in the table above
stale-issue-age:                90 days (Kubernetes)
critical-issue-assignment-time: two business days (Mozilla, for S1)
```

## What a reviewer looks for

- Issues kept outside the team's one tracker, or a tracker so heavy to file in that people go around it.
- An issue record missing its identifier, description, owner, status or decisions and next actions, or a defect report without steps to reproduce, the expected result and the actual one.
- A defect with no severity, or an issue with no status.
- One field standing for both severity and priority, or a severity scale with undefined levels, or levels judged by something other than impact, or a regression shown only through its severity rather than marked as one apart from it.
- Severity set by the reporter, or changed with no reason given where the project requires one.
- An issue between two severity levels given the lower one, a priority set without regard to severity, or a regression not marked as one.
- New issues that no named person or rotation triages, untriaged issues that look the same as triaged ones, or issues left untriaged past the stated time.
- An issue with no owner or more than one, or a critical issue left without an owner past the stated time and not escalated.
- No written escalation process, an escalation sent to a level the issue's severity does not name, or an issue unresolved past the agreed time and neither escalated nor justified.
- A closed issue with no resolution reason, no record of how it was resolved, no link to the fixing change, or no confirmation of the fix.
- A duplicate closed without a link to the original, not-planned work left open, or closed issues deleted.

## A complete review must establish

- The project keeps its issues in one tracker everyone uses, and every issue reviewed carries the minimum fields, a status and, for a defect, a severity.
- Every issue reviewed links to the records that raised it, and every regression is marked as one.
- Severity and priority are separate fields, severity follows the team's `issue-severity-scale` judged by impact, it was set by an assessor rather than the reporter, an issue between two levels got the higher one, and priority took severity as an input.
- Every new issue reviewed was triaged within the team's `triage-time-limit` by a named triager or rotation, was marked as awaiting triage until then, and has exactly one owner.
- Every critical issue reviewed got immediate attention and a notice beyond its assignee, and was owned within the team's `critical-issue-assignment-time` or escalated.
- The escalation process is written down, each escalation went to the level the issue's severity names, and every issue unresolved past the agreed time was escalated for review or its staying open justified.
- Every closed issue reviewed records a resolution reason from the fixed set and how it was resolved, links its fixing change where there is one, and had its fix confirmed before it closed.
- Every duplicate reviewed links its original, not-planned work is closed with an explanation, and closed issues remain in the tracker.

## A build must establish

- `one-tracker-everyone-uses`: the project's issues are kept in one tracker that everyone uses, and filing in it is light.
- `issue-covers-more-than-defects`: where the tracker holds issues other than defects, they are matters that could affect the project, raised by anyone.
- `issue-records-minimum-fields`: every issue record carries its identifier, description, owner, status and decisions and actions, and every defect gives steps to reproduce, expected and actual results.
- `defect-has-severity-every-issue-has-status`: every issue carries a status, and every defect a severity.
- `keep-priority-scale-small`: the tracker has few fields and few priority levels.
- `link-issues-to-related-records`: every issue links to the records that raised it or relate to it.
- `identify-assess-severity-and-triage`: every new issue is categorized, assessed for severity by impact when it is a defect, prioritized and organized to be actioned.
- `triage-has-a-named-owner`: a named person or rotation is responsible for triaging new issues.
- `triage-new-issues-promptly`: new issues are triaged within the team's `triage-time-limit` and marked as awaiting triage until then.
- `every-issue-has-one-owner`: every issue has exactly one owner until it closes.
- `severity-kept-apart-from-priority`: severity and priority are separate fields.
- `define-issue-severity-levels`: issue severity is graded on the team's `issue-severity-scale`, leveled by impact and apart from incident severity.
- `severity-set-by-assessor-not-reporter`: severity is set by whoever assesses the issue, not its reporter.
- `severity-change-needs-rationale`: where the project requires it, every severity choice or change carries a comment giving the reason.
- `assign-higher-severity-when-unsure`: an issue between two severity levels is given the higher one.
- `severity-informs-priority`: each issue's priority is set with its severity as an input.
- `mark-regressions-explicitly`: every regression is marked as such, apart from its severity.
- `track-resolution-status`: every issue's status moves through a defined workflow to a closed state, and it is reviewed regularly and its blockers worked on.
- `flag-stale-issues`: where the project flags stale issues, an issue with no activity for the team's `stale-issue-age` is flagged.
- `escalate-critical-issues`: every critical issue gets immediate attention and a notice beyond its assignee.
- `critical-issue-owned-or-escalated`: every critical issue is owned within the team's `critical-issue-assignment-time` or escalated.
- `escalation-path-documented`: the escalation process is written down in the project's issue management approach.
- `escalation-level-set-by-severity`: every escalation goes to the level of authority the issue's severity names.
- `escalate-unresolved-after-time-limit`: every issue unresolved past the agreed point is escalated for review or justified.
- `resolved-issue-references-resolution`: every resolved issue records how it was resolved.
- `record-resolution-reason`: every closed issue records a resolution reason from a fixed set.
- `link-fix-change-to-issue`: every fixing change is linked to its issue.
- `verify-resolution-before-close`: every fix is confirmed by the reporter or a named verifier before its issue closes.
- `communicate-resolution-to-stakeholders`: where the project tells reporters, each resolution is communicated to the reporter.
- `close-duplicates-linking-canonical`: every duplicate is closed with a link to the original issue and its reporter told.
- `close-unplanned-work-definitively`: work the team will not do is closed as not planned, with an explanation.
- `close-unanswered-info-requests`: where the project closes them, an issue whose information request goes unanswered past the project's wait is closed as incomplete.
- `keep-closed-issues-as-history`: closed issues remain in the tracker.

## Rationale

This part is informative. Triage is the regular step that identifies, categorizes and prioritizes new issues and decides who works them; the earlier research found Atlassian, Kubernetes and Chromium describing it the same way, this research finds Kubernetes and GitLab doing so, and Mozilla and Linear give it an explicit owner, often a rotation, as the earlier research found Chromium doing too. Mozilla counts a defect as triaged only once it has a severity, so that no critical issue is missed, and lets tasks and enhancements carry a severity of N/A. Every tracker the research covered builds a status workflow into every issue, and the Scrum and Kanban guides make removing blockers part of the method.

Severity records impact and is an input to priority. Mozilla and Atlassian each split a single priority field in two because one field conflated impact with scheduling, as the earlier research found. The trackers differ: Bugzilla and Google Issue Tracker carry both fields, Jira ships only priority with descriptions that read as severity, and Linear has a fixed five-level priority; the earlier research also found that GitHub ships neither by default (teams add them as labels or a project field) and that Linear has no severity. Mozilla's four levels and GitLab's four, and Atlassian's three as the earlier research found, share the same criteria (data loss, breadth of impact and whether a workaround exists), which is why the rules ask for a defined scale but leave the scale to the project, as the team's `issue-severity-scale`. The earlier text gave a reason for leaving severity to assessors: a peer-reviewed study finds that people filing issues inflate their priority; this research found no source for that reason, and the rule now rests on Mozilla's saying that severity should not be set by people filing bugs. The earlier text of `define-issue-severity-levels` also judged severity by impact alone, so that being a regression neither raises nor lowers an issue's level; no source says so, and the research supports only marking a regression explicitly, apart from its severity, which `mark-regressions-explicitly` now asks. GitLab alone gives the higher severity to an issue between two levels, and the second check found its page supports that only in part.

Mozilla, Kubernetes, Chromium and Google all give the most severe issues immediate attention, Chromium and Google as the earlier research found, and Mozilla and Linear raise a notice beyond the triage queue: Mozilla notifies Release Management and the component's triage owner of S1 and S2 bugs, and Linear sends the assignee an urgent notice; GitLab escalates to a product or engineering manager. The earlier research took the documented escalation process and the escalation of issues left unresolved too long from the CDC's issue-management guidance, which quotes the PMBOK Guide; this research finds them in PRINCE2, through prince2.wiki, which also routes each severity to a named level of authority and escalates only past tolerance, and in Mozilla's and GitLab's reviews of severe issues still open; Linear ties deadlines to priority. The time limits differ by source (Mozilla's two business days for an S1 owner, Linear's example 24 hour SLA for Urgent), so the rules leave them to the project, as the team's `critical-issue-assignment-time`, and likewise Mozilla's one week for triage and Kubernetes's 90 days for a stale issue, as its `triage-time-limit` and `stale-issue-age`. Those earlier values return to the team as its settings.

Jira, GitHub and Google Issue Tracker record why an issue closed from a fixed set of reasons, as the earlier research found FogBugz doing too, and in Jira an issue with no resolution reads as Unresolved. GitHub and Jira link the fixing change to the issue; the earlier text also named a Jira Service Management problem linked to its fixing change, which this research does not cover. Spolsky's rule is that only the person who opened a bug closes it; Jira and Google use a verifier and Atlassian a test, so the earlier rules named all three and left the choice to the project; this research supports the reporter and a named verifier, Google's Verifier and Bugzilla's QA Contact, and not a test. Kubernetes, Linear, GitHub, Google and GitLab all close a duplicate against its original. The earlier text gave the reason that important issues are often filed again; no source was found for that reason, so the rule now states the practice alone. The earlier text told an issue's stakeholders how it was resolved; the sources speak of the reporter, not of wider stakeholders, so the rule names the reporter.

The earlier text asked one tracker of every project, whatever its size; Spolsky excepts a weekend project. It let an issue be a matter not yet settled, raised by any stakeholder; PRINCE2's kinds and anyone raising them carry that now, with the features, tasks and ideas trackers hold. It asked an issue record for a summary of its impact and next steps or a target date; the research supports an identifier, a status, an owner and the decisions and actions taken or still required, and impact is recorded as severity. It assigned the one owner once the issue is triaged; Spolsky asks for one owner at all times until the issue is closed. It asked triage to decide whether, when and by whom an issue is worked; the sources say triage organizes an issue to be actioned by its own area or another. It raised a critical issue's notice beyond the triage queue; the sources raise it beyond the assignee.

The evidence is practice consensus, not measurement: no source gives an effect size for any triage practice. In the earlier research several rules rested on one source: the severity-change comment (Mozilla), the escalation process, keeping closed issues and communicating resolutions (the CDC newsletter, from 2012), and the defect report's three parts (Spolsky). Now the severity-change comment rests on Mozilla and GitLab, the escalation process on PRINCE2 alone, through prince2.wiki, the higher severity when unsure on GitLab alone, and the defect report's three parts on Spolsky and Mozilla. PMBOK, ITIL 4 and ISO 21502 are paywalled, so the earlier research knew PMBOK through the CDC newsletter, this research cites neither PMBOK nor ISO 21502, and ITIL's known error is known here through Atlassian.

The earlier text kept two rules in their earlier wording for the owner to decide; this research settles both. The earlier research found no source covering linking issues to specialist findings: trackers link an issue to related issues, pull requests, incidents and changes, which is the general linking convention of [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660). The rule, kept then as the owner's text under the name `link-issues-to-findings`, used its own term: a *specialist finding* is a finding reported by a specialist reviewer, one of a team of reviewers that each check one subject, such as security or accessibility. This research supports linking an issue to the records that raised it or relate to it, so the rule, now named `link-issues-to-related-records`, names those records in general and no longer uses that term, in its name or its text. "Every issue has severity and status" is contradicted as worded: status holds for every issue, but severity holds for defects, and GitHub, Jira and Linear ship no severity field; so `issue-has-severity-and-status`, a MUST, is replaced by `defect-has-severity-every-issue-has-status` at SHOULD. Which severity scale to adopt, whether tasks and enhancements carry a severity, the escalation time limit and its target, who confirms a fix, and whether priority is required were open for the owner; the research now lets tasks and enhancements carry no severity, sends an escalation to the level its severity names, and has the reporter or a named verifier confirm a fix, leaves the scale and the time limits to the team's settings, and no source settles whether priority is required.

The rest of this part quotes the earlier text word for word; each quoted sentence is the earlier wording, and the sentence after it names the claim or verdict that replaced it. **one-tracker-everyone-uses**: Every project, whatever its size, SHOULD keep its issues in one tracker or issue log that everyone on the team uses, with filing kept light enough that people do not go around it. (claims: bug-database-everyone-uses, pmbok-issue-log)

Claim `bug-database-everyone-uses`, in which Spolsky excepts a weekend project, replaced its scope, and claim `prince2-issue-register` replaced the issue log with an issue register. **issue-records-minimum-fields**: An issue record SHOULD carry at least a unique identifier, a description, a summary of its impact, its owner, its current status and its next steps or target date, and a defect's description SHOULD give the steps to reproduce it, what was expected and what was seen instead. (claims: issue-log-minimum-fields, spolsky-three-things)

Claim `prince2-issue-register` replaced the impact summary and the next steps or target date with the decisions and actions taken or still required, and claim `triage-sets-severity-on-every-defect` records impact as a defect's severity. `identify-assess-severity-and-triage`: Each new issue SHOULD be triaged: identified, categorized by kind and owning area, assessed for severity by its impact, prioritized, and decided on whether, when and by whom it is worked. Claims `triage-identifies-categorizes-prioritizes` and `task-may-have-no-severity` replaced it: triage organizes an issue to be actioned by its own area or another, and a task or an enhancement may carry no severity. **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner once it is triaged, and stay owned by one person until it is closed. (claim: issue-has-one-owner)

Claim `issue-has-one-owner` replaced it with one owner at all times until the issue is closed, as the round 2 review found. **severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by those who assess the issue, not by the person who filed it, because people filing issues inflate the priority of their own. (claim: priority-inflation)

Claim `severity-set-by-assessor` replaced it, and this research found no source for the reason it gave. `escalate-critical-issues`: An issue at the most severe level SHOULD get the immediate attention of anyone who can reasonably help, and a notice beyond the triage queue, as Mozilla notifies Release Management of its S1 and S2 bugs. Claim `critical-notifies-beyond-assignee` replaced the triage queue with the assignee. **escalate-unresolved-after-time-limit**: An issue that stays unresolved past an agreed time, which trackers tie to its priority, SHOULD be escalated by the agreed escalation procedure. (claim: escalate-unresolved-after-time)

Claim `open-severe-issues-reviewed-past-limit` replaced it, letting an issue past the agreed point be escalated for review or have its staying open justified. **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter, a named verifier or a test, before the issue is closed. (claim: verify-resolution)

Claims `verify-resolution` and `only-opener-closes` replaced it, naming the reporter or a named verifier and not a test. **communicate-resolution-to-stakeholders**: Once an issue is resolved, its stakeholders MAY be told how it was resolved. (claim: communicate-resolution)

Claim `tell-reporter-the-outcome` replaced its stakeholders with the reporter. `close-duplicates-linking-canonical`: A duplicate issue SHOULD be closed with a link to the original issue and its reporter told, since important issues are often filed again. Claim `close-duplicates-link-canonical` replaced it, and no source was found for the reason it gave. `close-unplanned-work-definitively`: Work the team will not do SHOULD be closed as not planned, with an honest explanation, rather than left open. Claims `close-as-not-planned` and `close-unwanted-honestly` replaced it with closing as not planned, won't fix or canceled, with an explanation.

The earlier rule on specialist findings is quoted next; claim `references-between-records` replaced it with linking an issue to the records that raised it or relate to it. **link-issues-to-findings**: A team SHOULD do this: link issues to specialist findings when applicable (claim: link-issues-to-findings-prior)

The earlier build bar read, word for word, as follows. `issue-records-minimum-fields`: every issue record carries its identifier, description, impact, owner, status and next steps or target date, and every defect gives steps to reproduce, expected and actual results. `issue-has-severity-and-status`: every issue has a severity and a status. `link-issues-to-findings`: an issue raised by a specialist finding links to that finding. `identify-assess-severity-and-triage`: every new issue is categorized, assessed for severity by impact, prioritized and decided on. `define-issue-severity-levels`: the project's severity scale is defined, small, and leveled by impact alone. `escalate-critical-issues`: every critical issue gets immediate attention and a notice beyond the triage queue. `critical-issue-owned-or-escalated`: every critical issue is owned within the stated time or escalated. `escalate-unresolved-after-time-limit`: every issue unresolved past the agreed time is escalated by the agreed procedure. `verify-resolution-before-close`: every fix is confirmed by the reporter, a named verifier or a test before its issue closes. `communicate-resolution-to-stakeholders`: where the project tells stakeholders, each resolution is communicated to them. The same claims as their rules replaced those lines; in addition, claims `triage-sets-severity-on-every-defect` and `task-may-have-no-severity` limit severity to defects, claim `severity-levels-defined` holds a small scale of about four levels described by impact but no source says impact alone, and the team's `critical-issue-assignment-time` replaced the stated time.

The earlier review bar read, word for word, as follows. Every critical issue reviewed got immediate attention and a notice beyond the triage queue, and was owned within the stated time or escalated. The escalation process is written down, and every issue unresolved past the agreed time was escalated by it. The earlier reviewer's list flagged, word for word, the following. An issue record missing its identifier, description, impact, owner, status or next step, or a defect report without steps to reproduce, the expected result and the actual one. No written escalation process, or an issue unresolved past the agreed time and not escalated. Claims `critical-notifies-beyond-assignee`, `open-severe-issues-reviewed-past-limit` and `prince2-issue-register` replaced them, as they replaced the rules above.

The earlier closing steps read, word for word, as follows. Confirm the fix, by the reporter, a named verifier or a test, as the project has chosen. Tell its stakeholders how it was resolved, where the project does so. Claims `verify-resolution`, `only-opener-closes` and `tell-reporter-the-outcome` replaced them, naming the reporter or a named verifier and telling the reporter.

The earlier introduction and rationale read, word for word, as follows. The rule `link-issues-to-findings`, kept as the owner's text, uses its own term: a *specialist finding* is a finding reported by a specialist reviewer, one of a team of reviewers that each check one subject, such as security or accessibility. The trackers differ: Bugzilla and Google Issue Tracker carry both fields, Jira ships only priority with descriptions that read as severity, GitHub ships neither by default (teams add them as labels or a project field), and Linear has a fixed five-level priority and no severity. Mozilla's four levels and Atlassian's three share the same criteria (data loss, breadth of impact and whether a workaround exists), which is why the rules ask for a defined scale but leave the scale to the project. A peer-reviewed study finds that people filing issues inflate their priority, and Mozilla says severity should not be set by people filing bugs. Spolsky's rule is that only the person who opened a bug closes it; Jira and Google use a verifier and Atlassian a test, so the rules name all three and leave the choice to the project. Two rules are kept in their earlier wording for the owner to decide. Which severity scale to adopt, whether tasks and enhancements carry a severity, the escalation time limit and its target, who confirms a fix, and whether priority is required are open for the owner. This research and its routing replaced them: claim `references-between-records` replaced the specialist-finding rule; this research found no source for GitHub shipping neither field, for Linear having no severity, for Atlassian's three levels or for the study; claims `verify-resolution` and `only-opener-closes` replaced the test; and the routing settled the two rules and the open questions, as said above.

## References

This part is informative. Every reference below is informative.

- Atlassian, [Bug triage: A guide to efficient bug management](https://www.atlassian.com/agile/software-development/bug-triage), [Realigning priority categorization in our public bug repository](https://www.atlassian.com/blog/development/realigning-priority-categorization-public-bug-repository) and [Problem management process](https://www.atlassian.com/itsm/problem-management/process)
- Atlassian, [What are work item statuses, priorities, and resolutions?](https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/), [Configuring statuses, resolutions, and priorities](https://confluence.atlassian.com/servicedeskcloud/configuring-statuses-resolutions-and-priorities-1097176115.html) and [Reference work items in your development spaces](https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/)
- Atlassian, [Best practices on using the resolution field in Jira Cloud](https://support.atlassian.com/jira/kb/best-practices-on-using-the-resolution-field-in-jira-cloud/), [Managing problems with your IT service desk](https://confluence.atlassian.com/servicedeskcloud/managing-problems-with-your-it-service-desk-817562149.html) and [Problem management](https://www.atlassian.com/itsm/problem-management)
- Kubernetes, [Issue Triage Guidelines](https://raw.githubusercontent.com/kubernetes/community/master/contributors/guide/issue-triage.md)
- Kubernetes, [Issue Triage Guidelines](https://www.kubernetes.dev/docs/guide/issue-triage/) (kubernetes.dev)
- The Chromium Projects, [Triage Best Practices](https://www.chromium.org/for-testers/bug-reporting-guidelines/triage-best-practices/)
- Mozilla, [Triage for Bugzilla](https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html), [Defect Severity](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/severity.html), [BMO/UserGuide/BugFields](https://wiki.mozilla.org/BMO/UserGuide/BugFields) and Emma Humphries, [Changes to the Firefox Bug Triage Process](https://groups.google.com/g/mozilla.tools.bmo/c/uAZpsT_vd64)
- Mozilla, [Priority Definitions](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html) and [Bug Types](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/bug-types.html); Bugzilla project, [Understanding a Bug](https://bugzilla.readthedocs.io/en/latest/using/understanding.html)
- GitLab, [Issue Triage](https://handbook.gitlab.com/handbook/product-development/how-we-work/issue-triage/)
- GNU Project, [GCC Bugzilla management](https://gcc.gnu.org/bugs/management.html)
- Linear, [Triage](https://linear.app/docs/triage), [How to manage unplanned work](https://linear.app/docs/triage-manage-unplanned-work) and [Issue properties](https://linear.app/docs/issue-property)
- Google, [Issues](https://developers.google.com/issue-tracker/concepts/issues) and [Glossary of Fields](https://developers.google.com/issue-tracker/references/glossary-of-fields)
- GitHub, [Closing an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue), [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue), [About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues), [Managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels), [Best practices for Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects) and [REST API endpoints for issues](https://docs.github.com/en/rest/issues/issues)
- GitHub, [Marking issues or pull requests as a duplicate](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate) and [About issue statuses](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses)
- Daniel Vitek, U.S. CDC, [Issues Management (CDC Unified Process Project Management Newsletter)](https://stacks.cdc.gov/view/cdc/78626/cdc_78626_DS1.pdf)
- Brad Bigelow, PeopleCert, [PRINCE2 7 Issues: not every issue equals a change](https://www.peoplecert.org/news-and-announcements/prince2-7-issues)
- prince2.wiki, [Issue Register](https://www.prince2.wiki/management-products/issue-register/), [Issues](https://www.prince2.wiki/practices/issues/) and [Manage by Exception](https://www.prince2.wiki/principles/manage-by-exception/) (a secondary summary of PRINCE2)
- Ken Schwaber and Jeff Sutherland, [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- Kanban Guides, [The Kanban Guide](https://kanbanguides.org/english/)
- Joel Spolsky, [Painless Bug Tracking](https://www.joelonsoftware.com/2000/11/08/painless-bug-tracking/)
- Open Source Guides, [Best Practices for Maintainers](https://opensource.guide/best-practices/)
- Gavidia-Calderon, Sarro, Harman and Barr, [The Assessor's Dilemma: Improving Bug Repair via Empirical Game Theory](https://api.openalex.org/works/doi:10.1109/tse.2019.2944608) (abstract)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.3 | 2026-11-24 | Mike Fullerton | Sibling guidelines risk-tracking and project-record-linking cross-referenced by UUID link |
| 1.0.2 | 2026-11-24 | Mike Fullerton | The intro defines specialist finding, the term link-issues-to-findings uses |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: issue-tracking rules written from cited research, reviewed in 2 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
