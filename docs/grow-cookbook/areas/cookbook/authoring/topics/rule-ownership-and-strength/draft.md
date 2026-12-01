---
id: 0eab597e-13c6-4678-ac9f-4384d1aec25d
title: Rule Ownership and Strength
type: guideline
version: 1.0.0
status: draft
language: en
created: 2026-12-01
modified: 2026-12-01
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Who owns each statement (engine, cookbook, team), what evidence earns a rule its strength, value slots, differing from the cookbook, renames and one home."
platforms: []
tags:
  - authoring
  - rule-ownership
  - rule-strength
  - value-slots
  - evidence
depends-on: []
related:
  - 456f23bd-4523-47e8-9541-073ac046f2ad
  - 99eb40d3-98a6-4213-9fee-f8a62694dba4
references:
  - https://gdt.gradepro.org/app/handbook/handbook.html
  - https://www.nsvrc.org/wp-content/uploads/2025/11/who-handbook-for-guideline-development.pdf
  - https://www.ilcor.org/uploads/Tools-GRADE-guidelines-Good-Practice-Statement-1.pdf
  - https://www.ilcor.org/uploads/Tools-GRADE-guidelines-Expert-Opinion-vs-Guidelines.pdf
  - https://www.nist.gov/glossary-term/20976
  - https://www.nist.gov/standardsgov/conformity-assessment-basics
  - https://www.rfc-editor.org/rfc/rfc2119.txt
  - https://www.rfc-editor.org/rfc/rfc2026.txt
  - https://www.rfc-editor.org/rfc/rfc8126.txt
  - https://www.rfc-editor.org/rfc/rfc9110.txt
  - https://www.rfc-editor.org/rfc/rfc9325.txt
  - https://www.w3.org/TR/qaframe-spec/
  - https://www.w3.org/TR/spec-variability/
  - https://www.cta.tech/media/1ebl2xah/iso-iec-directives-part-2.pdf
  - https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf
  - https://infra.spec.whatwg.org/
  - https://docs.oasis-open.org/dita/dita/v1.3/os/part3-all-inclusive/archSpec/base/conref.html
  - https://eslint.org/docs/latest/use/core-concepts/
  - https://eslint.org/docs/latest/extend/custom-rules
  - https://eslint.org/docs/latest/use/configure/rules
  - https://www.openpolicyagent.org/docs/philosophy
  - https://semver.org/
  - https://en.wikipedia.org/wiki/Don%27t_repeat_yourself
approved-by: ""
approved-date: ""
triggers:
  - artifact-authoring
  - configuration
---

# Rule Ownership and Strength

Each statement an agent follows has one owner, set by its kind: the engine owns mechanism, the cookbook owns claims about practice and decides them by evidence, and a team owns its contracts and settings. A rule's strength follows its evidence, old text is never evidence, a value no source fixes is left as a named slot for the team to fill, and a team may be stricter than its cookbook but differs from a SHOULD only with a recorded reason and never from a MUST.

This guideline covers who owns each kind of statement in a cookbook-driven team, what earns a rule its strength, what becomes of a prior rule that research contradicts or cannot support, how a guideline leaves a value for the team, when a team may be stricter than or differ from its cookbook, one home per concept, what a verifier's bar may hold, and how rules are renamed and merged. What each requirement keyword obliges belongs to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) and is not restated here. An author or team that follows this guideline keeps every MUST rule below and keeps each SHOULD rule or records why it does not.

## Rules

### Who owns a statement

- **one-owner-per-statement-kind**: Each statement SHOULD have exactly one owner, set by its kind. (claims: rfc8126-change-controller-named, w3c-normative-content-defines-conformance, iso-commercial-conditions-excluded, opa-decouples-policy-from-service)
- **engine-owns-mechanism**: Mechanism SHOULD be owned by the engine, which knows no particular team and whose statements are decided by its code and tests. (claims: opa-decouples-policy-from-service, eslint-rule-validates-an-expectation, eslint-project-owns-configuration)
- **cookbook-owns-practice-claims**: A claim about practice SHOULD be owned by the cookbook and decided by evidence. (claims: grade-strength-reflects-confidence-net-benefit, grade-expert-opinion-not-evidence, bmj-opinion-without-basis-untrustworthy, w3c-normative-content-defines-conformance)
- **team-owns-contracts-and-settings**: A team's contracts and settings, such as its paths, enums, budgets, scales and vocabulary, SHOULD be owned by the team, decided by the team's author and kept in the team's own configuration. (claims: eslint-project-owns-configuration, eslint-rule-defaults-merged-with-user-options, w3c-discretionary-items, iso-supplier-chosen-characteristics-stated, c-implementation-defined-documented, rfc2119-no-imposed-method)
- **misplaced-statement**: A statement SHOULD NOT sit in a layer that does not own it: a practice claim that lives only in a team, or a team's contract written into a guideline as if it were practice, is misplaced. (claims: w3c-normative-content-defines-conformance, iso-commercial-conditions-excluded, bmj-keep-opinion-apart-from-evidence)
- **rule-has-named-change-owner**: Each rule SHOULD name the one owner who can change or deprecate it. (claim: rfc8126-change-controller-named)

### What earns a rule its strength

- **strength-follows-evidence**: A rule's strength SHOULD follow its evidence: mandating sources give MUST, split sources or a tool convention give SHOULD, and a stated safety duty can stay MUST, labelled as one. (claims: grade-strength-reflects-confidence-net-benefit, grade-weak-recommendation-under-uncertainty, grade-net-benefit-and-certainty-set-strength, grade-confidence-and-strength-are-separate, grade-strong-despite-low-evidence-paradigms, grade-life-threatening-paradigm, gps-ungraded-statements-must-be-distinguishable, rfc2119-must-only-where-required-or-harm, rfc2026-recommended-from-accepted-wisdom, who-conditional-allows-local-adaptation)
- **safety-must-labelled-ungraded**: A MUST that rests on a stated safety duty rather than on mandating sources MUST be visibly labelled as a safety duty, so a reader can tell it is not graded on evidence. (claims: gps-ungraded-statements-must-be-distinguishable, grade-strong-despite-low-evidence-paradigms)
- **safety-must-used-sparingly**: A guideline SHOULD hold a safety-duty MUST only as the exception, never as a way around the evidence. (claim: gps-overuse-warned)
- **old-text-is-input-not-evidence**: An author MUST treat old cookbook text as an input to research, never as evidence for a rule. (claims: grade-expert-opinion-not-evidence, who-unreviewed-recommendations-updated, bmj-opinion-without-basis-untrustworthy, bmj-keep-opinion-apart-from-evidence)
- **contradicted-rule-is-replaced**: A rule the research contradicts SHOULD be replaced by the researched claim, through review. (claims: who-contradicting-evidence-changes-recommendation-through-review, w3c-identify-deprecated-features, eslint-deprecated-rule-names-replacement)
- **unsupported-rule-returns-to-team**: The cookbook MUST keep this true: An unsupported rule leaves the cookbook and returns to the team as its own policy. (claim: unsupported-rule-returns-to-team-prior)

### Value slots

- **slot-where-no-source-fixes-value**: Where no source fixes a value, the cookbook SHOULD name a slot for it and leave the team to fill it. (claims: w3c-discretionary-items, iso-supplier-chosen-characteristics-stated, c-implementation-defined-documented, rfc2026-applicability-statement-fixes-values, eslint-rule-defaults-merged-with-user-options, rfc9110-recommended-floor-value)
- **slot-states-permitted-range**: A slot SHOULD state the range or set of values the team can choose from, and its default or recommended floor where it has one. (claims: w3c-slot-gives-permitted-range, iso-supplier-chosen-characteristics-stated, rfc9110-recommended-floor-value, eslint-rule-defaults-merged-with-user-options)
- **slot-has-identifier**: Each slot SHOULD carry a unique identifier. (claims: variability-identify-each-discretionary-item, iso-profiles-limited-and-designated)
- **slots-justified-not-indecision**: A slot SHOULD be left open only for a justified, essential need, not because the authors could not decide. (claims: w3c-no-option-for-indecision, variability-justify-discretion, iso-profiles-limited-and-designated)
- **no-slot-for-safety-requirements**: A health or safety requirement MUST NOT be left as a slot for the team to fill. (claim: iso-no-free-choice-for-safety)
- **team-states-its-choices**: A team SHOULD state the value it chose for each slot it fills. (claims: w3c-ics-records-implementation-choices, c-implementation-defined-documented, iso-supplier-chosen-characteristics-stated)

### Stricter teams and differing

- **team-may-be-stricter**: A team MAY set a stricter requirement than its cookbook. (claims: rfc9325-floor-not-ceiling, rfc2026-applicability-statement-fixes-values, w3c-derived-profiles-do-not-contradict, iso-profiles-limited-and-designated)
- **differ-from-should-with-reason**: A team MAY differ from a cookbook SHOULD when it records its reason. (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2026-recommended-from-accepted-wisdom, eslint-disable-comment-carries-reason, rfc2026-variance-recorded)
- **team-differs-from-should-only-with-reason-never-from-must**: A team MUST NOT differ from a cookbook SHOULD without a recorded reason, nor from a cookbook MUST at all. (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed)
- **differ-from-must-fails-lint**: Lint SHOULD fail a team that differs from a cookbook MUST. (claims: rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, eslint-error-severity-fails-run, w3c-derived-profiles-do-not-contradict)

### One home per concept

- **one-home-per-concept**: Each concept SHOULD have one home topic, which neighbouring topics link to instead of restating it. (claims: iso-avoid-duplication-refer, iso-repetition-risks-inconsistency, w3c-reference-not-rewrite, dita-conref-reuses-content, whatwg-infra-shared-concepts-referenced, dry-single-authoritative-representation)
- **same-wording-same-provision**: Rules that state the same provision SHOULD use identical wording, with no synonyms, so the same phrase keeps the same meaning. (claims: iso-identical-wording-identical-provisions, w3c-same-phrase-same-meaning)

### Bars, renames and merges

- **bar-holds-only-what-specialist-establishes**: A bar SHOULD hold only what its specialist can verify. (claims: iso-requirements-objectively-verifiable, nist-conformity-assessment-demonstrates-specified-requirements, nist-assessor-parties, iso-neutrality-assessment-requirements-limited, w3c-ics-is-not-conformance)
- **overpromising-name-renamed-with-alias**: An overpromising rule name SHOULD be renamed, with the old name kept as a deprecated alias of the new one. (claims: rfc9110-deprecated-alias, eslint-deprecated-rule-names-replacement, rfc8126-deprecated-entries-stay-annotated, semver-deprecation-is-a-versioned-change)
- **retired-rule-kept-annotated**: A retired rule SHOULD stay on record, annotated as deprecated in a new version and naming its replacement, rather than be deleted. (claims: rfc8126-deprecated-entries-stay-annotated, w3c-identify-deprecated-features, semver-deprecation-is-a-versioned-change, eslint-deprecated-rule-names-replacement)
- **overlapping-rules-merge-at-lower-strength**: When two rules overlap, the cookbook MUST keep this true: and overlapping rules merge at the lower strength. (claim: overlapping-rules-merge-at-lower-strength-prior)

## Deciding who owns a statement

This section is informative.

| Layer | Owns | Decided by |
|-------|------|------------|
| Engine | Mechanism; it knows no team | Code and tests |
| Cookbook | Claims about practice | Evidence |
| Team | Its contracts and settings: paths, enums, budgets, scales, vocabulary | The team's author |

1. Name the kind of the statement: mechanism, a claim about practice, or a contract or setting.
2. Find the layer that owns that kind in the table.
3. Put the statement in that layer, and only there.
4. Where a claim about practice leaves a value open, name a slot in the cookbook, with its identifier and its permitted range, and let the team record its value.

## Setting a rule's strength

This section is informative.

1. List the claims the rule cites.
2. Read the strength from them: sources that mandate it give MUST; split sources or a tool convention give SHOULD.
3. A MUST kept on a stated safety duty without mandating sources carries a visible label saying so.
4. Old text, the rule's own earlier wording included, adds nothing to the evidence.

## Examples

This section is informative.

- Misplaced: a guideline says "findings are written to `.reviews/issues.db`". The path is a team's contract, so the guideline names a slot and the team's configuration holds the path.
- A slot done well: "`review-budget-tokens`: the token budget for one review; permitted range 50,000 to 2,000,000; default 400,000." The team's configuration then states the value it chose.
- A safety duty: "Ungraded (safety duty): a builder MUST NOT write secrets to a log." The label tells a reader the MUST is not graded on evidence.
- A rename: a rule named `complete-test-coverage` checks only that tests exist. It is renamed `tests-present`, and `complete-test-coverage` stays as a deprecated alias of it.

## What a reviewer looks for

Checks every MUST rule without exception: that every MUST resting on a stated safety duty rather than mandating sources carries a visible safety-duty label; that no rule cites old cookbook text as its evidence; that every unsupported rule has left the cookbook and returned to the team as its own policy; that no health or safety requirement is left as a slot; that no team differs from a cookbook SHOULD without a recorded reason, or from a cookbook MUST at all; and that overlapping rules merge at the lower strength.

For each SHOULD rule, checks whether the change keeps it or states why it skips it: each statement has exactly one owner, set by its kind; mechanism sits in the engine, claims about practice in the cookbook, and contracts and settings in the team's own configuration; no practice claim lives only in a team and no team contract is written into a guideline as practice; each rule names the one owner who can change or deprecate it; each rule's strength follows its evidence, with mandating sources giving MUST, split sources or a tool convention giving SHOULD, and a stated safety duty kept at MUST only with its label; safety-duty MUSTs appear only as the exception; a rule the research contradicts is replaced by the researched claim, through review; each value no source fixes is a named slot with an identifier, a permitted range and a justification; the team states the value it chose for each slot it fills; lint fails a team that differs from a cookbook MUST; each concept has one home topic, with identical wording for identical provisions; each bar holds only what its specialist can verify; and renamed or retired rules stay on record as deprecated.

For each MAY rule the change uses, checks that it is used as a permission only: a team's stricter requirement tightens the cookbook rather than contradicting it, and a team's difference from a cookbook SHOULD has its reason recorded.

## A complete review must establish

- Every MUST rule is kept, with no exception: `safety-must-labelled-ungraded`, `old-text-is-input-not-evidence`, `unsupported-rule-returns-to-team`, `no-slot-for-safety-requirements`, `team-differs-from-should-only-with-reason-never-from-must`, `overlapping-rules-merge-at-lower-strength`
- Every SHOULD rule was checked, and is kept or the change says why not: `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings`, `misplaced-statement`, `rule-has-named-change-owner`, `strength-follows-evidence`, `safety-must-used-sparingly`, `contradicted-rule-is-replaced`, `slot-where-no-source-fixes-value`, `slot-states-permitted-range`, `slot-has-identifier`, `slots-justified-not-indecision`, `team-states-its-choices`, `differ-from-must-fails-lint`, `one-home-per-concept`, `same-wording-same-provision`, `bar-holds-only-what-specialist-establishes`, `overpromising-name-renamed-with-alias`, `retired-rule-kept-annotated`
- Every MAY rule used is used as a permission only: `team-may-be-stricter`, `differ-from-should-with-reason`

A review passes when it establishes every item above.

## A build must establish

- `one-owner-per-statement-kind`: each statement has exactly one owner, set by its kind
- `engine-owns-mechanism`: mechanism lives in the engine, which names no particular team
- `cookbook-owns-practice-claims`: each claim about practice lives in the cookbook and rests on evidence
- `team-owns-contracts-and-settings`: each contract or setting lives in the team's own configuration
- `misplaced-statement`: no practice claim lives only in a team, and no team contract is written into a guideline as practice
- `rule-has-named-change-owner`: each rule names the one owner who can change or deprecate it
- `strength-follows-evidence`: each rule's keyword matches the evidence it cites
- `safety-must-labelled-ungraded`: each MUST resting on a safety duty rather than mandating sources carries a visible safety-duty label
- `safety-must-used-sparingly`: safety-duty MUSTs appear only as exceptions
- `old-text-is-input-not-evidence`: no rule cites old cookbook text as its evidence
- `contradicted-rule-is-replaced`: each rule the research contradicts is replaced by the researched claim, through review
- `unsupported-rule-returns-to-team`: each unsupported rule has left the cookbook and returned to the team as its own policy
- `slot-where-no-source-fixes-value`: each value no source fixes is a named slot the team fills
- `slot-states-permitted-range`: each slot states its permitted range or set, and its default or floor where it has one
- `slot-has-identifier`: each slot carries a unique identifier
- `slots-justified-not-indecision`: each slot is justified by an essential need
- `no-slot-for-safety-requirements`: no health or safety requirement is a slot
- `team-states-its-choices`: the team states the value it chose for each slot it fills
- `team-may-be-stricter`: any stricter team requirement tightens the cookbook rather than contradicting it
- `differ-from-should-with-reason`: each team difference from a cookbook SHOULD has its reason recorded
- `team-differs-from-should-only-with-reason-never-from-must`: no team differs from a cookbook SHOULD without a recorded reason, or from a cookbook MUST
- `differ-from-must-fails-lint`: lint fails a team that differs from a cookbook MUST
- `one-home-per-concept`: each concept has one home topic, and neighbouring topics link to it
- `same-wording-same-provision`: rules stating the same provision use identical wording
- `bar-holds-only-what-specialist-establishes`: each bar item is one its specialist can verify
- `overpromising-name-renamed-with-alias`: each renamed overpromising rule keeps its old name as a deprecated alias
- `retired-rule-kept-annotated`: each retired rule stays on record, annotated as deprecated and naming its replacement
- `overlapping-rules-merge-at-lower-strength`: each merge of overlapping rules lands at the lower strength

## Rationale

This section is informative.

- `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings`: Open Policy Agent keeps policy apart from the engine that enforces it, ESLint keeps a rule apart from each project's configuration. IANA must know who is authorized to change a registered value, and RFC 8126 advises naming a change controller; the second check found the claim that registries name one per value only partly supported. These are tool and registry practice, each from a single source, so the rules sit at SHOULD.
- `misplaced-statement`: W3C measures conformance only against normative content, ISO/IEC keeps commercial statements out of technical documents, and the BMJ asks for structures that keep opinion apart from evidence.
- `rule-has-named-change-owner`: IANA's change controller is the one source; the second check found it supports the claim only in part, so the rule cannot carry MUST.
- `strength-follows-evidence`: GRADE ties a recommendation's strength to the panel's confidence in its net benefit, makes it weak under appreciable uncertainty, and keeps certainty and strength as separate judgements; RFC 2119 reserves the imperatives for interoperation or limiting harm; RFC 2026 grounds a Recommended level in experience or generally accepted technical wisdom. No source names a tool convention as a ground for SHOULD; that clause stays as written for the owner to decide.
- `safety-must-labelled-ungraded`, `safety-must-used-sparingly`: GRADE allows a strong recommendation on low evidence in five paradigmatic situations, and its methodologists ask for ungraded statements to be labelled so users can tell them apart. Their warning against overuse was found by the second check to support the claim only in part, so the sparing-use rule sits at SHOULD.
- `old-text-is-input-not-evidence`: GRADE does not count expert opinion as evidence, WHO re-reviews recommendations made without rigorous evidence review, and the BMJ says an opinion that does not state its basis cannot be judged.
- `contradicted-rule-is-replaced`, `retired-rule-kept-annotated`: WHO weighs contradicting evidence in an updated review that goes back through its committee; IANA annotates deprecated entries rather than deleting them; Semantic Versioning makes deprecation a versioned change; ESLint marks a deprecated rule with its replacement.
- `unsupported-rule-returns-to-team`, `overlapping-rules-merge-at-lower-strength`: no source supports either rule. GRADE makes no recommendation, or keeps a labelled ungraded statement, rather than hand a question to the adopter; GRADE's lowest certainty across critical outcomes is the nearest analogue to a merge and concerns certainty, not rules. Both are kept as written for the owner.
- `slot-where-no-source-fixes-value`, `slot-states-permitted-range`, `slot-has-identifier`, `slots-justified-not-indecision`, `team-states-its-choices`: W3C names discretionary items and asks for a permitted range and against options left open from indecision; W3C's variability note asks editors to justify and identify each one; HTTP states a recommended floor; C and the W3C conformance statement have each implementation record its choices.
- `no-slot-for-safety-requirements`: ISO/IEC does not leave health and safety requirements to the supplier's choice. It is a single source, from the drafting rules of a standards body.
- `team-may-be-stricter`, `differ-from-should-with-reason`, `team-differs-from-should-only-with-reason-never-from-must`, `differ-from-must-fails-lint`: RFC 9325 is a floor that referencing specifications may tighten, and expects documented reasons for not conforming; RFC 2119 allows differing from SHOULD after weighing and makes MUST absolute; ISO/IEC allows no deviation where conformance is claimed. The IETF process does allow a recorded variance, so "never from a MUST" holds where conformance is claimed; whether a team may differ by not claiming conformance is the owner's question.
- `one-home-per-concept`, `same-wording-same-provision`: ISO/IEC invokes requirements by reference because repetition risks inconsistency, W3C and WHATWG reuse shared concepts by reference, DITA reuses content by conref, and ISO/IEC and W3C keep identical provisions in identical wording.
- `bar-holds-only-what-specialist-establishes`: conformity assessment demonstrates only specified requirements and names who attests; ISO/IEC includes only verifiable requirements; a completed conformance statement is not a test.
- `overpromising-name-renamed-with-alias`: HTTP recipients treat x-gzip as equivalent to gzip, and ESLint names a deprecated rule's replacement; the second check found the claim that HTTP keeps x-gzip as a deprecated alias only partly supported, so the rule cannot carry MUST. No source defines what makes a name overpromising.

## References

This section is informative. Each source below is informative; none is normative for this guideline.

- [GRADE Handbook](https://gdt.gradepro.org/app/handbook/handbook.html)
- [WHO handbook for guideline development](https://www.nsvrc.org/wp-content/uploads/2025/11/who-handbook-for-guideline-development.pdf)
- [Guideline panels should seldom make good practice statements (GRADE Working Group)](https://www.ilcor.org/uploads/Tools-GRADE-guidelines-Good-Practice-Statement-1.pdf)
- [Distinguishing opinion from evidence in guidelines (BMJ 2019;366:l4606)](https://www.ilcor.org/uploads/Tools-GRADE-guidelines-Expert-Opinion-vs-Guidelines.pdf)
- [NIST Glossary: Conformity Assessment](https://www.nist.gov/glossary-term/20976)
- [NIST: Conformity Assessment Basics](https://www.nist.gov/standardsgov/conformity-assessment-basics)
- [RFC 2119: Key words for use in RFCs to Indicate Requirement Levels](https://www.rfc-editor.org/rfc/rfc2119.txt)
- [RFC 2026: The Internet Standards Process, Revision 3](https://www.rfc-editor.org/rfc/rfc2026.txt)
- [RFC 8126: Guidelines for Writing an IANA Considerations Section in RFCs](https://www.rfc-editor.org/rfc/rfc8126.txt)
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.txt)
- [RFC 9325: Recommendations for Secure Use of TLS and DTLS](https://www.rfc-editor.org/rfc/rfc9325.txt)
- [W3C QA Framework: Specification Guidelines](https://www.w3.org/TR/qaframe-spec/)
- [W3C: Variability in Specifications](https://www.w3.org/TR/spec-variability/)
- [ISO/IEC Directives, Part 2](https://www.cta.tech/media/1ebl2xah/iso-iec-directives-part-2.pdf)
- [ISO/IEC 9899:201x Committee Draft N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)
- [WHATWG Infra Standard](https://infra.spec.whatwg.org/)
- [DITA 1.3: The conref attribute](https://docs.oasis-open.org/dita/dita/v1.3/os/part3-all-inclusive/archSpec/base/conref.html)
- [ESLint: Core Concepts](https://eslint.org/docs/latest/use/core-concepts/)
- [ESLint: Custom Rules](https://eslint.org/docs/latest/extend/custom-rules)
- [ESLint: Configure Rules](https://eslint.org/docs/latest/use/configure/rules)
- [Open Policy Agent: Philosophy](https://www.openpolicyagent.org/docs/philosophy)
- [Semantic Versioning 2.0.0](https://semver.org/)
- [Wikipedia: Don't repeat yourself](https://en.wikipedia.org/wiki/Don%27t_repeat_yourself)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-12-01 | Mike Fullerton | Initial version |
