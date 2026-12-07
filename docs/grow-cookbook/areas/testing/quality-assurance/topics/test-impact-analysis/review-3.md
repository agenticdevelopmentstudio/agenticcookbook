# Review: test-impact-analysis

## Findings

- `rationale.md`, first paragraph, in the sentence restored for L2.31: "No source speaks to judgments resting on commit messages or branch names, and path-based mapping (Nx inputs, GitHub Actions path filters, Android TEST_MAPPING) is the platform norm, which is why the rule asks for the dependency graph rather than paths alone." This sentence lists Nx inputs as an example of path-based mapping, which contradicts `nx-selects-by-task-inputs` ("Nx selects a task when your change touches one of its inputs, not by the task hierarchy in the task graph"). It also contradicts the same paragraph, which says "Bazel, Nx, Pants and Turborepo all compute it from the build graph" and sets path filters apart from Nx ("Path filters select whole workflows by pattern ... Nx carries a change only through declared inputs"). And it contradicts `select-by-dependency-graph-not-paths-alone`, which cites `nx-selects-by-task-inputs` as evidence for selecting by the dependency graph. This is the only instance in the changed text. Fix: remove "Nx inputs" from the list of path-based mapping, so it reads "(GitHub Actions path filters, Android TEST_MAPPING directories)". Keep the rest of the sentence, so that L2.31 stays carried.

## Checked

- `log-each-fallback` now states, at SHOULD, each place the analysis was unsure, together with the tests it selected because of that. It cites `bazel-diff-fallback-logged` ("the log says which path each run took") and `develocity-records-selection-reason` (reason for each selected and unselected test). Its build-bar line was updated to match. It records rather than selects, so it does not overlap `fail-closed-when-unsure`.
- `validate-selection-against-full-runs` now requires confirming that the full runs report no failure the selection missed. This follows `azure-tia-validate-against-all-tests` ("If T1 passes, check that T2 passes as well ... check that T2 reports the same set of failures"). The rule is at SHOULD, and its build-bar line and the reviewer paragraph say the same.
- `decide-change-by-content` is split into the source-file content hash (`bazel-diff-content-hashes`, "For source_file inputs the content of the file are converted into a SHA256 value") and the target hash of all attributes and inputs (`bazel-diff-hashes-all-inputs`). It stays at MAY, and its build-bar line matches.
- `path-skipped-required-checks-resolve` ("or stop requiring the workflow") follows `gha-skipped-required-check-pending` ("Avoid requiring workflows that can be skipped"). The only change to `diff-against-a-known-good-base` is a comma.
- The restored figures in Rationale match their claims, and the source metadata in research.json matches the attributions:
  - Ekstazi/RTSLinux: 16.99%, 420 revisions of 21 projects, Celik et al. ESEC/FSE 2017, with Gligoric on both papers.
  - Ekstazi: 32% and 54%, 615 revisions of 32 projects, Gligoric et al. ISSTA 2015.
  - Google: 63K of 5.5M, Memon et al. ICSE-SEIP 2017.
  - TAP milestone heuristics: `tap-milestones-batch-commits`.
  - Apple's "subset test plan": `apple-test-plans-subset-and-full`.
  - Hammant's nightly job at trust 56: `hammant-nightly-all-tests`.
- The restored mechanics in "Selecting tests for a change" match their claims:
  - Pants: `pants-changed-dependents`.
  - Turborepo `main...HEAD`: `turborepo-affected-package-level`.
  - GitLab new-branch pipelines: `gitlab-changes-true-without-push`.
  - Azure "confirm the same failures": `azure-tia-validate-against-all-tests`.
  - Launchable observation mode: `launchable-observation-mode`.
  - GitHub Actions Pending checks: `gha-skipped-required-check-pending`.
  - Nx `dependsOn`: `nx-dependson-not-affected`.
- The new Rationale sentence on the four prior MUST rules matches research.md ("supported by the sources only at SHOULD").
- The intro now says the selection is "measured on the team's own history" and names no MUST rule. rules.md holds no MUST.
- A script over rules.md and research.json found:
  - every cited claim exists;
  - no rule cites a `-prior` claim;
  - every cited claim is named by some verdict;
  - every claim of a `supported` or `new` verdict is cited.
- The term "site" appears nowhere in the guideline.
- No claim describes a Mill full run after merge; the Mill claims are `mill-folder-based-selection-not-enough` and `mill-module-graph-granularity`.
- No claim says Launchable retrains its model.
- `pants-lockfile-change-all-users` has trust 78, not reduced trust.
- owner-list.md holds no real split and no open question.
- `cookr roles check` returned ok, with 18 rules, no findings and all four skills compiled.

## Rulings

- L2.1: disputed-accepted — the guideline holds no MUST rule, since routing.md replaced all four at SHOULD. The intro keeps the SHOULD and MAY clauses and adds the slots.
- L2.2: fixed — restored in Rationale with the figures and attribution of `rtslinux-ekstazi-misses-dependencies` and the Testar account of `hammant-resource-files-unmapped`.
- L2.3: disputed-accepted — the first clause is restored. The second clause is contradicted by `pants-lockfile-change-all-users`, which has trust 78 and whose quote states the behaviour, not a limit of the tool.
- L2.4: fixed — restored in Rationale as a named ref (`gitlab-compare-to-ref` says "ref"), together with the MAY reasoning for content hashing.
- L2.5: fixed — restored in Rationale.
- L2.6: disputed-accepted — restored, except "over 500K changes in a month", which `tap-affected-tests-rarely-fail` does not hold ("for a time period").
- L2.7: fixed — restored with 54% and Gligoric et al., ISSTA 2015.
- L2.8: disputed-accepted — restored for Microsoft, Launchable and Develocity, and widened with AWS and Meta. No claim holds a Mill run after merge.
- L2.9: fixed — restored in Rationale.
- L2.10: disputed-accepted — restored, except "criticises it as delaying bad news", which `hammant-nightly-all-tests` does not hold.
- L2.11: disputed-accepted — restored in the words of `apple-test-plans-subset-and-full` ("a subset test plan").
- L2.12: disputed-accepted — restored. "In Android alone" is contradicted, because `map-a-separate-postsubmit-group` also cites `leong-presubmit-and-postsubmit-stages`.
- L2.13: fixed — restored in Rationale.
- L2.14: disputed-accepted — owner-list.md is empty, and each item is settled by routing.md or by a rule.
- L2.15: fixed — the wording of `diff-against-a-known-good-base` is restored. The rule's own citations are authoritative, and `gitlab-compare-to-base` does not exist.
- L2.16: fixed — `decide-change-by-content` states the source-file content hash.
- L2.17: fixed — `validate-selection-against-full-runs` confirms that no failure was missed.
- L2.18: fixed — "make sure those required checks still resolve" is restored.
- L2.19: disputed-accepted — restored, except the flag name `--changed-since`, which no claim holds.
- L2.20: fixed — restored in step 5.
- L2.21: disputed-accepted — R1.2's merge into `fail-closed-when-unsure` settled this. No claim names the other input classes.
- L2.22: disputed-accepted — the statement is restored at SHOULD in `log-each-fallback` and its build-bar line. MUST is not supported, as research.md says.
- L2.23: fixed — the rule and the reviewer paragraph now carry "no failure the selection missed".
- L2.24: disputed-accepted — the four MUST rules were replaced at SHOULD by routing.md, and renames.json maps them.
- L2.25: fixed — the intro restores "measured on the team's own history".
- L2.26: disputed-accepted — no part of the guideline uses "site", and no claim defines it.
- L2.27: fixed — restored, with the milestone timing in the words of `tap-milestones-batch-commits` and the condition for the option.
- L2.28: disputed-accepted — restored for Meta and Develocity. No claim says Launchable retrains.
- L2.29: disputed-accepted — restored, except "none with a number", which `meta-retrain-weekly` contradicts.
- L2.30: disputed-accepted — the rules are no longer at MUST, and Rationale states the replacement at SHOULD.
- L2.31: fixed — the sentence is restored in Rationale. Its "Nx inputs" example is a new finding above.
- L2.32: disputed-accepted — merged into `fail-closed-when-unsure` by R1.2, with renames.json, and carried at SHOULD as its carve-out.
- L2.33: fixed — "so declare inputs accurately" is restored in step 4.
- L2.34: fixed — step 4 restores "runs only the packages affected by changes on the current branch".
- L2.35: disputed-accepted — no claim holds Mill's run after merge.
- L2.36: fixed — step 10 restores "confirm the same failures" and what the subset would have run.
- L2.37: fixed — the closing paragraph restores "does not report its checks" and the pattern-without-dependencies clause.
- L2.38: fixed — the reviewer paragraph restores "and said so", and `log-each-fallback` requires the statement.
- L2.39: disputed-accepted — the window clause is kept. The other clauses check replaced MUST rules, and the reviewer paragraph checks their replacements.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-impact-analysis` (guideline, 1.0.2): Pass 28 | Warn 2 | Fail 0. RESULT: CLEAN.
- WARN rule-has-rationale: `rationale.md` is topic-level prose and does not name rules one by one.
- WARN rule-specific-and-unambiguous: `no-predictive-selection-for-critical-systems` cites `aws-no-predictive-exclusion-of-security-tests`, the same claim as the security-tests rule. The warning does not hold: research.md attributes both practices to that claim ("Do not let predictive selection exclude security-related tests, and do not rely on it for sensitive, business-critical systems").
- The repo-wide `cookr validate` reports `unknown-claim` errors in other artifacts (for example `tune-recall-first`). None are in this artifact.

lint: clean

verdict: fail
