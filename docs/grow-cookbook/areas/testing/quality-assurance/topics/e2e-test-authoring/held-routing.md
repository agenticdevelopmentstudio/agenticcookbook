# Sibling findings held, not routed

The driver brief for this phase forbids touching the testing/test-quality area, whose plan awaits the
owner's approval. These findings name topics of that area, so they were not written into a
test-quality write-brief.md. The main session has them, to route once that plan is approved.

- R1.3 (e2e-test-authoring round 1): siblings `cookbook/guidelines/testing/properties-of-good-tests`
  (`must-be-isolated`, `must-be-composable`, `must-be-deterministic`) and
  `cookbook/guidelines/testing/flaky-test-prevention` (`must-not-share-mutable-state`,
  `must-not-depend-on-execution-order`, `must-not-ignore-flaky-tests`,
  `must-treat-intermittent-failure-as-p1`): their MUSTs outrun what this topic's research supports
  for the E2E forms (SHOULD); re-check those rules' strength against research when they are grown.
  Full text: review-1.md.
