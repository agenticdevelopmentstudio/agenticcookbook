# Review: issue-tracking

## Findings

- `rules.md`, `every-issue-has-one-owner`, and its line in `a-build-must-establish.md`: this round narrowed the rule to issues that have been triaged. Instances: (1) the rule now says "assigned to exactly one owner once it is triaged" and cites `triage-has-named-owner`; (2) the build bar now says "every triaged issue has exactly one owner until it closes". The cited claim `issue-has-one-owner` says the opposite: "every bug needs to be assigned to exactly one person at all times, until it is closed". `triage-has-named-owner` is about who triages, not about an issue's owner, so it does not support the narrowing. `rationale.md` paragraph 5 still names "assigned the one owner once the issue is triaged" as the earlier text that Spolsky's "at all times" replaced, so the change puts back the prior wording and makes the rationale false of the rule. It also disagrees with the review parts ("An issue with no owner…"). Fix: restore "Each issue SHOULD be assigned to exactly one owner, and stay owned by one person at all times until it is closed (claim: issue-has-one-owner)", and in the build bar "every issue has exactly one owner until it closes".

## Checked

- R1.1: the review focus no longer judges severity by regression. Its added clause, "a regression shown only through its severity rather than marked as one apart from it", follows `regressions-marked-explicitly`. Step 4 of the triage how-to no longer assesses severity "whether or not it is a regression". It records regression apart from severity, in its own field.
- R1.2: the closing how-to's step 1 confirms the fix "by the reporter or a named verifier", and step 4 tells "its reporter". Both match `verify-resolution-before-close` and `communicate-resolution-to-stakeholders`.
- R1.3: the review bar says "escalated for review or its staying open justified", and the review focus says "neither escalated nor justified". Both match `escalate-unresolved-after-time-limit` and the claim `open-severe-issues-reviewed-past-limit`.
- R1.4: the rationale says "`issue-has-severity-and-status`, a MUST, is replaced by `defect-has-severity-every-issue-has-status` at SHOULD".
- R1.5: the rule is renamed `link-issues-to-related-records` in `rules.md` and in the build bar. renames.json and artifact.json `rule_aliases` both map `link-issues-to-findings` to it, and the rationale's "no longer uses that term, in its name or its text" is true.
- R1.6: Examples marks Atlassian's three levels as the earlier research's. Rationale paragraph 1 now says Mozilla and Linear, with Chromium marked as the earlier research's. Paragraph 2 marks GitHub's lack of fields, Linear's lack of severity and Atlassian's three levels as the earlier research's. Paragraph 4 now says Jira, GitHub and Google Issue Tracker, with FogBugz marked as the earlier research's.
- `severity-change-needs-rationale`, reworded to cover "each change … and each first choice", follows `severity-change-needs-rationale` (Mozilla's change and GitLab's choice) and stays at MAY.
- `escalation-path-documented`, reworded to "agree on its escalation process … and write it down when the project starts", stays within `escalation-procedure-documented` and `prince2-severity-to-role` at SHOULD.
- `escalate-unresolved-after-time-limit` ("after an agreed point") is unchanged in substance and still matches its build-bar line.
- `cookr roles check` is ok and builds all four skills.

## Rulings

- R1.1: fixed — the regression-based severity judgment is gone from the review focus and from triage step 4. Regression is now recorded apart from severity, as `mark-regressions-explicitly` asks.
- R1.2: fixed — closing steps 1 and 4 now name the reporter or a named verifier, and the reporter.
- R1.3: fixed — both review parts now accept "escalated or justified".
- R1.4: fixed — the rationale names `issue-has-severity-and-status` as the rule that was replaced.
- R1.5: fixed — the rule is renamed `link-issues-to-related-records` in rules.md, the build bar, renames.json and rule_aliases, and the rationale is true of the new name.
- R1.6: fixed — every listed item is restated from the claims or marked as the earlier research's.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking` (type guideline, checked against guideline-formatting):

- FM-01 to FM-13 PASS: the frontmatter, the index entry, `cookr validate` (clean for this artifact), the H1, Change History, and no placeholders.
- GF-01 to GF-04 PASS.
- These also PASS: gf-summary-statement, guideline-defines-scope, scope-at-beginning, conformance-statement, gf-roled-parts, declare-values-left-to-implementer, informative-part-says-so, gf-named-rules, stable-rule-identifiers (rule_aliases are kept for the two renamed rules), gf-rule-cites-research and gf-change-history.
- WARN one-requirement-per-rule: `issue-records-minimum-fields`, `defect-has-severity-every-issue-has-status` and `escalation-path-documented` each bundle more than one requirement.
- WARN keep-rule-lists-short: the build bar has 33 items and the review focus has 11.
- WARN rule-in-standardized-form: `defect-has-severity-every-issue-has-status` uses a lowercase "may".
- WARN conv-rationale-to-references: some rules name their sources in the rule text.

Pass: 17 | Warn: 4 | Fail: 0. RESULT: CLEAN.

lint: clean

verdict: fail
