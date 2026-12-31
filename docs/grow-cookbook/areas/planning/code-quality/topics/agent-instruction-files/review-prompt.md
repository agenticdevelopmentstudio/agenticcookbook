You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-31. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/planning/code-quality/agent-instruction-files/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/planning/code-quality/agent-instruction-files/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/diff-2.md (the diff from the previous draft).

Run cookbook-project exactly as `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>`: for example
`/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines roles check cookbook/guidelines/planning/code-quality/agent-instruction-files`.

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
- R1.1: `rationale.md`, **Length** (`should-stay-concise`, `should-set-instruction-file-size-limit`): two statements do not match the research. (a) "nothing here says that a long file can degrade task success" is false against claims this guideline cites: `copilot-review-1000-lines` says that beyond about 1,000 lines "the quality of responses may deteriorate", and `kimi-32-kb-warning` says large files "may impact performance". What the research supports is that no study read has shown such an effect. (b) "one practitioner reports the failure mode that bloated instruction files get partially ignored" keeps the prior text's word "bloated"; `humanlayer-irrelevant-content-ignored` is about content that is not universally applicable to the tasks at hand, not about size, and it is an assertion, not a reported observation. Fix: say that vendors warn of worse results from long files but no study read here has shown it, and that one practitioner says content that does not apply to most tasks makes Claude more likely to ignore the file's instructions.
- R1.2: `rationale.md`, **Deleting instructions** (`should-delete-obsolete-instructions`): the opening sentence, "Note this is a practitioner heuristic, not a settled empirical result; the durable principle is signal-to-noise", is the prior text word for word. "This" has nothing to refer to, no claim states a signal-to-noise principle, and "practitioner heuristic" misdescribes the rule's evidence, which is vendor and convention-owner advice (`claude-review-remove-outdated`, `aaif-remove-dead-instructions`, `aaif-remove-the-obvious`, `aaif-ask-if-it-changes-action`) plus a study's conclusion (`study-only-additional-instructions`). Fix: replace it with the reason those claims give: an instruction earns its place only if knowing it changes what the agent does; Anthropic and the convention's owner advise removing the rest, and Gloaguen et al. conclude that a file should hold only what the codebase does not. Record the revision and its claims for the lossless check.
- R1.3: `look-for.md`: two lines are wider than their rules, so a reviewer would report what the rule allows. (a) `should-ship-root-instruction-file`: "or one under a name that some agent used there does not read" also catches a root `AGENTS.md` in a repository where one agent, such as Gemini CLI with its default setting, reads another name. The rule and both bars accept `AGENTS.md` without that condition. Fix: "no instruction file at the root of a repository agents work in, or only one that is not `AGENTS.md` and whose name some agent used there does not read". (b) `should-state-out-of-scope`: "a restricted path that is not named or lacks the thing to change instead" drops the "where there is something" of the rule and both bars, so it catches a production config that has no alternative to edit. Fix: add "where there is one".
- R1.4: `intro.md`, first paragraph, and the `summary` in `artifact.json`: both give an import or a symbolic link as the only ways to share the text, and the intro adds "not by a second copy". `should-share-one-canonical-file` also accepts a setting that names the file and files generated from the one source, and a generated file is a second copy. The overview therefore excludes two ways the rule allows. Fix: in the intro, "are given the same text by a means they support, such as an import or a symbolic link, not by a second copy edited by hand"; in the summary, "sharing one text between agents, such as by import or symbolic link".
- R1.5: `rules.md`, `should-put-the-wrapper-beside-every-agents-md` (with its lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`, and its rationale): the condition "where a repository has a `CLAUDE.md`" is wider than the cited claims, and no reason to depart covers the difference. `claude-md-hides-agents-md` and `claude-reads-agents-md-by-default` hide an `AGENTS.md` only when a `CLAUDE.md` is in the working directory or above it. With a `CLAUDE.md` only in `packages/api/`, a session in `packages/web/` still reads `packages/web/AGENTS.md`, yet the rule asks for a wrapper there. Fix: keep the rule's simple form, which research.md supports, and add this case to the rationale as a reason to depart: an `AGENTS.md` that no session reads with a `CLAUDE.md` in its working directory or above it needs no wrapper.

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

Then lint the artifact, `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines lint cookbook/guidelines/planning/code-quality/agent-instruction-files`, and include its
result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/review.md:
- `# Review: agent-instruction-files`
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
