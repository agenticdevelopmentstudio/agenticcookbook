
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

