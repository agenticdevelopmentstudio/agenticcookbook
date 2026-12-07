# Review: test-impact-analysis

## Findings

none

## Checked

- `select-by-dependency-graph-not-paths-alone` now cites `android-test-mapping-directory-rules`. The claim describes directory-based selection, which the rule says is not enough on its own, so the citation fits.
- `retrain-a-learned-selector` now covers a coverage-built impact map that is updated in CI at the `selector-retraining-cadence`. It now also cites `launchable-model-inputs` and `hammant-update-the-map`, and it stays at SHOULD. Its build-bar line, the reviewer paragraph and the slot description were updated to match. The `hammant-update-the-map` quote ("commit to updating the map at some frequency ... use your CI infrastructure") supports this wording.
- `fail-closed-when-unsure` absorbs `shared-inputs-select-everything` and stays at SHOULD. The shared-input case (lockfile, resource file, an input the build does not model) is kept as the narrower carve-out that selects "every test that may use that input". The rule cites the union of both rules' claims, and `hammant-resource-files-unmapped` appears once. The merged-away build-bar line is gone. The SHOULD list in `a-complete-review-must-establish.md` was updated.
- renames.json and artifact.json `rule_aliases` both map `shared-inputs-select-everything` to `fail-closed-when-unsure`. Neither name that was replaced (`shared-inputs-select-everything` or `no-predictive-selection-alone-for-critical-systems`) remains anywhere in the guideline text.
- `no-predictive-selection-for-critical-systems` was renamed in rules.md, `a-build-must-establish.md` and `a-complete-review-must-establish.md`. It still cites `aws-no-predictive-exclusion-of-security-tests` at SHOULD NOT.
- The new rationale sentences match `launchable-model-inputs` ("not just a simple mapping of files to tests") and `hammant-update-the-map`.
- A script over rules.md and research.json found that every cited claim exists, no rule cites a `-prior` claim, and every claim named by a `supported` or `new` verdict is cited by some rule.
- `cookr roles check` returned ok with 18 rules, no findings, and all four skills compiled.

## Rulings

- R1.1: fixed — `android-test-mapping-directory-rules` is now cited by `select-by-dependency-graph-not-paths-alone`. `retrain-a-learned-selector` now covers a coverage-built impact map and cites `launchable-model-inputs` and `hammant-update-the-map`. Its build-bar line, the review paragraph and the slot description were updated.
- R1.2: fixed — the two rules are merged into the SHOULD rule `fail-closed-when-unsure`, with the shared-input carve-out, citing the union of their claims. The alias is in renames.json and `rule_aliases`, the extra build-bar line is dropped, and the SHOULD list is updated.
- R1.3: fixed — the rule is renamed to `no-predictive-selection-for-critical-systems` in rules.md and in both establish parts.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-impact-analysis` (guideline): Pass 28 | Warn 1 | Fail 0. RESULT: CLEAN.
- The one WARN is GF-04: there is no `## Compliance` section. It is only required when other checks reference it, so it is informational.
- The repo-wide `cookr validate` reports `unknown-claim` errors in another guideline (`tune-recall-first…`). None of them are in this artifact.

lint: clean

verdict: pass
