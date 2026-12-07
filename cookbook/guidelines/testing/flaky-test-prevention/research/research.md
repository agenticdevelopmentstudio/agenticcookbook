# Research: flaky-test-prevention

Researched 2026-12-07 against base commit d5563d9128a9b645232fb583634cc7cb4f6362b1. The claims, their sources, quotes and scores are in `research.json`. This file states what the research found under each of the four questions and names the claim behind every finding.

## Best practices

- **Isolate tests from each other.** One test's run must not affect another's. A test sets up and tears down its own environment and does not rely on a shared database or file system. Google, Microsoft and Fowler all recommend this, and none of them requires it. The rule is supported at SHOULD NOT share mutable state, not at MUST NOT (`tests-isolated-from-each-other`; prior text `must-not-share-mutable-state-prior`).
- **Keep network and disk out of small tests.** Google's test-size scheme does forbid small tests to sleep or to touch the network or disk, and requires test doubles in their place (`small-tests-no-sleep-network-disk`). But Google ties that limit to a test's *size*, the resources it uses. A *unit* test is defined by its *scope*, how much code it validates (`unit-scope-differs-from-test-size`). So the sources support "unit tests SHOULD NOT make real network calls or leave filesystem side effects", not MUST NOT (`must-not-make-real-network-calls-in-unit-tests-prior`, `must-not-produce-filesystem-side-effects-in-unit-tests-prior`).
- **Inject the clock.** Code under test takes the clock as a dependency, so a test can substitute a fixed or controlled one. Oracle, Microsoft and Fowler call this best practice. The existing rule is supported as written, at SHOULD NOT rely on the system clock (`wrap-or-inject-the-clock`).
- **Seed random values reproducibly.** A seeded generator replays the same sequence, and pytest-randomly reseeds before each test so that random test data stays repeatable. This is a new practice (`seed-randomness-reproducibly`).
- **Quarantine a flaky test, then fix it quickly.** The test leaves the gating suite and is fixed soon after. Google automates this and files a bug when a test's flakiness is too high. The existing SHOULD rule is supported (`quarantine-then-fix-quickly`).

## Known solutions

- **Causes and how common they are.**
  - Luo et al. categorised 161 commits that fix flaky tests. The top three causes are Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) (`luo-top-three-causes`).
  - Behind them come resource leaks, network, time, I/O and randomness (`luo-other-causes`).
  - Order dependency is 50.5% of iDFlakies' 422 Java flaky tests and 59% of Gruber et al.'s 7,571 Python flaky tests (`order-dependency-share`).
  - At Google, about 1.5% of test runs are flaky and almost 16% of tests show some flakiness (`google-flaky-rate-and-causes`).
  - Larger tests are flakier: 0.5% of small, 1.6% of medium and 14% of large tests (`larger-tests-flakier`).
- **Most flakiness is present from the start.** 78% of flaky tests were flaky from their first version, so checking a test hard when it is added catches most of them (`luo-flaky-from-first-version`). A few reruns can miss a rarely flaky test. Gruber et al. estimate that 95% confidence takes 170 reruns. No source fixes a count, so the number of pre-merge runs is left to the team (`reruns-needed-for-confidence`).
- **Fixes.**
  - 74% of order-dependent flaky tests were fixed by cleaning shared state between tests (`clean-shared-state-fixes-order-dependence`).
  - A sleep only lowers the chance of an async-wait failure. A condition wait is the most effective fix (`sleep-fixes-only-lower-the-chance`).
  - Running tests in random order is the known way to expose order-dependent tests (`random-order-exposes-dependencies`).
- **Do not just disable a flaky test.** 24% of the fixes changed the code under test, and 94% of those fixed a real bug. pytest calls a permanent xfail dangerous (`do-not-simply-disable-flaky-tests`).

## Platform guidelines

- **Order.** JUnit orders tests by an intentionally nonobvious algorithm and says unit tests typically should not rely on order (`tests-should-not-rely-on-order`). Go's `-shuffle` and JUnit's `MethodOrderer.Random` randomise order with a seed that is reported or configurable (`random-order-with-reported-seed`).
- **Parallel runs.** pytest and JUnit say that tests sharing global state are flaky when run in parallel. JUnit's `@ResourceLock` keeps such tests apart (`parallel-runs-expose-shared-state`).
- **Infrastructure.** .NET says to try not to give unit tests infrastructure dependencies, and to keep those for integration tests (`unit-tests-avoid-infrastructure`). Bazel's `block-network` tag limits a test to localhost (`bazel-block-network`). JUnit's `@TempDir` and pytest's `tmp_path` give each test a temporary directory that the framework creates and, in JUnit's case, cleans up (`framework-temp-directories`).
- **Time.** Java's `Clock.fixed` and .NET's seam for `DateTime.Now` exist for testing (`fixed-clock-for-tests`). Jest, Vitest and Go's `testing/synctest` replace real timers with fake ones the test controls (`fake-timers-control-time`).
- **Waiting.**
  - Android says arbitrary sleeps should be avoided and tests should wait on conditions instead (`avoid-sleep-wait-on-conditions`).
  - Espresso's idling resources replace `Thread.sleep` (`espresso-idling-resources-not-sleep`).
  - pytest names overly strict timing assertions as a cause of flakiness (`strict-timing-assertions-flaky`).
  - Together these support "tests SHOULD NOT use sleep or timing-dependent assertions", not MUST NOT (`must-not-use-sleep-or-timing-assertions-prior`).
- **Repetition and race detection.**
  - `go test -count`, Bazel `--runs_per_test`, JUnit `@RepeatedTest` and Xcode's fixed iterations all repeat tests. Apple recommends repetition for keeping a suite reliable as tests are added (`repeat-run-tools`).
  - Go tells developers to run tests under `-race` (`run-tests-under-race-detector`).
- **Handling.** Android accepts retries for big tests but says to always fix flaky tests (`retry-big-tests-but-fix`). pytest suggests deleting a test whose behaviour is covered elsewhere, or rewriting it at a lower level (`delete-or-rewrite-flaky-test`).

## The expert's view

- **Where flakiness comes from.** The common causes are lack of isolation, asynchronous behaviour, remote services, time and resource leaks (`fowler-common-causes`). Remote services are handled with a test double that is checked against the real service by contract tests (`test-double-for-remote-services`).
- **Never use a bare sleep.** Wait by callback or polling instead (`never-bare-sleep-for-async`). This is the only source that states a prohibition for all tests. The platform owners and Luo et al. say "avoid", so the rule stands at SHOULD NOT.
- **Retries and flaky markers are workarounds, not fixes.** They hide problems and delay the root-cause fix (`retries-are-not-a-fix`). Google's three-in-a-row marking taught developers to ignore flakiness (`flaky-marking-encourages-ignoring`).
- **Ignoring a flaky test is dangerous.** Its failure may be a real bug, and an ignored test has lost its value (`ignoring-flaky-tests-misses-real-bugs`). No source requires it at MUST NOT, so the rule is supported at SHOULD NOT (`must-not-ignore-flaky-tests-prior`).
- **Quarantine can hide bugs.** Quarantine can mask a real race condition, so quarantine time should be limited (`quarantine-can-mask-bugs`). The sources say to fix flaky tests soon, but none sets a priority level; Fowler's one-week limit is an example. "P1" becomes a team setting (`fix-flaky-tests-soon-no-fixed-priority`, `must-treat-intermittent-failure-as-p1-prior`).
- **Flakiness destroys confidence.** As flakiness nears 1%, tests lose value and teams stop reacting to failures. Developers widely see flakiness as a significant problem (`flakiness-erodes-trust`).
