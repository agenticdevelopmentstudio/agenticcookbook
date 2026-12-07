You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters`.

This is round 3 of at most 4: a scoped re-review, not a
fresh one.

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

The findings still open, to rule on:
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

1. Rule on every open finding above, in `## Rulings`, one line each:
   `- <id>: fixed|disputed-accepted|routed|open — <reason>`.
   - `fixed`: the change resolves it.
   - `disputed-accepted`: the author disputed it in disputes.md and is
     right. A dispute you reject is `open`, with why.
   - `routed`: the finding belongs to a named sibling topic and was recorded
     in that sibling's write-brief.md if it has not passed stage 4, or in its
     integrate.md if it has. Name the sibling in the reason.
   - `open`: it still stands.
2. Raise a new finding only on text the diff shows changed this round, or for
   a factual error against a cited claim (name the claim). Nothing else is
   reviewed again.
3. Never ask to reverse a fix an earlier round asked for unless you cite the
   claim that makes that fix wrong.
A new finding names every instance of its class in the changed text. A rule
returned to its team (left out) and the choice on a real split are never
findings (criteria 5); an unmerged overlap and a merge above the lower
strength are.

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/exploratory-testing-charters/review.md:
- `# Review: exploratory-testing-charters`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the /lint-artifact result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.
