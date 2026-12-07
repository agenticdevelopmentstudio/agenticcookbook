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
