# testing/test-quality: area plan

The properties that make an automated test good and the practices that keep a
test from being flaky: two accepted guidelines written before research-first,
`cookbook/guidelines/testing/properties-of-good-tests` (v1.1.0) and
`cookbook/guidelines/testing/flaky-test-prevention` (v1.1.1). Both are listed in
`cookbook/research-exempt.json` and have no `research/`, and both state MUST and
MUST NOT rules that no research backs. The e2e-test-authoring review (R1.7,
`docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/run-1/integrate.md`)
found that the e2e research supports some of those rules only at SHOULD. This
plan has both topics researched so that each rule holds at the strength its
research supports (`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`,
`strength-follows-evidence`). Both topics stay at their current paths; the
area is a name for this plan only and claims no other topic of
`cookbook/guidelines/testing/`.

## Topics

| Topic | Path | Survivor | Copies | Specialities | Research type |
|---|---|---|---|---|---|
| properties-of-good-tests | `cookbook/guidelines/testing/properties-of-good-tests` (existing, v1.1.0, research-exempt) | itself | `cookbook/guidelines/cookbook/testing/properties-of-good-tests` (v1.2.0, research-exempt; folded into this topic with `cookr fold`) | none | Technology / software (intent Do; domain automated test design; method test-framework documentation, the method owner's published desiderata, practitioner sources) |
| flaky-test-prevention | `cookbook/guidelines/testing/flaky-test-prevention` (existing, v1.1.1, research-exempt) | itself | none | none | Technology / software (intent Do; domain test nondeterminism; method published empirical studies of flaky tests, test-framework documentation, practitioner sources) |

Both topics were added to the worklist in the `testing/test-quality` batch as
`new: false`, `kind: "existing"`, `devteam: "authored"`. properties-of-good-tests
carries one worklist copy, `guidelines/cookbook/testing/properties-of-good-tests`
(`identical: false`, `exact: false`). That copy is folded into
properties-of-good-tests (`stage_status.py` lists it as the topic's `fold`) and
checked lossless at stage 5 with `--copy`. No plan keeps it. Its six
test-vector rules are carried into the survivor by the research (Missing
subject 2), never pasted over the survivor's rules.

The area is `testing/test-quality`, a name with no folder of its own: the two
topics stay directly under `cookbook/guidelines/testing/`, where links,
the index and the reviewer bars already find them. The area name is an Owner
question.

## Gaps

The area has no speciality: `run_gaps.py` reports `why_empty` "area has no
speciality", and `reference.json` is `[]` (`speciality_reference.py`: "area has
no speciality; reference is empty ([])"). `unmeasured.py` lists no row: no new
topic, no building speciality, nothing marked here and no mark conflict. The
worklist's `building` list is empty, so "Building specialities not yet
measured" has nothing to list. No R9 measure is owed: neither topic is `new`.
The gaps of this area are the **Missing subjects** below, judged by hand
against what a practitioner expects of test quality and flakiness.

Neighbours were found by a whole-cookbook search: `grep` over every `rules.md`
in `cookbook/` for flaky, nondeterminism, deterministic, execution order,
shared state, `sleep(`, system clock, real network, isolation, desiderata,
behaviour-not-implementation, refactor and test vector, plus every topic of
`cookbook/guidelines/testing/`, `cookbook/guidelines/implementing/testing/`,
`cookbook/guidelines/planning/testing/` and
`cookbook/guidelines/cookbook/testing/`, and every file that links either
topic's UUID (`e5af9ba5-f484-40c3-9738-470090f5241c`,
`05d00147-5c49-42d8-bdbd-cf8fd7dc2379`). The hits that touch a topic here are
listed under **Overlaps**. Most hits on "deterministic" or "isolated" were about
other things (deterministic IDs, guardrails, actor isolation, Python's isolated
mode) and were set aside.

## Missing subjects

1. **Strength of each test property**: properties-of-good-tests states Isolated, Composable and Deterministic at MUST and the other nine properties at SHOULD, with no research for either; the e2e-test-authoring research supports isolation and determinism only at SHOULD (R1.7). No artifact says, from evidence, which test properties are mandated and which are recommended.
2. **Test-vector properties**: the folded copy rules six properties for test vectors in cookbook ingredients and recipes (isolated, deterministic expected result, behavioural, one behaviour per vector, readable, predictive set), three of them at MUST, and says the other six desiderata apply to generated test code. The survivor says nothing of test vectors; the research must say whether each property holds for a test specification as it does for a test.
3. **Property trade-offs**: Beck presents the desiderata as properties that trade off against one another (predictive against fast, isolated against writable); no artifact says how a reviewer weighs one property against another, or which property wins when two conflict.
4. **Property checks a build can run**: properties-of-good-tests' build bar checks properties by randomized order, a run of a subset, repeated runs and timings; no artifact says, from the test-runner owners, which properties a tool can check and how.
5. **Flaky test root causes**: no artifact names, from the published studies of flaky tests, the causes that make tests flaky (async waits, concurrency, test-order dependency, resource leaks, network, time, randomness, platform) or how common each is.
6. **Flaky time and randomness sources**: flaky-test-prevention bans `sleep()` and timing assertions at MUST and asks for injected time at SHOULD, and says nothing of random seeds; no artifact says, from evidence, how a test controls clocks, timers and random values.
7. **Flaky external dependencies in unit tests**: flaky-test-prevention bans real network calls and filesystem side effects in unit tests at MUST; no artifact says, from evidence, where the boundary of a unit test lies and how a test reaches a network, a filesystem or a database without becoming flaky.
8. **Flaky test detection before merge**: no artifact says how a new or changed test is checked for flakiness before it lands (repeated runs, randomized order, parallel runs) rather than found later in the gating suite.
9. **Flaky test priority and ownership**: flaky-test-prevention calls every intermittent failure a P1 bug at MUST and asks for quarantine at SHOULD, while flaky-test-quarantine already rules the quarantine lifecycle; no artifact says, from evidence, what priority a flaky test is given and which topic owns each rule about handling one.

## Overlaps

`copy_check.py` for this area finds no copy: it reads only copies and survivors
under `cookbook/guidelines/testing/test-quality/`, and this area's topics stay
directly under `cookbook/guidelines/testing/`. The one copy this plan folds is
seen by `copy_check.py --area testing` as an `in` row; its findings are listed
first, and the fold must carry every one of them.

- **properties-of-good-tests** and `cookbook/guidelines/cookbook/testing/properties-of-good-tests` (folded into properties-of-good-tests with `cookr fold`; `copy_check.py --area testing`, `direction` `in`, from the worklist):
  - Parts only in the copy: `less-relevant-for-cookbook-authoring` ("The remaining Beck desiderata (fast, composable, writable, automated, structure-insensitive, inspiring) apply to the generated test code, not to the test vector specifications in cookbook artifacts"). The fold carries what it says as part of Missing subject 2.
  - Parts only in the survivor: `rationale`.
  - Parts that differ: `rules`, `look-for`, `a-complete-review-must-establish`, `a-build-must-establish`. The copy's rules are its own six: `must-isolate-test-vectors` ("each test vector MUST be independent; no shared mutable state or ordering dependency between vectors"), `must-make-expected-results-deterministic` ("the expected result MUST be unambiguous; the same input always produces the same output"), `should-verify-behavior-not-internals`, `should-target-one-behavior-per-vector`, `must-make-vectors-readable` ("a test vector MUST clearly communicate what it tests and what the expected outcome is") and `should-make-vector-set-predictive`. Each is a rule the fold carries into the survivor, at the strength the research gives it, and each bar line goes with its rule.
  - `differ_uncarried`: `history` (never pasted; the survivor gets its own bump line) and `intro`. The copy's intro says something the survivor lacks: the properties apply to test vectors in ingredients and recipes. The survivor's intro names that scope after the fold.
  - Meta: `summary` and `version` (copy 1.2.0, survivor 1.1.0) differ; the survivor keeps its own and bumps. Stamps: `synced`, never carried. `references`, `triggers` and `platforms` do not differ.
  - `linked_by`: `cookbook/index.json` only, which `cookr update` rewrites when the copy is folded. No artifact links the copy's UUID `d2c1aaaf-3fc7-4410-ab9a-06c264aa3208`.
  - The fold also removes the copy's line from `cookbook/research-exempt.json` (line 17) in the commit that adds the survivor's research.

  copy_check.py testing: copies 1; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried properties-of-good-tests:history,properties-of-good-tests:intro; result 904e5dbd0496

- **properties-of-good-tests** and **flaky-test-prevention**: the same provision is stated twice in this area. properties-of-good-tests: "Tests are **Isolated** — tests MUST NOT share mutable state or depend on execution order" (`must-be-isolated`); flaky-test-prevention: "Tests MUST NOT share mutable state (each test arranges its own)" (`must-not-share-mutable-state`) and "Tests MUST NOT depend on execution order" (`must-not-depend-on-execution-order`). By `one-home-per-concept` the provision gets one home: the plan proposes properties-of-good-tests, which names the property, with flaky-test-prevention linking to it. By `overlapping-rules-merge-at-lower-strength` the rules merge at the lower of their strengths once the research has set each one.
- **flaky-test-prevention** and `cookbook/guidelines/testing/flaky-test-quarantine`: flaky-test-prevention's "Flaky tests SHOULD be quarantined immediately, then fixed or deleted" (`should-quarantine-flaky-tests-immediately`), "A flaky test MUST NOT be ignored (never ignore)" (`must-not-ignore-flaky-tests`) and "If a test fails intermittently, it is broken. It MUST be treated as a P1 bug" (`must-treat-intermittent-failure-as-p1`) cover the ground of flaky-test-quarantine's lifecycle: "A test MUST move forward through the lifecycle's five stages" (`must-move-forward-through-lifecycle`) and "Quarantining a test MUST create a tracked work item with a single named owner and a concrete deadline" (`must-create-owned-work-item-on-quarantine`). flaky-test-quarantine's own intro says it "complements `flaky-test-prevention` (which is about not writing flaky tests in the first place)". By `one-home-per-concept` the handling rules belong to flaky-test-quarantine; flaky-test-prevention keeps prevention and links to flaky-test-quarantine for handling. flaky-test-quarantine is research-exempt and is not in this plan: this plan neither rewrites nor researches it.
- **properties-of-good-tests**, **flaky-test-prevention** and `cookbook/guidelines/testing/quality-assurance/e2e-test-authoring` (R1.7): e2e-test-authoring states at SHOULD, from its research, "An E2E spec SHOULD be deterministic" (`write-deterministic-specs`), "Each E2E test SHOULD run independently of every other test and still pass" (`e2e-isolate-test-state`), "Tests SHOULD NOT share test data" (`e2e-no-shared-test-data`) and "A flaky E2E test SHOULD be fixed, even where retries let the run pass" (`e2e-fix-flaky-tests`), and its Rationale says its research supports SHOULD where these two guidelines state MUST. Its claims (Fowler on nondeterminism, Playwright, Cypress and Selenium on isolation, Android on retries) are inputs to this research, not borrowed as its evidence. The owner's question routed by R1.7 is answered by this plan's research, not by an owner ruling.
- **properties-of-good-tests** and `cookbook/guidelines/implementing/testing/unit-test-patterns`: "Each test MUST be independent — arrange its own state, don't rely on other tests" (`must-be-independent`), "Tests SHOULD target the public API, not internals — tests should survive refactoring" (`should-target-public-api`) and "Each test MUST have one assertion concept" (`must-have-one-assertion-concept`) restate Isolated, Behavioral/Structure-insensitive and Specific. unit-test-patterns is research-exempt and not in this plan; the overlap is recorded so the research brief names it and the written topic links to it rather than restating it.
- **properties-of-good-tests** (Missing subject 2) and `cookbook/guidelines/cookbook/testing/test-vector-patterns`: "Each vector MUST test one behavioral concept — not multiple unrelated assertions" (`must-test-one-behavioral-concept`) and "Vectors SHOULD target the public API described in the artifact's requirements, not implementation details" (`should-target-public-api`) overlap the copy's `should-target-one-behavior-per-vector` and `should-verify-behavior-not-internals`, at a different strength for the first pair. test-vector-patterns is research-exempt and not in this plan; the overlap is recorded for the research brief.
- **flaky-test-prevention** and `cookbook/guidelines/implementing/testing/test-doubles`: "Fakes SHOULD be preferred over mocks when possible" (`should-prefer-fakes-over-mocks`) and "You SHOULD wrap external dependencies (HTTP clients, databases, SDKs) behind your own interface" (`should-wrap-external-dependencies`) say how a unit test replaces the network that `must-not-make-real-network-calls-in-unit-tests` bans. Cited, not restated.
- **flaky-test-prevention** and `cookbook/guidelines/implementing/testing/test-data`: "You SHOULD construct what you need, per test" (`should-construct-what-each-test-needs`) is the positive form of `must-not-share-mutable-state`. Cited, not restated.
- **flaky-test-prevention** and `cookbook/guidelines/testing/snapshot-testing`: "You MUST strip or normalize non-deterministic values before serializing" (`must-normalize-non-deterministic-values`) and "You MUST stabilize ordering of sets, maps, and query results" (`must-stabilize-ordering`) are nondeterminism rules for snapshots only; snapshot-testing links properties-of-good-tests in `related`. Checked; no shared rule.
- **flaky-test-prevention** and `cookbook/guidelines/implementing/code-quality/verification-harness`: "The check MUST be deterministic: the same input produces the same pass/fail" (`must-be-deterministic`) and "Flaky, time-, or network-dependent checks MUST NOT gate completion" (`must-not-gate-on-flaky-checks`) govern an agent's completion checks, not a test suite. Checked; cited where the research on gating touches them.
- `cookbook/guidelines/testing/quality-assurance/test-failure-triage` links flaky-test-quarantine for a flake disposition and names neither topic's rules. Checked; no overlap.

copy_check.py testing/test-quality: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result d41de3b4673a

## Proposed topics

| Topic | Action | Artifact | Why |
|---|---|---|---|
| properties-of-good-tests | kept | `cookbook/guidelines/testing/properties-of-good-tests` | Research-exempt, with three MUST properties no research backs and R1.7's evidence for SHOULD; re-researched so each property holds at its supported strength. Folds in `cookbook/guidelines/cookbook/testing/properties-of-good-tests` (folded with `cookr fold`), the same topic narrowed to test vectors. |
| flaky-test-prevention | kept | `cookbook/guidelines/testing/flaky-test-prevention` | Research-exempt, with seven MUST or MUST NOT rules no research backs and R1.7's evidence for SHOULD; re-researched so each rule holds at its supported strength, linking properties-of-good-tests for isolation and flaky-test-quarantine for handling. |

## Research questions

The research brief of each topic quotes every rule the artifact holds now,
verbatim, with its file and the base commit, and the research gives each a
verdict (supported, contradicted, unsupported, new, slot or split) by
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. Old
cookbook text, the e2e-test-authoring research included, is input to the
research, never its evidence (`old-text-is-input-not-evidence`). A value no
source fixes (a time budget for a unit test, a rerun count) becomes a slot. No
rule carries a team's words.

### properties-of-good-tests

1. Best practice: what properties should an automated test have, and which of them do the sources state as requirements and which as recommendations?
2. Known solutions: how do Kent Beck's Test Desiderata, the Google Software Engineering book's chapters on unit testing, Meszaros's xUnit Test Patterns, the FIRST acronym and Khorikov's four pillars of a good unit test compare on the properties they name and the weight they give each?
3. Platform guidelines: what do the test-framework owners (JUnit 5, pytest, XCTest and Swift Testing, Jest and Vitest, Go's testing package, .NET's test guidance) say about test independence, ordering, determinism, speed and naming, and which of those properties their runners enforce?
4. The expert's view: what do test engineers say teams get wrong about test quality (tests coupled to implementation, slow suites, tests that pass and predict nothing, over-mocked tests), and what to do instead?
5. **Strength of each test property**: for each of the twelve desiderata, find whether the sources mandate it or recommend it, and state the strength each rule takes; for Isolated, Composable and Deterministic, weigh R1.7's finding that the e2e sources support SHOULD.
6. **Test-vector properties**: find whether the properties hold for a test specification (a table of inputs and expected outcomes that a code generator turns into tests) as they hold for a test, and state which apply to a test vector, which apply only to the generated code, and at what strength; the folded copy's six rules are quoted verbatim in the brief.
7. **Property trade-offs**: find how Beck and others describe the trade-offs between properties, and state how a reviewer weighs two properties that conflict.
8. **Property checks a build can run**: find which properties the test runners can check (randomized order, a run of a subset, repeated runs, timing reports), and state what a build checks for each property it can check.

### flaky-test-prevention

1. Best practice: how should tests be written so they do not become flaky, and which practices do the sources require rather than recommend?
2. Known solutions: how do the published studies of flaky tests (Luo et al. 2014 and the work that followed at Google, Microsoft and in open source) classify the causes of flakiness, and how do the fixes they report compare?
3. Platform guidelines: what do the test-framework and CI owners (JUnit, pytest and its random-order and rerun plugins, Jest, Go's `-race` and `-count`, Bazel's `--runs_per_test`, Android's and Apple's testing guides) say about waits, clocks, randomness, network and filesystem access in tests, and about detecting flaky tests?
4. The expert's view: what do test engineers say teams get wrong when fighting flakiness (fixed sleeps, retries as a cure, real services in unit tests, ignoring intermittent failures), and what to do instead?
5. **Flaky test root causes**: find the causes the published studies report and how common each is, and state the causes a test author guards against; each figure on how common a cause is takes the *Statistical* bar.
6. **Flaky time and randomness sources**: find how the sources tell a test to control clocks, timers, waits and random values, and state the rules for `sleep()`, timing assertions, injected time and seeded randomness at the strength the evidence gives each.
7. **Flaky external dependencies in unit tests**: find where the sources draw the boundary of a unit test, and state the rules on network, filesystem and other external access in unit tests, at the strength the evidence gives each.
8. **Flaky test detection before merge**: find how teams and tools check a new or changed test for flakiness before it lands, and state what a change's tests are run through before merge.
9. **Flaky test priority and ownership**: find what priority the sources give a flaky test once found, and state which rules this topic keeps and which belong to flaky-test-quarantine's handling lifecycle, linking that topic rather than restating it.

## Owner questions

1. Research bar for every topic: no escalation is proposed. properties-of-good-tests and flaky-test-prevention stay at the *Technology / software* bar, intent *Do*; each figure on how common a flakiness cause is takes the *Statistical* bar.
2. The area name: `testing/test-quality` names this plan only. Both topics stay directly under `cookbook/guidelines/testing/`, no folder is created for the area, and the other topics of `cookbook/guidelines/testing/` are not part of it. Because the two Artifact folders lie in `cookbook/guidelines/testing/`, `stage_status.py` lists both rows in `pending_target` (`kind` `keep`: "the testing plan does not exist yet: nothing confirms no other plan keeps it"): no plan for `testing` exists, and this plan asks that none keep these two topics. Approve the name and that no other plan keeps them, or name another area.
3. The fold of `cookbook/guidelines/cookbook/testing/properties-of-good-tests` into properties-of-good-tests: the copy's area, `cookbook/testing`, has no plan, so no plan but this one stands behind the fold. The plan folds it with `cookr fold`, carrying its six test-vector rules into the survivor at the strengths the research gives them (Missing subject 2). Approve the fold, or keep the copy as a topic of its own under a `cookbook/testing` plan.
4. Rule homes between this area and flaky-test-quarantine: the plan proposes properties-of-good-tests as the one home of the isolation and ordering provision (flaky-test-prevention links it) and flaky-test-quarantine as the home of the handling rules (quarantine, never ignore, priority), with flaky-test-prevention linking it. flaky-test-quarantine is research-exempt and outside this plan, so a handling rule that leaves flaky-test-prevention lands in an unresearched topic. Approve these homes, or keep the handling rules in flaky-test-prevention.

## Step-4 re-check

### On 1.5.0

Short path: the area has no speciality (`why_empty` "area has no
speciality"), so the re-run checklist items marked "skip with no speciality"
are skipped and no R9 is owed (neither topic is `new`).

First check (`stage_status.py --first-check`, `A/first-check.txt`), run on the
saved reports after the plan was first written:

- unmeasured.py testing/test-quality: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check testing/test-quality: changed, exit 1; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 1; gap_total_rows 0; measured_total 0; missing_subjects 9; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 9534582abcdff7dda5246e53d69f826d28781b45
- stage_status.py testing/test-quality: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

First check's `new_keys` 0, `changes` 1, `cleared` 0. The one change is this
plan's own: `missing_subjects` went from 0 to 9 (the **Missing subjects**
above). Step 1.3 was re-run (`run_gaps.py --hints`), which saved the report
again. After the first check, Owner question 2 was extended to name the
`pending_target` rows `stage_status.py` lists (`kind` `keep`, no `testing`
plan); nothing else changed.

Hand-off check, after the plan's final edit:

- unmeasured.py testing/test-quality: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check testing/test-quality: unchanged, exit 0; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 0; gap_total_rows 0; measured_total 0; missing_subjects 9; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 727f7f0ea6f4acf04411bdfd1a0cf6af94547fb8
- run_gaps.py --check-homes testing/test-quality: check_homes [] (exit 0)
- run_gaps.py --check-verdicts testing/test-quality: check_verdicts [] (exit 0)
- copy_check.py testing/test-quality: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result d41de3b4673a
- copy_check.py testing: copies 1; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried properties-of-good-tests:history,properties-of-good-tests:intro; result 904e5dbd0496
- stage_status.py testing/test-quality: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

This plan cites one other area plan, `testing/quality-assurance` (its R1.7
routing, quoted in the opening paragraph and under **Overlaps**); its hash:

- `testing/quality-assurance/area-plan.md 66c675973604f386461488906abcc3951f6d257d`
