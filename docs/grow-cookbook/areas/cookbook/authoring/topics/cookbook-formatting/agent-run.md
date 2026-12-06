# agent-run: cookbook-formatting research (fallback Agent, Opus)

The research team could not run (team_probe: missing distributions: PyYAML,
aiohttp, mcp, websockets), so the research ran as one fresh Opus Agent with
the `write_brief.py prompt research` text. Its reply, verbatim:

I wrote both research files fresh, and `cookr validate --research` printed `Research passed.` Nothing was copied from the old run.

Files:
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting/research/research.md

Validate also listed 17 "prior-rule-kept" warnings. They come from the current rules.md, which still cites the old prior text. Stage 3 rewrites that file; neither of my two files caused them.

Claims per question (115 in all: 89 from 33 fetched sources, plus 26 `-prior` claims):
- best-practices: 24
- known-solutions: 31
- platform-guidelines: 48
- experts-view: 12

Every claim cites one publisher, so each sourced claim is `single` and each prior is `uncorroborated`. `open_questions` is empty because no verdict is a split. Every claim appears in at least one verdict.

Verdicts (52: all 50 listed rules plus 2 new ones):
- cf-valid-json, supported: rfc8259-parser-accepts-grammar, jsonschema-defined-over-json
- manifest-is-utf8-without-bom, supported: rfc8259-utf8-required, rfc8259-no-bom
- no-duplicate-member-names, supported: rfc8259-names-should-be-unique, rfc8259-duplicate-names-unpredictable
- cf-schema-valid, contradicted: cf-schema-valid-prior, python-jsonschema-iter-errors, ajv-strict-mode-purpose, schemastore-positive-negative-tests
- cf-required-identity-fields, slot (manifest-identity-fields): cf-required-identity-fields-prior, npm-name-version-required, jsonschema-required-keyword
- cf-format-is-integer, contradicted: cf-format-is-integer-prior, npm-lockfileversion-integer
- cf-uuid-format, contradicted: cf-uuid-format-prior, rfc9562-obsoletes-4122, rfc9562-hyphenated-hex-groups
- uuid-compared-not-parsed, supported: rfc9562-treat-uuids-opaquely, rfc9562-avoid-parsing-uuids, rfc9562-case-insensitive-hex
- cf-rdid-format, slot (rdid-pattern): cf-rdid-format-prior, npm-name-no-uppercase, npm-name-url-safe
- cf-type-field, slot (manifest-type-value): cf-type-field-prior, jsonschema-const-keyword
- cf-required-project-fields, slot (project-required-fields): cf-required-project-fields-prior, npm-name-version-required, jsonschema-required-keyword
- cf-dependencies-in-cookr-config, unsupported: cf-dependencies-in-cookr-config-prior
- cf-semver-fields, contradicted: cf-semver-fields-prior, semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed
- version-is-semver, supported: semver-xyz-no-leading-zeroes, npm-version-node-semver, cargo-version-three-numeric-parts, swiftpm-version-semver, semver-suggested-regex
- released-version-is-immutable, supported: semver-released-immutable, cargo-publish-permanent, npm-version-never-reused, npm-name-version-unique-identifier, npm-changes-with-version
- cf-structure-present, unsupported: cf-structure-present-prior
- cf-structure-kind, slot (structure-kinds): cf-structure-kind-prior, jsonschema-enum-keyword
- cf-library-tree-is-arrangement, unsupported: cf-library-tree-is-arrangement-prior
- cf-library-tree-mirrors-code, unsupported: cf-library-tree-mirrors-code-prior
- cf-library-elements-consistent, unsupported: cf-library-elements-consistent-prior
- cf-spec-paths-valid, contradicted: cf-spec-paths-valid-prior, npm-main-relative-to-package-root, rfc3986-relative-reference
- relative-paths-stay-inside-the-cookbook, supported: rfc3986-remove-dot-segments, owasp-path-traversal, cwe22-canonicalize-path, cwe22-path-checked-against-directory
- cf-source-domains, unsupported: cf-source-domains-prior
- cf-no-circular-deps, supported: graphlib-topological-order-requires-dag, bazel-dependency-graph-dag, cargo-resolver-no-cycles, cargo-keep-strictly-acyclic, graphlib-cycleerror-raised
- cf-code-roots, unsupported: cf-code-roots-prior
- cf-code-root-fields, unsupported: cf-code-root-fields-prior
- cf-code-root-coverage, unsupported: cf-code-root-coverage-prior
- semantic-checks-in-code, supported: jsonschema-no-core-keyword-loads-input, ajv-data-option, ajv-nonstandard-not-portable
- report-every-error, supported: python-jsonschema-iter-errors, ajv-all-errors-option, graphlib-cycle-first-last-same
- schema-dialect-2020-12, slot (schema-dialect): schema-dialect-2020-12-prior, jsonschema-schema-keyword-in-root, understanding-recommends-schema-keyword, schemastore-recommends-draft-07, vscode-limited-2020-12, ietf-jsonschema-draft-active, ietf-draft-not-reference-material
- schema-has-stable-absolute-id, supported: jsonschema-root-id-absolute, semver-released-immutable
- schema-required-identity, slot (manifest-identity-fields): schema-required-identity-prior, jsonschema-required-keyword, understanding-properties-not-required-by-default
- schema-format-const-2, slot (manifest-format-version): schema-format-const-2-prior, jsonschema-const-keyword, npm-lockfileversion-integer
- schema-id-uuid-pattern, supported: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored, understanding-anchor-patterns, python-jsonschema-format-informational
- schema-source-id-pattern, supported: rfc9562-hyphenated-hex-groups, jsonschema-pattern-not-anchored, understanding-anchor-patterns
- schema-rdid-pattern, slot (rdid-pattern): schema-rdid-pattern-prior, understanding-anchor-patterns, npm-name-no-uppercase
- schema-version-pattern, contradicted: schema-version-pattern-prior, semver-xyz-no-leading-zeroes, semver-prerelease-allowed, semver-build-metadata-allowed
- schema-license-spdx, supported: spdx-standard-short-identifier, npm-license-spdx, cargo-license-spdx-expression
- schema-date-format, supported: rfc3339-full-date-abnf, rfc3339-profile-iso8601, jsonschema-format-date-full-date, jsonschema-format-assertion-off-by-default
- enable-format-assertion, supported: jsonschema-format-assertion-off-by-default, python-jsonschema-format-informational, python-jsonschema-missing-dependency-passes, ajv-no-formats-by-default, ajv-formats-uuid
- schema-closed-objects, supported: schemastore-no-blind-additionalproperties-false, cargo-warns-unused-keys, understanding-additionalproperties-false
- closed-objects-keep-an-extension-point, supported: cargo-metadata-table-ignored, schemastore-new-properties-should-not-error, understanding-unevaluatedproperties-subschemas, understanding-additionalproperties-same-subschema, jsonschema-additionalproperties-adjacent, jsonschema-unevaluatedproperties-annotations
- validate-the-schema-strictly, supported: ajv-strict-unknown-keywords-fail, ajv-strict-mode-purpose, schemastore-strict-mode-quality, jsonschema-unknown-keywords-annotations, python-jsonschema-check-schema
- schema-paths-are-strings, supported: rfc3986-relative-reference, jsonschema-format-uri-reference, npm-main-relative-to-package-root
- schema-structure-kind-enum, slot (structure-kinds): schema-structure-kind-enum-prior, jsonschema-enum-keyword
- schema-depends-on-dot-paths, unsupported: schema-depends-on-dot-paths-prior
- depends-on-items-unique, supported: jsonschema-uniqueitems
- schema-has-positive-and-negative-tests, supported: schemastore-positive-negative-tests, json-schema-test-suite-purpose
- schema-association-declared, supported: vscode-schema-association, vscode-json-schemas-setting
- guideline-generated-from-schema, supported: cloudflare-docs-generated-from-schema
- uuid-pattern-accepts-either-case, new (SHOULD): rfc9562-case-insensitive-hex, rfc9562-hyphenated-hex-groups
- schema-patterns-are-anchored, new (SHOULD): jsonschema-pattern-not-anchored, understanding-anchor-patterns

Limitations recorded in research.json:
- **No source for the second half of schema-has-stable-absolute-id.** Nothing fetched says a new version's schema should be published beside the old one, so that half rests on release immutability by analogy.
- **The semver regex itself was never captured.** The fetch returned only semver.org's introduction to its suggested expression.
- **Part of closed-objects-keep-an-extension-point leans on a secondary source.** The claim that unevaluatedProperties sees subschema properties comes from Understanding JSON Schema, not the core specification.
- **No Windows or Android manifest guidance was fetched.**
- **Quotes passed through the fetch summariser.** Some are sentence fragments, and each claim says only what its fragment holds.
