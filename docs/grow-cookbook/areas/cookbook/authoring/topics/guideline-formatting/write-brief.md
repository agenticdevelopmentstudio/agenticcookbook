# Write brief: guideline-formatting

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting (existing topic, its current text in docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- gf-frontmatter-complete: slot (claims: json-schema-required, json-schema-additional-properties, rfc7322-required-elements, gf-frontmatter-complete-prior)
- no-domain-field: unsupported (claims: no-domain-field-prior)
- gf-type-field: unsupported (claims: gf-type-field-prior)
- gf-title-heading: contradicted (claims: mdl-md041-first-line-heading, mdl-md025-front-matter-title, google-single-h1, gf-title-heading-prior)
- single-h1: supported (claims: google-single-h1, mdl-md025-single-title)
- no-skipped-heading-levels: supported (claims: google-no-skipped-levels, wai-skipping-heading-ranks, mdl-md001-heading-increment)
- gf-summary-statement: supported (claims: rfc7322-abstract-required, rfc7322-order-required, iso-scope-mandatory, w3c-scope-at-beginning)
- summary-complete-in-itself: supported (claims: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary)
- summary-leads-with-most-important: supported (claims: ms-lead-with-most-important)
- conformance-and-scope-statement: supported (claims: w3c-include-conformance-clause, w3c-conformance-clause-defines-requirements)
- guideline-defines-scope: supported (claims: w3c-define-scope, iso-scope-mandatory, w3c-scope-at-beginning)
- scope-holds-no-requirements: supported (claims: w3c-scope-no-requirements, iso-scope-no-requirements)
- gf-structured-guidance: supported (claims: w3c-consistent-requirement-style, w3c-differentiate-requirements, w3c-stick-to-style)
- guidance-in-discrete-components: supported (claims: ms-discrete-components)
- list-items-share-one-structure: supported (claims: google-list-same-structure, ms-list-consistent-structure)
- keep-rule-lists-short: supported (claims: ms-list-two-to-seven, google-no-single-item-list)
- key-rules-identifiable: supported (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
- gf-rfc-keywords: contradicted (claims: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity, gf-rfc-keywords-prior)
- normative-keywords-only-where-required: supported (claims: rfc2119-sparingly)
- keywords-impose-no-method: supported (claims: rfc2119-no-method)
- gf-named-rules: contradicted (claims: rfc8174-keywords-not-required, iso-list-item-unique-identifier, w3c-variability-identifier-per-item, mdl-rule-names-and-aliases, gf-named-rules-prior)
- conv-named-rules: supported (claims: iso-list-item-unique-identifier, w3c-variability-identifier-per-item, w3c-optional-feature-designation)
- one-requirement-per-rule: supported (claims: nasa-one-thought, nasa-single-shall)
- rule-specific-and-unambiguous: supported (claims: agree-specific-unambiguous, nasa-clear-unambiguous)
- rules-are-verifiable: supported (claims: iso-requirements-verifiable, nasa-verifiable-by-four-methods, iom-compliance-evaluable)
- rule-in-standardized-form: supported (claims: iom-standardized-form, w3c-requirement-form)
- rule-states-when-it-applies: supported (claims: iom-standardized-form)
- rule-has-rationale: supported (claims: nasa-intelligible-rationale, nasa-rationale-captured, iom-reasoning-per-recommendation, iom-evidence-and-gaps)
- conv-rationale-to-references: supported (claims: diataxis-explanation-bounded, nasa-one-thought)
- stable-rule-identifiers: supported (claims: mos-keep-anchors-across-versions, mdl-rule-names-and-aliases)
- no-positional-rule-identifiers: supported (claims: iso-dated-references-renumbering)
- gf-roled-parts: contradicted (claims: w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, c11-implementation-choices-listed, vale-params, gf-roled-parts-prior)
- conv-roled-parts: supported (claims: diataxis-four-forms, w3c-label-in-heading)
- informative-part-says-so: supported (claims: mos-informative-say-so, w3c-label-normative-informative)
- mark-normative-and-informative: supported (claims: w3c-label-normative-informative, mos-distinguish-informative)
- informative-text-not-normative-sounding: supported (claims: w3c-no-normative-language-in-informative, mos-informative-say-so)
- examples-are-non-normative: supported (claims: iso-examples-no-requirements, mos-examples-informative)
- references-marked-normative-or-informative: supported (claims: rfc7322-references-marked, w3c-label-in-heading)
- conv-roled-artifact-complete: unsupported (claims: conv-roled-artifact-complete-prior)
- conv-role-values: contradicted (claims: w3c-optional-features-own-section, w3c-variability-identifier-per-item, iso-supplier-values-stated, c11-implementation-choices-listed, vale-params, conv-role-values-prior)
- conv-no-roles-under-reviewing: unsupported (claims: conv-no-roles-under-reviewing-prior)
- conv-four-skills: unsupported (claims: conv-four-skills-prior)
- conv-skill-names: unsupported (claims: conv-skill-names-prior)
- conv-legacy-keeps-working: unsupported (claims: conv-legacy-keeps-working-prior)
- gf-research-folder: slot (claims: agree-explicit-evidence-link, iom-evidence-and-gaps, gf-research-folder-prior)
- gf-rule-cites-research: contradicted (claims: agree-explicit-evidence-link, iom-evidence-and-gaps, gf-rule-cites-research-prior)
- conv-research-cited: supported (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
- conv-one-source-per-topic: supported (claims: iso-avoid-duplication, w3c-reuse-not-rewrite)
- link-instead-of-repeating: supported (claims: iso-by-reference, diataxis-reference-links-out, w3c-reuse-not-rewrite)
- gf-change-history: slot (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-per-version, gf-change-history-prior)
- change-history-entry-per-version: supported (claims: kac-entry-per-version)
- change-history-explains-changes: supported (claims: w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference)
- change-history-dates-each-version: supported (claims: kac-release-date)
- change-history-newest-first: supported (claims: kac-latest-first)
- change-history-not-commit-log: supported (claims: kac-not-commit-log)
- released-versions-immutable: supported (claims: semver-released-immutable)
- gf-compliance-section: unsupported (claims: gf-compliance-section-prior)
- gf-triggers-field: unsupported (claims: gf-triggers-field-prior)
- check-guidelines-automatically: supported (claims: wtd-docs-as-code, mdl-md043-required-headings, mdl-custom-rules, vale-rule-per-file)
- declare-values-left-to-implementer: new (claims: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options)
- range-for-left-values: new (claims: w3c-range-for-implementation-values)
- test-assertion-per-rule: new (claims: w3c-write-test-assertions, w3c-test-assertions-find-gaps)
- no-subjective-terms: new (claims: iso-no-subjective-phrases, nasa-unverifiable-terms)
- retired-rule-marked-not-dropped: new (claims: eslint-deprecated-rule, mdl-rule-names-and-aliases)
- consistent-reference-layout: new (claims: diataxis-reference-consistent, mdl-md043-required-headings)

Second-check corrections, refuted (criteria 3 applies to these claims):
- json-schema-required: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **gf-title-heading** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: markdownlint's MD041 expects the first line of a file to be a top-level heading. (markdownlint (GitHub); claim `mdl-md041-first-line-heading`)
  - from: markdownlint treats a front-matter title as the document's top-level heading and reports any later top-level heading. (markdownlint (GitHub); claim `mdl-md025-front-matter-title`)
  - from: Google's style guide says to use a unique level-1 heading for each page and only one level-1 heading on a page. (Google for Developers (developer documentation style guide); claim `google-single-h1`)
- **gf-rfc-keywords** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: RFC 8174 says normative text does not require the RFC 2119 keywords; much normative text does without them. (IETF; claim `rfc8174-keywords-not-required`)
  - from: The W3C recognises several styles for conformance requirements: RFC 2119 keywords, imperative voice and descriptive assertions. (W3C; claim `w3c-requirement-styles-vary`)
  - from: The W3C says RFC 2119 keywords make conformance requirements easy to spot. (W3C; claim `w3c-rfc-keywords-easy-to-spot`)
  - from: RFC 8174 says the capitalized keywords bring clarity and consistency because their meanings are well defined. (IETF; claim `rfc8174-keywords-bring-clarity`)
- **gf-named-rules** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: RFC 8174 says normative text does not require the RFC 2119 keywords; much normative text does without them. (IETF; claim `rfc8174-keywords-not-required`)
  - from: ISO/IEC Directives Part 2 requires each list item that is cross-referenced to have a unique identifier. (ISO/IEC (copy hosted by the Consumer Technology Association); claim `iso-list-item-unique-identifier`)
  - from: The W3C calls it good practice to give each discretionary item an identifier. (W3C; claim `w3c-variability-identifier-per-item`)
  - from: markdownlint identifies each rule by a code and readable aliases, and configuration accepts either. (markdownlint (GitHub); claim `mdl-rule-names-and-aliases`)
- **gf-roled-parts** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The W3C suggests listing a specification's optional features in a section of their own. (W3C; claim `w3c-optional-features-own-section`)
  - from: The W3C suggests giving each optional feature a unique designation. (W3C; claim `w3c-optional-feature-designation`)
  - from: The W3C calls it good practice to give each discretionary item an identifier. (W3C; claim `w3c-variability-identifier-per-item`)
  - from: ISO/IEC Directives Part 2 lets a document leave characteristics to the supplier's free choice, and requires the chosen values to be stated. (ISO/IEC (copy hosted by the Consumer Technology Association); claim `iso-supplier-values-stated`)
  - from: The C standard gathers every implementation-defined choice in one annex (J.3) and requires an implementation to document each. (ISO/IEC JTC1/SC22/WG14 (HTML rendering at port70.net); claim `c11-implementation-choices-listed`)
  - from: A Vale rule can name the values a project will want to set its own way, so that changing one is configuration, not a copy of the rule. (Vale (docs.vale.sh); claim `vale-params`)
- **conv-role-values** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The W3C suggests listing a specification's optional features in a section of their own. (W3C; claim `w3c-optional-features-own-section`)
  - from: The W3C calls it good practice to give each discretionary item an identifier. (W3C; claim `w3c-variability-identifier-per-item`)
  - from: ISO/IEC Directives Part 2 lets a document leave characteristics to the supplier's free choice, and requires the chosen values to be stated. (ISO/IEC (copy hosted by the Consumer Technology Association); claim `iso-supplier-values-stated`)
  - from: The C standard gathers every implementation-defined choice in one annex (J.3) and requires an implementation to document each. (ISO/IEC JTC1/SC22/WG14 (HTML rendering at port70.net); claim `c11-implementation-choices-listed`)
  - from: A Vale rule can name the values a project will want to set its own way, so that changing one is configuration, not a copy of the rule. (Vale (docs.vale.sh); claim `vale-params`)
- **gf-rule-cites-research** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: AGREE II, the guideline appraisal instrument, rates whether there is an explicit link between the recommendations and the evidence supporting them. (CMAJ (Canadian Medical Association Journal); claim `agree-explicit-evidence-link`)
  - from: The IOM standards say each recommendation's reasoning should include a summary of the relevant evidence and its gaps. (Institute of Medicine (standards sheet hosted by the U.S. Preventive Services Task Force); claim `iom-evidence-and-gaps`)

## Leave out

- **no-domain-field** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The meta MUST NOT carry a `domain` field."
- **gf-type-field** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The `type` field MUST be `guideline`."
- **conv-roled-artifact-complete** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A roled artifact gives every other part a role, names each rule in its `rules` parts (`- **kebab-name**: … MUST|SHOULD|MAY …`), and sets no `routes` and no `hosts/`. `cookr validate` lists what is wrong."
- **conv-no-roles-under-reviewing** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Roles MUST be placed as follows: A guideline with roles may live under any use-case folder but `guidelines/reviewing/`, which is folded into each topic and never roled; a principle may carry roles too, an ingredient or a recipe never."
- **conv-four-skills** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A roled artifact MUST compile as follows: It compiles to four skills, each the intro plus the parts of its roles:

| Skill | Roles | Name |
|---|---|---|
| builder | `rules`, `how-to`, `examples` | `<use-case>-<tail>` |
| build-verifier | `build-bar` | `verifying-build-<tail>` |
| reviewer | `rules`, `review-focus` | `reviewing-<tail>` |
| review-verifier | `review-bar` | `verifying-review-<tail>` |"
- **conv-skill-names** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The compiled skills MUST be named as follows: The builder keeps the name the artifact would have unroled; the other three replace only its use case: `guidelines/planning/data/t` gives `planning-data-t` and `reviewing-data-t`, and `principles/t`, which has no use case, keeps its type: `principle-t` and `reviewing-principle-t`. Two artifacts whose skills would share a name, after a long name is cut to the hosts' limit, are refused, each naming the other."
- **conv-legacy-keeps-working** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The cookbook MUST keep this true: An artifact written before this design keeps working as it is: an unroled artifact compiles as it always did, and one with no research is listed in `cookbook/research-exempt.json` until its research is written."
- **gf-compliance-section** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The guideline MAY include a `## Compliance` section listing evaluated compliance checks and their status. This is recommended when the guideline is referenced by compliance checks in other categories.

**Applies when:** the guideline is referenced by one or more compliance check definitions."
- **gf-triggers-field** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The `triggers` field SHOULD be present in guideline frontmatter. It MUST be a YAML list of trigger names from the canonical taxonomy defined in `introduction/trigger-guide.md`. Empty list `[]` is acceptable for guidelines not yet classified.

**Applies when:** always."

## Slots

- **gf-frontmatter-complete** (slot `required-meta-fields`): declare `required-meta-fields` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema makes properties optional by default and lists the required ones with the required keyword, the usual way a docs pipeline checks required metadata. (json-schema.org; claim `json-schema-required`)
  - from: JSON Schema's additionalProperties controls properties a schema does not list, so a schema can refuse an unlisted field. (json-schema.org; claim `json-schema-additional-properties`)
  - from: The RFC Style Guide lists the elements an RFC holds and marks which of them are required. (IETF (RFC Editor); claim `rfc7322-required-elements`)
  - the old value, which returns as the team's setting: "All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`: id, title, type, version, status, language, created, modified, author, copyright, license, summary, platforms, tags, depends-on, related and references."
- **gf-research-folder** (slot `research-record-layout`): declare `research-record-layout` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: AGREE II, the guideline appraisal instrument, rates whether there is an explicit link between the recommendations and the evidence supporting them. (CMAJ (Canadian Medical Association Journal); claim `agree-explicit-evidence-link`)
  - from: The IOM standards say each recommendation's reasoning should include a summary of the relevant evidence and its gaps. (Institute of Medicine (standards sheet hosted by the U.S. Preventive Services Task Force); claim `iom-evidence-and-gaps`)
  - the old value, which returns as the team's setting: "The guideline MUST keep the research it was written from in `research/` in its folder: `research/research.json`, in the shape of the research-results document (`guidelines/researching/evidence/research-results-document`), and `research/research.md`, the same, readable, under the four question headings in this order: `## Best practices`, `## Known solutions`, `## Platform guidelines`, `## The expert's view`."
- **gf-change-history** (slot `change-history-format`): declare `change-history-format` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The W3C Process requires a group to publicly document every new feature since the previous publication. (W3C; claim `w3c-process-document-new-features`)
  - from: The W3C Process requires public documentation of substantive changes since the previous Working Draft. (W3C; claim `w3c-process-document-substantive-changes`)
  - from: ISO/IEC Directives Part 2 has a revised document's Foreword state the significant changes from the previous edition. (ISO/IEC (sample rendering hosted by Metanorma); claim `iso-foreword-significant-changes`)
  - from: Keep a Changelog says there should be an entry for every single version. (keepachangelog.com; claim `kac-entry-per-version`)
  - the old value, which returns as the team's setting: "The file MUST end with a `## Change History` section containing a table with columns: Version, Date, Author, Summary."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, the MUST rules that cite an advisory claim (criteria 2 and 3, strength rule): four MUST rules cite a claim whose source only suggests or advises, so each rule is stronger than its weakest cited claim. Every instance:
    - **guideline-defines-scope** (MUST) cites `w3c-scope-at-beginning`, a W3C QA Framework *technique* ("Include the scope section in the beginning of the document"; trust basis "W3C Recommendation technique"). Research treats techniques as suggestions (`w3c-optional-features-own-section`, same kind, is read as "suggests"). The "at its beginning" half of the rule rests on this claim alone.
    - **scope-holds-no-requirements** (MUST NOT) cites `w3c-scope-no-requirements`, also a W3C technique (trust basis "W3C Recommendation technique"), beside the mandating `iso-scope-no-requirements`.
    - **examples-are-non-normative** (MUST NOT) cites `mos-examples-informative`, from the W3C Manual of Style, which by research's own record "holds no requirements for W3C publications, so it advises" (`mos-distinguish-informative` trust basis, same source).
    - **gf-structured-guidance** (MUST) cites `w3c-stick-to-style`, a technique the claim itself reads as advice ("The W3C advises ... it should stick to it"), and `w3c-differentiate-requirements`, a rationale sentence ("It is important ..."), beside the mandating `w3c-consistent-requirement-style`.
    Fix: either lower each of the four to SHOULD / SHOULD NOT (and move them, in `a-complete-review-must-establish.md`, from the MUST list to the SHOULD list), or keep MUST on the mandating claims only and carry the advisory claims in a separate SHOULD rule so they keep a rule (for guideline-defines-scope: MUST define its scope on `w3c-define-scope`, `iso-scope-mandatory`, and a SHOULD rule placing it at the beginning on `w3c-scope-at-beginning`). The other six MUST rules (`gf-summary-statement`, `conformance-statement`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`) cite only mandating claims and are right.
- R1.2: `rules.md`, unmerged overlaps (criterion 5, merge): rules requiring the same practice are left as separate rules. Every instance:
    - **gf-roled-parts** and **declare-values-left-to-implementer**: gf-roled-parts defines the `slots` part as one "that declares the values no source fixes, one item per slot written `` - `kebab-name`: … ``" and cites the same values-left-to-the-implementer claims (`w3c-optional-features-own-section`, `w3c-variability-identifier-per-item`, `iso-supplier-values-stated`, `c11-implementation-choices-listed`, `vale-params`), while declare-values-left-to-implementer requires the same declaration. Fix: gf-roled-parts keeps only the role list (with `slots` named in it) on its role claims, and the slot declaration and item form live in declare-values-left-to-implementer alone (or merge them, at SHOULD). This also takes gf-roled-parts back to one requirement (one-requirement-per-rule).
    - **gf-change-history**, **change-history-entry-per-version** and **change-history-explains-changes**: gf-change-history requires a guideline to "document the changes of each version", which is what the other two require (all three cite `kac-entry-per-version` or the W3C/ISO change claims). Fix: narrow gf-change-history to the layout ("laid out as the team sets in `change-history-format`") so the per-version entry and the account of changes are stated once each, or merge at SHOULD.
    - **gf-structured-guidance** and **key-rules-identifiable**: a consistent style "that sets them apart from the rest of its text" and each rule "easy to pick out where it stands" are the same practice (requirements distinguishable from the rest). Fix: merge into one rule at the lower strength, SHOULD, citing both rules' claims, and record `key-rules-identifiable` (or the merged-away name) in renames.json.
    - **mark-normative-and-informative** and **informative-part-says-so**: both require informative content to be marked as such; informative-part-says-so is the narrower carve-out (say so in the first sentence). Fix: merge at SHOULD with the narrower carve-out binding, and record the merged-away name in renames.json.
- R1.3: `rules.md` **single-h1**, `how-to-keep-the-rules.md` "Write the title, then the summary", `what-a-reviewer-looks-for.md` Layout bullet 2 (replace routing, criterion 5; rule-specific-and-unambiguous): the replacement for the contradicted `gf-title-heading` is ambiguous, and the informative and reviewer parts still carry the prior rule. single-h1 says the title is "given by the front-matter `title` or written as the file's first line" without saying whether a front-matter `title` plus an H1 is one top-level heading or two; its own claim `mdl-md025-front-matter-title` says the front-matter title *is* the top-level heading and a later H1 is reported. The how-to then says "Let the front-matter `title` and the H1 agree", and the review focus lists "a title heading that disagrees with the front-matter `title`", which is the prior gf-title-heading ("The first H1 heading MUST match the frontmatter `title` field exactly") restated as a check. Fix: write single-h1 so it has one reading of the front-matter-title-plus-H1 case, consistent with `mdl-md025-front-matter-title`, and make the how-to and the review-focus bullet follow it; drop the "disagrees with the front-matter `title`" check, which no current rule states.
- R1.4: `what-a-reviewer-looks-for.md` and `a-complete-review-must-establish.md`, checks no rule states (criterion 5, leave out; completeness): the reviewer parts check cookr mechanics that the routing left out (`conv-roled-artifact-complete` and the other cookr-mechanics rules returned to the team) and that no rule in `## Rules` requires. Every instance: review focus "a citation not at its end" (Rules bullet 6; gf-rule-cites-research requires only an explicit link to the claims); review bar "The build bar has exactly one line per named rule and no other line naming anything" (no rule requires a build bar at all); and the title-agreement check named in the finding above. Fix: drop these checks from the reviewer parts, or state each as a rule from research claims; the how-to may still describe cookr's conventions as informative text.

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: `how-to-keep-the-rules.md` "Give the title once, then the summary", against `rules.md` **single-h1** and `rationale.md` "One title, one hierarchy" (all three changed this round; cookbook-compliance, behavioral-requirements): the how-to's method does not keep the rule it describes in this cookbook. single-h1 now says, consistent with `mdl-md025-front-matter-title`, that a front-matter `title` counts as the top-level heading, so the title is the front-matter `title` or a first-line H1 "and never both", and the rationale adds that "a front-matter `title` and an H1 are two titles". The how-to tells the author to "Set the title in the meta `title` and write no H1 of your own in any part file", but `cookr compile` writes both into the doc form: this guideline's own compiled doc has `title: "Guideline Formatting"` in its front matter (line 3) and `# Guideline Formatting` (line 66), and /lint-artifact's FM-11 requires that H1 to match the title. So following the how-to still yields two top-level headings by single-h1's own count, and every compiled cookbook guideline, this one included, breaks single-h1, with nothing in the guideline saying so. Every instance: the how-to bullet above (its method), and the guideline's own compiled form (it does not keep its own SHOULD rule, and no part says why). Fix: make the how-to describe a way that actually keeps single-h1 in this cookbook, or state plainly, as informative text, that cookr's doc form writes both the meta `title` and an H1, so the compiled doc does not keep single-h1, and why (the rule is SHOULD, so a stated reason is how it is not kept); leave single-h1 as written, since it follows its claim. The conflict with cookr's compile output and the lint FM-11 check is the team's tooling to settle, not this rule's.

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `how-to-keep-the-rules.md`, "Give the title once, then the summary" (the two sentences added this round): they get wrong where this cookbook's H1 comes from. Both instances:
    (1) "The source folder then keeps `single-h1`". In this cookbook the H1 is in the source. Its intro part is the H1 plus the statement: cookr's `artifact.py` documents `intro.md` as "the body before its first `## ` heading (H1 + statement)". This guideline's own `intro.md` has `# Guideline Formatting` on line 2, next to the meta `title: "Guideline Formatting"` in `artifact.json`. 284 of the 296 guideline `intro.md` parts start with an H1. So the source folder holds two titles by single-h1's own count, just as the doc form does.
    (2) "the compiler writes that H1". `cookr compile` (`compose_document`) copies the intro part as written. It adds no H1: the H1 at line 66 of the compiled doc is the one in `intro.md`.
    So the method is still not what this cookbook does. An author who followed "write no H1 of your own in any part file" would get a compiled doc with no H1, and FM-11 checks that H1. Fix: state, as informative text, that in this cookbook the intro part carries an H1 that matches the meta `title` (the source format puts it there and FM-11 checks it). Say that neither the source folder nor the compiled doc keeps `single-h1`, this guideline included, and give that as the stated reason the SHOULD is not kept. Then either describe the method as one for a guideline outside this tooling, or drop the claim that following it keeps the rule here. Leave `single-h1` as written.

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "`gf-summary-statement`: a summary statement appears immediately after the H1." (moved to ['a-complete-review-must-establish', 'rationale']): ['a-complete-review-must-establish', 'rationale'] holds 78% of its content words; at least 80% needed
- L3.2: Lossless failure: "`summary-complete-in-itself`: the summary is a concise overview that stands without the body." (moved to ['summary-complete-in-itself', 'rationale']): ['summary-complete-in-itself', 'rationale'] holds 67% of its content words; at least 80% needed
- L3.3: Lossless failure: "`stable-rule-identifiers`: rule names are unchanged across revisions." (moved to ['a-complete-review-must-establish', 'stable-rule-identifiers']): ['a-complete-review-must-establish', 'stable-rule-identifiers'] holds 75% of its content words; at least 80% needed
- L3.4: Lossless failure: "`gf-roled-parts`: every part but the intro and the history has a role from the list, the four required roles are present, and no `routes` or `hosts/` is set." (moved to ['rationale', 'a-complete-review-must-establish', 'gf-roled-parts']): the matched clause drops its MUST; the number(s) 4 (in 'The earlier role lists had no role for this')
- L3.5: Lossless failure: "`conv-roled-parts`: each part is labelled with the form of documentation it holds." (moved to ['a-complete-review-must-establish', 'rationale']): ['a-complete-review-must-establish', 'rationale'] holds 78% of its content words; at least 80% needed
- L3.6: Lossless failure: "`conv-four-skills`: a roled artifact compiles to the builder, build-verifier, reviewer and review-verifier skills." (moved to ['gf-roled-parts', 'intro', 'a-complete-review-must-establish']): the matched clause drops the number(s) 4 (in '`conv-rationale-to-references`')
- L3.7: Lossless failure: "`conv-skill-names`: the compiled skills are named as documented, and no two artifacts' skills share a name." (moved to ['intro', 'a-complete-review-must-establish', 'examples']): the matched clause drops its negation (in 'A rules part with two named rules')
- L3.8: Lossless failure: "`conv-legacy-keeps-working`: unroled artifacts compile as before, and unresearched ones are listed in `cookbook/research-exempt.json`." (moved to ['intro', 'a-complete-review-must-establish', 'rationale']): ['intro', 'a-complete-review-must-establish', 'rationale'] holds 60% of its content words; at least 80% needed
- L3.9: Lossless failure: "`gf-change-history`: the file ends with a `## Change History` table with Version, Date, Author and Summary columns." (moved to ['slots', 'a-complete-review-must-establish', 'examples']): ['slots', 'a-complete-review-must-establish', 'examples'] holds 77% of its content words; at least 80% needed
- L3.10: Lossless failure: "Every MUST rule is kept, with no exception: `gf-frontmatter-complete`, `no-domain-field`, `gf-type-field`, `gf-title-heading`, `gf-summary-statement`, `gf-structured-guidance`, `gf-rfc-keywords`, `keywords-impose-no-method`, `gf-named-rules`, `gf-roled-parts`, `conv-roled-artifact-complete`, `conv-role-values`, `conv-no-roles-under-reviewing`, `conv-four-skills`, `conv-skill-names`, `conv-legacy-keeps-working`, `gf-research-folder`, `gf-rule-cites-research`, `gf-change-history`, `released-versions-immutable`" (moved to ['a-complete-review-must-establish', 'intro', 'keywords-impose-no-method']): the matched clause drops its MUST (in 'Every SHOULD rule was checked') | its negation (in '`domain` and `triggers` fields and the skills a roled guideline compiles to') | its negation (in 'parts and their roles') | the number(s) 4 (in '`conv-rationale-to-references`')
- L3.11: Lossless failure: "Every SHOULD rule is kept, or the review says why not: `single-h1`, `no-skipped-heading-levels`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `conformance-and-scope-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `key-rules-identifiable`, `normative-keywords-only-where-required`, `conv-named-rules`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `rule-in-standardized-form`, `rule-states-when-it-applies`, `rule-has-rationale`, `conv-rationale-to-references`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `conv-roled-parts`, `informative-part-says-so`, `mark-normative-and-informative`, `informative-text-not-normative-sounding`, `examples-are-non-normative`, `references-marked-normative-or-informative`, `conv-research-cited`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`, `gf-triggers-field`, `check-guidelines-automatically`" (moved to ['a-complete-review-must-establish', 'intro', 'gf-roled-parts']): the matched clause drops its negation (in '`scope-at-beginning`') | its MUST; the word(s) 'only' (in '`gf-rfc-keywords`')
- L3.12: Lossless failure: "Every MAY rule that is taken is kept as written: `gf-compliance-section`" (moved to ['a-complete-review-must-establish', 'rationale', 'a-build-must-establish']): ['a-complete-review-must-establish', 'rationale', 'a-build-must-establish'] holds 67% of its content words; at least 80% needed
- L3.13: Lossless failure: "The build bar has exactly one line per named rule and no other line naming anything." (moved to ['how-to-keep-the-rules', 'intro', 'a-complete-review-must-establish']): the matched clause drops its negation (in 'In this cookbook the build bar restates each named rule as one line')
- L3.14: Lossless failure: "A change history row:" (moved to what-a-reviewer-looks-for): a lead-in maps to the rules it introduced
- L3.15: Lossless failure: "**Start from the frontmatter.** Fill every required field, set `type: guideline`, give the artifact a new UUID as its `id`, and leave `domain` out." (moved to ['intro', 'how-to-keep-the-rules', 'rationale']): ['intro', 'how-to-keep-the-rules', 'rationale'] holds 71% of its content words; at least 80% needed
- L3.16: Lossless failure: "Leave `approved-by` and `approved-date` as `""` until approval stamps them." (moved to ['what-a-reviewer-looks-for', 'slots']): ['what-a-reviewer-looks-for', 'slots'] holds 29% of its content words; at least 80% needed
- L3.17: Lossless failure: "**Write the H1 and the summary next.** Copy the frontmatter `title` into the H1 word for word, then write the summary statement directly under it: the action a reader takes, first, in a paragraph that stands without the rest of the doc." (moved to ['how-to-keep-the-rules', 'rationale', 'summary-complete-in-itself']): ['how-to-keep-the-rules', 'rationale', 'summary-complete-in-itself'] holds 75% of its content words; at least 80% needed
- L3.18: Lossless failure: "**Say what conforming means, and what the guideline covers.** After the summary, one paragraph names the normative part and how its keywords are read; another states the scope as a plain description, leaving every requirement to the rules." (moved to ['how-to-keep-the-rules', 'intro']): the matched clause drops the word(s) 'after' (in 'A cookbook guideline opens with its title and a summary that stands alone')
- L3.19: Lossless failure: "`cookr roles set` gives each a role after `cookr convert`; the intro and the history carry none." (moved to how-to-keep-the-rules): the matched clause drops the word(s) 'after' (in '`cookr roles set` gives each part its role')
- L3.20: Lossless failure: "**Write one rule to a bullet.** Name it in kebab-case, state one requirement with one RFC 2119 keyword in uppercase, and end it with its citation." (moved to ['how-to-keep-the-rules', 'rationale', 'examples']): the matched clause drops the number(s) 2119 (in 'state one requirement as subject')
- L3.21: Lossless failure: "**Choose the keyword from the evidence.** A rule reads truest at the strength of the weakest claim it cites: a claim that says must supports a MUST, and a claim that says should, or that a second check found only partly supported, supports a SHOULD." (moved to ['rationale', 'intro', 'how-to-keep-the-rules']): the matched clause drops its MUST (in 'A second check found the JSON Schema claim only partly supported') | its SHOULD (in 'says they mean.')
- L3.22: Lossless failure: "Every id is a claim in `research/research.json` that some verdict names." (moved to ['intro', 'how-to-keep-the-rules', 'gf-frontmatter-complete']): ['intro', 'how-to-keep-the-rules', 'gf-frontmatter-complete'] holds 78% of its content words; at least 80% needed
- L3.23: Lossless failure: "**Indent what continues a rule.** A rule that needs a second paragraph, a table or a code block indents those lines under its bullet, so they stay part of it, and the citation still ends the last line." (moved to ['how-to-keep-the-rules', 'rationale', 'single-h1']): ['how-to-keep-the-rules', 'rationale', 'single-h1'] holds 38% of its content words; at least 80% needed
- L3.24: Lossless failure: "**Keep names once they ship.** A rule's name is how other docs and reviews link to it; a rename comes only with a new version, and rules are never numbered by position." (moved to ['how-to-keep-the-rules', 'a-complete-review-must-establish', 'references']): ['how-to-keep-the-rules', 'a-complete-review-must-establish', 'references'] holds 57% of its content words; at least 80% needed
- L3.25: Lossless failure: "**Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules and citations not at the end, and `cookr validate` checks the frontmatter, links, research and the index." (moved to ['how-to-keep-the-rules', 'a-complete-review-must-establish']): the matched clause drops its negation (in 'duplicate and uncited rules')
- L3.26: Lossless failure: "**Frontmatter is the document's metadata, and a schema can check it.** RFC 7322 lists the elements every RFC carries and marks the required ones, and xml2rfc v3 holds a document's metadata in a front element ahead of the abstract." (moved to ['rationale', 'a-complete-review-must-establish', 'gf-change-history']): ['rationale', 'a-complete-review-must-establish', 'gf-change-history'] holds 69% of its content words; at least 80% needed
- L3.27: Lossless failure: "JSON Schema's `required` names the fields an object must have, `additionalProperties: false` refuses one the format forbids, such as `domain`, and `enum` holds a field such as `type` to a fixed set; remark-lint-frontmatter-schema applies such a schema to Markdown frontmatter." (moved to ['rationale', 'intro', 'how-to-keep-the-rules']): ['rationale', 'intro', 'how-to-keep-the-rules'] holds 69% of its content words; at least 80% needed
- L3.28: Lossless failure: "**A reader is told what conforming means and what is covered.** The W3C QA Framework describes a conformance clause as a high-level description of what is required of implementations, asks a specification to define its scope, and keeps requirements out of the scope section." (moved to ['rationale', 'intro', 'declare-values-left-to-implementer']): ['rationale', 'intro', 'declare-values-left-to-implementer'] holds 76% of its content words; at least 80% needed
- L3.29: Lossless failure: "**Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart." (moved to ['rationale', 'key-rules-identifiable']): ['rationale', 'key-rules-identifiable'] holds 76% of its content words; at least 80% needed
- L3.30: Lossless failure: "Microsoft's style guide organises text into discrete components to support scanning, Google's gives every item of a list the same structure where it can, and Microsoft keeps a list to between two and, if possible, seven items." (moved to ['rationale', 'a-complete-review-must-establish', 'how-to-keep-the-rules']): ['rationale', 'a-complete-review-must-establish', 'how-to-keep-the-rules'] holds 78% of its content words; at least 80% needed
- L3.31: Lossless failure: "Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify." (moved to ['rationale', 'a-complete-review-must-establish']): ['rationale', 'a-complete-review-must-establish'] holds 75% of its content words; at least 80% needed
- L3.32: Lossless failure: "**Keywords are a tool, not decoration.** RFC 2119 asks that its imperatives be used with care and sparingly, only where required for interoperation or to limit harm, and never to impose a method that is not required." (moved to ['rationale', 'normative-keywords-only-where-required', 'how-to-keep-the-rules']): the matched clause drops its negation (in 'RFC 2119 limits its imperatives to where they are actually required and forbids using them to impose a method.')
- L3.33: Lossless failure: "The cookbook's own rule that requirements use the keywords, bold or uppercase, is kept for the owner: the W3C QA Framework requires a consistent, distinguishable style and gives the keywords as one technique for it." (moved to ['rationale', 'key-rules-identifiable', 'how-to-keep-the-rules']): ['rationale', 'key-rules-identifiable', 'how-to-keep-the-rules'] holds 77% of its content words; at least 80% needed
- L3.34: Lossless failure: "WCAG gives each success criterion a number and a short name, xml2rfc gives blocks anchors, and Vale can scope a check to list items." (moved to ['rationale', 'a-complete-review-must-establish', 'declare-values-left-to-implementer']): ['rationale', 'a-complete-review-must-establish', 'declare-values-left-to-implementer'] holds 71% of its content words; at least 80% needed
- L3.35: Lossless failure: "The W3C Manual of Style asks editors to be careful not to break links in revisions, and OWASP ASVS notes that its identifiers, which are positional, may change between versions, so a reference to one without its version becomes a problem as the standard grows and changes." (moved to ['a-complete-review-must-establish', 'rationale', 'declare-values-left-to-implementer']): ['a-complete-review-must-establish', 'rationale', 'declare-values-left-to-implementer'] holds 61% of its content words; at least 80% needed
- L3.36: Lossless failure: "**A rule is worded so compliance can be judged, and says what it asks and when.** NASA's checklist asks whether the system can be tested, demonstrated, inspected or analysed against each requirement; the IOM's standard for trustworthy guidelines asks that strong recommendations be worded so compliance can be evaluated, in a standardized form that states precisely the action and the circumstances in which it applies; the W3C QA Framework describes test assertions as measurable or testable statements; and WCAG provides testable success criteria for each guideline." (moved to ['rationale', 'a-complete-review-must-establish', 'rule-in-standardized-form']): ['rationale', 'a-complete-review-must-establish', 'rule-in-standardized-form'] holds 59% of its content words; at least 80% needed
- L3.37: Lossless failure: "**Each rule carries its reasons and its evidence, kept apart from it.** NASA's checklist asks that each requirement be accompanied by an intelligible rationale with its assumptions; the IOM asks for a summary of the relevant evidence and its gaps for each recommendation, and AGREE II appraises a guideline on the explicit link from its recommendations to their evidence." (moved to ['rationale', 'gf-rule-cites-research', 'key-rules-identifiable']): ['rationale', 'gf-rule-cites-research', 'key-rules-identifiable'] holds 79% of its content words; at least 80% needed
- L3.38: Lossless failure: "Diátaxis keeps explanation closely bounded rather than mixed with instruction, and Martin Fowler reads normative text as the standard itself, which is why the rationale lives in its own part and the rules hold only requirements." (moved to ['rationale', 'a-complete-review-must-establish', 'conv-rationale-to-references']): ['rationale', 'a-complete-review-must-establish', 'conv-rationale-to-references'] holds 68% of its content words; at least 80% needed
- L3.39: Lossless failure: "**Normative and informative are labelled.** The W3C QA Framework has a specification say how normative content is told from informative; the W3C Manual of Style asks that informative material be clearly distinguished, that each informative section say so at its start, and that no figure, example or note be made normative, as WCAG 2.2 treats its diagrams, examples and notes; editors are warned against informative text that sounds normative; and RFC 7322 has a reference list mark each reference normative or informative." (moved to ['rationale', 'a-complete-review-must-establish', 'mark-normative-and-informative']): ['rationale', 'a-complete-review-must-establish', 'mark-normative-and-informative'] holds 71% of its content words; at least 80% needed
- L3.40: Lossless failure: "**One topic, one place.** GOV.UK's documentation style tells writers not to duplicate what existing documentation says, a Diátaxis how-to guide links to material that would get in its way, and Diátaxis reference links to how-to guides and explanation rather than containing them." (moved to ['rationale', 'a-complete-review-must-establish', 'intro']): ['rationale', 'a-complete-review-must-establish', 'intro'] holds 64% of its content words; at least 80% needed
- L3.41: Lossless failure: "**Versions are fixed once released, and each is recorded.** Semantic Versioning forbids modifying a released version's contents." (moved to ['rationale', 'a-build-must-establish', 'references']): the matched clause drops the number(s) 1x (in 'SemVer forbids changing a released version.')
- L3.42: Lossless failure: "The W3C Process has a revised draft publicly document its substantive changes, and a report's status section explain or link to its significant changes." (moved to ['rationale', 'gf-roled-parts', 'a-complete-review-must-establish']): ['rationale', 'gf-roled-parts', 'a-complete-review-must-establish'] holds 69% of its content words; at least 80% needed
- L3.43: Lossless failure: "Keep a Changelog has an entry for every version, the latest first, with each release's date displayed, and calls commit-log diffs a bad changelog because they are full of noise." (moved to ['rationale', 'change-history-newest-first']): ['rationale', 'change-history-newest-first'] holds 67% of its content words; at least 80% needed
- L3.44: Lossless failure: "**Structure is checked like code.** Write the Docs' docs-as-code practice writes documentation with the same tools as code; Astro content collections enforce frontmatter with a schema, markdownlint's MD043 checks headings against a required list, and Vale's existence check looks for listed tokens." (moved to ['rationale', 'how-to-keep-the-rules', 'gf-frontmatter-complete']): ['rationale', 'how-to-keep-the-rules', 'gf-frontmatter-complete'] holds 69% of its content words; at least 80% needed
- L3.45: Lossless failure: "**Questions left to the owner.** Whether gf-research-folder, gf-rule-cites-research, gf-rfc-keywords and gf-roled-parts stay MUST, since the outside sources put their substance at should or good-practice strength; whether gf-title-heading is kept, given markdownlint's default; whether gf-compliance-section is kept, since no source speaks to it; whether examples-are-non-normative is written as MUST NOT; whether normative-keywords-only-where-required belongs here or to requirement-keywords; whether keep-rule-lists-short applies to a rules part; whether the change history is ordered newest-first or oldest-first; whether the conv-* rules that state tool behaviour stay as design statements without outside research; and whether a rule is held to the strength of the weakest claim it cites, which no claim in this research states." (moved to ['a-complete-review-must-establish', 'rationale', 'normative-keywords-only-where-required']): ['a-complete-review-must-establish', 'rationale', 'normative-keywords-only-where-required'] holds 69% of its content words; at least 80% needed
- L3.46: Lossless failure: "[Clinical Practice Guidelines We Can Trust, Chapter 5: Current Best Practices and Standards for Development of Trustworthy CPGs: Part II, Traversing the Process](https://www.nationalacademies.org/read/13058/chapter/7) (The National Academies Press)" (moved to ['references', 'how-to-keep-the-rules', 'gf-change-history']): ['references', 'how-to-keep-the-rules', 'gf-change-history'] holds 46% of its content words; at least 80% needed
- L3.47: Lossless failure: "[Clinical Practice Guidelines We Can Trust, Chapter 1: Introduction](https://www.nationalacademies.org/read/13058/chapter/3) (The National Academies Press)" (moved to ['references', 'summary-complete-in-itself', 'intro']): ['references', 'summary-complete-in-itself', 'intro'] holds 50% of its content words; at least 80% needed
- L3.48: Lossless failure: "[Documentation style guide](https://docs.publishing.service.gov.uk/manual/docs-style-guide.html) (GOV.UK Developer Documentation)" (moved to ['references', 'rationale']): ['references', 'rationale'] holds 56% of its content words; at least 80% needed
- L3.49: Lossless failure: "[markdownlint Custom Rules (doc/CustomRules.md)](https://github.com/DavidAnson/markdownlint/blob/main/doc/CustomRules.md) (GitHub (DavidAnson/markdownlint))" (moved to ['references', 'rationale']): ['references', 'rationale'] holds 74% of its content words; at least 80% needed
- L3.50: Lossless failure: "[remark-lint-frontmatter-schema](https://github.com/JulianCataldo/remark-lint-frontmatter-schema) (GitHub)" (moved to ['how-to-keep-the-rules', 'references', 'rationale']): ['how-to-keep-the-rules', 'references', 'rationale'] holds 69% of its content words; at least 80% needed
- L3.51: Lossless failure: "[Content collections](https://docs.astro.build/en/guides/content-collections/) (docs.astro.build)" (moved to ['references', 'what-a-reviewer-looks-for', 'intro']): ['references', 'what-a-reviewer-looks-for', 'intro'] holds 69% of its content words; at least 80% needed
- L3.52: Lossless failure: "[OWASP Application Security Verification Standard (README)](https://github.com/OWASP/ASVS/blob/master/README.md) (GitHub (OWASP/ASVS))" (moved to references): 'references' holds 28% of its content words; at least 80% needed
- L3.53: Lossless failure: "[RFC 7991: The "xml2rfc" Version 3 Vocabulary](https://www.rfc-editor.org/rfc/rfc7991) (RFC Editor (IAB stream))" (moved to ['references', 'a-complete-review-must-establish']): ['references', 'a-complete-review-must-establish'] holds 59% of its content words; at least 80% needed
- L3.54: Lossless failure: "[Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) (W3C)" (moved to ['references', 'rationale', 'mark-normative-and-informative']): ['references', 'rationale', 'mark-normative-and-informative'] holds 64% of its content words; at least 80% needed
- L3.55: Lossless failure: "[Standards Speak](https://www.martinfowler.com/bliki/StandardsSpeak.html) (martinfowler.com)" (moved to ['references', 'scope-at-beginning']): ['references', 'scope-at-beginning'] holds 45% of its content words; at least 80% needed
- L3.56: Lossless failure: "**gf-frontmatter-complete**: All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`: id, title, type, version, status, language, created, modified, author, copyright, license, summary, platforms, tags, depends-on, related and references. (claims: rfc7322-required-elements, rfc7991-front-matter-metadata, json-schema-required, remark-lint-frontmatter-schema)" (moved to ['intro', 'gf-frontmatter-complete', 'a-complete-review-must-establish']): ['intro', 'gf-frontmatter-complete', 'a-complete-review-must-establish'] holds 55% of its content words; at least 80% needed
- L3.57: Lossless failure: "**gf-type-field**: The `type` field MUST be `guideline`. (claims: json-schema-enum, diataxis-four-forms)" (moved to ['rationale', 'intro', 'gf-roled-parts']): ['rationale', 'intro', 'gf-roled-parts'] holds 79% of its content words; at least 80% needed
- L3.58: Lossless failure: "**Applies when:** always. (claim: gf-title-heading-prior)" (moved to ['a-complete-review-must-establish', 'single-h1']): ['a-complete-review-must-establish', 'single-h1'] holds 75% of its content words; at least 80% needed
- L3.59: Lossless failure: "**gf-summary-statement**: A summary statement MUST appear immediately after the H1 heading, ahead of the body. (claims: rfc7322-abstract-required, rfc7322-required-elements)" (moved to ['gf-summary-statement', 'a-complete-review-must-establish', 'gf-frontmatter-complete']): ['gf-summary-statement', 'a-complete-review-must-establish', 'gf-frontmatter-complete'] holds 65% of its content words; at least 80% needed
- L3.60: Lossless failure: "**summary-complete-in-itself**: The summary statement SHOULD be complete in itself, a concise overview a reader can take without the body. (claim: rfc7322-abstract-complete-in-itself)" (moved to ['summary-complete-in-itself', 'intro', 'how-to-keep-the-rules']): the matched clause drops the word(s) 'without' (in 'and open it with the action a reader takes.')
- L3.61: Lossless failure: "**conformance-and-scope-statement**: A guideline SHOULD include a statement describing what is required of those who follow it. (claim: w3c-qa-conformance-clause)" (moved to ['conformance-statement', 'rationale', 'intro']): the matched clause drops its SHOULD (in 'A guideline MUST include a conformance statement that says what following it requires')
- L3.62: Lossless failure: "**gf-structured-guidance**: The guideline MUST write its requirements in one consistent style that tells them apart from the rest of its text. (claim: w3c-qa-consistent-requirement-style)" (moved to ['key-rules-identifiable', 'rationale', 'a-complete-review-must-establish']): the matched clause drops its MUST (in 'A guideline SHOULD state its requirements in one style')
- L3.63: Lossless failure: "**normative-keywords-only-where-required**: A rule SHOULD use the RFC 2119 keywords with care and sparingly, only where they are required for interoperation or to limit harmful behaviour. (claim: rfc2119-use-sparingly)" (moved to ['normative-keywords-only-where-required', 'rationale', 'no-subjective-terms']): the matched clause drops its SHOULD; the number(s) 2119 (in 'A rule SHOULD NOT use a subjective')
- L3.64: Lossless failure: "**gf-named-rules**: Every bullet in a `rules` part MUST be a named rule: `- **kebab-name**: … MUST|SHOULD|MAY …`, its name unique in the guideline and its obligation an RFC 2119 keyword. (claims: w3c-qa-consistent-requirement-style, wcag-sc-number-and-short-name, rfc7991-anchor-attribute, vale-markup-aware-scopes)" (moved to ['a-complete-review-must-establish', 'intro', 'declare-values-left-to-implementer']): ['a-complete-review-must-establish', 'intro', 'declare-values-left-to-implementer'] holds 62% of its content words; at least 80% needed
- L3.65: Lossless failure: "**one-requirement-per-rule**: A rule SHOULD express only one thought. (claims: nasa-one-thought-per-requirement, nasa-requirements-and-rationale-mixed)" (moved to ['one-requirement-per-rule', 'a-complete-review-must-establish']): the matched clause drops the word(s) 'only' (in 'Each rule SHOULD state one requirement')
- L3.66: Lossless failure: "**no-positional-rule-identifiers**: A rule SHOULD NOT be identified by its position. (claims: asvs-versioned-identifiers, asvs-positional-ids-problematic)" (moved to ['a-complete-review-must-establish', 'no-positional-rule-identifiers']): ['a-complete-review-must-establish', 'no-positional-rule-identifiers'] holds 76% of its content words; at least 80% needed
- L3.67: Lossless failure: "What each role holds (`guidelines/implementing/data/indexing` is a worked example; its parts are `rules`, `look-for`, `a-complete-review-must-establish` and `a-build-must-establish`, among others):" (moved to ['how-to-keep-the-rules', 'intro']): ['how-to-keep-the-rules', 'intro'] holds 71% of its content words; at least 80% needed
- L3.68: Lossless failure: "| `build-bar` | what a complete build must establish: exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else | build-verifier |" (moved to ['how-to-keep-the-rules', 'intro', 'a-complete-review-must-establish']): ['how-to-keep-the-rules', 'intro', 'a-complete-review-must-establish'] holds 76% of its content words; at least 80% needed
- L3.69: Lossless failure: "| none (`history`) | the change history | none |" (moved to how-to-keep-the-rules): the matched clause drops its negation (in '`## References` and `## Change History`.')
- L3.70: Lossless failure: "**conv-roled-parts**: Each part of a guideline SHOULD be labelled with the form of documentation it holds. (claims: w3c-qa-distinguish-normative, diataxis-four-forms)" (moved to ['gf-roled-parts', 'a-complete-review-must-establish', 'mark-normative-and-informative']): ['gf-roled-parts', 'a-complete-review-must-establish', 'mark-normative-and-informative'] holds 79% of its content words; at least 80% needed
- L3.71: Lossless failure: "**mark-normative-and-informative**: A guideline SHOULD clearly distinguish its normative content from its informative content. (claims: w3c-qa-distinguish-normative, w3c-mos-distinguish-informative, fowler-normative-part-of-standard)" (moved to ['mark-normative-and-informative', 'a-complete-review-must-establish']): the matched clause drops its SHOULD (in 'so that its content is told apart from the normative content')
- L3.72: Lossless failure: "**examples-are-non-normative**: A guideline SHOULD NOT make any example, diagram or note normative. (claims: w3c-mos-examples-never-normative, wcag-examples-notes-informative)" (moved to ['informative-text-not-normative-sounding', 'a-complete-review-must-establish']): ['informative-text-not-normative-sounding', 'a-complete-review-must-establish'] holds 77% of its content words; at least 80% needed
- L3.73: Lossless failure: "`cookr validate` lists what is wrong. (claim: conv-roled-artifact-complete-prior)" (moved to ['a-complete-review-must-establish', 'intro', 'how-to-keep-the-rules']): ['a-complete-review-must-establish', 'intro', 'how-to-keep-the-rules'] holds 70% of its content words; at least 80% needed
- L3.74: Lossless failure: "An artifact with no role is compiled as it always was. (claim: conv-role-values-prior)" (moved to ['a-complete-review-must-establish', 'intro', 'gf-roled-parts']): the matched clause drops its negation (in '`domain` and `triggers` fields and the skills a roled guideline compiles to')
- L3.75: Lossless failure: "**conv-no-roles-under-reviewing**: Roles MUST be placed as follows: A guideline with roles may live under any use-case folder but `guidelines/reviewing/`, which is folded into each topic and never roled; a principle may carry roles too, an ingredient or a recipe never. (claim: conv-no-roles-under-reviewing-prior)" (moved to ['a-complete-review-must-establish', 'how-to-keep-the-rules', 'gf-summary-statement']): ['a-complete-review-must-establish', 'how-to-keep-the-rules', 'gf-summary-statement'] holds 62% of its content words; at least 80% needed
- L3.76: Lossless failure: "(claim: conv-four-skills-prior)" (moved to rules-are-verifiable): 'rules-are-verifiable' holds 40% of its content words; at least 80% needed
- L3.77: Lossless failure: "Two artifacts whose skills would share a name, after a long name is cut to the hosts' limit, are refused, each naming the other. (claim: conv-skill-names-prior)" (moved to ['intro', 'gf-named-rules', 'a-complete-review-must-establish']): ['intro', 'gf-named-rules', 'a-complete-review-must-establish'] holds 57% of its content words; at least 80% needed
- L3.78: Lossless failure: "**conv-legacy-keeps-working**: The cookbook MUST keep this true: An artifact written before this design keeps working as it is: an unroled artifact compiles as it always did, and one with no research is listed in `cookbook/research-exempt.json` until its research is written. (claim: conv-legacy-keeps-working-prior)" (moved to ['a-complete-review-must-establish', 'how-to-keep-the-rules', 'gf-research-folder']): ['a-complete-review-must-establish', 'how-to-keep-the-rules', 'gf-research-folder'] holds 57% of its content words; at least 80% needed
- L3.79: Lossless failure: "Each claim in `research.json`'s `claims` list is the per-claim record: `id` (kebab-case, unique), `question` (`best-practices`, `known-solutions`, `platform-guidelines` or `experts-view`), `claim`, `citations` (each with `title`, `author`, `publisher`, `date`, `url`, `accessed`), `source_type`, `quote`, `generated_by`, `query`, `trust` (`{"score": 0-100, "basis"}`) and `independence` (`multi-independent`, `single` or `uncorroborated`)." (moved to ['how-to-keep-the-rules', 'a-complete-review-must-establish', 'intro']): ['how-to-keep-the-rules', 'a-complete-review-must-establish', 'intro'] holds 40% of its content words; at least 80% needed
- L3.80: Lossless failure: "The `verdicts` list gives each rule checked a verdict, `supported`, `contradicted`, `unsupported` or `new`, and the claims it rests on, at least one; every claim a rule cites MUST be named by a verdict." (moved to ['rationale', 'intro']): ['rationale', 'intro'] holds 59% of its content words; at least 80% needed
- L3.81: Lossless failure: "A rule the research cannot support is recorded as a claim itself, its source the cookbook's own text at the topic's base commit, with an `unsupported` verdict (`contradicted` when the research finds against it) naming that claim; a rule kept for the owner cites it, and `cookr validate` passes it with an `owner-decides` warning naming the rule and the claim." (moved to ['a-complete-review-must-establish', 'intro', 'rationale']): ['a-complete-review-must-establish', 'intro', 'rationale'] holds 68% of its content words; at least 80% needed
- L3.82: Lossless failure: "**Applies when:** always, unless the guideline is listed in `cookbook/research-exempt.json` as a topic written before research-first whose research is still to come. (claim: gf-research-folder-prior)" (moved to ['a-complete-review-must-establish', 'gf-research-folder', 'intro']): ['a-complete-review-must-establish', 'gf-research-folder', 'intro'] holds 62% of its content words; at least 80% needed
- L3.83: Lossless failure: "In a roled guideline the named rules are its `rules` parts' bullets; in an unroled one, every named bullet that states MUST, SHOULD or MAY outside the intro and the history. (claim: gf-rule-cites-research-prior)" (moved to ['a-complete-review-must-establish', 'gf-roled-parts', 'how-to-keep-the-rules']): the matched clause drops its MUST (in '`scope-states-facts`') | its MAY (in 'Each part of a guideline but its intro and its change history SHOULD carry one role')
- L3.84: Lossless failure: "**conv-one-source-per-topic**: A guideline SHOULD NOT duplicate what existing documentation already says. (claim: govuk-dont-duplicate)" (moved to ['a-complete-review-must-establish', 'rationale']): ['a-complete-review-must-establish', 'rationale'] holds 59% of its content words; at least 80% needed
- L3.85: Lossless failure: "**link-instead-of-repeating**: A guideline SHOULD link to material held in another document rather than contain it. (claims: diataxis-how-to-link-out, diataxis-reference-link-out)" (moved to ['link-instead-of-repeating', 'rationale', 'a-complete-review-must-establish']): the matched clause drops its SHOULD (in 'concept another document defines by linking to it rather than restating it')
- L3.86: Lossless failure: "**gf-change-history**: The file MUST end with a `## Change History` section containing a table with columns: Version, Date, Author, Summary. (claim: w3c-process-document-substantive-changes)" (moved to ['rationale', 'slots', 'gf-roled-parts']): ['rationale', 'slots', 'gf-roled-parts'] holds 68% of its content words; at least 80% needed
- L3.87: Lossless failure: "**change-history-not-commit-log**: A change history entry SHOULD NOT be a commit-log diff. (claim: keepachangelog-commit-diffs-bad)" (moved to ['change-history-not-commit-log', 'a-complete-review-must-establish']): ['change-history-not-commit-log', 'a-complete-review-must-establish'] holds 78% of its content words; at least 80% needed
- L3.88: Lossless failure: "**released-versions-immutable**: Once a version of a guideline is released, its contents MUST NOT be modified. (claim: semver-released-immutable)" (moved to ['released-versions-immutable', 'conv-one-source-per-topic']): the matched clause drops the number(s) 1x (in 'The content of a released version MUST NOT be modified')
- L3.89: Lossless failure: "**Applies when:** the guideline is referenced by one or more compliance check definitions. (claim: gf-compliance-section-prior)" (moved to ['a-complete-review-must-establish', 'gf-roled-parts', 'rules-are-verifiable']): ['a-complete-review-must-establish', 'gf-roled-parts', 'rules-are-verifiable'] holds 79% of its content words; at least 80% needed
- L3.90: Lossless failure: "**Applies when:** always. (claim: gf-triggers-field-prior)" (moved to ['gf-frontmatter-complete', 'a-complete-review-must-establish', 'intro']): ['gf-frontmatter-complete', 'a-complete-review-must-establish', 'intro'] holds 75% of its content words; at least 80% needed
- L3.91: Lossless failure: "Frontmatter missing a required field, carrying `domain`, with a `type` other than `guideline`, or with a `triggers` name not in the trigger guide." (moved to ['intro', 'how-to-keep-the-rules', 'gf-named-rules']): the matched clause drops its MUST (in 'the compiler writes that H1 and the `/lint-artifact` frontmatter check FM-11 requires it to match the title') | its negation (in 'the trigger vocabulary to [adc.guideline.cookbook.authoring.activity-triggers](cookbook:1b7b83f9-3b8a-46f7-81b7-9a55291a23a2')
- L3.92: Lossless failure: "A summary that is not directly under the H1, that needs the body to make sense, or that buries the most important information." (moved to ['how-to-keep-the-rules', 'a-complete-review-must-establish', 'what-a-reviewer-looks-for']): ['how-to-keep-the-rules', 'a-complete-review-must-establish', 'what-a-reviewer-looks-for'] holds 62% of its content words; at least 80% needed
- L3.93: Lossless failure: "Requirements in no consistent style, guidance as unbroken prose, list items of mixed structure, overlong lists, or key rules that are hard to find." (moved to ['a-complete-review-must-establish', 'rationale', 'what-a-reviewer-looks-for']): the matched clause drops its negation (in 'The W3C requires one consistent style for conformance requirements')
- L3.94: Lossless failure: "A bullet in a `rules` part that has no kebab-case name, states no RFC 2119 keyword, or shares its name with another rule." (moved to ['a-complete-review-must-establish', 'how-to-keep-the-rules', 'gf-rfc-keywords']): the matched clause drops its negation (in 'Give it a kebab-case name') | its negation (in 'A rule SHOULD state its requirement level with an RFC 2119 keyword')
- L3.95: Lossless failure: "A rule that states more than one requirement, is vague or ambiguous, cannot be checked, does not state precisely the action it requires, or does not say when it applies." (moved to ['a-complete-review-must-establish', 'what-a-reviewer-looks-for', 'how-to-keep-the-rules']): ['a-complete-review-must-establish', 'what-a-reviewer-looks-for', 'how-to-keep-the-rules'] holds 78% of its content words; at least 80% needed
- L3.96: Lossless failure: "A rule with no citation, a citation before its end, an id that is no claim in `research/research.json`, or a claim no verdict names." (moved to ['what-a-reviewer-looks-for', 'examples']): the matched clause drops the word(s) 'before' (in 'A rule with no citation')
- L3.97: Lossless failure: "A part without a role, a role not in the list, a role on the intro or the history, a roled guideline missing a `rules`, `review-focus`, `review-bar` or `build-bar` part, `routes` or `hosts/` set, or a roled guideline under `guidelines/reviewing/`." (moved to ['gf-roled-parts', 'how-to-keep-the-rules', 'a-complete-review-must-establish']): the matched clause drops the word(s) 'without' (in '`gf-roled-parts`') | its negation (in '`gf-roled-parts`')
- L3.98: Lossless failure: "A build bar with a missing line for a rule, two lines for one rule, or a line naming something that is not a rule." (moved to ['how-to-keep-the-rules', 'rationale']): the matched clause drops the number(s) 2 (in 'In this cookbook the build bar restates each named rule as one line') | its negation (in 'In this cookbook the build bar restates each named rule as one line')
- L3.99: Lossless failure: "A rule renamed or numbered by position, or a released version's content changed, without a new version." (moved to ['rationale', 'what-a-reviewer-looks-for', 'released-versions-immutable']): ['rationale', 'what-a-reviewer-looks-for', 'released-versions-immutable'] holds 75% of its content words; at least 80% needed
- L3.100: Lossless failure: "A change history that is not the last section, is missing a column, lacks a dated row for a version, has a row that does not explain its changes, is oldest-first, or is a commit-log dump." (moved to ['a-complete-review-must-establish', 'what-a-reviewer-looks-for', 'gf-roled-parts']): ['a-complete-review-must-establish', 'what-a-reviewer-looks-for', 'gf-roled-parts'] holds 65% of its content words; at least 80% needed
- L3.101: Lossless failure: "A `## Compliance` section that does not list evaluated checks and their status." (moved to ['rationale', 'declare-values-left-to-implementer', 'rules-are-verifiable']): ['rationale', 'declare-values-left-to-implementer', 'rules-are-verifiable'] holds 71% of its content words; at least 80% needed
- L3.102: Lossless failure: "Structure checked only by eye, where a schema, linter or `cookr` check could check it." (moved to ['rationale', 'what-a-reviewer-looks-for', 'intro']): ['rationale', 'what-a-reviewer-looks-for', 'intro'] holds 64% of its content words; at least 80% needed
