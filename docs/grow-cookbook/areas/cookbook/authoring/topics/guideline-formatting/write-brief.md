# Write brief: guideline-formatting

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting (existing)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: how-to-keep-the-rules.md, the "Write the H1 and the summary next" bullet (ruling on single-h1): the bullet says to copy the frontmatter title into the H1 word for word and cites FM-11, which carries on the practice of the contradicted gf-title-heading (lossless.json follows #3 records single-h1 as its replacement). The bullet also says, in an informative part, that this cookbook does not keep single-h1. That exempts the whole cookbook from a rule, which is a normative decision the author may not make, and it contradicts what-a-reviewer-looks-for.md, which checks for "more than one top-level heading … a front-matter title counted as one". Fix: remove the exemption and the copy-the-title-into-the-H1 instruction, and describe keeping single-h1 by giving the title once. The conflict between cookr's source format and FM-11 is a tool behaviour that no outside source speaks to, so hand it to the orchestrator for the team instead of settling it in the how-to. The author does not edit the owner list or the routing.
- R1.2: lossless.json, mixed follows entries (ruling: a follows entry holds only when every piece of the old sentence restates a routed rule; any unrouted or carried piece is split out, as a moved entry where the new text carries it, or as a dropped entry with a reason where its source is not in the research). These entries break that:
    - #23: "give the artifact a new UUID as its id" is not the content of any routed rule, so it is lost. Fix: carry it in the new text and record it as moved, or record it as dropped with its reason.
    - #24: leaving approved-by and approved-date as "" is not in gf-frontmatter-complete's old field list, so it does not follow that rule. Fix: split it out as moved or dropped with a reason.
    - #31: the xml2rfc half has no source in the research. Fix: record it as dropped. The RFC 7322 half is carried by the rationale bullet "Meta fields are a team's setting", so record it as moved there.
    - #32: the JSON Schema required/additionalProperties half is carried by the rationale. Fix: record it as moved. The `enum` and remark-lint halves have no source. Fix: record them as dropped.
    - #34: the headings rationale is carried by the "One title, one hierarchy" rationale bullet and the mdl-custom-rules line. Fix: record it as moved, not as follows.
    - #36: the NASA and AGREE halves are carried. Fix: record them as moved. "each uniquely referenceable" has no source (nasa-uniquely-referenced is not in the research). Fix: record it as dropped.
    - #19, #29, #30, #59, #60 and #63 also mix content, but each mixes only routed rules or gives a reason for every piece. They stand as written.
- R1.3: rules.md, conv-one-source-per-topic and link-instead-of-repeating: both rules say the guideline SHOULD NOT repeat what existing documentation already says, and both cite w3c-reuse-not-rewrite. link-instead-of-repeating also bundles several requirements in one rule. Fix: either trim the duplicate clause from link-instead-of-repeating so each rule states one practice, or merge the two rules (both are SHOULD, so the merge stays SHOULD) and record the rename.
- R1.4: rationale.md, "Writing each rule": three bullets repeat others. "Each rule carries its reasons and its evidence, kept apart from it" overlaps "Each rule has its reasons". "A rule is worded so compliance can be judged…" repeats "One clear, verifiable thought" and "Test assertions find gaps". "One home per topic" repeats RFC 7322 reference marking, which the "Normative and informative" bullet already covers. Fix: merge each pair into one bullet and drop the RFC 7322 sentence from "One home per topic".

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- R1.2 (#36, the "each uniquely referenceable" half only): the practice is supported, so it is carried, not dropped. iso-list-item-unique-identifier ("each list item in a numbered list shall have a unique identifier" where list items are cross-referenced) and w3c-variability-identifier-per-item support a rule being uniquely referenceable, and gf-named-rules carries it ("a unique, readable name by which other text refers to it") with the Rules are named and keep their names rationale bullet. Only the attribution to NASA lacks a source (no nasa-uniquely-referenced claim), and the new text does not repeat that attribution. The author's method forbids dropping a sentence that states a practice the research supports, so lossless.json records the whole sentence as moved to rationale, gf-named-rules and one-requirement-per-rule; its NASA and AGREE II halves are carried as the finding says.

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`gf-research-folder`: `research/research.json` and `research/research.md` are present in the documented shape, and every cited claim is named by a verdict.": judged fail by independent judge (opus): 'Every cited claim is named by a verdict' is beyond the gf-research-folder prior, which names only the research files and their shape; no part carries the verdict requirement.
- L2.2: Lossless failure: "Every MUST rule is kept, with no exception: `gf-frontmatter-complete`, `no-domain-field`, `gf-type-field`, `gf-title-heading`, `gf-summary-statement`, `gf-structured-guidance`, `gf-rfc-keywords`, `keywords-impose-no-method`, `gf-named-rules`, `gf-roled-parts`, `conv-roled-artifact-complete`, `conv-role-values`, `conv-no-roles-under-reviewing`, `conv-four-skills`, `conv-skill-names`, `conv-legacy-keeps-working`, `gf-research-folder`, `gf-rule-cites-research`, `gf-change-history`, `released-versions-immutable`": judged fail by independent judge (opus): Names gf-summary-statement, gf-structured-guidance, keywords-impose-no-method and released-versions-immutable as MUST rules, none of them followed; the review bar's MUST line carries three, while gf-structured-guidance is carried only at SHOULD (gf-structured-guidance rule and the review bar's SHOULD line).
- L2.3: Lossless failure: "Every SHOULD rule is kept, or the review says why not: `single-h1`, `no-skipped-heading-levels`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `conformance-and-scope-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `key-rules-identifiable`, `normative-keywords-only-where-required`, `conv-named-rules`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `rule-in-standardized-form`, `rule-states-when-it-applies`, `rule-has-rationale`, `conv-rationale-to-references`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `conv-roled-parts`, `informative-part-says-so`, `mark-normative-and-informative`, `informative-text-not-normative-sounding`, `examples-are-non-normative`, `references-marked-normative-or-informative`, `conv-research-cited`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`, `gf-triggers-field`, `check-guidelines-automatically`" (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): The base SHOULD list includes gf-triggers-field, which the current review bar's SHOULD line drops; no rule or part carries a triggers requirement (the intro only says cookr checks the `triggers` field per guide/introduction/conventions.md, at no requirement level).
- L2.4: Lossless failure: "The build bar has exactly one line per named rule and no other line naming anything.": judged fail by independent judge (opus): 'Exactly one line per named rule and no other line naming anything' is beyond the gf-roled-parts prior, which holds only the role list; how-to-keep-the-rules carries 'one line per rule' informatively and no part carries 'no other line'.
- L2.5: Lossless failure: "Set `triggers` to names from `guide/introduction/trigger-guide.md`, or `[]` when none fits.": judged fail by independent judge (opus): 'Or [] when none fits' changes the prior's condition (an empty list only when not yet classified); no rule or part carries it.
- L2.6: Lossless failure: "Every id is a claim in `research/research.json` that some verdict names.": judged fail by independent judge (opus): 'That some verdict names' is beyond the gf-rule-cites-research and gf-research-folder priors; no part carries a verdict requirement.
- L2.7: Lossless failure: "**Write the build bar from the rules.** It has exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else.": judged fail by independent judge (opus): 'Exactly one line per named rule and no line naming anything else' is beyond the gf-roled-parts prior; how-to-keep-the-rules carries 'one line per rule' and no part carries 'no line naming anything else'.
- L2.8: Lossless failure: "**Record each version.** `cookr bump <folder> --summary "..."` writes the version, the `modified` date and a row of the change history table, with the date and a summary a reader can follow.": judged fail by independent judge (opus): cookr bump writing the version and the modified date, and 'a summary a reader can follow', are beyond the gf-change-history prior; how-to-keep-the-rules 'Record each version' and change-history-explains-changes carry them.
- L2.9: Lossless failure: "A cookbook guideline carries complete frontmatter with `type: guideline`, opens with a summary statement under an H1 that matches its title, states each requirement as a named rule with an RFC 2119 keyword that ends by citing the research claims it stands on, and ends with a change history.": judged fail by independent judge (opus): The summary statement under the H1 is gf-summary-statement, which this entry does not follow; the intro and gf-summary-statement carry it.
- L2.10: Lossless failure: "A roled guideline gives every part but the intro and the history a role, and a guideline not listed in `cookbook/research-exempt.json` keeps the research it was written from in its folder.": judged fail by independent judge (opus): The cookbook/research-exempt.json exception is beyond the gf-roled-parts and gf-research-folder priors (their first paragraphs only); no rule or part carries it.
- L2.11: Lossless failure: "**The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, complete in itself, and Microsoft's style guide leads with what is most important, since the first screen is what is most likely to be read." (moved to ['rationale', 'summary-leads-with-most-important']): judged fail by independent judge (opus): The reason 'since the first screen is what is most likely to be read' is lost: the rationale and summary-leads-with-most-important keep only that Microsoft leads with what matters most, and no part carries it.
- L2.12: Lossless failure: "**A rule is worded so compliance can be judged, and says what it asks and when.** NASA's checklist asks whether the system can be tested, demonstrated, inspected or analysed against each requirement; the IOM's standard for trustworthy guidelines asks that strong recommendations be worded so compliance can be evaluated, in a standardized form that states precisely the action and the circumstances in which it applies; the W3C QA Framework describes test assertions as measurable or testable statements; and WCAG provides testable success criteria for each guideline." (moved to ['rationale', 'test-assertion-per-rule', 'rules-are-verifiable']): judged fail by independent judge (opus): The WCAG clause (WCAG provides testable success criteria for each guideline) is not carried by rationale, test-assertion-per-rule, rules-are-verifiable or any other part; the NASA, IOM and W3C test-assertion halves are carried by the Writing each rule rationale.
- L2.13: Lossless failure: "**gf-structured-guidance**: The guideline MUST write its requirements in one consistent style that tells them apart from the rest of its text. (claim: w3c-qa-consistent-requirement-style)": judged fail by independent judge (opus): The evidence does not refute MUST: w3c-consistent-requirement-style says the W3C QA Framework requires a consistent requirement style, and the reason rests on a merge decision, not a claim against it; gf-structured-guidance and the review bar carry the practice only at SHOULD.
- L2.14: Lossless failure: "| none (`intro`) | the summary statement | every skill |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list. Its 'the summary statement' is carried by the intro and gf-summary-statement.
- L2.15: Lossless failure: "| `rules` | the named rules | builder, reviewer |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.16: Lossless failure: "| `how-to`, `examples` | how to keep the rules | builder |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.17: Lossless failure: "| `review-focus` | what a reviewer looks for | reviewer |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.18: Lossless failure: "| `review-bar` | what a complete review must establish | review-verifier |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.19: Lossless failure: "| `build-bar` | what a complete build must establish: exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else | build-verifier |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list. Its 'exactly one line per named rule and no line naming anything else' is beyond every prior; how-to-keep-the-rules carries only 'one line per rule'.
- L2.20: Lossless failure: "| `rationale`, `references` | why, and the sources | each skill's references |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list. 'Each skill's references' adds content no prior carries.
- L2.21: Lossless failure: "| none (`history`) | the change history | none |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.22: Lossless failure: "Each claim in `research.json`'s `claims` list is the per-claim record: `id` (kebab-case, unique), `question` (`best-practices`, `known-solutions`, `platform-guidelines` or `experts-view`), `claim`, `citations` (each with `title`, `author`, `publisher`, `date`, `url`, `accessed`), `source_type`, `quote`, `generated_by`, `query`, `trust` (`{"score": 0-100, "basis"}`) and `independence` (`multi-independent`, `single` or `uncorroborated`).": judged fail by independent judge (opus): The per-claim record's field names and values are beyond the gf-research-folder prior (its first paragraph only); neither the research-record-layout slot nor research-results-document lists them, so no part carries them.
- L2.23: Lossless failure: "The `verdicts` list gives each rule checked a verdict, `supported`, `contradicted`, `unsupported` or `new`, and the claims it rests on, at least one; every claim a rule cites MUST be named by a verdict.": judged fail by independent judge (opus): The verdicts list, its values and 'every claim a rule cites MUST be named by a verdict' are beyond the gf-research-folder prior; no rule or part carries them.
- L2.24: Lossless failure: "A rule the research cannot support is recorded as a claim itself, its source the cookbook's own text at the topic's base commit, with an `unsupported` verdict (`contradicted` when the research finds against it) naming that claim; a rule kept for the owner cites it, and `cookr validate` passes it with an `owner-decides` warning naming the rule and the claim.": judged fail by independent judge (opus): Recording an unsupported rule as its own claim with an unsupported or contradicted verdict, kept for the owner, is beyond the gf-research-folder prior; no rule or part carries it.
- L2.25: Lossless failure: "**Applies when:** always, unless the guideline is listed in `cookbook/research-exempt.json` as a topic written before research-first whose research is still to come. (claim: gf-research-folder-prior)": judged fail by independent judge (opus): The research-exempt.json exception is beyond the gf-research-folder prior (its first paragraph only); no rule or part carries it.
- L2.26: Lossless failure: "**Applies when:** the guideline has a `research/` folder.": judged fail by independent judge (opus): The Applies-when condition (the guideline has a research/ folder) is beyond the gf-rule-cites-research prior's first paragraph; no part carries it.
- L2.27: Lossless failure: "In a roled guideline the named rules are its `rules` parts' bullets; in an unroled one, every named bullet that states MUST, SHOULD or MAY outside the intro and the history. (claim: gf-rule-cites-research-prior)": judged fail by independent judge (opus): The roled/unroled scope of which bullets are named rules is beyond the gf-rule-cites-research prior's first paragraph; no part carries it.
- L2.28: Lossless failure: "A rule with no citation, a citation before its end, an id that is no claim in `research/research.json`, or a claim no verdict names.": judged fail by independent judge (opus): 'A claim no verdict names' is beyond the gf-rule-cites-research and gf-research-folder priors; no part carries a verdict requirement.
- L2.29: Lossless failure: "A build bar with a missing line for a rule, two lines for one rule, or a line naming something that is not a rule.": judged fail by independent judge (opus): 'A line naming something that is not a rule' and 'two lines for one rule' (one line per rule, no other line) are beyond the gf-roled-parts prior; how-to-keep-the-rules carries only 'one line per rule'.

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R3.1: rules.md, `consistent-requirement-style` (new this round) and `gf-structured-guidance` (changed this round): two rules require the same practice. One says "A guideline MUST write its requirements in one consistent style". The other says "A guideline SHOULD make its key rules easy to identify by keeping the style of its requirements the same throughout". A consistent style and a style kept the same throughout are one practice. The W3C quotes behind both come from the same Requirement 07: w3c-consistent-requirement-style says "Use a consistent style for conformance requirements…", and w3c-stick-to-style, the technique under it, says "Whatever descriptive style is chosen, stick to it." Leaving the practice in two rules at two strengths breaks criterion 5 (an unmerged overlap). The same split repeats in three other places: the build bar's two `Requirement style` lines (`consistent-requirement-style`: "one consistent style"; `gf-structured-guidance`: "the requirement style stays the same throughout"), the rationale's "Rules are told apart from everything else" bullet ("keeping the style throughout is advice … the rule that asks for both stands at SHOULD"), and the reviewer's "Requirements in no consistent style" item. **Fix:** keep the style practice only in `consistent-requirement-style` at MUST, which already requires one consistent style (a consistent style is by definition the same throughout). Reduce `gf-structured-guidance` to the practice it holds by its alias `key-rules-identifiable`: "A guideline SHOULD make its key rules easy to identify (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)". Change its build-bar line to "each key rule is easy to pick out". In the rationale bullet, drop the "keeping the style throughout is advice" half, and name w3c-stick-to-style and w3c-differentiate-requirements there as the reasons for the MUST style rule. A rule cannot cite them, because w3c-stick-to-style is advice and would lower the MUST.
- R3.2: what-a-reviewer-looks-for.md, two checks added this round restate no rule. The intro says "The reviewer and build parts restate the rules as checks", so each of these is a check with no normative source:
    - "A build bar that misses the line for a rule, has two lines for one rule, or has a line naming something that is not a rule." No rule in `## Rules` asks for one build-bar line per rule. `test-assertion-per-rule` asks only that each rule have a test assertion, so it covers "misses the line for a rule" at most. "Two lines for one rule" and "a line naming something that is not a rule" are cookr mechanics that only the how-to's "Write the build bar from the rules" describes.
    - In the citation item, "a citation before its end". `gf-rule-cites-research` asks only for an explicit link to the claims, not where it sits. Its position is the how-to's "Cite at the end" convention, which `cookr roles check` enforces.
    **Fix:** remove the build-bar item, and the words "a citation before its end", from the reviewer. Record lossless entries L2.28 and L2.29 as moved to `how-to-keep-the-rules`, whose "Cite at the end", "Write the build bar from the rules" and "Let the tools check it" bullets already carry both points. The other option is to keep the checks and phrase them as the cookbook's tool checks reported under `check-guidelines-automatically`.

Disputes so far (disputes.md):

- L2.13 (gf-structured-guidance's MUST): the drop was untrue. w3c-consistent-requirement-style (W3C QA Framework, Requirement 07, trust 87) is a requirement, not advice, so the MUST is supported and restored. It cannot stay on gf-structured-guidance: artifact.json aliases key-rules-identifiable to it, a SHOULD, and a merged rule takes its weakest strength, while artifact.json is not mine to edit. So the MUST is the new rule `consistent-requirement-style` (claim: w3c-consistent-requirement-style), and gf-structured-guidance keeps only the SHOULD half: style kept throughout, key rules easy to find (w3c-stick-to-style, w3c-differentiate-requirements, agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot). It is a new rule, not a rename, so renames.json is unchanged.
- L2.2 (the base review bar's MUST list): the list named gf-structured-guidance as a MUST. With the MUST restored as consistent-requirement-style, the entry is moved to the review bar and consistent-requirement-style, which carry that MUST, rather than followed.

## Lossless entries failed before round 4

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "The build bar has exactly one line per named rule and no other line naming anything." (moved to ['how-to-keep-the-rules']): judged fail by independent judge (opus): The base review-bar check (a complete review must establish that the build bar has exactly one line per named rule and no other line) is lost as a review requirement: only the informative how-to-keep-the-rules 'Write the build bar from the rules' bullet carries it, and no rule, review-bar or build-bar item does.
- "| `build-bar` | what a complete build must establish: exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else | build-verifier |" (moved to ['how-to-keep-the-rules']): judged fail by independent judge (opus): The row's 'exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else', a requirement inside the base's MUST gf-roled-parts rule, is beyond every followed prior and is carried only informatively by how-to-keep-the-rules ('Write the build bar from the rules'); no rule, review-bar or build-bar item carries it. The role and build-verifier columns are carried by the priors.

## Round 4 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- #101 ("The build bar has exactly one line per named rule and no other line naming anything."): no claim the topic's rules can cite covers the one-to-one count or the ban on other lines, so it is not added to a rule uncovered. The only sources for it are gf-roled-parts-prior (trust 0, contradicted) and conv-four-skills-prior (trust 0, unsupported). What the research does support is that each rule has a test assertion stating how keeping it is checked: w3c-write-test-assertions (W3C QA Framework Good Practice 12, a should) and w3c-test-assertions-find-gaps. test-assertion-per-rule already carries that at SHOULD. So the entry is now `moved` with `revised` to test-assertion-per-rule and how-to-keep-the-rules, and the exact build-bar layout stays this cookbook's informative practice in "Write the build bar from the rules".
- #111 (the `build-bar` role-table row): its clause "exactly one line per named rule, `- rule-name: …`, and no line naming anything else" has the same footing. The count, the line format and the ban on other lines rest only on gf-roled-parts-prior and conv-four-skills-prior, both trust 0. w3c-write-test-assertions and w3c-test-assertions-find-gaps support only a test assertion per rule, which test-assertion-per-rule carries at SHOULD. gf-roled-parts carries the `build-bar` role (diataxis-four-forms, w3c-label-in-heading), and the followed priors carry the build-verifier column. The entry is now `moved` with `revised` to gf-roled-parts, test-assertion-per-rule and how-to-keep-the-rules, keeping its `follows`.
