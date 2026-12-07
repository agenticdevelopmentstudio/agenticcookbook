# Review: test-failure-triage

## Findings

- `rules.md`, `flake-cites-same-code-history` (the guideline's only MUST), and its line in `a-build-must-establish.md`: the rule requires "the test's outcome history on unchanged code" and the build line "outcome history on unchanged code". Read literally, a verdict citing a history of nothing but failures on one revision meets that check. The cited claims define a flake by *differing* outcomes on unchanged code: a pass and a fail on the same commit (`pg-azure-flaky-definition`, `ks-circleci-flaky-same-commit`, `ks-buildkite-same-sha`, `ks-trunk-same-commit-detection`, `ks-develocity-flaky-single-build`, `ev-google-2016-flaky-rate`), and a pass after a failed first run (`ks-playwright-flaky-status`, `ks-surefire-rerun-flaky`). research.md holds the MUST on that definitional ground alone. The "such as" examples imply that reading, but they do not bind it, so the MUST does not give a clear PASS/FAIL (behavioral-requirements, must-be-independently-testable). Fix: make the rule require history on unchanged code that shows the test both failing and passing, such as a pass on retry or a failure and a pass on the same revision, and keep the strength, the intermittent clause and the citation as they are. Change the build line to "each flake verdict cites a failure and a pass of the test on unchanged code".
- `a-build-must-establish.md`: four lines drop part of the rule they stand for, so a build can pass the line while it breaks the rule. All four instances:
  - `disposition-from-fixed-set`: the line keeps only "a bug in the test code is a class apart from a product bug". It drops what the rule says the set must cover: a product bug, a bug in the test, a stale test, a flake, an environment fault, and a value that holds the failure open while it is investigated.
  - `evidence-states-what-was-observed`: the line drops "the test object and environment", which the rule requires the verdict to state.
  - `bug-names-observed-misbehavior`: the line drops "the test object", leaving only the environment.
  - `verdict-states-how-reproducible`: the line drops "how often it has failed in its recent runs".

  Fix: add the missing part to each line.
- `what-a-reviewer-looks-for.md`: two checks disagree with their rules.
  - Environment: the environment-verdict check lists "a status page, a retry in that environment or the runs that followed". `environment-verdict-checks-outside-causes` does not list a retry in that environment as evidence of an outside cause. A same-environment retry is the flake/reproducibility signal of `rerun-on-same-revision-before-calling-flake`. The check also omits the rule's first example, "a failure not related to any specific test".
  - Product bug: the product-bug check ("names the actual and expected result and where it was seen") omits the steps that reproduce it, which `bug-names-observed-misbehavior` requires.

  Fix: change the environment examples to the rule's (a failure not tied to one test, a status-dashboard outage, subsequent runs passing once the environment recovered), and add "and the steps that reproduce it" to the product-bug check.

## Checked

- Every rule ends with exactly one citation and nothing after it. Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim (checked by script against research.json).
- Strength rule: the one MUST (`flake-cites-same-code-history`) cites no claim that the second check refuted. Every rule that cites a refuted claim (`bp-gitlab-issue-for-each-failure`, `bp-gitlab-failure-labels`, `bp-gitlab-investigating-default-label`, `bp-istqb-anomaly-may-be-other`, `bp-istqb-defect-report-contents`, `pg-firebase-retry-reproducible`, `bp-gitlab-e2e-subsequent-runs`, `bp-gitlab-environment-definition`, `bp-icd203-explain-uncertainty`, `bp-icd203-indicators`, `bp-mozilla-retrigger-backout`) is at SHOULD or below. No "citation dropped" claims exist for this topic.
- Strengths match research.md: SHOULD for the contradicted rules and the new practices, SHOULD NOT for `pass-on-retry-does-not-clear-a-bug`, MAY for `time-box-solo-investigation` (one organization's figure), `record-flake-cause-category` and `known-failure-marked-expected-with-reason`, and MUST on definitional grounds for the flake rule.
- Every `supported` and `new` verdict has a rule, under its own name or the name renames.json maps it to. `broken-test-kept-apart-from-product-bug` is merged into `disposition-from-fixed-set` at SHOULD, the same strength as both. Uncited verdict claims are `bp-gitlab-mention-breaking-mr` (unsupported spec-rot rule), `ev-google-2016-dismissed-as-flaky` (refuted, source unreachable), `ev-google-2017-one-sixth-production`, `ev-lam-build-rate` and `pg-pytest-flaky-definition`. None is needed to carry a rule.
- Replace: each of the seven contradicted rules (`every-failure-gets-one-disposition`, `disposition-from-fixed-set`, `evidence-states-what-was-observed`, `bug-names-observed-misbehavior`, `environment-cites-cross-test-signal` → `environment-verdict-checks-outside-causes`, `uncertain-names-missing-evidence` → `verdict-states-confidence-and-its-basis`, `triage-changes-nothing` → `disposition-decides-the-action`) is rewritten from its routed claims at SHOULD. None keeps the prior wording; for example, the cross-site/cross-test environment signal and "the disposition is the whole output" are both gone.
- Leave out: `spec-rot-names-new-assertion` is absent, as routed. The rationale says that no source requires the new assertion.
- Slot: `confidence-scale` is declared in `slots.md` and named by `confidence-on-team-scale`. The rule requires the team's setting and fixes no value. The old 1-10 / 9-or-10 value appears only as an example setting in the slot.
- Owner list: there are no real splits or open questions, and the text settles none.
- Merges: no two remaining rules require the same practice. `rerun-on-same-revision-before-calling-flake` (do the rerun), `flake-cites-same-code-history` (cite the history) and `distinguish-broken-from-flaky-by-failure-pattern` (all-fail is not a flake) are distinct obligations. `never-force-a-verdict` (give the uncertain disposition) and `verdict-states-confidence-and-its-basis` (name the gaps) are distinct as well.
- renames.json has six entries, each mapping to an existing rule. They match `rule_aliases` in artifact.json.
- disputes.md: dropping "a race visible in the error" as a flake basis is correct. No cited claim makes a visible race a flake basis, and `bp-gitlab-e2e-sporadic-ambiguous` cuts against it. The how-to and review-focus parts say the same.
- `revert-the-culprit-first` still stands at SHOULD on `bp-chromiumos-revert-first` and `bp-chromium-sheriff-revert` without the refuted Mozilla claim.
- Frontmatter: the summary is 155 characters and describes the new text. Tags fit. `platforms: []` suits a platform-neutral practice. All four `related` UUIDs resolve to flaky-test-quarantine, flaky-test-prevention, incident-response and issue-tracking, and the intro links each with the `[rdid](cookbook:uuid)` format.
- Cross-recipe consistency: the flaky definition (a pass on retry or differing outcomes on unchanged code) agrees with sibling `flaky-test-quarantine` (`should-detect-from-objective-signal`, `must-treat-retry-pass-as-flaky`). The quarantine lifecycle is left to that sibling.
- Roled parts are all present and in order: intro, Rules, Slots, how-to, Examples, review-focus, review-bar, build-bar, Rationale, References, Change History. Each informative part says so. `a-complete-review-must-establish.md` lists the one MUST, 21 SHOULDs and 3 MAYs, matching the rules.
- `cookr roles check`: ok, 25 rules, no findings, and all four skills compile.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/test-failure-triage` (guideline, compliance `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`): Pass 18+ | Warn 4 | Fail 0, RESULT: CLEAN.
- [WARN] keep-rule-lists-short: the Rules list is long, against a recommended maximum of 7. The lint counted 28 rules; `cookr roles check` counts 25.
- [WARN] Slot text: "(the team's earlier setting)" in `confidence-scale` is an unexplained aside.
- [WARN] Change History: the 1.0.2 entry says the intro defines finding, spec-rot, spec, suggested_fix, confidence and site, but the intro defines only "site". History is left to stage 5's `cookr bump`.
- [WARN] one-requirement-per-rule: `evidence-states-what-was-observed` and `verdict-states-confidence-and-its-basis` each carry several requirements.
- All FM-01 to FM-13 and the guideline checks pass, and `cookr validate` passes.

lint: clean

verdict: fail
