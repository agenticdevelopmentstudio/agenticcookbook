
- `recent-test-window`: how far back a test still counts as recently added, changed, failed or flaky, so that `always-select-new-changed-and-failing-tests` keeps it in every selection; the team states it as a number of runs or a period of time, such as the last ten runs or the last seven days, and records it beside the selection.
- `selector-retraining-cadence`: how often a learned test selector is retrained on recent test results, for `retrain-a-learned-selector`; the team states it as a period or an event, from each new build to once a week, and records it beside the model.

