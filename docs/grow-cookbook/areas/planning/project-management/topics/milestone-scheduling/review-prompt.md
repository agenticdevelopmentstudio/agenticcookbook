You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/milestone-scheduling`.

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
- L2.1: Lossless failure: "The dependency chains hold no cycle, as shown by a topological sort of the exported links, and any cycle found was reported." (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): The review bar now accepts any team cycle-check-method, with a topological sort of the exported links only as an example, so the fixed requirement that a topological sort shows the chains acyclic is weakened; check-chains-for-cycles and slots.md cycle-check-method carry topological sort only as the default the team may change, and no rule or part carries it as fixed (it follows the returned rule check-chains-by-topological-sort).
- L2.2: Lossless failure: "Every update is taken against a valid status date, on a regular cadence, and progress is tracked more often than it is reported." (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): Kept: valid status date and regular cadence; lost: the unconditional requirement that progress is tracked more often than it is reported, which the review bar now asks only 'where the team chose to'; consider-tracking-more-often-than-reported carries it at MAY only, and no rule or part carries it unconditionally (it follows the replaced rule track-more-often-than-reported).
- L2.3: Lossless failure: "Export the links and run the cycle check below." (moved to ['building-a-milestone-schedule']): judged fail by independent judge (opus): The step now exports the links and runs the topological-sort check only 'with a topological sort', as one choice of the team's cycle-check-method, so the unconditional instruction is weakened; check-chains-for-cycles and slots.md carry topological sort only as the changeable default, and no rule or part carries it unconditionally (it follows the returned rule check-chains-by-topological-sort).
- L2.4: Lossless failure: "GAO is written for large government programmes; the rules carry most of its practice at SHOULD, and its schedule risk analysis is a MAY, since few software teams run one." (moved to ['rationale']): judged fail by independent judge (opus): Kept: GAO is for large government programmes, most practice at SHOULD, schedule risk analysis at MAY; lost: the reason 'since few software teams run one', which rationale replaces with NASA counting it as one of several sizing methods; no rule or part carries the old reason.
- L2.5: Lossless failure: "Jira does not stop one being made and Atlassian's advice is to detect it afterwards, while Microsoft Project offers to cancel the action, so a topological sort the team runs itself is the dependable check.": judged fail by independent judge (opus): Says more than the prior quote of check-chains-by-topological-sort: the tracker facts that Jira does not stop a cyclic link, Atlassian advises detecting it afterwards and Microsoft Project offers to cancel the action; these are carried by rationale (Jira, Atlassian) and checking-the-chains-and-finding-the-critical-path (Microsoft Project offers to cancel), not by the prior quote.
- L2.6: Lossless failure: "No source makes either a must-hold check.": judged fail by independent judge (opus): Says more than the prior quote of milestone-has-status-and-target-date, which is itself a MUST: it states that no source makes either that rule or blocked-milestone-has-issue-or-concern a must-hold check; rationale carries this ('Three rules are SHOULD or MAY because their sources go no further' and the source reasons after it), the prior quote does not.
- L2.7: Lossless failure: "**critical-chain-is-an-option**: A team MAY schedule by critical chain, which centres on keeping resources at a constant utilisation, instead of by critical path, which centres on the activities. (claim: critical-path-vs-critical-chain)" (moved to ['critical-chain-is-an-option']): judged fail by independent judge (opus): Kept: critical chain is a MAY alternative to activity-centred critical path, and resource-based; lost: that it centres on keeping resources at a constant utilisation, which critical-chain-is-an-option now replaces with buffers; no rule or part carries constant utilisation (claim critical-path-vs-critical-chain's basis says no source states it).
- L2.8: Lossless failure: "A cycle in the dependency chains; no topological-sort check over the exported links; a failed check that does not name its cycle." (moved to ['what-a-reviewer-looks-for']): judged fail by independent judge (opus): Kept: a cycle in the chains and a failed check that does not name its cycle; weakened: the missing topological-sort check over the exported links is now only a missing check by the team's cycle-check-method; check-chains-for-cycles and slots.md carry topological sort only as the changeable default, and no rule or part carries it as fixed (it follows the returned rule check-chains-by-topological-sort).
- L2.9: Lossless failure: "A schedule left without regular updates, or progress tracked no more often than it is reported." (moved to ['what-a-reviewer-looks-for']): judged fail by independent judge (opus): Kept: a schedule left without regular updates; weakened: progress tracked no more often than reported is now a finding only where the team chose to track more often; consider-tracking-more-often-than-reported carries it at MAY only, and no rule or part carries it unconditionally (it follows the replaced rule track-more-often-than-reported).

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/review.md:
- `# Review: milestone-scheduling`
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
