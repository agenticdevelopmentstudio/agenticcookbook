# Routing: cookbook-formatting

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
