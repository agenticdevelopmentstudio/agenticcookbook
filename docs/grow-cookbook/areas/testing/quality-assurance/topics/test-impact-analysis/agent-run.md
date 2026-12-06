# Research agent run: test-impact-analysis

The research team could not run (team_probe: missing distributions: PyYAML, aiohttp, mcp, websockets); one fresh Opus Agent ran the `research` prompt. Its reply, verbatim:

I wrote the research for test-impact-analysis. The validate command printed "Research passed."

It also printed a warning that is not an error: 4 rules ("prior-rule-kept") still cite the cookbook's old text. These are each-selection-justified-by-diff, every-changed-path-accounted-for, fail-closed-is-stated and reasoning-cites-diff-contents. They are the four contradicted rules below. The fix is in rules.md when the topic is rewritten, so it is for the writing step, not this research.

Files:
- cookbook/guidelines/testing/quality-assurance/test-impact-analysis/research/research.json
- cookbook/guidelines/testing/quality-assurance/test-impact-analysis/research/research.md

Claims per question (77 in total):
- best-practices: 15 (including 4 prior claims)
- known-solutions: 38 (including 2 prior claims)
- platform-guidelines: 16
- experts-view: 8

Every claim is marked "single". No quote is held word for word by two independent publishers; where other sources agree in substance, the trust basis names them. Before writing, I re-checked every quote against the downloaded page or PDF text. One wrong attribution came out of that check: the trust basis for hammant-resource-files-unmapped now names the tool as Testar.

Verdicts:
- fail-closed-when-unsure — supported — azure-tia-safe-fallback, azure-tia-unknown-file-type-runs-all, turborepo-shallow-checkout-all-changed, gha-diff-timeout-always-runs, gitlab-changes-true-without-push, develocity-unreachable-runs-all, bazel-diff-fallback-logged, rts-safe-selects-all-affected
- each-selection-justified-by-diff — contradicted (sources support SHOULD, not MUST) — each-selection-justified-by-diff-prior, develocity-records-selection-reason, nx-explain-why-affected, target-determinator-verbose-explains, azure-tia-reports-selection
- every-changed-path-accounted-for — contradicted (SHOULD) — every-changed-path-accounted-for-prior, azure-tia-unknown-file-type-runs-all, bazel-diff-changed-list-correctness-contract, hammant-resource-files-unmapped
- fail-closed-is-stated — contradicted (SHOULD) — fail-closed-is-stated-prior, bazel-diff-fallback-logged, develocity-records-selection-reason
- reasoning-cites-diff-contents — contradicted (SHOULD) — reasoning-cites-diff-contents-prior, aws-tia-examines-code-differences, mill-folder-based-selection-not-enough, bazel-diff-content-hashes
- shared-inputs-select-everything — supported — nx-lockfile-affects-every-task, pants-lockfile-change-all-users, bazel-diff-hashes-all-inputs, gradle-unmodeled-inputs-need-rerun, hammant-resource-files-unmapped
- select-by-dependency-graph-not-paths-alone — supported — tap-affected-targets-reverse-dependencies, meta-build-deps-select-all-possibly-impacted, bazel-rdeps-operator, bazel-tests-operator, target-determinator-changed-targets, pants-changed-dependents, nx-selects-by-task-inputs, nx-dependson-not-affected, turborepo-affected-package-level, gha-paths-filter-any-match-runs, android-test-mapping-directory-rules, mill-folder-based-selection-not-enough, mill-module-graph-granularity, hammant-coverage-builds-the-map, single-language-rts-unsafe, rtslinux-ekstazi-misses-dependencies, meta-build-deps-overselect
- diff-against-a-known-good-base — supported — nx-base-latest-successful-commit, pants-merge-base-for-presubmit, gitlab-compare-to-ref, target-determinator-changed-targets
- select-from-every-changed-file — supported — bazel-diff-changed-list-correctness-contract, gha-diff-timeout-always-runs
- decide-change-by-content — supported — bazel-diff-content-hashes, bazel-diff-hashes-all-inputs
- always-select-new-changed-and-failing-tests — slot "recent-test-window" — always-select-new-changed-and-failing-tests-prior, azure-tia-robust-selection, develocity-pts-always-chooses
- run-the-full-suite-periodically — supported — azure-tia-periodic-full-run, develocity-remaining-tests-mode, develocity-pts-trades-comprehensiveness, launchable-full-suite-later-in-pipeline, launchable-full-suite-nightly, aws-full-suite-runs-asynchronously, meta-stabilization-runs-all-tests, apple-test-plans-subset-and-full, hammant-nightly-all-tests
- batch-affected-runs — supported — tap-milestones-batch-commits, tap-all-affected-infeasible-per-change
- map-a-separate-postsubmit-group — supported — android-test-mapping-presubmit-postsubmit, leong-presubmit-and-postsubmit-stages
- validate-selection-against-full-runs — supported — azure-tia-validate-against-all-tests, launchable-observation-mode, develocity-simulator-compares-actual-results, meta-learning-test-runs
- retrain-a-learned-selector — slot "selector-retraining-cadence" — retrain-a-learned-selector-prior, meta-retrain-weekly, meta-blog-retrain-regularly, develocity-model-updated-each-scan, launchable-model-inputs, hammant-update-the-map
- record-why-each-test-was-selected — supported — develocity-records-selection-reason, nx-explain-why-affected, target-determinator-verbose-explains, azure-tia-reports-selection
- log-each-fallback — supported — bazel-diff-fallback-logged, develocity-records-selection-reason
- measure-selection-recall-and-savings — supported — meta-predictive-selection-results, meta-learning-test-runs, develocity-simulator-compares-actual-results, launchable-observation-mode, tap-affected-tests-rarely-fail, ekstazi-time-savings, rtslinux-ekstazi-misses-dependencies, leong-selection-remains-open
- path-skipped-required-checks-resolve — supported — gha-skipped-required-check-pending, gha-paths-filter-any-match-runs
- optimize-execution-before-predictive-selection — new (SHOULD) — aws-optimize-before-predictive-selection
- keep-security-tests-out-of-predictive-exclusion — new (SHOULD NOT) — aws-no-predictive-exclusion-of-security-tests

There are no split verdicts, so open_questions is []. Research questions 5 (fail-closed) and 6 (evidence) are covered by the listed rules 1 and 17, so they did not need their own "new" verdicts.

Limitations recorded in research.json:
- No Buck2 documentation was read.
- Google TAP is read from copies of its papers hosted on third-party sites.
- Azure TIA covers only managed .NET code.
- log-each-fallback rests on how the tools are built, not on an explicit recommendation.
- The figures come from single organisations and have not been independently replicated.
- Apple and Android touch the topic only through subset test plans and presubmit/postsubmit mapping.
