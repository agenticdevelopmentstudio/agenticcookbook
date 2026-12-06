# Research agent run: test-failure-triage

The research team could not run (team_probe: missing distributions: PyYAML, aiohttp, mcp, websockets); one fresh Opus Agent ran the `research` prompt. Its reply, verbatim, follows. The driver afterwards set research.json `base_commit` to the stage's base, f7736c6943a7d03f4426f4cf02638d12b705ddf8 (base.txt), in place of the agent's 15ed01904b775dd473b6a251dd86da37dd9dd32b; the topic's folder is identical at both commits.

I replaced both research files for test-failure-triage, and the exact cookr validate command prints "Research passed."

Before passing, cookr listed 5 "prior-rule-kept" items. They are about rules.md, not the research: five rules there still cite `-prior` claims (environment-cites-cross-test-signal, spec-rot-names-new-assertion, uncertain-names-missing-evidence, high-confidence-needs-reproduction-and-mechanism, triage-changes-nothing). cookr's fix is to re-run the topic under /grow-cookbook 1.5.0, which replaces or returns those rules. I did not touch rules.md because the brief allowed only the two files.

Files:
- cookbook/guidelines/testing/quality-assurance/test-failure-triage/research/research.json
- cookbook/guidelines/testing/quality-assurance/test-failure-triage/research/research.md

Claims per question (105 in all):
- best-practices: 50 (41 sourced plus 9 `-prior` claims)
- known-solutions: 18
- platform-guidelines: 17
- experts-view: 20

There are no splits, so open_questions is []. base_commit is 15ed01904b775dd473b6a251dd86da37dd9dd32b. I checked the prior claim quotes word for word against rules.md at f7736c69.

Verdicts (rule, verdict, claim ids):
- every-failure-gets-one-disposition, contradicted (sources support SHOULD): every-failure-gets-one-disposition-prior, bp-gitlab-issue-for-each-failure, bp-gitlab-categorize-failure, ks-gitlab-scoped-labels-exclusive, bp-firefox-new-failures-all
- disposition-from-fixed-set, contradicted (SHOULD): disposition-from-fixed-set-prior, bp-gitlab-failure-labels, bp-gitlab-categorize-failure, bp-gitlab-investigating-default-label, bp-gitlab-broken-test-definition, bp-istqb-anomaly-may-be-other, ks-gitlab-scoped-labels-exclusive
- never-force-a-verdict, supported: bp-gitlab-investigating-default-label, bp-firefox-assumed-intermittent, ev-google-2016-dismissed-as-flaky, bp-gitlab-e2e-sporadic-ambiguous, ev-meta-all-tests-flaky
- evidence-states-what-was-observed, contradicted (SHOULD): evidence-states-what-was-observed-prior, bp-mozilla-separate-facts, bp-icd203-distinguish-information-judgment, ev-google-2016-dismissed-as-flaky
- bug-names-observed-misbehavior, contradicted (SHOULD): bug-names-observed-misbehavior-prior, bp-mozilla-observed-expected, bp-gitlab-bug-expected-actual, bp-istqb-defect-report-contents
- flake-cites-history-or-race, supported (MUST, on definitional grounds): pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky, bp-gitlab-e2e-sporadic-ambiguous, ks-gitlab-unhealthy-categories, ev-luo-root-causes
- environment-cites-cross-test-signal, contradicted (SHOULD): environment-cites-cross-test-signal-prior, bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition
- spec-rot-names-new-assertion, unsupported: spec-rot-names-new-assertion-prior, bp-gitlab-stale-test-definition, bp-gitlab-mention-breaking-mr
- uncertain-names-missing-evidence, contradicted (SHOULD): uncertain-names-missing-evidence-prior, bp-icd203-explain-uncertainty, bp-icd203-indicators, bp-mozilla-occasional-needs-more
- high-confidence-needs-reproduction-and-mechanism, slot (confidence-scale): high-confidence-needs-reproduction-and-mechanism-prior, bp-icd203-explain-uncertainty, bp-mozilla-reproducibility, ev-eck-reproduction-hard
- triage-changes-nothing, contradicted (the sources find against it and support only "classification precedes and decides the action"): triage-changes-nothing-prior, bp-gitlab-issue-for-each-failure, bp-gitlab-findings-in-issue-note, bp-gitlab-retry-system-failure, pg-azure-resolution-manual, bp-chromium-sheriff-revert, bp-mozilla-retrigger-backout, bp-gitlab-results-decide-action
- gather-failure-artifacts-before-classifying, supported: ks-playwright-trace-first-retry, pg-playwright-ci-artifacts, bp-gitlab-e2e-screenshot-exception, bp-gitlab-e2e-frequency, bp-firefox-failure-history, bp-istqb-defect-report-contents, ks-chromium-luci-analysis, pg-android-orchestrator-isolates-crashes
- rerun-on-same-revision-before-calling-flake, supported: bp-firefox-confirm-failure, pg-firebase-retry-reproducible, pg-github-rerun-same-sha, pg-azure-flaky-definition, ks-surefire-rerun-flaky, pg-apple-retry-on-failure
- pass-on-retry-does-not-clear-a-bug, supported: pg-apple-retry-hides-product-problems, ev-lam-rerun-hides-bug, ev-luo-hide-real-bugs, ev-google-2017-production-nondeterminism, ev-eck-not-just-tests, ev-parry-not-ignored, ev-google-2016-three-in-a-row, ev-google-2017-one-sixth-production
- find-the-change-that-introduced-the-failure, supported: ks-git-bisect, ks-facf-flake-aware-bisect, bp-gitlab-e2e-first-occurrence, bp-gitlab-diff-versions, bp-mozilla-retrigger-backout, bp-chromium-sheriff-revert
- named-triage-rotation-owns-failures, supported: bp-gitlab-triage-owned-by-team, bp-chromium-sheriff-role, bp-firefox-sheriffs-triage-owner
- separate-infrastructure-outcomes-from-test-failures, supported: pg-firebase-inconclusive-infra, bp-gitlab-infra-not-test-specific, bp-gitlab-environment-definition, pg-bazel-infra-failure-file, bp-firefox-new-failures-all, ev-google-2017-size-rates, ev-lam-build-rate
- stale-test-distinguished-by-intended-behavior-change, supported: bp-gitlab-stale-test-definition, bp-gitlab-categorize-failure, bp-istqb-anomaly-may-be-other
- distinguish-broken-from-flaky-by-failure-pattern, supported: ks-playwright-flaky-status, ks-datadog-broken-test, ks-trunk-broken-over-flaky, ks-circleci-deterministic, ev-luo-always-pass-or-fail, bp-gitlab-e2e-frequency, ev-parry-rerun-may-not-expose
- reproduce-in-the-failing-environment, supported: ev-lam-ci-only-flaky, pg-chromium-replicate-bot, bp-gitlab-e2e-live-environment, pg-apple-ci-temporary-retry, pg-firebase-retry-reproducible, ev-parry-rerun-may-not-expose
- verdict-states-confidence-and-its-basis, supported: bp-icd203-explain-uncertainty, ev-meta-all-tests-flaky, ks-facf-flake-aware-bisect
- record-flake-cause-category, supported (MAY): ks-datadog-flaky-categories, ks-gitlab-unhealthy-categories, ev-luo-root-causes
- known-failure-marked-expected-with-reason, supported (MAY): pg-pytest-xfail-reason, pg-pytest-xfail-dangerous
- broken-test-kept-apart-from-product-bug, new (SHOULD; the question-5 taxonomy item): bp-gitlab-broken-test-definition, bp-gitlab-failure-labels, bp-istqb-anomaly-may-be-other, pg-pytest-flaky-definition
- verdict-states-how-reproducible, new (SHOULD; the question-6 evidence and confidence item): bp-mozilla-reproducibility, bp-mozilla-occasional-needs-more, bp-gitlab-e2e-frequency, pg-firebase-retry-reproducible
- verdict-names-what-would-change-it, new (SHOULD): bp-icd203-indicators, bp-icd203-explain-uncertainty
- revert-the-culprit-first, new (SHOULD): bp-chromiumos-revert-first, bp-chromium-sheriff-revert, bp-mozilla-retrigger-backout
- time-box-solo-investigation, new (MAY, single source): bp-gitlab-timebox

Nothing was committed.
