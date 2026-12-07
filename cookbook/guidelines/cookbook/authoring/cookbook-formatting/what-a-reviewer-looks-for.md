
This part is informative: it lists what a review of a manifest, its schema and its checking tool looks for.

- A manifest that is not JSON, is not UTF-8, begins with a byte order mark, or repeats a member name in an object
- A manifest checked by hand or by a script that is not a JSON Schema validator
- An identity field, or a project field, from the team's settings that is missing from the manifest or from the schema's `required`
- A `format` that is a string or a semver version, or that the schema does not pin to the team's `manifest-format-version`
- An `id` cited against RFC 4122, or not in the hyphenated hex form; a UUID pattern that admits only one letter case; code that parses a UUID's fields or compares UUIDs case-sensitively
- An `rdid`, `type` or `structure.kind` outside the team's settings
- A `version` pattern that admits leading zeroes or rejects pre-release and build metadata
- A released version whose contents were changed instead of a new version released
- A `spec` path not resolved against the cookbook directory, or a path that climbs out of the cookbook directory once its `..` segments are resolved
- A `depends-on` cycle, direct or indirect
- A check a schema cannot express made through a non-standard keyword, a checker that stops at the first error, or a cycle reported without its nodes
- A `format` relied on with format assertion off and no `pattern` beside it
- A schema with no `$schema`, a dialect other than the team's, an `$id` that is not an absolute URI, or a new format version's schema published over the old one
- An unanchored `pattern`
- A `license` that is not an SPDX identifier, or `created` and `modified` not checked as full-dates
- `"additionalProperties": false` added to an object without a reason, or a closed object extended through `allOf` with `additionalProperties`
- A schema not checked against its meta-schema or not compiled strictly, or with no positive and negative test manifests

