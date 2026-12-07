# Review: test-failure-triage

## Findings

none

## Checked

- `rules.md`, `disposition-from-fixed-set` (changed this round): it now requires that the set "keeps a bug in the test code apart from a bug in the application", which is what `bp-gitlab-broken-test-definition` states ("a bug in the test code itself, not in the application code"). It stays at SHOULD, the strength of both merged rules. Its citations hold the union of both rules' citations (`bp-gitlab-broken-test-definition`, `bp-gitlab-failure-labels` and `bp-istqb-anomaly-may-be-other` were already in it), and every cited claim exists in research.json.
- `broken-test-kept-apart-from-product-bug` is gone from `rules.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`, and no other part (examples, how-to, review focus, rationale) still names it.
- renames.json and `rule_aliases` in artifact.json both map `broken-test-kept-apart-from-product-bug` to `disposition-from-fixed-set`.
- `a-build-must-establish.md`, the changed `disposition-from-fixed-set` line ("a bug in the test code is a class apart from a product bug"), matches the rule and is at its strength.
- `rationale.md`, paragraph 1 (changed this round): the Treeherder, Firebase Test Lab and Trunk sentence is deleted. What remains rests on claims the research holds (GitLab's sorting and scoped labels, Treeherder classifying every new failure, ISTQB's anomaly note), and nothing in it says a SHOULD practice is required. The deleted sentence is recorded in lossless.json with a reason that names the claims.
- `intro.md`: the definition "A *finding* is one failure's triage verdict." is deleted. The remaining uses of "findings" (how-to step 10 and `disposition-decides-the-action`) mean the investigation notes written into an issue (`bp-gitlab-findings-in-issue-note`), and nothing now contradicts that meaning.
- Frontmatter `summary` (151 characters), `tags` and `related` still match the guideline; merging the rule changes none of them.

## Rulings

- R1.1: fixed — `broken-test-kept-apart-from-product-bug` is merged into `disposition-from-fixed-set` at SHOULD with the union of their citations, the alias is in renames.json and `rule_aliases`, and its lines are removed from both bars.
- R1.2: fixed — the unsupported sentence on Treeherder, Firebase Test Lab and Trunk is deleted from rationale paragraph 1, and the paragraph now rests only on cited research.
- R1.3: fixed — the leftover definition of *finding* is deleted from `intro.md`.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-failure-triage`, with cookr run as instructed:

- PASS: FM-01 to FM-13 and FM-11a (frontmatter, UUID and index entry, H1, Change History, no placeholder text; all 401 artifacts passed the deterministic link and frontmatter checks).
- PASS: GF-01, GF-02 and GF-03 (summary paragraph, structured guidance, 25 rules with RFC 2119 keywords that each end with a `(claims: …)` citation), the scope and conformance statement, and the part roles and section order.
- WARN: GF-04, there is no `## Compliance` section. The build and review bars stand in for it.
- Pass: 13 | Warn: 1 | Fail: 0. RESULT: CLEAN.
- The repo-wide `cookr validate` reports failures (`prior-rule-kept`, `undeclared-slot`, `rule-cites-nothing`), but they are all in other guidelines. The rules they name (for example `should-quarant…`, `must-not-ignor…`, `must-treat-int…`, `repeat-new-tes…`, `fail-fast-on-mis…`) are not rules of this artifact.

lint: clean

verdict: pass
