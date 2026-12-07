
This part is informative: the fragments below show the rules applied, and the values in them are this cookbook's team settings.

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

