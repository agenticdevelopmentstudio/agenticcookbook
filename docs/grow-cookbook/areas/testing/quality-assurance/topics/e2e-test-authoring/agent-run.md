# Research agent run: e2e-test-authoring

The research team could not run (team_probe: missing distributions: PyYAML, aiohttp, mcp, websockets); one fresh Opus Agent ran the `research` prompt. Its reply, verbatim:

The research for e2e-test-authoring is written, and the validate command prints "Research passed." It also prints one advisory: `prior-rule-kept` on `rationale-names-what-makes-assertion-correct`. That warning is expected, because the brief requires a `-prior` claim for any contradicted rule.

Files:
- cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/research/research.json
- cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/research/research.md

Claims per question (125 in all):
- best-practices: 29 (includes the one prior claim)
- known-solutions: 53
- platform-guidelines: 26
- experts-view: 17

Every non-prior quote was checked word for word against the text of the pages I fetched. `open_questions` is `[]` because there are no splits.

Verdicts (rule | verdict | claims):
write-deterministic-specs | supported | pg-android-nondeterministic-is-flaky, ev-fowler-nondeterminism-useless, bp-pw-no-wait-for-timeout, bp-pw-tests-isolated, ev-google-nonhermetic-not-deterministic
e2e-wait-on-conditions-not-time | supported | bp-pw-no-wait-for-timeout, ev-fowler-no-bare-sleeps, bp-cy-no-arbitrary-wait, ks-wdio-no-pause, ks-se-sleep-fails, pg-android-avoid-sleep
e2e-wait-for-a-condition | supported | ks-pw-auto-wait-actionability, bp-pw-web-first-assertions-wait, bp-cy-wait-on-explicit-condition, pg-apple-wait-for-existence, pg-android-compose-wait-until, pg-android-uiautomator-built-in-wait, ev-fowler-no-bare-sleeps
e2e-register-long-running-work | supported | pg-android-must-register-idling-resource, pg-android-espresso-unaware-of-other-async
e2e-no-mixed-waits | supported | ks-se-no-mixed-waits
e2e-control-the-clock | supported | ks-pw-clock-api, ev-fowler-wrap-the-clock
e2e-isolate-test-state | supported | bp-pw-tests-isolated, bp-cy-run-independently, ks-se-any-order, ev-fowler-any-sequence
e2e-fresh-browser-session-per-test | supported | ks-pw-browser-context-per-test, ks-cy-isolation-resets-context, ks-se-new-driver-per-test, ks-se-clean-known-state, bp-pw-tests-isolated
e2e-no-shared-test-data | supported | ks-se-no-shared-data, bp-pw-tests-isolated
e2e-control-database-data | supported | bp-pw-control-database-data, bp-cy-reseed-database
e2e-reset-state-before-each-test | supported | bp-cy-clean-state-before, bp-cy-reseed-database, ks-se-clean-known-state, ev-fowler-rebuild-state
e2e-set-up-state-programmatically | supported | bp-cy-programmatic-login, ks-se-state-via-api, ks-pw-api-login
e2e-fixtures-give-only-what-test-needs | supported | ks-pw-fixtures-only-what-needed, ks-cy-fixture-repeatable
e2e-retries-surface-flakiness | supported | ks-pw-retries-categorize-flaky, ks-cy-retries-detect-flakiness, ks-pw-no-retries-by-default
e2e-fix-flaky-tests | supported | pg-android-fix-flaky-tests, ks-wdio-do-not-raise-rerun, ev-fowler-quarantine-then-fix
e2e-trace-on-ci-failure | supported | bp-pw-trace-viewer-for-ci, bp-pw-trace-on-first-retry
e2e-test-what-the-user-sees | supported | bp-pw-verify-end-user-behaviour, ev-tl-resemble-how-software-is-used, pg-apple-ui-test-as-a-person
e2e-locators-user-facing-first | supported | bp-pw-user-facing-attributes, pg-pw-role-locators-like-assistive-tech, ks-tl-byrole-top-preference, pg-aria-accessibility-tree, bp-cy-contains-when-content-matters, ks-pw-no-css-xpath, ev-kcd-byrole-number-one
e2e-locate-by-test-id | supported | ks-pw-test-id-resilient, bp-cy-data-attributes, pg-apple-accessibility-identifier, pg-ms-automationid-unique-among-siblings
e2e-compose-finders-over-semantics-tree | supported | pg-android-compose-finders
e2e-scope-automation-id-by-container | supported | pg-ms-automationid-needs-container
e2e-avoid-dom-structure-locators | supported | ks-pw-no-css-xpath, bp-pw-dom-structure-fails, ks-wdio-resilient-selectors, ks-wdio-styling-selector-never, bp-cy-no-css-attribute-targets, ev-fowler-direct-html-is-brittle
e2e-prefer-unique-id-to-css-to-xpath | supported | ks-se-id-preferred, ks-se-css-over-xpath
hermetic-specs-mock-the-api | supported | bp-pw-network-api-guarantee-response, ks-pw-mock-network-har, ks-wdio-mock-responses, ks-se-mock-external-services
e2e-do-not-test-what-you-do-not-control | supported | bp-pw-only-test-what-you-control, bp-cy-only-test-sites-you-control, ks-se-no-third-party-logins
e2e-hermetic-by-default-live-for-critical-paths | supported | ks-cy-stub-the-rest, ks-cy-critical-paths-true-e2e, ks-cy-unstubbed-is-true-e2e, ev-google-nonhermetic-not-deterministic, ev-fowler-real-system-nondeterminism
e2e-live-environment-held-stable | supported | bp-pw-control-database-data
e2e-select-live-specs-by-tag-or-project | supported | ks-pw-tags-filter, ks-pw-projects-environments, ks-pw-env-var-switches-target
e2e-gate-live-specs-needing-secrets | supported | pg-gh-fork-gets-no-secrets
no-credentials-or-real-user-data | supported | pg-asvs-no-secrets-in-source, bp-cy-no-hardcoded-secrets, ks-pw-secrets-from-outside
e2e-credentials-from-environment | supported | ks-pw-secrets-from-outside, bp-cy-secrets-in-ci-store, bp-cy-env-for-sensitive-values
e2e-env-file-git-ignored | supported | ks-cy-env-json-gitignore, bp-cy-gitignore-secret-files
e2e-stored-auth-state-git-ignored | supported | ks-pw-auth-dir-gitignore, ks-pw-auth-state-sensitive
e2e-secrets-kept-from-browser | supported | bp-cy-no-hardcoded-secrets, bp-cy-env-for-sensitive-values
e2e-secrets-out-of-ci-logs | supported | pg-gh-mask-sensitive-values, pg-gh-review-logs-for-secrets, pg-owasp-secrets-never-logged, ks-cy-assertions-log-values
e2e-no-secrets-in-session-id | supported | ks-cy-session-id-no-secrets
e2e-synthetic-data-not-real-user-data | supported | pg-ico-synthetic-data, ev-tw-production-data-hold, ev-tw-test-systems-less-protected
e2e-dedicated-test-accounts | supported | ks-pw-account-per-worker, ks-pw-auth-state-sensitive, ks-se-no-third-party-logins
e2e-account-per-worker | supported | ks-pw-account-per-worker, ks-pw-different-accounts-when-state-changes
e2e-standard-test-secrets | supported | pg-owasp-standard-test-secrets
e2e-separate-production-secrets | supported | pg-owasp-separate-production-secrets
e2e-page-objects-hold-no-assertions | supported | ks-se-pom-no-assertions, ks-se-pom-page-loaded-check, ev-fowler-no-assertions-in-page-objects, ks-pw-pom-higher-level-api
e2e-do-not-repeat-lower-level-assertions | supported | ev-vocke-no-repeat-lower-level, ev-vocke-push-tests-down
e2e-focus-on-what-lower-levels-miss | supported | ev-google-larger-tests-cover-what-unit-tests-cannot, ev-vocke-push-tests-down
rationale-cites-assertion-source | supported | pg-istqb-traceability
rationale-names-what-makes-assertion-correct | contradicted (the sources support SHOULD, not MUST) | rationale-names-what-makes-assertion-correct-prior, pg-istqb-traceability
e2e-link-assertion-source-in-annotation | supported | ks-pw-annotations-in-report
e2e-role-locator-with-accessible-name | new (SHOULD) | ks-pw-role-with-accessible-name, ev-kcd-byrole-number-one
e2e-no-positional-locators | new (SHOULD NOT) | ks-pw-no-positional-locators
e2e-test-id-only-when-role-or-text-cannot-locate | new (SHOULD) | ks-tl-testid-last, ks-pw-test-id-when-no-role-or-text, bp-cy-contains-when-content-matters
e2e-use-retrying-assertions | new (SHOULD) | ks-wdio-no-manual-assertions, bp-pw-web-first-assertions-wait
e2e-lint-for-fixed-waits | new (MAY) | bp-cy-lint-fixed-waits
e2e-multiple-assertions-per-test | new (MAY) | bp-cy-multiple-assertions
e2e-ci-artifacts-treated-as-sensitive | new (SHOULD) | bp-pw-ci-artifacts-sensitive, ks-cy-assertions-log-values
e2e-one-secret-per-value | new (SHOULD NOT use structured secrets) | pg-gh-no-structured-secrets
e2e-detect-secrets-before-commit | new (MAY) | pg-owasp-secrets-detection-before-commit
