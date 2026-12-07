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
summary: "Flaky tests destroy confidence. Quarantine them immediately — fix or delete, never ignore."
platforms:
  - typescript
  - web
tags:
  - flaky-test-prevention
  - testing
depends-on: []
related: []
references:
  - https://martinfowler.com/articles/nonDeterminism.html
  - https://testing.googleblog.com/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - writing-tests
  - pre-pr
---

# Flaky Test Prevention

Flaky tests destroy confidence.
## Rules

- **should-quarantine-flaky-tests-immediately**: Flaky tests SHOULD be quarantined immediately, then fixed or deleted.
- **must-not-ignore-flaky-tests**: A flaky test MUST NOT be ignored (never ignore).
- **must-not-share-mutable-state**: Tests MUST NOT share mutable state (each test arranges its own)
- **must-not-depend-on-execution-order**: Tests MUST NOT depend on execution order
- **must-not-make-real-network-calls-in-unit-tests**: Unit tests MUST NOT make real network calls (use fakes or stubs)
- **must-not-use-sleep-or-timing-assertions**: Tests MUST NOT use `sleep()` or timing-dependent assertions — use deterministic waits or callbacks
- **must-not-produce-filesystem-side-effects-in-unit-tests**: Unit tests MUST NOT produce filesystem side effects (use temp directories, clean up in teardown)
- **should-not-rely-on-system-clock**: Tests SHOULD NOT rely on system clock — inject time as a dependency
- **must-treat-intermittent-failure-as-p1**: If a test fails intermittently, it is broken. It MUST be treated as a P1 bug.
## What a reviewer looks for

- `should-quarantine-flaky-tests-immediately`: known flaky tests still in the gating suite with no quarantine, fix or deletion
- `must-not-ignore-flaky-tests`: flaky tests left in place and rerun or skipped with nothing done about them
- `must-not-share-mutable-state`: module-level, class-level or global state that one test sets and another reads
- `must-not-depend-on-execution-order`: tests that pass only when another test runs first
- `must-not-make-real-network-calls-in-unit-tests`: unit tests that open real sockets or call real hosts instead of fakes or stubs
- `must-not-use-sleep-or-timing-assertions`: `sleep()` calls or assertions on elapsed time in tests
- `must-not-produce-filesystem-side-effects-in-unit-tests`: unit tests that write outside a temp directory or leave files after teardown
- `should-not-rely-on-system-clock`: tests that read the system clock instead of an injected time source
- `must-treat-intermittent-failure-as-p1`: an intermittently failing test with no P1 bug filed for it
- `must-not-share-mutable-state`: Review the test changes for every source of nondeterminism: tests MUST NOT share mutable state (each test arranges its own fixtures — flag class-level, module-level, or global mutable fields reused across tests);
- `must-not-depend-on-execution-order`: MUST NOT depend on execution order (no test relies on another having run first, no ordering-sensitive shared setup);
- `must-not-make-real-network-calls-in-unit-tests`: unit tests MUST NOT make real network calls (require fakes/stubs/mocks at the boundary);
- `must-not-use-sleep-or-timing-assertions`: MUST NOT use `sleep()` or timing-dependent assertions (require deterministic waits, callbacks, or condition polling instead of arbitrary delays);
## A complete review must establish

- `should-quarantine-flaky-tests-immediately`: every known flaky test has been quarantined, fixed or deleted, or the code says why not
- `must-not-ignore-flaky-tests`: no flaky test is ignored
- `must-not-share-mutable-state`: no test shares mutable state with another; each arranges its own
- `must-not-depend-on-execution-order`: no test depends on execution order
- `must-not-make-real-network-calls-in-unit-tests`: no unit test makes a real network call
- `must-not-use-sleep-or-timing-assertions`: no test uses `sleep()` or a timing-dependent assertion
- `must-not-produce-filesystem-side-effects-in-unit-tests`: no unit test leaves a filesystem side effect
- `should-not-rely-on-system-clock`: no test relies on the system clock rather than injected time, or the code says why
- `must-treat-intermittent-failure-as-p1`: every intermittently failing test is tracked as a P1 bug
- `must-not-use-sleep-or-timing-assertions`: No `sleep()` or timing/delay-based assertions in test bodies (deterministic waits, callbacks, or polling used instead);
- `must-not-make-real-network-calls-in-unit-tests`: no real network/HTTP calls in unit tests (boundaries faked or stubbed);
## A build must establish

- `should-quarantine-flaky-tests-immediately`: no test known to be flaky remains in the gating suite, or a note says why
- `must-not-ignore-flaky-tests`: each known flaky test is quarantined, fixed or deleted
- `must-not-share-mutable-state`: the suite passes with tests run in isolation and with shared mutable state absent
- `must-not-depend-on-execution-order`: the suite passes when run in a random or reversed order
- `must-not-make-real-network-calls-in-unit-tests`: the unit tests pass with network access disabled
- `must-not-use-sleep-or-timing-assertions`: the tests contain no `sleep()` call and no timing-dependent assertion
- `must-not-produce-filesystem-side-effects-in-unit-tests`: running the unit tests leaves no file outside temp directories
- `should-not-rely-on-system-clock`: time-dependent code under test takes time as an injected dependency, or a note says why not
- `must-treat-intermittent-failure-as-p1`: each intermittently failing test has an open P1 bug
## References

References:

- [Martin Fowler: Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html)
- [Google Testing Blog: Flaky Tests](https://testing.googleblog.com/)
## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.1 | 2026-11-19 | Mike Fullerton | Devteam's review text moved in (R7) |
| 1.1.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.3 | 2026-11-19 | Mike Fullerton | Fold guidelines/reviewing/testing/flaky-test-prevention into this topic (identical text); links to it redirected here |
| 1.0.2 | 2026-04-09 | Mike Fullerton | Add trigger tags |
| 1.0.1 | 2026-04-09 | Mike Fullerton | Reorganize into use-case directory |
| 1.0.0 | 2026-03-27 | Mike Fullerton | Initial creation |
