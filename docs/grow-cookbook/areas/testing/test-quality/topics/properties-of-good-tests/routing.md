# Routing: properties-of-good-tests

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **must-be-isolated** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: FIRST states, as a must, that tests have no dependency on the order they run in. (Agile in a Flash; claim `first-no-order-dependency`)
  - from: JUnit says true unit tests typically should not rely on the order in which they run. (JUnit; claim `junit-unit-tests-not-order-dependent`)
  - from: Tests should strive to be hermetic and assume as little as possible about their environment, including the order tests run in. (O'Reilly Media / abseil.io; claim `google-hermetic-order`)
  - from: Keep tests isolated so that running one test does not affect any other. (martinfowler.com; claim `fowler-keep-tests-isolated`)
  - from: Beck's Isolated property: a test's result does not depend on the order in which tests run. (testdesiderata.com; claim `beck-isolated-order-independent`)
  - from: Unit tests are isolated from each other by building their own fixtures from scratch each time. (Software Design: Tidy First? (newsletter.kentbeck.com); claim `beck-unit-tests-isolated-fixtures`)
  - from: Beck treats isolation as what makes a test a unit test, while saying non-isolated tests can still be useful. (Software Design: Tidy First? (newsletter.kentbeck.com); claim `beck-isolation-defines-unit-test`)
  - from: Microsoft defines an isolated unit test as standalone, runnable in isolation, with no dependencies on outside factors. (Microsoft Learn; claim `dotnet-isolated`)
  - from: Swift Testing runs tests in parallel by default, so tests that share state are exposed by the runner itself. (Apple Developer Documentation; claim `swift-testing-parallel-default`)
  - from: Apple warns that tests using shared state such as global variables can give unreliable outcomes when run in parallel. (Apple Developer Documentation; claim `swift-testing-shared-state-unreliable`)
  - from: pytest names an insufficiently isolated test environment as the root cause of flaky tests. (pytest documentation; claim `pytest-flaky-not-isolated`)
  - from: A test that fails only when run in parallel can indicate it relies on test ordering. (pytest documentation; claim `pytest-xdist-ordering`)
  - from: Lack of isolation is a common cause of non-deterministic tests. (martinfowler.com; claim `fowler-isolation-cause-nondeterminism`)
- **must-be-composable** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A test should pass or fail the same way whether run in its suite or on its own. (Agile in a Flash; claim `first-same-in-suite-or-alone`)
  - from: JUnit says true unit tests typically should not rely on the order in which they run. (JUnit; claim `junit-unit-tests-not-order-dependent`)
  - from: Beck's Composable property means testing different dimensions of variability separately and combining the results, not running tests in any subset or order. (testdesiderata.com; claim `beck-composable-definition`)
  - from: go test -run runs only the tests matching a regular expression, a subset run. (pkg.go.dev; claim `go-run`)
  - from: Jest's --testNamePattern runs only the tests whose names match a pattern, a subset run. (Jest; claim `jest-testnamepattern`)
- **must-be-deterministic** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Beck's Deterministic property: if nothing changes, a test's result should not change. (testdesiderata.com; claim `beck-deterministic`)
  - from: Microsoft's Repeatable characteristic: a unit test returns the same result when nothing changes between runs. (Microsoft Learn; claim `dotnet-repeatable`)
  - from: Google ranks speed and determinism as the most important qualities of a test suite. (O'Reilly Media / abseil.io; claim `google-speed-and-determinism`)
  - from: As flakiness approaches one per cent, tests begin to lose their value. (O'Reilly Media / abseil.io; claim `google-flakiness-erodes-value`)
  - from: Once a team starts ignoring a test's failures, the test is useless. (martinfowler.com; claim `fowler-nondeterministic-useless`)
  - from: FIRST's Repeatable: tests can be run again and again without intervention. (Agile in a Flash; claim `first-repeatable`)
  - from: To keep unit tests deterministic, code that uses a clock or random numbers should receive those values from its tests. (Software Design: Tidy First? (newsletter.kentbeck.com); claim `beck-unit-tests-deterministic-inject-clock`)
  - from: Tests that are not hermetic do not give reproducible results. (Bazel; claim `bazel-hermetic-reproducible`)
- **must-isolate-test-vectors** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: In a table-driven test each table entry is a complete test case with inputs and expected results. (go.dev; claim `go-table-entry-complete`)
  - from: pytest's parametrize defines multiple sets of arguments for one test function, a table of inputs and expected results. (pytest documentation; claim `pytest-parametrize-sets`)
  - from: Each parameter set runs and is reported as its own test, so one failing input/output pair fails alone. (pytest documentation; claim `pytest-parametrize-one-pair-fails`)
- **must-make-expected-results-deterministic** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A specification's expected outcome should be an observable output. (cucumber.io; claim `cucumber-observable-outcome`)
  - from: In a table-driven test each table entry is a complete test case with inputs and expected results. (go.dev; claim `go-table-entry-complete`)
  - from: Beck's Deterministic property: if nothing changes, a test's result should not change. (testdesiderata.com; claim `beck-deterministic`)
- **must-make-vectors-readable** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Declarative specifications read better as living documentation. (cucumber.io; claim `cucumber-declarative-living-doc`)
  - from: A well-formed table-driven test makes it immediately obvious which case failed and why. (go.dev; claim `go-table-obvious-failure`)
  - from: Apple advises naming each test method so it is clear what it tests, to help identify failing tests. (Apple Developer Documentation; claim `xctest-name-identifies-failure`)
- **remaining-desiderata-apply-to-generated-code** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A declarative specification keeps its intent when the implementation changes, so structure-insensitivity applies to the specification itself. (cucumber.io; claim `cucumber-intent-survives-implementation`)
  - from: Gherkin recommends 3 to 5 steps per example so it keeps its expressive power, a writability property of the specification itself. (cucumber.io; claim `cucumber-3-5-steps`)

## Leave out

none

## Slots

- **should-be-fast** (slot `test-speed-budget`): declare `test-speed-budget` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Beck's Fast property: tests should run quickly; it fixes no figure. (testdesiderata.com; claim `beck-fast`)
  - from: A slower test suite is run less often and gives less benefit. (O'Reilly Media / abseil.io; claim `google-slow-suite-less-run`)
  - from: FIRST's Fast: tests so fast that running them needs no thought; it fixes no figure. (Agile in a Flash; claim `first-fast`)
  - from: Microsoft's .NET guidance says unit tests should take little time to run, and names milliseconds. (Microsoft Learn; claim `dotnet-fast-milliseconds`)
  - from: Bazel sizes tests and gives each size a default timeout (small 60 s, medium 300 s, large 900 s), far from a millisecond budget. (Bazel; claim `bazel-large-timeout`)
  - from: Google sizes tests by how they run, not by a time figure: small tests must run in a single process. (O'Reilly Media / abseil.io; claim `google-small-tests-single-process`)
  - the old value, which returns as the team's setting: "Tests SHOULD be **Fast** — milliseconds per unit test, seconds per integration test."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
