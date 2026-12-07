--- draft-1.md
+++ draft.md
@@ -73,8 +73,7 @@
 
 - **should-be-isolated**: A test SHOULD be isolated from every other test, sharing no mutable state with another test, such as a global variable, so that it passes or fails the same way whatever order the tests run in and whether it runs in its full suite, in a subset or on its own. (claims: beck-isolated-order-independent, first-no-order-dependency, junit-unit-tests-not-order-dependent, google-hermetic-order, fowler-keep-tests-isolated, beck-unit-tests-isolated-fixtures, beck-isolation-defines-unit-test, dotnet-isolated, swift-testing-parallel-default, swift-testing-shared-state-unreliable, pytest-flaky-not-isolated, pytest-xdist-ordering, fowler-isolation-cause-nondeterminism, first-same-in-suite-or-alone)
 - **should-be-composable**: A suite SHOULD be **Composable**, testing the different dimensions of variability in the code under test separately and combining the results. (claim: beck-composable-definition)
-- **should-be-deterministic**: Tests SHOULD be **Deterministic**: if nothing changes in a test or in the code under test, the test's result does not change, however many times it is run, with no intervention between runs. (claims: beck-deterministic, dotnet-repeatable, first-repeatable, google-speed-and-determinism, google-flakiness-erodes-value, fowler-nondeterministic-useless, bazel-hermetic-reproducible)
-- **pass-clock-and-random-values-in**: Code under test that uses a clock or random numbers SHOULD be passed those values by its unit tests. (claim: beck-unit-tests-deterministic-inject-clock)
+- **should-be-deterministic**: Tests SHOULD be **Deterministic**: if nothing changes in a test or in the code under test, the test's result does not change, however many times it is run, with no intervention between runs. (claims: beck-deterministic, dotnet-repeatable, first-repeatable, google-speed-and-determinism, google-flakiness-erodes-value, fowler-nondeterministic-useless, bazel-hermetic-reproducible, beck-unit-tests-deterministic-inject-clock)
 - **should-be-fast**: Tests SHOULD be **Fast**, each test running within the `test-speed-budget` the team sets for its size. (claims: beck-fast, first-fast, google-slow-suite-less-run, dotnet-fast-milliseconds, bazel-large-timeout, google-small-tests-single-process)
 
 ### Writing and reading
@@ -98,7 +97,7 @@
 
 - **check-order-independence-with-shuffled-runs**: A build MAY run the suite in a shuffled order, with the runner's own option such as `go test -shuffle`, Jest's `--randomize`, Vitest's `sequence.shuffle`, JUnit's random orderers or a pytest plugin that randomizes order, to find tests that depend on the order they run in. (claims: go-shuffle, jest-randomize, vitest-shuffle-dependency, junit-random-class-order-for-dependencies, junit-default-order-nonobvious, pytest-randomize-plugins, pytest-randomly-reduces-dependencies)
 - **reproduce-shuffled-runs-from-seed**: A build that shuffles test order MAY set the shuffle's seed, as JUnit's random orderer and Jest's `--randomize` allow, so that a shuffled run can be reproduced. (claims: junit-random-orderer-seed, jest-randomize)
-- **check-composability-with-subset-runs**: A build MAY run a subset of the suite, with the runner's own filter such as `go test -run` or Jest's `--testNamePattern`, to find tests that pass or fail differently in a subset than in the full suite. (claims: go-run, jest-testnamepattern, first-same-in-suite-or-alone)
+- **check-isolation-with-subset-runs**: A build MAY run a subset of the suite, with the runner's own filter such as `go test -run` or Jest's `--testNamePattern`, to find tests that pass or fail differently in a subset than in the full suite. (claims: go-run, jest-testnamepattern, first-same-in-suite-or-alone)
 - **check-determinism-with-repeated-runs**: A build MAY run each test repeatedly, with the runner's own option such as `go test -count` or Xcode's repeated test runs, to find a test whose result changes between runs. (claims: xcode-run-repeatedly, go-count)
 
 ### Test vectors
@@ -120,7 +119,7 @@
 This section is informative: it shows one way to keep the rules, not a required method.
 
 1. Isolation. Each unit test builds its own fixture from scratch rather than reading one another test left behind, and touches no global variable another test changes. A runner that runs tests in parallel by default, as Swift Testing does, makes shared state show up as unreliable outcomes.
-2. Determinism. A clock and a random number generator are parameters of the code under test, which its unit tests set. A test that fails only when run in parallel can point to a reliance on test order, and lack of isolation is a common cause of a result that varies.
+2. Determinism. A clock and a random number generator are parameters of the code under test, which its unit tests set; the rules for doing so are [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379)'s `should-not-rely-on-system-clock` and `seed-random-values-reproducibly`. A test that fails only when run in parallel can point to a reliance on test order, and lack of isolation is a common cause of a result that varies.
 3. Readability and specificity. A test's body holds all it needs to be understood, its name says what it tests, and its failure message says what was wrong, with what inputs, what was got and what was expected. One Act per test makes it plain which action failed.
 4. Behaviour and structure. A test goes through the public API, so a change that breaks the test could also break a user, and a private method is tested through the public method that calls it. It checks the state the code leaves, not the calls the code made, and keeps mocks, strict mocks above all, to the boundaries where they are needed.
 5. Predictiveness. A suite is gauged by how many seeded faults it kills, as mutation testing measures, rather than by its coverage figure, and predictiveness comes from the mix of small and large tests, not from each unit test.
@@ -128,11 +127,11 @@
 
 | Runner | Shuffle | Seed | Subset | Repeat |
 |---|---|---|---|---|
-| Go | `go test -shuffle` | the value passed to `-shuffle` | `go test -run` | `go test -count` |
-| Jest | `--randomize` | `--seed` | `--testNamePattern` | none named |
-| Vitest | `sequence.shuffle` | `sequence.seed` | none named | none named |
+| Go | `go test -shuffle` | none named | `go test -run` | `go test -count` |
+| Jest | `--randomize` | a seed | `--testNamePattern` | none named |
+| Vitest | `sequence.shuffle` | none named | none named | none named |
 | JUnit | random method and class orderers | the orderer's configured seed | none named | none named |
-| pytest | pytest-randomly and similar plugins | the plugin's seed | none named | none named |
+| pytest | pytest-randomly and similar plugins | none named | none named | none named |
 | Xcode | none named | none named | none named | repeated test runs |
 
 ## Examples
@@ -154,7 +153,6 @@
 - `should-be-isolated`: shared mutable state between tests, or a test that relies on another having run first
 - `should-be-composable`: a test that varies several dimensions of the code at once where testing each dimension separately and combining the results would do
 - `should-be-deterministic`: a test whose result varies between runs
-- `pass-clock-and-random-values-in`: code under test that reads the system clock or a random number generator its unit tests cannot set
 - `should-be-fast`: a test that takes longer than the team's `test-speed-budget` for its size
 - `should-be-writable`: heavy setup ceremony that makes a test hard to author
 - `should-be-readable`: a failure message that does not say what broke and why
@@ -169,7 +167,7 @@
 - `weigh-conflicting-properties-by-test-purpose`: a test held to a property its purpose trades away, such as a large end-to-end test held to a unit test's speed
 - `check-order-independence-with-shuffled-runs`: where the build shuffles, a test that fails only in some orders
 - `reproduce-shuffled-runs-from-seed`: where the build shuffles, a failing shuffled run whose seed cannot be found
-- `check-composability-with-subset-runs`: where the build runs subsets, a test that passes in the full suite and fails in a subset, or the reverse
+- `check-isolation-with-subset-runs`: where the build runs subsets, a test that passes in the full suite and fails in a subset, or the reverse
 - `check-determinism-with-repeated-runs`: where the build repeats tests, a test that both passes and fails over the repeats
 - `should-isolate-test-vectors`: a vector that relies on state left by another vector, or on running in a set order
 - `should-make-expected-results-deterministic`: an expected result that admits more than one reading, or that could differ for the same input
@@ -184,7 +182,6 @@
 - `should-be-isolated`: no test shares mutable state or depends on execution order. Where one does, the code says why.
 - `should-be-composable`: the suite tests each dimension of variability separately and combines the results, or the code says why not
 - `should-be-deterministic`: every test produces the same result every time. Where one does not, the code says why.
-- `pass-clock-and-random-values-in`: code under test that uses a clock or random numbers is passed those values by its unit tests, or the code says why not
 - `should-be-fast`: each test runs within the team's `test-speed-budget` for its size, or the code says why not
 - `should-be-writable`: tests are easy to author with low ceremony, or the code says why not
 - `should-be-readable`: a failing test tells you what broke and why, or the code says why not
@@ -199,7 +196,7 @@
 - `weigh-conflicting-properties-by-test-purpose`: each property a test gives up is one its purpose trades for another, or the code says why
 - `check-order-independence-with-shuffled-runs`: where the build shuffles, the shuffled runs pass
 - `reproduce-shuffled-runs-from-seed`: where the build sets a seed, each shuffled run's seed is recorded
-- `check-composability-with-subset-runs`: where the build runs subsets, each subset passes
+- `check-isolation-with-subset-runs`: where the build runs subsets, each subset passes
 - `check-determinism-with-repeated-runs`: where the build repeats tests, every repeat gives the same result
 - `should-isolate-test-vectors`: no shared mutable state or ordering dependency exists between any two test vectors. Where one does, the artifact says why.
 - `should-make-expected-results-deterministic`: every expected result is unambiguous and the same input always produces the same output. Where one is not, the artifact says why.
@@ -214,7 +211,6 @@
 - `should-be-isolated`: no test shares mutable state with another or relies on another having run first, or a note says why not
 - `should-be-composable`: the tests vary each dimension of variability separately, or a note says why not
 - `should-be-deterministic`: the code under test reads no clock, random number or outside state its tests do not control, or a note says why not
-- `pass-clock-and-random-values-in`: each clock and random value the code under test uses is passed in by its unit tests, or a note says why not
 - `should-be-fast`: test timings show each test within the team's `test-speed-budget` for its size, or a note says why not
 - `should-be-writable`: tests need little setup to author, or a note says why not
 - `should-be-readable`: each failure output names what broke and why, or a note says why not
@@ -229,7 +225,7 @@
 - `weigh-conflicting-properties-by-test-purpose`: each test that gives up a property states the purpose it gives it up for, or a note says why not
 - `check-order-independence-with-shuffled-runs`: where used, the suite passes when run in a randomized order
 - `reproduce-shuffled-runs-from-seed`: where used, each shuffled run's seed is in its log
-- `check-composability-with-subset-runs`: where used, a subset of the tests, run alone, passes
+- `check-isolation-with-subset-runs`: where used, a subset of the tests, run alone, passes
 - `check-determinism-with-repeated-runs`: where used, repeated runs of the suite give the same result
 - `should-isolate-test-vectors`: every test vector is independent: none shares mutable state with or depends on the order of another. Where one is not, a note says why.
 - `should-make-expected-results-deterministic`: every expected result is unambiguous, with one output per input. Where one is not, a note says why.
@@ -251,9 +247,11 @@
 
 Determinism ranks with speed as the most important quality of a suite at Google. As flakiness nears one per cent, tests begin to lose their value; a team loses trust in a suite after only a few flakes; tests a team does not trust have no value; and once a team ignores a test's failures, the test is useless. Lack of isolation is a common cause of a result that varies, and Beck keeps unit tests deterministic by passing a clock and random numbers in.
 
-No source fixes a speed figure. Beck says tests should run quickly and FIRST that they should be fast enough not to think about, neither with a figure; Microsoft names milliseconds for unit tests only; Bazel gives a large test a 900-second default timeout; and Google sizes tests by how they run, not by time. A slower suite is run less often and gives less benefit. So the budget is the team's to set, in `test-speed-budget`.
-
-The nine other properties are supported as they were written. A test's body holds what it needs to be understood and its failure message lets an engineer diagnose the problem; its name locates the failing scenario. One test per behaviour, through the public API, checking state rather than interactions, keeps a test unchanged until requirements change. Khorikov calls resilience to refactoring the most important factor separating good tests from bad; false alarms, mocks (strict mocks above all) and tests of private methods are what cost it. Test code stays straight-line, because logic in tests raises the chance of bugs in them. A high coverage figure does not imply quality: coverage shows which code ran, not whether the tests can detect faults in it, and tests written for coverage without assertions check nothing; the share of seeded faults a suite kills is the better gauge.
+The sources give different speed figures, or none, and agree on no one figure. FIRST calls a test of a half-second or a quarter-second painfully slow and one of a second or more impossibly slow; Microsoft names milliseconds for unit tests only; Bazel gives each test size a default timeout, 60 seconds for a small test, 300 for a medium one and 900 for a large one; and Beck and Google give no figure, Beck saying only that tests should run quickly and Google sizing tests by how they run, not by time. A slower suite is run less often and gives less benefit. So the budget is the team's to set, in `test-speed-budget`.
+
+The eight other properties, writable, readable, behavioral, structure-insensitive, automated, specific, predictive and inspiring, are supported as they were written. A test's body holds what it needs to be understood and its failure message lets an engineer diagnose the problem; its name locates the failing scenario. One test per behaviour, through the public API, checking state rather than interactions, keeps a test unchanged until requirements change. Khorikov calls resilience to refactoring the most important factor separating good tests from bad; false alarms, mocks (strict mocks above all) and tests of private methods are what cost it.
+
+Two rules are new, added from the research rather than kept from the properties. `keep-logic-out-of-tests` holds test code to straight-line code, because logic in tests raises the chance of bugs in them. `do-not-equate-coverage-with-predictiveness` rests on three findings: a high coverage figure does not imply quality, coverage shows which code ran and not whether the tests can detect faults in it, and tests written for coverage without assertions check nothing; the share of seeded faults a suite kills is the better gauge.
 
 Every runner read offers shuffle, subset and repeat runs as options, none as a requirement, so the checks are MAY rules. JUnit's default order is deterministic but deliberately non-obvious, and it suggests random class order to find accidental dependencies; pytest says randomizing plugins can expose state problems; Vitest's shuffle can find a test that depends on an earlier one; JUnit's and Jest's shuffles take a seed, so a shuffled run can be reproduced.
 
