# Review: test-failure-triage

## Findings

none

## Checked

- `rules.md`, `evidence-states-what-was-observed` (changed this round): it now asks a verdict to state what was observed and where, the test object and environment, with the relevant log lines copied in, and adds `bp-istqb-defect-report-contents` to its citations. That claim lists the test object and environment and the relevant logs as defect-report contents. The second check refuted it (lowered 70->50), so it cannot carry MUST, and the rule stays at SHOULD. The claim is named by the `bug-names-observed-misbehavior` verdict, so the rule may cite it (criterion 4). The rule does not merge into `bug-names-observed-misbehavior`: that rule's practice is the product-bug report (actual against expected, steps to reproduce). This rule's practice is keeping observation apart from inference for every verdict. Both are SHOULD, so the shared environment item binds at one strength.
- `rules.md`, `disposition-decides-the-action` (changed this round): the added "marking the test flaky" is what `pg-azure-resolution-manual` states ("manual marking and unmarking test as flaky"), and the rule stays at SHOULD.
- Every rule in `rules.md` ends with its citation. Every cited claim exists in research.json and is named by some verdict, and none is a `-prior` claim (checked by script over all 25 rules).
- `a-complete-review-must-establish.md`: the changed `evidence-states-what-was-observed` and `disposition-decides-the-action` lines match their rules and are at their rules' strength.
- `triaging-a-failed-test.md` step 3 (changed): Xcode's three repetition modes (until first failure, until first pass, a fixed count) and retry-on-failure's "until it passes, up to a maximum" agree with `pg-apple-retry-on-failure` ("three test repetition modes"; "retry your test until it succeeds up to a specified maximum").
- `triaging-a-failed-test.md`, Flake line (changed): the statement that a sporadic race may equally be instability in the application is `bp-gitlab-e2e-sporadic-ambiguous` ("Sporadic failures could mean test flakiness OR application instability (race conditions, timing issues)"). That a race points to a likely cause matches the concurrency cause category of `ks-datadog-flaky-categories`. The line does not weaken the MUST of `flake-cites-same-code-history`.
- `triaging-a-failed-test.md`, Stale test line (changed): the *spec-rot* / *spec* definition is a definition of terms and states no practice, so it adds no rule. It does not bring back the left-out `spec-rot-names-new-assertion` (routing.md, Leave out).
- `what-a-reviewer-looks-for.md` (changed): the observed-and-where, log-lines and race wording matches `evidence-states-what-was-observed` and `flake-cites-same-code-history` as now written. It asks nothing those rules do not require.
- `intro.md` (changed): the added definition of *site* states no practice and conflicts with no rule.
- `rationale.md` (changed): the Firebase Test Lab addition matches `pg-firebase-retry-reproducible` (retry in Test Lab; the flaky-attempts recommendation, which the second check found on the page, outside the quote). The rationale is informative and carries no strength. The stale-test note matches research.md ("No source asks a stale-test verdict to state what the test should now assert") and `bp-istqb-anomaly-may-be-other` (change request). The published-triage sentence matches `bp-gitlab-issue-for-each-failure`, `bp-gitlab-retry-system-failure`, `pg-azure-resolution-manual`, `pg-pytest-xfail-dangerous` ("manual quarantine"), `ev-fowler-quarantine-fix`, `bp-chromium-sheriff-revert` and `bp-mozilla-retrigger-backout`. Its conclusion that triage does act agrees with routing.md, which records `triage-changes-nothing` as contradicted.
- `references.md` and the frontmatter `references` (changed): both now hold https://playwright.dev/docs/test-annotations and https://wiki.mozilla.org/Sheriffing/How_To/Treeherder (43 frontmatter references).
- Frontmatter: `summary` (155 characters) still describes the guideline, and `tags` and `related` are unchanged and still match. No platform-specific scope was added, so `platforms` stays empty.
- renames.json and `rule_aliases` in artifact.json agree on all six renamed or merged rules.
- `cookr roles check` on the folder: ok, 25 rules, no findings, and all four skills (builder, build-verifier, reviewer, review-verifier) compile. The scratchpad `cookr` wrapper is a shell script, so `python -P <wrapper>` fails with a SyntaxError. cookr was run as the command that wrapper `exec`s (the same venv python, `-P`, adtoolkit's `tools/development/cookbook/cookr/bin/cookr`, the same `-p`).

## Rulings

- L2.1: disputed-accepted — research.md holds the rule at MUST only on definitional grounds: every runner and CI system defines a flake by same-code history ("without that same-code evidence, a failure is not a flake by any of these definitions"). `bp-gitlab-e2e-sporadic-ambiguous` says a sporadic race may be application instability, so a race in the error cannot stand in for that history at MUST. The how-to's Flake line now names the race and says why it is not a basis.
- L2.2: fixed — the how-to's Stale test line now carries the sentence: a *spec-rot* verdict is the stale-test disposition under another name, the *spec* being the failed test.
- L2.3: fixed — `intro.md` now carries "A *site* is a system the team tests, such as a web site or an app." word for word.
- L2.4: fixed — the rationale now names Firebase Test Lab among the systems that define a flake by same-code history, with what its troubleshooting guide says (`pg-firebase-retry-reproducible`).
- L2.5: fixed — the rationale now says no source requires a stale-test verdict to carry the new assertion, and that the disposition's name is open (GitLab's stale test against ISTQB's change request), with this guideline using GitLab's name.
- L2.6: fixed — the rationale now says published triage files bugs, disables tests and reverts culprits, each with its source. `disposition-decides-the-action` and its build line now carry marking the test flaky (`pg-azure-resolution-manual`).
- L2.7: fixed — Playwright's *Annotations* page (https://playwright.dev/docs/test-annotations) is back in `references.md` and in the frontmatter references.
- L2.8: fixed — https://wiki.mozilla.org/Sheriffing/How_To/Treeherder is back in `references.md` and in the frontmatter references.
- L2.9: disputed-accepted — this is the same lost part as L2.1, and the same evidence settles it (research.md's definitional MUST on same-code history; `bp-gitlab-e2e-sporadic-ambiguous`). Everything else in the prior rule is carried by `flake-cites-same-code-history` at MUST.
- L2.10: fixed — how-to step 3 now carries Xcode's repeat-until-first-failure, until-first-pass and fixed-count modes (`pg-apple-retry-on-failure`'s three repetition modes).
- L2.11: disputed-accepted — this is the same lost part as L2.1, on the same evidence. The Flake line now names the race and says, from `bp-gitlab-e2e-sporadic-ambiguous`, that it does not stand in for same-code history.
- L2.12: disputed-accepted — two of its losses are restored, which fixes them. `evidence-states-what-was-observed`, the review focus and the build line now require stating what was observed and where, with the relevant log lines copied in. The third loss, the visible race as a flake basis, is disputed on L2.1's evidence, and the dispute is right.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-failure-triage` (guideline v1.0.2). The scratchpad `cookr` wrapper is a shell script, so the skill ran it directly instead of through python.

- PASS: FM-01 to FM-11a. Every required frontmatter field is present and valid, the H1 matches the title, and the `cookbook/index.json` entry (path and rdid) is right. `cookr validate` ends "Validation passed."; its prior-rule-kept notes are about other guidelines.
- PASS: FM-12 (Change History, three rows, newest first) and FM-13 (no placeholder text).
- PASS: GF-01 (the summary paragraph comes right after the H1), the scope and conformance statement, and GF-02 (structured guidance).
- PASS: GF-03 (every rule carries MUST, SHOULD or MAY) and the rule form (unique kebab-case names, each citing claims, with `research/` present).
- PASS: the roled parts, the `confidence-scale` slot (declared and used), and the heading structure.
- WARN: GF-04. There is no `## Compliance` heading; the review and build bars stand in for it.
- Pass: 20 | Warn: 1 | Fail: 0. RESULT: CLEAN.

lint: clean

verdict: pass
