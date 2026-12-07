
# Flaky Test Prevention

Flaky tests destroy confidence. Most flaky tests are flaky from the first version written, so prevent them where they are written: keep each test isolated from the others and from the order they run in, keep unit tests off the real network and disk, control time instead of waiting on it, seed random values, run concurrent code under a race detector, prefer small tests, and repeat a new test before it is merged. A test that turns out flaky anyway is tracked and fixed, never ignored, and a retry is not its fix.

This guideline covers how a test author and a team keep automated tests from becoming flaky: the reported causes of flakiness, the isolation, boundary, time, randomness and concurrency practices that remove them, and the checks that find a flaky test before it merges. Isolation and execution order are set out in full in [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c); this guideline states them only as causes of flakiness. What happens to a test once it is known to be flaky (detection, quarantine, the owner and deadline, the fix-or-delete decision and the return to the gating suite) is the lifecycle of [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8); this guideline keeps only its handling rules that the research for this topic supports. Classifying a single failed run belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d).

Following this guideline means keeping each SHOULD and SHOULD NOT rule below or stating why a test or a suite departs from it, and using the team's setting of each slot.

