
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

