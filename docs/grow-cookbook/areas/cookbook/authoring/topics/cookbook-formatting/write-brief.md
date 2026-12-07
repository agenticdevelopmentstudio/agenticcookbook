# Write brief: cookbook-formatting

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting (existing)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/renames.json,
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
- cf-valid-json: supported (claims: rfc8259-parser-accepts-grammar, jsonschema-defined-over-json)
- manifest-is-utf8-without-bom: supported (claims: rfc8259-utf8-required, rfc8259-no-bom)
- no-duplicate-member-names: supported (claims: rfc8259-names-should-be-unique, rfc8259-duplicate-names-unpredictable)
- cf-schema-valid: contradicted (claims: cf-schema-valid-prior, python-jsonschema-iter-errors, ajv-strict-mode-purpose, schemastore-positive-negative-tests)
- cf-required-identity-fields: slot (claims: cf-required-identity-fields-prior, npm-name-version-required, jsonschema-required-keyword)
- cf-format-is-integer: contradicted (claims: cf-format-is-integer-prior, npm-lockfileversion-integer)
- cf-uuid-format: contradicted (claims: cf-uuid-format-prior, rfc9562-obsoletes-4122, rfc9562-hyphenated-hex-groups)
- uuid-compared-not-parsed: supported (claims: rfc9562-treat-uuids-opaquely, rfc9562-avoid-parsing-uuids, rfc9562-case-insensitive-hex)
- cf-rdid-format: slot (claims: cf-rdid-format-prior, npm-name-no-uppercase, npm-name-url-safe)
- cf-type-field: slot (claims: cf-type-field-prior, jsonschema-const-keyword)
- cf-required-project-fields: slot (claims: cf-required-project-fields-prior, npm-name-version-required, jsonschema-required-keyword)
- cf-dependencies-in-cookr-config: unsupported (claims: cf-dependencies-in-cookr-config-prior)
- cf-semver-fields: contradicted (claims: cf-semver-fields-prior, semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed)
- version-is-semver: supported (claims: semver-xyz-no-leading-zeroes, npm-version-node-semver, cargo-version-three-numeric-parts, swiftpm-version-semver, semver-suggested-regex)
- released-version-is-immutable: supported (claims: semver-released-immutable, cargo-publish-permanent, npm-version-never-reused, npm-name-version-unique-identifier, npm-changes-with-version)
- cf-structure-present: unsupported (claims: cf-structure-present-prior)
- cf-structure-kind: slot (claims: cf-structure-kind-prior, jsonschema-enum-keyword)
- cf-library-tree-is-arrangement: unsupported (claims: cf-library-tree-is-arrangement-prior)
- cf-library-tree-mirrors-code: unsupported (claims: cf-library-tree-mirrors-code-prior)
- cf-library-elements-consistent: unsupported (claims: cf-library-elements-consistent-prior)
- cf-spec-paths-valid: contradicted (claims: cf-spec-paths-valid-prior, npm-main-relative-to-package-root, rfc3986-relative-reference)
- relative-paths-stay-inside-the-cookbook: supported (claims: rfc3986-remove-dot-segments, owasp-path-traversal, cwe22-canonicalize-path, cwe22-path-checked-against-directory)
- cf-source-domains: unsupported (claims: cf-source-domains-prior)
- cf-no-circular-deps: supported (claims: graphlib-topological-order-requires-dag, bazel-dependency-graph-dag, cargo-resolver-no-cycles, cargo-keep-strictly-acyclic, graphlib-cycleerror-raised)
- cf-code-roots: unsupported (claims: cf-code-roots-prior)
- cf-code-root-fields: unsupported (claims: cf-code-root-fields-prior)
- cf-code-root-coverage: unsupported (claims: cf-code-root-coverage-prior)
- semantic-checks-in-code: supported (claims: jsonschema-no-core-keyword-loads-input, ajv-data-option, ajv-nonstandard-not-portable)
- report-every-error: supported (claims: python-jsonschema-iter-errors, ajv-all-errors-option, graphlib-cycle-first-last-same)
- schema-dialect-2020-12: slot (claims: schema-dialect-2020-12-prior, jsonschema-schema-keyword-in-root, understanding-recommends-schema-keyword, schemastore-recommends-draft-07, vscode-limited-2020-12, ietf-jsonschema-draft-active, ietf-draft-not-reference-material)
- schema-has-stable-absolute-id: supported (claims: jsonschema-root-id-absolute, semver-released-immutable)
- schema-required-identity: slot (claims: schema-required-identity-prior, jsonschema-required-keyword, understanding-properties-not-required-by-default)
- schema-format-const-2: slot (claims: schema-format-const-2-prior, jsonschema-const-keyword, npm-lockfileversion-integer)
- schema-id-uuid-pattern: supported (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored, understanding-anchor-patterns, python-jsonschema-format-informational)
- schema-source-id-pattern: supported (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored, understanding-anchor-patterns)
- schema-rdid-pattern: slot (claims: schema-rdid-pattern-prior, understanding-anchor-patterns, npm-name-no-uppercase)
- schema-version-pattern: contradicted (claims: schema-version-pattern-prior, semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed)
- schema-license-spdx: supported (claims: spdx-standard-short-identifier, npm-license-spdx, cargo-license-spdx-expression)
- schema-date-format: supported (claims: rfc3339-full-date-abnf, rfc3339-profile-iso8601, jsonschema-format-date-full-date, jsonschema-format-assertion-off-by-default)
- enable-format-assertion: supported (claims: jsonschema-format-assertion-off-by-default, python-jsonschema-format-informational, python-jsonschema-missing-dependency-passes, ajv-no-formats-by-default, ajv-formats-uuid)
- schema-closed-objects: supported (claims: schemastore-no-blind-additionalproperties-false, cargo-warns-unused-keys, understanding-additionalproperties-false)
- closed-objects-keep-an-extension-point: supported (claims: cargo-metadata-table-ignored, schemastore-new-properties-should-not-error, understanding-unevaluatedproperties-subschemas, understanding-additionalproperties-same-subschema, jsonschema-additionalproperties-adjacent, jsonschema-unevaluatedproperties-annotations)
- validate-the-schema-strictly: supported (claims: ajv-strict-unknown-keywords-fail, ajv-strict-mode-purpose, schemastore-strict-mode-quality, jsonschema-unknown-keywords-annotations, python-jsonschema-check-schema)
- schema-paths-are-strings: supported (claims: rfc3986-relative-reference, jsonschema-format-uri-reference, npm-main-relative-to-package-root)
- schema-structure-kind-enum: slot (claims: schema-structure-kind-enum-prior, jsonschema-enum-keyword)
- schema-depends-on-dot-paths: unsupported (claims: schema-depends-on-dot-paths-prior)
- depends-on-items-unique: supported (claims: jsonschema-uniqueitems)
- schema-has-positive-and-negative-tests: supported (claims: schemastore-positive-negative-tests, json-schema-test-suite-purpose)
- schema-association-declared: supported (claims: vscode-schema-association, vscode-json-schemas-setting)
- guideline-generated-from-schema: supported (claims: cloudflare-docs-generated-from-schema)
- uuid-pattern-accepts-either-case: new (claims: rfc9562-case-insensitive-hex, rfc9562-hyphenated-hex-groups)
- schema-patterns-are-anchored: new (claims: jsonschema-pattern-not-anchored, understanding-anchor-patterns)

Second-check corrections, refuted (criteria 3 applies to these claims):
- jsonschema-enum-keyword: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- rfc3986-relative-reference: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- schemastore-recommends-draft-07: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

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

- **cf-schema-valid** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: python-jsonschema can yield every validation error in an instance, not only the first. (python-jsonschema (Read the Docs); claim `python-jsonschema-iter-errors`)
  - from: Ajv's strict mode exists to stop silently ignored mistakes in schemas. (ajv.js.org; claim `ajv-strict-mode-purpose`)
  - from: A schema is checked against positive test files that must validate and negative ones that must fail. (GitHub (SchemaStore/schemastore); claim `schemastore-positive-negative-tests`)
- **cf-format-is-integer** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: npm marks its lockfile format with an integer version, kept apart from any package's semver version. (npm Docs; claim `npm-lockfileversion-integer`)
- **cf-uuid-format** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: RFC 9562 obsoletes RFC 4122, so a UUID rule should cite RFC 9562. (IETF / RFC Editor; claim `rfc9562-obsoletes-4122`)
  - from: A UUID's string form is groups of hex digits (8, 4, 4, 4 and 12 by the ABNF) joined by single hyphens. (IETF / RFC Editor; claim `rfc9562-hyphenated-hex-groups`)
- **cf-semver-fields** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A Semantic Versioning normal version is X.Y.Z of non-negative integers with no leading zeroes. (semver.org; claim `semver-xyz-no-leading-zeroes`)
  - from: Semantic Versioning allows a pre-release suffix after the patch version, which an X.Y.Z-only pattern rejects. (semver.org; claim `semver-prerelease-allowed`)
  - from: Semantic Versioning allows build metadata after a plus sign, which an X.Y.Z-only pattern rejects. (semver.org; claim `semver-build-metadata-allowed`)
- **cf-spec-paths-valid** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: npm resolves a manifest's file path relative to the root of the package folder. (npm Docs; claim `npm-main-relative-to-package-root`)
  - from: A relative reference is resolved against a base in the hierarchical name space, as a manifest's path is resolved against its directory. (IETF / RFC Editor; claim `rfc3986-relative-reference`)
- **schema-version-pattern** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A Semantic Versioning normal version is X.Y.Z of non-negative integers with no leading zeroes. (semver.org; claim `semver-xyz-no-leading-zeroes`)
  - from: Semantic Versioning allows a pre-release suffix after the patch version, which an X.Y.Z-only pattern rejects. (semver.org; claim `semver-prerelease-allowed`)
  - from: Semantic Versioning allows build metadata after a plus sign, which an X.Y.Z-only pattern rejects. (semver.org; claim `semver-build-metadata-allowed`)

## Leave out

- **cf-dependencies-in-cookr-config** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Dependencies MUST NOT be listed in `cookbook.json`. Cookbooks this one links into are not listed here: they are `dependencies` in the repo's `.cookr.json` (`references/cookr-config.schema.json`)."
- **cf-structure-present** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The `structure` field MUST be present and contain at least a `description` field. The structure is the root of the element tree — without it, the cookbook defines nothing to build."
- **cf-library-tree-is-arrangement** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A `library` cookbook MUST be arranged by its directory tree. In a `library` cookbook the directory tree under the cookbook directory is the arrangement: each directory is a group of components and each ingredient or recipe file is one component, named by its file name."
- **cf-library-tree-mirrors-code** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The tree SHOULD mirror the arrangement of the code its implementations (in `index.json`) point at."
- **cf-library-elements-consistent** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "`structural-elements` MAY be omitted; when present it MUST NOT contradict the directory tree."
- **cf-source-domains** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Every `source.id` field MUST be the UUID of an ingredient or recipe, written `<cookbook-uuid>/<artifact-uuid>` when it is another cookbook's, and MUST resolve in that cookbook's `index.json`. Source provenance ties forked specs back to their cookbook origin."
- **cf-code-roots** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "`cookbook.json` MUST NOT carry a `code` block: code roots are tool configuration and live in the repo's `.cookr.json` (`references/cookr-config.schema.json`)."
- **cf-code-root-fields** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "There, each root MUST name an existing directory (`path`, relative to the repository root) and a `platform` (`macos`, `ios`, `apple`, `web`, `android`, `windows`, `linux`, `python`), and MAY give a `kind` (`ui` or `logic`), a `group` (the cookbook folder its recipes belong in) and an `ignore` list of globs; top-level `ignore` globs apply to every root."
- **cf-code-root-coverage** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Every source file under a root MUST be covered by some artifact's implementations; `cookr coverage` reports the files that are not."
- **schema-depends-on-dot-paths** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The schema MUST type `depends-on` as written here: "depends-on": { "type": "array", "items": { "type": "string" }, "description": "Dot-path structural element keys this element depends on" }"

## Slots

- **cf-required-identity-fields** (slot `manifest-identity-fields`): declare `manifest-identity-fields` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: npm requires a package's identity fields, name and version, to publish it. (npm Docs; claim `npm-name-version-required`)
  - from: JSON Schema's required keyword makes the named members mandatory; which members it names is the schema author's choice. (JSON Schema (json-schema.org); claim `jsonschema-required-keyword`)
  - the old value, which returns as the team's setting: "The identity fields MUST be present in every manifest: `format` (`2`), `id` and `rdid`."
- **cf-rdid-format** (slot `rdid-pattern`): declare `rdid-pattern` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: npm forbids uppercase letters in a new package name. (npm Docs; claim `npm-name-no-uppercase`)
  - from: npm restricts a package name to URL-safe characters because it becomes part of URLs, command lines and folder names. (npm Docs; claim `npm-name-url-safe`)
  - the old value, which returns as the team's setting: "The `rdid` MUST be one lowercase kebab-case segment (`adc`); it is the first segment of every rdid in the cookbook's index."
- **cf-type-field** (slot `manifest-type-value`): declare `manifest-type-value` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema's const keyword pins an instance to one exact value. (JSON Schema (json-schema.org); claim `jsonschema-const-keyword`)
  - the old value, which returns as the team's setting: "The `type` field MUST be `\"cookbook\"`. This distinguishes project cookbook manifests from other JSON files in the repository."
- **cf-required-project-fields** (slot `project-required-fields`): declare `project-required-fields` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: npm requires a package's identity fields, name and version, to publish it. (npm Docs; claim `npm-name-version-required`)
  - from: JSON Schema's required keyword makes the named members mandatory; which members it names is the schema author's choice. (JSON Schema (json-schema.org); claim `jsonschema-required-keyword`)
  - the old value, which returns as the team's setting: "A project cookbook MUST also have `type`, `name`, `version`, `description`, `author`, `license`, `created`, `modified` and `platforms`."
- **cf-structure-kind** (slot `structure-kinds`): declare `structure-kinds` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema's enum keyword restricts a value to a listed set, the list itself being the schema author's choice. (JSON Schema (json-schema.org); claim `jsonschema-enum-keyword`)
  - the old value, which returns as the team's setting: "When present, `structure.kind` MUST be one of `app`, `library`, `plugin`, `widget`. It names what the cookbook assembles. A `library` cookbook specifies a set of reusable components rather than one product."
- **schema-dialect-2020-12** (slot `schema-dialect`): declare `schema-dialect` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: A schema document's root should declare its dialect with the $schema keyword. (JSON Schema (json-schema.org); claim `jsonschema-schema-keyword-in-root`)
  - from: The JSON Schema organisation recommends that every schema declare $schema. (json-schema.org (Understanding JSON Schema); claim `understanding-recommends-schema-keyword`)
  - from: SchemaStore, the largest public schema catalogue, recommends draft-07 for its schemas because IDE support for later drafts is limited. (GitHub (SchemaStore/schemastore); claim `schemastore-recommends-draft-07`)
  - from: VS Code's JSON support covers drafts 4 to 7 fully and 2020-12 only in part. (code.visualstudio.com; claim `vscode-limited-2020-12`)
  - from: The IETF successor to JSON Schema 2020-12 is still an active Internet-Draft, not an RFC. (IETF Datatracker; claim `ietf-jsonschema-draft-active`)
  - from: An Internet-Draft, such as JSON Schema's IETF successor, is work in progress and not to be used as reference material. (IETF; claim `ietf-draft-not-reference-material`)
  - the old value, which returns as the team's setting: "`references/cookbook.schema.json` SHOULD declare its dialect in its root with `"$schema": "https://json-schema.org/draft/2020-12/schema"`: its IETF successor is a draft not ready to replace it, though SchemaStore's catalogue still recommends draft-07."
- **schema-required-identity** (slot `manifest-identity-fields`): declare `manifest-identity-fields` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema's required keyword makes the named members mandatory; which members it names is the schema author's choice. (JSON Schema (json-schema.org); claim `jsonschema-required-keyword`)
  - from: A declared property is optional unless the schema lists it in required, so identity fields must be listed there to be enforced. (json-schema.org (Understanding JSON Schema); claim `understanding-properties-not-required-by-default`)
  - the old value, which returns as the team's setting: "The schema MUST list `format`, `id` and `rdid` in its top-level `required`."
- **schema-format-const-2** (slot `manifest-format-version`): declare `manifest-format-version` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema's const keyword pins an instance to one exact value. (JSON Schema (json-schema.org); claim `jsonschema-const-keyword`)
  - from: npm marks its lockfile format with an integer version, kept apart from any package's semver version. (npm Docs; claim `npm-lockfileversion-integer`)
  - the old value, which returns as the team's setting: "The schema MUST pin `format` to the integer `2` with `"const": 2`."
- **schema-rdid-pattern** (slot `rdid-pattern`): declare `rdid-pattern` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The JSON Schema organisation advises surrounding a pattern with ^ and $. (json-schema.org (Understanding JSON Schema); claim `understanding-anchor-patterns`)
  - from: npm forbids uppercase letters in a new package name. (npm Docs; claim `npm-name-no-uppercase`)
  - the old value, which returns as the team's setting: "The schema MUST give `rdid` a string pattern, anchored with `^` and `$`, that admits only a lowercase letter followed by lowercase letters, digits and hyphens."
- **schema-structure-kind-enum** (slot `structure-kinds`): declare `structure-kinds` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema's enum keyword restricts a value to a listed set, the list itself being the schema author's choice. (JSON Schema (json-schema.org); claim `jsonschema-enum-keyword`)
  - the old value, which returns as the team's setting: "The schema MUST type `structure.kind` as written here: "kind": { "type": "string", "enum": [ "app", "library", "plugin", "widget" ], "description": "What the element is. Set on the top-level structure; a library's directory tree is its arrangement and its elements MAY be omitted" }"

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 1

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L1.1: Lossless failure: "`closed-objects-keep-an-extension-point`: an extension point, when added, is open for other tools, and a closed object extended through `allOf`, when closed with `unevaluatedProperties`, sees its subschemas' properties" (moved to ['extended-objects-use-unevaluatedproperties', 'what-a-reviewer-looks-for', 'intro']): judged fail by independent judge (opus): The extended-through-allOf half is kept (extended-objects-use-unevaluatedproperties, at SHOULD), but none of the targets says an extension point, when added, is open for other tools; that half is carried by the rule closed-objects-keep-an-extension-point and its line in a-build-must-establish.
- L1.2: Lossless failure: "`schema-structure-kind-enum`: `structure.kind` is typed as the rule writes it" (moved to ['rationale']): judged fail by independent judge (opus): The target rationale does not type `structure.kind`. cf-structure-kind (the rule's alias) keeps an `enum` at SHOULD with the values left to the structure-kinds slot, so nothing in the artifact carries the MUST typing with the fixed values app, library, plugin and widget. schema-structure-kind-enum was returned to the team, and this entry does not follow it.
- L1.3: Lossless failure: "`schema-depends-on-dot-paths`: `depends-on` is typed as the rule writes it" (moved to ['schema-paths-are-strings', 'guideline-generated-from-schema']): judged fail by independent judge (opus): None of the targets types `depends-on`: schema-paths-are-strings covers `spec` and `path`, and guideline-generated-from-schema says nothing of `depends-on`'s type. No rule or part of the artifact carries the MUST to type `depends-on` as an array of strings (examples says only that each entry names an element by its dot-path); the rule schema-depends-on-dot-paths was returned to the team, and this entry does not follow it.
- L1.4: Lossless failure: "Every MUST rule is kept, with no exception: `cf-valid-json`, `manifest-is-utf8-without-bom`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `cf-rdid-format`, `cf-type-field`, `cf-required-project-fields`, `cf-dependencies-in-cookr-config`, `cf-semver-fields`, `released-version-is-immutable`, `cf-structure-present`, `cf-structure-kind`, `cf-library-tree-is-arrangement`, `cf-library-elements-consistent`, `cf-spec-paths-valid`, `cf-source-domains`, `cf-no-circular-deps`, `cf-code-roots`, `cf-code-root-fields`, `cf-code-root-coverage`, `schema-required-identity`, `schema-format-const-2`, `schema-rdid-pattern`, `schema-version-pattern`, `schema-structure-kind-enum`, `schema-depends-on-dot-paths`" (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 67% of its content words; at least 80% needed
- L1.5: Lossless failure: "Every SHOULD rule is kept, or the change says why not: `no-duplicate-member-names`, `uuid-compared-not-parsed`, `version-is-semver`, `cf-library-tree-mirrors-code`, `relative-paths-stay-inside-the-cookbook`, `semantic-checks-in-code`, `report-every-error`, `schema-dialect-2020-12`, `schema-has-stable-absolute-id`, `schema-id-uuid-pattern`, `schema-source-id-pattern`, `schema-license-spdx`, `schema-date-format`, `enable-format-assertion`, `schema-closed-objects`, `validate-the-schema-strictly`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`" (moved to ['no-duplicate-member-names', 'uuid-compared-not-parsed', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Every listed SHOULD rule is still checked in a-complete-review-must-establish (schema-dialect-2020-12 under its alias schema-declares-dialect) except `cf-library-tree-mirrors-code`, which no rule or part of the artifact carries. It was returned to the team, and this entry does not follow it.
- L1.6: Lossless failure: "The smallest manifest, a source cookbook's identity and nothing else:" (moved to ['cf-type-field']): judged fail by independent judge (opus): The target cf-type-field says nothing of the smallest manifest. The lead-in is carried by the examples part (nearly verbatim) and by the rationale part ('The smallest manifest, a source cookbook's, holds its identity fields and nothing else').
- L1.7: Lossless failure: "A cookbook's `cookbook.json` is UTF-8 JSON that validates against `references/cookbook.schema.json` and carries the cookbook's identity (`format`, `id`, `rdid`); a project cookbook adds the fields and the structure tree it assembles." (moved to ['intro']): judged fail by independent judge (opus): The intro and the two followed rules keep UTF-8 JSON, the schema, the identity fields and the structure tree. Lost: 'a project cookbook adds the fields', which neither the intro nor either prior quote says; the rule cf-required-project-fields and its line in a-build-must-establish carry it.
- L1.8: Lossless failure: "It cannot make every check: standard JSON Schema has no way to compare one field with another, to look at the file system, or to read another file, so those checks run in code, as Cargo's packaging step checks a package by building it, beyond parsing its manifest." (moved to ['how-to-keep-the-rules', 'rationale', 'semantic-checks-in-code']): judged fail by independent judge (opus): The rationale keeps everything up to 'so those checks run in code', but the comparison with Cargo's packaging step, which checks a package by building it beyond parsing its manifest, is lost. No rule or part of the artifact carries it.
- L1.9: Lossless failure: "The `type` value, the project fields, `structure`, the `kind` values, the library layout, source provenance and code roots are this cookbook's own design; no outside source requires them, and npm, for one, requires only `name` and `version`, and only of a package it publishes." (moved to ['rationale']): the matched clause drops the word(s) 'only' (in "requires `name` and `version` to publish a package. npm requires a package's identity fields") | the word(s) 'only' (in "requires `name` and `version` to publish a package. npm requires a package's identity fields")
- L1.10: Lossless failure: "[RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html) and [RFC 4122](https://www.rfc-editor.org/rfc/rfc4122.html)" (moved to ['references']): the matched clause drops the number(s) 4122 (in 'UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html')
- L1.11: Lossless failure: "[Cargo: the manifest format](https://doc.rust-lang.org/cargo/reference/manifest.html), [specifying dependencies](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html) and [cargo package](https://doc.rust-lang.org/cargo/commands/cargo-package.html)" (moved to ['references']): judged fail by independent judge (opus): references keeps only Cargo's manifest-format page. The 'specifying dependencies' and 'cargo package' links are lost; the Publishing and Dependency Resolution pages that replace them are different sources. No part of the artifact carries the lost two.
- L1.12: Lossless failure: "**semantic-checks-in-code**: A check standard JSON Schema cannot express (comparing one field with another, finding a cycle in `depends-on`, finding that a path or a `source.id` resolves) SHOULD be made in cookr's code on the parsed manifest, beyond schema validation, not through a non-standard keyword such as Ajv's `$data`. (claims: ajv-data-reference, cargo-package-verify-build, graphlib-cycle-error-reports-cycle, jsonschema-defined-over-json)" (moved to ['semantic-checks-in-code', 'intro', 'report-every-error']): judged fail by independent judge (opus): The rule semantic-checks-in-code keeps cross-field comparison, the depends-on cycle and path resolution, at SHOULD in the checking tool's code. It drops 'a `source.id` resolves' from the checks made in code, and neither intro nor report-every-error restores it. No rule or part of the artifact carries source.id resolution: cf-source-domains was returned to the team, and this entry does not follow it.
- L1.13: Lossless failure: "**closed-objects-keep-an-extension-point**: The schema MAY leave the manifest an open member for other tools' data, which cookr neither reads nor rejects, as Cargo leaves its `package.metadata` table open, so a property a newer tool adds need not be an error; a closed object meant to be extended through `allOf` MAY be closed with `unevaluatedProperties`, which sees the properties its subschemas declare, where `additionalProperties` sees only those declared beside it. (claims: cargo-metadata-ignored, schemastore-new-properties-should-not-error, additionalproperties-same-subschema, unevaluatedproperties-sees-subschemas)" (moved to ['closed-objects-keep-an-extension-point', 'extended-objects-use-unevaluatedproperties']): the matched clause drops its MAY (in 'A closed object meant to be extended through `allOf` SHOULD be closed with `unevaluatedProperties` rather than `additionalProperties`')
- L1.14: Lossless failure: "**schema-paths-are-strings**: The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative-path references (no leading `/`), resolved against the cookbook directory as a manifest's path is resolved against its manifest, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references. (claims: rfc3986-relative-path-reference, cargo-path-relative-to-manifest, jsonschema-uri-reference-format)" (moved to ['schema-paths-are-strings', 'rationale']): judged fail by independent judge (opus): Lost: 'relative-path references (no leading `/`)'. schema-paths-are-strings now says 'relative references', and an RFC 3986 relative reference includes an absolute-path reference starting with `/`. No rule or part says it directly; relative-paths-stay-inside-the-cookbook carries it only in effect, by refusing a path that resolves outside the cookbook directory.
- L1.15: Lossless failure: "**schema-has-positive-and-negative-tests**: The schema SHOULD ship with positive test manifests, which must validate, and MAY ship negative ones, which must fail, every one run against the schema with a real validator; the validator itself MAY be checked against the JSON Schema Test Suite. (claims: schemastore-test-files, schemastore-validate-with-ajv, json-schema-test-suite)" (moved to ['schema-has-positive-and-negative-tests', 'cf-schema-valid']): the matched clause drops its MAY (in 'and negative ones')
- L1.16: Lossless failure: "**Run the semantic checks in code** (`semantic-checks-in-code`): each `spec` resolves to an existing markdown file inside the cookbook directory (`cf-spec-paths-valid`, `relative-paths-stay-inside-the-cookbook`); each `source.id` resolves in its cookbook's `index.json` (`cf-source-domains`); `depends-on` has no cycle (`cf-no-circular-deps`)." (moved to ['how-to-keep-the-rules', 'intro', 'rationale']): judged fail by independent judge (opus): how-to-keep-the-rules keeps spec resolution against the cookbook directory, stay-inside and no cycle. Lost: that each `spec` resolves to an existing markdown file, and that each `source.id` resolves in its cookbook's `index.json`; the intro and rationale do not restore either. No rule or part carries them: cf-spec-paths-valid and cf-source-domains left with the research, and this entry does not follow them.
- L1.17: Lossless failure: "In Python, with python-jsonschema and the standard library's `graphlib`:" (moved to ['report-every-error', 'semantic-checks-in-code']): judged fail by independent judge (opus): The targets report-every-error and semantic-checks-in-code do not carry the lead-in. how-to-keep-the-rules carries it ('In Python, with python-jsonschema and the standard library's `graphlib`, ...').
- L1.18: Lossless failure: "Every `pattern` is anchored with `^` and `$`; the UUID patterns match the 8-4-4-4-12 hex-and-dash form; the rdid pattern admits only lowercase letters, digits and hyphens after a leading letter." (moved to ['what-a-reviewer-looks-for']): the matched clause drops the word(s) 'after' (in 'digits and hyphens.')
- L1.19: Lossless failure: "Checks the schema cannot make (path existence, paths climbing out with `..`, cycles, cross-file `source.id` resolution, one field compared with another) live in cookr's code and report every failure, not the first." (moved to ['what-a-reviewer-looks-for', 'uuid-compared-not-parsed']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps path existence, paths climbing out, cycles, field comparison, checks in code and reporting every failure, but drops 'cross-file `source.id` resolution'; uuid-compared-not-parsed does not restore it. No rule or part of the artifact carries it (cf-source-domains was returned, and this entry does not follow it).
- L1.20: Lossless failure: "The project rules hold: `type` is `"cookbook"`, the project fields are present, `structure` has a `description`, `structure.kind` is one of the four values, a library's tree is its arrangement, and code roots and dependencies live in `.cookr.json`, not `cookbook.json`." (moved to ['what-a-reviewer-looks-for']): the matched clause drops the number(s) 4 (in '`structure.kind` MUST be one of `app`')

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: `what-a-reviewer-looks-for.md`: two lines changed this round tie a slot's value to the examples' illustrative setting. Round 1 passed this part because it named no slot value and said only "the team's `<slot>`" (criterion 5). The two instances:
    1. "An `rdid`, `type` or `structure.kind` outside the team's settings, such as a `structure.kind` that is not one of the four values the examples' `structure-kinds` setting lists". A value outside the examples' four is an instance of "outside the team's settings" only when the team set `structure-kinds` to those four. A reviewer working for a team with other kinds would flag a valid manifest. The `structure-kinds` value is the team's to set.
    2. "an rdid pattern other than the team's `rdid-pattern`, which in the examples admits only lowercase letters, digits and hyphens after a leading letter". This gives the reviewer check a concrete `rdid-pattern` value. The value is the team's.
    Fix: delete both added clauses and keep "outside the team's settings" and "other than the team's `rdid-pattern`". Lossless stays covered without them. The L1.18 entry follows `schema-rdid-pattern`, whose prior quote holds the full pattern. The L1.20 entry follows `cf-structure-kind` and its siblings, whose prior quotes hold the four values; it was judged pass on that basis. The examples part already shows the four values and the pattern as one team's illustrative setting.
- R2.2: `what-a-reviewer-looks-for.md`, the `"additionalProperties": false` line: "an object meant to be extended through `allOf` closed with `additionalProperties` rather than `unevaluatedProperties`, with no reason given". This round `extended-objects-use-unevaluatedproperties` became MAY, and that change is right: research.md says "Supports closed-objects-keep-an-extension-point at MAY". The rule, the build bar ("where taken"), the review bar (MAY list) and the rationale all moved to MAY. The reviewer focus still flags an untaken MAY as a defect that needs a reason, which is the SHOULD treatment. It now contradicts the rule's strength. Fix: drop the clause, or limit it to a schema that takes the rule, e.g. "where `extended-objects-use-unevaluatedproperties` is taken, an object extended through `allOf` closed with `additionalProperties`".

Disputes so far (disputes.md):

- L1.8: The lost half, Cargo's packaging step checking a package by building it beyond parsing its manifest, rests on cargo-package-verify-build, which research.json does not hold, from the cargo package page, which research.json does not list as a source; no claim a rule could cite covers it. The rest of the sentence is carried by semantic-checks-in-code (jsonschema-no-core-keyword-loads-input, ajv-data-option, ajv-nonstandard-not-portable) and its rationale.
- L1.11: The two lost links, Cargo's specifying-dependencies and cargo package pages, are sources research.json does not list; research read only the manifest format, publishing and dependency resolution pages, and references lists exactly those, so restoring the two would cite sources no claim rests on.
- L1.14: 'relative-path references (no leading `/`)' rests on rfc3986-relative-path-reference, which research.json does not hold; the claims schema-paths-are-strings cites (jsonschema-format-uri-reference, rfc3986-relative-reference, npm-main-relative-to-package-root) speak of relative references and none excludes a leading `/`, so the words cannot be added covered. The effect is kept by relative-paths-stay-inside-the-cookbook (owasp-path-traversal, cwe22-canonicalize-path, cwe22-path-checked-against-directory), which refuses a path that resolves outside the cookbook directory.

## Lossless entries failed before round 3

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "`schema-paths-are-strings`: `spec` and each `path` are strings holding relative-path references, or the change says why" (moved to ['schema-paths-are-strings', 'a-complete-review-must-establish']): judged fail by independent judge (opus): schema-paths-are-strings keeps `spec` and each `path` typed as strings at SHOULD, but as 'relative references', which in RFC 3986 admit absolute-path references with a leading `/`; the sentence's 'relative-path references' excluded them, and no rule or part carries that exclusion (relative-paths-stay-inside-the-cookbook refuses a path only when it resolves outside the cookbook). Dropped entry 121 explains the same change for the rule's sentence; this entry carries no revision.
- "The smallest manifest, a source cookbook's identity and nothing else:" (moved to cf-required-identity-fields): judged fail by independent judge (opus) after its one retarget (no second retarget): The target cf-required-identity-fields says every manifest carries the identity fields; it does not say the smallest manifest, a source cookbook's, holds its identity and nothing else. The examples part carries the lead-in nearly verbatim, and the rationale part carries it ('The smallest manifest, a source cookbook's, holds its identity fields and nothing else').
- "In Python, with python-jsonschema and the standard library's `graphlib`:" (moved to ['report-every-error', 'cf-no-circular-deps', 'semantic-checks-in-code']): judged fail by independent judge (opus) after its one retarget (no second retarget): The targets report-every-error, cf-no-circular-deps and semantic-checks-in-code name graphlib and python-jsonschema at most as sources; none introduces a Python implementation built on them. how-to-keep-the-rules carries the lead-in ('In Python, with python-jsonschema and the standard library's `graphlib`, ...').

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- L3.1: "Every `pattern` is anchored ... after a leading letter." is now `revised`, not restored: research made the rdid value the team's `rdid-pattern` slot (schema-rdid-pattern becomes slot `rdid-pattern`, from npm-name-no-uppercase, npm-name-url-safe, understanding-anchor-patterns), and R2.1 removed the reviewer focus's concrete pattern so a team with another `rdid-pattern` sees no valid manifest flagged; what-a-reviewer-looks-for keeps anchoring and the 8-4-4-4-12 form (jsonschema-pattern-not-anchored, understanding-anchor-patterns, rfc9562-hyphenated-hex-groups) and flags an rdid pattern other than the team's, while the prior value leaves with schema-rdid-pattern's prior quote (`follows` kept).
- L3.2: "Objects closed with `"additionalProperties": false` ... or the change says why." is now `revised`, retargeted to what-a-reviewer-looks-for, schema-closed-objects and extended-objects-use-unevaluatedproperties, not restored: research supports closing an allOf-extended object with `unevaluatedProperties` only at MAY (understanding-additionalproperties-same-subschema, understanding-unevaluatedproperties-subschemas, jsonschema-additionalproperties-adjacent, jsonschema-unevaluatedproperties-annotations), so after R2.2 the reviewer flags it only where extended-objects-use-unevaluatedproperties is taken and "or the change says why" (the SHOULD treatment) is gone; the typo-detection-by-choice clause is carried by schema-closed-objects (cargo-warns-unused-keys, schemastore-no-blind-additionalproperties-false, understanding-additionalproperties-false).
- L3.3: "The project rules hold: ... `structure.kind` is one of the four values ..." is now `revised`, not restored: research made the fixed values team slots, `manifest-type-value` (jsonschema-const-keyword), `project-required-fields` (npm-name-version-required, jsonschema-required-keyword) and `structure-kinds` (jsonschema-enum-keyword), and R2.1 removed the reviewer focus's count of kinds so a team with other kinds sees no valid manifest flagged; what-a-reviewer-looks-for flags a `type` or `structure.kind` outside the team's settings, and the four values, the library tree as arrangement and the `.cookr.json` placement leave with the followed rules' prior quotes (`follows` kept).
- L#17: "`schema-paths-are-strings`: `spec` and each `path` are strings holding relative-path references, or the change says why" is now `revised`, not restored: research.json holds no claim that excludes a leading `/` (rfc3986-relative-path-reference is gone), and the claims schema-paths-are-strings cites (jsonschema-format-uri-reference, rfc3986-relative-reference, npm-main-relative-to-package-root) support only "relative references", the wording schema-paths-are-strings and a-complete-review-must-establish now carry at SHOULD, "or the review says why not"; dropped entry 121, judged pass, records the same change for the rule's own sentence. The stale fail verdict was removed with the change of kind.
- L#26: "The smallest manifest, a source cookbook's identity and nothing else:" is restored in its sealed target, not retargeted: cf-required-identity-fields now ends "because a declared property is optional unless `required` names it, so the smallest manifest, a source cookbook's, holds its identity fields and nothing else", which its cited claims cover: jsonschema-required-keyword (a manifest is valid once each `required` name is present) and understanding-properties-not-required-by-default (every other declared property is optional), with npm-name-version-required for identity fields as what a manifest must carry; the project fields and `type` are scoped to a project cookbook by cf-required-project-fields and cf-type-field. The `to` is unchanged.
- L#82: "In Python, with python-jsonschema and the standard library's `graphlib`:" is restored in its sealed targets, not retargeted: report-every-error now adds "In Python, a checking tool built with python-jsonschema and the standard library's `graphlib` does both: python-jsonschema yields every validation error, and `graphlib` reports a cycle by its nodes", covered by the claims it already cites, python-jsonschema-iter-errors and graphlib-cycle-first-last-same (from the Python standard library's graphlib documentation). The `to` is unchanged.
