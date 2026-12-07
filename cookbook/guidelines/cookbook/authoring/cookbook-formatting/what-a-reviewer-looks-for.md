
This part is informative: it lists what a review of a manifest, its schema and its checking tool looks for.

- A manifest that is not JSON, is not UTF-8, begins with a byte order mark, or repeats a member name in an object
- A checker that does not read the manifest as bytes, so that a byte order mark is refused, the text decoded as UTF-8, and a repeated member name caught before the schema sees the parsed object
- A manifest checked by hand or by a script that is not a JSON Schema validator
- An identity field, or a project field, from the team's settings that is missing from the manifest or from the schema's `required`
- A `format` that is a string or a semver version, or that the schema does not pin to the team's `manifest-format-version`
- An `id` cited against RFC 4122, or not in the hyphenated hex form; a UUID pattern that admits only one letter case; code that parses a UUID's fields or compares UUIDs case-sensitively
- An `rdid`, `type` or `structure.kind` outside the team's settings, such as a `structure.kind` that is not one of the four values the examples' `structure-kinds` setting lists
- A `version` pattern that admits leading zeroes or rejects pre-release and build metadata, such as `^\d+\.\d+\.\d+$`, which does not keep the semver claim (it accepts leading zeroes)
- A released version whose contents changed without a new `version`
- A `spec` path not resolved against the cookbook directory, or a path that climbs out of the cookbook directory once its `..` segments are resolved
- A `depends-on` cycle, direct or indirect
- A check the schema cannot make (path existence, paths climbing out with `..`, cycles, one field compared with another) made through a non-standard keyword rather than in cookr's code, a checker that reports the first failure rather than every failure, or a cycle reported without its nodes
- A field that relies on `format` alone while the validator runs without format assertion, or a format whose checker package is silently missing
- A schema with no `$schema`, a dialect other than the team's, an `$id` that is not an absolute URI, or a new format version's schema published over the old one
- A `pattern` not anchored with `^` and `$`; a UUID pattern that does not match the 8-4-4-4-12 hex-and-dash form; an rdid pattern other than the team's `rdid-pattern`, which in the examples admits only lowercase letters, digits and hyphens after a leading letter
- A `license` that is not an SPDX identifier, or `created` and `modified` not checked as full-dates
- `"additionalProperties": false` added to an object without a reason, where objects are closed for typo detection by choice; an object meant to be extended through `allOf` closed with `additionalProperties` rather than `unevaluatedProperties`, with no reason given
- A schema not checked against its meta-schema or not compiled strictly, or that does not ship positive test manifests run with a real validator

