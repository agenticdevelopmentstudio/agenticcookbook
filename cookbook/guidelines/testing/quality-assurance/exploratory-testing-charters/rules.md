
### What exploration looks for

- **look-for-what-specs-cannot-anticipate**: An exploratory session SHOULD aim at what the specification and the scripted tests do not cover, such as hidden behaviours, interactions between features and untested areas (claims: pg-iso-hidden-properties, pg-ctfl-create-tests-untested-areas, pg-ta-typical-defects, bp-gov-subtle-bugs, ev-kaner-script-misses, ev-ast-issues-not-from-rerun, ev-htsm-cover-what-matters, pg-ctfl-complements)
- **treat-documentation-as-unconfirmed**: A tester SHOULD treat what documentation says about the product as unconfirmed until the product itself has been tried (claims: ev-bolton-docs-rumour, ks-htsm-challenge-claims)
- **exploration-designs-runs-and-learns-together**: Within a session the tester SHOULD design each next test from what the tests already run have shown about the product, rather than run a list of tests fixed before the session (claims: pg-ctfl-simultaneous, pg-at-results-guide-next-test, pg-iso-et-definition, pg-ta-adjust-goals, ev-et3-definition, ev-kaner-early-design)
- **use-product-element-heuristics-and-tours**: A tester MAY choose what a session covers with a coverage heuristic, such as the product elements structure, function, data, interfaces, platform, operations and time, or with a tour, such as the landmark tour that visits the features drawing users in a shuffled order (claims: ks-htsm-patterns, ks-htsm-product-elements, ks-htsm-time, ks-bolton-sfdipot, ks-bolton-model-not-template, ks-whittaker-landmark-concentrate, ks-whittaker-scramble, pg-iso-tours)

### Charters

- **charter-states-target-resources-and-information-sought**: A charter SHOULD state the target the session explores, the resources it brings to the target, and the information it seeks (claims: ks-lyndsay-target, ks-lyndsay-resources, ks-lyndsay-information, bp-ast-charter-definition, ks-sbtm-chartered-mission)
- **charter-may-carry-optional-contents**: A charter MAY carry, beyond its target, resources and information sought, the further fields the team lists in `charter-optional-fields` (claims: pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities, ks-sbtm-charter-mission-areas, bp-gov-charter-environment, bp-gov-charter-mission-scope, pg-ta-charter-focus-scope, ks-lyndsay-duration-time-prepared, ks-whittaker-landmark-concentrate)
- **charter-gives-direction-not-tests**: A charter SHOULD give the session a direction without specifying the individual tests or test actions to run (claims: ks-hend-direction-not-tests, ks-hend-too-specific, ks-hend-prompt, bp-gov-charter-mission-not-prescriptive)
- **charter-target-is-finishable**: A charter SHOULD be focused enough that the tester can tell when its target has been explored (claim: ks-hend-target-too-big)
- **split-large-areas-into-focused-charters**: An area too large for one charter SHOULD be covered by several charters, each focused on one area or one kind of problem (claim: ks-hend-multiple-charters)
- **charters-framed-with-stakeholders**: Charters SHOULD be framed with the stakeholders who will act on what the sessions find, aimed at the questions those stakeholders find most valuable (claims: ks-hend-stakeholders, ks-hend-actionable-information)
- **charter-set-kept-open**: A team SHOULD treat its set of charters as incomplete and add to it as sessions raise new questions (claims: ks-lyndsay-charters-incomplete, ks-lyndsay-anyone-adds, ks-hend-ongoing)

### Sessions

- **session-is-time-boxed**: A session SHOULD run as one uninterrupted block of chartered testing within a time box set before it starts, toward a goal stated for it (claims: ks-sbtm-session-defined, ks-sbtm-uninterrupted, pg-ctfl-session-time-box, pg-ta-charters-and-timeboxing, bp-gov-timebox-focus, bp-gov-goal-each-session)
- **session-length-within-team-range**: A team MAY set a session's time box to any length its `session-time-box-length` allows (claims: ks-lyndsay-session-10-120, pg-at-session-60-120, ks-sbtm-session-length)
- **abort-a-session-that-gets-nowhere**: A tester who cannot make progress on a session's charter MAY abort the session and run a different one (claim: ks-sbtm-abort)
- **session-is-debriefed**: Each session SHOULD be followed by a short debrief between the tester and those who will use its results, covering what happened, what was achieved, what got in the way, what still needs doing, and how the tester feels about the work (claims: ks-sbtm-debrief, ks-sbtm-proof, pg-ctfl-session-time-box, ev-sbtm-debrief-dropped)
- **debrief-sets-next-charters**: A debrief SHOULD set the charters for the next sessions, reducing the scope of a charter too large to complete or giving it more sessions (claims: pg-ta-debrief-next-charters, ks-sbtm-reduce-scope-or-more-sessions)
- **dispatch-sessions-as-todo-charters**: A team MAY dispatch a session as a to-do session sheet that carries its charter and leaves every other section for the tester to fill (claim: ks-sbtm-todo-sheets)

### Session records and off-charter work

- **session-sheet-keeps-bugs-issues-and-notes**: A session sheet SHOULD keep bugs (concerns about the product's quality), issues (questions or problems about the testing or the project) and notes (test ideas, risks, observations and anything else) in separate sections (claims: ks-sbtm-bugs-issues-notes, bp-gov-issues-list)
- **session-sheet-records-steps-and-discoveries**: A session sheet MAY record the steps the tester followed and the discoveries made (claim: pg-ctfl-session-sheets)
- **session-notes-support-reproduction**: A tester SHOULD document the session's queries and observations while it runs, as notes, screenshots and log files, so that how each problem was found can be seen and the testing can be reproduced (claims: pg-ta-notes-reproducibility, pg-at-document-process, bp-gov-document-evidence, ev-bolton-not-undocumented, ev-bolton-least-expensive-docs)
- **record-sessions-with-a-session-tool**: A team MAY run sessions in a tool that records them, such as one that files bugs from the session, records the actions that led to each and exports a session report, a note-taking tool that captures notes and screen captures as the session runs, or a capture/playback tool that records the steps taken (claims: ks-azure-action-log, ks-azure-export-session-report, ks-session-note-tools, pg-ta-capture-playback)
- **off-charter-work-logged-as-opportunity**: A session's record SHOULD report the time spent testing outside the charter as opportunity time, apart from the time spent on charter (claim: ks-sbtm-on-charter-opportunity)
- **divert-to-important-off-charter-problem**: A tester who comes across a problem outside the charter that looks important MAY divert from the charter to pursue it, as opportunity testing (claims: ks-sbtm-divert-off-charter, ks-sbtm-on-charter-opportunity)
- **off-charter-ideas-become-new-charters**: An area that tempts the tester away from the charter SHOULD be noted down as a charter for a later session, as any other idea for further testing is (claims: ks-hend-temptations-new-charters, bp-gov-ideas-further-testing)

### What a finding records

- **finding-has-summary-title**: Each finding SHOULD carry a title that gives a short summary of the problem, with key details such as the technology, platform and version (claims: pg-ctfl-defect-report-title, pg-apple-version)
- **report-anomaly-where-what-expected-repeatable**: Each finding SHOULD record where in the product it was seen, what was observed, what was expected instead unless that expectation is obvious, and how repeatable it was (claims: pg-ctfl-defect-report-expected-actual, pg-ctfl-defect-report-environment, pg-mozilla-facts-vs-speculation, pg-mozilla-at-will, pg-apple-expected, pg-iso-incident-report, bp-rst-indicate-oracles, bp-rst-pedantic)
- **finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem where they are not obvious, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings captured (claims: pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence)
- **finding-records-environment**: A finding SHOULD identify the test object and the environment it was tested in, such as the hardware, operating system and browser (claims: pg-ctfl-defect-report-environment, bp-rst-environment, pg-apple-version)
- **repeatability-states-retry**: A finding SHOULD state whether reproduction was tried and with what steps, and whether the problem reproduced at will, occasionally or not at all (claims: pg-mozilla-at-will, bp-rst-already-reported)
- **occasional-finding-carries-more-information**: A finding that reproduces only occasionally SHOULD carry more information than its steps, such as the other times it was seen and how often it appeared (claims: pg-mozilla-occasional-more-info, bp-rst-seen-more-than-once)
- **one-problem-per-finding**: Each finding SHOULD report one problem, with problems seen together reported as separate findings (claims: bp-rst-one-problem, bp-rst-break-it-out, pg-apple-one-issue, pg-mozilla-separate-bugs)

### How a finding is grounded

- **finding-is-observed-not-inferred**: A finding SHOULD rest on behaviour observed in the product itself, with what was observed kept apart from any inference or speculation about it, and SHOULD NOT rest on an opinion or a document's statement alone (claims: bp-rst-direct-observation, bp-rst-unsupported-opinion, pg-mozilla-facts-vs-speculation, bp-pea-example, ev-bolton-docs-rumour)
- **finding-states-its-oracle**: A finding SHOULD say why the observed behaviour is a problem, naming its oracle, such as the specification, example, tool, preference or principle the product is inconsistent with, unless the problem is obvious (claims: bp-rst-indicate-oracles, bp-rst-oracle-defined, bp-pea-oracle, pg-iso-expected-result)
- **no-vacuous-expected-result**: A finding SHOULD NOT carry a vacuous or common-knowledge expected result, such as "the product should give the correct result" or "the product doesn't crash" (claims: bp-rst-no-vacuous-expected, bp-rst-pedantic)
- **oracle-strength-may-be-stated**: A finding MAY say how strong its oracle is, from authoritative to merely suggestive of a problem (claims: bp-rst-oracle-strength, bp-pea-oracle-strength)
- **check-for-duplicate-before-filing**: Before filing a finding as a bug, the tester MAY search the existing bugs for one with a similar title (claims: ks-azure-duplicate-search, bp-rst-already-reported)
- **time-box-puzzling-bug-investigation**: A tester MAY investigate a puzzling bug for no more than about ten minutes before checking in with a developer about it (claim: bp-rst-ten-minute)

### Reporting a session

- **clean-session-reports-coverage-and-gaps**: A session's report SHOULD state, whether or not it found problems, what was covered and how the product was configured, operated and observed, what was not tested, how good the testing was and why it was good enough, giving the good news about the product and the session's notes as well as its bugs (claims: ev-framing-tell-story, ev-going-configured-operated, ev-going-coverage, ev-going-how-good, pg-at-test-coverage-record, ev-going-good-news, ks-sbtm-bugs-issues-notes)
- **no-anomalies-said-plainly**: A session that found no problem SHOULD say so explicitly in its report rather than return an empty result (claims: ev-going-product-story, ev-going-good-news, ks-sbtm-proof)
- **finding-can-become-automated-test**: A problem a session found MAY be turned into a new automated test, so that the problem is not repeated (claim: bp-gov-automated-tests)

