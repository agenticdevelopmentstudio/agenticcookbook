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

When a change runs only the tests it can affect, choose them along the dependency graph from every file that changed against a known-good base, and run everything whenever the analysis cannot tell what a change reaches. Add the tests that are new, changed, failing or flaky within a window the team states, keep a full run behind the subset, and record why each test was or was not selected, so the selection can be checked against full runs and measured on the team's own history.

This guideline covers how any team that tests a product chooses which tests or test targets to run for a change: the selection methods (build-graph affected-target queries, coverage-based mapping, path filters and predictive selection), how a selection fails safe when it cannot map a change, which changes select everything, the full run kept behind a selection, and what a selection records so it can be checked. Excluding quarantined tests from the gating job is a selection by tag, not by change, and belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); how many tests a suite holds at each level belongs to [adc.guideline.planning.testing.test-pyramid](cookbook:a8f9c003-e970-4f28-bb7d-30a23b891b3f); classifying a selected test that failed belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d). Following this guideline means keeping each SHOULD rule below or stating why a selection departs from it, keeping each SHOULD NOT rule or stating why a selection departs from it, and using each MAY rule where it helps.

## Rules

- **fail-closed-when-unsure**: A selection that is unsure which tests a changed path can affect SHOULD include every test the path might affect, and every test when it cannot determine a change's reach at all, such as for a commit or a file type it cannot map, a checkout too shallow to diff, a diff that times out, a pipeline with no push to diff or a selection service it cannot reach; a change to an input that many tests share, such as a lockfile or a resource file, and that the selection cannot trace to particular tests, SHOULD select every test that may use that input. (claims: azure-tia-safe-fallback, azure-tia-unknown-file-type-runs-all, turborepo-shallow-checkout-all-changed, gha-diff-timeout-always-runs, gitlab-changes-true-without-push, develocity-unreachable-runs-all, bazel-diff-fallback-logged, rts-safe-selects-all-affected, nx-lockfile-affects-every-task, pants-lockfile-change-all-users, bazel-diff-hashes-all-inputs, gradle-unmodeled-inputs-need-rerun, hammant-resource-files-unmapped)
- **select-by-dependency-graph-not-paths-alone**: A selection SHOULD choose the tests from the differences a change makes to the code, taking the tests that directly or indirectly depend on what changed, from the build's declared dependencies and inputs or from coverage recorded while the tests ran, rather than from path patterns or the folders a change touches alone. (claims: aws-tia-examines-code-differences, tap-affected-targets-reverse-dependencies, meta-build-deps-select-all-possibly-impacted, bazel-rdeps-operator, bazel-tests-operator, target-determinator-changed-targets, pants-changed-dependents, nx-selects-by-task-inputs, nx-dependson-not-affected, turborepo-affected-package-level, gha-paths-filter-any-match-runs, android-test-mapping-directory-rules, mill-folder-based-selection-not-enough, mill-module-graph-granularity, hammant-coverage-builds-the-map, single-language-rts-unsafe, rtslinux-ekstazi-misses-dependencies, meta-build-deps-overselect)
- **diff-against-a-known-good-base**: A selection SHOULD compute what changed between two named revisions, taking as its base a known-good one such as the latest commit on the main branch whose CI run succeeded or the merge base with the main branch. (claims: nx-base-latest-successful-commit, pants-merge-base-for-presubmit, gitlab-compare-to-ref, target-determinator-changed-targets)
- **select-from-every-changed-file**: The list of changed files a selection works from SHOULD include every file that actually changed, holding more files than changed rather than fewer where it cannot be exact. (claims: bazel-diff-changed-list-correctness-contract, gha-diff-timeout-always-runs)
- **decide-change-by-content**: A selection MAY decide that a source file changed from a hash of its content, and that a target changed from a hash of all its attributes and inputs, rather than from its name or the commit metadata. (claims: bazel-diff-content-hashes, bazel-diff-hashes-all-inputs)
- **always-select-new-changed-and-failing-tests**: A selection SHOULD always include, whatever the change-based analysis selects, the tests that were added, changed, failed or flaky within the team's `recent-test-window`. (claims: azure-tia-robust-selection, develocity-pts-always-chooses)
- **run-the-full-suite-periodically**: A team that runs a selected subset SHOULD also run the full suite at some later point in its pipeline or on a schedule, such as before integrating, after merge, every few hours, nightly or before release, so that every test is eventually run and its failures reach the team. (claims: azure-tia-periodic-full-run, develocity-remaining-tests-mode, develocity-pts-trades-comprehensiveness, launchable-full-suite-later-in-pipeline, launchable-full-suite-nightly, aws-full-suite-runs-asynchronously, meta-stabilization-runs-all-tests, apple-test-plans-subset-and-full, hammant-nightly-all-tests)
- **batch-affected-runs**: Where running every affected test for each change is infeasible, a team MAY batch consecutive changes and run together every test affected by the changes since the previous batch. (claims: tap-milestones-batch-commits, tap-all-affected-infeasible-per-change)
- **map-a-separate-postsubmit-group**: A team that selects tests for a change MAY define, besides the group of tests that runs before a change is submitted, a separate group that runs after it is submitted. (claims: android-test-mapping-presubmit-postsubmit, leong-presubmit-and-postsubmit-stages)
- **validate-selection-against-full-runs**: Before relying on a selection, a team SHOULD compare it with full runs of the same changes and confirm that the full runs report no failure the selection missed. (claims: azure-tia-validate-against-all-tests, launchable-observation-mode, develocity-simulator-compares-actual-results, meta-learning-test-runs)
- **retrain-a-learned-selector**: A team that selects tests with a learned model or a coverage-built map SHOULD retrain or rebuild it at the team's `selector-retraining-cadence`, from the test results of recent changes. (claims: meta-retrain-weekly, meta-blog-retrain-regularly, develocity-model-updated-each-scan, launchable-model-inputs, hammant-update-the-map)
- **record-why-each-test-was-selected**: A selection SHOULD record which tests it selected and which it did not, with the reason for each, in a report a developer can use to check the selection. (claims: develocity-records-selection-reason, nx-explain-why-affected, target-determinator-verbose-explains, azure-tia-reports-selection)
- **log-each-fallback**: A selection SHOULD log, for each run, whether it selected incrementally or fell back to a full computation, and record each test it selected because it could not tell what the change reaches. (claims: bazel-diff-fallback-logged, develocity-records-selection-reason)
- **measure-selection-recall-and-savings**: A team SHOULD measure, on its own change history, the share of test failures and faulty changes its selection still reports and the testing time or cost it saves. (claims: meta-predictive-selection-results, meta-learning-test-runs, develocity-simulator-compares-actual-results, launchable-observation-mode, tap-affected-tests-rarely-fail, ekstazi-time-savings, rtslinux-ekstazi-misses-dependencies, leong-selection-remains-open)
- **path-skipped-required-checks-resolve**: Where a path filter can skip a workflow whose checks a pull request requires, the team SHOULD make sure those required checks still resolve, or stop requiring that workflow, so a skipped workflow does not block the merge. (claims: gha-skipped-required-check-pending, gha-paths-filter-any-match-runs)
- **optimize-execution-before-predictive-selection**: Before adopting machine-learned test selection, a team SHOULD first optimise how its tests run: running them in parallel, removing stale or ineffective tests, improving the infrastructure they run on and reordering them for faster feedback. (claim: aws-optimize-before-predictive-selection)
- **keep-security-tests-out-of-predictive-exclusion**: A team SHOULD NOT let predictive test selection exclude security-related tests, and SHOULD NOT rely on predictive selection for a sensitive system critical to its business. (claim: aws-no-predictive-exclusion-of-security-tests)

## Slots

- `recent-test-window`: how far back a test's addition, change, failure or flakiness keeps it in every selection; the team states it as a number of CI runs or a span of time, and records it beside each selection.
- `selector-retraining-cadence`: how often a learned selector is retrained, or a coverage-built map rebuilt; the team states it as a period, such as weekly, or as an event, such as every build, and records it.

## Selecting tests for a change

This section is informative: it shows one way to keep the rules, not a required method.

1. Fix the two revisions. Diff the head against a known-good base. Nx recommends the latest commit on `main` whose CI run succeeded; Pants directs presubmit runs to diff against the merge base with `origin/main`; GitLab's `rules:changes:compare_to` names the ref to compare against where a pipeline has no natural base; Target Determinator computes the Bazel targets changed between two Git commits.
2. Fetch enough history. Turborepo needs the whole history between base and head, and treats every package as changed when the checkout is too shallow.
3. Take every changed file. bazel-diff treats its list of modified paths as a correctness contract: a truly changed file left off it has its impacted targets missed. bazel-diff hashes source files by content, and hashes every attribute and input of a target, so any change to a target's inputs marks it impacted.
4. Walk the graph from the changed set to the tests:
   - Bazel: `rdeps(universe, changed)` gives the reverse dependencies, and `tests(...)` narrows them to test rules.
   - Nx: a task is affected when the change touches one of its declared inputs; a `dependsOn` edge alone does not make a task affected, so declare inputs accurately.
   - Pants: it finds the changed files from git, and `--changed-dependents` adds the direct or transitive dependents of what changed.
   - Turborepo: `--affected` runs only the packages affected by changes on the current branch, comparing `main...HEAD` by default and running all of a package's tasks when any file in it changed.
   - Gradle: the test task reruns only when the tests or the production code change, so a test that relies on an input the build cannot model needs a forced rerun.
   - Coverage-based tools build the map from tests to production code by recording coverage or instrumentation while each test runs. A tracer inside one language runtime misses dependencies that cross languages or processes.
5. Fall back to everything when the map runs out. Azure DevOps Test Impact Analysis runs all tests for any commit it cannot understand and for any unknown file type, such as HTML or CSS. GitHub Actions runs a path-filtered workflow whenever generating the diff times out, but a diff of more than 3,000 files can miss a match outside the first 3,000. GitLab's `rules:changes` is true for new-branch pipelines and pipelines with no push event unless `compare_to` names a base. Develocity runs all tests when its server is unreachable.
6. Treat shared inputs as reaching everything that uses them. By default Nx treats a lockfile change as affecting every task, and Pants treats a change to any dependency in a lockfile as changing all users of any dependency. A coverage-based tool cannot tell which tests depend on a resource file, and can only re-run all tests or those the user names.
7. Add the tests history marks. Azure TIA adds previously failing and newly added tests; Develocity Predictive Test Selection always chooses recently new, changed, failed or flaky tests. Neither says how far back "previously" or "recently" reaches, so the team states the window, its `recent-test-window`, as a number of runs, for example the last ten runs, or as a span of time, and records it beside the selection.
8. Record the selection. Develocity build scans list which tests were selected and which were not, with the reason; Nx's `--explain` shows why tasks are affected; Target Determinator's `-verbose` explains why each target runs; bazel-diff's log says whether each run was incremental or a fallback.
9. Keep a full run behind the subset, later in the pipeline or on a schedule: Azure TIA's configured periodic full run, Launchable's later and nightly full runs, Develocity's remaining-tests mode in nightly and pre-release stages, AWS's asynchronous full run outside the development workflow, Meta's run of all tests on the main branch every few hours, Xcode's umbrella scheme before integrating. Two later runs are wider selections, not full runs: Google TAP batches consecutive commits into a milestone and runs every target affected since the previous milestone, and Android's TEST_MAPPING maps a separate postsubmit group of tests beside the presubmit one.
10. Check the selection before trusting it. Run the selected tests and then all tests and confirm the same failures (Azure TIA), use Launchable's observation mode, which runs the full suite and records what the subset would have run, or use Develocity's simulator, which compares actual results with what selection would have done.
11. Before adopting a learned selector, first make the full run faster: run tests in parallel, remove stale or ineffective tests, improve the test infrastructure and reorder tests. Keep security-related tests out of what predictive selection may exclude, and do not rely on predictive selection for a sensitive, business-critical system.

A GitHub Actions workflow skipped by a `paths` filter leaves its checks Pending and does not report a result for them, so a pull request that requires them stays blocked; a path filter also selects whole workflows by pattern with no knowledge of dependencies.

## Examples

This section is informative; the record below is an illustration, not a required format.

A selection record for one change:

```text
Base: 4e1f0a2 (latest main commit with a green CI run)   Head: 9c7d3b1
Changed files (3): lib/pricing/discount.ts, lib/pricing/discount.test.ts, package-lock.json
Selected by graph:
  lib/pricing/discount.ts      -> pricing:test (declared input), checkout:test (depends
                                  on pricing), cart:test (depends on pricing)
  lib/pricing/discount.test.ts -> pricing:test (declared input)
Fallback: yes, for package-lock.json, a shared input the graph cannot trace to tests.
Selected by fallback (package-lock.json): every test that uses an npm dependency:
  pricing:test, checkout:test, cart:test, search:test
Selected by history (window: last 10 runs): tools:test (failed 2 runs ago)
Not selected: docs:test (uses no npm dependency, has no path to a changed file and
  has not been added, changed, failed or flaky in the last 10 runs)
Full suite: runs after merge to main
```

## What a reviewer looks for

Checks that the selection worked from every file changed between two named revisions, with a known-good base, and walked the dependency graph or recorded coverage to the tests rather than path patterns alone. Checks that every change of unknown reach, and every change to a shared input the selection cannot trace, selected everything, and that each judgment the analysis was unsure of included the tests it might affect and said so. Checks that the selection was chosen from the differences the change makes to the code, not from the folders it touches, and that the tests added, changed, failed or flaky within the team's `recent-test-window` were added. Checks that the selection records what it selected, what it did not and why, and whether it fell back; that a full run stands behind the subset, and that a batched affected run or a postsubmit group is not counted as that full run; that the selection has been compared with full runs and measured on the team's history; that a learned selector is retrained at the team's `selector-retraining-cadence`; and that a path-skipped required check cannot block a merge. Checks that execution was optimised before a learned selector was adopted, and that predictive selection cannot exclude a security-related test and is not relied on for a sensitive, business-critical system.

## A complete review must establish

- Each SHOULD rule is kept or its departure is stated: `fail-closed-when-unsure`, `select-by-dependency-graph-not-paths-alone`, `diff-against-a-known-good-base`, `select-from-every-changed-file`, `always-select-new-changed-and-failing-tests`, `run-the-full-suite-periodically`, `validate-selection-against-full-runs`, `retrain-a-learned-selector`, `record-why-each-test-was-selected`, `log-each-fallback`, `measure-selection-recall-and-savings`, `path-skipped-required-checks-resolve`, `optimize-execution-before-predictive-selection`.
- Each SHOULD NOT rule is kept or its departure is stated: `keep-security-tests-out-of-predictive-exclusion`.
- Each MAY rule is noted where it was used: `decide-change-by-content`, `batch-affected-runs`, `map-a-separate-postsubmit-group`.

## A build must establish

- `fail-closed-when-unsure`: each changed path the selection was unsure of has every test it might affect included, each change of unknown reach selected every test, and each change to an untraceable shared input selected every test that may use it.
- `select-by-dependency-graph-not-paths-alone`: the tests were chosen from the code differences along declared dependencies and inputs or recorded coverage, not path patterns or touched folders alone.
- `diff-against-a-known-good-base`: the changes were computed between two named revisions with a known-good base.
- `select-from-every-changed-file`: the changed-file list holds every file that changed.
- `decide-change-by-content`: where used, a source file's change is decided from a hash of its content, and a target's from a hash of all its attributes and inputs, not from names or commit metadata.
- `always-select-new-changed-and-failing-tests`: the `recent-test-window` is stated and recorded, and the tests added, changed, failed or flaky within it are selected.
- `run-the-full-suite-periodically`: a full-suite run is set later in the pipeline or on a schedule.
- `batch-affected-runs`: where used, each batch runs every test affected by the changes since the previous batch.
- `map-a-separate-postsubmit-group`: where used, the postsubmit group is named apart from the presubmit group.
- `validate-selection-against-full-runs`: the selection has been compared with full runs of the same changes, with no missed failure.
- `retrain-a-learned-selector`: the retraining cadence, the `selector-retraining-cadence`, is stated and recorded, and the model or map is retrained or rebuilt on it from the test results of changes submitted since its last training.
- `record-why-each-test-was-selected`: the selected and unselected tests are recorded with the reason for each.
- `log-each-fallback`: each run logs whether it was incremental or a full fallback, and records the tests selected because the analysis could not tell a change's reach.
- `measure-selection-recall-and-savings`: the share of test failures and of faulty changes still reported, and the time or cost saved, are measured on the team's history.
- `path-skipped-required-checks-resolve`: no required check is left unresolved by a path-skipped workflow.
- `optimize-execution-before-predictive-selection`: where a learned selector is adopted, test execution was optimised first.
- `keep-security-tests-out-of-predictive-exclusion`: no security-related test can be excluded by predictive selection, and predictive selection is not relied on for a sensitive, business-critical system.

## Rationale

This section is informative.

A selection is judged first on safety, selecting every affected test, and then on precision, selecting no unaffected one: the research defines the two axes, and the tools below give up precision whenever safety is in doubt. Every safe selection tool read falls back to running everything when it cannot map a change: Azure DevOps TIA for commits and file types it cannot understand, which Microsoft calls good from a safety perspective; bazel-diff, whose fallback costs speed but never correctness; Turborepo on a shallow checkout; GitHub Actions when the diff times out; GitLab when there is no push event. Develocity runs all tests when its server is unreachable. That is why unsure and unknown changes select widely. The tools fall back by design, and none words it as a requirement on the user, so the rules are recommendations.

Affected means transitively dependent: Google's TAP treats as affected every test target that directly or indirectly depends on the modified files, and Bazel, Nx, Pants and Turborepo all compute it from the build graph. Test impact analysis examines the differences a change makes to the code, AWS's guidance says, and a build-tool author warns that selecting by the folders a change touches is not enough, because a change can pass its own tests yet break the downstream modules that depend on it, which is found only after merging. Path filters select whole workflows by pattern with no knowledge of dependencies, Nx carries a change only through declared inputs, and dependency selection is only as fine as the module graph it walks. Coverage maps have blind spots too: Ekstazi, a JVM-level tracer, collected only 16.99% of the file dependencies an OS-level monitor found on the same projects (Celik et al., ESEC/FSE 2017, the authors comparing their own tool with an earlier one from their group), and the Testar tool Hammant describes cannot tell which tests depend on a resource file, so a resource file the user does not list re-runs all tests. Nx's and Pants' lockfile defaults show how tools treat a shared input they cannot trace, and Gradle asks for a forced rerun when tests rely on an input the build cannot model.

A diff is defined only between two revisions, so the base is named. Nx recommends the latest commit on main whose CI run succeeded, so every change since the last successful run is covered; Pants diffs presubmit runs against the merge base with main; Target Determinator computes changed targets between two Git commits; and Turborepo needs the whole history between base and head and treats every package as changed when the checkout is too shallow. A named ref, as GitLab's `compare_to` gives, covers a pipeline that otherwise has no diff base. bazel-diff hashes a source file's content, not its name or the commit metadata, so a file counts as changed only when its content did; that is worth using where names or commit metadata do not show what changed, and it is a MAY because the research shows it in bazel-diff alone. bazel-diff treats a supplied changed-file list as a contract that must be a superset of what changed, and GitHub Actions can miss a match in a diff of more than 3,000 files, which is why the list errs toward too many files. A fallback costs speed but never correctness, so it does not show in the test results; bazel-diff's log says which path each run took, which is how a team sees how often its selection fell back.

Dependency selection over-selects, which is the cost the full run and measurement keep in view. At Meta it marked tests as impacted more often than necessary; at Google only 63 thousand of 5.5 million affected tests analysed over a period ever failed (Memon et al., ICSE-SEIP 2017). Google's churn rules out running every affected target per change, so TAP batches consecutive commits into milestones, cut by heuristics that weigh delay against fresh results, and runs every target affected since the previous one; batching is an option for a team whose change rate rules out per-change runs, and it is a MAY because the research shows it at Google alone. Ekstazi cut end-to-end test time by 32% on average and 54% on longer suites across 615 revisions of 32 Java projects (Gligoric et al., ISSTA 2015). Meta's predictive selection halved testing infrastructure cost while still reporting over 95% of individual test failures and over 99.9% of faulty changes (Machalica et al., arXiv preprint, owner-reported and not replicated). Leong et al. replayed Google's history and found history-based algorithms performed worse than earlier reports suggested, which is why a team measures and validates on its own history rather than adopting a published figure.

The selecting sources keep a full run behind the subset: Microsoft recommends a periodic full run as the means to regulate selection, Launchable advises a later full run and keeping the nightly one, Develocity concedes that predictive selection trades comprehensiveness for speed and pairs it with a remaining-tests mode, AWS advises running the full set asynchronously outside the development workflow and feeding its failures back, and Meta runs all tests on its main branch every few hours to catch what earlier stages let through. The build-graph tools and path filters read (Nx, Bazel, Pants, Turborepo, Target Determinator, bazel-diff, Gradle, GitHub Actions, GitLab) say nothing of a full run. Hammant reports that teams may run a smaller suite per commit and also a nightly job that runs all tests; the research holds that practitioner account at low trust. Apple's guidance is to run a subset test plan while developing and the full umbrella scheme before integrating. Android's TEST_MAPPING keeps presubmit and postsubmit groups apart in one mapping, so a mapped test can run after a change is submitted rather than before it, and Google's TAP tests in a presubmit and a postsubmit stage; that is an option for tests a team keeps out of its pre-merge check, and it is a MAY because the research shows it only at Android and Google. Neither TAP's milestones nor Android's postsubmit groups is a full run. Azure TIA and Develocity both add tests selected for reasons outside the diff: previously or recently failing, newly added, recently changed or flaky. Develocity, Nx and Target Determinator record or explain why each test or target was selected; Azure TIA reports its selection in the run's test summary and details, though the research does not establish what fields that report carries. Meta retrains its learned model weekly on fresh data and deploys it only after it meets recall and selection-rate criteria, Develocity updates its model with each build scan, and Hammant warns that a coverage-built map goes stale unless the team commits to updating it. No source fixes a window or a cadence: Develocity says "recently" and Azure TIA "previously", while Meta retrains weekly and Develocity on every scan, so the window and the cadence are slots the team sets and records.

Tools record a reason per selection and treat every changed file as an input, which supports recording and completeness at SHOULD, but no source requires a written justification per selection, a written account of every changed path or a statement of each fallback, and tools select tests for reasons outside the diff. No source speaks to judgments resting on commit messages or branch names, and path-based mapping is the platform norm: Nx inputs, GitHub Actions path filters and Android TEST_MAPPING directories all map a change to tests by the paths it touches, and the last two select by pattern with no knowledge of dependencies, which is why the rules ask for the dependency graph and the code differences rather than paths alone. AWS's DevOps guidance asks a team to optimise test execution before adopting machine-learned selection, and recommends against letting predictive selection exclude security-related tests or relying on it for sensitive, business-critical systems; it is the one source read on either point, so both rules stand at SHOULD and SHOULD NOT.

## References

This section is informative; every reference below is informative, and none is normative.

- Microsoft, *Test Impact Analysis* (Azure Pipelines): https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis
- AWS, *Balance developer feedback and test coverage using advanced test selection* (DevOps Guidance QA.FT.4): https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/qa.ft.4-balance-developer-feedback-and-test-coverage-using-advanced-test-selection.html
- Nx, *Run only tasks affected by a PR*: https://nx.dev/docs/features/ci-features/affected
- Turborepo, *run* reference: https://turborepo.dev/docs/reference/run
- Bazel, *Query language*: https://bazel.build/query/language
- Target Determinator: https://github.com/bazel-contrib/target-determinator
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
