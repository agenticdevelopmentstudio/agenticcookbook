# Review: exploratory-testing-charters

## Findings

none

## Checked

- `rules.md`, `finding-gives-steps-to-reproduce`: it now reads "A finding SHOULD give the steps that led to the problem, unless they are obvious, …". It follows `bp-rst-steps-if-not-obvious` ("Provide steps to reproduce if those steps are not obvious.") at SHOULD, and keeps its citation list unchanged. Every cited claim exists in research.json.
- `a-build-must-establish.md`: the line for `finding-gives-steps-to-reproduce` now limits the check to "each finding whose steps are not obvious", which matches the rule.
- `running-a-chartered-session.md`, step 8: "the steps and data, where they are not obvious" carries the same condition.
- `what-a-reviewer-looks-for.md`, Findings bullet: "steps, where they are not obvious, too thin for someone else to reproduce" carries the condition.
- `intro.md`, summary paragraph: "the steps unless obvious" matches the rule. The scope and conformance paragraph did not change.
- No other line about reproduction steps drops the condition. `session-sheet-records-steps-and-discoveries`, `record-sessions-with-a-session-tool`, `repeatability-states-retry` and `occasional-finding-carries-more-information` concern other practices. The example finding gives its steps, which is allowed. `rationale.md` describes ISTQB's guidance and does not state the rule.
- The changed text adds no MUST, no new rule, no slot value and no `-prior` citation. The only `-prior` match in `rules.md` is the claim `ks-lyndsay-duration-time-prepared`, which is not a prior claim.
- The frontmatter `summary` still describes the guideline and is 160 characters or fewer.

## Rulings

- R1.1: fixed — the rule now carries the "unless they are obvious" carve-out from `bp-rst-steps-if-not-obvious`, and the build-bar line, step 8, the reviewer Findings bullet and the intro carry the same condition.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters` (guideline, compliance `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`): shared checks FM-01 to FM-13 all PASS, and guideline checks GF-01 to GF-04, scope and conformance, roled parts and slots all PASS. `cookr validate` passes its structural checks (index entry, roles, build-bar citations, all 401 source folders compile). It reports a repo-wide "36 rule(s) still citing the cookbook's old text". None of those is in this artifact, because no rule here cites a `-prior` claim.
Pass: 21 | Warn: 0 | Fail: 0. RESULT: CLEAN.
lint: clean

verdict: pass
