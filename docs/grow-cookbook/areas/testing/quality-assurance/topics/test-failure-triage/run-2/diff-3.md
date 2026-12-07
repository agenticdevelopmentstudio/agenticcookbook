--- draft-2.md
+++ draft.md
@@ -73,9 +73,9 @@
 
 # Test Failure Triage
 
-Before anyone fixes a failed automated test, gather its evidence, rerun it on the same revision and give the failure one disposition from a fixed set: a product bug, a bug in the test, a test made stale by an intended change, a flake, an environment fault, or uncertain while the evidence is still open. A flake verdict always cites the test's outcome history on unchanged code, a pass on retry never clears the product of a bug, and every verdict keeps what was observed apart from what is inferred, says how reproducible the failure is and how confident the verdict is, and names what would change it.
-
-This guideline covers how a team that tests a product triages a failed automated test: who triages it, what evidence is gathered before a verdict, which disposition the failure is given and what separates the dispositions, how the verdict states its evidence, its reproducibility and its confidence, and how the verdict decides what is done next. What happens to a test once it is known to be flaky (quarantine and the fix-or-delete lifecycle) belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8) and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379). Production incidents belong to [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924), and tracking the bug a triage turns up belongs to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91).
+Before anyone fixes a failed automated test, gather its evidence, rerun it on the same revision and give the failure one disposition from a fixed set: a product bug, a bug in the test, a test made stale by an intended change, a flake, an environment fault, or uncertain while the evidence is still open. A flake verdict always cites the test's outcome history on unchanged code, a pass on retry never clears the product of a bug, and every verdict keeps what was observed apart from what is inferred, says how reproducible the failure is and how confident the verdict is, and names what would change it. Each verdict states what was observed and where, cites the signal its disposition rests on, and says how confident it is.
+
+This guideline covers how a team that tests a product triages a failed automated test: who triages it, what evidence is gathered before a verdict, which disposition the failure is given and what separates the dispositions, how the verdict states its evidence, its reproducibility and its confidence, and how the verdict decides what is done next. What happens to a test once it is known to be flaky (quarantine, the retry rule, the fix-or-delete lifecycle) belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8) and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379); production incidents belong to [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924); tracking the bug a triage turns up belongs to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91).
 
 Following this guideline means keeping every MUST rule below without exception, keeping each SHOULD and SHOULD NOT rule or stating why a triage departs from it, and noting each MAY rule where it is used.
 
@@ -85,10 +85,10 @@
 
 - **every-failure-gets-one-disposition**: Every failure put to triage, an infrastructure failure included, SHOULD carry exactly one disposition at a time (claims: bp-gitlab-issue-for-each-failure, bp-gitlab-categorize-failure, ks-gitlab-scoped-labels-exclusive, bp-firefox-new-failures-all)
 - **disposition-from-fixed-set**: Each disposition SHOULD be one value from a fixed set that covers a product bug, a bug in the test, a test made stale by an application change, a flake, an environment fault, and a value that holds the failure open while it is investigated (claims: bp-gitlab-failure-labels, bp-gitlab-categorize-failure, bp-gitlab-investigating-default-label, bp-gitlab-broken-test-definition, bp-istqb-anomaly-may-be-other, ks-gitlab-scoped-labels-exclusive)
-- **never-force-a-verdict**: Where the evidence does not settle which disposition a failure has, the triager SHOULD give it the uncertain disposition rather than force it into another (claims: bp-gitlab-investigating-default-label, bp-firefox-assumed-intermittent, ev-google-2016-dismissed-as-flaky, bp-gitlab-e2e-sporadic-ambiguous, ev-meta-all-tests-flaky)
+- **never-force-a-verdict**: Where the evidence does not settle which disposition a failure has, the triager SHOULD give it the uncertain disposition rather than force it into another. (claims: bp-gitlab-investigating-default-label, bp-firefox-assumed-intermittent, ev-google-2016-dismissed-as-flaky, bp-gitlab-e2e-sporadic-ambiguous, ev-meta-all-tests-flaky)
 - **broken-test-kept-apart-from-product-bug**: A failure caused by a bug in the test code itself SHOULD be given the bug-in-the-test disposition, not the product-bug disposition (claims: bp-gitlab-broken-test-definition, bp-gitlab-failure-labels, bp-istqb-anomaly-may-be-other, pg-pytest-flaky-definition)
 - **stale-test-distinguished-by-intended-behavior-change**: A failure SHOULD be given the stale-test disposition only when the change it failed on was meant to change the behavior the test checks (claims: bp-gitlab-stale-test-definition, bp-gitlab-categorize-failure, bp-istqb-anomaly-may-be-other)
-- **separate-infrastructure-outcomes-from-test-failures**: A failure the test infrastructure caused, such as a canceled run, an infrastructure error or a job that failed before its tests ran, SHOULD be given the environment disposition, kept apart from product bugs and from flakes in the test itself (claims: pg-firebase-inconclusive-infra, bp-gitlab-infra-not-test-specific, bp-gitlab-environment-definition, pg-bazel-infra-failure-file, bp-firefox-new-failures-all, ev-google-2017-size-rates, ev-lam-build-rate)
+- **separate-infrastructure-outcomes-from-test-failures**: A failure the test infrastructure caused, such as a canceled run, an infrastructure error, many unrelated tests failing at once or a job that failed before its tests ran, SHOULD be given the environment disposition, kept apart from product bugs and from flakes in the test itself (claims: pg-firebase-inconclusive-infra, bp-gitlab-infra-not-test-specific, bp-gitlab-environment-definition, pg-bazel-infra-failure-file, bp-firefox-new-failures-all, ev-google-2017-size-rates, ev-lam-build-rate)
 
 ### Evidence before a verdict
 
@@ -100,10 +100,10 @@
 
 ### What a verdict states
 
-- **evidence-states-what-was-observed**: A verdict SHOULD keep the facts observed in the failure apart from the speculation, assumptions and judgments drawn from them (claims: bp-mozilla-separate-facts, bp-icd203-distinguish-information-judgment)
+- **evidence-states-what-was-observed**: A verdict SHOULD state what was observed in the failure and where, such as the run and environment it failed in and the relevant log lines, and keep those facts apart from the speculation, assumptions and judgments drawn from them (claims: bp-mozilla-separate-facts, bp-icd203-distinguish-information-judgment, bp-istqb-defect-report-contents)
 - **bug-names-observed-misbehavior**: A product-bug verdict SHOULD state the actual result against the expected one, the steps that reproduce it and the environment it was seen in (claims: bp-mozilla-observed-expected, bp-gitlab-bug-expected-actual, bp-istqb-defect-report-contents)
 - **flake-cites-same-code-history**: A flake verdict MUST cite the test's outcome history on unchanged code, such as a pass on retry or both a failure and a pass on the same revision; that a failure seems intermittent is not a flake verdict (claims: pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky, bp-gitlab-e2e-sporadic-ambiguous)
-- **environment-verdict-checks-outside-causes**: An environment verdict SHOULD cite a check for a cause outside the test's scope, such as the environment's status page for a known outage, a retry of the test in that environment, or the test's subsequent runs (claims: bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition)
+- **environment-verdict-checks-outside-causes**: An environment verdict SHOULD cite a check for a cause outside the test's scope, such as failures of unrelated tests in the same window, the environment's status page for a known outage, a retry of the test in that environment, or the test's subsequent runs (claims: bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition)
 - **pass-on-retry-does-not-clear-a-bug**: A triager SHOULD NOT take a pass on retry as showing that the product code is free of the fault the failure exposed (claims: pg-apple-retry-hides-product-problems, ev-lam-rerun-hides-bug, ev-luo-hide-real-bugs, ev-google-2017-production-nondeterminism, ev-eck-not-just-tests, ev-parry-not-ignored, ev-google-2016-three-in-a-row, ev-google-2017-one-sixth-production)
 - **record-flake-cause-category**: A flake verdict MAY record the cause category the evidence points to, such as asynchronous wait, concurrency or test order dependency, or unknown where none is evident (claims: ks-datadog-flaky-categories, ks-gitlab-unhealthy-categories, ev-luo-root-causes)
 
@@ -130,42 +130,51 @@
 
 This section is informative: it shows one way to keep the rules, not a required method.
 
-1. Know who triages. At GitLab the team that owns the failing test owns its triage; Chromium names sheriffs who keep the build infrastructure doing its job; Firefox's sheriffs classify failures and pass the frequent ones to the component's triage owner.
+1. Know who triages. At GitLab the team that owns the failing test owns its triage; Chromium names sheriffs who keep the build infrastructure doing its job, and its sheriffs identify the culprit change; Firefox's sheriffs decide whether each failure is a regression or intermittent and pass the frequent ones to the component's triage owner.
 2. Open a record for the failure, under a disposition that holds it open, such as GitLab's `failure::investigating` scoped label. A scoped label holds one value per key, so the record carries one disposition at a time.
-3. Gather the evidence. GitLab starts with the screenshot and exception the run kept and with how often the test has failed recently. Playwright records a trace on the first retry by default, and its CI guide has the developer download the HTML report and open the trace. Mozilla compares the failure history across platform, build type and test variant, and Chromium's LUCI Analysis clusters flaky failures with their bugs and counts. Android Test Orchestrator runs each test in its own Instrumentation, so one crash leaves the rest of the run's results intact.
-4. Rerun on the same revision. A GitHub Actions re-run uses the same commit SHA and ref and can turn on debug logging. Maven Surefire, Bazel's `flaky` attribute, Xcode's retry-on-failure mode and GitLab's automatic retry each rerun a failure. Mozilla confirms every failure this way.
-5. Read the rerun one way only. A pass on the same code makes the test flaky by the definition every runner and CI analytics tool read here uses: Playwright, Surefire, Azure DevOps, Develocity, Trunk, Buildkite and CircleCI. A rerun that fails again can still be a flake whose flaky outcome did not show, so a repeat failure is strong but not conclusive evidence of a deterministic failure. A pass on retry still leaves a possible product bug: Apple warns that retrying can hide problems in the actual product.
-6. Reproduce where it failed. Lam et al. found 86% of the flaky tests they reran locally were flaky only in CI. Chromium replicates the failing bot's environment and build arguments and repeats the test many times; Apple suggests turning retry on temporarily in CI to gather data; GitLab tries a live-environment failure against the live environment.
+3. Gather the evidence. Collect what the runner keeps:
+   - GitLab starts with the screenshot and exception the run kept and with how often the test has failed recently.
+   - Playwright records a trace on the first retry in CI, with the log, source, network, errors and console for each step, and its CI guide has the developer download the HTML report and open the trace.
+   - Mozilla compares the failure history across platform, build type and test variant, and Chromium's LUCI Analysis clusters flaky failures with their bugs and counts.
+   - Android Test Orchestrator runs each test in its own Instrumentation instance, so one crash does not hide the rest of the suite's results.
+
+   Copy the relevant log lines into the record; ISTQB's defect report carries the relevant logs, screenshots or recordings along with the environment the failure was seen in.
+4. Rerun on the same revision. A GitHub Actions re-run uses the same commit SHA and ref, with debug logging if asked. Xcode offers three test repetition modes, among them retry on failure, which reruns a test until it succeeds, up to a maximum. Maven Surefire reruns failures and reports a test that passes on a rerun separately as flaky. Bazel's `flaky` attribute and GitLab's automatic retry rerun a failure too. Mozilla confirms every failure this way.
+5. Read the rerun one way only. A pass on the same code makes the test flaky by the definition every runner and CI analytics tool read here uses: Playwright, Surefire, Azure DevOps, Develocity, Trunk, Buildkite and CircleCI. Continued failure leaves it either a deterministic failure or a flake that did not show; a few reruns can miss a flake whose chance of changing outcome is low. A repeat failure is therefore strong but not conclusive evidence of a deterministic failure. A pass on retry still leaves a possible product bug: Apple warns that retrying can hide problems in the actual product.
+6. Reproduce where it failed. Rerun in CI, or in an environment set up like it, before concluding from a local run. Lam et al. found 86% of the flaky tests they reran locally were flaky only in CI. Chromium replicates the failing bot's environment and build arguments and repeats the test many times; Apple suggests turning retry on temporarily in CI to gather data; GitLab tries a live-environment failure against the live environment.
 7. Tell the dispositions apart:
    - **Product bug**: the application misbehaved. Record the steps to reproduce and the expected and actual results.
    - **Bug in the test**: the test code itself is wrong, not the application.
    - **Stale test**: an intended application change broke the test, which now needs updating. GitLab names the merge request that broke it where it can.
    - **Flake**: the outcome differs on unchanged code. A race seen in the error is a cause category for a flake already shown on unchanged code, not evidence of one; GitLab warns that a race can as easily be application instability. Hand the test to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8).
-   - **Environment fault**: a cause outside the test's scope, such as infrastructure, a deployment or an upstream dependency. Firebase Test Lab reports infrastructure errors as inconclusive rather than failed, and its troubleshooting guide checks the status dashboard for outages; GitLab checks the test's subsequent runs and closes a one-off environment issue that does not recur.
+   - **Environment fault**: a cause outside the test's scope, such as infrastructure, a deployment or an upstream dependency. The infrastructure failed, not the test; many unrelated tests failing at once, a canceled run or an infrastructure error point here. Firebase Test Lab reports an inconclusive outcome, separate from failure, for a canceled run or an infrastructure error, and its troubleshooting guide checks the status dashboard for outages; GitLab checks the test's subsequent runs and closes a one-off environment issue that does not recur.
    - **Uncertain**: the evidence does not settle it. Say what is missing.
+
+   Tools that classify failures: Mozilla's Treeherder classifies every new failure, infrastructure failures included. Trunk reports a test that trips both its broken and its flaky monitor as broken, so broken takes precedence over flaky. Meta's engineers ask how flaky a test is rather than whether it is, and their model cannot say whether a particular failure came from the code, the state of the world or flakiness.
 8. For a new failure, find the culprit. GitLab uses the time of the first occurrence to find the commits and deployments just before it, and diffs the deployed versions. `git bisect` binary-searches history and skips an untestable commit on exit code 125; where the failing test may itself be flaky, Google's Flake Aware Culprit Finding was more accurate than plain bisection. Chromium sheriffs identify the culprit change and revert it where they can, and ChromiumOS calls itself a revert-first project.
 9. Act from the disposition. GitLab writes the findings into a note on the failure's issue and retries a job after a Docker or runner failure; Azure DevOps leaves resolution to manual bug creation or marking the test flaky. GitLab suggests at most 20 to 30 minutes of solo root-cause hunting before asking for help.
-10. Where a known failure is accepted for now, pytest's `xfail` takes a `reason` and has a strict mode that fails the suite if the test unexpectedly passes; pytest also calls xfail on a flaky test a manual quarantine that is dangerous to keep permanently.
+10. Where the failure is known and accepted, mark it expected. pytest's `xfail` takes a `reason` and has a strict mode that fails the suite if the test unexpectedly passes; pytest also calls xfail on a flaky test a manual quarantine that is dangerous to keep permanently.
 
 ## Examples
 
-This section is informative; the verdicts below are illustrations, not a required format. Both use a team whose `confidence-scale` is 1 to 10.
+This section is informative; the verdicts below are illustrations, not a required format. Both use a team whose `confidence-scale` is 1 to 10. For that team, `confidence` is the verdict's stated confidence, a whole number from 1, the least confident, to 10, the most.
 
 A flake verdict:
 
 ```text
 Disposition: flake
 Observed: checkout total test failed on revision a1b2c3d; the same test passed on a rerun
-  of a1b2c3d in the same CI job. From the failing run's log:
+  of a1b2c3d in the same CI job. Log lines copied from the failing run:
     AssertionError: expected 3 items, got 2
       at tests/checkout/total.spec.ts:42
+      at CheckoutPage.assertItemCount (tests/pages/checkout.ts:88)
 History: failed 4 times and passed 120 times on the main branch in the last 14 days,
   all on unchanged code.
 Inferred: the assertion runs before the cart update request completes.
 Cause category: asynchronous wait.
-Reproducible: occasionally; not yet reproduced on demand.
-Confidence: 6. Rests on the same-revision pass and the history; a product-side race in the
-  cart update is not ruled out.
+Reproducible: occasionally.
+Confidence: 6 (1-10). Rests on the same-revision pass and the history; not yet reproduced
+  on demand, so a product-side race in the cart update is not ruled out.
 Would change it: a reproduction under load that shows the cart service returning a stale cart.
 ```
 
@@ -176,10 +185,12 @@
 Observed: login test timed out once on revision 9f8e7d6; no trace was recorded and the
   rerun passed.
 Reproducible: once in one run; not reproduced since.
-Missing: a trace or screenshot of the failing run, and the environment's status at that time.
-Confidence: 3. One timeout and one passing rerun.
-Would change it: an outage on the status page for that window would make it an environment
-  fault; a second timeout on the same code with a trace would make it a flake.
+Missing: a trace or screenshot of the failing run, and whether other tests on the same runner
+  failed in that window. Either would separate a flake from an environment fault.
+Confidence: 3 (1-10). One timeout and one passing rerun; no trace and no runner-wide signal.
+Would change it: other tests failing on that runner in that window, or an outage on the status
+  page, would make it an environment fault; a second timeout on the same code with a trace
+  would make it a flake.
 ```
 
 ## What a reviewer looks for
@@ -191,6 +202,8 @@
 - **Test bug or product bug:** look at where the fault lies in the evidence; a wrong assertion or uncontrolled state in the test is a bug in the test, and a change the team meant to make is a stale test, not a product bug.
 - **Observation and inference:** look for inferences written as observations, such as a cause stated as a fact with no log line, trace or rerun behind it.
 - **Confidence:** compare each confidence with the team's `confidence-scale` and with what the verdict says it rests on and lacks.
+- **What each verdict cites:** checks that each verdict's evidence states what was observed and where, apart from inference, with the log lines copied in; that a product-bug verdict names the actual and expected result and where it was seen; that a flake verdict cites same-revision history; that an environment verdict cites a signal across unrelated tests or an infrastructure observation; and that a stale-test verdict rests on an intended behavior change.
+- **The steps before a verdict:** checks that the evidence was gathered and the test rerun on the same revision, in the failing environment, before a flake was called; that a pass on retry was not taken to clear the product; that a new failure's introducing change was sought; that someone is named to triage; and that each action taken followed from the disposition.
 
 ## A complete review must establish
 
@@ -206,16 +219,16 @@
 - `never-force-a-verdict`: each failure the evidence does not settle is uncertain.
 - `broken-test-kept-apart-from-product-bug`: no failure caused by a bug in the test code is called a product bug.
 - `stale-test-distinguished-by-intended-behavior-change`: each stale-test verdict rests on a change meant to alter the checked behavior.
-- `separate-infrastructure-outcomes-from-test-failures`: each infrastructure-caused failure is an environment fault, not a product bug or a flake.
+- `separate-infrastructure-outcomes-from-test-failures`: each infrastructure-caused failure, such as a canceled run, an infrastructure error or many unrelated tests failing at once, is an environment fault, not a product bug or a flake.
 - `gather-failure-artifacts-before-classifying`: the log lines, artifacts, history and run results were gathered before the disposition.
 - `rerun-on-same-revision-before-calling-flake`: each flake was rerun on the same revision and configuration first.
 - `reproduce-in-the-failing-environment`: reproduction was tried in the environment where the failure happened.
 - `distinguish-broken-from-flaky-by-failure-pattern`: no test failing on every run of one revision is called a flake.
 - `find-the-change-that-introduced-the-failure`: each new failure names the change that introduced it, or says why it is not yet known.
-- `evidence-states-what-was-observed`: each verdict keeps observed facts apart from speculation and judgment.
+- `evidence-states-what-was-observed`: each verdict states what was observed and where, apart from inference.
 - `bug-names-observed-misbehavior`: each product-bug verdict states actual against expected result, the steps to reproduce and the environment.
 - `flake-cites-same-code-history`: each flake verdict cites outcome history on unchanged code, such as a pass on retry or a failure and a pass on the same revision.
-- `environment-verdict-checks-outside-causes`: each environment verdict cites a check for a cause outside the test, such as a status page, a retry or subsequent runs.
+- `environment-verdict-checks-outside-causes`: each environment verdict cites a check for a cause outside the test, such as a signal across unrelated tests, a status page, a retry or subsequent runs.
 - `pass-on-retry-does-not-clear-a-bug`: no verdict treats a pass on retry as clearing the product code.
 - `record-flake-cause-category`: where used, each flake's cause category is recorded.
 - `verdict-states-confidence-and-its-basis`: each verdict states its confidence, its basis and its gaps, and each uncertain verdict names the gaps that keep it open.
@@ -232,19 +245,27 @@
 
 This section is informative.
 
-**Why classify first.** GitLab's published triage process begins by sorting each failure into one of a few named classes, ISTQB has defect management analyze and classify each reported anomaly before a response is chosen, and GitLab's own guide says the investigation's result is what tells the triager what to do about the failure. GitLab's scoped labels hold one class per failure, and Treeherder classifies every new failure, infrastructure failures included. ISTQB adds that a reported anomaly may turn out to be a false positive or a change request rather than a defect, which is why the bug in the test and the stale test are classes of their own.
+A failed test is either a fault in the product, a fault in the test or a fault in what runs it, and acting on the wrong one wastes the fix or ships the bug.
+
+**Why classify first.** GitLab's published triage process begins by sorting each failure into one of a few named classes, ISTQB has defect management analyze and classify each reported anomaly before a response is chosen, and GitLab's own guide says the investigation's result is what tells the triager what to do about the failure. GitLab's scoped labels hold one class per failure, Treeherder classifies every new failure, infrastructure failures included, Firebase Test Lab reports an inconclusive outcome apart from a failure, and Trunk keeps broken apart from flaky, which is why every failure gets exactly one disposition from a fixed set. ISTQB adds that a reported anomaly may turn out to be a false positive or a change request rather than a defect, which is why the bug in the test and the stale test are classes of their own. A stale test is told apart by intent: GitLab defines it as a failure caused by a change in the application code, so that the test, not the application, needs updating.
+
+**Why the evidence rules.** The rules on evidence come from bug-writing and analytic practice: Mozilla's guidelines require the observed and expected result with facts kept apart from speculation, ISTQB's defect report carries the environment and the relevant logs, and ICD 203 separates information from judgment.
 
 **Why a flake verdict carries a MUST.** Every runner and CI analytics tool read here defines a flaky result as a pass and a fail on the same code: Playwright, Maven Surefire, Azure DevOps, Gradle Develocity, Trunk, Buildkite and CircleCI. Without that evidence a failure is not a flake under any of their definitions, and GitLab warns that a sporadic failure can as easily be application instability.
 
-**Why flaky is not harmless.** About 84% of the pass-to-fail transitions Google observed involved a flaky test, so a triager is tempted to call each new failure a flake. Yet the research agrees that flaky failures can be real: Apple warns that retries hide product problems, Lam et al. and Luo et al. that a passing rerun can hide a real bug, Google that a flaky test rooted in production nondeterminism is a production bug, and Eck et al. that flakiness is not only a test problem. Google's three-in-a-row rule cut false positives but taught developers to ignore flakiness. Lam et al. found 86% of flaky tests flaky only in CI, which is why reproduction is tried where the failure happened; Parry et al. note that a rerun can fail the same way every time, which is why a failing rerun does not settle the class.
+**Why flaky is not harmless.** About 84% of the pass-to-fail transitions Google observed involved a flaky test, so a triager is tempted to call each new failure a flake. Yet the research agrees that flaky failures can be real: Apple warns that retries hide product problems, Lam et al. and Luo et al. that a passing rerun can hide a real bug, Google that a flaky test rooted in production nondeterminism is a production bug, and Eck et al. that flakiness is not only a test problem. Google's three-in-a-row rule cut false positives but taught developers to ignore flakiness. A pass on retry still does not clear the product: ignoring flaky failures is dangerous because a passing rerun may hide a real bug, and once failures are ignored developers trust test output less. At Microsoft, Lam et al. found 86% of flaky tests rerun 100 times locally were flaky only in CI, which is why reproduction is tried where the failure happened. The rerun separates the classes one way only, as Parry et al. note, which is why a failing rerun does not settle the class and why an unsettled failure stays uncertain: GitLab holds it under its investigating label, Datadog keeps an unknown cause category, and Meta's model cannot say whether a given failure came from the code, the state of the world or flakiness.
+
+**Why infrastructure is its own class.** Infrastructure produces failures of its own. GitLab separates job failures caused by infrastructure or orchestration, which can fail a job before its tests run, and Firebase Test Lab and Bazel report infrastructure failures apart from test failures. Larger tests are flakier: over a week at Google, 0.5% of small, 1.6% of medium and 14% of large tests were flaky.
 
 **Why state confidence and its gaps.** ICD 203 asks an analytic judgment to keep information apart from judgment, explain its uncertainty and its basis, and name the indicators that would change it; Mozilla's bug-writing guide asks for facts kept apart from speculation and for how reproducible the bug is. Meta's engineers argue that every real test is flaky to some degree and that their model cannot say whether a given failure came from the code, the state of the world or flakiness.
 
-**Strength.** Apart from the flake rule, the rules are recommendations because their sources are single organizations' published processes or a standard from outside software, worded as advice: GitLab's handbook, Mozilla's and Chromium's sheriffing pages, ISTQB's "typically includes" and ICD 203's "should". A second check found several claims only partly supported by their quotes, among them GitLab's issue-per-failure, failure labels, investigating label, environment class and subsequent-runs check, ISTQB's anomaly outcomes and defect-report contents, Firebase's retry guidance and ICD 203's uncertainty and indicators; Mozilla's retrigger-and-backout claim and Google's dismissed-as-flaky claim were not supported by their quotes. No rule citing any of them carries MUST. The time box is one organization's figure, and the cause category and the expected-failure mark are options a team's tooling may record.
+**Strength.** Apart from the flake rule, the rules are recommendations because their sources are single organizations' published processes or a standard from outside software, worded as advice: GitLab's handbook, Mozilla's and Chromium's sheriffing pages, ISTQB's "typically includes" and ICD 203's "should". A second check found several claims only partly supported by their quotes, among them GitLab's issue-per-failure, failure labels, investigating label, environment class and subsequent-runs check, ISTQB's anomaly outcomes and defect-report contents, Firebase's retry guidance and ICD 203's uncertainty and indicators; Mozilla's retrigger-and-backout claim and Google's dismissed-as-flaky claim were not supported by their quotes. No rule citing any of them carries MUST. A team may depart from a recommendation where it states why, for example a team with no CI history to cite or no way to reproduce in CI. The time box is one organization's figure, and the cause category and the expected-failure mark are options a team's tooling may record.
+
+**Prior rules.** The base text's prior rules were not kept: the research could not support them at their stated strength or found against them. The research supports a SHOULD for an environment verdict citing a signal across tests, but no source says a single test never establishes one. ICD 203 supports naming the missing evidence at SHOULD, not as a must-hold check. No source sets a 1-10 confidence scale or ties its top values to a reproduction and a mechanism. In published triage the triager acts on the verdict, writing findings into the failure's issue, creating bugs and reverting culprits, so the disposition decides the action rather than triage changing nothing.
 
 **Slot.** No source fixes a numeric confidence scale or ties a level of it to reproduction and mechanism, so the scale and what each level requires is the team's `confidence-scale`. The sources only point at what high confidence rests on: a stated basis, reproducibility, and the known difficulty of reproducing a flaky failure.
 
-**Gaps.** No source asks a stale-test verdict to state what the test should now assert, and no source requires an environment verdict to cite a signal across unrelated tests. The Google figure that one sixth of newly flaky, traceable tests were production bugs is a comment reply with no disclosed method. GitLab's handbook text was read from its raw markdown, and Apple's retry behaviour from a WWDC session rather than its reference pages.
+**Gaps.** No source asks a stale-test verdict to state what the test should now assert, and no source makes a signal across unrelated tests the only ground for an environment verdict. Whether a flake disposition also opens an investigation of the product code, or leaves that to the flaky-test lifecycle, is open. No source found treats an agent as the triager; every procedure read assigns triage to people or to tools that label flakiness, and the rules are stated for whoever triages. The Google figure that one sixth of newly flaky, traceable tests were production bugs is a comment reply with no disclosed method. GitLab's handbook text was read from its raw markdown, and Apple's retry behaviour from a WWDC session rather than its reference pages.
 
 ## References
 
