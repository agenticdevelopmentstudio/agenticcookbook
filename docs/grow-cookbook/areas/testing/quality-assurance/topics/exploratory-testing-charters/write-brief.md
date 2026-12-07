# Write brief: exploratory-testing-charters

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: `docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/renames.json` is missing. The guideline renames or merges away six rules, but they are recorded only in `artifact.json` `rule_aliases` (and in the archived `run-2/renames.json`), and criterion 4 and the write brief require this topic's `renames.json`. The six are: `charter-names-scope-cap-focus-and-exclusions` -> `charter-may-carry-optional-contents`, `charter-may-name-actor-purpose-setup-priority-and-references` -> `charter-may-carry-optional-contents`, `findings-stay-inside-charter` -> `divert-to-important-off-charter-problem`, `anomaly-carries-all-four-parts` -> `report-anomaly-where-what-expected-repeatable`, `clean-pass-reports-coverage` -> `clean-session-reports-coverage-and-gaps`, `session-length-within-reported-range` -> `session-length-within-team-range`. Fix: write the topic's `renames.json` with these six `"old-name": "new-name"` entries, kept in step with `rule_aliases`.
- R1.2: `rules.md`, `report-anomaly-where-what-expected-repeatable` and `repeatability-states-retry`: an unmerged overlap. Both SHOULD rules require the finding to state how repeatable the problem was. The first says "and how repeatable it was" and the second says "whether the problem reproduced at will, occasionally or not at all", and both cite `pg-mozilla-at-will`. This is the only such pair. I checked the other rules that share a claim (`treat-documentation-as-unconfirmed` / `finding-is-observed-not-inferred`, `clean-session-reports-coverage-and-gaps` / `no-anomalies-said-plainly`, `off-charter-work-logged-as-opportunity` / `divert-to-important-off-charter-problem`, `report-anomaly-…` / `finding-records-environment`, `session-sheet-records-steps-and-discoveries` / `session-notes-support-reproduction`), and each of those requires a different practice. Fix: keep repeatability in `repeatability-states-retry` alone. Drop "and how repeatable it was" and the `pg-mozilla-at-will` citation from the anomaly rule, and rename it to match what is left (for example `report-anomaly-where-observed-expected`). Map both `anomaly-carries-all-four-parts` and `report-anomaly-where-what-expected-repeatable` to the new name in `renames.json` and `rule_aliases`, then update the rule's lines in `a-build-must-establish.md` and `a-complete-review-must-establish.md`, the intro, and `what-a-reviewer-looks-for.md`.
- R1.3: `rationale.md`: two statements do not match the research or the rules. (1) Fifth paragraph: "Its ten-minute heuristic and Azure Test Plans' duplicate search…". This follows the sentence about the ISTQB Test Analyst claim, so it credits the ten-minute heuristic to ISTQB. It comes from the Rapid Software Testing guide (`bp-rst-ten-minute`). Fix: "The Rapid Software Testing guide's ten-minute heuristic and Azure Test Plans' duplicate search…". (2) Last paragraph: the to-do-sheet rule is listed among the SHOULD recommendations ("holds its recommendations at SHOULD … Some rest on one publisher alone: the opportunity-time and to-do-sheet rules…"), but `dispatch-sessions-as-todo-charters` is a MAY. Fix: drop the to-do-sheet rule from that list, or say that it is a MAY.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or, for each not restored, change its lossless.json entry in this same turn and give the reason in disputes.md; the next review rules on each.

A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is not added uncovered: record it in lossless.json in the same turn and give the reason in disputes.md.

- L2.1: Lossless failure: "`report-anomaly-where-what-expected-repeatable`: each finding records where it was seen, what was observed, what was expected and how repeatable it was." (moved to ['report-anomaly-where-observed-expected', 'repeatability-states-retry', 'a-build-must-establish']): judged fail by independent judge (opus): Where, observed and repeatability are kept, but the expected result is now required only 'unless that expectation is obvious' in report-anomaly-where-observed-expected and the build bar, weakening an unconditional requirement. No rule or part carries an unconditional expected result: finding-states-its-oracle, the how-to step 8 and the review focus all carry the same 'unless obvious' exception.
- L2.2: Lossless failure: "`finding-gives-steps-to-reproduce`: each finding gives steps detailed enough for someone else to reproduce it, with any logs, screenshots or recordings." (moved to ['finding-gives-steps-to-reproduce', 'a-build-must-establish']): judged fail by independent judge (opus): finding-gives-steps-to-reproduce and the build bar now require the steps only 'where they are not obvious', so the unconditional steps requirement is weakened. No rule or part carries it unconditionally; session-notes-support-reproduction asks only that session notes show how each problem was found, not that each finding give steps.
- L2.3: Lossless failure: "Report each finding from what was observed in the product, with where it was seen (its URL or path), what was observed, what was expected instead, the steps to reproduce it, the environment, why it is a problem, and how repeatable it was; and report what the session covered and left untested, also when it found nothing." (moved to intro): judged fail by independent judge (opus): The intro and the anomaly-carries-all-four-parts prior quote together keep observation, where (URL or path), observed, expected, environment, why it is a problem, repeatability and the coverage report, but the steps to reproduce are now required only 'unless they are obvious' and the prior quote does not mention steps. No rule or part carries an unconditional steps requirement (finding-gives-steps-to-reproduce, the how-to step 8 and the review focus all carry the same exception).
- L2.4: Lossless failure: "The reporting rules come from Bolton's two stories, one of the product and one of the testing, the testing story covering how the product was operated and observed, what was not tested and why the work was good enough, and from the Heuristic Test Strategy Model, whose result of testing is an assessment told as a story including bugs and curios." (moved to rationale): judged fail by independent judge (opus): The rationale keeps Bolton's two stories and the testing story (operated, observed, not tested, why good enough) and an assessment told as a story including bugs, but it no longer attributes that to the Heuristic Test Strategy Model and drops the 'curios'. No rule or part carries the HTSM reporting source or curios, and research.json holds no claim for either.
- L2.5: Lossless failure: "Many of them gather several independent publishers: the steps-to-reproduce rule draws on ISTQB, Mozilla, Apple, Android, the Rapid Software Testing guide and Microsoft, and the time-box rule on ISTQB, session-based test management and Lyndsay." (moved to rationale): judged fail by independent judge (opus): The rationale keeps the multi-publisher sentence but drops Microsoft from the steps-to-reproduce rule's publishers and Lyndsay from the time-box rule's (GOV.UK replaces her). No rule or part names them for those rules; record-sessions-with-a-session-tool and how-to step 7 carry Microsoft's action log only as a session-tool feature, and Lyndsay appears only for session length.
- L2.6: Lossless failure: "Some rest on one publisher alone: the opportunity-time and to-do-sheet rules on session-based test management, the finishable-target, splitting, stakeholder and new-charter rules on Hendrickson, the documentation rule on Bolton, and the vacuous-expectation rule on the Rapid Software Testing guide." (moved to rationale): judged fail by independent judge (opus): The rationale keeps the opportunity-time and to-do-sheet rules on session-based test management, the finishable-target, splitting and stakeholder rules on Hendrickson and the vacuous-expectation rule on RST, but drops the new-charter rule as resting on Hendrickson alone and the documentation rule as resting on Bolton alone. No rule or part carries those single-publisher statements (the research now adds bp-gov-ideas-further-testing and ks-htsm-challenge-claims, so they no longer hold, which an obsolete entry rather than a move would record).
- L2.7: Lossless failure: "**report-anomaly-where-what-expected-repeatable**: Each finding SHOULD record where in the product it was seen, what was observed, what was expected instead, and how repeatable it was. (claims: defect-report-expected-and-actual, defect-report-identifies-object-and-environment, iso-incident-report-definition, mozilla-observed-and-expected, mozilla-reproducibility-at-will, apple-expected-results, bolton-peo-example, rst-seen-more-than-once, rst-frequency)" (moved to ['report-anomaly-where-observed-expected', 'repeatability-states-retry']): judged fail by independent judge (opus): report-anomaly-where-observed-expected and repeatability-states-retry keep where, observed and how repeatable at SHOULD, but the expected result is now required only 'unless that expectation is obvious', weakening the unconditional requirement. No rule or part carries an unconditional expected result: finding-states-its-oracle, the how-to step 8 and the review focus carry the same exception.
- L2.8: Lossless failure: "**finding-gives-steps-to-reproduce**: A finding SHOULD give the steps that led to the problem, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings captured. (claims: defect-report-enables-reproduction, defect-report-sufficient-information, mozilla-steps-most-important, apple-steps-to-reproduce, android-steps-to-reproduce, android-not-working-insufficient, rst-not-enough-to-reproduce, azure-action-log-reproduce)" (moved to finding-gives-steps-to-reproduce): judged fail by independent judge (opus): finding-gives-steps-to-reproduce keeps the detail, reproducibility by someone else and the logs, screenshots or recordings at SHOULD, but now requires the steps only 'where they are not obvious', weakening the rule. No rule or part carries the steps unconditionally; session-notes-support-reproduction covers session notes, not each finding.
- L2.9: Lossless failure: "Write each finding: where it was seen, what was observed, what was expected instead, stated specifically rather than vacuously, and also why the behaviour is a problem where that is not obvious, the steps and data, the test object and environment, and whether it was retried and how often it happened." (moved to running-a-chartered-session): judged fail by independent judge (opus): How-to step 8 keeps where, observed, specific expectation, why it is a problem where not obvious, environment and retries, but now gives the expected result only 'where that is not obvious' and the steps and data only 'where they are not obvious', both unconditional before. No rule or part carries either unconditionally (report-anomaly-where-observed-expected, finding-gives-steps-to-reproduce and the review focus carry the same exceptions).
- L2.10: Lossless failure: "Checks that each finding rests on observed behaviour, records where it was seen as a URL or path, what was observed and what was expected, gives steps to reproduce, the test object and environment, and the retries and frequency, reports one problem, says why it is a problem unless obvious, and carries no vacuous expected result." (moved to what-a-reviewer-looks-for): judged fail by independent judge (opus): The review focus and the anomaly-carries-all-four-parts prior quote keep observation, where (URL or path), observed, expected, environment, retries and frequency, one problem, oracle unless obvious and no vacuous expectation, but the steps check now reads 'gives steps to reproduce unless obvious', and the prior quote says nothing of steps. No rule or part carries the steps unconditionally.
- L2.11: Lossless failure: "Checks that every session report, clean or not, states what was covered, how, what was not tested and why it was enough, and that a clean session says so plainly, is not padded with severity-free observations and is never returned as a silent empty result." (moved to what-a-reviewer-looks-for): judged fail by independent judge (opus): The review focus and the clean-pass-reports-coverage prior quote keep covered, how, not tested, saying so plainly, no padding and no silent empty result, but the review focus no longer checks why the testing was enough (it checks how good the testing was instead). That check is carried by clean-session-reports-coverage-and-gaps and its a-build-must-establish line, not by the targets.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- L2.1: The unconditional expected result is not supported: bp-rst-indicate-oracles asks for the oracle "unless it is obvious" and against silly expectations, and bp-rst-pedantic names a common-knowledge expectation pedantic reporting; the routing replaced anomaly-carries-all-four-parts from these claims, and its merge with report-anomaly-where-what-expected-repeatable into report-anomaly-where-observed-expected binds the narrower carve-out (pg-ctfl-defect-report-expected-actual lists expected results only as what a report typically includes). Recorded as a revised moved entry.
- L2.2: The unconditional steps are not supported: bp-rst-steps-if-not-obvious ("Provide steps to reproduce if those steps are not obvious") is named by finding-gives-steps-to-reproduce's own supported verdict and by the routing's replacement of anomaly-carries-all-four-parts, and where two rules require the same practice the narrower carve-out binds. Recorded as a revised moved entry.
- L2.3: The intro's "unless they are obvious" on the steps follows bp-rst-steps-if-not-obvious, and on the expected result bp-rst-indicate-oracles and bp-rst-pedantic, for the reasons in L2.1 and L2.2; everything else in the sentence is carried. Recorded as a revised moved entry.
- L2.4: research.json holds no claim of the Heuristic Test Strategy Model on reporting (ks-htsm-patterns, ks-htsm-product-elements, ks-htsm-time, ks-htsm-challenge-claims and ev-htsm-cover-what-matters concern choosing tests, coverage and challenging claims) and no claim names curios, so neither can be carried; the rest of the sentence rests on ev-framing-tell-story, ev-going-product-story, ev-going-configured-operated, ev-going-coverage and ev-going-how-good and is carried. Recorded as a revised moved entry.
- L2.5: The research verdict for finding-gives-steps-to-reproduce names no Microsoft claim (ks-azure-action-log is a tool feature backing record-sessions-with-a-session-tool), and the verdict for session-is-time-boxed names no Lyndsay claim (ks-lyndsay-session-10-120 backs the session-time-box-length slot; bp-gov-timebox-focus is the third publisher), so naming them would misstate the rules' sources. Recorded as a revised moved entry.
- L2.6: The single-publisher statement no longer holds: off-charter-ideas-become-new-charters now also cites bp-gov-ideas-further-testing and treat-documentation-as-unconfirmed cites ks-htsm-challenge-claims; the rationale now says the new-charter rule draws on Hendrickson and GOV.UK and the documentation rule on Bolton and the Heuristic Test Strategy Model. Recorded as a revised moved entry.
- L2.7: As L2.1: the expected result "unless that expectation is obvious" is what bp-rst-indicate-oracles and bp-rst-pedantic support, and the merge binds the narrower carve-out. Recorded as a revised moved entry.
- L2.8: As L2.2: the steps "where they are not obvious" follow bp-rst-steps-if-not-obvious, which the rule's own verdict names. Recorded as a revised moved entry.
- L2.9: How-to step 8's "where that is not obvious" on the expected result and on the steps follows bp-rst-indicate-oracles, bp-rst-pedantic and bp-rst-steps-if-not-obvious, for the reasons in L2.1 and L2.2. Recorded as a revised moved entry.
- L2.10: The review focus's "gives steps to reproduce unless obvious" follows bp-rst-steps-if-not-obvious, for the reasons in L2.2. Recorded as a revised moved entry.
