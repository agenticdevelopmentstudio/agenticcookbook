
### Layout and checking

- **gf-frontmatter-complete**: A guideline's meta SHOULD match the team's `required-meta-fields` setting, holding every field it lists and refusing an unlisted field when the setting says to (claims: json-schema-required, json-schema-additional-properties, rfc7322-required-elements)
- **single-h1**: A guideline SHOULD have exactly one top-level heading, its title, where a front-matter `title` counts as that heading, so the title is either the front-matter `title` or an H1 on the file's first line and never both (claims: google-single-h1, mdl-md025-single-title, mdl-md025-front-matter-title, mdl-md041-first-line-heading)
- **no-skipped-heading-levels**: A guideline's headings SHOULD NOT skip a level (claims: google-no-skipped-levels, wai-skipping-heading-ranks, mdl-md001-heading-increment)
- **consistent-reference-layout**: Guidelines SHOULD share one layout of parts and headings (claims: diataxis-reference-consistent, mdl-md043-required-headings)
- **check-guidelines-automatically**: A guideline's structure SHOULD be checked automatically, with the same kind of tools and tests as code (claims: wtd-docs-as-code, mdl-md043-required-headings, mdl-custom-rules, vale-rule-per-file)

### Summary, conformance and scope

- **gf-summary-statement**: A guideline MUST open, directly under its title, with a summary statement of its purpose and contents, ahead of the body (claims: rfc7322-abstract-required, rfc7322-order-required, iso-scope-mandatory)
- **summary-complete-in-itself**: The summary SHOULD be succinct and complete in itself, a concise overview a reader can take without the body or the rest of the guideline (claims: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary)
- **summary-leads-with-most-important**: The summary SHOULD lead with what matters most to its reader (claim: ms-lead-with-most-important)
- **conformance-statement**: A guideline MUST include a conformance statement that says what following it requires (claims: w3c-include-conformance-clause, w3c-conformance-clause-defines-requirements)
- **guideline-defines-scope**: A guideline MUST state its scope (claims: w3c-define-scope, iso-scope-mandatory)
- **scope-at-beginning**: The scope statement SHOULD come at the beginning of the guideline (claim: w3c-scope-at-beginning)
- **scope-holds-no-requirements**: The scope statement MUST NOT contain requirements, permissions or recommendations (claim: iso-scope-no-requirements)
- **scope-states-facts**: The scope statement SHOULD be written as simple, direct statements of fact (claim: w3c-scope-no-requirements)

### Parts, slots and labels

- **gf-roled-parts**: Each part of a guideline but its intro and its change history SHOULD be labelled with the form of documentation it holds, by carrying one role, shown by its heading, from `rules`, `slots`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and `references`, where `slots` is the `## Slots` part, read by the builder and the reviewer (claims: diataxis-four-forms, w3c-label-in-heading, w3c-optional-features-own-section)
- **declare-values-left-to-implementer**: Each value a guideline leaves to the team SHOULD be declared in the `## Slots` part as one item, `` - `kebab-name`: … ``, whose name identifies it and whose text says what the value is and how the team states it, and named by the rule that uses it in place of a value (claims: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options)
- **range-for-left-values**: A slot SHOULD give the range or set of values it permits, where it can, rather than leave its value open (claim: w3c-range-for-implementation-values)
- **informative-part-says-so**: A guideline SHOULD clearly distinguish its normative content from its informative content, with each informative part saying that it is informative in its first sentence (claims: w3c-label-normative-informative, mos-distinguish-informative, mos-informative-say-so)
- **informative-text-not-normative-sounding**: An informative part SHOULD NOT use language that reads as a requirement (claims: w3c-no-normative-language-in-informative, mos-informative-say-so)
- **examples-are-non-normative**: An example MUST NOT state a requirement (claim: iso-examples-no-requirements)
- **notes-and-figures-non-normative**: A guideline SHOULD NOT make any example, diagram, figure or note normative (claim: mos-examples-informative)

### Requirement style

- **gf-structured-guidance**: A guideline SHOULD state its requirements in one style, kept throughout, that sets each of them apart from the rest of its text so a reader can pick it out where it stands (claims: w3c-consistent-requirement-style, w3c-differentiate-requirements, w3c-stick-to-style, agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
- **gf-rfc-keywords**: A rule SHOULD state its requirement level with an RFC 2119 keyword (claims: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity)
- **normative-keywords-only-where-required**: A requirement keyword MUST be used only where the guideline actually requires what it states (claim: rfc2119-sparingly)
- **keywords-impose-no-method**: A requirement keyword MUST NOT be used to impose a method that the required outcome does not need (claim: rfc2119-no-method)
- **rule-in-standardized-form**: Each rule SHOULD take one form, its subject, then its keyword, then the action it requires (claims: iom-standardized-form, w3c-requirement-form)

### Lists

- **guidance-in-discrete-components**: A guideline's text SHOULD be organised into discrete components, such as headings, lists and tables, so a reader can scan it (claim: ms-discrete-components)
- **list-items-share-one-structure**: The items of a list SHOULD share one structure (claims: google-list-same-structure, ms-list-consistent-structure)
- **keep-rule-lists-short**: A list SHOULD hold at least two items and, where it can, no more than seven (claims: ms-list-two-to-seven, google-no-single-item-list)

### Writing each rule

- **one-requirement-per-rule**: A rule SHOULD express only one thought, so each rule states one requirement (claims: nasa-one-thought, nasa-single-shall)
- **rule-specific-and-unambiguous**: Each rule SHOULD be specific and unambiguous (claims: agree-specific-unambiguous, nasa-clear-unambiguous)
- **rules-are-verifiable**: Each rule SHOULD be worded so that keeping it can be objectively verified (claims: iso-requirements-verifiable, nasa-verifiable-by-four-methods, iom-compliance-evaluable)
- **no-subjective-terms**: A rule SHOULD NOT use a subjective or unverifiable term such as "adequate", "sufficient" or "user-friendly" (claims: iso-no-subjective-phrases, nasa-unverifiable-terms)
- **test-assertion-per-rule**: Each rule SHOULD have a test assertion that states how keeping it is checked (claims: w3c-write-test-assertions, w3c-test-assertions-find-gaps)
- **rule-states-when-it-applies**: Each rule SHOULD state the circumstances in which it applies, where its subject alone does not (claim: iom-standardized-form)
- **rule-has-rationale**: Each rule SHOULD have an intelligible rationale that gives its reasoning and assumptions and summarises its evidence and that evidence's gaps (claims: nasa-intelligible-rationale, nasa-rationale-captured, iom-reasoning-per-recommendation, iom-evidence-and-gaps)

### Names

- **gf-named-rules**: Each rule SHOULD carry a unique, readable name by which other text refers to it (claims: iso-list-item-unique-identifier, w3c-variability-identifier-per-item, w3c-optional-feature-designation, mdl-rule-names-and-aliases)
- **stable-rule-identifiers**: A rule's name SHOULD stay the same from one version to the next (claims: mos-keep-anchors-across-versions, mdl-rule-names-and-aliases)
- **no-positional-rule-identifiers**: A rule SHOULD NOT be identified by its position in a list or a clause (claim: iso-dated-references-renumbering)
- **retired-rule-marked-not-dropped**: A retired rule SHOULD be kept and marked deprecated rather than silently dropped (claims: eslint-deprecated-rule, mdl-rule-names-and-aliases)

### Evidence and sources

- **gf-rule-cites-research**: Each rule SHOULD link explicitly to the research claims that support it (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
- **gf-research-folder**: A guideline SHOULD keep the research it was written from in the layout the team sets in `research-record-layout` (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
- **conv-rationale-to-references**: A rule's reasons and background SHOULD be kept out of the rule's own statement and placed in the rationale and references parts (claims: diataxis-explanation-bounded, nasa-one-thought)
- **conv-one-source-per-topic**: A guideline SHOULD NOT duplicate what existing documentation already says, so a topic is written once, in one guideline (claims: iso-avoid-duplication, w3c-reuse-not-rewrite)
- **link-instead-of-repeating**: A guideline SHOULD link to material held in another document rather than contain it, referring to a requirement or concept another document defines by linking to it rather than restating it (claims: iso-by-reference, diataxis-reference-links-out, w3c-reuse-not-rewrite)
- **references-marked-normative-or-informative**: The references part MUST mark each reference as normative or informative (claim: rfc7322-references-marked)

### Change history

- **gf-change-history**: A guideline's change history SHOULD be laid out as the team sets in `change-history-format` (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes)
- **change-history-entry-per-version**: The change history SHOULD have an entry for every version (claim: kac-entry-per-version)
- **change-history-explains-changes**: Each change history entry SHOULD state the noteworthy changes from the previous version (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference)
- **change-history-dates-each-version**: Each change history entry SHOULD show its version's release date (claim: kac-release-date)
- **change-history-newest-first**: The change history SHOULD list the latest version first (claim: kac-latest-first)
- **change-history-not-commit-log**: A change history entry SHOULD NOT be a commit-log diff, so the change history is never a log of commits (claim: kac-not-commit-log)
- **released-versions-immutable**: Once a version of a guideline is released, its contents MUST NOT be modified (claim: semver-released-immutable)

