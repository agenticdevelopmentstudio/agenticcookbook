# Review: requirement-keywords

## Findings

none

## Checked

- diff-3.md changes one place: the "one keyword set" item in `what-a-reviewer-looks-for.md` now reads "no 'MUST not' and no 'MAY NOT', which is not a keyword and cannot express a prohibition". Only this text was re-reviewed. The part on disk matches the diff.
- The added clause matches `no-may-not-for-prohibition` ("'MAY NOT', which is not a keyword and cannot express a prohibition") word for word and is consistent with its claims: `iso-no-may-not` ("Do not use 'may not' instead of 'shall not' to express a prohibition") and `rfc2119-must-not-absolute-prohibition`. RFC 2119 defines MAY but no MAY NOT, so "not a keyword" is accurate. It is descriptive reviewer prose and states no new requirement.
- The disputes on L2.1 and L2.2 were checked against research.json. `rfc2119-should-not-weigh-before-implementing` quotes RFC 2119 as "the full implications should be understood and the case carefully weighed before implementing any behavior described with this label", a lowercase "should", so by the strength rule (criterion 3) it supports SHOULD only. `weigh-before-doing-what-should-not-advises` (rules.md line 7) carries it at SHOULD. The SHOULD case stays MUST in `weigh-before-deviating-from-should` on `rfc2119-should-weigh-before-deviating` ("must be understood and carefully weighed"). The old MUST for the SHOULD NOT case came from the `should-is-recommendation-prior` text, which is never evidence (criterion 4).
- `should-is-recommendation` (MUST) still treats SHOULD as a recommendation and SHOULD NOT as a negative recommendation, with valid reasons to deviate. Its citations exist in research.json.
- `no-mixed-case-negation` and `no-may-not-for-prohibition` are both SHOULD NOT, at the strength of the old merged rule. Between them they carry every part of `no-mixed-case-negation-or-may-not`. renames.json maps the old name to `no-mixed-case-negation`.
- `cookr roles check` reports ok, with 27 rules, no findings, and four role skills generated.

## Rulings

- L2.1: disputed-accepted — the only claim on weighing before doing what a SHOULD NOT advises against, `rfc2119-should-not-weigh-before-implementing`, says "should be understood and the case carefully weighed". It supports SHOULD, not MUST, so restoring MUST would exceed the cited claim. The old MUST rested on `-prior` text, which is never evidence.
- L2.2: disputed-accepted — same evidence as L2.1. Every other part of the old rule is carried at its strength: the treatment of SHOULD and SHOULD NOT in `should-is-recommendation` (MUST), weighing before deviating from a SHOULD in `weigh-before-deviating-from-should` (MUST), and the SHOULD NOT case in `weigh-before-doing-what-should-not-advises` (SHOULD, as its claim supports).
- L2.3: fixed — `what-a-reviewer-looks-for.md` now carries the reason that 'MAY NOT' "is not a keyword and cannot express a prohibition", in the words of `no-may-not-for-prohibition`. So the merged-away rule's content is now all present in its named target.

## Lint

lint-artifact v2.0.2 on requirement-keywords, with cookr run as instructed and no files edited.
- Shared checks FM-01 to FM-13, including FM-11a, PASS. `cookr validate` reports 401 artifacts passed. The 5 "prior-rule-kept" research findings it lists are all in other guidelines under `implementing/`, none in this one.
- Guideline checks GF-01 to GF-04 PASS. Every MUST rule of guideline-formatting is kept.
- WARN (4, none blocks):
  1. `examples-are-non-normative` and `informative-text-not-normative-sounding`: the Examples part quotes lines that use a keyword, such as "A migration MUST record its schema version."
  2. `conv-rationale-to-references`: some rules carry their reasoning in the rule text, among them `keyword-case-follows-convention`, `keywords-only-where-required` and `use-core-keyword-subset`.
  3. `one-requirement-per-rule`: `use-core-keyword-subset` and `keyword-sets-finding-severity` are compound.
  4. `keep-rule-lists-short`: the Rules list is long and flat.
- LINT SUMMARY: Pass: 18 | Warn: 4 | Fail: 0. RESULT: CLEAN.

lint: clean

verdict: pass
