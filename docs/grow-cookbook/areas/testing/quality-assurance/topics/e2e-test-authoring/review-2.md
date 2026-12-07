# Review: e2e-test-authoring

## Findings

- `writing-a-spec.md`, step 7 (text changed this round): "Playwright keeps stored authentication state in a `playwright/.auth` directory added to `.gitignore`" states as Playwright's behaviour what claim `ks-pw-auth-dir-gitignore` records only as a recommendation that the user carries out ("We recommend to create playwright/.auth directory and add it to your .gitignore."). Playwright neither creates that directory nor ignores it. This is the only instance in the changed text. Fix: "Playwright recommends creating a `playwright/.auth` directory for stored authentication state and adding it to `.gitignore`."

## Checked

- `rules.md`, `e2e-synthetic-data-not-real-user-data` now cites `pg-ico-synthetic-data`, `ev-tw-production-data-hold` and `ev-tw-test-systems-less-protected`. All three are in research.json and none is refuted. The ICO quote ("You should consider synthetic data … where you do not need to, or cannot, share personal information") and research.md ("With the Thoughtworks Radar, this holds `e2e-synthetic-data-not-real-user-data`") support SHOULD.
- `rationale.md`: the sentence that said the ICO reaches only a MAY is gone. The new synthetic-data sentence matches the ICO quote and the claim's `multi-independent` basis.
- `rules.md`: the new `e2e-page-objects-keep-selectors-in-one-place` is a MAY that cites `ks-pw-pom-higher-level-api` (trust 80, not refuted, named by the supported verdict `e2e-page-objects-hold-no-assertions`). Its text follows the Playwright quote (a higher-level API, selectors captured in one place). MAY fits a source that describes the pattern without requiring it, and the rationale's new sentence says so.
- The new rule has its `a-build-must-establish.md` line ("where used, …", the form used for MAY lines) and its entry in the MAY list of `a-complete-review-must-establish.md`. It does not overlap `e2e-page-objects-hold-no-assertions`: one offers the pattern, the other limits what a page object asserts.
- `a-build-must-establish.md`, `e2e-sensitive-files-git-ignored` now reads "each local file holding secrets or stored authentication state is git-ignored", which matches the rule and no longer requires a directory.
- No supported or `new` claim is left without a rule now that `pg-ico-synthetic-data` and `ks-pw-pom-higher-level-api` are cited.
- `cookr roles check` reports ok with 53 rules (52 + the new MAY), no findings, and all four skills (builder, build-verifier, reviewer, review-verifier) compile.
- Frontmatter: the summary, tags, platforms and related list still describe the guideline. The new MAY rule does not change its scope.

## Rulings

- R1.1: fixed — `pg-ico-synthetic-data` is cited in `e2e-synthetic-data-not-real-user-data`, and the rationale sentence that held it to a MAY is replaced. `ks-pw-pom-higher-level-api` is carried by the new MAY rule `e2e-page-objects-keep-selectors-in-one-place`, which has its build line, its review MAY-list entry and a rationale sentence.
- R1.2: fixed — the build line now says "each local file holding secrets or stored authentication state is git-ignored", the wording the finding asked for.
- R1.3: routed — the finding belongs to the siblings `adc.guideline.testing.properties-of-good-tests` and `adc.guideline.testing.flaky-test-prevention` (testing/test-quality area), not to this topic. Neither sibling has a grow-cookbook topic folder or write-brief.md yet, so the finding is recorded in this topic's held-routing.md. The main session holds it there, to write into those siblings' write-briefs once the test-quality area plan is approved.

## Lint

/lint-artifact (guideline, compliance file `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`). The skill compiled the doc to the scratchpad and `cookr validate` passed for the whole cookbook. Separately, `cookr lint` Phase A reports that all 401 artifacts pass the deterministic checks.

- Shared checks FM-01 to FM-13 (including FM-11a): all PASS.
- Guideline checks: all PASS. They are GF-01, GF-02 and GF-03, conformance-statement, guideline-defines-scope, scope-at-beginning, gf-roled-parts, informative-part-says-so, gf-named-rules, gf-rule-cites-research, gf-research-folder, references-marked-normative-or-informative, gf-change-history, change-history-entry-per-version and change-history-newest-first.
- WARN GF-04: there is no `## Compliance` section. "A complete review must establish" and "A build must establish" cover the same ground under the roled-part layout.
- WARN keep-rule-lists-short: the Rules part holds many named rules, and some H3 groups may run past seven.

Pass: 31 | Warn: 2 | Fail: 0. RESULT: CLEAN.

lint: clean

verdict: fail
