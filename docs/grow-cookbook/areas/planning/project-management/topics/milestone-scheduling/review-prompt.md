You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/milestone-scheduling/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/milestone-scheduling`.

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
- R1.1: rules.md, `consider-tracking-more-often-than-reported` (and every part that carries it): the rule is at SHOULD ("SHOULD consider tracking…"). Its only claim, `consider-tracking-finer-than-reporting`, has a `trust.basis` that says "GAO's wording is 'should consider', an option to weigh, which supports MAY, not SHOULD". The prior claim was also marked contradicted in strength because the claim "supports MAY". The routing says to write the replacement "at the strength research.md says they support". So the rule outruns its claim, which breaks criteria 2 and 3. The same strength shows up as a requirement in three other parts: a-build-must-establish.md ("tracking progress more often than it is reported was considered"), a-complete-review-must-establish.md (the status-date bullet: "and tracking progress more often than it is reported was considered") and what-a-reviewer-looks-for.md ("or no thought given to tracking progress more often than it is reported"). Fix: write the rule at MAY, e.g. "A team MAY track progress in the schedule more often than it reports it, for example weekly when the reporting period is monthly. (claim: consider-tracking-finer-than-reporting)". Reword the build-bar line to "where the team tracks more often than it reports, …" (or a neutral statement), take the clause out of the review bar and drop it from the reviewer focus. Also update the rationale sentence that explains the rewrite: it should say the rule is now a MAY. I checked every other rule for this class against its claims' `trust.basis` and found one more, `at-risk-milestone-names-its-risk`, below.
- R1.2: rules.md, `at-risk-milestone-names-its-risk`: the rule is SHOULD, and it cites `github-status-updates`. That claim's `trust.basis` says the update message "is optional ('can also contain'), so it supports naming a reason as a permitted practice, not a required one". Naming the risk is exactly the practice this rule requires, so its weakest cited claim supports only MAY for it (criterion 3). Fix: drop `github-status-updates` from this rule's citation. `schedule-narrative-explains-changes`, `variance-root-cause-and-impact`, `linear-project-health-updates` and the PRINCE2 claims carry the SHOULD. The claim stays cited by `identify-at-risk-or-blocked-milestones` and `status-update-carries-status-and-target-date`, where it supports carrying a status. The other choice is to lower the rule to MAY.
- R1.3: rules.md, `status-update-carries-status-and-target-date` and `explain-every-milestone-date-change`: two rules require the same practice, which is a finding under criterion 5 (merge). The first requires each status update to carry "the status of the target date". The second requires each status update to "give the status of the key milestone dates, the finish date included". The target ship date is the finish date, and both rules cite `schedule-narrative-explains-changes` for it. The bars repeat the overlap: the review bar's "carries a status and the status of the target date" is a separate bullet from "every change to a key milestone date … is explained". Fix: in `status-update-carries-status-and-target-date`, keep only the update's own status (On track, At risk, Off track) and the optional milestone date, and leave the date's status to `explain-every-milestone-date-change`. If the two rules are merged instead, record the merged-away name in renames.json. Both are SHOULD, so the strength does not change. Bring the build-bar, review-bar and reviewer-focus lines into line with whichever fix is chosen.
- R1.4: rationale.md, paragraphs 2, 5 and 6: the rationale mangles rule names and carries history that this research does not hold.
    - (a) Old rule names were overwritten by the new ones, so three sentences say nothing:
      - "required one in `check-chains-for-cycles`; … and the rule is `check-chains-for-cycles`": the old rule was `check-chains-by-topological-sort`.
      - "Two rules were kept word for word from projectteam's checks …: `status-update-carries-status-and-target-date` and …": the old rule was `milestone-has-status-and-target-date`.
      - "`consider-tracking-more-often-than-reported` was contradicted too … so the rule is now `consider-tracking-more-often-than-reported`": the old rule was `track-more-often-than-reported`.
    - (b) Paragraph 5 ("An earlier second check found twelve claims supported only in part …", including "GAO does not call either a 'common error'" and "Microsoft Project's cancel option (not stated as the default)") is carried from the current text. Nothing in this topic's research.json or second-check.md records it. The brief says to write from the research alone, never the old text (source fidelity).
    - (c) Paragraph 6 still lists "The owner's open questions" as the frame, but owner-list.md has no splits and no open questions.
    - Fix: name each old rule by its old name (as renames.json maps them), cut the earlier-second-check list down to what this research's second check found (the Jira flag and rolling wave, already stated), and say the open questions were settled by the routing, in one sentence.
- R1.5: intro.md and rationale.md, the reference to the project-record-linking guideline; artifact.json `related`: both parts name "the general convention for linking project records by its own guideline" and "the project-record-linking guideline" in plain text. That guideline exists in the cookbook (`adc.guideline.planning.project-management.project-record-linking`, id `23e55c7c-c16e-40d1-88a0-4b51148d2660`), but neither part links it and `related` leaves it out (criterion 6; cross-recipe-consistency). Fix: link it in both parts as `[adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660)` and add the UUID to `related`.
- R1.6: what-a-reviewer-looks-for.md, the cycle bullet: "(earlier, no topological-sort check over the exported links)" gives the reviewer the old value of the `cycle-check-method` slot as something to look for. That reads as a rule fixing the slot's value, which criterion 5 makes a finding. Fix: delete the parenthetical, leaving "no check over the links by the team's `cycle-check-method`".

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
