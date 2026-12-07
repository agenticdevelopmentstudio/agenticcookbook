--- draft-1.md
+++ draft.md
@@ -90,7 +90,7 @@
 - **define-issue-severity-levels**: A project SHOULD define its severity scale, the team's `issue-severity-scale`, as a small set of levels, each described by user impact, data loss and whether a workaround exists, and SHOULD define it apart from the severity of production incidents. (claims: severity-levels-defined, prince2-severity-scale, issue-severity-apart-from-incident-severity)
 - **severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by the triagers and engineers who assess the issue, not by the person who filed it. (claim: severity-set-by-assessor)
 - **severity-change-needs-rationale**: A project MAY require each change to an issue's severity to carry a comment giving the reason for it. (claim: severity-change-needs-rationale)
-- **assign-higher-severity-when-unsure**: An issue that falls between two severity levels, or meets the description of several, SHOULD be given the higher one. (claim: higher-severity-when-unsure)
+- **assign-higher-severity-when-unsure**: An issue that falls between two severity levels SHOULD be given the higher one. (claim: higher-severity-when-unsure)
 - **severity-informs-priority**: An issue's severity SHOULD be an input to its priority, and a project MAY tie the priorities it allows to each severity. (claim: severity-informs-priority)
 - **mark-regressions-explicitly**: A regression SHOULD be marked as one, in its own field or in its summary, apart from its severity. (claim: regressions-marked-explicitly)
 
@@ -110,7 +110,7 @@
 - **record-resolution-reason**: A closed issue SHOULD record why it closed as one reason from a fixed set, such as fixed, won't fix, duplicate, cannot reproduce, by design or, for an ITIL problem with a documented root cause and workaround, known error. (claims: resolution-reason-from-fixed-set, itil-known-error)
 - **link-fix-change-to-issue**: The change that fixes an issue SHOULD be linked to the issue, as a GitHub pull request or commit with a closing keyword, or a Jira commit, branch or pull request carrying the issue key, does. (claim: link-fix-to-issue)
 - **verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter or a named verifier, before the issue is closed. (claims: verify-resolution, only-opener-closes)
-- **communicate-resolution-to-stakeholders**: Once an issue is resolved, the person who raised it MAY be told how it was resolved, including why it was declined or which issue it duplicates. (claims: tell-reporter-the-outcome, only-opener-closes)
+- **communicate-resolution-to-stakeholders**: Once an issue is resolved, the person who raised it MAY be told how it was resolved. (claims: tell-reporter-the-outcome, only-opener-closes)
 
 ### Closing without a fix
 
