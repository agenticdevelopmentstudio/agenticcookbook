You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/activity-triggers`.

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
- R1.1: `rules.md`, unmerged overlaps (criteria 5: two or more rules requiring the same practice left as separate rules). Every instance: (1) `load-by-activity-not-all` ("load the guidelines its current activity selects, not every guideline") and `trigger-filtered-on-demand` ("loaded just in time when the current activity's trigger selects them") require the same practice, both SHOULD; their build lines say the same thing twice. (2) `escalating-checkpoint-pattern` ("a fast check before each commit and a broader one at a later checkpoint") restates the whole of `pre-commit-checklist` (a small, fast set checked before every commit) and `pre-pr-audit` (a broader set checked before a change merges), all SHOULD. (3) `canonical-values-only` ("`triggers` SHOULD hold only values admitted to the trigger vocabulary … the candidate kept out of the vocabulary until its editors have reviewed and approved it"), `triggers-from-canonical-taxonomy` ("take its values from one trigger vocabulary … deciding first whether an existing value already covers it … with a nominated value used nowhere until then") and `candidate-values-marked-until-approved` ("held apart from the admitted values until the vocabulary's editors approve it") each require values only from the admitted vocabulary and/or the candidate held apart until approval; `favour-existing-trigger-values` repeats the "existing value already covers it" check that `triggers-from-canonical-taxonomy` gives the editor. All SHOULD. (4) `trigger-values-not-redundant` ("Two trigger values MUST NOT share a meaning") is the same constraint as `trigger-single-canonical-label` ("Each activity … MUST be represented by a single canonical value"), and `trigger-one-meaning-one-label` carries "one label" in its name while its body requires only one meaning, the label half being `trigger-single-canonical-label`'s. (5) `canonical-trigger-vocabulary` (SHOULD) restates, inside itself, "a single preferred value with an unambiguous, non-redundant definition and a scope note", which is the practice of the MUST rules `trigger-single-canonical-label` and `trigger-values-not-redundant` and of the SHOULD rule `trigger-scope-note-per-value`, so the same practice stands at SHOULD and at MUST. Fix: give each rule one distinct practice and record every merged-away name in renames.json: merge `trigger-filtered-on-demand` into `load-by-activity-not-all` (or the reverse); cut `escalating-checkpoint-pattern` down to the staging itself (checks escalate in breadth from checkpoint to checkpoint) or merge the two set rules into it at SHOULD; leave "only admitted values; nominate a candidate when none fits" to `canonical-values-only`, "one editor-kept vocabulary; the editor reviews each nomination, first for whether an existing value covers it" to `triggers-from-canonical-taxonomy`, "marked and held apart until approved" to `candidate-values-marked-until-approved`, and "use an existing value whenever one covers the activity" to `favour-existing-trigger-values`, deleting the repeats; reword `trigger-values-not-redundant` to what its claim says (every value has an unambiguous, non-redundant definition) so it no longer duplicates `trigger-single-canonical-label`, and rename `trigger-one-meaning-one-label` to a name that promises only one meaning (old name to renames.json and `rule_aliases`); strip the single-preferred-value, definition and scope-note clauses from `canonical-trigger-vocabulary`, leaving it the practice of keeping a controlled vocabulary as ISO 25964-1 recommends, cited to the claims that support that alone. Update the build lines, the review bar, the review focus and the rationale to match.
- R1.2: `rules.md` `retired-value-points-to-successor`, a rule above the strength of its weakest cited claim (criteria 3). It is SHOULD but cites `z3919-history-note-succession`, a permission ("the history note may also include … the term that succeeded the term"), which carries MAY. This is the only rule whose stated strength outruns a cited claim: every other rule was checked against its claims' wording. Fix: cite `z3919-retained-term-marked` alone ("a cross-reference to the new term should be provided"), which supports the SHOULD (claim: z3919-retained-term-marked), and move the succession claim to `history-note-records-succession`, which already cites it.
- R1.3: `rules.md`, rules below the strength their research supports. Every instance: (1) `repeat-runs-for-a-rate` is MAY, yet its one claim `skill-creator-split-and-repeat` (a tool convention: "running each query 3 times to get a reliable trigger rate") carries SHOULD in `hold-out-part-of-task-set` and `rerun-evaluation-after-trigger-text-change`, and a tool convention gives SHOULD under rule-ownership-and-strength's `strength-follows-evidence`. (2) `log-loaded-guidelines` is MAY, yet `cc-instructionsloaded-log` is an imperative recommendation from the host ("Use the `InstructionsLoaded` hook to log which … files are loaded, when they load, and why. This is useful for debugging"), trust basis "a recommendation for debugging". Fix: raise `repeat-runs-for-a-rate` to SHOULD, kept conditional ("where selection is not deterministic, each task SHOULD be run several times"), and `log-loaded-guidelines` to SHOULD scoped to its claim ("a loader SHOULD be able to log which guidelines it loaded, when and why, for debugging selection"), or state in the rationale why each stays below what its claim supports; move both names from the MAY line to the SHOULD line of `## A complete review must establish`. The other MAY rules were checked and sit at their claims' strength: `filter-only-when-corpus-outgrows-context` ("you can"), `query-union-of-triggers` and `old-value-matched-not-shown` and `administrative-changes-in-change-note` (descriptions of a mechanism, not advice), `check-cost-proportional-to-stakes` (a security-verification analogue), `history-note-records-succession` and `one-for-one-retag-automatically` (Z39.19 "may"), `indexing-experiments-expose-vocabulary-problems` (research.md: new at MAY).
- R1.4: `rules.md` `favour-existing-trigger-values`, a requirement its claims do not state (source-fidelity `must-not-invent-requirements`, criteria 2). "propose a new one only when the nomination states why no existing value covers it" puts on the nominator a stated justification no cited claim asks for: `z3919-editor-reviews-candidates` has the editor decide whether an existing term covers the new one, `z3919-nominate-candidate-term` asks only that a candidate be nominated when no term fits, and `so-internal-synonyms-prevent-overlap` is about synonyms. Every instance of the invented requirement: the rule, its build line ("every new value's nomination states why no existing value covers the activity"), `what-a-reviewer-looks-for.md` ("A new value proposed with no stated reason why no existing value covers the activity") and `adding-triggers-to-a-guideline.md` step 2 ("and why no existing value covers it"). Fix: write the rule as its claims give it (an author SHOULD use an existing value whenever one covers the activity and nominate a new one only when none does) and drop the stated-reason requirement from the build line, the review focus and the how-to (keeping, if wanted, the editor's own first decision, which is `triggers-from-canonical-taxonomy`'s).
- R1.5: `rules.md` `few-focused-triggers` and its build line, the rule names only the maximum of a slot that declares a range. `slots.md` defines `triggers-per-guideline` as "the most triggers a classified guideline carries, and the fewest", and `what-a-reviewer-looks-for.md` flags a classified guideline with "more triggers than the team's `triggers-per-guideline` allows, or none", but the rule says only "no more than the team's `triggers-per-guideline` allows" and the build line only "no more triggers than". Fix: have the rule and its build line require a count within the range `triggers-per-guideline` sets (no more than its most and no fewer than its fewest), so rule, slot, build bar and review focus agree.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/review.md:
- `# Review: activity-triggers`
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
