# Review: e2e-test-authoring

## Findings

- `rules.md` (criterion 2, source fidelity): two claims that supported verdicts name are cited by no rule, so they are left without a rule. Every instance:
  - `pg-ico-synthetic-data` (verdict `e2e-synthetic-data-not-real-user-data`, supported; trust 74, not refuted). research.md (Platform guidelines, "Security standards and regulators") records it as holding `e2e-synthetic-data-not-real-user-data` together with the Thoughtworks Radar. The rule cites only `ev-tw-production-data-hold, ev-tw-test-systems-less-protected`, and `rationale.md` says that the ICO's "consider" reaches only a MAY, so the SHOULD does not rest on it. That contradicts the research's own account of the claim. Fix: add `pg-ico-synthetic-data` to the rule's citation and drop that rationale sentence. If the author holds that the claim supports only MAY, the strength rule would then pull the rule to MAY, so dispute this finding instead.
  - `ks-pw-pom-higher-level-api` (verdict `e2e-page-objects-hold-no-assertions`, supported; trust 80): "page objects give a higher-level API and keep selectors in one place". No rule states this practice. `rationale.md` calls it "background to the rule, not part of it". Fix: either cite it in `e2e-page-objects-hold-no-assertions`, whose "Where a suite uses page objects" premise it grounds, or add a MAY rule such as `e2e-page-objects-keep-selectors-in-one-place` ("A suite MAY use page objects to give its specs a higher-level API and keep each selector in one place. (claim: ks-pw-pom-higher-level-api)"). A new rule also needs its `a-build-must-establish.md` line, its entry in the MAY list of `a-complete-review-must-establish.md`, and an updated rationale sentence.
- `a-build-must-establish.md`, line `e2e-sensitive-files-git-ignored`: the line adds "and stored authentication state lives in a git-ignored directory". The rule only requires that a file holding secrets or stored authentication state be git-ignored, and says nothing about a directory. A build that git-ignores the auth-state file itself keeps the rule but fails this line. Fix: say "each local file holding secrets or stored authentication state is git-ignored".
- Sibling topics, routed by the orchestrator and not this topic's to fix (criterion 7; cookbook-compliance `must-not-contradict-applicable-guidelines`, cross-recipe-consistency). This guideline's research supports only SHOULD for the E2E forms of isolation, determinism and fixing flaky tests: `write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`. Two siblings state the same practices as MUST or MUST NOT with no research citation:
  - `adc.guideline.testing.properties-of-good-tests` (e5af9ba5-f484-40c3-9738-470090f5241c): `must-be-isolated`, `must-be-composable`, `must-be-deterministic`.
  - `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379): `must-not-share-mutable-state`, `must-not-depend-on-execution-order`, `must-not-ignore-flaky-tests`, `must-treat-intermittent-failure-as-p1`.

  A spec can depart from this guideline's SHOULD as permitted and still break the sibling's MUST. This guideline's rationale already discloses the gap. Fix, in those siblings: re-check those rules' strength against research when they are grown under `/grow-cookbook`.

## Checked

- Every named rule (52) ends with exactly one `(claim: …)` or `(claims: …)` citation with nothing after it, and every cited id is a claim in research.json that some verdict names. No rule cites a `-prior` claim.
- Strength rule: no rule that cites a refuted claim carries MUST. The refuted claims are `pg-istqb-traceability`, `ev-kcd-byrole-number-one`, `bp-cy-multiple-assertions`, `bp-pw-ci-artifacts-sensitive` and `ks-cy-assertions-log-values`. The rules citing them are `rationale-cites-assertion-source`, `e2e-locators-user-facing-first`, `e2e-multiple-assertions-per-test`, `e2e-ci-artifacts-treated-as-sensitive` and `e2e-secrets-out-of-ci-logs`, and all are SHOULD or MAY. No "citation dropped" corrections apply.
- The three MUST/MUST NOT rules rest on claims that require them: `e2e-wait-on-conditions-not-time` (Playwright "Never wait for timeout", Fowler "Never use bare sleeps"), `e2e-register-long-running-work` (Espresso "you must register") and `e2e-no-secrets-in-source` (ASVS "must not be included"). research.md holds all three at MUST or MUST NOT.
- Each SHOULD and MAY rule follows from its cited claims at the stated strength. MAY is used where the sources say "consider" or only describe a capability: lint rule, Compose finders, tag or project selection, fork gating, secrets detection, standard test secrets, separate production secrets, multiple assertions and annotations.
- Every supported and new verdict has a rule under its own name or a recorded rename. All nine new verdicts are written: `e2e-role-locator-with-accessible-name`, `e2e-no-positional-locators`, `e2e-use-retrying-assertions`, `e2e-lint-for-fixed-waits`, `e2e-multiple-assertions-per-test`, `e2e-ci-artifacts-treated-as-sensitive`, `e2e-one-secret-per-value` and `e2e-detect-secrets-before-commit`, plus `e2e-test-id-only-when-role-or-text-cannot-locate`, merged into `e2e-locators-user-facing-first`.
- Routing: the contradicted `rationale-names-what-makes-assertion-correct` is rewritten from `pg-istqb-traceability` at SHOULD. It is merged into `rationale-cites-assertion-source` as the same practice, not kept in its prior words (it was MUST with "is a fail"). There are no slots, no splits and no leave-outs to honour.
- Merges are at the lowest strength and recorded in `renames.json` and `rule_aliases`. `no-credentials-or-real-user-data` → `e2e-no-secrets-in-source` (MUST NOT; real-user-data moved to the SHOULD synthetic-data rule). `e2e-env-file-git-ignored` and `e2e-stored-auth-state-git-ignored` → `e2e-sensitive-files-git-ignored` (SHOULD). `e2e-do-not-repeat-lower-level-assertions` → `e2e-focus-on-what-lower-levels-miss` (SHOULD). `e2e-test-id-only-when-role-or-text-cannot-locate` → `e2e-locators-user-facing-first` (SHOULD, the narrower test-id fallback binds). `rationale-names-what-makes-assertion-correct` → `rationale-cites-assertion-source` (SHOULD).
- No two remaining rules require the same practice. `e2e-wait-on-conditions-not-time` (forbid fixed waits) and `e2e-wait-for-a-condition` (how to wait) are distinct. So are `e2e-control-database-data` and `e2e-live-environment-held-stable`, `e2e-dedicated-test-accounts` and `e2e-account-per-worker`, and `e2e-no-secrets-in-source` and `e2e-credentials-from-environment`. `e2e-avoid-dom-structure-locators` and `e2e-prefer-unique-id-to-css-to-xpath` do not conflict, since the latter governs only the structural fallback, as research.md says.
- Roled parts are present and in order: intro, Rules, Writing a spec (how-to), Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References, Change History. `cookr roles check` is ok, with 52 rules, no findings and four skills compiled.
- `a-build-must-establish.md` has exactly one line per named rule and no line naming a non-rule. `a-complete-review-must-establish.md` lists every rule under its correct strength (3 MUST/MUST NOT, 39 SHOULD/SHOULD NOT, 10 MAY).
- `cookr validate` reports no finding for this topic. Its failures are all in other topics (prior-rule-kept, undeclared-slot).
- Frontmatter: `summary` is 142 characters and describes the new text. `tags` and `platforms` (web, ios, macos, android, windows) match the rules. `related` holds exactly the nine guidelines the intro links by UUID, and all resolve.
- Behavioural requirements: rules use upper-case RFC 2119 keywords, each is testable, and platform APIs are named only in platform-scoped rules (Espresso, Compose, Windows UI Automation, Cypress `cy.session`, GitHub Actions) or as "such as" examples.
- The informative parts (Writing a spec, Examples, Reviewer focus, Rationale) agree with the rules. The rationale explains each SHOULD and each MAY, and each refuted claim's effect on strength.
- References list every source cited by the claims the rules use.

## Lint

/lint-artifact linted `e2e-test-authoring` as a guideline against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`. Its `cookr validate` reported nothing for this artifact.

- PASS: FM-01 to FM-13 (meta fields, index entry with rdid `adc.guideline.testing.quality-assurance.e2e-test-authoring`, H1 matches title, UUID links resolve, change history well-formed, no placeholders).
- PASS: `gf-summary-statement`, `conformance-statement`, `guideline-defines-scope`, `scope-at-beginning`, `scope-holds-no-requirements`, `gf-roled-parts`, `informative-part-says-so`, `references-marked-normative-or-informative`, `gf-named-rules`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `gf-rfc-keywords`, `one-requirement-per-rule`, `rule-in-standardized-form`, `gf-rule-cites-research`, `rule-has-rationale`, `conv-rationale-to-references`, `declare-values-left-to-implementer`, `consistent-reference-layout`.
- WARN `keep-rule-lists-short`: "Locators" has 9 rules, "Secrets" 11 and "Determinism and waiting" 8, against a limit of 7 where it can be kept.
- WARN `change-history-not-commit-log`: the 1.0.1 and 1.0.0 rows are near-duplicates. Change History is left to stage 5's `cookr bump`.
- WARN `test-assertion-per-rule`: the review-bar part is one dense list.
- Not checkable from the files: `released-versions-immutable`.

```
=== LINT SUMMARY ===
Artifact: e2e-test-authoring
Type: guideline
Pass: 30 | Warn: 3 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: fail
