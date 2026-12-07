---
id: 4c7be774-12c6-4bf0-a9ee-82e8633610dc
title: "Cookbook Formatting"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-21
modified: 2026-11-22
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Rules for cookbook.json and its schema: UTF-8 JSON, the team's identity fields, UUIDs, semver, an acyclic depends-on."
platforms: []
tags:
  - cookbook
  - manifest
  - json-schema
  - validation
depends-on: []
related:
  - 2c5ee8e0-9da5-4b44-9f87-51962abe76ab
  - 99eb40d3-98a6-4213-9fee-f8a62694dba4
  - 456f23bd-4523-47e8-9541-073ac046f2ad
  - 0eab597e-13c6-4678-ac9f-4384d1aec25d
references:
  - https://www.rfc-editor.org/rfc/rfc8259.html
  - https://json-schema.org/draft/2020-12/json-schema-core
  - https://json-schema.org/draft/2020-12/json-schema-validation
  - https://www.ietf.org/archive/id/draft-ietf-jsonschema-json-schema-04.html
  - https://datatracker.ietf.org/doc/draft-ietf-jsonschema-json-schema/
  - https://www.rfc-editor.org/rfc/rfc9562.html
  - https://semver.org/
  - https://www.rfc-editor.org/rfc/rfc3986.html
  - https://www.rfc-editor.org/rfc/rfc3339.html
  - https://spdx.org/licenses/
  - https://developer.apple.com/documentation/packagedescription/version
  - https://code.visualstudio.com/docs/languages/json
  - https://python-jsonschema.readthedocs.io/en/stable/validate/
  - https://ajv.js.org/strict-mode.html
  - https://ajv.js.org/guide/formats.html
  - https://ajv.js.org/options.html
  - https://ajv.js.org/guide/combining-schemas.html
  - https://docs.npmjs.com/cli/v10/configuring-npm/package-json
  - https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json
  - https://docs.npmjs.com/policies/unpublish
  - https://doc.rust-lang.org/cargo/reference/manifest.html
  - https://doc.rust-lang.org/cargo/reference/publishing.html
  - https://doc.rust-lang.org/cargo/reference/resolver.html
  - https://docs.python.org/3/library/graphlib.html
  - https://bazel.build/concepts/dependencies
  - https://github.com/json-schema-org/JSON-Schema-Test-Suite
  - https://github.com/SchemaStore/schemastore/blob/master/CONTRIBUTING.md
  - https://json-schema.org/understanding-json-schema/reference/schema
  - https://json-schema.org/understanding-json-schema/reference/object
  - https://json-schema.org/understanding-json-schema/reference/string
  - https://blog.cloudflare.com/cloudflares-json-powered-documentation-generator/
  - https://community.owasp.org/attacks/Path_Traversal
  - https://cwe.mitre.org/data/definitions/22.html
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-22"
triggers:
  - recipe-authoring
  - artifact-authoring
  - configuration
---

# Cookbook Formatting

A cookbook's `cookbook.json` is UTF-8 JSON with no byte order mark. It carries the identity fields the team names, an RFC 9562 UUID and a Semantic Versioning version, and once a version is released it is never changed. Its `depends-on` graph has no cycle, and its relative paths stay inside the cookbook. The manifest is checked against a JSON Schema that declares its dialect, anchors its patterns and is compiled strictly. The schema checks the shape; cookr's code checks what a schema cannot, such as paths that resolve and a `depends-on` graph without cycles, and reports every error it finds, not only the first.

A manifest, its schema and the tools that check them conform to this guideline when they keep every MUST rule in `## Rules` and keep each SHOULD rule or record why they do not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers the format of a cookbook manifest (`cookbook/cookbook.json` or a project cookbook's `cookbook.json`), the JSON Schema that describes it (`references/cookbook.schema.json`) and the checks a tool such as cookr makes on the two. How a guideline is laid out belongs to [adc.guideline.cookbook.authoring.guideline-formatting](cookbook:99eb40d3-98a6-4213-9fee-f8a62694dba4), and who owns a rule, what earns its strength and how a slot is set belong to [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d). The frontmatter of an artifact, as distinct from a manifest, is described in `guide/introduction/conventions.md`.

## Rules

### The file

- **cf-valid-json**: `cookbook.json` MUST be JSON text that conforms to the JSON grammar, which every conforming JSON parser accepts and over which JSON Schema is defined. (claims: rfc8259-parser-accepts-grammar, jsonschema-defined-over-json)
- **manifest-is-utf8-without-bom**: `cookbook.json` MUST be encoded in UTF-8 and MUST NOT begin with a byte order mark. (claims: rfc8259-utf8-required, rfc8259-no-bom)
- **no-duplicate-member-names**: The member names within each object of `cookbook.json` SHOULD be unique, since software that receives an object with repeated names behaves unpredictably. (claims: rfc8259-names-should-be-unique, rfc8259-duplicate-names-unpredictable)
- **cf-schema-valid**: `cookbook.json` SHOULD validate against the cookbook's schema, checked with a real JSON Schema validator such as python-jsonschema or Ajv, the way SchemaStore checks every schema against its test files. (claims: python-jsonschema-iter-errors, ajv-strict-mode-purpose, schemastore-positive-negative-tests)

### Identity and version

- **cf-required-identity-fields**: Every manifest SHOULD carry each field the team's `manifest-identity-fields` setting names, and the schema SHOULD list each of them in its top-level `required`, because a declared property is optional unless `required` names it, so the smallest manifest, a source cookbook's, holds its identity fields and nothing else. (claims: npm-name-version-required, jsonschema-required-keyword, understanding-properties-not-required-by-default)
- **cf-format-is-integer**: The manifest's format version, `format`, SHOULD be an integer kept apart from the cookbook's semver `version`, set to the team's `manifest-format-version` and pinned in the schema with `const`. (claims: npm-lockfileversion-integer, jsonschema-const-keyword)
- **cf-uuid-format**: The manifest's `id` SHOULD be a UUID as RFC 9562 defines it, the RFC that obsoletes RFC 4122, written in its string form: groups of 8, 4, 4, 4 and 12 hex digits joined by single hyphens. (claims: rfc9562-obsoletes-4122, rfc9562-hyphenated-hex-groups)
- **uuid-compared-not-parsed**: Tools SHOULD treat the `id` and every `source.id` UUID as opaque: compare them without regard to the case of their hex letters, and not parse their fields for meaning. (claims: rfc9562-treat-uuids-opaquely, rfc9562-avoid-parsing-uuids, rfc9562-case-insensitive-hex)
- **schema-rdid-pattern**: The schema SHOULD give `rdid` the team's `rdid-pattern`, a pattern anchored with `^` and `$` that admits no uppercase letter and only URL-safe characters, so every manifest's `rdid` matches it. (claims: npm-name-no-uppercase, npm-name-url-safe, understanding-anchor-patterns)
- **cf-type-field**: A project cookbook's `type` SHOULD be the team's `manifest-type-value`, pinned in the schema with `const`. (claim: jsonschema-const-keyword)
- **cf-required-project-fields**: A project cookbook's manifest SHOULD carry each field the team's `project-required-fields` setting names, each listed in the schema's `required`. (claims: npm-name-version-required, jsonschema-required-keyword)
- **version-is-semver**: Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version, as Swift Package Manager and npm require of a package version: three numeric parts, as Cargo requires, each a non-negative integer with no leading zeroes (`1.2.3`, never `01.2.3`), checked with a regular expression such as those semver.org suggests; the version MAY carry a pre-release suffix and build metadata. (claims: semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed, swiftpm-version-semver, npm-version-node-semver, cargo-version-three-numeric-parts, semver-suggested-regex)
- **schema-version-pattern**: The schema's pattern for `version` SHOULD reject a leading zero in any numeric part and SHOULD admit a pre-release suffix and build metadata, which an X.Y.Z-only pattern rejects. (claims: semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed)
- **released-version-is-immutable**: Once a version of a cookbook is released, its contents MUST NOT be modified: any change is released under a new `version`, and a released name and version are never reused. (claims: semver-released-immutable, cargo-publish-permanent, npm-version-never-reused, npm-name-version-unique-identifier)

### Structure, paths and dependencies

- **cf-structure-kind**: When present, `structure.kind` SHOULD be one of the team's `structure-kinds`, which the schema lists with `enum`. (claim: jsonschema-enum-keyword)
- **spec-paths-are-relative**: Every `spec` path in the structure tree SHOULD be a relative reference, resolved against the cookbook directory as npm resolves a manifest's file path against its package root. (claims: npm-main-relative-to-package-root, rfc3986-relative-reference)
- **relative-paths-stay-inside-the-cookbook**: Every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`) SHOULD, once canonicalized with its `.` and `..` segments resolved, be checked to lie inside the cookbook directory, never climbing out of it. (claims: rfc3986-remove-dot-segments, owasp-path-traversal, cwe22-canonicalize-path, cwe22-path-checked-against-directory)
- **cf-no-circular-deps**: The `depends-on` entries in the structure tree MUST NOT form circular dependencies, direct or indirect, so the `depends-on` graph has no cycle: a complete build order exists only for a graph without cycles. (claims: graphlib-topological-order-requires-dag, graphlib-cycleerror-raised, bazel-dependency-graph-dag, cargo-resolver-no-cycles)
- **depends-on-items-unique**: The schema MAY mark each `depends-on` array so that, when marked, it carries `"uniqueItems": true`, and a list that names the same element twice fails. (claim: jsonschema-uniqueitems)

### Checking a manifest

- **semantic-checks-in-code**: A check standard JSON Schema cannot express, such as comparing one field with another, finding a cycle in `depends-on` or finding whether a path resolves, SHOULD be made in the checking tool's code on the parsed manifest, not through a non-standard keyword such as Ajv's `$data`. (claims: jsonschema-no-core-keyword-loads-input, ajv-data-option, ajv-nonstandard-not-portable)
- **report-every-error**: The checking tool SHOULD report every validation error in a manifest, not only the first, and SHOULD report a `depends-on` cycle by the nodes on it, the first and the last the same. In Python, a checking tool built with python-jsonschema and the standard library's `graphlib` does both: python-jsonschema yields every validation error, and `graphlib` reports a cycle by its nodes. (claims: python-jsonschema-iter-errors, ajv-all-errors-option, graphlib-cycle-first-last-same)
- **enable-format-assertion**: Every field whose check rests on `format` SHOULD either be validated with format assertion turned on, through python-jsonschema with a format checker and the packages its formats need installed or Ajv with the ajv-formats plugin, which supplies `uuid`, `date` and `uri-reference`, or carry a `pattern` as well, since by default `format` asserts nothing and python-jsonschema passes a format whose checker package is missing. (claims: jsonschema-format-assertion-off-by-default, python-jsonschema-format-informational, python-jsonschema-missing-dependency-passes, ajv-no-formats-by-default, ajv-formats-uuid)

### The schema

- **schema-declares-dialect**: The schema's root SHOULD declare, with `$schema`, the dialect the team's `schema-dialect` setting names, chosen knowing that editors such as VS Code support 2020-12 only in part, that SchemaStore recommends draft-07 for that reason, and that 2020-12's IETF successor is still a draft not to be used as reference material. (claims: jsonschema-schema-keyword-in-root, understanding-recommends-schema-keyword, vscode-limited-2020-12, schemastore-recommends-draft-07, ietf-jsonschema-draft-active, ietf-draft-not-reference-material)
- **schema-has-stable-absolute-id**: The schema's root SHOULD carry an `$id` that is an absolute URI, and the schema for a new format version SHOULD be published beside the old one rather than over it, since a released version is not modified. (claims: jsonschema-root-id-absolute, semver-released-immutable)
- **schema-patterns-are-anchored**: Every `pattern` in the schema SHOULD be anchored with `^` and `$`, since a pattern is not anchored implicitly. (claims: jsonschema-pattern-not-anchored, understanding-anchor-patterns)
- **schema-id-uuid-pattern**: The schema SHOULD give `id` a string pattern, anchored with `^` and `$`, that matches the hyphenated hex form of a UUID, which still checks the value when `format` is only informational. (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored, python-jsonschema-format-informational)
- **schema-source-id-pattern**: The schema SHOULD give `source.id` a string pattern, anchored with `^` and `$`, that matches a hyphenated hex UUID, optionally after a cookbook UUID and a slash (`<cookbook-uuid>/<artifact-uuid>`). (claims: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored)
- **uuid-pattern-accepts-either-case**: Every UUID pattern in the schema SHOULD admit upper, lower and mixed case hex digits, since a UUID's hex letters may be in any case. (claims: rfc9562-case-insensitive-hex, rfc9562-hyphenated-hex-groups)
- **schema-license-spdx**: A manifest's `license` SHOULD name its license in SPDX terms, using the SPDX License List's standard short identifiers, as npm's and Cargo's license fields do. (claims: spdx-standard-short-identifier, npm-license-spdx, cargo-license-spdx-expression)
- **schema-date-format**: The schema SHOULD check `created` and `modified` as RFC 3339 full-dates (`YYYY-MM-DD`), the profile of ISO 8601 that JSON Schema's `"format": "date"` names, knowing that `"format": "date"` alone asserts nothing while format assertion is off. (claims: jsonschema-format-date-full-date, rfc3339-full-date-abnf, rfc3339-profile-iso8601, jsonschema-format-assertion-off-by-default)
- **schema-closed-objects**: Where the schema closes an object with `"additionalProperties": false`, which forbids every undeclared member, it SHOULD do so to report a misspelt key rather than ignore it, a choice made for that object and not by reflex. (claims: cargo-warns-unused-keys, schemastore-no-blind-additionalproperties-false, understanding-additionalproperties-false)
- **closed-objects-keep-an-extension-point**: The schema MAY leave the manifest an open member for other tools' data, which the checking tool neither reads nor rejects, as Cargo leaves its `package.metadata` table open, so a property a newer tool adds need not be an error. (claims: cargo-metadata-table-ignored, schemastore-new-properties-should-not-error)
- **extended-objects-use-unevaluatedproperties**: A closed object meant to be extended through `allOf` MAY be closed with `unevaluatedProperties` rather than `additionalProperties`: `additionalProperties` sees only the properties declared beside it, so a closed object cannot be extended through `allOf`, while `unevaluatedProperties` sees the properties its subschemas declare. (claims: understanding-additionalproperties-same-subschema, understanding-unevaluatedproperties-subschemas, jsonschema-additionalproperties-adjacent, jsonschema-unevaluatedproperties-annotations)
- **validate-the-schema-strictly**: The schema itself SHOULD be checked against its meta-schema and compiled strictly, so an unknown or misspelt keyword in it is an error, as Ajv's strict mode makes it by default, rather than an annotation that constrains nothing, as JSON Schema 2020-12 says unknown keywords should be treated. (claims: ajv-strict-unknown-keywords-fail, ajv-strict-mode-purpose, jsonschema-unknown-keywords-annotations, python-jsonschema-check-schema, schemastore-strict-mode-quality)
- **schema-paths-are-strings**: The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative references, resolved against the cookbook directory as npm resolves a manifest's file path against its package root, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references. (claims: jsonschema-format-uri-reference, rfc3986-relative-reference, npm-main-relative-to-package-root)
- **schema-has-positive-and-negative-tests**: The schema SHOULD ship with positive test manifests, which must validate, and MAY ship negative ones, which must fail, every one run against the schema with a real JSON Schema validator such as python-jsonschema; the validator itself MAY be checked against the JSON Schema Test Suite. (claims: schemastore-positive-negative-tests, python-jsonschema-iter-errors, json-schema-test-suite-purpose)
- **schema-association-declared**: A `cookbook.json` MAY name its schema with a top-level `$schema` member, which VS Code uses to associate the file with its schema; the other way is VS Code's `json.schemas` setting. (claims: vscode-schema-association, vscode-json-schemas-setting)
- **guideline-generated-from-schema**: The schema rules of this guideline MAY be generated from the schema by a tool that writes documentation from JSON Schema, as Cloudflare generates its API documentation from the schemas that describe the API. (claim: cloudflare-docs-generated-from-schema)

## Slots

- `manifest-identity-fields`: the fields every manifest carries and the schema lists in its top-level `required`; it takes a list of member names.
- `manifest-format-version`: the integer the manifest's `format` member holds and the schema pins with `const`; it takes one whole number.
- `rdid-pattern`: the pattern a manifest's `rdid` matches; it takes an anchored regular expression that admits no uppercase letter and only URL-safe characters.
- `manifest-type-value`: the value a project cookbook's `type` member holds, which tells its manifest apart from other JSON files; it takes one string.
- `project-required-fields`: the fields a project cookbook's manifest carries beyond its identity fields; it takes a list of member names.
- `structure-kinds`: the values `structure.kind` may take, each naming what the cookbook assembles; it takes a list of strings.
- `schema-dialect`: the JSON Schema dialect the schema declares with `$schema`; it takes one dialect URI, such as draft-07 or 2020-12.

## How to keep the rules

This part is informative: it shows one way to check a manifest and its schema so the rules are kept.

Check a manifest in this order; each step assumes the one before it passed.

1. **Read the bytes.** Refuse a file that begins with the UTF-8 byte order mark (`EF BB BF`), then decode it as UTF-8 (`manifest-is-utf8-without-bom`).
2. **Parse the JSON.** Refuse text that is not JSON (`cf-valid-json`) and an object that repeats a member name (`no-duplicate-member-names`): a parser that keeps the last duplicate hides the first from the schema.
3. **Validate against the schema.** Collect every error, each with the path to the member it is about (`cf-schema-valid`, `report-every-error`). Either turn format assertion on or give each `format` field a `pattern` as well (`enable-format-assertion`).
4. **Run the checks a schema cannot make, in code** (`semantic-checks-in-code`): each `spec` resolves against the cookbook directory, and every relative path (`spec`, each resource's `path`, each context entry's `path`) stays inside it once canonicalized (`spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`), and `depends-on` has no cycle (`cf-no-circular-deps`).

Check the schema itself before it checks anything (`validate-the-schema-strictly`): python-jsonschema's `Draft202012Validator.check_schema` validates it against its meta-schema but accepts an unknown keyword, so compile it as well with Ajv in strict mode (`ajv compile --strict=true`, or `new Ajv({strict: true})`), which refuses one. Then run it over positive and negative test manifests (`schema-has-positive-and-negative-tests`).

In Python, with python-jsonschema and the standard library's `graphlib`, for a schema already checked as above:

```python
import json
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

from jsonschema import Draft202012Validator


def _unique_members(pairs):
    names = [name for name, _ in pairs]
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise ValueError(f"duplicate member names: {', '.join(repeated)}")
    return dict(pairs)


def schema_errors(manifest: Path, schema: dict) -> list[str]:
    raw = manifest.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        return [f"{manifest}: begins with a byte order mark"]
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_members)
    except (UnicodeDecodeError, ValueError) as error:  # not UTF-8, not JSON, or a repeated name
        return [f"{manifest}: {error}"]
    # One way to keep enable-format-assertion; a `pattern` beside each `format` is the other.
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    return [
        f"{manifest}: /{'/'.join(str(p) for p in error.absolute_path)}: {error.message}"
        for error in validator.iter_errors(data)
    ]


def path_inside(cookbook_dir: Path, relative: str) -> bool:
    target = (cookbook_dir / relative).resolve()
    return target.is_relative_to(cookbook_dir.resolve())


def depends_on_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    """graph maps each element's dot-path to its depends-on list."""
    try:
        tuple(TopologicalSorter(graph).static_order())
    except CycleError as error:
        return error.args[1]  # the nodes on the cycle, the first and last the same
    return None
```

## Examples

This part is informative: the fragments below show the rules applied, and the values in them illustrate one team's settings, which another team may set otherwise.

The smallest manifest, a source cookbook's identity and nothing else, the team's `manifest-identity-fields` with a lower-case `id` (`cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `schema-rdid-pattern`):

```json
{
  "format": 2,
  "id": "8f14e45f-ceea-4e7a-9e3b-2c1d0a7b6f55",
  "rdid": "adc"
}
```

A project cookbook's `type` and `structure`, with a team's `manifest-type-value` of `"cookbook"` and its `structure-kinds` of four values, so that `structure.kind` is one of the four values `app`, `library`, `plugin` and `widget` (`cf-type-field`, `cf-structure-kind`):

```json
{
  "type": "cookbook",
  "structure": { "kind": "app" }
}
```

Versions against `version-is-semver`:

| `version` | Semantic Versioning 2.0.0 |
|---|---|
| `1.2.3` | a normal version |
| `01.2.3` | not a version: a leading zero, which `^\d+\.\d+\.\d+$` still accepts |
| `1.2` | not a version: two numeric parts |

A `depends-on` cycle, reported by its nodes (`report-every-error`, `cf-no-circular-deps`): an element `app.ui` that depends on `app.store`, which depends on `app.ui`, gives `['app.ui', 'app.store', 'app.ui']`. Each `depends-on` entry names an element by its dot-path.

A manifest's identity, with the team's `manifest-identity-fields` and `manifest-format-version` settings:

```json
{
  "$schema": "http://agenticdevelopercookbook.com/schemas/cookbook.schema.json",
  "format": 2,
  "id": "3F2504E0-4F89-41D3-9A0C-0305E82C3301",
  "rdid": "adc"
}
```

The `id` is upper case and still a valid UUID, so the schema's UUID pattern admits it (`uuid-pattern-accepts-either-case`), and a tool compares it with a lower-case copy as equal (`uuid-compared-not-parsed`). The `$schema` member names the schema for an editor (`schema-association-declared`).

Schema fragments that keep the schema rules:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "http://agenticdevelopercookbook.com/schemas/cookbook.schema.json",
  "type": "object",
  "required": ["format", "id", "rdid"],
  "properties": {
    "$schema": { "type": "string" },
    "format": { "const": 2 },
    "id": {
      "type": "string",
      "pattern": "^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
    },
    "rdid": { "type": "string", "pattern": "^[a-z][a-z0-9-]*$" },
    "version": {
      "type": "string",
      "pattern": "^(0|[1-9]\\d*)\\.(0|[1-9]\\d*)\\.(0|[1-9]\\d*)(?:-[0-9A-Za-z.-]+)?(?:\\+[0-9A-Za-z.-]+)?$"
    },
    "created": { "type": "string", "format": "date", "pattern": "^\\d{4}-\\d{2}-\\d{2}$" }
  }
}
```

The `version` pattern rejects `01.2.3` and admits `1.0.0-beta` and `1.0.0+build`, which `^\d+\.\d+\.\d+$` gets the wrong way round (`schema-version-pattern`). It is a simplified form; semver.org publishes a stricter expression that also checks each pre-release identifier. The `created` member carries a `pattern` beside its `format`, so it is checked even when format assertion is off (`enable-format-assertion`).

This cookbook's schema closes the top-level object, `context`, `structural-element`, `source`, `resource` and `context-entry` with `"additionalProperties": false`, each to report a misspelt key rather than ignore it (`schema-closed-objects`).

## What a reviewer looks for

This part is informative: it lists what a review of a manifest, its schema and its checking tool looks for.

- A manifest that is not JSON, is not UTF-8, begins with a byte order mark, or repeats a member name in an object
- A checker that does not read the manifest as bytes, so that a byte order mark is refused, the text decoded as UTF-8, and a repeated member name caught before the schema sees the parsed object
- A manifest checked by hand or by a script that is not a JSON Schema validator
- An identity field, or a project field, from the team's settings that is missing from the manifest or from the schema's `required`
- A `format` that is a string or a semver version, or that the schema does not pin to the team's `manifest-format-version`
- An `id` cited against RFC 4122, or not in the hyphenated hex form; a UUID pattern that admits only one letter case; code that parses a UUID's fields or compares UUIDs case-sensitively
- An `rdid`, `type` or `structure.kind` outside the team's settings
- A `version` pattern that admits leading zeroes or rejects pre-release and build metadata, such as `^\d+\.\d+\.\d+$`, which does not keep the semver claim (it accepts leading zeroes)
- A released version whose contents changed without a new `version`
- A `spec` path not resolved against the cookbook directory, or a path that climbs out of the cookbook directory once its `..` segments are resolved
- A `depends-on` cycle, direct or indirect
- A check the schema cannot make (path existence, paths climbing out with `..`, cycles, one field compared with another) made through a non-standard keyword rather than in cookr's code, a checker that reports the first failure rather than every failure, or a cycle reported without its nodes
- A field that relies on `format` alone while the validator runs without format assertion, or a format whose checker package is silently missing
- A schema with no `$schema`, a dialect other than the team's, an `$id` that is not an absolute URI, or a new format version's schema published over the old one
- A `pattern` not anchored with `^` and `$`; a UUID pattern that does not match the 8-4-4-4-12 hex-and-dash form; an rdid pattern other than the team's `rdid-pattern`
- A `license` that is not an SPDX identifier, or `created` and `modified` not checked as full-dates
- `"additionalProperties": false` added to an object without a reason, where objects are closed for typo detection by choice; where `extended-objects-use-unevaluatedproperties` is taken, an object extended through `allOf` closed with `additionalProperties`
- A schema not checked against its meta-schema or not compiled strictly, or that does not ship positive test manifests run with a real validator

## A complete review must establish

This part is informative: it lists what a complete review covers.

- Every MUST rule is kept, with no exception: `cf-valid-json`, `manifest-is-utf8-without-bom`, `released-version-is-immutable`, `cf-no-circular-deps`; and every SHOULD rule was checked and is kept, or the review says why not: `no-duplicate-member-names`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `uuid-compared-not-parsed`, `schema-rdid-pattern`, `cf-type-field`, `cf-required-project-fields`, `version-is-semver`, `schema-version-pattern`, `cf-structure-kind`, `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `semantic-checks-in-code`, `report-every-error`, `enable-format-assertion`, `schema-declares-dialect`, `schema-has-stable-absolute-id`, `schema-patterns-are-anchored`, `schema-id-uuid-pattern`, `schema-source-id-pattern`, `uuid-pattern-accepts-either-case`, `schema-license-spdx`, `schema-date-format`, `schema-closed-objects`, `validate-the-schema-strictly`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`
- Every MAY rule that is taken is kept as written: `depends-on-items-unique`, `closed-objects-keep-an-extension-point`, `extended-objects-use-unevaluatedproperties`, `schema-association-declared`, `guideline-generated-from-schema`
- Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it: `manifest-identity-fields`, `manifest-format-version`, `rdid-pattern`, `manifest-type-value`, `project-required-fields`, `structure-kinds`, `schema-dialect`
- Each finding names the rule it breaks

A review passes when it establishes every item above.

## A build must establish

- `cf-valid-json`: `cookbook.json` parses as JSON
- `manifest-is-utf8-without-bom`: `cookbook.json` is UTF-8 and does not begin with a byte order mark
- `no-duplicate-member-names`: no object in `cookbook.json` repeats a member name
- `cf-schema-valid`: `cookbook.json` validates against the schema with a real JSON Schema validator
- `cf-required-identity-fields`: every field of the team's `manifest-identity-fields` is in the manifest and in the schema's top-level `required`
- `cf-format-is-integer`: `format` is an integer, the team's `manifest-format-version`, and not a semver string, and the schema pins it with `const`
- `cf-uuid-format`: `id` is an RFC 9562 UUID in its hyphenated hex form
- `uuid-compared-not-parsed`: code compares UUIDs without regard to case and does not parse their fields
- `schema-rdid-pattern`: the schema gives `rdid` the team's anchored `rdid-pattern`, and the manifest's `rdid` matches it
- `cf-type-field`: a project cookbook's `type` is the team's `manifest-type-value`, pinned with `const`
- `cf-required-project-fields`: a project cookbook's manifest carries every field of the team's `project-required-fields`, each in the schema's `required`
- `version-is-semver`: every `version` is a Semantic Versioning 2.0.0 version with no leading zeroes
- `schema-version-pattern`: the schema's `version` pattern rejects leading zeroes and admits pre-release and build metadata
- `released-version-is-immutable`: no released version's contents changed without a new `version`
- `cf-structure-kind`: `structure.kind`, when present, is one of the team's `structure-kinds`, listed with `enum`
- `spec-paths-are-relative`: every `spec` is a relative reference resolved against the cookbook directory
- `relative-paths-stay-inside-the-cookbook`: every relative path, once canonicalized, lies inside the cookbook directory
- `cf-no-circular-deps`: the `depends-on` graph has no cycle, direct or indirect
- `depends-on-items-unique`: where taken, `depends-on` carries `"uniqueItems": true`
- `semantic-checks-in-code`: cross-field, path and cycle checks are made in code, with no non-standard schema keyword
- `report-every-error`: the checker reports every validation error, and a cycle by its nodes, first and last the same
- `enable-format-assertion`: no field relies on `format` alone without format assertion on, and no format's checker package is silently missing; each `format` field is checked with format assertion on or carries a `pattern` too
- `schema-declares-dialect`: the schema's root declares the team's `schema-dialect` with `$schema`
- `schema-has-stable-absolute-id`: the schema's root `$id` is an absolute URI, and a new format version's schema sits beside the old one
- `schema-patterns-are-anchored`: every `pattern` in the schema starts with `^` and ends with `$`
- `schema-id-uuid-pattern`: the schema gives `id` an anchored hyphenated hex UUID pattern
- `schema-source-id-pattern`: `source.id` has an anchored pattern for a UUID, optionally after a cookbook UUID and a slash
- `uuid-pattern-accepts-either-case`: every UUID pattern admits upper, lower and mixed case hex
- `schema-license-spdx`: `license` is an SPDX standard short identifier
- `schema-date-format`: the schema checks `created` and `modified` as RFC 3339 full-dates
- `schema-closed-objects`: each `"additionalProperties": false` in the schema has a stated reason
- `closed-objects-keep-an-extension-point`: where taken, the manifest has an open member for other tools
- `extended-objects-use-unevaluatedproperties`: where taken, a closed object extended through `allOf` is closed with `unevaluatedProperties`, not `additionalProperties`
- `validate-the-schema-strictly`: the schema passes its meta-schema and compiles in strict mode
- `schema-paths-are-strings`: `spec` and each `path` are typed as strings holding relative references, resolved against the cookbook directory
- `schema-has-positive-and-negative-tests`: the schema ships positive test manifests, and, where taken, negative ones, and a real validator passes the positive ones and fails the negative ones
- `schema-association-declared`: where taken, `cookbook.json` names its schema with `$schema`
- `guideline-generated-from-schema`: where taken, the schema rules are generated from the schema

## Rationale

This part is informative: it gives the reasons and sources behind the rules.

- `cf-valid-json`, `manifest-is-utf8-without-bom`: RFC 8259 says a JSON parser MUST accept every text that conforms to the JSON grammar, that JSON exchanged outside a closed ecosystem MUST be UTF-8, and that implementations MUST NOT add a byte order mark; JSON Schema is defined only over JSON documents. A cookbook that fails JSON parsing cannot be processed by any tooling, and JSON Schema is defined over JSON documents, so parsing comes first. JSON exchanged between systems outside a closed ecosystem must be UTF-8 with no byte order mark; a shared cookbook leaves the repository it was written in, so it is not a closed ecosystem. These are requirements of a standard, so both rules are MUST.
- `no-duplicate-member-names`: RFC 8259 says member names SHOULD be unique and that a receiver of repeated names behaves unpredictably, so the rule is a SHOULD. A parser that keeps one of two repeated members hands only that one on, so a schema validator sees only the member its parser kept; the repeat is caught while the manifest is read, before the schema sees the parsed object.
- `cf-schema-valid`: python-jsonschema yields every error, Ajv's strict mode exists to stop silently ignored mistakes, and SchemaStore checks every schema against its tests. These show the practice of validating with a real validator. Schema validation catches structural errors (missing fields, wrong types, unknown properties) before any semantic checks run. None requires a manifest to validate against its schema, so the rule is a SHOULD.
- `cf-required-identity-fields`, `cf-required-project-fields`, `cf-type-field`, `cf-structure-kind`, `schema-rdid-pattern`: The `type` value, the project fields, `structure`, the `kind` values, a library cookbook's layout, its source provenance and its code roots are this cookbook's own design; no outside source requires them, and npm, for one, requires only `name` and `version`, and only of a package it publishes. npm requires a package's identity fields, and JSON Schema's `required`, `const` and `enum` keywords make named members mandatory, pin one value or hold a list. A declared property is optional unless `required` names it. npm keeps a package name lowercase and URL-safe because it becomes part of URLs, command lines and folder names. The smallest manifest, a source cookbook's, holds its identity fields and nothing else. Which fields, values and kinds a manifest uses is the schema author's choice, and no source requires them of a cookbook manifest, so each is a slot, and the rules that name them are SHOULD.
- `cf-format-is-integer`: npm marks its lockfile format with an integer version kept apart from any package's semver version, and `const` pins one value. This is a practice, not a requirement, so the rule is SHOULD, and the value is the `manifest-format-version` slot.
- `cf-uuid-format`, `uuid-compared-not-parsed`, `uuid-pattern-accepts-either-case`, `schema-id-uuid-pattern`, `schema-source-id-pattern`: RFC 9562 obsoletes RFC 4122 and writes a UUID as hex groups of 8, 4, 4, 4 and 12 digits joined by hyphens, with letters in any case; it asks that UUIDs be treated as opaquely as possible and not parsed unnecessarily. No source requires a manifest's `id` to be a UUID, so `cf-uuid-format` is a SHOULD. JSON Schema patterns are not anchored implicitly, and a pattern still checks a UUID when `format` is informational.
- `version-is-semver`, `schema-version-pattern`: Semantic Versioning makes a normal version X.Y.Z with no leading zeroes and allows pre-release and build metadata, which `^\d+\.\d+\.\d+$` gets wrong both ways. Swift Package Manager and npm require a semver version, Cargo requires three numeric parts, and semver.org suggests regular expressions for checking one. Requiring a cookbook version to be semver is a choice those tools make for packages, not a requirement on a manifest, so both rules are SHOULD.
- `released-version-is-immutable`, `schema-has-stable-absolute-id`: Semantic Versioning says a released version's contents MUST NOT be modified, crates.io never lets a version be overwritten, and npm never reuses a name and version, which together identify a package. That is a requirement, so the rule is a MUST. JSON Schema says a root SHOULD carry an absolute-URI `$id`. No source says a new format version's schema is published beside the old one; that half rests on release immutability by analogy, and both halves are SHOULD.
- `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `schema-paths-are-strings`: npm resolves a manifest's file path relative to its package root, and RFC 3986 resolves a relative reference against a base and removes its dot segments. Broken spec paths mean the agent cannot find the spec to implement, and a path's `..` segments can carry it outside the cookbook unless it is checked. A path that reaches outside its intended directory is the path traversal attack, and CWE-22's mitigation is to canonicalize the path and check it against the directory. `uri-reference` is the format that accepts relative references. npm states its path rule at "should" strength, and no source requires a referenced file to exist, so the rules are SHOULD, with MAY for the format.
- `cf-no-circular-deps`, `report-every-error`: A complete topological order exists only for a directed acyclic graph, Bazel describes the depends-upon relation as one, Cargo's resolver allows no cycle, and graphlib, in Python's standard library, raises `CycleError` with the cycle's nodes, the first and last the same. Circular dependencies make build ordering impossible: a complete build order exists only for a graph without cycles, so the cycle rule is a MUST. A validator that stops at the first error makes the author fix a manifest one error at a time; python-jsonschema yields every error, and graphlib names the cycle it finds. Ajv stops at the first error unless `allErrors` is set, so reporting every error is a SHOULD.
- `semantic-checks-in-code`: The schema cannot make every check: standard JSON Schema has no way to compare one field with another, to look at the file system, or to read another file, so those checks run in code. No keyword of JSON Schema's standard vocabularies loads other input data; Ajv compares fields only through its `$data` option and calls non-standard keywords not portable. The rule is a SHOULD.
- `enable-format-assertion`, `schema-date-format`: `format` is an annotation unless the validator asserts it: the 2020-12 format-annotation vocabulary requires format evaluation to be off by default, python-jsonschema checks formats only with a format checker hooked in, and Ajv ships without the specification's formats. JSON Schema's format assertion is off by default, python-jsonschema treats `format` as informational without a checker and passes a format whose checker package is missing, and Ajv ships without formats until ajv-formats adds them, supplying `uuid`, `date` and `uri-reference`. RFC 3339 is a profile of ISO 8601 whose full-date is `YYYY-MM-DD`, and JSON Schema's `date` format names it. Both rules are SHOULD.
- `schema-declares-dialect`: JSON Schema says a root SHOULD use `$schema`, and its organisation recommends declaring it. SchemaStore recommends draft-07, VS Code supports 2020-12 only in part, and 2020-12's IETF successor is still an Internet-Draft, work in progress not to be used as reference material. The sources support declaring a dialect but fix none, so the dialect is the `schema-dialect` slot, and the rule is a SHOULD.
- `schema-patterns-are-anchored`: A JSON Schema `pattern` is not anchored implicitly, and the JSON Schema organisation advises surrounding a pattern with `^` and `$`. The rule is a SHOULD.
- `schema-license-spdx`: npm asks for an SPDX identifier, crates.io reads `license` as an SPDX expression, and the SPDX License List gives each license a standard short identifier. The rule is a SHOULD.
- `schema-closed-objects`, `closed-objects-keep-an-extension-point`: Cargo warns about unused manifest keys to catch typos, and `"additionalProperties": false` forbids every undeclared member, but SchemaStore says not to add it blindly and that a property a newer tool adds should not error. Cargo leaves `package.metadata` open. Closing is a SHOULD, and keeping an open member is a MAY.
- `extended-objects-use-unevaluatedproperties`: `additionalProperties` sees only the properties declared beside it, so a closed object cannot be extended through `allOf`; `unevaluatedProperties` can, since it sees those its subschemas declare. Extending a closed object through `allOf` fails otherwise, but only a schema that extends one needs it, so the rule is a MAY.
- `validate-the-schema-strictly`: JSON Schema 2020-12 says unknown keywords should be treated as annotations, so a misspelt keyword in the schema constrains nothing unless the schema is compiled strictly. Ajv's strict mode refuses an unknown keyword to stop silently ignored mistakes, python-jsonschema checks a schema against its meta-schema, and SchemaStore says fixing strict-mode errors improves a schema. The rule is a SHOULD.
- `schema-has-positive-and-negative-tests`, `depends-on-items-unique`: SchemaStore checks every schema against positive test files that must validate and negative ones that must fail, and the JSON Schema Test Suite exists to check a validator; `uniqueItems` fails a repeated element. Testing the schema with positive manifests is a SHOULD, and shipping negative ones, testing the validator and marking items unique are MAY.
- `schema-association-declared`, `guideline-generated-from-schema`: VS Code associates a JSON file with its schema through a `$schema` member or its `json.schemas` setting, and Cloudflare generates its API documentation from its schemas. Each is one tool's or one vendor's practice, so both rules are MAY.

## References

This part is informative: it lists the sources behind the rules, each marked normative or informative.

### Normative references

- [RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html) (IETF)
- [RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html), which obsoletes [RFC 4122](https://www.rfc-editor.org/rfc/rfc4122.html) (IETF)
- [Semantic Versioning 2.0.0](https://semver.org/) (semver.org)
- [RFC 3339: Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.html) (IETF)
- [RFC 3986: Uniform Resource Identifier (URI): Generic Syntax](https://www.rfc-editor.org/rfc/rfc3986.html) (IETF)
- [JSON Schema Core, draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-core) and [JSON Schema Validation, draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-validation) (json-schema.org)
- [SPDX License List](https://spdx.org/licenses/) (spdx.org)

### Informative references

- [JSON Schema (draft-ietf-jsonschema-json-schema-04)](https://www.ietf.org/archive/id/draft-ietf-jsonschema-json-schema-04.html) and its [Datatracker page](https://datatracker.ietf.org/doc/draft-ietf-jsonschema-json-schema/) (IETF)
- Understanding JSON Schema: [Dialect and vocabulary declaration](https://json-schema.org/understanding-json-schema/reference/schema), [object](https://json-schema.org/understanding-json-schema/reference/object), [string](https://json-schema.org/understanding-json-schema/reference/string) (json-schema.org)
- [JSON-Schema-Test-Suite](https://github.com/json-schema-org/JSON-Schema-Test-Suite) (json-schema-org)
- [SchemaStore CONTRIBUTING.md](https://github.com/SchemaStore/schemastore/blob/master/CONTRIBUTING.md) (SchemaStore)
- [Schema Validation](https://python-jsonschema.readthedocs.io/en/stable/validate/) (python-jsonschema)
- Ajv: [Strict mode](https://ajv.js.org/strict-mode.html), [Format validation](https://ajv.js.org/guide/formats.html), [Options](https://ajv.js.org/options.html), [Combining schemas](https://ajv.js.org/guide/combining-schemas.html) (ajv.js.org)
- npm: [package.json](https://docs.npmjs.com/cli/v10/configuring-npm/package-json), [package-lock.json](https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json), [Unpublish policy](https://docs.npmjs.com/policies/unpublish) (npm Docs)
- The Cargo Book: [The Manifest Format](https://doc.rust-lang.org/cargo/reference/manifest.html), [Publishing on crates.io](https://doc.rust-lang.org/cargo/reference/publishing.html), [Dependency Resolution](https://doc.rust-lang.org/cargo/reference/resolver.html) (The Rust Project)
- [Version (PackageDescription)](https://developer.apple.com/documentation/packagedescription/version) (Apple)
- [Editing JSON with Visual Studio Code](https://code.visualstudio.com/docs/languages/json) (Microsoft)
- [graphlib](https://docs.python.org/3/library/graphlib.html) (Python documentation)
- [Dependencies](https://bazel.build/concepts/dependencies) (bazel.build)
- [Path Traversal](https://community.owasp.org/attacks/Path_Traversal) (OWASP)
- [CWE-22: Improper Limitation of a Pathname to a Restricted Directory](https://cwe.mitre.org/data/definitions/22.html) (MITRE)
- [CloudFlare's JSON-powered Documentation Generator](https://blog.cloudflare.com/cloudflares-json-powered-documentation-generator/) (The Cloudflare Blog)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-22 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation, written from research |
