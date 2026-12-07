# Review: ingredient-formatting

## Findings

none

## Checked

- **Citations.** Script check over `rules.md` (66 rules): every rule ends with its citation, and every cited claim exists in `research/research.json`. Every cited claim is named by some verdict, and no rule cites a `-prior` claim.
- **Coverage.** Every `supported` or `new` verdict has a rule, or is absorbed into a survivor recorded in `renames.json`: `states-include-hover-and-selected`, `accessibility-min-target-size`, `accessibility-not-applicable-stated` and `tmpl-platform-notes-platforms`.
- **`renames.json` and `artifact.json`.** `renames.json` (8 entries) equals `artifact.json` `rule_aliases`. `tmpl-analytics-events` now maps to `analytics-event-names-default-to-platform-limits` (SHOULD), so no base SHOULD rule is merged into the MUST survivor.
- **The new SHOULD rule.** `analytics-event-names-default-to-platform-limits` is SHOULD, below the MUST the claims support, and it follows from research.md. research.md says `tmpl-analytics-events` is contradicted because the template's dotted names are invalid on Firebase, and the author changes them to an underscore form. That is the default this rule sets for names whose platform is not named.
- **No overlap between the two analytics rules.** The MUST rule (events sent to Firebase or GA) is the narrower carve-out. Where both rules could apply, it binds, so the two rules are not an unmerged overlap.
- **Complete-review lists.** The MUST, SHOULD and MAY lists in `a-complete-review-must-establish.md` each match the keyword of every rule they name. No rule is missing from its level's list.
- **References.** `meta.references` and `references.md` match, with 44 entries each. Each entry is the citation URL of a claim that some rule cites, so the References intro ("every source listed here is one") is true. The removed "Informative references" heading leaves nothing orphaned.
- **Frontmatter.** `summary` is 159 characters and describes the new text. `tags` and `related` are unchanged and still fit. `platforms` is empty, which is right for an authoring guideline.
- **Other changed text.**
  - The new `what-a-reviewer-looks-for.md` bullet ("An H1 that is not the same text as the frontmatter `title`") matches `if-title-heading`.
  - The how-to Privacy example now credits `respec-privsec-none-example`, whose quote is "This specification introduces no new privacy or security concerns".
  - The Logging how-to line no longer leans on the removed Apple `Logger` reference.
  - No dotted analytics event name (`component_name.`) remains in any part.

## Rulings

- R1.1: fixed — all four rules are now SHOULD in `rules.md`, and all four sit on the SHOULD line of `a-complete-review-must-establish.md`. The "Contrast in every state", "Tests from requirements" and "Three outcomes" rationale bullets now give the SHOULD reasons and no longer say "hence MUST".
- R1.2: fixed — `test-vectors-table` now asks only for each vector's input and expected outcome, citing only `act-example-input-expected`. The matching `a-build-must-establish.md` line was cut the same way.
- R1.3: fixed — `analytics-event-names-fit-platform-limits` is now MUST and scoped to events sent to Firebase Analytics or Google Analytics, with 1 to 40 letters, digits or underscores, starting with a letter. It is on the MUST line, and `rationale.md`, `what-a-reviewer-looks-for.md` and `a-build-must-establish.md` match. The base SHOULD content of `tmpl-analytics-events` went to a separate SHOULD rule, as the orchestrator's step-7 note directed, so the merge sits no higher than the weaker rule.
- R1.4: fixed — "latest first" now matches `change-history-latest-first`. `type: ingredient` is gone from the reviewer list. "hover and selected among them where they apply" is dropped. "and why" is dropped, and the Accessibility line asks only for a line saying accessibility is out of scope.
- R1.5: fixed — the Privacy example credits ReSpec (`respec-privsec-none-example`), and the GOV.UK clause is dropped. "and why" is gone from all three places. The `type: ingredient` / JSON Schema `const` tool-table row is removed.
- R1.6: fixed — all 11 listed sources are gone from both `references.md` and `artifact.json` `meta.references`. The 44 that remain all trace to claims that rules cite.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/ingredient-formatting` (guideline, v1.0.1), using `cookr validate` on the compiled doc:
- Result: Pass 27 | Warn 2 | Fail 0. RESULT: CLEAN.
- `cookr validate` reports nothing for this artifact. It fails overall only on `rule-cites-nothing` errors in other artifacts, under `guidelines/testing`.
- WARN: `released-version-immutable` is listed as a MUST rule, and its text in `rules.md` is MUST NOT. The names match, so this is not a defect.
- WARN: `examples.md` has a `## Privacy` H2 that compiles to a top-level section between Examples and What a reviewer looks for. That text did not change this round.

lint: clean

verdict: pass
