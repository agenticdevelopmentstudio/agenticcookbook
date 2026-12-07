# Review: cookbook-formatting

## Findings

- `rules.md`, `cf-format-is-integer` and `schema-format-const` (and their lines in `a-build-must-establish.md`, `a-complete-review-must-establish.md` and the shared `rationale.md` entry): two rules require the same practice and are left separate (criteria 5, merge). `cf-format-is-integer` requires `format` to be "set to the team's `manifest-format-version`", and `schema-format-const` requires the schema to pin `format` to that same setting with `const`. The clause naming the slot is the author's addition: the routing made only `schema-format-const-2` a slot, and `cf-format-is-integer` was routed as a replace from `npm-lockfileversion-integer` alone, which says nothing about a team value. The guideline merges every other "manifest holds the team's value / schema pins or requires it" pair into one rule: `cf-type-field` (value + `const`), `cf-required-identity-fields` (absorbing `schema-required-identity`), `cf-structure-kind` (absorbing `schema-structure-kind-enum`) and `schema-rdid-pattern` (absorbing `cf-rdid-format`). The format pair is the only one left split, so the slot value is required twice. Fix: merge the two into one SHOULD rule (both are SHOULD, so the strength does not change), e.g. keep `cf-format-is-integer`: "The manifest's format version, `format`, SHOULD be an integer kept apart from the cookbook's semver `version`, set to the team's `manifest-format-version` and pinned in the schema with `const`. (claims: npm-lockfileversion-integer, jsonschema-const-keyword)". Map `schema-format-const` to `cf-format-is-integer` in `renames.json`, change `schema-format-const-2` to map to `cf-format-is-integer`, and update `rule_aliases`. Then drop the `schema-format-const` lines from the build bar and the review bar, and fold its rationale entry. Another fix that also clears the finding is to delete the "set to the team's `manifest-format-version`" clause from `cf-format-is-integer` and its build line, so that each rule requires a distinct practice.
- `how-to-keep-the-rules.md`, step 4: the how-to covers `relative-paths-stay-inside-the-cookbook` as "each `spec` resolves against the cookbook directory and stays inside it". The rule covers every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`). A builder who follows the how-to checks only `spec` and leaves resource and context paths unchecked for traversal (completeness). This is the only place the how-to narrows a rule's scope. Fix: make step 4 read "each `spec` resolves against the cookbook directory, and every relative path (`spec`, each resource's `path`, each context entry's `path`) stays inside it once canonicalized".

## Checked

- Every named rule ends with exactly one `(claim: …)`/`(claims: …)` citation, with nothing after it. Every cited id exists in research.json and is named by some verdict. No rule cites a `-prior` claim (scripted check over all 38 rules).
- Every `supported` and `new` verdict has its rule, under its own name or under the survivor that renames.json names: 30 supported plus the 2 new rules `uuid-pattern-accepts-either-case` and `schema-patterns-are-anchored`. Every `contradicted` and `slot` verdict also has its rule. No `unsupported` rule appears: all ten leave-outs, including `cf-source-domains`, `cf-code-roots` and `schema-depends-on-dot-paths`, are absent. Under criterion 4, `npm-changes-with-version` and `cargo-keep-strictly-acyclic`, both named in supported verdicts but cited by no rule, are not a gap.
- Strength. The MUST rules, `cf-valid-json`, `manifest-is-utf8-without-bom`, `released-version-is-immutable` and `cf-no-circular-deps`, each cite only claims that research.md says support MUST (RFC 8259 MUSTs; SemVer's MUST NOT with crates.io/npm permanence; DAG-only topological order). Every other rule is SHOULD or MAY, at or below its weakest claim.
- Refuted claims. None of the three carries MUST: `jsonschema-enum-keyword` in `cf-structure-kind` (SHOULD), `rfc3986-relative-reference` in `spec-paths-are-relative` (SHOULD) and `schema-paths-are-strings` (SHOULD/MAY), and `schemastore-recommends-draft-07` in `schema-declares-dialect` (SHOULD). No citation was dropped.
- Contradicted rules are rewritten from the routed claims at the strength research.md gives, never in their prior words:
  - `cf-schema-valid`, `cf-format-is-integer` and `cf-uuid-format` are SHOULD, and `cf-uuid-format` now names RFC 9562.
  - `cf-semver-fields` is merged into `version-is-semver`, with pre-release and build metadata allowed, not the old `^\d+\.\d+\.\d+$`.
  - `schema-version-pattern` now rejects a leading zero and admits pre-release and build metadata.
  - `cf-spec-paths-valid` becomes `spec-paths-are-relative` at SHOULD, with no "existing file" MUST.
- Slots. All seven routed slots are declared in `## Slots`, each with the values it takes: `manifest-identity-fields`, `manifest-format-version`, `rdid-pattern`, `manifest-type-value`, `project-required-fields`, `structure-kinds` and `schema-dialect`. Each is named by its rule, and no rule fixes a slotted value: no `2`, no `"cookbook"`, no kind list, no rdid regex and no dialect URI appear in `## Rules`. The team's current values appear only in `## Slots` and the informative examples, labelled as the team's settings. principle-formatting states them the same way, as `team-states-its-choices` asks.
- Merges and renames:
  - renames.json maps all seven merged or renamed names to live rules, and artifact.json's `rule_aliases` matches it.
  - Each merge keeps the lowest strength. `schema-required-identity` goes to `cf-required-identity-fields` at SHOULD, `cf-rdid-format` to `schema-rdid-pattern` at SHOULD, and `schema-structure-kind-enum` to `cf-structure-kind` at SHOULD.
  - `schema-dialect-2020-12` became `schema-declares-dialect`, `schema-format-const-2` became `schema-format-const`, and `cf-spec-paths-valid` became `spec-paths-are-relative`.
  - Not merges: the other manifest/schema pairs, `version-is-semver`/`schema-version-pattern`, `cf-uuid-format`/`schema-id-uuid-pattern` and `spec-paths-are-relative`/`schema-paths-are-strings`, each pair a value rule and a schema-keyword rule. Each anchoring clause restated in a pattern rule is at the same SHOULD as `schema-patterns-are-anchored`.
- No real splits or open questions (owner-list.md). No rule settles a split.
- Frontmatter:
  - The summary is 117 characters and describes the new text (UTF-8 JSON, the team's identity fields, UUIDs, semver, acyclic `depends-on`).
  - The tags (`cookbook`, `manifest`, `json-schema`, `validation`) and `platforms: []` fit the content.
  - `related` resolves in index.json to ingredient-formatting, guideline-formatting, requirement-keywords and rule-ownership-and-strength, the last three linked from the intro.
  - `references` equals research.json's 33 `sources` exactly.
- Roles. `cookr roles check` is ok: 38 rules, no findings. The build bar has exactly one line per named rule and none extra, and the review bar lists every MUST, SHOULD and MAY rule and every slot.
- Rationale gives each rule's strength from the research, including the by-analogy second half of `schema-has-stable-absolute-id`, which research.json's limitations record.
- Examples and how-to are correct against the rules:
  - The upper-case `id` is admitted by a mixed-case pattern.
  - The version pattern rejects `01.2.3` and admits `1.0.0-beta` and `1.0.0+build`, and is labelled a simplification of semver.org's.
  - `created` carries a `pattern` beside `format`.
  - The Python checks a BOM before decoding, catches duplicate names via `object_pairs_hook`, turns format assertion on, collects `iter_errors`, checks containment with `resolve()` + `is_relative_to`, and reads the cycle from `CycleError.args[1]`.
  - The how-to correctly notes that `check_schema` accepts unknown keywords, so strict Ajv compilation is needed.
- Recipe-quality criteria:
  - RFC 2119 keywords are upper-case and normative.
  - No weaker synonyms are used in `## Rules`.
  - Cross-references are `[rdid](cookbook:uuid)` links.
  - No `NEEDS REVIEW` markers are left.
  - Informative parts are labelled informative.
  - The compound rules (`report-every-error`, `schema-has-stable-absolute-id`, `closed-objects-keep-an-extension-point`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`) are supported rules kept as their verdicts were, not new bundling.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/cookbook-formatting`, with cookr run as instructed, found 0 errors and 0 warnings:
- `cookr validate --research <cookbook-formatting>` printed "Research passed." and exited 0.
- The cookbook-wide `cookr validate` passed frontmatter and links for all 401 artifacts, including this one. Index drift, compile, neutrality, host additions, guideline twins, guideline rules and roles were all ok. Its Research check failed only on other topics, none naming cookbook-formatting:
  - `prior-rule-kept` in activity-triggers, debug-mode and feature-flags;
  - `undeclared-slot` and `unknown-claim` in activity-triggers.
- `cookr roles check` on this folder: ok, 38 rules, no findings.

lint: clean

verdict: fail
