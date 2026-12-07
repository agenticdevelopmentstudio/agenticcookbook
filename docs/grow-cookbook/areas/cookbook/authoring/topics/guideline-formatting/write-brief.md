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
