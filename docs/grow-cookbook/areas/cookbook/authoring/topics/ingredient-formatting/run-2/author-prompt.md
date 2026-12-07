You are the cookbook team's guideline author. Today is 2026-12-06.

Read, in this order, and follow them:
1. ~/.myagenticteams/cookbookteam/install/team-leads/guideline-author.md:
   your role, method, anti-patterns and grounding. Where it names
   guideline-formatting.md, use the cookbook's own guideline (item 2).
2. /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md:
   every MUST, gf-roled-parts, gf-named-rules and gf-rule-cites-research
   included.
3. /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/guide/introduction/conventions.md: the frontmatter and the
   Research section.
4. docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/write-brief.md: what to write, the review criteria, the
   strength rule, the second check's corrections, the owner list, the
   routing (what the rules settled), and, from round 2, each round's
   findings.
5. /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.md and research.json: the only
   source of the guideline's content.
6. docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/current.md, when the brief says the topic exists: its
   current text, for its frontmatter and its rules to verify, never as a
   source.

Write what the routing settled: replace each contradicted rule from the
claims it names, at the strength they support; leave each unsupported rule
out; declare each slot in `## Slots` and write the rule naming it; write each
rule on a real split at SHOULD naming both sides; merge rules that require the
same practice into one, at the lowest strength among them; where one carves
out a narrower case, the narrower carve-out binds. No rule keeps its prior wording or cites a `-prior` claim.

When carrying a lost sentence into a rule (a lossless failure in the brief),
every word added to the rule must be covered by a claim the rule cites (add
the claim to its citations, at the strength the claims allow); a lost
sentence no cited claim can cover is disputed in disputes.md instead of added
uncovered.

Check your draft with cookr, run exactly as
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`.

Write docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/draft.md: the complete guideline doc, frontmatter
included; docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/renames.json, only when a rule is renamed or merged
away: a JSON object, one `"old-name": "new-name"` entry each, a merged-away
name mapping to its survivor; and, only to dispute a finding,
docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/disputes.md (one line per disputed finding, `- <id>: <why it is
wrong, citing the claim or rule>`, appended to what is there). Edit nothing
else: no index, no triggers, no other artifact, no research. Then reply with
the draft's path, one line per rule (its name and the claims it cites), each
rename or merge, and any finding you disputed.
