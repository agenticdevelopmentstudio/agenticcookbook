# Research brief: properties-of-good-tests

- **Area:** `testing/test-quality`
- **Topic:** `properties-of-good-tests` (existing topic, research-exempt, never researched; this is a whole-topic research run: every rule it holds now is verified, and every rule of the copy folded into it)
- **Artifact:** `cookbook/guidelines/testing/properties-of-good-tests`
- **Copy folded into it:** `cookbook/guidelines/cookbook/testing/properties-of-good-tests` (with `cookr fold`; its rules are carried into this topic at the strength this research gives them)
- **Base commit:** `d5563d9128a9b645232fb583634cc7cb4f6362b1` (`base.txt`)
- **Research type:** Technology / software (intent Do; domain automated test design; method test-framework documentation, the method owner's published desiderata, practitioner sources).
- **Research bar:** Technology / software, no escalation (owner approval 2026-12-07, Owner question 1).

## The topic

The properties that make an automated test good (Kent Beck's Test Desiderata and the comparable lists: the
Google *Software Engineering at Google* chapters on unit testing, Meszaros's *xUnit Test Patterns*, the FIRST
acronym, Khorikov's four pillars), how strongly each is required, how a reviewer weighs two properties that
conflict, which of them a build or test runner can check, and which of them hold for a test vector: a
specification of inputs and expected outcomes, written in a cookbook ingredient or recipe, that a code
generator turns into tests.

The cookbook states general practice for any team that writes tests. No claim, finding, rule name or new rule
carries a team's words: no team or specialist names, no team-specific setting.

**Not this topic's:**

- How to prevent flaky tests (waits, clocks, randomness, network and filesystem access in unit tests, flaky
  detection) is the sibling topic `cookbook/guidelines/testing/flaky-test-prevention`'s. The isolation and
  ordering provision is homed **here** (owner approval, Owner question 4): flaky-test-prevention's
  `must-not-share-mutable-state` and `must-not-depend-on-execution-order` state the same provision and will
  link this topic. So this research covers isolation and order-independence fully.
- Handling a flaky test once found (quarantine, ownership, priority) is `cookbook/guidelines/testing/flaky-test-quarantine`'s.
- Unit-test structure (arrange-act-assert, naming, one assertion concept, public API) is
  `cookbook/guidelines/implementing/testing/unit-test-patterns`'s (`must-be-independent`,
  `should-target-public-api`, `must-have-one-assertion-concept`); those rules restate Isolated,
  Behavioral/Structure-insensitive and Specific. Recorded as an overlap; not researched here, cited where the
  findings touch it.
- How test vectors are laid out in an artifact is `cookbook/guidelines/cookbook/testing/test-vector-patterns`'s
  (`must-test-one-behavioral-concept`, `should-target-public-api`), which overlaps the copy's
  `should-target-one-behavior-per-vector` and `should-verify-behavior-not-internals`. Recorded as an overlap.
- The e2e forms of these properties are `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring`'s. Its
  research supports at SHOULD "An E2E spec SHOULD be deterministic" (`write-deterministic-specs`), "Each E2E
  test SHOULD run independently of every other test and still pass" (`e2e-isolate-test-state`) and "Tests
  SHOULD NOT share test data" (`e2e-no-shared-test-data`) (its review finding R1.7/R1.3). Those claims are
  **inputs** to weigh, never evidence borrowed from that topic: find and fetch the sources yourself.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the platforms are the test-framework and runtime owners: JUnit 5 (Java), pytest (Python),
XCTest and Swift Testing (Apple), Jest and Vitest (JavaScript/TypeScript, web), Go's `testing` package,
.NET's unit-testing best practices (Microsoft Learn), and Android's testing guides. Windows has no test
guidance of its own beyond .NET's; if none bears on a question, say so in one line.

## Research questions (from the area plan, verbatim)

1. Best practice: what properties should an automated test have, and which of them do the sources state as requirements and which as recommendations?
2. Known solutions: how do Kent Beck's Test Desiderata, the Google Software Engineering book's chapters on unit testing, Meszaros's xUnit Test Patterns, the FIRST acronym and Khorikov's four pillars of a good unit test compare on the properties they name and the weight they give each?
3. Platform guidelines: what do the test-framework owners (JUnit 5, pytest, XCTest and Swift Testing, Jest and Vitest, Go's testing package, .NET's test guidance) say about test independence, ordering, determinism, speed and naming, and which of those properties their runners enforce?
4. The expert's view: what do test engineers say teams get wrong about test quality (tests coupled to implementation, slow suites, tests that pass and predict nothing, over-mocked tests), and what to do instead?
5. **Strength of each test property**: for each of the twelve desiderata, find whether the sources mandate it or recommend it, and state the strength each rule takes; for Isolated, Composable and Deterministic, weigh R1.7's finding that the e2e sources support SHOULD.
6. **Test-vector properties**: find whether the properties hold for a test specification (a table of inputs and expected outcomes that a code generator turns into tests) as they hold for a test, and state which apply to a test vector, which apply only to the generated code, and at what strength; the folded copy's six rules are quoted verbatim in the brief.
7. **Property trade-offs**: find how Beck and others describe the trade-offs between properties, and state how a reviewer weighs two properties that conflict.
8. **Property checks a build can run**: find which properties the test runners can check (randomized order, a run of a subset, repeated runs, timing reports), and state what a build checks for each property it can check.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (the method owner's own text, such as Beck's Test Desiderata
  pages and posts; the test-framework owners' documentation; published books' own text where fetchable) come
  before secondary ones (practitioner articles); use a secondary source only for what no primary source
  covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Verify every rule listed below. Each is quoted **verbatim** from its file at the cookbook base commit
  `d5563d9128a9b645232fb583634cc7cb4f6362b1`. Each rule is a claim to check, never a source. Never restate or
  summarize a rule. The artifacts' other parts (review focus, review bar, build bar, rationale) restate these
  rules by name and hold no rule of their own, except as noted under each rule.
- **Strength is the point of this run** (contract criterion: each rule holds at the strength its research
  supports, `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, `strength-follows-evidence`).
  A MUST is `supported` only by a source that requires the practice, not one that recommends it or lists it as
  a desirable property. Beck presents the desiderata as properties that trade off, not as requirements: weigh
  that directly.
- Settle every verdict by `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, in order: rule 2
  (strength), rule 4 (a value no source fixes, such as "milliseconds per unit test": a `slot` verdict naming
  the kebab-case slot and the rule's `-prior` claim), then a real split only when all three of its conditions
  hold.
- A rule the research does not support at its stated strength, or leaves to a slot, is recorded as its own
  `<rule-name>-prior` claim, `source_type` `prior cookbook text`, its one citation `title`
  `properties-of-good-tests (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`,
  `date` `n.d.`, `url` `git:d5563d9128a9b645232fb583634cc7cb4f6362b1:<the rule's file below>`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (5 to 8) owes at least one `new` verdict, unless a listed rule already covers it: trade-offs
  (7) and build checks (8) are covered by no rule today.
- `open_questions` holds exactly the `split` verdicts' questions, one each, and nothing else.

## The rules to verify

### From `cookbook/guidelines/testing/properties-of-good-tests/rules.md` (the survivor)

1. **must-be-isolated** (MUST NOT): "Tests are **Isolated** — tests MUST NOT share mutable state or depend on execution order."
2. **must-be-composable** (MUST): "Tests are **Composable** — tests MUST be runnable in any subset and any order."
3. **must-be-deterministic** (MUST): "Tests are **Deterministic** — tests MUST produce the same result every time, no flakiness."
4. **should-be-fast** (SHOULD): "Tests SHOULD be **Fast** — milliseconds per unit test, seconds per integration test." (carries a value: "milliseconds per unit test, seconds per integration test")
5. **should-be-writable** (SHOULD): "Tests SHOULD be **Writable** — easy to author, low ceremony."
6. **should-be-readable** (SHOULD): "Tests SHOULD be **Readable** — a failing test tells you what broke and why."
7. **should-be-behavioral** (SHOULD): "Tests are **Behavioral** — tests SHOULD verify what the code does, not how it does it."
8. **should-be-structure-insensitive** (SHOULD NOT): "Tests are **Structure-insensitive** — refactoring internals SHOULD NOT break tests."
9. **should-be-automated** (SHOULD): "Tests SHOULD be **Automated** — no manual steps, no human judgment needed."
10. **should-be-specific** (SHOULD): "Tests SHOULD be **Specific** — a failure points to exactly one cause."
11. **should-be-predictive** (SHOULD): "Tests SHOULD be **Predictive** — passing tests mean the code works in production."
12. **should-be-inspiring** (SHOULD): "Tests SHOULD be **Inspiring** — confidence to refactor and ship."

The survivor's build bar (`a-build-must-establish.md`) checks three of these by tool, verbatim: "`must-be-isolated`:
the suite passes when run in a randomized order", "`must-be-composable`: a subset of the tests, run alone,
passes", "`must-be-deterministic`: repeated runs of the suite give the same result". These are research
question 8's subject.

### From `cookbook/guidelines/cookbook/testing/properties-of-good-tests/rules.md` (the copy, folded in)

13. **must-isolate-test-vectors** (MUST): "**Isolated** — each test vector MUST be independent; no shared mutable state or ordering dependency between vectors"
14. **must-make-expected-results-deterministic** (MUST): "**Deterministic** — the expected result MUST be unambiguous; the same input always produces the same output"
15. **should-verify-behavior-not-internals** (SHOULD): "**Behavioral** — test vectors SHOULD verify what the component does, not how it does it internally"
16. **should-target-one-behavior-per-vector** (SHOULD): "**Specific** — each vector SHOULD target one behavior or edge case; a failure points to exactly one cause"
17. **must-make-vectors-readable** (MUST): "**Readable** — a test vector MUST clearly communicate what it tests and what the expected outcome is"
18. **should-make-vector-set-predictive** (SHOULD): "**Predictive** — the set of test vectors SHOULD be sufficient to catch real bugs; if all vectors pass, the implementation is likely correct"

### From `cookbook/guidelines/cookbook/testing/properties-of-good-tests/less-relevant-for-cookbook-authoring.md` (the copy, folded in)

19. **remaining-desiderata-apply-to-generated-code** (no RFC keyword): "The remaining Beck desiderata (fast, composable, writable, automated, structure-insensitive, inspiring) apply to the generated test code, not to the test vector specifications in cookbook artifacts. They are covered by the implementing and testing use cases."

The copy's intro also says, verbatim: "When writing test vectors in cookbook artifacts (ingredients and recipes),
each test vector should exhibit these properties — adapted from Kent Beck's Test Desiderata." It names the
scope of rules 13 to 18; research question 6 settles it.
