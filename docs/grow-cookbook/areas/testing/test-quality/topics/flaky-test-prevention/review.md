# Review: flaky-test-prevention

## Findings

- `rationale.md`, the **Causes** bullet, last sentence: "Luo et al.'s Table 2 did not survive text extraction, so the shares behind the top three are not quoted." The same bullet, `preventing-flaky-tests.md` step 1 and the claim `luo-top-three-causes` all quote the top three's shares (45%, 20%, 12%). The sentence reads as if those shares were unquoted, which contradicts the text around it (recipe-quality completeness/clarity; source-fidelity). research.json's limitation means something else: the shares of the causes *ranked after* the top three (resource leak, network, time, I/O, randomness, floating point, unordered collections) are not quoted. Fix: "…so the shares of the causes after the top three (resource leaks, network, time, I/O, randomness) are not quoted."
- `look-for.md`, the `no-real-network-in-unit-tests` line, says the same thing twice: "unit tests that open real sockets or call real hosts instead of fakes or stubs, and unit tests making real network calls where fakes, stubs or mocks belong at the boundary". This is the one look-for line that does this. Fix: reduce it to one clause, e.g. "unit tests that open real sockets or call real hosts instead of a test double at the boundary".
- Sibling `adc.guideline.testing.flaky-test-quarantine` (4f5fe9ef-1bf8-4354-92c7-92d9e28673b8). This finding is criterion 7: the orchestrator routes it, and this topic does not fix it. This guideline names the sibling as the home of the handling lifecycle. The sibling states, at MUST or MUST NOT and with no research citation, practices that this topic's research supports only at SHOULD or SHOULD NOT:
  - `may-use-retries-only-as-detection-signal` ("MUST NOT be used as a silent cure") and `must-not-restore-on-masked-failure`, against `retries-do-not-fix-flakiness` (SHOULD NOT; `retries-are-not-a-fix` is "worded as discouragement and caution, not prohibition"; `flaky-marking-encourages-ignoring` was refuted).
  - `must-not-stall-in-quarantine`, `must-not-roll-over-silently` and `must-not-become-permanent-parking-lot`, against `should-quarantine-flaky-tests-immediately`, `fix-flaky-tests-at-team-priority` and `quarantine-can-mask-bugs` (advice-level; the time limit is Fowler's example).
  - `must-mark-quarantined-tests-explicitly` ("never commented out or deleted"), which conflicts with `delete-or-rewrite-flaky-test` and with this guideline's "then fixed or deleted".

  Fix, in the sibling: re-check these rules' strength against research, and drop "or deleted" from the conflict above, when the sibling is grown under `/grow-cookbook`.

## Checked

- All 17 verdicts have a rule. The 2 supported rules (`should-quarantine-flaky-tests-immediately`, `should-not-rely-on-system-clock`) keep their names. The 8 new verdicts each have a named rule, and both slot rules are present.
- The 7 contradicted or slot rules that were renamed are listed in `renames.json` and in `artifact.json` `rule_aliases`, with the same mapping.
- Every rule ends with exactly one `(claim:`/`(claims:` citation and nothing after it. Every cited id exists in research.json and is named by some verdict. No rule cites a `-prior` claim (checked by script).
- Strength: all 17 rules are SHOULD or SHOULD NOT, so no rule outruns its weakest claim. The two refuted claims (`espresso-idling-resources-not-sleep` in `no-sleep-or-timing-assertions`, and `flaky-marking-encourages-ignoring` in `retries-do-not-fix-flakiness`) carry no MUST.
- The six contradicted rules are rewritten from their routed claims, not in their prior words:
  - isolation and order rules at SHOULD NOT;
  - network and filesystem rules scoped to unit tests at SHOULD NOT, using the size/scope distinction (`unit-scope-differs-from-test-size`);
  - sleep rule at SHOULD NOT, with condition waits and fake timers as the alternative;
  - ignore rule at SHOULD NOT, with track-and-fix in place of disabling.
- Slots: `flaky-test-priority` and `pre-merge-repeat-runs` are declared in `## Slots` and named by `fix-flaky-tests-at-team-priority` and `repeat-new-tests-before-merge`. Neither rule fixes a value. P1 and 170 reruns appear only as scale or examples in the slot text.
- Leave out and real splits: routing.md lists none to leave out, and owner-list.md lists no real split or open question. The text settles no split.
- Merge: no two rules require the same practice.
  - `guard-against-reported-flakiness-causes` is the umbrella for the cause list; the specific rules are narrower carve-outs at the same SHOULD.
  - `order-independent-tests` (author) and `run-tests-in-random-order` (suite runner) are distinct practices.
  - `do-not-ignore-flaky-tests` (do not disable) and `fix-flaky-tests-at-team-priority` (track at a priority) are distinct practices.
- `cookr roles check`: ok, 17 rules, no findings. Builder, build-verifier, reviewer and review-verifier skills compile.
- Review-focus, review-bar and build-bar parts: each has exactly one line per named rule, and no line names a non-rule.
- Rule claims match the claim texts. Spot-checked:
  - `google-flaky-rate-and-causes` (undefined behaviour, third-party code, infrastructure);
  - `flakiness-erodes-trust` (near 1%);
  - `larger-tests-flakier`;
  - `run-tests-under-race-detector`;
  - `random-order-with-reported-seed`;
  - `framework-temp-directories` (JUnit cleans up; pytest keeps 3 runs);
  - `strict-timing-assertions-flaky` (`pytest.approx()`).
- The how-to and examples are marked informative. The examples match the rules: condition wait, `Clock.fixed`, `tmp_path` plus a seeded `random.Random`.
- Rationale states the evidence and gaps per rule group: Table 2 extraction (apart from the finding above), Apple XCTest, Go-only race tooling, and no source fixing a priority or a run count.
- Frontmatter:
  - `summary` is 143 characters and describes the new text;
  - `tags` fit;
  - `platforms` is `[]`, which fits a cross-platform topic;
  - `related` lists properties-of-good-tests, flaky-test-quarantine and test-failure-triage, which matches the intro's links;
  - `references` covers every research source URL.
- Cross-recipe consistency with `adc.guideline.testing.properties-of-good-tests`: its isolation and determinism rules are now SHOULD (`should-be-isolated`, `should-be-deterministic`, `pass-clock-and-random-values-in`), consistent with this guideline. The e2e-test-authoring R1.3 concern about this topic's MUSTs is resolved here: every one of them is now SHOULD.
- `cookr validate`: passed.

## Lint

/lint-artifact on `cookbook/guidelines/testing/flaky-test-prevention` (guideline, compliance file `guideline-formatting/rules.md`):

- Shared checks FM-01 to FM-13: all PASS. FM-11a: `cookr validate` passed.
- Guideline checks: all PASS for the following.
  - GF-01, GF-02, GF-03;
  - gf-summary-statement, conformance-statement, guideline-defines-scope;
  - gf-structured-guidance, gf-rfc-keywords, gf-named-rules (with rule_aliases), gf-roled-parts;
  - declare-values-left-to-implementer, gf-rule-cites-research, gf-research-folder;
  - informative-part-says-so, references-marked-normative-or-informative;
  - gf-change-history, change-history-newest-first, change-history-dates-each-version.
- WARN GF-04: no `## Compliance` section. The review-bar and build-bar parts replace it, as `artifact.json` lays out, so this is informational.
- WARN single-h1 / no-skipped-heading-levels: the headings go H1, H2, H3 with no skips. The `#` lines are code comments inside fenced blocks.
- Summary: Pass 29 | Warn 2 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: fail
