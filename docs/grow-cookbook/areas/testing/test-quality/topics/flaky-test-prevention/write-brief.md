# Write brief: flaky-test-prevention

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/flaky-test-prevention (existing topic, its current text in docs/grow-cookbook/areas/testing/test-quality/topics/flaky-test-prevention/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/flaky-test-prevention/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/flaky-test-prevention/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/flaky-test-prevention/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/flaky-test-prevention/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/flaky-test-prevention/renames.json,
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
- should-quarantine-flaky-tests-immediately: supported (claims: quarantine-then-fix-quickly, delete-or-rewrite-flaky-test, quarantine-can-mask-bugs)
- must-not-ignore-flaky-tests: contradicted (claims: must-not-ignore-flaky-tests-prior, ignoring-flaky-tests-misses-real-bugs, do-not-simply-disable-flaky-tests, retry-big-tests-but-fix)
- must-treat-intermittent-failure-as-p1: slot (claims: fix-flaky-tests-soon-no-fixed-priority, quarantine-then-fix-quickly, must-treat-intermittent-failure-as-p1-prior)
- must-not-share-mutable-state: contradicted (claims: must-not-share-mutable-state-prior, tests-isolated-from-each-other, clean-shared-state-fixes-order-dependence, parallel-runs-expose-shared-state)
- must-not-depend-on-execution-order: contradicted (claims: must-not-depend-on-execution-order-prior, tests-should-not-rely-on-order, tests-isolated-from-each-other, order-dependency-share)
- must-not-make-real-network-calls-in-unit-tests: contradicted (claims: must-not-make-real-network-calls-in-unit-tests-prior, unit-tests-avoid-infrastructure, small-tests-no-sleep-network-disk, unit-scope-differs-from-test-size, test-double-for-remote-services, bazel-block-network, luo-other-causes)
- must-not-produce-filesystem-side-effects-in-unit-tests: contradicted (claims: must-not-produce-filesystem-side-effects-in-unit-tests-prior, framework-temp-directories, tests-isolated-from-each-other, unit-tests-avoid-infrastructure, small-tests-no-sleep-network-disk, luo-other-causes)
- must-not-use-sleep-or-timing-assertions: contradicted (claims: must-not-use-sleep-or-timing-assertions-prior, never-bare-sleep-for-async, small-tests-no-sleep-network-disk, avoid-sleep-wait-on-conditions, espresso-idling-resources-not-sleep, sleep-fixes-only-lower-the-chance, strict-timing-assertions-flaky, fake-timers-control-time)
- should-not-rely-on-system-clock: supported (claims: wrap-or-inject-the-clock, fixed-clock-for-tests, fake-timers-control-time, luo-other-causes)
- guard-against-reported-flakiness-causes: new (claims: luo-top-three-causes, luo-other-causes, order-dependency-share, google-flaky-rate-and-causes, fowler-common-causes)
- seed-random-values-reproducibly: new (claims: seed-randomness-reproducibly, random-order-with-reported-seed, luo-other-causes)
- repeat-new-tests-before-merge: slot (claims: luo-flaky-from-first-version, reruns-needed-for-confidence, repeat-run-tools)
- run-tests-in-random-order: new (claims: random-order-exposes-dependencies, random-order-with-reported-seed, order-dependency-share)
- run-concurrent-tests-under-race-detector: new (claims: run-tests-under-race-detector, luo-top-three-causes)
- retries-do-not-fix-flakiness: new (claims: retries-are-not-a-fix, retry-big-tests-but-fix, flaky-marking-encourages-ignoring)
- prefer-smaller-tests: new (claims: larger-tests-flakier, unit-scope-differs-from-test-size)
- flaky-tests-destroy-confidence: new (claims: flakiness-erodes-trust)

Second-check corrections, refuted (criteria 3 applies to these claims):
- espresso-idling-resources-not-sleep: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- flaky-marking-encourages-ignoring: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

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

## From e2e-test-authoring's review

- R1.3: Sibling topics, routed by the orchestrator and not this topic's to fix (criterion 7; cookbook-compliance `must-not-contradict-applicable-guidelines`, cross-recipe-consistency). This guideline's research supports only SHOULD for the E2E forms of isolation, determinism and fixing flaky tests: `write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`. Two siblings state the same practices as MUST or MUST NOT with no research citation:
    - `adc.guideline.testing.properties-of-good-tests` (e5af9ba5-f484-40c3-9738-470090f5241c): `must-be-isolated`, `must-be-composable`, `must-be-deterministic`.
    - `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379): `must-not-share-mutable-state`, `must-not-depend-on-execution-order`, `must-not-ignore-flaky-tests`, `must-treat-intermittent-failure-as-p1`.
    A spec can depart from this guideline's SHOULD as permitted and still break the sibling's MUST. This guideline's rationale already discloses the gap. Fix, in those siblings: re-check those rules' strength against research when they are grown under `/grow-cookbook`.

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rationale.md`, the **Causes** bullet, last sentence: "Luo et al.'s Table 2 did not survive text extraction, so the shares behind the top three are not quoted." The same bullet, `preventing-flaky-tests.md` step 1 and the claim `luo-top-three-causes` all quote the top three's shares (45%, 20%, 12%). The sentence reads as if those shares were unquoted, which contradicts the text around it (recipe-quality completeness/clarity; source-fidelity). research.json's limitation means something else: the shares of the causes *ranked after* the top three (resource leak, network, time, I/O, randomness, floating point, unordered collections) are not quoted. Fix: "…so the shares of the causes after the top three (resource leaks, network, time, I/O, randomness) are not quoted."
- R1.2: `look-for.md`, the `no-real-network-in-unit-tests` line, says the same thing twice: "unit tests that open real sockets or call real hosts instead of fakes or stubs, and unit tests making real network calls where fakes, stubs or mocks belong at the boundary". This is the one look-for line that does this. Fix: reduce it to one clause, e.g. "unit tests that open real sockets or call real hosts instead of a test double at the boundary".
- R1.3: Sibling `adc.guideline.testing.flaky-test-quarantine` (4f5fe9ef-1bf8-4354-92c7-92d9e28673b8). This finding is criterion 7: the orchestrator routes it, and this topic does not fix it. This guideline names the sibling as the home of the handling lifecycle. The sibling states, at MUST or MUST NOT and with no research citation, practices that this topic's research supports only at SHOULD or SHOULD NOT:
    - `may-use-retries-only-as-detection-signal` ("MUST NOT be used as a silent cure") and `must-not-restore-on-masked-failure`, against `retries-do-not-fix-flakiness` (SHOULD NOT; `retries-are-not-a-fix` is "worded as discouragement and caution, not prohibition"; `flaky-marking-encourages-ignoring` was refuted).
    - `must-not-stall-in-quarantine`, `must-not-roll-over-silently` and `must-not-become-permanent-parking-lot`, against `should-quarantine-flaky-tests-immediately`, `fix-flaky-tests-at-team-priority` and `quarantine-can-mask-bugs` (advice-level; the time limit is Fowler's example).
    - `must-mark-quarantined-tests-explicitly` ("never commented out or deleted"), which conflicts with `delete-or-rewrite-flaky-test` and with this guideline's "then fixed or deleted".
    Fix, in the sibling: re-check these rules' strength against research, and drop "or deleted" from the conflict above, when the sibling is grown under `/grow-cookbook`.

## From properties-of-good-tests's review

- R1.6: Sibling `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379); criterion 7, for the orchestrator to route there. The area plan and that guideline's own intro home isolation and execution order here, in properties-of-good-tests. Even so, the sibling keeps full rules for the same practices. Its `no-shared-mutable-state` and `order-independent-tests` (SHOULD NOT) duplicate this topic's `should-be-isolated` (SHOULD). Its `run-tests-in-random-order` ("A suite SHOULD be run in a random order, with the seed reported or set") conflicts in strength with this topic's `check-order-independence-with-shuffled-runs` (MAY) and `reproduce-shuffled-runs-from-seed` (MAY). Following the sibling's SHOULD departs from this guideline's MAY on the same practice. Fix, in the sibling: link these rules to properties-of-good-tests instead of restating them. If the sibling's research is to keep a random-order rule, it merges with this topic's at the lower strength (MAY), per the merge rule.

## Lost sentences in the draft before round 2

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json (a `moved` or `follows` entry, or, for a deliberate drop, a `dropped` entry whose reason names its evidence).

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is a `dropped` entry whose reason names the claims that refute it or leave it unsupported, never added uncovered.

- "**must-not-share-mutable-state**: Tests MUST NOT share mutable state (each test arranges its own)"
- "**must-not-depend-on-execution-order**: Tests MUST NOT depend on execution order"

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: The text changed this round says twice that the shuffled-run rule lives only in properties-of-good-tests and is not restated here. Yet this guideline still states `run-tests-in-random-order`, which it must keep because the verdict is `new`. Both statements contradict the rule beside them (recipe-quality completeness/clarity):
    - `rules.md`, the paragraph under **Isolation and order**: "…[properties-of-good-tests], which also holds the checks that shuffle a suite's order and set the shuffle's seed. This guideline does not restate those rules: shared mutable state and order dependence appear here only as causes…". The next bullet is `run-tests-in-random-order`, a shuffled-run-with-seed rule.
    - `intro.md`, second paragraph: properties-of-good-tests "sets out … and the shuffled runs that find order-dependent tests; this guideline names them only as causes of flakiness and links there for the rules". The shuffled runs are not only named as a cause here. They are a rule here.
    Fix: in both places, limit "not restated" to isolation and order independence (shared mutable state, order dependence). Then say that this guideline keeps `run-tests-in-random-order`, at the MAY that properties-of-good-tests gives shuffled runs (`check-order-independence-with-shuffled-runs`, `reproduce-shuffled-runs-from-seed`), because this topic's research also asks that the seed be reported or set. `rationale.md`'s **Isolation and order** bullet already says this correctly.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none
