
- `guard-against-reported-flakiness-causes`: test changes reviewed for every source of nondeterminism the reported causes name: an asynchronous wait, a race, shared state, an order dependency, a leaked resource, the network, the clock, I/O or an unseeded random value
- `flaky-tests-destroy-confidence`: a suite whose failures are routinely rerun or dismissed as flakes
- `no-shared-mutable-state`: test changes in which tests share mutable state: class-level, module-level or global mutable fields reused across tests, or state that one test sets and another reads, instead of each test arranging its own fixtures
- `order-independent-tests`: tests that depend on execution order, relying on another test having run first, and ordering-sensitive shared setup
- `run-tests-in-random-order`: a suite that always runs in one fixed order, or a random order whose seed is not reported
- `no-real-network-in-unit-tests`: unit tests that open real sockets or call real hosts instead of fakes or stubs, and unit tests making real network calls where fakes, stubs or mocks belong at the boundary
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

