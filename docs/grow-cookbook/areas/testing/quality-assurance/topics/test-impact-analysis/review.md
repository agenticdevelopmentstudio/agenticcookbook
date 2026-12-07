# Review: test-impact-analysis

## Findings

- `a-build-must-establish.md` (with `what-a-reviewer-looks-for.md` and `selecting-tests-for-a-change.md` step 11): three build-bar lines check less than their rule asks, so the build verifier never checks part of the rule (completeness; behavioral-requirements must-be-independently-testable). Every instance:
  - `keep-security-tests-out-of-predictive-exclusion`: the line ("no security-related test can be excluded by predictive selection") drops the rule's second SHOULD NOT, not relying on predictive selection for a sensitive system critical to the business (claim `aws-no-predictive-exclusion-of-security-tests`). The review-focus part ("predictive selection cannot exclude a security-related test") and how-to step 11 also leave it out, so no part apart from the rule itself carries it. Fix: add the second clause to the build-bar line, for example "…, and predictive selection is not relied on for a sensitive, business-critical system, or the departure is stated". Name it in the review-focus sentence and in step 11 as well.
  - `measure-selection-recall-and-savings`: the line ("the failures still reported and the time or cost saved are measured") leaves out the faulty changes still reported (change recall), which the rule names ("the share of test failures and faulty changes its selection still reports"). Fix: "the share of test failures and of faulty changes still reported, and the time or cost saved, are measured on the team's history".
  - `decide-change-by-content`: the line ("where used, a file's change is decided from a hash of its content") leaves out the rule's second half, a target's change decided from a hash of all its attributes and inputs (claim `bazel-diff-hashes-all-inputs`). Fix: "where used, a source file's change is decided from a hash of its content, and a target's from a hash of all its attributes and inputs, not from names or commit metadata".

## Checked

- Citations (scripted against research.json): each of the 17 rules ends with exactly one `(claim: …)`/`(claims: …)` citation with nothing after it. Every cited id is a claim in research.json that some verdict names. No rule cites a `-prior` claim.
- Coverage: every `supported` and `new` verdict has a rule, either under its own name or through a merge recorded in renames.json. Every non-prior claim that a verdict names is cited by at least one rule.
- Strength: each rule is at the strength of its weakest cited claim. The supported rules are SHOULD. `decide-change-by-content`, `batch-affected-runs` and `map-a-separate-postsubmit-group` are MAY, matching the claim bases (bazel-diff alone, TAP alone, Android/Google alone). The two `new` rules are SHOULD and SHOULD NOT, as the second check found for the AWS wording. There is no MUST anywhere. The second check refuted nothing and dropped no citation.
- Replace: the four contradicted rules are not in their prior MUST wording. Each is rewritten from its routed claims into a survivor that cites them:
  - `each-selection-justified-by-diff` became `record-why-each-test-was-selected`, which cites the same four claims.
  - `fail-closed-is-stated` became `log-each-fallback` (bazel-diff-fallback-logged, develocity-records-selection-reason).
  - `reasoning-cites-diff-contents` became `select-by-dependency-graph-not-paths-alone` (aws-tia-examines-code-differences, mill-folder-based-selection-not-enough), with the content-hash claim at MAY in `decide-change-by-content`.
  - `every-changed-path-accounted-for` became `select-from-every-changed-file` (bazel-diff-changed-list-correctness-contract), with its "candidates included anyway" half carried by `fail-closed-when-unsure`, which cites azure-tia-unknown-file-type-runs-all and hammant-resource-files-unmapped.
- Merge: `shared-inputs-select-everything` (SHOULD) is merged into `fail-closed-when-unsure` (SHOULD) at the lower strength, citing both rules' claims. renames.json has all five merged-away names, mapping to their survivors, and matches artifact.json `rule_aliases`.
- Overlaps: `log-each-fallback`'s clause about recording fallback-selected tests is a narrower case of `record-why-each-test-was-selected` at the same strength, and its main practice (logging incremental against fallback per run) is distinct. `validate-selection-against-full-runs` (compare before relying) and `measure-selection-recall-and-savings` (measure recall and savings on history) share claims but require different practices. No two rules require the same practice.
- Slots: `recent-test-window` and `selector-retraining-cadence` are declared in `## Slots`, one item each, with what each is and what values it takes. Their rules (`always-select-new-changed-and-failing-tests`, `retrain-a-learned-selector`) name the slot and fix no value. The "last 10 runs" in the examples and how-to is marked as an illustration in informative parts.
- Owner list and routing: there are no real splits, no open questions and no left-out rules, and the text settles no split.
- Source fidelity of the informative parts: the rationale, the how-to steps and the example record agree with the claims. Examples: Azure TIA's fallback and periodic full run, Turborepo's shallow checkout, the 3,000-file GitHub limit, the Ekstazi 16.99% and 32%/54% figures with their studies, Google's 63K of 5.5M, Meta's 95%/99.9% marked owner-reported and unreplicated, and TAP milestones and Android postsubmit marked as not full runs.
- Rationale explains each SHOULD and the conditions for each MAY (behavioral-requirements should-document-conditions-for-may-requirements, must-explain-rationale-for-should-requirements).
- Template conformance: the parts are in order (intro, Rules, Slots, how-to, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References, Change History), each roled. `cookr roles check` gives ok with 17 rules, no findings and four skills.
- The review bar lists all 13 SHOULD rules, the one SHOULD NOT and the 3 MAY rules. The build bar has exactly one line per named rule (17) and no stray line.
- Frontmatter: `summary` is 156 characters and describes the new text. `tags`, `platforms` (none: platform-neutral) and `related` match the guideline. The three related UUIDs are the three guidelines the intro scopes out, and they resolve. `version`, `modified` and the history are left for stage 5.
- No finding about a sibling topic.

## Lint

/lint-artifact (v2.0.2) on `cookbook/guidelines/testing/quality-assurance/test-impact-analysis`: Pass 31, Warn 3, Fail 0. RESULT: CLEAN.
- Shared checks FM-01 to FM-13: all PASS (related UUIDs and in-text `cookbook:` links resolve).
- Guideline checks GF-01 to GF-04, gf-roled-parts, declare-values-left-to-implementer, informative-part-says-so, gf-named-rules/stable-rule-identifiers, gf-rule-cites-research, gf-research-folder, change-history checks and references-marked: all PASS.
- WARN keep-rule-lists-short: there are 17 rules against a limit of seven.
- WARN one-requirement-per-rule: `fail-closed-when-unsure` joins three triggers (a result of the routed merge).
- WARN scope-holds-no-requirements/scope-at-beginning: the conformance sentence shares the scope paragraph.
- The lint notes that `cookr validate` fails for the cookbook as a whole, but none of its findings name this artifact (they are `prior-rule-kept` in other guidelines).

lint: clean

verdict: fail
