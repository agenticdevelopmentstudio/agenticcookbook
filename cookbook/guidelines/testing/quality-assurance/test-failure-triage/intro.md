
# Test Failure Triage

Before anyone fixes a failed automated test, gather its evidence, rerun it on the same revision and give the failure one disposition from a fixed set: a product bug, a bug in the test, a test made stale by an intended change, a flake, an environment fault, or uncertain while the evidence is still open. A flake verdict always cites the test's outcome history on unchanged code, a pass on retry never clears the product of a bug, and every verdict keeps what was observed apart from what is inferred, says how reproducible the failure is and how confident the verdict is, and names what would change it.

This guideline covers how a team that tests a product triages a failed automated test: who triages it, what evidence is gathered before a verdict, which disposition the failure is given and what separates the dispositions, how the verdict states its evidence, its reproducibility and its confidence, and how the verdict decides what is done next. What happens to a test once it is known to be flaky (quarantine and the fix-or-delete lifecycle) belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8) and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379). Production incidents belong to [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924), and tracking the bug a triage turns up belongs to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91).

Following this guideline means keeping every MUST rule below without exception, keeping each SHOULD and SHOULD NOT rule or stating why a triage departs from it, and noting each MAY rule where it is used.

