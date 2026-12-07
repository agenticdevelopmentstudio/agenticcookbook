---
id: 05d00147-5c49-42d8-bdbd-cf8fd7dc2379
title: "Flaky Test Prevention"
type: guideline
version: 1.1.1
status: accepted
language: en
created: 2026-03-27
modified: 2026-11-19
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Prevent flaky tests: guard the reported causes, keep unit tests off network and disk, control time and randomness, and repeat new tests before merge."
platforms: []
tags:
  - flaky-test-prevention
  - testing
  - flaky
  - determinism
  - test-isolation
  - ci
depends-on: []
related:
  - e5af9ba5-f484-40c3-9738-470090f5241c
  - 4f5fe9ef-1bf8-4354-92c7-92d9e28673b8
  - 4825088c-7d3a-4ef3-8c1b-c5b70b88da0d
references:
  - https://martinfowler.com/articles/nonDeterminism.html
  - https://testing.googleblog.com/
  - https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html
  - https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html
  - https://abseil.io/resources/swe-book/html/ch11.html
  - https://huang.isis.vanderbilt.edu/cs8395/paper/flakytest.pdf
  - https://par.nsf.gov/servlets/purl/10101224
  - https://arxiv.org/abs/2101.09077
  - https://arxiv.org/abs/1907.01466
  - https://www.microsoft.com/en-us/research/publication/root-causing-flaky-tests-in-a-large-scale-industrial-setting/
  - https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices
  - https://docs.pytest.org/en/stable/explanation/flaky.html
  - https://docs.pytest.org/en/stable/how-to/tmp_path.html
  - https://pypi.org/project/pytest-randomly/
  - https://docs.python.org/3/library/random.html
  - https://docs.junit.org/current/writing-tests/test-execution-order.html
  - https://docs.junit.org/current/writing-tests/parallel-execution.html
  - https://docs.junit.org/current/writing-tests/built-in-extensions.html
  - https://docs.junit.org/current/writing-tests/repeated-tests.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html
  - https://jestjs.io/docs/timer-mocks
  - https://vitest.dev/guide/mocking/timers
  - https://go.dev/blog/synctest
  - https://go.dev/doc/articles/race_detector
  - https://pkg.go.dev/cmd/go/internal/test
  - https://bazel.build/reference/be/common-definitions
  - https://bazel.build/docs/user-manual
  - https://developer.android.com/training/testing/instrumented-tests/stability
  - https://developer.android.com/training/testing/espresso/idling-resource
  - https://developer.apple.com/videos/play/wwdc2021/10296/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - writing-tests
  - pre-pr
---

# Flaky Test Prevention

Flaky tests destroy confidence. Most flaky tests are flaky from the first version written, so prevent them where they are written: guard against the reported causes of flakiness, keep unit tests off the real network and disk, control time instead of waiting on it, seed random values, run concurrent code under a race detector, prefer small tests, and repeat a new test before it is merged. A test that turns out flaky anyway is tracked and fixed, never ignored, and a retry is not its fix.

This guideline covers how a test author and a team keep automated tests from becoming flaky: the reported causes of flakiness, the boundary, time, randomness and concurrency practices that remove them, and the checks that find a flaky test before it merges. Isolation and execution order have their one home in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c), which sets out tests that share no mutable state, tests that do not depend on the order they run in, and the shuffled runs that find order-dependent tests. This guideline names shared mutable state and order dependence only as causes of flakiness and links there for the isolation and order-independence rules. It does keep `run-tests-in-random-order`, at the optional strength (may) that properties-of-good-tests gives shuffled runs, because this topic's research also asks that the shuffle's seed be reported or set. What happens to a test once it is known to be flaky (detection, quarantine, the owner and deadline, the fix-or-delete decision and the return to the gating suite) is the lifecycle of [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); this guideline keeps only its handling rules that the research for this topic supports. Classifying a single failed run belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d).

Following this guideline means keeping each SHOULD and SHOULD NOT rule below or stating why a test or a suite departs from it, and using the team's setting of each slot.

## Rules

### Causes

- **guard-against-reported-flakiness-causes**: Tests SHOULD be written to guard against every source of nondeterminism among the reported causes of flakiness: asynchronous waits, concurrency, test order dependency, shared mutable state and lack of isolation, resource leaks, network and remote services, time, I/O, randomness, non-deterministic or undefined behaviour, flaky third-party code and infrastructure problems (claims: luo-top-three-causes, luo-other-causes, order-dependency-share, google-flaky-rate-and-causes, fowler-common-causes, tests-isolated-from-each-other, clean-shared-state-fixes-order-dependence)
- **flaky-tests-destroy-confidence**: A team SHOULD keep its suite's flakiness below the level at which engineers stop trusting and reacting to its failures, which Google puts near 1% (claims: flakiness-erodes-trust)

### Isolation and order

Keeping tests isolated from each other, sharing no mutable state, and independent of the order they run in is set out in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c), which also holds the checks that shuffle a suite's order and set the shuffle's seed. This guideline does not restate the isolation and order-independence rules: shared mutable state and order dependence appear here only as causes of flakiness that `guard-against-reported-flakiness-causes` names. It does keep the shuffled run as `run-tests-in-random-order`, at the optional strength (may) that properties-of-good-tests gives it (`check-order-independence-with-shuffled-runs`, `reproduce-shuffled-runs-from-seed`), because this topic's research also asks that the seed be reported or set.

- **run-tests-in-random-order**: A suite MAY be run in a random order, with the seed reported or set so that an order-dependent failure can be reproduced (claims: random-order-exposes-dependencies, random-order-with-reported-seed, order-dependency-share)

### Network and disk

- **no-real-network-in-unit-tests**: A unit test SHOULD NOT make a real network call: it replaces a remote service with a test double, and real network calls are kept for integration tests (claims: unit-tests-avoid-infrastructure, small-tests-no-sleep-network-disk, unit-scope-differs-from-test-size, test-double-for-remote-services, bazel-block-network, luo-other-causes)
- **no-filesystem-side-effects-in-unit-tests**: A unit test SHOULD NOT leave a filesystem side effect: a unit test that needs files writes them in a temporary directory the test framework provides for that test (claims: framework-temp-directories, tests-isolated-from-each-other, unit-tests-avoid-infrastructure, small-tests-no-sleep-network-disk, luo-other-causes)

### Time, waiting and randomness

- **should-not-rely-on-system-clock**: Tests SHOULD NOT rely on system clock — inject time as a dependency (claims: wrap-or-inject-the-clock, fixed-clock-for-tests, fake-timers-control-time, luo-other-causes)
- **no-sleep-or-timing-assertions**: A test SHOULD NOT wait for asynchronous work with a fixed sleep or make an overly strict timing assertion: it waits on a condition, a callback or polling, or controls the passage of time with fake timers (claims: never-bare-sleep-for-async, small-tests-no-sleep-network-disk, avoid-sleep-wait-on-conditions, espresso-idling-resources-not-sleep, sleep-fixes-only-lower-the-chance, strict-timing-assertions-flaky, fake-timers-control-time)
- **seed-random-values-reproducibly**: A test that uses random values SHOULD draw them from a generator with a fixed or reported seed, so that a run can be reproduced (claims: seed-randomness-reproducibly, random-order-with-reported-seed, luo-other-causes)

### Concurrency and size

- **run-concurrent-tests-under-race-detector**: Tests of concurrent code SHOULD be run under a race detector where the platform provides one, such as `go test -race` (claims: run-tests-under-race-detector, luo-top-three-causes)
- **prefer-smaller-tests**: A test SHOULD be written as a small test, one that needs the fewest resources to run, wherever possible and whatever its scope (claims: larger-tests-flakier, unit-scope-differs-from-test-size)

### Before merge

- **repeat-new-tests-before-merge**: A new or changed test SHOULD be run the team's `pre-merge-repeat-runs` number of times, and pass every run, before it is merged (claims: luo-flaky-from-first-version, reruns-needed-for-confidence, repeat-run-tools)

### Handling a flaky test

The handling lifecycle's home is [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); these rules are the part of it this topic's research supports.

- **should-quarantine-flaky-tests-immediately**: Flaky tests SHOULD be quarantined immediately, then fixed or deleted. (claims: quarantine-then-fix-quickly, delete-or-rewrite-flaky-test, quarantine-can-mask-bugs)
- **do-not-ignore-flaky-tests**: A flaky test's failures SHOULD NOT be ignored: the test is tracked and fixed rather than simply disabled (claims: ignoring-flaky-tests-misses-real-bugs, do-not-simply-disable-flaky-tests, retry-big-tests-but-fix)
- **fix-flaky-tests-at-team-priority**: A test that fails intermittently SHOULD be tracked as a bug at the team's `flaky-test-priority` and fixed soon (claims: fix-flaky-tests-soon-no-fixed-priority, quarantine-then-fix-quickly)
- **retries-do-not-fix-flakiness**: A retry, a rerun or a flaky marker SHOULD NOT be treated as the fix for a flaky test: its root cause is still fixed (claims: retries-are-not-a-fix, retry-big-tests-but-fix, flaky-marking-encourages-ignoring)

## Slots

- `pre-merge-repeat-runs`: how many times a new or changed test is run before it is merged, named by `repeat-new-tests-before-merge`; no source fixes it. It takes a whole number of at least 2. For scale, Gruber et al. estimate that 95% confidence that a passing test is not flaky takes 170 reruns on average, and Luo et al. note that a few reruns may not reveal a rarely flaky test.
- `flaky-test-priority`: the priority at which a test that fails intermittently is tracked, named by `fix-flaky-tests-at-team-priority`; no source fixes it. It takes a level of the team's bug priority scale, such as P1 (the team's earlier setting), or a limit on how long the test may stay unfixed, such as one week (Fowler's example of a quarantine time limit).

## Preventing flaky tests

This section is informative: it shows tools that keep the rules on common platforms, not a required method.

1. Know the causes. Luo et al. found Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) the top three causes in 161 fix commits, with resource leaks, network, time, I/O and randomness behind them; order dependency was 50.5% of iDFlakies' 422 Java flaky tests and 59% of Gruber et al.'s 7,571 Python flaky tests.
2. Shake the order. Randomise order with `go test -shuffle on` (the seed is reported), JUnit's `MethodOrderer.Random` (the seed is configurable) or pytest-randomly. Cleaning shared state before and after each test fixes most order-dependent tests, and JUnit's `@ResourceLock` keeps tests that share a resource apart when they run in parallel; the isolation and ordering rules themselves are in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c).
3. Keep unit tests off the network and disk. Replace a remote service with a test double, and check the double against the real service with separate contract tests. Bazel's `block-network` tag limits a sandboxed test to localhost. JUnit's `@TempDir` creates and cleans up a temporary directory for a test, and pytest's `tmp_path` gives each test function its own.
4. Control time. Pass a clock into the code under test: Java's `Clock.fixed`, or a seam in place of .NET's `DateTime.Now`. Swap real timers for fake ones with Jest's or Vitest's timer mocks, or run Go code in a `testing/synctest` bubble, whose clock advances only when every goroutine is blocked.
5. Wait on conditions. Wait by callback, polling or a wait-until condition; on Android, register Espresso idling resources rather than calling `Thread.sleep()`. Compare floating-point and timing values with a tolerance, such as `pytest.approx()`.
6. Seed randomness. Reuse a seed to replay a pseudo-random sequence; pytest-randomly resets Python's global random seed before each test.
7. Find races. Run concurrent tests with `go test -race`; the race detector finds only races on the code paths a run executes.
8. Repeat new tests. Run a new test many times before merge: `go test -count=N`, Bazel's `--runs_per_test` (which marks a target flaky when its runs disagree), JUnit's `@RepeatedTest`, or Xcode's fixed-iterations test repetition.

## Examples

This section is informative; the code below illustrates the rules and is not a required form.

Waiting on a condition instead of a fixed sleep (Python):

```python
# Flaky: the job may take longer than one second on a slow runner.
start_job()
time.sleep(1)
assert job_status() == "done"

# Waits on the condition, with an upper bound only as a safety net.
start_job()
wait_until(lambda: job_status() == "done", timeout=30)
```

An injected, fixed clock (Java):

```java
Clock clock = Clock.fixed(Instant.parse("2026-01-01T00:00:00Z"), ZoneOffset.UTC);
Invoice invoice = new Invoice(clock);
assertEquals(LocalDate.of(2026, 1, 31), invoice.dueDate());
```

A per-test temporary directory and a seeded generator (pytest):

```python
def test_export_writes_report(tmp_path):
    rng = random.Random(1234)
    rows = [rng.randint(0, 100) for _ in range(10)]
    export(rows, tmp_path / "report.csv")
    assert (tmp_path / "report.csv").exists()
```

## What a reviewer looks for

- `guard-against-reported-flakiness-causes`: test changes reviewed for every source of nondeterminism the reported causes name: an asynchronous wait, a race, shared mutable state (class-level, module-level or global mutable fields reused across tests, or state that one test sets and another reads, instead of each test arranging its own fixtures), an order dependency, a leaked resource, the network, the clock, I/O or an unseeded random value
- `flaky-tests-destroy-confidence`: a suite whose failures are routinely rerun or dismissed as flakes
- `run-tests-in-random-order`: a suite run in a random order whose seed is neither reported nor set
- `no-real-network-in-unit-tests`: unit tests that open real sockets or call real hosts instead of a test double at the boundary
- `no-filesystem-side-effects-in-unit-tests`: unit tests that write outside a temporary directory the framework provides, or leave files after teardown
- `should-not-rely-on-system-clock`: tests that read the system clock instead of an injected time source
- `no-sleep-or-timing-assertions`: `sleep()` calls, arbitrary delays or timing-dependent assertions used in tests instead of deterministic waits, callbacks, condition polling or fake timers
- `seed-random-values-reproducibly`: random values drawn without a fixed or reported seed
- `run-concurrent-tests-under-race-detector`: concurrent code whose tests never run under the race detector the platform provides
- `prefer-smaller-tests`: a large test where a small one would check the same behaviour
- `repeat-new-tests-before-merge`: a new or changed test merged without the team's number of repeat runs
- `should-quarantine-flaky-tests-immediately`: known flaky tests still in the gating suite with no quarantine, fix or deletion
- `do-not-ignore-flaky-tests`: flaky tests left in place, rerun, skipped or disabled with nothing done about them
- `fix-flaky-tests-at-team-priority`: an intermittently failing test with no bug filed for it at the team's priority
- `retries-do-not-fix-flakiness`: a retry, a rerun setting or a flaky marker added in place of a fix

## A complete review must establish

- `guard-against-reported-flakiness-causes`: each changed test was checked against the reported causes of flakiness, including that it does not depend on execution order: no test relies on another having run first and no shared setup is ordering-sensitive
- `flaky-tests-destroy-confidence`: the suite's flakiness is known and kept below the level at which its failures stop being acted on, or the review says why not
- `run-tests-in-random-order`: where the suite runs in a random order, its seed is reported or set
- `no-real-network-in-unit-tests`: no real network or HTTP call in unit tests, the boundaries faked or stubbed, or the code says why
- `no-filesystem-side-effects-in-unit-tests`: no unit test leaves a file outside a framework-provided temporary directory, or the code says why
- `should-not-rely-on-system-clock`: no test relies on the system clock rather than injected time, or the code says why
- `no-sleep-or-timing-assertions`: no `sleep()` or overly strict timing-dependent assertion in test bodies, deterministic waits, callbacks, condition polling or fake timers used instead of arbitrary delays, or the code says why
- `seed-random-values-reproducibly`: every random value in a test comes from a fixed or reported seed, or the code says why
- `run-concurrent-tests-under-race-detector`: tests of concurrent code run under a race detector where the platform has one, or the review says why not
- `prefer-smaller-tests`: each new test is as small as the behaviour it checks allows, or the review says why
- `repeat-new-tests-before-merge`: each new or changed test passed the team's `pre-merge-repeat-runs` repeat runs
- `should-quarantine-flaky-tests-immediately`: every known flaky test has been quarantined, fixed or deleted, or the code says why not
- `do-not-ignore-flaky-tests`: no flaky test is ignored or simply disabled, or the review says why
- `fix-flaky-tests-at-team-priority`: every intermittently failing test is tracked as a bug at the team's `flaky-test-priority`
- `retries-do-not-fix-flakiness`: no retry, rerun or flaky marker stands in for a fix, or the review says why

## A build must establish

- `guard-against-reported-flakiness-causes`: the new and changed tests hold no unguarded asynchronous wait, race, shared state, order dependency, leaked resource, real network call, system-clock read or unseeded random value, and the suite passes with tests run in isolation and with shared mutable state absent
- `flaky-tests-destroy-confidence`: the suite's flaky rate is measured and below the level the team acts on, or a note says why not
- `run-tests-in-random-order`: where the suite's runner randomises test order, it reports or takes the seed
- `no-real-network-in-unit-tests`: the unit tests pass with external network access blocked
- `no-filesystem-side-effects-in-unit-tests`: running the unit tests leaves no file outside the temporary directories the framework provides
- `should-not-rely-on-system-clock`: time-dependent code under test takes time as an injected dependency, or a note says why not
- `no-sleep-or-timing-assertions`: the tests contain no fixed sleep used to wait and no overly strict timing assertion
- `seed-random-values-reproducibly`: each random generator a test uses is seeded with a fixed or reported seed
- `run-concurrent-tests-under-race-detector`: the tests of concurrent code pass under the platform's race detector, where it has one
- `prefer-smaller-tests`: each new test needs no network, disk or other resource the behaviour it checks does not need
- `repeat-new-tests-before-merge`: each new or changed test passed `pre-merge-repeat-runs` repeated runs before merge
- `should-quarantine-flaky-tests-immediately`: no test known to be flaky remains in the gating suite, or a note says why
- `do-not-ignore-flaky-tests`: each known flaky test is tracked and quarantined, fixed or deleted, not simply disabled
- `fix-flaky-tests-at-team-priority`: each intermittently failing test has an open bug at the team's `flaky-test-priority`
- `retries-do-not-fix-flakiness`: no retry, rerun setting or flaky marker was added as a test's only change for its flakiness

## Rationale

This section is informative: it gives the evidence behind the rules and its gaps.

- **Causes.** Luo et al. categorised 161 commits that fix flaky tests and found Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) the top three causes, with resource leaks, network, time, I/O and randomness behind them; Fowler names lack of isolation, asynchronous behaviour, remote services, time and resource leaks; Google adds non-deterministic or undefined behaviour, flaky third-party code and infrastructure. At Google about 1.5% of test runs are flaky and almost 16% of tests show some flakiness. Luo et al.'s Table 2 did not survive text extraction, so the shares of the causes after the top three (resource leaks, network, time, I/O, randomness) are not quoted.
- **Confidence.** Software Engineering at Google reports that a team that has investigated a few flakes loses trust in its suite and stops reacting to failures, and that tests begin to lose value as flakiness approaches 1%; Fowler says uncontrolled non-deterministic tests can destroy a regression suite's value; Eck et al. find most developers see flakiness as significant.
- **Isolation and order.** The isolation and order rules have one home, properties-of-good-tests, so this guideline links there rather than restating them. This topic's research agrees with them: Fowler, Google and Microsoft all recommend isolated tests and none requires it; 74% of Luo et al.'s order-dependent flaky tests were fixed by cleaning shared state between tests; pytest and JUnit say tests sharing global state are flaky in parallel; order dependency is half or more of the flaky tests in iDFlakies' and Gruber et al.'s datasets; JUnit says true unit tests typically should not rely on order. Randomising order is the known way to expose order-dependent tests, and Go and JUnit report or take the seed so a failing order can be replayed. Shared mutable state and order dependence stay here only as causes in the guard rule, which cites that evidence. properties-of-good-tests leaves a shuffled run and its seed at MAY, and two rules requiring one practice stand at the lower strength, so the random-order rule here is a MAY too.
- **Network and disk.** Google forbids network and disk to small tests, but ties that limit to a test's size, the resources it uses, not to its scope, which is what makes a test a unit test; .NET's guidance says to try not to give unit tests infrastructure dependencies. Together they support SHOULD NOT for unit tests, not MUST NOT. Fowler keeps tests that touch remote services deterministic with a test double checked against the real service by contract tests. JUnit's `@TempDir` cleans up by default; pytest's `tmp_path` keeps the directories of the last 3 runs.
- **Time and waiting.** Fowler, Java and .NET all say to wrap or inject the clock, which is why the clock rule stands as written. Fowler alone forbids bare sleeps for every test; Android and Luo et al. say to avoid them, Luo et al. finding that a sleep only lowers the chance of an async-wait failure while a condition wait is the most effective fix, so the sleep rule stands at SHOULD NOT. pytest names overly strict timing assertions as a cause. Apple's XCTest page on expectations returned no text, so Apple's guidance on waits is not covered.
- **Randomness and races.** Python's documentation and pytest-randomly make random data repeatable with a reused or reset seed. Go tells developers to run tests under `-race`, which finds only races on executed paths; no other platform's race tooling was researched.
- **Size.** Google found 0.5% of small, 1.6% of medium and 14% of large tests flaky over a week, and Android says flakiness grows with a test's scope; Google encourages small tests whatever their scope.
- **Before merge.** 78% of Luo et al.'s flaky tests were flaky from their first version, so checking a test hard when it is added catches most flakiness. Gruber et al. estimate 170 reruns for 95% confidence that a passing test is not flaky; no source fixes a count, so the number of runs is the team's `pre-merge-repeat-runs`.
- **Handling.** Fowler quarantines a non-deterministic test and fixes it quickly, and Google's tooling quarantines a too-flaky test automatically and files a bug; quarantine can mask a real race, so its time is limited. Ignoring a flaky test is dangerous because its failure may be a real fault: 24% of Luo et al.'s fixes changed the code under test and 94% of those fixed a real bug, and pytest calls a permanent xfail dangerous. Bazel, Google, Apple and Luo et al. call retries and flaky markers workarounds that hide problems; Android accepts retries for big tests but says to always fix flaky tests. No source fixes a priority level, so P1 became the team's `flaky-test-priority`.

## References

This section is informative; every reference below is informative, and none is normative.

References:

- [Martin Fowler: Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html)
- [Google Testing Blog: Flaky Tests](https://testing.googleblog.com/)
- John Micco, *Flaky Tests at Google and How We Mitigate Them* (Google Testing Blog, 2016): https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html
- Jeff Listfield, *Where do our flaky tests come from?* (Google Testing Blog, 2017): https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html
- *Software Engineering at Google*, Chapter 11, *Testing Overview*: https://abseil.io/resources/swe-book/html/ch11.html
- Luo et al., *An Empirical Analysis of Flaky Tests* (FSE 2014): https://huang.isis.vanderbilt.edu/cs8395/paper/flakytest.pdf
- Lam et al., *iDFlakies* (ICST 2019): https://par.nsf.gov/servlets/purl/10101224
- Gruber et al., *An Empirical Study of Flaky Tests in Python* (ICST 2021): https://arxiv.org/abs/2101.09077
- Eck et al., *Understanding Flaky Tests: The Developer's Perspective*: https://arxiv.org/abs/1907.01466
- Lam et al., *Root Causing Flaky Tests in a Large-Scale Industrial Setting* (ISSTA 2019): https://www.microsoft.com/en-us/research/publication/root-causing-flaky-tests-in-a-large-scale-industrial-setting/
- Microsoft, *Best practices for writing unit tests* (.NET): https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices
- pytest, *Flaky tests* and *How to use temporary directories and files in tests*: https://docs.pytest.org/en/stable/explanation/flaky.html, https://docs.pytest.org/en/stable/how-to/tmp_path.html
- pytest-randomly: https://pypi.org/project/pytest-randomly/
- Python, *random*: https://docs.python.org/3/library/random.html
- JUnit User Guide, *Test Execution Order*, *Parallel Execution*, *Built-in Extensions* and *Repeated Tests*: https://docs.junit.org/current/writing-tests/test-execution-order.html, https://docs.junit.org/current/writing-tests/parallel-execution.html, https://docs.junit.org/current/writing-tests/built-in-extensions.html, https://docs.junit.org/current/writing-tests/repeated-tests.html
- Java SE 21, *Clock*: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html
- Jest, *Timer Mocks*, and Vitest, *Timers*: https://jestjs.io/docs/timer-mocks, https://vitest.dev/guide/mocking/timers
- Go, *Testing concurrent code with testing/synctest*, *Data Race Detector* and the `go test` flags: https://go.dev/blog/synctest, https://go.dev/doc/articles/race_detector, https://pkg.go.dev/cmd/go/internal/test
- Bazel, *Common definitions* and *Commands and Options*: https://bazel.build/reference/be/common-definitions, https://bazel.build/docs/user-manual
- Android, *Big test stability* and *Espresso idling resources*: https://developer.android.com/training/testing/instrumented-tests/stability, https://developer.android.com/training/testing/espresso/idling-resource
- Apple, *Diagnose unreliable code with test repetitions* (WWDC21): https://developer.apple.com/videos/play/wwdc2021/10296/

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.1 | 2026-11-19 | Mike Fullerton | Devteam's review text moved in (R7) |
| 1.1.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.3 | 2026-11-19 | Mike Fullerton | Fold guidelines/reviewing/testing/flaky-test-prevention into this topic (identical text); links to it redirected here |
| 1.0.2 | 2026-04-09 | Mike Fullerton | Add trigger tags |
| 1.0.1 | 2026-04-09 | Mike Fullerton | Reorganize into use-case directory |
| 1.0.0 | 2026-03-27 | Mike Fullerton | Initial creation |
