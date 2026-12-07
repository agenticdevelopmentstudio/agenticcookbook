
- `manifest-identity-fields`: the fields every manifest carries and the schema lists in its top-level `required`; it takes a list of member names. This cookbook's team sets it to `format`, `id` and `rdid`.
- `manifest-format-version`: the integer the manifest's `format` member holds and the schema pins with `const`; it takes one whole number. This cookbook's team sets it to `2`.
- `rdid-pattern`: the pattern a manifest's `rdid` matches; it takes an anchored regular expression that admits no uppercase letter and only URL-safe characters. This cookbook's team sets it to `^[a-z][a-z0-9-]*$`: a lowercase letter followed by lowercase letters, digits and hyphens, one segment that begins every rdid in the cookbook's index.
- `manifest-type-value`: the value a project cookbook's `type` member holds, which tells its manifest apart from other JSON files; it takes one string. This cookbook's team sets it to `"cookbook"`.
- `project-required-fields`: the fields a project cookbook's manifest carries beyond its identity fields; it takes a list of member names. This cookbook's team sets it to `type`, `name`, `version`, `description`, `author`, `license`, `created`, `modified` and `platforms`.
- `structure-kinds`: the values `structure.kind` may take, each naming what the cookbook assembles; it takes a list of strings. This cookbook's team sets it to `app`, `library`, `plugin` and `widget`.
- `schema-dialect`: the JSON Schema dialect the schema declares with `$schema`; it takes one dialect URI, such as draft-07 or 2020-12. This cookbook's team sets it to 2020-12 (`https://json-schema.org/draft/2020-12/schema`).

