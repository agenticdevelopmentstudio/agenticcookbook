# Review: cookbook-formatting

## Findings

none

## Checked

- `what-a-reviewer-looks-for.md`, the `rdid`/`type`/`structure.kind` line now reads only "outside the team's settings"; the clause naming the examples' four `structure-kinds` values is gone.
- `what-a-reviewer-looks-for.md`, the `pattern` line now ends "an rdid pattern other than the team's `rdid-pattern`"; the concrete pattern clause is gone.
- No other reviewer-focus line names a slot value: a grep of the guideline's parts for `structure-kinds`, `rdid-pattern` and "four values" finds the values only in `examples.md` (stated as one team's setting) and the slot declarations in `slots.md`.
- `what-a-reviewer-looks-for.md`, the `"additionalProperties": false` line now flags an `allOf`-extended object closed with `additionalProperties` only "where `extended-objects-use-unevaluatedproperties` is taken", with no "no reason given" (SHOULD) treatment; it matches the rule's MAY in `rules.md`, "where taken" in `a-build-must-establish.md`, the MAY list in `a-complete-review-must-establish.md` and the MAY rationale.
- The lossless entries L3.1, L3.2 and L3.3 in diff-3.md record the two removals as `revised` with the slot claims and the MAY strength as their basis.

## Rulings

- R2.1: fixed — both added clauses were deleted as asked; the reviewer focus says "outside the team's settings" and "other than the team's `rdid-pattern`" and fixes no slot value.
- R2.2: fixed — the clause is limited to a schema that takes `extended-objects-use-unevaluatedproperties` and no longer demands a reason, so the reviewer focus matches the rule's MAY.

## Lint

/lint-artifact on cookbook/guidelines/cookbook/authoring/cookbook-formatting (cookr run from the adtoolkit rules-decide-phase-3 worktree): Pass 18, Warn 0, Fail 0. FM-01 to FM-13, GF-01 to GF-04 and the research check pass; `cookr validate` reports "Validation passed." for all 400 artifacts. Its one warning names five other guideline rules under `guidelines/implementing/` that cite prior text, not this artifact. RESULT: CLEAN.

lint: clean

verdict: pass
