
- `manifest-identity-fields`: the fields every manifest carries and the schema lists in its top-level `required`; it takes a list of member names.
- `manifest-format-version`: the integer the manifest's `format` member holds and the schema pins with `const`; it takes one whole number.
- `rdid-pattern`: the pattern a manifest's `rdid` matches; it takes an anchored regular expression that admits no uppercase letter and only URL-safe characters.
- `manifest-type-value`: the value a project cookbook's `type` member holds, which tells its manifest apart from other JSON files; it takes one string.
- `project-required-fields`: the fields a project cookbook's manifest carries beyond its identity fields; it takes a list of member names.
- `structure-kinds`: the values `structure.kind` may take, each naming what the cookbook assembles; it takes a list of strings.
- `schema-dialect`: the JSON Schema dialect the schema declares with `$schema`; it takes one dialect URI, such as draft-07 or 2020-12.

