
This section is informative: it shows one way to keep the rules, not a required method.

1. Fix the two revisions. Diff the head against a known-good base. Nx recommends the latest commit on `main` whose CI run succeeded; Pants finds the merge base with `origin/main` for presubmit runs; GitLab's `rules:changes:compare_to` names the ref to compare against where a pipeline has no natural base; target-determinator computes the Bazel targets changed between two Git commits.
2. Fetch enough history. Turborepo needs the whole history between base and head, and treats every package as changed when the checkout is too shallow.
3. Take every changed file. bazel-diff treats a supplied list of modified files as a correctness contract: it has to be a superset of what changed, since a changed file left off it has its impacted targets missed. bazel-diff hashes source files by content, and hashes every attribute and input of a target, so a change to any input marks the target impacted.
4. Walk the graph from the changed set to the tests:
   - Bazel: `rdeps(universe, changed)` gives the reverse dependencies, and `tests(...)` narrows them to test rules.
   - Nx: a task is affected when the change touches one of its declared inputs; a `dependsOn` edge alone does not make a task affected.
   - Pants: `--changed-dependents` adds the direct or transitive dependents of the changed files.
   - Turborepo: `--affected` selects every task of a package in which any file changed.
   - Coverage-based tools build the map from production code to tests by recording coverage or instrumentation while each test runs. A tracer inside one language runtime misses dependencies that cross languages or processes.
5. Fall back to everything when the map runs out. Azure Pipelines Test Impact Analysis runs all tests for any commit it cannot understand and for any unknown file type; GitHub Actions runs a path-filtered workflow whenever generating the diff times out; GitLab's `rules:changes` is true when there is no push event to diff; Develocity runs all tests when its server is unreachable.
6. Treat shared inputs as reaching everything that uses them. By default Nx treats a lockfile change as affecting every task, and Pants treats a change to any dependency in a lockfile as changing every user of any of its dependencies. Gradle reruns tests only when tests or production code change, so an input it cannot model is rerun by hand.
7. Add the tests history marks. Azure TIA adds previously failing and newly added tests; Develocity Predictive Test Selection always chooses recently new, changed, failed or flaky tests. The team's `recent-test-window` says how far back that reaches.
8. Record the selection. Develocity build scans list which tests were selected and which were not, with the reason; Nx's `--explain` shows why each task is affected; target-determinator's verbose mode explains why each target runs; bazel-diff's log says whether each run was incremental or a fallback.
9. Keep a full run behind the subset, later in the pipeline or on a schedule: Azure TIA's configured periodic full run, Launchable's later and nightly full runs, Develocity's remaining-tests mode in nightly and pre-release stages, Meta's run of all tests on main every few hours, Xcode's umbrella scheme before integrating. Two later runs are wider selections, not full runs: Google TAP batches consecutive commits into a milestone and runs every target affected since the previous one, and Android's TEST_MAPPING maps a postsubmit group beside the presubmit one.
10. Check the selection before trusting it. Run the selected tests and then all tests and compare the failures (Azure TIA), use Launchable's observation mode, which runs the full suite and records the subset's results apart, or Develocity's simulator, which compares actual results with what selection would have done.

A GitHub Actions workflow skipped by a `paths` filter leaves its checks Pending, so a pull request that requires them stays blocked; GitHub advises against requiring a workflow that can be skipped.

