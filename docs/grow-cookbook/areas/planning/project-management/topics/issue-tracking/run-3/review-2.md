# Review: issue-tracking

## Findings

none

## Checked

- diff-2.md changes only two lines, both in `rules.md`: **assign-higher-severity-when-unsure** and **communicate-resolution-to-stakeholders**. Nothing else changed this round. There is no disputes.md.
- **assign-higher-severity-when-unsure** now reads "An issue that falls between two severity levels SHOULD be given the higher one. (claim: higher-severity-when-unsure)". The unsupported "or meets the description of several" half is gone. The rule now matches the supported part of `higher-severity-when-unsure` (GitLab's "seems to fall between two severity labels"), and it stays at SHOULD, so the claim the second check refuted in part does not carry MUST. Its build-bar line (`a-build-must-establish.md`), the review bar, the reviewer focus, how-to step 4 in `triaging-a-new-issue.md` and the rationale all still say only "between two", so they match the rule.
- **communicate-resolution-to-stakeholders** now reads "Once an issue is resolved, the person who raised it MAY be told how it was resolved. (claims: tell-reporter-the-outcome, only-opener-closes)". The MAY wording about duplicates and declined work is gone. Telling a duplicate's reporter is now stated only at SHOULD, in **close-duplicates-linking-canonical**. Explaining a decline is now stated only at SHOULD, in **close-unplanned-work-definitively**. No act is now given both SHOULD and MAY. The citation is unchanged.
- The build-bar line for `communicate-resolution-to-stakeholders` ("where the project tells the person who raised an issue, each resolution is communicated to them") still matches the narrowed rule. Step 4 of `closing-an-issue.md` ("Tell its reporter how it was resolved, where the project does so") also matches. The build-bar lines for `close-duplicates-linking-canonical` ("its reporter told") and `close-unplanned-work-definitively` ("with an explanation") still carry those acts at their own rules.
- Both changed rules still end with exactly one citation, and every claim they cite exists in research.json.

## Rulings

- R1.1: fixed — the rule now covers only an issue that falls between two levels, as the supported part of `higher-severity-when-unsure` does. It stays at SHOULD.
- R1.2: fixed — "including why it was declined or which issue it duplicates" was removed from **communicate-resolution-to-stakeholders**. Duplicates and declined work are now stated once each, at SHOULD, in **close-duplicates-linking-canonical** and **close-unplanned-work-definitively**. The citation and the build-bar line still match.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking` (v1.0.3, guideline, checked against `guideline-formatting/rules.md`). cookr compiled the guideline to the scratchpad and did not modify the artifact.

- PASS: FM-01 through FM-13 and FM-11a. That covers the frontmatter, the UUID, the index entry, the type, the version, the license, the copyright, the dates, the summary, the H1 matching the title, the related UUIDs and links, a Change History of 4 rows with the newest first, and no placeholder text. The whole-repo `cookr validate` fails, but only on a `stale-exemption` row in a different artifact.
- PASS: GF-01 (summary statement), scope and conformance, GF-02 (roled parts), gf-named-rules (33 unique kebab-case rules), GF-03 (every rule uses an RFC keyword), slots (4 declared), and change history.
- WARN: one-requirement-per-rule. Six rules carry more than one RFC keyword: `issue-records-minimum-fields`, `defect-has-severity-every-issue-has-status`, `define-issue-severity-levels`, `severity-informs-priority`, `track-resolution-status` and `escalation-level-set-by-severity`.
- WARN: gf-rule-cites-research. The script flagged rules that cite with the singular `(claim: …)` form. This is a false positive: every flagged rule ends with a `(claim: …)` citation in `rules.md`.
- Summary: Pass 24 | Warn 2 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
