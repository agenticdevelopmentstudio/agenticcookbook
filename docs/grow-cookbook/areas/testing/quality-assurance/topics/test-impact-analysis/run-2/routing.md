# Routing: test-impact-analysis

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **each-selection-justified-by-diff** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Develocity's Build Scan records which tests were selected and which were not, with the reason for each. (Develocity documentation (docs.develocity.ai); claim `develocity-records-selection-reason`)
  - from: Nx's --explain flag shows why each task is affected and can write the reasons as JSON. (Nx (nx.dev); claim `nx-explain-why-affected`)
  - from: target-determinator offers a verbose mode that explains why each target is selected to run. (GitHub (bazel-contrib); claim `target-determinator-verbose-explains`)
  - from: Microsoft's Test Impact Analysis is integrated into test reporting at summary and detail level, and a developer can use that reporting to validate the selection manually. (Microsoft Learn; claim `azure-tia-reports-selection`)
- **every-changed-path-accounted-for** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: When Microsoft's Test Impact Analysis sees an unknown file type in a commit, it runs all tests, which Microsoft calls good from a safety perspective. (Microsoft Learn; claim `azure-tia-unknown-file-type-runs-all`)
  - from: When bazel-diff is given a list of modified files, the list must be a superset of what actually changed, because a changed file left off it has its impacted targets missed. (GitHub (Tinder); claim `bazel-diff-changed-list-correctness-contract`)
  - from: A practitioner's account: a test impact tool cannot determine which tests depend on a resource file, and can only rerun all tests or those the user names. (martinfowler.com; claim `hammant-resource-files-unmapped`)
- **fail-closed-is-stated** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: When bazel-diff cannot derive impacted targets incrementally it falls back to a full generation, which costs speed but never correctness, and its log says which path each run took. (GitHub (Tinder); claim `bazel-diff-fallback-logged`)
  - from: Develocity's Build Scan records which tests were selected and which were not, with the reason for each. (Develocity documentation (docs.develocity.ai); claim `develocity-records-selection-reason`)
- **reasoning-cites-diff-contents** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Test impact analysis decides which tests a change most likely affects by examining the differences in the codebase, and runs only that subset. (Amazon Web Services (AWS Well-Architected DevOps Guidance); claim `aws-tia-examines-code-differences`)
  - from: A build-tool author's account: selecting tests by the folders a change touches is not enough, because a change can pass its own tests yet break downstream modules that depend on it, which is found only after merging. (Mill build tool blog (mill-build.org); claim `mill-folder-based-selection-not-enough`)
  - from: bazel-diff decides that a source file changed from a SHA256 hash of its content. (GitHub (Tinder); claim `bazel-diff-content-hashes`)

## Leave out

none

## Slots

- **always-select-new-changed-and-failing-tests** (slot `recent-test-window`): declare `recent-test-window` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Microsoft's Test Impact Analysis selects existing impacted tests together with previously failing tests and newly added tests. (Microsoft Learn; claim `azure-tia-robust-selection`)
  - from: Develocity Predictive Test Selection always chooses tests that are recently new, changed, failed or flaky, without fixing what 'recently' means in the guide. (Develocity documentation (docs.develocity.ai); claim `develocity-pts-always-chooses`)
  - the old value, which returns as the team's setting: "A selection SHOULD always include the tests that were added, changed, failed or flaky within a window the team states and records, whatever the change-based analysis selects."
- **retrain-a-learned-selector** (slot `selector-retraining-cadence`): declare `selector-retraining-cadence` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Meta retrains its selection model on a weekly basis with freshly collected data, asserts the new model meets predefined recall and selection-rate criteria, and only then deploys it. (arXiv (Facebook, Inc.); claim `meta-retrain-weekly`)
  - from: Meta's engineers state that a learned selector can be kept current by regularly retraining it on the test results of recently submitted changes. (Engineering at Meta; claim `meta-blog-retrain-regularly`)
  - from: Develocity trains its predictive model on code changes and test outcomes and updates it with each new Build Scan. (Develocity documentation (docs.develocity.ai); claim `develocity-model-updated-each-scan`)
  - from: Launchable's model is trained on test history, test characteristics, the historical correlation between changed files and failed tests, path similarity and change characteristics, not on a file-to-test map alone. (Launchable Docs (help.launchableinc.com); claim `launchable-model-inputs`)
  - from: A practitioner's account: a coverage-built impact map goes stale, so a team must commit to updating it at some frequency, using its CI. (martinfowler.com; claim `hammant-update-the-map`)
  - the old value, which returns as the team's setting: "A team that selects tests with a learned model SHOULD retrain it, on a cadence the team states and records, on the test results of changes submitted since it was last trained."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
