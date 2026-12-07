You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/properties-of-good-tests/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/properties-of-good-tests/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/testing/properties-of-good-tests`.

This is round 2 of at most 3: a scoped re-review, not a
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
- R1.1: `rules.md`, `check-composability-with-subset-runs` (and its lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`): the rule's name says that a subset run checks **composability**, but this guideline defines Composable, following `beck-composable-definition` ("not running tests in any subset or order"), as testing dimensions of variability separately (`should-be-composable`). `rationale.md` also says that passing or failing the same way in a suite or alone "is part of isolation here", and `should-be-isolated` holds that requirement. A build verifier that reads the rule name is pointed at the wrong property. This is the only rule whose name contradicts the guideline's own definitions: `check-order-independence-with-shuffled-runs` and `check-determinism-with-repeated-runs` name the properties their checks probe. Fix: rename the rule to name isolation (e.g. `check-isolation-with-subset-runs`) in `rules.md` and in its three bar/look-for lines, and add `"check-composability-with-subset-runs": "<new-name>"` to `renames.json` and the artifact's `rule_aliases`.
- R1.2: `rules.md`, `pass-clock-and-random-values-in`, and `intro.md`: the intro hands clocks to the sibling ("Preventing flaky tests (waits, clocks, network and filesystem access) belongs to [flaky-test-prevention]"). The area plan agrees: its missing subject 6 homes clock and randomness control in flaky-test-prevention. Yet this guideline keeps its own SHOULD rule for injecting the clock and random values. That rule duplicates the sibling's `should-not-rely-on-system-clock` ("inject time as a dependency"), and for randomness it sits beside the sibling's `seed-random-values-reproducibly`. One practice is stated in two homes, and the guideline contradicts its own scope statement (cookbook-compliance, cross-recipe-consistency). Fix: drop `pass-clock-and-random-values-in` as a separate rule. Move its claim `beck-unit-tests-deterministic-inject-clock` into the citation of `should-be-deterministic`, so every claim keeps a rule. Keep how-to item 2 as the informative pointer and link the sibling's rules there. Remove the rule's lines from the three bar/look-for parts. Record `"pass-clock-and-random-values-in": "should-be-deterministic"` in `renames.json` and `rule_aliases`.
- R1.3: `rationale.md`, the speed paragraph: "No source fixes a speed figure. Beck says tests should run quickly and FIRST that they should be fast enough not to think about, neither with a figure" contradicts the second check, which refuted `first-fast` on exactly this point. The FIRST post does give figures: a second or more is "impossibly slow", and a half-second or quarter-second is "painfully slow". The same paragraph's own next clause says Microsoft names milliseconds. Fix: say that the sources give different figures, or none, and that they do not agree on one (FIRST: well under a quarter-second; Microsoft: milliseconds for unit tests; Bazel: a 60/300/900-second default timeout by size; Beck and Google: no figure). The conclusion that the budget is the team's slot then follows. Drop "neither with a figure".
- R1.4: `rationale.md`, "The nine other properties are supported as they were written": after isolation, composability, determinism and speed, eight of Beck's twelve properties remain (writable, readable, behavioral, structure-insensitive, automated, specific, predictive, inspiring). Speed was not "supported as written", because it became a slot. The paragraph also goes on to justify `keep-logic-out-of-tests` and `do-not-equate-coverage-with-predictiveness`, which are new rules and not properties kept as written. Fix: say "eight" and separate the two new rules from the sentence that calls the properties unchanged.
- R1.5: `keeping-the-properties.md`, item 6, the runner table's Seed column: the table gives a seed for Go ("the value passed to `-shuffle`"), Vitest (`sequence.seed`) and pytest ("the plugin's seed"). No research claim supports any of the three. `go-shuffle` quotes only "Randomize the execution order of tests and benchmarks", `vitest-shuffle-dependency` says nothing of a seed, and neither pytest claim mentions one. The guideline's other text contradicts the table: `rationale.md` says "JUnit's and Jest's shuffles take a seed", and `reproduce-shuffled-runs-from-seed` names only JUnit and Jest. Jest's `--seed` flag name is also not in `jest-randomize`, which says only that the shuffle "is based on the seed". Fix: write "none named" in the Go, Vitest and pytest Seed cells, as the table already does for gaps, and give Jest's cell as "a seed" rather than a flag name the research does not quote.
- R1.6: Sibling `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379); criterion 7, for the orchestrator to route there. The area plan and that guideline's own intro home isolation and execution order here, in properties-of-good-tests. Even so, the sibling keeps full rules for the same practices. Its `no-shared-mutable-state` and `order-independent-tests` (SHOULD NOT) duplicate this topic's `should-be-isolated` (SHOULD). Its `run-tests-in-random-order` ("A suite SHOULD be run in a random order, with the seed reported or set") conflicts in strength with this topic's `check-order-independence-with-shuffled-runs` (MAY) and `reproduce-shuffled-runs-from-seed` (MAY). Following the sibling's SHOULD departs from this guideline's MAY on the same practice. Fix, in the sibling: link these rules to properties-of-good-tests instead of restating them. If the sibling's research is to keep a random-order rule, it merges with this topic's at the lower strength (MAY), per the merge rule.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/properties-of-good-tests, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/test-quality/topics/properties-of-good-tests/review.md:
- `# Review: properties-of-good-tests`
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
