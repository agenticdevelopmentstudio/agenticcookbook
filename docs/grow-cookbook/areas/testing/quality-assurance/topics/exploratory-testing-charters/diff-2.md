--- draft-1.md
+++ draft.md
@@ -55,7 +55,7 @@
 
 # Exploratory Testing Charters
 
-Give every exploratory session a charter that names the target it explores, the resources it brings and the information it seeks, and that gives direction without listing tests. Run the session as one uninterrupted, time-boxed block, keep its record with bugs, issues and notes apart and enough notes to reproduce what it found, and debrief it to set the next charters. Report each finding from what was observed in the product: a summary title, where it was seen, what was observed and expected, the steps, the environment, why it is a problem unless obvious, and how repeatable it was; and report what each session covered and left untested, also when it found nothing.
+Give every exploratory session a charter that names the target it explores, the resources it brings and the information it seeks, and that gives direction without listing tests. Run the session as one uninterrupted, time-boxed block, keep its record with bugs, issues and notes apart and enough notes to reproduce what it found, and debrief it to set the next charters. Report each finding from what was observed in the product: a summary title, where it was seen, what was observed and expected, the steps unless obvious, the environment, why it is a problem unless obvious, and how repeatable it was; and report what each session covered and left untested, also when it found nothing.
 
 Following this guideline means keeping each SHOULD and SHOULD NOT rule in `## Rules` or stating why a session or a finding departs from it, and noting each MAY rule where it is used; the guideline holds no MUST rule. `## Rules` is the normative part, and `## Slots` declares the team settings two of its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.
 
@@ -103,7 +103,7 @@
 
 - **finding-has-summary-title**: Each finding SHOULD carry a title that summarises the problem in short (claim: pg-ctfl-defect-report-title)
 - **report-anomaly-where-what-expected-repeatable**: Each finding SHOULD record where in the product it was seen, what was observed, whether it reproduced at will, occasionally or not at all, and what was expected instead, except where that expectation is common knowledge such as that the product does not crash (claims: pg-ctfl-defect-report-expected-actual, pg-ctfl-defect-report-environment, pg-mozilla-facts-vs-speculation, pg-mozilla-at-will, pg-apple-expected, pg-iso-incident-report, bp-rst-indicate-oracles, bp-rst-pedantic)
-- **finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings of the actual behaviour (claims: pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence)
+- **finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem, unless they are obvious, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings of the actual behaviour (claims: pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence)
 - **finding-records-environment**: A finding SHOULD identify the test object and its version, and the environment it was tested in, such as the hardware, operating system and browser (claims: pg-ctfl-defect-report-environment, bp-rst-environment, pg-apple-version)
 - **repeatability-states-retry**: A finding SHOULD state whether reproduction was tried before it was reported, and with what steps (claims: pg-mozilla-at-will, bp-rst-already-reported)
 - **occasional-finding-carries-more-information**: A finding that reproduces only occasionally SHOULD carry more information than its steps, such as the other times it was seen (claims: pg-mozilla-occasional-more-info, bp-rst-seen-more-than-once)
@@ -140,7 +140,7 @@
 5. Set the time box. Pick a length within the team's `session-time-box-length`, and run the session without email, meetings or calls.
 6. Run the session. Design each next test from what the last ones showed, and challenge what the documentation claims against the product. When a problem off the charter looks important, it is fine to pursue it, and the time spent there is opportunity time; when an area merely tempts, it goes on the list as a later charter. If the session gets nowhere, abort it and run a different one.
 7. Keep the record as you go: the charter, then bugs, issues and notes in their own sections, with the steps followed, the discoveries made, and the screenshots and logs that show how each problem was found. A tool can do some of this: Azure Test Plans' Test & Feedback extension files bugs from the session, keeps an action log of the steps that led to an issue, searches for existing bugs with a similar title as a new one is filed, and exports a session report; Rapid Reporter and Session Tester take notes on the fly.
-8. Write each finding: a short summary title; where it was seen; what was observed; what was expected instead, unless that is common knowledge; why the behaviour is a problem, where that is not obvious; the steps and data; the test object, its version and the environment; and whether it was retried and how often it happened. One problem per finding. If a puzzling bug resists about ten minutes of investigation, check in with a developer.
+8. Write each finding: a short summary title; where it was seen; what was observed; what was expected instead, unless that is common knowledge; why the behaviour is a problem, where that is not obvious; the steps and data, where they are not obvious; the test object, its version and the environment; and whether it was retried and how often it happened. One problem per finding. If a puzzling bug resists about ten minutes of investigation, check in with a developer.
 9. Debrief. Session-based test management's PROOF agenda asks about the Past (what happened), Results (what was achieved), Obstacles (what got in the way), Outlook (what still needs to be done) and Feelings (how the tester feels about it). The debrief is also where the next charters are set: a charter too large to finish is narrowed or given more sessions.
 10. Report the session, found problems or not: what was covered and how, what was not covered, and how good the testing was. A session that found nothing says so as the product's status. A problem found can go on to become an automated test.
 
@@ -206,7 +206,7 @@
 - **Charters:** look for a charter that has turned into a list of tests, or whose target is so broad nobody could say when it was explored; compare each charter's further contents with the team's `charter-optional-fields`.
 - **Sessions:** look for a session with no time box set beforehand, a length outside the team's `session-time-box-length`, no debrief, or a debrief that set no next charters.
 - **Off-charter work:** an important off-charter problem pursued during the session is allowed; look for whether its time is reported as opportunity, and whether tempting areas left alone were noted as later charters.
-- **Findings:** look for findings resting on a document or an opinion rather than an observation, speculation written as observation, an expected result that is common knowledge, a missing oracle where the problem is not obvious, several problems in one finding, and steps too thin for someone else to reproduce.
+- **Findings:** look for findings resting on a document or an opinion rather than an observation, speculation written as observation, an expected result that is common knowledge, a missing oracle where the problem is not obvious, several problems in one finding, and steps, where they are not obvious, too thin for someone else to reproduce.
 - **Session reports:** look for a report that lists what was found but not what was left uncovered, and for a session that found nothing and returned an empty result instead of saying so.
 
 ## A complete review must establish
@@ -243,7 +243,7 @@
 - `off-charter-ideas-become-new-charters`: each tempting off-charter area and each idea for further testing is noted as a later charter.
 - `finding-has-summary-title`: each finding has a short summary title.
 - `report-anomaly-where-what-expected-repeatable`: each finding records where it was seen, what was observed, how repeatable it was, and what was expected unless that is common knowledge.
-- `finding-gives-steps-to-reproduce`: each finding gives steps detailed enough for someone else to reproduce it, with any logs, screenshots or recordings.
+- `finding-gives-steps-to-reproduce`: each finding whose steps are not obvious gives steps detailed enough for someone else to reproduce it, with any logs, screenshots or recordings.
 - `finding-records-environment`: each finding identifies the test object, its version and its environment.
 - `repeatability-states-retry`: each finding states whether reproduction was tried and with what steps.
 - `occasional-finding-carries-more-information`: each occasional finding carries information beyond its steps, such as other sightings.
