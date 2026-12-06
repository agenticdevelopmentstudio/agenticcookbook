# test-failure-triage: research

Researched 2026-12-06. This file covers how a failed automated test is classified: which dispositions it can get, what evidence each one rests on, how confidence and gaps are stated, and who triages. Quarantine and the flaky-test lifecycle are out of scope here; they belong to flaky-test-quarantine and flaky-test-prevention. Incident handling belongs to shipping/incident-response, and issue tracking to planning/project-management/issue-tracking. Every finding names the claim in `research.json` that it rests on.

## Best practices

**Classify first, and from a fixed set.**
- The published triage processes all start by sorting the failure into one of a few named classes. GitLab's classes are a stale test, a bug in the test, a bug in the application, or a flaky test (bp-gitlab-categorize-failure).
- GitLab records the class as one scoped `failure::` label from a fixed list (bp-gitlab-failure-labels). Its scoped labels are mutually exclusive, so a failure carries exactly one class at a time (ks-gitlab-scoped-labels-exclusive).
- Every failure gets an issue (bp-gitlab-issue-for-each-failure). Mozilla's Treeherder classifies every new failure, infrastructure failures included (bp-firefox-new-failures-all).
- Mozilla puts the first question as: regression or intermittent (bp-firefox-regression-or-intermittent).
- The ISTQB Foundation syllabus says a reported anomaly may turn out to be a real defect, a false-positive result or a change request, and is analyzed and classified before a response is chosen (bp-istqb-anomaly-may-be-other).
- **Strength these sources support: SHOULD, not MUST.** All of them describe a practice or a priority, and none requires it. This applies to every-failure-gets-one-disposition and disposition-from-fixed-set.

**A bug in the test is a class of its own.**
- GitLab keeps "a bug in the test code itself, not in the application code" apart from a bug in the application (bp-gitlab-broken-test-definition).
- ISTQB names a false-positive result as something an anomaly may turn out to be (bp-istqb-anomaly-may-be-other).
- The listed set of dispositions has no such class, so this is a new practice at SHOULD.

**Hold a failure open rather than force a class.**
- GitLab starts every failure under an "investigating" label until the evidence settles it (bp-gitlab-investigating-default-label).
- GitLab warns that a sporadic failure "could mean test flakiness OR application instability" (bp-gitlab-e2e-sporadic-ambiguous).
- Mozilla records the common error of assuming a regression is intermittent (bp-firefox-assumed-intermittent), and Google reports the same mistake (ev-google-2016-dismissed-as-flaky).
- These support never-force-a-verdict at SHOULD.

**Stale tests are for intended changes.**
- GitLab defines a stale test as one broken by a change in the application code, so the test needs updating (bp-gitlab-stale-test-definition). Where possible, it names the merge request that broke it (bp-gitlab-mention-breaking-mr).
- ISTQB's "change request" outcome agrees (bp-istqb-anomaly-may-be-other).
- No source asks a stale-test verdict to state what the test should now assert, so spec-rot-names-new-assertion is unsupported.

**Keep observation apart from inference.**
- Mozilla's bug-writing guide says "Clearly separate facts (observations) from speculations" (bp-mozilla-separate-facts).
- ICD 203 sets the same standard for any analytic judgment: separate underlying information from assumptions and judgments (bp-icd203-distinguish-information-judgment).
- Both are worded as "should" or as plain advice. **Supported strength: SHOULD**, so evidence-states-what-was-observed is contradicted at MUST.

**A product-bug verdict gives expected against actual.**
- Mozilla asks for "the observed (actual) result and the expected result" (bp-mozilla-observed-expected).
- GitLab asks for steps to reproduce and "expected/actual behavior" (bp-gitlab-bug-expected-actual).
- ISTQB lists expected and actual results among what a defect report "typically includes" (bp-istqb-defect-report-contents).
- **Supported strength: SHOULD**, so bug-names-observed-misbehavior is contradicted at MUST.

**Say how reproducible the failure is.**
- Mozilla asks whether the bug reproduces at will, occasionally or not at all (bp-mozilla-reproducibility). An occasional reproduction needs more information to be useful (bp-mozilla-occasional-needs-more).
- GitLab reads the failure's frequency (bp-gitlab-e2e-frequency) and its subsequent runs (bp-gitlab-e2e-subsequent-runs).
- No listed rule asks for this, so it is a new practice at SHOULD.

**Environment and infrastructure failures are kept apart.**
- GitLab separates job failures caused by infrastructure or orchestration, "not related to any specific test" (bp-gitlab-infra-not-test-specific), from its test-environment class (bp-gitlab-environment-definition).
- For a system failure, GitLab retries the job (bp-gitlab-retry-system-failure).
- No source requires that an environment verdict cite a signal across unrelated tests. Firebase points to its status dashboard (pg-firebase-retry-reproducible), and GitLab to subsequent runs (bp-gitlab-e2e-subsequent-runs), as checks a triager should make. **Supported strength: SHOULD**, so environment-cites-cross-test-signal is contradicted at MUST.

**Gather the artifacts and the history first.**
- GitLab starts with the screenshot and exception (bp-gitlab-e2e-screenshot-exception) and the failure's frequency (bp-gitlab-e2e-frequency).
- Mozilla compares the failure history across platform, build type and test variant (bp-firefox-failure-history).
- ISTQB lists logs, dumps, screenshots and recordings as report contents (bp-istqb-defect-report-contents).

**Confirm by rerunning.**
- Mozilla's answer to "regression or intermittent?" is "use confirm failure for all failures" (bp-firefox-confirm-failure).

**Find the culprit change, and revert it first.**
- GitLab uses a failure's first occurrence to find the commits and deployments just before it (bp-gitlab-e2e-first-occurrence), and diffs the deployed versions (bp-gitlab-diff-versions).
- Mozilla's sheriffs retrigger until they find the culprit, then back it out (bp-mozilla-retrigger-backout). Chromium's sheriffs identify a culprit change and revert it where possible (bp-chromium-sheriff-revert). ChromiumOS calls itself "a revert-first project" (bp-chromiumos-revert-first).
- Reverting is not covered by any listed rule, so it is a new practice at SHOULD.

**Name who triages.**
- At GitLab, triage is owned by the team that owns the failing test (bp-gitlab-triage-owned-by-team).
- Chromium names sheriffs (bp-chromium-sheriff-role).
- Firefox sheriffs classify failures and pass the frequent ones to the component's triage owner (bp-firefox-sheriffs-triage-owner).

**Triage acts.**
- In every published process read here, triage does more than classify:
  - GitLab opens an issue for each failure (bp-gitlab-issue-for-each-failure), writes its findings into that issue (bp-gitlab-findings-in-issue-note) and retries system failures (bp-gitlab-retry-system-failure).
  - Chromium and Mozilla revert culprits (bp-chromium-sheriff-revert, bp-mozilla-retrigger-backout).
- So the sources find against triage-changes-nothing. What they do support is the ordering: the investigation comes first, and its result decides the action (bp-gitlab-results-decide-action).

**Time-box solo investigation.**
- GitLab suggests at most 20-30 minutes of solo root-cause hunting before asking for help (bp-gitlab-timebox).
- This is one organization's figure, so it is a new practice at MAY.

**State uncertainty, its causes, and what would change the verdict.**
- ICD 203 asks a judgment to explain the basis for its uncertainty and the analyst's confidence in that basis (bp-icd203-explain-uncertainty). It also asks a judgment to identify "indicators that would alter the levels of uncertainty" (bp-icd203-indicators).
- These support verdict-states-confidence-and-its-basis at SHOULD. They also support a new practice at SHOULD: a verdict names what would change it.
- For uncertain-names-missing-evidence they support SHOULD, not MUST. ICD 203's wording is "should" and "as appropriate". Mozilla's "must provide additional information" (bp-mozilla-occasional-needs-more) is about bug reports, not about the uncertain verdict.

**Confidence scale.**
- No source fixes a numeric confidence scale, or a threshold tied to reproduction and mechanism, so high-confidence-needs-reproduction-and-mechanism becomes the slot `confidence-scale`.
- The sources only point at what high confidence should rest on: a stated basis (bp-icd203-explain-uncertainty), reproducibility (bp-mozilla-reproducibility), and the known difficulty of reproduction (ev-eck-reproduction-hard).

## Known solutions

**Runners separate flaky from failed by rerunning.**
- Playwright marks a test "flaky" when it failed first and passed on a retry, and "failed" when it failed every retry (ks-playwright-flaky-status). By default it records a trace on the first retry (ks-playwright-trace-first-retry).
- Maven Surefire counts a test that passes on a rerun as flaky, fails the build when every rerun fails, and records each failing rerun in its XML report (ks-surefire-rerun-flaky).
- Bazel's `flaky` attribute runs a test up to three times and fails it only if every run fails (ks-bazel-flaky-attribute).
- GitLab retries each failing test once, in a separate RSpec process (ks-gitlab-auto-retry).

**CI analytics define flaky as a pass and a fail on the same commit.**
- Gradle Develocity: within one task execution, and also across builds (ks-develocity-flaky-single-build).
- Trunk: the test fails, then passes on the same commit (ks-trunk-same-commit-detection).
- Buildkite: passed and failed results on the same SHA (ks-buildkite-same-sha).
- CircleCI: the test failed and passed on the same commit within 14 days (ks-circleci-flaky-same-commit).
- All four agree with the runner definitions above, so flake-cites-history-or-race holds at MUST on definitional grounds: without that same-code evidence, a failure is not a flake by any of these definitions.

**Broken is not flaky.**
- Datadog calls a test broken when all its recent runs failed (ks-datadog-broken-test).
- Trunk shows a test as Broken when it trips both its broken and its flaky monitor (ks-trunk-broken-over-flaky).
- CircleCI contrasts flaky tests with deterministic ones, which behave the same on re-runs (ks-circleci-deterministic).

**Cause categories.**
- Datadog records a flake's cause from a fixed list: concurrency, asynchronous wait, randomness, timeout and others, with Unknown where none is evident (ks-datadog-flaky-categories).
- GitLab's development guide labels flaky tests by cause in the same way (ks-gitlab-unhealthy-categories).
- Both follow Luo et al.'s taxonomy (ev-luo-root-causes).

**Culprit finding.**
- git bisect binary-searches history for the commit that introduced a bug. Exit code 125 skips a commit that cannot be tested (ks-git-bisect).
- Plain bisection assumes the test is deterministic. Google's Flake Aware Culprit Finding adds Bayesian inference and noisy binary search. Over 13,000+ test breakages at Google, every version of it was more accurate overall than every version of Bisect (ks-facf-flake-aware-bisect).

**Clustering.**
- Chromium's LUCI Analysis clusters flaky failures and shows each cluster's bug and its failure counts by context (ks-chromium-luci-analysis).

**Exclusive classification in a tracker.**
- GitLab's scoped labels let a work item hold only one value per key (ks-gitlab-scoped-labels-exclusive).

How the options compare:
- Runner-level retry (Playwright, Surefire, Bazel, GitLab) gives a same-run signal cheaply, but can hide real faults (see the expert's view).
- History-based detection (Develocity, Trunk, Buildkite, CircleCI, Datadog) needs data from many runs, but tells broken apart from flaky.
- Flake-aware culprit finding beats plain bisect when the failing test may itself be flaky.

## Platform guidelines

**Web.**
- Playwright's CI guide has the developer download the HTML report artifact from CI, then open its trace and inspect each action to find out why a test failed (pg-playwright-ci-artifacts).

**Python runtime.**
- pytest says a flaky test relies on system state that is not properly controlled (pg-pytest-flaky-definition).
- It says rerunning failed tests mitigates flakiness by giving tests more chances to pass (pg-pytest-rerun-mitigates).
- `xfail` takes a `reason` and has a strict mode (pg-pytest-xfail-reason). This supports known-failure-marked-expected-with-reason at MAY.
- pytest also warns that xfail on a flaky test is "a manual quarantine, and is rather dangerous to use permanently" (pg-pytest-xfail-dangerous).

**Microsoft (Azure DevOps).**
- Azure DevOps defines a flaky test as one that gives different outcomes with no change to the code or the environment. It marks a test flaky when it fails first and passes on a rerun (pg-azure-flaky-definition).
- It leaves resolution to manual analysis: bug creation, or marking and unmarking the test flaky (pg-azure-resolution-manual).
- It warns that flaky tests are a barrier to finding real problems (pg-azure-flaky-hides-real-problems).

Windows has no bearing on this topic beyond Azure DevOps; no Windows-specific runner guidance was found or needed.

**GitHub.**
- A re-run uses the same commit SHA and ref as the original run, and can enable debug logging (pg-github-rerun-same-sha). This is the mechanism for rerunning on the same revision.

**Android and Firebase.**
- Firebase Test Lab reports canceled runs and infrastructure errors as inconclusive, not as failures, and infrastructure errors do not trigger its deflake reruns (pg-firebase-inconclusive-infra).
- Its troubleshooting guide says to retry the test to verify the failure is reproducible, and to check the status dashboard for outages (pg-firebase-retry-reproducible).
- Android Test Orchestrator runs each test in its own Instrumentation, so a crash takes down only its own test (pg-android-orchestrator-isolates-crashes). That keeps the rest of the run's results available to the triager.

**Apple (Xcode).**
- Xcode's "retry on failure" mode reruns a test until it passes, up to a maximum, and its repetition modes help catch a nondeterministic failure in the debugger (pg-apple-retry-on-failure).
- Apple warns that "retrying failures can hide problems in the actual product" (pg-apple-retry-hides-product-problems).
- It suggests turning retry on temporarily in CI, where the failure occurs, to gather data (pg-apple-ci-temporary-retry).

**Bazel.**
- Bazel gives tests a separate file for failures that originate in the testing infrastructure, and says that file is not a general way to report flaky failures (pg-bazel-infra-failure-file).

**Chromium.**
- To reproduce a flake, replicate the failing bot's environment as closely as possible, copy its build arguments and repeat the test many times. Also consider bugs in the system or the test infrastructure (pg-chromium-replicate-bot).

**Databases.** No database owner publishes guidance on test-failure triage. The topic does not depend on any database.

## The expert's view

**Most new failures are flaky, and flakiness is common.**
- Google (2016): about 1.5% of all test runs report a flaky result, defined as both a pass and a fail on the same code, and almost 16% of tests show some flakiness (ev-google-2016-flaky-rate).
- About 84% of the pass-to-fail transitions Google observes involve a flaky test (ev-google-2016-transitions).
- Google (2017): of about 4.2 million tests, about 63 thousand had a flaky run in a week. The rate rose from 0.5% of small tests to 1.6% of medium and 14% of large (ev-google-2017-size-rates).
- Lam et al. (ISSTA 2019) studied five Microsoft CloudBuild projects over 30 days. On average 27.4% of builds exhibited flaky tests, and around 4.6% of tests flaked (ev-lam-build-rate).

**But "flaky" is not "harmless". This is what people most often get wrong.**
- Developers dismiss a failure as flaky and later find it was legitimate (ev-google-2016-dismissed-as-flaky).
- When the root cause is nondeterminism in production code, ignoring the test means ignoring a production bug (ev-google-2017-production-nondeterminism).
- Flakiness "is not just a problem of tests" (ev-eck-not-just-tests).
- A rerun that passes might hide a real bug (ev-lam-rerun-hides-bug), and flaky tests can hide real bugs (ev-luo-hide-real-bugs).
- Flaky failures should not be ignored, any more than any failure should (ev-parry-not-ignored).
- Google's own "fail only after three in a row" mechanism cut false positives, but taught developers to ignore flakiness (ev-google-2016-three-in-a-row).
- In a comment reply, the 2017 Google author puts the share of newly flaky, traceable tests caused by a production bug at about one sixth. That figure has no disclosed method (ev-google-2017-one-sixth-production).
- Together these support pass-on-retry-does-not-clear-a-bug at SHOULD NOT.

**Reproduce where it failed.**
- Lam et al. reran flaky tests 100 times locally: 86% were flaky only in CI, and 97 of 311 cloud failures did not reproduce locally at all (ev-lam-ci-only-flaky).
- A rerun can fail for the same reason every time and never show the flaky outcome (ev-parry-rerun-may-not-expose). So a repeat failure is strong, but not conclusive, evidence of a deterministic failure.
- Reproducing the failure and finding its cause are developers' main challenges with flaky tests (ev-eck-reproduction-hard).

**Deterministic baseline.**
- An unmodified test is expected to always pass or always fail on the same code (ev-luo-always-pass-or-fail). So a test that fails on every run is treated as broken, not flaky.

**Know the common causes.**
- Luo et al. classified 161 of 201 flaky-fix commits from 51 projects. The top causes were Async Wait (45%), Concurrency (20%) and Test Order Dependency (12%) (ev-luo-root-causes).
- Recording the category is supported at MAY.

**State confidence honestly.**
- Meta's engineers argue that every real test is flaky to some degree, so the question is how flaky a test is. Their model cannot say whether a given failure came from the code, the state of the world or flakiness (ev-meta-all-tests-flaky).
- That is the case for verdicts that state their confidence and its basis, and for an uncertain outcome when the evidence does not settle the question.

**Trust erodes.**
- Flaky tests lead developers to trust test output less and disregard it (ev-eck-trust-erodes).
- Martin Fowler, a secondary source, calls a non-deterministic test "infectious". He advises quarantining it but fixing it quickly, and never waiting on asynchronous work with bare sleeps (ev-fowler-quarantine-fix).
