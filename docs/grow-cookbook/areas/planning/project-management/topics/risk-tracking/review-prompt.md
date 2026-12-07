You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/risk-tracking`.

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
- R1.1: slots.md, rules.md, a-build-must-establish.md, a-complete-review-must-establish.md, keeping-a-risk-register.md, what-a-reviewer-looks-for.md (and artifact.json `rule_aliases`): the three slots are not under the names routing.md gives them. Routing says to declare `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` in `## Slots`. The guideline instead declares `risk-review-cadence`, `response-from-team-vocabulary` and `escalate-risks-beyond-tolerance`, which are the names of the rules that use the slots. So each slot's identifier is also a rule name, and a rule ends up naming itself ("its `response-from-team-vocabulary`"). Every instance: slots.md, all three items; rules.md, `risk-review-cadence` ("at its `risk-review-cadence`"), `response-from-team-vocabulary` ("its `response-from-team-vocabulary`") and `escalate-risks-beyond-tolerance` ("the team's `escalate-risks-beyond-tolerance`"); a-build-must-establish.md, the lines for those same three rules; a-complete-review-must-establish.md, the slot line; keeping-a-risk-register.md, step 4 (`response-from-team-vocabulary`) and step 6 (`risk-review-cadence`, `escalate-risks-beyond-tolerance`); what-a-reviewer-looks-for.md, the last sentence. draft.md uses the correct routing names everywhere. The split into parts rewrote them, because renames.json and artifact.json `rule_aliases` map the three slot names to rule names and the alias rewrite was applied to the slot identifiers too. Fix: restore `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` as the slot identifiers and in every slot reference listed above, and remove those three slot names from artifact.json `rule_aliases` so the next split does not rewrite them again (see the next finding).
- R1.2: docs/.../risk-tracking/renames.json: the file has the wrong entries. It lists the three slot names (`risk-review-interval`, `risk-response-vocabulary`, `risk-tolerance-threshold`). current.md had no rule by any of those names, so nothing was renamed or merged away, and these entries are what made the alias rewrite above clobber the slot identifiers. It also leaves out five verdict rules that the guideline really does carry under new names: `risk-identification-and-attention-flagging` → `identify-risks-from-any-source`, `link-concerns-to-related-elements` → `risk-names-what-it-concerns`, `concern-has-status-and-raiser` → `risk-names-its-raiser`, `no-concern-open-without-review` → `no-open-risk-without-review`, and `risk-response-triage` → `response-from-team-vocabulary`. Criterion 4 requires each of these in renames.json; artifact.json `rule_aliases` already has all five. Fix: add the five rule renames to renames.json and drop the three slot-name entries.
- R1.3: rules.md `escalate-early-without-blame` and its a-build-must-establish.md line: the timing part goes beyond the claims the rule cites. The rule says a team SHOULD escalate a risk "as early as it can", and the build line goes further, saying each escalated risk was escalated "when its exposure was first seen". The rule's only "earlier is better" support is prince2-escalation-not-failure, which the second check refuted on exactly this point: its "the earlier ... the more time" sentence is about issues, not risks. orange-book-timely-escalation says only "timely", and ptc-escalate-multi-team-risks covers only which level a risk goes to. No other rule has this problem. `escalate-risks-beyond-tolerance` says "in good time", which its cited claims support, and prince2-escalate-when-tolerance-threatened ("alerted as early as possible", which applies to risks) is cited only there. Fix: either cite prince2-escalate-when-tolerance-threatened on `escalate-early-without-blame`, or reword the timing to "in good time". Either way, change the build line to match the rule (for example "escalated in good time, not held back"), not "when its exposure was first seen".
- R1.4: rules.md `track-risks-in-the-team-tracker` (criterion 2): no rule cites the claim scrum-controls-risk-by-iteration, although a `supported` verdict (`track-risks-in-the-team-tracker`) names it. rationale.md relies on it ("The Scrum Guide prescribes no register at all and controls risk through short iterations"), but no rule cites it, so a supported claim is left without a rule. Fix: add scrum-controls-risk-by-iteration to the citation of `track-risks-in-the-team-tracker`. The rule stays MAY, and its trust basis ("supports tracking risks inside the team's normal flow only indirectly") fits an option.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/review.md:
- `# Review: risk-tracking`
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
