# Routing: exploratory-testing-charters

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **charter-names-scope-cap-focus-and-exclusions** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A charter may also identify where to focus, what is in and out of scope, and the resources committed. (ISTQB; claim `pg-ta-charter-focus-scope`)
  - from: A planned session duration is the time the team is prepared to spend, not an estimate. (Workroom Productions; claim `ks-lyndsay-duration-time-prepared`)
  - from: A charter may carry a priority from its user story or risk level. (ISTQB; claim `pg-at-charter-priority`)
  - from: Landmark features that draw users deserve concentrated testing. (Microsoft Learn (archived blog); claim `ks-whittaker-landmark-concentrate`)
  - from: A charter can name the parts of the system the session looks at, its mission scope. (GOV.UK Service Manual; claim `bp-gov-charter-mission-scope`)
- **findings-stay-inside-charter** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Testers are encouraged to leave the charter for an off-charter problem that looks important. (Software Testing & Quality Engineering (STQE) magazine; claim `ks-sbtm-divert-off-charter`)
  - from: Testers report time on charter apart from time on opportunity, testing that does not fit the charter. (Software Testing & Quality Engineering (STQE) magazine; claim `ks-sbtm-on-charter-opportunity`)
- **anomaly-carries-all-four-parts** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A defect report holds expected and actual results. (ISTQB; claim `pg-ctfl-defect-report-expected-actual`)
  - from: A report says why the behaviour is a bug, its oracle, unless that is obvious, and avoids silly expectations. (Satisfice, Inc.; claim `bp-rst-indicate-oracles`)
  - from: Stating common knowledge as the expectation, such as that the product should not crash, is pedantic reporting. (Satisfice, Inc.; claim `bp-rst-pedantic`)
  - from: A report gives steps to reproduce when they are not obvious. (Satisfice, Inc.; claim `bp-rst-steps-if-not-obvious`)
  - from: When steps are recorded by capture/playback, the expected results must be noted down. (ISTQB; claim `pg-ta-expected-results-noted`)
- **clean-pass-reports-coverage** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A session sheet separates bugs, issues and free-form notes. (Software Testing & Quality Engineering (STQE) magazine; claim `ks-sbtm-bugs-issues-notes`)
  - from: Good news about the product figures in a well-rounded report. (DevelopSense; claim `ev-going-good-news`)
  - from: A report states what was covered and, more importantly, what was not. (DevelopSense; claim `ev-going-coverage`)

## Leave out

- **session-has-hard-step-cap** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "This MUST hold: Hard cap: 25 browser steps per pass."
- **stay-on-charter-origin** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "This MUST hold: Stay on the site's own origin."

## Slots

- **charter-may-carry-optional-contents** (slot `charter-optional-fields`): declare `charter-optional-fields` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The Agile Tester syllabus lists information a charter may include. (ISTQB; claim `pg-at-charter-may-include`)
  - from: A charter may name its actor, the intended user. (ISTQB; claim `pg-at-charter-actor`)
  - from: A charter may name the setup needed before execution starts. (ISTQB; claim `pg-at-charter-setup`)
  - from: A charter may carry a priority from its user story or risk level. (ISTQB; claim `pg-at-charter-priority`)
  - from: A charter may list ideas of what the actor may do. (ISTQB; claim `pg-at-charter-activities`)
  - from: A charter can name the test environment. (GOV.UK Service Manual; claim `bp-gov-charter-environment`)
  - from: A charter may also identify where to focus, what is in and out of scope, and the resources committed. (ISTQB; claim `pg-ta-charter-focus-scope`)
  - the old value, which returns as the team's setting: "A charter MAY also carry exit criteria, test ideas or techniques, entry criteria, the test environment, and limitations stating what the product must never do."
- **session-length-within-reported-range** (slot `session-time-box-length`): declare `session-time-box-length` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: A session is typically 10 to 120 minutes long. (Workroom Productions; claim `ks-lyndsay-session-10-120`)
  - from: A session is an uninterrupted period that could last 60 to 120 minutes. (ISTQB; claim `pg-at-session-60-120`)
  - from: Sessions last about ninety minutes, timed loosely, with short sessions near 45 minutes and long ones near two hours. (Software Testing & Quality Engineering (STQE) magazine; claim `ks-sbtm-session-length`)
  - the old value, which returns as the team's setting: "A team MAY set a session's time box anywhere from about 10 to about 120 minutes, the range practitioners report."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
