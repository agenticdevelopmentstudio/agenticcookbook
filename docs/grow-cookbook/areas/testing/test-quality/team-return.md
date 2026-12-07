# Team return: testing/test-quality

Rules the research could not support (rule 3 of `rule-ownership-and-strength`). Each has left the
cookbook and returns, word for word, to the team that wrote it, as that team's own policy. A slot's
old value returns as the team's setting of that slot (rule 4). Written by `team_return.py`; never
edited by hand.

## flaky-test-prevention — `guidelines/testing/flaky-test-prevention`

- **must-treat-intermittent-failure-as-p1** (slot `flaky-test-priority`, the team's setting): "If a test fails intermittently, it is broken. It MUST be treated as a P1 bug."
  - from: `git:d5563d9128a9b645232fb583634cc7cb4f6362b1:cookbook/guidelines/testing/flaky-test-prevention/rules.md`

## properties-of-good-tests — `guidelines/testing/properties-of-good-tests`

- **should-be-fast** (slot `test-speed-budget`, the team's setting): "Tests SHOULD be **Fast** — milliseconds per unit test, seconds per integration test."
  - from: `git:d5563d9128a9b645232fb583634cc7cb4f6362b1:cookbook/guidelines/testing/properties-of-good-tests/rules.md`
