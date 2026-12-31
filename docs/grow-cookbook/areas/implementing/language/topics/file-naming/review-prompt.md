You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-30. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/file-naming/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/file-naming/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/diff-2.md (the diff from the previous draft).

Run cookbook-project exactly as `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>`: for example
`/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines roles check cookbook/guidelines/implementing/language/file-naming`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/recipe-quality/:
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
6. Frontmatter: the author updates `summary` (one line that says what the
   new text covers and when it applies, as conventions.md has it), `tags`,
   `platforms` and `related` to match the new guideline. The summary has no
   size limit (cookbook-project cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookbook-project guidelines bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

The findings still open, to rule on:
- R1.1: `intro.md`, first paragraph ("then the name its language's published convention gives it, and only then the team's own style"): this order contradicts `should-follow-language-file-conventions`, which lets the project's own style guide replace the published convention, as `project-guide-beats-pep8` says and as step 2 of `naming-a-new-file-or-directory.md` repeats. A reader who takes only the intro would never let a project guide outrank PEP 8. This is the only place that states the order without the exception. Fix: add it, for example "then the name its language's published convention gives it, unless the project's own style guide replaces that, and only then the team's `file-name-style`".
- R1.2: `rules.md`, `should-make-case-only-renames-through-git`: the SHOULD covers the method as well as the outcome ("so that Git records it: with `git mv` for a file, and in two renames through a temporary name for a directory…"), but `rationale.md` says "Any other way that leaves the new name recorded in Git serves the same end", so the method is not required. The rule's lines in `what-a-reviewer-looks-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md` test only the outcome, so all three are narrower than the rule: a rename recorded another way passes them and departs from the rule. A keyword that imposes a method nobody requires is also against `keywords-impose-no-method` and `must-describe-observable-behavior`. Fix: require only that Git records the rename, and give the commands as examples ("such as with `git mv` for a file, or in two renames through a temporary name for a directory or for a change Git has already missed"). The three lines then match as they stand.
- R1.3: Lines that test less than their rule, two instances. (1) `should-name-files-for-their-contents`: the rule and its look-for line rule out an empty word such as `Util`, but the lines in `a-complete-review-must-establish.md` and `a-build-must-establish.md` leave that out, so a name such as `http_header_util.h` passes both bars and breaks the rule. Fix: add "and has no empty word such as `Util`" to both bars. (2) `should-check-import-case-automatically`: the rule and both bars want the check on, but the line in `what-a-reviewer-looks-for.md` catches only a check "the project turns off", so it misses one that the project's tools offer and nobody has enabled. Fix: "a check of import case that the project's tools offer and that is not on".
- R1.4: `rationale.md`, **Existing names** ("Google's JavaScript guide has brand new files follow its style whatever their neighbors do, which is why the permission stops where renaming is feasible"): the reason is attributed to the wrong source. `google-js-new-files-use-guide` says nothing about whether renaming is feasible. The limit comes from `google-docs-match-existing-directory` ("not feasible to change everything") and `wordpress-match-existing-names` ("If you cannot change existing filenames"). The research also says the JavaScript statement is about code style as a whole and does not change the advice on names. Fix: credit the limit to the two documentation guides, and give the JavaScript guide as the source that pulls the other way, about code style in general, and so a reason not to make matching the neighbors a recommendation.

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

Then lint the artifact, `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines lint cookbook/guidelines/implementing/language/file-naming`, and include its
result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/review.md:
- `# Review: file-naming`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the lint's result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.
