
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

