---
id: eb82d5d7-4f42-4417-8104-a14f6a27899f
title: "End-to-End Test Authoring"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "E2E specs that test what users see: role-first locators, condition waits, isolated state, a mostly stubbed network, secrets out of source and logs."
platforms:
  - web
  - ios
  - macos
  - android
  - windows
tags:
  - e2e-testing
  - locators
  - test-isolation
  - network-mocking
  - test-secrets
depends-on: []
related:
  - 8ab7452a-09b8-4f4e-abfc-f7fd700765db
  - a8f9c003-e970-4f28-bb7d-30a23b891b3f
  - 42220186-4305-45cd-8e7d-a8d1172b6fbd
  - abdcd282-5b81-4ab2-ab1e-3ed288a4aee5
  - 0de6da80-6793-4ef5-afd3-c7663da1d952
  - 4f5fe9ef-1bf8-4354-92c7-92d9e28673b8
  - e5af9ba5-f484-40c3-9738-470090f5241c
  - 05d00147-5c49-42d8-bdbd-cf8fd7dc2379
  - 4825088c-7d3a-4ef3-8c1b-c5b70b88da0d
references:
  - https://playwright.dev/docs/best-practices
  - https://playwright.dev/docs/api/class-page
  - https://playwright.dev/docs/actionability
  - https://playwright.dev/docs/locators
  - https://playwright.dev/docs/mock
  - https://playwright.dev/docs/browser-contexts
  - https://playwright.dev/docs/test-fixtures
  - https://playwright.dev/docs/clock
  - https://playwright.dev/docs/test-retries
  - https://playwright.dev/docs/trace-viewer-intro
  - https://playwright.dev/docs/ci-intro
  - https://playwright.dev/docs/test-annotations
  - https://playwright.dev/docs/test-projects
  - https://playwright.dev/docs/test-parameterize
  - https://playwright.dev/docs/auth
  - https://playwright.dev/docs/pom
  - https://docs.cypress.io/app/core-concepts/best-practices
  - https://docs.cypress.io/app/core-concepts/test-isolation
  - https://docs.cypress.io/app/guides/test-retries
  - https://docs.cypress.io/app/guides/network-requests
  - https://docs.cypress.io/app/guides/environment-variables
  - https://docs.cypress.io/api/commands/session
  - https://webdriver.io/docs/selectors/
  - https://webdriver.io/docs/bestpractices/
  - https://webdriver.io/docs/retry/
  - https://webdriver.io/docs/mocksandspies/
  - https://www.selenium.dev/documentation/test_practices/encouraged/locators/
  - https://www.selenium.dev/documentation/webdriver/waits/
  - https://www.selenium.dev/documentation/test_practices/encouraged/avoid_sharing_state/
  - https://www.selenium.dev/documentation/test_practices/encouraged/fresh_browser_per_test/
  - https://www.selenium.dev/documentation/test_practices/discouraged/test_dependency/
  - https://www.selenium.dev/documentation/test_practices/encouraged/generating_application_state/
  - https://www.selenium.dev/documentation/test_practices/encouraged/mock_external_services/
  - https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/
  - https://www.selenium.dev/documentation/test_practices/discouraged/gmail_email_and_facebook_logins/
  - https://testing-library.com/docs/queries/about/
  - https://testing-library.com/docs/guiding-principles
  - https://www.w3.org/TR/wai-aria-1.2/
  - https://developer.apple.com/documentation/xcuiautomation
  - https://developer.apple.com/documentation/uikit/uiaccessibilityidentification/accessibilityidentifier
  - https://developer.apple.com/documentation/xcuiautomation/xcuielement/waitforexistence(timeout:)
  - https://developer.android.com/training/testing/instrumented-tests/stability
  - https://developer.android.com/training/testing/espresso/idling-resource
  - https://developer.android.com/develop/ui/compose/testing/apis
  - https://developer.android.com/develop/ui/compose/testing/synchronization
  - https://developer.android.com/training/testing/other-components/ui-automator
  - https://learn.microsoft.com/en-us/dotnet/framework/ui-automation/use-the-automationid-property
  - https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
  - https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows
  - https://docs.github.com/en/actions/reference/security/secure-use
  - https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x22-V13-Configuration.md
  - https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
  - https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/privacy-enhancing-technologies/what-pets-are-there/synthetic-data
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
  - https://martinfowler.com/articles/nonDeterminism.html
  - https://martinfowler.com/bliki/PageObject.html
  - https://martinfowler.com/articles/practical-test-pyramid.html
  - https://abseil.io/resources/swe-book/html/ch14.html
  - https://kentcdodds.com/blog/common-mistakes-with-react-testing-library
  - https://www.thoughtworks.com/radar/techniques/production-data-in-test-environments
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers:
  - writing-tests
  - pre-pr
---

# End-to-End Test Authoring

Write each end-to-end (E2E) spec to test what a user sees and does, locating elements by role first and avoiding the DOM structure, and never waiting a fixed time: wait on a condition instead. Keep every test's state isolated and set up programmatically, stub the network in most specs with a few live specs for the critical paths, and never put a secret in the source; take secrets from outside it, keep them out of logs and artifacts, use synthetic data and test accounts, and trace each assertion to the test basis it derives from.

This guideline covers how an E2E spec is written, for any team that tests a product through its user interface on the web, Apple platforms, Android or Windows: the locators a spec uses and avoids, how it waits, how it keeps each test's state isolated, how it handles retries, flaky tests and traces, when it stubs the network and when it runs against a live environment and how the two are kept apart, how it gets test accounts and secrets, and how it states the source of what it asserts. It does not cover whether E2E runs at all and which journeys it covers, which belong to the testing workflow ([adc.guideline.testing.the-testing-workflow](cookbook:8ab7452a-09b8-4f4e-abfc-f7fd700765db)); which E2E tool a TypeScript project uses, which belongs to comprehensive unit testing ([adc.guideline.implementing.testing.testing](cookbook:42220186-4305-45cd-8e7d-a8d1172b6fbd)); how many E2E tests a suite holds, which belongs to the test pyramid ([adc.guideline.planning.testing.test-pyramid](cookbook:a8f9c003-e970-4f28-bb7d-30a23b891b3f)); the properties every good test has, which belong to properties of good tests ([adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c)); preventing flaky tests of every kind, which belongs to flaky test prevention ([adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379)); contracts between services, which belong to contract testing ([adc.guideline.testing.contract-testing](cookbook:abdcd282-5b81-4ab2-ab1e-3ed288a4aee5)); preview environments, which belong to ephemeral preview environments ([adc.guideline.shipping.ephemeral-environments](cookbook:0de6da80-6793-4ef5-afd3-c7663da1d952)); quarantining a flaky test, which belongs to flaky test quarantine ([adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8)); or classifying a failed test, which belongs to test failure triage ([adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d)).

Following this guideline means keeping every MUST and MUST NOT rule below without exception, keeping each SHOULD and SHOULD NOT rule or stating why a spec departs from it, and noting each MAY rule where it is used.

## Rules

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

## Writing a spec

This section is informative: it shows one way to keep the rules, not a required method.

1. Start from the behaviour the user sees, and from the feature doc or plan that says what it should be: the test basis the assertion derives from. Leave the edge cases and integrations that unit and integration tests already cover to them; the E2E spec covers what they could not.
2. Locate each element by its role and accessible name first. In Playwright that is `getByRole` with a `name`, `getByText` or, where neither fits, `getByTestId`; in Testing Library the `*ByRole` queries, which read the accessibility tree that WAI-ARIA defines. Where role does not fit, locate by text, as `getByText` or `cy.contains()` do, when a change to that text ought to fail the test. Where neither fits, or the text is dynamic, use a test id: a `data-testid` or other `data-*` attribute on the web, UIKit's `accessibilityIdentifier` on Apple platforms, or an AutomationId on Windows, scoped by its container because it is unique only among its siblings. In Compose, finders select nodes in the semantics tree. Positional methods such as `first`, `last` and `nth`, CSS and XPath paths and styling classes are the locators the rules steer away from; where a structural locator is the only option a spec falls back to, Selenium's order ranks unique IDs, then a well-written CSS selector, above XPath.
3. Wait on conditions. Playwright's actions auto-wait for actionability and its web-first assertions wait until the expected condition is met; WebdriverIO's assertions wait for their result the same way. Cypress guards a step with a route alias or an assertion. In Apple UI tests `waitForExistence(timeout:)` waits for an element to exist; in Compose `waitUntil()` waits for external work; UI Automator has a built-in conditional wait; with Espresso, the app's long-running work is registered as idling resources. In Selenium, explicit waits and implicit waits are alternatives, not a pair. A lint rule such as `cypress/no-unnecessary-waiting` catches a numeric `cy.wait` before it is committed. For time-dependent behaviour, Playwright's clock API, or a wrapped system clock, replaces real time.
4. Give each test a fresh session and its own data. Playwright creates a browser context for each test; Cypress clears cookies and storage before each test; Selenium creates a new WebDriver instance per test. Reset state before the test, not after it, as Cypress's reference app does by re-seeding its database in a `beforeEach` hook, and log in through an API or a saved, git-ignored auth state rather than through the login form, except in the spec that tests the login form.
5. Stub what the spec does not own. Playwright's `page.route` and `routeFromHAR`, Cypress's `cy.intercept` and WebdriverIO's mocks all guarantee the response the spec needs. Keep a few true end-to-end specs, unstubbed, for the critical paths such as login, signup and billing, and run them against a staging environment that is kept from changing.
6. Keep live specs apart from hermetic ones by a tag and `--grep`, by a separate project with its own settings, or by an environment variable that switches the target; the sources prefer none of these. On GitHub Actions, a workflow triggered from a fork is passed no secrets other than `GITHUB_TOKEN`, so a live spec that needs secrets does not run there.
7. Take credentials from environment variables or the CI platform's secret store, and keep any local env file and stored auth state out of git; Playwright recommends creating a `playwright/.auth` directory for stored authentication state and adding it to `.gitignore`. In Cypress, read secrets through `cy.env()`, which keeps them from the browser, and keep them out of `cy.session` ids. On GitHub Actions, mask a sensitive value that is not a GitHub secret with `::add-mask::`, store each value as its own secret, and read the workflow log after runs with valid and invalid inputs, since a tool can send a secret to its error output. Handle traces, HTML reports and logs as carefully as the credentials and tokens they can hold. Secrets detection at the developer level catches a secret before commit. Sign in as test accounts, one per parallel worker where tests change server-side state, and use synthetic data in fixtures, comments and mocked responses.
8. Record traces on the first retry of a test that fails on CI, and debug from the trace.

How the tools compare:

- **Playwright** auto-waits before actions, has web-first assertions that wait for their condition, gives each test its own browser context, runs worker processes in parallel, mocks HTTP and HTTPS requests and replays HAR files, controls the clock, tags tests, splits tests into projects with filters and their own settings and environments, does not retry by default and reports a test that passed only on retry as flaky, records traces, and shows annotations in its HTML report.
- **Cypress** stubs responses with `cy.intercept`, recommends `data-*` attributes as selectors and `cy.contains()` where content matters, lists arbitrary waits and targeting by id, class or tag as anti-patterns, resets the browser context before each test, retries to detect flakiness, reads sensitive values with `cy.env()`, and shows a session's id in its Command Log.
- **WebdriverIO** calls for selectors resilient to DOM changes, rates styling-coupled class selectors as never to use, calls `pause` a bad idea, recommends assertions that wait for their result, modifies network responses, and warns against raising the rerun count.
- **Selenium** offers implicit and explicit waits, recommends a new driver per test, no shared test data, tests that run in any order, state set up by API, mocked external services and page objects without assertions, and ranks a unique ID, then a CSS selector, above XPath.
- **Testing Library** puts the role query first for just about everything and a test id last.
- **Apple XCUIAutomation** drives the interface as a person would and waits with `waitForExistence(timeout:)`; UIKit's `accessibilityIdentifier` identifies an element for UI automation.
- **Android** Espresso synchronises with the UI through idling resources, Compose finders select nodes in the semantics tree and `waitUntil()` waits for external work, and UI Automator has a built-in conditional wait.
- **Windows UI Automation** identifies an element among its siblings by AutomationId, which typically needs container and scope information to be useful.

## Examples

This section is informative; the entries below are illustrations, not a format the guideline requires.

A Playwright spec that keeps the rules:

```typescript
import { test, expect } from '@playwright/test';

test('a signed-in user sees their saved address at checkout', {
  annotation: { type: 'source', description: 'docs/features/checkout.md#saved-addresses' },
}, async ({ page }) => {
  // Hermetic: the address API returns synthetic data.
  await page.route('**/api/addresses', route =>
    route.fulfill({ json: [{ id: 'a1', line1: '1 Test Street', city: 'Exampleton' }] }));

  await page.goto('/checkout');
  await page.getByRole('button', { name: 'Use saved address' }).click();

  // A web-first assertion waits until the text appears; no fixed timeout.
  await expect(page.getByText('1 Test Street')).toBeVisible();
});
```

The same steps, written against the rules and then kept:

| Breaks a rule | Keeps it |
|---|---|
| `await page.waitForTimeout(2000)` | `await expect(page.getByRole('alert')).toHaveText('Saved')` |
| `page.locator('div.form > div:nth-child(3) > button')` | `page.getByRole('button', { name: 'Save' })` |
| `page.getByRole('button').nth(2)` | `page.getByRole('button', { name: 'Delete address' })` |
| `const password = 'hunter2'` | `const password = process.env.TEST_USER_PASSWORD` |

A rationale for a new assertion:

> Asserts that the saved address is offered at checkout, as `docs/features/checkout.md#saved-addresses` specifies for signed-in users.

## What a reviewer looks for

Checks that no spec waits a fixed time, that every wait and every assertion waits on a condition, that a suite using Espresso registers the app's long-running work as idling resources, that Selenium specs do not mix implicit and explicit waits, and that time-dependent behaviour runs on a controlled clock. Checks that each test runs alone and in any order, with its own browser session and its own data, its state reset before it runs and set up programmatically, and its fixtures giving it only what it needs. Checks that a test passing only on retry is reported as flaky and fixed, and that CI failures come with a recorded trace. Checks that locators find an element by role and accessible name first, by a test id only where role or text cannot or where a text change ought not to fail the test, and not by the DOM structure, a styling class or a position unless a stated departure applies, that an AutomationId is scoped by its container, and that a structural fallback prefers a unique ID, then CSS, to XPath. Checks that hermetic specs stub the network through the tool's interception API, that no spec exercises a third party the team does not control, that the suite stubs the network in the main alongside true end-to-end specs against the real server for its critical paths, that live specs run against a stable environment, and that on GitHub Actions a live spec needing secrets is gated from fork-triggered workflows where the team does so. Above all, checks that the change contains no credentials, tokens or API keys anywhere, fixtures, comments, mocked responses and build artifacts included; that secrets come from outside the source and are kept from the CI log, from `cy.session` ids, from structured CI secrets and from the browser; that env files and stored auth state are git-ignored and CI artifacts are handled as sensitive; that data is synthetic and specs sign in as test accounts, one per parallel worker where they change server-side state; and that each new assertion's rationale traces it to the test basis, such as the feature doc or plan, it derives from. Checks too that page objects hold no assertions beyond a check that their page loaded, and that the E2E spec asserts only what lower-level tests cannot confirm.

## A complete review must establish

- Each MUST and MUST NOT rule is kept, with no exception: `e2e-wait-on-conditions-not-time`: no spec waits a fixed period of time for the application to be ready; `e2e-register-long-running-work`: a suite that uses Espresso registers each long-running operation Espresso does not know of as an idling resource; `e2e-no-secrets-in-source`: the change holds no secret in its source code, fixtures, comments, mocked responses or build artifacts.
- Each SHOULD and SHOULD NOT rule is kept or its departure is stated: `write-deterministic-specs`, `e2e-wait-for-a-condition`, `e2e-no-mixed-waits`, `e2e-control-the-clock`, `e2e-use-retrying-assertions`, `e2e-isolate-test-state`, `e2e-fresh-browser-session-per-test`, `e2e-no-shared-test-data`, `e2e-control-database-data`, `e2e-reset-state-before-each-test`, `e2e-set-up-state-programmatically`, `e2e-fixtures-give-only-what-test-needs`, `e2e-retries-surface-flakiness`, `e2e-fix-flaky-tests`, `e2e-trace-on-ci-failure`, `e2e-test-what-the-user-sees`, `e2e-locators-user-facing-first`, `e2e-role-locator-with-accessible-name`, `e2e-scope-automation-id-by-container`, `e2e-avoid-dom-structure-locators`, `e2e-no-positional-locators`, `e2e-prefer-unique-id-to-css-to-xpath`, `hermetic-specs-mock-the-api`, `e2e-do-not-test-what-you-do-not-control`, `e2e-hermetic-by-default-live-for-critical-paths`, `e2e-live-environment-held-stable`, `e2e-credentials-from-environment`, `e2e-sensitive-files-git-ignored`, `e2e-secrets-kept-from-browser`, `e2e-secrets-out-of-ci-logs`, `e2e-no-secrets-in-session-id`, `e2e-ci-artifacts-treated-as-sensitive`, `e2e-one-secret-per-value`, `e2e-synthetic-data-not-real-user-data`, `e2e-dedicated-test-accounts`, `e2e-account-per-worker`, `e2e-page-objects-hold-no-assertions`, `e2e-focus-on-what-lower-levels-miss`, `rationale-cites-assertion-source`.
- Each MAY rule is noted where it was used: `e2e-lint-for-fixed-waits`, `e2e-locate-by-test-id`, `e2e-compose-finders-over-semantics-tree`, `e2e-select-live-specs-by-tag-or-project`, `e2e-gate-live-specs-needing-secrets`, `e2e-detect-secrets-before-commit`, `e2e-standard-test-secrets`, `e2e-separate-production-secrets`, `e2e-page-objects-keep-selectors-in-one-place`, `e2e-multiple-assertions-per-test`, `e2e-link-assertion-source-in-annotation`.

## A build must establish

- `write-deterministic-specs`: each spec passes or fails the same way on every run of the same code.
- `e2e-wait-on-conditions-not-time`: no spec waits a fixed period of time for the application to be ready.
- `e2e-wait-for-a-condition`: every wait in a spec is on a specific condition.
- `e2e-register-long-running-work`: in a suite that uses Espresso, each long-running operation Espresso does not know of is registered as an idling resource.
- `e2e-no-mixed-waits`: no spec mixes implicit and explicit waits.
- `e2e-control-the-clock`: each spec of time-dependent behaviour runs on a controlled clock.
- `e2e-use-retrying-assertions`: each assertion waits until its expected result is met.
- `e2e-lint-for-fixed-waits`: where used, a lint rule flags numeric fixed waits.
- `e2e-isolate-test-state`: each test passes when run alone and in any order, and relies on no state another test left.
- `e2e-fresh-browser-session-per-test`: each test runs in a fresh browser session, with its own cookies and storage.
- `e2e-no-shared-test-data`: no two tests share test data.
- `e2e-control-database-data`: each spec that works with a database controls the data in it.
- `e2e-reset-state-before-each-test`: state is reset before each test runs, not cleaned up after it.
- `e2e-set-up-state-programmatically`: login and application state are set up programmatically, not through the user interface.
- `e2e-fixtures-give-only-what-test-needs`: where fixtures are used, each gives the test what it needs and nothing else.
- `e2e-retries-surface-flakiness`: where retries run, a test that passed only on retry is reported as flaky.
- `e2e-fix-flaky-tests`: each flaky test found is fixed, not kept passing by retries or quarantine.
- `e2e-trace-on-ci-failure`: the suite records a trace of each E2E test that fails on CI.
- `e2e-test-what-the-user-sees`: each spec checks what the end user sees and does.
- `e2e-locators-user-facing-first`: each locator uses a user-facing attribute where one fits, role first, and a test id only where role or text cannot locate the element or a text change ought not to fail the test.
- `e2e-role-locator-with-accessible-name`: each role locator passes the element's accessible name.
- `e2e-locate-by-test-id`: where used, each test id is a `data-*` attribute, UIKit's `accessibilityIdentifier` or an AutomationId.
- `e2e-compose-finders-over-semantics-tree`: where used, Compose tests select nodes with finders over the semantics tree.
- `e2e-scope-automation-id-by-container`: each AutomationId locator is scoped by its container.
- `e2e-avoid-dom-structure-locators`: no locator is a CSS or XPath path through the DOM, a styling-coupled class or tag, or a direct manipulation of HTML elements.
- `e2e-no-positional-locators`: no locator picks an element by its position.
- `e2e-prefer-unique-id-to-css-to-xpath`: each structural fallback locator is a unique ID, else a CSS selector, before XPath.
- `hermetic-specs-mock-the-api`: each hermetic spec stubs its network responses through the tool's interception API.
- `e2e-do-not-test-what-you-do-not-control`: no spec exercises a site or server the team does not control.
- `e2e-hermetic-by-default-live-for-critical-paths`: most specs stub the network, and the unstubbed specs cover the critical paths.
- `e2e-live-environment-held-stable`: each live spec runs against an environment kept from changing.
- `e2e-select-live-specs-by-tag-or-project`: where used, live specs are selected by a tag, a project or an environment variable.
- `e2e-gate-live-specs-needing-secrets`: where used, on GitHub Actions, live specs that need repository secrets do not run on fork-triggered workflows.
- `e2e-no-secrets-in-source`: the change holds no secret: not in its source code, not in its fixtures, not in its comments, not in its mocked responses, not in its build artifacts.
- `e2e-credentials-from-environment`: each secret a spec uses comes from outside the source code.
- `e2e-sensitive-files-git-ignored`: each local file holding secrets or stored authentication state is git-ignored.
- `e2e-secrets-kept-from-browser`: no secret is handed to the browser context; each sensitive value is read through an API that keeps it from the browser.
- `e2e-secrets-out-of-ci-logs`: no secret appears in the CI log.
- `e2e-no-secrets-in-session-id`: no `cy.session` id holds a password, token or other sensitive data.
- `e2e-ci-artifacts-treated-as-sensitive`: CI traces, reports and logs are handled as sensitive data.
- `e2e-one-secret-per-value`: on GitHub Actions, each sensitive value is its own secret, not part of a structured blob.
- `e2e-detect-secrets-before-commit`: where used, secrets detection runs before commit or pull request.
- `e2e-standard-test-secrets`: where used, the organisation's standard test secrets are used universally across it.
- `e2e-separate-production-secrets`: where used, production secrets sit in a secret-management solution separate from development secrets.
- `e2e-synthetic-data-not-real-user-data`: fixtures, comments and mocked responses hold synthetic data, not real user data.
- `e2e-dedicated-test-accounts`: each spec that signs in signs in as a test account.
- `e2e-account-per-worker`: tests that change server-side state use one test account per parallel worker.
- `e2e-page-objects-keep-selectors-in-one-place`: where used, page objects give the specs a higher-level API and hold each element's selector in one place.
- `e2e-page-objects-hold-no-assertions`: no page object makes a verification or assertion other than a check that its page loaded.
- `e2e-focus-on-what-lower-levels-miss`: each E2E spec asserts only what lower-level tests cannot confirm, and no E2E spec re-tests the logic and edge cases lower-level tests cover.
- `e2e-multiple-assertions-per-test`: where used, a test makes several assertions.
- `rationale-cites-assertion-source`: each spec's rationale traces each assertion to the test basis it derives from.
- `e2e-link-assertion-source-in-annotation`: where used, each test's annotation links to the source of its assertions.

## Rationale

This section is informative.

Non-deterministic tests are useless, in Fowler's words, and Android calls a test without deterministic behaviour flaky. Waiting on time is the commonest cause. Playwright's API reference says never to wait for timeout, because tests that wait for time are inherently flaky, and Fowler says never to use bare sleeps; those two sources are why the fixed-wait rule is a MUST NOT. Cypress lists arbitrary waits as an anti-pattern, WebdriverIO calls `pause` a bad idea that only causes flaky tests, Selenium explains the failure, that the code cannot know how long to wait, and Android warns against arbitrary pauses; these recommend rather than forbid, so they stand behind the SHOULD on what to wait on instead. Espresso is the one platform that requires a mechanism: its documentation says each long-running operation it does not know of must be registered as an idling resource, which is why that rule alone among the waiting rules is a MUST; Espresso cannot synchronise with async work it does not know of. Controlling the clock is a SHOULD because Playwright describes its clock API without requiring it and Fowler's wrap-the-clock advice is a practitioner's. WebdriverIO warns that assertions which do not wait for their result cause flaky tests, and Playwright's web-first assertions wait for their condition, so retrying assertions are a SHOULD. The Cypress lint rule is a tool that catches fixed waits early; it is offered, not required, so it is a MAY.

Isolation lets each test run alone and in any order; Selenium adds that a new driver per test makes parallel runs simpler, and Playwright runs its worker processes in parallel. Playwright, Cypress and Fowler ask for isolation in recommending words; Selenium writes "must", but each isolation rule also cites a "should" claim, so the isolation rules are SHOULD. [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c) states isolation and determinism as MUST, and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379) states as MUST NOT that tests share mutable state, depend on execution order or have their flakiness ignored; this guideline's research supports SHOULD for the E2E forms of those rules (`write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`), and does not settle which strength of MUST and SHOULD the cookbook holds. Cypress and Fowler prefer resetting state before a test, or rebuilding it from scratch, to cleaning up after one. Setting state up through an API instead of the UI, Cypress, Selenium and Playwright say, makes tests faster and more stable. Retries are offered by Playwright, Cypress and Android; Playwright does not retry by default and reports a test that passed on retry as flaky, Android says flaky tests are always fixed, WebdriverIO warns against raising the rerun count, and Fowler says a quarantined test still has to be fixed soon. Recording a trace for CI failures is Playwright's best-practice advice, a recommendation from one tool owner, so it is a SHOULD.

The locator rules rest on the tool owners. The locator rules are SHOULD, or MAY, for reasons that differ by rule. `e2e-locators-user-facing-first` rests on Playwright's recommendation to prioritise user-facing attributes and explicit contracts, a recommendation in its own words. Role locators, Playwright's `getByRole`, are the closest match to how users and assistive technology perceive the page, and Testing Library makes its role queries the top preference for just about everything; WAI-ARIA is cited only for what the accessibility tree is, of which roles and accessible names are part. Kent C. Dodds calls `*ByRole` the number-one recommended query; that claim was refuted in part by the second check, so the rule could not be a MUST in any case. Playwright adds that a role locator usually passes the accessible name, and that positional methods are not recommended because a page change can make them pick the wrong element. Playwright calls test ids the most resilient way of testing, but not user facing, and uses them when role or text cannot locate the element; Testing Library recommends them only where no role or text match fits or makes sense; Cypress chooses content where a change of content ought to fail the test and a `data-*` attribute otherwise. These sources and the role-first ones describe one practice, so they make one rule, `e2e-locators-user-facing-first`, at SHOULD; its fallback to a test id is the narrower case, and it binds. `e2e-locate-by-test-id` says which attribute a test id is on each platform, and is a MAY because it names a choice of form, not a requirement. `e2e-test-what-the-user-sees`, `e2e-avoid-dom-structure-locators`, `e2e-prefer-unique-id-to-css-to-xpath` and `e2e-scope-automation-id-by-container` cite no claim the second check refuted; they are SHOULD because their sources recommend rather than require: Playwright says tests "should verify" what the end user sees and calls CSS and XPath "not recommended" because the DOM changes, WebdriverIO rejects styling-coupled selectors, Fowler says tests that manipulate HTML elements directly are brittle, Selenium calls a well-written CSS selector "the preferred method" where unique IDs are unavailable, and Microsoft says an AutomationId "typically needs container and scope information to be useful", being unique only among its siblings. Cypress's advice not to target by id concerns the first choice of locator, while Selenium's order, a unique ID, then CSS, then XPath, concerns the structural fallback, so the two do not conflict. `e2e-compose-finders-over-semantics-tree` is a MAY because Android's documentation describes Compose's finders without prescribing them.

Stubbing the network is how Playwright, Cypress, WebdriverIO and Selenium make a spec deterministic against servers it does not control, and Playwright and Cypress both say to test only what the team controls. Cypress suggests a mix, typically one true end-to-end test with the rest stubbed, and calls real-server tests a good idea around the critical paths of an application, such as login, signup and billing. `e2e-hermetic-by-default-live-for-critical-paths` is a SHOULD because Cypress writes "typically"; how many real-server specs a suite keeps belongs to the test pyramid. Software Engineering at Google says a nonhermetic large test can hardly be made deterministic, and Fowler says the gain from talking to the real system is outweighed by the need to stamp out non-determinism, so the suite leans hermetic. Playwright shows three ways to keep live and hermetic runs apart and prefers none, so that rule is a MAY. GitHub Actions passes no secrets, other than `GITHUB_TOKEN`, to the runner when a workflow is triggered from a forked repository, which is the reason a suite on GitHub Actions may gate a live spec that needs them; the claim covers GitHub Actions only.

Keeping secrets out of the source is a MUST NOT because OWASP ASVS 5.0 requires that secrets not be included in application source code or build artifacts; fixtures, comments and mocked responses are all source. Cypress calls hardcoding secrets in test files, or exposing them to the browser context, an anti-pattern; that recommends rather than forbids, and it stands behind the SHOULD on keeping secrets from the browser. The secrets rule covers secrets only; real user data is left to `e2e-synthetic-data-not-real-user-data`. Playwright and Cypress pass secrets in from environment variables and git-ignore stored auth state and env files, in recommending words, so those rules are SHOULD; GitHub's advice to be careful that secrets are not printed in a workflow's log, and Cypress's to keep sensitive data out of a `cy.session` id because its Command Log shows that id, are recommendations too. Keeping env files and stored auth state out of git is one practice, so it is one rule, `e2e-sensitive-files-git-ignored`. GitHub's guidance to mask sensitive values and review logs, OWASP's that secrets are never logged, and Cypress's warning that assertions and failing commands print values stand behind keeping secrets out of the CI log. Playwright says CI artifacts can contain credentials and tokens and are to be treated as carefully as that data; the second check refuted that claim in part, so the rule is a SHOULD and holds only what the quote supports. GitHub says structured data defeats log redaction, which relies on an exact match. OWASP's Secrets Management Cheat Sheet says to consider developer-level secrets detection, so that rule is a MAY. It lists creating standard test secrets, used universally across the organisation, among its general approaches to detecting secrets, community guidance that is not a test requirement, so that rule is a MAY. Its advice to separate production and development secrets says only "consider", so that rule is a MAY too. The synthetic-data rule rests on the UK ICO, the data-protection regulator, which says organisations should consider synthetic data where they do not need to, or cannot, share personal information, and on the Thoughtworks Radar, which independently puts production data in test environments on hold, calls fake data the safer approach and notes that test systems protect private data less; together they hold the rule at SHOULD. Signing in as test accounts rests on Playwright's authentication guide, which speaks of the test account a stored state could impersonate and of one testing account per parallel worker for tests that modify server-side state; it calls the per-worker approach the recommended one, so both rules are SHOULD.

Page objects that make no assertions come from Selenium, which says they never should, apart from one check that the page loaded, and from Fowler, who states it as his preference; the rule keeps Selenium's exception, and it is a SHOULD because Fowler states a preference. Playwright says what page objects are for: they simplify authoring with a higher-level API and simplify maintenance by keeping selectors in one place; it describes the pattern without requiring it, so using page objects is offered as a MAY, `e2e-page-objects-keep-selectors-in-one-place`. Not repeating lower-level assertions in E2E comes from Vocke's practical test pyramid, a practitioner source, so that rule is a SHOULD; how many E2E tests a suite holds belongs to the test pyramid. Software Engineering at Google adds that larger tests cover what unit tests cannot; not repeating lower-level assertions and covering what lower levels miss are one practice, so they are one rule, `e2e-focus-on-what-lower-levels-miss`. Cypress tells E2E authors to add multiple assertions; the second check refuted that claim in part, and it is offered as a MAY.

Tracing an assertion to the test basis it derives from rests on ISTQB, which calls traceability between the test basis and test cases important. That supports a SHOULD and no more: no source found makes an untraced rationale a fail. Naming what makes an assertion correct and citing its source are one practice, so they are one rule, `rationale-cites-assertion-source`, at SHOULD. The ISTQB claim was refuted in part by the second check, which is a further reason it carries no MUST. Playwright annotations carry a type and a description into the HTML report, which is why linking the source in an annotation is offered as a MAY.

No published study was found that measures flake rates by locator type or waiting strategy; the stability rules rest on the tool owners' documentation and practitioner experience. Apple publishes no text found on locator priority or on fixed sleeps beyond `waitForExistence(timeout:)`, and the Microsoft AutomationId page is the only Windows owner text found on stable locators.

## References

This section is informative; every reference below is informative, and none is normative.

- Playwright, *Best Practices*, *Page* (`waitForTimeout`), *Auto-waiting*, *Locators*, *Mock APIs*, *Isolation*, *Fixtures*, *Clock*, *Retries*, *Trace viewer*, *Setting up CI*, *Annotations*, *Projects*, *Parameterize tests*, *Authentication* and *Page object models*: https://playwright.dev/docs/best-practices, https://playwright.dev/docs/api/class-page, https://playwright.dev/docs/actionability, https://playwright.dev/docs/locators, https://playwright.dev/docs/mock, https://playwright.dev/docs/browser-contexts, https://playwright.dev/docs/test-fixtures, https://playwright.dev/docs/clock, https://playwright.dev/docs/test-retries, https://playwright.dev/docs/trace-viewer-intro, https://playwright.dev/docs/ci-intro, https://playwright.dev/docs/test-annotations, https://playwright.dev/docs/test-projects, https://playwright.dev/docs/test-parameterize, https://playwright.dev/docs/auth, https://playwright.dev/docs/pom
- Cypress, *Best Practices*, *Test Isolation*, *Test Retries*, *Network Requests*, *Environment Variables* and *session*: https://docs.cypress.io/app/core-concepts/best-practices, https://docs.cypress.io/app/core-concepts/test-isolation, https://docs.cypress.io/app/guides/test-retries, https://docs.cypress.io/app/guides/network-requests, https://docs.cypress.io/app/guides/environment-variables, https://docs.cypress.io/api/commands/session
- WebdriverIO, *Selectors*, *Best Practices*, *Retry Flaky Tests* and *Mocks and Spies*: https://webdriver.io/docs/selectors/, https://webdriver.io/docs/bestpractices/, https://webdriver.io/docs/retry/, https://webdriver.io/docs/mocksandspies/
- Selenium, *Tips on working with locators*, *Waiting Strategies*, *Avoid Sharing State*, *Fresh browser per test*, *Test Dependency*, *Generating application state*, *Mock External Services*, *Page object models* and *Gmail, email and Facebook logins*: https://www.selenium.dev/documentation/test_practices/encouraged/locators/, https://www.selenium.dev/documentation/webdriver/waits/, https://www.selenium.dev/documentation/test_practices/encouraged/avoid_sharing_state/, https://www.selenium.dev/documentation/test_practices/encouraged/fresh_browser_per_test/, https://www.selenium.dev/documentation/test_practices/discouraged/test_dependency/, https://www.selenium.dev/documentation/test_practices/encouraged/generating_application_state/, https://www.selenium.dev/documentation/test_practices/encouraged/mock_external_services/, https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/, https://www.selenium.dev/documentation/test_practices/discouraged/gmail_email_and_facebook_logins/
- Testing Library, *About Queries* and *Guiding Principles*: https://testing-library.com/docs/queries/about/, https://testing-library.com/docs/guiding-principles
- W3C, *Accessible Rich Internet Applications (WAI-ARIA) 1.2*: https://www.w3.org/TR/wai-aria-1.2/
- Apple Developer Documentation, *XCUIAutomation*, *accessibilityIdentifier* (UIKit) and *waitForExistence(timeout:)*: https://developer.apple.com/documentation/xcuiautomation, https://developer.apple.com/documentation/uikit/uiaccessibilityidentification/accessibilityidentifier, https://developer.apple.com/documentation/xcuiautomation/xcuielement/waitforexistence(timeout:)
- Android Developers, *Big test stability*, *Espresso idling resources*, *Testing APIs* (Compose), *Synchronize your tests* (Compose) and *Write automated tests with UI Automator*: https://developer.android.com/training/testing/instrumented-tests/stability, https://developer.android.com/training/testing/espresso/idling-resource, https://developer.android.com/develop/ui/compose/testing/apis, https://developer.android.com/develop/ui/compose/testing/synchronization, https://developer.android.com/training/testing/other-components/ui-automator
- Microsoft Learn, *Use the AutomationID Property*: https://learn.microsoft.com/en-us/dotnet/framework/ui-automation/use-the-automationid-property
- GitHub Docs, *Using secrets in GitHub Actions*, *Events that trigger workflows* and *Secure use reference*: https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions, https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows, https://docs.github.com/en/actions/reference/security/secure-use
- OWASP, *Application Security Verification Standard 5.0*, V13 Configuration (13.3.1), and *Secrets Management Cheat Sheet*: https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x22-V13-Configuration.md, https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
- ICO, *Synthetic data*: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/privacy-enhancing-technologies/what-pets-are-there/synthetic-data
- ISTQB, *Certified Tester Foundation Level Syllabus v4.0.1*, section 1.4.4: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
- Martin Fowler, *Eradicating Non-Determinism in Tests* and *PageObject*: https://martinfowler.com/articles/nonDeterminism.html, https://martinfowler.com/bliki/PageObject.html
- Ham Vocke, *The Practical Test Pyramid*: https://martinfowler.com/articles/practical-test-pyramid.html
- Titus Winters, Tom Manshreck and Hyrum Wright (eds.), *Software Engineering at Google*, chapter 14, *Larger Testing*: https://abseil.io/resources/swe-book/html/ch14.html
- Kent C. Dodds, *Common mistakes with React Testing Library*: https://kentcdodds.com/blog/common-mistakes-with-react-testing-library
- Thoughtworks Technology Radar, *Production data in test environments*: https://www.thoughtworks.com/radar/techniques/production-data-in-test-environments

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | Renamed e2e-test-id-only-when-no-user-facing-locator to e2e-locate-by-test-id, a name that matches its MAY rule |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: end-to-end test authoring, written from research |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
