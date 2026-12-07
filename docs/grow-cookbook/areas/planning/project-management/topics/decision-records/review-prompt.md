You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/decision-records`.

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
- R1.1: `rules.md`: four rule names promise practices their text does not require, so two names read as duplicates and two point at other rules' practices (recipe-quality cross-recipe-consistency, must-name-differing-concepts-distinctly). Every instance: (1) `capture-rationale-alternatives-and-decider` requires only the reason for the decision; alternatives are `alternatives-are-recorded` and the decider is `decision-has-rationale-and-decider`. (2) `decision-has-rationale-and-decider` requires only naming who decided; the rationale is the rule above, so the two names both say "rationale and decider". (3) `decisions-findable-and-linked` requires an open store that keeps history; linking is `decision-links-to-its-work`. (4) `supersession-links-both-ways` requires only the superseded record's status to link to its replacement, one way; the new record naming the old is `acknowledge-contradicted-decisions`. Fix: rename each to what it requires (for example `record-gives-rationale`, `record-names-decider`, `store-decision-log-openly-with-history`, `superseded-record-links-to-replacement`), carry the new names into `a-build-must-establish.md` and `a-complete-review-must-establish.md`, and write `renames.json` with one `"old-name": "new-name"` entry each.
- R1.2: `rules.md`, "Changing a decision": the same practice is required by more than one rule, left as separate rules (criteria 5, merge). Every instance: (1) "a changed decision is written as a new record that supersedes the old one" is required by both `acknowledge-contradicted-decisions` ("write the change as a new record") and `supersede-never-edit-accepted-records` ("a changed decision is proposed as a new record that, once accepted, supersedes the old one"), on the shared claims `aws-accepted-immutable-supersede`, `aws-immutable-after-accept-or-reject` and `azure-append-only-supersede`. (2) "the old record's status points to its replacement" is required by both `supersede-never-edit-accepted-records` ("whose status alone is updated to point to it") and `supersession-links-both-ways`. All are SHOULD, so no strength is at stake. Fix: give each practice one rule: narrow `supersede-never-edit-accepted-records` to "An accepted decision record SHOULD NOT be edited to change its decision; only its status changes", leaving the new record to `acknowledge-contradicted-decisions` and the link to `supersession-links-both-ways` (or merge them and list the merged-away names in `renames.json`).
- R1.3: `a-build-must-establish.md`, line `record-decision-when-made`: the line checks what its rule does not say and contradicts a sibling rule. "each record's date is the date its decision was made, not a later one" contradicts `record-decision-date`, which allows the date the decision was "made or last updated" (`madr-date-field`: "when the decision was last updated"); "the log's first record dates from the start of the work, unless the log was started on an existing system and its earlier records are marked as backfilled" adds a backfill-marking condition no rule states. It is the only build line that goes beyond its rule. Fix: "each record was written when its decision was made, and the log was started when the work it covers started and has been kept up since."
- R1.4: `rules.md`, `record-decision-when-made`: one rule bundles two independent practices under two SHOULDs, recording each decision when it is made (`ghblog-capture-at-time`, `zimmermann-do-not-defer`) and starting the log when the work starts and keeping it for the work's lifespan (`azure-start-at-onset`); a record can pass one and fail the other (recipe-quality behavioral-requirements, must-not-bundle-behaviors-into-one-requirement). It is the only rule with two separately testable practices. Fix: split it into two named rules, `record-decision-when-made` (timing of each record) and a new rule for starting and keeping the log with the work (for example `start-decision-log-with-the-work`, claim `azure-start-at-onset`), each with its own build-bar and review-bar line.
- R1.5: `rationale.md`, second paragraph: "Most rules are recommendations because the sources disagree on the template … so the research supports naming the decider and recording alternatives as recommendations" gives a reason the research does not. research.md puts the strength on the sources' own wording: AWS and Fowler state the practices at "should", Azure as an imperative inside advisory guidance, Nygard at "may", and only PEP 1 says "must", inside its own process (recipe-quality source-fidelity). Fix: say the rules are SHOULD because the sources that state them state them as recommendations, and cite that instead of template disagreement.
- R1.6: `intro.md`, first paragraph: "the old record's status should link to its replacement" uses a lowercase "should" for a requirement, in an intro that otherwise states the rules in plain present tense (recipe-quality behavioral-requirements, must-write-rfc-keywords-in-all-caps / must-not-treat-lowercase-keywords-as-normative). It is the only lowercase keyword in the guideline. Fix: "and the old record's status links to its replacement."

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/review.md:
- `# Review: decision-records`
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
