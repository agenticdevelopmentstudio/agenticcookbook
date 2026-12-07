# Write brief: cookbook-formatting

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting (existing topic, its current text in docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/routing.md (what the rules settled; below).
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

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, `cf-format-is-integer` and `schema-format-const` (and their lines in `a-build-must-establish.md`, `a-complete-review-must-establish.md` and the shared `rationale.md` entry): two rules require the same practice and are left separate (criteria 5, merge). `cf-format-is-integer` requires `format` to be "set to the team's `manifest-format-version`", and `schema-format-const` requires the schema to pin `format` to that same setting with `const`. The clause naming the slot is the author's addition: the routing made only `schema-format-const-2` a slot, and `cf-format-is-integer` was routed as a replace from `npm-lockfileversion-integer` alone, which says nothing about a team value. The guideline merges every other "manifest holds the team's value / schema pins or requires it" pair into one rule: `cf-type-field` (value + `const`), `cf-required-identity-fields` (absorbing `schema-required-identity`), `cf-structure-kind` (absorbing `schema-structure-kind-enum`) and `schema-rdid-pattern` (absorbing `cf-rdid-format`). The format pair is the only one left split, so the slot value is required twice. Fix: merge the two into one SHOULD rule (both are SHOULD, so the strength does not change), e.g. keep `cf-format-is-integer`: "The manifest's format version, `format`, SHOULD be an integer kept apart from the cookbook's semver `version`, set to the team's `manifest-format-version` and pinned in the schema with `const`. (claims: npm-lockfileversion-integer, jsonschema-const-keyword)". Map `schema-format-const` to `cf-format-is-integer` in `renames.json`, change `schema-format-const-2` to map to `cf-format-is-integer`, and update `rule_aliases`. Then drop the `schema-format-const` lines from the build bar and the review bar, and fold its rationale entry. Another fix that also clears the finding is to delete the "set to the team's `manifest-format-version`" clause from `cf-format-is-integer` and its build line, so that each rule requires a distinct practice.
- R1.2: `how-to-keep-the-rules.md`, step 4: the how-to covers `relative-paths-stay-inside-the-cookbook` as "each `spec` resolves against the cookbook directory and stays inside it". The rule covers every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`). A builder who follows the how-to checks only `spec` and leaves resource and context paths unchecked for traversal (completeness). This is the only place the how-to narrows a rule's scope. Fix: make step 4 read "each `spec` resolves against the cookbook directory, and every relative path (`spec`, each resource's `path`, each context entry's `path`) stays inside it once canonicalized".

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`released-version-is-immutable`: no released version's contents changed without a new `version`" (moved to ['released-version-is-immutable', 'what-a-reviewer-looks-for']): ['released-version-is-immutable', 'what-a-reviewer-looks-for'] holds 67% of its content words; at least 80% needed
- L2.2: Lossless failure: "`cf-library-elements-consistent`: a `library` cookbook's `structural-elements`, when present, does not contradict its tree" (moved to ['spec-paths-are-relative', 'slots']): ['spec-paths-are-relative', 'slots'] holds 50% of its content words; at least 80% needed
- L2.3: Lossless failure: "`schema-source-id-pattern`: `source.id` has an anchored pattern for a UUID, optionally after a cookbook UUID and a slash, or the change says why" (moved to ['schema-source-id-pattern', 'a-complete-review-must-establish', 'released-version-is-immutable']): the matched clause drops the word(s) 'after' (in '`<cookbook-uuid>/<artifact-uuid>`')
- L2.4: Lossless failure: "`enable-format-assertion`: no field relies on `format` alone without format assertion on, or the change says why" (moved to ['enable-format-assertion', 'a-complete-review-must-establish', 'a-build-must-establish']): ['enable-format-assertion', 'a-complete-review-must-establish', 'a-build-must-establish'] holds 64% of its content words; at least 80% needed
- L2.5: Lossless failure: "`schema-paths-are-strings`: `spec` and each `path` are strings holding relative-path references, or the change says why" (moved to ['schema-paths-are-strings', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Lost: the schema rule now says 'relative references', which in RFC 3986 include absolute-path references with a leading '/', where the old said 'relative-path references'; relative-paths-stay-inside-the-cookbook only partly covers it (it rejects paths resolving outside the cookbook), and no rule or part restricts the paths to relative-path references.
- L2.6: Lossless failure: "`schema-structure-kind-enum`: `structure.kind` is typed as the rule writes it" (moved to ['cf-structure-kind', 'slots']): ['cf-structure-kind', 'slots'] holds 40% of its content words; at least 80% needed
- L2.7: Lossless failure: "`schema-depends-on-dot-paths`: `depends-on` is typed as the rule writes it" (moved to ['schema-paths-are-strings', 'guideline-generated-from-schema']): judged fail by independent judge (opus): Lost: the MUST that the schema types depends-on as an array of strings holding dot-path element keys; neither target says it, and no rule or part carries it (depends-on-items-unique and cf-no-circular-deps only presume an array).
- L2.8: Lossless failure: "Every MUST rule is kept, with no exception: `cf-valid-json`, `manifest-is-utf8-without-bom`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `cf-rdid-format`, `cf-type-field`, `cf-required-project-fields`, `cf-dependencies-in-cookr-config`, `cf-semver-fields`, `released-version-is-immutable`, `cf-structure-present`, `cf-structure-kind`, `cf-library-tree-is-arrangement`, `cf-library-elements-consistent`, `cf-spec-paths-valid`, `cf-source-domains`, `cf-no-circular-deps`, `cf-code-roots`, `cf-code-root-fields`, `cf-code-root-coverage`, `schema-required-identity`, `schema-format-const-2`, `schema-rdid-pattern`, `schema-version-pattern`, `schema-structure-kind-enum`, `schema-depends-on-dot-paths`" (moved to ['cf-valid-json', 'manifest-is-utf8-without-bom', 'rationale']): ['cf-valid-json', 'manifest-is-utf8-without-bom', 'rationale'] holds 67% of its content words; at least 80% needed
- L2.9: Lossless failure: "A review passes when it establishes every item above." (moved to ['enable-format-assertion', 'how-to-keep-the-rules', 'what-a-reviewer-looks-for']): ['enable-format-assertion', 'how-to-keep-the-rules', 'what-a-reviewer-looks-for'] holds 43% of its content words; at least 80% needed
- L2.10: Lossless failure: "The smallest manifest, a source cookbook's identity and nothing else:" (moved to rationale): a lead-in maps to the rules it introduced
- L2.11: Lossless failure: ""id": "8f14e45f-ceea-4e7a-9e3b-2c1d0a7b6f55"," (moved to examples): 'examples' holds 17% of its content words; at least 80% needed
- L2.12: Lossless failure: "| `1.2.3` | a normal version |" (moved to rationale): 'rationale' holds 40% of its content words; at least 80% needed
- L2.13: Lossless failure: "| `01.2.3` | not a version: a leading zero, which `^\d+\.\d+\.\d+$` still accepts |" (moved to ['rationale', 'schema-version-pattern']): ['rationale', 'schema-version-pattern'] holds 58% of its content words; at least 80% needed
- L2.14: Lossless failure: "| `1.2` | not a version: two numeric parts |" (moved to version-is-semver): 'version-is-semver' holds 57% of its content words; at least 80% needed
- L2.15: Lossless failure: "A `depends-on` cycle, reported by its nodes (`report-every-error`): an element `app.ui` that depends on `app.store`, which depends on `app.ui`, gives `['app.ui', 'app.store', 'app.ui']`." (moved to ['report-every-error', 'rationale']): ['report-every-error', 'rationale'] holds 26% of its content words; at least 80% needed
- L2.16: Lossless failure: "The schema checks the shape; cookr's code checks what a schema cannot, such as paths that resolve and a `depends-on` graph without cycles, and reports every error it finds." (moved to ['how-to-keep-the-rules', 'a-build-must-establish']): ['how-to-keep-the-rules', 'a-build-must-establish'] holds 58% of its content words; at least 80% needed
- L2.17: Lossless failure: "A cookbook that fails JSON parsing cannot be processed by any tooling, and JSON Schema is defined over JSON documents, so parsing comes first." (moved to ['rationale', 'how-to-keep-the-rules']): ['rationale', 'how-to-keep-the-rules'] holds 59% of its content words; at least 80% needed
- L2.18: Lossless failure: "JSON exchanged between systems outside a closed ecosystem must be UTF-8 with no byte order mark; a shared cookbook leaves the repository it was written in, so it is not a closed ecosystem." (moved to rationale): 'rationale' holds 64% of its content words; at least 80% needed
- L2.19: Lossless failure: "Schema validation catches structural errors (missing fields, wrong types, unknown properties) before any semantic checks run." (moved to ['rationale', 'how-to-keep-the-rules']): ['rationale', 'how-to-keep-the-rules'] holds 44% of its content words; at least 80% needed
- L2.20: Lossless failure: "It cannot make every check: standard JSON Schema has no way to compare one field with another, to look at the file system, or to read another file, so those checks run in code, as Cargo's packaging step checks a package by building it, beyond parsing its manifest." (moved to ['how-to-keep-the-rules', 'rationale', 'semantic-checks-in-code']): ['how-to-keep-the-rules', 'rationale', 'semantic-checks-in-code'] holds 78% of its content words; at least 80% needed
- L2.21: Lossless failure: "A validator that stops at the first error makes the author fix a manifest one error at a time; python-jsonschema yields every error, and graphlib names the cycle it finds." (moved to rationale): 'rationale' holds 60% of its content words; at least 80% needed
- L2.22: Lossless failure: "`format` is an annotation unless the validator asserts it: the 2020-12 format-annotation vocabulary requires format evaluation to be off by default, python-jsonschema checks formats only with a format checker hooked in, and Ajv ships without the specification's formats." (moved to ['rationale', 'enable-format-assertion']): ['rationale', 'enable-format-assertion'] holds 59% of its content words; at least 80% needed
- L2.23: Lossless failure: "JSON Schema 2020-12 says unknown keywords should be treated as annotations, so a misspelt keyword in the schema constrains nothing unless the schema is compiled strictly." (moved to ['rationale', 'validate-the-schema-strictly']): the matched clause drops its SHOULD; the number(s) 12, 2020 (in 'JSON Schema treats an unknown keyword as an annotation') | the word(s) 'unless' (in 'so a misspelt keyword constrains nothing.')
- L2.24: Lossless failure: "`additionalProperties` sees only the properties declared beside it, so a closed object cannot be extended through `allOf`; `unevaluatedProperties` can." (moved to closed-objects-keep-an-extension-point): the matched clause drops its negation (in 'a closed object meant to be extended through `allOf` MAY be closed with `unevaluatedProperties`')
- L2.25: Lossless failure: "Broken spec paths mean the agent cannot find the spec to implement, and a path's `..` segments can carry it outside the cookbook unless it is checked." (moved to ['rationale', 'relative-paths-stay-inside-the-cookbook', 'what-a-reviewer-looks-for']): ['rationale', 'relative-paths-stay-inside-the-cookbook', 'what-a-reviewer-looks-for'] holds 53% of its content words; at least 80% needed
- L2.26: Lossless failure: "Circular dependencies make build ordering impossible: a complete build order exists only for a graph without cycles." (moved to ['rationale', 'cf-no-circular-deps']): ['rationale', 'cf-no-circular-deps'] holds 71% of its content words; at least 80% needed
- L2.27: Lossless failure: "The `type` value, the project fields, `structure`, the `kind` values, the library layout, source provenance and code roots are this cookbook's own design; no outside source requires them, and npm, for one, requires only `name` and `version`, and only of a package it publishes." (moved to ['rationale', 'slots']): ['rationale', 'slots'] holds 60% of its content words; at least 80% needed
- L2.28: Lossless failure: "[RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html) and [RFC 4122](https://www.rfc-editor.org/rfc/rfc4122.html)" (moved to ['references', 'rationale']): the matched clause drops the number(s) 4122 (in 'UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html')
- L2.29: Lossless failure: "[Cargo: the manifest format](https://doc.rust-lang.org/cargo/reference/manifest.html), [specifying dependencies](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html) and [cargo package](https://doc.rust-lang.org/cargo/commands/cargo-package.html)" (moved to references): judged fail by independent judge (opus): Lost: the Cargo 'specifying dependencies' and 'cargo package' links; references keeps only the manifest-format link (plus publishing and resolver), and no part or artifact.json reference carries the two.
- L2.30: Lossless failure: "**no-duplicate-member-names**: The member names within each object of the file SHOULD be unique: software that reads an object with duplicate names behaves unpredictably, and a schema validator sees only the member its parser kept. (claims: rfc8259-names-should-be-unique, rfc8259-duplicate-names-unpredictable)" (moved to ['no-duplicate-member-names', 'closed-objects-keep-an-extension-point', 'a-build-must-establish']): judged fail by independent judge (opus): Lost from the targets: the reason that a schema validator sees only the member its parser kept; how-to-keep-the-rules (step 2: a parser that keeps the last duplicate hides the first from the schema) carries it, the rule keeps SHOULD and the unpredictable-behaviour reason.
- L2.31: Lossless failure: "**version-is-semver**: Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version, as Swift Package Manager and npm require of a package version: three numeric parts, as Cargo requires, each a non-negative integer with no leading zeroes (`1.2.3`, never `01.2.3`), which semver.org's suggested regular expression checks. (claims: semver-normal-version-form, semver-no-leading-zeroes, semver-suggested-regex, swiftpm-version-semver, npm-version-node-semver, cargo-version-three-numeric-parts)" (moved to ['version-is-semver', 'schema-id-uuid-pattern']): the matched clause drops the number(s) 1.2.3 (in 'Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version') | its negation; the number(s) 01.2.3 (in 'Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version')
- L2.32: Lossless failure: "**relative-paths-stay-inside-the-cookbook**: Every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`) SHOULD, once its `.` and `..` segments are resolved, point at the exact file it names inside the cookbook directory, never climb out of it. (claims: rfc3986-dot-segments, cargo-path-must-point-to-folder)" (moved to ['relative-paths-stay-inside-the-cookbook', 'rationale', 'how-to-keep-the-rules']): ['relative-paths-stay-inside-the-cookbook', 'rationale', 'how-to-keep-the-rules'] holds 78% of its content words; at least 80% needed
- L2.33: Lossless failure: "**cf-no-circular-deps**: The `depends-on` dot-paths in the structure tree MUST NOT form circular dependencies, direct or indirect." (moved to ['cf-no-circular-deps', 'relative-paths-stay-inside-the-cookbook']): ['cf-no-circular-deps', 'relative-paths-stay-inside-the-cookbook'] holds 73% of its content words; at least 80% needed
- L2.34: Lossless failure: "Circular dependencies make build ordering impossible. (claims: dependency-graph-is-a-dag, go-import-cycles-illegal, topological-order-needs-dag)" (moved to ['cf-no-circular-deps', 'rationale', 'how-to-keep-the-rules']): ['cf-no-circular-deps', 'rationale', 'how-to-keep-the-rules'] holds 67% of its content words; at least 80% needed
- L2.35: Lossless failure: "**enable-format-assertion**: Every field whose check rests on `format` SHOULD either be validated with format assertion turned on (python-jsonschema with a format checker hooked into its validator and the packages its formats need installed, or Ajv with the ajv-formats plugin, which supplies `uuid`, `date` and `uri-reference`) or carry a `pattern` as well: by default `format` asserts nothing, and python-jsonschema passes a format whose checker package is missing. (claims: jsonschema-format-assertion-off-by-default, python-jsonschema-format-off-by-default, python-jsonschema-format-checker-opt-in, python-jsonschema-format-deps-silent, ajv-formats-not-included, ajv-formats-uuid-rfc4122)" (moved to ['enable-format-assertion', 'a-build-must-establish']): judged fail by independent judge (opus): Lost: that ajv-formats supplies date and uri-reference as well as uuid; rationale carries uuid only, and no other rule or part says the plugin covers date and uri-reference.
- L2.36: Lossless failure: "**schema-closed-objects**: Where the schema closes an object with `"additionalProperties": false` (as it closes the top-level object, `context`, `structural-element`, `source`, `resource` and `context-entry`), it SHOULD be to report a misspelt key rather than ignore it, a choice made for that object and not by reflex. (claims: cargo-warns-unused-keys, schemastore-stricter-checking-for-typos, schemastore-dont-blindly-close)" (moved to ['schema-closed-objects', 'rationale', 'how-to-keep-the-rules']): judged fail by independent judge (opus): Lost: the list of objects the schema closes (the top-level object, context, structural-element, source, resource and context-entry); no rule or part of the artifact carries it.
- L2.37: Lossless failure: "**validate-the-schema-strictly**: The schema itself SHOULD be compiled strictly, so an unknown or misspelt keyword in it is an error, as Ajv's strict mode makes it by default, rather than an annotation that constrains nothing, as JSON Schema 2020-12 says unknown keywords should be treated. (claims: ajv-strict-mode-purpose, ajv-unknown-keywords-fail, jsonschema-unknown-keywords-annotations)" (moved to ['validate-the-schema-strictly', 'rationale']): the matched clause drops its SHOULD; the number(s) 12, 2020 (in 'JSON Schema treats an unknown keyword as an annotation')
- L2.38: Lossless failure: "**schema-paths-are-strings**: The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative-path references (no leading `/`), resolved against the cookbook directory as a manifest's path is resolved against its manifest, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references. (claims: rfc3986-relative-path-reference, cargo-path-relative-to-manifest, jsonschema-uri-reference-format)" (moved to ['schema-paths-are-strings', 'rationale']): judged fail by independent judge (opus): Lost: '(no leading /)' and 'relative-path references' narrowed to 'relative references', which RFC 3986 lets begin with '/'; spec-paths-are-relative carries resolution against the cookbook directory for spec and relative-paths-stay-inside-the-cookbook partly covers the others, but no rule or part forbids a leading '/'.
- L2.39: Lossless failure: "**schema-has-positive-and-negative-tests**: The schema SHOULD ship with positive test manifests, which must validate, and MAY ship negative ones, which must fail, every one run against the schema with a real validator; the validator itself MAY be checked against the JSON Schema Test Suite. (claims: schemastore-test-files, schemastore-validate-with-ajv, json-schema-test-suite)" (moved to ['schema-has-positive-and-negative-tests', 'cf-schema-valid']): the matched clause drops its MAY (in 'and negative ones') | the number(s) 1 (in 'the validator that runs them MAY itself be checked against the JSON Schema Test Suite.')
- L2.40: Lossless failure: "**Run the semantic checks in code** (`semantic-checks-in-code`): each `spec` resolves to an existing markdown file inside the cookbook directory (`cf-spec-paths-valid`, `relative-paths-stay-inside-the-cookbook`); each `source.id` resolves in its cookbook's `index.json` (`cf-source-domains`); `depends-on` has no cycle (`cf-no-circular-deps`)." (moved to ['how-to-keep-the-rules', 'intro', 'rationale']): judged fail by independent judge (opus): Lost: that each spec resolves to an existing markdown file, and that each source.id resolves in its cookbook's index.json; how-to-keep-the-rules now checks only resolution against and containment in the cookbook directory, and no rule or part carries file existence or source.id resolution.
- L2.41: Lossless failure: "The manifest is read as bytes: a byte order mark is refused, the text decoded as UTF-8, and a repeated member name caught before the schema sees the parsed object." (moved to ['how-to-keep-the-rules', 'rationale']): ['how-to-keep-the-rules', 'rationale'] holds 55% of its content words; at least 80% needed
- L2.42: Lossless failure: "Every `pattern` is anchored with `^` and `$`; the UUID patterns match the 8-4-4-4-12 hex-and-dash form; the rdid pattern admits only lowercase letters, digits and hyphens after a leading letter." (moved to ['rationale', 'slots', 'a-build-must-establish']): the matched clause drops the number(s) 8 (in '4 and 12 digits joined by hyphens') | the word(s) 'after' (in 'digits and hyphens')
- L2.43: Lossless failure: "No field relies on `format` alone while the validator runs without format assertion, and no format's checker package is silently missing." (moved to rationale): 'rationale' holds 50% of its content words; at least 80% needed
- L2.44: Lossless failure: "`version` checks: a semver claim that the `^\d+\.\d+\.\d+$` pattern does not keep (it accepts leading zeroes); a released version whose contents changed without a new `version`." (moved to ['a-build-must-establish', 'rationale']): ['a-build-must-establish', 'rationale'] holds 62% of its content words; at least 80% needed
- L2.45: Lossless failure: "Objects closed with `"additionalProperties": false` are closed for typo detection by choice; an object meant to be extended through `allOf`, if closed, is closed with `unevaluatedProperties` rather than `additionalProperties`, or the change says why." (moved to ['closed-objects-keep-an-extension-point', 'schema-closed-objects', 'rationale']): judged fail by independent judge (opus): Weakened: the old reviewer check required an allOf-extended closed object to use unevaluatedProperties or explain why, but the targets carry it only as a MAY; what-a-reviewer-looks-for (flags one extended with additionalProperties) and a-build-must-establish carry the check.
- L2.46: Lossless failure: "Checks the schema cannot make (path existence, paths climbing out with `..`, cycles, cross-file `source.id` resolution, one field compared with another) live in cookr's code and report every failure, not the first." (moved to ['rationale', 'how-to-keep-the-rules', 'a-build-must-establish']): ['rationale', 'how-to-keep-the-rules', 'a-build-must-establish'] holds 54% of its content words; at least 80% needed
- L2.47: Lossless failure: "The project rules hold: `type` is `"cookbook"`, the project fields are present, `structure` has a `description`, `structure.kind` is one of the four values, a library's tree is its arrangement, and code roots and dependencies live in `.cookr.json`, not `cookbook.json`." (moved to ['rationale', 'slots', 'a-build-must-establish']): ['rationale', 'slots', 'a-build-must-establish'] holds 50% of its content words; at least 80% needed

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `references.md` (Normative references, RFC 9562 line) and `artifact.json` `meta.references`: this round adds a link to RFC 4122 (`https://www.rfc-editor.org/rfc/rfc4122.html`) in both places. RFC 4122 is not among research.json `sources`, and no claim in research.json cites that page. The fact the line states, that RFC 9562 obsoletes RFC 4122, comes from RFC 9562's own page (claim `rfc9562-obsoletes-4122`). So the guideline lists a source no claim stands on. The author gave this same reason for dropping the Cargo "specifying dependencies" and "cargo package" links (disputes.md, L2.29). Those are the only two instances. Fix: remove `https://www.rfc-editor.org/rfc/rfc4122.html` from `artifact.json` `meta.references`, and in `references.md` keep "which obsoletes RFC 4122" as plain text with no link. That keeps the number L2.28 asked for, and `rfc9562-obsoletes-4122` carries the fact.

Disputes so far (disputes.md):

- L2.2: `cf-library-elements-consistent` was ruled unsupported and returned to the owner; no claim in research.json covers a library's `structural-elements` agreeing with its tree, so the rule and its build line are not restored.
- L2.5: "relative-path references (no leading `/`)" rested on rfc3986-relative-path-reference, which is not in research.json; rfc3986-relative-reference covers relative references only, so `schema-paths-are-strings` says relative references, and `relative-paths-stay-inside-the-cookbook` (rfc3986-remove-dot-segments, cwe22-path-checked-against-directory) keeps every path inside the cookbook.
- L2.6: `schema-structure-kind-enum` ("typed as the rule writes it") is replaced by `cf-structure-kind` (jsonschema-enum-keyword), whose value list is the team's `structure-kinds` slot; its build line lists the kinds with `enum`, which is all the cited claim covers.
- L2.7: `schema-depends-on-dot-paths` was ruled unsupported: no claim covers typing `depends-on` as an array of dot-path strings; `depends-on-items-unique` (jsonschema-uniqueitems) and `cf-no-circular-deps` keep what the research supports, and the examples say each entry names an element by its dot-path.
- L2.8: the old MUST list names rules ruled unsupported, slots or replaced (cf-rdid-format, cf-dependencies-in-cookr-config, cf-semver-fields, cf-structure-present, the cf-library-* and cf-code-root* rules, cf-spec-paths-valid, cf-source-domains, schema-format-const-2, schema-version-pattern's MUST, schema-structure-kind-enum, schema-depends-on-dot-paths); the MUST rules the research supports (cf-valid-json, manifest-is-utf8-without-bom, released-version-is-immutable, cf-no-circular-deps) are each kept, and "A review passes when it establishes every item above" closes the review bar.
- L2.20: carried except "as Cargo's packaging step checks a package by building it": no claim in research.json covers cargo package building a package, so the rationale does not credit Cargo with it.
- L2.27: carried except the library layout, source provenance and code roots (their rules cf-library-tree-is-arrangement, cf-library-tree-mirrors-code, cf-source-domains, cf-code-roots, cf-code-root-fields and cf-code-root-coverage are returned) and the two "only"s: npm-name-version-required says npm requires `name` and `version` to publish, not that it requires nothing else, so the rationale never says more than its claim.
- L2.29: carried except the Cargo "specifying dependencies" and "cargo package" links: no claim in research.json comes from either page, and the rationale may credit no source without a claim.
- L2.32: carried except "point at the exact file it names": it rested on cargo-path-must-point-to-folder, which is not in research.json; the rule keeps the dot-segment resolution and the inside-the-cookbook check its cited claims cover.
- L2.34: the content is carried in `cf-no-circular-deps` and the rationale; the old citations dependency-graph-is-a-dag, go-import-cycles-illegal and topological-order-needs-dag are not in research.json, so the rule cites graphlib-topological-order-requires-dag, graphlib-cycleerror-raised, bazel-dependency-graph-dag and cargo-resolver-no-cycles instead.
- L2.38: carried except "relative-path references (no leading `/`)", for the reason given at L2.5.
- L2.39: carried except the MAY on negative tests: schemastore-positive-negative-tests supports shipping both positive and negative tests at SHOULD, and the brief forbids keeping a rule below the strength its claims support, so negative tests are SHOULD with positive ones.
- L2.40: carried except "an existing markdown file" (cf-spec-paths-valid was replaced, and no claim requires a referenced file to exist) and "each `source.id` resolves in its cookbook's `index.json`" (cf-source-domains was ruled unsupported).
- L2.46: carried except "cross-file `source.id` resolution", which came from the unsupported cf-source-domains; the reviewer bullet keeps path existence, climbing out with `..`, cycles and one field compared with another.
- L2.47: the project rules it lists are slots or returned rules (`type` and the project fields are the team's settings, cf-structure-present and the library-tree rules are returned, `.cookr.json` code roots and dependencies came from returned cf-code-roots and cf-dependencies-in-cookr-config); what remains is carried by the reviewer bullets on identity and project fields, `type` and `structure.kind` outside the team's settings.
