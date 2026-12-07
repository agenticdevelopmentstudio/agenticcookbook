You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/review-2.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/review-3.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/diff-4.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/principle-formatting`.

This is round 4 of at most 4: a scoped re-review, not a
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
- L3.1: Lossless failure: "The Change History was checked for being last, for its four columns, for a row per version, for a date on each row and for newest-first order": judged fail by independent judge (opus): Says more than the pf-change-history prior quote: a row per version, a date on each row and newest-first order, which pf-history-row-per-version, pf-history-dated, pf-history-newest-first and the review bar carry.
- L3.2: Lossless failure: "For a roled principle: the role of every part, the unroled intro and history, every rule's name, keyword and citation, the absence of `routes` and `hosts/`, the placement of `rationale` and `references`, and the four skills' names and routes were checked": judged fail by independent judge (opus): Says more than the prior quotes: the unroled intro and history and the placement of rationale and references, which roles-intro-history-unroled, roles-rationale-references-linked and the review bar's roled line carry.
- L3.3: Lossless failure: "Write the H1 as the frontmatter `title`, word for word, and use no other level-1 heading anywhere in the body.": judged fail by independent judge (opus): Says more than the pf-title-heading prior quote: no other level-1 heading anywhere in the body, which pf-single-title carries.
- L3.4: Lossless failure: "For a roled principle, give every part but the intro and the history one role with `cookr roles set`, then run `cookr roles check` to confirm the census and the four skills.": judged fail by independent judge (opus): Says more than the roles-four-skills prior quote: roling every part but the intro and history with cookr roles set and confirming the census with cookr roles check, which how-to-keep-the-rules, standard-roled-parts and roles-intro-history-unroled carry.
- L3.5: Lossless failure: "`pf-change-history`, `pf-history-row-per-version`, `pf-history-dated`, `pf-history-newest-first`: `pf-change-history` is kept as written for the owner to decide; Keep a Changelog recommends an entry for every version, each dated, the latest first, and MD043 can require a final `## Change History` heading.": judged fail by independent judge (opus): Says more than the pf-change-history prior quote: Keep a Changelog's entry per version, dated, latest first and MD043 requiring the heading, which the rationale's change-history bullet carries.
- L3.6: Lossless failure: "Vale: [metric](https://vale.sh/docs/checks/metric), [occurrence](https://vale.sh/docs/checks/occurrence), [script](https://vale.sh/docs/checks/script)" (moved to ['rationale', 'references']): judged fail by independent judge (opus): Vale's metric and occurrence checks are kept in the rationale, but the Vale `script` check is lost: no rule or part of this artifact carries it (References lists only Vale styles).
- L3.7: Lossless failure: "JSON Schema: [object](https://json-schema.org/understanding-json-schema/reference/object), [const](https://json-schema.org/understanding-json-schema/reference/const)" (moved to references): judged fail by independent judge (opus): JSON Schema's object page is kept in References, but the `const` page is lost: no rule or part of this artifact carries `const` (enum stands in its place).
- L3.8: Lossless failure: "[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) and [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic" (moved to references): judged fail by independent judge (opus): Effective context engineering is kept in References, but Building effective agents is lost: no rule or part of this artifact carries it.
- L3.9: Lossless failure: "**pf-no-copied-conventions**: A principle SHOULD NOT copy in common style conventions the agent already knows or a linter can check. (claim: cursor-use-a-linter)" (moved to ['pf-only-what-the-agent-lacks', 'pf-format-checks-tool-enforced']): reworded, and no judged pass
- L3.10: Lossless failure: "**standard-roled-parts**: A principle the cookbook adds or rewrites SHOULD give each part a role, so it compiles to a builder, a reviewer and their two verifiers, each skill loading only the parts its task needs. (claims: evaluator-optimizer, skills-lighter-than-always-loaded, agentskills-progressive-disclosure)": judged fail by independent judge (opus): Says more than the roles-four-skills prior quote: an added or rewritten principle SHOULD give each part a role and each skill loads only the parts its task needs, which standard-roled-parts carries.
- L3.11: Lossless failure: "A body past ~50 lines, or principles whose always-loaded total is not weighed against the hosts' limits": judged fail by independent judge (opus): Says more than the pf-brevity prior quote: weighing the always-loaded total against the hosts' limits, which pf-always-loaded-budget and the reviewer part carry.
- L3.12: Lossless failure: "A Change History that is not last, lacks the Version, Date, Author and Summary columns, skips a version, lacks a date, or lists the oldest first": judged fail by independent judge (opus): Says more than the pf-change-history prior quote: a skipped version, a missing date and oldest first, which pf-history-row-per-version, pf-history-dated, pf-history-newest-first and the reviewer part carry.
- L3.13: Lossless failure: "Research missing from the principle's `research/` folder, or a named rule that cites no claim": judged fail by independent judge (opus): Says more than the standard-research-cited prior quote: research missing from research/, which standard-research-kept and the reviewer part carry.
- L3.14: Lossless failure: "In a roled principle: a part with no role or an unknown role, an intro or history that carries one, a rule bullet that is not `- **kebab-name**: …` with an RFC 2119 keyword, a rule with no claim cited, `routes` or `hosts/` set, `rationale` or `references` placed in a SKILL.md, or skill names and routes that differ from the ones the rules give": judged fail by independent judge (opus): Says more than the prior quotes: an intro or history carrying a role and rationale or references placed in a SKILL.md, which roles-intro-history-unroled, roles-rationale-references-linked and the reviewer part carry.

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
