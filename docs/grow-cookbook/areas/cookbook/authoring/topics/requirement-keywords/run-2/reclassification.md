# Re-classification: requirement-keywords lossless failures

The deciding records are `lossless-2.md` (L2.1 to L2.32) and `lossless-3.md` (L3.1 to L3.42). L3.1 is the "Lost sentence, accounted for nowhere" line, and L3.2 to L3.42 are the 41 "Lossless failure" lines in order. L2 ids follow `disputes.md`.

## What decided the classes

- **Routed rules.** The run JSON's `returned` and `replaced` lists are empty because L3 ran on the cookr from before 63b488e8. I took routing from `routing.md` and the research.json verdicts:
  - **Replaced** (contradicted): `gf-rfc-keywords`, `use-rfc-2119-keywords-for-behavioral-requirements`, `rule-uses-rfc-2119-keywords`, `follow-must-address-should-checks`, `approve-on-zero-fail`.
  - **Returned:** `gf-rfc-keywords-uppercase`. It is a slot verdict. The fixed cookr's `_routed` counts a slot verdict's prior quote as `returned`, and routing.md says the old value "returns as the team's setting". This is the "1 returned" in integrate.md.
  - **Not routed.** Every other rule is `supported`. The split of `no-mixed-case-negation-or-may-not` and the merge of `one-keyword-set-never-mixed` into `use-core-keyword-subset` are reviewer splits and merges, not routings.
- **Retired sources.** I compared base research.json (b4b0dac) with the current one. All 10 reference-line failures are URLs that base research named and the new research does not, so the fixed cookr's `retired` kind (63b488e8) routes each of them.
- **The rest of (b).** These are rationale clauses whose only evidence was a claim on a source the research dropped: ETSI, OASIS `?p=3585`, idnits on GitHub, and Bikeshed `--die-on`. No claim in the current research.json supports them, and no rule-ownership-and-strength rule routes a rationale clause.
- **Sub-tags on (c).** Under the strict test, any failure not shown to be (a) or (b) is (c). I tag each (c) row so a real loss can be told apart from bookkeeping:
  - `[lost]`: the content is gone from the artifact.
  - `[split]`: the content is in the artifact but outside the entry's targets. This includes a split or merge, or a mis-targeted entry.
  - `[mixed]`: the content is several routed rules plus content that is still carried. No single `follows` can cover it.
  - `[carried]`: the content is in the targets, and only a stale pin, a tripwire or a missing entry fails it.

## lossless-2.md (32)

| id | short sentence | class | routed rule (a) / why (b, c) |
|---|---|---|---|
| L2.1 | `gf-rfc-keywords-uppercase`: every keyword used normatively is UPPERCASE | a | gf-rfc-keywords-uppercase (returned, slot) |
| L2.2 | `approve-on-zero-fail`: stamped only after zero FAIL; failing run reports | a | approve-on-zero-fail (replaced) |
| L2.3 | `keywords-meaningful-only-in-uppercase`: keyword meant for BCP 14 is uppercase… | c | [carried] Supported rule. The declared-convention build line and the rule carry it; only the "14"/"unless" tripwire fails it. |
| L2.4 | `use-core-keyword-subset`: rules use MUST…MAY, and MUST rather than SHALL | c | [split] The round-2 build line carries it, but the entry targets the review bar and the rule instead. |
| L2.5 | `one-keyword-set-never-mixed`: one keyword set, never 'must' and 'shall' | c | [split] Merged, not routed. use-core-keyword-subset carries it, but the entry names only the informative rationale. |
| L2.6 | Every MUST rule is kept, with no exception: (10 names) | c | [mixed] Six routed rules moved off the MUST list; four supported ones are still there. One follows cannot cover it. |
| L2.7 | Every SHOULD rule was checked…: (11 names) | c | [carried] All are listed under their own or renamed names. The negation and the "1" come from code-span names (defect 9e51bece). |
| L2.8 | rationale: RFC 7322 cite-or-interpret; W3C QA says which styles | c | [carried] Both claims remain, and the round-2 rationale holds both halves; only the matcher's "7322" tripwire fails it. |
| L2.9 | rationale: W3C QA, MoS, Infra and ETSI keep requirement language out | b | ETSI source dropped by the research (etsi-requirements-only-normative gone); the other three are carried. |
| L2.10 | rationale: Vale, ESLint, markdownlint, SARIF, Bikeshed, GitHub: errors only | b | Bikeshed severity rested on bikeshed-die-on, which is no claim now; the rest is carried (Spectral added). |
| L2.11 | rationale: QA, Infra, idnits, OASIS, ISO/IEC narrow requirement forms | b | idnits-GitHub and OASIS sources dropped; the rest is carried. The tripwire negation comes from a code-span name (defect 9e51bece). |
| L2.12 | [W3C wiki: RfcKeywords] | b | Retired: base research named the URL and the current research does not (63b488e8). |
| L2.13 | [OASIS: Keyword Guidelines…] | b | Retired source (63b488e8). |
| L2.14 | [ETSI: What about requirements…] | b | Retired source (63b488e8). |
| L2.15 | [plainlanguage.gov: Shall and must] | b | Retired source (63b488e8). |
| L2.16 | [fantasai: RFC2119 Styling (spec-prod 0016)] | b | Retired source (63b488e8). |
| L2.17 | [Marcos Caceres: Re: RFC2119 Styling (spec-prod 0024)] | b | Retired source (63b488e8). |
| L2.18 | [ReSpec documentation] | b | Retired source (63b488e8). |
| L2.19 | [IETF idnits] | b | Retired source (63b488e8). |
| L2.20 | [Vale: MinAlertLevel] | b | Retired source (63b488e8). |
| L2.21 | [GitHub: Editing your configuration of default setup] | b | Retired source (63b488e8). |
| L2.22 | **gf-rfc-keywords**: MUST use RFC 2119 keywords… | a | gf-rfc-keywords (replaced). The routed rule's own prior text; citation not stripped (defect 63b488e8). |
| L2.23 | **gf-rfc-keywords-uppercase**: MUST be UPPERCASE; bold adds no meaning | a | gf-rfc-keywords-uppercase (returned, slot); defect 63b488e8 |
| L2.24 | **use-rfc-2119-keywords-for-behavioral-requirements**: MUST… | a | use-rfc-2119-keywords-for-behavioral-requirements (replaced); defect 63b488e8 |
| L2.25 | **rule-uses-rfc-2119-keywords**: Use RFC 2119 keywords… | a | rule-uses-rfc-2119-keywords (replaced); defect 63b488e8 |
| L2.26 | **should-is-recommendation**: …deviator MUST first weigh… | c | [lost] Supported rule. Weighing before a SHOULD NOT behavior drops from MUST to SHOULD: a weakened keyword with no routing. |
| L2.27 | **follow-must-address-should-checks**: MUST follow MUST, address SHOULD | a | follow-must-address-should-checks (replaced); defect 63b488e8 |
| L2.28 | **approve-on-zero-fail**: MUST run lint, stamp only at zero FAIL | a | approve-on-zero-fail (replaced); defect 63b488e8 |
| L2.29 | **state-how-keywordless-text-is-read**: one consistent style; tell readers | c | [split] "One consistent style" is split into keep-one-requirement-style, outside the targets; the claim is still supported. |
| L2.30 | **no-mixed-case-negation-or-may-not**: no 'MUST not', no 'MAY NOT' | c | [split] The MAY NOT clause and its reason sit in no-may-not-for-prohibition, outside the targets. |
| L2.31 | **one-keyword-set-never-mixed**: RFC or ISO set; by definition; only because | b | "Either set" and "keywords by definition" rested on retired OASIS claims; no claim supports "only because" (now partly); the rest is carried. |
| L2.32 | Reviewer: RFC 2119 keyword, UPPERCASE, bold adds none, zero FAIL | c | [mixed] UPPERCASE and bold come from the returned slot rule, the keyword from gf-rfc-keywords, approval from approve-on-zero-fail; reading as RFC 2119 defines is carried. |

## lossless-3.md (42)

| id | short sentence | class | routed rule (a) / why (b, c) |
|---|---|---|---|
| L3.1 | **keywords-meaningful-only-in-uppercase**: reader MUST take only UPPERCASE… | c | [carried] The same rule holds it ("BCP 14 meaning", "unless" added); there was no lossless.json entry at the run. |
| L3.2 | `gf-rfc-keywords`: every requirement uses one of MUST…MAY | a | gf-rfc-keywords (replaced) |
| L3.3 | `gf-rfc-keywords-uppercase`: every keyword used normatively is UPPERCASE | a | gf-rfc-keywords-uppercase (returned, slot) |
| L3.4 | `rule-uses-rfc-2119-keywords`: every rule states MUST…MAY | a | rule-uses-rfc-2119-keywords (replaced) |
| L3.5 | `must-is-absolute-requirement`: every MUST followed, no deviation | c | [carried] Supported. The build line and the rule carry it; the pin is stale. |
| L3.6 | `should-is-recommendation`: every SHOULD/SHOULD NOT deviation weighed | c | [carried] Both weigh lines are in the build bar and the reviewer line; the pin is stale. |
| L3.7 | `approve-on-zero-fail`: stamped only after zero FAIL; failing run reports | a | approve-on-zero-fail (replaced) |
| L3.8 | `keywords-meaningful-only-in-uppercase`: BCP 14 keyword uppercase, unless… | c | [carried] The build line and the rule carry it, with "BCP 14" and "unless" restored; the pin is stale. |
| L3.9 | `use-core-keyword-subset`: rules use MUST…MAY, MUST rather than SHALL | c | [split] Verbatim in the current build line, but the entry targets the review bar and the rule. |
| L3.10 | `no-mixed-case-negation-or-may-not`: no 'MUST not' or 'MAY NOT' | c | [carried] The reviewer line and both split build lines carry it; the pin is stale. |
| L3.11 | `one-keyword-set-never-mixed`: one keyword set, never 'must'/'shall' | c | [split] Merged, not routed. Verbatim in the build line, but the entry names only the rationale. |
| L3.12 | Every MUST rule is kept, with no exception: (10 names) | c | [mixed] Six routed rules moved off the MUST list; four supported ones remain. The pin is stale. |
| L3.13 | Every SHOULD rule was checked…: (11 names) | c | [carried] All are listed. The negation and the "1" come from code-span names (defect 9e51bece). |
| L3.14 | rationale: RFC 8174 uppercase only; stray lowercase is error or hidden req | c | [carried] Held in the rationale and keywords-meaningful-only-in-uppercase; the pin is stale. |
| L3.15 | rationale: RFC 7322 cite-or-interpret; W3C QA says which styles | c | [carried] Verbatim in the current rationale; the pin is stale. |
| L3.16 | rationale: W3C QA, MoS, Infra and ETSI keep requirement language out | b | ETSI source dropped by the research; the other three are carried. |
| L3.17 | rationale: Vale, ESLint, markdownlint, SARIF, Bikeshed, GitHub: errors only | b | No claim supports Bikeshed severity now (bikeshed-die-on gone); the rest is carried. |
| L3.18 | rationale: QA, Infra, idnits, OASIS, ISO/IEC narrow requirement forms | b | idnits-GitHub and OASIS sources dropped. The tripwire negation comes from a code-span name (defect 9e51bece). |
| L3.19 | [W3C wiki: RfcKeywords] | b | Retired source (63b488e8). |
| L3.20 | [OASIS: Keyword Guidelines…] | b | Retired source (63b488e8). |
| L3.21 | [ETSI: What about requirements…] | b | Retired source (63b488e8). |
| L3.22 | [plainlanguage.gov: Shall and must] | b | Retired source (63b488e8). |
| L3.23 | [fantasai: RFC2119 Styling (spec-prod 0016)] | b | Retired source (63b488e8). |
| L3.24 | [Marcos Caceres: Re: RFC2119 Styling (spec-prod 0024)] | b | Retired source (63b488e8). |
| L3.25 | [ReSpec documentation] | b | Retired source (63b488e8). |
| L3.26 | [IETF idnits] | b | Retired source (63b488e8). |
| L3.27 | [Vale: MinAlertLevel] | b | Retired source (63b488e8). |
| L3.28 | [GitHub: Editing your configuration of default setup] | b | Retired source (63b488e8). |
| L3.29 | **gf-rfc-keywords**: MUST use RFC 2119 keywords… | a | gf-rfc-keywords (replaced); defect 63b488e8 |
| L3.30 | **gf-rfc-keywords-uppercase**: MUST be UPPERCASE; bold adds no meaning | a | gf-rfc-keywords-uppercase (returned, slot); defect 63b488e8 |
| L3.31 | **use-rfc-2119-keywords-for-behavioral-requirements**: MUST… | a | use-rfc-2119-keywords-for-behavioral-requirements (replaced); defect 63b488e8 |
| L3.32 | **rule-uses-rfc-2119-keywords**: Use RFC 2119 keywords… | a | rule-uses-rfc-2119-keywords (replaced); defect 63b488e8 |
| L3.33 | **should-is-recommendation**: …deviator MUST first weigh… | c | [lost] Supported rule. Weighing before a SHOULD NOT behavior drops from MUST to SHOULD: a weakened keyword with no routing. |
| L3.34 | **follow-must-address-should-checks**: MUST follow MUST, address SHOULD | a | follow-must-address-should-checks (replaced); defect 63b488e8 |
| L3.35 | **approve-on-zero-fail**: MUST run lint, stamp only at zero FAIL | a | approve-on-zero-fail (replaced); defect 63b488e8 |
| L3.36 | **lowercase-keyword-in-rule-text-flagged**: linter SHOULD flag lowercase… | c | [carried] The current rule is word for word; only the citation changed, which cookr counts as rewording. The pin is stale. |
| L3.37 | **state-how-keywordless-text-is-read**: one consistent style; tell readers | c | [split] "One consistent style" is split into keep-one-requirement-style, outside the targets; the claim is still supported. |
| L3.38 | **use-core-keyword-subset**: SHOULD limit to MUST…MAY, MUST not SHALL | c | [carried] The rule describes the five keywords and the build-bar target names them; a tripwire on "SHOULD". |
| L3.39 | **no-mixed-case-negation-or-may-not**: no 'MUST not', no 'MAY NOT' | c | [split] The MAY NOT clause and its reason sit in no-may-not-for-prohibition, outside the targets. |
| L3.40 | **one-keyword-set-never-mixed**: RFC or ISO set; by definition; only because | b | "Either set" and "by definition" rested on retired OASIS claims; no claim supports "only"; the rest is carried. |
| L3.41 | Reviewer: RFC 2119 keyword, UPPERCASE, bold adds none, zero FAIL | c | [mixed] UPPERCASE and "bold adds none" come from the returned slot rule, plus gf-rfc-keywords and approve-on-zero-fail; the rest is carried. |
| L3.42 | Reviewer: per SHOULD rule, form, interpretation, informative, one set… | c | [carried] Every item is in the current reviewer line; the pin is stale. |

## Counts

| record | (a) | (b) | (c) | total |
|---|---|---|---|---|
| lossless-2 | 8 | 14 | 10 | 32 |
| lossless-3 | 10 | 14 | 18 | 42 |

(b) breakdown, the same in both records:
- 10 retired reference lines, which the fixed cookr routes;
- 4 not routed by any rule: the ETSI, Bikeshed-severity and idnits/OASIS rationale lines, and the one-keyword-set-never-mixed rule.

(c) breakdown:

| record | [lost] | [split] | [mixed] | [carried] |
|---|---|---|---|---|
| L2 | 1 (L2.26) | 4 (L2.4, L2.5, L2.29, L2.30) | 2 (L2.6, L2.32) | 3 (L2.3, L2.7, L2.8) |
| L3 | 1 (L3.33) | 4 (L3.9, L3.11, L3.37, L3.39) | 2 (L3.12, L3.41) | 11 |

Known cookr defects:

| defect | L2 | L3 |
|---|---|---|
| Code-span rule name lends a negation or number (9e51bece) | L2.7, L2.11 | L3.13, L3.18 |
| Routed rule's citation not stripped (63b488e8) | L2.22–25, L2.27, L2.28 | L3.29–32, L3.34, L3.35 |

The 10 retired reference lines in each record are cleared by the same 63b488e8 commit, by its separate `retired` kind.

## Three verbatim (b) sentences

These are the same base sentences in both records.

lossless-2 (L2.9, L2.10, L2.11) and lossless-3 (L3.16, L3.17, L3.18):

1. "`no-keywords-in-non-normative-text`: the W3C QA Framework, the W3C Manual of Style, WHATWG Infra and ETSI keep requirement language out of informative text."
2. "`keyword-sets-finding-severity`, `warn-findings-do-not-block`, `approve-on-zero-fail`: Vale, ESLint, markdownlint, SARIF, Bikeshed and GitHub code scanning all separate errors from warnings, and by default only errors fail a run."
3. "`one-keyword-per-requirement`, `use-core-keyword-subset`, `no-mixed-case-negation-or-may-not`, `one-keyword-set-never-mixed`: the W3C QA Framework, WHATWG Infra, IETF idnits, OASIS and ISO/IEC each narrow the forms a requirement can take so that it reads one way."

## Void verdict

**The stop is not void.** Both deciding records hold (c) failures: 10 in L2 and 18 in L3.

- **A real loss in each record.** L2.26 and L3.33 drop weighing before a SHOULD NOT behavior from MUST to SHOULD on a `supported` rule. This is a weakened keyword that no routing accounts for.
- **Split-away content in each record.** In L2.29/L2.30 and L3.37/L3.39, the meaning lives in rules outside the entry's targets.
- **The (b) count makes no difference.** Four (b) items per record are not routed by any rule (the ETSI, Bikeshed and idnits/OASIS rationale lines and one-keyword-set-never-mixed) and so count as genuine. Even with them set aside, the stop stands.

Where this departs from integrate.md:
- **The slot items.** Integrate counted the UPPERCASE judged fail (L3.3) and "bold adds none" as genuine. Under this test, L3.3 is (a), because the slot rule's prior quote is `returned`. The reviewer line L3.41 is (c) only because it mixes three routed rules with carried content.
- **The keyword-subset tripwires.** Integrate counted the `use-core-keyword-subset` and `one-keyword-set-never-mixed` tripwires as losses. Their content is verbatim in the current build bar; the failures come from mis-targeted entries.
