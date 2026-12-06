# Research brief: e2e-test-authoring

- **Area:** `testing/quality-assurance`
- **Topic:** `e2e-test-authoring` (existing topic, integrated once; this is a whole-topic re-run under the rules: every rule its `rules.md` holds now is verified)
- **Artifact:** `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** Technology / software (intent Do; domain browser end-to-end testing; method tool documentation and practitioner sources).
- **Research bar:** Technology / software, no escalation (owner approval 2026-11-24, Owner question 1).

## The topic

How an end-to-end (E2E) spec is written so it tests what a user does and stays stable: the locators it uses (role, label, text, test id) and those it avoids, how it waits without fixed sleeps and keeps each test's state isolated, when it mocks the network (hermetic) and when it runs against a live or preview environment and how the two are kept apart, how it gets test accounts and secrets without committing them, and how it states the rationale for what it asserts.

The cookbook states general practice for any team that tests a product, not myagenticteams-qa-team's: the adh `e2e/` and `e2e/live/` layout, the `@smoke` tag, the LoginCard selectors and the `page.route` mocks of adh sites, the hub path for exploratory reports and charters, the JSON output contracts (fenced blocks, fingerprints, field names the team's runner parses), the team's step budgets and the site registry stay in the team and are not researched (owner ruling, 2026-11-21). No finding, claim or rule names any of them.

**Not this topic's:**

- That E2E runs at all, and which journeys it covers, is `cookbook/guidelines/testing/the-testing-workflow`'s (`should-verify-end-to-end`, `should-cover-critical-user-journeys-in-e2e`); this topic cites it and does not restate it.
- The tool choice for TypeScript is `cookbook/guidelines/implementing/testing/testing`'s (`should-use-playwright-for-end-to-end-tests`); how many E2E tests a suite holds is `cookbook/guidelines/planning/testing/test-pyramid`'s. Both are cited for scope.
- E2E as the costly alternative to contracts is `cookbook/guidelines/testing/contract-testing`'s; E2E against preview environments is `cookbook/guidelines/shipping/ephemeral-environments`'s. Cited where the hermetic-versus-live question touches them.
- Quarantining a flaky test is `cookbook/guidelines/testing/flaky-test-quarantine`'s; classifying a failed test is the sibling topic `test-failure-triage`'s.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the platforms are the web (Playwright, Cypress, WebdriverIO and Selenium/WebDriver, Testing Library, the W3C WAI-ARIA roles and the accessibility tree locators rest on), Apple (XCUITest / XCTest UI testing) and Android (Espresso, UI Automator, Compose testing). Windows desktop UI automation (WinAppDriver, UI Automation) is in scope only where its owner publishes guidance on stable locators; if none bears on this topic, say so in one line.

## Research questions (from the area plan, verbatim)

1. Best practice: how should a browser end-to-end spec be written so it tests what a user does, stays stable as the UI changes and states the rationale for what it checks?
2. Known solutions: how do Playwright, Cypress, WebdriverIO and Selenium compare on locators, auto-waiting, network mocking, tracing and parallel runs, and what do page objects and fixtures add?
3. Platform guidelines: what do Playwright's best-practices and locator guides, Testing Library's query priority, the WAI-ARIA roles the locators rest on, and Apple's XCUITest and Android's Espresso guides say about writing stable UI tests?
4. The expert's view: what do test engineers say teams get wrong with end-to-end specs (CSS-path selectors, fixed sleeps, shared state between tests, specs that duplicate unit tests), and what to do instead?
5. **E2E selector strategy**: find the locator priority the tool owners and Testing Library publish, and state which locators a spec uses first, when a test id is warranted, and which it never uses.
6. **Hermetic versus live E2E runs**: find how teams split mocked-network specs from specs against a live or preview environment, and state when a spec is hermetic, when it runs live, and how each is tagged and gated.
7. **E2E determinism**: find the tool owners' guidance on waiting, retries, test isolation, clocks and test data, and state the rules that keep a spec free of timing flakes.
8. **E2E secret handling**: find how the tool owners and security guidance provide test accounts and secrets to specs (environment variables, secret stores, stored auth state), and state how a spec gets credentials without committing them.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (specifications, standards, the tool and platform owners' own
  documentation, the published studies themselves) come before secondary ones (practitioner articles, books);
  use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- This is a whole-topic re-run. The research verifies every rule the artifact holds now, listed below, each
  quoted **verbatim** from `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (only each rule's
  trailing citation list of the earlier research, `(claims: ...)`, is left off: those claim ids are not
  evidence and are replaced by this research). Each rule is a claim to check, never a source. Never restate
  or summarize a rule. The artifact's other parts (how-to, examples, review and build bars) restate these
  rules by name and hold no rule of their own. The earlier `research/` in the artifact folder is replaced by
  this research: never cite it, never copy a claim from it unchecked.
- Settle every verdict by `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, in order:
  rule 2 (strength: `supported` only at the rule's stated keyword, MUST needing a source that requires it;
  `contradicted` when the sources support a lower strength or find against the rule, research.md saying
  which strength they support; `unsupported` only when no source speaks to the practice at all), rule 4
  (a value no source fixes, such as a number, cadence, scale or vocabulary: a `slot` verdict naming the
  kebab-case slot), then a real split only when all three of its conditions hold. No claim, finding, rule
  name or new rule carries a team's words: no team or specialist names, no team-specific setting.
- A rule the research does not support at its stated strength, or leaves to a slot, is recorded as its own
  `<rule-name>-prior` claim, `source_type` `prior cookbook text`, its one citation `title`
  `e2e-test-authoring (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above owes at least one `new` verdict, unless a listed rule already covers it.
- `open_questions` holds exactly the `split` verdicts' questions, one each, and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/rules.md` at `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, under the rules part's own subheading. The names are the artifact's own and are fixed from here on.


### Determinism and waiting

1. **write-deterministic-specs** (SHOULD): "An E2E spec SHOULD be deterministic, so that it does not pass on some runs and fail on others."
2. **e2e-wait-on-conditions-not-time** (MUST NOT): "An E2E spec MUST NOT wait a fixed time, such as a sleep, a pause or a wait for a timeout, for the application to be ready."
3. **e2e-wait-for-a-condition** (SHOULD): "Where a spec has to wait, it SHOULD wait until a specific condition is met, through an action that auto-waits for actionability, an assertion that retries until its condition holds, or an explicit wait for an element or state."
4. **e2e-register-long-running-work** (MUST): "A suite that uses Espresso MUST register each long-running operation of the app that Espresso does not know of as an idling resource."
5. **e2e-no-mixed-waits** (SHOULD NOT): "Where the tool has both implicit and explicit waits, as Selenium WebDriver does, a spec SHOULD NOT mix them."
6. **e2e-control-the-clock** (SHOULD): "A spec that tests time-dependent behaviour SHOULD control the clock, through the tool's clock API or a wrapped system clock, rather than depend on real time."

### Test state

7. **e2e-isolate-test-state** (SHOULD): "Each E2E test SHOULD run independently of every other test and still pass, relying on no state another test left."
8. **e2e-fresh-browser-session-per-test** (SHOULD): "Each test SHOULD get its own browser session, such as a new browser context or a new driver instance, with its own storage and cookies."
9. **e2e-no-shared-test-data** (SHOULD NOT): "Tests SHOULD NOT share test data."
10. **e2e-control-database-data** (SHOULD): "A spec that works with a database SHOULD control the data in it."
11. **e2e-reset-state-before-each-test** (SHOULD): "State SHOULD be reset before each test runs, such as by clearing the app's data, rather than cleaned up after it."
12. **e2e-set-up-state-programmatically** (SHOULD): "A spec SHOULD log in and set up the application's state programmatically, such as through an API, rather than through the browser."
13. **e2e-fixtures-give-only-what-test-needs** (SHOULD): "Where a suite uses fixtures, each fixture SHOULD give the test everything it needs and nothing else."

### Retries, flakiness and traces

14. **e2e-retries-surface-flakiness** (SHOULD): "Where a run retries failed E2E tests, a test that failed first and passed on retry SHOULD be reported as flaky, not as passed."
15. **e2e-fix-flaky-tests** (SHOULD): "A flaky E2E test SHOULD be fixed, even where retries let the run pass."
16. **e2e-trace-on-ci-failure** (SHOULD): "A suite SHOULD record a trace for each E2E test that fails on CI, to debug the failure from instead of videos and screenshots."

### Locators

17. **e2e-test-what-the-user-sees** (SHOULD): "An E2E spec SHOULD verify what the end user sees and does, interacting with the product as a person would, not its implementation details."
18. **e2e-locators-user-facing-first** (SHOULD): "A spec SHOULD locate an element by a user-facing attribute, such as its role and accessible name, its label or its text, or by an explicit contract, such as a test id, in preference to a locator that depends on the DOM structure."
19. **e2e-locate-by-test-id** (MAY): "A spec MAY locate an element by a test id: a `data-*` attribute on the web, UIKit's `accessibilityIdentifier` or an AutomationId in Windows UI Automation."
20. **e2e-compose-finders-over-semantics-tree** (MAY): "A Compose UI test MAY select the nodes it acts on or asserts on with finders over the semantics tree."
21. **e2e-scope-automation-id-by-container** (SHOULD): "A Windows UI Automation locator that uses an AutomationId SHOULD scope it by the element's container."
22. **e2e-avoid-dom-structure-locators** (SHOULD NOT): "A spec SHOULD NOT locate elements by CSS or XPath selectors that depend on the DOM structure, or by manipulating HTML elements directly."
23. **e2e-prefer-unique-id-to-css-to-xpath** (SHOULD): "Where a spec falls back to a structural locator, it SHOULD prefer a unique ID, then a well-written CSS selector, to XPath."

### Hermetic and live specs

24. **hermetic-specs-mock-the-api** (SHOULD): "A hermetic spec SHOULD guarantee the responses it needs by stubbing the network through the test tool's interception API, such as route mocks or HAR replay, or through a test double."
25. **e2e-do-not-test-what-you-do-not-control** (SHOULD NOT): "An E2E spec SHOULD NOT exercise external sites or third-party servers the team does not control."
26. **e2e-hermetic-by-default-live-for-critical-paths** (SHOULD): "A suite SHOULD stub the network in the main, mixed with true end-to-end specs against the real server, which suit the critical paths of the application."
27. **e2e-live-environment-held-stable** (SHOULD): "A spec that runs against a live staging environment SHOULD run against one that is kept from changing."
28. **e2e-select-live-specs-by-tag-or-project** (MAY): "A suite MAY keep its live specs apart from its hermetic ones by a tag filtered at run time, by a project with its own test filter and settings, or by an environment variable that switches the target."
29. **e2e-gate-live-specs-needing-secrets** (MAY): "A suite run on GitHub Actions MAY gate a live spec that needs repository secrets by where the run comes from, so that it does not run on a workflow triggered from a forked repository, which is passed no secrets other than `GITHUB_TOKEN`."

### Secrets

30. **no-credentials-or-real-user-data** (MUST NOT): "A change to E2E specs MUST NOT contain credentials, tokens or API keys: not in fixtures, not in comments, not in mocked responses."
31. **e2e-credentials-from-environment** (SHOULD): "A spec SHOULD get the secrets it needs from outside the source code, such as from environment variables or the CI's secret store."
32. **e2e-env-file-git-ignored** (SHOULD): "A local environment file that holds sensitive values SHOULD be git-ignored."
33. **e2e-stored-auth-state-git-ignored** (SHOULD): "Stored authentication state, such as a saved browser-state file, SHOULD be kept in a git-ignored directory."
34. **e2e-secrets-kept-from-browser** (SHOULD NOT): "A spec SHOULD NOT hand a secret to the browser as a configuration value."
35. **e2e-secrets-out-of-ci-logs** (SHOULD): "A spec SHOULD keep its secrets from being printed in the CI log."
36. **e2e-no-secrets-in-session-id** (SHOULD): "A Cypress spec SHOULD keep passwords, tokens and other sensitive data out of the id of a `cy.session`, which Cypress shows in its Command Log."

### Accounts and test data

37. **e2e-synthetic-data-not-real-user-data** (SHOULD): "The fixtures, comments and mocked responses of a change to E2E specs SHOULD hold synthetic or fake data in place of real user data."
38. **e2e-dedicated-test-accounts** (SHOULD): "A spec that signs in SHOULD sign in as a test account."
39. **e2e-account-per-worker** (SHOULD): "Tests that change server-side state SHOULD use one test account per parallel worker."
40. **e2e-standard-test-secrets** (MAY): "An organisation MAY create standard test secrets and use them universally across the organisation."
41. **e2e-separate-production-secrets** (MAY): "A team MAY keep its production secrets in a separate secret-management solution from its development secrets."

### What a spec asserts

42. **e2e-page-objects-hold-no-assertions** (SHOULD): "Where a suite uses page objects, the page objects SHOULD make no verifications or assertions other than checks of their page's own invariants; the test makes them."
43. **e2e-do-not-repeat-lower-level-assertions** (SHOULD NOT): "An E2E spec SHOULD NOT re-test the conditional logic and edge cases that lower-level tests already cover."
44. **e2e-focus-on-what-lower-levels-miss** (SHOULD): "An E2E spec SHOULD focus on the part of the behaviour that lower-level tests could not cover."
45. **rationale-cites-assertion-source** (SHOULD): "A spec's rationale SHOULD cite the feature doc or plan that each of its assertions derives from."
46. **rationale-names-what-makes-assertion-correct** (MUST): "A spec's rationale MUST keep this true: The rationale names the feature doc, plan, or commit the new assertion derives from. A rationale that argues the assertion is sensible, without citing what makes it correct, is a fail."
47. **e2e-link-assertion-source-in-annotation** (MAY): "A test MAY carry the link to the source of its assertions as an annotation, so that the link appears in the test report."
