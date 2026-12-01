# Research agent reply: rule-ownership-and-strength

The research team could not run (`team_probe.py researchteam`: missing distributions PyYAML,
aiohttp, mcp, websockets); the fallback ran: one fresh agent with the `research` prompt.

Both research files are written, and the validate line prints `Research passed.` Of the 18
listed rules, 16 are supported and 2 are unsupported, with 9 `new` verdicts for practices no listed
rule covers.

**Files:**
- `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength/research/research.json`
- `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength/research/research.md`

**Claims per question (68 in all):** best-practices 16 (including the 2 `-prior` claims),
known-solutions 9, platform-guidelines 36, experts-view 7. Every claim is `single`, apart from the 2
`-prior` claims, which are `uncorroborated`.

**Verdicts (rule, verdict, claim ids):**
- engine-owns-mechanism: supported (opa-decouples-policy-from-service, eslint-rule-validates-an-expectation, eslint-project-owns-configuration)
- cookbook-owns-practice-claims: supported (grade-strength-reflects-confidence-net-benefit, grade-expert-opinion-not-evidence, bmj-opinion-without-basis-untrustworthy, w3c-normative-content-defines-conformance)
- team-owns-contracts-and-settings: supported (eslint-project-owns-configuration, eslint-rule-defaults-merged-with-user-options, w3c-discretionary-items, iso-supplier-chosen-characteristics-stated, c-implementation-defined-documented, rfc2119-no-imposed-method)
- one-owner-per-statement-kind: supported (rfc8126-change-controller-named, w3c-normative-content-defines-conformance, iso-commercial-conditions-excluded, opa-decouples-policy-from-service)
- strength-follows-evidence: supported (grade-strength-reflects-confidence-net-benefit, grade-weak-recommendation-under-uncertainty, grade-net-benefit-and-certainty-set-strength, grade-confidence-and-strength-are-separate, grade-strong-despite-low-evidence-paradigms, grade-life-threatening-paradigm, gps-ungraded-statements-must-be-distinguishable, rfc2119-must-only-where-required-or-harm, rfc2026-recommended-from-accepted-wisdom, who-conditional-allows-local-adaptation)
- old-text-is-input-not-evidence: supported (grade-expert-opinion-not-evidence, who-unreviewed-recommendations-updated, bmj-opinion-without-basis-untrustworthy, bmj-keep-opinion-apart-from-evidence)
- contradicted-rule-is-replaced: supported (who-contradicting-evidence-changes-recommendation-through-review, w3c-identify-deprecated-features, eslint-deprecated-rule-names-replacement)
- unsupported-rule-returns-to-team: unsupported (unsupported-rule-returns-to-team-prior, grade-no-recommendation-when-too-speculative, gps-ungraded-statements-must-be-distinguishable, who-unreviewed-recommendations-updated)
- slot-where-no-source-fixes-value: supported (w3c-discretionary-items, iso-supplier-chosen-characteristics-stated, c-implementation-defined-documented, rfc2026-applicability-statement-fixes-values, eslint-rule-defaults-merged-with-user-options, rfc9110-recommended-floor-value)
- team-may-be-stricter: supported (rfc9325-floor-not-ceiling, rfc2026-applicability-statement-fixes-values, w3c-derived-profiles-do-not-contradict, iso-profiles-limited-and-designated)
- differ-from-should-with-reason: supported (rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2026-recommended-from-accepted-wisdom, eslint-disable-comment-carries-reason)
- differ-from-must-fails-lint: supported (rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, eslint-error-severity-fails-run, w3c-derived-profiles-do-not-contradict)
- one-home-per-concept: supported (iso-avoid-duplication-refer, iso-repetition-risks-inconsistency, w3c-reference-not-rewrite, dita-conref-reuses-content, whatwg-infra-shared-concepts-referenced, dry-single-authoritative-representation)
- bar-holds-only-what-specialist-establishes: supported (iso-requirements-objectively-verifiable, nist-conformity-assessment-demonstrates-specified-requirements, nist-assessor-parties, iso-neutrality-assessment-requirements-limited, w3c-ics-is-not-conformance)
- overpromising-name-renamed-with-alias: supported (rfc9110-deprecated-alias, eslint-deprecated-rule-names-replacement, rfc8126-deprecated-entries-stay-annotated, semver-deprecation-is-a-versioned-change)
- overlapping-rules-merge-at-lower-strength: unsupported (overlapping-rules-merge-at-lower-strength-prior, grade-lowest-critical-outcome-sets-certainty, iso-identical-wording-identical-provisions)
- misplaced-statement: supported (w3c-normative-content-defines-conformance, iso-commercial-conditions-excluded, bmj-keep-opinion-apart-from-evidence, rfc8126-change-controller-named)
- team-differs-from-should-only-with-reason-never-from-must: supported (rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, rfc2026-variance-recorded)
- safety-must-labelled-ungraded: new, MUST (gps-ungraded-statements-must-be-distinguishable, gps-overuse-warned, grade-strong-despite-low-evidence-paradigms)
- slot-states-permitted-range: new, SHOULD (w3c-slot-gives-permitted-range, iso-supplier-chosen-characteristics-stated, rfc9110-recommended-floor-value, eslint-rule-defaults-merged-with-user-options)
- slot-has-identifier: new, SHOULD (variability-identify-each-discretionary-item, iso-profiles-limited-and-designated)
- no-slot-for-safety-requirements: new, MUST, on a single source (iso-no-free-choice-for-safety)
- slots-justified-not-indecision: new, SHOULD (w3c-no-option-for-indecision, variability-justify-discretion, iso-profiles-limited-and-designated)
- team-states-its-choices: new, SHOULD (w3c-ics-records-implementation-choices, c-implementation-defined-documented, iso-supplier-chosen-characteristics-stated)
- retired-rule-kept-annotated: new, SHOULD (rfc8126-deprecated-entries-stay-annotated, w3c-identify-deprecated-features, rfc9110-deprecated-alias, semver-deprecation-is-a-versioned-change)
- rule-has-named-change-owner: new, SHOULD (rfc8126-change-controller-named)
- same-wording-same-provision: new, SHOULD (iso-identical-wording-identical-provisions, w3c-same-phrase-same-meaning)

**Findings that change how the rules read:**
- `conventions.md` *Who Decides What*: not found against; both its rules are supported. "Never from a
  MUST" holds where a team claims conformance (ISO/IEC 3.3.3 forbids deviation only if conformance is
  claimed; RFC 2026 §9.1 allows a recorded variance): an open question and a note, not a
  contradiction.
- Strength notes in research.md: old-text-is-input-not-evidence MUST; one-home-per-concept SHOULD;
  team-may-be-stricter MAY; overpromising-name-renamed-with-alias SHOULD (no source defines the
  "overpromising" trigger).
- strength-follows-evidence: no source names a tool convention as grounds for SHOULD; an open
  question, not a mark-down.

**Notes and limitations:** each `new` verdict carries a `strength` field (the validator accepts it);
the two `-prior` claims are filed under best-practices. Oxford CEBM, the NICE manual, iso.org, PubMed
and PMC were blocked (limitations); the ISO Directives are quoted from a 2021 redline copy, the WHO
handbook from a third-party copy of the 2012 edition, the two GRADE papers from copies hosted by
ILCOR.

**Open questions (7, in research.json):** where an unsupported rule goes; at what strength merged
rules land; whether a tool convention earns SHOULD; whether differing from a SHOULD needs a recorded
reason or only weighing; what counts as "overpromising"; what criteria a safety-duty MUST needs;
whether a team may differ from a MUST by not claiming conformance.
