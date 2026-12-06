## task-may-have-no-severity
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Mozilla's triage policy has the passage word for word. It also tells triagers to set Severity N/A on tasks and enhancements, which then drop out of triage queries.

## triage-sets-severity-on-every-defect
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Each source holds one segment of the quote: Mozilla the first ("every defect ... severity has been defined"), GitLab the second (severity labels for type::bug and type::maintenance).

## tracker-status-workflows
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: GitHub, Linear and Google each hold one segment. GitHub's issue statuses are marked "public preview" on that page.

## triage-within-time-bound
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in Mozilla's "Triage for Bugzilla" and matches the claim exactly.

## untriaged-is-visible
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Kubernetes holds the needs-triage label segment, and Mozilla's BMO BugFields page holds the "--" default-severity segment.

## severity-levels-defined
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The BMO page has the S1 to S4 definitions verbatim. GitLab has "Broken feature with no workaround or any data-loss." and its own severity::1 to 4 scale.

## prince2-severity-scale
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The prince2.wiki issues page holds the 1-to-5 example, and its issue-register page holds the issue-management-approach sentence. Both are secondary sources for PRINCE2.

## issue-severity-apart-from-incident-severity
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences sit together in GitLab's Severity section.

## stale-issues-flagged
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Kubernetes adds lifecycle/stale after 90 days and later auto-closes. Mozilla only says stalled bugs "should be reviewed, and closed if necessary"; it sets no flag, so the flagging rests on Kubernetes alone.

## stale-auto-close
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Linear's auto-close is an opt-in team setting ("When enabled"). The Kubernetes bot closes an issue after the stale label if no one acts.

## escalate-critical-full-attention
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Mozilla holds the S1 segment (assigned within 2 business days). Kubernetes holds the priority/critical-urgent "drop what you're doing" segment.

## linear-sla-by-priority
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: These are Linear's "Default SLAs", which apply when SLAs are enabled and can be edited. Both quoted sentences are verbatim on the page.

## severity-sets-resolution-target
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote says only that severity "helps us define a completion time"; it holds none of the claim's specific targets. Those targets are in the page's SLO table, which the quote leaves out: severity::1 infradev is 1 week, and severity::1 type::bug is "The current release + next available deployment to GitLab.com (within 30 days)".
- correction: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST

## regressions-marked-explicitly
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Mozilla's BMO page uses a separate "Regressed by" field. GCC marks regressions in the summary line ("[branches-to-fix regression] rest-of-summary").

## higher-severity-when-unsure
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: GitLab says only "If a issue seems to fall between two severity labels, assign it to the higher severity label." No text near that sentence covers an issue that "meets several" levels, so that part of the claim is unsupported.
- correction: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST

## severity-informs-priority
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: BMO says severity is "used as input for the priority of the bug". GitLab gives tables of allowed and disallowed priorities for each severity (for MR UX bugs and blocked tests).

## prince2-severity-to-role
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The prince2.wiki issues page has the minor-to-critical role mapping verbatim. It is a secondary source for PRINCE2.

## critical-notifies-beyond-assignee
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Mozilla holds the "notify Release Management" segment. GitLab holds the "escalated to a product or engineering manager" triage question.

## prince2-manage-by-exception
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are verbatim on the prince2.wiki manage-by-exception page, a secondary source for PRINCE2.

## close-unanswered-info-requests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: Each source holds one segment: Mozilla's RESOLVED as INCOMPLETE (no wait stated), Kubernetes' 20 days, and GCC's three months for WAITING bugs.

## spolsky-three-things
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Spolsky's essay has "Every good bug report needs exactly three things..." verbatim. Mozilla holds the needinfo-for-steps segment, which applies to UNCONFIRMED bugs.
