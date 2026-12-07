--- draft-2.md
+++ draft.md
@@ -30,6 +30,7 @@
   - https://www.ietf.org/archive/id/draft-ietf-jsonschema-json-schema-04.html
   - https://datatracker.ietf.org/doc/draft-ietf-jsonschema-json-schema/
   - https://www.rfc-editor.org/rfc/rfc9562.html
+  - https://www.rfc-editor.org/rfc/rfc4122.html
   - https://semver.org/
   - https://www.rfc-editor.org/rfc/rfc3986.html
   - https://www.rfc-editor.org/rfc/rfc3339.html
@@ -67,7 +68,7 @@
 
 # Cookbook Formatting
 
-A cookbook's `cookbook.json` is UTF-8 JSON with no byte order mark. It carries the identity fields the team names, an RFC 9562 UUID and a Semantic Versioning version, and once a version is released it is never changed. Its `depends-on` graph has no cycle, and its relative paths stay inside the cookbook. The manifest is checked against a JSON Schema that declares its dialect, anchors its patterns and is compiled strictly. Code then makes the checks a schema cannot, such as path resolution and cycle finding, and every error is reported, not only the first.
+A cookbook's `cookbook.json` is UTF-8 JSON with no byte order mark. It carries the identity fields the team names, an RFC 9562 UUID and a Semantic Versioning version, and once a version is released it is never changed. Its `depends-on` graph has no cycle, and its relative paths stay inside the cookbook. The manifest is checked against a JSON Schema that declares its dialect, anchors its patterns and is compiled strictly. The schema checks the shape; cookr's code checks what a schema cannot, such as paths that resolve and a `depends-on` graph without cycles, and reports every error it finds, not only the first.
 
 A manifest, its schema and the tools that check them conform to this guideline when they keep every MUST rule in `## Rules` and keep each SHOULD rule or record why they do not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.
 
@@ -91,7 +92,7 @@
 - **schema-rdid-pattern**: The schema SHOULD give `rdid` the team's `rdid-pattern`, a pattern anchored with `^` and `$` that admits no uppercase letter and only URL-safe characters, so every manifest's `rdid` matches it. (claims: npm-name-no-uppercase, npm-name-url-safe, understanding-anchor-patterns)
 - **cf-type-field**: A project cookbook's `type` SHOULD be the team's `manifest-type-value`, pinned in the schema with `const`. (claim: jsonschema-const-keyword)
 - **cf-required-project-fields**: A project cookbook's manifest SHOULD carry each field the team's `project-required-fields` setting names, each listed in the schema's `required`. (claims: npm-name-version-required, jsonschema-required-keyword)
-- **version-is-semver**: Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version, as Swift Package Manager and npm require of a package version: three numeric parts, as Cargo requires, each a non-negative integer with no leading zeroes, checked with a regular expression such as those semver.org suggests; the version MAY carry a pre-release suffix and build metadata. (claims: semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed, swiftpm-version-semver, npm-version-node-semver, cargo-version-three-numeric-parts, semver-suggested-regex)
+- **version-is-semver**: Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version, as Swift Package Manager and npm require of a package version: three numeric parts, as Cargo requires, each a non-negative integer with no leading zeroes (`1.2.3`, never `01.2.3`), checked with a regular expression such as those semver.org suggests; the version MAY carry a pre-release suffix and build metadata. (claims: semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed, swiftpm-version-semver, npm-version-node-semver, cargo-version-three-numeric-parts, semver-suggested-regex)
 - **schema-version-pattern**: The schema's pattern for `version` SHOULD reject a leading zero in any numeric part and SHOULD admit a pre-release suffix and build metadata, which an X.Y.Z-only pattern rejects. (claims: semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed)
 - **released-version-is-immutable**: Once a version of a cookbook is released, its contents MUST NOT be modified: any change is released under a new `version`, and a released name and version are never reused. (claims: semver-released-immutable, cargo-publish-permanent, npm-version-never-reused, npm-name-version-unique-identifier)
 
@@ -99,15 +100,15 @@
 
 - **cf-structure-kind**: When present, `structure.kind` SHOULD be one of the team's `structure-kinds`, which the schema lists with `enum`. (claim: jsonschema-enum-keyword)
 - **spec-paths-are-relative**: Every `spec` path in the structure tree SHOULD be a relative reference, resolved against the cookbook directory as npm resolves a manifest's file path against its package root. (claims: npm-main-relative-to-package-root, rfc3986-relative-reference)
-- **relative-paths-stay-inside-the-cookbook**: Every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`) SHOULD be canonicalized, its `.` and `..` segments resolved, and then checked to lie inside the cookbook directory, never outside it. (claims: rfc3986-remove-dot-segments, owasp-path-traversal, cwe22-canonicalize-path, cwe22-path-checked-against-directory)
-- **cf-no-circular-deps**: The `depends-on` entries in the structure tree MUST NOT form a cycle, direct or indirect: a complete build order exists only for an acyclic graph. (claims: graphlib-topological-order-requires-dag, graphlib-cycleerror-raised, bazel-dependency-graph-dag, cargo-resolver-no-cycles)
-- **depends-on-items-unique**: The schema MAY mark each `depends-on` array `"uniqueItems": true`, so a list that names the same element twice fails. (claim: jsonschema-uniqueitems)
+- **relative-paths-stay-inside-the-cookbook**: Every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`) SHOULD, once canonicalized with its `.` and `..` segments resolved, be checked to lie inside the cookbook directory, never climbing out of it. (claims: rfc3986-remove-dot-segments, owasp-path-traversal, cwe22-canonicalize-path, cwe22-path-checked-against-directory)
+- **cf-no-circular-deps**: The `depends-on` entries in the structure tree MUST NOT form circular dependencies, direct or indirect, so the `depends-on` graph has no cycle: a complete build order exists only for a graph without cycles. (claims: graphlib-topological-order-requires-dag, graphlib-cycleerror-raised, bazel-dependency-graph-dag, cargo-resolver-no-cycles)
+- **depends-on-items-unique**: The schema MAY mark each `depends-on` array so that, when marked, it carries `"uniqueItems": true`, and a list that names the same element twice fails. (claim: jsonschema-uniqueitems)
 
 ### Checking a manifest
 
 - **semantic-checks-in-code**: A check standard JSON Schema cannot express, such as comparing one field with another, finding a cycle in `depends-on` or finding whether a path resolves, SHOULD be made in the checking tool's code on the parsed manifest, not through a non-standard keyword such as Ajv's `$data`. (claims: jsonschema-no-core-keyword-loads-input, ajv-data-option, ajv-nonstandard-not-portable)
 - **report-every-error**: The checking tool SHOULD report every validation error in a manifest, not only the first, and SHOULD report a `depends-on` cycle by the nodes on it, the first and the last the same. (claims: python-jsonschema-iter-errors, ajv-all-errors-option, graphlib-cycle-first-last-same)
-- **enable-format-assertion**: Every field whose check rests on `format` SHOULD either be validated with format assertion turned on, through python-jsonschema with a format checker and the packages its formats need installed or Ajv with the ajv-formats plugin, or carry a `pattern` as well, since by default `format` asserts nothing and python-jsonschema passes a format whose checker package is missing. (claims: jsonschema-format-assertion-off-by-default, python-jsonschema-format-informational, python-jsonschema-missing-dependency-passes, ajv-no-formats-by-default, ajv-formats-uuid)
+- **enable-format-assertion**: Every field whose check rests on `format` SHOULD either be validated with format assertion turned on, through python-jsonschema with a format checker and the packages its formats need installed or Ajv with the ajv-formats plugin, which supplies `uuid`, `date` and `uri-reference`, or carry a `pattern` as well, since by default `format` asserts nothing and python-jsonschema passes a format whose checker package is missing. (claims: jsonschema-format-assertion-off-by-default, python-jsonschema-format-informational, python-jsonschema-missing-dependency-passes, ajv-no-formats-by-default, ajv-formats-uuid)
 
 ### The schema
 
@@ -115,15 +116,16 @@
 - **schema-has-stable-absolute-id**: The schema's root SHOULD carry an `$id` that is an absolute URI, and the schema for a new format version SHOULD be published beside the old one rather than over it, since a released version is not modified. (claims: jsonschema-root-id-absolute, semver-released-immutable)
 - **schema-patterns-are-anchored**: Every `pattern` in the schema SHOULD be anchored with `^` and `$`, since a pattern is not anchored implicitly. (claims: jsonschema-pattern-not-anchored, understanding-anchor-patterns)
 - **schema-id-uuid-pattern**: The schema SHOULD give `id` a string pattern, anchored with `^` and `$`, that matches the hyphenated hex form of a UUID, which still checks the value when `format` is only informational. (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored, python-jsonschema-format-informational)
-- **schema-source-id-pattern**: The schema SHOULD give `source.id` a string pattern, anchored with `^` and `$`, that matches a hyphenated hex UUID, optionally preceded by another and a slash (`<cookbook-uuid>/<artifact-uuid>`). (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored)
+- **schema-source-id-pattern**: The schema SHOULD give `source.id` a string pattern, anchored with `^` and `$`, that matches a hyphenated hex UUID, optionally after a cookbook UUID and a slash (`<cookbook-uuid>/<artifact-uuid>`). (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored)
 - **uuid-pattern-accepts-either-case**: Every UUID pattern in the schema SHOULD admit upper, lower and mixed case hex digits, since a UUID's hex letters may be in any case. (claims: rfc9562-case-insensitive-hex, rfc9562-hyphenated-hex-groups)
 - **schema-license-spdx**: A manifest's `license` SHOULD name its license in SPDX terms, using the SPDX License List's standard short identifiers, as npm's and Cargo's license fields do. (claims: spdx-standard-short-identifier, npm-license-spdx, cargo-license-spdx-expression)
 - **schema-date-format**: The schema SHOULD check `created` and `modified` as RFC 3339 full-dates (`YYYY-MM-DD`), the profile of ISO 8601 that JSON Schema's `"format": "date"` names, knowing that `"format": "date"` alone asserts nothing while format assertion is off. (claims: jsonschema-format-date-full-date, rfc3339-full-date-abnf, rfc3339-profile-iso8601, jsonschema-format-assertion-off-by-default)
 - **schema-closed-objects**: Where the schema closes an object with `"additionalProperties": false`, which forbids every undeclared member, it SHOULD do so to report a misspelt key rather than ignore it, a choice made for that object and not by reflex. (claims: cargo-warns-unused-keys, schemastore-no-blind-additionalproperties-false, understanding-additionalproperties-false)
-- **closed-objects-keep-an-extension-point**: The schema MAY leave the manifest an open member for other tools' data, which the checking tool neither reads nor rejects, as Cargo leaves its `package.metadata` table open, so a property a newer tool adds need not be an error; a closed object meant to be extended through `allOf` MAY be closed with `unevaluatedProperties`, which sees the properties its subschemas declare, where `additionalProperties` sees only those declared beside it. (claims: cargo-metadata-table-ignored, schemastore-new-properties-should-not-error, understanding-additionalproperties-same-subschema, understanding-unevaluatedproperties-subschemas, jsonschema-additionalproperties-adjacent, jsonschema-unevaluatedproperties-annotations)
-- **validate-the-schema-strictly**: The schema itself SHOULD be checked against its meta-schema and compiled strictly, so an unknown or misspelt keyword in it is an error, as Ajv's strict mode makes it by default, rather than an annotation that constrains nothing. (claims: ajv-strict-unknown-keywords-fail, ajv-strict-mode-purpose, jsonschema-unknown-keywords-annotations, python-jsonschema-check-schema, schemastore-strict-mode-quality)
-- **schema-paths-are-strings**: The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative references, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references. (claims: jsonschema-format-uri-reference, rfc3986-relative-reference, npm-main-relative-to-package-root)
-- **schema-has-positive-and-negative-tests**: The schema SHOULD be run against positive test manifests, which must validate, and negative ones, which must fail; the validator that runs them MAY itself be checked against the JSON Schema Test Suite. (claims: schemastore-positive-negative-tests, json-schema-test-suite-purpose)
+- **closed-objects-keep-an-extension-point**: The schema MAY leave the manifest an open member for other tools' data, which the checking tool neither reads nor rejects, as Cargo leaves its `package.metadata` table open, so a property a newer tool adds need not be an error. (claims: cargo-metadata-table-ignored, schemastore-new-properties-should-not-error)
+- **extended-objects-use-unevaluatedproperties**: A closed object meant to be extended through `allOf` SHOULD be closed with `unevaluatedProperties` rather than `additionalProperties`: `additionalProperties` sees only the properties declared beside it, so a closed object cannot be extended through `allOf`, while `unevaluatedProperties` sees the properties its subschemas declare. (claims: understanding-additionalproperties-same-subschema, understanding-unevaluatedproperties-subschemas, jsonschema-additionalproperties-adjacent, jsonschema-unevaluatedproperties-annotations)
+- **validate-the-schema-strictly**: The schema itself SHOULD be checked against its meta-schema and compiled strictly, so an unknown or misspelt keyword in it is an error, as Ajv's strict mode makes it by default, rather than an annotation that constrains nothing, as JSON Schema 2020-12 says unknown keywords should be treated. (claims: ajv-strict-unknown-keywords-fail, ajv-strict-mode-purpose, jsonschema-unknown-keywords-annotations, python-jsonschema-check-schema, schemastore-strict-mode-quality)
+- **schema-paths-are-strings**: The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative references, resolved against the cookbook directory as npm resolves a manifest's file path against its package root, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references. (claims: jsonschema-format-uri-reference, rfc3986-relative-reference, npm-main-relative-to-package-root)
+- **schema-has-positive-and-negative-tests**: The schema SHOULD ship with positive test manifests, which must validate, and negative ones, which must fail, every one run against the schema with a real JSON Schema validator such as python-jsonschema; the validator itself MAY be checked against the JSON Schema Test Suite. (claims: schemastore-positive-negative-tests, python-jsonschema-iter-errors, json-schema-test-suite-purpose)
 - **schema-association-declared**: A `cookbook.json` MAY name its schema with a top-level `$schema` member, which VS Code uses to associate the file with its schema; the other way is VS Code's `json.schemas` setting. (claims: vscode-schema-association, vscode-json-schemas-setting)
 - **guideline-generated-from-schema**: The schema rules of this guideline MAY be generated from the schema by a tool that writes documentation from JSON Schema, as Cloudflare generates its API documentation from the schemas that describe the API. (claim: cloudflare-docs-generated-from-schema)
 
@@ -201,6 +203,26 @@
 ## Examples
 
 This part is informative: the fragments below show the rules applied, and the values in them are this cookbook's team settings.
+
+The smallest manifest, a source cookbook's identity and nothing else, the team's `manifest-identity-fields` with a lower-case `id` (`cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `schema-rdid-pattern`):
+
+```json
+{
+  "format": 2,
+  "id": "8f14e45f-ceea-4e7a-9e3b-2c1d0a7b6f55",
+  "rdid": "adc"
+}
+```
+
+Versions against `version-is-semver`:
+
+| `version` | Semantic Versioning 2.0.0 |
+|---|---|
+| `1.2.3` | a normal version |
+| `01.2.3` | not a version: a leading zero, which `^\d+\.\d+\.\d+$` still accepts |
+| `1.2` | not a version: two numeric parts |
+
+A `depends-on` cycle, reported by its nodes (`report-every-error`, `cf-no-circular-deps`): an element `app.ui` that depends on `app.store`, which depends on `app.ui`, gives `['app.ui', 'app.store', 'app.ui']`. Each `depends-on` entry names an element by its dot-path.
 
 A manifest's identity, with the team's `manifest-identity-fields` and `manifest-format-version` settings:
 
@@ -242,37 +264,42 @@
 
 The `version` pattern rejects `01.2.3` and admits `1.0.0-beta` and `1.0.0+build`, which `^\d+\.\d+\.\d+$` gets the wrong way round (`schema-version-pattern`). It is a simplified form; semver.org publishes a stricter expression that also checks each pre-release identifier. The `created` member carries a `pattern` beside its `format`, so it is checked even when format assertion is off (`enable-format-assertion`).
 
+This cookbook's schema closes the top-level object, `context`, `structural-element`, `source`, `resource` and `context-entry` with `"additionalProperties": false`, each to report a misspelt key rather than ignore it (`schema-closed-objects`).
+
 ## What a reviewer looks for
 
 This part is informative: it lists what a review of a manifest, its schema and its checking tool looks for.
 
 - A manifest that is not JSON, is not UTF-8, begins with a byte order mark, or repeats a member name in an object
+- A checker that does not read the manifest as bytes, so that a byte order mark is refused, the text decoded as UTF-8, and a repeated member name caught before the schema sees the parsed object
 - A manifest checked by hand or by a script that is not a JSON Schema validator
 - An identity field, or a project field, from the team's settings that is missing from the manifest or from the schema's `required`
 - A `format` that is a string or a semver version, or that the schema does not pin to the team's `manifest-format-version`
 - An `id` cited against RFC 4122, or not in the hyphenated hex form; a UUID pattern that admits only one letter case; code that parses a UUID's fields or compares UUIDs case-sensitively
 - An `rdid`, `type` or `structure.kind` outside the team's settings
-- A `version` pattern that admits leading zeroes or rejects pre-release and build metadata
-- A released version whose contents were changed instead of a new version released
+- A `version` pattern that admits leading zeroes or rejects pre-release and build metadata, such as `^\d+\.\d+\.\d+$`, which does not keep the semver claim (it accepts leading zeroes)
+- A released version whose contents changed without a new `version`
 - A `spec` path not resolved against the cookbook directory, or a path that climbs out of the cookbook directory once its `..` segments are resolved
 - A `depends-on` cycle, direct or indirect
-- A check a schema cannot express made through a non-standard keyword, a checker that stops at the first error, or a cycle reported without its nodes
-- A `format` relied on with format assertion off and no `pattern` beside it
+- A check the schema cannot make (path existence, paths climbing out with `..`, cycles, one field compared with another) made through a non-standard keyword rather than in cookr's code, a checker that reports the first failure rather than every failure, or a cycle reported without its nodes
+- A field that relies on `format` alone while the validator runs without format assertion, or a format whose checker package is silently missing
 - A schema with no `$schema`, a dialect other than the team's, an `$id` that is not an absolute URI, or a new format version's schema published over the old one
-- An unanchored `pattern`
+- A `pattern` not anchored with `^` and `$`; a UUID pattern that does not match the 8-4-4-4-12 hex-and-dash form; an rdid pattern other than the team's `rdid-pattern`, which this cookbook's team sets to admit only lowercase letters, digits and hyphens after a leading letter
 - A `license` that is not an SPDX identifier, or `created` and `modified` not checked as full-dates
-- `"additionalProperties": false` added to an object without a reason, or a closed object extended through `allOf` with `additionalProperties`
-- A schema not checked against its meta-schema or not compiled strictly, or with no positive and negative test manifests
+- `"additionalProperties": false` added to an object without a reason, where objects are closed for typo detection by choice; an object meant to be extended through `allOf` closed with `additionalProperties` rather than `unevaluatedProperties`, with no reason given
+- A schema not checked against its meta-schema or not compiled strictly, or that does not ship positive and negative test manifests run with a real validator
 
 ## A complete review must establish
 
 This part is informative: it lists what a complete review covers.
 
 - Every MUST rule is kept, with no exception: `cf-valid-json`, `manifest-is-utf8-without-bom`, `released-version-is-immutable`, `cf-no-circular-deps`
-- Every SHOULD rule was checked, and is kept or the review says why not: `no-duplicate-member-names`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `uuid-compared-not-parsed`, `schema-rdid-pattern`, `cf-type-field`, `cf-required-project-fields`, `version-is-semver`, `schema-version-pattern`, `cf-structure-kind`, `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `semantic-checks-in-code`, `report-every-error`, `enable-format-assertion`, `schema-declares-dialect`, `schema-has-stable-absolute-id`, `schema-patterns-are-anchored`, `schema-id-uuid-pattern`, `schema-source-id-pattern`, `uuid-pattern-accepts-either-case`, `schema-license-spdx`, `schema-date-format`, `schema-closed-objects`, `validate-the-schema-strictly`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`
+- Every SHOULD rule was checked, and is kept or the review says why not: `no-duplicate-member-names`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `uuid-compared-not-parsed`, `schema-rdid-pattern`, `cf-type-field`, `cf-required-project-fields`, `version-is-semver`, `schema-version-pattern`, `cf-structure-kind`, `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `semantic-checks-in-code`, `report-every-error`, `enable-format-assertion`, `schema-declares-dialect`, `schema-has-stable-absolute-id`, `schema-patterns-are-anchored`, `schema-id-uuid-pattern`, `schema-source-id-pattern`, `uuid-pattern-accepts-either-case`, `schema-license-spdx`, `schema-date-format`, `schema-closed-objects`, `extended-objects-use-unevaluatedproperties`, `validate-the-schema-strictly`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`
 - Every MAY rule that is taken is kept as written: `depends-on-items-unique`, `closed-objects-keep-an-extension-point`, `schema-association-declared`, `guideline-generated-from-schema`
 - Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it: `manifest-identity-fields`, `manifest-format-version`, `rdid-pattern`, `manifest-type-value`, `project-required-fields`, `structure-kinds`, `schema-dialect`
 - Each finding names the rule it breaks
+
+A review passes when it establishes every item above.
 
 ## A build must establish
 
@@ -289,28 +316,29 @@
 - `cf-required-project-fields`: a project cookbook's manifest carries every field of the team's `project-required-fields`, each in the schema's `required`
 - `version-is-semver`: every `version` is a Semantic Versioning 2.0.0 version with no leading zeroes
 - `schema-version-pattern`: the schema's `version` pattern rejects leading zeroes and admits pre-release and build metadata
-- `released-version-is-immutable`: no released version's contents changed; each change has a new `version`
+- `released-version-is-immutable`: no released version's contents changed without a new `version`
 - `cf-structure-kind`: `structure.kind`, when present, is one of the team's `structure-kinds`, listed with `enum`
 - `spec-paths-are-relative`: every `spec` is a relative reference resolved against the cookbook directory
 - `relative-paths-stay-inside-the-cookbook`: every relative path, once canonicalized, lies inside the cookbook directory
-- `cf-no-circular-deps`: `depends-on` has no cycle, direct or indirect
-- `depends-on-items-unique`: where taken, each `depends-on` array is marked `"uniqueItems": true`
+- `cf-no-circular-deps`: the `depends-on` graph has no cycle, direct or indirect
+- `depends-on-items-unique`: where taken, `depends-on` carries `"uniqueItems": true`
 - `semantic-checks-in-code`: cross-field, path and cycle checks are made in code, with no non-standard schema keyword
 - `report-every-error`: the checker reports every validation error, and a cycle by its nodes, first and last the same
-- `enable-format-assertion`: every `format` field is checked with format assertion on or carries a `pattern` too
+- `enable-format-assertion`: no field relies on `format` alone without format assertion on, as it is while the validator runs without format assertion, and no format's checker package is silently missing; each `format` field is checked with format assertion on or carries a `pattern` too
 - `schema-declares-dialect`: the schema's root declares the team's `schema-dialect` with `$schema`
 - `schema-has-stable-absolute-id`: the schema's root `$id` is an absolute URI, and a new format version's schema sits beside the old one
 - `schema-patterns-are-anchored`: every `pattern` in the schema starts with `^` and ends with `$`
 - `schema-id-uuid-pattern`: the schema gives `id` an anchored hyphenated hex UUID pattern
-- `schema-source-id-pattern`: the schema gives `source.id` an anchored UUID pattern, optionally `<cookbook-uuid>/` first
+- `schema-source-id-pattern`: `source.id` has an anchored pattern for a UUID, optionally after a cookbook UUID and a slash
 - `uuid-pattern-accepts-either-case`: every UUID pattern admits upper, lower and mixed case hex
 - `schema-license-spdx`: `license` is an SPDX standard short identifier
 - `schema-date-format`: the schema checks `created` and `modified` as RFC 3339 full-dates
 - `schema-closed-objects`: each `"additionalProperties": false` in the schema has a stated reason
-- `closed-objects-keep-an-extension-point`: where taken, the manifest has an open member for other tools, and a closed object extended through `allOf` uses `unevaluatedProperties`
+- `closed-objects-keep-an-extension-point`: where taken, the manifest has an open member for other tools
+- `extended-objects-use-unevaluatedproperties`: a closed object extended through `allOf` is closed with `unevaluatedProperties`, not `additionalProperties`
 - `validate-the-schema-strictly`: the schema passes its meta-schema and compiles in strict mode
-- `schema-paths-are-strings`: `spec` and each `path` are typed as strings holding relative references
-- `schema-has-positive-and-negative-tests`: the schema validates its positive test manifests and fails its negative ones
+- `schema-paths-are-strings`: `spec` and each `path` are typed as strings holding relative references, resolved against the cookbook directory
+- `schema-has-positive-and-negative-tests`: the schema ships positive and negative test manifests, and a real validator passes the positive ones and fails the negative ones
 - `schema-association-declared`: where taken, `cookbook.json` names its schema with `$schema`
 - `guideline-generated-from-schema`: where taken, the schema rules are generated from the schema
 
@@ -318,24 +346,25 @@
 
 This part is informative: it gives the reasons and sources behind the rules.
 
-- `cf-valid-json`, `manifest-is-utf8-without-bom`: RFC 8259 says a JSON parser MUST accept every text that conforms to the JSON grammar, that JSON exchanged outside a closed ecosystem MUST be UTF-8, and that implementations MUST NOT add a byte order mark; JSON Schema is defined only over JSON documents. These are requirements of a standard, so both rules are MUST.
-- `no-duplicate-member-names`: RFC 8259 says member names SHOULD be unique and that a receiver of repeated names behaves unpredictably, so the rule is a SHOULD.
-- `cf-schema-valid`: python-jsonschema yields every error, Ajv's strict mode exists to stop silently ignored mistakes, and SchemaStore checks every schema against its tests. These show the practice of validating with a real validator; none requires a manifest to validate against its schema, so the rule is a SHOULD.
-- `cf-required-identity-fields`, `cf-required-project-fields`, `cf-type-field`, `cf-structure-kind`, `schema-rdid-pattern`: npm requires a package's identity fields, and JSON Schema's `required`, `const` and `enum` keywords make named members mandatory, pin one value or hold a list. A declared property is optional unless `required` names it. npm keeps a package name lowercase and URL-safe because it becomes part of URLs, command lines and folder names. Which fields, values and kinds a manifest uses is the schema author's choice, and no source requires them of a cookbook manifest, so each is a slot, and the rules that name them are SHOULD.
+- `cf-valid-json`, `manifest-is-utf8-without-bom`: RFC 8259 says a JSON parser MUST accept every text that conforms to the JSON grammar, that JSON exchanged outside a closed ecosystem MUST be UTF-8, and that implementations MUST NOT add a byte order mark; JSON Schema is defined only over JSON documents. A cookbook that fails JSON parsing cannot be processed by any tooling, and JSON Schema is defined over JSON documents, so parsing comes first. JSON exchanged between systems outside a closed ecosystem must be UTF-8 with no byte order mark; a shared cookbook leaves the repository it was written in, so it is not a closed ecosystem. These are requirements of a standard, so both rules are MUST.
+- `no-duplicate-member-names`: RFC 8259 says member names SHOULD be unique and that a receiver of repeated names behaves unpredictably, so the rule is a SHOULD. A parser that keeps one of two repeated members hands only that one on, so a schema validator sees only the member its parser kept; the repeat is caught while the manifest is read, before the schema sees the parsed object.
+- `cf-schema-valid`: python-jsonschema yields every error, Ajv's strict mode exists to stop silently ignored mistakes, and SchemaStore checks every schema against its tests. These show the practice of validating with a real validator. Schema validation catches structural errors (missing fields, wrong types, unknown properties) before any semantic checks run. None requires a manifest to validate against its schema, so the rule is a SHOULD.
+- `cf-required-identity-fields`, `cf-required-project-fields`, `cf-type-field`, `cf-structure-kind`, `schema-rdid-pattern`: The `type` value, the project fields, `structure` and the `kind` values are this cookbook's own design; no outside source requires them, and npm, for one, requires `name` and `version` to publish a package. npm requires a package's identity fields, and JSON Schema's `required`, `const` and `enum` keywords make named members mandatory, pin one value or hold a list. A declared property is optional unless `required` names it. npm keeps a package name lowercase and URL-safe because it becomes part of URLs, command lines and folder names. The smallest manifest, a source cookbook's, holds its identity fields and nothing else. Which fields, values and kinds a manifest uses is the schema author's choice, and no source requires them of a cookbook manifest, so each is a slot, and the rules that name them are SHOULD.
 - `cf-format-is-integer`: npm marks its lockfile format with an integer version kept apart from any package's semver version, and `const` pins one value. This is a practice, not a requirement, so the rule is SHOULD, and the value is the `manifest-format-version` slot.
 - `cf-uuid-format`, `uuid-compared-not-parsed`, `uuid-pattern-accepts-either-case`, `schema-id-uuid-pattern`, `schema-source-id-pattern`: RFC 9562 obsoletes RFC 4122 and writes a UUID as hex groups of 8, 4, 4, 4 and 12 digits joined by hyphens, with letters in any case; it asks that UUIDs be treated as opaquely as possible and not parsed unnecessarily. No source requires a manifest's `id` to be a UUID, so `cf-uuid-format` is a SHOULD. JSON Schema patterns are not anchored implicitly, and a pattern still checks a UUID when `format` is informational.
 - `version-is-semver`, `schema-version-pattern`: Semantic Versioning makes a normal version X.Y.Z with no leading zeroes and allows pre-release and build metadata, which `^\d+\.\d+\.\d+$` gets wrong both ways. Swift Package Manager and npm require a semver version, Cargo requires three numeric parts, and semver.org suggests regular expressions for checking one. Requiring a cookbook version to be semver is a choice those tools make for packages, not a requirement on a manifest, so both rules are SHOULD.
 - `released-version-is-immutable`, `schema-has-stable-absolute-id`: Semantic Versioning says a released version's contents MUST NOT be modified, crates.io never lets a version be overwritten, and npm never reuses a name and version, which together identify a package. That is a requirement, so the rule is a MUST. JSON Schema says a root SHOULD carry an absolute-URI `$id`. No source says a new format version's schema is published beside the old one; that half rests on release immutability by analogy, and both halves are SHOULD.
-- `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `schema-paths-are-strings`: npm resolves a manifest's file path relative to its package root, and RFC 3986 resolves a relative reference against a base and removes its dot segments. A path that reaches outside its intended directory is the path traversal attack, and CWE-22's mitigation is to canonicalize the path and check it against the directory. `uri-reference` is the format that accepts relative references. npm states its path rule at "should" strength, and no source requires a referenced file to exist, so the rules are SHOULD, with MAY for the format.
-- `cf-no-circular-deps`, `report-every-error`: A complete topological order exists only for a directed acyclic graph, Bazel describes the depends-upon relation as one, Cargo's resolver allows no cycle, and Python's graphlib raises `CycleError` with the cycle's nodes, the first and last the same. A cyclic graph has no build order, so the cycle rule is a MUST. python-jsonschema yields every error and Ajv stops at the first unless `allErrors` is set, so reporting every error is a SHOULD.
-- `semantic-checks-in-code`: No keyword of JSON Schema's standard vocabularies loads other input data; Ajv compares fields only through its `$data` option and calls non-standard keywords not portable. The rule is a SHOULD.
-- `enable-format-assertion`, `schema-date-format`: JSON Schema's format assertion is off by default, python-jsonschema treats `format` as informational without a checker and passes a format whose checker package is missing, and Ajv ships without formats until ajv-formats adds them, `uuid` among them. RFC 3339 is a profile of ISO 8601 whose full-date is `YYYY-MM-DD`, and JSON Schema's `date` format names it. Both rules are SHOULD.
+- `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `schema-paths-are-strings`: npm resolves a manifest's file path relative to its package root, and RFC 3986 resolves a relative reference against a base and removes its dot segments. Broken spec paths mean the agent cannot find the spec to implement, and a path's `..` segments can carry it outside the cookbook unless it is checked. A path that reaches outside its intended directory is the path traversal attack, and CWE-22's mitigation is to canonicalize the path and check it against the directory. `uri-reference` is the format that accepts relative references. npm states its path rule at "should" strength, and no source requires a referenced file to exist, so the rules are SHOULD, with MAY for the format.
+- `cf-no-circular-deps`, `report-every-error`: A complete topological order exists only for a directed acyclic graph, Bazel describes the depends-upon relation as one, Cargo's resolver allows no cycle, and Python's graphlib raises `CycleError` with the cycle's nodes, the first and last the same. Circular dependencies make build ordering impossible: a complete build order exists only for a graph without cycles, so the cycle rule is a MUST. A validator that stops at the first error makes the author fix a manifest one error at a time; python-jsonschema yields every error, and graphlib names the cycle it finds. Ajv stops at the first error unless `allErrors` is set, so reporting every error is a SHOULD.
+- `semantic-checks-in-code`: The schema cannot make every check: standard JSON Schema has no way to compare one field with another, to look at the file system, or to read another file, so those checks run in code. No keyword of JSON Schema's standard vocabularies loads other input data; Ajv compares fields only through its `$data` option and calls non-standard keywords not portable. The rule is a SHOULD.
+- `enable-format-assertion`, `schema-date-format`: `format` is an annotation unless the validator asserts it: the 2020-12 format-annotation vocabulary requires format evaluation to be off by default, python-jsonschema checks formats only with a format checker hooked in, and Ajv ships without the specification's formats. JSON Schema's format assertion is off by default, python-jsonschema treats `format` as informational without a checker and passes a format whose checker package is missing, and Ajv ships without formats until ajv-formats adds them, supplying `uuid`, `date` and `uri-reference`. RFC 3339 is a profile of ISO 8601 whose full-date is `YYYY-MM-DD`, and JSON Schema's `date` format names it. Both rules are SHOULD.
 - `schema-declares-dialect`: JSON Schema says a root SHOULD use `$schema`, and its organisation recommends declaring it. SchemaStore recommends draft-07, VS Code supports 2020-12 only in part, and 2020-12's IETF successor is still an Internet-Draft, work in progress not to be used as reference material. The sources support declaring a dialect but fix none, so the dialect is the `schema-dialect` slot, and the rule is a SHOULD.
 - `schema-patterns-are-anchored`: A JSON Schema `pattern` is not anchored implicitly, and the JSON Schema organisation advises surrounding a pattern with `^` and `$`. The rule is a SHOULD.
 - `schema-license-spdx`: npm asks for an SPDX identifier, crates.io reads `license` as an SPDX expression, and the SPDX License List gives each license a standard short identifier. The rule is a SHOULD.
-- `schema-closed-objects`, `closed-objects-keep-an-extension-point`: Cargo warns about unused manifest keys to catch typos, and `"additionalProperties": false` forbids every undeclared member, but SchemaStore says not to add it blindly and that a property a newer tool adds should not error. Cargo leaves `package.metadata` open. `additionalProperties` sees only the properties declared beside it, while `unevaluatedProperties` sees those its subschemas declare. Closing is a SHOULD, and keeping an open member is a MAY.
-- `validate-the-schema-strictly`: JSON Schema treats an unknown keyword as an annotation, so a misspelt keyword constrains nothing. Ajv's strict mode refuses an unknown keyword to stop silently ignored mistakes, python-jsonschema checks a schema against its meta-schema, and SchemaStore says fixing strict-mode errors improves a schema. The rule is a SHOULD.
-- `schema-has-positive-and-negative-tests`, `depends-on-items-unique`: SchemaStore checks every schema against positive and negative tests, and the JSON Schema Test Suite exists to check a validator; `uniqueItems` fails a repeated element. Testing the schema is a SHOULD, and testing the validator and marking items unique are MAY.
+- `schema-closed-objects`, `closed-objects-keep-an-extension-point`: Cargo warns about unused manifest keys to catch typos, and `"additionalProperties": false` forbids every undeclared member, but SchemaStore says not to add it blindly and that a property a newer tool adds should not error. Cargo leaves `package.metadata` open. Closing is a SHOULD, and keeping an open member is a MAY.
+- `extended-objects-use-unevaluatedproperties`: `additionalProperties` sees only the properties declared beside it, so a closed object cannot be extended through `allOf`; `unevaluatedProperties` can, since it sees those its subschemas declare. Extending a closed object through `allOf` fails otherwise, so the rule is a SHOULD.
+- `validate-the-schema-strictly`: JSON Schema 2020-12 says unknown keywords should be treated as annotations, so a misspelt keyword in the schema constrains nothing unless the schema is compiled strictly. Ajv's strict mode refuses an unknown keyword to stop silently ignored mistakes, python-jsonschema checks a schema against its meta-schema, and SchemaStore says fixing strict-mode errors improves a schema. The rule is a SHOULD.
+- `schema-has-positive-and-negative-tests`, `depends-on-items-unique`: SchemaStore checks every schema against positive test files that must validate and negative ones that must fail, and the JSON Schema Test Suite exists to check a validator; `uniqueItems` fails a repeated element. Testing the schema is a SHOULD, and testing the validator and marking items unique are MAY.
 - `schema-association-declared`, `guideline-generated-from-schema`: VS Code associates a JSON file with its schema through a `$schema` member or its `json.schemas` setting, and Cloudflare generates its API documentation from its schemas. Each is one tool's or one vendor's practice, so both rules are MAY.
 
 ## References
@@ -345,7 +374,7 @@
 ### Normative references
 
 - [RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html) (IETF)
-- [RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html) (IETF)
+- [RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html) (IETF), which obsoletes [RFC 4122](https://www.rfc-editor.org/rfc/rfc4122.html)
 - [Semantic Versioning 2.0.0](https://semver.org/) (semver.org)
 - [RFC 3339: Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.html) (IETF)
 - [RFC 3986: Uniform Resource Identifier (URI): Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html) (IETF)
