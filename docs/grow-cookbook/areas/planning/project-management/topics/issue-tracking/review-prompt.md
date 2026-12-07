You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/issue-tracking`.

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
- R1.1: `what-a-reviewer-looks-for.md` line 4 and `triaging-a-new-issue.md` step 4 still carry the earlier text of `define-issue-severity-levels`, which the research left without a source (research.md: "No source says a regression's severity is neither raised nor lowered by its being a regression"; the rationale says the same). Instances: (1) the review focus flags "levels judged by something other than impact, such as being a regression"; (2) the how-to assesses severity "whoever filed it and whether or not it is a regression". Both put back the unsupported "regression does not change severity" requirement in parts a reviewer and a builder act on. Fix: in the review focus, end the item at "levels judged by something other than impact" (the unmarked regression is already flagged in the next item); in step 4, drop "and whether or not it is a regression" (the step already marks the regression in its own field, which is what `mark-regressions-explicitly` asks).
- R1.2: `closing-an-issue.md` contradicts the rules it shows how to keep. Instances: (1) step 1 confirms the fix "by the reporter, a named verifier or a test", but `verify-resolution-before-close` names only the reporter or a named verifier (claims `verify-resolution`, `only-opener-closes`), and the rationale says this research does not support a test; (2) step 4 tells "its stakeholders" how the issue was resolved, but `communicate-resolution-to-stakeholders` names the reporter, and the rationale says the sources speak of the reporter, not wider stakeholders. Fix: step 1 "Confirm the fix, by the reporter or a named verifier."; step 4 "Tell its reporter how it was resolved, where the project does so."
- R1.3: The review parts are stricter than `escalate-unresolved-after-time-limit`, which lets an issue past the agreed point be escalated for review *or* have its staying open justified (claim `open-severe-issues-reviewed-past-limit`; the build bar line says "escalated for review or justified"). Instances: (1) `a-complete-review-must-establish.md` line 6, "every issue unresolved past the agreed time was escalated by it"; (2) `what-a-reviewer-looks-for.md` line 9, "an issue unresolved past the agreed time and not escalated". A reviewer would fail a justified open issue the rule allows. Fix: "…was escalated for review or its staying open justified" and "…neither escalated nor justified".
- R1.4: `rationale.md`, last paragraph: "so `defect-has-severity-every-issue-has-status`, a MUST, is merged into `defect-has-severity-every-issue-has-status` at SHOULD" names the survivor as its own merged-away rule. The contradicted MUST rule was `issue-has-severity-and-status` (renames.json maps it to the survivor). Fix: "so `issue-has-severity-and-status`, a MUST, is replaced by `defect-has-severity-every-issue-has-status` at SHOULD".
- R1.5: `link-issues-to-findings` keeps the team's term in its name. research.md asks that the rewritten rule "name the records that raised the issue in general, without a team's words", and `rationale.md` says the rule "no longer uses that term", but the rule name (in `rules.md` and the build-bar line) still says "findings", so the rationale's statement is false of the text. Fix: rename the rule to a general name such as `link-issues-to-related-records` in `rules.md` and `a-build-must-establish.md`, add `"link-issues-to-findings": "link-issues-to-related-records"` to renames.json (and `rule_aliases` as cookr keeps them), and keep the rationale's sentence true of the new name.
- R1.6: The informative parts state facts the research does not hold, with nothing marking them as the earlier research's. Instances: (1) `examples.md`, "Atlassian uses three levels, Critical, Major and Minor"; (2) `rationale.md` paragraph 2, "Mozilla's four levels and Atlassian's three" (no Atlassian severity scale in research.json); (3) `rationale.md` paragraph 1, "Mozilla, Linear and Chromium all give it an explicit owner" (claim `triage-has-named-owner` is Mozilla and Linear; Chromium is in no claim); (4) `rationale.md` paragraph 2, "GitHub ships neither by default (teams add them as labels or a project field), and Linear has a fixed five-level priority and no severity" (research holds Jira's priority-only scheme and Linear's five priority levels, nothing on GitHub or Linear lacking severity); (5) `rationale.md` paragraph 4, "Jira, GitHub, Google Issue Tracker and FogBugz all record why an issue closed" (claim `resolution-reason-from-fixed-set` is Jira, GitHub and Google; FogBugz is in no claim). Fix: drop each unsupported item or restate it from the claims (for (3) "Mozilla and Linear", for (5) "Jira, GitHub and Google Issue Tracker"), or mark it explicitly as what the earlier research found.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/review.md:
- `# Review: issue-tracking`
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
