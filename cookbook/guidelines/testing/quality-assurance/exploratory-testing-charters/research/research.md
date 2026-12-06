# Research: exploratory-testing-charters

Researched 2026-12-06 against base commit f7736c6943a7d03f4426f4cf02638d12b705ddf8. This topic covers how exploratory testing is planned, run and reported: what a charter holds, how a session is bounded and debriefed, and what each finding records. The full claims, with their quotes and citations, are in `research.json`.

## Best practices

**Why explore.** Exploration finds what scripted tests miss: subtle or complex bugs that targeted testing does not detect (bp-gov-subtle-bugs). Its findings feed new automated tests so problems are not repeated (bp-gov-automated-tests). That second source is the only one that says so, so the new rule **finding-can-become-automated-test** is MAY.

**Charters and sessions.**
- Each session states a goal (bp-gov-goal-each-session).
- A charter gives the session a mission without prescribing its tests (bp-gov-charter-mission-not-prescriptive). It states what to test, how to test it and which problems to look for (bp-ast-charter-definition).
- GOV.UK says a charter *can* outline the mission scope (bp-gov-charter-mission-scope) and the test environment (bp-gov-charter-environment). Both are permissive wording.
- Time-boxing keeps a session from drifting (bp-gov-timebox-focus).

**Session records.**
- Queries and observations are documented during the session, with notes, screenshots and logs, so the testing can be replicated (bp-gov-document-evidence). This backs the new SHOULD rule **session-notes-support-reproduction**, together with pg-ta-notes-reproducibility and pg-at-document-process.
- Ideas for further testing are noted (bp-gov-ideas-further-testing).
- Issues are listed separately from bugs (bp-gov-issues-list).

**Findings rest on observation.**
- A bug is grounded in direct observation, with specific steps and data (bp-rst-direct-observation). An unsupported opinion is no basis for one (bp-rst-unsupported-opinion).
- Bolton's checklist asks for the context, data, state, steps, logs and evidence that let others see what the tester saw (bp-pea-example).

**Oracles.**
- An oracle is the means by which a problem is recognised (bp-rst-oracle-defined, bp-pea-oracle).
- A report says why the behaviour is a bug *unless it is obvious* (bp-rst-indicate-oracles).
- Oracles range from strong to merely suggestive (bp-rst-oracle-strength, bp-pea-oracle-strength).
- Vacuous expectations are never written (bp-rst-no-vacuous-expected). Stating common knowledge such as "Expected: product doesn't crash" is pedantic reporting (bp-rst-pedantic).

**Report hygiene.**
- One problem per report (bp-rst-one-problem). When in doubt, break it out (bp-rst-break-it-out).
- Before filing, check whether the problem is already reported, try to reproduce it and work out the steps (bp-rst-already-reported). Say whether it was seen more than once (bp-rst-seen-more-than-once).
- Investigate a puzzling bug for about ten minutes before checking in with a developer (bp-rst-ten-minute).
- Name the environment (bp-rst-environment).
- Give steps when they are not obvious (bp-rst-steps-if-not-obvious). Lacking the information to reproduce is a known reporting failure (bp-rst-not-enough-info).

**Prior rules not upheld.**

- **charter-names-scope-cap-focus-and-exclusions** (prior, SHOULD; charter-names-scope-cap-focus-and-exclusions-prior) is *contradicted*. Its sources support **MAY**, not SHOULD:
  - ISTQB TA says a charter "may also identify" where to focus and what is in and out of scope (pg-ta-charter-focus-scope).
  - GOV.UK says a charter "can" outline its mission scope (bp-gov-charter-mission-scope).
  - The duration as time the team is prepared to spend is described as what is "often" done (ks-lyndsay-duration-time-prepared).
  - The ISTQB priority belongs to the charter as a whole, not to a ranking of focus areas within it (pg-at-charter-priority).
  - Concentrating on the features users rely on is tour advice (ks-whittaker-landmark-concentrate), not a charter requirement.
- **session-has-hard-step-cap** (session-has-hard-step-cap-prior) is *unsupported*. Every source bounds a session by time, not by step count (pg-ta-charters-and-timeboxing, ks-lyndsay-duration-time-prepared). No source names a step cap.
- **stay-on-charter-origin** (stay-on-charter-origin-prior) is *unsupported*. Sources scope a session by the charter's areas (pg-ta-charter-focus-scope). None speaks of a site origin.
- **findings-stay-inside-charter** (findings-stay-inside-charter-prior) is *contradicted*:
  - SBTM encourages testers to divert from the charter for an off-charter problem that looks important (ks-sbtm-divert-off-charter).
  - That time is logged as "opportunity" (ks-sbtm-on-charter-opportunity).
  - The sources support **SHOULD**-strength logging of off-charter work as opportunity. They find against suppressing a finding because it lies outside the charter.
- **anomaly-carries-all-four-parts** (prior, MUST; anomaly-carries-all-four-parts-prior) is *contradicted*. The sources support **SHOULD**:
  - ISTQB lists expected and actual results among what a defect report *typically* includes (pg-ctfl-defect-report-expected-actual).
  - RST asks for the oracle "unless it is obvious" (bp-rst-indicate-oracles), calls an obvious stated expectation pedantic (bp-rst-pedantic), and asks for steps only "if those steps are not obvious" (bp-rst-steps-if-not-obvious).
  - The one "must" for noting expected results is limited to sessions recorded by capture/playback (pg-ta-expected-results-noted).
  - No source makes a missing expectation a fail.

## Known solutions

**Session-based test management (SBTM).**
- A session is an uninterrupted block of reviewable, chartered test effort (ks-sbtm-session-defined, ks-sbtm-uninterrupted).
- A session is chartered with a mission: what is tested or which problems are sought (ks-sbtm-chartered-mission). The session charter holds a mission statement and the areas to be tested (ks-sbtm-charter-mission-areas).
- Each session is debriefed (ks-sbtm-debrief) on the PROOF agenda: past, results, obstacles, outlook, feelings (ks-sbtm-proof).
- The session sheet keeps bugs, issues and free-form notes apart (ks-sbtm-bugs-issues-notes) and reports time on charter apart from opportunity time (ks-sbtm-on-charter-opportunity).
- Testers may divert to an important off-charter problem (ks-sbtm-divert-off-charter).
- Testers can be dispatched with ToDo sheets that carry only a charter (ks-sbtm-todo-sheets).
- A tester who gets nowhere aborts the session and runs a different one (ks-sbtm-abort).
- A charter too large for one session is reduced at the debrief or given more sessions (ks-sbtm-reduce-scope-or-more-sessions). With the ISTQB TA debrief that sets the next charters (pg-ta-debrief-next-charters), this backs the new SHOULD rule **debrief-sets-next-charters**.

**Hendrickson's charters (Explore It!).**
- A good charter gives direction without overspecifying test actions (ks-hend-direction-not-tests). Too specific, it becomes a list of tests (ks-hend-too-specific). It is a prompt (ks-hend-prompt).
- A target that is too big leaves no way to tell when exploring is done (ks-hend-target-too-big). Several focused charters beat one huge one (ks-hend-multiple-charters).
- Charters are framed with stakeholders around the most valuable questions (ks-hend-stakeholders). Exploration should not spend time on information no one will act on (ks-hend-actionable-information).
- Chartering is ongoing (ks-hend-ongoing). Temptations to stray become new charters (ks-hend-temptations-new-charters).
- The three-part template is quoted through Lyndsay, because the book extract holds it only as an image:
  - a target: where the session explores (ks-lyndsay-target);
  - resources: what the session brings (ks-lyndsay-resources);
  - the information sought (ks-lyndsay-information).
- A set of charters is always incomplete (ks-lyndsay-charters-incomplete), and anyone adds to it (ks-lyndsay-anyone-adds).

**Product-element heuristics and tours.**
- The Heuristic Test Strategy Model is a set of patterns for choosing tests (ks-htsm-patterns). It covers product elements (ks-htsm-product-elements), including time (ks-htsm-time), and claims testing ("Challenge every claim", ks-htsm-challenge-claims).
- Bolton's mnemonic is SFDIPOT (ks-bolton-sfdipot). He warns that the model is not a form to fill in (ks-bolton-model-not-template).
- Whittaker's landmark tour concentrates testing on the features that draw users (ks-whittaker-landmark-concentrate) and visits them in a scrambled order (ks-whittaker-scramble).

**Tools.**
- Microsoft's Azure Test Plans Test & Feedback extension records the action log that led to each issue (ks-azure-action-log).
- It searches existing bugs with similar titles before filing (ks-azure-duplicate-search).
- It files bugs and exports a session report (ks-azure-export-session-report).
- Its Firefox version retires on 30 November 2026 (ks-azure-firefox-retires).
- Older note-taking tools capture session notes and screenshots on the fly (ks-session-note-tools).

**Session length.** The reported ranges differ:
- 10 to 120 minutes (ks-lyndsay-session-10-120);
- 60 to 120 minutes in the ISTQB Agile Tester syllabus (pg-at-session-60-120);
- about ninety minutes, timed loosely (ks-sbtm-session-length).

No study backs any of these figures, so **session-length-within-reported-range** (session-length-within-reported-range-prior) goes to the slot **session-time-box-length**. Each team sets its own time box.

**Optional charter fields.** The prior rule **charter-may-carry-optional-contents** (charter-may-carry-optional-contents-prior) lists exit criteria, test ideas, entry criteria, the environment and "must never do" limitations. The sources list other fields instead:
- the ISTQB Agile Tester actor, setup, priority and activities (pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities);
- the GOV.UK environment (bp-gov-charter-environment);
- the ISTQB TA focus, scope and resources (pg-ta-charter-focus-scope).

The list is left to the slot **charter-optional-fields**. The new MAY rule **charter-may-name-actor-purpose-setup-priority-and-references** carries the Agile Tester fields and the SBTM mission and areas (ks-sbtm-charter-mission-areas).

## Platform guidelines

**ISO/IEC/IEEE 29119-1** (public preview):
- defines exploratory testing as experience-based testing designed and run spontaneously from knowledge, prior exploration and heuristics (pg-iso-et-definition);
- says it hunts for hidden properties and behaviours that put the software at risk (pg-iso-hidden-properties);
- names attacks, tours and error taxonomies (pg-iso-tours);
- defines an expected result as observable predicted behaviour based on a specification or another source (pg-iso-expected-result);
- defines an incident report as documentation of an incident's occurrence, nature and status (pg-iso-incident-report).

**ISTQB Foundation (CTFL 4.0.1):**
- Tests are designed, executed and evaluated together while the tester learns (pg-ctfl-simultaneous).
- Exploration explores more deeply and creates tests for untested areas (pg-ctfl-create-tests-untested-areas). It complements formal techniques (pg-ctfl-complements).
- A session runs in a defined time box under a charter and is usually followed by a debrief with stakeholders (pg-ctfl-session-time-box).
- Session sheets may record the steps followed and the discoveries made (pg-ctfl-session-sheets).
- A defect report typically holds:
  - a summary title (pg-ctfl-defect-report-title), which backs the new SHOULD rule **finding-has-summary-title** together with Apple's summary (pg-apple-version);
  - expected and actual results (pg-ctfl-defect-report-expected-actual);
  - a description that enables reproduction, with steps, logs and recordings (pg-ctfl-defect-report-reproduction);
  - the test object and environment (pg-ctfl-defect-report-environment).

**ISTQB Agile Tester (2014):**
- The results of the latest tests guide the next one (pg-at-results-guide-next-test).
- It lists what a charter may include: actor, setup, priority and activities (pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities).
- A session could last 60 to 120 minutes (pg-at-session-60-120).
- The tester documents the process so it is clear how a problem was found (pg-at-document-process).
- The record covers what was covered and what remains (pg-at-test-coverage-record), and saves actual behaviour as video, screen captures or files (pg-at-actual-behavior-evidence).

**ISTQB Advanced Test Analyst (v3.1.2):**
- Charters designate the areas a session covers, and time-boxing sets the time allowed (pg-ta-charters-and-timeboxing).
- A debrief gathers results and sets the next charters (pg-ta-debrief-next-charters).
- A charter *may also* identify focus, scope and resources (pg-ta-charter-focus-scope).
- Exploration finds scenario, boundary and workflow issues that scripted testing misses (pg-ta-typical-defects).
- The tester adjusts goals during execution (pg-ta-adjust-goals).
- Notes are recommended, to support reproducibility (pg-ta-notes-reproducibility).
- Some organizations record steps with capture/playback tools (pg-ta-capture-playback). In that case expected results must be noted down (pg-ta-expected-results-noted).

**Apple (Feedback Assistant):**
- one issue per report (pg-apple-one-issue);
- detailed steps to reproduce (pg-apple-steps);
- an expected result, shown in its example (pg-apple-expected);
- a summary with technology, platform and version (pg-apple-version);
- screenshots or recordings help (pg-apple-screenshot).

**Android (AOSP):** include the steps to reproduce. A comment that only says something isn't working needs more information (pg-android-steps).

**Mozilla (Bugzilla bug-writing guidelines):**
- Steps to reproduce are the most important part of a report (pg-mozilla-steps-most-important).
- Say whether the bug reproduces at will, occasionally or not at all (pg-mozilla-at-will).
- An occasional bug needs more information (pg-mozilla-occasional-more-info).
- State observed and expected results, and keep facts apart from speculation (pg-mozilla-facts-vs-speculation).
- File separate bugs for separate issues (pg-mozilla-separate-bugs).

Apple, Android, Microsoft and Mozilla publish no guidance on exploratory testing as such. Their guidance covers bug reporting, plus Microsoft's Test & Feedback tool.

## The expert's view

**What to do and why.**
- Kaner: a script misses the same things every time (ev-kaner-script-misses), and tests designed early are designed with the least understanding of the product (ev-kaner-early-design).
- An AST practitioner reports that most issues came from charters rather than from re-running documented tests (ev-ast-issues-not-from-rerun).
- HTSM: cover all of the product that matters, not just what is easy to see (ev-htsm-cover-what-matters).
- Bach and Bolton define exploratory testing as test design, execution, interpretation and learning running in parallel (ev-et3-definition). They say SBTM was made to defend that work from people who think only in test cases (ev-et3-sbtm-defend).

**What people get wrong.**
- Thinking exploration is unprepared or ad hoc. Unscripted doesn't mean unprepared (ev-kaner-unprepared). Exploratory testing is a disciplined approach (ev-gov-disciplined), "ad hoc" only in the sense of "to the purpose" (ev-et3-ad-hoc).
- Thinking it is undocumented. Bolton calls that notion ignorant (ev-bolton-not-undocumented). The right documentation is the most informative, fastest and cheapest that fulfils the mission (ev-bolton-least-expensive-docs).
- Trusting the documentation. Anything documentation says about the product is a rumour until the product is engaged (ev-bolton-docs-rumour).
- Dropping debriefs. Doing so led to poor session sheets and meaningless metrics (ev-sbtm-debrief-dropped).

**Reporting a session, including a clean one.** Bolton's three-part testing story is a report about:
- the product and its status (ev-going-product-story);
- how the product was configured, operated, observed and evaluated (ev-going-configured-operated, ev-framing-tell-story);
- what was covered and, more importantly, what was not (ev-going-coverage);
- how good the testing was (ev-going-how-good).

Good news about the product belongs in a well-rounded report (ev-going-good-news). The PROOF debrief asks for results whatever they were (ks-sbtm-proof).

**clean-pass-reports-coverage** (prior, MUST; clean-pass-reports-coverage-prior) is *contradicted*. The sources support reporting status and coverage at **SHOULD**, or at Bolton's own "must" for telling the testing story. No source makes it a fail to record non-bug observations, and SBTM's session sheet keeps free-form notes for exactly that (ks-sbtm-bugs-issues-notes). The supported parts are already held by **clean-session-reports-coverage-and-gaps** and **no-anomalies-said-plainly**.
