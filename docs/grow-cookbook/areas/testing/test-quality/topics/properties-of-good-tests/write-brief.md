## From e2e-test-authoring's review

- R1.3: Sibling topics, routed by the orchestrator and not this topic's to fix (criterion 7; cookbook-compliance `must-not-contradict-applicable-guidelines`, cross-recipe-consistency). This guideline's research supports only SHOULD for the E2E forms of isolation, determinism and fixing flaky tests: `write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`. Two siblings state the same practices as MUST or MUST NOT with no research citation:
    - `adc.guideline.testing.properties-of-good-tests` (e5af9ba5-f484-40c3-9738-470090f5241c): `must-be-isolated`, `must-be-composable`, `must-be-deterministic`.
    - `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379): `must-not-share-mutable-state`, `must-not-depend-on-execution-order`, `must-not-ignore-flaky-tests`, `must-treat-intermittent-failure-as-p1`.
    A spec can depart from this guideline's SHOULD as permitted and still break the sibling's MUST. This guideline's rationale already discloses the gap. Fix, in those siblings: re-check those rules' strength against research when they are grown under `/grow-cookbook`.
