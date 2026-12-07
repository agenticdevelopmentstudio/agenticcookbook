# Review: activity-triggers

## Findings

none

## Checked

- `load-by-activity-not-all` now holds the on-demand-tier practice `trigger-filtered-on-demand` held, carries all ten of the two rules' claims (each exists in research.json, none a `-prior` claim), stays SHOULD, and `trigger-filtered-on-demand` is mapped to it in renames.json and `rule_aliases`; no part still names the old rule.
- `escalating-checkpoint-pattern` holds only the escalation in breadth from checkpoint to checkpoint; `pre-pr-audit` no longer restates "broader" or "slower second stage", and the rationale says which rule holds which practice.
- `canonical-values-only` (admitted values only; nominate when none fits), `triggers-from-canonical-taxonomy` (one editor-kept vocabulary; editor decides first whether an existing value or combination covers it, as z3919-editor-reviews-candidates says "term or combination of terms"), `favour-existing-trigger-values` (reuse an existing value) and `candidate-values-marked-until-approved` (marked and held apart) each now hold one practice; the "kept out until approved" and "used nowhere until then" repeats are gone.
- `trigger-values-not-redundant` now states z3919-unambiguous-definition as given ("must have an unambiguous, non-redundant definition"), at MUST, and no longer duplicates `trigger-single-canonical-label`; `trigger-one-meaning-one-label` is renamed `trigger-one-meaning`, matching z3919-one-meaning, with the old name in renames.json and `rule_aliases`.
- `canonical-trigger-vocabulary` keeps only the ISO 25964-1 controlled-vocabulary practice, cited to niso-iso25964-retrieval-thesauri, niso-iso25964-skos-compatible and z3919-cv-improves-precision-recall; the single preferred value, definition and scope-note clauses are gone, so no practice stands at both SHOULD and MUST.
- `retired-value-points-to-successor` cites z3919-retained-term-marked alone, which supports SHOULD; z3919-history-note-succession stays with `history-note-records-succession` (MAY), and the rationale says why.
- `repeat-runs-for-a-rate` is SHOULD and conditional on non-deterministic selection, matching skill-creator-split-and-repeat as used in `hold-out-part-of-task-set`; `log-loaded-guidelines` is SHOULD scoped to debugging, matching cc-instructionsloaded-log's recommendation; both moved from the MAY line to the SHOULD line of the review bar.
- `log-loaded-guidelines` dropping cc-hooks-instructionsloaded-observability from its citations leaves the rule (verdict `supported`) in place; that claim still informs the rationale ("observability only ... never a gate"), which matches its quote ("doesn't support blocking or decision control").
- `favour-existing-trigger-values` no longer requires a stated reason; the build line, review focus and how-to step 2 dropped it, and step 2 keeps only the editor's own first decision, which is `triggers-from-canonical-taxonomy`'s.
- `few-focused-triggers`, its build line, how-to step 1 and the review focus all require a count within the `triggers-per-guideline` range, its most and its fewest, matching slots.md.
- The review bar lists every one of the 55 rules once at its stated strength, and the build bar has one line per rule; `cookr roles check` is ok with no findings.
- Rationale entries for the changed rules name the current rule names and match their claims; frontmatter `summary` (under 160 characters), `tags` and `related` still describe the guideline.

## Rulings

- R1.1: fixed — all five overlaps resolved: `trigger-filtered-on-demand` merged into `load-by-activity-not-all`, `escalating-checkpoint-pattern` cut to the escalation, the four vocabulary-admission rules each hold one practice, `trigger-values-not-redundant` reworded and `trigger-one-meaning-one-label` renamed `trigger-one-meaning` (both renames in renames.json and `rule_aliases`), and `canonical-trigger-vocabulary` stripped to the ISO 25964-1 practice; build lines, review bar, review focus and rationale updated.
- R1.2: fixed — `retired-value-points-to-successor` cites z3919-retained-term-marked alone; the succession claim stays with `history-note-records-succession`.
- R1.3: fixed — `repeat-runs-for-a-rate` and `log-loaded-guidelines` raised to SHOULD, scoped as their claims give them, and moved to the SHOULD line of the review bar.
- R1.4: fixed — the stated-reason requirement is gone from the rule, its build line, the review focus and how-to step 2.
- R1.5: fixed — the rule, build line, review focus and how-to step 1 all require a count within the `triggers-per-guideline` range.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/activity-triggers` (guideline, v1.0.1); `cookr validate` passed.

```
Type: guideline | Compliance: cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md

[PASS] FM-01 to FM-03, FM-05 to FM-12: frontmatter present, valid UUID, index entry matches the folder (rdid adc.guideline.cookbook.authoring.activity-triggers), valid semver, MIT license, copyright with year and name, ISO dates, summary, H1 equals title, Change History has rows
[PASS] FM-04: type is guideline
[PASS] FM-06 / gf-frontmatter-complete: all required fields present (approved-by and approved-date and triggers are also present)
[PASS] FM-11a: links resolve (cookr validate)
[PASS] FM-13: no TODO, TBD, FIXME, placeholder or fill-in text
[PASS] GF-01 / gf-summary-statement: summary directly under the H1, with a scope paragraph and a conformance statement
[PASS] single-h1, no-skipped-heading-levels: one H1, H2 parts, H3 groups under Rules
[PASS] guideline-defines-scope, conformance-statement: scope sentence, then "Following this guideline means keeping every MUST rule below and addressing every SHOULD rule"
[PASS] gf-roled-parts: every part has a role (rules, slots, how-to, examples, review-focus, review-bar, build-bar, rationale, references)
[PASS] declare-values-left-to-implementer: `triggers-per-guideline` and `pre-commit-set-size` are declared in Slots, each with a range or value
[PASS] informative-part-says-so: How-to, Examples, Rationale and References parts each open with "This part is informative"
[PASS] GF-02 / gf-structured-guidance: every rule is a bold-named bullet
[PASS] GF-03 / gf-rfc-keywords: every rule carries MUST, SHOULD or MAY
[PASS] gf-named-rules, no-positional-rule-identifiers: unique kebab-case names, and `rule_aliases` keeps the renamed ones resolving
[PASS] gf-rule-cites-research, gf-research-folder: every rule ends with a claims list, and `research/` exists
[PASS] references-marked-normative-or-informative: each reference is marked Normative or Informative
[PASS] gf-change-history, change-history-newest-first, change-history-dates-each-version, change-history-entry-per-version: 1.0.1 and 1.0.0 are both dated, newest first
[WARN] test-assertion-per-rule: no separate test assertion per rule. The "A complete review must establish" and "A build must establish" parts cover this, but not as a per-rule assertion.
[WARN] keep-rule-lists-short: the Rules part has groups of 9 to 10 rules (Loading by activity, Defining the vocabulary, Measuring selection). The rule says to keep lists to 7 or fewer where it can.
[WARN] no-subjective-terms: a few rules use "small", "focused" and "high-signal". Most are bounded by a slot or a number.
[WARN] rule-has-rationale / conv-rationale-to-references: many rule statements carry an inline "because ..." and examples. Under conv-rationale-to-references those reasons belong in the Rationale part.
[WARN] one-requirement-per-rule: several rules, such as `load-by-activity-not-all` and `trigger-values-carry-key-terms`, join two or more thoughts.

=== LINT SUMMARY ===
Artifact: activity-triggers
Type: guideline
Pass: 18 | Warn: 5 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

The lint does not check that cited claim IDs exist; the review checked the claims the changed rules newly cite, and each is in research.json.

lint: clean

verdict: pass
