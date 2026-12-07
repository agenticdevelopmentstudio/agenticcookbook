# Review: e2e-test-authoring

## Findings

none

## Checked

- diff-4.md is empty, so this round changed no guideline text. The only change is disputes.md and the matching `dropped` entry in the guideline folder's lossless.json, so no guideline text is re-reviewed.
- research.json gives `rationale-names-what-makes-assertion-correct` the verdict `contradicted`, with claims `rationale-names-what-makes-assertion-correct-prior` and `pg-istqb-traceability`. routing.md replaces it from `pg-istqb-traceability` and never from the prior text.
- renames.json maps `rationale-names-what-makes-assertion-correct` to `rationale-cites-assertion-source`. In rules.md that rule reads "A spec's rationale SHOULD trace each of its assertions to the element of the test basis it derives from. (claim: pg-istqb-traceability)". It does not keep the prior text, it does not cite a `-prior` claim, and its cited claim exists.
- `pg-istqb-traceability` claims that traceability between the test basis and the test cases is established and maintained. That supports a SHOULD. The second check refuted the claim in part, so it cannot carry MUST. The rule stands at SHOULD, which is correct.
- owner-list.md lists no real split and no open question. The rule's strength is therefore settled by research and is not the owner's to decide. The dropped sentence's clause "whether it stays a MUST or becomes a SHOULD is the owner's decision" is out of date, and no cited claim supports it.
- The dropped sentence's one practice-shaped clause is that no source makes an untraced rationale a fail. rationale.md line 16 says the same: "That supports a SHOULD and no more: no source found makes an untraced rationale a fail". The practice is not lost.
- lossless.json `dropped[41]` records the sentence and gives a reason that matches disputes.md. `follows[0]` records the old build line as departing with the replaced rule. a-build-must-establish.md and a-complete-review-must-establish.md now name `rationale-cites-assertion-source`, not the old rule.

## Rulings

- L3.1: disputed-accepted — The sentence records the run's own process: the prior text was kept and the strength was left to the owner. It states no practice. The routing replaced the contradicted rule from `pg-istqb-traceability` as `rationale-cites-assertion-source` at SHOULD. The owner list is empty, so the strength is not the owner's. The clause that no source makes an untraced rationale a fail is carried by rationale.md. Dropping the sentence in lossless.json is correct.

## Lint

/lint-artifact on cookbook/guidelines/testing/quality-assurance/e2e-test-authoring (compiled with the prescribed cookr invocation; `cookr validate` passed on the whole cookbook):

- Shared checks FM-01 to FM-13: PASS. This covers the frontmatter, MIT license, H1, Change History, resolving links and the absence of placeholders.
- Guideline checks: PASS on GF-01, the conformance and scope checks, GF-02, GF-03, gf-named-rules, gf-rule-cites-research, gf-roled-parts, informative-part-says-so, gf-change-history and gf-research-folder.
- WARN GF-04 / test-assertion-per-rule: the build bar lists only 8 rules.
- WARN keep-rule-lists-short: Locators has 9 rules and Secrets has 11.
- WARN rule-in-standardized-form: `rationale-cites-assertion-source` has no `e2e-` prefix.
- Summary: Pass 28 | Warn 3 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
