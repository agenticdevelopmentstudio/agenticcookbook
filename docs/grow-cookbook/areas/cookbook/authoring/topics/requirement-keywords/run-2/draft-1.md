---
id: 456f23bd-4523-47e8-9541-073ac046f2ad
title: "Requirement Keywords"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-21
modified: 2026-12-01
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How cookbook rules use RFC 2119 keywords: their meanings, a declared case convention, keywordless and informative text, lint severity and approval."
platforms: []
tags:
  - authoring
  - requirement-keywords
  - rfc-2119
  - keyword-case
  - normative-text
  - lint-severity
depends-on: []
related:
  - 99eb40d3-98a6-4213-9fee-f8a62694dba4
  - 04fe1298-3880-4584-8a4a-c7a538eb5193
  - 0eab597e-13c6-4678-ac9f-4384d1aec25d
references:
  - https://www.rfc-editor.org/rfc/rfc2119.txt
  - https://www.rfc-editor.org/rfc/rfc8174.txt
  - https://www.rfc-editor.org/rfc/rfc7322.txt
  - https://www.rfc-editor.org/rfc/rfc9325.txt
  - https://www.w3.org/TR/qaframe-spec/
  - https://www.w3.org/guide/manual-of-style/
  - https://www.w3.org/wiki/RfcKeywords
  - https://infra.spec.whatwg.org/
  - https://www.oasis-open.org/?p=3585
  - https://www.mhonarc.org/archive/html/ietf/2011-09/pdfBUKoWRBJxm.pdf
  - https://portal.etsi.org/Services/editHelp/Search/FAQs/Requirements
  - https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/conversational/shall-and-must.md
  - https://wiki.ietf.org/group/iesg/archive/draft2119boilerplatesuggestions
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0016.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0017.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0018.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0019.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0020.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0021.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0022.html
  - https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0024.html
  - https://respec.org/docs/
  - https://speced.github.io/bikeshed/
  - https://raw.githubusercontent.com/ietf-tools/idnits/main/idnits
  - https://www.mhonarc.org/archive/html/ietf/2017-06/msg00292.html
  - https://docs.vale.sh/topics/styles
  - https://docs.vale.sh/topics/cli
  - https://vale.sh/docs/keys/minalertlevel
  - https://eslint.org/docs/latest/use/configure/rules
  - https://eslint.org/docs/latest/use/command-line-interface
  - https://raw.githubusercontent.com/stoplightio/spectral/develop/docs/guides/2-cli.md
  - https://github.com/DavidAnson/markdownlint
  - https://github.com/DavidAnson/markdownlint-cli2
  - https://docs.oasis-open.org/sarif/sarif/v2.1.0/errata01/os/sarif-v2.1.0-errata01-os-complete.html
  - https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/triaging-code-scanning-alerts-in-pull-requests
  - https://docs.github.com/en/code-security/code-scanning/managing-your-code-scanning-configuration/editing-your-configuration-of-default-setup
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-12-01"
triggers:
  - recipe-authoring
  - artifact-authoring
---

# Requirement Keywords

Cookbook rules state their obligation with the requirement keywords of RFC 2119 and RFC 8174 (BCP 14). The keyword says how firm a rule is, so it decides how a builder follows the rule, how a reviewer judges it, and how severe a lint finding against it is.

This guideline covers which keywords a rule uses, in which case they carry their defined meaning, how a requirement with no keyword is read, how normative and informative text are kept apart, how a rule's keyword sets a lint finding's severity, and which severities block `/approve-artifact`. What earns a rule its strength, and how a guideline is laid out, belong to other topics. The keywords MUST, MUST NOT, SHOULD, SHOULD NOT and MAY in this guideline carry the meanings RFC 2119 defines, in the case the team's `keyword-case-convention` sets. Following this guideline means keeping every MUST rule below and addressing every SHOULD rule.

## Rules

- **gf-rfc-keywords**: A rule SHOULD state each behavioral requirement with an RFC 2119 keyword to indicate its obligation level, since the keywords make conformance requirements easy to spot, though normative text does not need them: an imperative or an 'is' statement can carry the force of an absolute requirement when the document says so. (claims: rfc8174-keywords-not-required, qa-consistent-style-tell-readers, qa-keywords-easy-to-spot, qa-requirements-imperative-mandatory, atkins-is-statements-must-equivalent)
- **keyword-case-follows-convention**: An artifact SHOULD write each keyword it uses normatively in the case, and with the emphasis, that the team's `keyword-case-convention` sets and its keyword statement declares, since sources declare different cases: RFC 8174 gives the defined meaning to all capitals only, while WHATWG Infra, Bikeshed and the W3C QA Framework declare lowercase or bold lowercase forms normative. (claims: rfc8174-uppercase-only-meaning, rfc8174-lowercase-normal-meaning, rfc7322-cite-or-specify-interpretation, infra-lowercase-willful-violation, bikeshed-lowercase-conformance-text, qa-bold-lowercase-normative, iesg-declare-lowercase-convention)
- **must-is-absolute-requirement**: A builder or reviewer MUST treat a rule's MUST as an absolute requirement and its MUST NOT as an absolute prohibition, from which no deviation is permitted. (claims: rfc2119-must-absolute, rfc2119-must-not-absolute-prohibition, iso-requirement-no-deviation)
- **should-is-recommendation**: A builder or reviewer MUST treat a rule's SHOULD as a recommendation, a preferred but not obligatory course, and its SHOULD NOT as a negative recommendation, a course deprecated but not prohibited; valid reasons to deviate can exist, and a builder who deviates MUST first understand and carefully weigh the full implications. (claims: rfc2119-should-weigh-before-deviating, rfc2119-should-not-weigh-before-implementing, iso-recommendation-preferred)
- **may-is-optional-behavior**: A builder or reviewer MUST treat a rule's MAY as marking an item RFC 2119 calls 'truly optional': a course of action permitted, not obligatory. (claims: rfc2119-may-truly-optional, iso-permission)
- **follow-must-address-should-checks**: A builder or reviewer SHOULD address every SHOULD check, skipping one only for a documented reason after understanding and weighing its full implications, as well as following every check of an absolute requirement; skipping a SHOULD check leaves conformance at the level of the absolute requirements alone. (claims: rfc2119-must-absolute, rfc2119-should-weigh-before-deviating, rfc9325-document-compelling-reasons, qa-conformance-levels)
- **approve-on-zero-fail**: By default `/approve-artifact` SHOULD run `/lint-artifact` on a cookbook artifact and stamp the frontmatter with approval metadata only when it passes with zero FAIL findings, the error level; when it fails, it reports the issues and does not approve. (claims: eslint-error-for-merge-enforcement, github-code-scanning-error-fails-check, vale-only-errors-exit-nonzero, spectral-only-errors-fail)
- **keywords-meaningful-only-in-uppercase**: Where the cookbook follows BCP 14 as RFC 8174 states it, a reader MUST take only the UPPERCASE form of a keyword as carrying its defined meaning; the same word not capitalized has its normal English meaning and states no requirement, so changing a keyword's case is a material change to the requirement. A document that declares a different convention, as WHATWG Infra's willful violation of RFC 8174 gives the lowercase forms the same meaning, is read by its declaration. (claims: rfc8174-uppercase-only-meaning, rfc8174-lowercase-normal-meaning, infra-lowercase-willful-violation, rfc7322-cite-or-specify-interpretation, iesg-should-means-should-disagreement)
- **lowercase-keyword-in-rule-text-flagged**: Where only UPPERCASE keywords carry meaning, the linter SHOULD flag a keyword word written in lowercase in a named rule's text for manual review, since a document rarely avoids every ordinary-sense use, a keyword used in its ordinary sense is an editorial error to reword, and fixing it by changing its case changes the requirement. (claims: sperberg-mcqueen-all-instances-fails, fantasai-ordinary-sense-editorial-error, atkins-lint-unmarked-keywords, eslint-warn-for-manual-review, atkins-all-uses-2119-confusing, rfc8174-uppercase-only-meaning)
- **state-the-keyword-interpretation**: A document that uses the keywords SHOULD state their interpretation near its beginning, either by citing RFC 2119 with the BCP 14 boilerplate, which names the keywords and says they carry that meaning only in all capitals, or by specifying its own interpretation, as Bikeshed's generated conformance text declares its keywords are not in uppercase; a linter SHOULD warn when keywords are present and that statement is missing. (claims: rfc2119-incorporate-phrase, rfc8174-boilerplate, rfc7322-cite-or-specify-interpretation, bikeshed-lowercase-conformance-text, idnits-boilerplate-warning)
- **state-how-keywordless-text-is-read**: A document SHOULD state its requirements in one consistent style and tell readers which styles it uses and how to tell them apart, because normative text does not need a keyword: an 'is' statement or an algorithm step can be MUST-equivalent, and everything outside assertions, diagrams, examples and notes can be normative. (claims: qa-consistent-style-tell-readers, rfc8174-keywords-not-required, atkins-is-statements-must-equivalent, infra-must-implied-in-algorithm, infra-non-normative-by-default)
- **no-keywords-in-non-normative-text**: Informative content, such as examples, notes and sections marked informative, SHOULD NOT use the keywords in any case; requirements belong only in normative text, and a linter MAY flag a keyword found in a non-normative section. (claims: mos-no-keywords-in-informative, infra-keywords-not-in-non-normative, qa-avoid-normative-language-in-informative, caceres-avoid-lowercase-in-non-normative, atkins-lint-unmarked-keywords)
- **keyword-sets-finding-severity**: By default a lint check SHOULD take its finding's severity from the keyword of the rule it checks: a broken MUST or MUST NOT is a FAIL, the analogue of an error, a serious problem; a missed SHOULD or SHOULD NOT is a WARN, a problem below error; a MAY gives no finding beyond, at most, a note of an opportunity to improve. The level stays configurable per check. (claims: sarif-level-error, sarif-level-warning, sarif-level-note, eslint-severity-levels, eslint-error-for-merge-enforcement, qa-requirements-imperative-mandatory, qa-good-practices-should, vale-rule-levels, vale-level-configurable, markdownlint-error-warning-config, sarif-configuration-override)
- **warn-findings-do-not-block**: By default WARN findings SHOULD NOT fail a lint run or block approval; only FAIL findings do. (claims: eslint-severity-levels, eslint-max-warnings, vale-only-errors-exit-nonzero, spectral-only-errors-fail, spectral-fail-severity, markdownlint-cli2-exit-codes, github-code-scanning-error-fails-check, github-threshold-configurable)
- **one-keyword-per-requirement**: Each requirement SHOULD take the form subject, one keyword, operation, where the operation is a verb naming what the subject does, in the active form 'X MUST do Y' rather than the passive 'X MUST be Y'. (claim: qa-subject-keyword-operation)
- **use-core-keyword-subset**: Rules SHOULD limit themselves to MUST, MUST NOT, SHOULD, SHOULD NOT (the negative form of SHOULD) and MAY, using MUST rather than SHALL. (claims: infra-limit-to-core-keywords, atkins-infra-subset-good, rfc2119-must-absolute, rfc2119-should-not-weigh-before-implementing)
- **no-mixed-case-negation-or-may-not**: A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT. (claims: iso-no-may-not, rfc2119-must-not-absolute-prohibition, rfc8174-uppercase-only-meaning)
- **one-keyword-set-never-mixed**: An artifact SHOULD use one keyword set, the RFC 2119 set or the ISO/IEC verbal forms, keep to it, and never mix the two, nor use 'must' and 'shall' together; the ISO/IEC forms are keywords by definition rather than typography, and work without capitals only because those verbs are never used in non-standard senses. (claims: iso-no-must-for-shall, qa-whatever-style-stick-to-it, sperberg-mcqueen-iso-without-uppercase, duerst-shall-rare-in-prose, iso-requirement-no-deviation)
- **keywords-only-where-required**: An author SHOULD use the keywords with care and sparingly, only where a requirement actually needs one, so that marking them distinctly keeps conformance requirements easy to spot and helps readers focus on what is and is not a requirement. Sources differ on formatting beyond case: the W3C Manual of Style asks for an em element with the rfc2119 class, and a spec editor recommends dropping that requirement. (claims: rfc2119-use-sparingly, qa-keywords-easy-to-spot, sperberg-mcqueen-focuses-attention, mos-uppercase-em-rfc2119, atkins-drop-formatting-requirement)
- **label-normative-and-informative-content**: A document SHOULD determine whether each part of its content is normative or informative and label it as such, treating figures, examples and notes as informative and all other text as normative unless it is marked non-normative. (claims: qa-label-normative-informative, mos-examples-notes-informative, infra-non-normative-by-default, bikeshed-normative-except-marked)
- **non-keyword-verbs-in-informative-text**: Informative text SHOULD use words such as encouraged, discouraged, can, could and might where a keyword would otherwise appear, keeping 'can' for ability or possibility rather than permission, instead of loose rewordings such as 'need to' or 'ought to'. (claims: infra-non-normative-alternatives, iso-can-vs-may, iesg-rewording-reduces-clarity)

## Slots

- `keyword-case-convention`: which case, and which emphasis, gives a keyword its defined meaning in the team's artifacts, stated in each artifact's keyword statement; it takes all capitals with emphasis adding no meaning (RFC 8174), lowercase declared normative (WHATWG Infra, Bikeshed), or bold lowercase declared normative (the W3C QA Framework).

## Reading a keyword

This part is informative. The table says what a keyword means once it is written.

| Keyword | Meaning | Lint finding when broken |
|---------|---------|--------------------------|
| MUST | Absolute requirement | FAIL |
| MUST NOT | Absolute prohibition | FAIL |
| SHOULD | Recommendation; deviate only after weighing the implications | WARN |
| SHOULD NOT | Negative recommendation; do it only after weighing the implications | WARN |
| MAY | Left to choice | none, at most a note |

What earns a rule its MUST or SHOULD in the first place, and who decides each kind of statement, is set by [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d).

## Writing a requirement

This part is informative.

1. Name the subject: the artifact, builder, reviewer or check the rule binds.
2. Pick one keyword, in the case the document's declared convention gives it.
3. Name the operation as an active verb.
4. Keep the keyword out of examples, notes and rationale.
5. In informative text, write encouraged, discouraged, can, could or might where a keyword would otherwise go.

## Examples

This part is informative.

Good: "A migration MUST record its schema version."

Weak, passive: "The schema version MUST be recorded."

Wrong, mixed-case negation: "A migration MUST not drop a column."

Wrong, not a keyword: "A client MAY NOT retry."

Informative wording: "A migration can also record its author."

## What a reviewer looks for

Checks that each keyword is read as RFC 2119 defines it, and that only the form the document's declared convention gives a keyword carries its defined meaning, the UPPERCASE form where the cookbook follows RFC 8174. For each SHOULD rule, checks whether the change keeps it or states why it skips it: an RFC 2119 keyword on every requirement, written in the case the team's `keyword-case-convention` sets; the form subject, keyword, operation; the stated keyword interpretation; normative and informative content labelled, with keywords kept out of informative text and non-keyword verbs used there; one keyword set, with no 'MUST not' or 'MAY NOT'; every SHOULD check addressed or skipped with a documented reason; lint severity taken from the keyword; and `/approve-artifact` stamping approval only at zero FAIL findings.

## A complete review must establish

- Every MUST rule is kept, with no exception: `must-is-absolute-requirement`, `should-is-recommendation`, `may-is-optional-behavior`, `keywords-meaningful-only-in-uppercase`
- Every SHOULD rule was checked, and is kept or the change says why not: `gf-rfc-keywords`, `keyword-case-follows-convention`, `follow-must-address-should-checks`, `approve-on-zero-fail`, `lowercase-keyword-in-rule-text-flagged`, `state-the-keyword-interpretation`, `state-how-keywordless-text-is-read`, `no-keywords-in-non-normative-text`, `keyword-sets-finding-severity`, `warn-findings-do-not-block`, `one-keyword-per-requirement`, `use-core-keyword-subset`, `no-mixed-case-negation-or-may-not`, `one-keyword-set-never-mixed`, `keywords-only-where-required`, `label-normative-and-informative-content`, `non-keyword-verbs-in-informative-text`

A review passes when it establishes every item above.

## A build must establish

- `gf-rfc-keywords`: every behavioral requirement states its obligation level with one of MUST, MUST NOT, SHOULD, SHOULD NOT or MAY
- `keyword-case-follows-convention`: every keyword used normatively is written in the case and emphasis the team's `keyword-case-convention` sets
- `must-is-absolute-requirement`: every MUST is followed and every MUST NOT avoided, with no deviation
- `should-is-recommendation`: every deviation from a SHOULD or SHOULD NOT was made only after its implications were weighed
- `may-is-optional-behavior`: no MAY item is treated as obligatory
- `follow-must-address-should-checks`: every SHOULD check is addressed, or skipped with a documented reason after its implications were weighed
- `approve-on-zero-fail`: approval metadata is stamped only after `/lint-artifact` reports zero FAIL findings, and a failing run reports its issues without approving
- `keywords-meaningful-only-in-uppercase`: every keyword meant to carry its BCP 14 meaning is uppercase, unless the document declares another convention
- `lowercase-keyword-in-rule-text-flagged`: the linter flags a lowercase keyword word in a named rule's text for review
- `state-the-keyword-interpretation`: the document states its keyword interpretation near its beginning
- `state-how-keywordless-text-is-read`: the document says which requirement styles it uses and how to tell them apart
- `no-keywords-in-non-normative-text`: no keyword appears in examples, notes or informative sections
- `keyword-sets-finding-severity`: each lint check's default severity follows its rule's keyword: FAIL for MUST, WARN for SHOULD, at most a note for MAY
- `warn-findings-do-not-block`: by default a run with only WARN findings neither fails nor blocks approval
- `one-keyword-per-requirement`: each requirement has one keyword in the form subject, keyword, operation, written actively
- `use-core-keyword-subset`: rules use MUST, MUST NOT, SHOULD, SHOULD NOT and MAY, and MUST rather than SHALL
- `no-mixed-case-negation-or-may-not`: no rule writes 'MUST not' or 'MAY NOT'
- `one-keyword-set-never-mixed`: the artifact uses one keyword set and never mixes 'must' and 'shall'
- `keywords-only-where-required`: keywords appear only where a requirement needs one
- `label-normative-and-informative-content`: each part is labelled normative or informative, with figures, examples and notes informative
- `non-keyword-verbs-in-informative-text`: informative text uses encouraged, discouraged, can, could or might in place of a keyword

## Rationale

This part is informative.

- `must-is-absolute-requirement`, `should-is-recommendation`, `may-is-optional-behavior`: RFC 2119 defines the three levels, and ISO/IEC Directives Part 2 draws the same lines with 'shall', 'should' and 'may'.
- `gf-rfc-keywords`, `state-how-keywordless-text-is-read`: RFC 8174 says normative text does not need the keywords, and the W3C QA Framework lists keywords, the imperative and descriptive assertions as styles, recommending keywords because they make requirements easy to spot.
- `keyword-case-follows-convention`, `keywords-meaningful-only-in-uppercase`, `lowercase-keyword-in-rule-text-flagged`: RFC 8174 gives the defined meaning to the uppercase forms only, while WHATWG Infra, Bikeshed and the W3C QA Framework each declare a different case, so the case is a convention the team sets and the document declares; under RFC 8174, a stray lowercase keyword is either an editorial error or a hidden requirement.
- `state-the-keyword-interpretation`, `state-how-keywordless-text-is-read`: RFC 7322 asks a document to cite RFC 2119 or give its own interpretation, and the W3C QA Framework asks a specification to say which requirement styles it uses.
- `follow-must-address-should-checks`: RFC 2119 asks for the implications of skipping a SHOULD to be weighed, and a current BCP expects a documented reason, while conformance can be claimed at the MUST level alone.
- `no-keywords-in-non-normative-text`, `label-normative-and-informative-content`, `non-keyword-verbs-in-informative-text`: the W3C QA Framework, the W3C Manual of Style and WHATWG Infra keep requirement language out of informative text and label which text is which, and Infra and ISO/IEC name the verbs informative text uses instead.
- `keyword-sets-finding-severity`, `warn-findings-do-not-block`, `approve-on-zero-fail`: Vale, ESLint, Spectral, markdownlint, SARIF and GitHub code scanning all separate errors from warnings, and by default only errors fail a run; since each threshold is configurable, gating on errors is a default rather than a requirement.
- `one-keyword-per-requirement`, `use-core-keyword-subset`, `no-mixed-case-negation-or-may-not`, `one-keyword-set-never-mixed`: the W3C QA Framework, WHATWG Infra and ISO/IEC each narrow the forms a requirement can take so that it reads one way.
- `keywords-only-where-required`: RFC 2119 asks for the keywords to be used sparingly, so that the ones that appear stand out.

## References

This part is informative; RFC 2119 and RFC 8174 are the normative references, and every other reference is informative.

- Normative: [RFC 2119: Key words for use in RFCs to Indicate Requirement Levels](https://www.rfc-editor.org/rfc/rfc2119.txt)
- Normative: [RFC 8174: Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words](https://www.rfc-editor.org/rfc/rfc8174.txt)
- Informative: [RFC 7322: RFC Style Guide](https://www.rfc-editor.org/rfc/rfc7322.txt)
- Informative: [RFC 9325: Recommendations for Secure Use of TLS and DTLS](https://www.rfc-editor.org/rfc/rfc9325.txt)
- Informative: [W3C QA Framework: Specification Guidelines](https://www.w3.org/TR/qaframe-spec/)
- Informative: [W3C Manual of Style](https://www.w3.org/guide/manual-of-style/)
- Informative: [W3C wiki: RfcKeywords](https://www.w3.org/wiki/RfcKeywords)
- Informative: [WHATWG Infra Standard](https://infra.spec.whatwg.org/)
- Informative: [OASIS: Keyword Guidelines for OASIS Specifications and Standards](https://www.oasis-open.org/?p=3585)
- Informative: [ISO/IEC Directives, Part 2 (2004), Annex H](https://www.mhonarc.org/archive/html/ietf/2011-09/pdfBUKoWRBJxm.pdf)
- Informative: [ETSI: What about requirements in ETSI deliverables?](https://portal.etsi.org/Services/editHelp/Search/FAQs/Requirements)
- Informative: [plainlanguage.gov: Shall and must](https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/conversational/shall-and-must.md)
- Informative: [IESG: draft 2119 boilerplate suggestions](https://wiki.ietf.org/group/iesg/archive/draft2119boilerplatesuggestions)
- Informative: [fantasai: RFC2119 Styling (spec-prod 0016)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0016.html)
- Informative: [Tab Atkins Jr.: Re: RFC2119 Styling (spec-prod 0017)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0017.html)
- Informative: [C. M. Sperberg-McQueen: Re: RFC2119 Styling (spec-prod 0018)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0018.html)
- Informative: [fantasai: Re: RFC2119 Styling (spec-prod 0019)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0019.html)
- Informative: [Re: RFC2119 Styling (spec-prod 0020)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0020.html)
- Informative: [Re: RFC2119 Styling (spec-prod 0021)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0021.html)
- Informative: [Re: RFC2119 Styling (spec-prod 0022)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0022.html)
- Informative: [Marcos Caceres: Re: RFC2119 Styling (spec-prod 0024)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0024.html)
- Informative: [ReSpec documentation](https://respec.org/docs/)
- Informative: [Bikeshed documentation](https://speced.github.io/bikeshed/)
- Informative: [IETF idnits](https://raw.githubusercontent.com/ietf-tools/idnits/main/idnits)
- Informative: [IETF list: idnits boilerplate warning (2017)](https://www.mhonarc.org/archive/html/ietf/2017-06/msg00292.html)
- Informative: [Vale: Styles](https://docs.vale.sh/topics/styles)
- Informative: [Vale: CLI](https://docs.vale.sh/topics/cli)
- Informative: [Vale: MinAlertLevel](https://vale.sh/docs/keys/minalertlevel)
- Informative: [ESLint: Configure rules](https://eslint.org/docs/latest/use/configure/rules)
- Informative: [ESLint: Command line interface](https://eslint.org/docs/latest/use/command-line-interface)
- Informative: [Spectral: CLI](https://raw.githubusercontent.com/stoplightio/spectral/develop/docs/guides/2-cli.md)
- Informative: [markdownlint](https://github.com/DavidAnson/markdownlint)
- Informative: [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2)
- Informative: [SARIF v2.1.0](https://docs.oasis-open.org/sarif/sarif/v2.1.0/errata01/os/sarif-v2.1.0-errata01-os-complete.html)
- Informative: [GitHub: Triaging code scanning alerts in pull requests](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/triaging-code-scanning-alerts-in-pull-requests)
- Informative: [GitHub: Editing your configuration of default setup](https://docs.github.com/en/code-security/code-scanning/managing-your-code-scanning-configuration/editing-your-configuration-of-default-setup)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-12-01 | Mike Fullerton | Link rule-ownership-and-strength for what earns MUST and SHOULD |
| 1.0.1 | 2026-11-21 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial version |
