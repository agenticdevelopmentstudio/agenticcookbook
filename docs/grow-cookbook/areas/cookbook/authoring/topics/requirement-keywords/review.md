# Review: requirement-keywords

## Findings

none

## Checked

- diff-2.md changes three places: it deletes the descriptive sentence after the table in `reading-a-keyword.md`, rewords the opening of `what-a-reviewer-looks-for.md`, and turns the weighing bullet in `rationale.md` into quotations. Only these were re-reviewed.
- `reading-a-keyword.md`: the sentence "Every deviation from a SHOULD or a SHOULD NOT is made only after its implications are weighed." is gone. The part is still declared informative, and the table's Meaning column still describes the weighing without stating a requirement.
- `rationale.md`: the `weigh-before-deviating-from-should` / `weigh-before-doing-what-should-not-advises` bullet now quotes RFC 2119 in quotation marks. Both quotes match the research quotes word for word: the SHOULD claim reads "the full implications must be understood and carefully weighed before choosing a different course", and the SHOULD NOT claim reads "the full implications should be understood and the case carefully weighed before implementing any behavior described with this label". The bullet's conclusion, that the two rules carry different strengths, matches the rules (MUST and SHOULD).
- `what-a-reviewer-looks-for.md`: the new clause says weighing is "a MUST for a SHOULD and a SHOULD for a SHOULD NOT". This matches the strengths of `weigh-before-deviating-from-should` (MUST) and `weigh-before-doing-what-should-not-advises` (SHOULD) and the RFC 2119 claims they cite. Here the keywords are named as terms and do not state requirements, so no informative-text rule is broken. The later list item "a SHOULD NOT behavior implemented only after weighing it" repeats the new clause at the same strength. That is repetition in the reviewer prose, not two rules, so it is not an unmerged overlap.
- The behavioral-requirements sibling's write-brief.md (`docs/grow-cookbook/areas/cookbook/recipe-quality/topics/behavioral-requirements/write-brief.md`) records R1.2 in full, under "From requirement-keywords's review".
- `cookr roles check` reports ok, with 27 rules, no findings, and four role skills generated.

## Rulings

- R1.1: fixed — the sentence is deleted from `reading-a-keyword.md`, and `rationale.md` now gives RFC 2119's words as marked quotations that match the cited claims, which is one of the two fixes the finding offered.
- R1.2: routed — it belongs to the sibling topic recipe-quality/behavioral-requirements and is recorded in that topic's write-brief.md (it has not passed stage 4).

## Lint

lint-artifact v2.0.2 on requirement-keywords, with cookr run as instructed and no files edited.
- `cookr compile`: 1 of 1 compiled. `cookr validate`: "Validation passed". All 401 artifacts passed. The 5 research warnings it lists are all in other guidelines, none in this one.
- Shared checks FM-01 to FM-13 PASS. Guideline checks GF-01 to GF-04 PASS, and the rules-file checks pass.
- WARN (5, none blocks):
  1. `keep-rule-lists-short`: the Rules part is one flat list of 29 items.
  2. `one-requirement-per-rule` and `rule-in-standardized-form`: some rules are compound or open with a qualifier ("By default", "Where…").
  3. `conv-rationale-to-references`: some rules carry reasoning in the rule text.
  4. `no-subjective-terms`: "with care and sparingly" and "carefully weigh". The second is RFC 2119's own wording.
  5. `informative-part-says-so` and `informative-text-not-normative-sounding`: What a reviewer looks for has no informative/normative label, and the informative parts quote keywords, which looks intentional in a keyword guideline.
- LINT SUMMARY: Pass: 13 shared checks, GF-01 to GF-04 and the rules-file checks | Warn: 5 | Fail: 0. RESULT: CLEAN.

lint: clean

verdict: pass
