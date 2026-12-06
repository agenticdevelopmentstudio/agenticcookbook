# Research: guideline-formatting

Researched 2026-12-06 at base commit `b37bf7e88b235f11a88fdb7b91718061e31b00bd`, for `cookbook/guidelines/cookbook/authoring/guideline-formatting`. The research covers how a cookbook guideline is laid out: meta, title, summary, scope, structured guidance, roled parts, named rules, the research each rule cites, the compliance section, the `triggers` field and the change history. It also covers how specifications declare the values they leave to the implementer. Keyword case and severity belong to `requirement-keywords`, the triggers vocabulary to `activity-triggers`, and rule ownership and strength to `rule-ownership-and-strength`. They are cited, never restated.

**Summary.** The standards bodies (IETF, W3C, ISO/IEC) and the style-guide owners (Google, Microsoft) agree on the shape of a rule-bearing document:

- a required summary or scope near the top, which holds no requirements and stands alone;
- requirements written in one consistent, recognisable style;
- normative and informative parts labelled, with examples and notes never normative;
- each requirement identifiable, verifiable, unambiguous and stating one thought, with its rationale kept beside it;
- one heading hierarchy, and lists of parallel items;
- a change record per version, newest first, that explains the changes and is not a commit log.

Two of the old rules are stronger than their sources. RFC 2119 keywords are one requirement style among several and are not required (RFC 8174), and the evidence link per rule is a SHOULD in AGREE II and the IOM standards. Specifications also gather the values they leave to the implementer in a place of their own, with an identifier for each. The old role lists have no role for this (the `slots` role). No outside source speaks to cookr's own mechanics.

## Best practices

**Layout and scanning (Microsoft, Google).**
- Organise text into discrete components so it can be scanned (`ms-discrete-components`).
- Lead with what matters most, with the key words at the start of headings and paragraphs (`ms-lead-with-most-important`).
- Make every item in a list consistent in structure (`ms-list-consistent-structure`, `google-list-same-structure`).
- Use lists of two to seven items, and never a list of one (`ms-list-two-to-seven`, `google-no-single-item-list`).
- Use one unique level-1 heading per page (`google-single-h1`), and never skip a heading level (`google-no-skipped-levels`).

**Recommendations backed by evidence (AGREE II, IOM).** These come from clinical guideline methodology, the nearest standards for documents whose recommendations stand on evidence.
- Link each recommendation explicitly to its supporting evidence (`agree-explicit-evidence-link`).
- Summarise the evidence and its gaps for each recommendation (`iom-evidence-and-gaps`), and explain the reasoning behind it (`iom-reasoning-per-recommendation`).
- Make recommendations specific and unambiguous (`agree-specific-unambiguous`), and make key recommendations easy to identify (`agree-key-recommendations-identifiable`).
- Write recommendations in a standardized form that states the action and when it applies (`iom-standardized-form`).
- Word strong recommendations so that compliance can be evaluated (`iom-compliance-evaluable`).

**Change history and versions (Keep a Changelog, SemVer).**
- Give every version an entry (`kac-entry-per-version`).
- Put the latest version first (`kac-latest-first`), and show each version's release date (`kac-release-date`).
- An entry documents the noteworthy difference, often across several commits (`kac-entry-documents-noteworthy-difference`).
- Once a version is released, its contents are never modified (`semver-released-immutable`).

**Checking documents like code.** Docs as Code writes documentation with the same tools as code, code review and automated tests among them (`wtd-docs-as-code`). This is a practitioner source, used because no standards body defines the practice.

## Known solutions

**markdownlint.**
- MD001 flags a skipped heading level (`mdl-md001-heading-increment`).
- MD025 allows one top-level heading as the title (`mdl-md025-single-title`), and treats a front-matter `title` as that heading, so a later H1 is reported (`mdl-md025-front-matter-title`).
- MD041 expects the first line to be a top-level heading, at should strength (`mdl-md041-first-line-heading`).
- MD043 holds a set of files to one required heading structure (`mdl-md043-required-headings`).
- Custom rules cover project-specific requirements (`mdl-custom-rules`).
- Rules are configured by code or by readable alias (`mdl-rule-names-and-aliases`).

**Vale.**
- A rule is one file, and a style is a directory of them (`vale-rule-per-file`).
- A rule names the values a project will want to set its own way (`vale-params`).
- Configuration adjusts a rule or a style without touching its files (`vale-config-without-touching-rules`).

**ESLint.**
- A rule with options must declare them in a schema (`eslint-options-schema`).
- User options are merged over the rule's defaults (`eslint-default-options`).
- A retired rule is marked deprecated, not silently dropped (`eslint-deprecated-rule`).

**JSON Schema.**
- Required metadata is declared with `required` (`json-schema-required`).
- Unlisted fields are controlled with `additionalProperties` (`json-schema-additional-properties`).
- The mechanism is standard, but no source fixes which fields a guideline's meta must carry. `gf-frontmatter-complete` is recorded as a slot, `required-meta-fields` (`gf-frontmatter-complete-prior`).

**Rules about tool behaviour and fields.** These are cookr's own mechanics, and no outside source speaks to them. Each is recorded as unsupported, with a prior claim:
- the `domain` field (`no-domain-field-prior`);
- the `type` value (`gf-type-field-prior`);
- what `cookr validate` checks on a roled artifact (`conv-roled-artifact-complete-prior`);
- which folders may hold roles (`conv-no-roles-under-reviewing-prior`);
- the four compiled skills (`conv-four-skills-prior`) and their names (`conv-skill-names-prior`);
- legacy compiling and the research exemption (`conv-legacy-keeps-working-prior`);
- the `triggers` field (`gf-triggers-field-prior`), whose vocabulary belongs to `activity-triggers`.

## Platform guidelines

**Scope and conformance (W3C, ISO/IEC, IETF).**
- Include a conformance clause that states what is required of implementers (`w3c-include-conformance-clause`, `w3c-conformance-clause-defines-requirements`).
- Define the scope (`w3c-define-scope`, `iso-scope-mandatory`), at the start of the document (`w3c-scope-at-beginning`).
- The scope holds statements of fact and no requirements (`w3c-scope-no-requirements`, `iso-scope-no-requirements`).
- The scope is succinct enough to serve as an abstract (`iso-scope-succinct-summary`).
- Every RFC must have an Abstract (`rfc7322-abstract-required`), placed in a required order (`rfc7322-order-required`).
- The Abstract is complete in itself, because it is read in isolation (`rfc7322-abstract-complete-in-itself`).
- The RFC Style Guide lists an RFC's elements and marks which are required (`rfc7322-required-elements`).

**Requirement style (W3C, IETF).** Only the structural part of the keyword rules was judged. Keyword case belongs to `requirement-keywords`.
- Use one consistent style for requirements and explain how to tell them apart (`w3c-consistent-requirement-style`, `w3c-differentiate-requirements`).
- Specifications use several styles, RFC 2119 keywords among them (`w3c-requirement-styles-vary`).
- Keywords make requirements easy to spot (`w3c-rfc-keywords-easy-to-spot`) and bring clarity (`rfc8174-keywords-bring-clarity`), but normative text does not require them (`rfc8174-keywords-not-required`). `gf-rfc-keywords` and `gf-named-rules` are therefore contradicted at MUST (`gf-rfc-keywords-prior`, `gf-named-rules-prior`).
- A keyword requirement takes the form subject, keyword, operation (`w3c-requirement-form`).
- Use keywords sparingly, only where they are required (`rfc2119-sparingly`), and never to impose a method (`rfc2119-no-method`).
- Requirements are objectively verifiable (`iso-requirements-verifiable`), and free of subjective phrases such as "sufficiently strong" (`iso-no-subjective-phrases`).
- Write test assertions for requirements (`w3c-write-test-assertions`).

**Normative and informative (W3C, ISO/IEC, IETF).**
- Label content as normative or informative (`w3c-label-normative-informative`), and put the label in the section heading (`w3c-label-in-heading`).
- Distinguish informative material clearly (`mos-distinguish-informative`), and have an informative section say so at its start (`mos-informative-say-so`).
- Avoid normative-sounding language in informative sections (`w3c-no-normative-language-in-informative`).
- Never make an example, figure or note normative (`mos-examples-informative`, `iso-examples-no-requirements`).
- Mark each reference as normative or informative (`rfc7322-references-marked`).

**Identifiers and references (ISO/IEC, W3C).**
- Give each cross-referenced list item a unique identifier (`iso-list-item-unique-identifier`).
- Date references to specific clauses, because later editions renumber them (`iso-dated-references-renumbering`).
- Keep anchors across versions so links do not break (`mos-keep-anchors-across-versions`).
- Avoid duplication (`iso-avoid-duplication`), and invoke a requirement by reference, not repetition (`iso-by-reference`).
- Reuse what other documents define rather than rewrite it (`w3c-reuse-not-rewrite`).

**Values left to the implementer (W3C, ISO/IEC, C).**
- The W3C calls such values discretionary items (`w3c-discretionary-items`), defines them (`w3c-variability-discretionary-defined`) and gives each one an identifier (`w3c-variability-identifier-per-item`).
- Optional features are listed in their own section (`w3c-optional-features-own-section`), each with a unique designation (`w3c-optional-feature-designation`).
- Give a range or set of permitted values rather than leaving them open (`w3c-range-for-implementation-values`).
- ISO requires values chosen by the supplier to be stated (`iso-supplier-values-stated`), and says how unspecified values are measured and stated (`iso-unspecified-values-how-stated`).
- C defines implementation-defined behaviour (`c11-implementation-defined`) and gathers every such choice in one annex (`c11-implementation-choices-listed`).
- The old role lists in `gf-roled-parts` and `conv-role-values` have no role for this, so they are contradicted (`gf-roled-parts-prior`, `conv-role-values-prior`). The conventions document (`guide/introduction/conventions.md`) carries the same gap: its role list also lacks the `slots` role.

**Change records (W3C, ISO/IEC).**
- The W3C Process requires new features and substantive changes to be documented publicly (`w3c-process-document-new-features`, `w3c-process-document-substantive-changes`).
- ISO's Foreword states the significant changes from the previous edition (`iso-foreword-significant-changes`).
- No source fixes the table columns in `gf-change-history`, so it is a slot, `change-history-format` (`gf-change-history-prior`).

**Headings (W3C WAI).** Skipping heading ranks is confusing and should be avoided (`wai-skipping-heading-ranks`).

**Documentation forms (Diátaxis).**
- Diátaxis names four forms of documentation, and organises documentation around them (`diataxis-four-forms`).
- Reference material links out to other forms rather than holding them (`diataxis-reference-links-out`).
- Reference material is useful when it is consistent (`diataxis-reference-consistent`).

## The expert's view

**Write each requirement well (NASA).**
- One thought per statement, with no requirement and rationale mixed in one paragraph (`nasa-one-thought`), and one "shall" per statement (`nasa-single-shall`).
- Requirements are clear and unambiguous (`nasa-clear-unambiguous`).
- Each can be shown by test, demonstration, inspection or analysis (`nasa-verifiable-by-four-methods`).
- Avoid unverifiable words such as adequate, sufficient and user-friendly (`nasa-unverifiable-terms`).
- Capture an intelligible rationale with each requirement (`nasa-intelligible-rationale`, `nasa-rationale-captured`).

**What people get wrong.**
- Letting explanation absorb instruction and description that belong elsewhere (`diataxis-explanation-bounded`).
- Switching requirement styles midway; whatever style is chosen, stick to it (`w3c-stick-to-style`).
- Using commit-log diffs as a changelog (`kac-not-commit-log`).
- Skipping test assertions, which find the inconsistencies, gaps and untestable statements (`w3c-test-assertions-find-gaps`).

**Strength and structure of the old rules.**
- `gf-title-heading` asks for an H1 that matches the front-matter title, at MUST. The tools take a front-matter title as the H1 itself, and ask for a first-line heading only at should, so the rule is contradicted (`gf-title-heading-prior`).
- `gf-rule-cites-research` requires a citation per rule at MUST. The appraisal sources support the evidence link at should, so it is contradicted at its strength (`gf-rule-cites-research-prior`).
- `gf-research-folder` fixes the research record's file layout. No source fixes that layout, so it is a slot, `research-record-layout` (`gf-research-folder-prior`).
- `gf-compliance-section` has no outside source for a document-embedded compliance section (`gf-compliance-section-prior`).
