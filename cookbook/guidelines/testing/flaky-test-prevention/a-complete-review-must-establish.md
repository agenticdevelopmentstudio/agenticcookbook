
- `guard-against-reported-flakiness-causes`: each changed test was checked against the reported causes of flakiness
- `flaky-tests-destroy-confidence`: the suite's flakiness is known and kept below the level at which its failures stop being acted on, or the review says why not
- `no-shared-mutable-state`: no test shares mutable state with another, or the code says why
- `order-independent-tests`: no test depends on execution order, no test relies on another having run first and no shared setup is ordering-sensitive, or the code says why
- `run-tests-in-random-order`: the suite runs in a random order with a reported or set seed, or the review says why not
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

