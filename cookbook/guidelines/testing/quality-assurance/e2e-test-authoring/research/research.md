# Research: e2e-test-authoring

Research for `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring`, a whole-topic re-run at base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, researched and accessed 2026-12-06. Every finding names the claim in `research.json` that holds its quote and citation. Of the 47 rules verified, 46 are supported at their stated strength and one, `rationale-names-what-makes-assertion-correct`, is contradicted: its sources support SHOULD, not MUST. Nine practices no rule covers are recorded as new rules. No verdict is a split, so there are no open questions.

## Best practices

**Determinism and waiting.** A spec never waits for a fixed time. Playwright's API reference says never to wait for a timeout, because tests that wait for time are inherently flaky (`bp-pw-no-wait-for-timeout`). Cypress calls arbitrary waits an anti-pattern (`bp-cy-no-arbitrary-wait`). Together with Selenium, WebdriverIO, Android and Fowler (below), this holds `e2e-wait-on-conditions-not-time` at MUST NOT, and `write-deterministic-specs` at SHOULD. Instead a spec waits on a condition: web-first assertions wait until the expected condition is met (`bp-pw-web-first-assertions-wait`), and Cypress guards each step with route aliases or assertions (`bp-cy-wait-on-explicit-condition`). Two practices no rule covers come from here:

- Cypress's lint rule flags numeric waits at lint time (`bp-cy-lint-fixed-waits`). This is new rule `e2e-lint-for-fixed-waits`, supported at MAY.
- Cypress tells E2E authors not to write unit-test-shaped tests but to add multiple assertions (`bp-cy-multiple-assertions`). This is new rule `e2e-multiple-assertions-per-test`, supported at MAY.

**Test state.** Each test is completely isolated, with its own storage, data and cookies (`bp-pw-tests-isolated`), and can run on its own and still pass (`bp-cy-run-independently`). State is cleaned before a test runs, not after (`bp-cy-clean-state-before`); Cypress's reference app re-seeds its database before each test (`bp-cy-reseed-database`). A spec that uses a database controls the data, and a staging environment it uses is kept from changing (`bp-pw-control-database-data`). Login and application state are set up programmatically (`bp-cy-programmatic-login`). These hold `e2e-isolate-test-state`, `e2e-control-database-data`, `e2e-reset-state-before-each-test`, `e2e-set-up-state-programmatically` and `e2e-live-environment-held-stable`.

**Traces.** CI failures are debugged from the trace viewer, not from videos and screenshots (`bp-pw-trace-viewer-for-ci`), and traces are recorded on the first retry of a failed test (`bp-pw-trace-on-first-retry`). This holds `e2e-trace-on-ci-failure`.

**What the spec tests.** The spec verifies what the end user sees, not implementation details (`bp-pw-verify-end-user-behaviour`). It tests only what the team controls (`bp-pw-only-test-what-you-control`, `bp-cy-only-test-sites-you-control`). Where it needs a third party's response, it guarantees that response through the tool's network API (`bp-pw-network-api-guarantee-response`).

**Locators.** Locators prioritise user-facing attributes and explicit contracts (`bp-pw-user-facing-attributes`), because a test tied to DOM structure fails when the DOM changes (`bp-pw-dom-structure-fails`). Cypress uses `data-*` attributes as the contract (`bp-cy-data-attributes`) and tells authors not to target id, class or tag (`bp-cy-no-css-attribute-targets`). It chooses content where a change of content should fail the test, and a data attribute otherwise (`bp-cy-contains-when-content-matters`).

**Secrets.** Hardcoding secrets in test files, or exposing them to the browser context, is an anti-pattern (`bp-cy-no-hardcoded-secrets`). Sensitive values go through an API that keeps them from the browser (`bp-cy-env-for-sensitive-values`), live in the CI platform's secret store (`bp-cy-secrets-in-ci-store`), and files holding them are git-ignored (`bp-cy-gitignore-secret-files`). Playwright adds a practice no rule covers. Traces, HTML reports and console logs can hold test-user credentials and staging tokens, and are to be handled as carefully as that data and uploaded only to trusted stores or encrypted (`bp-pw-ci-artifacts-sensitive`). This is new rule `e2e-ci-artifacts-treated-as-sensitive`, supported at SHOULD.

## Known solutions

**Waiting.** The tools solve waiting in the same way:

- **Playwright** auto-waits for actionability checks before every action (`ks-pw-auto-wait-actionability`).
- **Selenium** warns that a sleep cannot know how long to wait, and offers better synchronisation (`ks-se-sleep-fails`). It also warns against mixing implicit and explicit waits, which holds `e2e-no-mixed-waits` (`ks-se-no-mixed-waits`).
- **WebdriverIO** calls `pause` a bad idea that causes flaky tests (`ks-wdio-no-pause`). It also warns that manual assertions which do not wait for their result cause flaky tests (`ks-wdio-no-manual-assertions`). With Playwright's web-first assertions, that warning is new rule `e2e-use-retrying-assertions`, supported at SHOULD.
- **Playwright's clock API** controls time in a test without real-time delays (`ks-pw-clock-api`), which holds `e2e-control-the-clock` together with Fowler.

**Isolation.** All three browser tools give each test a fresh session, which holds `e2e-fresh-browser-session-per-test`:

- Playwright creates a browser context for each test (`ks-pw-browser-context-per-test`).
- Cypress resets the browser context, cookies and storage before each test (`ks-cy-isolation-resets-context`).
- Selenium creates a new driver per test (`ks-se-new-driver-per-test`) and starts each test from a clean, known state (`ks-se-clean-known-state`).

Selenium also says not to share test data (`ks-se-no-shared-data`), which holds `e2e-no-shared-test-data`, and that tests run in any order (`ks-se-any-order`). It prepares state through an API, not the browser (`ks-se-state-via-api`); Playwright likewise authenticates through an API where the app allows it (`ks-pw-api-login`). Playwright fixtures give each test everything it needs and nothing else (`ks-pw-fixtures-only-what-needed`), and Cypress fixtures make results repeatable (`ks-cy-fixture-repeatable`). Together these hold `e2e-fixtures-give-only-what-test-needs`.

**Retries.** Retries surface flakiness rather than hide it. Playwright does not retry by default (`ks-pw-no-retries-by-default`), and when it does retry, it reports a test that passed on retry as flaky (`ks-pw-retries-categorize-flaky`). Cypress retries to detect flakiness (`ks-cy-retries-detect-flakiness`). This holds `e2e-retries-surface-flakiness`. WebdriverIO warns against raising the rerun count to absorb instability (`ks-wdio-do-not-raise-rerun`), which supports `e2e-fix-flaky-tests`.

**Locators compared.** The tools agree on the top of the order:

- Testing Library puts the role query first for just about everything (`ks-tl-byrole-top-preference`).
- Playwright does not recommend CSS and XPath, steering to role locators or test ids (`ks-pw-no-css-xpath`). It calls test ids the most resilient locator but not user facing (`ks-pw-test-id-resilient`).
- WebdriverIO calls for selectors that survive DOM changes (`ks-wdio-resilient-selectors`) and rates a styling-coupled class selector as never to use (`ks-wdio-styling-selector-never`).
- Selenium, for its structural fallbacks, prefers a unique, predictable ID, then a well-written CSS selector, to XPath (`ks-se-id-preferred`, `ks-se-css-over-xpath`). This holds `e2e-prefer-unique-id-to-css-to-xpath`. Cypress's advice against targeting by id (`bp-cy-no-css-attribute-targets`) concerns the first choice of locator, not the order of structural fallbacks, so the two do not conflict on this rule.

Three practices no rule covers:

- Playwright says a role locator should usually pass the accessible name (`ks-pw-role-with-accessible-name`). This is new rule `e2e-role-locator-with-accessible-name`, supported at SHOULD.
- Playwright does not recommend positional methods such as first, last and nth, because a page change can make them pick the wrong element (`ks-pw-no-positional-locators`). This is new rule `e2e-no-positional-locators`, supported at SHOULD NOT.
- Testing Library recommends a test id only where role or text cannot match or make no sense (`ks-tl-testid-last`), and Playwright uses test ids when role or text cannot locate the element (`ks-pw-test-id-when-no-role-or-text`). This is new rule `e2e-test-id-only-when-role-or-text-cannot-locate`, supported at SHOULD. It narrows when the MAY of `e2e-locate-by-test-id` applies and does not contradict it.

**Network mocking and live runs.** The tools stub the network in similar ways, which holds `hermetic-specs-mock-the-api`:

- Playwright mocks requests or replays HAR files (`ks-pw-mock-network-har`).
- WebdriverIO modifies responses so the front end runs without a backend (`ks-wdio-mock-responses`).
- Selenium says removing external dependencies makes tests faster and more stable (`ks-se-mock-external-services`).

Cypress's network guide gives the split between stubbed and live specs:

- Unstubbed specs are true end-to-end tests (`ks-cy-unstubbed-is-true-e2e`).
- They suit critical paths such as login, signup and billing (`ks-cy-critical-paths-true-e2e`).
- A suite typically has one true end-to-end test and stubs the rest (`ks-cy-stub-the-rest`).

This holds `e2e-hermetic-by-default-live-for-critical-paths`. Playwright keeps the two groups apart in three ways, which holds `e2e-select-live-specs-by-tag-or-project`:

- tags filtered at run time (`ks-pw-tags-filter`)
- projects with their own settings and environments (`ks-pw-projects-environments`)
- an environment variable that switches the target, kept in `.env` files (`ks-pw-env-var-switches-target`)

Selenium also advises against driving logins to third-party sites (`ks-se-no-third-party-logins`).

**Accounts and secrets.** Playwright's authentication guide covers stored auth state and test accounts:

- Stored auth state goes in a git-ignored directory (`ks-pw-auth-dir-gitignore`), because the state file can impersonate the test account (`ks-pw-auth-state-sensitive`). This holds `e2e-stored-auth-state-git-ignored`.
- Tests that change server-side state use one test account per parallel worker (`ks-pw-account-per-worker`, `ks-pw-different-accounts-when-state-changes`). This holds `e2e-account-per-worker` and, with the sign-in pattern of the same guide, `e2e-dedicated-test-accounts`.

Secrets are passed in from outside the source code (`ks-pw-secrets-from-outside`), which holds `e2e-credentials-from-environment` together with Cypress. Cypress's guides add three points:

- The local environment file is git-ignored when it holds sensitive data (`ks-cy-env-json-gitignore`), which holds `e2e-env-file-git-ignored`.
- A `cy.session` id appears in the Command Log, so sensitive data is kept out of it (`ks-cy-session-id-no-secrets`), which holds `e2e-no-secrets-in-session-id`.
- Assertions and failing commands can print a secret's value to the log (`ks-cy-assertions-log-values`).

**Page objects.** Page objects give a higher-level API and keep selectors in one place (`ks-pw-pom-higher-level-api`). Selenium says page objects never make assertions (`ks-se-pom-no-assertions`), except to verify that their page loaded (`ks-se-pom-page-loaded-check`). This holds `e2e-page-objects-hold-no-assertions`. Playwright annotations carry a type and description that the HTML report shows (`ks-pw-annotations-in-report`), which holds `e2e-link-assertion-source-in-annotation` at MAY.

## Platform guidelines

**Web.**

- Playwright recommends role locators first, as the closest match to how users and assistive technology perceive the page (`pg-pw-role-locators-like-assistive-tech`). With Testing Library and Cypress this holds `e2e-locators-user-facing-first`.
- WAI-ARIA 1.2 defines the accessibility tree that role and accessible-name locators read (`pg-aria-accessibility-tree`).

**Apple (XCUITest).**

- Apple describes UI testing as manipulating views and controls as if a person were using the app (`pg-apple-ui-test-as-a-person`). With Playwright and Testing Library this holds `e2e-test-what-the-user-sees`.
- UIKit's `accessibilityIdentifier` identifies an element for UI automation without misusing its accessibility label (`pg-apple-accessibility-identifier`).
- `waitForExistence(timeout:)` waits for an element to exist (`pg-apple-wait-for-existence`).
- No Apple text was found on locator priority or on fixed sleeps.

**Android.**

- Android's stability guide warns against pausing a test for an arbitrary period (`pg-android-avoid-sleep`) and calls a test without deterministic behaviour flaky (`pg-android-nondeterministic-is-flaky`).
- It says to add retries to big tests but always fix flaky tests (`pg-android-fix-flaky-tests`), which holds `e2e-fix-flaky-tests`.
- The Espresso guide says each long-running operation must be registered as an idling resource (`pg-android-must-register-idling-resource`), because Espresso cannot synchronise with async work it does not know of (`pg-android-espresso-unaware-of-other-async`). This requirement holds `e2e-register-long-running-work` at MUST.
- Compose finders select nodes in the semantics tree (`pg-android-compose-finders`), which holds `e2e-compose-finders-over-semantics-tree`.
- Compose tests wait for external work with `waitUntil()` (`pg-android-compose-wait-until`), and UI Automator has a built-in conditional wait (`pg-android-uiautomator-built-in-wait`). With Playwright, Cypress and Apple these hold `e2e-wait-for-a-condition`.

**Windows.** Microsoft's AutomationId page is the only Windows owner text found on stable locators. An AutomationId identifies an element among its siblings (`pg-ms-automationid-unique-among-siblings`), which with `data-*` attributes and `accessibilityIdentifier` holds `e2e-locate-by-test-id`. It is not unique across the tree and needs container and scope information (`pg-ms-automationid-needs-container`), which holds `e2e-scope-automation-id-by-container`.

**GitHub Actions.** GitHub passes no secrets other than `GITHUB_TOKEN` to a workflow triggered from a fork (`pg-gh-fork-gets-no-secrets`), which holds `e2e-gate-live-specs-needing-secrets`. Three points bear on CI logs:

- Values that are not GitHub secrets are masked with `add-mask` (`pg-gh-mask-sensitive-values`).
- Logs are reviewed after test runs, because tools can send secrets to error output (`pg-gh-review-logs-for-secrets`).
- OWASP says secrets are never logged (`pg-owasp-secrets-never-logged`).

With Cypress, these hold `e2e-secrets-out-of-ci-logs`. GitHub also says structured data such as a JSON blob is never used as a secret, because redaction relies on an exact match, and each sensitive value gets its own secret (`pg-gh-no-structured-secrets`). This is new rule `e2e-one-secret-per-value`, supported at SHOULD NOT for structured secrets.

**Security standards and regulators.**

- ASVS 5.0 requires that secrets not be included in application source code or build artifacts (`pg-asvs-no-secrets-in-source`). With Cypress and Playwright, this requirement holds `no-credentials-or-real-user-data` at MUST NOT.
- The OWASP Secrets Management Cheat Sheet suggests standard test secrets used across the organisation (`pg-owasp-standard-test-secrets`), which holds `e2e-standard-test-secrets`.
- It suggests a separate secret-management solution for production secrets (`pg-owasp-separate-production-secrets`), which holds `e2e-separate-production-secrets`.
- It suggests secrets detection at the developer level before commit or PR (`pg-owasp-secrets-detection-before-commit`). This is new rule `e2e-detect-secrets-before-commit`, supported at MAY ("consider").
- The UK ICO advises considering synthetic data where personal information need not be shared (`pg-ico-synthetic-data`). With the Thoughtworks Radar, this holds `e2e-synthetic-data-not-real-user-data`.

**Traceability.** The ISTQB Foundation syllabus says it is important to establish and maintain traceability between the test basis and test cases (`pg-istqb-traceability`). This holds `rationale-cites-assertion-source` at SHOULD. It does not hold `rationale-names-what-makes-assertion-correct` at MUST. No source found makes a rationale without its source a fail; the evidence supports SHOULD, so that rule is contradicted (`rationale-names-what-makes-assertion-correct-prior`).

## The expert's view

**Determinism comes first.** A consultant would start with determinism. Fowler calls non-deterministic tests useless and an infection that can ruin a whole suite (`ev-fowler-nondeterminism-useless`). He says:

- never use bare sleeps; use a callback or polling (`ev-fowler-no-bare-sleeps`)
- always wrap the system clock (`ev-fowler-wrap-the-clock`)
- rebuild starting state from scratch rather than rely on clean-up (`ev-fowler-rebuild-state`), so tests run in any sequence (`ev-fowler-any-sequence`)

Quarantine limits a flaky test's damage, but it still has to be fixed soon (`ev-fowler-quarantine-then-fix`).

**Hermetic versus live is a trade-off, settled toward hermetic.** Software Engineering at Google says a nonhermetic large test can hardly be made deterministic (`ev-google-nonhermetic-not-deterministic`). Fowler says the gain from talking to the real system is outweighed by the need to stamp out nondeterminism (`ev-fowler-real-system-nondeterminism`). Both back stubbing by default and keeping live runs few.

**Common mistakes.** The commonest mistakes are in locators:

- Tests that manipulate HTML elements directly are brittle (`ev-fowler-direct-html-is-brittle`).
- Using the wrong query is a high-importance mistake. Role queries with the accessible name are the number-one recommended approach (`ev-kcd-byrole-number-one`).
- The guiding principle is that tests which resemble how the software is used give more confidence (`ev-tl-resemble-how-software-is-used`).

**Page objects and levels.** Fowler favours no assertions in page objects, while noting opinions differ (`ev-fowler-no-assertions-in-page-objects`). A spec that repeats what lower levels cover is wasted: edge cases already tested lower down need not be repeated (`ev-vocke-no-repeat-lower-level`), and a higher-level test is kept only for what lower levels cannot confirm (`ev-vocke-push-tests-down`). Larger tests exist to cover what unit tests cannot (`ev-google-larger-tests-cover-what-unit-tests-cannot`). These hold `e2e-do-not-repeat-lower-level-assertions` and `e2e-focus-on-what-lower-levels-miss`.

**Test data.** Production data in test environments is on the Thoughtworks Radar's Hold ring:

- Test systems protect private data less (`ev-tw-test-systems-less-protected`).
- Fake data is the safer approach (`ev-tw-production-data-hold`).
