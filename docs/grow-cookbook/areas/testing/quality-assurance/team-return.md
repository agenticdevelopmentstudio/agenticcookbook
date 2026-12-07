# Team return: testing/quality-assurance

Rules the research could not support (rule 3 of `rule-ownership-and-strength`). Each has left the
cookbook and returns, word for word, to the team that wrote it, as that team's own policy. A slot's
old value returns as the team's setting of that slot (rule 4). Written by `team_return.py`; never
edited by hand.

## exploratory-testing-charters — `guidelines/testing/quality-assurance/exploratory-testing-charters`

- **charter-may-carry-optional-contents** (slot `charter-optional-fields`, the team's setting): "A charter MAY also carry exit criteria, test ideas or techniques, entry criteria, the test environment, and limitations stating what the product must never do."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md`
- **session-has-hard-step-cap** (unsupported): "This MUST hold: Hard cap: 25 browser steps per pass."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md`
- **session-length-within-reported-range** (slot `session-time-box-length`, the team's setting): "A team MAY set a session's time box anywhere from about 10 to about 120 minutes, the range practitioners report."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md`
- **stay-on-charter-origin** (unsupported): "This MUST hold: Stay on the site's own origin."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md`

## test-failure-triage — `guidelines/testing/quality-assurance/test-failure-triage`

- **high-confidence-needs-reproduction-and-mechanism** (slot `confidence-scale`, the team's setting): "This MUST hold: `confidence` is 1-10. A 9 or 10 appears only where the evidence describes an actual reproduction *and* states the mechanism."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/test-failure-triage/rules.md`
- **spec-rot-names-new-assertion** (unsupported): "This MUST hold: A **spec-rot** verdict carries a non-empty `suggested_fix` naming what the spec should assert now. A suggested_fix that restates the failure, or says the spec needs updating without saying to what, is a fail."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/test-failure-triage/rules.md`

## test-impact-analysis — `guidelines/testing/quality-assurance/test-impact-analysis`

- **always-select-new-changed-and-failing-tests** (slot `recent-test-window`, the team's setting): "A selection SHOULD always include the tests that were added, changed, failed or flaky within a window the team states and records, whatever the change-based analysis selects."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/test-impact-analysis/rules.md`
- **retrain-a-learned-selector** (slot `selector-retraining-cadence`, the team's setting): "A team that selects tests with a learned model SHOULD retrain it, on a cadence the team states and records, on the test results of changes submitted since it was last trained."
  - from: `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/test-impact-analysis/rules.md`
