# Research brief: flaky-test-prevention

- **Area:** `testing/test-quality`
- **Topic:** `flaky-test-prevention` (existing topic, research-exempt, never researched; this is a whole-topic research run: every rule it holds now is verified)
- **Artifact:** `cookbook/guidelines/testing/flaky-test-prevention`
- **Base commit:** `d5563d9128a9b645232fb583634cc7cb4f6362b1` (`base.txt`)
- **Research type:** Technology / software (intent Do; domain test nondeterminism; method published empirical studies of flaky tests, test-framework documentation, practitioner sources).
- **Research bar:** Technology / software, no escalation; each figure on how common a flakiness cause is takes the *Statistical* bar (owner approval 2026-12-07, Owner question 1).

## The topic

How tests are written so they do not become flaky: the causes of flakiness the published studies report (async
waits, concurrency, test-order dependency, resource leaks, network, time, randomness, platform) and how common
each is; how a test controls clocks, timers, waits and random values; where the boundary of a unit test lies
and how a test reaches a network, a filesystem or a database without becoming flaky; and how a new or changed
test is checked for flakiness before it lands (repeated runs, randomized order, parallel runs).

The cookbook states general practice for any team that writes tests. No claim, finding, rule name or new rule
carries a team's words: no team or specialist names, no team-specific setting.

**Not this topic's (owner approval 2026-12-07, Owner question 4):**

- **Isolation and order-independence** are homed in the sibling `cookbook/guidelines/testing/properties-of-good-tests`
  (`must-be-isolated`, `must-be-composable`), which this topic will link. This topic's
  `must-not-share-mutable-state` and `must-not-depend-on-execution-order` state the same provision: research
  them as causes of flakiness (how common order dependency and shared state are, how a tool detects them), and
  give their verdicts, knowing the rules will merge into the sibling's at the lower strength.
- **Handling a flaky test once found** (quarantine, never ignoring one, its priority, ownership) is homed in
  `cookbook/guidelines/testing/flaky-test-quarantine`, which this topic will link. That topic is
  research-exempt and outside this plan. Research question 9 still asks what the sources say about priority,
  so `should-quarantine-flaky-tests-immediately`, `must-not-ignore-flaky-tests` and
  `must-treat-intermittent-failure-as-p1` each get a verdict; the write stage leaves them to flaky-test-quarantine
  by linking it.
- How a unit test replaces a network or a database (fakes, stubs, wrapping dependencies) is
  `cookbook/guidelines/implementing/testing/test-doubles`'s (`should-prefer-fakes-over-mocks`,
  `should-wrap-external-dependencies`); per-test data is `cookbook/guidelines/implementing/testing/test-data`'s
  (`should-construct-what-each-test-needs`); nondeterminism in snapshots is
  `cookbook/guidelines/testing/snapshot-testing`'s; agent completion checks are
  `cookbook/guidelines/implementing/code-quality/verification-harness`'s (`must-be-deterministic`,
  `must-not-gate-on-flaky-checks`). Cited, not restated.
- The e2e forms of these practices are `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring`'s. Its
  research supports at SHOULD "An E2E spec SHOULD be deterministic" (`write-deterministic-specs`), "Each E2E
  test SHOULD run independently of every other test and still pass" (`e2e-isolate-test-state`), "Tests SHOULD
  NOT share test data" (`e2e-no-shared-test-data`) and "A flaky E2E test SHOULD be fixed, even where retries let
  the run pass" (`e2e-fix-flaky-tests`), and at MUST NOT "An E2E spec MUST NOT wait a fixed time, such as a
  sleep, a pause or a wait for a timeout, for the application to be ready" (`e2e-wait-on-conditions-not-time`)
  (its review finding R1.7/R1.3). Those claims are **inputs** to weigh, never evidence borrowed from that topic:
  find and fetch the sources yourself (Fowler's "Eradicating Non-Determinism in Tests" among them).

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the platforms are the test-framework, runtime and CI owners: JUnit 5, pytest and its
random-order and rerun plugins, Jest and Vitest (fake timers), Go's `testing` package (`-race`, `-count`,
`-shuffle`), Bazel (`--runs_per_test`, flaky attributes), Android's testing guides (Espresso idling resources,
flaky test guidance), Apple's XCTest (expectations, test repetition in Xcode), and .NET's test guidance. If a
platform owner publishes nothing on a question, say so in one line.

## Research questions (from the area plan, verbatim)

1. Best practice: how should tests be written so they do not become flaky, and which practices do the sources require rather than recommend?
2. Known solutions: how do the published studies of flaky tests (Luo et al. 2014 and the work that followed at Google, Microsoft and in open source) classify the causes of flakiness, and how do the fixes they report compare?
3. Platform guidelines: what do the test-framework and CI owners (JUnit, pytest and its random-order and rerun plugins, Jest, Go's `-race` and `-count`, Bazel's `--runs_per_test`, Android's and Apple's testing guides) say about waits, clocks, randomness, network and filesystem access in tests, and about detecting flaky tests?
4. The expert's view: what do test engineers say teams get wrong when fighting flakiness (fixed sleeps, retries as a cure, real services in unit tests, ignoring intermittent failures), and what to do instead?
5. **Flaky test root causes**: find the causes the published studies report and how common each is, and state the causes a test author guards against; each figure on how common a cause is takes the *Statistical* bar.
6. **Flaky time and randomness sources**: find how the sources tell a test to control clocks, timers, waits and random values, and state the rules for `sleep()`, timing assertions, injected time and seeded randomness at the strength the evidence gives each.
7. **Flaky external dependencies in unit tests**: find where the sources draw the boundary of a unit test, and state the rules on network, filesystem and other external access in unit tests, at the strength the evidence gives each.
8. **Flaky test detection before merge**: find how teams and tools check a new or changed test for flakiness before it lands, and state what a change's tests are run through before merge.
9. **Flaky test priority and ownership**: find what priority the sources give a flaky test once found, and state which rules this topic keeps and which belong to flaky-test-quarantine's handling lifecycle, linking that topic rather than restating it.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (the published studies themselves, such as Luo et al. FSE 2014 "An
  Empirical Analysis of Flaky Tests"; the test-framework and CI owners' documentation; Google's and Microsoft's
  own published accounts) come before secondary ones (practitioner articles); use a secondary source only for
  what no primary source covers, and say so in the claim's trust basis. Every figure on how common a cause is
  takes the *Statistical* bar: name the study, its sample, and quote the figure.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Verify every rule listed below. Each is quoted **verbatim** from its file at the cookbook base commit
  `d5563d9128a9b645232fb583634cc7cb4f6362b1`. Each rule is a claim to check, never a source. Never restate or
  summarize a rule. The artifact's other parts restate these rules by name; the review focus and review bar
  also hold text moved in from a team's review (version 1.1.1), quoted under the rule it restates.
- **Strength is the point of this run** (contract criterion: each rule holds at the strength its research
  supports, `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, `strength-follows-evidence`).
  A MUST or MUST NOT is `supported` only by a source that requires or forbids the practice, not one that
  recommends or advises against it.
- Settle every verdict by `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, in order: rule 2
  (strength), rule 4 (a value no source fixes, such as a priority level, a rerun count or a number of repeated
  runs before merge: a `slot` verdict naming the kebab-case slot and, for a rule that carried a value, its
  `-prior` claim), then a real split only when all three of its conditions hold.
- A rule the research does not support at its stated strength, or leaves to a slot, is recorded as its own
  `<rule-name>-prior` claim, `source_type` `prior cookbook text`, its one citation `title`
  `flaky-test-prevention (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`,
  `date` `n.d.`, `url` `git:d5563d9128a9b645232fb583634cc7cb4f6362b1:cookbook/guidelines/testing/flaky-test-prevention/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above (5 to 9) owes at least one `new` verdict, unless a listed rule already covers it: root causes
  (5), seeded randomness (6) and detection before merge (8) are covered by no rule today.
- `open_questions` holds exactly the `split` verdicts' questions, one each, and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/testing/flaky-test-prevention/rules.md` at
`d5563d9128a9b645232fb583634cc7cb4f6362b1`. The names are the artifact's own and are fixed from here on.

### Handling (homed in flaky-test-quarantine; verdicts still owed)

1. **should-quarantine-flaky-tests-immediately** (SHOULD): "Flaky tests SHOULD be quarantined immediately, then fixed or deleted."
2. **must-not-ignore-flaky-tests** (MUST NOT): "A flaky test MUST NOT be ignored (never ignore)."
3. **must-treat-intermittent-failure-as-p1** (MUST): "If a test fails intermittently, it is broken. It MUST be treated as a P1 bug." (carries a value: "P1")

### Isolation and order (homed in properties-of-good-tests; verdicts owed)

4. **must-not-share-mutable-state** (MUST NOT): "Tests MUST NOT share mutable state (each test arranges its own)"
   - Review focus, moved in from a team's review, verbatim: "Review the test changes for every source of nondeterminism: tests MUST NOT share mutable state (each test arranges its own fixtures — flag class-level, module-level, or global mutable fields reused across tests);"
5. **must-not-depend-on-execution-order** (MUST NOT): "Tests MUST NOT depend on execution order"
   - Review focus, moved in, verbatim: "MUST NOT depend on execution order (no test relies on another having run first, no ordering-sensitive shared setup);"

### External dependencies in unit tests

6. **must-not-make-real-network-calls-in-unit-tests** (MUST NOT): "Unit tests MUST NOT make real network calls (use fakes or stubs)"
   - Review focus, moved in, verbatim: "unit tests MUST NOT make real network calls (require fakes/stubs/mocks at the boundary);"
7. **must-not-produce-filesystem-side-effects-in-unit-tests** (MUST NOT): "Unit tests MUST NOT produce filesystem side effects (use temp directories, clean up in teardown)"

### Time and waiting

8. **must-not-use-sleep-or-timing-assertions** (MUST NOT): "Tests MUST NOT use `sleep()` or timing-dependent assertions — use deterministic waits or callbacks"
   - Review focus, moved in, verbatim: "MUST NOT use `sleep()` or timing-dependent assertions (require deterministic waits, callbacks, or condition polling instead of arbitrary delays);"
9. **should-not-rely-on-system-clock** (SHOULD NOT): "Tests SHOULD NOT rely on system clock — inject time as a dependency"

The artifact's intro holds one sentence with no RFC keyword, verbatim: "Flaky tests destroy confidence." Its
summary (meta) reads, verbatim: "Flaky tests destroy confidence. Quarantine them immediately — fix or delete,
never ignore." Neither is a rule of its own; research question 4 bears on the first.

The artifact's references list Martin Fowler's "Eradicating Non-Determinism in Tests"
(https://martinfowler.com/articles/nonDeterminism.html) and the Google Testing Blog's flaky-test posts
(https://testing.googleblog.com/). Fetch them as candidate sources; they are not evidence until fetched and quoted.
