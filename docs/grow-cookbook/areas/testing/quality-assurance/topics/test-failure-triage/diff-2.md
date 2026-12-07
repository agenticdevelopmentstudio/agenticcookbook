--- draft-1.md
+++ draft.md
@@ -102,18 +102,17 @@
 
 - **evidence-states-what-was-observed**: A verdict SHOULD keep the facts observed in the failure apart from the speculation, assumptions and judgments drawn from them (claims: bp-mozilla-separate-facts, bp-icd203-distinguish-information-judgment)
 - **bug-names-observed-misbehavior**: A product-bug verdict SHOULD state the actual result against the expected one, the steps that reproduce it and the environment it was seen in (claims: bp-mozilla-observed-expected, bp-gitlab-bug-expected-actual, bp-istqb-defect-report-contents)
-- **flake-cites-history-or-race**: A flake verdict MUST cite the test's outcome history on unchanged code, such as a pass on retry or both a failure and a pass on the same revision, or a race visible in the error; that a failure seems intermittent is not a flake verdict (claims: pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky, bp-gitlab-e2e-sporadic-ambiguous, ks-gitlab-unhealthy-categories, ev-luo-root-causes)
+- **flake-cites-same-code-history**: A flake verdict MUST cite the test's outcome history on unchanged code, such as a pass on retry or both a failure and a pass on the same revision; that a failure seems intermittent is not a flake verdict (claims: pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky, bp-gitlab-e2e-sporadic-ambiguous)
 - **environment-verdict-checks-outside-causes**: An environment verdict SHOULD cite a check for a cause outside the test's scope, such as the environment's status page for a known outage, a retry of the test in that environment, or the test's subsequent runs (claims: bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition)
 - **pass-on-retry-does-not-clear-a-bug**: A triager SHOULD NOT take a pass on retry as showing that the product code is free of the fault the failure exposed (claims: pg-apple-retry-hides-product-problems, ev-lam-rerun-hides-bug, ev-luo-hide-real-bugs, ev-google-2017-production-nondeterminism, ev-eck-not-just-tests, ev-parry-not-ignored, ev-google-2016-three-in-a-row, ev-google-2017-one-sixth-production)
 - **record-flake-cause-category**: A flake verdict MAY record the cause category the evidence points to, such as asynchronous wait, concurrency or test order dependency, or unknown where none is evident (claims: ks-datadog-flaky-categories, ks-gitlab-unhealthy-categories, ev-luo-root-causes)
 
 ### Confidence and uncertainty
 
-- **verdict-states-confidence-and-its-basis**: A verdict SHOULD state how confident it is, the evidence that confidence rests on, and the gaps that limit it (claims: bp-icd203-explain-uncertainty, ev-meta-all-tests-flaky, ks-facf-flake-aware-bisect)
+- **verdict-states-confidence-and-its-basis**: A verdict SHOULD state how confident it is, the evidence that confidence rests on, and the knowledge gaps that limit it, an uncertain verdict naming the gaps that keep it open, such as the further information a failure that reproduces only occasionally needs (claims: bp-icd203-explain-uncertainty, ev-meta-all-tests-flaky, ks-facf-flake-aware-bisect, bp-mozilla-occasional-needs-more)
 - **confidence-on-team-scale**: A verdict's confidence SHOULD be given as a level of the team's `confidence-scale` whose evidence requirement the verdict's evidence meets (claims: bp-icd203-explain-uncertainty, bp-mozilla-reproducibility, ev-eck-reproduction-hard)
 - **verdict-states-how-reproducible**: A verdict SHOULD state whether the failure reproduces at will, occasionally or not at all, with how often it has failed recently where the history shows it (claims: bp-mozilla-reproducibility, bp-mozilla-occasional-needs-more, bp-gitlab-e2e-frequency, pg-firebase-retry-reproducible)
 - **verdict-names-what-would-change-it**: A verdict SHOULD name the indicators that would change its uncertainty or alter the verdict itself (claims: bp-icd203-indicators, bp-icd203-explain-uncertainty)
-- **uncertain-names-missing-evidence**: When the evidence leaves a failure unsettled, its verdict SHOULD name the knowledge gaps that keep it open, such as the further information a failure that reproduces only occasionally needs (claims: bp-icd203-explain-uncertainty, bp-mozilla-occasional-needs-more)
 
 ### Who triages and what follows
 
@@ -141,10 +140,10 @@
    - **Product bug**: the application misbehaved. Record the steps to reproduce and the expected and actual results.
    - **Bug in the test**: the test code itself is wrong, not the application.
    - **Stale test**: an intended application change broke the test, which now needs updating. GitLab names the merge request that broke it where it can.
-   - **Flake**: the outcome differs on unchanged code. Hand the test to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8).
+   - **Flake**: the outcome differs on unchanged code. A race seen in the error is a cause category for a flake already shown on unchanged code, not evidence of one; GitLab warns that a race can as easily be application instability. Hand the test to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8).
    - **Environment fault**: a cause outside the test's scope, such as infrastructure, a deployment or an upstream dependency. Firebase Test Lab reports infrastructure errors as inconclusive rather than failed, and its troubleshooting guide checks the status dashboard for outages; GitLab checks the test's subsequent runs and closes a one-off environment issue that does not recur.
    - **Uncertain**: the evidence does not settle it. Say what is missing.
-8. For a new failure, find the culprit. GitLab uses the time of the first occurrence to find the commits and deployments just before it, and diffs the deployed versions. `git bisect` binary-searches history and skips an untestable commit on exit code 125; where the failing test may itself be flaky, Google's Flake Aware Culprit Finding was more accurate than plain bisection. Chromium and Mozilla sheriffs revert or back out the culprit, and ChromiumOS calls itself a revert-first project.
+8. For a new failure, find the culprit. GitLab uses the time of the first occurrence to find the commits and deployments just before it, and diffs the deployed versions. `git bisect` binary-searches history and skips an untestable commit on exit code 125; where the failing test may itself be flaky, Google's Flake Aware Culprit Finding was more accurate than plain bisection. Chromium sheriffs identify the culprit change and revert it where they can, and ChromiumOS calls itself a revert-first project.
 9. Act from the disposition. GitLab writes the findings into a note on the failure's issue and retries a job after a Docker or runner failure; Azure DevOps leaves resolution to manual bug creation or marking the test flaky. GitLab suggests at most 20 to 30 minutes of solo root-cause hunting before asking for help.
 10. Where a known failure is accepted for now, pytest's `xfail` takes a `reason` and has a strict mode that fails the suite if the test unexpectedly passes; pytest also calls xfail on a flaky test a manual quarantine that is dangerous to keep permanently.
 
@@ -187,7 +186,7 @@
 
 This section is informative; the two bars below hold the checklist, and this part covers the calls that take judgement.
 
-- **Forced verdicts:** a flake or environment verdict resting on a failure that "looks intermittent", with no same-code history, status check or subsequent runs behind it, is the error Mozilla and Google both record: a real regression assumed intermittent.
+- **Forced verdicts:** a flake or environment verdict resting on a failure that "looks intermittent", with no same-code history, status check or subsequent runs behind it, is the error Mozilla records: a real regression assumed intermittent.
 - **Retry as clearance:** a verdict that closes a failure because it passed on retry, with nothing said about the product code, falls under `pass-on-retry-does-not-clear-a-bug`.
 - **Test bug or product bug:** look at where the fault lies in the evidence; a wrong assertion or uncontrolled state in the test is a bug in the test, and a change the team meant to make is a stale test, not a product bug.
 - **Observation and inference:** look for inferences written as observations, such as a cause stated as a fact with no log line, trace or rerun behind it.
@@ -195,8 +194,8 @@
 
 ## A complete review must establish
 
-- Each MUST rule is kept, with no exception: `flake-cites-history-or-race`: each flake verdict cites outcome history on unchanged code or a race visible in the error.
-- Each SHOULD and SHOULD NOT rule is kept or its departure is stated: `every-failure-gets-one-disposition`, `disposition-from-fixed-set`, `never-force-a-verdict`, `broken-test-kept-apart-from-product-bug`, `stale-test-distinguished-by-intended-behavior-change`, `separate-infrastructure-outcomes-from-test-failures`, `gather-failure-artifacts-before-classifying`, `rerun-on-same-revision-before-calling-flake`, `reproduce-in-the-failing-environment`, `distinguish-broken-from-flaky-by-failure-pattern`, `find-the-change-that-introduced-the-failure`, `evidence-states-what-was-observed`, `bug-names-observed-misbehavior`, `environment-verdict-checks-outside-causes`, `pass-on-retry-does-not-clear-a-bug`, `verdict-states-confidence-and-its-basis`, `confidence-on-team-scale`, `verdict-states-how-reproducible`, `verdict-names-what-would-change-it`, `uncertain-names-missing-evidence`, `named-triage-rotation-owns-failures`, `disposition-decides-the-action`, `revert-the-culprit-first`.
+- Each MUST rule is kept, with no exception: `flake-cites-same-code-history`: each flake verdict cites outcome history on unchanged code, such as a pass on retry or a failure and a pass on the same revision.
+- Each SHOULD and SHOULD NOT rule is kept or its departure is stated: `every-failure-gets-one-disposition`, `disposition-from-fixed-set`, `never-force-a-verdict`, `broken-test-kept-apart-from-product-bug`, `stale-test-distinguished-by-intended-behavior-change`, `separate-infrastructure-outcomes-from-test-failures`, `gather-failure-artifacts-before-classifying`, `rerun-on-same-revision-before-calling-flake`, `reproduce-in-the-failing-environment`, `distinguish-broken-from-flaky-by-failure-pattern`, `find-the-change-that-introduced-the-failure`, `evidence-states-what-was-observed`, `bug-names-observed-misbehavior`, `environment-verdict-checks-outside-causes`, `pass-on-retry-does-not-clear-a-bug`, `verdict-states-confidence-and-its-basis`, `confidence-on-team-scale`, `verdict-states-how-reproducible`, `verdict-names-what-would-change-it`, `named-triage-rotation-owns-failures`, `disposition-decides-the-action`, `revert-the-culprit-first`.
 - Each rule that names a slot was checked against the team's setting of it: `confidence-on-team-scale` against `confidence-scale`.
 - Each MAY rule is noted where it was used: `record-flake-cause-category`, `time-box-solo-investigation`, `known-failure-marked-expected-with-reason`.
 
@@ -215,15 +214,14 @@
 - `find-the-change-that-introduced-the-failure`: each new failure names the change that introduced it, or says why it is not yet known.
 - `evidence-states-what-was-observed`: each verdict keeps observed facts apart from speculation and judgment.
 - `bug-names-observed-misbehavior`: each product-bug verdict states actual against expected result, the steps to reproduce and the environment.
-- `flake-cites-history-or-race`: each flake verdict cites outcome history on unchanged code or a race in the error.
+- `flake-cites-same-code-history`: each flake verdict cites outcome history on unchanged code, such as a pass on retry or a failure and a pass on the same revision.
 - `environment-verdict-checks-outside-causes`: each environment verdict cites a check for a cause outside the test, such as a status page, a retry or subsequent runs.
 - `pass-on-retry-does-not-clear-a-bug`: no verdict treats a pass on retry as clearing the product code.
 - `record-flake-cause-category`: where used, each flake's cause category is recorded.
-- `verdict-states-confidence-and-its-basis`: each verdict states its confidence, its basis and its gaps.
+- `verdict-states-confidence-and-its-basis`: each verdict states its confidence, its basis and its gaps, and each uncertain verdict names the gaps that keep it open.
 - `confidence-on-team-scale`: each confidence is a level of the team's `confidence-scale` whose evidence requirement the verdict meets.
 - `verdict-states-how-reproducible`: each verdict says whether the failure reproduces at will, occasionally or not at all.
 - `verdict-names-what-would-change-it`: each verdict names what would change its uncertainty or the verdict.
-- `uncertain-names-missing-evidence`: each uncertain verdict names the knowledge gaps that keep it open.
 - `named-triage-rotation-owns-failures`: a person, rotation or responsible team is named to triage.
 - `disposition-decides-the-action`: each action taken on a failure follows from its disposition, settled before the action.
 - `revert-the-culprit-first`: each identified, revertible culprit change was reverted rather than fixed forward.
@@ -234,7 +232,7 @@
 
 This section is informative.
 
-**Why classify first.** The published triage processes read here, GitLab's, Mozilla's and Chromium's, all begin by sorting a failure into one of a few named classes, and GitLab's own guide says the investigation's result is what tells the triager what to do about the failure. GitLab's scoped labels hold one class per failure, and Treeherder classifies every new failure, infrastructure failures included. ISTQB adds that a reported anomaly may turn out to be a false positive or a change request rather than a defect, which is why the bug in the test and the stale test are classes of their own.
+**Why classify first.** GitLab's published triage process begins by sorting each failure into one of a few named classes, ISTQB has defect management analyze and classify each reported anomaly before a response is chosen, and GitLab's own guide says the investigation's result is what tells the triager what to do about the failure. GitLab's scoped labels hold one class per failure, and Treeherder classifies every new failure, infrastructure failures included. ISTQB adds that a reported anomaly may turn out to be a false positive or a change request rather than a defect, which is why the bug in the test and the stale test are classes of their own.
 
 **Why a flake verdict carries a MUST.** Every runner and CI analytics tool read here defines a flaky result as a pass and a fail on the same code: Playwright, Maven Surefire, Azure DevOps, Gradle Develocity, Trunk, Buildkite and CircleCI. Without that evidence a failure is not a flake under any of their definitions, and GitLab warns that a sporadic failure can as easily be application instability.
 
