
- Each SHOULD rule is kept or its departure is stated: `fail-closed-when-unsure`, `select-by-dependency-graph-not-paths-alone`, `diff-against-a-known-good-base`, `select-from-every-changed-file`, `always-select-new-changed-and-failing-tests`, `run-the-full-suite-periodically`, `validate-selection-against-full-runs`, `retrain-a-learned-selector`, `record-why-each-test-was-selected`, `log-each-fallback`, `measure-selection-recall-and-savings`, `path-skipped-required-checks-resolve`, `optimize-execution-before-predictive-selection`.
- Each SHOULD NOT rule is kept or its departure is stated: `keep-security-tests-out-of-predictive-exclusion`.
- Each MAY rule is noted where it was used: `decide-change-by-content`, `batch-affected-runs`, `map-a-separate-postsubmit-group`.

