## json-schema-required
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The page says properties are not required by default and that the `required` keyword lists the required ones. It says nothing about docs pipelines or metadata checking, so the claim's last clause ("the usual way a docs pipeline checks required metadata") has no support in the source.
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## json-schema-additional-properties
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim. The same page shows `additionalProperties: false` disallowing unlisted properties, which backs the "can refuse an unlisted field" part.

## rfc7322-required-elements
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in RFC 7322, where it opens the list of RFC elements, with the required ones noted.

## mdl-md041-first-line-heading
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in Rules.md. "should be" matches "expects".

## mdl-md025-front-matter-title
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the MD025 section; the only differences are markdown link formatting.

## google-single-h1
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim on the Google developer style guide's headings page.

## rfc8174-keywords-not-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in RFC 8174 and matches the claim.

## w3c-requirement-styles-vary
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in QA Framework: Specification Guidelines.

## w3c-rfc-keywords-easy-to-spot
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim; it appears among the techniques for telling requirements apart from non-requirements.

## rfc8174-keywords-bring-clarity
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in RFC 8174.

## iso-list-item-unique-identifier
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the CTA-hosted Directives Part 2 PDF. It says "shall": a numbered list is used when cross-references are needed, and each item in a numbered list has a unique identifier within a subdivision.

## w3c-variability-identifier-per-item
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in Variability in Specifications and is framed as "good practice", which matches the claim's strength.

## mdl-rule-names-and-aliases
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the markdownlint README: config keys may be rule names or aliases.

## w3c-optional-features-own-section
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim. It is one of several possible techniques under Good Practice 16 ("Clearly identify optional features"), which fits the claim's "suggests".

## w3c-optional-feature-designation
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim, in the same Good Practice 16 list of possible techniques.

## iso-supplier-values-stated
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the CTA-hosted Directives Part 2 PDF ("may list ... shall be stated").

## c11-implementation-choices-listed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim at the start of N1570 Annex J.3 (Implementation-defined behavior). Annex J is informative, but it is the consolidated list.

## vale-params
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim under the "Parameters" heading of the Vale Styles page, which notes it needs Vale v3.30.0 or later.

## agree-explicit-evidence-link
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: A plain fetch hit a captcha, but WebFetch got through. The item is in Table 1, Domain 3 (Rigour of development), and is marked "No change" in AGREE II, so AGREE II keeps it.

## iom-evidence-and-gaps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in Standard 5.1 ("For each recommendation, the following should be provided"), under the explanation of reasoning. The only difference is a line-break hyphen ("evi-dence").

## w3c-process-document-new-features
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim. In the source the requirement applies when a Working Group makes a Transition Request (and, in near-identical wording, an Update Request), not unconditionally.

## w3c-process-document-substantive-changes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in §6.3.6, Revising a Working Draft, as a "must".

## iso-foreword-significant-changes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the Metanorma rendering of the 8th edition, in the Foreword requirements.

## kac-entry-per-version
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim on keepachangelog.com 1.1.0.

## w3c-discretionary-items
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in QA Framework: Specification Guidelines.

## w3c-variability-discretionary-defined
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in Variability in Specifications.

## iso-unspecified-values-how-stated
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim, as a "shall". Its scope is documents that list characteristics whose values suppliers or purchasers must state, which the claim paraphrases closely enough.

## c11-implementation-defined
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim as the N1570 3.4.1 definition of implementation-defined behavior.

## vale-config-without-touching-rules
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim on the Vale Styles page, under "Switching rules on".

## eslint-options-schema
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the meta.schema entry, which says "Mandatory when the rule has options."

## eslint-default-options
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the meta.defaultOptions entry.

## w3c-range-for-implementation-values
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim, in the "What does it mean?" text of Good Practice 17.

## w3c-write-test-assertions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the title of Good Practice 12, verbatim.

## w3c-test-assertions-find-gaps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in QA Framework: Specification Guidelines.

## iso-no-subjective-phrases
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the CTA-hosted Directives Part 2 PDF, as a "shall not".

## nasa-unverifiable-terms
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim, as a checklist question in NASA SE Handbook Appendix C.

## eslint-deprecated-rule
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the meta.deprecated entry (boolean or DeprecatedInfo). The "rather than silently dropped" part is a mild reading of what the flag is for.

## diataxis-reference-consistent
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim on diataxis.fr/reference.

## mdl-md043-required-headings
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim in the MD043 section of Rules.md.
