You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-30. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/swift/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/swift/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/diff-3.md (the diff from the previous draft).

Run cookbook-project exactly as `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>`: for example
`/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines roles check cookbook/guidelines/implementing/language/swift`.

This is round 3 of at most 3: a scoped re-review, not a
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
- R2.1: `a-build-must-establish.md` and `a-complete-review-must-establish.md`, `should-throw-plain-error` (both lines changed this round): the bars restate two of the three typed-throws cases more narrowly than the rule and than `typed-throws-three-cases`, so code that keeps the rule fails its bar. Every instance:
      - build bar, "an error internal to a library's module or package": the claim and the rule say "a module or package", with no library. An internal error of an app's own module keeps the rule and fails the bar.
      - build bar, "only carries a generic closure's forwarded errors": the claim says "errors that come from user components", and the rule gives a closure parameter only as an example. A generic wrapper declared `throws(Base.Failure)`, which forwards its base iterator's errors and takes no closure, keeps the rule and fails the bar.
      - review bar, "only forwards the errors of a generic caller's components": the forwarding code is what is generic, not the caller.
    Fix: use the rule's own words in both lines: "an error that stays inside a module or package that always handles it" and "generic code that only forwards the errors of the caller's components". `look-for.md` already says this correctly.
- R2.2: `rules.md`, `should-unwrap-safely` (reworded this round): binding and chaining are now only examples, so the one thing the rule still asks is not to unwrap a possible `nil` by force, and `rationale.md` says so ("what the rule advises against is unwrapping it by force"). `should-not-force-unwrap` already requires that practice at the same strength, with the exception for a programmer error written in; `should-unwrap-safely` has that exception only in the rationale. This is an unmerged overlap (criterion 5). Instances: the two rules, and their paired lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`, which each test for force unwraps twice. Fix: merge `should-unwrap-safely` into `should-not-force-unwrap` at SHOULD NOT, keep its exception, add there that a possible `nil` is handled instead, for example with optional binding or optional chaining, and cite `unwrap-with-binding-or-chaining` too; merge the paired lines and the rationale sentences, and map the old name in `renames.json`. This keeps what R1.3 asked for: `??` stays unnamed and is not ruled out.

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

Then lint the artifact, `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines lint cookbook/guidelines/implementing/language/swift`, and include its
result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/review.md:
- `# Review: swift`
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
