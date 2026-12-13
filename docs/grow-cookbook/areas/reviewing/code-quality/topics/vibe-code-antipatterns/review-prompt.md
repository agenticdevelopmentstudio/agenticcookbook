You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-13. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/diff-2.md (the diff from the previous draft).

Run cookr exactly as `python3 -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3 <command>`: for example
`python3 -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3 roles check cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/cookbook/recipe-quality/:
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
   size limit (cookr cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

The findings still open, to rule on:
- R1.1: `rules.md` (and every part that follows the rules): the verdict `flag-ssrf-in-server-side-fetches` is `new` (claim: tenzai-ssrf-all-agents), and the guideline has no rule for it. Every instance of the gap: there is no rule in `## Rules`; no line in `a-complete-review-must-establish.md` or `a-build-must-establish.md`; no SSRF sign in `what-a-reviewer-looks-for.md` item 3; no word of it in `rationale.md`; the intro's family list and the `summary` leave it out; and the SecurityWeek source that is the claim's citation (https://www.securityweek.com/vibe-coding-tested-ai-agents-nail-sqli-but-fail-miserably-on-security-controls/) is missing from `meta.references` and `references.md`. Fix: add `flag-ssrf-in-server-side-fetches` under `### Input and injection` at SHOULD, never MUST, because `tenzai-ssrf-all-agents` was refuted by the second check. For example: "A reviewer SHOULD flag a server-side request whose URL or host comes from user input without being checked against the destinations the app allows (claim: tenzai-ssrf-all-agents)". Add one review-bar line and one build-bar line for it, an SSRF sign in item 3, and a rationale sentence saying the rule rests on one secondary, partly refuted vendor claim from a 15-app study. Add SSRF to the intro's family list and to the `summary`, and add the SecurityWeek URL to `meta.references` and `references.md`.
- R1.2: `rules.md`, `treat-llm-output-as-untrusted-input`: two supported practices named by this rule's own verdict are carried by no rule. Yet `rationale.md` ("Input and injection") gives both as evidence for the rules, and `what-a-reviewer-looks-for.md` item 3 lists the first as a sign. They are `owasp-llm01-least-privilege` (trust 84: restrict the model's privileges to the minimum its operations need) and `owasp-ai-cs-untrusted-repo-content` (trust 76: treat the repository content an AI coding agent processes as untrusted input). As written, the rationale claims support for requirements the rules do not state. Fix: extend the rule at SHOULD, the research's strength, to keep the model's privileges to the minimum its task needs and to treat the repository content an agent reads as untrusted input. Cite both claims in the rule's citation, and add both practices to the rule's review-bar and build-bar lines.
- R1.3: `rules.md`, `flag-debug-mode-and-verbose-errors` (MUST) and `flag-exposed-debug-and-admin-endpoints` (SHOULD): the two rules overlap. A framework debugger or debug page left on in production is both a "debug mode or debugger" that the MUST blocks and a "page [or] service ... its users do not need" that the SHOULD only flags. The SHOULD rule's name says "debug", and `what-a-reviewer-looks-for.md` item 8 lists "debug routes" with the admin panels. So one practice stands at two strengths and two outcomes, block and flag. Fix: scope the SHOULD rule to unneeded features other than a framework's debug mode or debugger (which `flag-debug-mode-and-verbose-errors` blocks), and rename it so it no longer promises debug coverage, for example `flag-unneeded-features-and-admin-endpoints`. Change its review-bar and build-bar lines to match. No `renames.json` entry is needed, because no verdict names the old rule.
- R1.4: `rules.md`, `flag-personal-data-in-logs-and-exposed-stores` (SHOULD): its second clause, "personal data held where the access rules let unauthorized users read it", requires the same practice as `flag-open-database-access-rules` (MUST) and `enforce-authorization-server-side` (MUST). Its own claims for that clause (`palmer-sensitive-user-data`, `escape-secrets-and-pii`) are measured exposures through open row-level security, and `what-a-reviewer-looks-for.md` item 9 describes it as "tables of user data reachable through open database rules". A table of personal data with RLS off is therefore blocked by one rule and only flagged by another. Fix: drop the store clause from this rule and from its review-bar and build-bar lines, leaving the logging requirement. Cite `palmer-sensitive-user-data` and `escape-secrets-and-pii` from `flag-open-database-access-rules` instead, where they are evidence for the defect that rule blocks.
- R1.5: `intro.md`, first paragraph: it says to "Block" only secrets, client-only authorization and open database rules, and puts "debug modes and verbose errors" among the antipatterns to "flag". But `flag-debug-mode-and-verbose-errors` is a MUST that tells the reviewer to "treat as blocking", and the review bar says "or the review blocks the change". Fix: move debug modes and verbose error responses in production into the intro's list of what a reviewer blocks.
- R1.6: `rationale.md`, "Depth by risk", against `review-ai-code-before-merge`: the rationale says "no review is fine for low-risk, easily detected work, which is why depth scales", but `review-ai-code-before-merge` says each AI-generated change SHOULD be reviewed file by file before it merges. The two passages give a reader opposite guidance for low-risk changes. Fix: say in `scale-review-depth-to-risk` or its rationale that risk sets how closely the file-by-file review required by `review-ai-code-before-merge` is done. Skipping review of low-risk work, as Böckeler permits, is then a departure from that SHOULD that the review states with its reason, not something the guideline calls "fine".
- R1.7: `artifact.json`, `meta.tags`: both siblings in `reviewing/code-quality/` (`code-hygiene`, `law-of-demeter`) carry the family tag `code-quality`, and this guideline does not (cross-recipe-consistency, must-use-family-tag-vocabulary). Fix: add `code-quality` to `tags`.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/review.md:
- `# Review: vibe-code-antipatterns`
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
