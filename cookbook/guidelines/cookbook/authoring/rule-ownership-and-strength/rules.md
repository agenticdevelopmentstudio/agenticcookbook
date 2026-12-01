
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
- **unsupported-rule-returns-to-team**: Ungraded (owner ruling, 2026-12-01): a rule the research cannot support MUST leave the cookbook and return to the team as the team's own policy. (claim: owner-ruling-unsupported-rule-returns-to-team)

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
- **overlapping-rules-merge-at-lower-strength**: Ungraded (owner ruling, 2026-12-01): two overlapping rules MUST merge into one rule at the lower of their two strengths. (claim: owner-ruling-overlapping-rules-merge-at-lower-strength)

