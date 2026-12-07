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
summary: "Exploratory testing: charter and time-box each session, keep and debrief its record, report each finding from observation, and say what went untested."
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
  - https://cdn.standards.iteh.ai/samples/81291/2e08edad03eb48e882e398015d0120fa/ISO-IEC-IEEE-PRF-29119-1.pdf
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB-CTFL-AT_Syllabus_v1.0.pdf
  - https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTAL-TA_Syllabus_v3.1.2.pdf
  - https://www.ida.liu.se/~TDDD04/labs/2019/exploratory_testing/stqe-sbtm.pdf
  - https://media.pragprog.com/titles/ehxta/charters.pdf
  - https://www.workroom-productions.com/shaping-testing-with-charters/
  - https://whose.associationforsoftwaretesting.org/docs/communication/chartering/
  - https://www.gov.uk/service-manual/technology/exploratory-testing
  - http://kaner.com/pdfs/QAIExploring.pdf
  - https://www.satisfice.com/blog/archives/1509
  - https://www.developsense.com/resource/htsm.pdf
  - https://developsense.com/?p=1773
  - https://learn.microsoft.com/en-us/archive/blogs/james_whittaker/tour-of-the-month-the-landmark-tour
  - https://learn.microsoft.com/en-us/azure/devops/test/perform-exploratory-tests
  - https://learn.microsoft.com/en-us/azure/devops/test/connected-mode-exploratory-testing
  - https://developsense.com/blog/2011/12/what-exploratory-testing-is-not-part-5-undocumented-testing
  - https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html
  - https://developer.apple.com/bug-reporting/
  - https://source.android.com/docs/setup/contribute/report-bugs
  - https://www.satisfice.com/download/rapid-testing-guide-to-making-good-bug-reports
  - https://developsense.com/?p=11835
  - https://developsense.com/presentations/2011-05-STAREast-TestFraming.pdf
  - https://developsense.com/?p=7079
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Exploratory Testing Charters

Give every exploratory session a charter that names the target it explores, the resources it brings and the information it seeks, and that gives direction without listing tests. Run the session as one uninterrupted, time-boxed block, keep its record with bugs, issues and notes apart and enough notes to reproduce what it found, and debrief it to set the next charters. Report each finding from what was observed in the product: a summary title, where it was seen, what was observed and expected, the steps unless obvious, the environment, why it is a problem unless obvious, and how repeatable it was; and report what each session covered and left untested, also when it found nothing.

Following this guideline means keeping each SHOULD and SHOULD NOT rule in `## Rules` or stating why a session or a finding departs from it, and using each MAY rule where it helps, noting it where it is used; the guideline holds no MUST rule. `## Rules` is the normative part, and `## Slots` declares the team settings two of its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers how any team plans, runs and reports exploratory testing: what a charter holds and how one is sized and chosen, how a session is bounded, recorded and debriefed under session-based test management, and what each finding records. It also covers how charters are framed and kept, how work off the charter is handled, and what each session report records. Writing scripted end-to-end tests belongs to [adc.guideline.testing.quality-assurance.e2e-test-authoring](cookbook:eb82d5d7-4f42-4417-8104-a14f6a27899f); classifying a failed automated test belongs to [adc.guideline.testing.quality-assurance.test-failure-triage](cookbook:4825088c-7d3a-4ef3-8c1b-c5b70b88da0d); the conventions of the issue tracker a finding is filed in belong to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91).

## Rules

### What exploration looks for

- **look-for-what-specs-cannot-anticipate**: An exploratory session SHOULD aim at what the specification and the scripted tests do not cover, such as hidden behaviours, issues between features or in workflows, and untested areas (claims: pg-iso-hidden-properties, pg-ctfl-create-tests-untested-areas, pg-ta-typical-defects, bp-gov-subtle-bugs, ev-kaner-script-misses, ev-ast-issues-not-from-rerun, ev-htsm-cover-what-matters, pg-ctfl-complements)
- **treat-documentation-as-unconfirmed**: A tester SHOULD treat each claim documentation makes about the product as unconfirmed until it has been challenged against the product itself (claims: ev-bolton-docs-rumour, ks-htsm-challenge-claims)
- **exploration-designs-runs-and-learns-together**: Within a session the tester SHOULD design each next test from what the tests already run have shown about the product, rather than run a list of tests fixed before the session (claims: pg-ctfl-simultaneous, pg-at-results-guide-next-test, pg-iso-et-definition, pg-ta-adjust-goals, ev-et3-definition, ev-kaner-early-design)
- **use-product-element-heuristics-and-tours**: A tester MAY choose what a session covers with a coverage model used as an aid against missing something rather than as a form to fill in, such as the product elements structure, function, data, interfaces, platform, operations and time, or with a tour or attack, such as the landmark tour that visits the features drawing users in a scrambled order (claims: ks-htsm-patterns, ks-htsm-product-elements, ks-htsm-time, ks-bolton-sfdipot, ks-bolton-model-not-template, ks-whittaker-landmark-concentrate, ks-whittaker-scramble, pg-iso-tours)

### Charters

- **charter-states-target-resources-and-information-sought**: A charter SHOULD state the target the session explores, the resources it brings to the target, and the information it seeks (claims: ks-lyndsay-target, ks-lyndsay-resources, ks-lyndsay-information, bp-ast-charter-definition, ks-sbtm-chartered-mission, ks-sbtm-charter-mission-areas)
- **charter-may-carry-optional-contents**: A charter MAY carry, beside its target, resources and information sought, the further contents the team sets in `charter-optional-fields` (claims: pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities, bp-gov-charter-environment, bp-gov-charter-mission-scope, pg-ta-charter-focus-scope, ks-lyndsay-duration-time-prepared)
- **charter-gives-direction-not-tests**: A charter SHOULD give the session a direction without specifying the individual tests or test actions to run (claims: ks-hend-direction-not-tests, ks-hend-too-specific, ks-hend-prompt, bp-gov-charter-mission-not-prescriptive)
- **charter-target-is-finishable**: A charter SHOULD be focused enough that the tester can tell when its target has been explored (claim: ks-hend-target-too-big)
- **split-large-areas-into-focused-charters**: An area too large for one charter SHOULD be covered by several charters, each focused on one area or one kind of problem (claim: ks-hend-multiple-charters)
- **charters-framed-with-stakeholders**: Charters SHOULD be framed with the stakeholders who will act on what the sessions find, aimed at the questions those stakeholders find most valuable (claims: ks-hend-stakeholders, ks-hend-actionable-information)
- **charter-set-kept-open**: A team SHOULD treat its set of charters as never complete, open for anyone to add a charter to at any time (claims: ks-lyndsay-charters-incomplete, ks-lyndsay-anyone-adds, ks-hend-ongoing)

### Sessions

- **session-is-time-boxed**: A session SHOULD run as one uninterrupted block of chartered testing within a time box set before it starts, toward a stated goal (claims: ks-sbtm-session-defined, ks-sbtm-uninterrupted, pg-ctfl-session-time-box, pg-ta-charters-and-timeboxing, bp-gov-timebox-focus, bp-gov-goal-each-session)
- **session-length-within-team-range**: A session's time box MAY be set to any length within the team's `session-time-box-length` (claims: ks-lyndsay-session-10-120, pg-at-session-60-120, ks-sbtm-session-length)
- **abort-a-session-that-gets-nowhere**: A tester who cannot make progress on a session's charter MAY abort the session and run a different one (claim: ks-sbtm-abort)
- **session-is-debriefed**: Each session SHOULD be followed by a short debrief between the tester and those who will use its results, covering what happened, what was achieved, what got in the way, what still needs doing, and how the tester feels about the work (claims: ks-sbtm-debrief, ks-sbtm-proof, pg-ctfl-session-time-box, ev-sbtm-debrief-dropped)
- **debrief-sets-next-charters**: A debrief SHOULD set the charters for the next sessions, narrowing a charter too large to finish or giving it more sessions (claims: pg-ta-debrief-next-charters, ks-sbtm-reduce-scope-or-more-sessions)
- **dispatch-sessions-as-todo-charters**: A team MAY dispatch a session as a to-do session sheet that carries its charter and leaves every other section for the tester to fill (claim: ks-sbtm-todo-sheets)

### Session records and off-charter work

- **session-sheet-keeps-bugs-issues-and-notes**: A session's record SHOULD keep bugs (concerns about the product's quality), issues (questions or problems about the testing or the project) and notes (test ideas, risks and anything else) in separate sections (claims: ks-sbtm-bugs-issues-notes, bp-gov-issues-list)
- **session-sheet-records-steps-and-discoveries**: A tester MAY use the session sheet to record the steps followed and the discoveries made (claim: pg-ctfl-session-sheets)
- **session-notes-support-reproduction**: A tester SHOULD document the session while it runs, in notes, screenshots and logs, enough to show how each problem was found and to let the testing be reproduced (claims: pg-ta-notes-reproducibility, pg-at-document-process, bp-gov-document-evidence, ev-bolton-not-undocumented, ev-bolton-least-expensive-docs)
- **record-sessions-with-a-session-tool**: A team MAY run sessions in a tool that records them, such as one that files bugs from the session, keeps the action log that led to each issue and exports a session report, a note-taking tool that captures notes and screen captures, or a capture/playback tool that records the steps taken (claims: ks-azure-action-log, ks-azure-export-session-report, ks-session-note-tools, pg-ta-capture-playback)
- **off-charter-work-logged-as-opportunity**: A session's record SHOULD report the time spent testing outside the charter as opportunity time, apart from the time spent on charter (claim: ks-sbtm-on-charter-opportunity)
- **divert-to-important-off-charter-problem**: A tester who comes across a problem outside the charter that looks important MAY leave the charter to pursue it (claims: ks-sbtm-divert-off-charter, ks-sbtm-on-charter-opportunity)
- **off-charter-ideas-become-new-charters**: An area that tempts the tester away from the charter, or an idea for further testing, SHOULD be noted as a charter for a later session (claims: ks-hend-temptations-new-charters, bp-gov-ideas-further-testing)

### What a finding records

- **finding-has-summary-title**: Each finding SHOULD carry a title that summarises the problem in short (claim: pg-ctfl-defect-report-title)
- **report-anomaly-where-what-expected-repeatable**: Each finding SHOULD record where in the product it was seen, what was observed, whether it reproduced at will, occasionally or not at all, and what was expected instead, except where that expectation is common knowledge such as that the product does not crash (claims: pg-ctfl-defect-report-expected-actual, pg-ctfl-defect-report-environment, pg-mozilla-facts-vs-speculation, pg-mozilla-at-will, pg-apple-expected, pg-iso-incident-report, bp-rst-indicate-oracles, bp-rst-pedantic)
- **finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem, unless they are obvious, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings of the actual behaviour (claims: pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence, ks-azure-action-log)
- **finding-records-environment**: A finding SHOULD identify the test object and its version, and the environment it was tested in, such as the hardware, operating system and browser (claims: pg-ctfl-defect-report-environment, bp-rst-environment, pg-apple-version)
- **repeatability-states-retry**: A finding SHOULD state whether reproduction was tried before it was reported, and with what steps (claims: pg-mozilla-at-will, bp-rst-already-reported)
- **occasional-finding-carries-more-information**: A finding that reproduces only occasionally SHOULD carry more information than its steps, such as the other times it was seen and how often it appeared (claims: pg-mozilla-occasional-more-info, bp-rst-seen-more-than-once)
- **one-problem-per-finding**: Each finding SHOULD report one problem, with problems seen together reported as separate findings (claims: bp-rst-one-problem, bp-rst-break-it-out, pg-apple-one-issue, pg-mozilla-separate-bugs)

### How a finding is grounded

- **finding-is-observed-not-inferred**: A finding SHOULD rest on behaviour observed in the product itself, with what was observed kept apart from any inference or speculation about it, and never on an opinion or a document's statement alone (claims: bp-rst-direct-observation, bp-rst-unsupported-opinion, pg-mozilla-facts-vs-speculation, bp-pea-example, ev-bolton-docs-rumour)
- **finding-states-its-oracle**: A finding SHOULD say why the observed behaviour is a problem, naming its oracle, such as the specification, example, tool, preference or principle the product is inconsistent with, unless the problem is obvious (claims: bp-rst-indicate-oracles, bp-rst-oracle-defined, bp-pea-oracle, pg-iso-expected-result)
- **no-vacuous-expected-result**: A finding SHOULD NOT carry a vacuous or common-knowledge expected result, such as "the product should give the correct result" or "the product doesn't crash" (claims: bp-rst-no-vacuous-expected, bp-rst-pedantic)
- **oracle-strength-may-be-stated**: A finding MAY say how strong its oracle is, from authoritative to merely suggestive of a problem (claims: bp-rst-oracle-strength, bp-pea-oracle-strength)
- **check-for-duplicate-before-filing**: Before filing a finding as a bug, the tester MAY search the existing bugs for one with a similar title, or otherwise check whether it is already reported (claims: ks-azure-duplicate-search, bp-rst-already-reported)
- **time-box-puzzling-bug-investigation**: A tester MAY investigate a puzzling bug for no more than about ten minutes before checking in with a developer about it (claim: bp-rst-ten-minute)

### Reporting a session

- **clean-session-reports-coverage-and-gaps**: A session's report SHOULD state, whether or not it found problems, what was covered and how the product was configured, operated and observed, what was not tested, how good the testing was, and why the testing done was good enough (claims: ev-framing-tell-story, ev-going-configured-operated, ev-going-coverage, ev-going-how-good, pg-at-test-coverage-record)
- **no-anomalies-said-plainly**: A session that found no problem SHOULD say so explicitly in its report, as the product's status, rather than return an empty result (claims: ev-going-product-story, ev-going-good-news, ks-sbtm-proof)
- **finding-can-become-automated-test**: A problem a session found MAY be turned into a new automated test, so that it is not repeated (claim: bp-gov-automated-tests)

## Slots

- `charter-optional-fields`: the contents a team's charters may carry beyond the target, resources and information sought; it takes a list, possibly empty, of fields such as those the sources name: the actor, the intended user; the setup that needs to be in place before execution starts; the charter's priority, from its user story or risk level; activities, ideas of what the actor may do; the test environment; the mission scope, the parts of the system the session looks at; where to focus; what is in and out of scope; the resources committed; and a planned duration, stated as the time the team is prepared to spend rather than an estimate of how long the work takes.
- `session-time-box-length`: the length a session's time box takes, in minutes; it takes one length, such as 90, or a range, such as 60 to 120; the sources report lengths from about 10 to about 120 minutes.

## Running a chartered session

This section is informative: it shows one way to keep the rules, not a required method.

1. Frame the charters with the people who will act on the results. Ask which questions about the product matter most to them, and leave out information nobody would act on. Keep the set of charters open: anyone can add one, and chartering goes on for as long as the testing does.
2. Write each charter. Hendrickson's lightweight format, as Lyndsay quotes it, is "Explore [target] With [resources] To discover [information]". It names a target (where the session explores: a feature, a requirement or a module), resources (what it brings: a tool, a data set, a technique, a configuration) and the information it hopes to find. Add whatever the team's `charter-optional-fields` lists, such as the actor, setup, priority and activities the ISTQB Agile Tester syllabus names, or the focus, scope and resources the ISTQB Test Analyst syllabus names.
3. Size it. A charter that lists the tests to run is a different way of writing scripted tests; one whose target is too big gives no way to tell when exploring is done. Split a big area into several charters, each on one area or one kind of problem.
4. Choose the coverage. The product elements of the Heuristic Test Strategy Model, SFDIPOT in Bolton's mnemonic (structure, function, data, interfaces, platform, operations, time), outline what a session can cover; the model is an aid against missing something, not a form. Whittaker's landmark tour picks the landmark features in advance, scrambles them and tours from one to the next. ISO/IEC/IEEE 29119-1 names tours, attacks and error taxonomies as forms of experience-based testing.
5. Set the time box. Pick a length within the team's `session-time-box-length`, and run the session without email, meetings or calls.
6. Run the session. Design each next test from what the last ones showed, and challenge what the documentation claims against the product. When a problem off the charter looks important, it is fine to pursue it, and the time spent there is opportunity time; when an area merely tempts, it goes on the list as a later charter. If the session gets nowhere, abort it and run a different one.
7. Keep the record as you go: the charter, then bugs, issues and notes in their own sections, with the steps followed, the discoveries made, and the screenshots and logs that show how each problem was found. A tool can do some of this: Azure Test Plans' Test & Feedback extension files bugs from the session, keeps an action log of the steps that led to an issue, searches for existing bugs with a similar title as a new one is filed, and exports a session report; Rapid Reporter and Session Tester take notes on the fly.
8. Write each finding: a short summary title; where it was seen; what was observed; what was expected instead, unless that is common knowledge; why the behaviour is a problem, where that is not obvious; the steps and data, where they are not obvious; the test object, its version and the environment; and whether it was retried and how often it happened. One problem per finding. If a puzzling bug resists about ten minutes of investigation, check in with a developer.
9. Debrief. Session-based test management's PROOF agenda asks about the Past (what happened), Results (what was achieved), Obstacles (what got in the way), Outlook (what still needs to be done) and Feelings (how the tester feels about it). The debrief is also where the next charters are set: a charter too large to finish is narrowed or given more sessions.
10. Report the session, found problems or not: what was covered and how, what was not tested, how good the testing was, and why the coverage was good enough. A session that found nothing says so as the product's status. A problem found can go on to become an automated test.

## Examples

This section is informative; the team settings, charter, finding and report below are illustrations, not a required format.

One team's settings of the two slots, which the charter below follows:

```text
charter-optional-fields: scope, focus areas in priority order, out of scope, planned duration
session-time-box-length: 60 to 120 minutes
```

A charter:

```text
Explore the checkout flow
With saved payment methods, a slow network profile and a second browser tab
To discover how the order total and payment state hold up when the cart changes mid-checkout

Scope: cart review, payment entry and order confirmation
Focus, in priority order: 1. order total  2. payment retries  3. confirmation page
Out of scope: account settings, promotional banners
Planned duration: 60 minutes (the time the team is prepared to spend, not an estimate)
```

A finding:

```text
Title: Confirmation page shows the old total after the cart changes in another tab
Where: /checkout/confirmation
Observed: after removing an item in a second tab and returning, the confirmation page showed
  the old total (3 items, 42.00); the receipt email showed the new total (2 items, 30.00).
Expected: the confirmation page shows the current cart total, 2 items, 30.00.
Oracle: the confirmation page and the receipt disagree for the same order.
Steps: 1. add three items to the cart  2. open the cart in a second tab and remove one item
  3. return to the first tab and confirm the order
Evidence: screenshot of the confirmation page and the receipt email.
Environment: build 2.14.0, Firefox 133 on macOS 15
Repeatability: retried four times with the same steps; reproduced three times (occasionally).
Other sightings: seen once before in the previous session on build 2.13.2; the failed retry
  was the only one in which the second tab was closed before confirming.
```

A session report with no problems found:

```text
Result: no problems found.
Covered: cart review and payment entry with saved cards and a slow network profile,
  operated in two browser tabs; observed the totals, the network log and the receipt emails.
Not covered: the confirmation page on mobile browsers (no device available this session).
How good: the order total, the highest-priority focus area, was checked on every path
  the charter names.
Why enough: every path the charter names was run; the one gap is a device, not a path.
Time: 50 minutes on charter, 10 on opportunity (the order-history page linked from the confirmation).
New charter noted: explore the order-history page for orders whose cart changed mid-checkout.
```

## What a reviewer looks for

This section is informative; the two bars below hold the checklist, and this part covers the calls that take judgement.

- **Charters:** look for a charter that has turned into a list of tests, or whose target is so broad nobody could say when it was explored; compare each charter's further contents with the team's `charter-optional-fields`.
- **Sessions:** look for a session with no time box set beforehand, a length outside the team's `session-time-box-length` whenever the team has set that slot, no debrief, or a debrief that set no next charters.
- **Off-charter work:** an important off-charter problem pursued during the session is allowed; look for whether its time is reported as opportunity, and whether tempting areas left alone were noted as later charters.
- **Findings:** look for findings resting on a document or an opinion rather than an observation, speculation written as observation, an expected result that is common knowledge, a missing oracle where the problem is not obvious, several problems in one finding, and steps, where they are not obvious, too thin for someone else to reproduce.
- **Session reports:** look for whether every session report, clean or not, states what was covered, how, what was not tested and why it was enough, and whether a clean session says so plainly rather than being returned as a silent empty result; a report that lists what was found but not what was left uncovered falls short.

## A complete review must establish

- Each SHOULD and SHOULD NOT rule is kept or its departure is stated: `look-for-what-specs-cannot-anticipate`, `treat-documentation-as-unconfirmed`, `exploration-designs-runs-and-learns-together`, `charter-states-target-resources-and-information-sought`, `charter-gives-direction-not-tests`, `charter-target-is-finishable`, `split-large-areas-into-focused-charters`, `charters-framed-with-stakeholders`, `charter-set-kept-open`, `session-is-time-boxed`, `session-is-debriefed`, `debrief-sets-next-charters`, `session-sheet-keeps-bugs-issues-and-notes`, `session-notes-support-reproduction`, `off-charter-work-logged-as-opportunity`, `off-charter-ideas-become-new-charters`, `finding-has-summary-title`, `report-anomaly-where-what-expected-repeatable`, `finding-gives-steps-to-reproduce`, `finding-records-environment`, `repeatability-states-retry`, `occasional-finding-carries-more-information`, `one-problem-per-finding`, `finding-is-observed-not-inferred`, `finding-states-its-oracle`, `no-vacuous-expected-result`, `clean-session-reports-coverage-and-gaps`, `no-anomalies-said-plainly`.
- Each rule that names a slot was checked against the team's setting of it: `charter-may-carry-optional-contents` against `charter-optional-fields`, and `session-length-within-team-range` against `session-time-box-length`.
- Each MAY rule is noted where it was used: `use-product-element-heuristics-and-tours`, `charter-may-carry-optional-contents`, `session-length-within-team-range`, `abort-a-session-that-gets-nowhere`, `dispatch-sessions-as-todo-charters`, `session-sheet-records-steps-and-discoveries`, `record-sessions-with-a-session-tool`, `divert-to-important-off-charter-problem`, `oracle-strength-may-be-stated`, `check-for-duplicate-before-filing`, `time-box-puzzling-bug-investigation`, `finding-can-become-automated-test`.

## A build must establish

- `look-for-what-specs-cannot-anticipate`: the session targets what the specification and scripted tests do not cover.
- `treat-documentation-as-unconfirmed`: each claim documentation makes about the product was challenged against the product before it was relied on.
- `exploration-designs-runs-and-learns-together`: tests were designed during the session from what earlier tests showed, not run from a fixed list.
- `use-product-element-heuristics-and-tours`: where used, the coverage model or tour that chose the coverage is named.
- `charter-states-target-resources-and-information-sought`: each charter states its target, resources and information sought.
- `charter-may-carry-optional-contents`: where used, each further content of a charter is one the team's `charter-optional-fields` lists.
- `charter-gives-direction-not-tests`: no charter lists the individual tests or test actions to run.
- `charter-target-is-finishable`: each charter has a target focused enough that the tester can tell when it has been explored.
- `split-large-areas-into-focused-charters`: each area too large for one charter is covered by several focused charters.
- `charters-framed-with-stakeholders`: each charter traces to a question raised with the stakeholders who act on the results.
- `charter-set-kept-open`: the set of charters is open to additions from anyone.
- `session-is-time-boxed`: each session ran as one uninterrupted block toward a stated goal, within a time box set beforehand.
- `session-length-within-team-range`: where used, each time box is a length within the team's `session-time-box-length`.
- `abort-a-session-that-gets-nowhere`: where used, each aborted session is recorded as aborted and replaced by a different session.
- `session-is-debriefed`: each session has a debrief covering past, results, obstacles, outlook and feelings.
- `debrief-sets-next-charters`: each debrief records the charters for the next sessions, with any charter too large to finish narrowed or given more sessions.
- `dispatch-sessions-as-todo-charters`: where used, each to-do session sheet carries a charter and blank other sections.
- `session-sheet-keeps-bugs-issues-and-notes`: each session's record keeps bugs, issues and notes in separate sections.
- `session-sheet-records-steps-and-discoveries`: where used, the session sheet lists the steps followed and the discoveries made.
- `session-notes-support-reproduction`: each session's notes, screenshots and logs show how each problem was found.
- `record-sessions-with-a-session-tool`: where used, the tool's filed bugs, action logs, notes or session report are kept with the session.
- `off-charter-work-logged-as-opportunity`: each session's record splits its time into on charter and on opportunity.
- `divert-to-important-off-charter-problem`: where used, each off-charter problem pursued is recorded with its time counted as opportunity.
- `off-charter-ideas-become-new-charters`: each tempting off-charter area and each idea for further testing is noted as a later charter.
- `finding-has-summary-title`: each finding has a short summary title.
- `report-anomaly-where-what-expected-repeatable`: each finding records where it was seen, what was observed, how repeatable it was, and what was expected unless that is common knowledge.
- `finding-gives-steps-to-reproduce`: each finding whose steps are not obvious gives steps detailed enough for someone else to reproduce it, with any logs, screenshots or recordings.
- `finding-records-environment`: each finding identifies the test object, its version and its environment.
- `repeatability-states-retry`: each finding states whether reproduction was tried and with what steps.
- `occasional-finding-carries-more-information`: each occasional finding carries information beyond its steps, such as other sightings and how often it appeared.
- `one-problem-per-finding`: no finding reports more than one problem.
- `finding-is-observed-not-inferred`: each finding rests on observed behaviour, with inference and speculation kept apart and no finding resting on opinion or documentation alone.
- `finding-states-its-oracle`: each finding whose problem is not obvious names its oracle.
- `no-vacuous-expected-result`: no finding carries a vacuous or common-knowledge expected result.
- `oracle-strength-may-be-stated`: where used, each stated oracle strength is given beside its oracle.
- `check-for-duplicate-before-filing`: where used, the existing bugs were searched for one with a similar title, or the bug was otherwise checked as not already reported, before it was filed.
- `time-box-puzzling-bug-investigation`: where used, a puzzling bug was investigated for no more than about ten minutes before it was taken to a developer.
- `clean-session-reports-coverage-and-gaps`: each session report states what was covered and how, what was not tested, how good the testing was, and why that was good enough.
- `no-anomalies-said-plainly`: each session that found no problem says so explicitly.
- `finding-can-become-automated-test`: where used, each automated test made from a finding names the finding.

## Rationale

This section is informative.

**What exploration is for.** ISO/IEC/IEEE 29119-1 and the ISTQB Foundation syllabus define exploratory testing as testing whose tests are designed, run and evaluated together while the tester learns, and place it beside the formal techniques, hunting for hidden properties they miss. The ISTQB Test Analyst syllabus lists the scenario, boundary and workflow issues it finds, GOV.UK the subtle bugs targeted testing misses, and Kaner warns that a script misses the same things every time. That is why a session aims at what the specification does not anticipate and designs its next test from its last one. Bolton's advice to treat what documentation says as rumour until the product has been engaged, and the Heuristic Test Strategy Model's "challenge every claim", ground the documentation rule and keep each finding in the product rather than in a document.

**Charters.** Hendrickson's template, quoted through Lyndsay because the book extract holds it only as an image, gives the target, resources and information sought; session-based test management charters each session with a mission and its areas. Hendrickson's warnings against charters too specific or too broad, her advice to split a big target and to frame charters with stakeholders, and Lyndsay's view that a set of charters is always incomplete give the sizing and framing rules. The further contents a charter can carry are listed permissively everywhere: the Agile Tester syllabus says a charter "may include" its actor, setup, priority and activities, the Test Analyst syllabus that it "may also identify" focus, scope and resources, GOV.UK that it "can" outline its mission scope and environment, and Lyndsay that a planned duration is "often" given. No source fixes which of them a charter carries, so that list is the team's `charter-optional-fields`, and the earlier rule asking every charter to state its scope, duration, ranked focus and exclusions is folded into that one optional rule. Lyndsay treats a charter's duration as a budget rather than an estimate, the time the team is prepared to spend. Whittaker's advice to concentrate testing on the landmark features that draw users is tour advice, not a charter requirement, so it backs the landmark tour rather than a ranking of a charter's focus areas.

**Sessions.** Session-based test management, as Jonathan Bach first published it, defines a session as an uninterrupted block of reviewable, chartered effort, debriefs every session against the PROOF agenda, and keeps bugs, issues and notes apart on the session sheet; dropping debriefs led his team to poor session sheets and meaningless metrics. The ISTQB Foundation syllabus states the same time box, charter and debrief independently, and the Test Analyst syllabus has the debrief set the next charters. The abort rule rests on session-based test management's standing order to abort a session that gets nowhere and do a different one. Session-based test management, as first published, used sessions of about ninety minutes, loosely timed; Lyndsay reports 10 to 120 minutes, and the Agile Tester syllabus 60 to 120 minutes. No study backs any of the three lengths: ninety minutes is one team's practice, 10 to 120 minutes is one practitioner's range and 60 to 120 minutes is one syllabus's, so the length is the team's `session-time-box-length` and the rule naming it is a MAY. Every source bounds a session by time; none sets a step count or confines a session to one site origin, so the earlier rules on those return to the team that wrote them as its own policy.

**Off-charter work.** Session-based test management encourages a tester to divert to an off-charter problem that looks important and has the time logged as opportunity, which replaces the earlier rule that kept findings inside the charter; Hendrickson turns a mere temptation to wander into a new charter.

**Findings.** The finding rules follow the bug-report guidance of ISTQB (title, expected and actual results, the test object and environment, the steps that found the anomaly with logs and recordings, enough information to reproduce and resolve it), Mozilla (observed and expected result, reproducibility at will, occasionally or not at all, facts apart from speculation, steps as the most important part), Apple (detailed steps, one issue per report, key details such as platform and version), Android (steps to reproduce; "it isn't working" needs more information), Microsoft's Test & Feedback extension (the action log that reproduces an issue), and the Rapid Software Testing guide and Bolton's Problem-Example-Oracle checklist (direct observation, the oracle unless obvious, the environment, whether and how the problem was reproduced, one problem per report). The Rapid Software Testing guide names a common-knowledge expectation as pedantic reporting and asks that a vacuous expected result never be written, which is why the oracle is stated unless the problem is obvious, the expected result is left out where it is common knowledge, and a vacuous expected result is avoided; this replaces the earlier rule that failed any finding missing its expectation. The ISTQB Test Analyst statement that expected results are noted down when steps are captured by capture/playback was refuted by the second check, so no rule rests on it; the session-tool rule cites only the separate, confirmed statement that a capture/playback tool records the steps taken. The Rapid Software Testing guide's ten-minute heuristic and Azure Test Plans' duplicate search are a single heuristic and a single tool feature, so both are MAY; GOV.UK's automated-test advice is a single source, so that rule is MAY too.

**Reporting a session.** The reporting rules come from Bolton's stories, one of the product and its status and one of the testing, the testing story covering how the product was configured, operated and observed, what was not tested and why the work was good enough. His account asks a report to say what was covered and, more importantly, what was not, and how good the testing was, and counts good news as part of a well-rounded report; the PROOF debrief asks for results whatever they were. No source makes it a failure for a clean session to keep observations that are not bugs, which session-based test management's free-form notes hold, so the earlier rule that did is folded into the coverage rule.

**Strength and gaps.** The research weighs this topic against a how-to bar, low to medium, holds metric claims such as session length to the Statistical bar, and holds its recommendations at SHOULD. Each claim comes from one publisher's text, but many rules gather several publishers: the steps-to-reproduce rule draws on ISTQB, Mozilla, Apple, Android, the Rapid Software Testing guide and Microsoft, and the time-box rule on ISTQB, session-based test management and GOV.UK. Some rest on one publisher alone: the opportunity-time and to-do-sheet rules on session-based test management, the finishable-target, splitting and stakeholder rules on Hendrickson, and the vacuous-expectation rule on the Rapid Software Testing guide; the new-charter rule adds GOV.UK to Hendrickson, and the documentation rule adds the Heuristic Test Strategy Model to Bolton. They stay recommendations because the sources give them as reporting or method guidance, which a team may depart from where it states why, for example a session with no stakeholders to frame its charter. So the rules stand at SHOULD where several sources agree or one gives a clear recommendation, and at MAY where the source's own wording is permissive or the practice is one team's or one tool's. ISO/IEC/IEEE 29119-1 was read only in its public preview, and the ISTQB Test Analyst v4.0 syllabus could not be downloaded, so v3.1.2 was read instead. Apple, Android and Mozilla publish bug-reporting guidance but nothing on exploratory testing as such.

## References

This section is informative; every reference below is informative, and none is normative.

- ISO/IEC JTC 1/SC 7 and IEEE, *ISO/IEC/IEEE 29119-1:2021 Software and systems engineering, Software testing, Part 1: General concepts* (public preview): https://cdn.standards.iteh.ai/samples/81291/2e08edad03eb48e882e398015d0120fa/ISO-IEC-IEEE-PRF-29119-1.pdf
- ISTQB, *Certified Tester Foundation Level Syllabus v4.0.1*: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
- ISTQB, *Certified Tester Foundation Level Extension Syllabus Agile Tester, Version 2014*: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB-CTFL-AT_Syllabus_v1.0.pdf
- ISTQB, *Certified Tester Advanced Level Test Analyst Syllabus v3.1.2*: https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTAL-TA_Syllabus_v3.1.2.pdf
- Jonathan Bach, *Session-Based Test Management*: https://www.ida.liu.se/~TDDD04/labs/2019/exploratory_testing/stqe-sbtm.pdf
- Elisabeth Hendrickson, *Explore It!* (extract: Charters): https://media.pragprog.com/titles/ehxta/charters.pdf
- James Lyndsay, *Shaping Testing With Charters*: https://www.workroom-productions.com/shaping-testing-with-charters/
- Association for Software Testing, *Chartering*: https://whose.associationforsoftwaretesting.org/docs/communication/chartering/
- Government Digital Service, *Exploratory testing* (GOV.UK Service Manual): https://www.gov.uk/service-manual/technology/exploratory-testing
- Cem Kaner, *A Tutorial in Exploratory Testing*: http://kaner.com/pdfs/QAIExploring.pdf
- James Bach and Michael Bolton, *Exploratory Testing 3.0*: https://www.satisfice.com/blog/archives/1509
- James Bach, *Heuristic Test Strategy Model v6.0*: https://www.developsense.com/resource/htsm.pdf
- Michael Bolton, *How Models Change*: https://developsense.com/?p=1773
- James Whittaker, *Tour of the month: the landmark tour*: https://learn.microsoft.com/en-us/archive/blogs/james_whittaker/tour-of-the-month-the-landmark-tour
- Microsoft, *Install the Test & Feedback extension* and *Exploratory testing with the Test & Feedback extension in Connected mode*: https://learn.microsoft.com/en-us/azure/devops/test/perform-exploratory-tests, https://learn.microsoft.com/en-us/azure/devops/test/connected-mode-exploratory-testing
- Michael Bolton, *What Exploratory Testing Is Not (Part 5): Undocumented Testing*: https://developsense.com/blog/2011/12/what-exploratory-testing-is-not-part-5-undocumented-testing
- Mozilla, *Bug Writing Guidelines*: https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html
- Apple, *Feedback Assistant*: https://developer.apple.com/bug-reporting/
- Android Open Source Project, *Report and track bugs*: https://source.android.com/docs/setup/contribute/report-bugs
- James Bach and Michael Bolton, *Rapid Software Testing Guide to Making Good Bug Reports v.1.6*: https://www.satisfice.com/download/rapid-testing-guide-to-making-good-bug-reports
- Michael Bolton, *Problem, Example, Oracle: A Quick Checklist for Bug Reports*: https://developsense.com/?p=11835
- Michael Bolton, *Test Framing* (STAREast 2011 presentation): https://developsense.com/presentations/2011-05-STAREast-TestFraming.pdf
- Michael Bolton, *How is the testing going?*: https://developsense.com/?p=7079

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: exploratory-testing-charters, researched and written roled; every rule cites its research |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
