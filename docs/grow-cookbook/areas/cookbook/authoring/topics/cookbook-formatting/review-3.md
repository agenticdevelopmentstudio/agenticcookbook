# Review: cookbook-formatting

## Findings

- `references.md` (Normative references, RFC 9562 line) and `artifact.json` `meta.references`: this round adds a link to RFC 4122 (`https://www.rfc-editor.org/rfc/rfc4122.html`) in both places. RFC 4122 is not among research.json `sources`, and no claim in research.json cites that page. The fact the line states, that RFC 9562 obsoletes RFC 4122, comes from RFC 9562's own page (claim `rfc9562-obsoletes-4122`). So the guideline lists a source no claim stands on. The author gave this same reason for dropping the Cargo "specifying dependencies" and "cargo package" links (disputes.md, L2.29). Those are the only two instances. Fix: remove `https://www.rfc-editor.org/rfc/rfc4122.html` from `artifact.json` `meta.references`, and in `references.md` keep "which obsoletes RFC 4122" as plain text with no link. That keeps the number L2.28 asked for, and `rfc9562-obsoletes-4122` carries the fact.

## Checked

- Every rule in `rules.md` ends with its citation, and every cited claim exists in research.json. A verdict names each cited claim. No rule cites a `-prior` claim. `cookr roles check` returns ok with 38 rules and no findings.
- The strength rule holds. The refuted claims are `jsonschema-enum-keyword`, `rfc3986-relative-reference` and `schemastore-recommends-draft-07`. Only SHOULD/MAY rules cite them (`cf-structure-kind`, `spec-paths-are-relative`, `schema-paths-are-strings`, `schema-declares-dialect`). The MUST rules (`cf-valid-json`, `manifest-is-utf8-without-bom`, `released-version-is-immutable`, `cf-no-circular-deps`) each rest on claims that research.md supports at MUST.
- No rule falls below the strength its research supports. Every rule matches research.md's stated strength. `schema-has-positive-and-negative-tests` is at SHOULD for both positive and negative tests and MAY for the Test Suite ("SHOULD and MAY", research.md). `closed-objects-keep-an-extension-point` and `depends-on-items-unique` are at MAY, as research.md says. The new `extended-objects-use-unevaluatedproperties` is at SHOULD. research.md says extending a closed object through `allOf` "therefore needs `unevaluatedProperties`", which supports at least SHOULD.
- The new rule `extended-objects-use-unevaluatedproperties` was split out of `closed-objects-keep-an-extension-point`. It cites claims that verdict names: `understanding-additionalproperties-same-subschema`, `understanding-unevaluatedproperties-subschemas`, `jsonschema-additionalproperties-adjacent` and `jsonschema-unevaluatedproperties-annotations`. It overlaps no other rule. It appears in the review bar's SHOULD list, has a build-bar line, has its own rationale entry and has a reviewer bullet.
- Every `supported` or `new` verdict has a rule citing its claims. No rule fixes a slot value. The examples and the reviewer bullet that give `^[a-z][a-z0-9-]*$`, `2` and `adc` present them as the team's settings, and those values match `slots.md`.
- The rationale added this round credits only sources that have claims. RFC 8259 (rfc8259-utf8-required, rfc8259-no-bom) and npm (npm-name-version-required, without the unsupported "only") are each backed by those claims. So are the JSON Schema 2020-12 unknown-keyword "should" (jsonschema-unknown-keywords-annotations), the format-annotation default (jsonschema-format-assertion-off-by-default), and ajv-formats supplying `uuid`, `date` and `uri-reference` (ajv-formats-uuid, whose claim and trust basis name all three). SchemaStore's positive and negative tests (schemastore-positive-negative-tests) and graphlib naming the cycle (graphlib-cycle-first-last-same) are backed the same way. The Cargo packaging clause is no longer credited.
- The closed-object list in `examples.md` (the top-level object, `context`, `structural-element`, `source`, `resource`, `context-entry`) matches every `"additionalProperties": false` in `references/cookbook.schema.json`.
- The new examples are consistent with the rules: the version table, the smallest manifest with a lower-case `id`, and the `['app.ui', 'app.store', 'app.ui']` cycle.
- `what-a-reviewer-looks-for.md`: the new and changed bullets match their rules. They cover bytes-first reading, the `^\d+\.\d+\.\d+$` example, released-version immutability, checks the schema cannot make, `format` relied on alone, anchoring with the 8-4-4-4-12 form, and `allOf` closed with `additionalProperties`.
- `a-complete-review-must-establish.md` lists all 4 MUST rules, all 30 SHOULD rules (including the new one) and all 4 MAY rules, and now closes with "A review passes when it establishes every item above."
- `a-build-must-establish.md` names each of the 38 rules once. The `enable-format-assertion` line reads redundantly ("without format assertion on, as it is while the validator runs without format assertion") but states the right check.
- `renames.json` matches `artifact.json` `rule_aliases` entry for entry. The new rule is an addition, not a rename. The summary (115 characters), tags, platforms and related fit the text.
- Disputes. I checked each one against research.json and routing.md. The claims `rfc3986-relative-path-reference`, `cargo-path-must-point-to-folder`, `dependency-graph-is-a-dag`, `go-import-cycles-illegal`, `topological-order-needs-dag` and `schemastore-validate-with-ajv` are absent. So are the Cargo "specifying dependencies" and "cargo package" pages. routing.md returns `cf-library-elements-consistent`, `schema-depends-on-dot-paths`, `cf-source-domains`, `cf-structure-present`, the library-tree rules, the code-root rules and `cf-dependencies-in-cookr-config` as unsupported, and it makes the old `type`, project-field, kind and format values slots.

## Rulings

- L2.1: fixed — the build bar now reads "`released-version-is-immutable`: no released version's contents changed without a new `version`".
- L2.2: disputed-accepted — routing.md returns `cf-library-elements-consistent` as unsupported, so under criteria 5 its absence is never a finding.
- L2.3: fixed — the rule and the build-bar line both say "optionally after a cookbook UUID and a slash".
- L2.4: fixed — the `enable-format-assertion` build line now says no field relies on `format` alone without format assertion on.
- L2.5: disputed-accepted — "relative-path references (no leading `/`)" rested on `rfc3986-relative-path-reference`, which is not in research.json. `rfc3986-relative-reference` covers relative references only, and `relative-paths-stay-inside-the-cookbook` keeps every resolved path inside the cookbook.
- L2.6: disputed-accepted — `schema-structure-kind-enum` was routed as a slot and renamed to `cf-structure-kind` (renames.json). Its "typed as written" value is now the team's `structure-kinds`, which the rule names.
- L2.7: disputed-accepted — routing.md returns `schema-depends-on-dot-paths` as unsupported. The dot-path sense survives in the examples.
- L2.8: disputed-accepted — the old MUST list names rules that were returned, made slots or replaced. The four MUST rules the research supports are each listed and kept.
- L2.9: fixed — "A review passes when it establishes every item above." closes the review bar.
- L2.10: fixed — the lead-in is back in `examples.md` with its manifest.
- L2.11: fixed — the `8f14e45f-…` `id` is back in the smallest-manifest example.
- L2.12: fixed — the version table's `1.2.3` row is restored.
- L2.13: fixed — the `01.2.3` row, with `^\d+\.\d+\.\d+$` still accepting it, is restored.
- L2.14: fixed — the `1.2` row is restored.
- L2.15: fixed — the `depends-on` cycle example and its `['app.ui', 'app.store', 'app.ui']` report are restored.
- L2.16: fixed — the intro carries "The schema checks the shape; cookr's code checks what a schema cannot … and reports every error it finds".
- L2.17: fixed — the parsing-comes-first sentence is in the `cf-valid-json` rationale.
- L2.18: fixed — the closed-ecosystem UTF-8/no-BOM sentence is in the rationale.
- L2.19: fixed — "Schema validation catches structural errors … before any semantic checks run" is in the `cf-schema-valid` rationale.
- L2.20: disputed-accepted — no claim in research.json covers `cargo package` building a package, and its page is not a research source. The rest of the sentence is carried in the `semantic-checks-in-code` rationale.
- L2.21: fixed — the one-error-at-a-time sentence is in the `cf-no-circular-deps`/`report-every-error` rationale.
- L2.22: fixed — the format-annotation sentence is in the `enable-format-assertion` rationale.
- L2.23: fixed — the rationale says "JSON Schema 2020-12 says unknown keywords should be treated as annotations … unless the schema is compiled strictly".
- L2.24: fixed — the new rule `extended-objects-use-unevaluatedproperties` and its rationale say a closed object cannot be extended through `allOf` with `additionalProperties`, while `unevaluatedProperties` can.
- L2.25: fixed — the broken-spec-paths sentence is in the paths rationale.
- L2.26: fixed — "Circular dependencies make build ordering impossible: a complete build order exists only for a graph without cycles" is in the rationale.
- L2.27: disputed-accepted — the library layout, source provenance and code roots belong to returned rules. `npm-name-version-required` says npm requires `name` and `version` to publish, not that npm requires nothing else, so the two "only"s go beyond the claim.
- L2.28: fixed — the references line now names RFC 4122. The link added with it is this round's new finding.
- L2.29: disputed-accepted — neither the Cargo "specifying dependencies" page nor the "cargo package" page is a research source or has a claim.
- L2.30: fixed — the `no-duplicate-member-names` rationale says a schema validator sees only the member its parser kept.
- L2.31: fixed — `version-is-semver` carries "(`1.2.3`, never `01.2.3`)".
- L2.32: disputed-accepted — "point at the exact file it names" rested on `cargo-path-must-point-to-folder`, which is not in research.json. The rule keeps the dot-segment resolution and the never-climbing-out check.
- L2.33: fixed — `cf-no-circular-deps` says "MUST NOT form circular dependencies, direct or indirect". The examples say each entry is an element's dot-path.
- L2.34: disputed-accepted — the old citations are not in research.json. The content is carried, citing graphlib, Bazel and Cargo claims that exist.
- L2.35: fixed — `enable-format-assertion` and its rationale say ajv-formats supplies `uuid`, `date` and `uri-reference`, which `ajv-formats-uuid` backs.
- L2.36: fixed — `examples.md` lists the six objects the schema closes, and the list matches `references/cookbook.schema.json`.
- L2.37: fixed — `validate-the-schema-strictly` ends "as JSON Schema 2020-12 says unknown keywords should be treated".
- L2.38: disputed-accepted — for the L2.5 reason. Resolution against the cookbook directory is now in the rule.
- L2.39: disputed-accepted — research.md supports positive and negative tests together at SHOULD, through `schemastore-positive-negative-tests`. Keeping negative tests at MAY would leave them below the strength their research supports. "ship with" and "every one run … with a real JSON Schema validator" are carried.
- L2.40: disputed-accepted — `cf-spec-paths-valid` was replaced from claims that do not require a file to exist, and `cf-source-domains` was returned as unsupported. The rest is carried in how-to step 4.
- L2.41: fixed — a reviewer bullet carries bytes-first reading, BOM refusal, UTF-8 decoding and repeated names caught before the schema.
- L2.42: fixed — reviewer bullets carry anchoring, the 8-4-4-4-12 form and the team's rdid pattern "after a leading letter".
- L2.43: fixed — a reviewer bullet carries `format` relied on alone and a silently missing checker package.
- L2.44: fixed — reviewer bullets carry the `^\d+\.\d+\.\d+$` semver failure and "contents changed without a new `version`".
- L2.45: fixed — `extended-objects-use-unevaluatedproperties` is SHOULD. The reviewer bullet flags `additionalProperties` "with no reason given".
- L2.46: disputed-accepted — cross-file `source.id` resolution came from the returned `cf-source-domains`. The rest of the bullet is carried.
- L2.47: disputed-accepted — the listed project rules are now team settings in `## Slots` (`manifest-type-value`, `project-required-fields`, `structure-kinds`) or returned rules (`cf-structure-present`, the library-tree rules, `cf-code-roots`, `cf-dependencies-in-cookr-config`). What remains is carried by the identity, project-field and settings reviewer bullets.

## Lint

/lint-artifact on cookbook/guidelines/cookbook/authoring/cookbook-formatting (guideline Cookbook Formatting 1.0.1, id 4c7be774-12c6-4bf0-a9ee-82e8633610dc; compliance source guideline-formatting/rules.md): RESULT CLEAN with 21 passes, 0 warnings and 0 failures.

- Every FM-01 to FM-13 frontmatter check passes, including FM-11a: `cookr validate` resolves every link in this artifact.
- GF-01 to GF-04 pass. There are 38 named rules, each with an RFC 2119 keyword. The roled parts are all present, the 7 slots are declared and named by rules, each informative part says so in its first sentence, and the scope statement holds no requirements.
- The cookbook-wide `cookr validate` reports 97 `unknown-claim` rows, all in other artifacts and none in cookbook-formatting.

lint: clean

verdict: fail
