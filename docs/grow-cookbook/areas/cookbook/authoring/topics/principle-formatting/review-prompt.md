You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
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

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/principle-formatting`.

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
- R1.1: `rules.md` and `a-build-must-establish.md`: rules that require the same practice are left as separate rules (criteria 5). Every instance:
    - (a) `pf-no-copied-conventions` ("SHOULD NOT copy in common style conventions the agent already knows or a linter can check") is the union of `pf-only-what-the-agent-lacks` (hold only what the agent could not work out for itself) and `pf-text-holds-untooled-guidance` (hold only guidance no tool can check).
    - (b) `pf-bullet-for-an-observed-gap` ("a bullet SHOULD be added when agents show a gap without it") and `test-against-agent-behaviour` ("tested against what the agent does without it, so each bullet answers an observed failure or missing context") require the same practice. Both cite `skills-identify-gaps`, and their build lines say the same thing.
    - (c) `pf-statement-before-bullets` is entailed by `pf-statement`. A statement "immediately after the title, before any other heading" already comes before the bullets.
    - (d) `pf-brevity`'s clause "detailed guidance belongs in guidelines" is a requirement: its build line checks "detailed guidance is in guidelines". It duplicates `standard-link-detail-not-copy`. It also makes `pf-brevity` a compound rule (conciseness, the line cap and where detail lives), against recipe-quality `must-not-bundle-behaviors-into-one-requirement`.
    - Fix: write each group as one SHOULD rule citing the union of its claims. Drop the merged-away rules' build lines. Map each merged-away name to its survivor in `renames.json` and in `artifact.json` `rule_aliases`. For (d), strike the detail clause, and its `diataxis-explanation-absorbs` citation, from `pf-brevity`; `standard-link-detail-not-copy` already cites that claim.
- R1.2: `rules.md`: rules state more than the claims they cite (criteria 2). Every instance:
    - `standard-roled-parts` ends "so it compiles to a builder, a reviewer and their two verifiers". That is the content of `roles-four-skills`, which the routing left out as unsupported. None of the claims it cites (`skills-progressive-disclosure`, `skills-metadata-at-startup`, `claude-md-skills-load-on-demand`) says anything about four skills or verifiers. Fix: end the rule at "each skill loading only the parts its task needs".
    - `pf-statement-before-bullets` and `pf-key-guidance-first` both give the reason "models use the start of their context best". `lost-in-the-middle` finds the start or the end best. research.md (The expert's view) and the research.json limitations say only `ifscale-earlier-bias` favours the start, and only among instructions. Fix: reword both to "models under many instructions favour the earlier ones", or similar.
    - `pf-key-guidance-first` gives the reason "the first screen is the most read", which none of its cited claims says. Fix: drop that reason, or cite `nng-first-lines-more-gazes` and say "the first lines of a page get the most gazes".
- R1.3: `rules.md` `pf-statement` and `how-to-keep-the-rules.md`: a contradicted rule is still in its prior words (criteria 5, criteria 4).
    - The rule reads "A concise statement paragraph SHOULD appear immediately after the title…". The prior text was "A concise statement paragraph MUST appear immediately after the H1 heading. … typically 1-3 sentences". Only the keyword and the heading word changed.
    - The how-to keeps the prior value word for word ("typically in one to three (1-3) sentences"). research.md says no source fixes that length (Main point first, Title and statement). The rationale says it outright: "the one to three sentences stay in the how-to".
    - `pf-brevity`, a slot rule, likewise keeps its prior sentence "Principles are philosophical anchors, not exhaustive guides".
    - Fix: write `pf-statement` afresh from `ms-lead-with-most-important`, `nng-most-important-first-two-paragraphs` and `google-heading-followed-by-content`, for example "The paragraph after the title SHOULD hold the principle's main point, most important first, before any other heading". Drop the 1-3 sentence figure from the how-to and the rationale. Reword `pf-brevity` without the prior phrasing.
- R1.4: `rules.md` `standard-roled-parts` vs `roles-intro-history-unroled`: the guideline contradicts itself, against its own `no-conflicting-instructions`. `standard-roled-parts` says to "give each part a role", and its build line says "gives each part a role". `roles-intro-history-unroled` says the intro and the history SHOULD NOT carry a role. Fix: write `standard-roled-parts` and its build line as "each part but the intro and the history".
- R1.5: `examples.md`: the example is introduced as "a principle written to the rules", but it breaks `pf-single-title`. It has a front-matter `title` and an H1, and the part's own closing sentence says `pf-single-title` counts that as two titles. The builder skill gets a rule and an example that contradict each other, and the how-to's "this cookbook does not keep the rule" adds a third voice. Fix: either show the example with one title, or introduce it as following every rule except `pf-single-title` and name that deviation as the cookbook's documented exception. Whether conventions.md should change is the owner's (research Q12), not this topic's.
- R1.6: `rationale.md`, `references.md` and `artifact.json` `meta.references`: these cite evidence that is not in research.json, though the guideline is written from the research alone (criteria 2, criteria 4).
    - Rationale statements with no research claim:
      - `pf-frontmatter-complete`: PEPs' fixed preamble, JSON Schema `const`, Astro's collection schemas, and "so the rule stays MUST" reasoned from tool checkability. The research grounds the MUST in `skills-frontmatter-required`.
      - `pf-single-title`: MD041 (both mentions) and the markdownlint custom rule.
      - `pf-statement`: "Google's weight on the opening sentence", "PEP 1's ~200-word abstract" and "readers welcome paragraphs of three to five sentences".
      - `pf-statement-before-bullets`/`pf-key-guidance-first`: "Microsoft finds the first screen the most read" and "Google treats the opening sentence as the most important".
      - The bullets group: "Nygard allows bullets only for visual style, never for fragments".
      - The tool-enforcement group: "OpenAI reserves formatting and lint checks for CI", "AGENTS.md shows that an agent reads the text whatever its headings", markdownlint custom rules and Vale `script`.
      - `standard-roled-parts` group: "Anthropic's evaluator-optimizer pattern".
      - `standard-named-rules`: "Cursor splits large rules into composable ones".
    - URLs in `meta.references` and `references.md` that are not research sources and are not redirect aliases of one:
      - PEP 1
      - Astro content collections
      - Building effective agents
      - agents.md
      - agentskills.io/specification
      - Google tech-writing paragraphs
      - Microsoft scannable-content
      - JSON Schema `const`
      - markdownlint MD041, MD013 and CustomRules
      - vale.sh checks metric, occurrence and script
      - GitHub Copilot repository instructions
      - NN/g inverted-pyramid
    - Fix: rewrite each rationale item from the claims its rules cite, and remove the listed references from both places. The redirect originals (cursor.com, developers.openai.com, raw md025/md043, research.trychroma.com) may stay beside their researched targets.
- R1.7: `rules.md`: some rules use unanchored relative terms, against recipe-quality `should-not-use-unanchored-relative-terms`. Every instance:
    - `pf-statement` "A concise statement paragraph", and its build line "a concise statement paragraph".
    - `pf-bullet-list-shape` "two to seven short items", and its build line.
    - Fix: drop "concise" from `pf-statement`, or anchor it (for example, the paragraph a reader who stops there still acts on). Anchor or drop "short" in `pf-bullet-list-shape`. `pf-brevity`'s "concise" is anchored by its slot and is fine.
- R1.8: Whole guideline: it uses mixed terms for one concept, against its own `consistent-terminology` and recipe-quality `must-use-consistent-sibling-terminology`. Every instance:
    - "frontmatter" (`pf-frontmatter-complete`, `pf-summary-what-and-when`, `pf-brevity`, intro) vs "front-matter" (`pf-single-title`, how-to, examples, review parts) vs "meta fields" (`pf-frontmatter-complete`).
    - The statement is called "statement", "core idea" (intro, `pf-statement`) and "main point" (`roles-intro-history-unroled`, rationale).
    - Fix: pick one term for each concept and use it throughout. Keep "front-matter" only inside a direct description of markdownlint's behaviour.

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
