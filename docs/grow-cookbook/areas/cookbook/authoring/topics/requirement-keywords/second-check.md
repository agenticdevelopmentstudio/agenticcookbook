## rfc8174-keywords-not-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: RFC 8174 section 2 has all three sentences word for word.

## qa-consistent-style-tell-readers
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is under "What does it mean?" for Requirement 7 (2.3.2). The source makes this a Requirement, which is MUST-equivalent, so the claim's "should" understates it but stays true.

## qa-keywords-easy-to-spot
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence sits under "Techniques" for Requirement 7. The Requirement asks for a consistent, explained style and does not require keywords.

## atkins-is-statements-must-equivalent
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The message is by Tab Atkins Jr., dated 30 May 2023. It argues that readers who rely on keyword formatting will miss "is" X and "To X:" requirements, which are MUST-equivalent.

## rfc8174-uppercase-only-meaning
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in RFC 8174 section 2.

## rfc8174-lowercase-normal-meaning
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in RFC 8174 section 2.

## rfc7322-cite-or-specify-interpretation
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentences are in 4.8.2, right after "RFC 2119 [BCP14] defines a default interpretation of these capitalized words in IETF documents."

## infra-lowercase-willful-violation
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote comes right after "These keywords have equivalent meaning when written in lowercase and cannot appear in non-normative content." in Infra 2.1.

## bikeshed-lowercase-conformance-text
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The text is in the Bikeshed documentation's own Conformance section, after the RFC 2119 key-words sentence. The page does not say outright that this is generated boilerplate; it shows the boilerplate as rendered in a Bikeshed-built document.

## qa-bold-lowercase-normative
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in section 4, "Conformance to This Document", after the RFC 2119 keyword declaration ("used as defined in RFC 2119 in this conformance clause").

## iesg-declare-lowercase-convention
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The IESG asks authors to alter the boilerplate, and the page also says "Authors are encouraged, but not required, to follow this proposed convention". That matches the claim's "should".

## qa-requirements-imperative-mandatory
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are in the Conformance section. The next sentences make Good Practices equivalent to SHOULD/RECOMMENDED.

## rfc2119-must-absolute
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is RFC 2119 definition 1, word for word.

## rfc2119-should-weigh-before-deviating
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is RFC 2119 definition 3, word for word.

## rfc9325-document-compelling-reasons
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: Section 5 (Applicability Statement) sets this expectation only for "designers of new application protocols developed through the Internet Standards Process", not for everyone who departs from the BCP's recommendations. Its example is deployment on constrained devices. The source says nothing about documentation being "not required by the keyword definitions"; that part of the claim is unsupported.
- correction: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

## qa-conformance-levels
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is an example under Requirement 8. HTTP 1.1 shows that two-level (MUST vs MUST+SHOULD) conformance can be defined, which fits the claim's "can".

## eslint-error-for-merge-enforcement
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word under "Rule Severities". The page also says "warn" does not affect the exit code and "error" exits 1.

## github-code-scanning-error-fails-check
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says "You can override the default behavior in your repository settings", so the claim's "by default" holds.

## vale-only-errors-exit-nonzero
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the exit-code table entry for code 0. Code 1 means at least one error, and code 2 means a runtime failure.

## spectral-only-errors-fail
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The guide also says the severities are "error, warn, info, and hint ... in order from highest to lowest", and that --fail-severity changes the default.

## qa-label-normative-informative
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is a technique under Good Practice 2 (SHOULD-equivalent), which matches the claim's "should".

## mos-examples-notes-informative
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The same section adds that "document editors must not make any figure, example or note normative", which supports "never made normative".

## infra-non-normative-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the opening sentence of Infra 2.1 Conformance, word for word.

## bikeshed-normative-except-marked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in the Bikeshed documentation's Conformance section, after the RFC 2119 boilerplate.

## infra-non-normative-alternatives
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in Infra 2.1.

## iso-can-vs-may
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is NOTE 1 to Table H.3 (Permission) in Annex H, word for word. The same table says "Do not use 'can' instead of 'may' in this context", and Table H.4 reserves "can" for possibility and capability.

## iesg-rewording-reduces-clarity
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence right before it names "need to" instead of "must" and "ought to" instead of "should" as the alternatives authors use.
