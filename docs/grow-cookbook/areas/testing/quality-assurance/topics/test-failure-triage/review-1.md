# Review: test-failure-triage

## Findings

- `rules.md`, `flake-cites-history-or-race` (and its lines in `a-build-must-establish.md` and `a-complete-review-must-establish.md`): the MUST rule accepts "a race visible in the error" as enough for a flake verdict, without same-code history. Its claims do not support that branch. Every definition it cites (pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky) defines a flake as a pass and a fail on the same code. research.md holds the rule at MUST only "on definitional grounds: without that same-code evidence, a failure is not a flake by any of these definitions". The guideline's own Rationale says the same. One cited claim argues against the race branch: bp-gitlab-e2e-sporadic-ambiguous says race conditions may be application instability rather than test flakiness. ks-gitlab-unhealthy-categories and ev-luo-root-causes name race and concurrency as flake *causes*, which is what `record-flake-cause-category` records, not evidence that a failure is a flake. No other rule has this problem: it is the only MUST. Fix: drop the race alternative so the MUST requires the test's outcome history on unchanged code (a pass on retry, or a failure and a pass on the same revision). A race seen in the error can then feed the cause category. Update the build-bar and review-bar lines to match. If you rename the rule (for example to `flake-cites-same-code-history`), add the old name to renames.json.
- `rules.md`, `uncertain-names-missing-evidence` and `verdict-states-confidence-and-its-basis`: two separate rules require the same practice. Every verdict, uncertain ones included, SHOULD state "the gaps that limit" its confidence. Every uncertain verdict SHOULD also name "the knowledge gaps that keep it open". For an uncertain verdict these are the same gaps, and both rules rest on the same claim, bp-icd203-explain-uncertainty ("note the causes of uncertainty such as knowledge gaps"). No other pair of rules overlaps this way: `verdict-names-what-would-change-it` asks for indicators rather than gaps, and `gather-failure-artifacts-before-classifying` and `verdict-states-how-reproducible` ask for different acts. Fix: merge them into one SHOULD rule. The narrower uncertain case binds as a carve-out: an uncertain verdict names the gaps that keep it open, such as the further information an occasional failure needs (bp-mozilla-occasional-needs-more). Then update both bars and record the merged-away name in renames.json.
- Informative parts state claims the second check refuted with `supports-claim: no`, or that are not in the research, as fact. Every instance:
  - `triaging-a-failed-test.md` step 8: "Chromium and Mozilla sheriffs revert or back out the culprit". bp-mozilla-retrigger-backout was refuted: its quote sits under filing a security bug and covers only intermittent security failures, not new failures in general.
  - `what-a-reviewer-looks-for.md`, "Forced verdicts": "the error Mozilla and Google both record". ev-google-2016-dismissed-as-flaky was refuted (source unreachable, supports-claim no), and the guideline's own Rationale says that claim was not supported.
  - `rationale.md`, "Why classify first": "GitLab's, Mozilla's and Chromium's, all begin by sorting a failure into one of a few named classes". No research claim shows Chromium classifying failures into named classes. Chromium's claims cover the sheriff role, reverting, replicating the bot, and LUCI clustering.

  Fix: credit the revert to Chromium alone (keep ChromiumOS's revert-first), credit the assumed-intermittent error to Mozilla alone (bp-firefox-assumed-intermittent), and drop Chromium from the classify-first sentence or name ISTQB, which the research does have.

## Checked

- Every named rule (27) ends with exactly one `(claim: …)` or `(claims: …)` citation, and every cited id exists in research.json and is named by some verdict. A scripted check found no missing or unnamed id.
- No rule cites a `<rule>-prior` claim. The contradicted rules (every-failure-gets-one-disposition, disposition-from-fixed-set, evidence-states-what-was-observed, bug-names-observed-misbehavior, environment-cites-cross-test-signal → environment-verdict-checks-outside-causes, uncertain-names-missing-evidence, triage-changes-nothing → disposition-decides-the-action) are rewritten from their routed claims at SHOULD, not in their prior MUST wording.
- Every claim with a `supported` or `new` verdict is cited by some rule. The only verdict-named claim left uncited, bp-gitlab-mention-breaking-mr, belongs only to the unsupported spec-rot-names-new-assertion.
- Every `new` verdict has a rule at the strength research.md gives: broken-test-kept-apart-from-product-bug, verdict-states-how-reproducible, verdict-names-what-would-change-it and revert-the-culprit-first are SHOULD; time-box-solo-investigation is MAY.
- Strength rule: the only MUST rule (flake-cites-history-or-race) cites none of the 13 claims the second check refuted. Every rule citing a refuted claim is SHOULD, SHOULD NOT or MAY. The MAY rules (record-flake-cause-category, time-box-solo-investigation, known-failure-marked-expected-with-reason) match research.md's MAY.
- The unsupported spec-rot-names-new-assertion is left out (returned to its team), and the Rationale's Gaps paragraph says why.
- Slot: `confidence-scale` is declared in `## Slots`. `confidence-on-team-scale` names it and fixes no value: the old 1–10 / 9-or-10 threshold appears only as an illustrative team setting in Examples.
- renames.json maps environment-cites-cross-test-signal, high-confidence-needs-reproduction-and-mechanism and triage-changes-nothing to their new names, and matches artifact.json's `rule_aliases`.
- The owner list has no real splits or open questions, and the text settles none.
- Frontmatter: `summary` is 157 characters and describes the new text. `tags` fit the topic. `platforms` is `[]` for a platform-neutral process. `related` holds the four UUIDs the intro links (flaky-test-quarantine, flaky-test-prevention, incident-response, issue-tracking).
- Structure: intro, Rules, Slots, how-to, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References, Change History, each with its role. `cookr roles check` is ok with 27 rules and no findings, and builds the builder, build-verifier, reviewer and review-verifier skills. `## A build must establish` has exactly one line per named rule.
- Examples keep the rules: the flake verdict cites a same-revision pass and history on unchanged code, keeps the observed apart from the inferred, records a cause category, states its reproducibility, confidence and gaps, and does not clear the product. The uncertain verdict names what is missing and what would change it.
- `cookr validate`: all 401 artifacts passed deterministic checks.
- RFC 2119 keywords are in capitals and used with their defined meanings, and SHOULD departures are explained in the Rationale's Strength paragraph.

## Lint

lint-artifact v2.0.2 on cookbook/guidelines/testing/quality-assurance/test-failure-triage (guideline, against guideline-formatting/rules.md): Pass 20, Warn 1, Fail 0. RESULT: CLEAN.

- PASS: FM-01 to FM-13 (with FM-11a: links resolve), GF-01 to GF-04, gf-roled-parts, and gf-summary-statement / guideline-defines-scope / conformance-statement.
- WARN: change-history-explains-changes. The 1.0.2 history row ("The intro defines the terms … finding, spec-rot, spec, suggested_fix, confidence and site") does not describe this artifact. Change History is left to stage 5's `cookr bump` (criterion 6), so this is not a finding.

lint: clean

verdict: fail
