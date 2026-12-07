You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/cookbook-formatting`.

This is round 2 of at most 4: a scoped re-review, not a
fresh one.

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

The findings still open, to rule on:
- L1.1: Lossless failure: "`closed-objects-keep-an-extension-point`: an extension point, when added, is open for other tools, and a closed object extended through `allOf`, when closed with `unevaluatedProperties`, sees its subschemas' properties" (moved to ['extended-objects-use-unevaluatedproperties', 'what-a-reviewer-looks-for', 'intro']): judged fail by independent judge (opus): The extended-through-allOf half is kept (extended-objects-use-unevaluatedproperties, at SHOULD), but none of the targets says an extension point, when added, is open for other tools; that half is carried by the rule closed-objects-keep-an-extension-point and its line in a-build-must-establish.
- L1.2: Lossless failure: "`schema-structure-kind-enum`: `structure.kind` is typed as the rule writes it" (moved to ['rationale']): judged fail by independent judge (opus): The target rationale does not type `structure.kind`. cf-structure-kind (the rule's alias) keeps an `enum` at SHOULD with the values left to the structure-kinds slot, so nothing in the artifact carries the MUST typing with the fixed values app, library, plugin and widget. schema-structure-kind-enum was returned to the team, and this entry does not follow it.
- L1.3: Lossless failure: "`schema-depends-on-dot-paths`: `depends-on` is typed as the rule writes it" (moved to ['schema-paths-are-strings', 'guideline-generated-from-schema']): judged fail by independent judge (opus): None of the targets types `depends-on`: schema-paths-are-strings covers `spec` and `path`, and guideline-generated-from-schema says nothing of `depends-on`'s type. No rule or part of the artifact carries the MUST to type `depends-on` as an array of strings (examples says only that each entry names an element by its dot-path); the rule schema-depends-on-dot-paths was returned to the team, and this entry does not follow it.
- L1.4: Lossless failure: "Every MUST rule is kept, with no exception: `cf-valid-json`, `manifest-is-utf8-without-bom`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `cf-rdid-format`, `cf-type-field`, `cf-required-project-fields`, `cf-dependencies-in-cookr-config`, `cf-semver-fields`, `released-version-is-immutable`, `cf-structure-present`, `cf-structure-kind`, `cf-library-tree-is-arrangement`, `cf-library-elements-consistent`, `cf-spec-paths-valid`, `cf-source-domains`, `cf-no-circular-deps`, `cf-code-roots`, `cf-code-root-fields`, `cf-code-root-coverage`, `schema-required-identity`, `schema-format-const-2`, `schema-rdid-pattern`, `schema-version-pattern`, `schema-structure-kind-enum`, `schema-depends-on-dot-paths`" (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 67% of its content words; at least 80% needed
- L1.5: Lossless failure: "Every SHOULD rule is kept, or the change says why not: `no-duplicate-member-names`, `uuid-compared-not-parsed`, `version-is-semver`, `cf-library-tree-mirrors-code`, `relative-paths-stay-inside-the-cookbook`, `semantic-checks-in-code`, `report-every-error`, `schema-dialect-2020-12`, `schema-has-stable-absolute-id`, `schema-id-uuid-pattern`, `schema-source-id-pattern`, `schema-license-spdx`, `schema-date-format`, `enable-format-assertion`, `schema-closed-objects`, `validate-the-schema-strictly`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`" (moved to ['no-duplicate-member-names', 'uuid-compared-not-parsed', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Every listed SHOULD rule is still checked in a-complete-review-must-establish (schema-dialect-2020-12 under its alias schema-declares-dialect) except `cf-library-tree-mirrors-code`, which no rule or part of the artifact carries. It was returned to the team, and this entry does not follow it.
- L1.6: Lossless failure: "The smallest manifest, a source cookbook's identity and nothing else:" (moved to ['cf-type-field']): judged fail by independent judge (opus): The target cf-type-field says nothing of the smallest manifest. The lead-in is carried by the examples part (nearly verbatim) and by the rationale part ('The smallest manifest, a source cookbook's, holds its identity fields and nothing else').
- L1.7: Lossless failure: "A cookbook's `cookbook.json` is UTF-8 JSON that validates against `references/cookbook.schema.json` and carries the cookbook's identity (`format`, `id`, `rdid`); a project cookbook adds the fields and the structure tree it assembles." (moved to ['intro']): judged fail by independent judge (opus): The intro and the two followed rules keep UTF-8 JSON, the schema, the identity fields and the structure tree. Lost: 'a project cookbook adds the fields', which neither the intro nor either prior quote says; the rule cf-required-project-fields and its line in a-build-must-establish carry it.
- L1.8: Lossless failure: "It cannot make every check: standard JSON Schema has no way to compare one field with another, to look at the file system, or to read another file, so those checks run in code, as Cargo's packaging step checks a package by building it, beyond parsing its manifest." (moved to ['how-to-keep-the-rules', 'rationale', 'semantic-checks-in-code']): judged fail by independent judge (opus): The rationale keeps everything up to 'so those checks run in code', but the comparison with Cargo's packaging step, which checks a package by building it beyond parsing its manifest, is lost. No rule or part of the artifact carries it.
- L1.9: Lossless failure: "The `type` value, the project fields, `structure`, the `kind` values, the library layout, source provenance and code roots are this cookbook's own design; no outside source requires them, and npm, for one, requires only `name` and `version`, and only of a package it publishes." (moved to ['rationale']): the matched clause drops the word(s) 'only' (in "requires `name` and `version` to publish a package. npm requires a package's identity fields") | the word(s) 'only' (in "requires `name` and `version` to publish a package. npm requires a package's identity fields")
- L1.10: Lossless failure: "[RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html) and [RFC 4122](https://www.rfc-editor.org/rfc/rfc4122.html)" (moved to ['references']): the matched clause drops the number(s) 4122 (in 'UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.html')
- L1.11: Lossless failure: "[Cargo: the manifest format](https://doc.rust-lang.org/cargo/reference/manifest.html), [specifying dependencies](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html) and [cargo package](https://doc.rust-lang.org/cargo/commands/cargo-package.html)" (moved to ['references']): judged fail by independent judge (opus): references keeps only Cargo's manifest-format page. The 'specifying dependencies' and 'cargo package' links are lost; the Publishing and Dependency Resolution pages that replace them are different sources. No part of the artifact carries the lost two.
- L1.12: Lossless failure: "**semantic-checks-in-code**: A check standard JSON Schema cannot express (comparing one field with another, finding a cycle in `depends-on`, finding that a path or a `source.id` resolves) SHOULD be made in cookr's code on the parsed manifest, beyond schema validation, not through a non-standard keyword such as Ajv's `$data`. (claims: ajv-data-reference, cargo-package-verify-build, graphlib-cycle-error-reports-cycle, jsonschema-defined-over-json)" (moved to ['semantic-checks-in-code', 'intro', 'report-every-error']): judged fail by independent judge (opus): The rule semantic-checks-in-code keeps cross-field comparison, the depends-on cycle and path resolution, at SHOULD in the checking tool's code. It drops 'a `source.id` resolves' from the checks made in code, and neither intro nor report-every-error restores it. No rule or part of the artifact carries source.id resolution: cf-source-domains was returned to the team, and this entry does not follow it.
- L1.13: Lossless failure: "**closed-objects-keep-an-extension-point**: The schema MAY leave the manifest an open member for other tools' data, which cookr neither reads nor rejects, as Cargo leaves its `package.metadata` table open, so a property a newer tool adds need not be an error; a closed object meant to be extended through `allOf` MAY be closed with `unevaluatedProperties`, which sees the properties its subschemas declare, where `additionalProperties` sees only those declared beside it. (claims: cargo-metadata-ignored, schemastore-new-properties-should-not-error, additionalproperties-same-subschema, unevaluatedproperties-sees-subschemas)" (moved to ['closed-objects-keep-an-extension-point', 'extended-objects-use-unevaluatedproperties']): the matched clause drops its MAY (in 'A closed object meant to be extended through `allOf` SHOULD be closed with `unevaluatedProperties` rather than `additionalProperties`')
- L1.14: Lossless failure: "**schema-paths-are-strings**: The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative-path references (no leading `/`), resolved against the cookbook directory as a manifest's path is resolved against its manifest, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references. (claims: rfc3986-relative-path-reference, cargo-path-relative-to-manifest, jsonschema-uri-reference-format)" (moved to ['schema-paths-are-strings', 'rationale']): judged fail by independent judge (opus): Lost: 'relative-path references (no leading `/`)'. schema-paths-are-strings now says 'relative references', and an RFC 3986 relative reference includes an absolute-path reference starting with `/`. No rule or part says it directly; relative-paths-stay-inside-the-cookbook carries it only in effect, by refusing a path that resolves outside the cookbook directory.
- L1.15: Lossless failure: "**schema-has-positive-and-negative-tests**: The schema SHOULD ship with positive test manifests, which must validate, and MAY ship negative ones, which must fail, every one run against the schema with a real validator; the validator itself MAY be checked against the JSON Schema Test Suite. (claims: schemastore-test-files, schemastore-validate-with-ajv, json-schema-test-suite)" (moved to ['schema-has-positive-and-negative-tests', 'cf-schema-valid']): the matched clause drops its MAY (in 'and negative ones')
- L1.16: Lossless failure: "**Run the semantic checks in code** (`semantic-checks-in-code`): each `spec` resolves to an existing markdown file inside the cookbook directory (`cf-spec-paths-valid`, `relative-paths-stay-inside-the-cookbook`); each `source.id` resolves in its cookbook's `index.json` (`cf-source-domains`); `depends-on` has no cycle (`cf-no-circular-deps`)." (moved to ['how-to-keep-the-rules', 'intro', 'rationale']): judged fail by independent judge (opus): how-to-keep-the-rules keeps spec resolution against the cookbook directory, stay-inside and no cycle. Lost: that each `spec` resolves to an existing markdown file, and that each `source.id` resolves in its cookbook's `index.json`; the intro and rationale do not restore either. No rule or part carries them: cf-spec-paths-valid and cf-source-domains left with the research, and this entry does not follow them.
- L1.17: Lossless failure: "In Python, with python-jsonschema and the standard library's `graphlib`:" (moved to ['report-every-error', 'semantic-checks-in-code']): judged fail by independent judge (opus): The targets report-every-error and semantic-checks-in-code do not carry the lead-in. how-to-keep-the-rules carries it ('In Python, with python-jsonschema and the standard library's `graphlib`, ...').
- L1.18: Lossless failure: "Every `pattern` is anchored with `^` and `$`; the UUID patterns match the 8-4-4-4-12 hex-and-dash form; the rdid pattern admits only lowercase letters, digits and hyphens after a leading letter." (moved to ['what-a-reviewer-looks-for']): the matched clause drops the word(s) 'after' (in 'digits and hyphens.')
- L1.19: Lossless failure: "Checks the schema cannot make (path existence, paths climbing out with `..`, cycles, cross-file `source.id` resolution, one field compared with another) live in cookr's code and report every failure, not the first." (moved to ['what-a-reviewer-looks-for', 'uuid-compared-not-parsed']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps path existence, paths climbing out, cycles, field comparison, checks in code and reporting every failure, but drops 'cross-file `source.id` resolution'; uuid-compared-not-parsed does not restore it. No rule or part of the artifact carries it (cf-source-domains was returned, and this entry does not follow it).
- L1.20: Lossless failure: "The project rules hold: `type` is `"cookbook"`, the project fields are present, `structure` has a `description`, `structure.kind` is one of the four values, a library's tree is its arrangement, and code roots and dependencies live in `.cookr.json`, not `cookbook.json`." (moved to ['what-a-reviewer-looks-for']): the matched clause drops the number(s) 4 (in '`structure.kind` MUST be one of `app`')

1. Rule on every open finding above, in `## Rulings`, one line each:
   `- <id>: fixed|disputed-accepted|routed|open — <reason>`.
   - `fixed`: the change resolves it.
   - `disputed-accepted`: the author disputed it in disputes.md and is
     right. A dispute you reject is `open`, with why.
   - `routed`: the finding belongs to a named sibling topic and was recorded
     in that sibling's write-brief.md if it has not passed stage 4, or in its
     integrate.md if it has. Name the sibling in the reason.
   - `open`: it still stands.
2. Raise a new finding only on text the diff shows changed this round, or for
   a factual error against a cited claim (name the claim). Nothing else is
   reviewed again.
3. Never ask to reverse a fix an earlier round asked for unless you cite the
   claim that makes that fix wrong.
A new finding names every instance of its class in the changed text. A rule
returned to its team (left out) and the choice on a real split are never
findings (criteria 5); an unmerged overlap and a merge above the lower
strength are.

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/cookbook-formatting, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/cookbook-formatting/review.md:
- `# Review: cookbook-formatting`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the /lint-artifact result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.
