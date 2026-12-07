# Write brief: flaky-test-quarantine

## From flaky-test-prevention's review

- R1.3: Sibling `adc.guideline.testing.flaky-test-quarantine` (4f5fe9ef-1bf8-4354-92c7-92d9e28673b8). This finding is criterion 7: the orchestrator routes it, and this topic does not fix it. This guideline names the sibling as the home of the handling lifecycle. The sibling states, at MUST or MUST NOT and with no research citation, practices that this topic's research supports only at SHOULD or SHOULD NOT:
  - `may-use-retries-only-as-detection-signal` ("MUST NOT be used as a silent cure") and `must-not-restore-on-masked-failure`, against `retries-do-not-fix-flakiness` (SHOULD NOT; `retries-are-not-a-fix` is "worded as discouragement and caution, not prohibition"; `flaky-marking-encourages-ignoring` was refuted).
  - `must-not-stall-in-quarantine`, `must-not-roll-over-silently` and `must-not-become-permanent-parking-lot`, against `should-quarantine-flaky-tests-immediately`, `fix-flaky-tests-at-team-priority` and `quarantine-can-mask-bugs` (advice-level; the time limit is Fowler's example).
  - `must-mark-quarantined-tests-explicitly` ("never commented out or deleted"), which conflicts with `delete-or-rewrite-flaky-test` and with this guideline's "then fixed or deleted".
  Fix, in the sibling: re-check these rules' strength against research, and drop "or deleted" from the conflict above, when the sibling is grown under `/grow-cookbook`.
