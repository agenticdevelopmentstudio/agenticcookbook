You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/ingredient-formatting`.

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
- R1.1: **Rules set above the strength the research gives them** (criterion 3, research.md's stated strengths; question 2). Four rules were raised from SHOULD to MUST although the claims they cite don't support MUST for an ingredient:
    - `rules.md` `appearance-contrast-in-all-states` (MUST). research.md supports it at SHOULD. WCAG's 4.5:1 and 3:1 are AA thresholds for content, not a rule that each interactive state be specified. The "every interactive state" part rests only on Fluent's requirement for its own buttons. Fix: SHOULD.
    - `rules.md` `test-vectors-cover-pass-fail-inapplicable` (MUST). research.md says "supported at SHOULD". Its only claim, act-examples-outcomes, has the trust basis "the MUST binds ACT rules, not specifications in general". Fix: SHOULD.
    - `rules.md` `compliance-status-includes-inapplicable` (MUST). It cites only act-examples-outcomes, with the same ACT-only basis. `if-compliance` cites the same claim at SHOULD, and a status rule inside an optional section cannot sit higher than that section's evidence. Fix: SHOULD.
    - `rules.md` `tmpl-test-vector-id-format` (MUST). act-required-items requires the ACT rule's own identifier, not identifiers on its examples or test vectors. research.md puts test vectors at SHOULD. Fix: SHOULD.
    - **Places to change in step:**
      - Move all four from the MUST line of `a-complete-review-must-establish.md` to its SHOULD line.
      - Rewrite the matching `rationale.md` bullets, which say "hence MUST": "Contrast in every state" (line 10), "Three outcomes" (line 16), and "Tests from requirements" ("The identifier is MUST, as ACT requires it", line 15).
- R1.2: **Unmerged overlap** (criterion 5). `rules.md` `test-vectors-table` requires each vector's "identifier" and "the requirements it tests". Those duplicate `tmpl-test-vector-id-format` (the identifier) and `test-vectors-map-to-requirements` (the requirements a vector tests). `a-build-must-establish.md` line 52 repeats the overlap. Fix: either cut `test-vectors-table` down to the input and expected outcome, or merge the three into one rule at SHOULD and record the merged-away names in `renames.json`.
- R1.3: **`analytics-event-names-fit-platform-limits` is too weak and too broad** (question 4, criteria 2 and 3).
    - **Too weak.** research.md supports this rule at MUST "since the platform drops an event that breaks the limits". The rule it absorbs, `tmpl-analytics-events`, is contradicted and is rewritten at research's strength. Its prior SHOULD is old text, and old text is never evidence. Both halves of the merge therefore stand at MUST, and so does the merge. The `rationale.md` line 21 reason, "SHOULD, the strength of the template rule it absorbs", is wrong for the same reason.
    - **Too broad.** `rules.md` line 84 also applies Firebase's character set ("only in letters, digits and underscores, starting with a letter and with no dot") to every event on every platform. The Firebase and Google Analytics claims bind only events sent to those platforms.
    - **Fix.**
      - Make it a MUST scoped to events sent to Firebase Analytics or Google Analytics: 1 to 40 letters, digits or underscores, starting with a letter.
      - Update the matching lines in `rationale.md`, `what-a-reviewer-looks-for.md` and `a-build-must-establish.md` (line 72). Move it to the MUST line of `a-complete-review-must-establish.md`.
      - Note for the orchestrator: `rule_merges.py` reads the base's prior SHOULD for `tmpl-analytics-events` and will report this as merged above the lower strength. That is a defect in the tool, which treats old text as evidence, not a fault in the text.
- R1.4: **`what-a-reviewer-looks-for.md` contradicts or goes beyond the rules.** There are four instances:
    - Line 23, "listed oldest first", contradicts `change-history-latest-first`. Fix: "latest first".
    - Line 4, "`type: ingredient`", restates `if-type-field`, which the routing returned to the team. Fix: drop it, and leave the field list to the `ingredient-required-fields` slot.
    - Line 14, "hover and selected among them where they apply", fixes part of the `component-state-rows` slot's value (criterion 5). Fix: drop the clause.
    - Line 18, "what is out of scope and why", and line 15, "why accessibility is out of scope", demand a reason that no rule requires. `out-of-scope-cases-stated` requires only that the cases be stated, and the "why" comes from RFC 3552, which has no claim. Fix: drop "and why" on line 18, and on line 15 ask only that the section say accessibility is out of scope.
- R1.5: **`how-to-keep-the-rules.md` credits sources the research doesn't hold, and goes beyond its rules.** There are five instances:
    - Line 6 credits the no-data-collected line to "Google Play's Data safety form". The only Play claim, play-encryption-in-transit, is about encryption in transit. Fix: credit ReSpec's one-sentence "no new privacy or security concerns" example (respec-privsec-none-example), or drop the credit.
    - Line 10 says "GOV.UK's template does with empty fields on its website". No claim says this. Fix: drop the GOV.UK clause and keep the RFC Editor clause.
    - Line 8 ("out of scope for it and why"), line 14 ("and why") and line 35 ("out of scope, and why") demand a reason that no rule requires, as in the previous finding. Fix: drop "and why".
    - Line 54, the tool-table row "`type: ingredient` | JSON Schema `const`", fixes the value of `if-type-field`, which was returned to the team. Fix: drop the row, or make it name the team's `ingredient-required-fields` setting instead of a value.
- R1.6: **References with no research behind them** (criterion 2). `references.md` and `artifact.json` `meta.references` (they match, 55 entries each) list 11 sources that are neither a source nor a claim citation in `research/research.json`:
    - markdownlint MD025;
    - markdownlint MD041;
    - JSON Schema Validation 2020-12;
    - JSON Schema Core 2020-12;
    - Jekyll Front Matter;
    - the OpenFeature Flag Evaluation API;
    - the GOV.UK `*component-documentation-template` page;
    - HIG Typography;
    - Apple `Logger`;
    - `FirebaseAnalytics.Event`;
    - Media Queries Level 5.
    Fix: remove each from both lists, or add the claim it supports to the research.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/review.md:
- `# Review: ingredient-formatting`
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
