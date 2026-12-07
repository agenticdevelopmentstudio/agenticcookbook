# Review: test-impact-analysis

## Findings

none

## Checked

- `a-build-must-establish.md`, `keep-security-tests-out-of-predictive-exclusion`: the line now carries both SHOULD NOTs of the rule, matching `aws-no-predictive-exclusion-of-security-tests`.
- `what-a-reviewer-looks-for.md`: the last sentence now also checks that predictive selection is not relied on for a sensitive, business-critical system.
- `selecting-tests-for-a-change.md` step 11: now also says not to rely on predictive selection for a sensitive, business-critical system, so the step agrees with the rule.
- `a-build-must-establish.md`, `measure-selection-recall-and-savings`: the line now measures the share of test failures and of faulty changes still reported, and the time or cost saved, as the rule states.
- `a-build-must-establish.md`, `decide-change-by-content`: the line now covers both halves of the rule (a source file by content hash, a target by a hash of all attributes and inputs, not names or commit metadata), matching `bazel-diff-content-hashes` and `bazel-diff-hashes-all-inputs`. It keeps "where used", which suits a MAY rule.
- `rationale.md`, first paragraph (changed): "judged first on safety … then on precision" now says where it comes from. `rts-safe-selects-all-affected` defines the two axes, and the fallback claims that follow (Azure TIA, bazel-diff, Turborepo, GitHub Actions, GitLab, Develocity) show tools giving up precision when safety is in doubt. The order follows from those claims, so it is not a factual error.
- `rationale.md`, last paragraph (changed): "Nx inputs, GitHub Actions path filters and Android TEST_MAPPING directories all map a change to tests by the paths it touches" agrees with `nx-selects-by-task-inputs` (a task is selected when the change touches one of its declared inputs), `gha-paths-filter-any-match-runs` and `android-test-mapping-directory-rules`. Only the last two are said to lack dependency knowledge, which keeps Nx apart, as `select-by-dependency-graph-not-paths-alone` requires. The paragraph's AWS sentence still matches both halves of the rule at SHOULD / SHOULD NOT.
- The strength of the three revised rules is unchanged (SHOULD NOT, SHOULD, MAY), and each still ends with its citations. Every cited claim exists in research.json.
- `cookr roles check` passes: 17 rules, no findings, and all four skills compile.
- The diff shows no other changed text. disputes.md covers lossless entries only and disputes no open finding.

## Rulings

- R1.1: fixed — all three build-bar lines now carry their full rule (security plus the business-critical clause, failure and faulty-change recall plus savings, and file plus target hashing). The review-focus sentence and how-to step 11 now name the second SHOULD NOT as well.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-impact-analysis` (guideline, compliance `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`): Pass 29 | Warn 3 | Fail 0, RESULT: CLEAN.
- [WARN] `keep-rule-lists-short`: the Rules part has 17 items; the recommended maximum is 7.
- [WARN] `informative-part-says-so`: `what-a-reviewer-looks-for.md` (role review-focus) does not say in its first sentence whether it is informative or normative.
- [WARN] `one-requirement-per-rule`: several rules (for example `fail-closed-when-unsure`) bundle more than one requirement.
All other shared (FM-01 to FM-13) and guideline checks pass. The repo-wide `cookr validate` passes.

lint: clean

verdict: pass
