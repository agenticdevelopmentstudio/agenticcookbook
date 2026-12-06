# Research agent run: exploratory-testing-charters

The research team could not run (team_probe: missing distributions: PyYAML, aiohttp, mcp, websockets); one fresh Opus Agent ran the `research` prompt. Its reply, verbatim:

I researched `exploratory-testing-charters` and wrote the two files. The validate command prints `✓ Research passed.`

Files:
- `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/research/research.json`
- `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/research/research.md`

**Validator warnings.** Alongside the pass, the validator warns `prior-rule-kept` for five rules: session-has-hard-step-cap, stay-on-charter-origin, findings-stay-inside-charter, anomaly-carries-all-four-parts and clean-pass-reports-coverage. Each one is still cited in the existing `rules.md` by its old text, which the validator says has to be replaced or returned under `/grow-cookbook` 1.5.0. The research files do not cause these warnings, and I edited nothing else.

**Quotes.** I checked every quote against the downloaded source text. The one that did not match on the first check is ks-sbtm-session-length, because the PDF text has chart axis numbers mixed into the sentence. I read the passage by hand and the words match the source exactly.

**Claims per question:** 141 in total, including the 8 `-prior` claims.

| Question | Claims |
|---|---|
| best-practices | 34 |
| known-solutions | 44 |
| platform-guidelines | 43 |
| experts-view | 20 |

`open_questions` is []. No rule met all three conditions for a split.

**Verdicts** (rule, verdict, claim ids):
- look-for-what-specs-cannot-anticipate: supported. pg-iso-hidden-properties, pg-ctfl-create-tests-untested-areas, pg-ta-typical-defects, bp-gov-subtle-bugs, ev-kaner-script-misses, ev-ast-issues-not-from-rerun, ev-htsm-cover-what-matters, pg-ctfl-complements
- treat-documentation-as-unconfirmed: supported. ev-bolton-docs-rumour, ks-htsm-challenge-claims
- exploration-designs-runs-and-learns-together: supported. pg-ctfl-simultaneous, pg-at-results-guide-next-test, pg-iso-et-definition, pg-ta-adjust-goals, ev-et3-definition, ev-kaner-early-design
- use-product-element-heuristics-and-tours: supported. ks-htsm-patterns, ks-htsm-product-elements, ks-htsm-time, ks-bolton-sfdipot, ks-bolton-model-not-template, ks-whittaker-landmark-concentrate, ks-whittaker-scramble, pg-iso-tours
- charter-states-target-resources-and-information-sought: supported. ks-lyndsay-target, ks-lyndsay-resources, ks-lyndsay-information, bp-ast-charter-definition, ks-sbtm-chartered-mission
- charter-names-scope-cap-focus-and-exclusions: contradicted; the sources support MAY. charter-names-scope-cap-focus-and-exclusions-prior, pg-ta-charter-focus-scope, ks-lyndsay-duration-time-prepared, pg-at-charter-priority, ks-whittaker-landmark-concentrate, bp-gov-charter-mission-scope
- charter-may-carry-optional-contents: slot `charter-optional-fields`. charter-may-carry-optional-contents-prior, pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities, bp-gov-charter-environment, pg-ta-charter-focus-scope
- charter-gives-direction-not-tests: supported. ks-hend-direction-not-tests, ks-hend-too-specific, ks-hend-prompt, bp-gov-charter-mission-not-prescriptive
- charter-target-is-finishable: supported. ks-hend-target-too-big
- split-large-areas-into-focused-charters: supported. ks-hend-multiple-charters
- charters-framed-with-stakeholders: supported. ks-hend-stakeholders, ks-hend-actionable-information
- charter-set-kept-open: supported. ks-lyndsay-charters-incomplete, ks-lyndsay-anyone-adds, ks-hend-ongoing
- session-is-time-boxed: supported. ks-sbtm-session-defined, ks-sbtm-uninterrupted, pg-ctfl-session-time-box, pg-ta-charters-and-timeboxing, bp-gov-timebox-focus, bp-gov-goal-each-session
- session-length-within-reported-range: slot `session-time-box-length`. session-length-within-reported-range-prior, ks-lyndsay-session-10-120, pg-at-session-60-120, ks-sbtm-session-length
- session-has-hard-step-cap: unsupported. session-has-hard-step-cap-prior, pg-ta-charters-and-timeboxing, ks-lyndsay-duration-time-prepared
- stay-on-charter-origin: unsupported. stay-on-charter-origin-prior, pg-ta-charter-focus-scope
- abort-a-session-that-gets-nowhere: supported. ks-sbtm-abort
- session-is-debriefed: supported. ks-sbtm-debrief, ks-sbtm-proof, pg-ctfl-session-time-box, ev-sbtm-debrief-dropped
- dispatch-sessions-as-todo-charters: supported. ks-sbtm-todo-sheets
- session-sheet-keeps-bugs-issues-and-notes: supported. ks-sbtm-bugs-issues-notes, bp-gov-issues-list
- session-sheet-records-steps-and-discoveries: supported. pg-ctfl-session-sheets
- record-sessions-with-a-session-tool: supported. ks-azure-action-log, ks-azure-export-session-report, ks-session-note-tools, pg-ta-capture-playback
- off-charter-work-logged-as-opportunity: supported. ks-sbtm-on-charter-opportunity
- off-charter-ideas-become-new-charters: supported. ks-hend-temptations-new-charters, bp-gov-ideas-further-testing
- findings-stay-inside-charter: contradicted. The sources support logging off-charter work as opportunity at SHOULD and find against suppressing a finding. findings-stay-inside-charter-prior, ks-sbtm-divert-off-charter, ks-sbtm-on-charter-opportunity
- report-anomaly-where-what-expected-repeatable: supported. pg-ctfl-defect-report-expected-actual, pg-ctfl-defect-report-environment, pg-mozilla-facts-vs-speculation, pg-mozilla-at-will, pg-apple-expected, pg-iso-incident-report
- anomaly-carries-all-four-parts: contradicted; the sources support SHOULD. anomaly-carries-all-four-parts-prior, pg-ctfl-defect-report-expected-actual, bp-rst-indicate-oracles, bp-rst-pedantic, bp-rst-steps-if-not-obvious, pg-ta-expected-results-noted
- finding-gives-steps-to-reproduce: supported. pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence
- finding-records-environment: supported. pg-ctfl-defect-report-environment, bp-rst-environment, pg-apple-version
- repeatability-states-retry: supported. pg-mozilla-at-will, bp-rst-already-reported
- occasional-finding-carries-more-information: supported. pg-mozilla-occasional-more-info, bp-rst-seen-more-than-once
- one-problem-per-finding: supported. bp-rst-one-problem, bp-rst-break-it-out, pg-apple-one-issue, pg-mozilla-separate-bugs
- finding-is-observed-not-inferred: supported. bp-rst-direct-observation, bp-rst-unsupported-opinion, pg-mozilla-facts-vs-speculation, bp-pea-example, ev-bolton-docs-rumour
- finding-states-its-oracle: supported. bp-rst-indicate-oracles, bp-rst-oracle-defined, bp-pea-oracle, pg-iso-expected-result
- no-vacuous-expected-result: supported. bp-rst-no-vacuous-expected, bp-rst-pedantic
- oracle-strength-may-be-stated: supported. bp-rst-oracle-strength, bp-pea-oracle-strength
- check-for-duplicate-before-filing: supported. ks-azure-duplicate-search, bp-rst-already-reported
- time-box-puzzling-bug-investigation: supported. bp-rst-ten-minute
- clean-session-reports-coverage-and-gaps: supported. ev-framing-tell-story, ev-going-configured-operated, ev-going-coverage, ev-going-how-good, pg-at-test-coverage-record
- no-anomalies-said-plainly: supported. ev-going-product-story, ev-going-good-news, ks-sbtm-proof
- clean-pass-reports-coverage: contradicted. The sources support reporting status and coverage at SHOULD, or as Bolton's own "must", and no source makes extra notes a fail. clean-pass-reports-coverage-prior, ks-sbtm-bugs-issues-notes, ev-going-good-news, ev-going-coverage
- charter-may-name-actor-purpose-setup-priority-and-references: new (MAY). pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities, ks-sbtm-charter-mission-areas
- debrief-sets-next-charters: new (SHOULD). pg-ta-debrief-next-charters, ks-sbtm-reduce-scope-or-more-sessions
- session-notes-support-reproduction: new (SHOULD). pg-ta-notes-reproducibility, pg-at-document-process, bp-gov-document-evidence, ev-bolton-not-undocumented, ev-bolton-least-expensive-docs
- finding-has-summary-title: new (SHOULD). pg-ctfl-defect-report-title, pg-apple-version
- finding-can-become-automated-test: new (MAY). bp-gov-automated-tests

**Limitations** (recorded in research.json):
- ISO 29119 is paywalled, so only the public preview of Part 1 was read.
- The ISTQB Advanced Test Analyst v4.0 syllabus could not be downloaded (HTTP 403), so v3.1.2 was used instead.
- The Hendrickson charter template appears only as an image in the book extract, so it is quoted through Lyndsay.
- No source covers a step cap, a same-origin limit, exit criteria, or "must never do" limitations as charter contents.
- No study backs any session length.
- Platform owners publish only bug-reporting guidance. The one exception is Microsoft's Test & Feedback tool.
