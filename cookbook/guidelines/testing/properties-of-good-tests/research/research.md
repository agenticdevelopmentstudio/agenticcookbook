# Research: properties-of-good-tests

Researched 2026-12-07. Every finding names the claim in `research.json` that holds its quote and source.

## Best practices

The common lists of test properties agree in substance. Beck's Test Desiderata lists Isolated (beck-isolated-order-independent), Composable (beck-composable-definition), Deterministic (beck-deterministic), Fast (beck-fast), Writable (beck-writable), Readable (beck-readable), Behavioral (beck-behavioral), Structure-insensitive (beck-structure-insensitive), Automated (beck-automated), Specific (beck-specific), Predictive (beck-predictive) and Inspiring (beck-inspiring). Beck's Composable is not "runnable in any subset and order". It means testing dimensions of variability separately and combining the results (beck-composable-definition).

- **Isolation.** Unit tests are isolated by building their own fixtures each time (beck-unit-tests-isolated-fixtures). Google says tests should strive to be hermetic and assume as little as possible about the environment, including run order (google-hermetic-order).
- **Speed and determinism.** Google names these as the most important qualities of a suite (google-speed-and-determinism). A slower suite is run less often and gives less benefit (google-slow-suite-less-run).
- **Structure-insensitivity and behaviour.** The ideal test is unchanging unless requirements change (google-unchanging-tests). Tests go through the public API so that a test break mirrors a user break (google-test-via-public-api). Write one test per behaviour, not one per method (google-test-per-behavior).
- **Readability.** A test body holds all it needs to be understood (google-test-body-complete), and its failure message lets an engineer diagnose the problem (google-clear-failure-messages).
- **No logic in tests.** Test code stays straight-line code (google-straight-line-tests).
- **Trade-offs.** The properties trade off: more predictive tests are slower (beck-properties-trade-off). A frequently run unit suite builds confidence that the work is progressing (beck-inspiring-unit-suite).

The survivor's rules restated verbatim for verification: must-be-isolated-prior, must-be-composable-prior, must-be-deterministic-prior, should-be-fast-prior, and the vector rules must-isolate-test-vectors-prior, must-make-expected-results-deterministic-prior, must-make-vectors-readable-prior, remaining-desiderata-apply-to-generated-code-prior. The sources state isolation, order independence and determinism as "should", as desired qualities, or as definitions. Only the FIRST post uses "must" (first-no-order-dependency, first-repeatable). So these rules hold at SHOULD.

## Known solutions

- **Beck's desiderata as sliders.** Beck frames them as sliders to be traded, not fixed requirements (beck-properties-as-sliders).
- **FIRST** (Ottinger and Schuchert):
  - Fast: tests so fast you need not consider them (first-fast).
  - No order-of-run dependency (first-no-order-dependency).
  - The same result in a suite or run alone (first-same-in-suite-or-alone).
  - Repeatable (first-repeatable).
  - Self-validating (first-self-validating).
  - Failures that need no reverse-engineering (first-isolate-failures).
- **Khorikov's four pillars.** Protection against regressions, resilience to refactoring, fast feedback and maintainability (khorikov-four-pillars).
- **Google's Beyoncé Rule.** Put a test on whatever you rely on (google-beyonce-rule). Google sizes tests by how they run, not by a time figure (google-small-tests-single-process).
- **Bazel.** Bazel assigns each test size a timeout, up to 900 seconds for a large test, so build tools fix no shared speed figure (bazel-large-timeout). Tests that are not hermetic are not reproducible (bazel-hermetic-reproducible).
- **Order shuffling.** pytest-randomly shuffles order to reduce surprising dependencies between tests (pytest-randomly-reduces-dependencies).
- **Mutation testing** (PIT). Coverage shows what code runs, not whether the tests detect faults in it (pitest-coverage-not-enough). The share of mutations killed gauges test quality (pitest-mutation-quality).
- **Test-vector analogues.** These are the established forms of "inputs and expected outcomes turned into tests":
  - Go table-driven tests: each entry is a complete case with inputs and expected results (go-table-entry-complete), and a failure shows at once which case failed and why (go-table-obvious-failure).
  - Cucumber/Gherkin: scenarios describe behaviour, not implementation (cucumber-behaviour-not-implementation), and keep their intent when the implementation changes (cucumber-intent-survives-implementation). They read as living documentation (cucumber-declarative-living-doc), and each is one concrete example of a rule (cucumber-concrete-example). Gherkin recommends 3 to 5 steps per example (cucumber-3-5-steps), with the outcome on an observable output (cucumber-observable-outcome).
  - The Cucumber findings show that structure-insensitivity and writability apply to the specification itself, not only to generated code.

## Platform guidelines

- **.NET (Microsoft Learn; Windows has no separate guidance).** A good unit test has these characteristics:
  - Fast, "Milliseconds" (dotnet-fast-milliseconds).
  - Isolated (dotnet-isolated).
  - Repeatable (dotnet-repeatable).
  - Self-checking (dotnet-self-checking).
  - Timely (dotnet-timely).

  The same page says:
  - Coverage is not quality (dotnet-coverage-not-quality).
  - Logic in tests breeds bugs (dotnet-no-logic-in-tests).
  - Untrusted tests have no value (dotnet-untrusted-tests-no-value).
  - A test's name locates the failing scenario (dotnet-test-name-locates-failure).
  - Use one Act per test (dotnet-single-act).
  - Test private methods through public ones (dotnet-test-public-method).
  - Readability is among the most important aspects (dotnet-readability-important).
- **JVM (JUnit 6).** True unit tests "typically should not" rely on order (junit-unit-tests-not-order-dependent). The default order is deterministic but deliberately non-obvious (junit-default-order-nonobvious). A random orderer takes a seed (junit-random-orderer-seed), and random class order is offered to find accidental dependencies (junit-random-class-order-for-dependencies).
- **Python (pytest).** Insufficient isolation causes flaky tests (pytest-flaky-not-isolated). A test that fails only in parallel runs can reveal a reliance on ordering (pytest-xdist-ordering). Randomizing plugins can expose state problems (pytest-randomize-plugins). `parametrize` gives sets of arguments per test (pytest-parametrize-sets), and one failing input/output pair fails alone (pytest-parametrize-one-pair-fails).
- **Apple (Swift Testing, XCTest, Xcode).** Tests run in parallel by default (swift-testing-parallel-default), and shared state such as globals gives unreliable outcomes in parallel runs (swift-testing-shared-state-unreliable). Xcode runs tests repeatedly to determine reliability (xcode-run-repeatedly). Each test method's name should make clear what it tests (xctest-name-identifies-failure).
- **Go.** `go test` offers `-shuffle` (go-shuffle), `-count` (go-count) and `-run` (go-run). Failure messages state what was wrong, the inputs, and what was got versus expected (go-useful-test-failures).
- **Web (Jest, Vitest).** Jest's `--randomize` shuffles with a seed (jest-randomize), and `--testNamePattern` runs a subset (jest-testnamepattern). Vitest's `sequence.shuffle` helps find tests that depend on an earlier one (vitest-shuffle-dependency).
- **Android.** Small tests are fast and reliable, big tests have more fidelity, and most apps should have many small tests and few big ones (android-small-fast-fidelity).
- **Optional checks.** Every runner offers shuffle, subset and repeat as options, none as a default requirement. Builds MAY turn them on.

## The expert's view

- **Weigh properties by purpose.** Some conflicts are only apparent, and composability can make tests both faster and more predictive (beck-composability-resolves-conflict). Unit tests give little confidence about the whole system (beck-unit-tests-low-predictive), so predictiveness comes from the mix of test sizes, not from each unit test.
- **Isolation.** Beck treats it as what makes a test a unit test, not a mandate on every test (beck-isolation-defines-unit-test). Fowler: keep tests isolated so that one does not affect another (fowler-keep-tests-isolated). Lack of isolation is a common cause of non-determinism (fowler-isolation-cause-nondeterminism).
- **Determinism.** Inject the clock and random numbers (beck-unit-tests-deterministic-inject-clock). An ignored failure makes a test useless (fowler-nondeterministic-useless). Near 1% flakiness, tests lose value (google-flakiness-erodes-value), and a team soon loses trust after only a few flakes (google-flakes-lose-trust).
- **What people get wrong.**
  - Over-mocking couples tests to structure (beck-mocking-structure-sensitive, fowler-mockist-coupling, khorikov-mocks-brittle).
  - Tests check interactions rather than state (google-test-state-not-interactions).
  - Tests target private methods and state (khorikov-private-methods-antipattern).
  - Teams accept false alarms, which are failures while the code works (khorikov-false-alarm). Khorikov calls resilience to refactoring the most important factor separating good tests from bad (khorikov-refactoring-resilience-key).
  - Teams chase coverage with assertion-free tests that check nothing (khorikov-assertion-free).
