---
id: e5af9ba5-f484-40c3-9738-470090f5241c
title: "Properties of Good Tests"
type: guideline
version: 1.1.0
status: accepted
language: en
created: 2026-03-27
modified: 2026-11-19
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Beck's twelve test properties as SHOULDs weighed by a test's purpose, the runner checks that probe them, and the properties a test vector shares."
platforms: []
tags:
  - properties-of-good-tests
  - testing
  - test-design
  - test-vectors
  - determinism
depends-on: []
related:
  - 05d00147-5c49-42d8-bdbd-cf8fd7dc2379
  - 7df29f51-703a-4fc8-992d-64591ffd9e61
  - 59ffd7c7-2bdc-4f7b-b6f3-07d1f24599a3
  - eb82d5d7-4f42-4417-8104-a14f6a27899f
  - a8f9c003-e970-4f28-bb7d-30a23b891b3f
  - db58f79d-1040-4bb2-a862-93ebd390ee12
references:
  - https://testdesiderata.com/
  - https://newsletter.kentbeck.com/p/desirable-unit-tests
  - https://abseil.io/resources/swe-book/html/ch11.html
  - https://abseil.io/resources/swe-book/html/ch12.html
  - https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices
  - http://agileinaflash.blogspot.com/2009/02/first.html
  - https://martinfowler.com/articles/nonDeterminism.html
  - https://martinfowler.com/articles/mocksArentStubs.html
  - https://techleadjournal.dev/episodes/58/
  - https://docs.junit.org/6.0.3/writing-tests/test-execution-order.html
  - https://docs.pytest.org/en/stable/explanation/flaky.html
  - https://docs.pytest.org/en/stable/how-to/parametrize.html
  - https://github.com/pytest-dev/pytest-randomly
  - https://developer.apple.com/tutorials/data/documentation/testing/parallelization.json
  - https://developer.apple.com/tutorials/data/documentation/testing/migratingfromxctest.json
  - https://developer.apple.com/tutorials/data/documentation/xcode/running-tests-and-interpreting-results.json
  - https://developer.apple.com/tutorials/data/documentation/xctest/defining-test-cases-and-test-methods.json
  - https://pkg.go.dev/cmd/go/internal/test
  - https://go.dev/wiki/TableDrivenTests
  - https://go.dev/wiki/CodeReviewComments
  - https://jestjs.io/docs/cli
  - https://vitest.dev/config/sequence
  - https://developer.android.com/training/testing/fundamentals/strategies
  - https://bazel.build/reference/test-encyclopedia
  - https://cucumber.io/docs/bdd/better-gherkin/
  - https://cucumber.io/docs/gherkin/reference/
  - https://pitest.org/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - writing-tests
  - code-review
---

# Properties of Good Tests

Good tests have the twelve properties of Kent Beck's Test Desiderata. Each property is a recommendation, not an absolute: a test is isolated, composable, deterministic, fast, writable, readable, behavioral, structure-insensitive, automated, specific, predictive and inspiring as far as its purpose allows, and where two properties conflict they are weighed by what the test is for. A build can probe order independence, subset runs and determinism with the test runner's shuffle, filter and repeat options. When writing test vectors in cookbook artifacts (ingredients and recipes), each test vector should exhibit the properties the test-vector rules below name, adapted from Kent Beck's Test Desiderata.

This guideline covers the properties that make an automated test good, how strongly each is recommended, how two conflicting properties are weighed, which properties a build can check with a test runner's own options, and which properties hold for a test vector, a specification of inputs and expected outcomes that a code generator turns into tests. Preventing flaky tests (waits, clocks, network and filesystem access) belongs to [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379); the shape of a unit test belongs to [adc.guideline.implementing.testing.unit-test-patterns](cookbook:7df29f51-703a-4fc8-992d-64591ffd9e61); the layout of test vectors belongs to [adc.guideline.cookbook.testing.test-vector-patterns](cookbook:59ffd7c7-2bdc-4f7b-b6f3-07d1f24599a3); the end-to-end forms of isolation and determinism belong to [adc.guideline.testing.quality-assurance.e2e-test-authoring](cookbook:eb82d5d7-4f42-4417-8104-a14f6a27899f); the mix of small and large tests belongs to [adc.guideline.planning.testing.test-pyramid](cookbook:a8f9c003-e970-4f28-bb7d-30a23b891b3f); and measuring a suite with seeded faults belongs to [adc.guideline.testing.mutation-testing](cookbook:db58f79d-1040-4bb2-a862-93ebd390ee12). Isolation and order independence are homed here. Following this guideline means keeping each SHOULD and SHOULD NOT rule below or stating why a test departs from it, using each MAY rule where it helps, and setting the value in `## Slots`.

## Rules

### Independence and repeatability

- **should-be-isolated**: A test SHOULD be isolated from every other test, sharing no mutable state with another test, such as a global variable, so that it passes or fails the same way whatever order the tests run in and whether it runs in its full suite, in a subset or on its own. (claims: beck-isolated-order-independent, first-no-order-dependency, junit-unit-tests-not-order-dependent, google-hermetic-order, fowler-keep-tests-isolated, beck-unit-tests-isolated-fixtures, beck-isolation-defines-unit-test, dotnet-isolated, swift-testing-parallel-default, swift-testing-shared-state-unreliable, pytest-flaky-not-isolated, pytest-xdist-ordering, fowler-isolation-cause-nondeterminism, first-same-in-suite-or-alone)
- **should-be-composable**: A suite SHOULD be **Composable**, testing the different dimensions of variability in the code under test separately and combining the results. (claim: beck-composable-definition)
- **should-be-deterministic**: Tests SHOULD be **Deterministic**: if nothing changes in a test or in the code under test, the test's result does not change, however many times it is run, with no intervention between runs. (claims: beck-deterministic, dotnet-repeatable, first-repeatable, google-speed-and-determinism, google-flakiness-erodes-value, fowler-nondeterministic-useless, bazel-hermetic-reproducible, beck-unit-tests-deterministic-inject-clock)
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
- **check-isolation-with-subset-runs**: A build MAY run a subset of the suite, with the runner's own filter such as `go test -run` or Jest's `--testNamePattern`, to find tests that pass or fail differently in a subset than in the full suite. (claims: go-run, jest-testnamepattern, first-same-in-suite-or-alone)
- **check-determinism-with-repeated-runs**: A build MAY run each test repeatedly, with the runner's own option such as `go test -count` or Xcode's repeated test runs, to find a test whose result changes between runs. (claims: xcode-run-repeatedly, go-count)

### Test vectors

- **should-isolate-test-vectors**: Each test vector SHOULD be a complete test case holding its own inputs and expected results, sharing no state with another vector and depending on no vector's order, so that it runs and is reported as its own test and its failure fails it alone. (claims: go-table-entry-complete, pytest-parametrize-sets, pytest-parametrize-one-pair-fails, beck-isolated-order-independent)
- **should-make-expected-results-deterministic**: Each test vector's expected result SHOULD be a single observable output that the vector's inputs produce on every run. (claims: cucumber-observable-outcome, go-table-entry-complete, beck-deterministic)
- **should-verify-behavior-not-internals**: **Behavioral** — test vectors SHOULD verify what the component does, not how it does it internally. (claims: cucumber-behaviour-not-implementation, cucumber-intent-survives-implementation, google-test-per-behavior)
- **should-target-one-behavior-per-vector**: **Specific** — each vector SHOULD target one behavior or edge case; a failure points to exactly one cause. (claims: cucumber-concrete-example, pytest-parametrize-one-pair-fails, go-table-obvious-failure)
- **should-make-vectors-readable**: Each test vector SHOULD state declaratively what it tests and its expected outcome, under a name that makes clear what it tests, so that it reads as living documentation and a failure shows at once which case failed and why. (claims: cucumber-declarative-living-doc, go-table-obvious-failure, xctest-name-identifies-failure)
- **should-make-vector-set-predictive**: **Predictive** — the set of test vectors SHOULD be sufficient to catch real bugs; if all vectors pass, the implementation is likely correct. (claims: beck-predictive, pitest-mutation-quality)
- **keep-vector-steps-few**: A test vector written as steps SHOULD hold 3 to 5 steps, so that it keeps its expressive power as a specification and as documentation. (claim: cucumber-3-5-steps)

## Slots

- `test-speed-budget`: the longest a single test of each size the team runs may take, which `should-be-fast` holds each test to; the team states it as a time per test for each size it names, such as milliseconds for a unit test, as Microsoft's .NET guidance puts it, up to a size's whole timeout, which Bazel sets by default at 60 seconds for a small test, 300 for a medium one and 900 for a large one.

## Keeping the properties

This section is informative: it shows one way to keep the rules, not a required method.

1. Isolation. Each unit test builds its own fixture from scratch rather than reading one another test left behind, and touches no global variable another test changes. A runner that runs tests in parallel by default, as Swift Testing does, makes shared state show up as unreliable outcomes.
2. Determinism. A clock and a random number generator are parameters of the code under test, which its unit tests set; the rules for doing so are [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379)'s `should-not-rely-on-system-clock` and `seed-random-values-reproducibly`. A test that fails only when run in parallel can point to a reliance on test order, and lack of isolation is a common cause of a result that varies.
3. Readability and specificity. A test's body holds all it needs to be understood, its name says what it tests, and its failure message says what was wrong, with what inputs, what was got and what was expected. One Act per test makes it plain which action failed.
4. Behaviour and structure. A test goes through the public API, so a change that breaks the test could also break a user, and a private method is tested through the public method that calls it. It checks the state the code leaves, not the calls the code made, and keeps mocks, strict mocks above all, to the boundaries where they are needed.
5. Predictiveness. A suite is gauged by how many seeded faults it kills, as mutation testing measures, rather than by its coverage figure, and predictiveness comes from the mix of small and large tests, not from each unit test.
6. Runner options. The checks a build can run use each runner's own options:

| Runner | Shuffle | Seed | Subset | Repeat |
|---|---|---|---|---|
| Go | `go test -shuffle` | none named | `go test -run` | `go test -count` |
| Jest | `--randomize` | a seed | `--testNamePattern` | none named |
| Vitest | `sequence.shuffle` | none named | none named | none named |
| JUnit | random method and class orderers | the orderer's configured seed | none named | none named |
| pytest | pytest-randomly and similar plugins | none named | none named | none named |
| Xcode | none named | none named | none named | repeated test runs |

## Examples

This section is informative; the vectors below are an illustration, not a required format.

A set of test vectors for a function that rounds a price to cents, each a complete case with its own inputs and expected result:

| Name | Input | Expected result |
|---|---|---|
| rounds-half-up-at-the-third-decimal | 2.345 | 2.35 |
| keeps-a-whole-amount-unchanged | 7 | 7.00 |
| rounds-a-negative-amount-toward-zero-at-half | -2.345 | -2.34 |

Each vector names the one behaviour it checks, states one observable output, shares nothing with the others and runs as its own test, so a failure of the third reports only that negative amounts round the wrong way.

## What a reviewer looks for

- `should-be-isolated`: shared mutable state between tests, or a test that relies on another having run first
- `should-be-composable`: a test that varies several dimensions of the code at once where testing each dimension separately and combining the results would do
- `should-be-deterministic`: a test whose result varies between runs
- `should-be-fast`: a test that takes longer than the team's `test-speed-budget` for its size
- `should-be-writable`: heavy setup ceremony that makes a test hard to author
- `should-be-readable`: a failure message that does not say what broke and why
- `should-be-specific`: a test whose failure could have several causes
- `keep-logic-out-of-tests`: a conditional, loop, switch or string concatenation in test code
- `should-be-behavioral`: assertions on how the code does its work rather than what it does
- `should-be-structure-insensitive`: tests coupled to internals, which break on a refactor that keeps behavior
- `should-be-automated`: a test needing a manual step or a human judgment
- `should-be-predictive`: passing tests that do not exercise what runs in production
- `should-be-inspiring`: a suite too weak or brittle to give confidence to refactor and ship
- `do-not-equate-coverage-with-predictiveness`: a coverage figure offered as proof that the tests catch faults, or tests that run code and assert nothing
- `weigh-conflicting-properties-by-test-purpose`: a test held to a property its purpose trades away, such as a large end-to-end test held to a unit test's speed
- `check-order-independence-with-shuffled-runs`: where the build shuffles, a test that fails only in some orders
- `reproduce-shuffled-runs-from-seed`: where the build shuffles, a failing shuffled run whose seed cannot be found
- `check-isolation-with-subset-runs`: where the build runs subsets, a test that passes in the full suite and fails in a subset, or the reverse
- `check-determinism-with-repeated-runs`: where the build repeats tests, a test that both passes and fails over the repeats
- `should-isolate-test-vectors`: a vector that relies on state left by another vector, or on running in a set order
- `should-make-expected-results-deterministic`: an expected result that admits more than one reading, or that could differ for the same input
- `should-verify-behavior-not-internals`: a vector whose expected result names internal mechanics rather than what the component does
- `should-target-one-behavior-per-vector`: a vector that exercises several behaviors or edge cases at once, so a failure has more than one cause
- `should-make-vectors-readable`: a vector whose purpose or expected outcome cannot be read from it
- `should-make-vector-set-predictive`: a real bug the set of vectors would let pass
- `keep-vector-steps-few`: a vector written as steps that runs past five steps

## A complete review must establish

- `should-be-isolated`: no test shares mutable state or depends on execution order. Where one does, the code says why.
- `should-be-composable`: the suite tests each dimension of variability separately and combines the results, or the code says why not
- `should-be-deterministic`: every test produces the same result every time. Where one does not, the code says why.
- `should-be-fast`: each test runs within the team's `test-speed-budget` for its size, or the code says why not
- `should-be-writable`: tests are easy to author with low ceremony, or the code says why not
- `should-be-readable`: a failing test tells you what broke and why, or the code says why not
- `should-be-specific`: each failure points to exactly one cause, or the code says why not
- `keep-logic-out-of-tests`: test code is straight-line code, or the code says why not
- `should-be-behavioral`: tests verify what the code does, not how, or the code says why not
- `should-be-structure-insensitive`: refactoring internals does not break the tests, or the code says why
- `should-be-automated`: tests need no manual step or human judgment, or the code says why
- `should-be-predictive`: passing tests mean the code works in production, or the code says why not
- `should-be-inspiring`: the suite gives confidence to refactor and ship, or the code says why not
- `do-not-equate-coverage-with-predictiveness`: no coverage figure stands as the measure of how well the tests detect faults, or the code says why
- `weigh-conflicting-properties-by-test-purpose`: each property a test gives up is one its purpose trades for another, or the code says why
- `check-order-independence-with-shuffled-runs`: where the build shuffles, the shuffled runs pass
- `reproduce-shuffled-runs-from-seed`: where the build sets a seed, each shuffled run's seed is recorded
- `check-isolation-with-subset-runs`: where the build runs subsets, each subset passes
- `check-determinism-with-repeated-runs`: where the build repeats tests, every repeat gives the same result
- `should-isolate-test-vectors`: no shared mutable state or ordering dependency exists between any two test vectors. Where one does, the artifact says why.
- `should-make-expected-results-deterministic`: every expected result is unambiguous and the same input always produces the same output. Where one is not, the artifact says why.
- `should-verify-behavior-not-internals`: whether the vectors verify what the component does, not how it does it internally
- `should-target-one-behavior-per-vector`: whether each vector targets one behavior or edge case
- `should-make-vectors-readable`: every vector clearly communicates what it tests and what the expected outcome is. Where one does not, the artifact says why.
- `should-make-vector-set-predictive`: whether the set of vectors is sufficient to catch real bugs
- `keep-vector-steps-few`: each vector written as steps holds 3 to 5 steps, or the artifact says why not

## A build must establish

- `should-be-isolated`: no test shares mutable state with another or relies on another having run first, or a note says why not
- `should-be-composable`: the tests vary each dimension of variability separately, or a note says why not
- `should-be-deterministic`: the code under test reads no clock, random number or outside state its tests do not control, or a note says why not
- `should-be-fast`: test timings show each test within the team's `test-speed-budget` for its size, or a note says why not
- `should-be-writable`: tests need little setup to author, or a note says why not
- `should-be-readable`: each failure output names what broke and why, or a note says why not
- `should-be-specific`: each test asserts a single cause of failure, or a note says why not
- `keep-logic-out-of-tests`: the test code holds no conditional, loop, switch or string concatenation, or a note says why not
- `should-be-behavioral`: tests assert outcomes, not implementation steps, or a note says why not
- `should-be-structure-insensitive`: tests pass unchanged after a behavior-preserving refactor, or a note says why
- `should-be-automated`: the suite runs from one command with no manual step, or a note says why
- `should-be-predictive`: tests exercise the code paths that run in production, or a note says why not
- `should-be-inspiring`: the suite is trusted as a gate for refactor and ship, or a note says why not
- `do-not-equate-coverage-with-predictiveness`: every test asserts on what it runs, and no coverage figure is reported as the suite's fault-detection measure, or a note says why
- `weigh-conflicting-properties-by-test-purpose`: each test that gives up a property states the purpose it gives it up for, or a note says why not
- `check-order-independence-with-shuffled-runs`: where used, the suite passes when run in a randomized order
- `reproduce-shuffled-runs-from-seed`: where used, each shuffled run's seed is in its log
- `check-isolation-with-subset-runs`: where used, a subset of the tests, run alone, passes
- `check-determinism-with-repeated-runs`: where used, repeated runs of the suite give the same result
- `should-isolate-test-vectors`: every test vector is independent: none shares mutable state with or depends on the order of another. Where one is not, a note says why.
- `should-make-expected-results-deterministic`: every expected result is unambiguous, with one output per input. Where one is not, a note says why.
- `should-verify-behavior-not-internals`: the vectors check observable behavior, or any vector on internals is explained
- `should-target-one-behavior-per-vector`: each vector targets one behavior or edge case, so a failure points to one cause
- `should-make-vectors-readable`: every vector states what it tests and its expected outcome. Where one does not, a note says why.
- `should-make-vector-set-predictive`: the set of vectors is sufficient that passing all of them makes the implementation likely correct
- `keep-vector-steps-few`: each vector written as steps holds 3 to 5 steps, or a note says why not

## Rationale

This section is informative.

- `should-be-isolated`, `should-be-composable`, `should-be-deterministic`, `should-be-fast`, `should-be-writable`, `should-be-readable`, `should-be-behavioral`, `should-be-structure-insensitive`, `should-be-automated`, `should-be-specific`, `should-be-predictive`, `should-be-inspiring`: These are the properties good tests should have, from Kent Beck's Test Desiderata.

The other lists of test properties agree with it in substance: Google's chapters on testing and unit testing, the FIRST acronym of Ottinger and Schuchert, Microsoft's characteristics of a good .NET unit test and Khorikov's four pillars of a good unit test. Every source presents the properties as desirable qualities, and Beck calls them sliders, more of one and sometimes less of another. Some properties interfere with each other, a more predictive test being slower; others only seem to, and composability can make tests both faster and more predictive. Passing unit tests on their own give little confidence that the whole system works, and Android's guidance has most apps hold many small, fast, reliable tests and a few large ones with more fidelity to production, so predictiveness comes from the mix of test sizes rather than from each unit test. That is why conflicting properties are weighed by a test's purpose.

Isolation, composability and determinism are recommended, not required. JUnit says true unit tests typically should not rely on the order they run in, Google that tests should strive to be hermetic and assume as little as possible about the order they run in, Fowler to keep tests isolated so that one does not affect another, and Microsoft defines an isolated unit test as one that can run on its own; only the FIRST post states order independence and repeatability with "must". Beck treats isolation as what makes a test a unit test while granting that tests which are not isolated can still be useful. Beck's Composable is not running tests in any subset or order: it is testing the dimensions of variability separately and combining the results. Passing or failing the same way in a suite or alone, which FIRST asks for, is part of isolation here. The e2e-test-authoring research found the same: its rules for isolation and determinism hold at SHOULD.

Determinism ranks with speed as the most important quality of a suite at Google. As flakiness nears one per cent, tests begin to lose their value; a team loses trust in a suite after only a few flakes; tests a team does not trust have no value; and once a team ignores a test's failures, the test is useless. Lack of isolation is a common cause of a result that varies, and Beck keeps unit tests deterministic by passing a clock and random numbers in.

The sources give different speed figures, or none, and agree on no one figure. FIRST calls a test of a half-second or a quarter-second painfully slow and one of a second or more impossibly slow; Microsoft names milliseconds for unit tests only; Bazel gives each test size a default timeout, 60 seconds for a small test, 300 for a medium one and 900 for a large one; and Beck and Google give no figure, Beck saying only that tests should run quickly and Google sizing tests by how they run, not by time. A slower suite is run less often and gives less benefit. So the budget is the team's to set, in `test-speed-budget`.

The eight other properties, writable, readable, behavioral, structure-insensitive, automated, specific, predictive and inspiring, are supported as they were written. A test's body holds what it needs to be understood and its failure message lets an engineer diagnose the problem; its name locates the failing scenario. One test per behaviour, through the public API, checking state rather than interactions, keeps a test unchanged until requirements change. Khorikov calls resilience to refactoring the most important factor separating good tests from bad; false alarms, mocks (strict mocks above all) and tests of private methods are what cost it.

Two rules are new, added from the research rather than kept from the properties. `keep-logic-out-of-tests` holds test code to straight-line code, because logic in tests raises the chance of bugs in them. `do-not-equate-coverage-with-predictiveness` rests on three findings: a high coverage figure does not imply quality, coverage shows which code ran and not whether the tests can detect faults in it, and tests written for coverage without assertions check nothing; the share of seeded faults a suite kills is the better gauge.

Every runner read offers shuffle, subset and repeat runs as options, none as a requirement, so the checks are MAY rules. JUnit's default order is deterministic but deliberately non-obvious, and it suggests random class order to find accidental dependencies; pytest says randomizing plugins can expose state problems; Vitest's shuffle can find a test that depends on an earlier one; JUnit's and Jest's shuffles take a seed, so a shuffled run can be reproduced.

No source speaks to test vectors in a cookbook artifact as such; the test-vector rules rest on the nearest established forms of the same thing, Go's table-driven tests, pytest's `parametrize` and Cucumber's scenarios, and are an inference by analogy. Each table entry is a complete case with its inputs and expected results, each parameter set runs and fails alone, and a well-formed table shows at once which case failed and why. Cucumber has a scenario describe behaviour, not implementation, keep its intent when the implementation changes, read as living documentation, illustrate one rule with one concrete example, put its outcome on an observable output and hold 3 to 5 steps. So structure-insensitivity and writability apply to the specification itself, not only to the generated test code: `should-verify-behavior-not-internals` carries the first and `keep-vector-steps-few` the second. The sources support the test-vector properties at SHOULD, never MUST.

## References

This section is informative; every reference below is informative, and none is normative.

- *Test Desiderata*: https://testdesiderata.com/
- Kent Beck, *Desirable Unit Tests* (Software Design: Tidy First?, 2022): https://newsletter.kentbeck.com/p/desirable-unit-tests
- Adam Bender, *Software Engineering at Google*, Chapter 11, *Testing Overview*: https://abseil.io/resources/swe-book/html/ch11.html
- Erik Kuefler, *Software Engineering at Google*, Chapter 12, *Unit Testing*: https://abseil.io/resources/swe-book/html/ch12.html
- Microsoft, *Best practices for writing unit tests* (.NET): https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices
- Tim Ottinger and Brett Schuchert, *F.I.R.S.T* (Agile in a Flash, 2009): http://agileinaflash.blogspot.com/2009/02/first.html
- Martin Fowler, *Eradicating Non-Determinism in Tests*: https://martinfowler.com/articles/nonDeterminism.html
- Martin Fowler, *Mocks Aren't Stubs*: https://martinfowler.com/articles/mocksArentStubs.html
- Vladimir Khorikov, *Principles for Writing Valuable Unit Tests* (Tech Lead Journal #58): https://techleadjournal.dev/episodes/58/
- JUnit, *Test Execution Order*: https://docs.junit.org/6.0.3/writing-tests/test-execution-order.html
- pytest, *Flaky tests*: https://docs.pytest.org/en/stable/explanation/flaky.html
- pytest, *How to parametrize fixtures and test functions*: https://docs.pytest.org/en/stable/how-to/parametrize.html
- pytest-randomly: https://github.com/pytest-dev/pytest-randomly
- Apple, *Running tests serially or in parallel*: https://developer.apple.com/tutorials/data/documentation/testing/parallelization.json
- Apple, *Migrating a test from XCTest*: https://developer.apple.com/tutorials/data/documentation/testing/migratingfromxctest.json
- Apple, *Running tests and interpreting results*: https://developer.apple.com/tutorials/data/documentation/xcode/running-tests-and-interpreting-results.json
- Apple, *Defining test cases and test methods*: https://developer.apple.com/tutorials/data/documentation/xctest/defining-test-cases-and-test-methods.json
- Go, *test command*: https://pkg.go.dev/cmd/go/internal/test
- Go Wiki, *TableDrivenTests*: https://go.dev/wiki/TableDrivenTests
- Go Wiki, *Go Code Review Comments*: https://go.dev/wiki/CodeReviewComments
- Jest, *CLI Options*: https://jestjs.io/docs/cli
- Vitest, *sequence*: https://vitest.dev/config/sequence
- Android Developers, *Testing strategies*: https://developer.android.com/training/testing/fundamentals/strategies
- Bazel, *Test encyclopedia*: https://bazel.build/reference/test-encyclopedia
- Cucumber, *Writing better Gherkin*: https://cucumber.io/docs/bdd/better-gherkin/
- Cucumber, *Gherkin Reference*: https://cucumber.io/docs/gherkin/reference/
- PIT, *PIT Mutation Testing*: https://pitest.org/

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.3 | 2026-10-04 | Mike Fullerton | Complete the summary, which was cut off |
| 1.0.2 | 2026-04-09 | Mike Fullerton | Add trigger tags |
| 1.0.1 | 2026-04-09 | Mike Fullerton | Reorganize into use-case directory |
| 1.0.0 | 2026-03-27 | Mike Fullerton | Initial creation |
