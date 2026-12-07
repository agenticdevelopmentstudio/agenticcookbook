# Review: requirement-keywords

## Findings

none

## Checked

- Scope: round 3, a scoped re-review opened by the lossless failure L2.1 to L2.32. I reviewed the text diff-3.md shows changed, ruled on each open finding against disputes.md, research.json, research.md, routing.md, owner-list.md and renames.json, and checked each changed sentence against the claims it rests on.
- The round-3 changes are in the guideline folder itself (rules.md, a-build-must-establish.md, what-a-reviewer-looks-for.md, rationale.md), not only in draft.md.
- `approve-on-zero-fail` now reads "only after it passes with zero FAIL findings", and `failed-approval-reports-issues` reads "without approving". The strength stays SHOULD "by default". research.md ("Gating approval") puts approval on zero FAIL findings at SHOULD as a default, and `github-threshold-configurable` says the threshold is a repository setting.
- `keywords-meaningful-only-in-uppercase` now says "its BCP 14 meaning, unless the document declares another convention". The rule stays MUST, its verdict is `supported`, and the claims `rfc8174-uppercase-only-meaning` and `infra-lowercase-willful-violation` support both the reading and the exception.
  - The new "unless" clause repeats the rule's closing sentence ("A document that declares a different convention … is read by its declaration"). The build-bar line likewise says "read by the document's declared convention" and then "unless the document declares another convention". This is redundant but not contradictory. It changes no requirement and puts no other rule's practice into this one, so I did not raise it as a finding.
- The build-bar line for `use-core-keyword-subset` now names the five keywords, MUST rather than SHALL, one keyword set, and no mixing of 'must' with 'shall'. This matches the rule (SHOULD) and the claims `infra-limit-to-core-keywords`, `rfc2119-must-absolute` and `iso-no-must-for-shall`.
- "What a reviewer looks for" now ends "approval metadata stamped only after `/lint-artifact` reports zero FAIL findings, a failing run reporting its issues without approving". It is still listed as a SHOULD item, which matches both rules.
- Rationale: the bullet for `state-the-keyword-interpretation`, `state-how-keywordless-text-is-read` and `missing-interpretation-warned` now adds "the W3C QA Framework asks a specification to say which requirement styles it uses". `qa-consistent-style-tell-readers` ("Tell the readers what styles are used") supports that. The RFC 7322 half matches `rfc7322-cite-or-specify-interpretation`, and the idnits half matches `idnits-boilerplate-warning`. The rationale reports what its sources say and uses no keyword in its own voice.
- Strengths the research settles (criteria 3 and 5):
  - research.md puts `gf-rfc-keywords`, `use-rfc-2119-keywords-for-behavioral-requirements` and `rule-uses-rfc-2119-keywords` at SHOULD ("Keywords are recommended, not required"), and `approve-on-zero-fail` at SHOULD.
  - It puts the documented-reason half of `follow-must-address-should-checks` at SHOULD. Its MUST half is kept as MUST by `must-is-absolute-requirement`, whose build line reads "every MUST check is followed".
  - It makes `gf-rfc-keywords-uppercase` the slot `keyword-case-convention`. routing.md "## Slots" says the same, and owner-list.md lists no real split.
  - `rfc9325-document-compelling-reasons` has "Second check 2026-12-06: refuted" in its trust basis, so it cannot carry MUST.
- Sources the disputes name as absent: research.json's 26 `sources` include no ETSI, W3C wiki RfcKeywords, OASIS keyword guidelines, plainlanguage.gov, ReSpec, idnits source, Vale MinAlertLevel, GitHub default-setup page, or spec-prod 0016 or 0024. No claim names ETSI, OASIS or plainlanguage.gov. No verdict names any Bikeshed severity claim (`bikeshed-die-on`) or any idnits claim other than `idnits-boilerplate-warning`.
- `duerst-shall-rare-in-prose` says ISO's forms work "partly" because 'shall' rarely appears in prose. That gives a second reason, so restoring "only because" (L2.31) would contradict a cited claim.
- `rfc2119-should-not-weigh-before-implementing` quotes "should be understood and the case carefully weighed", so the SHOULD NOT weighing stays at SHOULD (L2.26).
- renames.json maps the five merged-away or split names, and each survivor appears in the review bar and the build bar.
- Frontmatter: the diff did not change the `summary` (147 characters), tags, platforms or related, and the rule set did not change this round. `version`, `modified` and the history are left to stage 5.
- `cookr roles check`: ok, 27 rules, no findings, four skills (builder, build-verifier, reviewer, review-verifier).

## Rulings

- L2.1: disputed-accepted — routing.md made `gf-rfc-keywords-uppercase` the slot `keyword-case-convention` (verdict: slot), and research.md says its UPPERCASE value goes back to the team. Criteria 5 makes fixing a slot's value in a rule a finding, so `keyword-case-follows-convention` naming the slot is correct.
- L2.2: fixed — `approve-on-zero-fail` now says "only after", and `failed-approval-reports-issues` (rule, build line and reviewer line) now says "without approving".
- L2.3: fixed — `keywords-meaningful-only-in-uppercase` and its build line now say "BCP 14 meaning" and "unless the document declares another convention".
- L2.4: fixed — the build line for `use-core-keyword-subset` now reads "rules use MUST, MUST NOT, SHOULD, SHOULD NOT and MAY, and MUST rather than SHALL". The rule stays at SHOULD, as its verdict and the merge with `one-keyword-set-never-mixed` require.
- L2.5: fixed — the build line for `use-core-keyword-subset` now carries "the artifact uses one keyword set and never mixes 'must' and 'shall'" (`one-keyword-set-never-mixed` is merged into it, per renames.json).
- L2.6: disputed-accepted — research.md moves `gf-rfc-keywords` and `approve-on-zero-fail` to SHOULD. The uppercase rule is a slot. `follow-must-address-should-checks` cites the refuted `rfc9325-document-compelling-reasons` and research puts its documented-reason half at SHOULD. Its MUST half lives on in `must-is-absolute-requirement`. Every supported MUST rule is still in the MUST list.
- L2.7: disputed-accepted — every listed SHOULD rule is still in the SHOULD list under its own name or its renames.json survivor (`no-mixed-case-negation` and `no-may-not-for-prohibition`, both listed). The missing "negation" and "1" are pieces of old rule names.
- L2.8: fixed — the rationale bullet now names `state-how-keywordless-text-is-read` and says "the W3C QA Framework asks a specification to say which requirement styles it uses" (`qa-consistent-style-tell-readers`), beside RFC 7322.
- L2.9: disputed-accepted — ETSI is neither among research.json's sources nor named by any claim. Naming it would claim support the research lacks, and R1.6 removed it.
- L2.10: disputed-accepted — no verdict names a Bikeshed severity claim. Spectral is backed by `spectral-only-errors-fail` and `spectral-fail-severity`.
- L2.11: disputed-accepted — no verdict names an idnits or OASIS claim about narrowing requirement forms. The negations survive in the rationale's next sentence and in `no-mixed-case-negation` and `no-may-not-for-prohibition`.
- L2.12: disputed-accepted — W3C wiki RfcKeywords is not a research source. R1.6 required the reference list to equal research.json `sources`.
- L2.13: disputed-accepted — the OASIS Keyword Guidelines page is not a research source (R1.6).
- L2.14: disputed-accepted — the ETSI requirements FAQ is not a research source (R1.6).
- L2.15: disputed-accepted — plainlanguage.gov is not a research source, and no verdict names `plainlanguage-must-not-shall`. The must/shall point stays in `use-core-keyword-subset` from `iso-no-must-for-shall`.
- L2.16: disputed-accepted — research cites the fantasai post 0019 (`fantasai-ordinary-sense-editorial-error`), not 0016, and 0019 is listed.
- L2.17: disputed-accepted — research cites the Caceres post 0020 (`caceres-avoid-lowercase-in-non-normative`), not 0024, and 0020 is listed.
- L2.18: disputed-accepted — ReSpec documentation is not a research source (R1.6).
- L2.19: disputed-accepted — the idnits source file is not a research source. `idnits-boilerplate-warning` is sourced to msg00292, which is listed.
- L2.20: disputed-accepted — Vale MinAlertLevel is not a research source. Vale's behavior is cited from docs.vale.sh/topics/styles and /topics/cli, and both are listed.
- L2.21: disputed-accepted — GitHub's default-setup page is not a research source. "Configurable per check" stands on `github-threshold-configurable` and `sarif-configuration-override`.
- L2.22: disputed-accepted — `gf-rfc-keywords` is contradicted, and research.md puts it at SHOULD from `rfc8174-keywords-not-required` and `qa-keywords-easy-to-spot`. Restoring the MUST would outrun the claims, and `gf-rfc-keywords-prior` cannot be cited (criteria 4).
- L2.23: disputed-accepted — the UPPERCASE MUST is the `keyword-case-convention` slot (routing.md "## Slots"). The RFC 8174 option, "all capitals with emphasis adding no meaning", stays in `## Slots`, and the reading side stays MUST in `keywords-meaningful-only-in-uppercase`.
- L2.24: disputed-accepted — the rule is contradicted and merged into `gf-rfc-keywords` at SHOULD (renames.json). research.md puts it at SHOULD.
- L2.25: disputed-accepted — the rule is contradicted and merged into `gf-rfc-keywords` at SHOULD (renames.json). research.md puts it at SHOULD despite `qa-requirements-imperative-mandatory`, and the intro still says the keywords carry RFC 2119's meanings.
- L2.26: disputed-accepted — `rfc2119-should-not-weigh-before-implementing` says "should be understood", so only the SHOULD case (`rfc2119-should-weigh-before-deviating`, "must be understood") carries MUST. The split was R1.1's fix.
- L2.27: disputed-accepted — the rule is contradicted and cites the refuted `rfc9325-document-compelling-reasons`. research.md puts the documented-reason half at SHOULD. The MUST half is in `must-is-absolute-requirement`, and "unless" survives as "skipping one only for a documented reason".
- L2.28: disputed-accepted — the rule is contradicted, and research.md puts approval at zero FAIL at SHOULD, as a default. "Only after" and "without approving" are restored this round (see L2.2).
- L2.29: disputed-accepted — "one consistent style" is now its own rule, `keep-one-requirement-style` (`qa-whatever-style-stick-to-it`), split out by R1.5. The rest stays in `state-how-keywordless-text-is-read`.
- L2.30: disputed-accepted — the 'MAY NOT' requirement and its reason are word for word in `no-may-not-for-prohibition` and its build line. renames.json maps the old name to `no-mixed-case-negation` because it takes one survivor per name.
- L2.31: disputed-accepted — "only because" would contradict `duerst-shall-rare-in-prose` ("partly"). The set-equality wording was removed by R1.4. One set, never mixed, and no 'must' with 'shall' are in `use-core-keyword-subset` and its build line. No verdict names `oasis-iso-keywords-by-definition`.
- L2.32: disputed-accepted — "UPPERCASE where used normatively" and "bold adds none" fix the slot's value, which criteria 5 forbids. The reviewer line checks the case the slot sets, and it keeps the RFC 2119 reading, the UPPERCASE form under RFC 8174 and approval only after zero FAIL findings.

## Lint

I ran /lint-artifact on cookbook/guidelines/cookbook/authoring/requirement-keywords (guideline, v1.0.2), with cookr run as the prompt gives. It linted the compiled doc and committed nothing. Result: Pass 17 | Warn 1 | Fail 0, RESULT: CLEAN.

- All of FM-01 to FM-13 pass:
  - The id is a valid UUID, the index entry matches, and the type is guideline.
  - The version is semver, the required fields are present, the license is MIT, and the copyright is set.
  - The dates are ISO dates, the summary is not empty, and the H1 matches the title.
  - The related UUIDs resolve, and `cookr validate` reports nothing for this artifact.
  - The Change History has 3 rows, and there is no placeholder text.
- GF-01 to GF-03 pass: a summary under the H1, structured guidance, and MUST, SHOULD and MAY in use.
- WARN GF-04: there is no `## Compliance` section. The roled layout has no Compliance part, so this is advisory.
- Repo-wide, `cookr validate` reports `unknown-claim` findings in other topics' research (for example guidelines/testing). None involve this artifact.

lint: clean

verdict: pass
