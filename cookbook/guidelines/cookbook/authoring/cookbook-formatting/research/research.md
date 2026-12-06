# cookbook-formatting research

Researched 2026-12-06 against base commit `b4b0dac67452d9cbce20f757133c7d0043293b2a`. This is a fresh run under the rules of rule-ownership-and-strength. The claims, citations, trust and verdicts are in `research.json`; each finding below names its claim id. Keyword case and lint severity belong to requirement-keywords; who owns a rule, its strength and slots belong to rule-ownership-and-strength. Neither is decided here.

## Best practices

- **A released version never changes.** Semantic Versioning says a released version's contents MUST NOT be modified (`semver-released-immutable`). npm expects every change to come with a new version (`npm-changes-with-version`). Together with the package registries below (`cargo-publish-permanent`, `npm-version-never-reused`, `npm-name-version-unique-identifier`), this supports released-version-is-immutable at MUST.
- **A dependency graph is acyclic.** Bazel describes the depends-upon relation as a DAG (`bazel-dependency-graph-dag`). Cargo advises restructuring packages so the graph stays strictly acyclic (`cargo-keep-strictly-acyclic`). The known-solutions findings below give the reason a cycle is an error. Together these support cf-no-circular-deps at MUST: no build order exists for a cyclic graph.
- **A relative path is resolved, then checked against its root.** A path that reaches files outside its intended directory is the path traversal attack (`owasp-path-traversal`). CWE-22's mitigation is to canonicalize the path (`cwe22-canonicalize-path`) and check the result against the expected directory (`cwe22-path-checked-against-directory`). RFC 3986 resolves `.` and `..` segments before a reference's target is known (`rfc3986-remove-dot-segments`). This supports relative-paths-stay-inside-the-cookbook at SHOULD.
- **Rules that are this cookbook's own design have no outside source.** No source speaks to these practices, so each is `unsupported` and returns to the team with its prior text:
  - dependencies kept in `.cookr.json` (`cf-dependencies-in-cookr-config-prior`)
  - a required `structure` with a description (`cf-structure-present-prior`)
  - a library cookbook arranged by its directory tree (`cf-library-tree-is-arrangement-prior`)
  - that tree mirroring the code (`cf-library-tree-mirrors-code-prior`)
  - `structural-elements` agreeing with the tree (`cf-library-elements-consistent-prior`)
  - `source.id` resolving in another cookbook's index (`cf-source-domains-prior`)
  - code roots kept out of `cookbook.json` (`cf-code-roots-prior`)
  - the fields of a code root (`cf-code-root-fields-prior`)
  - every source file covered (`cf-code-root-coverage-prior`)

  These are cookr's behaviour, not a practice any specification, vendor or practitioner source addresses.
- **Requiring schema validation at MUST is not sourced.** The validators and SchemaStore show the practice of checking a document against its schema with a real validator: python-jsonschema yields every error (`python-jsonschema-iter-errors`), Ajv's strict mode catches silently ignored mistakes (`ajv-strict-mode-purpose`), and SchemaStore checks every schema against its tests (`schemastore-positive-negative-tests`). None requires a manifest to validate against its schema. cf-schema-valid is contradicted and is written at SHOULD (`cf-schema-valid-prior`).
- **Keeping the format number an integer is a practice, not a requirement.** npm marks its lockfile format with an integer version kept apart from package versions (`npm-lockfileversion-integer`). Nothing requires it, so cf-format-is-integer is contradicted and written at SHOULD (`cf-format-is-integer-prior`). The value itself (`2`) is a slot: see schema-format-const-2 under Platform guidelines.
- **Path rules: the strength the sources support.** npm resolves a manifest path relative to the package root at "should" strength (`npm-main-relative-to-package-root`). RFC 3986 defines relative references (`rfc3986-relative-reference`). No source requires a referenced file to exist at MUST. cf-spec-paths-valid is contradicted and written at SHOULD (`cf-spec-paths-valid-prior`).
- **Identity, type, project fields, rdid form and structure kinds are the team's values.** The sources support having required identity fields and a closed list of values. They fix none of the values.
  - Identity fields: npm requires its identity fields, name and version (`npm-name-version-required`). JSON Schema's `required` makes the named fields mandatory (`jsonschema-required-keyword`). Slot `manifest-identity-fields` holds `cf-required-identity-fields-prior`.
  - Project fields: the same claims give slot `project-required-fields`, with `cf-required-project-fields-prior`.
  - Type value: `const` pins a fixed value (`jsonschema-const-keyword`). Slot `manifest-type-value`, with `cf-type-field-prior`.
  - rdid form: npm forbids uppercase in names (`npm-name-no-uppercase`) and keeps them URL-safe because they become URLs, arguments and folder names (`npm-name-url-safe`). Slot `rdid-pattern`, with `cf-rdid-format-prior`.
  - Structure kinds: `enum` holds an author-chosen list (`jsonschema-enum-keyword`). Slot `structure-kinds`, with `cf-structure-kind-prior`.

## Known solutions

- **Validators do not check `format` unless told to.**
  - python-jsonschema does no format validation without a format checker; `format` is then informational (`python-jsonschema-format-informational`). A format whose checker needs an uninstalled package passes without error (`python-jsonschema-missing-dependency-passes`).
  - Ajv ships without the specification's formats (`ajv-no-formats-by-default`). Its ajv-formats plugin supplies `uuid` (`ajv-formats-uuid`), as well as `date` and `uri-reference`.

  These, with the specification's default (`jsonschema-format-assertion-off-by-default`), support enable-format-assertion at SHOULD.
- **Strict schema compilation catches schema typos.** Ajv refuses to compile a schema with an unknown keyword by default (`ajv-strict-unknown-keywords-fail`), to stop silently ignored mistakes (`ajv-strict-mode-purpose`). python-jsonschema checks a schema against its meta-schema (`python-jsonschema-check-schema`); a meta-schema check alone does not refuse unknown keywords. Supports validate-the-schema-strictly at SHOULD.
- **Every error, not only the first.** python-jsonschema yields every error (`python-jsonschema-iter-errors`). Ajv returns after the first error unless `allErrors` is set (`ajv-all-errors-option`). graphlib reports a cycle as its nodes, the first and last the same (`graphlib-cycle-first-last-same`). Supports report-every-error at SHOULD, both halves.
- **Cross-field and resolution checks need code.** Ajv compares one field with another only through its `$data` option, which extends the meta-schema (`ajv-data-option`). Ajv's own guide calls non-standard keywords not portable (`ajv-nonstandard-not-portable`). With the IETF draft's note that no standard vocabulary loads input data (`jsonschema-no-core-keyword-loads-input`), this supports semantic-checks-in-code at SHOULD.
- **Cycle detection in a dependency graph.**
  - A complete topological order exists only for a DAG (`graphlib-topological-order-requires-dag`).
  - Python's graphlib raises `CycleError` on a cycle (`graphlib-cycleerror-raised`).
  - Cargo's resolver does not allow cycles outside dev-dependencies (`cargo-resolver-no-cycles`).
- **Package managers and versions.**
  - npm requires a version that node-semver parses (`npm-version-node-semver`).
  - Cargo requires three numeric parts (`cargo-version-three-numeric-parts`).
  - semver.org publishes suggested regular expressions for checking a version (`semver-suggested-regex`). The expression itself was not captured in a fetch.

  Supports version-is-semver at SHOULD.
- **Released versions in registries.** A crates.io version can never be overwritten (`cargo-publish-permanent`). npm never lets a `package@version` be used twice (`npm-version-never-reused`), and treats name plus version as a unique identifier (`npm-name-version-unique-identifier`).
- **Licenses.** npm asks for an SPDX identifier (`npm-license-spdx`); crates.io reads `license` as an SPDX expression (`cargo-license-spdx-expression`). With the SPDX list (`spdx-standard-short-identifier`), this supports schema-license-spdx at SHOULD.
- **Unknown keys and an open table.** Cargo warns about unused manifest keys to catch typos (`cargo-warns-unused-keys`), which supports schema-closed-objects. Cargo also leaves `package.metadata` open, neither read nor warned about (`cargo-metadata-table-ignored`), which supports closed-objects-keep-an-extension-point at MAY.
- **Testing a validator.** The JSON Schema Test Suite exists for checking a validator implementation (`json-schema-test-suite-purpose`). This supports the MAY half of schema-has-positive-and-negative-tests.

## Platform guidelines

The platforms this topic touches are the JSON and URI standards (IETF), the JSON Schema specification, Semantic Versioning, SPDX, Apple's Swift Package Manager, Microsoft's VS Code, and the npm, Cargo and Python runtimes covered above. No Windows or Android manifest guidance bears on a JSON manifest's format.

- **JSON (RFC 8259).**
  - A parser must accept every grammatical text (`rfc8259-parser-accepts-grammar`).
  - JSON Schema is defined only over JSON documents (`jsonschema-defined-over-json`).
  - Together these support cf-valid-json at MUST.
  - Text exchanged outside a closed ecosystem MUST be UTF-8 (`rfc8259-utf8-required`), and implementations MUST NOT add a BOM (`rfc8259-no-bom`). Supports manifest-is-utf8-without-bom at MUST.
  - Member names SHOULD be unique (`rfc8259-names-should-be-unique`); otherwise a receiver behaves unpredictably (`rfc8259-duplicate-names-unpredictable`). Supports no-duplicate-member-names at SHOULD.
- **UUIDs (RFC 9562).**
  - RFC 9562 obsoletes RFC 4122 (`rfc9562-obsoletes-4122`). The string form is hex groups joined by single hyphens (`rfc9562-hyphenated-hex-groups`).
  - cf-uuid-format names the obsolete RFC, and no source requires a manifest id to be a UUID. It is contradicted (`cf-uuid-format-prior`): the author rewrites it against RFC 9562, at SHOULD.
  - UUIDs are to be treated as opaquely as possible (`rfc9562-treat-uuids-opaquely`), and parsing them unnecessarily is to be avoided (`rfc9562-avoid-parsing-uuids`). Their letters may be any case (`rfc9562-case-insensitive-hex`). Supports uuid-compared-not-parsed at SHOULD.
  - **New rule, uuid-pattern-accepts-either-case (SHOULD):** a UUID pattern admits upper, lower and mixed case hex, or it rejects valid UUIDs (`rfc9562-case-insensitive-hex`, `rfc9562-hyphenated-hex-groups`).
- **Semantic Versioning 2.0.0.**
  - A normal version is X.Y.Z with no leading zeroes (`semver-xyz-no-leading-zeroes`). It may carry a pre-release suffix (`semver-prerelease-allowed`) and build metadata (`semver-build-metadata-allowed`).
  - The pattern `^\d+\.\d+\.\d+$` admits `01.2.3`, which semver forbids, and rejects `1.0.0-beta` and `1.0.0+build`, which semver allows. So cf-semver-fields (`cf-semver-fields-prior`) and schema-version-pattern (`schema-version-pattern-prior`) are contradicted: the pattern does not check what its description calls it.
  - Apple's Swift Package Manager requires a version to conform to semantic versioning (`swiftpm-version-semver`). Supports version-is-semver.
- **RFC 3339 dates.**
  - RFC 3339 is a profile of ISO 8601 (`rfc3339-profile-iso8601`), and its full-date is YYYY-MM-DD (`rfc3339-full-date-abnf`).
  - JSON Schema's `date` format is that full-date (`jsonschema-format-date-full-date`). Format assertion is off by default (`jsonschema-format-assertion-off-by-default`).
  - Supports schema-date-format at SHOULD, including its warning that `format: date` alone asserts nothing.
- **SPDX.** The SPDX License List gives each license a standard short identifier (`spdx-standard-short-identifier`).
- **JSON Schema 2020-12.**
  - **Dialect.**
    - The root SHOULD use `$schema` (`jsonschema-schema-keyword-in-root`).
    - The successor is still an active Internet-Draft (`ietf-jsonschema-draft-active`), and a draft is not reference material (`ietf-draft-not-reference-material`).
    - VS Code fully supports drafts 4–7 and 2020-12 only in part (`vscode-limited-2020-12`).
    - The sources support declaring a dialect but fix none. schema-dialect-2020-12 becomes slot `schema-dialect`, with `schema-dialect-2020-12-prior` as the team's current setting.
  - **`$id`.** The root SHOULD carry an absolute-URI `$id` (`jsonschema-root-id-absolute`). This supports the first half of schema-has-stable-absolute-id. No source states the second half, publishing a new version's schema beside the old one. It rests on release immutability by analogy (`semver-released-immutable`); see limitations.
  - **Unknown keywords.** The specification says unknown keywords SHOULD be treated as annotations (`jsonschema-unknown-keywords-annotations`), so a misspelt keyword constrains nothing. That is what validate-the-schema-strictly guards against.
  - **Keywords.**
    - `required` names mandatory members (`jsonschema-required-keyword`). schema-required-identity becomes slot `manifest-identity-fields`, with `schema-required-identity-prior`.
    - `const` pins one value (`jsonschema-const-keyword`). schema-format-const-2 becomes slot `manifest-format-version` (`schema-format-const-2-prior`); npm's integer `lockfileVersion` shows the practice (`npm-lockfileversion-integer`).
    - `enum` holds the author's list (`jsonschema-enum-keyword`). schema-structure-kind-enum becomes slot `structure-kinds` (`schema-structure-kind-enum-prior`).
    - `uniqueItems` fails a repeated element (`jsonschema-uniqueitems`). Supports depends-on-items-unique at MAY.
    - `uri-reference` accepts relative references (`jsonschema-format-uri-reference`). With RFC 3986's relative reference (`rfc3986-relative-reference`) and npm's package-relative paths (`npm-main-relative-to-package-root`), this supports schema-paths-are-strings at SHOULD and MAY.
  - **Patterns.** Patterns are not implicitly anchored (`jsonschema-pattern-not-anchored`).
    - With RFC 9562's form, this supports schema-id-uuid-pattern and schema-source-id-pattern at SHOULD. A pattern is also what checks a UUID when `format` is informational (`python-jsonschema-format-informational`).
    - schema-rdid-pattern fixes a value. It becomes slot `rdid-pattern`, with `schema-rdid-pattern-prior`.
    - **New rule, schema-patterns-are-anchored (SHOULD):** every `pattern` in the schema is anchored with `^` and `$` (`jsonschema-pattern-not-anchored`, `understanding-anchor-patterns`).
  - **Closing objects.** `additionalProperties` sees only `properties` and `patternProperties` in its own schema object (`jsonschema-additionalproperties-adjacent`). `unevaluatedProperties` works from adjacent keywords' annotation results (`jsonschema-unevaluatedproperties-annotations`). Both feed closed-objects-keep-an-extension-point.
  - **No cross-field keyword.** No keyword of the standard vocabularies targets or loads other input data (`jsonschema-no-core-keyword-loads-input`).
- **schema-depends-on-dot-paths.** No source speaks to `depends-on` holding dot-path strings; it is `unsupported` (`schema-depends-on-dot-paths-prior`).
- **VS Code.** A JSON file names its schema with a `$schema` attribute (`vscode-schema-association`), or through the `json.schemas` setting (`vscode-json-schemas-setting`). Supports schema-association-declared at MAY.

## The expert's view

- **Choose a dialect deliberately.** SchemaStore recommends draft-07 for its catalogue (`schemastore-recommends-draft-07`). The JSON Schema organisation recommends every schema declare `$schema` (`understanding-recommends-schema-keyword`). An expert would say: declare one, and know what each choice costs. 2020-12 is the latest published dialect but has limited editor support. That is why the dialect is a team setting (slot `schema-dialect`) rather than a fixed rule.
- **Close objects on purpose, not by reflex.** SchemaStore says not to add `additionalProperties: false` blindly (`schemastore-no-blind-additionalproperties-false`). `false` forbids every undeclared member (`understanding-additionalproperties-false`). Supports schema-closed-objects at SHOULD.
- **Leave room to grow.** A property a newer tool adds should not error (`schemastore-new-properties-should-not-error`). `additionalProperties` recognises only properties declared beside it (`understanding-additionalproperties-same-subschema`), and `unevaluatedProperties` recognises those in subschemas (`understanding-unevaluatedproperties-subschemas`). Extending a closed object through `allOf` therefore needs `unevaluatedProperties`. Supports closed-objects-keep-an-extension-point at MAY.
- **Fix strict-mode errors.** Fixing them changes no validation result; it improves the schema (`schemastore-strict-mode-quality`). Supports validate-the-schema-strictly.
- **Test the schema both ways.** Every schema must validate its positive and negative tests (`schemastore-positive-negative-tests`). Supports schema-has-positive-and-negative-tests at SHOULD and MAY.
- **What people get wrong.**
  - Assuming a declared property is required, when properties are optional unless listed in `required` (`understanding-properties-not-required-by-default`). This feeds slot `manifest-identity-fields`.
  - Forgetting to anchor a pattern (`understanding-anchor-patterns`). This feeds the new schema-patterns-are-anchored rule and slot `rdid-pattern`.
- **Keep the written rules in step with the schema.** Cloudflare generates its API documentation from the JSON schemas that describe the API (`cloudflare-docs-generated-from-schema`). Supports guideline-generated-from-schema at MAY. It is one vendor's practice, and the post does not argue the case for staying in step.
