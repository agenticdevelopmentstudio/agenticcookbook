---
id: e5af9ba5-f484-40c3-9738-470090f5241c
title: "Properties of Good Tests"
type: guideline
version: 1.1.0
status: accepted
language: en
created: 2026-03-27
modified: 2026-11-19
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "From Kent Beck's Test Desiderata, good tests are isolated, composable, deterministic, fast, writable, readable, behavioral, structure-insensitive, and automated."
platforms: []
tags:
  - properties-of-good-tests
  - testing
depends-on: []
related: []
references: []
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - writing-tests
  - code-review
---

# Properties of Good Tests

Good tests have the twelve properties of Kent Beck's Test Desiderata.
## Rules

- **must-be-isolated**: Tests are **Isolated** — tests MUST NOT share mutable state or depend on execution order.
- **must-be-composable**: Tests are **Composable** — tests MUST be runnable in any subset and any order.
- **must-be-deterministic**: Tests are **Deterministic** — tests MUST produce the same result every time, no flakiness.
- **should-be-fast**: Tests SHOULD be **Fast** — milliseconds per unit test, seconds per integration test.
- **should-be-writable**: Tests SHOULD be **Writable** — easy to author, low ceremony.
- **should-be-readable**: Tests SHOULD be **Readable** — a failing test tells you what broke and why.
- **should-be-behavioral**: Tests are **Behavioral** — tests SHOULD verify what the code does, not how it does it.
- **should-be-structure-insensitive**: Tests are **Structure-insensitive** — refactoring internals SHOULD NOT break tests.
- **should-be-automated**: Tests SHOULD be **Automated** — no manual steps, no human judgment needed.
- **should-be-specific**: Tests SHOULD be **Specific** — a failure points to exactly one cause.
- **should-be-predictive**: Tests SHOULD be **Predictive** — passing tests mean the code works in production.
- **should-be-inspiring**: Tests SHOULD be **Inspiring** — confidence to refactor and ship.
## What a reviewer looks for

- `must-be-isolated`: shared mutable state between tests, or a test that relies on another having run first
- `must-be-composable`: a test that fails when run alone, in a subset, or in a different order
- `must-be-deterministic`: a test whose result varies between runs
- `should-be-fast`: a unit test taking more than milliseconds, or an integration test more than seconds
- `should-be-writable`: heavy setup ceremony that makes a test hard to author
- `should-be-readable`: a failure message that does not say what broke and why
- `should-be-behavioral`: assertions on how the code does its work rather than what it does
- `should-be-structure-insensitive`: tests coupled to internals, which break on a refactor that keeps behavior
- `should-be-automated`: a test needing a manual step or a human judgment
- `should-be-specific`: a test whose failure could have several causes
- `should-be-predictive`: passing tests that do not exercise what runs in production
- `should-be-inspiring`: a suite too weak or brittle to give confidence to refactor and ship
## A complete review must establish

- `must-be-isolated`: no test shares mutable state or depends on execution order
- `must-be-composable`: every test can run in any subset and any order
- `must-be-deterministic`: every test produces the same result every time
- `should-be-fast`: unit tests run in milliseconds and integration tests in seconds, or the code says why not
- `should-be-writable`: tests are easy to author with low ceremony, or the code says why not
- `should-be-readable`: a failing test tells you what broke and why, or the code says why not
- `should-be-behavioral`: tests verify what the code does, not how, or the code says why not
- `should-be-structure-insensitive`: refactoring internals does not break the tests, or the code says why
- `should-be-automated`: tests need no manual step or human judgment, or the code says why
- `should-be-specific`: each failure points to exactly one cause, or the code says why not
- `should-be-predictive`: passing tests mean the code works in production, or the code says why not
- `should-be-inspiring`: the suite gives confidence to refactor and ship, or the code says why not
## A build must establish

- `must-be-isolated`: the suite passes when run in a randomized order
- `must-be-composable`: a subset of the tests, run alone, passes
- `must-be-deterministic`: repeated runs of the suite give the same result
- `should-be-fast`: test timings show milliseconds per unit test and seconds per integration test, or a note says why not
- `should-be-writable`: tests need little setup to author, or a note says why not
- `should-be-readable`: each failure output names what broke and why, or a note says why not
- `should-be-behavioral`: tests assert outcomes, not implementation steps, or a note says why not
- `should-be-structure-insensitive`: tests pass unchanged after a behavior-preserving refactor, or a note says why
- `should-be-automated`: the suite runs from one command with no manual step, or a note says why
- `should-be-specific`: each test asserts a single cause of failure, or a note says why not
- `should-be-predictive`: tests exercise the code paths that run in production, or a note says why not
- `should-be-inspiring`: the suite is trusted as a gate for refactor and ship, or a note says why not
## Rationale

- `must-be-isolated`, `must-be-composable`, `must-be-deterministic`, `should-be-fast`, `should-be-writable`, `should-be-readable`, `should-be-behavioral`, `should-be-structure-insensitive`, `should-be-automated`, `should-be-specific`, `should-be-predictive`, `should-be-inspiring`: These are the properties good tests should have, from Kent Beck's Test Desiderata.
## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.3 | 2026-10-04 | Mike Fullerton | Complete the summary, which was cut off |
| 1.0.2 | 2026-04-09 | Mike Fullerton | Add trigger tags |
| 1.0.1 | 2026-04-09 | Mike Fullerton | Reorganize into use-case directory |
| 1.0.0 | 2026-03-27 | Mike Fullerton | Initial creation |
