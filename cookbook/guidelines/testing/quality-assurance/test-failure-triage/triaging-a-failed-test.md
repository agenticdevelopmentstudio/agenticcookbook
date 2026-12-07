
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

