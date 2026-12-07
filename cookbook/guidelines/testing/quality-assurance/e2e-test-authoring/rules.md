
### Determinism and waiting

- **write-deterministic-specs**: An E2E spec SHOULD behave deterministically, passing or failing the same way on every run of the same code, so that it does not pass on some runs and fail on others. (claims: pg-android-nondeterministic-is-flaky, ev-fowler-nondeterminism-useless, ev-google-nonhermetic-not-deterministic)
- **e2e-wait-on-conditions-not-time**: An E2E spec MUST NOT wait a fixed period of time, such as a sleep, a pause or a wait for a timeout, for the application to be ready. (claims: bp-pw-no-wait-for-timeout, ev-fowler-no-bare-sleeps)
- **e2e-wait-for-a-condition**: Where a spec has to wait, it SHOULD wait until a specific condition is met, through an action that auto-waits for actionability, an assertion that retries until its expected condition holds, or an explicit conditional wait, callback or poll, rather than pause for an arbitrary period. (claims: ks-pw-auto-wait-actionability, bp-pw-web-first-assertions-wait, bp-cy-wait-on-explicit-condition, pg-apple-wait-for-existence, pg-android-compose-wait-until, pg-android-uiautomator-built-in-wait, ev-fowler-no-bare-sleeps, ks-se-sleep-fails, pg-android-avoid-sleep, bp-cy-no-arbitrary-wait, ks-wdio-no-pause)
- **e2e-register-long-running-work**: A suite that uses Espresso MUST register each long-running operation of the app that Espresso does not know of, such as work on a background thread, as an idling resource. (claims: pg-android-must-register-idling-resource, pg-android-espresso-unaware-of-other-async)
- **e2e-no-mixed-waits**: Where the tool has both implicit and explicit waits, as Selenium WebDriver does, a spec SHOULD NOT mix them. (claim: ks-se-no-mixed-waits)
- **e2e-control-the-clock**: A spec that tests time-dependent behaviour SHOULD control time, through the tool's clock API or a wrapped system clock, rather than depend on real time. (claims: ks-pw-clock-api, ev-fowler-wrap-the-clock)
- **e2e-use-retrying-assertions**: A spec SHOULD assert with assertions that automatically wait until the expected result is met, not with manual assertions that check once. (claims: ks-wdio-no-manual-assertions, bp-pw-web-first-assertions-wait)
- **e2e-lint-for-fixed-waits**: A suite MAY run a lint rule that flags numeric fixed waits at lint time, such as `cypress/no-unnecessary-waiting` in `eslint-plugin-cypress`. (claim: bp-cy-lint-fixed-waits)

### Test state

- **e2e-isolate-test-state**: Each E2E test SHOULD be able to run on its own and in any order and still pass, relying on no other test. (claims: bp-pw-tests-isolated, bp-cy-run-independently, ks-se-any-order, ev-fowler-any-sequence)
- **e2e-fresh-browser-session-per-test**: Each test SHOULD run in a fresh browser session, such as a new browser context or a new WebDriver instance, with its own cookies and storage. (claims: ks-pw-browser-context-per-test, ks-cy-isolation-resets-context, ks-se-new-driver-per-test, ks-se-clean-known-state)
- **e2e-no-shared-test-data**: Tests SHOULD NOT share test data. (claims: ks-se-no-shared-data, bp-pw-tests-isolated)
- **e2e-control-database-data**: A spec that works with a database SHOULD control the data in it. (claims: bp-pw-control-database-data, bp-cy-reseed-database)
- **e2e-reset-state-before-each-test**: State SHOULD be reset before each test runs, rebuilding the test's starting state from scratch, rather than cleaned up after a test. (claims: bp-cy-clean-state-before, bp-cy-reseed-database, ks-se-clean-known-state, ev-fowler-rebuild-state)
- **e2e-set-up-state-programmatically**: A spec SHOULD log in and set up the application's state programmatically, such as through an API where the application offers one, rather than through the user interface. (claims: bp-cy-programmatic-login, ks-se-state-via-api, ks-pw-api-login)
- **e2e-fixtures-give-only-what-test-needs**: Where a suite uses fixtures, each fixture SHOULD give the test a known, fixed environment holding everything the test needs and nothing else. (claims: ks-pw-fixtures-only-what-needed, ks-cy-fixture-repeatable)

### Retries, flakiness and traces

- **e2e-retries-surface-flakiness**: Where a run retries failed E2E tests, a test that failed and then passed on retry SHOULD be reported as flaky, not as passed. (claims: ks-pw-retries-categorize-flaky, ks-cy-retries-detect-flakiness, ks-pw-no-retries-by-default)
- **e2e-fix-flaky-tests**: A flaky E2E test SHOULD be fixed, rather than kept passing by retries, a raised rerun count or quarantine. (claims: pg-android-fix-flaky-tests, ks-wdio-do-not-raise-rerun, ev-fowler-quarantine-then-fix)
- **e2e-trace-on-ci-failure**: A suite SHOULD record a trace of each E2E test that fails on CI, such as on the test's first retry, to debug the failure from instead of videos and screenshots. (claims: bp-pw-trace-viewer-for-ci, bp-pw-trace-on-first-retry)

### Locators

- **e2e-test-what-the-user-sees**: An E2E spec SHOULD verify what the end user sees and does, interacting with the product as a person would, not its implementation details. (claims: bp-pw-verify-end-user-behaviour, ev-tl-resemble-how-software-is-used, pg-apple-ui-test-as-a-person)
- **e2e-locators-user-facing-first**: A spec SHOULD locate an element by a user-facing attribute, its role first and then its text, falling back to a test id only where role or text cannot locate the element or where a change to its text ought not to fail the test. (claims: bp-pw-user-facing-attributes, pg-pw-role-locators-like-assistive-tech, ks-tl-byrole-top-preference, pg-aria-accessibility-tree, ev-kcd-byrole-number-one, ks-tl-testid-last, ks-pw-test-id-when-no-role-or-text, bp-cy-contains-when-content-matters, ks-pw-test-id-resilient)
- **e2e-role-locator-with-accessible-name**: A role locator SHOULD also pass the element's accessible name, so that it pinpoints the exact element. (claim: ks-pw-role-with-accessible-name)
- **e2e-locate-by-test-id**: A spec MAY locate an element by a test id where `e2e-locators-user-facing-first` allows one, the test id being a `data-*` attribute on the web, UIKit's `accessibilityIdentifier` on Apple platforms or an AutomationId in Windows UI Automation. (claims: bp-cy-data-attributes, pg-apple-accessibility-identifier, pg-ms-automationid-unique-among-siblings, ks-pw-test-id-resilient)
- **e2e-compose-finders-over-semantics-tree**: A Compose UI test MAY select the nodes it acts on or asserts on with finders over the semantics tree. (claim: pg-android-compose-finders)
- **e2e-scope-automation-id-by-container**: A Windows UI Automation locator that uses an AutomationId SHOULD scope it by the element's container. (claim: pg-ms-automationid-needs-container)
- **e2e-avoid-dom-structure-locators**: A spec SHOULD NOT locate an element by the DOM structure, such as by a CSS or XPath path, by a class or tag coupled to styling, or by manipulating HTML elements directly. (claims: ks-pw-no-css-xpath, bp-pw-dom-structure-fails, ks-wdio-resilient-selectors, ks-wdio-styling-selector-never, bp-cy-no-css-attribute-targets, ev-fowler-direct-html-is-brittle)
- **e2e-no-positional-locators**: A spec SHOULD NOT locate an element by its position, with methods such as `first`, `last` or `nth`. (claim: ks-pw-no-positional-locators)
- **e2e-prefer-unique-id-to-css-to-xpath**: Where a spec falls back to a structural locator, it SHOULD prefer a unique, predictable ID, then a well-written CSS selector, to XPath. (claims: ks-se-id-preferred, ks-se-css-over-xpath)

### Hermetic and live specs

- **hermetic-specs-mock-the-api**: A hermetic spec SHOULD guarantee the responses it needs by mocking the network through the test tool's API, such as route mocks or HAR replay, rather than depend on an external service. (claims: bp-pw-network-api-guarantee-response, ks-pw-mock-network-har, ks-wdio-mock-responses, ks-se-mock-external-services)
- **e2e-do-not-test-what-you-do-not-control**: An E2E spec SHOULD NOT visit or exercise sites or servers the team does not control, such as by logging into a third-party site. (claims: bp-pw-only-test-what-you-control, bp-cy-only-test-sites-you-control, ks-se-no-third-party-logins)
- **e2e-hermetic-by-default-live-for-critical-paths**: A suite SHOULD stub the network in most of its specs, keeping unstubbed, true end-to-end specs for its critical paths, such as login, signup and billing. (claims: ks-cy-stub-the-rest, ks-cy-critical-paths-true-e2e, ks-cy-unstubbed-is-true-e2e, ev-google-nonhermetic-not-deterministic, ev-fowler-real-system-nondeterminism)
- **e2e-live-environment-held-stable**: A spec that runs against a live staging environment SHOULD run against one that is kept from changing. (claim: bp-pw-control-database-data)
- **e2e-select-live-specs-by-tag-or-project**: A suite MAY keep its live specs apart from its hermetic ones by a tag filtered at run time, by a project with its own settings and environment, or by an environment variable that switches the target. (claims: ks-pw-tags-filter, ks-pw-projects-environments, ks-pw-env-var-switches-target)
- **e2e-gate-live-specs-needing-secrets**: A suite run on GitHub Actions MAY gate a live spec that needs repository secrets so that it does not run on a workflow triggered from a forked repository, which is passed no secrets other than `GITHUB_TOKEN`. (claim: pg-gh-fork-gets-no-secrets)

### Secrets

- **e2e-no-secrets-in-source**: A change to E2E specs MUST NOT contain a secret, such as a credential, token or API key, in its source code, including its fixtures, comments and mocked responses, or in its build artifacts. (claim: pg-asvs-no-secrets-in-source)
- **e2e-credentials-from-environment**: A spec SHOULD take each secret it needs from outside the source code, such as from an environment variable or the CI platform's secret store. (claims: ks-pw-secrets-from-outside, bp-cy-secrets-in-ci-store)
- **e2e-sensitive-files-git-ignored**: A local file that holds secrets or stored authentication state, such as an environment file or a saved browser-state file, SHOULD be git-ignored. (claims: ks-cy-env-json-gitignore, bp-cy-gitignore-secret-files, ks-pw-auth-dir-gitignore, ks-pw-auth-state-sensitive)
- **e2e-secrets-kept-from-browser**: A spec SHOULD NOT hand a secret to the browser context, reading each sensitive value instead through an API that keeps it from the browser, such as Cypress's `cy.env()`. (claims: bp-cy-no-hardcoded-secrets, bp-cy-env-for-sensitive-values)
- **e2e-secrets-out-of-ci-logs**: An E2E run SHOULD keep every secret out of its CI log, including a value that an assertion or a failing command would print. (claims: pg-gh-mask-sensitive-values, pg-gh-review-logs-for-secrets, pg-owasp-secrets-never-logged, ks-cy-assertions-log-values)
- **e2e-no-secrets-in-session-id**: A Cypress spec SHOULD keep passwords, tokens and other sensitive data out of the id of a `cy.session`, which Cypress shows in its Command Log. (claim: ks-cy-session-id-no-secrets)
- **e2e-ci-artifacts-treated-as-sensitive**: The artifacts of an E2E run on CI, such as trace files, HTML reports and console logs, SHOULD be handled as carefully as the credentials and tokens they can contain. (claims: bp-pw-ci-artifacts-sensitive, ks-cy-assertions-log-values)
- **e2e-one-secret-per-value**: A suite run on GitHub Actions SHOULD store each sensitive value as its own secret rather than inside structured data such as a JSON, XML or YAML blob. (claim: pg-gh-no-structured-secrets)
- **e2e-detect-secrets-before-commit**: A team MAY run secrets detection at the developer level, so that a secret is caught before a commit or pull request. (claim: pg-owasp-secrets-detection-before-commit)
- **e2e-standard-test-secrets**: An organisation MAY create standard test secrets and use them universally across the organisation. (claim: pg-owasp-standard-test-secrets)
- **e2e-separate-production-secrets**: A team MAY keep its production secrets in a separate secret-management solution from its development secrets. (claim: pg-owasp-separate-production-secrets)

### Accounts and test data

- **e2e-synthetic-data-not-real-user-data**: The fixtures, comments and mocked responses of a change to E2E specs SHOULD hold synthetic or fake data in place of production data about real people. (claims: pg-ico-synthetic-data, ev-tw-production-data-hold, ev-tw-test-systems-less-protected)
- **e2e-dedicated-test-accounts**: A spec that signs in SHOULD sign in as a test account. (claims: ks-pw-account-per-worker, ks-pw-auth-state-sensitive)
- **e2e-account-per-worker**: Tests that change server-side state SHOULD use one test account per parallel worker. (claims: ks-pw-account-per-worker, ks-pw-different-accounts-when-state-changes)

### What a spec asserts

- **e2e-page-objects-keep-selectors-in-one-place**: A suite MAY use page objects to give its specs a higher-level API and keep each element's selector in one place. (claim: ks-pw-pom-higher-level-api)
- **e2e-page-objects-hold-no-assertions**: Where a suite uses page objects, each page object SHOULD make no verification or assertion except a check that its page, and possibly the page's critical elements, loaded. (claims: ks-se-pom-no-assertions, ks-se-pom-page-loaded-check, ev-fowler-no-assertions-in-page-objects)
- **e2e-focus-on-what-lower-levels-miss**: An E2E spec SHOULD assert only what lower-level tests cannot confirm, not repeating the edge cases and integrations that lower-level tests already cover. (claims: ev-vocke-no-repeat-lower-level, ev-vocke-push-tests-down, ev-google-larger-tests-cover-what-unit-tests-cannot)
- **e2e-multiple-assertions-per-test**: An E2E test MAY make multiple assertions. (claim: bp-cy-multiple-assertions)
- **rationale-cites-assertion-source**: A spec's rationale SHOULD trace each of its assertions to the element of the test basis it derives from. (claim: pg-istqb-traceability)
- **e2e-link-assertion-source-in-annotation**: A test MAY carry the link to the source of its assertions as an annotation, so that the link appears in the test report. (claim: ks-pw-annotations-in-report)

