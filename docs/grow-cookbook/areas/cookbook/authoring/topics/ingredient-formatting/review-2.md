# Review: ingredient-formatting

## Findings

none

## Checked

- `rules.md` `if-change-history` (line 96) now reads "An ingredient SHOULD end with a Change History that records a version for each merged change." The "marked non-normative" clause is gone. It still cites act-change-history-non-normative, curtis-versions-per-merge and hig-change-log, and each of them supports carrying a closing change history at SHOULD.
- `a-build-must-establish.md` line 84 now reads "a closing Change History records a version per merged change". No build or reviewer line still requires the Change History to be labelled non-normative.
- `a-complete-review-must-establish.md` lists `if-change-history` by name only, so it carries no labelling clause.
- Labelling the Change History non-normative is now left to `informative-sections-labelled` alone, at MAY. That rule cites respec-informative-class and act-change-history-non-normative, matching research.md's "supports `informative-sections-labelled` at MAY".
- `rationale.md` line 25 says the ACT Rules Format marks its change history non-normative. That is an informative description of the source, not a requirement, so the rationale stays consistent with the rule.
- `what-a-reviewer-looks-for.md` line 18, the new line, matches its three rules:
  - `assumptions-and-limitations-stated` asks for "known assumptions, limitations and exceptions, and its known issues".
  - `out-of-scope-cases-stated` asks the ingredient to "state what is out of its scope".
  - `if-edge-cases` asks for "an Edge Cases section that defines how errors are handled".
- The new reviewer line places only the error handling in Edge Cases. That matches the accepted disputes L2.5 and L2.25, under which the scope and assumptions claims name no section.
- The new reviewer line keeps each rule at its own strength. The SHOULD rules and the MUST rule are each named as a reviewer check, and none is raised.
- The diff changes only these three lines. No other text changed this round, and no cited claim was found to be stated wrongly.

## Rulings

- R1.1: fixed — "marked non-normative" was removed from `if-change-history` in rules.md and from its build line in a-build-must-establish.md. The labelling is left to `informative-sections-labelled` at MAY.
- R1.2: fixed — the reviewer line was reworded as the finding proposed. Assumptions, limitations, exceptions, known issues and the scope are no longer tied to the Edge Cases section, and the error handling that `if-edge-cases` asks of that section is added.

## Lint

/lint-artifact on cookbook/guidelines/cookbook/authoring/ingredient-formatting: CLEAN. Pass 22, Warn 0, Fail 0.
- Every shared frontmatter check FM-01 to FM-13 passed, and `cookr validate` printed "Validation passed".
- Every guideline check GF-01 to GF-04 passed.
- Every part has a role, and every rule has a kebab-case name and cites its claims.
- The slots are declared, and each reference is marked normative or informative.

lint: clean

verdict: pass
