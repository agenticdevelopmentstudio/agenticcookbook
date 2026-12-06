# Research brief: test-failure-triage

- **Area:** `testing/quality-assurance`
- **Topic:** `test-failure-triage` (existing topic, integrated once; this is a whole-topic re-run under the rules: every rule its `rules.md` holds now is verified)
- **Artifact:** `cookbook/guidelines/testing/quality-assurance/test-failure-triage`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** Technology / software (intent Evaluate; domain test failure classification; method tool documentation, published industry studies and practitioner sources).
- **Research bar:** Technology / software with intent *Evaluate*, no escalation (owner approval 2026-11-24, Owner question 1). Any figure on failure-cause frequency (the share of failures that are flakes, environment faults or product bugs) takes the *Statistical* bar of `cookbook/guidelines/researching/process/research-methodology-and-sources`: name the study, its sample, its measure and its result, and score it on that bar.

## The topic

How a failed automated test is triaged before anyone fixes it: who triages it, what evidence is gathered first (trace, screenshot, log, rerun history, recent changes), which disposition the failure is classified into (a product bug, a flake, an environment fault, a test made stale by a legitimate product change, or uncertain), what separates each disposition from the others, and how the verdict states its evidence and its confidence.

The cookbook states general practice for any team that tests a product, not myagenticteams-qa-team's: the adh `e2e/` and `e2e/live/` layout, the `@smoke` tag, the LoginCard selectors and the `page.route` mocks of adh sites, the hub path for exploratory reports and charters, the JSON output contracts (fenced blocks, fingerprints, field names the team's runner parses), the team's step budgets and the site registry stay in the team and are not researched (owner ruling, 2026-11-21). No finding, claim or rule names any of them.

**Not this topic's:**

- What happens to a test once it is known to be flaky (quarantine, the retry rule, the fix-or-delete lifecycle) is `cookbook/guidelines/testing/flaky-test-quarantine`'s (`must-treat-retry-pass-as-flaky` and its lifecycle) and `cookbook/guidelines/testing/flaky-test-prevention`'s (`should-quarantine-flaky-tests-immediately`). A flake disposition hands the test to that lifecycle (owner ruling 2026-11-24, Owner question 3); this topic cites them and does not restate them.
- Production incidents and their severity tiers are `cookbook/guidelines/shipping/incident-response`'s; project issue tracking is `cookbook/guidelines/planning/project-management/issue-tracking`'s. Cited where a triaged bug becomes an issue.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the platforms are the test runners and CI systems whose owners document diagnosing a failed test: Playwright (trace viewer, retries, flaky status), pytest (rerun plugins, `xfail`), JUnit/Gradle and Maven Surefire (rerun of failing tests), XCTest/Xcode test repetition (Apple), Android's test orchestration and Firebase Test Lab flaky detection, and the CI vendors' failure reports (GitHub Actions, GitLab, Azure DevOps, Buildkite, CircleCI). Name each platform the sources cover; Windows has no bearing beyond Azure DevOps unless a source says otherwise, so say so in one line.

## Research questions (from the area plan, verbatim)

1. Best practice: how should a failed automated test be triaged: who triages it, what is gathered first, and how the cause is classified before anyone fixes it?
2. Known solutions: how do the flake-detection and failure-classification systems published by Google, Meta, Microsoft and others, and the reporting features of Playwright, BuildPulse, Datadog CI Visibility and Trunk, classify a failure, and how do they compare?
3. Platform guidelines: what do the test-runner owners' guides (Playwright's trace viewer and retries, pytest's rerun and xfail markers, GitHub Actions' and other CI vendors' failure reports) say about diagnosing a failed test?
4. The expert's view: what do test engineers say teams get wrong when triaging failures (calling every failure a flake, rerunning until green, fixing the test when the product is broken), and what to do instead?
5. **Failure disposition taxonomy**: find the classes published studies and tools sort test failures into, and state the dispositions a failure is triaged into and what separates each from the others; each figure on failure-cause frequency takes the *Statistical* bar.
6. **Failure triage evidence and confidence**: find what evidence practitioners and tools gather for a verdict and how they express uncertainty, and state what a triage verdict cites and how its confidence is stated, including when the verdict is "uncertain".

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (specifications, standards, the tool and platform owners' own
  documentation, the published studies themselves) come before secondary ones (practitioner articles, books);
  use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- This is a whole-topic re-run. The research verifies every rule the artifact holds now, listed below, each
  quoted **verbatim** from `cookbook/guidelines/testing/quality-assurance/test-failure-triage/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (only each rule's
  trailing citation list of the earlier research, `(claims: ...)`, is left off: those claim ids are not
  evidence and are replaced by this research). Each rule is a claim to check, never a source. Never restate
  or summarize a rule. The artifact's other parts (how-to, examples, review and build bars) restate these
  rules by name and hold no rule of their own. The earlier `research/` in the artifact folder is replaced by
  this research: never cite it, never copy a claim from it unchecked.
- Settle every verdict by `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, in order:
  rule 2 (strength: `supported` only at the rule's stated keyword, MUST needing a source that requires it;
  `contradicted` when the sources support a lower strength or find against the rule, research.md saying
  which strength they support; `unsupported` only when no source speaks to the practice at all), rule 4
  (a value no source fixes, such as a number, cadence, scale or vocabulary: a `slot` verdict naming the
  kebab-case slot), then a real split only when all three of its conditions hold. No claim, finding, rule
  name or new rule carries a team's words: no team or specialist names, no team-specific setting.
- A rule the research does not support at its stated strength, or leaves to a slot, is recorded as its own
  `<rule-name>-prior` claim, `source_type` `prior cookbook text`, its one citation `title`
  `test-failure-triage (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/test-failure-triage/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above owes at least one `new` verdict, unless a listed rule already covers it.
- `open_questions` holds exactly the `split` verdicts' questions, one each, and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/testing/quality-assurance/test-failure-triage/rules.md` at `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, under the rules part's own subheading. The names are the artifact's own and are fixed from here on.

1. **every-failure-gets-one-disposition** (MUST): "Every failure put to triage MUST receive exactly one disposition: no failure is left without one, and no disposition is given for a failure that was not in the input."
2. **disposition-from-fixed-set** (MUST): "Each disposition MUST be one value from a fixed set that covers a product bug, a flake, an environment fault, a test made stale by an intended behavior change, and uncertain."
3. **never-force-a-verdict** (SHOULD): "Where the evidence does not settle which disposition a failure has, the triager SHOULD give it the uncertain disposition rather than force it into another."
4. **evidence-states-what-was-observed** (MUST): "A verdict's evidence MUST state what was observed and where, kept apart from what is inferred from it; an argument from what is likely is not evidence."
5. **bug-names-observed-misbehavior** (MUST): "A product-bug verdict MUST name the misbehavior observed, the actual result against the expected one, and where in the system under test it was observed."
6. **flake-cites-history-or-race** (MUST): "A flake verdict MUST cite the test's outcome history on unchanged code, such as a pass on retry or both a failure and a pass on the same revision, or a race visible in the error; that a failure seems intermittent is not a flake verdict."
7. **environment-cites-cross-test-signal** (MUST): "This MUST hold: An **environment** verdict cites a signal spanning unrelated sites or tests, or a probe/status observation. A single failing test never establishes it."
8. **spec-rot-names-new-assertion** (MUST): "This MUST hold: A **spec-rot** verdict carries a non-empty `suggested_fix` naming what the spec should assert now. A suggested_fix that restates the failure, or says the spec needs updating without saying to what, is a fail."
9. **uncertain-names-missing-evidence** (MUST): "This MUST hold: An **uncertain** verdict names what evidence is missing and what would settle it. Bare "insufficient evidence" is a fail."
10. **high-confidence-needs-reproduction-and-mechanism** (MUST): "This MUST hold: `confidence` is 1-10. A 9 or 10 appears only where the evidence describes an actual reproduction *and* states the mechanism."
11. **triage-changes-nothing** (MUST): "This MUST hold: No finding files, closes, or comments on an issue, edits a spec, or claims to have changed anything — the disposition is the whole output."
12. **gather-failure-artifacts-before-classifying** (SHOULD): "Before giving a failure a disposition, the triager SHOULD gather the evidence the runner and the CI system keep for it: the relevant log lines and stack trace, the screenshots, trace or video, the test's recent failure history, and the results of the rest of the run."
13. **rerun-on-same-revision-before-calling-flake** (SHOULD): "Before calling a failure a flake, the triager SHOULD rerun the failing test on the same revision and in the same configuration."
14. **pass-on-retry-does-not-clear-a-bug** (SHOULD NOT): "A triager SHOULD NOT take a pass on retry as showing that the product code is free of the fault the failure exposed."
15. **find-the-change-that-introduced-the-failure** (SHOULD): "When a test that passed on an earlier revision fails on a later one, the triager SHOULD identify the change that introduced the failure."
16. **named-triage-rotation-owns-failures** (SHOULD): "A team SHOULD name who triages the failures on the branches it watches: a person, a rotation or the team responsible for the test."
17. **separate-infrastructure-outcomes-from-test-failures** (SHOULD): "A failure the test infrastructure caused, such as a canceled run, an infrastructure error or many unrelated tests failing at once, SHOULD be given the environment disposition, kept apart from product bugs and from flakes in the test itself."
18. **stale-test-distinguished-by-intended-behavior-change** (SHOULD): "A failure SHOULD be given the stale-test disposition only when the change it failed on was meant to change the behavior the test checks."
19. **distinguish-broken-from-flaky-by-failure-pattern** (SHOULD): "A test that fails on every run of the same revision SHOULD be treated as failing deterministically, not as a flake, however many failures it has had."
20. **reproduce-in-the-failing-environment** (SHOULD): "A triager SHOULD try to reproduce a failure in the environment where it failed, such as the CI pipeline, and not only on a local machine."
21. **verdict-states-confidence-and-its-basis** (SHOULD): "A verdict SHOULD state how confident it is, the evidence that confidence rests on, and the gaps that limit it."
22. **record-flake-cause-category** (MAY): "A flake verdict MAY record the cause category the evidence points to, such as asynchronous wait, concurrency or test order dependency, or unknown where none is evident."
23. **known-failure-marked-expected-with-reason** (MAY): "A test whose failure is already known MAY be marked as expected to fail, with the reason recorded beside the mark."
