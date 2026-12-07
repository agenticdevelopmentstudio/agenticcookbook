You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/principle-formatting`.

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
- R1.1: `how-to-keep-the-rules.md` bullet 2 and `rationale.md` (`pf-single-title`, last sentence) both treat Q12 as an open owner question. Q12 is not open. The area plan records it as ruled (`docs/grow-cookbook/areas/cookbook/authoring/area-plan.md`, line 118: "Ruled (Q12): where research on principle-formatting or guideline-formatting finds against `conventions.md`, `conventions.md` changes to match the research"). The two places say different wrong things:
    - The how-to says the conventions keep both a front-matter `title` and an H1 "until the owner decides (research Q12)". It also tells the author to set MD025's front-matter option for that case. That switches off the check that `pf-single-title` and `pf-format-checks-tool-enforced` name, so the informative part contradicts two normative rules. This also breaks the guideline's own `no-conflicting-instructions`.
    - The rationale calls the clash "the owner's open question (Q12)".
    - **Fix:** say that Q12 is ruled and the research governs. In the how-to, tell the author to give a principle its one title in the front matter, with no `# Title` H1, and to keep MD025 at its default. Drop the advice to change the option. In the rationale, replace "the owner's open question" with the ruling.
    - **Routed by the orchestrator, not this topic's to fix:** `guide/introduction/conventions.md` (line 84, "~120 chars"; line 103, "intro.md the `# Title`") and cookr's compile, which emits the `# Title` H1 from `intro.md`, change to match under Q12.
- R1.2: `rules.md` has three pairs of rules that require the same practice but were left as separate rules. All are SHOULD, so a merge keeps SHOULD. The instances:
    - **(a)** `pf-bullet-list-shape` ("two to seven fairly short items of one structure") repeats `pf-bullet-sentence-form` ("Every bullet of a principle SHOULD share one structure"). Both cite `ms-list-consistent-structure` and `google-list-parallel`. The repeat also appears in their lines in `a-build-must-establish.md` and `what-a-reviewer-looks-for.md` ("of mixed structure").
    - **(b)** `pf-only-what-the-agent-lacks` repeats `pf-format-checks-tool-enforced` ("not left to the principle's prose or to a reviewer"). The repeated clauses are "leaving formatting and lint checks to tools rather than to the agent, and its text SHOULD hold only guidance no tool can check". This is the merged-in `pf-text-holds-untooled-guidance`.
    - **(c)** `standard-one-source-per-topic` repeats `standard-link-detail-not-copy` ("be linked from the principle, not copied in"). The repeated clause is "other artifacts SHOULD point to that copy, so the same guidance is never stated twice". It is the same practice seen from the other side, and both cite `wtd-pointers-not-copies` and `rules-reference-not-copy`.
    - **Fix:** state each practice in one rule.
      - (a): drop "of one structure" from `pf-bullet-list-shape`, together with its `ms-list-consistent-structure` and `google-list-parallel` citations, and from its build and reviewer lines.
      - (b): drop the two tool clauses from `pf-only-what-the-agent-lacks`, and move `context-eng-formatting-less-important` and `rules-linter-not-style-guide` to `pf-format-checks-tool-enforced` where they back it.
      - (c): limit `standard-one-source-per-topic` to one folder per topic, and leave linking to `standard-link-detail-not-copy`.
      - Map any name merged away in `renames.json`.
- R1.3: `rules.md` `standard-roled-parts` says a principle "SHOULD give each part a role". `roles-intro-history-unroled` says the intro and change history "SHOULD NOT carry a role". The how-to already says "every part but the intro and the change history". The rule text contradicts its sibling rule, and the build line ("each part of a principle ... has a role") repeats the contradiction. **Fix:** write "each part but the intro and the change history" in `standard-roled-parts` and in its line in `a-build-must-establish.md`.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/review.md:
- `# Review: principle-formatting`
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
