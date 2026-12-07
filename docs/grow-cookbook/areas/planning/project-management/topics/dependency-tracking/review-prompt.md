You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/dependency-tracking`.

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
- R1.1: `rules.md`, `track-dependency-availability-and-status` and `review-dependencies-at-regular-points`: two rules require the same practice and are left separate (criteria 5, merge; rule-ownership-and-strength `overlapping-rules-merge-at-lower-strength`). Both require a team to keep watching each dependency's status over time, and both cite `ntt-review-regularly`; the research states them as one practice ("Review dependencies regularly, because their status changes (ntt-review-regularly). Monitor fulfilment once work is under way (projectone-regular-monitoring)", research.md, "Review and report"). Monitoring a dependency "throughout its life" is the same activity as reviewing it at the points a cadence sets; the cadence rule is the narrower case and binds. Fix: merge them into one SHOULD rule that monitors each dependency's progress and status from agreement to fulfilment at the points the team's `dependency-review-cadence` sets, and controls the changes made to it. Cite the union of the two citations (`apm-monitor-throughout-life`, `projectone-regular-monitoring`, `ntt-review-regularly`, `azure-regular-review`, `kanban-guide-unblock-and-review`). Keep the survivor's name as the one the slot names, and point the `dependency-review-cadence` line in `## Slots` at it. Add the merged-away name to renames.json and update `a-build-must-establish.md`, `a-complete-review-must-establish.md` (the SHOULD list and the slot line) and `what-a-reviewer-looks-for.md` to match.
- R1.2: `rules.md`, `dependency-has-type-and-status` ("its timeline") and `dependency-has-need-by-date`: the same field is required twice under two names (criteria 5, merge; recipe-quality cross-recipe-consistency `must-adopt-established-terms`, no synonyms for one concept). The research equates APM's "timeline" with the date the dependency is needed by. `apm-agree-timelines-with-source` agrees the timeline "through specifying when required". research.md line 11 reads "Agree the timeline with the dependency's source", which is the guideline's `need-by-date-agreed-with-source`. The guideline's own example row has a Need-by column and no separate Timeline. Every instance: `rules.md` `dependency-has-type-and-status`; `intro.md` ("type, source, specification, timeline, status, … and a need-by date"); `a-build-must-establish.md` `dependency-has-type-and-status` line; `what-a-reviewer-looks-for.md` ("its source, specification, timeline and status … and a need-by date"); `recording-and-tracking-a-dependency.md` step 3 ("specification, timeline, owner and need-by date"). Fix: take "timeline" out of `dependency-has-type-and-status` and leave the date to `dependency-has-need-by-date`, or state in that rule that the dependency's timeline is its need-by date. Make the same change in each listed place.
- R1.3: `rules.md`, `stale-status-is-a-signal`: the SHOULD outruns its only claim (criteria 2 and 3). `linear-update-staleness` (trust 52, which the second check refuted as only partly supported) describes an optional feature of one tool: "Admins can enable update reminders"; Linear marks an overdue project update. The research says this is not a convention: "Only Linear makes a stale update visible on its own" (research.md, "How they compare"). One tool's optional feature is neither a mandating source nor a shared tool convention, so it supports a permission (rule-ownership-and-strength `strength-follows-evidence`). The sibling [risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63) holds the same Linear feature at MAY in `flag-overdue-risk-reviews`, so the two topics also disagree on one piece of evidence (cross-recipe-consistency). I checked every other rule for this class: SHOULD resting only on one tool's optional feature. `stale-status-is-a-signal` is the only instance. The flagging and linking rules rest on a convention all four trackers share, and the other single-claim SHOULD rules cite claims that state advice. Fix: lower the rule to MAY. Move it from the SHOULD list to the MAY list in `a-complete-review-must-establish.md`, write its `a-build-must-establish.md` line as "where used", and soften the matching sentence in `rationale.md` ("a stale status treated as a warning sign") and in `what-a-reviewer-looks-for.md` ("that an overdue update shows").
- R1.4: `rationale.md`, third paragraph: one sentence repeats what the paragraph has already said. "No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples." The preceding sentences already give the reason for each of the four slots, PRINCE2's per-project tolerances and the one-month example. Fix: delete the sentence.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/review.md:
- `# Review: dependency-tracking`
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
