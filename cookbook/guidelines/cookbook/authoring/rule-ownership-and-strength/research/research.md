# Research: rule-ownership-and-strength

The three-layer split holds. Standards keep the mechanism of conformance apart from the values an implementation chooses, tools keep a rule apart from its configuration, and guideline methodologies make a recommendation's strength follow its evidence. Old text is not evidence. Consumers may be stricter than the base. Differing from a recommendation takes a documented reason, and differing from a requirement forfeits any claim of conformance. One home per concept and rename-with-alias are both established practice.

Two rules are unsupported:

- **unsupported-rule-returns-to-team**: no source sends an unsupported recommendation back to its consumer. GRADE either makes no recommendation or keeps a clearly labelled ungraded statement, and WHO re-reviews the recommendation.
- **overlapping-rules-merge-at-lower-strength**: no source sets the strength at which overlapping requirements merge.

On 2026-12-01 the cookbook owner accepted the eight rules-decide rules as written. That acceptance is a ruling, not research evidence, and it is recorded as claims of its own, `owner ruling` in source type, each scored 0 for trust because no source grades it. Both rules above stand on it at MUST, each labelled "Ungraded (owner ruling, 2026-12-01)": unsupported-rule-returns-to-team on rule 3 (owner-ruling-unsupported-rule-returns-to-team) and overlapping-rules-merge-at-lower-strength on rule 8 (owner-ruling-overlapping-rules-merge-at-lower-strength). Their old text (the `-prior` claims) stays in the record as research input and is cited by no rule.

The research does not find against conventions.md *Who Decides What*. Its two rules (misplaced-statement, team-differs-from-should-only-with-reason-never-from-must) are supported. One qualification applies to "never from a MUST": ISO/IEC ties "no deviation" to claiming conformance, and the IETF process allows a recorded variance. This is an open question, not a contradiction.

Nine practices are missing from the topic, and each gets a `new` verdict:

- safety-must-labelled-ungraded (MUST)
- slot-states-permitted-range (SHOULD)
- slot-has-identifier (SHOULD)
- no-slot-for-safety-requirements (MUST)
- slots-justified-not-indecision (SHOULD)
- team-states-its-choices (SHOULD)
- retired-rule-kept-annotated (SHOULD)
- rule-has-named-change-owner (SHOULD)
- same-wording-same-provision (SHOULD)

Keyword meaning belongs to requirement-keywords and is not restated here.

## Best practices

*What is current best practice for this topic?*

- **Strength follows evidence.** In GRADE, a recommendation's strength reflects the panel's confidence that its benefits outweigh its harms (grade-strength-reflects-confidence-net-benefit). A recommendation is weak when the balance probably favours it but appreciable uncertainty exists (grade-weak-recommendation-under-uncertainty). Smaller net benefit and lower certainty push it further toward weak (grade-net-benefit-and-certainty-set-strength). WHO makes a recommendation conditional when local adaptation must account for varied values or resources (who-conditional-allows-local-adaptation).
  - This supports strength-follows-evidence: agreeing, mandating sources earn the strong form, and uncertain or split sources earn the weak form.
  - GRADE also keeps certainty and strength as separate judgements: high certainty does not by itself make a recommendation strong (grade-confidence-and-strength-are-separate).
- **A safety duty may stay strong on thin evidence, but only as a labelled exception.** GRADE allows a strong recommendation on low evidence in five paradigmatic situations where little regret would follow if later evidence disagreed (grade-strong-despite-low-evidence-paradigms). A life-threatening situation is one of the five (grade-life-threatening-paradigm). This supports the safety-duty clause of strength-follows-evidence.
- **Old text is an input, never evidence.**
  - GRADE says expert opinion is not a category of evidence, only an interpretation of it (grade-expert-opinion-not-evidence).
  - WHO requires recommendations made without rigorous evidence review to be updated, with contested areas and areas with new evidence first (who-unreviewed-recommendations-updated).
  - Together these support old-text-is-input-not-evidence.
- **A contradicted rule is replaced through review.** At WHO, new contradicting evidence is weighed in an updated systematic review, and a changed recommendation goes back through the review committee (who-contradicting-evidence-changes-recommendation-through-review). This supports contradicted-rule-is-replaced.
- **An unsupported recommendation is not handed to the consumer.** When evidence is too thin, GRADE makes no recommendation (grade-no-recommendation-when-too-speculative), and WHO re-reviews (who-unreviewed-recommendations-updated).
  - Nothing found moves such a statement to the adopter as its own policy, so unsupported-rule-returns-to-team is unsupported (unsupported-rule-returns-to-team-prior).
  - The sources support two alternatives, at most at SHOULD: drop the rule, or keep it as a clearly labelled ungraded statement. The choice is an open question.
- **Merging has no rule.** The nearest analogue is GRADE taking the lowest certainty across critical outcomes as the overall certainty (grade-lowest-critical-outcome-sets-certainty). That is about certainty, not about merging two rules. overlapping-rules-merge-at-lower-strength is unsupported (overlapping-rules-merge-at-lower-strength-prior).
- **A bar holds only what can be demonstrated.** Conformity assessment demonstrates that specified requirements are fulfilled (nist-conformity-assessment-demonstrates-specified-requirements). It names which party attests (nist-assessor-parties). This supports bar-holds-only-what-specialist-establishes.

## Known solutions

*What solutions, patterns, libraries and tools already exist, and how do they compare?*

- **Engine and policy are kept apart.**
  - Open Policy Agent decouples policy from the service that enforces it (opa-decouples-policy-from-service).
  - In ESLint, a rule is the mechanism that checks an expectation (eslint-rule-validates-an-expectation), and each project's settings live in the project's own configuration file (eslint-project-owns-configuration).
  - These support engine-owns-mechanism and team-owns-contracts-and-settings.
- **The rule names the slot and its default, and the project fills it.** ESLint rules ship default options, and the user's options are merged over them (eslint-rule-defaults-merged-with-user-options). This supports slot-where-no-source-fixes-value.
- **Only errors fail the run.** In ESLint, error severity sets exit code 1 and warnings do not affect it (eslint-error-severity-fails-run). This supports differ-from-must-fails-lint as tool practice.
  - The MUST-to-error mapping is requirement-keywords' ground.
- **A reason travels with the deviation.** ESLint lets a disabling comment carry its reason (eslint-disable-comment-carries-reason). It allows the reason; it does not require it.
- **Rename and deprecation.**
  - A deprecated ESLint rule names its replacement (eslint-deprecated-rule-names-replacement).
  - Semantic Versioning treats deprecation as a versioned change made before removal (semver-deprecation-is-a-versioned-change).
  - These support overpromising-name-renamed-with-alias, and they also support the new retired-rule-kept-annotated.
- **Reuse by reference.** DITA reuses content through conref instead of copying it (dita-conref-reuses-content). This supports one-home-per-concept.

## Platform guidelines

*What do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?*

- **What earns a mandate.**
  - RFC 2119 reserves the imperatives for what interoperation actually requires, or for limiting behaviour that could cause harm (rfc2119-must-only-where-required-or-harm). It forbids using them to impose a method that interoperability does not need (rfc2119-no-imposed-method).
  - RFC 2026 grounds a Recommended level in experience or generally accepted technical wisdom (rfc2026-recommended-from-accepted-wisdom).
  - RFC 8174 adds that normative text need not use the keywords (rfc8174-normative-without-keywords). A rule marked *no RFC keyword* is therefore judged by the strength of its words.
- **Who owns what.**
  - IANA names one change controller for each registered value (rfc8126-change-controller-named).
  - W3C measures conformance against normative content only, and keeps informative text from sounding normative (w3c-normative-content-defines-conformance).
  - ISO/IEC keeps commercial statements out of technical documents (iso-commercial-conditions-excluded).
  - These support one-owner-per-statement-kind and misplaced-statement.
- **The implementation's own statement.**
  - The W3C Implementation Conformance Statement records the capabilities and options an implementation chose (w3c-ics-records-implementation-choices).
  - C requires each implementation to document its implementation-defined choices (c-implementation-defined-documented).
  - ISO/IEC requires a supplier-chosen characteristic to be stated (iso-supplier-chosen-characteristics-stated).
  - These support team-owns-contracts-and-settings and the new team-states-its-choices.
- **Value slots.**
  - Specifications leave discretionary items to implementers (w3c-discretionary-items).
  - An IETF Applicability Statement may fix the values a technical specification left open (rfc2026-applicability-statement-fixes-values).
  - HTTP states a recommended minimum and leaves the limit itself to the implementation (rfc9110-recommended-floor-value).
  - These support slot-where-no-source-fixes-value. Three new rules follow from the same sources:
    - **slot-states-permitted-range** (SHOULD): give a range or set of permitted values (w3c-slot-gives-permitted-range).
    - **slots-justified-not-indecision** (SHOULD): never make something optional because the authors could not decide (w3c-no-option-for-indecision), and keep profiles limited (iso-profiles-limited-and-designated).
    - **no-slot-for-safety-requirements** (MUST): ISO/IEC does not leave health and safety requirements to the supplier's choice (iso-no-free-choice-for-safety). This rests on a single source.
- **Stricter consumers.**
  - RFC 9325 is a floor, not a ceiling: referencing specifications may be stricter, and implementers follow the stricter rule (rfc9325-floor-not-ceiling).
  - Derived W3C profiles should not contradict the base profiles (w3c-derived-profiles-do-not-contradict).
  - These support team-may-be-stricter.
- **Differing.**
  - SHOULD allows differing after the implications are weighed (rfc2119-should-weigh-before-differing).
  - RFC 9325 expects conformance unless the consumer documents compelling reasons (rfc9325-differ-with-documented-reasons).
  - These support differ-from-should-with-reason. Its "recorded reason" comes from RFC 9325 and RFC 2026, not from RFC 2119.
  - MUST is absolute (rfc2119-must-absolute), and ISO/IEC allows no deviation from a requirement if conformance is claimed (iso-requirement-no-deviation-if-conformance-claimed). These support differ-from-must-fails-lint.
  - For team-differs-from-should-only-with-reason-never-from-must the same claims apply. The IETF process does allow a recorded variance from its own requirements (rfc2026-variance-recorded), so "never" holds only where conformance is claimed. Whether a team may differ by not claiming conformance is left as an open question.
- **Renames.**
  - HTTP keeps x-gzip as a deprecated alias that recipients treat as gzip (rfc9110-deprecated-alias).
  - IANA annotates deprecated entries rather than deleting them (rfc8126-deprecated-entries-stay-annotated).
  - W3C identifies deprecated features and explains how to avoid each one (w3c-identify-deprecated-features).
  - These support overpromising-name-renamed-with-alias. No source defines "overpromising" as the trigger for a rename.
  - New rule **retired-rule-kept-annotated** (SHOULD): keep the old name or rule annotated instead of deleting it.
  - New rule **rule-has-named-change-owner** (SHOULD): name who may change or deprecate each rule (rfc8126-change-controller-named).
- **One home per concept.**
  - ISO/IEC invokes a requirement by reference, not repetition, and confines one subject to one document (iso-avoid-duplication-refer), because repetition risks inconsistency (iso-repetition-risks-inconsistency).
  - W3C reuses features by normative reference (w3c-reference-not-rewrite).
  - WHATWG keeps shared concepts in the Infra Standard (whatwg-infra-shared-concepts-referenced).
  - These support one-home-per-concept.
  - New rule **same-wording-same-provision** (SHOULD): identical provisions take identical wording (iso-identical-wording-identical-provisions, w3c-same-phrase-same-meaning). This is the drafting rule that makes overlapping rules visible, so they can be merged.
- **Bar reach.**
  - ISO/IEC includes only requirements that can be objectively verified (iso-requirements-objectively-verifiable), and limits assessment requirements to what repeatable results need (iso-neutrality-assessment-requirements-limited).
  - W3C notes that a completed ICS is not a test (w3c-ics-is-not-conformance).
  - These support bar-holds-only-what-specialist-establishes.

## The expert's view

*If we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?*

- **Label what is not graded.** GRADE methodologists say users must be able to tell whether a recommendation rests on graded evidence, and suggest the label "Ungraded" (gps-ungraded-statements-must-be-distinguishable).
  - They warn that panels overuse such statements (gps-overuse-warned).
  - This makes the safety-duty clause of strength-follows-evidence a narrow exception. New rule **safety-must-labelled-ungraded** (MUST): a MUST held without mandating sources is visibly labelled as a safety duty and used sparingly.
- **Never confuse opinion with evidence.**
  - An opinion that does not state its basis cannot be judged for trustworthiness (bmj-opinion-without-basis-untrustworthy).
  - Structures are needed so that opinion is not confused with evidence (bmj-keep-opinion-apart-from-evidence).
  - Together these support old-text-is-input-not-evidence and misplaced-statement.
- **Justify and name every slot.**
  - Specification editors should justify any variability they allow (variability-justify-discretion).
  - They give each discretionary item an identifier (variability-identify-each-discretionary-item).
  - New rule **slot-has-identifier** (SHOULD): each slot the cookbook names gets a stable name that the team's setting refers to.
- **One authoritative representation.** Practitioners state the one-home rule as DRY: every piece of knowledge has a single authoritative representation (dry-single-authoritative-representation). This is a secondary source, and it backs one-home-per-concept only alongside the standards above.
- **Strength notes for rules marked *no RFC keyword*.** The sources support each of these at a different strength than its words carry:
  - **old-text-is-input-not-evidence** ("never"): supported at MUST.
  - **one-home-per-concept**: supported at SHOULD. The ISO/IEC and W3C wording is "should" and "as far as possible".
  - **team-may-be-stricter**: supported as MAY, a permission.
  - **overpromising-name-renamed-with-alias**: supported at SHOULD. Sources rename with an alias but do not mandate it, and no source fixes the "overpromising" trigger.
  - **unsupported-rule-returns-to-team**: no source supports it at any strength.
  - **overlapping-rules-merge-at-lower-strength**: no source supports it at any strength.
