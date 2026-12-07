# Routing: flaky-test-prevention

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **must-not-ignore-flaky-tests** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Ignoring a flaky test's failures is dangerous: the failure may be a real fault, and an ignored test has lost its value. (martinfowler.com; Google Testing Blog; Microsoft Research (ISSTA 2019); claim `ignoring-flaky-tests-misses-real-bugs`)
  - from: Flaky tests should not simply be removed or disabled: in Luo et al. 24% of fixes changed the code under test and 94% of those fixed a real bug; pytest calls a permanent non-strict xfail dangerous. (ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); pytest documentation; claim `do-not-simply-disable-flaky-tests`)
  - from: Android accepts retry mechanisms for big tests to keep developers productive, but says flaky tests should always be tracked and fixed. (Google (developer.android.com); claim `retry-big-tests-but-fix`)
- **must-not-share-mutable-state** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Tests should be isolated so that one test's execution does not affect another's, with no dependence on outside factors such as a shared database or file system. (martinfowler.com; Google (abseil.io); Microsoft Learn; claim `tests-isolated-from-each-other`)
  - from: Order-dependent flaky tests arise from shared state not properly set up or cleaned, and most (74% in Luo et al.) are fixed by cleaning that shared state between tests. (ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); claim `clean-shared-state-fixes-order-dependence`)
  - from: Framework owners say tests that share mutable global state are flaky when run in parallel: pytest says such tests typically cannot run in parallel, and JUnit gives @ResourceLock to keep conflicting tests apart. (pytest documentation; JUnit User Guide; claim `parallel-runs-expose-shared-state`)
- **must-not-depend-on-execution-order** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: JUnit orders tests by a deterministic but intentionally nonobvious algorithm and says true unit tests typically should not rely on execution order. (JUnit User Guide; claim `tests-should-not-rely-on-order`)
  - from: Tests should be isolated so that one test's execution does not affect another's, with no dependence on outside factors such as a shared database or file system. (martinfowler.com; Google (abseil.io); Microsoft Learn; claim `tests-isolated-from-each-other`)
  - from: Order dependency is a major share of flaky tests: 50.5% of iDFlakies' 422 Java flaky tests and 59% of 7,571 flaky tests in 22,352 Python projects. (NSF Public Access Repository (IEEE ICST 2019); arXiv (IEEE ICST 2021); claim `order-dependency-share`)
- **must-not-make-real-network-calls-in-unit-tests** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Microsoft's .NET guidance tells unit-test authors to try not to depend on infrastructure, which makes tests slow and brittle and belongs in integration tests. (Microsoft Learn; claim `unit-tests-avoid-infrastructure`)
  - from: Google's test-size scheme forbids small tests to sleep or to access the network or disk, requiring test doubles instead, and forbids medium tests network calls beyond localhost. (Google (abseil.io); claim `small-tests-no-sleep-network-disk`)
  - from: Google separates a test's size (the resources it uses, which carries the network and disk limits) from its scope (how much code it validates, where 'unit test' means narrow scope), so the no-network limit attaches to small tests, not to unit tests by name. (Google (abseil.io); claim `unit-scope-differs-from-test-size`)
  - from: To keep tests that touch remote services deterministic, use a test double that mimics the remote service, checked against the real one by separate contract tests. (martinfowler.com; claim `test-double-for-remote-services`)
  - from: Bazel can block a test's external network access in its sandbox, allowing only localhost. (Bazel Documentation; claim `bazel-block-network`)
  - from: Beyond the top three, Luo et al. report resource leaks, network, time, I/O and randomness as root causes of flaky tests. (ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); claim `luo-other-causes`)
- **must-not-produce-filesystem-side-effects-in-unit-tests** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Test frameworks provide per-test temporary directories that they create and clean up: JUnit's @TempDir and pytest's tmp_path. (JUnit User Guide; pytest documentation; claim `framework-temp-directories`)
  - from: Tests should be isolated so that one test's execution does not affect another's, with no dependence on outside factors such as a shared database or file system. (martinfowler.com; Google (abseil.io); Microsoft Learn; claim `tests-isolated-from-each-other`)
  - from: Microsoft's .NET guidance tells unit-test authors to try not to depend on infrastructure, which makes tests slow and brittle and belongs in integration tests. (Microsoft Learn; claim `unit-tests-avoid-infrastructure`)
  - from: Google's test-size scheme forbids small tests to sleep or to access the network or disk, requiring test doubles instead, and forbids medium tests network calls beyond localhost. (Google (abseil.io); claim `small-tests-no-sleep-network-disk`)
  - from: Beyond the top three, Luo et al. report resource leaks, network, time, I/O and randomness as root causes of flaky tests. (ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); claim `luo-other-causes`)
- **must-not-use-sleep-or-timing-assertions** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A practitioner expert forbids bare sleeps to wait for asynchronous responses; a test waits by callback or polling. (martinfowler.com; claim `never-bare-sleep-for-async`)
  - from: Google's test-size scheme forbids small tests to sleep or to access the network or disk, requiring test doubles instead, and forbids medium tests network calls beyond localhost. (Google (abseil.io); claim `small-tests-no-sleep-network-disk`)
  - from: Android tells test authors to avoid arbitrary sleeps, which slow tests and do not remove flakiness, and to synchronise with idling resources or wait-until conditions instead. (Google (developer.android.com); claim `avoid-sleep-wait-on-conditions`)
  - from: Espresso's idling resources replace Thread.sleep and retry loops, which Android calls bad workarounds that still fail on slower devices. (Google (developer.android.com); claim `espresso-idling-resources-not-sleep`)
  - from: In Luo et al.'s data, fixing an async-wait flaky test with a sleep only lowers the chance of failure, while a condition wait (waitFor) is the most efficient and effective fix. (ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); claim `sleep-fixes-only-lower-the-chance`)
  - from: pytest names overly strict assertions, including on timing, as a cause of flaky tests. (pytest documentation; claim `strict-timing-assertions-flaky`)
  - from: JavaScript and Go test tooling replace real timers with fake ones so a test controls the passage of time instead of waiting on it. (Jest documentation; Vitest documentation; The Go Blog; claim `fake-timers-control-time`)

## Leave out

none

## Slots

- **must-treat-intermittent-failure-as-p1** (slot `flaky-test-priority`): declare `flaky-test-priority` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The sources say a flaky test is to be fixed soon and that quarantine time should be limited, but none fixes a priority level; Fowler's examples of limits (eight tests, one week) are illustrations, not a standard. (martinfowler.com; Google (abseil.io); claim `fix-flaky-tests-soon-no-fixed-priority`)
  - from: A non-deterministic test is moved out of the gating suite into quarantine and then fixed quickly; Google's tooling quarantines a test automatically when its flakiness is too high and files a bug. (martinfowler.com; Google Testing Blog; claim `quarantine-then-fix-quickly`)
  - the old value, which returns as the team's setting: "If a test fails intermittently, it is broken. It MUST be treated as a P1 bug."
- **repeat-new-tests-before-merge** (slot `pre-merge-repeat-runs`): declare `pre-merge-repeat-runs` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Most flaky tests (78% in Luo et al.) are flaky from the first version written, so checking a test extensively when it is first added catches most flaky tests. (ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); claim `luo-flaky-from-first-version`)
  - from: Gruber et al. estimate that 95% confidence that a passing test is not flaky needs on average 170 reruns, more than the literature usually does; Luo et al. note that a few reruns may not reveal a rarely flaky test. (arXiv (IEEE ICST 2021); ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE 2014); claim `reruns-needed-for-confidence`)
  - from: Test runners can run each test many times to surface flakiness: go test -count, Bazel --runs_per_test (which can mark a target flaky when runs disagree), JUnit @RepeatedTest, and Xcode's fixed-iterations repetition, which Apple recommends to keep a suite reliable as new tests are introduced. (pkg.go.dev; Bazel Documentation; JUnit User Guide; Apple Developer; claim `repeat-run-tools`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
