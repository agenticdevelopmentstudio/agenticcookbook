# Review: cookbook-formatting

## Findings

- `what-a-reviewer-looks-for.md`: two lines changed this round tie a slot's value to the examples' illustrative setting. Round 1 passed this part because it named no slot value and said only "the team's `<slot>`" (criterion 5). The two instances:
  1. "An `rdid`, `type` or `structure.kind` outside the team's settings, such as a `structure.kind` that is not one of the four values the examples' `structure-kinds` setting lists". A value outside the examples' four is an instance of "outside the team's settings" only when the team set `structure-kinds` to those four. A reviewer working for a team with other kinds would flag a valid manifest. The `structure-kinds` value is the team's to set.
  2. "an rdid pattern other than the team's `rdid-pattern`, which in the examples admits only lowercase letters, digits and hyphens after a leading letter". This gives the reviewer check a concrete `rdid-pattern` value. The value is the team's.

  Fix: delete both added clauses and keep "outside the team's settings" and "other than the team's `rdid-pattern`". Lossless stays covered without them. The L1.18 entry follows `schema-rdid-pattern`, whose prior quote holds the full pattern. The L1.20 entry follows `cf-structure-kind` and its siblings, whose prior quotes hold the four values; it was judged pass on that basis. The examples part already shows the four values and the pattern as one team's illustrative setting.
- `what-a-reviewer-looks-for.md`, the `"additionalProperties": false` line: "an object meant to be extended through `allOf` closed with `additionalProperties` rather than `unevaluatedProperties`, with no reason given". This round `extended-objects-use-unevaluatedproperties` became MAY, and that change is right: research.md says "Supports closed-objects-keep-an-extension-point at MAY". The rule, the build bar ("where taken"), the review bar (MAY list) and the rationale all moved to MAY. The reviewer focus still flags an untaken MAY as a defect that needs a reason, which is the SHOULD treatment. It now contradicts the rule's strength. Fix: drop the clause, or limit it to a schema that takes the rule, e.g. "where `extended-objects-use-unevaluatedproperties` is taken, an object extended through `allOf` closed with `additionalProperties`".

## Checked

- Disputes, checked against research.json:
  - L1.8: `cargo-package-verify-build` is not a claim in research.json, and research.json's sources list no Cargo page other than manifest.html, publishing.html and resolver.html. The rest of the sentence is carried by `semantic-checks-in-code`, which cites `jsonschema-no-core-keyword-loads-input`, `ajv-data-option` and `ajv-nonstandard-not-portable` (all present), and by its rationale line.
  - L1.11: research.json lists only the three Cargo pages above, and they match the Cargo URLs in references and in `meta.references`. The specifying-dependencies and cargo-package pages back no claim.
  - L1.14: `rfc3986-relative-path-reference` and `cargo-path-relative-to-manifest` are not claims in research.json. `schema-paths-are-strings` cites `jsonschema-format-uri-reference`, `rfc3986-relative-reference` and `npm-main-relative-to-package-root`. None of the three excludes a leading `/`, and `rfc3986-relative-reference` is refuted by the second check. `relative-paths-stay-inside-the-cookbook` keeps the effect.
  - All three are recorded in lossless.json `dropped`, each with that reason.
- The lossless run: `cookr roles lossless` at base b4b0dac reports judged-fail 0, the 3 dropped entries unjudged, the 3 lead-in retargets unjudged, and 71 stale pins (text changed since judging). Stage 5 re-judges these. None is a new defect in the text.
- Strength changes this round match research.md:
  - `extended-objects-use-unevaluatedproperties` is MAY, as research.md says the closed-objects/extension-point verdict is supported at MAY.
  - In `schema-has-positive-and-negative-tests`, positive manifests are SHOULD and negative manifests and the test suite are MAY, as research.md says the rule is supported "at SHOULD and MAY".
  - The rationale, build bar and reviewer focus follow the negative-test change consistently.
- Review bar against rule strengths, by script: MUST 4, SHOULD 29 and MAY 5 match the 38 rules exactly. Merging the MUST and SHOULD bullets lost no rule. The build bar has one line per rule (38/38).
- The rationale restores L1.9's sentence: the library layout, source provenance and code roots as the cookbook's own design, and npm's "requires only `name` and `version`, and only of a package it publishes". The words are consistent with `npm-name-version-required` and its npm page context. "graphlib, in Python's standard library" is a rewording only.
- References: RFC 9562 now links RFC 4122 as the RFC it obsoletes, which fixes L1.10. The fact comes from `rfc9562-obsoletes-4122`.
- The new example (`"type": "cookbook"`, `structure.kind` `app`) sits in the informative examples part and names the setting as a team's. That is fine under criterion 5. Only the reviewer-focus echo of it is a finding.
- `cookr roles check`: ok, 38 rules, no findings, all four skills compile.
- Frontmatter: `summary` (117 characters), `tags`, `platforms` and `related` still fit the text. No rule cites a `-prior` claim, and no returned rule reappears.

## Rulings

- L1.1: fixed — the entry now also targets `closed-objects-keep-an-extension-point`, which carries the open-for-other-tools half the judge found missing.
- L1.2: fixed — the entry follows `schema-structure-kind-enum`, a slot-routed rule renamed into `cf-structure-kind` whose old value returns to the team. Its absence is not a loss (criterion 5).
- L1.3: fixed — the entry follows `schema-depends-on-dot-paths`, which was returned to the team.
- L1.4: fixed — the entry follows every returned and replaced rule it lists and was judged pass. It remains only a stale pin for stage 5.
- L1.5: fixed — the entry follows `cf-library-tree-mirrors-code`, which was returned to the team.
- L1.6: fixed — the lead-in was retargeted to `cf-required-identity-fields`, the rule its example illustrates. The examples part keeps the lead-in nearly word for word.
- L1.7: fixed — the entry was retargeted to add `cf-required-project-fields`, the target the judge named as carrying "a project cookbook adds the fields".
- L1.8: disputed-accepted — the Cargo comparison rests on `cargo-package-verify-build`, which is not in research.json, from a page research does not list. The rest is carried by `semantic-checks-in-code`.
- L1.9: fixed — the rationale restores the library layout, source provenance, code roots and both of npm's "only"s.
- L1.10: fixed — references now links RFC 4122 beside RFC 9562.
- L1.11: disputed-accepted — research.json lists only Cargo's manifest, publishing and resolver pages. The two lost links back no claim.
- L1.12: fixed — the entry follows `cf-source-domains`, which was returned to the team, so `source.id` resolution left with it.
- L1.13: fixed — `extended-objects-use-unevaluatedproperties` is now MAY, the strength research.md gives. See the finding on the reviewer-focus line that was left at SHOULD treatment.
- L1.14: disputed-accepted — `rfc3986-relative-path-reference` and `cargo-path-relative-to-manifest` are not in research.json. No cited claim excludes a leading `/`.
- L1.15: fixed — negative test manifests are MAY again in the rule, the build bar, the reviewer focus and the rationale.
- L1.16: fixed — the entry follows `cf-spec-paths-valid` (replaced) and `cf-source-domains` (returned).
- L1.17: fixed — the lead-in was retargeted to the rules its code shows (`report-every-error`, `cf-no-circular-deps`, `semantic-checks-in-code`). how-to-keep-the-rules also keeps it word for word.
- L1.18: fixed — the entry follows `schema-rdid-pattern`, whose prior quote holds "after a leading letter". The reviewer-focus wording added for it is a new finding.
- L1.19: fixed — the entry follows `cf-source-domains` (returned).
- L1.20: fixed — the entry follows the returned and replaced project rules, whose prior quotes hold the four values, and was judged pass. The reviewer-focus wording added for it is a new finding.

## Lint

The /lint-artifact skill linted `cookbook/guidelines/cookbook/authoring/cookbook-formatting` with cookr run exactly as the prompt gives it. Result: 0 errors, 0 warnings, CLEAN.

- `cookr compile` compiled 1 of 1.
- `cookr roles check`: ok, 38 rules, no findings.
- Frontmatter FM-01 to FM-13: all pass. The index entry matches the folder, links resolve, Change History is complete, and there is no placeholder text.
- Guideline checks: 38 named rules, each citing claims, and all 7 slots declared and used. All roled parts are present, and references are split into normative and informative.
- Repo-wide `cookr validate` fails, but only on other artifacts: 24 errors in `guidelines/testing/flaky-test-prevention` and `guidelines/testing/properties-of-good-tests`, and 5 `prior-rule-kept` warnings in the feature-management guidelines. None touches this topic.

lint: clean

verdict: fail
