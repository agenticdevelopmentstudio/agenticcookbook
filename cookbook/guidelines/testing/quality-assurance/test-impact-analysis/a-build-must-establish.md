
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

