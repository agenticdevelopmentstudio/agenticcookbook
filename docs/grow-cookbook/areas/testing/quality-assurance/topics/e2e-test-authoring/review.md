# Review: e2e-test-authoring

## Findings

none

## Checked

- `rules.md`: **e2e-wait-on-conditions-not-time** (MUST NOT) now cites only `bp-pw-no-wait-for-timeout` ("Never wait for timeout") and `ev-fowler-no-bare-sleeps` ("Never use bare sleeps"), both of which forbid outright. `bp-cy-no-arbitrary-wait` and `ks-wdio-no-pause` moved to the SHOULD **e2e-wait-for-a-condition**.
- `rules.md`: **e2e-no-secrets-in-source** (MUST NOT) cites only `pg-asvs-no-secrets-in-source`. `bp-cy-no-hardcoded-secrets` is still cited by the SHOULD **e2e-secrets-kept-from-browser**, whose reworded clause ("so that the value is not exposed to the browser context") matches `bp-cy-env-for-sensitive-values` ("doesn't automatically expose values to the browser context").
- `rules.md`: **e2e-synthetic-data-not-real-user-data** stays SHOULD and cites only the two Thoughtworks claims. "Fake data is a safer approach" and the Hold ring support a SHOULD.
- `rules.md`: merged **e2e-locators-user-facing-first** is SHOULD. Its citation is the union of both former rules' claims. The narrower test-id carve-out, covering cases where role or text cannot locate the element or a text change ought not to fail the test, matches `ks-tl-testid-last`, `ks-pw-test-id-when-no-role-or-text`, `bp-cy-contains-when-content-matters` and `ks-pw-test-id-resilient`, and it binds. `renames.json` maps `e2e-test-id-only-when-role-or-text-cannot-locate` to it. No part still contains the merged-away name.
- `a-build-must-establish.md`: the `e2e-locators-user-facing-first` line includes the carve-out. The merged-away name is removed from both bars.
- `rules.md`: **e2e-page-objects-hold-no-assertions** now states one behaviour, no assertion beyond a page-loaded check, and its build-bar line checks exactly that. `ks-pw-pom-higher-level-api` was dropped from it, and the rationale presents the higher-level API as background.
- `rationale.md`: the changed waiting, locator, secrets, synthetic-data, page-object and traceability sentences agree with the new citations and strengths. No sentence names an old rule in a garbled rename. The "consider" from the ICO is stated as reaching only a MAY. Cypress's claim is quoted correctly as covering hardcoding secrets in test files or exposing them to the browser context (`bp-cy-no-hardcoded-secrets`).
- `intro.md` and `what-a-reviewer-looks-for.md`: the "never" on DOM-structure, styling and positional locators is replaced ("avoiding"; "not ... unless a stated departure applies"). The "never" stays on fixed waits and secrets in source, which are MUST NOT.
- `artifact.json`: `meta.summary` is 147 characters and describes the new text.
- Strength rule: no changed rule cites a refuted claim at MUST, and no changed rule cites a `-prior` claim.

## Rulings

- R1.1: fixed — the two MUST NOT rules cite only claims that forbid, the Cypress and WebdriverIO claims moved to the SHOULD, `pg-ico-synthetic-data` was dropped from the SHOULD synthetic-data rule, and the rationale was updated to match.
- R1.2: fixed — the two rules were merged into SHOULD `e2e-locators-user-facing-first` with the binding test-id carve-out and the union of citations, the rename was recorded in renames.json, and the old name was removed from both bars and the rationale.
- R1.3: fixed — the secrets and traceability sentences no longer name an old rule. They say the secrets rule covers secrets only, and that the contradicted MUST was replaced from the ISTQB claim and is one rule at SHOULD.
- R1.4: fixed — intro.md says "avoiding the DOM structure", and what-a-reviewer-looks-for.md says "not by ... unless a stated departure applies".
- R1.5: fixed — the higher-level-API clause and `ks-pw-pom-higher-level-api` were dropped from the rule, and the build-bar line covers the one remaining behaviour.
- R1.6: fixed — the summary is now 147 characters.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring` (v1.0.2), using cookr as specified: Pass 22 | Warn 2 | Fail 0, RESULT: CLEAN.
- [WARN] `keep-rule-lists-short`: "Secrets" has 11 rules and "Locators" has 9.
- [WARN] Name style: `rationale-cites-assertion-source` does not have the `e2e-` prefix.
- FM-01 to FM-13, FM-11a (no `cookr validate` finding names this artifact) and all guideline-formatting checks pass.

lint: clean

verdict: pass
