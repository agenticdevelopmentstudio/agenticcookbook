## first-no-order-dependency
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The F.I.R.S.T post's Isolated section reads "Tests must not have any order-of-run dependency." word for word, so the MUST strength is accurate.

## junit-unit-tests-not-order-dependent
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The JUnit 6.0.3 page says "Although true unit tests typically should not rely on the order in which they are executed, ..." and goes on to allow enforced order for some tests. This is a hedged SHOULD, as the claim says.

## google-hermetic-order
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Chapter 11 says "All tests should strive to be hermetic", and the next sentence is "Tests should assume as little as possible about the outside environment, such as the order in which the tests are run."

## fowler-keep-tests-isolated
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in Fowler's "Eradicating Non-Determinism in Tests".

## beck-isolated-order-independent
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: testdesiderata.com defines Isolated as "tests should return the same results regardless of the order in which they are run."

## beck-unit-tests-isolated-fixtures
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim: "Unit tests are completely isolated from each other, creating their own test fixtures from scratch each time."

## beck-isolation-defines-unit-test
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim inside Beck's parenthetical "(Note that I'm not saying these are the only useful tests, just that ...)". That parenthetical also supports the claim's second half, that non-isolated tests can still be useful.

## dotnet-isolated
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim under the "Isolated" bullet of the page's "Characteristics of good unit tests" list.

## swift-testing-parallel-default
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The page says only "By default, tests run in parallel with respect to each other.", then explains task groups and the .serialized trait. It does not say that parallel running exposes tests that share state, which is the claim's "so ..." clause. That point appears only on the separate migratingfromxctest page (swift-testing-shared-state-unreliable).
- correction: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

## swift-testing-shared-state-unreliable
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in Apple's "Migrating a test from XCTest" article.

## pytest-flaky-not-isolated
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote sits under "Potential root causes" > "System state": "Broadly speaking, a flaky test indicates that the test relies on some system state that is not being appropriately controlled - the test environment is not sufficiently isolated." The same heading also lists "Overly strict assertion" and "Thread safety", so pytest names isolation as one potential root cause, not the root cause.
- correction: refuted (quote-found yes, supports-claim partly); trust 82 -> 62; a rule citing it cannot carry MUST

## pytest-xdist-ordering
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says "Flaky tests sometimes appear when a test suite is run in parallel (such as use of pytest-xdist). This can indicate a test is reliant on test ordering."

## fowler-isolation-cause-nondeterminism
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence reads "When you are tracking down a non-determinism, lack of isolation is a common and frustrating cause."

## first-same-in-suite-or-alone
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in the Isolated section of the F.I.R.S.T post. It is a SHOULD, as the claim says.

## beck-composable-definition
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Composable is defined as "I should be able to test different dimensions of variability separately and combine the results." Nothing on the page defines it in terms of running subsets or orders, so the claim's negative half also holds.

## go-run
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The -run flag reads "Run only those tests, examples, and fuzz tests matching the regular expression."

## jest-testnamepattern
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: --testNamePattern (alias -t): "Run only tests with a name that matches the regex."

## beck-deterministic
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Deterministic is defined as "if nothing changes, the test result shouldn't change." Only the letter case differs.

## dotnet-repeatable
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim under the "Repeatable" bullet.

## google-speed-and-determinism
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Chapter 11 contains "the most important qualities we want from our test suite are speed and determinism".

## google-flakiness-erodes-value
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Our experience suggests that as you approach 1% flakiness, the tests begin to lose value."

## fowler-nondeterministic-useless
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in Fowler's article.

## first-repeatable
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Repeatable section opens with "Tests must be able to be run repeatedly without intervention."

## beck-unit-tests-deterministic-inject-clock
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Deterministic — Should be." the newsletter says "Code that uses a clock or random numbers should be passed those values by their unit tests."

## bazel-hermetic-reproducible
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in the Bazel Test Encyclopedia.

## beck-fast
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Fast is defined as "tests should run quickly." testdesiderata.com gives no time figure.

## google-slow-suite-less-run
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "The slower a test suite, the less frequently it will be run, and the less benefit it provides."

## first-fast
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is verbatim, but the post does give figures. It says "A test that takes a second or more is not a fast test, but an impossibly slow test. A test that takes a half-second or quarter-second is not a fast test. It is a painfully slow test." It calls setup and teardown of an eighth of a second "ludicrously slow". The "fixes no figure" half of the claim is false.
- correction: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST

## dotnet-fast-milliseconds
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under the "Fast" bullet: "Unit tests should take little time to run. Milliseconds."

## bazel-large-timeout
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is verbatim. The Encyclopedia's tables map small to short (60 s), medium to moderate (300 s) and large to long (900 s), with enormous at 3600 s, which matches the claim.

## google-small-tests-single-process
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "The primary constraint is that small tests must run in a single process." Chapter 11 defines sizes by resource constraints, which supports "not by a time figure".

## go-table-entry-complete
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence reads "Each table entry is a complete test case with inputs and expected results, and sometimes with additional information such as a test name ..."

## pytest-parametrize-sets
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence says @pytest.mark.parametrize "allows one to define multiple sets of arguments and fixtures at the test function or class." The claim's "table" wording is a fair gloss.

## pytest-parametrize-one-pair-fails
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "As designed in this example, only one pair of input/output values fails the simple test function." The sample output reports test_eval[6*9-42] as the single failure and the other cases as passed.

## cucumber-observable-outcome
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Gherkin reference says "An outcome should be on an observable output." The next sentence explains this as something that comes out of the system (report, user interface, message).

## cucumber-declarative-living-doc
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The better-gherkin page says 'Declarative scenarios read better as "living documentation".'

## go-table-obvious-failure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "When the test fails it is immediately obvious which test failed and why, even without having to read the test code." The wiki credits this to the detailed t.Errorf message (got, want, and the input as subtest name), which is what "well-formed" means here.

## xctest-name-identifies-failure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in Apple's "Defining test cases and test methods" article.

## cucumber-intent-survives-implementation
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim. The claim's link to structure-insensitivity is its own gloss, but it follows from the source: the scenario's intent does not change when the implementation does.

## cucumber-3-5-steps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "You can have as many steps as you like, but we recommend 3-5 steps per example. Having too many steps will cause the example to lose its expressive power as a specification and documentation." Cucumber frames this as expressive power, so the claim's "writability" label is the claim's own wording, not the source's.

## beck-properties-trade-off
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are verbatim on testdesiderata.com.

## beck-properties-as-sliders
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The newsletter's opening says "You can think of them as sliders—more of this, sometimes less of that." It goes on to describe properties as "settings", which supports "not fixed requirements".

## beck-composability-resolves-conflict
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says "Sometimes (and this is the magic), properties only seem to interfere. You can use composability to make tests faster and more predictive."

## beck-unit-tests-low-predictive
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under Predictive, the newsletter says "Unit tests passing likely gives little confidence that the whole system is working." The "trade" framing follows from Beck's sliders and settings description in the same post.

## android-small-fast-fidelity
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The same paragraph says big tests "have more fidelity". The page also says "Most apps should have many small tests and relatively few big tests." Note that Android calls these a baseline that "don't need to be followed strictly".

## go-shuffle
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: -shuffle: "Randomize the execution order of tests and benchmarks. It is off by default."

## jest-randomize
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: --randomize: "Shuffle the order of the tests within a file. The shuffling is based on the seed."

## vitest-shuffle-dependency
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: sequence.shuffle says "If your files and tests run in random order, you will lose this performance improvement, but it may be useful to track tests that accidentally depend on another test run previously."

## junit-random-class-order-for-dependencies
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The JUnit page says "You may wish to execute test classes in a random order to ensure there are no accidental dependencies between test classes ..."

## junit-default-order-nonobvious
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "By default, test classes and methods will be ordered using an algorithm that is deterministic but intentionally nonobvious."

## pytest-randomize-plugins
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Plugins to deliberately randomize tests can help expose tests with state problems:" The page follows this with a list of plugins.

## pytest-randomly-reduces-dependencies
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The README says "By randomly ordering the tests, the risk of surprising inter-test dependencies is reduced ..."

## xcode-run-repeatedly
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is a section heading. Beneath it the page lists Xcode's three "Run Repeatedly" modes (stop after failure, stop after success, stop after maximum repetitions) and xcodebuild's repetition flags. The prose names -test-repetitions but the example uses -test-iterations.

## go-count
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: -count: "Run each test, benchmark, and fuzz seed n times (default 1)."

## junit-random-orderer-seed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "MethodOrderer.Random: orders test methods pseudo-randomly and supports configuration of a custom seed."

## google-straight-line-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Chapter 12 says "The lesson is clear: in test code, stick to straight-line code over clever logic, and consider tolerating some duplication when it makes the test more descriptive and meaningful."

## dotnet-no-logic-in-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Avoid coding logic in unit tests", the page lists manual string concatenation, if, while, for and switch, then gives the quoted sentence verbatim.

## dotnet-coverage-not-quality
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is verbatim in the page's "Code coverage and code quality" section.

## pitest-coverage-not-enough
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Traditional test coverage (i.e line, statement, branch, etc.) measures only which code is executed by your tests. It does not check that your tests are actually able to detect faults in the executed code."

## khorikov-assertion-free
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Vladimir Khorikov says assertion-free tests "bump up your coverage metrics up to 90 or even 100% without actually trying ... They will not fail and they don't check anything." This supports the claim's coverage framing.
