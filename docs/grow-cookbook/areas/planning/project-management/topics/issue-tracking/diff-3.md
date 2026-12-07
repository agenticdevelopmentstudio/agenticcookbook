--- draft-2.md
+++ draft.md
@@ -96,7 +96,7 @@
 - **identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: reviewed, categorized by kind, owning area and priority, given a severity assessed by its impact when it is a defect, and organized to be actioned by its own area or another (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect)
 - **triage-has-a-named-owner**: Someone SHOULD be explicitly responsible for triaging new issues in each area, a named triage owner or a rotation of triagers, so that every incoming issue has someone who handles it (claim: triage-has-named-owner)
 - **triage-new-issues-promptly**: A new issue SHOULD be triaged, or be under active investigation, within the team's `triage-time-limit`, and until then be visibly marked as awaiting triage, by a label or by an unset default value that triagers look for (claims: triage-within-time-bound, untriaged-is-visible)
-- **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner once it is triaged, and stay owned by one person at all times until it is closed (claims: issue-has-one-owner, triage-has-named-owner)
+- **every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner, and stay owned by one person at all times until it is closed (claim: issue-has-one-owner)
 
 ### Severity
 
@@ -237,7 +237,7 @@
 - `identify-assess-severity-and-triage`: every new issue is categorized, assessed for severity by impact when it is a defect, prioritized and organized to be actioned.
 - `triage-has-a-named-owner`: a named person or rotation is responsible for triaging new issues.
 - `triage-new-issues-promptly`: new issues are triaged within the team's `triage-time-limit` and marked as awaiting triage until then.
-- `every-issue-has-one-owner`: every triaged issue has exactly one owner until it closes.
+- `every-issue-has-one-owner`: every issue has exactly one owner until it closes.
 - `severity-kept-apart-from-priority`: severity and priority are separate fields.
 - `define-issue-severity-levels`: issue severity is graded on the team's `issue-severity-scale`, leveled by impact and apart from incident severity.
 - `severity-set-by-assessor-not-reporter`: severity is set by whoever assesses the issue, not its reporter.
