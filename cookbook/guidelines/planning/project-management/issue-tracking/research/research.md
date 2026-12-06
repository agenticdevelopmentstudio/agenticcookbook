# issue-tracking: research

Researched 2026-12-06 against base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`. This is a whole-topic re-run: the earlier research is replaced, and none of it is used as evidence. The scope is how a delivery team identifies, triages and tracks project issues to resolution. Production incidents belong to `shipping/incident-response` and security vulnerability triage to `reviewing/security/vulnerability-prioritization`. Claim records, their quotes and citations are in `research.json`.

Apple, Android and Windows have no bearing on this topic. Its platforms are the method owners (PRINCE2, ITIL 4, Scrum, Kanban) and the issue trackers (GitHub, Jira, Linear, Google Issue Tracker, Bugzilla).

## Best practices

- **Triage every new issue.** Triage reviews it and categorizes it by kind, owning area and priority or severity, so that it can be actioned. (`triage-identifies-categorizes-prioritizes`) This supports **identify-assess-severity-and-triage** at SHOULD.
- **Name who triages.** Each area has a named triage owner or a rotation of triagers. (`triage-has-named-owner`) This supports **triage-has-a-named-owner** at SHOULD.
- **Triage within a stated time, and mark issues awaiting triage.**
  - Mozilla assesses new bugs daily and triages them within one week. (`triage-within-time-bound`)
  - Kubernetes labels new issues `needs-triage`, and Mozilla leaves severity at its unset default until a triager sets it. (`untriaged-is-visible`)
  - The practice holds at SHOULD, but the one-week limit is Mozilla's alone. **triage-new-issues-promptly** therefore becomes the slot `triage-time-limit`, and its old value is recorded as `triage-new-issues-promptly-prior`.
- **Severity is impact, and every defect gets one.**
  - Severity describes how serious an issue is for users or for the project's objectives. (`severity-describes-impact`)
  - Mozilla and GitLab require a severity on every defect. (`triage-sets-severity-on-every-defect`)
  - Tasks and enhancements may carry none. (`task-may-have-no-severity`)
  - This supports **defect-has-severity-every-issue-has-status** at SHOULD.
  - It contradicts **issue-has-severity-and-status**, a MUST on severity for every issue. The sources support only the SHOULD rule's form: a status on every issue, and a severity on defects. That rule is recorded as `issue-has-severity-and-status-prior`.
- **The assessor sets severity, not the reporter.**
  - Mozilla says severity "should not be set by people filing bugs". (`severity-set-by-assessor`) This supports **severity-set-by-assessor-not-reporter** at SHOULD.
  - The rule also gives a reason, that reporters inflate their own priority. No source was found for that reason.
- **Explain every severity choice or change.** Mozilla requires a comment for a change; GitLab requires a note for every choice. (`severity-change-needs-rationale`) This supports **severity-change-needs-rationale** at MAY. The sources state it more strongly for their own projects.
- **Define a small severity scale described by impact.**
  - Mozilla (S1 to S4) and GitLab (severity 1 to 4) each describe four levels by user impact, data loss and whether a workaround exists. (`severity-levels-defined`)
  - Issue severity is kept apart from incident severity. (`issue-severity-apart-from-incident-severity`)
  - The practice holds at SHOULD, but the levels differ by project. PRINCE2 leaves the scale to each project.
  - **define-issue-severity-levels** therefore becomes the slot `issue-severity-scale`, recorded as `define-issue-severity-levels-prior`. No source says a regression's severity is neither raised nor lowered by its being a regression.
- **New: mark regressions explicitly.** Mozilla uses a "Regressed by" field and GCC marks regressions in the summary. (`regressions-marked-explicitly`) This is the new rule **mark-regressions-explicitly**, at SHOULD.
- **New: assign the higher severity when unsure.** GitLab assigns the higher level when an issue falls between two. (`higher-severity-when-unsure`) This is the new rule **assign-higher-severity-when-unsure**, at SHOULD, on a single source.
- **New: let severity inform priority.** Severity is an input to priority, and GitLab ties the allowed priorities to each severity. (`severity-informs-priority`) This is the new rule **severity-informs-priority**, at SHOULD.
- **Escalate the most severe issues at once and beyond the assignee.**
  - Mozilla gives S1 bugs "the full attention of anyone that can reasonably help". Kubernetes says "drop what you’re doing". (`escalate-critical-full-attention`)
  - Mozilla notifies Release Management and GitLab raises such issues to product or engineering managers. (`critical-notifies-beyond-assignee`)
  - This supports **escalate-critical-issues** at SHOULD.
- **Assign a critical issue within a stated time.**
  - Mozilla assigns S1 bugs within two business days. Linear and GitLab tie other times to priority or severity. (`escalate-critical-full-attention`, `linear-sla-by-priority`, `severity-sets-resolution-target`)
  - No value is shared, so **critical-issue-owned-or-escalated** becomes the slot `critical-issue-assignment-time`, recorded as `critical-issue-owned-or-escalated-prior`.
- **Escalate what stays open past an agreed point.** Mozilla reviews open S1 and S2 bugs at the end of a release cycle, and GitLab requires a justification past its target time. (`open-severe-issues-reviewed-past-limit`) This supports **escalate-unresolved-after-time-limit** at SHOULD.
- **Flag inactive issues.**
  - Kubernetes flags issues as stale after 90 days, and Mozilla reviews long-stalled bugs. (`stale-issues-flagged`)
  - The practice holds at MAY, but the age is not shared. **flag-stale-issues** becomes the slot `stale-issue-age`, recorded as `flag-stale-issues-prior`.
- **Close duplicates against the original, and tell the reporter.** (`close-duplicates-link-canonical`) This supports **close-duplicates-linking-canonical** at SHOULD. No source was found for the rule's reason, that important issues are often filed again.
- **New: close issues whose information requests go unanswered.**
  - Mozilla, Kubernetes and GCC each allow closing an issue as incomplete when its reporter does not answer. (`close-unanswered-info-requests`)
  - Their waits differ: none stated, 20 days, three months.
  - This is the new rule **close-unanswered-info-requests**, at MAY.

## Known solutions

- **Severity and priority are separate fields.**
  - Google Issue Tracker and Bugzilla each carry separate Priority and Severity fields. (`severity-separate-from-priority`)
  - Jira's default scheme has only priority, and its levels are described by impact. (`jira-priority-conflates-severity`)
  - This supports **severity-kept-apart-from-priority** at SHOULD.
- **Keep the priority scale small.**
  - Linear fixes priority at five values and refuses custom levels, because "Adding too many options makes it harder to set priority and leads to diminishing returns". (`linear-priority-five-levels`)
  - Jira and Mozilla also use five levels and GitLab four.
  - This supports **keep-priority-scale-small** at SHOULD.
- **Every issue has a status from a defined workflow.**
  - GitHub, Linear and Google Issue Tracker each move issues through defined statuses to a closed state. (`tracker-status-workflows`)
  - This supports **track-resolution-status** at SHOULD, together with the method owners' rules on active management below.
- **Trackers hold more than defects.** GitHub Issues track features and ideas, and Mozilla tracks enhancements and tasks. (`issue-tracks-more-than-bugs`) This supports **issue-covers-more-than-defects** at MAY.
- **The closing reason comes from a fixed set.** Jira, GitHub and Google each record why an issue closed: done or fixed, won't do or not planned, duplicate, not reproducible. (`resolution-reason-from-fixed-set`) This supports **record-resolution-reason** at SHOULD.
- **The fixing change is linked to the issue.** GitHub uses closing keywords in a pull request or commit. Jira uses the issue key in a commit, branch or pull request. (`link-fix-to-issue`) This supports **link-fix-change-to-issue** at SHOULD.
- **Someone verifies the fix.** Google Issue Tracker has a Verifier field and a Fixed (Verified) status. Bugzilla has a QA Contact who verifies the fix. (`verify-resolution`) This supports **verify-resolution-before-close** at SHOULD.
- **A duplicate is closed against its original.** GitHub's Duplicate status names the original, and Linear merges the duplicate into the canonical issue. (`tracker-duplicate-closes-to-original`)
- **Unplanned work is closed in its own state.** GitHub has "not planned", and Linear's Canceled status offers an explanatory comment. (`close-as-not-planned`) This supports **close-unplanned-work-definitively** at SHOULD.
- **Time limits and auto-close.**
  - Linear attaches time limits by priority and notifies people before and at a breach. (`linear-sla-by-priority`)
  - Linear and Kubernetes auto-close inactive issues after a configurable period. (`stale-auto-close`)
- **Closed issues stay searchable.** Linear keeps archived issues searchable and restorable. Jira's resolution field keeps closed issues out of "unresolved" reports. (`closed-issues-kept-searchable`) This supports **keep-closed-issues-as-history** at SHOULD.
- **Issues link to the records that raised them.**
  - GitHub mentions create references between issues and pull requests. A Jira Service Management problem links all its related incidents. (`references-between-records`)
  - Mozilla and GCC mark the regression a bug came from. (`regressions-marked-explicitly`)
  - This supports **link-issues-to-findings** at SHOULD. When the rule is rewritten, its wording should name the records that raised the issue in general, without a team's words.

## Platform guidelines

- **PRINCE2** (through prince2.wiki, a secondary summary; the manual is paywalled):
  - Any departure from the baselines is an issue, of five kinds including requests for change and off-specifications, and anyone may raise one. (`prince2-issue-broad`)
  - The issue register gives each issue a unique identifier and a status, and records the closure date. Decisions and actions are documented in it. (`prince2-issue-register`)
  - The register should be a shared tool. (`bug-database-everyone-uses`)
  - The severity and priority scales are each project's choice, with 1 to 5 or minor to critical as examples. (`prince2-severity-scale`)
  - Severity routes an issue to a named level of authority. (`prince2-severity-to-role`)
  - An issue is escalated to the level above only when it exceeds tolerance. (`prince2-manage-by-exception`)
  - The issue management approach, its procedures and scales are decided during initiation. (`escalation-procedure-documented`) This supports **escalation-path-documented** at SHOULD, on this one secondary source.
  - The recommendation, its rationale and the decision are recorded in the register for later review. (`prince2-decision-rationale-recorded`)
- **New: route escalation by severity to a named level.** PRINCE2's severity-to-role mapping and tolerance rule agree with Mozilla's and GitLab's escalation to release and product management. (`prince2-severity-to-role`, `prince2-manage-by-exception`, `critical-notifies-beyond-assignee`) This is the new rule **escalation-level-set-by-severity**, at SHOULD. It answers to whom a critical issue is escalated.
- **ITIL 4** (through Atlassian's quotation): a problem analysed but not yet resolved is a known error, with a documented root cause and workaround. Jira offers Known error as a resolution. (`itil-known-error`) This supports the known-error example in **record-resolution-reason**.
- **Jira's resolution field.** An issue counts as resolved only when its Resolution is set, so closure should prompt for one. (`jira-resolution-field-unresolved`) Together with PRINCE2's register this supports **resolved-issue-references-resolution** at SHOULD.
- **Scrum Guide.** Impediments are surfaced at the Daily Scrum and the Scrum Master causes their removal. (`scrum-impediments-removed`)
- **Kanban Guide.** Items "must be managed actively": kept from ageing, unblocked and reviewed regularly. (`kanban-active-management`) Both guides support the active management in **track-resolution-status**.
- **PMBOK and ISO 21502** could not be read, so neither is cited.

## The expert's view

- **One tracker that everyone uses.**
  - "For the bug database to work, everybody needs to use it". When filing is too much work, people go around it. (`bug-database-everyone-uses`)
  - Avoid adding fields: they make filing harder for little return. (`avoid-extra-fields`)
  - These support **one-tracker-everyone-uses** at SHOULD and back **keep-priority-scale-small**.
- **What a defect report needs.**
  - Steps to reproduce, what was expected and what was seen instead. Mozilla's triagers ask the reporter for missing steps. (`spolsky-three-things`)
  - With PRINCE2's identifier and status, a single owner and the trackers' statuses, this supports **issue-records-minimum-fields** at SHOULD. (`prince2-issue-register`, `issue-has-one-owner`, `tracker-status-workflows`)
- **One owner at a time.** "every bug needs to be assigned to exactly one person at all times, until it is closed". Google Issue Tracker carries a single assignee. (`issue-has-one-owner`) This supports **every-issue-has-one-owner** at SHOULD.
- **The reporter confirms the fix.** A resolved bug goes back to the person who opened it, and only that person closes it. (`only-opener-closes`) This backs **verify-resolution-before-close**.
- **Tell the reporter the outcome.**
  - Explain why a contribution is declined, and let the reporter know about a duplicate. (`tell-reporter-the-outcome`, `only-opener-closes`)
  - This supports **communicate-resolution-to-stakeholders** at MAY. The sources speak of the reporter, not of wider stakeholders.
- **Close what you will not do.** Leaving unwanted issues open out of guilt makes the project "stressful and intimidating". Close them, or resolve them as WONTFIX. (`close-unwanted-honestly`)
- **Review open issues regularly.** Regular review "often gets neglected when project managers get busy". Keep issues moving and review high-priority bugs frequently. (`review-issues-regularly`)
- **Learn from what is closed.** Capture lessons from resolved issues, and hand the register over at project end. (`lessons-from-resolved-issues`)
- **Do not hide significant issues.** Raise them to the people steering the project. (`transparent-with-significant-issues`)
- **What teams get wrong.**
  - They let filing grow heavy, so people go around the tracker.
  - They put impact and schedule in one field, as Jira's default priority does.
  - They close issues without a resolution, so the issues read as unresolved.
  - They leave unwanted work open instead of closing it.
  - (`bug-database-everyone-uses`, `jira-priority-conflates-severity`, `jira-resolution-field-unresolved`, `close-unwanted-honestly`)
