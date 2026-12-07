# Review: issue-tracking

## Findings

none

## Checked

- `rules.md`, `every-issue-has-one-owner`: it now reads "Each issue SHOULD be assigned to exactly one owner, and stay owned by one person at all times until it is closed (claim: issue-has-one-owner)". That is the fix R2.1 asked for, and it follows the claim's quote "every bug needs to be assigned to exactly one person at all times, until it is closed" at SHOULD.
- The citation of `triage-has-named-owner` has been removed from `every-issue-has-one-owner`. `issue-has-one-owner` exists in research.json.
- `a-build-must-establish.md`: the line for `every-issue-has-one-owner` now reads "every issue has exactly one owner until it closes", the wording R2.1 asked for.
- `rationale.md` paragraph 5 says the earlier text assigned the owner once the issue was triaged and that Spolsky asks for an owner at all times. That is now true of the rule.
- The review parts match the rule. "An issue with no owner or more than one" appears in `what-a-reviewer-looks-for.md`, and "has exactly one owner" appears in `a-complete-review-must-establish.md`.
- `triaging-a-new-issue.md` step 5 ("Assign it to one owner") and `intro.md` do not conflict with the restored rule.
- diff-3.md changes only these two lines, so no other text is open to new findings this round.

## Rulings

- R2.1: fixed — the rule and its build-bar line now say "at all times until it is closed" and "every issue has exactly one owner until it closes", and they cite only `issue-has-one-owner`. The rationale and the review parts agree with them.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking`: Pass 28, Warn 5, Fail 0. RESULT: CLEAN.
- WARN GF-04: there is no `## Compliance` section. The guideline uses the review-bar and build-bar parts instead.
- WARN one-requirement-per-rule: some rules join several requirements, for example `issue-records-minimum-fields`, `escalation-path-documented` and `identify-assess-severity-and-triage`.
- WARN no-subjective-terms: "light enough" and "actively managed" are vague. "promptly" is acceptable because the `triage-time-limit` slot anchors it.
- WARN change-history-explains-changes: the 1.0.2 entry mentions "specialist finding", which the text no longer uses. History is left for stage 5's bump.
- WARN gf-change-history: every version has the same date. History is left for stage 5's bump.

lint: clean

verdict: pass
