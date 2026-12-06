I rewrote both research files for guideline-formatting, and validate prints "✓ Research passed." It also prints 13 `prior-rule-kept` warnings. Those come from rules.md, which still cites the old `-prior` claims for the contradicted and unsupported rules. They clear when the topic is rewritten under the new verdicts. I left rules.md alone, because you asked for only these two files.

Files:
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/research/research.md

**Claims per question:** 120 claims in all, 102 from sources and 18 `-prior` claims.

| Question | Total | From sources | `-prior` |
|---|---|---|---|
| platform-guidelines | 56 | 55 | 1 |
| best-practices | 28 | 21 | 7 |
| known-solutions | 24 | 15 | 9 |
| experts-view | 12 | 11 | 1 |

**Sources and checks:**
- I fetched every cited page and checked every quote word for word against the fetched text; for PDFs I extracted the text locally.
- iso.org was blocked, so the ISO/IEC Directives Part 2 quotes come from a 2021 redline copy hosted by cta.tech and a 2018 sample rendering hosted by Metanorma.
- The IOM standards come from a copy hosted by USPSTF, because the National Academies and NCBI copies were blocked.
- Every claim is named in research.md and appears in at least one verdict.
- There are no splits, so `open_questions` is empty.
- The research.md findings note that `guide/introduction/conventions.md` also lacks the `slots` role.

**Verdicts** (65: one for each of the 59 rules, plus 6 new):
- gf-frontmatter-complete — slot `required-meta-fields`: json-schema-required, json-schema-additional-properties, rfc7322-required-elements, gf-frontmatter-complete-prior
- no-domain-field — unsupported: no-domain-field-prior
- gf-type-field — unsupported: gf-type-field-prior
- gf-title-heading — contradicted: mdl-md041-first-line-heading, mdl-md025-front-matter-title, google-single-h1, gf-title-heading-prior
- single-h1 — supported: google-single-h1, mdl-md025-single-title
- no-skipped-heading-levels — supported: google-no-skipped-levels, wai-skipping-heading-ranks, mdl-md001-heading-increment
- gf-summary-statement — supported: rfc7322-abstract-required, rfc7322-order-required, iso-scope-mandatory, w3c-scope-at-beginning
- summary-complete-in-itself — supported: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary
- summary-leads-with-most-important — supported: ms-lead-with-most-important
- conformance-and-scope-statement — supported: w3c-include-conformance-clause, w3c-conformance-clause-defines-requirements
- guideline-defines-scope — supported: w3c-define-scope, iso-scope-mandatory, w3c-scope-at-beginning
- scope-holds-no-requirements — supported: w3c-scope-no-requirements, iso-scope-no-requirements
- gf-structured-guidance — supported: w3c-consistent-requirement-style, w3c-differentiate-requirements, w3c-stick-to-style
- guidance-in-discrete-components — supported: ms-discrete-components
- list-items-share-one-structure — supported: google-list-same-structure, ms-list-consistent-structure
- keep-rule-lists-short — supported: ms-list-two-to-seven, google-no-single-item-list
- key-rules-identifiable — supported: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot
- gf-rfc-keywords — contradicted: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity, gf-rfc-keywords-prior
- normative-keywords-only-where-required — supported: rfc2119-sparingly
- keywords-impose-no-method — supported: rfc2119-no-method
- gf-named-rules — contradicted: rfc8174-keywords-not-required, iso-list-item-unique-identifier, w3c-variability-identifier-per-item, mdl-rule-names-and-aliases, gf-named-rules-prior
- conv-named-rules — supported: iso-list-item-unique-identifier, w3c-variability-identifier-per-item, w3c-optional-feature-designation
- one-requirement-per-rule — supported: nasa-one-thought, nasa-single-shall
- rule-specific-and-unambiguous — supported: agree-specific-unambiguous, nasa-clear-unambiguous
- rules-are-verifiable — supported: iso-requirements-verifiable, nasa-verifiable-by-four-methods, iom-compliance-evaluable
- rule-in-standardized-form — supported: iom-standardized-form, w3c-requirement-form
- rule-states-when-it-applies — supported: iom-standardized-form
- rule-has-rationale — supported: nasa-intelligible-rationale, nasa-rationale-captured, iom-reasoning-per-recommendation, iom-evidence-and-gaps
- conv-rationale-to-references — supported: diataxis-explanation-bounded, nasa-one-thought
- stable-rule-identifiers — supported: mos-keep-anchors-across-versions, mdl-rule-names-and-aliases
- no-positional-rule-identifiers — supported: iso-dated-references-renumbering
- gf-roled-parts — contradicted (no `slots` role): w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, c11-implementation-choices-listed, vale-params, gf-roled-parts-prior
- conv-roled-parts — supported: diataxis-four-forms, w3c-label-in-heading
- informative-part-says-so — supported: mos-informative-say-so, w3c-label-normative-informative
- mark-normative-and-informative — supported: w3c-label-normative-informative, mos-distinguish-informative
- informative-text-not-normative-sounding — supported: w3c-no-normative-language-in-informative, mos-informative-say-so
- examples-are-non-normative — supported: iso-examples-no-requirements, mos-examples-informative
- references-marked-normative-or-informative — supported: rfc7322-references-marked, w3c-label-in-heading
- conv-roled-artifact-complete — unsupported: conv-roled-artifact-complete-prior
- conv-role-values — contradicted (no `slots` role): w3c-optional-features-own-section, w3c-variability-identifier-per-item, iso-supplier-values-stated, c11-implementation-choices-listed, vale-params, conv-role-values-prior
- conv-no-roles-under-reviewing — unsupported: conv-no-roles-under-reviewing-prior
- conv-four-skills — unsupported: conv-four-skills-prior
- conv-skill-names — unsupported: conv-skill-names-prior
- conv-legacy-keeps-working — unsupported: conv-legacy-keeps-working-prior
- gf-research-folder — slot `research-record-layout`: agree-explicit-evidence-link, iom-evidence-and-gaps, gf-research-folder-prior
- gf-rule-cites-research — contradicted (SHOULD, not MUST): agree-explicit-evidence-link, iom-evidence-and-gaps, gf-rule-cites-research-prior
- conv-research-cited — supported: agree-explicit-evidence-link, iom-evidence-and-gaps
- conv-one-source-per-topic — supported: iso-avoid-duplication, w3c-reuse-not-rewrite
- link-instead-of-repeating — supported: iso-by-reference, diataxis-reference-links-out, w3c-reuse-not-rewrite
- gf-change-history — slot `change-history-format`: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-per-version, gf-change-history-prior
- change-history-entry-per-version — supported: kac-entry-per-version
- change-history-explains-changes — supported: w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference
- change-history-dates-each-version — supported: kac-release-date
- change-history-newest-first — supported: kac-latest-first
- change-history-not-commit-log — supported: kac-not-commit-log
- released-versions-immutable — supported: semver-released-immutable
- gf-compliance-section — unsupported: gf-compliance-section-prior
- gf-triggers-field — unsupported: gf-triggers-field-prior
- check-guidelines-automatically — supported: wtd-docs-as-code, mdl-md043-required-headings, mdl-custom-rules, vale-rule-per-file
- declare-values-left-to-implementer — new: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options
- range-for-left-values — new: w3c-range-for-implementation-values
- test-assertion-per-rule — new: w3c-write-test-assertions, w3c-test-assertions-find-gaps
- no-subjective-terms — new: iso-no-subjective-phrases, nasa-unverifiable-terms
- retired-rule-marked-not-dropped — new: eslint-deprecated-rule, mdl-rule-names-and-aliases
- consistent-reference-layout — new: diataxis-reference-consistent, mdl-md043-required-headings
