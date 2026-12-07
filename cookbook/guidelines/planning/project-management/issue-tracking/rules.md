
### Recording issues

- **one-tracker-everyone-uses**: Every project beyond a weekend project SHOULD keep its issues in one tracker or issue register that everyone on the team uses, with filing kept light enough that people do not go around it. (claims: bug-database-everyone-uses, avoid-extra-fields, prince2-issue-register)
- **issue-covers-more-than-defects**: The tracker MAY hold as an issue anything that could affect the project or that the team needs to discuss, not only a defect: a feature, a task or an idea, or a problem, a concern, an opportunity, a request for change or something off-specification, raised by anyone at any time. (claims: prince2-issue-broad, issue-tracks-more-than-bugs)
- **issue-records-minimum-fields**: An issue record SHOULD carry at least a unique identifier, a description, its owner, its current status and the decisions and actions taken on it, and a defect's description SHOULD give the steps to reproduce it, what was expected and what was seen instead. (claims: prince2-issue-register, spolsky-three-things, issue-has-one-owner, tracker-status-workflows)
- **defect-has-severity-every-issue-has-status**: Every issue SHOULD carry a status from the tracker's defined set, and every defect SHOULD carry a severity; a task or an enhancement MAY carry none. (claims: triage-sets-severity-on-every-defect, task-may-have-no-severity, tracker-status-workflows)
- **keep-priority-scale-small**: A tracker's fields and priority levels SHOULD be kept few, as Linear's five fixed priority values are, because extra fields and finer levels make issues harder to file and to rank for little return. (claims: avoid-extra-fields, linear-priority-five-levels)
- **link-issues-to-related-records**: An issue SHOULD be linked to the records that raised it or relate to it, such as the issues and pull requests that mention it, or the incidents a problem record gathers. (claim: references-between-records)

### Triage

- **identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: reviewed and categorized by its kind, its owning area and its priority so that it can be actioned, by its own area or another, and, when it is a defect, given a severity by its impact. (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect)
- **triage-has-a-named-owner**: Someone SHOULD be explicitly responsible for triaging new issues, a named person or a rotation, so that every new issue is seen and prioritized. (claim: triage-has-named-owner)
- **triage-new-issues-promptly**: A new issue SHOULD be triaged, or be under active investigation, within the team's `triage-time-limit` of being filed, and until then be visibly marked as awaiting triage, by a label or by an unset field that triagers look for. (claims: triage-within-time-bound, untriaged-is-visible)
- **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one person at all times until it is closed. (claim: issue-has-one-owner)

### Severity

- **severity-kept-apart-from-priority**: An issue's severity (its impact) and its priority (the order in which it is fixed) SHOULD be kept in separate fields, because one field for both conflates impact with scheduling. (claims: severity-separate-from-priority, severity-describes-impact, jira-priority-conflates-severity)
- **define-issue-severity-levels**: A project SHOULD define its severity scale, the team's `issue-severity-scale`, as a small set of levels, each described by user impact, data loss and whether a workaround exists, and SHOULD define it apart from the severity of production incidents. (claims: severity-levels-defined, prince2-severity-scale, issue-severity-apart-from-incident-severity)
- **severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by the triagers and engineers who assess the issue, not by the person who filed it. (claim: severity-set-by-assessor)
- **severity-change-needs-rationale**: A project MAY require each change to an issue's severity to carry a comment giving the reason for it. (claim: severity-change-needs-rationale)
- **assign-higher-severity-when-unsure**: An issue that falls between two severity levels, or meets the description of several, SHOULD be given the higher one. (claim: higher-severity-when-unsure)
- **severity-informs-priority**: An issue's severity SHOULD be an input to its priority, and a project MAY tie the priorities it allows to each severity. (claim: severity-informs-priority)
- **mark-regressions-explicitly**: A regression SHOULD be marked as one, in its own field or in its summary, apart from its severity. (claim: regressions-marked-explicitly)

### Tracking and escalation

- **track-resolution-status**: An issue's status SHOULD move through a defined workflow from open to a closed state, and the issue SHOULD be actively managed on the way: reviewed regularly, kept from ageing unnecessarily and its blockers removed. (claims: tracker-status-workflows, scrum-impediments-removed, kanban-active-management, review-issues-regularly)
- **flag-stale-issues**: An issue that goes without activity for the team's `stale-issue-age` MAY be flagged as stale, and closed if nothing changes. (claims: stale-issues-flagged, stale-auto-close)
- **escalate-critical-issues**: An issue at the most severe level SHOULD get the immediate attention of everyone who can reasonably help, and be raised beyond its assignee, to release management or the area's product and engineering managers, as Mozilla notifies Release Management of its S1 and S2 bugs. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, transparent-with-significant-issues)
- **critical-issue-owned-or-escalated**: An issue at the most severe level SHOULD be assigned to one owner within the team's `critical-issue-assignment-time`, or else be escalated. (claims: escalate-critical-full-attention, linear-sla-by-priority)
- **escalation-path-documented**: A project SHOULD agree on its escalation process and write it down as part of planning how it will manage issues. (claims: escalation-procedure-documented, prince2-severity-to-role)
- **escalation-level-set-by-severity**: An issue SHOULD be escalated to the level of authority its severity names, and SHOULD be escalated to the level above only when it exceeds the tolerance agreed for the level below. (claims: prince2-severity-to-role, critical-notifies-beyond-assignee, prince2-manage-by-exception)
- **escalate-unresolved-after-time-limit**: A severe issue still open past an agreed point, such as the end of the release cycle or a time limit set by its priority, SHOULD be reviewed by management or have its staying open justified. (claims: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception)

### Resolving issues

- **resolved-issue-references-resolution**: When an issue is resolved, how it was resolved, with the decision taken and its rationale, SHOULD be recorded on the issue itself, so that no closed issue reads as unresolved. (claims: jira-resolution-field-unresolved, prince2-issue-register, prince2-decision-rationale-recorded)
- **record-resolution-reason**: A closed issue SHOULD record why it closed as one reason from a fixed set, such as fixed, won't fix, duplicate, cannot reproduce, by design or, for an ITIL problem with a documented root cause and workaround, known error. (claims: resolution-reason-from-fixed-set, itil-known-error)
- **link-fix-change-to-issue**: The change that fixes an issue SHOULD be linked to the issue, as a GitHub pull request or commit with a closing keyword, or a Jira commit, branch or pull request carrying the issue key, does. (claim: link-fix-to-issue)
- **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter or a named verifier, before the issue is closed. (claims: verify-resolution, only-opener-closes)
- **communicate-resolution-to-stakeholders**: Once an issue is resolved, the person who raised it MAY be told how it was resolved, including why it was declined or which issue it duplicates. (claims: tell-reporter-the-outcome, only-opener-closes)

### Closing without a fix

- **close-duplicates-linking-canonical**: A duplicate issue SHOULD be closed with a link to the original issue and its reporter told. (claims: close-duplicates-link-canonical, tracker-duplicate-closes-to-original)
- **close-unplanned-work-definitively**: Work the team will not do SHOULD be closed as not planned, won't fix or canceled, with an explanation, rather than left open. (claims: close-as-not-planned, close-unwanted-honestly)
- **close-unanswered-info-requests**: An issue whose reporter was asked for missing information, such as steps to reproduce, and did not answer within a wait the project sets MAY be closed as incomplete. (claims: close-unanswered-info-requests, spolsky-three-things)
- **keep-closed-issues-as-history**: Closed issues SHOULD remain in the tracker, searchable, as a historical record for lessons learned. (claims: closed-issues-kept-searchable, lessons-from-resolved-issues)

