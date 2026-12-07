--- draft-1.md
+++ draft.md
@@ -83,7 +83,7 @@
 - **identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: reviewed and categorized by its kind, its owning area and its priority so that it can be actioned, by its own area or another, and, when it is a defect, given a severity by its impact. (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect)
 - **triage-has-a-named-owner**: Someone SHOULD be explicitly responsible for triaging new issues, a named person or a rotation, so that every new issue is seen and prioritized. (claim: triage-has-named-owner)
 - **triage-new-issues-promptly**: A new issue SHOULD be triaged, or be under active investigation, within the team's `triage-time-limit` of being filed, and until then be visibly marked as awaiting triage, by a label or by an unset field that triagers look for. (claims: triage-within-time-bound, untriaged-is-visible)
-- **every-issue-has-one-owner**: Each defect SHOULD be assigned to exactly one person at all times until it is closed. (claim: issue-has-one-owner)
+- **every-defect-has-one-owner**: Each defect SHOULD be assigned to exactly one person at all times until it is closed. (claim: issue-has-one-owner)
 
 ### Severity
 
@@ -103,7 +103,7 @@
 - **critical-issue-owned-or-escalated**: An issue at the most severe level SHOULD be assigned to one owner within the team's `critical-issue-assignment-time`, or else be escalated. (claims: escalate-critical-full-attention, linear-sla-by-priority)
 - **escalation-path-documented**: A project SHOULD agree on its escalation process and write it down as part of planning how it will manage issues. (claims: escalation-procedure-documented, prince2-severity-to-role)
 - **escalation-level-set-by-severity**: An issue SHOULD be escalated to the level of authority its severity names, and SHOULD be escalated to the level above only when it exceeds the tolerance agreed for the level below. (claims: prince2-severity-to-role, critical-notifies-beyond-assignee, prince2-manage-by-exception)
-- **escalate-unresolved-after-time-limit**: A severe issue still open past an agreed point, such as the end of the release cycle or a time limit set by its priority, SHOULD be reviewed by management or have its staying open justified. (claims: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception)
+- **escalate-unresolved-after-time-limit**: A severe issue still open past the team's `severe-issue-review-point` SHOULD be reviewed by management or have its staying open justified. (claims: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception)
 
 ### Resolving issues
 
@@ -111,13 +111,13 @@
 - **record-resolution-reason**: A closed issue SHOULD record why it closed as one reason from a fixed set, such as fixed, won't fix, duplicate, cannot reproduce, by design or, for an ITIL problem with a documented root cause and workaround, known error. (claims: resolution-reason-from-fixed-set, itil-known-error)
 - **link-fix-change-to-issue**: The change that fixes an issue SHOULD be linked to the issue, as a GitHub pull request or commit with a closing keyword, or a Jira commit, branch or pull request carrying the issue key, does. (claim: link-fix-to-issue)
 - **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter or a named verifier, before the issue is closed. (claims: verify-resolution, only-opener-closes)
-- **communicate-resolution-to-stakeholders**: Once an issue is resolved, the person who raised it MAY be told how it was resolved. (claims: tell-reporter-the-outcome, only-opener-closes)
+- **tell-reporter-the-resolution**: Once an issue is resolved, the person who raised it MAY be told how it was resolved. (claims: tell-reporter-the-outcome, only-opener-closes)
 
 ### Closing without a fix
 
 - **close-duplicates-linking-canonical**: A duplicate issue SHOULD be closed with a link to the original issue and its reporter told. (claims: close-duplicates-link-canonical, tracker-duplicate-closes-to-original)
 - **close-unplanned-work-definitively**: Work the team will not do SHOULD be closed as not planned, won't fix or canceled, with an explanation, rather than left open. (claims: close-as-not-planned, close-unwanted-honestly)
-- **close-unanswered-info-requests**: An issue whose reporter was asked for missing information, such as steps to reproduce, and did not answer within a wait the project sets MAY be closed as incomplete. (claims: close-unanswered-info-requests, spolsky-three-things)
+- **close-unanswered-info-requests**: An issue whose reporter was asked for missing information, such as steps to reproduce, and did not answer within the team's `info-request-wait` MAY be closed as incomplete. (claims: close-unanswered-info-requests, spolsky-three-things)
 - **keep-closed-issues-as-history**: Closed issues SHOULD remain in the tracker, searchable, as a historical record for lessons learned. (claims: closed-issues-kept-searchable, lessons-from-resolved-issues)
 
 ## Slots
@@ -126,6 +126,8 @@
 - `issue-severity-scale`: the ordered severity levels the team grades issues on, each with its description of impact, such as user impact, data loss and whether a workaround exists; it takes a named, ordered set of levels, such as S1 to S4, 1 to 5 or minor to critical, with each level's description.
 - `stale-issue-age`: how long an issue may go without activity before it is flagged as stale; it takes a duration, such as a number of days or months.
 - `critical-issue-assignment-time`: how long an issue at the most severe level may go without an owner before it is escalated; it takes a duration, such as a number of hours or business days.
+- `info-request-wait`: how long a reporter who was asked for missing information may go without answering before the issue may be closed as incomplete; it takes a duration, such as a number of days or months.
+- `severe-issue-review-point`: the point past which a severe issue still open is reviewed by management or its staying open justified; it takes a point in the release cycle, such as its end, or a duration from filing, such as a time limit set by the issue's priority or severity.
 
 ## Triaging a new issue
 
@@ -135,7 +137,7 @@
 4. If it is a defect, assess its severity from its impact on the team's `issue-severity-scale`, giving it the higher level when it falls between two, and mark it if it is a regression. Set its priority in its own field.
 5. If it is a defect, assign it to one owner; a task waiting in the backlog is assigned when work on it starts, as [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a) has it. A critical issue gets an owner within the team's `critical-issue-assignment-time`, or is escalated by the documented path to the level its severity names.
 6. If the team will not do the work, close it as not planned and explain why.
-7. If a defect report lacks what triage needs, such as steps to reproduce, ask its reporter, and close it as incomplete if no answer comes within the project's wait.
+7. If a defect report lacks what triage needs, such as steps to reproduce, ask its reporter, and close it as incomplete if no answer comes within the team's `info-request-wait`.
 
 Do all of this within the team's `triage-time-limit` of the issue being filed.
 
@@ -187,7 +189,7 @@
 - Severity set by the reporter, or changed with no reason given where the project requires one.
 - New issues that no named person or rotation triages, untriaged issues that look the same as triaged ones, or issues left untriaged past the team's `triage-time-limit`.
 - A defect with no owner or more than one, or a critical issue left without an owner past the team's `critical-issue-assignment-time` and not escalated.
-- No written escalation process, an escalation sent to a level its severity does not name, or a severe issue open past the agreed point and neither reviewed nor justified.
+- No written escalation process, an escalation sent to a level its severity does not name, or a severe issue open past the team's `severe-issue-review-point` and neither reviewed nor justified.
 - A closed issue with no resolution reason, no record of how it was resolved, no link to the fixing change, or no confirmation of the fix.
 - A duplicate closed without a link to the original, not-planned work left open, or closed issues deleted.
 
@@ -197,7 +199,7 @@
 - Severity and priority are separate fields, severity follows the team's `issue-severity-scale` and was set by an assessor rather than the reporter, an issue between two levels got the higher one, and every regression is marked as one.
 - Every new issue reviewed was triaged within the team's `triage-time-limit` by a named triager or rotation, was marked as awaiting triage until then, and every defect among them has exactly one owner.
 - Every critical issue reviewed got immediate attention, was raised beyond its assignee, and was owned within the team's `critical-issue-assignment-time` or escalated.
-- The escalation process is written down, every escalation went to the level of authority its severity names, and every severe issue open past the agreed point was reviewed or its staying open justified.
+- The escalation process is written down, every escalation went to the level of authority its severity names, and every severe issue open past the team's `severe-issue-review-point` was reviewed or its staying open justified.
 - Every closed issue reviewed records a resolution reason from the fixed set and how it was resolved, links its fixing change where there is one, and had its fix confirmed before it closed.
 - Every duplicate reviewed links its original, not-planned work is closed with an explanation, and closed issues remain in the tracker.
 
@@ -212,7 +214,7 @@
 - `identify-assess-severity-and-triage`: every new issue is categorized by kind, owning area and priority, and every new defect is given a severity by its impact.
 - `triage-has-a-named-owner`: a named person or rotation is responsible for triaging new issues.
 - `triage-new-issues-promptly`: new issues are triaged within the team's `triage-time-limit` and marked as awaiting triage until then.
-- `every-issue-has-one-owner`: every defect stays owned by exactly one person at all times until it closes.
+- `every-defect-has-one-owner`: every defect stays owned by exactly one person at all times until it closes.
 - `severity-kept-apart-from-priority`: severity and priority are separate fields.
 - `define-issue-severity-levels`: the team's `issue-severity-scale` is defined, small, described by impact, and apart from incident severity.
 - `severity-set-by-assessor-not-reporter`: severity is set by whoever assesses the issue, not its reporter.
@@ -226,15 +228,15 @@
 - `critical-issue-owned-or-escalated`: every critical issue is owned within the team's `critical-issue-assignment-time` or escalated.
 - `escalation-path-documented`: the escalation process is written down.
 - `escalation-level-set-by-severity`: every escalation goes to the level of authority the issue's severity names.
-- `escalate-unresolved-after-time-limit`: every severe issue open past the agreed point is reviewed by management or its staying open justified.
+- `escalate-unresolved-after-time-limit`: every severe issue open past the team's `severe-issue-review-point` is reviewed by management or its staying open justified.
 - `resolved-issue-references-resolution`: every resolved issue records how it was resolved.
 - `record-resolution-reason`: every closed issue records a resolution reason from a fixed set.
 - `link-fix-change-to-issue`: every fixing change is linked to its issue.
 - `verify-resolution-before-close`: every fix is confirmed by the reporter or a named verifier before its issue closes.
-- `communicate-resolution-to-stakeholders`: where the project tells the person who raised an issue, each resolution is communicated to them.
+- `tell-reporter-the-resolution`: where the project tells the person who raised an issue, each resolution is communicated to them.
 - `close-duplicates-linking-canonical`: every duplicate is closed with a link to the original issue and its reporter told.
 - `close-unplanned-work-definitively`: work the team will not do is closed as not planned, with an explanation.
-- `close-unanswered-info-requests`: where the project closes issues as incomplete, it does so only after the wait it sets has passed with no answer.
+- `close-unanswered-info-requests`: where the project closes issues as incomplete, it does so only after the team's `info-request-wait` has passed with no answer.
 - `keep-closed-issues-as-history`: closed issues remain in the tracker.
 
 ## Rationale
@@ -245,7 +247,7 @@
 
 Mozilla and Kubernetes give the most severe issues the immediate attention of everyone who can help, and Mozilla and GitLab raise them beyond the assignee: Mozilla notifies Release Management and the component's triage owner of S1 and S2 bugs, and GitLab asks whether to escalate to a product or engineering manager. PRINCE2 has a project write down its issue management approach when it starts, route each issue by its severity to a named level of authority, and escalate to the level above only when an issue exceeds the tolerance agreed for the level below. Mozilla reviews S1 and S2 bugs still open at the end of the release cycle, GitLab asks for a justification when an issue stays open past its target, and Linear ties time limits to priority. The time limits differ by source (Mozilla's two business days for an S1 owner, Linear's example 24 hour SLA for Urgent), so the rules leave them to the project.
 
-Jira, GitHub and Google Issue Tracker record why an issue closed from a fixed set of reasons, and in Jira an issue with no resolution reads as Unresolved. GitHub and Jira link the fixing change to the issue. Google's Verifier and Bugzilla's QA Contact confirm a fix, and Spolsky sends a resolved bug back to the person who opened it to confirm. Kubernetes, GitLab, GCC, GitHub and Linear close a duplicate against its original, and Mozilla, Kubernetes and GCC close an issue whose reporter never supplies the information asked for. The link from an issue to the records that raised it follows the general linking convention of [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660).
+Jira, GitHub and Google Issue Tracker record why an issue closed from a fixed set of reasons, and in Jira an issue with no resolution reads as Unresolved. GitHub and Jira link the fixing change to the issue. Google's Verifier and Bugzilla's QA Contact confirm a fix, and Spolsky sends a resolved bug back to the person who opened it to confirm. Kubernetes, GitLab, GCC, GitHub and Linear close a duplicate against its original, and Mozilla, Kubernetes and GCC close an issue whose reporter never supplies the information asked for, after waits that differ (none stated, 20 days, three months), so the rules leave the wait to the team, as they leave the point past which a severe issue is reviewed. The link from an issue to the records that raised it follows the general linking convention of [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660).
 
 The evidence is practice consensus, not measurement: no source gives an effect size for any triage practice. The escalation process rests on PRINCE2 alone, read through prince2.wiki, a secondary summary, and the higher severity for an issue between two levels on GitLab alone. ITIL's known error is known here through Atlassian.
 
