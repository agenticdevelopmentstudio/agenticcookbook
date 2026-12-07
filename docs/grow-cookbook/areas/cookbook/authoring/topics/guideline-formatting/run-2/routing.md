# Routing: guideline-formatting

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
