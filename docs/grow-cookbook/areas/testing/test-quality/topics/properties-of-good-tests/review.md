# Review: properties-of-good-tests

## Findings

none

## Checked

- `rules.md`: `check-composability-with-subset-runs` is renamed `check-isolation-with-subset-runs`, with the rule text and citations unchanged. The rename is also made in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`. No file of the guideline outside `versions/` still has the old name.
- `rules.md`: `pass-clock-and-random-values-in` is gone. Its only claim, `beck-unit-tests-deterministic-inject-clock`, is now cited by `should-be-deterministic`, so the claim still has a rule. Its lines are removed from all three bar/look-for parts. `should-be-deterministic` stays at SHOULD, the same as that claim's "should".
- `renames.json` and `artifact.json` `rule_aliases` both map `check-composability-with-subset-runs` to `check-isolation-with-subset-runs`, and `pass-clock-and-random-values-in` to `should-be-deterministic`.
- `keeping-the-properties.md`, item 2: the new link to flaky-test-prevention (05d00147-…) resolves. `should-not-rely-on-system-clock` and `seed-random-values-reproducibly` are both named rules in that sibling's `rules.md`. The item says it is informative and so matches the intro's scope statement.
- `rationale.md`, the speed paragraph: the FIRST figures (a half-second or quarter-second is "painfully slow", a second or more "impossibly slow") match the second-check basis of `first-fast`. Bazel's 60/300/900-second default timeouts by size match `bazel-large-timeout`. Microsoft's milliseconds match `dotnet-fast-milliseconds`. "Beck … quickly" with no figure matches `beck-fast`, and Google sizing tests by how they run matches `google-small-tests-single-process`. "Neither with a figure" is gone, and the conclusion that the budget is a slot (`test-speed-budget`) still follows.
- `rationale.md`: it now says "eight other properties" and names all eight. Speed is no longer among the properties called "supported as written". `keep-logic-out-of-tests` and `do-not-equate-coverage-with-predictiveness` are moved into their own paragraph as new rules.
- `keeping-the-properties.md`, the runner table: the Seed column now says "none named" for Go, Vitest and pytest and "a seed" for Jest. The JUnit cell, "the orderer's configured seed", is still supported by `junit-random-orderer-seed`. The table now agrees with `reproduce-shuffled-runs-from-seed` and with the rationale ("JUnit's and Jest's shuffles take a seed").
- R1.6 appears in flaky-test-prevention's `write-brief.md` under `## From properties-of-good-tests's review`, as the routing requires for a sibling that has not passed stage 4.
- Frontmatter: the `summary` (under 160 characters) still describes the text after this round's changes. `related` still includes flaky-test-prevention, and `tags` and `platforms` are unaffected by the changes.

## Rulings

- R1.1: fixed — renamed to `check-isolation-with-subset-runs` in `rules.md` and its three bar/look-for lines, and recorded in `renames.json` and `rule_aliases`.
- R1.2: fixed — the rule is dropped and its claim moved to `should-be-deterministic`. How-to item 2 now points to the sibling's `should-not-rely-on-system-clock` and `seed-random-values-reproducibly`. Its bar/look-for lines are removed and the rename is recorded in both places.
- R1.3: fixed — the speed paragraph now says the sources give different figures or none, and it gives each source's figure. These figures agree with `first-fast` (second check), `dotnet-fast-milliseconds`, `bazel-large-timeout`, `beck-fast` and `google-small-tests-single-process`.
- R1.4: fixed — the paragraph now says "eight" and names the eight properties, and a separate paragraph introduces the two new rules.
- R1.5: fixed — the Seed cells now read "none named" for Go, Vitest and pytest and "a seed" for Jest, which matches `jest-randomize`.
- R1.6: routed — this belongs to sibling `adc.guideline.testing.flaky-test-prevention` and is recorded in its `write-brief.md` under `## From properties-of-good-tests's review` (that sibling has not passed stage 4).

## Lint

/lint-artifact on `cookbook/guidelines/testing/properties-of-good-tests` (guideline, v1.1.0): Pass 38 | Warn 6 | Fail 0. RESULT: CLEAN.

- FM-01 to FM-13 pass. `cookr validate` passes, and every link resolves.
- Every guideline-formatting check passes: roled parts, named rules, RFC keywords, slot declared and named (`test-speed-budget`), `rule_aliases` for renamed rules, every rule citing research, `research/` present, and Change History.
- WARN summary-leads-with-most-important / gf-rfc-keywords: the intro's last summary sentence uses a lowercase "should exhibit".
- WARN rule-in-standardized-form: several property rules open with a bolded property name rather than the plain form "subject SHOULD action".
- WARN no-subjective-terms / rules-are-verifiable: `should-be-writable`, `should-be-readable` and `should-make-vectors-readable`.
- WARN keep-rule-lists-short: the look-for and the two bar lists hold 25 items each.
- WARN range-for-left-values: `test-speed-budget` gives examples but no range.
- WARN released-versions-immutable / change-history-entry-per-version: not checked against `versions/`.

lint: clean

verdict: pass
