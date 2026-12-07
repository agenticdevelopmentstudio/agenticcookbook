# Review: test-impact-analysis

## Findings

- `rules.md`: three claims that verdicts name are cited by no rule. (1) `android-test-mapping-directory-rules` is named by the `supported` verdict of `select-by-dependency-graph-not-paths-alone`, so criterion 2 ("no claim with a `supported` or `new` verdict is left without a rule") requires a rule for it. (2) `launchable-model-inputs` and (3) `hammant-update-the-map` are two of the five claims routing.md says the slot rule `retrain-a-learned-selector` is written from, and `retrain-a-learned-selector` cites only the other three (`meta-retrain-weekly, meta-blog-retrain-regularly, develocity-model-updated-each-scan`). `hammant-update-the-map` covers a coverage-built impact map, which the rule's "learned model" wording leaves out. Fix: add `android-test-mapping-directory-rules` to the citation of `select-by-dependency-graph-not-paths-alone`, where it serves as the path- and directory-based selection the rule says is not enough. In `retrain-a-learned-selector`, cover a coverage-built impact map as well as a learned model ("retrain a learned selector, or regenerate a coverage-built impact map, at the `selector-retraining-cadence`"), and cite `launchable-model-inputs` and `hammant-update-the-map` too. Update its build-bar line, the review paragraph and the slot description to match.
- `rules.md`, `fail-closed-when-unsure` and `shared-inputs-select-everything`: these two rules require the same practice and are left as separate rules. In both, a change whose effect on tests the selection cannot trace selects every test it may reach. Both rules are SHOULD, both cite `hammant-resource-files-unmapped`, and the resource-file case appears in both with different scope. `fail-closed-when-unsure` lists "a resource file it cannot map" as a case that selects every test. `shared-inputs-select-everything` says an input the build does not model selects "every test that may use that input". Fix: merge them into one SHOULD rule, `fail-closed-when-unsure`, and keep the shared-input case as its narrower carve-out (a change to a shared input it cannot trace, such as a lockfile or an input the build does not model, selects every test that may use that input). The narrower carve-out binds. The merged rule cites the union of both rules' claims. Add `"shared-inputs-select-everything": "fail-closed-when-unsure"` to renames.json and to artifact.json `rule_aliases`, drop the merged-away rule's build-bar line, and update the SHOULD list in `a-complete-review-must-establish.md`.
- `rules.md`, `no-predictive-selection-alone-for-critical-systems`: the rule's name does not match its text. The word "alone" in the name suggests predictive selection is acceptable for a critical system when paired with something else. The text, and its claim `aws-no-predictive-exclusion-of-security-tests` ("relying on this approach for sensitive systems which are critical to your business"), say a team SHOULD NOT rely on it for such a system at all. Fix: rename the rule to `no-predictive-selection-for-critical-systems` and change its line in `a-build-must-establish.md` and `a-complete-review-must-establish.md` to match. The rule is new in this round, so renames.json needs no entry.

## Checked

- Every cited claim id exists in research.json and is named by some verdict. No rule cites a `-prior` claim.
- Every named rule ends with exactly one citation, `(claim: …)` or `(claims: …)`, with nothing after it.
- Every claim of every other `supported`, `new` and `contradicted` verdict is cited by some rule.
- Strength: no rule is at MUST. The four contradicted prior MUST rules are rewritten at SHOULD, which matches research.md ("supported by the sources only at SHOULD"). `decide-change-by-content`, `batch-affected-runs` and `map-a-separate-postsubmit-group` are at MAY, which the rationale justifies from single-source evidence. The two `new` rules are SHOULD and SHOULD NOT, which matches the second check's strength notes. The second check refuted nothing and dropped no citation.
- Replace: `each-selection-justified-by-diff`, `every-changed-path-accounted-for`, `fail-closed-is-stated` and `reasoning-cites-diff-contents` are rewritten from their routed claims, none in its prior words. renames.json and artifact.json `rule_aliases` map each one to its survivor (`record-why-each-test-was-selected`, `select-from-every-changed-file`, `log-each-fallback`, `select-by-dependency-graph-not-paths-alone`), and each survivor is at SHOULD.
- Slots: `recent-test-window` and `selector-retraining-cadence` are declared in `## Slots` with what values they take. The rules that name them fix no value.
- Real splits and Leave out are both none, and the text settles nothing that belongs to the owner.
- `a-build-must-establish.md` has exactly one line per named rule (19 of 19) and names nothing else. `cookr roles check` is ok with no findings and compiles all four skills.
- `a-complete-review-must-establish.md` lists every SHOULD rule and every MAY rule, and both slots.
- The how-to (`selecting-tests-for-a-change.md`) is marked informative and every tool fact in it traces to a research claim. It correctly says TAP milestones and Android postsubmit groups are not full runs.
- The example record is consistent with the rules: it names the base revisions, takes every changed file, records the lockfile fallback, adds tests by `recent-test-window`, gives the reason a test was not selected, and schedules a full run.
- Rationale and References are informative and match the research's sources.
- Frontmatter: `summary` is 156 characters and describes the new text. `tags`, `platforms` (none, since the guideline is tool-agnostic) and `related` (flaky-test-quarantine, test-pyramid, test-failure-triage, each one linked in the intro's scope) match the guideline.
- Cross-recipe consistency: the scope boundaries with the three sibling guidelines are stated, and nothing here duplicates them.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-impact-analysis` (compiled doc plus `cookr validate`):

- Shared checks FM-01 to FM-13: all PASS. `cookr validate` passed all 401 artifacts' frontmatter and link checks.
- GF-01, GF-02, GF-03: PASS.
- GF-04: WARN, no `## Compliance` section. guideline-formatting does not require one, and the build and review bars cover that ground.
- Structural: roles pass, and rule names are unique, kebab-case and cited to research.
- Summary: Pass 16 | Warn 1 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: fail
