# Research agent run: flaky-test-prevention

The researchteam could not run (team_probe: missing PyYAML, aiohttp, mcp,
websockets), so one fresh Opus agent ran the `research` prompt. Its reply,
verbatim:

Both research files for flaky-test-prevention are written, but the validator has not printed "Research passed." It fails on one finding, and that finding is outside the two files I was allowed to write.

The finding is `stale-exemption`: "guidelines/testing/flaky-test-prevention is listed in research-exempt.json but has its research/ folder." Its fix is to remove the topic from `cookbook/research-exempt.json`. That edit is yours to make (or the integration step's); after it, the same validate command should pass. Nothing was reported against research.json or research.md themselves.

Files:
- cookbook/guidelines/testing/flaky-test-prevention/research/research.json
- cookbook/guidelines/testing/flaky-test-prevention/research/research.md

Claims per question (52 in all, 7 of them `-prior` claims):

| question | claims | of which prior |
|---|---|---|
| best-practices | 11 | 5 |
| known-solutions | 10 | 0 |
| platform-guidelines | 17 | 0 |
| experts-view | 14 | 2 |

Verdicts:
- should-quarantine-flaky-tests-immediately: supported. Claims: quarantine-then-fix-quickly, delete-or-rewrite-flaky-test, quarantine-can-mask-bugs.
- must-not-ignore-flaky-tests: contradicted (supported at SHOULD NOT). Claims: must-not-ignore-flaky-tests-prior, ignoring-flaky-tests-misses-real-bugs, do-not-simply-disable-flaky-tests, retry-big-tests-but-fix.
- must-treat-intermittent-failure-as-p1: slot `flaky-test-priority`. Claims: fix-flaky-tests-soon-no-fixed-priority, quarantine-then-fix-quickly, must-treat-intermittent-failure-as-p1-prior.
- must-not-share-mutable-state: contradicted (SHOULD NOT). Claims: must-not-share-mutable-state-prior, tests-isolated-from-each-other, clean-shared-state-fixes-order-dependence, parallel-runs-expose-shared-state.
- must-not-depend-on-execution-order: contradicted (SHOULD NOT). Claims: must-not-depend-on-execution-order-prior, tests-should-not-rely-on-order, tests-isolated-from-each-other, order-dependency-share.
- must-not-make-real-network-calls-in-unit-tests: contradicted (SHOULD NOT; Google's "aren't allowed" covers its small-size tests, not unit scope). Claims: must-not-make-real-network-calls-in-unit-tests-prior, unit-tests-avoid-infrastructure, small-tests-no-sleep-network-disk, unit-scope-differs-from-test-size, test-double-for-remote-services, bazel-block-network, luo-other-causes.
- must-not-produce-filesystem-side-effects-in-unit-tests: contradicted (SHOULD NOT). Claims: must-not-produce-filesystem-side-effects-in-unit-tests-prior, framework-temp-directories, tests-isolated-from-each-other, unit-tests-avoid-infrastructure, small-tests-no-sleep-network-disk, luo-other-causes.
- must-not-use-sleep-or-timing-assertions: contradicted (SHOULD NOT; only Fowler, and Google for its small tests, forbid sleeps). Claims: must-not-use-sleep-or-timing-assertions-prior, never-bare-sleep-for-async, small-tests-no-sleep-network-disk, avoid-sleep-wait-on-conditions, espresso-idling-resources-not-sleep, sleep-fixes-only-lower-the-chance, strict-timing-assertions-flaky, fake-timers-control-time.
- should-not-rely-on-system-clock: supported. Claims: wrap-or-inject-the-clock, fixed-clock-for-tests, fake-timers-control-time, luo-other-causes.
- guard-against-reported-flakiness-causes: new (root causes, question 5). Claims: luo-top-three-causes, luo-other-causes, order-dependency-share, google-flaky-rate-and-causes, fowler-common-causes.
- seed-random-values-reproducibly: new (question 6). Claims: seed-randomness-reproducibly, random-order-with-reported-seed, luo-other-causes.
- repeat-new-tests-before-merge: slot `pre-merge-repeat-runs` (detection before merge, question 8; no source fixes a count). Claims: luo-flaky-from-first-version, reruns-needed-for-confidence, repeat-run-tools.
- run-tests-in-random-order: new. Claims: random-order-exposes-dependencies, random-order-with-reported-seed, order-dependency-share.
- run-concurrent-tests-under-race-detector: new. Claims: run-tests-under-race-detector, luo-top-three-causes.
- retries-do-not-fix-flakiness: new. Claims: retries-are-not-a-fix, retry-big-tests-but-fix, flaky-marking-encourages-ignoring.
- prefer-smaller-tests: new. Claims: larger-tests-flakier, unit-scope-differs-from-test-size.
- flaky-tests-destroy-confidence: new. Claims: flakiness-erodes-trust. This covers the intro sentence "Flaky tests destroy confidence.", which is not a listed rule; drop this verdict if you don't want it.

`open_questions` is empty: none of the disagreements meets all three conditions for a real split.

The `limitations` field records what could not be read:
- The Google Testing Blog posts were read through the blog's own Atom feed.
- Apple's XCTest expectations page did not render.
- Luo et al.'s Table 2 counts for the less common causes were not legible.
- Only the abstract of the Microsoft study (Lam et al.) was read, so it has no cause breakdown.
- Parry et al.'s survey was not fetched.
- No source fixes a flaky-test priority level or a number of pre-merge repetitions.

## Orchestrator's note

The `stale-exemption` finding was cleared by stage 2 step 5, which removed
`guidelines/testing/flaky-test-prevention` from `cookbook/research-exempt.json`.
The `flaky-tests-destroy-confidence` verdict is kept: it rests on a sourced
claim, and the author decides whether the intro carries it as a rule.
