
This section is informative: it shows tools that keep the rules on common platforms, not a required method.

1. Know the causes. Luo et al. found Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) the top three causes in 161 fix commits, with resource leaks, network, time, I/O and randomness behind them; order dependency was 50.5% of iDFlakies' 422 Java flaky tests and 59% of Gruber et al.'s 7,571 Python flaky tests.
2. Shake the order. Randomise order with `go test -shuffle on` (the seed is reported), JUnit's `MethodOrderer.Random` (the seed is configurable) or pytest-randomly. Cleaning shared state before and after each test fixes most order-dependent tests, and JUnit's `@ResourceLock` keeps tests that share a resource apart when they run in parallel; the isolation and ordering rules themselves are in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c).
3. Keep unit tests off the network and disk. Replace a remote service with a test double, and check the double against the real service with separate contract tests. Bazel's `block-network` tag limits a sandboxed test to localhost. JUnit's `@TempDir` creates and cleans up a temporary directory for a test, and pytest's `tmp_path` gives each test function its own.
4. Control time. Pass a clock into the code under test: Java's `Clock.fixed`, or a seam in place of .NET's `DateTime.Now`. Swap real timers for fake ones with Jest's or Vitest's timer mocks, or run Go code in a `testing/synctest` bubble, whose clock advances only when every goroutine is blocked.
5. Wait on conditions. Wait by callback, polling or a wait-until condition; on Android, register Espresso idling resources rather than calling `Thread.sleep()`. Compare floating-point and timing values with a tolerance, such as `pytest.approx()`.
6. Seed randomness. Reuse a seed to replay a pseudo-random sequence; pytest-randomly resets Python's global random seed before each test.
7. Find races. Run concurrent tests with `go test -race`; the race detector finds only races on the code paths a run executes.
8. Repeat new tests. Run a new test many times before merge: `go test -count=N`, Bazel's `--runs_per_test` (which marks a target flaky when its runs disagree), JUnit's `@RepeatedTest`, or Xcode's fixed-iterations test repetition.

