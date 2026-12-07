# Write brief: exploratory-testing-charters

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- look-for-what-specs-cannot-anticipate: supported (claims: pg-iso-hidden-properties, pg-ctfl-create-tests-untested-areas, pg-ta-typical-defects, bp-gov-subtle-bugs, ev-kaner-script-misses, ev-ast-issues-not-from-rerun, ev-htsm-cover-what-matters, pg-ctfl-complements)
- treat-documentation-as-unconfirmed: supported (claims: ev-bolton-docs-rumour, ks-htsm-challenge-claims)
- exploration-designs-runs-and-learns-together: supported (claims: pg-ctfl-simultaneous, pg-at-results-guide-next-test, pg-iso-et-definition, pg-ta-adjust-goals, ev-et3-definition, ev-kaner-early-design)
- use-product-element-heuristics-and-tours: supported (claims: ks-htsm-patterns, ks-htsm-product-elements, ks-htsm-time, ks-bolton-sfdipot, ks-bolton-model-not-template, ks-whittaker-landmark-concentrate, ks-whittaker-scramble, pg-iso-tours)
- charter-states-target-resources-and-information-sought: supported (claims: ks-lyndsay-target, ks-lyndsay-resources, ks-lyndsay-information, bp-ast-charter-definition, ks-sbtm-chartered-mission)
- charter-names-scope-cap-focus-and-exclusions: contradicted (claims: charter-names-scope-cap-focus-and-exclusions-prior, pg-ta-charter-focus-scope, ks-lyndsay-duration-time-prepared, pg-at-charter-priority, ks-whittaker-landmark-concentrate, bp-gov-charter-mission-scope)
- charter-may-carry-optional-contents: slot (claims: charter-may-carry-optional-contents-prior, pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities, bp-gov-charter-environment, pg-ta-charter-focus-scope)
- charter-gives-direction-not-tests: supported (claims: ks-hend-direction-not-tests, ks-hend-too-specific, ks-hend-prompt, bp-gov-charter-mission-not-prescriptive)
- charter-target-is-finishable: supported (claims: ks-hend-target-too-big)
- split-large-areas-into-focused-charters: supported (claims: ks-hend-multiple-charters)
- charters-framed-with-stakeholders: supported (claims: ks-hend-stakeholders, ks-hend-actionable-information)
- charter-set-kept-open: supported (claims: ks-lyndsay-charters-incomplete, ks-lyndsay-anyone-adds, ks-hend-ongoing)
- session-is-time-boxed: supported (claims: ks-sbtm-session-defined, ks-sbtm-uninterrupted, pg-ctfl-session-time-box, pg-ta-charters-and-timeboxing, bp-gov-timebox-focus, bp-gov-goal-each-session)
- session-length-within-reported-range: slot (claims: session-length-within-reported-range-prior, ks-lyndsay-session-10-120, pg-at-session-60-120, ks-sbtm-session-length)
- session-has-hard-step-cap: unsupported (claims: session-has-hard-step-cap-prior, pg-ta-charters-and-timeboxing, ks-lyndsay-duration-time-prepared)
- stay-on-charter-origin: unsupported (claims: stay-on-charter-origin-prior, pg-ta-charter-focus-scope)
- abort-a-session-that-gets-nowhere: supported (claims: ks-sbtm-abort)
- session-is-debriefed: supported (claims: ks-sbtm-debrief, ks-sbtm-proof, pg-ctfl-session-time-box, ev-sbtm-debrief-dropped)
- dispatch-sessions-as-todo-charters: supported (claims: ks-sbtm-todo-sheets)
- session-sheet-keeps-bugs-issues-and-notes: supported (claims: ks-sbtm-bugs-issues-notes, bp-gov-issues-list)
- session-sheet-records-steps-and-discoveries: supported (claims: pg-ctfl-session-sheets)
- record-sessions-with-a-session-tool: supported (claims: ks-azure-action-log, ks-azure-export-session-report, ks-session-note-tools, pg-ta-capture-playback)
- off-charter-work-logged-as-opportunity: supported (claims: ks-sbtm-on-charter-opportunity)
- off-charter-ideas-become-new-charters: supported (claims: ks-hend-temptations-new-charters, bp-gov-ideas-further-testing)
- findings-stay-inside-charter: contradicted (claims: findings-stay-inside-charter-prior, ks-sbtm-divert-off-charter, ks-sbtm-on-charter-opportunity)
- report-anomaly-where-what-expected-repeatable: supported (claims: pg-ctfl-defect-report-expected-actual, pg-ctfl-defect-report-environment, pg-mozilla-facts-vs-speculation, pg-mozilla-at-will, pg-apple-expected, pg-iso-incident-report)
- anomaly-carries-all-four-parts: contradicted (claims: anomaly-carries-all-four-parts-prior, pg-ctfl-defect-report-expected-actual, bp-rst-indicate-oracles, bp-rst-pedantic, bp-rst-steps-if-not-obvious, pg-ta-expected-results-noted)
- finding-gives-steps-to-reproduce: supported (claims: pg-ctfl-defect-report-reproduction, pg-apple-steps, pg-android-steps, pg-mozilla-steps-most-important, bp-rst-steps-if-not-obvious, bp-rst-not-enough-info, pg-apple-screenshot, pg-at-actual-behavior-evidence)
- finding-records-environment: supported (claims: pg-ctfl-defect-report-environment, bp-rst-environment, pg-apple-version)
- repeatability-states-retry: supported (claims: pg-mozilla-at-will, bp-rst-already-reported)
- occasional-finding-carries-more-information: supported (claims: pg-mozilla-occasional-more-info, bp-rst-seen-more-than-once)
- one-problem-per-finding: supported (claims: bp-rst-one-problem, bp-rst-break-it-out, pg-apple-one-issue, pg-mozilla-separate-bugs)
- finding-is-observed-not-inferred: supported (claims: bp-rst-direct-observation, bp-rst-unsupported-opinion, pg-mozilla-facts-vs-speculation, bp-pea-example, ev-bolton-docs-rumour)
- finding-states-its-oracle: supported (claims: bp-rst-indicate-oracles, bp-rst-oracle-defined, bp-pea-oracle, pg-iso-expected-result)
- no-vacuous-expected-result: supported (claims: bp-rst-no-vacuous-expected, bp-rst-pedantic)
- oracle-strength-may-be-stated: supported (claims: bp-rst-oracle-strength, bp-pea-oracle-strength)
- check-for-duplicate-before-filing: supported (claims: ks-azure-duplicate-search, bp-rst-already-reported)
- time-box-puzzling-bug-investigation: supported (claims: bp-rst-ten-minute)
- clean-session-reports-coverage-and-gaps: supported (claims: ev-framing-tell-story, ev-going-configured-operated, ev-going-coverage, ev-going-how-good, pg-at-test-coverage-record)
- no-anomalies-said-plainly: supported (claims: ev-going-product-story, ev-going-good-news, ks-sbtm-proof)
- clean-pass-reports-coverage: contradicted (claims: clean-pass-reports-coverage-prior, ks-sbtm-bugs-issues-notes, ev-going-good-news, ev-going-coverage)
- charter-may-name-actor-purpose-setup-priority-and-references: new (claims: pg-at-charter-may-include, pg-at-charter-actor, pg-at-charter-setup, pg-at-charter-priority, pg-at-charter-activities, ks-sbtm-charter-mission-areas)
- debrief-sets-next-charters: new (claims: pg-ta-debrief-next-charters, ks-sbtm-reduce-scope-or-more-sessions)
- session-notes-support-reproduction: new (claims: pg-ta-notes-reproducibility, pg-at-document-process, bp-gov-document-evidence, ev-bolton-not-undocumented, ev-bolton-least-expensive-docs)
- finding-has-summary-title: new (claims: pg-ctfl-defect-report-title, pg-apple-version)
- finding-can-become-automated-test: new (claims: bp-gov-automated-tests)

Second-check corrections, refuted (criteria 3 applies to these claims):
- pg-ta-expected-results-noted: refuted (quote-found yes, supports-claim no); trust 76 -> 36; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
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

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, rule `finding-gives-steps-to-reproduce`: the rule cites `bp-rst-steps-if-not-obvious` ("A report gives steps to reproduce when they are not obvious") but requires steps from every finding with no condition, so it does not follow from that claim at the strength it states. The routing names this claim for the replacement of the contradicted `anomaly-carries-all-four-parts`, and research.md gives "steps only if those steps are not obvious" as one reason that rule was contradicted. Its sibling rules keep their carve-outs: `finding-states-its-oracle` has "unless the problem is obvious" and `report-anomaly-where-what-expected-repeatable` has "except where that expectation is common knowledge". This is the only rule that drops the condition of a claim it cites. The matching lines repeat the unconditional wording: the `a-build-must-establish.md` line for `finding-gives-steps-to-reproduce`, step 8 of `running-a-chartered-session.md` ("the steps and data"), and the `what-a-reviewer-looks-for.md` Findings bullet ("steps too thin for someone else to reproduce"). Fix: add the carve-out to the rule, for example "A finding SHOULD give the steps that led to the problem, unless they are obvious, each described …", and carry the same condition into the build-bar line and step 8. The other way to fix it is to remove `bp-rst-steps-if-not-obvious` from the rule's citation.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lost sentence, accounted for nowhere: "This guideline covers how any team plans, runs and reports exploratory testing: what a charter holds and how one is sized and chosen, how a session is bounded, recorded and debriefed under session-based test management, and what each finding records."
- L2.2: Lost sentence, accounted for nowhere: "Following this guideline means keeping every MUST rule below, keeping each SHOULD rule or stating why a session departs from it, and using each MAY rule where it helps."
- L2.3: Lost sentence, accounted for nowhere: "The charter rules come from the ISTQB Test Analyst syllabus, which gives a charter the session's mission (scope, objectives, limitations, timelines, risks) and Hendrickson's "Explore, With, To discover" format, and lists the further contents a charter may hold, drawn from Ghazi et al.'s study."
- L2.4: Lost sentence, accounted for nowhere: "Lyndsay's relay of Hendrickson's template, Bach's session-sheet section list and the HTSM and Bolton product-element accounts were each found by the second check to support only part of their claims, so the rules citing them stop short of MUST."
- L2.5: Lost sentence, accounted for nowhere: "The abort rule rests on the standing order to abort a session that gets nowhere; the second check found its quote covers the abort only, so the rule stops there."
- L2.6: Lost sentence, accounted for nowhere: "The Rapid Software Testing guide also asks testers to be judicious about an "Expected:" line and names a common-knowledge expectation as pedantic reporting, which is why the oracle is stated unless the problem is obvious and a vacuous expected result is avoided."
- L2.7: Lost sentence, accounted for nowhere: "Its ten-minute heuristic and Azure Test Plans' duplicate search are a single heuristic and a single tool feature, so both are MAY."
- L2.8: Lost sentence, accounted for nowhere: "The reporting rules come from Bolton's two stories, one of the product and one of the testing, the testing story covering how the product was operated and observed, what was not tested and why the work was good enough, and from the Heuristic Test Strategy Model, whose result of testing is an assessment told as a story including bugs and curios."
- L2.9: Lost sentence, accounted for nowhere: "The research weighs this topic against a how-to bar of broad independent consensus and holds its recommendations at SHOULD."
- L2.10: Lost sentence, accounted for nowhere: "Many of them gather several independent publishers: the steps-to-reproduce rule draws on ISTQB, Mozilla, Apple, Android, the Rapid Software Testing guide and Microsoft, and the time-box rule on ISTQB, session-based test management and Lyndsay."
- L2.11: Lost sentence, accounted for nowhere: "They stay recommendations because the sources give them as reporting or method guidance, which a team may depart from where it states why, for example a session with no stakeholders to frame its charter."
- L2.12: Lost sentence, accounted for nowhere: "Some rest on one publisher alone: the opportunity-time and to-do-sheet rules on session-based test management, the finishable-target, splitting, stakeholder and new-charter rules on Hendrickson, the documentation rule on Bolton, and the vacuous-expectation rule on the Rapid Software Testing guide."
- L2.13: Lost sentence, accounted for nowhere: "Five prior rules are kept as the owner's text, which the research could not support or found against: no source bounds a session by a step count, no testing source speaks to staying on one origin, the Rapid Software Testing guide makes the stated expectation conditional on the problem not being obvious, session-based test management encourages pursuing an important off-charter problem, and no source supports failing a clean session for keeping notes beside its result."
- L2.14: Lost sentence, accounted for nowhere: "The questions they raise are the owner's to settle."
- L2.15: Lost sentence, accounted for nowhere: "ISTQB, *Certified Tester Advanced Level Test Analyst Syllabus v4.0*: https://www.istqb.org/wp-content/uploads/sdm-uploads/ISTQB-CTAL-TA-Syllabus-v4.0-EN-4.pdf"
- L2.16: Lost sentence, accounted for nowhere: "Pete Walen and Justin Rohrman, Association for Software Testing, *Chartering*: https://whose.associationforsoftwaretesting.org/docs/communication/chartering/"
- L2.17: Lost sentence, accounted for nowhere: "Ghazi, Garigapati and Petersen, *Checklists to Support Test Charter Design in Exploratory Testing*: https://arxiv.org/abs/1704.00988"
- L2.18: Lost sentence, accounted for nowhere: "Ghazi, Petersen, Bjarnason and Runeson, *Exploratory Testing: One Size Doesn't Fit All*: https://arxiv.org/abs/1704.00537"
- L2.19: Lost sentence, accounted for nowhere: "Hendrickson's lightweight format, as the ISTQB Test Analyst syllabus gives it, is "Explore [target] With [resources] To discover [information]"."
- L2.20: Lost sentence, accounted for nowhere: "Checks that each session was time-boxed, kept within 25 browser steps per pass and on the site's own origin, recorded on a sheet with bugs, issues and notes apart, debriefed, and that off-charter time was logged as opportunity while out-of-charter anomalies were handled as the charter rules require."
- L2.21: Lost sentence, accounted for nowhere: "Checks that each finding rests on observed behaviour, records where it was seen as a URL or path, what was observed and what was expected, gives steps to reproduce, the test object and environment, and the retries and frequency, reports one problem, says why it is a problem unless obvious, and carries no vacuous expected result."
- L2.22: Lossless failure: "`charter-names-scope-cap-focus-and-exclusions`: each charter states its scope, planned duration as a time budget, ranked focus areas and what is out of scope." (moved to ['rationale', 'slots']): judged fail by independent judge (opus): Scope, planned duration as a time budget, ranked focus areas and exclusions are no longer required of each charter; charter-may-carry-optional-contents and the slots' charter-optional-fields carry them only as optional team-chosen contents, so no rule or part carries them at the old level.
- L2.23: Lossless failure: "`charter-may-carry-optional-contents`: where used, each optional content (exit criteria, test ideas or techniques, entry criteria, environment, limitations) is stated in the charter.": judged fail by independent judge (opus): It names exit criteria, test ideas or techniques, entry criteria, environment and limitations, which the prior quote (scope, duration, focus, exclusions) lacks.
- L2.24: Lossless failure: "`session-length-within-reported-range`: where used, each time box is between about 10 and about 120 minutes." (moved to ['slots', 'a-complete-review-must-establish']): judged fail by independent judge (opus): The 10 to 120 minute bound on a time box is lost: slots only report that range as what sources found, and session-length-within-team-range accepts any team length; no rule or part carries the bound.
- L2.25: Lossless failure: "`finding-gives-steps-to-reproduce`: each finding gives steps detailed enough for someone else to reproduce it, with any logs, screenshots or recordings." (moved to finding-gives-steps-to-reproduce): judged fail by independent judge (opus): The steps are now required only when not obvious; the rule finding-gives-steps-to-reproduce, its a-build-must-establish item, intro, running-a-chartered-session and what-a-reviewer-looks-for all carry the exception, and none carries the unconditional check.
- L2.26: Lossless failure: "`occasional-finding-carries-more-information`: each occasional finding carries information beyond its steps, such as other sightings and frequency." (moved to a-build-must-establish): judged fail by independent judge (opus): The frequency example (how often it appeared) is dropped from the occasional-finding build item and rule; only informative running-a-chartered-session step 8 ('how often it happened') and the examples carry it.
- L2.27: Lossless failure: "`finding-is-observed-not-inferred`: each finding rests on observed behaviour, with inference and speculation kept apart and no finding resting on opinion or documentation alone." (moved to a-build-must-establish): judged fail by independent judge (opus): Keeping inference apart from observation is lost: the build item and rule finding-is-observed-not-inferred keep only speculation apart, and no rule or part mentions inference.
- L2.28: Lossless failure: "`clean-session-reports-coverage-and-gaps`: each session report states what was covered and how, what was not tested, and why that was good enough." (moved to a-build-must-establish): judged fail by independent judge (opus): 'Why that was good enough' became 'how good the testing was', an assessment without the justification of sufficiency; no rule or part requires it, only the examples' 'How good' line illustrates one.
- L2.29: Lossless failure: "Each MUST rule is kept, with no exception: `session-has-hard-step-cap`, `stay-on-charter-origin`, `findings-stay-inside-charter`, `anomaly-carries-all-four-parts`, `clean-pass-reports-coverage`.": judged fail by independent judge (opus): It also requires keeping stay-on-charter-origin, findings-stay-inside-charter, anomaly-carries-all-four-parts and clean-pass-reports-coverage, which the step-cap prior quote lacks.
- L2.30: Lossless failure: "Each SHOULD rule is kept or its departure is stated: `look-for-what-specs-cannot-anticipate`, `treat-documentation-as-unconfirmed`, `exploration-designs-runs-and-learns-together`, `charter-states-target-resources-and-information-sought`, `charter-names-scope-cap-focus-and-exclusions`, `charter-gives-direction-not-tests`, `charter-target-is-finishable`, `split-large-areas-into-focused-charters`, `charters-framed-with-stakeholders`, `charter-set-kept-open`, `session-is-time-boxed`, `session-is-debriefed`, `session-sheet-keeps-bugs-issues-and-notes`, `off-charter-work-logged-as-opportunity`, `off-charter-ideas-become-new-charters`, `report-anomaly-where-what-expected-repeatable`, `finding-gives-steps-to-reproduce`, `finding-records-environment`, `repeatability-states-retry`, `occasional-finding-carries-more-information`, `one-problem-per-finding`, `finding-is-observed-not-inferred`, `finding-states-its-oracle`, `no-vacuous-expected-result`, `clean-session-reports-coverage-and-gaps`, `no-anomalies-said-plainly`." (moved to a-complete-review-must-establish): judged fail by independent judge (opus): charter-names-scope-cap-focus-and-exclusions is missing from the SHOULD list; its content survives only as the MAY rule charter-may-carry-optional-contents with the slots' charter-optional-fields, so no part keeps it at SHOULD.
- L2.31: Lossless failure: "A charter:" (moved to charter-states-target-resources-and-information-sought): judged fail by independent judge (opus): The label introduces an illustrative charter, which the rule charter-states-target-resources-and-information-sought does not hold; examples carries it ('A charter for that team:').
- L2.32: Lossless failure: "Limitation: the product never charges a card twice for one order": judged fail by independent judge (opus): It names a limitation (never charging a card twice), a content the prior quote (scope, duration, focus, exclusions) lacks.
- L2.33: Lossless failure: "Give every exploratory session a charter that names the target it explores, the resources it brings and the information it seeks, with its scope, its time budget, its focus areas in priority order and what it leaves alone." (moved to ['intro', 'rationale']): judged fail by independent judge (opus): Scope, time budget, ranked focus areas and what the session leaves alone are dropped from every charter; only charter-may-carry-optional-contents and the slots' charter-optional-fields carry them, as optional.
- L2.34: Lossless failure: "Report each finding from what was observed in the product, with where it was seen (its URL or path), what was observed, what was expected instead, the steps to reproduce it, the environment, why it is a problem, and how repeatable it was; and report what the session covered and left untested, also when it found nothing." (moved to ['intro', 'report-anomaly-where-what-expected-repeatable']): judged fail by independent judge (opus): Steps are now asked only unless obvious, and 'its URL or path' is dropped; intro, finding-gives-steps-to-reproduce and its build item carry only the conditional steps, and no rule or part carries the URL or path.
- L2.35: Lossless failure: "The syllabus introduces that list with "may contain but are not limited to", so those contents are options here.": judged fail by independent judge (opus): It makes the further charter contents options because of the syllabus wording, which the prior quote, a SHOULD on scope, duration, focus and exclusions, lacks.
- L2.36: Lossless failure: "Lyndsay treats a charter's duration as a budget rather than an estimate; Whittaker's advice to concentrate testing on the landmark features that draw users supports ranking the focus areas." (moved to ['rationale', 'use-product-element-heuristics-and-tours']): judged fail by independent judge (opus): Whittaker's support for ranking focus areas and Lyndsay's view of duration as a budget are lost from the rationale; slots charter-optional-fields and examples give the budget view unattributed, and no rule or part carries the Whittaker reason.
- L2.37: Lossless failure: "Session-based test management, as Jonathan Bach first published it, defines a session as an uninterrupted block of reviewable, chartered effort, debriefs every session against the PROOF checklist, and keeps bugs, issues and notes apart on the session sheet; dropping debriefs led his team to poor session sheets and meaningless metrics." (moved to ['rationale', 'intro']): judged fail by independent judge (opus): The rationale no longer says session-based test management (as Jonathan Bach first published it) keeps bugs, issues and notes apart on the session sheet; only rule session-sheet-keeps-bugs-issues-and-notes, through its claim ks-sbtm-bugs-issues-notes, carries that grounding.
- L2.38: Lossless failure: "No study backs any session length: ninety minutes is one team's practice and 10 to 120 minutes is one practitioner's range, so the length is a MAY.": judged fail by independent judge (opus): It adds the ninety-minute figure as one team's practice and that no study backs any length, which the prior quote lacks.
- L2.39: Lossless failure: "The finding rules follow the bug-report guidance of ISTQB (expected and actual results, the test object and environment, the steps that found the anomaly, enough information to resolve it), Mozilla (observed and expected result, reproducibility at will, occasionally or not at all, facts apart from speculation, steps as the most important part), Apple (detailed steps, one issue per report), Android (steps to reproduce; "it isn't working" needs more information), and the Rapid Software Testing guide and Bolton's Problem-Example-Oracle checklist (direct observation, the oracle, the environment, whether and how the problem was reproduced, one problem per report)." (moved to ['rationale', 'a-build-must-establish']): judged fail by independent judge (opus): Lost from the rationale: ISTQB's 'enough information to resolve it', Android's 'it isn't working needs more information', and RST's 'whether and how the problem was reproduced'; repeatability-states-retry carries the last unattributed and finding-gives-steps-to-reproduce's claim bp-rst-not-enough-info a part, and no rule or part carries the ISTQB and Android points.
- L2.40: Lossless failure: "**charter-gives-direction-not-tests**: A charter SHOULD give the session a direction without specifying the individual tests or test actions to run. (claims: hendrickson-direction-without-overspecifying, hendrickson-too-specific, charter-does-not-list-tests, charter-detail-trade-off)" (moved to charter-gives-direction-not-tests): 'charter-gives-direction-not-tests' holds 79% of its content words; at least 80% needed
- L2.41: Lossless failure: "**session-is-time-boxed**: A session SHOULD run as one uninterrupted block of chartered testing within a time box set before it starts. (claims: session-is-chartered-time-box, sbtm-session-definition, charter-is-unit-of-work)" (moved to session-is-time-boxed): the matched clause drops the word(s) 'before' (in 'A session SHOULD run as one uninterrupted block of chartered testing toward a stated goal')
- L2.42: Lossless failure: "**off-charter-ideas-become-new-charters**: An area that tempts the tester away from the charter SHOULD be noted as a charter for a later session. (claim: hendrickson-temptations-new-charters)" (moved to ['rationale', 'running-a-chartered-session', 'charter-states-target-resources-and-information-sought']): judged fail by independent judge (opus): The targets rationale and running-a-chartered-session are informative and charter-states-target-resources-and-information-sought does not say it, so the SHOULD is lost from them; rule off-charter-ideas-become-new-charters and its a-build-must-establish item carry it.
- L2.43: Lossless failure: "**finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings captured. (claims: defect-report-enables-reproduction, defect-report-sufficient-information, mozilla-steps-most-important, apple-steps-to-reproduce, android-steps-to-reproduce, android-not-working-insufficient, rst-not-enough-to-reproduce, azure-action-log-reproduce)" (moved to finding-gives-steps-to-reproduce): judged fail by independent judge (opus): The rule now exempts steps that are obvious; no rule or part carries the unconditional SHOULD (intro, the build item, running-a-chartered-session and what-a-reviewer-looks-for all carry the exception).
- L2.44: Lossless failure: "**occasional-finding-carries-more-information**: A finding that reproduces only occasionally SHOULD carry more information than its steps, such as the other times it was seen and how often it appeared. (claims: mozilla-occasional-needs-more-info, rst-seen-more-than-once, rst-frequency)" (moved to occasional-finding-carries-more-information): judged fail by independent judge (opus): 'How often it appeared' is dropped from the rule; only informative running-a-chartered-session step 8 ('how often it happened') and the examples carry it.
- L2.45: Lossless failure: "**finding-is-observed-not-inferred**: A finding SHOULD rest on behaviour observed in the product itself, with what was observed kept apart from any inference or speculation about it, and SHOULD NOT rest on an opinion or a document's statement alone. (claims: rst-grounded-in-observation, mozilla-facts-vs-speculation, bolton-peo-example, rst-unsupported-opinion, bolton-documentation-is-rumour, et3-testing-definition)" (moved to ['finding-is-observed-not-inferred', 'no-vacuous-expected-result']): judged fail by independent judge (opus): Keeping inference apart from what was observed is lost; finding-is-observed-not-inferred keeps only speculation apart, and no rule or part mentions inference.
- L2.46: Lossless failure: "**no-vacuous-expected-result**: A finding SHOULD NOT carry a vacuous or common-knowledge expected result, such as "the product should give the correct result" or "the product doesn't crash". (claims: rst-judicious-expected, rst-pedantic-reporting)" (moved to no-vacuous-expected-result): the matched clause drops its negation (in 'common-knowledge expected result')
- L2.47: Lossless failure: "**check-for-duplicate-before-filing**: Before filing a finding as a bug, the tester MAY search the existing bugs for one with a similar title. (claim: azure-duplicate-search)" (moved to ['rationale', 'a-build-must-establish', 'abort-a-session-that-gets-nowhere']): judged fail by independent judge (opus): The targets carry the optional duplicate check but not searching the existing bugs for one with a similar title; rule check-for-duplicate-before-filing and running-a-chartered-session step 7 carry it.
- L2.48: Lossless failure: "**time-box-puzzling-bug-investigation**: A tester MAY investigate a puzzling bug for no more than about ten minutes before checking in with a developer about it. (claim: rst-ten-minute-heuristic)" (moved to time-box-puzzling-bug-investigation): 'time-box-puzzling-bug-investigation' holds 71% of its content words; at least 80% needed
- L2.49: Lossless failure: "**clean-session-reports-coverage-and-gaps**: A session's report SHOULD state, whether or not it found problems, what was covered and how the product was configured, operated and observed, what was not tested, and why the testing done was good enough. (claims: bolton-story-of-untested, htsm-quality-story, htsm-cover-what-matters, sbtm-proof-debrief, bolton-two-stories)" (moved to ['clean-session-reports-coverage-and-gaps', 'rationale', 'intro']): judged fail by independent judge (opus): 'Why the testing done was good enough' became 'how good the testing was', dropping the justification of sufficiency; no rule or part requires it, only the examples' 'How good' line illustrates one.
- L2.50: Lossless failure: "Add the scope, the planned duration, the focus areas in priority order and what is out of scope." (moved to examples): judged fail by independent judge (opus): Adding scope, planned duration, ranked focus areas and out of scope to every charter is now only one team's optional setting in examples; slots charter-optional-fields and charter-may-carry-optional-contents carry them only as optional.
- L2.51: Lossless failure: "The syllabus lists further optional contents: exit criteria, test ideas and techniques, entry criteria, the test environment and limitations (what the product must never do).": judged fail by independent judge (opus): It lists exit criteria, test ideas and techniques, entry criteria, environment and limitations, which the prior quote lacks.
- L2.52: Lossless failure: "Stating what the system definitely cannot do lowers the chance of false-positive reports; naming the techniques to use can constrain the tester.": judged fail by independent judge (opus): It adds that stating limitations lowers false positives and naming techniques constrains the tester, which the prior quote lacks.
- L2.53: Lossless failure: "Set the time box and the step cap." (moved to intro): judged fail by independent judge (opus): The step cap is lost; the intro keeps only the time box, and no rule or part carries a step cap.
- L2.54: Lossless failure: "Session-based test management, as first published, used sessions of about ninety minutes, loosely timed; Lyndsay reports 10 to 120 minutes." (moved to ['rationale', 'use-product-element-heuristics-and-tours']): judged fail by independent judge (opus): The rationale keeps ninety minutes and 10 to 120 minutes but drops that the ninety-minute sessions were loosely timed and as first published; no rule or part carries that.
- L2.55: Lossless failure: "Neither figure rests on a study.": judged fail by independent judge (opus): It adds that the figures, including the ninety-minute one, rest on no study, which the prior quote lacks.
- L2.56: Lossless failure: "Design each next test from what the last ones showed, and stay on the site's own origin." (moved to ['running-a-chartered-session', 'rationale']): judged fail by independent judge (opus): Staying on the site's own origin is lost; running-a-chartered-session keeps only designing the next test, and no rule or part carries the origin limit.
- L2.57: Lossless failure: "Write each finding: where it was seen, what was observed, what was expected instead, stated specifically rather than vacuously, and also why the behaviour is a problem where that is not obvious, the steps and data, the test object and environment, and whether it was retried and how often it happened." (moved to ['running-a-chartered-session', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The steps and data are now asked only where not obvious; no rule or part carries them unconditionally (running-a-chartered-session, finding-gives-steps-to-reproduce and its build item all carry the exception).
- L2.58: Lossless failure: "Report the session, found problems or not: what was covered and how, what was not tested and why, and why the coverage was good enough." (moved to ['intro', 'clean-session-reports-coverage-and-gaps']): judged fail by independent judge (opus): Why areas were not tested and why the coverage was good enough are lost; intro, clean-session-reports-coverage-and-gaps and running-a-chartered-session ask only what was not covered and how good the testing was, and no rule or part carries the reasons.
- L2.59: Lossless failure: "Checks that each session has a charter stating its target, resources and information sought, with its scope, planned duration, ranked focus areas and what it leaves out, and that the charter gives direction without listing tests and is narrow enough to tell when it is done." (moved to ['rationale', 'slots', 'intro']): judged fail by independent judge (opus): Checking each charter's scope, planned duration, ranked focus areas and exclusions is lost: those are only optional via charter-may-carry-optional-contents and the slots' charter-optional-fields; direction and finishability are carried by the build items for charter-gives-direction-not-tests and charter-target-is-finishable.
- L2.60: Lossless failure: "Checks that every session report, clean or not, states what was covered, how, what was not tested and why it was enough, and that a clean session says so plainly, is not padded with severity-free observations and is never returned as a silent empty result.": judged fail by independent judge (opus): It checks every session report, clean or not, for how it covered, what was not tested and why it was enough, which the prior quote lacks.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.2: carried in part: the conformance statement now says each MAY rule is used where it helps; "keeping every MUST rule below" is not restored because the guideline holds no MUST rule: the routing returned `session-has-hard-step-cap` and `stay-on-charter-origin` (unsupported) and replaced `findings-stay-inside-charter`, `anomaly-carries-all-four-parts` and `clean-pass-reports-coverage` (contradicted) with rules at SHOULD or MAY.
- L2.3: rests on sources the research no longer holds: the ISTQB Test Analyst v4.0 syllabus could not be downloaded (research.json limitations; v3.1.2 was read, whose only charter-content claim is `pg-ta-charter-focus-scope`), no claim gives a charter the mission "scope, objectives, limitations, timelines, risks", and Ghazi et al. are not among the research's sources; the charter sources the research holds are named in the Rationale's Charters paragraph.
- L2.4: rests on a second check the research no longer holds: this research's second check (second-check.md) confirmed every claim it checked, including the Lyndsay, session-sheet and charter claims, and refuted only `pg-ta-expected-results-noted`, on which no rule rests.
- L2.5: carried in part: the Rationale's Sessions paragraph says the abort rule rests on the standing order to abort a session that gets nowhere (`ks-sbtm-abort`); the clause that the second check found its quote covers the abort only is not restored, because this research's second check did not check `ks-sbtm-abort` (second-check.md).
- L2.6: carried in part: the Rationale's Findings paragraph names a common-knowledge expectation as pedantic reporting and gives why the oracle is stated unless obvious and a vacuous expected result is avoided (`bp-rst-pedantic`, `bp-rst-no-vacuous-expected`, `bp-rst-indicate-oracles`); "judicious about an Expected: line" is not restored, because no claim of research.json holds it (the old `rst-judicious-expected` claim is gone).
- L2.8: carried in part: the Rationale's Reporting paragraph gives Bolton's product and testing stories, the testing story covering how the product was configured, operated and observed, what was not tested and why the work was good enough (`ev-going-product-story`, `ev-framing-tell-story`); the Heuristic Test Strategy Model's "assessment told as a story including bugs and curios" is not restored, because no claim of research.json holds it.
- L2.9: carried in part: the Rationale's Strength paragraph gives the research's how-to bar and holds the recommendations at SHOULD; "broad independent consensus" is not restored, because research.json gives a LOW-MEDIUM how-to bar (research_type) and marks every claim's independence "single".
- L2.10: carried with a correction: the steps-to-reproduce rule now also cites `ks-azure-action-log` for Microsoft; the time-box rule is said to draw on GOV.UK rather than Lyndsay, because `session-is-time-boxed` cites `bp-gov-timebox-focus` and `bp-gov-goal-each-session`, while Lyndsay's `ks-lyndsay-session-10-120` backs the length slot, not the time box.
- L2.12: carried with a correction: the new-charter rule cites GOV.UK as well as Hendrickson (`bp-gov-ideas-further-testing`) and the documentation rule cites the Heuristic Test Strategy Model as well as Bolton (`ks-htsm-challenge-claims`), so the Strength paragraph says so rather than calling them single-publisher rules.
- L2.13: left with rules the research returned or replaced: the five prior rules are no longer kept as the owner's text; the routing returned `session-has-hard-step-cap` and `stay-on-charter-origin` (unsupported) to the team and replaced `anomaly-carries-all-four-parts`, `findings-stay-inside-charter` and `clean-pass-reports-coverage` (contradicted); the reasons the research gives are in the Rationale's Sessions, Off-charter, Findings and Reporting paragraphs.
- L2.14: left with rules the research returned or replaced: the owner list has no real split and no open question (owner-list.md), so no question here is the owner's to settle.
- L2.15: rests on a source the research no longer holds: the ISTQB Test Analyst v4.0 syllabus refused download (research.json limitations); the research read and cites v3.1.2, which the References list.
- L2.16: the research cites this page under its publisher, the Association for Software Testing, with no named authors (`bp-ast-charter-definition`, `ev-ast-issues-not-from-rerun`), and the References keep it so; the names Walen and Rohrman rest on nothing the research holds.
- L2.17: rests on a source the research no longer holds: Ghazi, Garigapati and Petersen is not among research.json's sources and no claim cites it.
- L2.18: rests on a source the research no longer holds: Ghazi, Petersen, Bjarnason and Runeson is not among research.json's sources and no claim cites it.
- L2.19: carried with a corrected attribution: step 2 of Running a chartered session gives the format "Explore [target] With [resources] To discover [information]" as Lyndsay quotes it; the research holds it only through Lyndsay (research.json limitations; `ks-lyndsay-target`, `ks-lyndsay-resources`, `ks-lyndsay-information`), not through the ISTQB Test Analyst syllabus, whose v4.0 it could not read.
- L2.20: left with rules the research returned or replaced: the 25-step cap and the site origin belong to `session-has-hard-step-cap` and `stay-on-charter-origin`, returned as unsupported, and handling out-of-charter anomalies "as the charter rules require" belongs to `findings-stay-inside-charter`, replaced by `divert-to-important-off-charter-problem` (`ks-sbtm-divert-off-charter`); the sentence's other checks are carried by the build lines of `session-is-time-boxed`, `session-sheet-keeps-bugs-issues-and-notes`, `session-is-debriefed` and `off-charter-work-logged-as-opportunity`.
- L2.21: left with a rule the research replaced: "as a URL or path" and unconditional steps belong to `anomaly-carries-all-four-parts`, replaced from `bp-rst-steps-if-not-obvious` ("Provide steps to reproduce if those steps are not obvious") and the other claims routing.md names, none of which names a URL or path; round 1's R1.1 required the steps carve-out; the sentence's other checks are carried by the build lines of the finding rules.
- L2.22: left with a rule the research replaced: `charter-names-scope-cap-focus-and-exclusions` is contradicted; its sources support MAY, not SHOULD (`pg-ta-charter-focus-scope` "may also identify", `bp-gov-charter-mission-scope` "can", `ks-lyndsay-duration-time-prepared` "often"), and routing.md folds it into `charter-may-carry-optional-contents` with the slot `charter-optional-fields` (renames.json), so no rule may require these contents of each charter.
- L2.23: left with a slot value the routing returned to the team: the prior list (exit criteria, test ideas or techniques, entry criteria, environment, limitations) "returns as the team's setting" of `charter-optional-fields` (routing.md), and research.json's limitations find no source for exit criteria or "must never do" limitations; the build line for `charter-may-carry-optional-contents` checks the team's setting instead.
- L2.24: left with a slot value the routing returned to the team: routing.md makes the length the slot `session-time-box-length` because no study backs the 10 to 120 minute range (`ks-lyndsay-session-10-120`, below the Statistical bar), so the rule names the team's setting and fixes no bound; the slot text reports the 10 to 120 minute range.
- L2.25: the unconditional steps were narrowed by round 1's R1.1 to follow `bp-rst-steps-if-not-obvious` ("Provide steps to reproduce if those steps are not obvious"), which `finding-gives-steps-to-reproduce` cites; restoring them would undo that finding's fix.
- L2.29: left with rules the research returned or replaced: the guideline holds no MUST rule; `session-has-hard-step-cap` and `stay-on-charter-origin` were returned as unsupported, and `findings-stay-inside-charter`, `anomaly-carries-all-four-parts` and `clean-pass-reports-coverage` were replaced at SHOULD or MAY (routing.md, renames.json).
- L2.30: left with a rule the research replaced: `charter-names-scope-cap-focus-and-exclusions` was merged into the MAY rule `charter-may-carry-optional-contents` (renames.json) because its sources are MAY-strength (research.md, Prior rules not upheld), so it cannot be listed as a SHOULD rule; every other name in the sentence is in the review bar's SHOULD list.
- L2.32: left with a slot value the routing returned to the team: a "limitation" field belongs to the prior `charter-may-carry-optional-contents` value that returns as the team's setting (routing.md), and research.json's limitations find no source for "what the product must never do" limitations, so the example charter shows only the fields its example team setting lists.
- L2.33: left with a rule the research replaced: scope, time budget, ranked focus areas and what the session leaves alone come from `charter-names-scope-cap-focus-and-exclusions`, whose sources support MAY only (research.md), now the slot `charter-optional-fields`; the summary keeps the charter's target, resources and information sought (`charter-states-target-resources-and-information-sought`).
- L2.34: left with a rule the research replaced: "its URL or path" belongs to `anomaly-carries-all-four-parts`, replaced from claims none of which names a URL or path (routing.md), and unconditional steps were narrowed by R1.1 to `bp-rst-steps-if-not-obvious`; the summary keeps the rest of the sentence.
- L2.35: rests on a source the research no longer holds: "may contain but are not limited to" is the wording of the ISTQB Test Analyst v4.0 syllabus, which the research could not read (research.json limitations); the Rationale's Charters paragraph makes the contents options from the wording the research holds, "may include" (`pg-at-charter-may-include`) and "may also identify" (`pg-ta-charter-focus-scope`).
- L2.36: carried in part: the Rationale's Charters paragraph says Lyndsay treats a duration as a budget rather than an estimate (`ks-lyndsay-duration-time-prepared`) and gives Whittaker's landmark advice; that it "supports ranking the focus areas" is not restored, because research.md finds it is tour advice, not a charter requirement, and `pg-at-charter-priority` ranks a charter as a whole, not focus areas within it.
- L2.40: the rule's statement is the old statement word for word; the missing content words are the old claim ids (`hendrickson-direction-without-overspecifying`, `hendrickson-too-specific`, `charter-does-not-list-tests`, `charter-detail-trade-off`), which research.json no longer holds, so citing them would cite claims that do not exist.
- L2.43: the unconditional SHOULD was narrowed by round 1's R1.1 to follow `bp-rst-steps-if-not-obvious` ("Provide steps to reproduce if those steps are not obvious"); the old citation `azure-action-log-reproduce` is carried as `ks-azure-action-log`, and the old Android and RST insufficiency claims are covered by `pg-android-steps` and `bp-rst-not-enough-info`.
- L2.46: `no-vacuous-expected-result` holds the old statement word for word, its SHOULD NOT included ("A finding SHOULD NOT carry a vacuous or common-knowledge expected result, such as …"); nothing in the rule drops the negation, and its build line keeps it ("no finding carries a vacuous or common-knowledge expected result").
- L2.50: left with a rule the research replaced: adding scope, duration, ranked focus and exclusions to every charter came from `charter-names-scope-cap-focus-and-exclusions`, whose sources support MAY only (research.md), so it is now the team's `charter-optional-fields`, which the example team's setting shows.
- L2.51: left with a slot value the routing returned to the team, and on a source the research no longer holds: the list of exit criteria, test ideas and techniques, entry criteria, environment and limitations came from the ISTQB Test Analyst v4.0 syllabus, which the research could not read, and research.json's limitations find no source for exit criteria or limitations; routing.md returns that list as the team's setting of `charter-optional-fields`.
- L2.52: rests on a source the research no longer holds: no claim of research.json says stating limitations lowers false positives or that naming techniques constrains the tester; the sentence came from Ghazi et al., which the research does not hold.
- L2.53: left with a rule the research returned: the step cap is `session-has-hard-step-cap`, unsupported (no source names a step cap; research.md) and returned to the team; step 5 keeps the time box.
- L2.56: carried in part: step 6 keeps designing each next test from what the last ones showed; staying on the site's own origin is `stay-on-charter-origin`, unsupported (no source speaks of a site origin; research.md) and returned to the team.
- L2.57: carried except the unconditional steps: step 8 holds the rest of the sentence; the steps and data stay conditional on not being obvious, as round 1's R1.1 required from `bp-rst-steps-if-not-obvious`.
- L2.58: carried in part: step 10 and `clean-session-reports-coverage-and-gaps` now give what was not tested and why the coverage was good enough (`ev-framing-tell-story`); why each area was not tested is not restored, because no claim asks a report to say why an area was left untested (`ev-going-coverage` asks only what was not covered).
- L2.59: carried except the charter contents: direction and finishability are checked by the build lines of `charter-gives-direction-not-tests` and `charter-target-is-finishable`, target, resources and information by that of `charter-states-target-resources-and-information-sought`; scope, planned duration, ranked focus and exclusions came from `charter-names-scope-cap-focus-and-exclusions`, whose sources support MAY only (research.md), so they are checked against the team's `charter-optional-fields`.
- L2.60: carried except the padding check: the reviewer's Session reports bullet holds the rest of the sentence; failing a clean session "padded with severity-free observations" belongs to `clean-pass-reports-coverage`, contradicted: no source makes it a fail to record non-bug observations, and the session sheet keeps free-form notes for them (`ks-sbtm-bugs-issues-notes`; research.md).
