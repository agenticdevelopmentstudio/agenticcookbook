
- `guard-against-reported-flakiness-causes`: the new and changed tests hold no unguarded asynchronous wait, race, shared state, order dependency, leaked resource, real network call, system-clock read or unseeded random value
- `flaky-tests-destroy-confidence`: the suite's flaky rate is measured and below the level the team acts on, or a note says why not
- `no-shared-mutable-state`: the suite passes with each test run in isolation and with the tests run in parallel
- `order-independent-tests`: the suite passes when run in a random or reversed order
- `run-tests-in-random-order`: the suite's runner randomises test order and reports or takes the seed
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

