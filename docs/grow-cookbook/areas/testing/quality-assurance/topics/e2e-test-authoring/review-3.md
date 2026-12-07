# Review: e2e-test-authoring

## Findings

- `rationale.md`, isolation paragraph, sentence "Playwright, Cypress, Selenium and Fowler all ask for isolation in recommending words ("should", "do not"), so the isolation rules are SHOULD." This misstates `ks-se-no-shared-data`, which is cited by `e2e-no-shared-test-data` and reads "We must ensure that the tests are isolated from one another. Do not share test data." Selenium's isolation claim is worded as "must", not as a recommendation. That is the only instance in the changed text. The SHOULD strengths are still right, because each isolation rule also cites a claim worded "should" (`bp-pw-tests-isolated`, `bp-cy-run-independently`, `ks-se-any-order`), and a rule is at the strength of the weakest claim it cites. Fix: give that as the reason. For example: "Playwright, Cypress and Fowler ask for isolation in recommending words; Selenium writes "must", but each isolation rule also cites a "should" claim, so the isolation rules are SHOULD."

## Checked

- `intro.md`: the restored scope sentence names all nine sibling topics. The new link `4825088c-7d3a-4ef3-8c1b-c5b70b88da0d` (test-failure-triage) and `42220186-…` both resolve in `cookbook/index.json`, and `4825088c-…` was added to `related`.
- `rules.md`: **e2e-synthetic-data-not-real-user-data** now covers comments, and it stays SHOULD on the two Thoughtworks claims. **e2e-account-per-worker** ("one test account per parallel worker") matches `ks-pw-account-per-worker` ("one per parallel worker") and `ks-pw-different-accounts-when-state-changes`. Neither cites a refuted or `-prior` claim.
- `writing-a-spec.md`: step 1 now names the feature doc or plan as the test basis. Step 2 lists Playwright's `getByRole`, `getByText` and `getByTestId`. The Playwright line's new facts each match a claim: worker processes run in parallel (`ks-pw-account-per-worker` quote), HTTP and HTTPS mocking (`ks-pw-mock-network-har`), and projects with filters (`ks-pw-projects-environments`). No unsupported "by default" or HAR strict matching remains.
- `a-build-must-establish.md`: the changed lines for `e2e-isolate-test-state`, `hermetic-specs-mock-the-api`, `e2e-synthetic-data-not-real-user-data` and `e2e-account-per-worker` match their rules' strength and scope.
- `what-a-reviewer-looks-for.md`: the hermetic sentence now covers the interception API, third parties, a network stubbed in the main with true end-to-end specs for critical paths, a stable environment, and fork gating "where the team does so" (MAY). The secrets sentence covers credentials, tokens and API keys in fixtures, comments, mocked responses and build artifacts. The rationale check is under "Above all" and names the test basis. No rule is stated stronger than in rules.md.
- `rationale.md`: the claims behind the restored strength reasons are not refuted. Second check refuted only `pg-istqb-traceability`, `ev-kcd-byrole-number-one`, `bp-cy-multiple-assertions`, `bp-pw-ci-artifacts-sensitive` and `ks-cy-assertions-log-values`. The rationale names the refuted Dodds claim correctly, and it does not call refuted any claim that is not refuted.
- `rationale.md`: the quoted words match the claim quotes. These are Playwright's "should verify" and "not recommended", Selenium's "the preferred method", Microsoft's "typically needs container and scope information to be useful", Cypress's "typically", and Playwright's "recommended approach" for per-worker accounts.
- `rationale.md`: the sentence on sibling guidelines is accurate. properties-of-good-tests has `must-be-isolated` and `must-be-deterministic`, and flaky-test-prevention has `must-not-share-mutable-state`, `must-not-depend-on-execution-order` and `must-not-ignore-flaky-tests`.
- The author's disputes were checked against research.json and the second check. These items have no claim: `ks-wdio-role-selector`, `pg-asvs-no-secrets-in-repo`, ASVS 4.0.3, `getByLabel`, `find*` queries, Espresso-Intents, UI Automator clearing app data, a test double, "notoriously flaky", "happy path", "conditional logic", HAR strict matching, and the Espresso main page as a source. Also, `pg-apple-accessibility-identifier`, `pg-android-compose-finders`, the browser-context, fixture and Cypress-stub claims, and `ks-pw-account-per-worker` were not refuted. The owner list holds no split.
- Strength rule: no rule cites a refuted claim at MUST, and no rule cites a `-prior` claim. The three MUST/MUST NOT rules cite only `bp-pw-no-wait-for-timeout`, `ev-fowler-no-bare-sleeps`, `pg-android-must-register-idling-resource`, `pg-android-espresso-unaware-of-other-async` and `pg-asvs-no-secrets-in-source`.
- `artifact.json`: `summary` is 147 characters and describes the text. `tags`, `platforms` and `related` match the guideline.

## Rulings

- L2.1: fixed — a-build-must-establish's `e2e-isolate-test-state` line now adds "relies on no state another test left".
- L2.2: fixed — the line now says "stubs its network responses through the tool's interception API"; the dispute that the test-double wording has no claim is right (research.json holds no test-double claim).
- L2.3: fixed — intro.md restores the full scope sentence, test failure triage included.
- L2.4: fixed — rationale.md restores the sentence word for word.
- L2.5: fixed — rationale.md restores it, keeping "it does not know of" and the MUST reason.
- L2.6: fixed — the recommending-words reason and the sibling-guideline sentence are restored; the dispute is right that no browser-context or fixture claim was refuted.
- L2.7: fixed — restored with "a recommendation from one tool owner".
- L2.8: fixed — restored.
- L2.9: fixed — restored; the dispute is right that the Dodds selector-brittleness part has no claim (`ev-kcd-byrole-number-one` says only that *ByRole is number one).
- L2.10: fixed — restored; "explicit and implicit accessibility attributes" has no claim, as disputed.
- L2.11: disputed-accepted — `pg-apple-accessibility-identifier` was not refuted, and the test-id ranking follows merge R1.2 from `ks-tl-testid-last` and `ks-pw-test-id-when-no-role-or-text`. The reconciling sentence (Playwright "most resilient", Testing Library only where no role or text fits) is restored.
- L2.12: disputed-accepted — owner-list.md holds no split, and the ranking is the merged rule's binding carve-out from the claims.
- L2.13: fixed — the MAY reason is restored without the false refuted clause.
- L2.14: disputed-accepted — no claim says "happy path" or names a downside of stubbing; the critical-paths part is restored from `ks-cy-critical-paths-true-e2e`.
- L2.15: fixed — the "typically" reason and the test-pyramid sentence are restored; the refuted and owner-decides parts were false (no Cypress stub claim was refuted, and the owner list is empty).
- L2.16: fixed — restored word for word.
- L2.17: disputed-accepted — research holds ASVS 5.0 13.3.1 (`pg-asvs-no-secrets-in-source`), not 4.0.3 2.10.4, and the rationale gives the MUST NOT reason from it.
- L2.18: disputed-accepted — renames.json maps the old name to `e2e-no-secrets-in-source`, the real-user-data half is `e2e-synthetic-data-not-real-user-data` at SHOULD, and the ICO was dropped as a basis per R1.1.
- L2.19: fixed — restored.
- L2.20: fixed — restored.
- L2.21: fixed — restored.
- L2.22: fixed — restored with Selenium's page-loaded exception; the SHOULD reason is now that Fowler states a preference, because `ev-fowler-no-assertions-in-page-objects` was not refuted.
- L2.23: disputed-accepted — routing.md says to replace the contradicted rule from `pg-istqb-traceability`. That claim is refuted, so it cannot carry MUST, and a `-prior` claim is never evidence.
- L2.24: disputed-accepted — owner-list.md lists no real split and no open question, so no owner-decides sentence stands.
- L2.25: disputed-accepted — same as L2.17; references.md cites ASVS 5.0 V13 (13.3.1).
- L2.26: disputed-accepted — the cited claim ids are absent from research.json, and the practice is carried by `e2e-locators-user-facing-first`.
- L2.27: disputed-accepted — the claim ids are absent from research.json, and `e2e-locate-by-test-id` (MAY) carries the practice.
- L2.28: disputed-accepted — `hermetic-specs-mock-the-api` carries the practice, and the test-double wording has no claim.
- L2.29: disputed-accepted — `e2e-no-secrets-in-source` (MUST NOT, fixtures, comments and mocked responses) carries it on a claim that exists.
- L2.30: fixed — `e2e-account-per-worker` now reads as the lost sentence does.
- L2.31: disputed-accepted — `e2e-focus-on-what-lower-levels-miss` carries it, and "conditional logic" has no claim.
- L2.32: disputed-accepted — it cites `rationale-names-what-makes-assertion-correct-prior`, and old text is never evidence.
- L2.33: disputed-accepted — the no-ranking clause contradicts merge R1.2 and no owner split exists; what-a-reviewer-looks-for carries the AutomationId, structural-locator and CSS/XPath checks.
- L2.34: fixed — what-a-reviewer-looks-for restores the sentence (interception API, third party, stubbed in the main, stable environment, fork gating), without the test double, which has no claim.
- L2.35: disputed-accepted — no claim covers Testing Library's `find*` queries.
- L2.36: disputed-accepted — Espresso-Intents and test doubles have no claim, and step 5 keeps the supported tools.
- L2.37: fixed — the a-build line now covers fixtures, comments and mocked responses.
- L2.38: disputed-accepted — the MUST cannot stand on refuted `pg-istqb-traceability`, and a commit is not the test basis the claim names.
- L2.39: disputed-accepted — same as L2.38: the replaced rule is SHOULD, so a-complete-review-must-establish rightly lists three MUSTs.
- L2.40: disputed-accepted — examples.md carries the lead-in, and "steps" fits a table of wait, locator and secret rows.
- L2.41: disputed-accepted — "notoriously flaky" appears in no claim of research.json.
- L2.42: disputed-accepted — none of the claims cited by `e2e-wait-for-a-condition` was refuted, and the recommending-words reason is kept.
- L2.43: fixed — rationale.md now says why controlling the clock is a SHOULD, giving a corrected reason.
- L2.44: fixed — Selenium's parallel point is restored, and Playwright's parallelism is stated as its claim supports ("worker processes run in parallel").
- L2.45: disputed-accepted — `pg-android-fix-flaky-tests` says only to add retries and always fix flaky tests, not that a pass on retry marks a test flaky.
- L2.46: fixed — Selenium's "the preferred method" and Microsoft's point are restored; the Dodds part has no claim, as disputed.
- L2.47: fixed — the rationale restores "user-facing attributes and explicit contracts" and the could-not-be-MUST reason, tied to refuted `ev-kcd-byrole-number-one`; `ks-wdio-role-selector` is absent from research.json.
- L2.48: disputed-accepted — no WebdriverIO role-plus-name claim exists in research.json.
- L2.49: fixed — restored with Cypress added; the Android part has no claim, as disputed.
- L2.50: fixed — the impersonation point is restored, and the SHOULD reason is corrected to Playwright's "recommended approach", because the per-worker claim was not refuted.
- L2.51: fixed — the practitioner-source reason is restored.
- L2.52: disputed-accepted — the Espresso main page is not among research.json's sources.
- L2.53: disputed-accepted — rule `e2e-secrets-kept-from-browser` states the requirement, and the lost sentence's claim id is absent from research.json.
- L2.54: fixed — the rule now names fixtures, comments and mocked responses.
- L2.55: fixed — the rationale check is back under "Above all" and names the feature doc or plan; the commit stays out, per the accepted L2.38 dispute.
- L2.56: fixed — writing-a-spec step 1 now says it.
- L2.57: disputed-accepted — `getByLabel` appears in no claim; `getByText` and `getByTestId` are restored.
- L2.58: disputed-accepted — same as L2.12.
- L2.59: fixed — parallel workers, HTTP and HTTPS mocking and projects with filters are restored; HAR strict matching and "by default" have no claim.
- L2.60: disputed-accepted — same as L2.48.
- L2.61: disputed-accepted — Espresso-Intents and UI Automator clearing app data have no claim in research.json.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring` (v1.0.2), with cookr run as specified:
- The folder compiles cleanly. `cookr validate` fails repo-wide, but none of its findings (`unknown-claim`, `prior-rule-kept`) name this artifact. They are on other topics, such as exploratory-testing-charters and test-failure-triage.
- These checks pass: FM-01 to FM-13; GF-01 to GF-03; named kebab-case rules that cite claims; roles on the rules, writing-a-spec, examples, reviewer and build parts; informative notices on rationale, examples, writing-a-spec and references; and a dated Change History, newest first.
- The lint could not verify that every claim id cited in rules.md exists in research.json, because the worktree guard blocked it. I checked this separately: all 122 cited ids exist in research.json, and none is missing.
- [WARN] `informative-part-says-so`: what-a-reviewer-looks-for.md does not open by saying it is informative, if it counts as informative. It is a roled reviewer part, so this is a warning only.
- [WARN] `guideline-defines-scope`: the lint found no part labelled scope. The second intro paragraph states the scope ("This guideline covers …; It does not cover …"), so the rule is met, and this is not an error.
- GF-04 (Compliance section) does not apply to the roled-part layout.
- No lint error.

lint: clean

verdict: fail
