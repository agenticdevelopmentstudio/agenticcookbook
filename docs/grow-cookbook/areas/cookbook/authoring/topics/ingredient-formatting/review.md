# Review: ingredient-formatting

## Findings

- **Rules set above the strength the research gives them** (criterion 3, research.md's stated strengths; question 2). Four rules were raised from SHOULD to MUST although the claims they cite don't support MUST for an ingredient:
  - `rules.md` `appearance-contrast-in-all-states` (MUST). research.md supports it at SHOULD. WCAG's 4.5:1 and 3:1 are AA thresholds for content, not a rule that each interactive state be specified. The "every interactive state" part rests only on Fluent's requirement for its own buttons. Fix: SHOULD.
  - `rules.md` `test-vectors-cover-pass-fail-inapplicable` (MUST). research.md says "supported at SHOULD". Its only claim, act-examples-outcomes, has the trust basis "the MUST binds ACT rules, not specifications in general". Fix: SHOULD.
  - `rules.md` `compliance-status-includes-inapplicable` (MUST). It cites only act-examples-outcomes, with the same ACT-only basis. `if-compliance` cites the same claim at SHOULD, and a status rule inside an optional section cannot sit higher than that section's evidence. Fix: SHOULD.
  - `rules.md` `tmpl-test-vector-id-format` (MUST). act-required-items requires the ACT rule's own identifier, not identifiers on its examples or test vectors. research.md puts test vectors at SHOULD. Fix: SHOULD.
  - **Places to change in step:**
    - Move all four from the MUST line of `a-complete-review-must-establish.md` to its SHOULD line.
    - Rewrite the matching `rationale.md` bullets, which say "hence MUST": "Contrast in every state" (line 10), "Three outcomes" (line 16), and "Tests from requirements" ("The identifier is MUST, as ACT requires it", line 15).
- **Unmerged overlap** (criterion 5). `rules.md` `test-vectors-table` requires each vector's "identifier" and "the requirements it tests". Those duplicate `tmpl-test-vector-id-format` (the identifier) and `test-vectors-map-to-requirements` (the requirements a vector tests). `a-build-must-establish.md` line 52 repeats the overlap. Fix: either cut `test-vectors-table` down to the input and expected outcome, or merge the three into one rule at SHOULD and record the merged-away names in `renames.json`.
- **`analytics-event-names-fit-platform-limits` is too weak and too broad** (question 4, criteria 2 and 3).
  - **Too weak.** research.md supports this rule at MUST "since the platform drops an event that breaks the limits". The rule it absorbs, `tmpl-analytics-events`, is contradicted and is rewritten at research's strength. Its prior SHOULD is old text, and old text is never evidence. Both halves of the merge therefore stand at MUST, and so does the merge. The `rationale.md` line 21 reason, "SHOULD, the strength of the template rule it absorbs", is wrong for the same reason.
  - **Too broad.** `rules.md` line 84 also applies Firebase's character set ("only in letters, digits and underscores, starting with a letter and with no dot") to every event on every platform. The Firebase and Google Analytics claims bind only events sent to those platforms.
  - **Fix.**
    - Make it a MUST scoped to events sent to Firebase Analytics or Google Analytics: 1 to 40 letters, digits or underscores, starting with a letter.
    - Update the matching lines in `rationale.md`, `what-a-reviewer-looks-for.md` and `a-build-must-establish.md` (line 72). Move it to the MUST line of `a-complete-review-must-establish.md`.
    - Note for the orchestrator: `rule_merges.py` reads the base's prior SHOULD for `tmpl-analytics-events` and will report this as merged above the lower strength. That is a defect in the tool, which treats old text as evidence, not a fault in the text.
- **`what-a-reviewer-looks-for.md` contradicts or goes beyond the rules.** There are four instances:
  - Line 23, "listed oldest first", contradicts `change-history-latest-first`. Fix: "latest first".
  - Line 4, "`type: ingredient`", restates `if-type-field`, which the routing returned to the team. Fix: drop it, and leave the field list to the `ingredient-required-fields` slot.
  - Line 14, "hover and selected among them where they apply", fixes part of the `component-state-rows` slot's value (criterion 5). Fix: drop the clause.
  - Line 18, "what is out of scope and why", and line 15, "why accessibility is out of scope", demand a reason that no rule requires. `out-of-scope-cases-stated` requires only that the cases be stated, and the "why" comes from RFC 3552, which has no claim. Fix: drop "and why" on line 18, and on line 15 ask only that the section say accessibility is out of scope.
- **`how-to-keep-the-rules.md` credits sources the research doesn't hold, and goes beyond its rules.** There are five instances:
  - Line 6 credits the no-data-collected line to "Google Play's Data safety form". The only Play claim, play-encryption-in-transit, is about encryption in transit. Fix: credit ReSpec's one-sentence "no new privacy or security concerns" example (respec-privsec-none-example), or drop the credit.
  - Line 10 says "GOV.UK's template does with empty fields on its website". No claim says this. Fix: drop the GOV.UK clause and keep the RFC Editor clause.
  - Line 8 ("out of scope for it and why"), line 14 ("and why") and line 35 ("out of scope, and why") demand a reason that no rule requires, as in the previous finding. Fix: drop "and why".
  - Line 54, the tool-table row "`type: ingredient` | JSON Schema `const`", fixes the value of `if-type-field`, which was returned to the team. Fix: drop the row, or make it name the team's `ingredient-required-fields` setting instead of a value.
- **References with no research behind them** (criterion 2). `references.md` and `artifact.json` `meta.references` (they match, 55 entries each) list 11 sources that are neither a source nor a claim citation in `research/research.json`:
  - markdownlint MD025;
  - markdownlint MD041;
  - JSON Schema Validation 2020-12;
  - JSON Schema Core 2020-12;
  - Jekyll Front Matter;
  - the OpenFeature Flag Evaluation API;
  - the GOV.UK `*component-documentation-template` page;
  - HIG Typography;
  - Apple `Logger`;
  - `FirebaseAnalytics.Event`;
  - Media Queries Level 5.

  Fix: remove each from both lists, or add the claim it supports to the research.

## Checked

- **Question 1, the `short-required-core-labelled-optional-rest` moved entry: the omission is correct.**
  - The base's "(MAY omit)" marks are the value of the `ingredient-section-order` slot, which the routing returned to the team. Restating them would fix a slot value, which criterion 5 forbids.
  - The base's "UI ingredients only" scope is still carried by `if-appearance` ("for a visual component") and `if-states` ("for an interactive component").
  - The lossless entry should be recorded as a judged drop for that reason. It is not a finding against the text.
- **Question 2, moved entries made stronger.** These are the raises listed under Findings, which are wrong. `out-of-scope-cases-stated` is the exception and stands at MUST: qa-define-scope is a W3C QA Framework requirement, and research.md supports the rule "by the required scope".
- **Question 3, `if-compliance` at SHOULD: correct.**
  - research.md says the author writes it at SHOULD, and no source requires a Compliance section of a component spec.
  - act-examples-outcomes binds ACT rules only.
  - IF-R3-2 (run-2) is overruled on this point and on the other raises above.
- **Question 4, analytics at SHOULD: wrong.** See Findings.
- **The rules that stand at MUST, as research says:**
  - `if-overview`;
  - `if-behavioral-requirements`;
  - `behavioral-requirements-keyword-levels` and `behavioral-requirements-one-style`;
  - `accessibility-role`, `accessibility-label` and `accessibility-state-announcements`;
  - `tmpl-feature-flags-table`;
  - `released-version-immutable`;
  - the security and privacy statement.
- **Contradicted rules.** Every contradicted rule is rewritten at research's strength. No rule stands at MUST on a refuted claim (rfc7322-order-strongly-recommended, wcag-target-size-aa, wcag-resize-text-200, hig-change-log).
- **Citations.**
  - All 65 named rules end in a citation, and every claim they cite exists in `research/research.json`.
  - No rule cites a `-prior` claim.
  - The only uncited claim, act-implementations-optional, is named only by the slot verdict for `if-section-order`.
- **Verdict coverage.** Every supported or new verdict has a rule, and every rule the routing returned to the team or found unsupported is absent.
- **Slots.** `slots.md` declares the six slots (`ingredient-required-fields`, `ingredient-section-order`, `requirement-name-format`, `appearance-properties`, `component-state-rows`, `test-vector-id-format`), and the rule that uses each one names it.
- **Renames.** `renames.json` (8 entries) matches `artifact.json` `rule_aliases`, and each merge it records holds.
- **The owner list has no splits.**
- **Judged not duplicates:**
  - `privacy-states-none-collected` and `platform-notes-none-stated` do not duplicate `inapplicable-section-stated-not-omitted`. The first states a privacy fact, and the second is a line inside one platform's entry, not a section.
  - `if-change-history`'s non-normative mark is a narrower carve-out of `informative-sections-labelled`.
- **Frontmatter.**
  - `summary` is 159 characters, within the 160 limit.
  - `tags` (cookbook, authoring, ingredient, formatting, slots) fit the topic.
  - `platforms` is empty, which is right for an authoring guideline.
  - `related` lists 5 UUIDs.
- **Other parts.**
  - `examples.md` keeps its States example conditional on the team's setting.
  - `a-build-must-establish.md` has one line per rule.
  - `cookr roles check` passes: ok, 65 rules, no findings, and all four skills compile.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/ingredient-formatting`, with cookr run as the prompt gives it: 0 errors and 1 warning (pass 18, warn 1, fail 0).

- `cookr compile`: compiled 1 of 1. The compiled doc has been deleted.
- `cookr validate --research` on the folder: passed.
- Repo-wide `cookr validate`:
  - Frontmatter, links and index drift pass for this artifact.
  - The 52 roles and research findings it reports are all in other guidelines (`guidelines/testing/*`, `guidelines/implementing/*`). None is in this one.
- FM-01 to FM-13: all pass.
- GF-01 to GF-03: all pass.
- GF-04 WARN: there is no `## Compliance` section. The roled parts "A complete review must establish" and "A build must establish" carry the compliance contract instead. A warning is not an error.

lint: clean

verdict: fail
