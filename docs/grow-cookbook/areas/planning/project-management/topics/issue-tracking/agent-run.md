I wrote both research files and the validate command printed `Research passed.`

It also printed one warning, `prior-rule-kept`. It is about the existing rules.md: rule `issue-has-severity-and-status` still cites its own `-prior` claim. That file is rewritten at stage 3, so I left it alone as instructed.

Files:
- cookbook/guidelines/planning/project-management/issue-tracking/research/research.json
- cookbook/guidelines/planning/project-management/issue-tracking/research/research.md

Claims per question (61 in total):
- best-practices: 26 (5 of them are `-prior` claims)
- known-solutions: 14
- platform-guidelines: 11
- experts-view: 10

Verdicts (rule, verdict, claim ids):
- one-tracker-everyone-uses, supported: bug-database-everyone-uses, avoid-extra-fields, prince2-issue-register
- issue-covers-more-than-defects, supported: prince2-issue-broad, issue-tracks-more-than-bugs
- issue-records-minimum-fields, supported: prince2-issue-register, spolsky-three-things, issue-has-one-owner, tracker-status-workflows
- defect-has-severity-every-issue-has-status, supported: triage-sets-severity-on-every-defect, task-may-have-no-severity, tracker-status-workflows
- issue-has-severity-and-status, contradicted: task-may-have-no-severity, triage-sets-severity-on-every-defect, tracker-status-workflows, issue-has-severity-and-status-prior. Sources support only SHOULD: a status on every issue and a severity on defects.
- keep-priority-scale-small, supported: linear-priority-five-levels, avoid-extra-fields, jira-priority-conflates-severity
- link-issues-to-findings, supported: references-between-records, regressions-marked-explicitly. research.md notes that the rewrite must drop the word "specialist".
- identify-assess-severity-and-triage, supported: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect
- triage-has-a-named-owner, supported: triage-has-named-owner
- triage-new-issues-promptly, slot `triage-time-limit`: triage-within-time-bound, untriaged-is-visible, triage-new-issues-promptly-prior
- every-issue-has-one-owner, supported: issue-has-one-owner
- severity-kept-apart-from-priority, supported: severity-separate-from-priority, severity-describes-impact, jira-priority-conflates-severity
- define-issue-severity-levels, slot `issue-severity-scale`: severity-levels-defined, prince2-severity-scale, issue-severity-apart-from-incident-severity, define-issue-severity-levels-prior
- severity-set-by-assessor-not-reporter, supported: severity-set-by-assessor
- severity-change-needs-rationale, supported: severity-change-needs-rationale
- track-resolution-status, supported: tracker-status-workflows, scrum-impediments-removed, kanban-active-management, review-issues-regularly
- flag-stale-issues, slot `stale-issue-age`: stale-issues-flagged, stale-auto-close, flag-stale-issues-prior
- escalate-critical-issues, supported: escalate-critical-full-attention, critical-notifies-beyond-assignee, transparent-with-significant-issues
- critical-issue-owned-or-escalated, slot `critical-issue-assignment-time`: escalate-critical-full-attention, linear-sla-by-priority, severity-sets-resolution-target, critical-issue-owned-or-escalated-prior
- escalation-path-documented, supported: escalation-procedure-documented, prince2-severity-to-role
- escalate-unresolved-after-time-limit, supported: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception
- resolved-issue-references-resolution, supported: jira-resolution-field-unresolved, prince2-issue-register, prince2-decision-rationale-recorded
- record-resolution-reason, supported: resolution-reason-from-fixed-set, itil-known-error
- link-fix-change-to-issue, supported: link-fix-to-issue
- verify-resolution-before-close, supported: verify-resolution, only-opener-closes
- communicate-resolution-to-stakeholders, supported: tell-reporter-the-outcome, only-opener-closes
- close-duplicates-linking-canonical, supported: close-duplicates-link-canonical, tracker-duplicate-closes-to-original
- close-unplanned-work-definitively, supported: close-as-not-planned, close-unwanted-honestly
- keep-closed-issues-as-history, supported: closed-issues-kept-searchable, lessons-from-resolved-issues
- mark-regressions-explicitly, new (SHOULD): regressions-marked-explicitly
- assign-higher-severity-when-unsure, new (SHOULD, single source): higher-severity-when-unsure
- severity-informs-priority, new (SHOULD): severity-informs-priority
- escalation-level-set-by-severity, new (SHOULD), the escalation path, saying to whom: prince2-severity-to-role, critical-notifies-beyond-assignee, prince2-manage-by-exception
- close-unanswered-info-requests, new (MAY): close-unanswered-info-requests, spolsky-three-things

There are no split verdicts, so `open_questions` is `[]`.

The three missing subjects:
- Severity levels: covered by define-issue-severity-levels (now the slot), plus the new severity-informs-priority and assign-higher-severity-when-unsure.
- Escalation path: covered by escalation-path-documented, escalate-critical-issues and the new escalation-level-set-by-severity.
- Resolution traceability: covered by resolved-issue-references-resolution, record-resolution-reason and link-fix-change-to-issue.

Recorded in `limitations`:
- PMBOK (pmi.org returned 403) and ISO 21502 could not be read.
- PRINCE2 comes only from prince2.wiki and ITIL 4 only from Atlassian's quotation, so both are scored as secondary.
- No source says a regression's severity is neither raised nor lowered by its being a regression.
- No source backs the reasons two rules give: that reporters inflate their own priority, and that duplicates are often filed again. The practices themselves are sourced.
- Escalation-path-documented rests on PRINCE2 alone, because GitLab leaves the method of escalation flexible.
