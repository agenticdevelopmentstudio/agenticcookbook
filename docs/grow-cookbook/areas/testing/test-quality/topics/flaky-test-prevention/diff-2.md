--- draft-1.md
+++ draft.md
@@ -10,7 +10,7 @@
 author: Mike Fullerton
 copyright: 2026 Mike Fullerton
 license: MIT
-summary: "Prevent flaky tests: isolate them, control time, order and randomness, keep unit tests off network and disk, and repeat new tests before merge."
+summary: "Prevent flaky tests: guard the reported causes, keep unit tests off network and disk, control time and randomness, and repeat new tests before merge."
 platforms: []
 tags:
   - flaky-test-prevention
@@ -64,9 +64,9 @@
 
 # Flaky Test Prevention
 
-Flaky tests destroy confidence. Most flaky tests are flaky from the first version written, so prevent them where they are written: keep each test isolated from the others and from the order they run in, keep unit tests off the real network and disk, control time instead of waiting on it, seed random values, run concurrent code under a race detector, prefer small tests, and repeat a new test before it is merged. A test that turns out flaky anyway is tracked and fixed, never ignored, and a retry is not its fix.
-
-This guideline covers how a test author and a team keep automated tests from becoming flaky: the reported causes of flakiness, the isolation, boundary, time, randomness and concurrency practices that remove them, and the checks that find a flaky test before it merges. Isolation and execution order are set out in full in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c); this guideline states them only as causes of flakiness. What happens to a test once it is known to be flaky (detection, quarantine, the owner and deadline, the fix-or-delete decision and the return to the gating suite) is the lifecycle of [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); this guideline keeps only its handling rules that the research for this topic supports. Classifying a single failed run belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d).
+Flaky tests destroy confidence. Most flaky tests are flaky from the first version written, so prevent them where they are written: guard against the reported causes of flakiness, keep unit tests off the real network and disk, control time instead of waiting on it, seed random values, run concurrent code under a race detector, prefer small tests, and repeat a new test before it is merged. A test that turns out flaky anyway is tracked and fixed, never ignored, and a retry is not its fix.
+
+This guideline covers how a test author and a team keep automated tests from becoming flaky: the reported causes of flakiness, the boundary, time, randomness and concurrency practices that remove them, and the checks that find a flaky test before it merges. Isolation and execution order have their one home in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c), which sets out tests that share no mutable state, tests that do not depend on the order they run in, and the shuffled runs that find order-dependent tests; this guideline names them only as causes of flakiness and links there for the rules. What happens to a test once it is known to be flaky (detection, quarantine, the owner and deadline, the fix-or-delete decision and the return to the gating suite) is the lifecycle of [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); this guideline keeps only its handling rules that the research for this topic supports. Classifying a single failed run belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d).
 
 Following this guideline means keeping each SHOULD and SHOULD NOT rule below or stating why a test or a suite departs from it, and using the team's setting of each slot.
 
@@ -74,14 +74,14 @@
 
 ### Causes
 
-- **guard-against-reported-flakiness-causes**: Tests SHOULD be written to guard against every source of nondeterminism among the reported causes of flakiness: asynchronous waits, concurrency, test order dependency and lack of isolation, resource leaks, network and remote services, time, I/O, randomness, non-deterministic or undefined behaviour, flaky third-party code and infrastructure problems (claims: luo-top-three-causes, luo-other-causes, order-dependency-share, google-flaky-rate-and-causes, fowler-common-causes)
+- **guard-against-reported-flakiness-causes**: Tests SHOULD be written to guard against every source of nondeterminism among the reported causes of flakiness: asynchronous waits, concurrency, test order dependency, shared mutable state and lack of isolation, resource leaks, network and remote services, time, I/O, randomness, non-deterministic or undefined behaviour, flaky third-party code and infrastructure problems (claims: luo-top-three-causes, luo-other-causes, order-dependency-share, google-flaky-rate-and-causes, fowler-common-causes, tests-isolated-from-each-other, clean-shared-state-fixes-order-dependence)
 - **flaky-tests-destroy-confidence**: A team SHOULD keep its suite's flakiness below the level at which engineers stop trusting and reacting to its failures, which Google puts near 1% (claims: flakiness-erodes-trust)
 
 ### Isolation and order
 
-- **no-shared-mutable-state**: Tests SHOULD NOT share mutable state: each test sets up the state it uses and leaves it clean, so that one test's run does not affect another's, in sequence or in parallel (claims: tests-isolated-from-each-other, clean-shared-state-fixes-order-dependence, parallel-runs-expose-shared-state)
-- **order-independent-tests**: A test SHOULD NOT depend on the order in which tests run (claims: tests-should-not-rely-on-order, tests-isolated-from-each-other, order-dependency-share)
-- **run-tests-in-random-order**: A suite SHOULD be run in a random order, with the seed reported or set so that an order-dependent failure can be reproduced (claims: random-order-exposes-dependencies, random-order-with-reported-seed, order-dependency-share)
+Keeping tests isolated from each other, sharing no mutable state, and independent of the order they run in is set out in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c), which also holds the checks that shuffle a suite's order and set the shuffle's seed. This guideline does not restate those rules: shared mutable state and order dependence appear here only as causes of flakiness that `guard-against-reported-flakiness-causes` names.
+
+- **run-tests-in-random-order**: A suite MAY be run in a random order, with the seed reported or set so that an order-dependent failure can be reproduced (claims: random-order-exposes-dependencies, random-order-with-reported-seed, order-dependency-share)
 
 ### Network and disk
 
@@ -122,7 +122,7 @@
 This section is informative: it shows tools that keep the rules on common platforms, not a required method.
 
 1. Know the causes. Luo et al. found Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) the top three causes in 161 fix commits, with resource leaks, network, time, I/O and randomness behind them; order dependency was 50.5% of iDFlakies' 422 Java flaky tests and 59% of Gruber et al.'s 7,571 Python flaky tests.
-2. Isolate tests and shake their order. Clean shared state before and after each test; JUnit's `@ResourceLock` keeps tests that share a resource apart when they run in parallel. Randomise order with `go test -shuffle on` (the seed is reported), JUnit's `MethodOrderer.Random` (the seed is configurable) or pytest-randomly. The isolation and ordering provisions themselves are in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c).
+2. Shake the order. Randomise order with `go test -shuffle on` (the seed is reported), JUnit's `MethodOrderer.Random` (the seed is configurable) or pytest-randomly. Cleaning shared state before and after each test fixes most order-dependent tests, and JUnit's `@ResourceLock` keeps tests that share a resource apart when they run in parallel; the isolation and ordering rules themselves are in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c).
 3. Keep unit tests off the network and disk. Replace a remote service with a test double, and check the double against the real service with separate contract tests. Bazel's `block-network` tag limits a sandboxed test to localhost. JUnit's `@TempDir` creates and cleans up a temporary directory for a test, and pytest's `tmp_path` gives each test function its own.
 4. Control time. Pass a clock into the code under test: Java's `Clock.fixed`, or a seam in place of .NET's `DateTime.Now`. Swap real timers for fake ones with Jest's or Vitest's timer mocks, or run Go code in a `testing/synctest` bubble, whose clock advances only when every goroutine is blocked.
 5. Wait on conditions. Wait by callback, polling or a wait-until condition; on Android, register Espresso idling resources rather than calling `Thread.sleep()`. Compare floating-point and timing values with a tolerance, such as `pytest.approx()`.
@@ -167,12 +167,10 @@
 
 ## What a reviewer looks for
 
-- `guard-against-reported-flakiness-causes`: test changes reviewed for every source of nondeterminism the reported causes name: an asynchronous wait, a race, shared state, an order dependency, a leaked resource, the network, the clock, I/O or an unseeded random value
+- `guard-against-reported-flakiness-causes`: test changes reviewed for every source of nondeterminism the reported causes name: an asynchronous wait, a race, shared mutable state (class-level, module-level or global mutable fields reused across tests, or state that one test sets and another reads, instead of each test arranging its own fixtures), an order dependency, a leaked resource, the network, the clock, I/O or an unseeded random value
 - `flaky-tests-destroy-confidence`: a suite whose failures are routinely rerun or dismissed as flakes
-- `no-shared-mutable-state`: test changes in which tests share mutable state: class-level, module-level or global mutable fields reused across tests, or state that one test sets and another reads, instead of each test arranging its own fixtures
-- `order-independent-tests`: tests that depend on execution order, relying on another test having run first, and ordering-sensitive shared setup
-- `run-tests-in-random-order`: a suite that always runs in one fixed order, or a random order whose seed is not reported
-- `no-real-network-in-unit-tests`: unit tests that open real sockets or call real hosts instead of fakes or stubs, and unit tests making real network calls where fakes, stubs or mocks belong at the boundary
+- `run-tests-in-random-order`: a suite run in a random order whose seed is neither reported nor set
+- `no-real-network-in-unit-tests`: unit tests that open real sockets or call real hosts instead of a test double at the boundary
 - `no-filesystem-side-effects-in-unit-tests`: unit tests that write outside a temporary directory the framework provides, or leave files after teardown
 - `should-not-rely-on-system-clock`: tests that read the system clock instead of an injected time source
 - `no-sleep-or-timing-assertions`: `sleep()` calls, arbitrary delays or timing-dependent assertions used in tests instead of deterministic waits, callbacks, condition polling or fake timers
@@ -187,11 +185,9 @@
 
 ## A complete review must establish
 
-- `guard-against-reported-flakiness-causes`: each changed test was checked against the reported causes of flakiness
+- `guard-against-reported-flakiness-causes`: each changed test was checked against the reported causes of flakiness, including that it does not depend on execution order: no test relies on another having run first and no shared setup is ordering-sensitive
 - `flaky-tests-destroy-confidence`: the suite's flakiness is known and kept below the level at which its failures stop being acted on, or the review says why not
-- `no-shared-mutable-state`: no test shares mutable state with another, or the code says why
-- `order-independent-tests`: no test depends on execution order, no test relies on another having run first and no shared setup is ordering-sensitive, or the code says why
-- `run-tests-in-random-order`: the suite runs in a random order with a reported or set seed, or the review says why not
+- `run-tests-in-random-order`: where the suite runs in a random order, its seed is reported or set
 - `no-real-network-in-unit-tests`: no real network or HTTP call in unit tests, the boundaries faked or stubbed, or the code says why
 - `no-filesystem-side-effects-in-unit-tests`: no unit test leaves a file outside a framework-provided temporary directory, or the code says why
 - `should-not-rely-on-system-clock`: no test relies on the system clock rather than injected time, or the code says why
@@ -207,11 +203,9 @@
 
 ## A build must establish
 
-- `guard-against-reported-flakiness-causes`: the new and changed tests hold no unguarded asynchronous wait, race, shared state, order dependency, leaked resource, real network call, system-clock read or unseeded random value
+- `guard-against-reported-flakiness-causes`: the new and changed tests hold no unguarded asynchronous wait, race, shared state, order dependency, leaked resource, real network call, system-clock read or unseeded random value, and the suite passes with tests run in isolation and with shared mutable state absent
 - `flaky-tests-destroy-confidence`: the suite's flaky rate is measured and below the level the team acts on, or a note says why not
-- `no-shared-mutable-state`: the suite passes with each test run in isolation and with the tests run in parallel
-- `order-independent-tests`: the suite passes when run in a random or reversed order
-- `run-tests-in-random-order`: the suite's runner randomises test order and reports or takes the seed
+- `run-tests-in-random-order`: where the suite's runner randomises test order, it reports or takes the seed
 - `no-real-network-in-unit-tests`: the unit tests pass with external network access blocked
 - `no-filesystem-side-effects-in-unit-tests`: running the unit tests leaves no file outside the temporary directories the framework provides
 - `should-not-rely-on-system-clock`: time-dependent code under test takes time as an injected dependency, or a note says why not
@@ -229,9 +223,9 @@
 
 This section is informative: it gives the evidence behind the rules and its gaps.
 
-- **Causes.** Luo et al. categorised 161 commits that fix flaky tests and found Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) the top three causes, with resource leaks, network, time, I/O and randomness behind them; Fowler names lack of isolation, asynchronous behaviour, remote services, time and resource leaks; Google adds non-deterministic or undefined behaviour, flaky third-party code and infrastructure. At Google about 1.5% of test runs are flaky and almost 16% of tests show some flakiness. Luo et al.'s Table 2 did not survive text extraction, so the shares behind the top three are not quoted.
+- **Causes.** Luo et al. categorised 161 commits that fix flaky tests and found Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) the top three causes, with resource leaks, network, time, I/O and randomness behind them; Fowler names lack of isolation, asynchronous behaviour, remote services, time and resource leaks; Google adds non-deterministic or undefined behaviour, flaky third-party code and infrastructure. At Google about 1.5% of test runs are flaky and almost 16% of tests show some flakiness. Luo et al.'s Table 2 did not survive text extraction, so the shares of the causes after the top three (resource leaks, network, time, I/O, randomness) are not quoted.
 - **Confidence.** Software Engineering at Google reports that a team that has investigated a few flakes loses trust in its suite and stops reacting to failures, and that tests begin to lose value as flakiness approaches 1%; Fowler says uncontrolled non-deterministic tests can destroy a regression suite's value; Eck et al. find most developers see flakiness as significant.
-- **Isolation and order.** Fowler, Google and Microsoft all recommend isolated tests and none requires it, so the isolation and order rules stand at SHOULD NOT. 74% of Luo et al.'s order-dependent flaky tests were fixed by cleaning shared state between tests; pytest and JUnit say tests sharing global state are flaky in parallel; order dependency is half or more of the flaky tests in iDFlakies' and Gruber et al.'s datasets. JUnit says true unit tests typically should not rely on order. Randomising order is the known way to expose order-dependent tests, and Go and JUnit report or take the seed so a failing order can be replayed.
+- **Isolation and order.** The isolation and order rules have one home, properties-of-good-tests, so this guideline links there rather than restating them. This topic's research agrees with them: Fowler, Google and Microsoft all recommend isolated tests and none requires it; 74% of Luo et al.'s order-dependent flaky tests were fixed by cleaning shared state between tests; pytest and JUnit say tests sharing global state are flaky in parallel; order dependency is half or more of the flaky tests in iDFlakies' and Gruber et al.'s datasets; JUnit says true unit tests typically should not rely on order. Randomising order is the known way to expose order-dependent tests, and Go and JUnit report or take the seed so a failing order can be replayed. Shared mutable state and order dependence stay here only as causes in the guard rule, which cites that evidence. properties-of-good-tests leaves a shuffled run and its seed at MAY, and two rules requiring one practice stand at the lower strength, so the random-order rule here is a MAY too.
 - **Network and disk.** Google forbids network and disk to small tests, but ties that limit to a test's size, the resources it uses, not to its scope, which is what makes a test a unit test; .NET's guidance says to try not to give unit tests infrastructure dependencies. Together they support SHOULD NOT for unit tests, not MUST NOT. Fowler keeps tests that touch remote services deterministic with a test double checked against the real service by contract tests. JUnit's `@TempDir` cleans up by default; pytest's `tmp_path` keeps the directories of the last 3 runs.
 - **Time and waiting.** Fowler, Java and .NET all say to wrap or inject the clock, which is why the clock rule stands as written. Fowler alone forbids bare sleeps for every test; Android and Luo et al. say to avoid them, Luo et al. finding that a sleep only lowers the chance of an async-wait failure while a condition wait is the most effective fix, so the sleep rule stands at SHOULD NOT. pytest names overly strict timing assertions as a cause. Apple's XCTest page on expectations returned no text, so Apple's guidance on waits is not covered.
 - **Randomness and races.** Python's documentation and pytest-randomly make random data repeatable with a reused or reset seed. Go tells developers to run tests under `-race`, which finds only races on executed paths; no other platform's race tooling was researched.
