---
id: e981def5-83d1-4c99-a5f3-3566270f618d
title: "Test Impact Analysis"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Choosing the tests a change runs: follow the dependency graph from every changed file, select everything when unsure, keep a full run behind it, record why."
platforms: []
tags:
  - testing
  - ci
  - test-selection
  - test-impact-analysis
  - monorepo
depends-on: []
related:
  - 4f5fe9ef-1bf8-4354-92c7-92d9e28673b8
  - a8f9c003-e970-4f28-bb7d-30a23b891b3f
  - 4825088c-7d3a-4ef3-8c1b-c5b70b88da0d
references:
  - https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis
  - https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/qa.ft.4-balance-developer-feedback-and-test-coverage-using-advanced-test-selection.html
  - https://nx.dev/docs/features/ci-features/affected
  - https://turborepo.dev/docs/reference/run
  - https://bazel.build/query/language
  - https://github.com/bazel-contrib/target-determinator
  - https://github.com/Tinder/bazel-diff
  - https://www.pantsbuild.org/stable/docs/using-pants/advanced-target-selection
  - https://docs.develocity.ai/predictive-test-selection/
  - https://docs.gradle.org/current/userguide/java_testing.html
  - https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
  - https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
  - https://docs.gitlab.com/ci/yaml/
  - https://source.android.com/docs/core/tests/development/test-mapping
  - https://developer.apple.com/documentation/xcode/organizing-tests-to-improve-feedback
  - https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/
  - https://arxiv.org/pdf/1810.05286
  - https://web.eecs.umich.edu/~xwangsd/courses/w23/readings/googletest.pdf
  - https://mpapad.github.io/publications/pdfs/ICSE-SEIP2019.pdf
  - https://users.ece.utexas.edu/~gligoric/papers/abstracts/GligoricETAL15Ekstazi.txt
  - https://par.nsf.gov/servlets/purl/10055460
  - https://help.launchableinc.com/features/predictive-test-selection/use-cases-for-predictive-test-selection/
  - https://help.launchableinc.com/features/predictive-test-selection/how-launchable-selects-tests/
  - https://help.launchableinc.com/features/predictive-test-selection/observing-subset-behavior/
  - https://martinfowler.com/articles/rise-test-impact-analysis.html
  - https://mill-build.org/blog/3-selective-testing.html
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers:
  - pre-pr
  - configuration
---

# Test Impact Analysis

When a change runs only the tests it can affect, choose them along the dependency graph from every file that changed against a known-good base, and run everything whenever the analysis cannot tell what a change reaches. Add the tests that are new, changed, failing or flaky within a window the team states, keep a full run behind the subset, and record why each test was or was not selected and whether the run fell back, so the selection can be checked against full runs and measured on the team's own history.

This guideline covers how a team that tests a product chooses which tests or test targets to run for a change: the selection methods (build-graph affected-target queries, coverage-based mapping, path filters and predictive selection), how a selection fails safe when it cannot map a change, which changes select everything, the full run kept behind a selection, what a selection records so it can be checked, and where predictive selection stops. Excluding quarantined tests from the gating job is a selection by tag, not by change, and belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); how many tests a suite holds at each level belongs to [adc.guideline.planning.testing.test-pyramid](cookbook:a8f9c003-e970-4f28-bb7d-30a23b891b3f); classifying a selected test that failed belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d). Following this guideline means keeping each SHOULD rule below or stating why a selection departs from it, using each MAY rule where it helps, and setting each value in `## Slots`.

## Rules

### Reaching every affected test

- **select-by-dependency-graph-not-paths-alone**: A selection SHOULD choose the tests that directly or indirectly depend on the code a change modifies, from the build's declared dependencies and inputs or from coverage recorded while the tests ran, rather than from path patterns or the folders the change touches alone. (claims: aws-tia-examines-code-differences, tap-affected-targets-reverse-dependencies, meta-build-deps-select-all-possibly-impacted, bazel-rdeps-operator, bazel-tests-operator, target-determinator-changed-targets, pants-changed-dependents, nx-selects-by-task-inputs, nx-dependson-not-affected, turborepo-affected-package-level, gha-paths-filter-any-match-runs, android-test-mapping-directory-rules, mill-folder-based-selection-not-enough, mill-module-graph-granularity, hammant-coverage-builds-the-map, single-language-rts-unsafe, rtslinux-ekstazi-misses-dependencies)
- **diff-against-a-known-good-base**: A selection SHOULD compute what changed between two named revisions, taking as its base a known-good one such as the latest commit on the main branch whose CI run succeeded. (claims: nx-base-latest-successful-commit, pants-merge-base-for-presubmit, gitlab-compare-to-ref, target-determinator-changed-targets)
- **select-from-every-changed-file**: The list of changed files a selection works from SHOULD hold every file that actually changed, a superset of the change rather than a part of it. (claims: bazel-diff-changed-list-correctness-contract, gha-diff-timeout-always-runs)
- **decide-change-by-content**: A selection MAY decide that a source file changed from a hash of its content rather than from its name or the commit metadata, and that a target changed from a hash of every attribute and input it has. (claims: bazel-diff-content-hashes, bazel-diff-hashes-all-inputs)
- **path-skipped-required-checks-resolve**: Where a path filter can skip a workflow whose checks a pull request requires, the team SHOULD make sure those required checks still resolve, or stop requiring the workflow, so a skipped workflow does not block the merge. (claims: gha-skipped-required-check-pending, gha-paths-filter-any-match-runs)

### Changes of unknown reach

- **fail-closed-when-unsure**: A selection that is unsure which tests a changed file can affect SHOULD include every test the file might affect, and every test when it cannot determine a change's reach at all, such as for a commit or a file type it cannot map, a checkout too shallow to diff, a diff that times out, a pipeline with no push to diff or a selection service it cannot reach; a change to an input that many tests share and that the selection cannot trace to particular tests, such as a lockfile, a resource file or an input the build does not model, selects every test that may use that input. (claims: azure-tia-safe-fallback, azure-tia-unknown-file-type-runs-all, turborepo-shallow-checkout-all-changed, gha-diff-timeout-always-runs, gitlab-changes-true-without-push, develocity-unreachable-runs-all, bazel-diff-fallback-logged, rts-safe-selects-all-affected, nx-lockfile-affects-every-task, pants-lockfile-change-all-users, bazel-diff-hashes-all-inputs, gradle-unmodeled-inputs-need-rerun, hammant-resource-files-unmapped)

### Adding tests and later runs

- **always-select-new-changed-and-failing-tests**: Whatever its change-based analysis selects, a selection SHOULD also include the tests that were newly added, changed, failed or flaky within the `recent-test-window`. (claims: azure-tia-robust-selection, develocity-pts-always-chooses)
- **run-the-full-suite-periodically**: A team that runs a selected subset SHOULD also run the full suite later in its pipeline or on a schedule, such as before integrating, after merge, every few hours on the main branch, nightly or before release, so that every test is eventually run. (claims: azure-tia-periodic-full-run, develocity-remaining-tests-mode, develocity-pts-trades-comprehensiveness, launchable-full-suite-later-in-pipeline, launchable-full-suite-nightly, aws-full-suite-runs-asynchronously, meta-stabilization-runs-all-tests, apple-test-plans-subset-and-full, hammant-nightly-all-tests)
- **batch-affected-runs**: Where running every affected test for each change is infeasible, a team MAY batch consecutive changes and run together every test affected by the changes since the previous batch. (claims: tap-milestones-batch-commits, tap-all-affected-infeasible-per-change)
- **map-a-separate-postsubmit-group**: A team that maps changed code to tests MAY map, besides the group that runs before a change is submitted, a separate group that runs after it is submitted. (claims: android-test-mapping-presubmit-postsubmit, leong-presubmit-and-postsubmit-stages)

### Recording and checking a selection

- **record-why-each-test-was-selected**: A selection SHOULD record which tests it selected and which it did not, with the reason for each. (claims: develocity-records-selection-reason, nx-explain-why-affected, target-determinator-verbose-explains, azure-tia-reports-selection)
- **log-each-fallback**: A selection SHOULD log, for each run, whether it selected incrementally or fell back to a full computation, and state in its record each place the analysis was unsure, with the tests it selected because of that fallback or doubt. (claims: bazel-diff-fallback-logged, develocity-records-selection-reason)
- **validate-selection-against-full-runs**: Before relying on a selection, a team SHOULD compare it with full runs of the same changes and confirm that the full runs report no failure the selection missed. (claims: azure-tia-validate-against-all-tests, launchable-observation-mode, develocity-simulator-compares-actual-results, meta-learning-test-runs)
- **measure-selection-recall-and-savings**: A team SHOULD measure, on its own change history, the share of test failures and faulty changes its selection still reports and the testing time or cost it saves. (claims: meta-predictive-selection-results, meta-learning-test-runs, develocity-simulator-compares-actual-results, launchable-observation-mode, meta-build-deps-overselect, tap-affected-tests-rarely-fail, ekstazi-time-savings, rtslinux-ekstazi-misses-dependencies, leong-selection-remains-open)

### Predictive selection

- **optimize-execution-before-predictive-selection**: Before adopting machine-learned test selection, a team SHOULD first optimize how its tests run, by running them in parallel, removing stale or ineffective tests, improving its test infrastructure and reordering tests for faster feedback. (claim: aws-optimize-before-predictive-selection)
- **keep-security-tests-out-of-predictive-exclusion**: Predictive test selection SHOULD NOT be used to exclude security-related tests. (claim: aws-no-predictive-exclusion-of-security-tests)
- **no-predictive-selection-for-critical-systems**: A team SHOULD NOT rely on predictive test selection to choose the tests of a sensitive, business-critical system. (claim: aws-no-predictive-exclusion-of-security-tests)
- **retrain-a-learned-selector**: A team that selects tests with a learned model or a coverage-built impact map SHOULD retrain the model on the test results of recently submitted changes, or update the map in its CI, at the `selector-retraining-cadence`. (claims: meta-retrain-weekly, meta-blog-retrain-regularly, develocity-model-updated-each-scan, launchable-model-inputs, hammant-update-the-map)

## Slots

- `recent-test-window`: how far back a test still counts as recently added, changed, failed or flaky, so that `always-select-new-changed-and-failing-tests` keeps it in every selection; the team states it as a number of runs or a period of time, such as the last ten runs or the last seven days, and records it beside the selection.
- `selector-retraining-cadence`: how often a learned test selector is retrained on recent test results, or a coverage-built impact map is updated, for `retrain-a-learned-selector`; the team states it as a period or an event, from each new build to once a week, and records it beside the model or the map.

## Selecting tests for a change

This section is informative: it shows one way to keep the rules, not a required method.

1. Fix the two revisions. Diff the head against a known-good base. Nx recommends the latest commit on `main` whose CI run succeeded; Pants finds the merge base with `origin/main` for presubmit runs; GitLab's `rules:changes:compare_to` names the ref to compare against where a pipeline has no natural base; target-determinator computes the Bazel targets changed between two Git commits.
2. Fetch enough history. Turborepo needs the whole history between base and head, and treats every package as changed when the checkout is too shallow.
3. Take every changed file. bazel-diff treats a supplied list of modified files as a correctness contract: it has to be a superset of what changed, since a changed file left off it has its impacted targets missed. bazel-diff hashes source files by content, and hashes every attribute and input of a target, so a change to any input marks the target impacted.
4. Walk the graph from the changed set to the tests:
   - Bazel: `rdeps(universe, changed)` gives the reverse dependencies, and `tests(...)` narrows them to test rules.
   - Nx: a task is affected when the change touches one of its declared inputs; a `dependsOn` edge alone does not make a task affected, so declare inputs accurately.
   - Pants: the changed files it finds from git select only themselves unless `--changed-dependents` adds the direct or transitive targets that depend on them.
   - Turborepo: `--affected` runs only the packages affected by changes on the current branch, comparing `main...HEAD` by default, and selects every task of a package in which any file changed.
   - Coverage-based tools build the map from production code to tests by recording coverage or instrumentation while each test runs. A tracer inside one language runtime misses dependencies that cross languages or processes.
5. Fall back to everything when the map runs out. Azure Pipelines Test Impact Analysis runs all tests for any commit it cannot understand and for any unknown file type; GitHub Actions runs a path-filtered workflow whenever generating the diff times out; GitLab's `rules:changes` is true for new-branch pipelines and pipelines with no push event unless `compare_to` names a base; Develocity runs all tests when its server is unreachable.
6. Treat shared inputs as reaching everything that uses them. By default Nx treats a lockfile change as affecting every task, and Pants treats a change to any dependency in a lockfile as changing every user of any of its dependencies. Gradle reruns tests only when tests or production code change, so an input it cannot model is rerun by hand.
7. Add the tests history marks. Azure TIA adds previously failing and newly added tests; Develocity Predictive Test Selection always chooses recently new, changed, failed or flaky tests. The team's `recent-test-window` says how far back that reaches.
8. Record the selection. Develocity build scans list which tests were selected and which were not, with the reason; Nx's `--explain` shows why each task is affected; target-determinator's verbose mode explains why each target runs; bazel-diff's log says whether each run was incremental or a fallback.
9. Keep a full run behind the subset, later in the pipeline or on a schedule: Azure TIA's configured periodic full run, Launchable's later and nightly full runs, Develocity's remaining-tests mode in nightly and pre-release stages, Meta's run of all tests on main every few hours, Xcode's umbrella scheme before integrating. Two later runs are wider selections, not full runs: Google TAP batches consecutive commits into a milestone and runs every target affected since the previous one, and Android's TEST_MAPPING maps a postsubmit group beside the presubmit one.
10. Check the selection before trusting it. Run the selected tests and then all tests and confirm the same failures (Azure TIA), use Launchable's observation mode, which runs the full suite and records what the subset would have run apart from it, or Develocity's simulator, which compares actual results with what selection would have done.

A GitHub Actions workflow skipped by a `paths` filter does not report its checks, which stay Pending, so a pull request that requires them stays blocked; GitHub advises against requiring a workflow that can be skipped. A path filter also selects whole workflows by pattern with no knowledge of dependencies.

## Examples

This section is informative; the record below is an illustration, not a required format.

A selection record for one change:

```text
Base: 4e1f0a2 (latest main commit with a green CI run)   Head: 9c7d3b1
Changed files (3): lib/pricing/discount.ts, lib/pricing/discount.test.ts, package-lock.json
Mode: fallback, for package-lock.json, a shared input the graph cannot trace to tests
Selected by graph:
  lib/pricing/discount.ts      -> pricing:test (declared input), checkout:test (depends
                                  on pricing), cart:test (depends on pricing)
  lib/pricing/discount.test.ts -> pricing:test (declared input)
Selected by fallback (package-lock.json): every test that uses an npm dependency:
  pricing:test, checkout:test, cart:test, search:test
Selected by history (recent-test-window: last 10 runs): tools:test (failed 2 runs ago)
Not selected: docs:test (uses no npm dependency, has no path to a changed file and
  has not been added, changed, failed or flaky in the last 10 runs)
Full suite: runs after merge to main
```

## What a reviewer looks for

Checks that the selection worked from every file changed between two named revisions, with a known-good base, and walked the dependency graph or recorded coverage from the modified code to the tests rather than path patterns or folders alone. Checks that every change of unknown reach, and every change to a shared input the selection cannot trace, selected everything, that each judgment the analysis was unsure of included the tests it might affect and said so, and that the tests added, changed, failed or flaky within the team's `recent-test-window` were added. Checks that the selection records what it selected, what it did not and why, and whether it fell back and what the fallback added; that a full run stands behind the subset, and that a batched affected run or a postsubmit group is not counted as that full run; that the selection has been compared with full runs of the same changes, with no failure the selection missed, and measured on the team's history; and that a path-skipped required check cannot block a merge. Where the selection is predictive, checks that execution was optimized first, that no security-related test is excluded by it, that a sensitive, business-critical system does not rely on it, and that the model is retrained at the team's `selector-retraining-cadence`. Where the selection uses a coverage-built impact map, checks that the map is updated at that cadence.

## A complete review must establish

- Each SHOULD rule is kept or its departure is stated: `select-by-dependency-graph-not-paths-alone`, `diff-against-a-known-good-base`, `select-from-every-changed-file`, `fail-closed-when-unsure`, `always-select-new-changed-and-failing-tests`, `run-the-full-suite-periodically`, `path-skipped-required-checks-resolve`, `record-why-each-test-was-selected`, `log-each-fallback`, `validate-selection-against-full-runs`, `measure-selection-recall-and-savings`, `optimize-execution-before-predictive-selection`, `keep-security-tests-out-of-predictive-exclusion`, `no-predictive-selection-for-critical-systems`, `retrain-a-learned-selector`.
- Each MAY rule is noted where it was used: `decide-change-by-content`, `batch-affected-runs`, `map-a-separate-postsubmit-group`.
- Each slot a rule names has the team's setting stated: `recent-test-window`, `selector-retraining-cadence`.

## A build must establish

- `select-by-dependency-graph-not-paths-alone`: the tests were chosen from declared dependencies and inputs or recorded coverage of the modified code, not from path patterns or folders alone.
- `diff-against-a-known-good-base`: the changes were computed between two named revisions with a known-good base.
- `select-from-every-changed-file`: the changed-file list holds every file that changed.
- `decide-change-by-content`: where used, a source file's change is decided from a hash of its content, and a target's from a hash of its attributes and inputs.
- `fail-closed-when-unsure`: each changed file the selection was unsure of has every test it might affect included, each change of unknown reach selected every test, and each change to an untraceable shared input selected every test that may use it.
- `always-select-new-changed-and-failing-tests`: the tests added, changed, failed or flaky within the team's `recent-test-window` are selected.
- `run-the-full-suite-periodically`: a full-suite run is set later in the pipeline or on a schedule.
- `batch-affected-runs`: where used, each batch runs every test affected by the changes since the previous batch.
- `map-a-separate-postsubmit-group`: where used, the mapping names its postsubmit group apart from its presubmit group.
- `path-skipped-required-checks-resolve`: no required check is left unresolved by a path-skipped workflow.
- `record-why-each-test-was-selected`: the selected and unselected tests are recorded with the reason for each.
- `log-each-fallback`: each run logs whether it was incremental or a full fallback, and each place the analysis was unsure is stated in the record, with the tests it might affect selected.
- `validate-selection-against-full-runs`: the selection has been compared with full runs of the same changes, with no missed failure.
- `measure-selection-recall-and-savings`: the failures still reported and the time or cost saved are measured on the team's history.
- `optimize-execution-before-predictive-selection`: where predictive selection is adopted, test execution was optimized first.
- `keep-security-tests-out-of-predictive-exclusion`: no security-related test is excluded by predictive selection.
- `no-predictive-selection-for-critical-systems`: no sensitive, business-critical system relies on predictive selection to choose its tests.
- `retrain-a-learned-selector`: a learned selector is retrained on recent results, or a coverage-built impact map is updated, at the team's `selector-retraining-cadence`.

## Rationale

This section is informative.

A selection is judged first on safety, selecting every affected test, and then on precision, selecting no unaffected one. Every safe selection tool read falls back to running everything when it cannot map a change: Azure Pipelines Test Impact Analysis for commits and file types it cannot understand, which Microsoft calls good from a safety perspective; bazel-diff, whose fallback costs speed but never correctness; Turborepo on a shallow checkout; GitHub Actions when the diff times out; GitLab when there is no push event; Develocity when its server is unreachable. A coverage-built map cannot tell which tests depend on a resource file, so such a file reruns everything. The tools fall back by design, and none words it as a requirement on its user, so the rules are recommendations.

Affected means transitively dependent: Google's TAP treats as affected every test target that directly or indirectly depends on the modified files, Meta notes that build dependencies under strict isolation find every test that could possibly be impacted, and Bazel, Nx, Pants and Turborepo all compute it from the build graph. Test impact analysis examines the differences in the code; selecting by the folders a change touches lets a change pass its own tests and break a downstream module, found only after merge. Path filters select whole workflows by pattern with no knowledge of dependencies, Nx carries a change only through declared inputs, and dependency selection is only as fine as the module graph it walks. No source speaks to judgments resting on commit messages or branch names, and path-based mapping (Nx inputs, GitHub Actions path filters, Android TEST_MAPPING) is the platform norm, which is why the rule asks for the dependency graph rather than paths alone. Coverage maps have blind spots too: a single-language dynamic tool cannot see dependencies that cross languages; Ekstazi, a JVM-level tracer, collected on average only 16.99% of the files RTSLinux observed on 420 revisions of 21 Java projects that escape the JVM (Celik et al., ESEC/FSE 2017, whose authors overlap with Ekstazi's, so the comparison is not independent); and in the Testar coverage-based tool Hammant describes, the tool cannot tell which tests depend on a resource file and can only re-run all tests or those the user names. Nx's and Pants' lockfile defaults show how tools treat a shared input they cannot trace, as does Gradle's forced rerun for an input it cannot model.

A diff is defined only between two revisions, so the base is named: Nx recommends the latest commit on main whose CI run succeeded, Pants the merge base with main for presubmit, and Target Determinator computes changed targets between two Git commits. A named ref, as GitLab's `compare_to` gives, is the departure the sources show where a pipeline has no natural base. bazel-diff requires its supplied changed-file list to be a superset of what changed, and a GitHub Actions diff over 3,000 files can miss a match, which is why the list is complete. bazel-diff hashes a source file's content, not its name or the commit metadata, so a file counts as changed only when its content did; that is worth using where names or commit metadata do not show what changed, and it is a MAY because the research shows it in bazel-diff alone.

Every source that reports a reason for its selection does so as a feature: Develocity, Nx and Target Determinator record or explain why each test or target was selected; Azure TIA reports its selection in the run's test summary and details, though the research does not establish what fields that report carries. A fallback costs speed but never correctness, so it does not show in the test results; bazel-diff's log says which path each run took, which is how a team sees how often its selection fell back. No source requires a written justification for each selected test, an account of each changed path or a statement of each fallback, so recording the selection, its fallbacks and the places it was unsure is a SHOULD. The four MUST rules of the previous version, kept then as the owner's text, are replaced here from the research at SHOULD, the strength the research supports.

Dependency selection over-selects, which is the cost the full run and measurement keep in view. At Meta it marked tests as impacted more often than necessary, many transitive build dependencies not being relevant to regression testing; at Google only 63K of 5.5 million affected tests analysed over a period ever failed (Memon et al., ICSE-SEIP 2017). Google's churn rules out running every affected target per change, so TAP batches consecutive commits into milestones, cut at a time its heuristics choose by trading the delay to execute the work against data on the freshest change, and runs every target affected since the previous one; batching is an option for a team whose change rate rules out per-change runs, and it is a MAY because the research shows it at Google alone. A separate postsubmit group is a MAY too: Android's TEST_MAPPING keeps presubmit and postsubmit groups apart in one mapping, so a mapped test can run after a change is submitted rather than before it, which is an option for tests a team keeps out of its pre-merge check; TAP tests in a presubmit and a postsubmit stage, and both are Google's practice. Ekstazi cut end-to-end test time by 32% on average and 54% on longer suites across 615 revisions of 32 Java projects (Gligoric et al., ISSTA 2015). Meta's predictive selection halved testing infrastructure cost while still reporting over 95% of individual test failures and over 99.9% of faulty changes; these figures are each organisation's own and are not replicated. Google's evaluation of history-based algorithms found they did worse than earlier reports suggested, which is why a team measures and validates on its own history rather than adopting a published figure.

The selecting sources keep a full run behind the subset: Microsoft recommends a periodic full run as the means to regulate selection, Launchable advises a later full run and keeping the nightly one, Develocity concedes that predictive selection trades comprehensiveness for speed and pairs it with a remaining-tests mode, AWS has the full set run asynchronously outside the development workflow, and Meta runs all tests on main every few hours. Apple's guidance is to run a subset test plan while working and the full umbrella scheme before integrating. Hammant mentions a nightly all-tests job only as something teams might choose; the research holds that claim at low trust. The build-graph tools and path filters read (Nx, Bazel, Pants, Turborepo, Target Determinator, bazel-diff, Gradle, GitHub Actions, GitLab) say nothing of a full run. Neither TAP's milestones nor Android's postsubmit groups is a full run. Azure TIA and Develocity both add tests selected for reasons outside the diff: previously or recently failing, newly added, recently changed or flaky. AWS advises optimizing test execution before adopting predictive selection, and keeping security-related tests and sensitive, business-critical systems out of its reach. Launchable's model learns from test history and the correlation between changed files and failed tests, not from a file-to-test map alone; Meta retrains its learned model weekly on recent results, Develocity updates its model with each new build scan, and a coverage-built map goes stale unless the team updates it in CI. No source fixes a window or a cadence: for the window Develocity says "recently" and Azure TIA "previously", neither with a number, and for the cadence Meta retrains weekly and says "regularly" while Develocity updates on every scan, so the rules leave the window and the cadence to the team as slots and ask that it state and record them.

## References

This section is informative; every reference below is informative, and none is normative.

- Microsoft, *Test Impact Analysis* (Azure Pipelines): https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis
- AWS, *Balance developer feedback and test coverage using advanced test selection* (Well-Architected DevOps Guidance): https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/qa.ft.4-balance-developer-feedback-and-test-coverage-using-advanced-test-selection.html
- Nx, *Affected*: https://nx.dev/docs/features/ci-features/affected
- Turborepo, *run* reference: https://turborepo.dev/docs/reference/run
- Bazel, *Query language*: https://bazel.build/query/language
- target-determinator: https://github.com/bazel-contrib/target-determinator
- bazel-diff: https://github.com/Tinder/bazel-diff
- Pants, *Advanced target selection*: https://www.pantsbuild.org/stable/docs/using-pants/advanced-target-selection
- Develocity, *Predictive Test Selection*: https://docs.develocity.ai/predictive-test-selection/
- Gradle, *Testing in Java & JVM projects*: https://docs.gradle.org/current/userguide/java_testing.html
- GitHub Actions, *Workflow syntax*: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- GitHub, *Troubleshooting required status checks*: https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
- GitLab, *CI/CD YAML syntax reference*: https://docs.gitlab.com/ci/yaml/
- Android, *Test mapping*: https://source.android.com/docs/core/tests/development/test-mapping
- Apple, *Organizing tests to improve feedback*: https://developer.apple.com/documentation/xcode/organizing-tests-to-improve-feedback
- Meta Engineering, *Predictive test selection*: https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/
- Machalica et al., *Predictive Test Selection* (arXiv 1810.05286): https://arxiv.org/pdf/1810.05286
- Memon et al., *Taming Google-Scale Continuous Testing* (ICSE-SEIP 2017): https://web.eecs.umich.edu/~xwangsd/courses/w23/readings/googletest.pdf
- Leong et al., *Assessing Transition-based Test Selection Algorithms at Google* (ICSE-SEIP 2019): https://mpapad.github.io/publications/pdfs/ICSE-SEIP2019.pdf
- Gligoric, Eloussi and Marinov, *Practical Regression Test Selection with Dynamic File Dependencies* (ISSTA 2015): https://users.ece.utexas.edu/~gligoric/papers/abstracts/GligoricETAL15Ekstazi.txt
- Celik et al., *Regression Test Selection Across JVM Boundaries* (ESEC/FSE 2017): https://par.nsf.gov/servlets/purl/10055460
- Launchable, *Use cases*, *How Launchable selects tests* and *Observing subset behavior*: https://help.launchableinc.com/features/predictive-test-selection/use-cases-for-predictive-test-selection/, https://help.launchableinc.com/features/predictive-test-selection/how-launchable-selects-tests/, https://help.launchableinc.com/features/predictive-test-selection/observing-subset-behavior/
- Paul Hammant, *The Rise of Test Impact Analysis*: https://martinfowler.com/articles/rise-test-impact-analysis.html
- Mill, *Selective testing*: https://mill-build.org/blog/3-selective-testing.html

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | fail-closed-when-unsure and unknown-reach-selects-everything merged into one rule, fail-closed-when-unsure, at SHOULD |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: test impact analysis, researched and written roled; every rule cites its research |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
