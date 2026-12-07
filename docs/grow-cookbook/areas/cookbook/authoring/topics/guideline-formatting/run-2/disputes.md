# Disputes, round 4 (lossless)

## Cookr mechanics and rules the routing left out

The routing marked these rules unsupported (left out): `no-domain-field`, `gf-type-field`, `conv-roled-artifact-complete`, `conv-no-roles-under-reviewing`, `conv-four-skills`, `conv-skill-names`, `conv-legacy-keeps-working`, `gf-compliance-section` and `gf-triggers-field`. The research's limitations say no outside source speaks to cookr's own mechanics. That covers the skills a role compiles to, skill names, roles under `guidelines/reviewing/`, the `domain` and `type` fields, legacy compiling, research file names and a compliance section. Each sentence below either states one of those rules or states cookr behaviour that no claim covers.

- L3.4: The four required roles and the `routes`/`hosts/` ban come from `conv-roled-artifact-complete`, which is unsupported and left out. The part of the sentence that is kept, one role for every part but the intro and the history, is carried by `gf-roled-parts` and its build-bar line.
- L3.6: This is `conv-four-skills` (unsupported, left out). It is cookr compile mechanics.
- L3.7: This is `conv-skill-names` (unsupported, left out).
- L3.8: This is `conv-legacy-keeps-working` (unsupported, left out). `research-exempt.json` is cookr mechanics.
- L3.13, L3.68, L3.98: These describe the build-bar mechanics. R1.4 found that no rule in `## Rules` requires a build bar, and that the reviewer parts must not check what no rule states. The how-to keeps the informative mention of the build bar ("Write the build bar from the rules").
- L3.15: `type: guideline` (`gf-type-field`) and leaving out `domain` (`no-domain-field`) are unsupported. The research does not cover a UUID `id` either. The fields the meta holds are the `required-meta-fields` slot (`gf-frontmatter-complete`).
- L3.16: `approved-by` and `approved-date` are cookr's approval stamps. No claim covers them, and the field list is the `required-meta-fields` slot.
- L3.23: Continuation indenting is how cookr parses a named bullet, which is cookr mechanics. No claim speaks to it.
- L3.57: This is `gf-type-field` (unsupported, left out). Its cited claim `json-schema-enum` is not in the research.
- L3.67, L3.69: These rows come from the conventions table that maps roles to compiled skills (`conv-four-skills`, unsupported) and from a worked example path. Both are cookr mechanics.
- L3.73, L3.74, L3.75, L3.76, L3.77, L3.78: Each cites a `-prior` claim of an unsupported rule: `conv-roled-artifact-complete`, `conv-role-values` (contradicted and replaced by `gf-roled-parts`), `conv-no-roles-under-reviewing`, `conv-four-skills`, `conv-skill-names` and `conv-legacy-keeps-working`. A `-prior` claim can never be cited.
- L3.89: This is `gf-compliance-section` (unsupported, left out), and its claim is a `-prior` claim.
- L3.90: This is `gf-triggers-field` (unsupported, left out), and its claim is a `-prior` claim.
- L3.91: The `domain`, `type` and `triggers` checks belong to `no-domain-field`, `gf-type-field` and `gf-triggers-field`, which are all unsupported. The missing-field check is kept as the reviewer item for `required-meta-fields`.
- L3.97: The four required roles, `routes`/`hosts/` and roled guidelines under `guidelines/reviewing/` come from `conv-roled-artifact-complete` and `conv-no-roles-under-reviewing` (both unsupported). The part of the sentence that is kept, a part with no role or a role outside the list, stays as the reviewer item under "Parts and slots".
- L3.101: This is `gf-compliance-section` (unsupported, left out). No source speaks to a compliance section.

## Slots: the research left the value to the team

- L3.9, L3.86, L3.100: The `## Change History` heading, its table columns and its place as the last section are the `change-history-format` slot, per the verdict on `gf-change-history`. The rest of L3.100 stays in the reviewer item under "Sources and history": no dated entry per version, no account of changes, oldest first, or a list of commits. L3.86 also cites `w3c-process-document-substantive-changes`, which supports documenting changes, not columns.
- L3.56: The field list is the `required-meta-fields` slot, per the verdict on `gf-frontmatter-complete`. The second check refuted `json-schema-required`, so the rule cannot be a MUST. The other cited claims are not in the research: `rfc7991-front-matter-metadata` and `remark-lint-frontmatter-schema`.
- L3.79: The fields of a research record are the `research-record-layout` slot, per the verdict on `gf-research-folder`.
- L3.22, L3.96: `research/research.json` and verdicts are the research record's layout, which is the `research-record-layout` slot. The research limitations put research file names outside every source. The supported part of L3.96, a rule with no citation, stays in the reviewer item "A rule with no citation, or a cited id not in the research record".
- L3.80, L3.81, L3.82, L3.83: These describe the layout of the research record and how cookr handles it: verdict values, owner-decides warnings, `research-exempt.json`, and named rules in unroled guidelines. That layout is the `research-record-layout` slot or cookr mechanics. L3.82 and L3.83 cite `-prior` claims of contradicted rules (`gf-research-folder-prior` and `gf-rule-cites-research-prior`). The contradicted verdicts replaced those rules with `gf-research-folder` and `gf-rule-cites-research`, which cite `agree-explicit-evidence-link` and `iom-evidence-and-gaps`.

## Old rule lists and old owner questions

- L3.10, L3.11, L3.12: These are the old review-bar lists. They name rules the routing left out (`no-domain-field`, `gf-type-field`, `conv-*`, `gf-triggers-field` and `gf-compliance-section`), list rules that were contradicted and replaced, and give strengths the research changed. Examples of changed strengths:
  - `gf-frontmatter-complete`, `gf-named-rules`, `gf-roled-parts`, `gf-rule-cites-research`, `gf-research-folder` and `gf-change-history` are now SHOULD.
  - `scope-holds-no-requirements` and `normative-keywords-only-where-required` are now MUST.

  The current review bar lists every current rule at its current strength.
- L3.45: The owner questions were all settled by the routing, which has no open questions and no real splits.
  - The strengths now follow the cited claims.
  - `gf-title-heading` was contradicted and renamed `single-h1`.
  - `gf-compliance-section` is unsupported and left out.
  - `examples-are-non-normative` is a MUST NOT from `iso-examples-no-requirements`.
  - The change history is newest first from `kac-latest-first`.
  - The `conv-*` tool rules are unsupported and left out.
- L3.33: This sentence keeps the old keyword rule "for the owner". The contradicted verdict on `gf-rfc-keywords` replaced that rule. It is now a SHOULD citing `rfc8174-keywords-not-required`, `w3c-requirement-styles-vary`, `w3c-rfc-keywords-easy-to-spot` and `rfc8174-keywords-bring-clarity`, and nothing is left for the owner. No claim covers "bold". The supported content is carried in the rationale bullet "Keywords help but are not the only style".
- L3.58: This cites `gf-title-heading-prior`, a `-prior` claim of a contradicted rule. The rule was replaced by `single-h1`.
- L3.21: The weakest-claim strength rule is the routing's, and no claim in this research states it (the research limitations say so). It belongs to [rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d), and `link-instead-of-repeating` has this guideline link to it rather than restate it. The how-to bullet "Read the strength from the evidence" links to it.

## Strength changed by the research

- L3.59: The rule's MUST is kept: `gf-summary-statement` still requires the summary statement, ahead of the body. Its claims (`rfc7322-abstract-required`, `rfc7322-order-required` and `iso-scope-mandatory`) speak of the abstract's place under the title, not of an H1 heading. Under `single-h1` the title is either the meta `title` or an H1, so the rule says "directly under its title". "Immediately after the H1" is carried as a check in the build-bar line for `gf-summary-statement` and in the how-to, which states that this cookbook's intro carries an H1.
- L3.61: `conformance-and-scope-statement` was renamed `conformance-statement`. It is now a MUST, because `w3c-include-conformance-clause` requires a conformance clause. A SHOULD would understate its claims. The statement it requires is kept, at MUST.
- L3.62: `gf-structured-guidance` is a SHOULD. Its claims set that strength: `w3c-stick-to-style` is advice and `agree-key-recommendations-identifiable` is a quality rating, as the rationale bullet "Rules are told apart from everything else" says. The old MUST is not covered.
- L3.63: `normative-keywords-only-where-required` is now a MUST, because `rfc2119-sparingly` says the keywords "MUST only be used where it is actually required". The old SHOULD understates its claim. The content is carried in the rationale bullet "Keywords are a tool, not decoration", which keeps this sentence's wording.

## Sources the research does not hold

The research holds no source for WCAG, xml2rfc or RFC 7991, remark-lint-frontmatter-schema, Astro content collections, OWASP ASVS, Martin Fowler, GOV.UK, the two National Academies chapter pages, or markdownlint's CustomRules.md. The research's markdownlint sources are its README and Rules.md, and its IOM source is the copy hosted by USPSTF. It also holds no claim for JSON Schema's `enum`, Vale's existence check or Vale's scopes. A sentence whose words rest on these sources cannot be covered by a cited claim. Where part of such a sentence is supported, the rationale keeps that part.

- L3.26: xml2rfc v3 has no source. The RFC 7322 part is kept in the rationale bullet "Meta fields are a team's setting".
- L3.27: JSON Schema `enum` and remark-lint-frontmatter-schema have no source. The `required` and `additionalProperties` part is kept in the same rationale bullet.
- L3.34: WCAG, xml2rfc anchors and Vale scopes have no source.
- L3.35: OWASP ASVS has no source. The Manual of Style part is kept in the rationale bullet "Rules are named and keep their names", from `mos-keep-anchors-across-versions`.
- L3.38: Martin Fowler has no source. The Diátaxis part is kept in the rationale bullet "Each rule has its reasons", from `diataxis-explanation-bounded`.
- L3.39: WCAG 2.2 has no source. The W3C, Manual of Style and RFC 7322 parts are kept in the rationale bullets "Informative text is labelled and sounds informative" and "One home per topic".
- L3.40: GOV.UK has no source. The research has no claim that a Diátaxis how-to links out (`diataxis-how-to-link-out` is not in the research). The Diátaxis reference part is kept in "One home per topic", from `diataxis-reference-links-out`.
- L3.42: No claim covers a W3C report's status section explaining or linking to significant changes. The supported part, that substantive changes and new features are documented publicly, is kept in the rationale bullet "Versions are fixed once released, and each is recorded", from `w3c-process-document-substantive-changes` and `w3c-process-document-new-features`.
- L3.44: Astro content collections and Vale's existence check have no source. The Write the Docs and MD043 parts are kept in the rationale bullet "A shared layout can be checked".
- L3.46, L3.47, L3.48, L3.49, L3.50, L3.51, L3.52, L3.53, L3.54, L3.55: These references are not sources in the research. They are the National Academies chapters, GOV.UK, markdownlint CustomRules.md, remark-lint-frontmatter-schema, Astro, OWASP ASVS, RFC 7991, WCAG 2.2 and Martin Fowler. The references part lists only what the research holds.
- L3.64: The `gf-named-rules` verdict was contradicted and the rule was replaced by a SHOULD. Its cited claims are not in the research: `wcag-sc-number-and-short-name`, `rfc7991-anchor-attribute`, `vale-markup-aware-scopes` and `w3c-qa-consistent-requirement-style`. The kebab-case form and keyword are carried in the how-to and in the reviewer item for an unnamed rule.
- L3.66: OWASP ASVS has no source, so `asvs-versioned-identifiers` and `asvs-positional-ids-problematic` are not in the research. `no-positional-rule-identifiers` now cites `iso-dated-references-renumbering`, and its SHOULD NOT is kept.
