# Review: flaky-test-prevention

## Findings

none

## Checked

- `intro.md`, second paragraph (changed this round): "names … only as causes" now covers only shared mutable state and order dependence, and the isolation and order-independence rules. The paragraph then says the guideline keeps `run-tests-in-random-order` at the optional strength (may) because this topic's research also asks for the seed to be reported or set. It no longer contradicts the rule.
- `rules.md`, the paragraph under **Isolation and order** (changed this round): "does not restate" is now limited to the isolation and order-independence rules. The paragraph names the shuffled-run rule that is kept and cites the sibling's `check-order-independence-with-shuffled-runs` and `reproduce-shuffled-runs-from-seed`. Both exist in properties-of-good-tests `rules.md` at MAY, so the strength stated here is right.
- `run-tests-in-random-order` is still at MAY. That is the lower strength of the overlapping rules, so the merge is not stronger than the weaker one. Its claims `random-order-exposes-dependencies`, `random-order-with-reported-seed` and `order-dependency-share` all exist in research.json.
- `rationale.md`'s **Isolation and order** bullet agrees with the new intro and rules text, so the parts are consistent.
- The lower-case "optional strength (may)" in prose is deliberate. `cookr roles check` reports ok with 15 rules and no findings, so the prose does not read as an unnamed rule.
- No other text changed this round (diff-3.md touches only these two paragraphs), and there is no disputes.md.

## Rulings

- R2.1: fixed — both `intro.md` and the `rules.md` **Isolation and order** paragraph now limit "not restated" to isolation and order independence. Both say the guideline keeps `run-tests-in-random-order` at the sibling's MAY because this topic's research also asks for the seed, which matches `rationale.md`.

## Lint

/lint-artifact on cookbook/guidelines/testing/flaky-test-prevention (guideline): Pass 31, Warn 3, Fail 0. `cookr validate` passed. The warnings, none of them errors:
- keep-rule-lists-short: the "Isolation and order" list holds one rule.
- scope-at-beginning: the scope statement is the second intro paragraph, after a long summary.
- rule-in-standardized-form: `should-quarantine-flaky-tests-immediately` and `should-not-rely-on-system-clock` are phrased more loosely than the "A test SHOULD …" form.
RESULT: CLEAN — artifact passes all checks.
lint: clean

verdict: pass
