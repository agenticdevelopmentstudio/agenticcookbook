# Review: requirement-keywords

## Findings

- Informative parts carry requirement language, against this guideline's own `no-keywords-in-non-normative-text` ("Informative content ... SHOULD NOT use the keywords in any case; requirements belong only in normative text") and `non-keyword-verbs-in-informative-text`, and against guideline-formatting's `informative-text-not-normative-sounding` (recipe-quality cookbook-compliance). Every instance:
  1. `reading-a-keyword.md` (declared "This part is informative."), the sentence after the table: "Every deviation from a SHOULD or a SHOULD NOT is made only after its implications are weighed." This is a descriptive requirement in an informative part. It also flattens the two rules into one level: `weigh-before-deviating-from-should` is MUST and `weigh-before-doing-what-should-not-advises` is SHOULD, and the rationale explains why they differ.
  2. `rationale.md` (declared informative), the `weigh-before-deviating-from-should` bullet: "the full implications of departing from a SHOULD must be understood and carefully weighed" and "its implications should be understood and weighed before it is implemented". These are lowercase keyword words used in informative text.
  Fix: delete the sentence from `reading-a-keyword.md`, because the two named rules already state it at their own strengths and the table's Meaning column already describes it. In `rationale.md`, either quote RFC 2119's words as a quotation, marked with quotation marks, or reword with the non-keyword verbs (for example "RFC 2119 has the full implications of departing from a SHOULD understood and carefully weighed first, and asks only that a SHOULD NOT behavior's implications be understood and weighed before it is implemented").
- Sibling guideline, for routing (criteria 7): `cookbook/guidelines/cookbook/recipe-quality/behavioral-requirements` (related to this guideline by UUID 04fe1298-…) still states the practices this topic's research contradicted or made a slot, so the two guidelines conflict (recipe-quality cross-recipe-consistency / cookbook-compliance). Every instance:
  1. `must-use-rfc-keywords-for-normative-statements` (MUST on keywords) conflicts with `gf-rfc-keywords` (SHOULD; normative text does not need the keywords).
  2. `must-write-rfc-keywords-in-all-caps` (fixes UPPERCASE) conflicts with the `keyword-case-convention` slot and `keyword-case-follows-convention`.
  3. In `must-use-keywords-with-defined-semantics`, the SHOULD and SHOULD NOT entries require that a deviation "MUST be documented". That conflicts with `follow-must-address-should-checks` (documenting a skip is SHOULD; the claim was refuted) and with RFC 2119's weighing as `should-is-recommendation` and the two weigh rules state it.
  4. That same rule lists REQUIRED, SHALL, SHALL NOT, RECOMMENDED and OPTIONAL as usable keywords. That conflicts with `use-core-keyword-subset` (the five core keywords, MUST rather than SHALL).
  Fix: route to the behavioral-requirements topic, to be aligned with this guideline. This topic has nothing to change for it.

## Checked

- Every named rule ends with exactly one citation and nothing after it. Every cited id exists in research.json and is named by some verdict. No rule cites a `-prior` claim (checked by script over all 27 rules).
- No claim with a `supported` or `new` verdict is left without a rule. Every non-prior claim named by a verdict is cited by at least one rule.
- Both `new` rules are written at SHOULD, as research.md assigns: `label-normative-and-informative-content` and `non-keyword-verbs-in-informative-text`.
- Strength rule: the only refuted claim, `rfc9325-document-compelling-reasons`, is cited only by `follow-must-address-should-checks`, which is SHOULD. No MUST rule cites a claim weaker than MUST. The five MUST rules (`must-is-absolute-requirement`, `should-is-recommendation`, `weigh-before-deviating-from-should`, `may-is-optional-behavior`, `keywords-meaningful-only-in-uppercase`) rest on RFC 2119/8174 definitions and ISO Annex H, which research.md calls supported as written. `weigh-before-deviating-from-should` follows RFC 2119's "must be understood and carefully weighed", and `weigh-before-doing-what-should-not-advises` follows its "should be understood" at SHOULD.
- Contradicted rules are replaced from their routing claims and none keeps its prior words:
  - `gf-rfc-keywords` is SHOULD. It absorbs `use-rfc-2119-keywords-for-behavioral-requirements` and `rule-uses-rfc-2119-keywords`, citing `qa-requirements-imperative-mandatory`.
  - `follow-must-address-should-checks` is SHOULD with the documented-reason half. Its MUST half is held by `must-is-absolute-requirement`.
  - `approve-on-zero-fail` and `failed-approval-reports-issues` are SHOULD and "by default". The second is supported by GitHub's "the error is reported in the check results".
- Slot: `keyword-case-convention` is declared in `## Slots` as one item with its range of values (all capitals; lowercase declared normative; bold lowercase declared normative). `keyword-case-follows-convention` names it and fixes no value. `keywords-meaningful-only-in-uppercase` and `lowercase-keyword-in-rule-text-flagged` are conditional on the RFC 8174 reading and do not fix the slot. The intro and what-a-reviewer-looks-for also refer to the team's setting.
- Merges: every merged-away or renamed rule is in renames.json, mapping to its survivor (three rules into `gf-rfc-keywords`, the slot rule into `keyword-case-follows-convention`, `one-keyword-set-never-mixed` into `use-core-keyword-subset`, and `no-mixed-case-negation-or-may-not` into `no-mixed-case-negation`). Each survivor is at the lowest strength of what it absorbed (all SHOULD). No remaining pair of rules requires the same practice. These pairs differ in subject or practice: `approve-on-zero-fail` and `warn-findings-do-not-block`; `no-mixed-case-negation` and `no-may-not-for-prohibition`; `keep-one-requirement-style` and `use-core-keyword-subset`; `lowercase-keyword-in-rule-text-flagged` and `non-normative-keyword-flagged`.
- Compound supported rules were split so that each requirement carries one keyword (this guideline's `one-keyword-per-requirement`; behavioral-requirements' no-bundling). Each split keeps the strength its source sentence had.
- Owner list: no real splits and no open questions, so nothing is left unsettled. The formatting disagreement in `keywords-only-where-required` is reported without being settled.
- `## A build must establish` has exactly one line per named rule (27), and `cookr roles check` reports ok with no findings. `## A complete review must establish` lists the 5 MUST, 21 SHOULD and 1 MAY rules by their actual strengths.
- Frontmatter: `summary` is 115 characters and describes the new text. Tags (authoring, rfc-2119, keyword-case, normative-text, lint-severity) match it. `platforms` is empty, which is right for an authoring guideline. `related` resolves to Guideline Formatting, Behavioral Requirements and Rule Ownership and Strength. The 26 `references` match the References part, which marks each reference normative or informative.
- Structure: the intro opens with a summary and states the keyword interpretation. The roled parts are in order. Informative parts (reading-a-keyword, writing-a-requirement, examples, rationale, references) say so in their first sentence. The rationale covers every rule and matches research.md, including the RFC 9325 scope that the second check corrected.

## Lint

/lint-artifact on the folder (type guideline; compliance source guideline-formatting/rules.md; cookr run as instructed): 13+ pass, 5 warn, 0 fail. `cookr validate` reported nothing for this artifact; its repo-wide failures are in other artifacts.

- PASS: FM-01 to FM-13, including id/index entry, the in-text `cookbook:` link, and Change History. GF-01, GF-02 and GF-03. Role layout, the slot declared and named, every rule cited, and both review and build bars covering every rule. References split into normative and informative.
- WARN GF-04: there is no `## Compliance` section (expected, since the review-bar and build-bar parts replace it).
- WARN `no-keywords-in-non-normative-text`: the Reading a keyword table and the Examples part mention capitalised keywords. These are mentions, not requirements.
- WARN `informative-text-not-normative-sounding`:
  - The Writing a requirement steps are imperatives. They are how-to steps.
  - The Reading a keyword sentence "Every deviation … is made only after its implications are weighed" reads as a requirement. It is raised under Findings above.
- WARN `conv-rationale-to-references` / `one-requirement-per-rule`: reasoning is carried inside `gf-rfc-keywords`, `keyword-case-follows-convention`, `keywords-meaningful-only-in-uppercase`, `use-core-keyword-subset` and `keywords-only-where-required`.
- WARN `no-subjective-terms`: "with care and sparingly" in `keywords-only-where-required`.

```
=== LINT SUMMARY ===
Artifact: requirement-keywords
Type: guideline
Pass: 13+ | Warn: 5 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: fail
