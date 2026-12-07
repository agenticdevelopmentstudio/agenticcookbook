--- draft-2.md
+++ draft.md
@@ -84,7 +84,7 @@
 
 ### Identity and version
 
-- **cf-required-identity-fields**: Every manifest SHOULD carry each field the team's `manifest-identity-fields` setting names, and the schema SHOULD list each of them in its top-level `required`, because a declared property is optional unless `required` names it. (claims: npm-name-version-required, jsonschema-required-keyword, understanding-properties-not-required-by-default)
+- **cf-required-identity-fields**: Every manifest SHOULD carry each field the team's `manifest-identity-fields` setting names, and the schema SHOULD list each of them in its top-level `required`, because a declared property is optional unless `required` names it, so the smallest manifest, a source cookbook's, holds its identity fields and nothing else. (claims: npm-name-version-required, jsonschema-required-keyword, understanding-properties-not-required-by-default)
 - **cf-format-is-integer**: The manifest's format version, `format`, SHOULD be an integer kept apart from the cookbook's semver `version`, set to the team's `manifest-format-version` and pinned in the schema with `const`. (claims: npm-lockfileversion-integer, jsonschema-const-keyword)
 - **cf-uuid-format**: The manifest's `id` SHOULD be a UUID as RFC 9562 defines it, the RFC that obsoletes RFC 4122, written in its string form: groups of 8, 4, 4, 4 and 12 hex digits joined by single hyphens. (claims: rfc9562-obsoletes-4122, rfc9562-hyphenated-hex-groups)
 - **uuid-compared-not-parsed**: Tools SHOULD treat the `id` and every `source.id` UUID as opaque: compare them without regard to the case of their hex letters, and not parse their fields for meaning. (claims: rfc9562-treat-uuids-opaquely, rfc9562-avoid-parsing-uuids, rfc9562-case-insensitive-hex)
@@ -106,7 +106,7 @@
 ### Checking a manifest
 
 - **semantic-checks-in-code**: A check standard JSON Schema cannot express, such as comparing one field with another, finding a cycle in `depends-on` or finding whether a path resolves, SHOULD be made in the checking tool's code on the parsed manifest, not through a non-standard keyword such as Ajv's `$data`. (claims: jsonschema-no-core-keyword-loads-input, ajv-data-option, ajv-nonstandard-not-portable)
-- **report-every-error**: The checking tool SHOULD report every validation error in a manifest, not only the first, and SHOULD report a `depends-on` cycle by the nodes on it, the first and the last the same. (claims: python-jsonschema-iter-errors, ajv-all-errors-option, graphlib-cycle-first-last-same)
+- **report-every-error**: The checking tool SHOULD report every validation error in a manifest, not only the first, and SHOULD report a `depends-on` cycle by the nodes on it, the first and the last the same. In Python, a checking tool built with python-jsonschema and the standard library's `graphlib` does both: python-jsonschema yields every validation error, and `graphlib` reports a cycle by its nodes. (claims: python-jsonschema-iter-errors, ajv-all-errors-option, graphlib-cycle-first-last-same)
 - **enable-format-assertion**: Every field whose check rests on `format` SHOULD either be validated with format assertion turned on, through python-jsonschema with a format checker and the packages its formats need installed or Ajv with the ajv-formats plugin, which supplies `uuid`, `date` and `uri-reference`, or carry a `pattern` as well, since by default `format` asserts nothing and python-jsonschema passes a format whose checker package is missing. (claims: jsonschema-format-assertion-off-by-default, python-jsonschema-format-informational, python-jsonschema-missing-dependency-passes, ajv-no-formats-by-default, ajv-formats-uuid)
 
 ### The schema
@@ -284,7 +284,7 @@
 - An identity field, or a project field, from the team's settings that is missing from the manifest or from the schema's `required`
 - A `format` that is a string or a semver version, or that the schema does not pin to the team's `manifest-format-version`
 - An `id` cited against RFC 4122, or not in the hyphenated hex form; a UUID pattern that admits only one letter case; code that parses a UUID's fields or compares UUIDs case-sensitively
-- An `rdid`, `type` or `structure.kind` outside the team's settings, such as a `structure.kind` that is not one of the four values the examples' `structure-kinds` setting lists
+- An `rdid`, `type` or `structure.kind` outside the team's settings
 - A `version` pattern that admits leading zeroes or rejects pre-release and build metadata, such as `^\d+\.\d+\.\d+$`, which does not keep the semver claim (it accepts leading zeroes)
 - A released version whose contents changed without a new `version`
 - A `spec` path not resolved against the cookbook directory, or a path that climbs out of the cookbook directory once its `..` segments are resolved
@@ -292,9 +292,9 @@
 - A check the schema cannot make (path existence, paths climbing out with `..`, cycles, one field compared with another) made through a non-standard keyword rather than in cookr's code, a checker that reports the first failure rather than every failure, or a cycle reported without its nodes
 - A field that relies on `format` alone while the validator runs without format assertion, or a format whose checker package is silently missing
 - A schema with no `$schema`, a dialect other than the team's, an `$id` that is not an absolute URI, or a new format version's schema published over the old one
-- A `pattern` not anchored with `^` and `$`; a UUID pattern that does not match the 8-4-4-4-12 hex-and-dash form; an rdid pattern other than the team's `rdid-pattern`, which in the examples admits only lowercase letters, digits and hyphens after a leading letter
+- A `pattern` not anchored with `^` and `$`; a UUID pattern that does not match the 8-4-4-4-12 hex-and-dash form; an rdid pattern other than the team's `rdid-pattern`
 - A `license` that is not an SPDX identifier, or `created` and `modified` not checked as full-dates
-- `"additionalProperties": false` added to an object without a reason, where objects are closed for typo detection by choice; an object meant to be extended through `allOf` closed with `additionalProperties` rather than `unevaluatedProperties`, with no reason given
+- `"additionalProperties": false` added to an object without a reason, where objects are closed for typo detection by choice; where `extended-objects-use-unevaluatedproperties` is taken, an object extended through `allOf` closed with `additionalProperties`
 - A schema not checked against its meta-schema or not compiled strictly, or that does not ship positive test manifests run with a real validator
 
 ## A complete review must establish
