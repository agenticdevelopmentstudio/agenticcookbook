# Write brief: properties-of-good-tests

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/properties-of-good-tests (existing topic, its current text in docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/properties-of-good-tests/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- must-be-isolated: contradicted (claims: must-be-isolated-prior, first-no-order-dependency, junit-unit-tests-not-order-dependent, google-hermetic-order, fowler-keep-tests-isolated, beck-isolated-order-independent, beck-unit-tests-isolated-fixtures, beck-isolation-defines-unit-test, dotnet-isolated, swift-testing-parallel-default, swift-testing-shared-state-unreliable, pytest-flaky-not-isolated, pytest-xdist-ordering, fowler-isolation-cause-nondeterminism)
- must-be-composable: contradicted (claims: must-be-composable-prior, first-same-in-suite-or-alone, junit-unit-tests-not-order-dependent, beck-composable-definition, go-run, jest-testnamepattern)
- must-be-deterministic: contradicted (claims: must-be-deterministic-prior, beck-deterministic, dotnet-repeatable, google-speed-and-determinism, google-flakiness-erodes-value, fowler-nondeterministic-useless, first-repeatable, beck-unit-tests-deterministic-inject-clock, bazel-hermetic-reproducible)
- should-be-fast: slot (claims: should-be-fast-prior, beck-fast, google-slow-suite-less-run, first-fast, dotnet-fast-milliseconds, bazel-large-timeout, google-small-tests-single-process)
- should-be-writable: supported (claims: beck-writable, dotnet-timely)
- should-be-readable: supported (claims: beck-readable, dotnet-readability-important, google-test-body-complete, google-clear-failure-messages, go-useful-test-failures, dotnet-test-name-locates-failure, xctest-name-identifies-failure)
- should-be-behavioral: supported (claims: beck-behavioral, google-test-per-behavior, google-test-state-not-interactions)
- should-be-structure-insensitive: supported (claims: beck-structure-insensitive, google-unchanging-tests, google-test-via-public-api, dotnet-test-public-method, khorikov-refactoring-resilience-key, khorikov-false-alarm, khorikov-mocks-brittle, khorikov-private-methods-antipattern, fowler-mockist-coupling, beck-mocking-structure-sensitive)
- should-be-automated: supported (claims: beck-automated, dotnet-self-checking, first-self-validating, google-beyonce-rule)
- should-be-specific: supported (claims: beck-specific, first-isolate-failures, dotnet-single-act)
- should-be-predictive: supported (claims: beck-predictive, khorikov-four-pillars)
- should-be-inspiring: supported (claims: beck-inspiring, beck-inspiring-unit-suite, google-flakes-lose-trust, dotnet-untrusted-tests-no-value)
- must-isolate-test-vectors: contradicted (claims: must-isolate-test-vectors-prior, go-table-entry-complete, pytest-parametrize-sets, pytest-parametrize-one-pair-fails)
- must-make-expected-results-deterministic: contradicted (claims: must-make-expected-results-deterministic-prior, cucumber-observable-outcome, go-table-entry-complete, beck-deterministic)
- should-verify-behavior-not-internals: supported (claims: cucumber-behaviour-not-implementation, cucumber-intent-survives-implementation, google-test-per-behavior)
- should-target-one-behavior-per-vector: supported (claims: cucumber-concrete-example, pytest-parametrize-one-pair-fails, go-table-obvious-failure)
- must-make-vectors-readable: contradicted (claims: must-make-vectors-readable-prior, cucumber-declarative-living-doc, go-table-obvious-failure, xctest-name-identifies-failure)
- should-make-vector-set-predictive: supported (claims: beck-predictive, pitest-mutation-quality)
- remaining-desiderata-apply-to-generated-code: contradicted (claims: remaining-desiderata-apply-to-generated-code-prior, cucumber-intent-survives-implementation, cucumber-3-5-steps)
- weigh-conflicting-properties-by-test-purpose: new (claims: beck-properties-trade-off, beck-properties-as-sliders, beck-composability-resolves-conflict, beck-unit-tests-low-predictive, android-small-fast-fidelity)
- check-order-independence-with-shuffled-runs: new (claims: go-shuffle, jest-randomize, vitest-shuffle-dependency, junit-random-class-order-for-dependencies, junit-default-order-nonobvious, pytest-randomize-plugins, pytest-randomly-reduces-dependencies)
- check-composability-with-subset-runs: new (claims: go-run, jest-testnamepattern, first-same-in-suite-or-alone)
- check-determinism-with-repeated-runs: new (claims: xcode-run-repeatedly, go-count)
- reproduce-shuffled-runs-from-seed: new (claims: junit-random-orderer-seed, jest-randomize)
- keep-logic-out-of-tests: new (claims: google-straight-line-tests, dotnet-no-logic-in-tests)
- do-not-equate-coverage-with-predictiveness: new (claims: dotnet-coverage-not-quality, pitest-coverage-not-enough, khorikov-assertion-free)

Second-check corrections, refuted (criteria 3 applies to these claims):
- swift-testing-parallel-default: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST
- pytest-flaky-not-isolated: refuted (quote-found yes, supports-claim partly); trust 82 -> 62; a rule citing it cannot carry MUST
- first-fast: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **must-be-isolated** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: FIRST states, as a must, that tests have no dependency on the order they run in. (Agile in a Flash; claim `first-no-order-dependency`)
  - from: JUnit says true unit tests typically should not rely on the order in which they run. (JUnit; claim `junit-unit-tests-not-order-dependent`)
  - from: Tests should strive to be hermetic and assume as little as possible about their environment, including the order tests run in. (O'Reilly Media / abseil.io; claim `google-hermetic-order`)
  - from: Keep tests isolated so that running one test does not affect any other. (martinfowler.com; claim `fowler-keep-tests-isolated`)
  - from: Beck's Isolated property: a test's result does not depend on the order in which tests run. (testdesiderata.com; claim `beck-isolated-order-independent`)
  - from: Unit tests are isolated from each other by building their own fixtures from scratch each time. (Software Design: Tidy First? (newsletter.kentbeck.com); claim `beck-unit-tests-isolated-fixtures`)
  - from: Beck treats isolation as what makes a test a unit test, while saying non-isolated tests can still be useful. (Software Design: Tidy First? (newsletter.kentbeck.com); claim `beck-isolation-defines-unit-test`)
  - from: Microsoft defines an isolated unit test as standalone, runnable in isolation, with no dependencies on outside factors. (Microsoft Learn; claim `dotnet-isolated`)
  - from: Swift Testing runs tests in parallel by default, so tests that share state are exposed by the runner itself. (Apple Developer Documentation; claim `swift-testing-parallel-default`)
  - from: Apple warns that tests using shared state such as global variables can give unreliable outcomes when run in parallel. (Apple Developer Documentation; claim `swift-testing-shared-state-unreliable`)
  - from: pytest names an insufficiently isolated test environment as the root cause of flaky tests. (pytest documentation; claim `pytest-flaky-not-isolated`)
  - from: A test that fails only when run in parallel can indicate it relies on test ordering. (pytest documentation; claim `pytest-xdist-ordering`)
  - from: Lack of isolation is a common cause of non-deterministic tests. (martinfowler.com; claim `fowler-isolation-cause-nondeterminism`)
- **must-be-composable** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A test should pass or fail the same way whether run in its suite or on its own. (Agile in a Flash; claim `first-same-in-suite-or-alone`)
  - from: JUnit says true unit tests typically should not rely on the order in which they run. (JUnit; claim `junit-unit-tests-not-order-dependent`)
  - from: Beck's Composable property means testing different dimensions of variability separately and combining the results, not running tests in any subset or order. (testdesiderata.com; claim `beck-composable-definition`)
  - from: go test -run runs only the tests matching a regular expression, a subset run. (pkg.go.dev; claim `go-run`)
  - from: Jest's --testNamePattern runs only the tests whose names match a pattern, a subset run. (Jest; claim `jest-testnamepattern`)
- **must-be-deterministic** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Beck's Deterministic property: if nothing changes, a test's result should not change. (testdesiderata.com; claim `beck-deterministic`)
  - from: Microsoft's Repeatable characteristic: a unit test returns the same result when nothing changes between runs. (Microsoft Learn; claim `dotnet-repeatable`)
  - from: Google ranks speed and determinism as the most important qualities of a test suite. (O'Reilly Media / abseil.io; claim `google-speed-and-determinism`)
  - from: As flakiness approaches one per cent, tests begin to lose their value. (O'Reilly Media / abseil.io; claim `google-flakiness-erodes-value`)
  - from: Once a team starts ignoring a test's failures, the test is useless. (martinfowler.com; claim `fowler-nondeterministic-useless`)
  - from: FIRST's Repeatable: tests can be run again and again without intervention. (Agile in a Flash; claim `first-repeatable`)
  - from: To keep unit tests deterministic, code that uses a clock or random numbers should receive those values from its tests. (Software Design: Tidy First? (newsletter.kentbeck.com); claim `beck-unit-tests-deterministic-inject-clock`)
  - from: Tests that are not hermetic do not give reproducible results. (Bazel; claim `bazel-hermetic-reproducible`)
- **must-isolate-test-vectors** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: In a table-driven test each table entry is a complete test case with inputs and expected results. (go.dev; claim `go-table-entry-complete`)
  - from: pytest's parametrize defines multiple sets of arguments for one test function, a table of inputs and expected results. (pytest documentation; claim `pytest-parametrize-sets`)
  - from: Each parameter set runs and is reported as its own test, so one failing input/output pair fails alone. (pytest documentation; claim `pytest-parametrize-one-pair-fails`)
- **must-make-expected-results-deterministic** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A specification's expected outcome should be an observable output. (cucumber.io; claim `cucumber-observable-outcome`)
  - from: In a table-driven test each table entry is a complete test case with inputs and expected results. (go.dev; claim `go-table-entry-complete`)
  - from: Beck's Deterministic property: if nothing changes, a test's result should not change. (testdesiderata.com; claim `beck-deterministic`)
- **must-make-vectors-readable** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Declarative specifications read better as living documentation. (cucumber.io; claim `cucumber-declarative-living-doc`)
  - from: A well-formed table-driven test makes it immediately obvious which case failed and why. (go.dev; claim `go-table-obvious-failure`)
  - from: Apple advises naming each test method so it is clear what it tests, to help identify failing tests. (Apple Developer Documentation; claim `xctest-name-identifies-failure`)
- **remaining-desiderata-apply-to-generated-code** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A declarative specification keeps its intent when the implementation changes, so structure-insensitivity applies to the specification itself. (cucumber.io; claim `cucumber-intent-survives-implementation`)
  - from: Gherkin recommends 3 to 5 steps per example so it keeps its expressive power, a writability property of the specification itself. (cucumber.io; claim `cucumber-3-5-steps`)

## Leave out

none

## Slots

- **should-be-fast** (slot `test-speed-budget`): declare `test-speed-budget` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Beck's Fast property: tests should run quickly; it fixes no figure. (testdesiderata.com; claim `beck-fast`)
  - from: A slower test suite is run less often and gives less benefit. (O'Reilly Media / abseil.io; claim `google-slow-suite-less-run`)
  - from: FIRST's Fast: tests so fast that running them needs no thought; it fixes no figure. (Agile in a Flash; claim `first-fast`)
  - from: Microsoft's .NET guidance says unit tests should take little time to run, and names milliseconds. (Microsoft Learn; claim `dotnet-fast-milliseconds`)
  - from: Bazel sizes tests and gives each size a default timeout (small 60 s, medium 300 s, large 900 s), far from a millisecond budget. (Bazel; claim `bazel-large-timeout`)
  - from: Google sizes tests by how they run, not by a time figure: small tests must run in a single process. (O'Reilly Media / abseil.io; claim `google-small-tests-single-process`)
  - the old value, which returns as the team's setting: "Tests SHOULD be **Fast** — milliseconds per unit test, seconds per integration test."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## From e2e-test-authoring's review

- R1.3: Sibling topics, routed by the orchestrator and not this topic's to fix (criterion 7; cookbook-compliance `must-not-contradict-applicable-guidelines`, cross-recipe-consistency). This guideline's research supports only SHOULD for the E2E forms of isolation, determinism and fixing flaky tests: `write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`. Two siblings state the same practices as MUST or MUST NOT with no research citation:
    - `adc.guideline.testing.properties-of-good-tests` (e5af9ba5-f484-40c3-9738-470090f5241c): `must-be-isolated`, `must-be-composable`, `must-be-deterministic`.
    - `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379): `must-not-share-mutable-state`, `must-not-depend-on-execution-order`, `must-not-ignore-flaky-tests`, `must-treat-intermittent-failure-as-p1`.
    A spec can depart from this guideline's SHOULD as permitted and still break the sibling's MUST. This guideline's rationale already discloses the gap. Fix, in those siblings: re-check those rules' strength against research when they are grown under `/grow-cookbook`.
