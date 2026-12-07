# Review: test-failure-triage

## Findings

- Signal across unrelated tests brought back with no claim behind it (source fidelity; criteria 2 and 5). To close the lossless items, this round restored the prior environment-cites-cross-test-signal wording and the old research's "many tests failing at once". Nothing in this research supports either. research.md says, under "Environment and infrastructure failures are kept apart": "No source requires that an environment verdict cite a signal across unrelated tests". What it supports at SHOULD is Firebase's status dashboard (pg-firebase-retry-reproducible) and GitLab's subsequent runs (bp-gitlab-e2e-subsequent-runs). The only claim with this wording is `environment-cites-cross-test-signal-prior`, and old text is never evidence. Every instance in the changed text:
  - `rules.md`, `separate-infrastructure-outcomes-from-test-failures`: "many unrelated tests failing at once". None of its seven claims says this. bp-gitlab-infra-not-test-specific says infrastructure failures are "not related to any specific test" and can fail a job before tests run. pg-bazel-infra-failure-file says infrastructure is not test-specific. pg-firebase-inconclusive-infra names canceled runs and infrastructure errors. bp-firefox-new-failures-all says classification covers infrastructure failures. ev-google-2017-size-rates and ev-lam-build-rate give flake rates.
  - `rules.md`, `environment-verdict-checks-outside-causes`: "failures of unrelated tests in the same window". None of its four claims (bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition) names such a check.
  - `a-build-must-establish.md`: the lines for both rules ("many unrelated tests failing at once"; "a signal across unrelated tests").
  - `triaging-a-failed-test.md` step 7, **Environment fault**: "many unrelated tests failing at once, a canceled run or an infrastructure error point here". The canceled run and the infrastructure error are supported (pg-firebase-inconclusive-infra). The unrelated tests are not.
  - `what-a-reviewer-looks-for.md`, "What each verdict cites": "that an environment verdict cites a signal across unrelated tests or an infrastructure observation". This is the prior rule's check.
  - `rationale.md`, "Prior rules": "The research supports a SHOULD for an environment verdict citing a signal across tests". This contradicts research.md, quoted above.
  - `rationale.md`, "Gaps": the sentence was changed from "no source requires an environment verdict to cite a signal across unrelated tests" to "no source makes a signal across unrelated tests the only ground for an environment verdict". The new wording implies a source accepts the signal as one ground, and none does.

  Fix:
  - Drop "many unrelated tests failing at once" from the rule, its build line and step 7.
  - Drop "failures of unrelated tests in the same window" from `environment-verdict-checks-outside-causes` and its build line.
  - Make the reviewer check "an environment verdict cites a check outside the test, such as a status page, a retry in that environment or subsequent runs".
  - Make "Prior rules" say the research supports a SHOULD for an environment verdict citing a check outside the test, such as a status dashboard or subsequent runs, and that no source asks for a signal across unrelated tests.
  - Restore the Gaps sentence to "no source requires …".
  - Account for the lost text in disputes.md as in no claim (L2.29, L2.48, L2.60, L2.71, L2.88).
  - The uncertain example in Examples, which names other tests on the runner as what would change it, is an illustration of one verdict's own indicators and can stay.
- Informative text changed this round states more than, or the reverse of, the research. Every instance:
  - `rationale.md`, "Why flaky is not harmless": "once failures are ignored developers trust test output less" reverses ev-eck-trust-erodes. The claim says flaky tests make developers trust test output less and *therefore* start disregarding it, potentially ignoring an actual failure. Fix: "flaky failures make developers trust test output less and start disregarding it, so a real failure can be ignored (Eck et al.)".
  - `triaging-a-failed-test.md` step 5: "a few reruns can miss a flake whose chance of changing outcome is low". ev-parry-rerun-may-not-expose says only that a rerun may fail for the same reason each time and never expose the flaky outcome. No claim ties the miss to a low probability or to the number of reruns. Fix: "a rerun can fail for the same reason each time and never expose the flaky outcome". Keep the first half ("Continued failure leaves it either a deterministic failure or a flake that did not show"), which the claim supports.
  - `rationale.md`, "Gaps": "Whether a flake disposition also opens an investigation of the product code, or leaves that to the flaky-test lifecycle, is open". The research records no such question (research.json `open_questions` is empty), and owner-list.md has no open questions, so the text declares an open question nobody routed.
  - `rationale.md`, "Gaps": "No source found treats an agent as the triager; every procedure read assigns triage to people or to tools that label flakiness". research.json's limitations record each absence they report ("the absence is recorded, not inferred"), and this one is not among them. Neither is research.md.

  Fix: reword the first two instances to their claims as above. Drop the two Gaps sentences and account for them (L2.33, L2.34, L2.58) in disputes.md as not in the research.

## Checked

- Each of the 26 named rules ends with one `(claim: …)`/`(claims: …)` citation. Every cited id exists in research.json and is named by some verdict, and no rule cites a `-prior` claim (scripted check).
- Every `supported` or `new` verdict has at least one of its claims cited. The only uncited verdict-named claim is bp-gitlab-mention-breaking-mr, which belongs only to the returned spec-rot-names-new-assertion.
- Strength: the single MUST (`flake-cites-same-code-history`) is unchanged this round and cites no refuted claim. Every other rule is SHOULD, SHOULD NOT or MAY, as research.md gives.
- `evidence-states-what-was-observed` now requires "what was observed … and where, such as the run and environment … and the relevant log lines", citing bp-istqb-defect-report-contents. That claim is verdict-named, and it lists the test environment and the relevant logs (the second check notes the syllabus lists both). The rule stays SHOULD, which suits a partly-supported claim.
- The how-to's restored details match their claims:
  - Playwright's trace on the first retry with log, source, network, errors and console (ks-playwright-trace-first-retry).
  - Orchestrator's own Instrumentation instance (pg-android-orchestrator-isolates-crashes).
  - GitHub's same SHA and ref with debug logging (pg-github-rerun-same-sha).
  - Xcode's three repetition modes and retry-until-success up to a maximum (pg-apple-retry-on-failure).
  - Surefire's flaky count (ks-surefire-rerun-flaky).
  - Firebase's inconclusive outcome for canceled runs and infrastructure errors (pg-firebase-inconclusive-infra).
  - Trunk's broken-over-flaky (ks-trunk-broken-over-flaky).
  - Lam et al.'s 86% over 100 local reruns at Microsoft (ev-lam-ci-only-flaky).
  - Google's 0.5% / 1.6% / 14% size rates (ev-google-2017-size-rates).
- Rationale "Why classify first" now names GitLab's stale-test definition for telling a stale test apart, and it matches bp-gitlab-stale-test-definition.
- The intro's restored "(quarantine, the retry rule, the fix-or-delete lifecycle)" is right for the sibling: flaky-test-quarantine holds the retry rules (must-treat-retry-pass-as-flaky, may-use-retries-only-as-detection-signal, must-not-use-global-auto-retry).
- Examples: the restored lines (the stack frame, `Confidence: 6 (1-10)`, `Confidence: 3 (1-10)`, "Log lines copied from the failing run:", "Either would separate a flake from an environment fault.") illustrate the rules. The definition of `confidence` is tied to the example team's `confidence-scale` of 1 to 10, so the slot is still not fixed by any rule.
- `never-force-a-verdict` now has a full stop before its citation and still ends with its citation.
- Renames and aliases are unchanged and agree: renames.json matches artifact.json `rule_aliases` (five entries).
- `## A build must establish` has one line per named rule (26), and the review bar lists the MUST, all SHOULD/SHOULD NOT rules, the slot check and the three MAY rules.
- Frontmatter: `summary` is 157 characters and still describes the text. `tags`, `platforms` (`[]`) and `related` (the four UUIDs the intro links) fit.
- `cookr roles check` is ok, with 26 rules and no findings, and builds the builder, build-verifier, reviewer and review-verifier skills.
- Disputes checked against research.json: none of the rejected sources (pytest-rerunfailures, Gradle test-retry, Apple's interpreting-results page, Jest, the Treeherder fixture, Chromium's handling-a-failing-test/gardener pages, the mir.cs.illinois and eprints URLs, Labuschagne et al., Software Engineering at Google, Agans/Wheeler, Playwright annotations, Firebase OutcomeSummary/Analyzing results, GitLab unit test reports, Buildkite flaky-test-management, MozillaWiki How_To/Treeherder, `test.fail`, Gruber et al., Luo's 4.56%) appears in the research. The RootFinder paper is a source, but no claim covers its log diffing.

## Rulings

- L2.1: disputed-accepted — "no disposition names a failure outside it" is the prior rule's wording and no claim covers it; the first half is in every-failure-gets-one-disposition.
- L2.2: disputed-accepted — bar line of the returned, unsupported spec-rot-names-new-assertion.
- L2.3: disputed-accepted — the 1-10 scale and 9-or-10 threshold are the `confidence-scale` slot; no claim fixes them.
- L2.4: disputed-accepted — triage-changes-nothing was contradicted and replaced by disposition-decides-the-action.
- L2.5: disputed-accepted — the old MUST list named rules now replaced, renamed or returned; the review bar lists the one MUST.
- L2.6: fixed — the stack frame is restored in the flake example.
- L2.7: fixed — "Confidence: 6 (1-10)." is restored.
- L2.8: fixed — the sentence is restored in the flake example's confidence line.
- L2.9: fixed — restored in the uncertain example, as one verdict's own indicator.
- L2.10: fixed — "Confidence: 3 (1-10)." is restored.
- L2.11: fixed — restored in the uncertain example.
- L2.12: disputed-accepted — no rule is kept as the owner's text.
- L2.13: fixed — the definition is restored in Examples, tied to the example team's scale.
- L2.14: disputed-accepted — "site" was used only by the replaced rule, and no claim defines it.
- L2.15: fixed — restored as the opening line of Rationale.
- L2.16: disputed-accepted — Labuschagne et al. is not in the research.
- L2.17: disputed-accepted — carried in "Why classify first"; Treeherder's value list is in no claim.
- L2.18: disputed-accepted — the 4.56% TAP figure is not in the research.
- L2.19: disputed-accepted — carried for Mozilla, ISTQB and ICD 203; the rest is in no claim.
- L2.20: disputed-accepted — Agans and Wheeler are not in the research.
- L2.21: disputed-accepted — carried with Parry et al., GitLab, Datadog and Meta; Luo et al. and Treeherder's "not classified" are in no claim.
- L2.22: disputed-accepted — the fix figures and "delays the root cause" are in no claim (the reworded trust clause is a new finding).
- L2.23: fixed — restored in "Why flaky is not harmless" and matches ev-lam-ci-only-flaky.
- L2.24: fixed — restored in "Why infrastructure is its own class".
- L2.25: disputed-accepted — carried with Google's size rates; the infrastructure cause and Gruber et al. are in no claim.
- L2.26: disputed-accepted — carried with bp-gitlab-stale-test-definition; Jest is not in the research.
- L2.27: fixed — carried in the Strength paragraph, with the departure example.
- L2.28: disputed-accepted — no rule is kept as the owner's text and no question is left to the owner.
- L2.29: open — the dispute says the sentence is carried in "Prior rules", but the carrying sentence ("The research supports a SHOULD for an environment verdict citing a signal across tests") contradicts research.md (finding 1); the Gruber half is rightly disputed.
- L2.30: fixed — restored in "Prior rules".
- L2.31: fixed — restored in "Prior rules".
- L2.32: disputed-accepted — the research found against triage changing nothing; carried reworded.
- L2.33: open — restored in Gaps, but the research records no such open question and owner-list.md has none (finding 2); account for it in disputes.md instead.
- L2.34: open — restored in Gaps, but the research does not record this absence (finding 2); account for it in disputes.md instead.
- L2.35: disputed-accepted — pytest-rerunfailures is not in the research.
- L2.36: disputed-accepted — Gradle's test-retry plugin is not in the research.
- L2.37: disputed-accepted — that Apple page was not read; the Apple claims cite WWDC21.
- L2.38: disputed-accepted — Jest is not in the research.
- L2.39: disputed-accepted — the Treeherder fixture is not in the research.
- L2.40: disputed-accepted — those Chromium pages are not in the research.
- L2.41: disputed-accepted — the research read Luo et al. at the vanderbilt URL, which References keeps.
- L2.42: disputed-accepted — Labuschagne et al. is not in the research.
- L2.43: disputed-accepted — the research read Parry et al. at o-parry.github.io (TOSEM 2021).
- L2.44: disputed-accepted — Software Engineering at Google is not in the research.
- L2.45: disputed-accepted — Agans/Wheeler is not in the research.
- L2.46: disputed-accepted — same reference as L2.45.
- L2.47: disputed-accepted — the rule keeps the sentence; the old claim ids are not in this research.
- L2.48: open — dispute rejected in part: the rule now keeps "many unrelated tests failing at once", which no claim of this research supports (finding 1); drop it and account for it as in no claim.
- L2.49: disputed-accepted — carried for Mozilla and Chromium; the gardener and Buildkite notification are in no claim.
- L2.50: disputed-accepted — carried; "logs are eventually deleted" is in no claim.
- L2.51: fixed — "Collect what the runner keeps:" is restored in step 3.
- L2.52: disputed-accepted — carried per ks-playwright-trace-first-retry; the rest is in no claim.
- L2.53: disputed-accepted — Xcode's test report and Insights are in no claim.
- L2.54: disputed-accepted — carried for frequency and screenshot; the 14-day and target-branch views are in no claim.
- L2.55: fixed — restored in step 3, matching pg-android-orchestrator-isolates-crashes.
- L2.56: disputed-accepted — carried; "only the failed jobs" is in no claim.
- L2.57: disputed-accepted — carried for Xcode and Surefire; the other tools are in no claim.
- L2.58: open — restored in step 5, but its second clause ("a flake whose chance of changing outcome is low") goes beyond ev-parry-rerun-may-not-expose (finding 2).
- L2.59: fixed — restored in step 6.
- L2.60: open — restored in step 7 with "many unrelated tests failing at once", which no claim supports (finding 1); the rest is supported.
- L2.61: disputed-accepted — carried for Firebase; Gradle is in no claim.
- L2.62: disputed-accepted — snapshot regeneration is in no claim of this research.
- L2.63: disputed-accepted — carried in step 8 per ks-git-bisect.
- L2.64: disputed-accepted — carried; `raises` is in no claim.
- L2.65: disputed-accepted — carried per bp-firefox-new-failures-all; the value list and pinning are in no claim.
- L2.66: disputed-accepted — carried per ks-trunk-broken-over-flaky; "healthy" is in no claim.
- L2.67: disputed-accepted — carried per ev-meta-all-tests-flaky; the score's definition is in no claim.
- L2.68: disputed-accepted — RootFinder's log diffing is in no claim.
- L2.69: disputed-accepted — carried; the triage-changes-nothing check was replaced on the research's finding.
- L2.70: fixed — evidence-states-what-was-observed now requires "where", citing bp-istqb-defect-report-contents, and its build line matches.
- L2.71: open — carried only by "failures of unrelated tests in the same window" in environment-verdict-checks-outside-causes, which no cited claim supports and research.md says no source requires (finding 1); dispute it as in no claim instead.
- L2.72: fixed — "Log lines copied from the failing run:" is restored in the example, and step 3 says to copy the log lines.
- L2.73: fixed — restored in the uncertain example.
- L2.74: fixed — restored in the uncertain example.
- L2.75: fixed — restored in the intro.
- L2.76: fixed — the retry rule is named again, and flaky-test-quarantine holds it.
- L2.77: disputed-accepted — "finding" was used only by the replaced rules.
- L2.78: disputed-accepted — "spec-rot" belonged to the returned rule; the research names the stale test.
- L2.79: disputed-accepted — `suggested_fix` belonged to the returned rule, which no claim supports.
- L2.80: disputed-accepted — the first half is carried in Gaps; the research names the disposition.
- L2.81: disputed-accepted — Playwright's Annotations page is not in the research.
- L2.82: disputed-accepted — those Firebase pages are not in the research.
- L2.83: disputed-accepted — GitLab's unit test reports page is not in the research.
- L2.84: disputed-accepted — Buildkite's flaky-test-management page is not in the research.
- L2.85: disputed-accepted — MozillaWiki How_To/Treeherder is not in the research.
- L2.86: disputed-accepted — the Firebase report page is in no claim.
- L2.87: disputed-accepted — Playwright's `test.fail` is in no claim.
- L2.88: open — the dispute relies on the cross-test signal in environment-verdict-checks-outside-causes, and the reviewer check repeats it; no claim supports it (finding 1). "Where" and copied log lines are now carried.

## Lint

lint-artifact on cookbook/guidelines/testing/quality-assurance/test-failure-triage (guideline): Pass on all required checks, Warn 3, Fail 0. RESULT: CLEAN.

- PASS: FM-02 to FM-13, including FM-11a (the links resolve), and GF-01 to GF-04, gf-roled-parts, gf-named-rules, gf-rule-cites-research, gf-research-folder, informative markers, references marked informative, the slot and the scope and conformance statements.
- `cookr validate --research` passes for this artifact. The repo-wide `cookr validate` reports about 311 `unknown-claim` rows, all of them in another artifact's research. This artifact's frontmatter, link and index checks pass.
- WARN summary-complete-in-itself / rule-has-rationale: the intro's second and third sentences overlap. The third, restored this round for L2.75, repeats observed-and-where and confidence.
- WARN change-history-explains-changes: the 1.0.2 row describes terms the intro no longer defines. Change History is stage 5's (criterion 6), so this is not a finding.
- WARN rule-in-standardized-form: `never-force-a-verdict` alone puts a full stop before its citation.

lint: clean

verdict: fail
