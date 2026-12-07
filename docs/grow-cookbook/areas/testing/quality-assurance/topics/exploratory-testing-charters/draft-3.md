---
id: 979a89c0-0d26-4e8a-aae0-c4983ec5d675
title: "Exploratory Testing Charters"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Exploratory testing: charter and time-box each session, keep notes and debrief it, report each finding from observation, and say what went untested."
platforms: []
tags:
  - testing
  - exploratory-testing
  - test-charters
  - session-based-testing
  - bug-reports
depends-on: []
related:
  - eb82d5d7-4f42-4417-8104-a14f6a27899f
  - 4825088c-7d3a-4ef3-8c1b-c5b70b88da0d
  - f77eeffe-2699-4028-9195-4bfc23c75e91
references:
  - https://www.gov.uk/service-manual/technology/exploratory-testing
  - https://whose.associationforsoftwaretesting.org/docs/communication/chartering/
  - https://www.satisfice.com/download/rapid-testing-guide-to-making-good-bug-reports
  - https://developsense.com/?p=11835
  - https://www.ida.liu.se/~TDDD04/labs/2019/exploratory_testing/stqe-sbtm.pdf
  - https://media.pragprog.com/titles/ehxta/charters.pdf
  - https://www.workroom-productions.com/shaping-testing-with-charters/
  - https://www.developsense.com/resource/htsm.pdf
  - https://developsense.com/?p=1773
  - https://learn.microsoft.com/en-us/archive/blogs/james_whittaker/tour-of-the-month-the-landmark-tour
  - https://learn.microsoft.com/en-us/azure/devops/test/connected-mode-exploratory-testing
  - https://learn.microsoft.com/en-us/azure/devops/test/perform-exploratory-tests
  - https://developsense.com/blog/2011/12/what-exploratory-testing-is-not-part-5-undocumented-testing
  - https://cdn.standards.iteh.ai/samples/81291/2e08edad03eb48e882e398015d0120fa/ISO-IEC-IEEE-PRF-29119-1.pdf
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB-CTFL-AT_Syllabus_v1.0.pdf
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTAL-TA_Syllabus_v3.1.2.pdf
  - https://developer.apple.com/bug-reporting/
  - https://source.android.com/docs/setup/contribute/report-bugs
  - https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html
  - http://kaner.com/pdfs/QAIExploring.pdf
  - https://www.satisfice.com/blog/archives/1509
  - https://developsense.com/presentations/2011-05-STAREast-TestFraming.pdf
  - https://developsense.com/?p=7079
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Exploratory Testing Charters

Give every exploratory session a charter that names the target it explores, the resources it brings and the information it seeks, and that gives direction without listing tests. Run the session as one uninterrupted, time-boxed block toward a stated goal, keep a session sheet with bugs, issues and notes apart and notes enough to show how each problem was found, and debrief it to set the next charters. Report each finding from what was observed in the product, with a summary title, where it was seen, what was observed and what was expected unless that is obvious, the steps to reproduce it unless they are obvious, the environment, why it is a problem, and how repeatable it was; and report what the session covered and left untested, also when it found nothing.

This guideline covers how any team plans, runs and reports exploratory testing: what a charter holds and how one is sized and chosen, how a session is bounded, recorded and debriefed under session-based test management, and what each finding records. Writing scripted end-to-end tests belongs to [adc.guideline.testing.quality-assurance.e2e-test-authoring](cookbook:eb82d5d7-4f42-4417-8104-a14f6a27899f); classifying a failed automated test belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d); the conventions of the issue tracker a finding is filed in belong to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91).

Following this guideline means keeping every MUST rule below, of which there is none, keeping each SHOULD and SHOULD NOT rule in `## Rules` or stating why a session or a finding departs from it, and using each MAY rule where it helps. `## Rules` is the normative part and `## Slots` declares the two team settings its rules name; every other part is informative.

## Rules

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
- **report-anomaly-where-observed-expected**: Each finding SHOULD record where in the product it was seen, what was observed, and what was expected instead unless that expectation is obvious (claims: pg-ctfl-defect-report-expected-actual, pg-ctfl-defect-report-environment, pg-mozilla-facts-vs-speculation, pg-apple-expected, pg-iso-incident-report, bp-rst-indicate-oracles, bp-rst-pedantic)
- **finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem where they are not obvious, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings captured (claims: pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence)
- **finding-records-environment**: A finding SHOULD identify the test object and the environment it was tested in, such as the hardware, operating system and browser (claims: pg-ctfl-defect-report-environment, bp-rst-environment, pg-apple-version)
- **repeatability-states-retry**: A finding SHOULD state whether reproduction was tried and with what steps, and how repeatable the problem was: whether it reproduced at will, occasionally or not at all (claims: pg-mozilla-at-will, bp-rst-already-reported)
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

## Slots

- `charter-optional-fields`: the fields a team's charters carry beyond the target, resources and information sought. It takes a list, which may be empty, and the team states it as the field names its charters use; the sources name fields such as the actor (the intended user), the setup needed before execution starts, a priority from the charter's user story or risk level, activities (ideas of what the actor may do), the test environment, the mission scope or areas to be tested, where to focus the effort, what is in and out of scope, the resources committed, and a planned duration given as the time the team is prepared to spend rather than an estimate.
- `session-time-box-length`: the length of a session's time box, in minutes. It takes one length, such as 90, or a range, such as 60 to 120, stated by the team; the sources report lengths from about 10 to about 120 minutes.

## Running a chartered session

This section is informative: it shows one way to keep the rules, not a required method.

1. Frame the charters with the people who will act on the results. Ask which questions about the product matter most to them, and drop information nobody would act on. Keep the list of charters open: a set of charters is never complete, and new ones come out of every session.
2. Write each charter. Hendrickson's lightweight format, as Lyndsay quotes it, is "Explore [target] With [resources] To discover [information]": a target (where the session explores), the resources it brings (a tool, a data set, a technique or a configuration) and the information it hopes to find. Add the further fields the team lists in `charter-optional-fields`, such as the actor, the setup, a priority, the test environment, the scope, or a planned duration. The duration is the time the team is prepared to spend, not a forecast.
3. Size it. A charter that lists the tests to run is a different way of writing scripted tests; one whose target is too big gives no way to tell when exploring is done. Split a big area into several charters, each on one area or one kind of problem.
4. Choose the coverage. The product elements of the Heuristic Test Strategy Model (structure, function, data, interfaces, platform, operations, time) outline what a session can cover. Bolton warns that such a model is an aid against missing something important, not a form to fill in. Whittaker's landmark tour picks the landmark features in advance, shuffles them and tours from one to the next. ISO/IEC/IEEE 29119-1 names tours, attacks and error taxonomies as forms of experience-based testing.
5. Set the goal and the time box. State what the session is for, and give it a length the team's `session-time-box-length` allows. Session-based test management, as first published, used sessions of about ninety minutes, loosely timed; Lyndsay reports 10 to 120 minutes. The ISTQB Agile Tester syllabus gives 60 to 120 minutes, within Lyndsay's range. Neither figure rests on a study.
6. Run the session. Design each next test from what the last ones showed. When an area off the charter looks important, the time spent there is opportunity time; when an area merely tempts, it goes on the list as a later charter. If the session gets nowhere, abort it and run a different one.
7. Keep the session sheet as you go: the charter, then bugs, issues and notes in their own sections, with the steps followed and the discoveries made. Note queries and observations with screenshots and log files, so that someone else can see how each problem was found. A session tool can do some of this: Azure Test Plans' Test & Feedback extension files bugs from the session, keeps an action log of the steps that led to an issue, searches for existing bugs with a similar title as a new one is filed, and exports a session report. Note-taking tools capture notes and screen captures on the fly, and some organizations record the steps with a capture/playback tool.
8. Write each finding: a short summary title, where it was seen, what was observed, what was expected instead where that is not obvious, stated specifically rather than vacuously, why the behaviour is a problem where that is not obvious, the steps and data where they are not obvious, the test object and environment, and whether it was retried and how often it happened. One problem per finding. If a puzzling bug resists about ten minutes of investigation, check in with a developer.
9. Debrief. Session-based test management's PROOF checklist asks about the Past (what happened), Results (what was achieved), Obstacles (what got in the way), Outlook (what still needs to be done) and Feelings (how the tester feels about it). The debrief is also where a charter is narrowed or more sessions are added. It sets the charters for the next sessions.
10. Report the session, found problems or not: what was covered and how, what was not tested and why, and why the coverage was good enough. A session that found nothing says so plainly, as good news about the product, and its other observations stay in its notes. A problem worth guarding against can become a new automated test.

## Examples

This section is informative; the charter, finding and report below are illustrations, not a required format.

A charter:

```text
Explore the checkout flow
With saved payment methods, a slow network profile and a second browser tab
To discover how the order total and payment state hold up when the cart changes mid-checkout

Scope: cart review, payment entry and order confirmation
Duration: 60 minutes (the time budgeted, not an estimate)
Focus, in priority order: 1. order total  2. payment retries  3. confirmation page
Out of scope: account settings, promotional banners
```

The charter's lines after its first three are fields a team might list in its `charter-optional-fields`.

A finding:

```text
Title: Confirmation page shows a stale total after the cart changes in another tab (web checkout, build 2.14.0)
Where: /checkout/confirmation
Observed: after removing an item in a second tab and returning, the confirmation page showed
  the old total (3 items, 42.00); the receipt email showed the new total (2 items, 30.00).
Expected: the confirmation page shows the current cart total, 2 items, 30.00.
Oracle: the confirmation page and the receipt disagree for the same order.
Steps: 1. add three items to the cart  2. open the cart in a second tab and remove one item
  3. return to the first tab and confirm the order
Environment: build 2.14.0, Firefox 133 on macOS 15
Repeatability: retried four times with the same steps; reproduced three times.
```

A session report with no problems found:

```text
Result: no problems found.
Covered: cart review and payment entry with saved cards and a slow network profile,
  operated in two browser tabs; observed the totals, the network log and the receipt emails.
Not tested: the confirmation page on mobile browsers (no device available this session).
Good enough because: the order total, the highest-priority focus area, was checked on every
  path the charter names.
Time: 50 minutes on charter, 10 on opportunity (the order-history page linked from the confirmation).
New charter noted: explore the order-history page for orders whose cart changed mid-checkout.
```

## What a reviewer looks for

This section is informative. Checks that each session has a charter stating its target, resources and information sought, that it gives direction without listing tests and is narrow enough to tell when it is done, and that any further fields it carries are ones the team lists in `charter-optional-fields`. Checks that the tester aimed at what the specification and scripted tests miss, designed tests from what earlier ones showed, and treated what documentation says as unconfirmed until the product was tried. Checks that charters were framed with the people who act on the results and that the set is kept open. Checks that each session was uninterrupted, time-boxed toward a stated goal within the team's `session-time-box-length`, recorded on a sheet with bugs, issues and notes apart and with notes enough to show how each problem was found, debriefed, and that its debrief set the next charters. Checks that off-charter time was logged as opportunity, that a tester could divert to an important off-charter problem, and that tempting areas became later charters. Checks that each finding has a summary title, rests on observed behaviour, records where it was seen, what was observed and what was expected unless obvious, gives steps to reproduce unless obvious, the test object and environment, and whether it was retried and how repeatable it was, reports one problem, says why it is a problem unless obvious, and carries no vacuous expected result. Checks that every session report, clean or not, states what was covered, how, how good the testing was, what was not tested and why the testing was good enough, and that a session that found nothing says so plainly, is not judged as padded for keeping severity-free observations in its notes and is never returned as a silent empty result.

## A complete review must establish

- Each SHOULD and SHOULD NOT rule is kept or its departure is stated: `look-for-what-specs-cannot-anticipate`, `treat-documentation-as-unconfirmed`, `exploration-designs-runs-and-learns-together`, `charter-states-target-resources-and-information-sought`, `charter-gives-direction-not-tests`, `charter-target-is-finishable`, `split-large-areas-into-focused-charters`, `charters-framed-with-stakeholders`, `charter-set-kept-open`, `session-is-time-boxed`, `session-is-debriefed`, `debrief-sets-next-charters`, `session-sheet-keeps-bugs-issues-and-notes`, `session-notes-support-reproduction`, `off-charter-work-logged-as-opportunity`, `off-charter-ideas-become-new-charters`, `finding-has-summary-title`, `report-anomaly-where-observed-expected`, `finding-gives-steps-to-reproduce`, `finding-records-environment`, `repeatability-states-retry`, `occasional-finding-carries-more-information`, `one-problem-per-finding`, `finding-is-observed-not-inferred`, `finding-states-its-oracle`, `no-vacuous-expected-result`, `clean-session-reports-coverage-and-gaps`, `no-anomalies-said-plainly`.
- Each rule that names a slot is checked against the team's setting of it: `charter-may-carry-optional-contents` against `charter-optional-fields`, and `session-length-within-team-range` against `session-time-box-length`.
- Each MAY rule is noted where it was used: `use-product-element-heuristics-and-tours`, `charter-may-carry-optional-contents`, `session-length-within-team-range`, `abort-a-session-that-gets-nowhere`, `dispatch-sessions-as-todo-charters`, `session-sheet-records-steps-and-discoveries`, `record-sessions-with-a-session-tool`, `divert-to-important-off-charter-problem`, `oracle-strength-may-be-stated`, `check-for-duplicate-before-filing`, `time-box-puzzling-bug-investigation`, `finding-can-become-automated-test`.

## A build must establish

- `look-for-what-specs-cannot-anticipate`: the session targets what the specification and scripted tests do not cover.
- `treat-documentation-as-unconfirmed`: each claim documentation makes about the product was checked against the product before it was relied on.
- `exploration-designs-runs-and-learns-together`: tests were designed during the session from what earlier tests showed, not run from a fixed list.
- `use-product-element-heuristics-and-tours`: where used, the heuristic or tour that chose the coverage is named.
- `charter-states-target-resources-and-information-sought`: each charter states its target, resources and information sought.
- `charter-may-carry-optional-contents`: where used, each further field a charter carries is one the team lists in `charter-optional-fields`.
- `charter-gives-direction-not-tests`: no charter lists the individual tests or test actions to run.
- `charter-target-is-finishable`: each charter has a target focused enough that the tester can tell when it has been explored.
- `split-large-areas-into-focused-charters`: each area too large for one charter is covered by several focused charters.
- `charters-framed-with-stakeholders`: each charter traces to a question raised with the stakeholders who act on the results.
- `charter-set-kept-open`: new questions raised by sessions were added to the set of charters.
- `session-is-time-boxed`: each session ran as one uninterrupted block toward a stated goal, within a time box set beforehand.
- `session-length-within-team-range`: where used, each time box has a length the team's `session-time-box-length` allows.
- `abort-a-session-that-gets-nowhere`: where used, each aborted session is recorded as aborted and replaced by a different session.
- `session-is-debriefed`: each session has a debrief covering past, results, obstacles, outlook and feelings.
- `debrief-sets-next-charters`: each debrief records the charters set for the next sessions, with any charter too large to complete narrowed or given more sessions.
- `dispatch-sessions-as-todo-charters`: where used, each to-do session sheet carries a charter and blank other sections.
- `session-sheet-keeps-bugs-issues-and-notes`: each session sheet keeps bugs, issues and notes in separate sections.
- `session-sheet-records-steps-and-discoveries`: where used, the session sheet lists the steps followed and the discoveries made.
- `session-notes-support-reproduction`: each session's notes, screenshots and logs show how each of its problems was found.
- `record-sessions-with-a-session-tool`: where used, the tool's record of the session, such as its filed bugs, action logs, session report, notes or screen captures, is kept with the session.
- `off-charter-work-logged-as-opportunity`: each session record splits its time into on charter and on opportunity.
- `divert-to-important-off-charter-problem`: where used, each diversion to an off-charter problem is logged as opportunity time.
- `off-charter-ideas-become-new-charters`: each tempting off-charter area is noted as a later charter.
- `finding-has-summary-title`: each finding has a title that summarises its problem.
- `report-anomaly-where-observed-expected`: each finding records where it was seen, what was observed, and what was expected unless that is obvious.
- `finding-gives-steps-to-reproduce`: each finding whose steps are not obvious gives steps detailed enough for someone else to reproduce it, with any logs, screenshots or recordings.
- `finding-records-environment`: each finding identifies the test object and its environment.
- `repeatability-states-retry`: each finding states whether and how reproduction was tried, and whether it reproduced at will, occasionally or not at all.
- `occasional-finding-carries-more-information`: each occasional finding carries information beyond its steps, such as other sightings and frequency.
- `one-problem-per-finding`: no finding reports more than one problem.
- `finding-is-observed-not-inferred`: each finding rests on observed behaviour, with inference and speculation kept apart and no finding resting on opinion or documentation alone.
- `finding-states-its-oracle`: each finding whose problem is not obvious names its oracle.
- `no-vacuous-expected-result`: no finding carries a vacuous or common-knowledge expected result.
- `oracle-strength-may-be-stated`: where used, each stated oracle strength is given beside its oracle.
- `check-for-duplicate-before-filing`: where used, the duplicate search was run before the bug was filed.
- `time-box-puzzling-bug-investigation`: where used, a puzzling bug was taken to a developer after about ten minutes.
- `clean-session-reports-coverage-and-gaps`: each session report states what was covered and how, what was not tested, how good the testing was and why it was good enough.
- `no-anomalies-said-plainly`: each session that found no problem says so explicitly.
- `finding-can-become-automated-test`: where used, the automated test written from a finding is named beside it.

## Rationale

This section is informative.

Exploratory testing is defined by ISO/IEC/IEEE 29119-1 and the ISTQB Foundation syllabus as testing in which tests are designed, run and evaluated together while the tester learns the product, and both place it beside the formal techniques, hunting for hidden properties those techniques miss. That is why a session aims at what the specification does not anticipate and designs its next test from its last one. Bolton's advice to treat what documentation says as rumour until the product has been engaged points the same way, and it also grounds each finding in the product rather than in a document.

The charter rules come from Hendrickson's three-part template, which Lyndsay quotes because the book extract holds it only as an image, and from the Association for Software Testing and session-based test management, which give a charter its mission. What else a charter holds varies by source: the ISTQB Agile Tester syllabus lists an actor, setup, priority and activities that a charter may include, the ISTQB Test Analyst syllabus says a charter may also identify its focus, scope and resources, GOV.UK says one can name its mission scope and test environment, and Lyndsay says a planned duration is often given as the time the team is prepared to spend. All of these are permissive, so the rule is a MAY and the list is the team's setting, `charter-optional-fields`. Whittaker's advice to concentrate testing on the landmark features that draw users is tour advice, so it informs where a charter may focus rather than requiring a ranking. Hendrickson's warnings against charters too specific or too broad, her advice to split a big target, to frame charters with stakeholders and to treat chartering as ongoing, and Lyndsay's view that a set of charters is always incomplete give the sizing and framing rules.

Session-based test management, as Jonathan Bach first published it, defines a session as an uninterrupted block of reviewable, chartered effort, debriefs every session against the PROOF checklist, and keeps bugs, issues and notes apart on the session sheet; dropping debriefs led his team to poor session sheets and meaningless metrics. The ISTQB Foundation syllabus states the same time box, charter and debrief independently. GOV.UK adds a goal for each session and says a time box keeps a session from drifting. The ISTQB Test Analyst syllabus has the debrief set the next charters, and session-based test management narrows a charter too large to complete at the debrief or gives it more sessions. No study backs any session length: ninety minutes is one team's practice and 10 to 120 minutes is one practitioner's range, 60 to 120 minutes is the Agile Tester syllabus's, so the length is a MAY, left to the team as `session-time-box-length`. The abort rule rests on the standing order to abort a session that gets nowhere.

The record rules follow the ISTQB Test Analyst syllabus, which recommends notes to support reproducibility, the Agile Tester syllabus, which asks testers to document the process so it is clear how a problem was found, and GOV.UK, which asks for notes, screenshots and log files so the testing can be replicated; Bolton calls the idea that exploratory testing is undocumented ignorant. Session-based test management asks testers to log time on charter against time on opportunity and encourages them to divert to an off-charter problem that looks important; Hendrickson turns the temptation to wander into new charters. These give the opportunity-time, diversion and new-charter rules, and diverting stays a MAY because the source gives it as permission, not as a duty.

The finding rules follow the bug-report guidance of ISTQB (expected and actual results, the test object and environment, the steps that found the anomaly, enough information to resolve it), Mozilla (observed and expected result, reproducibility at will, occasionally or not at all, facts apart from speculation, steps as the most important part), Apple (detailed steps, one issue per report), Android (steps to reproduce; "it isn't working" needs more information), and the Rapid Software Testing guide and Bolton's Problem-Example-Oracle checklist (direct observation, the oracle, the environment, whether and how the problem was reproduced, one problem per report). The ISTQB Foundation syllabus and Apple add a summary title. The Rapid Software Testing guide asks for the oracle and the steps only where they are not obvious. The Rapid Software Testing guide also asks testers to be judicious about an "Expected:" line and names a common-knowledge expectation as pedantic reporting, which is why the oracle is stated unless the problem is obvious and a vacuous expected result is avoided. So the expected result is recorded unless it is obvious, and no source makes a missing expectation a failure. The ISTQB Test Analyst claim that expected results must be noted for capture/playback sessions was refuted by the second check, so no rule rests on it. The Rapid Software Testing guide's ten-minute heuristic and Azure Test Plans' duplicate search are a single heuristic and a single tool feature, so both are MAY.

The reporting rules come from Bolton's two stories, one of the product and its status and one of the testing, the testing story covering how the product was configured, operated, observed and evaluated, what was covered, how good the testing was, what was not tested and why the work was good enough. What was not covered may matter more than what was. The result of testing is an assessment told as a story, including the bugs found. Good news about the product figures in a well-rounded report, and the session sheet keeps free-form notes beside its bugs, so no source makes it a failure for a clean session to keep observations that are not problems. GOV.UK alone says exploration helps write new automated tests, so that rule is a MAY.

The research weighs this topic against a low-to-medium how-to bar of broad independent consensus and holds its recommendations at SHOULD. Many of them gather several independent publishers: the steps-to-reproduce rule draws on ISTQB, Mozilla, Apple, Android and the Rapid Software Testing guide, and the time-box rule on ISTQB, session-based test management and GOV.UK. They stay recommendations because the sources give them as reporting or method guidance, which a team may depart from where it states why, for example a session with no stakeholders to frame its charter. Some rest on one publisher alone: the opportunity-time rule on session-based test management, the finishable-target, splitting and stakeholder rules on Hendrickson, and the vacuous-expectation rule on the Rapid Software Testing guide. The new-charter rule draws on Hendrickson and GOV.UK, which asks testers to note down ideas for further testing, and the documentation rule on Bolton and the Heuristic Test Strategy Model, which says to challenge every claim. The to-do-sheet rule also rests on session-based test management alone, which gives to-do sheets as one way to dispatch testers, so it is a MAY.

## References

This section is informative; every reference below is informative, and none is normative.

- ISO/IEC JTC 1/SC 7 and IEEE, *ISO/IEC/IEEE 29119-1:2021 Software testing, Part 1: General concepts* (public preview): https://cdn.standards.iteh.ai/samples/81291/2e08edad03eb48e882e398015d0120fa/ISO-IEC-IEEE-PRF-29119-1.pdf
- ISTQB, *Certified Tester Foundation Level Syllabus v4.0.1*: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
- ISTQB, *Certified Tester Foundation Level Extension Syllabus Agile Tester, Version 2014*: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB-CTFL-AT_Syllabus_v1.0.pdf
- ISTQB, *Certified Tester Advanced Level Test Analyst Syllabus v3.1.2*: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTAL-TA_Syllabus_v3.1.2.pdf
- Jonathan Bach, *Session-Based Test Management*: https://www.ida.liu.se/~TDDD04/labs/2019/exploratory_testing/stqe-sbtm.pdf
- Elisabeth Hendrickson, *Explore It!* (excerpt: Charters): https://media.pragprog.com/titles/ehxta/charters.pdf
- James Lyndsay, *Shaping Testing With Charters*: https://www.workroom-productions.com/shaping-testing-with-charters/
- Pete Walen and Justin Rohrman, Association for Software Testing, *Chartering*: https://whose.associationforsoftwaretesting.org/docs/communication/chartering/
- Government Digital Service, *Exploratory testing* (GOV.UK Service Manual): https://www.gov.uk/service-manual/technology/exploratory-testing
- Cem Kaner, *A Tutorial in Exploratory Testing*: http://kaner.com/pdfs/QAIExploring.pdf
- James Bach and Michael Bolton, *Exploratory Testing 3.0*: https://www.satisfice.com/blog/archives/1509
- James Bach, *Heuristic Test Strategy Model v6.0*: https://www.developsense.com/resource/htsm.pdf
- Michael Bolton, *How Models Change*: https://developsense.com/?p=1773
- James Whittaker, *Tour of the month: the landmark tour*: https://learn.microsoft.com/en-us/archive/blogs/james_whittaker/tour-of-the-month-the-landmark-tour
- Microsoft, *Install and use the Test & Feedback extension* and *Use the Test & Feedback extension in Connected mode*: https://learn.microsoft.com/en-us/azure/devops/test/perform-exploratory-tests, https://learn.microsoft.com/en-us/azure/devops/test/connected-mode-exploratory-testing
- Michael Bolton, *What Exploratory Testing Is Not (Part 5): Undocumented Testing*: https://developsense.com/blog/2011/12/what-exploratory-testing-is-not-part-5-undocumented-testing
- Mozilla, *Bug Writing Guidelines*: https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html
- Apple, *Bug Reporting*: https://developer.apple.com/bug-reporting/
- Android Open Source Project, *Report bugs*: https://source.android.com/docs/setup/contribute/report-bugs
- James Bach and Michael Bolton, *Rapid Software Testing Guide to Making Good Bug Reports*: https://www.satisfice.com/download/rapid-testing-guide-to-making-good-bug-reports
- Michael Bolton, *Problem, Example, Oracle: A Quick Checklist for Bug Reports*: https://developsense.com/?p=11835
- Michael Bolton, *Test Framing*: https://developsense.com/presentations/2011-05-STAREast-TestFraming.pdf
- Michael Bolton, *How is the testing going?*: https://developsense.com/?p=7079

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: exploratory-testing-charters, researched and written roled; every rule cites its research |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
