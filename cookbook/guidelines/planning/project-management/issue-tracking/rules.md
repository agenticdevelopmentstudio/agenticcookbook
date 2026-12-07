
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
- **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner once it is triaged, and stay owned by one person at all times until it is closed (claims: issue-has-one-owner, triage-has-named-owner)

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

