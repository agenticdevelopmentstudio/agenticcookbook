# Review: guideline-formatting

## Findings

none

## Checked

- The live folder agrees with draft.md. `cookr roles check cookbook/guidelines/cookbook/authoring/guideline-formatting` returns ok with 53 rules and no findings.
- rules.md: `consistent-requirement-style` alone carries the style practice at MUST (claim: w3c-consistent-requirement-style). `gf-structured-guidance` now reads "A guideline SHOULD make its key rules easy to identify (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)", the practice of its alias `key-rules-identifiable`, with no style half left to overlap.
- Build bar: the `gf-structured-guidance` line is now "each key rule is easy to pick out". The style is required only by the `consistent-requirement-style` line.
- Rationale, "Rules are told apart from everything else": the "keeping the style throughout is advice" half is gone. The bullet now gives the reasons of w3c-differentiate-requirements (readers must tell requirements from non-requirements to implement or review them) and w3c-stick-to-style (whatever style is chosen is stuck to) for the MUST style rule. It sets the easy-to-find key rule at SHOULD as a rating item (agree-key-recommendations-identifiable).
- Reviewer: the build-bar item is removed, and the citation item no longer says "a citation before its end". The "Requirements in no consistent style … key rules that are hard to find" item now maps to two separate rules, one practice each.
- lossless.json: the reviewer's citation sentence and build-bar sentence (L2.28, L2.29) are recorded as moved to `how-to-keep-the-rules`, each judged pass.
- How-to: "Cite at the end" and "Write the build bar from the rules" now carry the things to look for that left the reviewer. Both are informative, use no requirement keyword, and name the cookr checks that report them.

## Rulings

- R3.1: fixed — `gf-structured-guidance` is reduced to the key-rules-identifiable practice at SHOULD with only agree-key-recommendations-identifiable and w3c-rfc-keywords-easy-to-spot. Its build-bar line and the rationale bullet follow the fix, and the style practice stands only in `consistent-requirement-style` at MUST.
- R3.2: fixed — the build-bar item and the words "a citation before its end" are gone from the reviewer. lossless.json records both sentences as moved to `how-to-keep-the-rules`, whose "Cite at the end" and "Write the build bar from the rules" bullets carry them.

## Lint

/lint-artifact ran read-only on the guideline folder with the cookr command given in the prompt. `cookr compile` compiled 1 of 1, `cookr validate` ended "Validation passed." and `cookr roles check` was clean. The result was Pass 24, Warn 1, Fail 0: RESULT CLEAN.
- FM-01 to FM-13 pass, FM-11a included.
- GF-01 to GF-04 pass, along with the named-rule, conformance, scope and informative-part checks.
- GF-01 also raised a WARN, which is not an error: the intro's opening paragraph ends without a full stop.

lint: clean

verdict: pass
