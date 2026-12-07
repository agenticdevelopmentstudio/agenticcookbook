# Review: cookbook-formatting

## Findings

none

## Checked

- `rules.md`: `schema-format-const` is gone and `cf-format-is-integer` is the one merged rule. It reads "SHOULD be an integer kept apart from the cookbook's semver `version`, set to the team's `manifest-format-version` and pinned in the schema with `const`. (claims: npm-lockfileversion-integer, jsonschema-const-keyword)". Both merged rules were SHOULD, so the merge is not stronger than the weaker of them.
- Both cited claims exist in research.json, and verdicts name them: `npm-lockfileversion-integer` (cf-format-is-integer, schema-format-const-2) and `jsonschema-const-keyword` (cf-type-field, schema-format-const-2). No cited claim was refuted or is a `-prior` claim. npm's integer `lockfileVersion` and `const` pinning one value support the rule at SHOULD.
- The `manifest-format-version` slot is declared in `slots.md` and named by `cf-format-is-integer`, which fixes no value. The value `2` appears only in the informative examples, as the team's setting.
- `renames.json` maps both `schema-format-const` and `schema-format-const-2` to `cf-format-is-integer`. `artifact.json` `rule_aliases` matches it entry for entry.
- No part of the guideline mentions `schema-format-const` anywhere except `rule_aliases`.
- `a-build-must-establish.md`: the `cf-format-is-integer` line now covers the integer, the team value, not semver and the `const` pin. The `schema-format-const` line is removed. The build bar names each of the 37 rules exactly once (`cookr roles check`: ok, 37 rules, no findings).
- `a-complete-review-must-establish.md`: `schema-format-const` is dropped from the SHOULD list, and `cf-format-is-integer` stays.
- `rationale.md`: the format entry is folded into a single `cf-format-is-integer` entry. It is consistent with the claims and states SHOULD and the slot.
- `what-a-reviewer-looks-for.md`: the `format` focus line, about a string or semver value or a missing pin to `manifest-format-version`, still matches the merged rule.
- `how-to-keep-the-rules.md`, step 4: it now covers every relative path (`spec`, each resource's `path`, each context entry's `path`), canonicalized and kept inside the cookbook directory. This matches the scope of `relative-paths-stay-inside-the-cookbook` and its build-bar line. Resolving `spec` against the cookbook directory still serves `spec-paths-are-relative`.
- The changed text adds no new overlap, no new strength above its claims and no new value fixed for a slot.

## Rulings

- R1.1: fixed — `schema-format-const` is merged into `cf-format-is-integer` at SHOULD, citing npm-lockfileversion-integer and jsonschema-const-keyword. renames.json and rule_aliases map both `schema-format-const` and `schema-format-const-2` to it. Its lines are dropped from the build bar and the review bar, and its rationale entry is folded.
- R1.2: fixed — how-to step 4 now checks every relative path (`spec`, each resource's `path`, each context entry's `path`) for staying inside the cookbook once canonicalized, matching the rule's full scope.

## Lint

/lint-artifact on cookbook/guidelines/cookbook/authoring/cookbook-formatting (Cookbook Formatting 1.0.1, id 4c7be774-12c6-4bf0-a9ee-82e8633610dc): CLEAN, FAIL 0, WARN 4.

- Mechanical checks pass. `cookr compile` succeeds. `cookr validate` passes all 401 artifacts on frontmatter and links, with no index drift and valid roles. The build bar cites exactly its rules. All 37 rules carry claims that exist in research.json (119 claims), each rule has an RFC 2119 keyword, and all 7 slots are declared and used.
- Shared checks FM-01 to FM-13 and the GF checks pass.
- WARN `one-requirement-per-rule`: these rules carry two keywords: `manifest-is-utf8-without-bom`, `cf-required-identity-fields`, `version-is-semver`, `schema-version-pattern`, `report-every-error`, `schema-has-stable-absolute-id`, `closed-objects-keep-an-extension-point`, `schema-paths-are-strings` and `schema-has-positive-and-negative-tests`.
- WARN `keep-rule-lists-short`: "Identity and version" has 10 rules and "The schema" has 15. The review-bar and build-bar lists have 29 and 37 items.
- WARN `scope-at-beginning`: the scope statement is the third paragraph of the intro.
- WARN `rule-in-standardized-form`: some rules, such as `version-is-semver`, are long compound sentences. The lint agent judged this by reading.

lint: clean

verdict: pass
