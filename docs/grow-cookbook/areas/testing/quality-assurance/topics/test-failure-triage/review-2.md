# Review: test-failure-triage

## Findings

none

## Checked

- `rules.md` `flake-cites-same-code-history` now requires unchanged-code history "that shows the test both failing and passing". This matches the definition of a flake as differing outcomes on unchanged code in `pg-azure-flaky-definition`, `ks-circleci-flaky-same-commit`, `ks-buildkite-same-sha`, `ks-trunk-same-commit-detection`, `ks-develocity-flaky-single-build`, `ev-google-2016-flaky-rate`, `ks-playwright-flaky-status` and `ks-surefire-rerun-flaky`. The MUST, the intermittent clause and the citation list are unchanged.
- In `a-build-must-establish.md`, the `flake-cites-same-code-history` line reads "cites a failure and a pass of the test on unchanged code", as asked.
- `a-build-must-establish.md` `disposition-from-fixed-set`: the line now lists all six classes (product bug, bug in the test, stale test, flake, environment fault, investigating) and keeps the test-bug/product-bug split. It matches the rule.
- `a-build-must-establish.md` `evidence-states-what-was-observed` now includes "the test object and environment", and `bug-names-observed-misbehavior` now includes "the test object and environment". Both match their rules.
- `a-build-must-establish.md` `verdict-states-how-reproducible` now includes "how often it has failed in its recent runs", which matches the rule.
- `what-a-reviewer-looks-for.md`: the environment check now uses the rule's examples (a failure not tied to one test, a status-dashboard outage, subsequent runs passing once the environment recovered), and the same-environment retry is gone. The product-bug check now includes the steps that reproduce it. The flake check now matches the revised build line.
- The changed text adds no strength above the cited claims and does not reintroduce any `-prior` wording. The disputes.md notes, on not restoring the race basis and the cross-test signal, are consistent with routing.md and with the claims they name.

## Rulings

- R1.1: fixed — the rule and its build line now require a failure and a pass on unchanged code, with strength and citations unchanged.
- R1.2: fixed — all four build lines now carry the parts of their rules they had dropped.
- R1.3: fixed — the environment check uses the rule's examples without the same-environment retry, and the product-bug check names the reproduction steps.

## Lint

Lint result for Test Failure Triage (guideline): clean. 30 checks passed, 1 warned, 0 failed.

- `cookr compile` succeeded. The frontmatter, the index entry, the placeholder check, and the rules, slot and informative-part checks all passed.
- `cookr validate` reported `undeclared-slot` errors only in other artifacts (guidelines/plann…). None of them is in this artifact.
- WARN (informative-part-says-so): the first sentence of "What a reviewer looks for" does not say the section is informative. This is a warning, not an error.

lint: clean

verdict: pass
