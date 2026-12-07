
### Independence and repeatability

- **should-be-isolated**: A test SHOULD be isolated from every other test, sharing no mutable state with another test, such as a global variable, so that it passes or fails the same way whatever order the tests run in and whether it runs in its full suite, in a subset or on its own. (claims: beck-isolated-order-independent, first-no-order-dependency, junit-unit-tests-not-order-dependent, google-hermetic-order, fowler-keep-tests-isolated, beck-unit-tests-isolated-fixtures, beck-isolation-defines-unit-test, dotnet-isolated, swift-testing-parallel-default, swift-testing-shared-state-unreliable, pytest-flaky-not-isolated, pytest-xdist-ordering, fowler-isolation-cause-nondeterminism, first-same-in-suite-or-alone)
- **should-be-composable**: A suite SHOULD be **Composable**, testing the different dimensions of variability in the code under test separately and combining the results. (claim: beck-composable-definition)
- **should-be-deterministic**: Tests SHOULD be **Deterministic**: if nothing changes in a test or in the code under test, the test's result does not change, however many times it is run, with no intervention between runs. (claims: beck-deterministic, dotnet-repeatable, first-repeatable, google-speed-and-determinism, google-flakiness-erodes-value, fowler-nondeterministic-useless, bazel-hermetic-reproducible)
- **pass-clock-and-random-values-in**: Code under test that uses a clock or random numbers SHOULD be passed those values by its unit tests. (claim: beck-unit-tests-deterministic-inject-clock)
- **should-be-fast**: Tests SHOULD be **Fast**, each test running within the `test-speed-budget` the team sets for its size. (claims: beck-fast, first-fast, google-slow-suite-less-run, dotnet-fast-milliseconds, bazel-large-timeout, google-small-tests-single-process)

### Writing and reading

- **should-be-writable**: Tests SHOULD be **Writable** — easy to author, low ceremony. (claims: beck-writable, dotnet-timely)
- **should-be-readable**: Tests SHOULD be **Readable** — a failing test tells you what broke and why. (claims: beck-readable, dotnet-readability-important, google-test-body-complete, google-clear-failure-messages, go-useful-test-failures, dotnet-test-name-locates-failure, xctest-name-identifies-failure)
- **should-be-specific**: Tests SHOULD be **Specific** — a failure points to exactly one cause. (claims: beck-specific, first-isolate-failures, dotnet-single-act)
- **keep-logic-out-of-tests**: Test code SHOULD be straight-line code, holding no logic such as conditionals, loops, switches or string concatenation. (claims: google-straight-line-tests, dotnet-no-logic-in-tests)

### Behaviour and confidence

- **should-be-behavioral**: Tests are **Behavioral** — tests SHOULD verify what the code does, not how it does it. (claims: beck-behavioral, google-test-per-behavior, google-test-state-not-interactions)
- **should-be-structure-insensitive**: Tests are **Structure-insensitive** — refactoring internals SHOULD NOT break tests. (claims: beck-structure-insensitive, google-unchanging-tests, google-test-via-public-api, dotnet-test-public-method, khorikov-refactoring-resilience-key, khorikov-false-alarm, khorikov-mocks-brittle, khorikov-private-methods-antipattern, fowler-mockist-coupling, beck-mocking-structure-sensitive)
- **should-be-automated**: Tests SHOULD be **Automated** — no manual steps, no human judgment needed. (claims: beck-automated, dotnet-self-checking, first-self-validating, google-beyonce-rule)
- **should-be-predictive**: Tests SHOULD be **Predictive** — passing tests mean the code works in production. (claims: beck-predictive, khorikov-four-pillars)
- **should-be-inspiring**: Tests SHOULD be **Inspiring** — confidence to refactor and ship. (claims: beck-inspiring, beck-inspiring-unit-suite, google-flakes-lose-trust, dotnet-untrusted-tests-no-value)
- **do-not-equate-coverage-with-predictiveness**: A team SHOULD NOT treat a high code coverage figure as showing that its tests would detect faults in the code they execute, since tests can run code without asserting anything about it. (claims: dotnet-coverage-not-quality, pitest-coverage-not-enough, khorikov-assertion-free)
- **weigh-conflicting-properties-by-test-purpose**: Where two properties of a test conflict, such as predictiveness and speed, the test's author SHOULD weigh them by what the test is for, taking speed and reliability from many small tests and fidelity to production from a few large ones, rather than require every test to hold every property in full. (claims: beck-properties-trade-off, beck-properties-as-sliders, beck-composability-resolves-conflict, beck-unit-tests-low-predictive, android-small-fast-fidelity)

### Checks a build can run

- **check-order-independence-with-shuffled-runs**: A build MAY run the suite in a shuffled order, with the runner's own option such as `go test -shuffle`, Jest's `--randomize`, Vitest's `sequence.shuffle`, JUnit's random orderers or a pytest plugin that randomizes order, to find tests that depend on the order they run in. (claims: go-shuffle, jest-randomize, vitest-shuffle-dependency, junit-random-class-order-for-dependencies, junit-default-order-nonobvious, pytest-randomize-plugins, pytest-randomly-reduces-dependencies)
- **reproduce-shuffled-runs-from-seed**: A build that shuffles test order MAY set the shuffle's seed, as JUnit's random orderer and Jest's `--randomize` allow, so that a shuffled run can be reproduced. (claims: junit-random-orderer-seed, jest-randomize)
- **check-composability-with-subset-runs**: A build MAY run a subset of the suite, with the runner's own filter such as `go test -run` or Jest's `--testNamePattern`, to find tests that pass or fail differently in a subset than in the full suite. (claims: go-run, jest-testnamepattern, first-same-in-suite-or-alone)
- **check-determinism-with-repeated-runs**: A build MAY run each test repeatedly, with the runner's own option such as `go test -count` or Xcode's repeated test runs, to find a test whose result changes between runs. (claims: xcode-run-repeatedly, go-count)

### Test vectors

- **should-isolate-test-vectors**: Each test vector SHOULD be a complete test case holding its own inputs and expected results, sharing no state with another vector and depending on no vector's order, so that it runs and is reported as its own test and its failure fails it alone. (claims: go-table-entry-complete, pytest-parametrize-sets, pytest-parametrize-one-pair-fails, beck-isolated-order-independent)
- **should-make-expected-results-deterministic**: Each test vector's expected result SHOULD be a single observable output that the vector's inputs produce on every run. (claims: cucumber-observable-outcome, go-table-entry-complete, beck-deterministic)
- **should-verify-behavior-not-internals**: **Behavioral** — test vectors SHOULD verify what the component does, not how it does it internally. (claims: cucumber-behaviour-not-implementation, cucumber-intent-survives-implementation, google-test-per-behavior)
- **should-target-one-behavior-per-vector**: **Specific** — each vector SHOULD target one behavior or edge case; a failure points to exactly one cause. (claims: cucumber-concrete-example, pytest-parametrize-one-pair-fails, go-table-obvious-failure)
- **should-make-vectors-readable**: Each test vector SHOULD state declaratively what it tests and its expected outcome, under a name that makes clear what it tests, so that it reads as living documentation and a failure shows at once which case failed and why. (claims: cucumber-declarative-living-doc, go-table-obvious-failure, xctest-name-identifies-failure)
- **should-make-vector-set-predictive**: **Predictive** — the set of test vectors SHOULD be sufficient to catch real bugs; if all vectors pass, the implementation is likely correct. (claims: beck-predictive, pitest-mutation-quality)
- **keep-vector-steps-few**: A test vector written as steps SHOULD hold 3 to 5 steps, so that it keeps its expressive power as a specification and as documentation. (claim: cucumber-3-5-steps)

