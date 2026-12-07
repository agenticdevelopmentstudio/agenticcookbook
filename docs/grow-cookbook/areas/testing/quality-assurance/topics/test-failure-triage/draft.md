---
id: 4825088c-7d3a-4ef3-8c1b-c5b70b88da0d
title: "Test Failure Triage"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Triaging a failed test: gather evidence, rerun on the same code, give one disposition from a fixed set, cite what was observed, state confidence, then act."
platforms: []
tags:
  - testing
  - triage
  - flaky
  - ci
  - failure-classification
  - culprit-finding
depends-on: []
related:
  - 4f5fe9ef-1bf8-4354-92c7-92d9e28673b8
  - 05d00147-5c49-42d8-bdbd-cf8fd7dc2379
  - 2041fbd9-d210-485e-9a3a-b2d8295ed924
  - f77eeffe-2699-4028-9195-4bfc23c75e91
references:
  - https://playwright.dev/docs/test-retries
  - https://playwright.dev/docs/trace-viewer-intro
  - https://playwright.dev/docs/ci-intro
  - https://playwright.dev/docs/test-annotations
  - https://docs.pytest.org/en/stable/explanation/flaky.html
  - https://docs.pytest.org/en/stable/how-to/skipping.html
  - https://maven.apache.org/surefire/maven-surefire-plugin/examples/rerun-failing-tests.html
  - https://docs.develocity.ai/flaky-test-detection/
  - https://bazel.build/reference/be/common-definitions
  - https://bazel.build/reference/test-encyclopedia
  - https://developer.apple.com/videos/play/wwdc2021/10296/
  - https://developer.android.com/training/testing/instrumented-tests/androidx-test-libraries/runner
  - https://firebase.google.com/docs/test-lab/troubleshooting?hl=en
  - https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs
  - https://learn.microsoft.com/en-us/azure/devops/pipelines/test/flaky-test-management
  - https://handbook.gitlab.com/handbook/engineering/testing/pipeline-triage
  - https://handbook.gitlab.com/handbook/engineering/testing/guide-to-e2e-test-failure-issues
  - https://docs.gitlab.com/development/testing_guide/unhealthy_tests/
  - https://docs.gitlab.com/user/project/labels/
  - https://buildkite.com/resources/changelog/189-test-analytics-now-automatically-detects-flaky-tests
  - https://circleci.com/docs/guides/insights/insights-tests/
  - https://docs.datadoghq.com/tests/flaky_management/
  - https://docs.trunk.io/flaky-tests/detection
  - https://git-scm.com/docs/git-bisect
  - https://hackthology.com/flake-aware-culprit-finding.html
  - https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html
  - https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html
  - https://firefox-source-docs.mozilla.org/testing/sheriffed-intermittents/index.html
  - https://wiki.mozilla.org/Sheriffing/How_To/Intermittent_bugs
  - https://wiki.mozilla.org/Sheriffing/How_To/Treeherder
  - https://chromium.googlesource.com/chromium/src/+/refs/tags/112.0.5598.1/docs/sheriff.md
  - https://chromium.org/chromium-os/developer-library/guides/testing/breakages-and-flakes
  - https://chromium.googlesource.com/chromium/src.git/+/HEAD/docs/testing/gtest_flake_tips.md
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
  - https://www.dni.gov/files/documents/ICD/ICD-203.pdf
  - https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html
  - https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html
  - https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/
  - https://huang.isis.vanderbilt.edu/cs8395/paper/flakytest.pdf
  - https://www.microsoft.com/en-us/research/wp-content/uploads/2019/11/LamETAL19RootFinder.pdf
  - https://ar5iv.labs.arxiv.org/html/1907.01466
  - https://o-parry.github.io/papers/2021a.pdf
  - https://martinfowler.com/articles/nonDeterminism.html
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Test Failure Triage

Before anyone fixes a failed automated test, gather its evidence and give the failure exactly one disposition from a fixed set: a product bug, a bug in the test, a flake, an environment fault, a test made stale by an intended behavior change, or uncertain. Each verdict states what was observed and where, cites the signal its disposition rests on, and says how confident it is. A pass on retry marks a test flaky but does not clear the product of a bug, and a failure the evidence cannot settle stays uncertain rather than being forced into a class. The classification comes first, and its result decides what is done about the failure, such as filing the bug or reverting the change that introduced it.

This guideline covers how any team that tests a product triages a failed automated test: who triages it, what evidence is gathered first, which disposition the failure is given, what separates each disposition from the others, and how the verdict states its evidence and its confidence. A *site* is a system the team tests, such as a web site or an app. What happens to a test once it is known to be flaky (quarantine, the retry rule, the fix-or-delete lifecycle) belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8) and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379); production incidents belong to [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924); tracking the bug a triage turns up belongs to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91). Following this guideline means keeping every MUST rule below, keeping each SHOULD rule or stating why a triage departs from it, and using each MAY rule where it helps.

## Rules

- **named-triage-rotation-owns-failures**: A team SHOULD name who triages the failures on the branches it watches: a person, a rotation or the team responsible for the test. (claims: bp-gitlab-triage-owned-by-team, bp-chromium-sheriff-role, bp-firefox-sheriffs-triage-owner)
- **every-failure-gets-one-disposition**: Every failure, infrastructure failures included, SHOULD be put to triage and given exactly one disposition at a time, so that no failure is left unclassified and none carries two classes at once. (claims: bp-gitlab-issue-for-each-failure, bp-gitlab-categorize-failure, ks-gitlab-scoped-labels-exclusive, bp-firefox-new-failures-all)
- **disposition-from-fixed-set**: Each disposition SHOULD be one value from a fixed, named set of classes that keeps a bug in the test code apart from a bug in the application and covers a product bug, a bug in the test, a test made stale by an application change, a flake, an environment fault, and a value that holds the failure open while it is investigated. (claims: bp-gitlab-failure-labels, bp-gitlab-categorize-failure, bp-gitlab-investigating-default-label, bp-gitlab-broken-test-definition, bp-istqb-anomaly-may-be-other, ks-gitlab-scoped-labels-exclusive)
- **never-force-a-verdict**: Where the evidence does not settle which disposition a failure has, the triager SHOULD give it the uncertain disposition rather than force it into another. (claims: bp-gitlab-investigating-default-label, bp-firefox-assumed-intermittent, bp-gitlab-e2e-sporadic-ambiguous, ev-meta-all-tests-flaky)
- **gather-failure-artifacts-before-classifying**: Before giving a failure a disposition, the triager SHOULD gather the evidence the runner and the CI system keep for it: the relevant log lines and stack trace, the screenshots, trace or video, the test's recent failure history, and the results of the rest of the run. (claims: ks-playwright-trace-first-retry, pg-playwright-ci-artifacts, bp-gitlab-e2e-screenshot-exception, bp-gitlab-e2e-frequency, bp-firefox-failure-history, bp-istqb-defect-report-contents, ks-chromium-luci-analysis, pg-android-orchestrator-isolates-crashes)
- **evidence-states-what-was-observed**: A verdict SHOULD state what was observed and where, the test object and environment, with the relevant log lines copied in, and keep those statements clearly apart from its assumptions and its judgments about them. (claims: bp-mozilla-separate-facts, bp-icd203-distinguish-information-judgment, bp-istqb-defect-report-contents)
- **bug-names-observed-misbehavior**: A product-bug verdict SHOULD state the observed (actual) result against the expected result, the steps that reproduce it, and the test object and environment it was seen in. (claims: bp-mozilla-observed-expected, bp-gitlab-bug-expected-actual, bp-istqb-defect-report-contents)
- **rerun-on-same-revision-before-calling-flake**: Before calling a failure a flake, the triager SHOULD rerun the failing test on the same revision and in the same configuration. (claims: bp-firefox-confirm-failure, pg-github-rerun-same-sha, pg-azure-flaky-definition, ks-surefire-rerun-flaky, pg-apple-retry-on-failure, pg-firebase-retry-reproducible)
- **flake-cites-same-code-history**: A flake verdict MUST cite outcome history on unchanged code that shows the test both failing and passing, such as a pass on retry or a failure and a pass on the same revision; that a failure seems intermittent is not a flake verdict. (claims: pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky, bp-gitlab-e2e-sporadic-ambiguous)
- **pass-on-retry-does-not-clear-a-bug**: A triager SHOULD NOT take a pass on retry as showing that the product code is free of the fault the failure exposed. (claims: pg-apple-retry-hides-product-problems, ev-lam-rerun-hides-bug, ev-luo-hide-real-bugs, ev-google-2017-production-nondeterminism, ev-eck-not-just-tests, ev-parry-not-ignored, ev-google-2016-three-in-a-row)
- **distinguish-broken-from-flaky-by-failure-pattern**: A test that fails on every run of the same revision SHOULD be treated as failing deterministically, not as a flake, however many failures it has had. (claims: ks-playwright-flaky-status, ks-datadog-broken-test, ks-trunk-broken-over-flaky, ks-circleci-deterministic, ev-luo-always-pass-or-fail)
- **reproduce-in-the-failing-environment**: A triager SHOULD try to reproduce a failure in the environment where it failed, such as the CI pipeline, and not only on a local machine. (claims: ev-lam-ci-only-flaky, pg-chromium-replicate-bot, bp-gitlab-e2e-live-environment, pg-apple-ci-temporary-retry, ev-parry-rerun-may-not-expose)
- **separate-infrastructure-outcomes-from-test-failures**: A failure the test infrastructure caused, such as a canceled run, an infrastructure error or a job that failed before its tests ran, SHOULD be given the environment disposition, kept apart from product bugs and from flakes in the test itself. (claims: pg-firebase-inconclusive-infra, bp-gitlab-infra-not-test-specific, bp-gitlab-environment-definition, pg-bazel-infra-failure-file, bp-firefox-new-failures-all, ev-google-2017-size-rates)
- **environment-verdict-checks-outside-causes**: An environment verdict SHOULD cite evidence that the cause lies outside the test's scope, such as a failure not related to any specific test, an outage on the platform's status dashboard, or the test's subsequent runs passing once the environment recovered. (claims: bp-gitlab-infra-not-test-specific, bp-gitlab-environment-definition, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs)
- **stale-test-distinguished-by-intended-behavior-change**: A failure SHOULD be given the stale-test disposition only when the change it failed on was meant to change the behavior the test checks. (claims: bp-gitlab-stale-test-definition, bp-gitlab-categorize-failure, bp-istqb-anomaly-may-be-other)
- **find-the-change-that-introduced-the-failure**: When a test that passed on an earlier revision fails on a later one, the triager SHOULD identify the change that introduced the failure. (claims: ks-git-bisect, ks-facf-flake-aware-bisect, bp-gitlab-e2e-first-occurrence, bp-gitlab-diff-versions, bp-chromium-sheriff-revert)
- **revert-the-culprit-first**: Once the change that introduced a failure is identified, the team SHOULD revert it where it can, rather than fix forward. (claims: bp-chromiumos-revert-first, bp-chromium-sheriff-revert, bp-mozilla-retrigger-backout)
- **verdict-states-how-reproducible**: A verdict SHOULD say how reproducible the failure is: whether it reproduces at will, occasionally or not at all, and how often it has failed in its recent runs. (claims: bp-mozilla-reproducibility, bp-mozilla-occasional-needs-more, bp-gitlab-e2e-frequency, pg-firebase-retry-reproducible)
- **verdict-states-confidence-and-its-basis**: A verdict SHOULD state how confident it is, the evidence that confidence rests on, and the knowledge gaps that limit it, an uncertain verdict naming the missing evidence that keeps the failure from being settled, such as the further information a failure that reproduces only occasionally needs. (claims: bp-icd203-explain-uncertainty, ev-meta-all-tests-flaky, ks-facf-flake-aware-bisect, bp-mozilla-occasional-needs-more)
- **confidence-on-team-scale**: A verdict's confidence SHOULD be given as a level of the team's `confidence-scale` whose evidence requirement the verdict's evidence meets. (claims: bp-icd203-explain-uncertainty, bp-mozilla-reproducibility, ev-eck-reproduction-hard)
- **verdict-names-what-would-change-it**: A verdict SHOULD identify the indicators that would change it, or change the uncertainty it states. (claims: bp-icd203-indicators, bp-icd203-explain-uncertainty)
- **disposition-decides-the-action**: The action taken on a failure, such as writing the findings into its issue, retrying a job a system failure broke, creating a bug, marking the test flaky or reverting a culprit change, SHOULD follow from its disposition, settled first. (claims: bp-gitlab-results-decide-action, bp-gitlab-categorize-failure, bp-gitlab-findings-in-issue-note, bp-gitlab-retry-system-failure, pg-azure-resolution-manual, bp-chromium-sheriff-revert)
- **time-box-solo-investigation**: A triager MAY time-box a solo search for a failure's root cause, such as GitLab's 20 to 30 minutes, and ask for help once it runs out. (claim: bp-gitlab-timebox)
- **record-flake-cause-category**: A flake verdict MAY record the cause category the evidence points to, such as asynchronous wait, concurrency or test order dependency, or unknown where none is evident. (claims: ks-datadog-flaky-categories, ks-gitlab-unhealthy-categories, ev-luo-root-causes)
- **known-failure-marked-expected-with-reason**: A test whose failure is already known MAY be marked as expected to fail, with the reason recorded beside the mark. (claims: pg-pytest-xfail-reason, pg-pytest-xfail-dangerous)

## Slots

- `confidence-scale`: the scale a triage verdict states its confidence on, and the evidence each of its top levels requires, named by `confidence-on-team-scale`; no source fixes it. It takes a numeric range, such as 1 to 10 with a 9 or 10 only where the evidence describes an actual reproduction and states the mechanism (the team's earlier setting), or a set of named levels, such as low, moderate and high, each with the evidence its top levels rest on, such as a reproduction of the failure or a stated mechanism.

## Triaging a failed test

This section is informative: it shows one way to keep the rules, not a required method.

1. Know who triages. At GitLab the team that owns the failing test triages it; Chromium names sheriffs who triage open test failures and flakes; Firefox sheriffs decide whether a failure is a regression or intermittent and pass frequent ones to the component's triage owner.
2. Gather the evidence first. Put the relevant log lines, dumps, screenshots or recordings into the record, with the test object and the environment it ran in. Collect what the runner keeps:
   - Playwright records a trace on the first retry in CI, holding the log, source, network, errors and console for each step, and its CI guide has the HTML report downloaded from the run so the trace can be opened.
   - GitLab's end-to-end guide starts with the screenshot and the exception the run kept, then reads how often the test has failed recently.
   - Mozilla compares the failure history across platform, build type and test variant, and Chromium's LUCI Analysis clusters flaky failures with their bug and failure counts.
   - Android Test Orchestrator runs each test in its own Instrumentation instance, so one crash does not hide the rest of the suite's results.
3. Rerun on the same revision. GitHub Actions reruns only the failed jobs, on the same commit SHA and ref, with debug logging if asked. Xcode repeats a test until its first failure, until its first pass, or a fixed number of times; its retry-on-failure mode reruns a test until it passes, up to a maximum. Maven Surefire's `rerunFailingTestsCount` reruns a failure and counts a test that passes on a rerun as flaky.
4. Read the rerun one way only. A pass shows the test is flaky. Continued failure leaves it either a deterministic failure or a flake that did not show; a rerun can fail for the same reason each time and never expose the flaky outcome.
5. Reproduce where it failed. Rerun in CI, or in an environment set up like it, before concluding from a local run. Chromium replicates the failing bot's environment and build arguments and repeats the test many times; Apple suggests turning retry on temporarily in CI to gather data.
6. Tell the dispositions apart:
   - **Product bug**: the system under test misbehaved; name the actual result against the expected one and where it was seen.
   - **Bug in the test**: the test code itself is wrong, not the application code.
   - **Flake**: the outcome differs on unchanged code; cite that history. A race visible in the error points to a likely cause, but a sporadic race may equally be instability in the application, so it does not stand in for that history. Hand the test to the flaky-test lifecycle in [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8).
   - **Environment fault**: the infrastructure failed, not the test; a canceled run, an infrastructure error or a job that failed before its tests ran point here. Firebase Test Lab reports a canceled run or an infrastructure error as inconclusive, separate from failure, and its troubleshooting guide checks the status dashboard for known outages.
   - **Stale test**: the behavior the test checks was changed on purpose. A *spec-rot* verdict is this disposition under another name, the *spec* being the failed test.
   - **Uncertain**: the evidence does not settle it; say what is missing.
7. For a new failure, find the change that introduced it. `git bisect` binary-searches between a known good and a known bad revision; its run mode lets a script mark an untestable revision (exit code 125) so it is skipped. Plain bisection assumes the test is deterministic; where the failing test may itself be flaky, Google's Flake Aware Culprit Finding was more accurate than bisection. Once found, Chromium sheriffs revert the culprit where they can.
8. Where the failure is known and accepted, mark it expected. pytest's `xfail` takes a `reason`, and its strict mode fails the suite if the test unexpectedly passes; pytest warns that xfail on a flaky test is a manual quarantine and rather dangerous to use permanently.
9. State the verdict: the disposition, the observed evidence apart from the inference, the confidence, what it rests on and what would change it. Say how reproducible the failure is.
10. Act on the result: write the findings into the failure's issue, retry a job a system failure broke, or create the bug. GitLab suggests asking for help after 20 to 30 minutes of solo root-cause hunting.

Tools that classify failures include Datadog, Trunk and Meta's model. Datadog Flaky Test Management sorts flaky tests into cause categories, with an Unknown category. Trunk Flaky Tests labels each test broken, flaky or healthy, with broken taking precedence over flaky. Meta's engineers treat every real test as flaky to some degree, and their model cannot say whether a given failure came from the code, the state of the world or flakiness.

## Examples

This section is informative; the verdicts below are illustrations, not a required format.

A flake verdict:

```text
Disposition: flake
Observed: checkout total test failed on revision a1b2c3d; the same test passed on rerun
  of a1b2c3d in the same CI job. Log lines copied from the failing run:
    AssertionError: expected 3 items, got 2
      at tests/checkout/total.spec.ts:42
      at CheckoutPage.assertItemCount (tests/pages/checkout.ts:88)
History: failed 4 times and passed 120 times on the main branch in the last 14 days, all on unchanged code.
Reproducible: occasionally; not yet on demand.
Cause category: asynchronous wait (the assertion runs before the cart update request completes).
Confidence: moderate, on the team's confidence-scale.
  Rests on the same-revision pass and the history; not yet reproduced
  on demand, so a product-side race in the cart update is not ruled out.
Would change it: a reproduction showing the cart update finishing late in the product.
```

An uncertain verdict:

```text
Disposition: uncertain
Observed: login test timed out once on revision 9f8e7d6; no trace was recorded and the rerun passed.
Missing: a trace or screenshot of the failing run, and whether other tests on the same runner
  failed in that window. Either would separate a flake from an environment fault.
Confidence: low, on the team's confidence-scale.
  One timeout and one passing rerun; no trace and no runner-wide signal.
```

## What a reviewer looks for

Checks that every failure has exactly one disposition from the fixed set, and that a failure the evidence does not settle is uncertain rather than forced. Checks that each verdict's evidence states what was observed and where, with the relevant log lines copied in, apart from inference; that a product-bug verdict names the actual and expected result, where it was seen and the steps that reproduce it; that a bug in the test is kept apart from a product bug; that a flake verdict cites a failure and a pass of the test on unchanged code and does not rest on a race seen in the error alone; that an environment verdict cites evidence that the cause lies outside the test's scope, such as a failure not tied to one test, an outage on the platform's status dashboard, or subsequent runs passing once the environment recovered; and that a stale-test verdict rests on the intended behavior change it should rest on. Checks that the verdict states the basis and gaps of its confidence, that an uncertain verdict names the missing evidence, and that the confidence stays within the team's scale, at a level whose evidence requirement the verdict meets. Checks that each verdict says how reproducible the failure is and what would change it. Checks that the evidence was gathered and the test rerun on the same revision, in the failing environment, before a flake was called; that a pass on retry was not taken to clear the product; that a new failure's introducing change was sought and reverted where it could be; that someone is named to triage; and that each action taken on a failure followed from its disposition.

## A complete review must establish

- Each MUST rule is kept, with no exception: `flake-cites-same-code-history`.
- Each SHOULD rule is kept or its departure is stated: `named-triage-rotation-owns-failures`, `every-failure-gets-one-disposition`, `disposition-from-fixed-set`, `never-force-a-verdict`, `gather-failure-artifacts-before-classifying`, `evidence-states-what-was-observed`, `bug-names-observed-misbehavior`, `rerun-on-same-revision-before-calling-flake`, `pass-on-retry-does-not-clear-a-bug`, `distinguish-broken-from-flaky-by-failure-pattern`, `reproduce-in-the-failing-environment`, `separate-infrastructure-outcomes-from-test-failures`, `environment-verdict-checks-outside-causes`, `stale-test-distinguished-by-intended-behavior-change`, `find-the-change-that-introduced-the-failure`, `revert-the-culprit-first`, `verdict-states-how-reproducible`, `verdict-states-confidence-and-its-basis`, `confidence-on-team-scale`, `verdict-names-what-would-change-it`, `disposition-decides-the-action`.
- Each MAY rule is noted where it was used: `time-box-solo-investigation`, `record-flake-cause-category`, `known-failure-marked-expected-with-reason`.

## A build must establish

- `named-triage-rotation-owns-failures`: a person, rotation or responsible team is named to triage.
- `every-failure-gets-one-disposition`: each failure, infrastructure failures included, holds exactly one disposition at a time.
- `disposition-from-fixed-set`: each disposition is one value of a fixed, named set of classes that covers a product bug, a bug in the test, a test made stale by an application change, a flake, an environment fault and a value that holds the failure open while it is investigated, with a bug in the test code a class apart from a product bug.
- `never-force-a-verdict`: each failure the evidence does not settle is uncertain.
- `gather-failure-artifacts-before-classifying`: the log lines, artifacts, history and run results were gathered before the disposition.
- `evidence-states-what-was-observed`: each verdict states what was observed and where, the test object and environment, with the relevant log lines copied in, apart from assumption and judgment.
- `bug-names-observed-misbehavior`: each product-bug verdict states the actual against the expected result, the steps that reproduce it, and the test object and environment it was seen in.
- `rerun-on-same-revision-before-calling-flake`: each flake was rerun on the same revision and configuration first.
- `flake-cites-same-code-history`: each flake verdict cites a failure and a pass of the test on unchanged code.
- `pass-on-retry-does-not-clear-a-bug`: no verdict treats a pass on retry as clearing the product code.
- `distinguish-broken-from-flaky-by-failure-pattern`: no test failing on every run of one revision is called a flake.
- `reproduce-in-the-failing-environment`: reproduction was tried in the environment where the failure happened.
- `separate-infrastructure-outcomes-from-test-failures`: each infrastructure-caused failure is an environment fault, not a bug or flake.
- `environment-verdict-checks-outside-causes`: each environment verdict cites evidence outside the test's scope, such as a failure not tied to one test, a status-dashboard outage or passing subsequent runs.
- `stale-test-distinguished-by-intended-behavior-change`: each stale-test verdict rests on a change meant to alter the checked behavior.
- `find-the-change-that-introduced-the-failure`: each new failure names the change that introduced it, or says why it is not yet known.
- `revert-the-culprit-first`: each identified culprit change was reverted where it could be, or the verdict says why it was not.
- `verdict-states-how-reproducible`: each verdict says whether the failure reproduces at will, occasionally or not at all, and how often it has failed in its recent runs.
- `verdict-states-confidence-and-its-basis`: each verdict states its confidence, its basis and its gaps, and each uncertain verdict names the missing evidence.
- `confidence-on-team-scale`: each verdict's confidence is a level of the team's `confidence-scale` whose evidence requirement its evidence meets.
- `verdict-names-what-would-change-it`: each verdict names what would change it or its uncertainty.
- `disposition-decides-the-action`: each action taken on a failure, such as filing a bug, marking the test flaky or reverting a culprit, follows from its disposition, settled first.
- `time-box-solo-investigation`: where used, the solo search for a root cause ended in a request for help when its time ran out.
- `record-flake-cause-category`: where used, each flake's cause category is recorded.
- `known-failure-marked-expected-with-reason`: where used, each expected-failure mark carries its reason.

## Rationale

This section is informative. A failed test is either a fault in the product, a fault in the test or a fault in what runs it, and acting on the wrong one wastes the fix or ships the bug. GitLab's triager sorts each failure into a stale test, a bug in the test, a bug in the application or a flaky test before acting on it, records the class as one scoped label from a fixed list that holds one value at a time, and Treeherder classifies every new failure, infrastructure failures included. The ISTQB syllabus adds that an anomaly may be a real defect or something else, such as a false-positive result or a change request.

The rules on evidence come from bug-writing and analytic practice: Mozilla's guidelines ask for the observed and expected result with facts kept apart from speculation, GitLab and ISTQB ask for the expected and actual behaviour with the steps to reproduce, and ICD 203 separates information from judgment. A flake is defined by its history on unchanged code in every runner and CI system read: Playwright, Maven Surefire, Azure DevOps, CircleCI, Gradle Develocity, Trunk, Buildkite and Firebase Test Lab, whose troubleshooting guide reruns a failed test in Test Lab and recommends its flaky-attempts option to detect flaky behaviour. GitLab warns that a sporadic failure may equally be instability in the application, such as a race condition, which is why a failure that only seems intermittent is not a flake verdict. The rerun separates the classes one way only, as Parry et al. note: a rerun can fail for the same reason every time and never show the flaky outcome, so a failing rerun does not settle the class. That is why an unsettled failure stays uncertain: GitLab holds a failure under an investigating label until the evidence settles it, Mozilla records the common error of assuming a regression is intermittent, and Meta's model cannot say whether a given failure came from the code, the state of the world or flakiness.

A pass on retry still does not clear the product: Apple warns that retrying failures can hide problems in the actual product, Lam et al. and Luo et al. warn that a passing rerun may hide a real bug, Google notes that when a flaky test's root cause is nondeterminism in the production code, ignoring the test means ignoring a production bug, Eck et al. confirm that flakiness can lie in the production code, and Parry et al. conclude that flaky failures should not be ignored any more than any failure should. At Microsoft, Lam et al. found 86% of flaky tests rerun 100 times locally were flaky only in CI, which is why reproduction is tried where the failure happened.

Infrastructure produces failures of its own. Firebase Test Lab reports canceled runs and infrastructure errors as inconclusive, Bazel gives infrastructure failures a file of their own, and GitLab separates failures not related to any specific test from test failures. Larger tests are flakier: at Google 0.5% of small, 1.6% of medium and 14% of large tests were flaky over a week. A stale test is told apart by intent: GitLab defines it as a test a change in the application code broke, so the test, not the application, needs updating. No source requires a stale-test verdict to carry the new assertion, and the name of that disposition is open: GitLab calls it a stale test and ISTQB's nearest outcome is a change request, and this guideline uses GitLab's name.

Flakiness is common, which is why the evidence matters: Google saw about 1.5% of all test runs report a flaky result, and Lam et al. found 27.4% of builds in five Microsoft CloudBuild projects exhibit flaky tests. In published triage the triager acts on the verdict, filing bugs, disabling tests and reverting culprits: GitLab opens an issue for each failure and retries a job a system failure broke, Azure DevOps leaves the triager to create a bug or mark the test flaky, pytest calls an xfail mark on a flaky test a manual quarantine, Martin Fowler advises quarantining a non-deterministic test, and Chromium and Mozilla revert culprits. That answers whether triage changes nothing, a question once left open: it does, and the classification made first decides the action. Finding the culprit and reverting it first follows Chromium, whose sheriffs identify the culprit change and revert it where they can, and ChromiumOS, which calls itself a revert-first project. ICD 203 asks a judgment to explain its uncertainty and its confidence in the basis, and to identify the indicators that would change it; Mozilla asks a report to say whether a bug reproduces at will, occasionally or not at all.

Most new rules are recommendations because their sources are single publishers' guidance or a standard from outside software: a team may depart from one where it states why, for example a team with no CI history to cite or no way to reproduce in CI. The cause category and the expected-failure mark are options, used where a team's tooling records them. The time-box is one organization's figure, so it is an option too. ICD 203 supports naming the missing evidence at SHOULD, not as a must-hold check. No source sets a 1-10 confidence scale or ties its top values to a reproduction and a mechanism.

## References

This section is informative; every reference below is informative, and none is normative.

- Playwright, *Retries*, *Trace viewer*, *Setting up CI* and *Annotations*: https://playwright.dev/docs/test-retries, https://playwright.dev/docs/trace-viewer-intro, https://playwright.dev/docs/ci-intro, https://playwright.dev/docs/test-annotations
- pytest, *How to use skip and xfail* and *Flaky tests*: https://docs.pytest.org/en/stable/how-to/skipping.html, https://docs.pytest.org/en/stable/explanation/flaky.html
- Maven Surefire, *Rerun failing tests*: https://maven.apache.org/surefire/maven-surefire-plugin/examples/rerun-failing-tests.html
- Gradle Develocity, *Flaky test detection*: https://docs.develocity.ai/flaky-test-detection/
- Bazel, *Common definitions* and *Test encyclopedia*: https://bazel.build/reference/be/common-definitions, https://bazel.build/reference/test-encyclopedia
- Apple, WWDC21 *Diagnose unreliable code with test repetitions*: https://developer.apple.com/videos/play/wwdc2021/10296/
- Android, *AndroidJUnitRunner*: https://developer.android.com/training/testing/instrumented-tests/androidx-test-libraries/runner
- Firebase Test Lab, *Troubleshooting*: https://firebase.google.com/docs/test-lab/troubleshooting?hl=en
- GitHub Actions, *Re-running workflows and jobs*: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs
- Azure DevOps, *Manage flaky tests*: https://learn.microsoft.com/en-us/azure/devops/pipelines/test/flaky-test-management
- GitLab Handbook, *Pipeline triage* and *Guide to e2e test failure issues*: https://handbook.gitlab.com/handbook/engineering/testing/pipeline-triage, https://handbook.gitlab.com/handbook/engineering/testing/guide-to-e2e-test-failure-issues
- GitLab Docs, *Unhealthy tests* and *Labels*: https://docs.gitlab.com/development/testing_guide/unhealthy_tests/, https://docs.gitlab.com/user/project/labels/
- Buildkite, *Test Analytics now automatically detects flaky tests*: https://buildkite.com/resources/changelog/189-test-analytics-now-automatically-detects-flaky-tests
- CircleCI, *Test insights*: https://circleci.com/docs/guides/insights/insights-tests/
- Datadog, *Flaky Test Management*: https://docs.datadoghq.com/tests/flaky_management/
- Trunk, *Flaky test detection*: https://docs.trunk.io/flaky-tests/detection
- Git, *git-bisect*: https://git-scm.com/docs/git-bisect
- *Flake Aware Culprit Finding*: https://hackthology.com/flake-aware-culprit-finding.html
- Mozilla, *Bug writing guidelines*: https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html
- Mozilla sheriffing: https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html, https://firefox-source-docs.mozilla.org/testing/sheriffed-intermittents/index.html, https://wiki.mozilla.org/Sheriffing/How_To/Intermittent_bugs, https://wiki.mozilla.org/Sheriffing/How_To/Treeherder
- Chromium, *Sheriffing*, *Breakages and flakes* and *gtest flake tips*: https://chromium.googlesource.com/chromium/src/+/refs/tags/112.0.5598.1/docs/sheriff.md, https://chromium.org/chromium-os/developer-library/guides/testing/breakages-and-flakes, https://chromium.googlesource.com/chromium/src.git/+/HEAD/docs/testing/gtest_flake_tips.md
- ISTQB, *Certified Tester Foundation Level Syllabus* v4.0.1: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
- ODNI, *ICD 203 Analytic Standards*: https://www.dni.gov/files/documents/ICD/ICD-203.pdf
- Google Testing Blog, *Flaky Tests at Google and How We Mitigate Them* (2016) and *Where do our flaky tests come from?* (2017): https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html, https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html
- Meta Engineering, *Probabilistic flakiness*: https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/
- Luo et al., *An Empirical Analysis of Flaky Tests* (FSE 2014): https://huang.isis.vanderbilt.edu/cs8395/paper/flakytest.pdf
- Lam et al., *Root causing flaky tests in a large-scale industrial setting* (ISSTA 2019): https://www.microsoft.com/en-us/research/wp-content/uploads/2019/11/LamETAL19RootFinder.pdf
- Eck et al., *Understanding Flaky Tests: The Developer's Perspective* (ESEC/FSE 2019): https://ar5iv.labs.arxiv.org/html/1907.01466
- Parry et al., *A Survey of Flaky Tests* (TOSEM 2021): https://o-parry.github.io/papers/2021a.pdf
- Martin Fowler, *Eradicating Non-Determinism in Tests*: https://martinfowler.com/articles/nonDeterminism.html

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | The intro defines the terms the rules kept as the owner's text use: finding, spec-rot, spec, suggested_fix, confidence and site |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: test-failure triage, researched and written roled; every rule cites its research |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
