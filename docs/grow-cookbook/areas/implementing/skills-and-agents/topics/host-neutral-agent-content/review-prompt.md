You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-31. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/diff-2.md (the diff from the previous draft).

Run cookbook-project exactly as `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>`: for example
`/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines roles check cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`.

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
- R1.1: `slots.md`, `host-sharing-mechanism`, with `ways-to-share-one-body.md`: the permitted values are a directory, a symbolic link to the skill folder, and a generated copy or file. They leave out an import, which `should-not-depend-on-symlinks-in-windows-clones` itself offers in place of a link (claim `anthropic-import-instead-of-link-on-windows`), so a team that follows that rule cannot state its mechanism in the slot. The link value also names only a skill folder, although the guideline covers instructions and other text. The table of ways has no import row either. Fix: add an import, where the host has one, to the slot's values; let the link value cover shared content that is not a skill; add a dated import row to the table, saying that the source describes it for the root instruction file.
- R1.2: `rules.md`, `should-name-exact-external-tools`, with its look-for, review-bar and build-bar lines: "SHOULD name that tool exactly: ... and a fragile operation by its exact steps" adds a second requirement that does not fit its subject, since an operation is not an external tool. As written, a fragile operation is covered only where the work needs an external tool. The claim `spec-guide-exact-command-when-fragile` speaks of fragile operations in general, and its example is an exact shell command. The rationale bullet "Exact external tools" does not explain the fragile clause at all. Fix: narrow the clause to the tool, such as "the command for a fragile operation is given exactly", in the rule and its three lines, and give its reason in the rationale.
- R1.3: `what-a-reviewer-looks-for.md`: two look-for lines are not as wide as their rules and bars. `should-state-a-condition-and-fallback-for-host-only-capabilities` looks for "neither a fallback nor the constraint stated", so it passes a capability that has an equivalent and states only the constraint; the rule and both bars accept the constraint only "where there is no equivalent". `should-not-hardcode-model-names` looks for any "model's name in an instruction", where the rule and both bars say "hardcodes". Fix: "with no fallback stated or, where there is no equivalent, no constraint stated", and "a model's name hardcoded in an instruction of shared content".
- R1.4: `a-complete-review-must-establish.md` and `a-build-must-establish.md`, `should-validate-against-the-specification`, with its look-for line: all three also require the skill to pass ("and passes", "or that fails the validation"), while the rule asks only that it be validated. Fix: state the outcome in the rule, such as "SHOULD pass validation against the Agent Skills specification", so that the four texts ask for the same thing.
- R1.5: `intro.md`, first paragraph: "what differs by tool is kept beside the shared text, not in it" states no exception, but `should-put-host-differences-in-additions` keeps a condition, fallback or constraint in the shared body. "Not one tool's name for it" likewise reads as covering every tool, but `should-name-exact-external-tools` asks for exact names of external tools; the paragraph uses "tool" for the host, while the rules use it for what a host or an MCP server offers. Fix: say "host" for the agent tool throughout the paragraph, limit the wording clause to a host's built-in tools, and name the exception for conditions, fallbacks and constraints.
- R1.6: `intro.md`, second paragraph, and the `summary` in `artifact.json`: a host is defined as "one agent command-line tool". The rules and the rationale rest on hosts that this definition leaves out: VS Code (claims `vscode-portable-but-features-vary`, `vscode-relative-paths`, `vscode-forward-slashes`), and Copilot's custom agents and project skills, which their claims do not limit to a command line. Fix: define a host as an agent tool or product that loads the content, such as Claude Code, Codex or VS Code, and match the summary to it.
- R1.7: `rationale.md`, "Running in each host": "the same model gained differently under different harnesses" is not what `harness-choice-changes-skill-benefit` says. The claim reports pass rates with skills, not gains over a run without them, and for one of its three models the two rates are nearly equal (67.3% against 66.5% for GPT-5.5). Fix: say that with skills two of the three models compared reached clearly different pass rates under different harnesses, and the third nearly the same.
- R1.8: `rationale.md`, "Capabilities only some hosts have": "a host without one is better left out of `supported-hosts`" is a recommendation in an informative part. No rule makes it and no claim supports it; the rule asks for the constraint to be stated in that case. Fix: delete the clause, or say only that such a capability is why the rule accepts a stated constraint.
- R1.9: `rationale.md`, "Exact external tools": it gives no reason for departing from this SHOULD. "Work that any of several tools does equally well needs no particular one" describes work the rule already excludes ("Where the work needs a particular external tool"). It is the only SHOULD or SHOULD NOT rule without a reason to depart. Fix: add one, such as a tool whose exact name differs between the environments the content is meant for.
- R1.10: `rationale.md`, "Who the content is for": "Claude Code does not act on it, so the text says it too" gives as settled that naming the product only in `compatibility` is not enough, and the look-for line reports a skill that does only that. The specification offers the field for exactly this, and research.json's limitations record that no source gives a rule for how such content marks itself beyond that field and a headed section. The bullet marks neither the inference nor the gap, although other bullets mark theirs. Fix: say that asking for the text as well as the field is an inference from one host's behavior, and that no source gives it as a rule.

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

Then lint the artifact, `/Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook guidelines lint cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`, and include its
result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/review.md:
- `# Review: host-neutral-agent-content`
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
