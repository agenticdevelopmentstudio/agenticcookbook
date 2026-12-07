# Write brief: principle-formatting

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting (existing topic, its current text in docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- pf-frontmatter-complete: supported (claims: skills-frontmatter-required, json-schema-required)
- pf-no-domain-field: unsupported (claims: pf-no-domain-field-prior)
- pf-type-field: unsupported (claims: pf-type-field-prior)
- pf-summary-what-and-when: supported (claims: skills-description-what-and-when, skills-best-description-what-and-when, skills-metadata-at-startup)
- pf-title-heading: contradicted (claims: pf-title-heading-prior, markdownlint-md025-front-matter-title, markdownlint-md025-single-title, google-unique-h1)
- pf-single-title: supported (claims: google-unique-h1, markdownlint-md025-single-title)
- pf-statement: contradicted (claims: pf-statement-prior, ms-lead-with-most-important, nng-most-important-first-two-paragraphs, google-heading-followed-by-content)
- pf-statement-before-bullets: supported (claims: nng-first-lines-more-gazes, ms-lead-with-most-important, ifscale-earlier-bias, lost-in-the-middle)
- pf-key-guidance-first: supported (claims: nng-most-important-first-two-paragraphs, ms-lead-with-most-important, wtd-skimmable, ifscale-earlier-bias, lost-in-the-middle)
- pf-actionable-guidance: supported (claims: rules-focused-actionable, claude-md-specific-concise, skills-degrees-of-freedom)
- pf-bullet-right-altitude: supported (claims: context-eng-right-altitude, skills-degrees-of-freedom)
- pf-bullet-full-sentence: slot (claims: pf-bullet-full-sentence-prior, ms-list-consistent-structure, google-list-parallel, ms-list-periods-complete-sentences)
- pf-bullet-list-shape: supported (claims: ms-list-length, ms-list-consistent-structure, google-list-parallel, google-list-not-one-item)
- pf-state-why: supported (claims: prompting-explain-why, adr-without-rationale, adr-context-forces, diataxis-explanation-deepens)
- pf-only-what-the-agent-lacks: supported (claims: skills-only-add-missing-context, skills-concise-is-key, claude-code-only-what-cant-work-out, context-eng-smallest-high-signal)
- pf-no-copied-conventions: supported (claims: rules-linter-not-style-guide, claude-code-already-knows, humanlayer-no-linter-job)
- pf-bullet-for-a-repeated-mistake: contradicted (claims: pf-bullet-for-a-repeated-mistake-prior, claude-md-add-triggers-include-teammate, skills-identify-gaps, claude-md-add-when-same-mistake, rules-add-on-repeated-mistake)
- pf-brevity: slot (claims: pf-brevity-prior, ms-be-brief, claude-md-under-200-lines, skills-body-under-500-lines, rules-under-500-lines, adr-one-or-two-pages, humanlayer-under-300-lines)
- pf-always-loaded-budget: supported (claims: claude-code-every-line-attention, claude-md-under-200-lines, codex-32kib-combined, codex-split-nested, skills-metadata-at-startup, context-eng-attention-budget, ifscale-density-degrades, chroma-context-rot, humanlayer-instruction-count)
- pf-change-history: contradicted (claims: pf-change-history-prior, keepachangelog-entry-per-version, keepachangelog-date-displayed, markdownlint-md043-required-headings)
- pf-history-row-per-version: supported (claims: keepachangelog-entry-per-version)
- pf-history-dated: supported (claims: keepachangelog-date-displayed)
- pf-history-newest-first: supported (claims: keepachangelog-latest-first)
- pf-format-checks-tool-enforced: supported (claims: wtd-docs-as-code, claude-code-deterministic-enforcement, skills-prefer-scripts, humanlayer-no-linter-job, json-schema-required, json-schema-enum, json-schema-no-additional-properties, markdownlint-md043-required-headings, markdownlint-md025-single-title, vale-occurrence, vale-metric, vale-existence)
- pf-text-holds-untooled-guidance: supported (claims: rules-linter-not-style-guide, humanlayer-no-linter-job, claude-code-deterministic-enforcement, context-eng-formatting-less-important)
- standard-roled-parts: supported (claims: skills-progressive-disclosure, skills-metadata-at-startup, claude-md-skills-load-on-demand)
- standard-named-rules: supported (claims: claude-md-headers-and-bullets, ms-list-consistent-structure)
- standard-one-source-per-topic: supported (claims: claude-md-contradictions, wtd-pointers-not-copies, rules-reference-not-copy)
- standard-link-detail-not-copy: supported (claims: rules-reference-not-copy, skills-overview-points-to-detail, wtd-pointers-not-copies, diataxis-explanation-absorbs)
- standard-research-kept: supported (claims: adr-without-rationale, adr-context-forces)
- standard-research-cited: unsupported (claims: standard-research-cited-prior)
- roles-principle-may-be-roled: supported (claims: skills-progressive-disclosure, claude-md-skills-load-on-demand)
- roles-vocabulary: unsupported (claims: roles-vocabulary-prior)
- roles-intro-history-unroled: supported (claims: keepachangelog-for-humans, claude-code-every-line-attention)
- roles-every-part-roled: unsupported (claims: roles-every-part-roled-prior)
- roles-four-skills: unsupported (claims: roles-four-skills-prior)
- roles-principle-skill-names: contradicted (claims: roles-principle-skill-names-prior, skills-consistent-naming)
- roles-principle-routing: unsupported (claims: roles-principle-routing-prior)
- roles-rationale-references-linked: supported (claims: skills-body-under-500-lines, skills-overview-points-to-detail, skills-references-one-level-deep, skills-progressive-disclosure)
- no-conflicting-instructions: new (claims: claude-md-contradictions)
- consistent-terminology: new (claims: skills-consistent-terminology)
- no-time-sensitive-content: new (claims: skills-no-time-sensitive)
- test-against-agent-behaviour: new (claims: skills-evaluations-first, skills-identify-gaps)
- exceptionless-rules-enforced-outside-text: new (claims: claude-code-deterministic-enforcement, claude-code-important-wont-fix)
- link-detail-one-level-deep: new (claims: skills-references-one-level-deep)

Second-check corrections, refuted (criteria 3 applies to these claims):
- claude-code-important-wont-fix: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **pf-title-heading** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: markdownlint MD025 treats a front-matter title as the document's top-level heading, so an h1 after a front-matter title is reported unless the option is changed. (GitHub (DavidAnson/markdownlint); claim `markdownlint-md025-front-matter-title`)
  - from: markdownlint MD025 treats an h1 on the first line as the document's title and reports more than one. (GitHub (DavidAnson/markdownlint); claim `markdownlint-md025-single-title`)
  - from: Google's style guide says each page has a unique level-1 heading and uses it only once. (Google for Developers (Google developer documentation style guide); claim `google-unique-h1`)
- **pf-statement** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Microsoft's style guide tells writers to lead with what is most important and front-load keywords for scanning. (Microsoft Learn; claim `ms-lead-with-most-important`)
  - from: Nielsen Norman Group recommends putting the most important points in the first two paragraphs. (Nielsen Norman Group; claim `nng-most-important-first-two-paragraphs`)
  - from: Google's style guide says a heading is followed by content, not directly by another heading. (Google for Developers (Google developer documentation style guide); claim `google-heading-followed-by-content`)
- **pf-bullet-for-a-repeated-mistake** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Claude Code also lists triggers other than a repeated mistake for adding an instruction, such as context a new teammate would need. (Anthropic (Claude Code documentation); claim `claude-md-add-triggers-include-teammate`)
  - from: Anthropic's evaluation-driven method starts by running the model without the guidance and documenting its specific failures or missing context. (Anthropic (Claude Platform documentation); claim `skills-identify-gaps`)
  - from: Claude Code lists the model making the same mistake a second time as one trigger for adding an instruction. (Anthropic (Claude Code documentation); claim `claude-md-add-when-same-mistake`)
  - from: The Cursor-style rules documentation says to start simple and add rules only when the agent makes the same mistake repeatedly. (Grok Build documentation (xAI), redirected from cursor.com/docs/context/rules; claim `rules-add-on-repeated-mistake`)
- **pf-change-history** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Keep a Changelog says a changelog has an entry for every version. (keepachangelog.com; claim `keepachangelog-entry-per-version`)
  - from: Keep a Changelog shows the release date of each version. (keepachangelog.com; claim `keepachangelog-date-displayed`)
  - from: markdownlint MD043 checks a file's headings against a required list, so a required section such as a change history is checked by a tool. (GitHub (DavidAnson/markdownlint); claim `markdownlint-md043-required-headings`)
- **roles-principle-skill-names** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Anthropic recommends consistent naming patterns for skills, and offers gerund form as a consideration, not a requirement. (Anthropic (Claude Platform documentation); claim `skills-consistent-naming`)

## Leave out

- **pf-no-domain-field** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The frontmatter MUST NOT have a `domain` field."
- **pf-type-field** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The `type` field MUST be `principle`."
- **standard-research-cited** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Each named rule of a principle SHOULD cite the claims it stands on, so the motivation behind each rule stays recoverable."
- **roles-vocabulary** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "In a principle, a role MAY be given this way: A part may carry a `role` in `artifact.json`: `rules`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` or `references`."
- **roles-every-part-roled** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A roled artifact gives every other part a role, names each rule in its `rules` parts (`- **kebab-name**: … MUST|SHOULD|MAY …`), and sets no `routes` and no `hosts/`."
- **roles-four-skills** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A roled principle SHOULD compile to four skills, each the intro plus the parts of its roles: a builder (`rules`, `how-to`, `examples`), a build-verifier (`build-bar`), a reviewer (`rules`, `review-focus`) and a review-verifier (`review-bar`), the build-verifier grading the builder's work against its bar and the review-verifier the reviewer's."
- **roles-principle-routing** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A principle's skills MUST be routed this way: Each skill has its own description and routes under its own use case, with the artifact's own use case below it (`coding/reviewing/planning/data`; a principle's `coding/reviewing/principles`)."

## Slots

- **pf-bullet-full-sentence** (slot `bullet-sentence-form`): declare `bullet-sentence-form` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Microsoft's style guide says all items in a list should be consistent in structure. (Microsoft Learn; claim `ms-list-consistent-structure`)
  - from: Google's developer documentation style guide says all items in a list should use the same syntax and structure where possible. (Google for Developers (Google developer documentation style guide); claim `google-list-parallel`)
  - from: Microsoft's style guide allows list items that are not complete sentences, and punctuates them differently, so it does not require full-sentence items. (Microsoft Learn; claim `ms-list-periods-complete-sentences`)
  - the old value, which returns as the team's setting: "Each bullet SHOULD be written as a full sentence, not a fragment."
- **pf-brevity** (slot `principle-body-line-cap`): declare `principle-body-line-cap` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Microsoft's style guide tells writers to be brief, giving just enough information and pruning every excess word, without fixing a length. (Microsoft Learn; claim `ms-be-brief`)
  - from: Claude Code targets under 200 lines per CLAUDE.md file, because longer files consume more context and reduce adherence. (Anthropic (Claude Code documentation); claim `claude-md-under-200-lines`)
  - from: Anthropic says to keep a SKILL.md body under 500 lines and split content into separate files when approaching it. (Anthropic (Claude Platform documentation); claim `skills-body-under-500-lines`)
  - from: The Cursor-style rules documentation says to keep each rule under 500 lines. (Grok Build documentation (xAI), redirected from cursor.com/docs/context/rules; claim `rules-under-500-lines`)
  - from: Nygard keeps a decision record to one or two pages, a short-document bound that is not a line count. (Cognitect; claim `adr-one-or-two-pages`)
  - from: A practitioner guide reports consensus that an always-loaded CLAUDE.md is best under 300 lines and shorter is better, its own being under sixty lines. (HumanLayer; claim `humanlayer-under-300-lines`)
  - the old value, which returns as the team's setting: "Principles SHOULD be concise. The body (excluding frontmatter and Change History) SHOULD NOT exceed ~50 lines. Principles are philosophical anchors, not exhaustive guides — detailed guidance belongs in guidelines."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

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

Lint failed (`lint: fail 2`): fix each lint error in the draft. The review's `## Lint` section:

````
/lint-artifact on `cookbook/guidelines/cookbook/authoring/principle-formatting` (cookr run as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p <repo>`):

- FAIL conformance-statement (MUST): no conformance statement says what following the guideline requires.
- FAIL guideline-defines-scope (MUST): there is no scope statement, so `scope-at-beginning`, `scope-holds-no-requirements` and `scope-states-facts` fail too. The intro is a summary only.
- WARN single-h1: the compiled doc has both a front-matter `title` and an H1. The how-to says this is deliberate.
- WARN keep-rule-lists-short: the 37 rules are one flat list under one heading.
- WARN test-assertion-per-rule / rule-has-rationale: the lint did not trace each rule one by one.
- WARN informative-part-says-so: `a-build-must-establish.md` and `rationale.md` need a manual check.
- WARN FM-11: the double title, as above.
- Passes: FM-01 to FM-13 (FM-11a resolves); index entry; heading levels; consistent roles; slots declared; rule names unique and kebab-case; `rule_aliases` keeps the retired names; history per version, dated, newest first.

```
=== LINT SUMMARY ===
Artifact: principle-formatting
Type: guideline
Pass: 40 | Warn: 5 | Fail: 2
RESULT: NOT CLEAN — 2 failing checks.
```

lint: fail 2
````

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: `rationale.md`, the `pf-format-checks-tool-enforced`, `exceptionless-rules-enforced-outside-text` item: it says Claude Code "says emphasis will not fix a line the model keeps ignoring". That is a factual error against `claude-code-important-wont-fix`. The second check refuted that claim because "emphasis will not fix it" is stronger than the source, which says "adding IMPORTANT probably won't fix it". The previous draft said "probably won't fix"; this round dropped the hedge. The item's own closing sentence, "The second check refuted the emphasis claim in part", now contradicts the sentence before it. This is the only instance in the changed text. Fix: "says adding emphasis probably won't fix a line the model keeps ignoring".
- R2.2: `intro.md`, first paragraph (changed this round): it states conditional or optional rules as if they held for every principle, against the guideline's own `no-conflicting-instructions`. Every instance:
      - "follows with specific bullets that say why they hold". `pf-state-why` asks the principle to say why it holds, not each bullet. The how-to puts the reason "in it [the statement] or in the bullet it explains", and the example's bullets give no reasons.
      - "it is sized against everything an agent always loads". `pf-always-loaded-budget` applies only to "principles that load on every task".
      - "its parts carry roles". `roles-principle-may-be-roled` is a MAY, and `standard-roled-parts` covers only a principle the cookbook adds or rewrites.
      - Fix: "follows with specific bullets, says why it holds", "when it loads on every task, it is sized against everything an agent always loads", and "a roled principle's parts carry roles so…" (or wording to the same effect).

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "`pf-no-domain-field`: the frontmatter has no `domain` field" (moved to pf-frontmatter-complete): 'pf-frontmatter-complete' holds 50% of its content words; at least 80% needed
- L3.2: Lossless failure: "`pf-type-field`: `type` is `principle`" (moved to examples): judged fail by independent judge (opus): The requirement that `type` be `principle` is lost: examples only shows it in an informative sample. how-to-keep-the-rules says to set `type: principle` and pf-format-checks-tool-enforced names the type value as a schema check, but no rule requires the value (pf-type-field was returned to the team).
- L3.3: Lossless failure: "`pf-title-heading`: the first H1 matches the frontmatter `title` exactly" (moved to ['pf-single-title', 'rationale']): judged fail by independent judge (opus): The requirement that the first H1 match the frontmatter `title` exactly is lost: pf-single-title now says never both, and rationale calls the pair an exception. Only how-to-keep-the-rules (H1 written word for word, FM-11 checks the match) and examples carry it, and only as informative text.
- L3.4: Lossless failure: "`pf-statement`: a concise statement paragraph of the principle's core idea, typically one to three sentences, follows the H1 directly" (moved to ['pf-statement', 'rationale']): ['pf-statement', 'rationale'] holds 43% of its content words; at least 80% needed
- L3.5: Lossless failure: "`pf-bullet-list-shape`: the list holds two to seven short items of one structure" (moved to ['pf-bullet-list-shape', 'pf-state-why']): the matched clause drops the number(s) 1, 7 (in 'A list of bullets SHOULD hold at least two items and')
- L3.6: Lossless failure: "`pf-bullet-for-a-repeated-mistake`: each bullet answers a mistake agents repeat without it" (moved to ['rationale', 'a-complete-review-must-establish']): judged fail by independent judge (opus): The condition that a bullet answer a mistake agents repeat is weakened to any observed gap, including missing context, in a-complete-review-must-establish and rationale. pf-bullet-for-an-observed-gap carries only the broadened version; no rule or part keeps the repeated-mistake condition.
- L3.7: Lossless failure: "`pf-change-history`: the file ends with a `## Change History` table whose columns are Version, Date, Author and Summary" (moved to ['pf-change-history', 'examples', 'what-a-reviewer-looks-for']): ['pf-change-history', 'examples', 'what-a-reviewer-looks-for'] holds 36% of its content words; at least 80% needed
- L3.8: Lossless failure: "`standard-research-cited`: each named rule cites the claims it stands on" (moved to ['standard-named-rules', 'a-build-must-establish']): ['standard-named-rules', 'a-build-must-establish'] holds 67% of its content words; at least 80% needed
- L3.9: Lossless failure: "`roles-vocabulary`: every role given is one of `rules`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` or `references`" (moved to ['what-a-reviewer-looks-for', 'a-build-must-establish', 'rationale']): ['what-a-reviewer-looks-for', 'a-build-must-establish', 'rationale'] holds 75% of its content words; at least 80% needed
- L3.10: Lossless failure: "`roles-every-part-roled`: every other part of a roled principle has a role, each rule is named, and no `routes` or `hosts/` is set" (moved to ['what-a-reviewer-looks-for', 'pf-always-loaded-budget']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps that every other part has a role and that each rule is a named bullet, but the ban on setting `routes` or `hosts/` is lost. No rule or part carries it (roles-every-part-roled was returned to the team).
- L3.11: Lossless failure: "`roles-four-skills`: a roled principle compiles to a builder, a build-verifier, a reviewer and a review-verifier, each the intro plus its roles' parts" (moved to ['a-build-must-establish', 'how-to-keep-the-rules']): ['a-build-must-establish', 'how-to-keep-the-rules'] holds 50% of its content words; at least 80% needed
- L3.12: Lossless failure: "`roles-principle-skill-names`: the skills of `principles/t` are `principle-t` and `reviewing-principle-t`" (moved to ['roles-principle-skill-names', 'pf-always-loaded-budget']): ['roles-principle-skill-names', 'pf-always-loaded-budget'] holds 67% of its content words; at least 80% needed
- L3.13: Lossless failure: "`roles-principle-routing`: each skill has its own description and routes under its own use case, a principle's under `coding/reviewing/principles`" (moved to ['standard-named-rules', 'rationale']): judged fail by independent judge (opus): Lost: each skill having its own description and routes under its own use case, with a principle's under `coding/reviewing/principles`. No rule or part carries it (roles-principle-routing was returned to the team).
- L3.14: Lossless failure: "Every required frontmatter field was checked against `guide/introduction/conventions.md`, along with the absence of `domain` and a `type` of `principle`" (moved to ['a-complete-review-must-establish', 'how-to-keep-the-rules']): judged fail by independent judge (opus): a-complete-review-must-establish keeps the required-field check, and how-to-keep-the-rules sets `type: principle`, but the check that no `domain` field is present is lost. No rule or part carries it.
- L3.15: Lossless failure: "The statement was confirmed to follow the H1 directly, to hold the core idea in typically one to three sentences, and to come before the bullets" (moved to ['a-complete-review-must-establish', 'a-build-must-establish']): ['a-complete-review-must-establish', 'a-build-must-establish'] holds 47% of its content words; at least 80% needed
- L3.16: Lossless failure: "Each bullet was weighed for whether the agent could work it out alone, whether it copies a convention or a lint rule, and whether it answers a mistake agents repeat" (moved to ['a-complete-review-must-establish', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The check for a bullet answering a mistake agents repeat is weakened to any gap the agent shows, including missing context. pf-bullet-for-an-observed-gap carries only the broadened version; no rule or part keeps the repeated-mistake condition.
- L3.17: Lossless failure: "The Change History was checked for being last, for its four columns, for a row per version, for a date on each row and for newest-first order" (moved to ['a-complete-review-must-establish', 'rationale']): ['a-complete-review-must-establish', 'rationale'] holds 73% of its content words; at least 80% needed
- L3.18: Lossless failure: "The principle's `research/` folder was checked for being present, and each named rule for citing its claims" (moved to ['a-complete-review-must-establish', 'a-build-must-establish']): judged fail by independent judge (opus): The `research/` presence check is kept, but the check that each named rule cites its claims is lost. No rule or part carries it (standard-research-cited was returned to the team).
- L3.19: Lossless failure: "For a roled principle: the role of every part, the unroled intro and history, every rule's name, keyword and citation, the absence of `routes` and `hosts/`, the placement of `rationale` and `references`, and the four skills' names and routes were checked" (moved to a-complete-review-must-establish): 'a-complete-review-must-establish' holds 76% of its content words; at least 80% needed
- L3.20: Lossless failure: "Write the statement first, typically in one to three sentences, as the paragraph a reader who stops there still acts on." (moved to ['how-to-keep-the-rules', 'rationale']): ['how-to-keep-the-rules', 'rationale'] holds 69% of its content words; at least 80% needed
- L3.21: Lossless failure: "For a roled principle, give every part but the intro and the history one role with `cookr roles set`, then run `cookr roles check` to confirm the census and the four skills." (moved to ['how-to-keep-the-rules', 'a-build-must-establish']): the matched clause drops the number(s) 4 (in 'then run `cookr roles check` to confirm that every rule has its build line.')
- L3.22: Lossless failure: "Give it its required frontmatter with `type: principle`, one title, its core idea first with the reason it holds, then specific bullets, and a dated Change History, newest first." (moved to ['a-build-must-establish', 'how-to-keep-the-rules']): ['a-build-must-establish', 'how-to-keep-the-rules'] holds 42% of its content words; at least 80% needed
- L3.23: Lossless failure: "`pf-frontmatter-complete`, `pf-no-domain-field`, `pf-type-field`: Standards-process documents such as PEPs require a fixed preamble, agent skill files require validated frontmatter, and JSON Schema's `required` and `const` and Astro's collection schemas, which error on a violation, make required fields, a fixed field set and a fixed type checkable by a tool, so the three rules stay MUST." (moved to ['pf-frontmatter-complete', 'rationale', 'pf-format-checks-tool-enforced']): ['pf-frontmatter-complete', 'rationale', 'pf-format-checks-tool-enforced'] holds 51% of its content words; at least 80% needed
- L3.24: Lossless failure: "`pf-title-heading`: Kept as written for the owner to decide." (moved to ['how-to-keep-the-rules', 'standard-research-kept']): judged fail by independent judge (opus): Lost: pf-title-heading being kept as written pending the owner's decision. The rule was replaced by pf-single-title, and how-to-keep-the-rules and examples keep the H1-equals-title form only as the recorded exception, with the owner's question (Q12) open.
- L3.25: Lossless failure: "With default settings MD041 accepts a front-matter title in place of an H1 without comparing the two, and MD025 counts a front-matter title as the H1 and flags a later `# Title`; a markdownlint custom rule, which receives the front-matter lines apart from the body, can make the comparison." (moved to ['rationale', 'how-to-keep-the-rules']): ['rationale', 'how-to-keep-the-rules'] holds 56% of its content words; at least 80% needed
- L3.26: Lossless failure: "`pf-statement`: Kept as written for the owner to decide." (moved to ['how-to-keep-the-rules', 'standard-research-kept']): judged fail by independent judge (opus): Lost: pf-statement being kept as written pending the owner's decision. The rule was replaced (MUST to SHOULD, the core idea and one to three sentences dropped), and no rule or part records it as the owner's to decide.
- L3.27: Lossless failure: "NN/g's inverted pyramid, Microsoft's "lead with what's most important" and Google's weight on the opening sentence all support the statement first, PEP 1's ~200-word abstract supports a short opening, and readers welcome paragraphs of three to five sentences; each is a recommendation, not a requirement, so the outside evidence holds the rule at SHOULD." (moved to ['rationale', 'a-complete-review-must-establish']): ['rationale', 'a-complete-review-must-establish'] holds 45% of its content words; at least 80% needed
- L3.28: Lossless failure: "`pf-statement-before-bullets`, `pf-key-guidance-first`: Models use information at the start or end of a long context best (Lost in the Middle) and show a bias toward earlier instructions (IFScale), Microsoft finds the first screen the most read, and Google treats the opening sentence as the most important." (moved to ['pf-statement', 'pf-key-guidance-first', 'rationale']): ['pf-statement', 'pf-key-guidance-first', 'rationale'] holds 68% of its content words; at least 80% needed
- L3.29: Lossless failure: "The IFScale claim was only partly confirmed by the second check, and the others are advice, so both rules are SHOULD." (moved to ['rationale', 'pf-text-holds-untooled-guidance', 'pf-statement-before-bullets']): judged fail by independent judge (opus): rationale keeps both rules at SHOULD but gives another reason (IFScale is a single preprint). The second check's partial confirmation of the IFScale claim is lost; no rule or part records it.
- L3.30: Lossless failure: "`pf-actionable-guidance`, `pf-bullet-right-altitude`, `pf-bullet-full-sentence`, `pf-bullet-list-shape`: Anthropic's context-engineering guidance sets instructions at the altitude between brittle logic and vague guidance; its Claude Code guidance finds specific, concise instructions in headed bullets followed more consistently; Cursor asks for focused, actionable rules; Microsoft keeps lists to two to seven short items of one structure; Nygard allows bullets only for visual style, never for fragments." (moved to ['pf-actionable-guidance', 'pf-bullet-right-altitude', 'rationale']): ['pf-actionable-guidance', 'pf-bullet-right-altitude', 'rationale'] holds 79% of its content words; at least 80% needed
- L3.31: Lossless failure: "`pf-state-why`, `standard-research-kept`, `standard-research-cited`: Anthropic finds that the motivation behind an instruction yields better-targeted behaviour, Diátaxis's explanation pages give the why, and Nygard notes that a decision's motivation is one of the hardest things to track." (moved to ['pf-state-why', 'standard-research-kept', 'rationale']): ['pf-state-why', 'standard-research-kept', 'rationale'] holds 76% of its content words; at least 80% needed
- L3.32: Lossless failure: "The second check confirmed the Nygard claim only in part, so none of these rules is a MUST." (moved to rationale): 'rationale' holds 60% of its content words; at least 80% needed
- L3.33: Lossless failure: "`pf-only-what-the-agent-lacks`, `pf-no-copied-conventions`, `pf-bullet-for-a-repeated-mistake`: Anthropic's guidance keeps an always-loaded file to what the agent could not work out itself and asks for the smallest high-signal set of tokens; Cursor says to use a linter rather than copy style guides and to add a rule only when the agent repeats a mistake." (moved to ['pf-only-what-the-agent-lacks', 'pf-bullet-for-an-observed-gap', 'rationale']): the matched clause drops the word(s) 'only' (in 'the Cursor-style rules page says to use a linter rather than copy style guides')
- L3.34: Lossless failure: "The skill-authoring claim was only partly confirmed, and the rest is advice, so the rules are SHOULD." (moved to ['rationale', 'pf-text-holds-untooled-guidance']): judged fail by independent judge (opus): rationale keeps the rules at SHOULD because the sources are advice. The partial confirmation of the skill-authoring claim is lost; no rule or part records it.
- L3.35: Lossless failure: "`pf-brevity`, `pf-always-loaded-budget`: `pf-brevity` is kept as written for the owner to decide: no source supports a ~50-line cap." (moved to ['pf-brevity', 'pf-always-loaded-budget', 'rationale']): ['pf-brevity', 'pf-always-loaded-budget', 'rationale'] holds 40% of its content words; at least 80% needed
- L3.36: Lossless failure: "Which figure a principle's own cap should name depends on whether principles load always or as skills, which is the owner's question." (moved to rationale): 'rationale' holds 75% of its content words; at least 80% needed
- L3.37: Lossless failure: "`pf-change-history`, `pf-history-row-per-version`, `pf-history-dated`, `pf-history-newest-first`: `pf-change-history` is kept as written for the owner to decide; Keep a Changelog recommends an entry for every version, each dated, the latest first, and MD043 can require a final `## Change History` heading." (moved to ['pf-change-history', 'pf-history-row-per-version', 'rationale']): ['pf-change-history', 'pf-history-row-per-version', 'rationale'] holds 70% of its content words; at least 80% needed
- L3.38: Lossless failure: "`pf-format-checks-tool-enforced`, `pf-text-holds-untooled-guidance`: Docs-as-code writes documentation with the same tools as code; OpenAI reserves formatting and lint checks for CI; Anthropic puts what must happen every time into enforcement rather than prose; AGENTS.md shows that an agent reads the text whatever its headings. markdownlint (MD043, custom rules), Vale (`metric`, `occurrence`, `script`) and JSON Schema can decide the structural checks." (moved to ['rationale', 'pf-format-checks-tool-enforced', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): rationale keeps docs-as-code and Claude Code's enforcement over prose. Lost: OpenAI reserving formatting and lint checks for CI, and AGENTS.md showing that an agent reads the text whatever its headings. No rule or part carries either.
- L3.39: Lossless failure: "Several of these claims were only partly confirmed, so the rule is a SHOULD." (moved to ['a-complete-review-must-establish', 'rationale', 'exceptionless-rules-enforced-outside-text']): ['a-complete-review-must-establish', 'rationale', 'exceptionless-rules-enforced-outside-text'] holds 71% of its content words; at least 80% needed
- L3.40: Lossless failure: "`standard-roled-parts`, `roles-principle-may-be-roled`, `roles-four-skills`, `roles-rationale-references-linked`: Anthropic's evaluator-optimizer pattern pairs a generator with an evaluator working against clear criteria, the pattern behind each builder or reviewer and its verifier; a skill's body loads only when a task calls for it; and the Agent Skills specification and Anthropic's skill guidance move detailed reference material into separate files to keep the activated body short." (moved to ['standard-roled-parts', 'roles-principle-may-be-roled', 'rationale']): ['standard-roled-parts', 'roles-principle-may-be-roled', 'rationale'] holds 51% of its content words; at least 80% needed
- L3.41: Lossless failure: "`standard-named-rules`: Headed bullets are easier for an agent to follow than dense paragraphs, Cursor splits large rules into composable ones, and Microsoft keeps list items short and of one structure." (moved to ['rationale', 'standard-named-rules', 'pf-always-loaded-budget']): judged fail by independent judge (opus): rationale keeps headed bullets over dense paragraphs and Microsoft's single list structure. Lost: Cursor splitting large rules into composable ones, and Microsoft keeping list items short. No rule or part carries either.
- L3.42: Lossless failure: "`roles-vocabulary`, `roles-every-part-roled`, `roles-principle-skill-names`, `roles-principle-routing`: Kept as written for the owner to decide." (moved to ['roles-principle-skill-names', 'rationale']): ['roles-principle-skill-names', 'rationale'] holds 0% of its content words; at least 80% needed
- L3.43: Lossless failure: "They are the cookbook's own role mechanics, and no outside source bears on them." (moved to ['rationale', 'how-to-keep-the-rules']): ['rationale', 'how-to-keep-the-rules'] holds 56% of its content words; at least 80% needed
- L3.44: Lossless failure: "[Inverted Pyramid: Writing for Comprehension](https://www.nngroup.com/articles/inverted-pyramid/), Nielsen Norman Group" (moved to references): 'references' holds 57% of its content words; at least 80% needed
- L3.45: Lossless failure: "[PEP 1](https://raw.githubusercontent.com/python/peps/main/peps/pep-0001.rst), Python Software Foundation" (moved to references): 'references' holds 31% of its content words; at least 80% needed
- L3.46: Lossless failure: "markdownlint: [MD041](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md041.md), [MD025](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md025.md), [MD043](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md043.md), [MD013](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md013.md), [Custom Rules](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/CustomRules.md)" (moved to references): judged fail by independent judge (opus): references keeps MD025 and MD043 but loses MD041, MD013 and Custom Rules. No rule or part names them.
- L3.47: Lossless failure: "Vale: [metric](https://vale.sh/docs/checks/metric), [occurrence](https://vale.sh/docs/checks/occurrence), [script](https://vale.sh/docs/checks/script)" (moved to ['rationale', 'references']): judged fail by independent judge (opus): rationale names Vale's metric and occurrence, and references links only Vale Styles. The metric and occurrence links and the `script` check are lost; no rule or part carries them.
- L3.48: Lossless failure: "JSON Schema: [object](https://json-schema.org/understanding-json-schema/reference/object), [const](https://json-schema.org/understanding-json-schema/reference/const)" (moved to references): judged fail by independent judge (opus): references keeps JSON Schema object but loses `const`, which was replaced by `enum`. No rule or part carries `const`.
- L3.49: Lossless failure: "[Content collections](https://docs.astro.build/en/guides/content-collections/), Astro" (moved to references): 'references' holds 45% of its content words; at least 80% needed
- L3.50: Lossless failure: "[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) and [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic" (moved to references): judged fail by independent judge (opus): references keeps Effective context engineering but loses Building effective agents. No rule or part cites it.
- L3.51: Lossless failure: "[Adding repository custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions), GitHub" (moved to ['references', 'rationale']): ['references', 'rationale'] holds 48% of its content words; at least 80% needed
- L3.52: Lossless failure: "Google: [Headings and titles](https://developers.google.com/style/headings), [Paragraphs](https://developers.google.com/tech-writing/one/paragraphs)" (moved to ['references', 'rationale']): ['references', 'rationale'] holds 78% of its content words; at least 80% needed
- L3.53: Lossless failure: "Microsoft: [Top 10 tips for Microsoft style and voice](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice), [Scannable content](https://learn.microsoft.com/en-us/style-guide/scannable-content/), [Lists](https://learn.microsoft.com/en-us/style-guide/scannable-content/lists)" (moved to references): judged fail by independent judge (opus): references keeps Microsoft's Top 10 tips and Lists but loses Scannable content. No rule or part links it.
- L3.54: Lossless failure: "**pf-frontmatter-complete**: All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`. (claims: pep-preamble-required, skill-frontmatter-required, json-schema-required, astro-frontmatter-schema)" (moved to ['pf-frontmatter-complete', 'examples', 'pf-always-loaded-budget']): ['pf-frontmatter-complete', 'examples', 'pf-always-loaded-budget'] holds 77% of its content words; at least 80% needed
- L3.55: Lossless failure: "**pf-bullet-list-shape**: The list of bullets SHOULD hold two to seven short items of one structure. (claim: ms-lists-short)" (moved to ['pf-bullet-list-shape', 'rationale']): ['pf-bullet-list-shape', 'rationale'] holds 78% of its content words; at least 80% needed
- L3.56: Lossless failure: "**pf-no-copied-conventions**: A principle SHOULD NOT copy in common style conventions the agent already knows or a linter can check. (claim: cursor-use-a-linter)" (moved to ['pf-only-what-the-agent-lacks', 'rationale']): the matched clause drops its negation (in 'leaving out common style conventions the agent already knows and anything a linter can check.') | its negation; its SHOULD NOT (in 'leaving out common style conventions the agent already knows and anything a linter can check.')
- L3.57: Lossless failure: "**pf-format-checks-tool-enforced**: Each format check a script can decide (the required fields and the `type` value by schema, the required headings, the H1 against the front-matter title, sentence, word or line counts, how often a token appears, and structural checks such as paragraphs per section) SHOULD be enforced by a tool run the way code checks are run (a schema, a linter or CI), not left to the agent's prose or to a reviewer. (claims: docs-as-code, codex-lint-in-ci, cursor-use-a-linter, claude-md-hooks-for-absolutes, md043-required-headings, json-schema-required, markdownlint-custom-rules-frontmatter, vale-metric-formulas, vale-occurrence, vale-script)" (moved to ['pf-format-checks-tool-enforced', 'rationale']): judged fail by independent judge (opus): pf-format-checks-tool-enforced keeps the tool-enforced format checks at SHOULD but drops the H1 checked against the front-matter title from its list. Only how-to-keep-the-rules carries that, informatively (FM-11 checks the two match).
- L3.58: Lossless failure: "**pf-text-holds-untooled-guidance**: A principle's text SHOULD hold only the guidance no tool can check, since the agent reads the text whatever its headings, so a required structure serves authors and tools, and formatting and lint checks belong to CI and enforcement rather than to the agent. (claims: agentsmd-any-headings, codex-lint-in-ci, claude-md-hooks-for-absolutes)" (moved to ['pf-only-what-the-agent-lacks', 'rationale', 'how-to-keep-the-rules']): ['pf-only-what-the-agent-lacks', 'rationale', 'how-to-keep-the-rules'] holds 67% of its content words; at least 80% needed
- L3.59: Lossless failure: "**standard-roled-parts**: A principle the cookbook adds or rewrites SHOULD give each part a role, so it compiles to a builder, a reviewer and their two verifiers, each skill loading only the parts its task needs. (claims: evaluator-optimizer, skills-lighter-than-always-loaded, agentskills-progressive-disclosure)" (moved to ['standard-roled-parts', 'what-a-reviewer-looks-for', 'a-build-must-establish']): ['standard-roled-parts', 'what-a-reviewer-looks-for', 'a-build-must-establish'] holds 71% of its content words; at least 80% needed
- L3.60: Lossless failure: "A missing required frontmatter field, a `domain` field, or a `type` other than `principle`" (moved to ['examples', 'what-a-reviewer-looks-for', 'pf-format-checks-tool-enforced']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps a missing required field, and examples shows `type: principle`, but a `domain` field as a finding is lost and a non-`principle` type is not named as one. No rule or part carries the `domain` ban; pf-format-checks-tool-enforced names only a schema-checked type value.
- L3.61: Lossless failure: "A body that does not open with the statement, or a statement that is not the core idea or runs well past the typical one to three sentences" (moved to ['rationale', 'what-a-reviewer-looks-for']): ['rationale', 'what-a-reviewer-looks-for'] holds 53% of its content words; at least 80% needed
- L3.62: Lossless failure: "Bullets that are vague platitudes or brittle hard-coded steps, bullets that are fragments, or a list outside two to seven short items of one structure" (moved to ['what-a-reviewer-looks-for', 'a-build-must-establish']): the matched clause drops the number(s) 2, 7 (in 'or a list of one item')
- L3.63: Lossless failure: "Text the agent already knows: copied style conventions, lint rules, or bullets added for no mistake agents make" (moved to ['what-a-reviewer-looks-for', 'rationale']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps copied conventions and lint rules, but 'bullets added for no mistake agents make' is weakened to no gap of any kind, so missing-context bullets now pass. pf-bullet-for-an-observed-gap carries only the broadened version.
- L3.64: Lossless failure: "A body past ~50 lines, or principles whose always-loaded total is not weighed against the hosts' limits" (moved to what-a-reviewer-looks-for): the matched clause drops the number(s) 50 (in "A body past the team's `principle-body-line-cap`")
- L3.65: Lossless failure: "A Change History that is not last, lacks the Version, Date, Author and Summary columns, skips a version, lacks a date, or lists the oldest first" (moved to ['rationale', 'what-a-reviewer-looks-for']): ['rationale', 'what-a-reviewer-looks-for'] holds 59% of its content words; at least 80% needed
- L3.66: Lossless failure: "Research missing from the principle's `research/` folder, or a named rule that cites no claim" (moved to ['what-a-reviewer-looks-for', 'pf-text-holds-untooled-guidance']): judged fail by independent judge (opus): Research missing from `research/` is kept, but 'a named rule that cites no claim' as a finding is lost. No rule or part carries it (standard-research-cited was returned to the team).
- L3.67: Lossless failure: "In a roled principle: a part with no role or an unknown role, an intro or history that carries one, a rule bullet that is not `- **kebab-name**: …` with an RFC 2119 keyword, a rule with no claim cited, `routes` or `hosts/` set, `rationale` or `references` placed in a SKILL.md, or skill names and routes that differ from the ones the rules give" (moved to ['what-a-reviewer-looks-for', 'a-build-must-establish', 'rationale']): ['what-a-reviewer-looks-for', 'a-build-must-establish', 'rationale'] holds 79% of its content words; at least 80% needed

## Round 4 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L3.1: The `domain` ban is pf-no-domain-field's content. Routing "Leave out" returns that rule to the team as unsupported, because only pf-no-domain-field-prior backs it. No `-prior` claim may be cited, and write-brief criterion 5 says absence from the guideline is never a finding.
- L3.2: Requiring `type` to be `principle` is pf-type-field's content, and that rule was returned to the team as unsupported (only pf-type-field-prior backs it). pf-format-checks-tool-enforced already sends the type value to a schema check (json-schema-enum), which is all the claims support.
- L3.3: "The first H1 matches the frontmatter `title` exactly" is pf-title-heading's prior wording. Routing replaces that contradicted rule from markdownlint-md025-front-matter-title, markdownlint-md025-single-title and google-unique-h1, which count a front-matter title as the title and report a second one, so pf-single-title says never both. The matching H1 survives only as the recorded exception (owner Q12).
- L3.4: "Core idea, typically one to three sentences" is pf-statement's prior wording. pf-statement is contradicted and replaced from ms-lead-with-most-important, nng-most-important-first-two-paragraphs and google-heading-followed-by-content. No claim fixes a statement's length (R1.3), so restoring the length would add uncovered words.
- L3.6: The repeated-mistake-only condition is pf-bullet-for-a-repeated-mistake's prior wording. Routing records that rule as contradicted by claude-md-add-triggers-include-teammate and skills-identify-gaps, which make missing context a trigger too. It is replaced by pf-bullet-for-an-observed-gap.
- L3.7: The `## Change History` heading, its last position and the Version/Date/Author/Summary columns are pf-change-history's prior wording. That rule is contradicted and replaced from keepachangelog-entry-per-version, keepachangelog-date-displayed and markdownlint-md043-required-headings, and none of these fixes a heading, a position or columns.
- L3.8: "Each named rule cites the claims it stands on" is standard-research-cited, returned to the team as unsupported (only standard-research-cited-prior backs it).
- L3.9: The role list is roles-vocabulary, returned to the team as unsupported (only roles-vocabulary-prior backs it).
- L3.10: The ban on setting `routes` or `hosts/` is roles-every-part-roled, returned to the team as unsupported (only roles-every-part-roled-prior backs it). The parts-roled check that remains rests on standard-roled-parts.
- L3.11: Compiling to a builder, a build-verifier, a reviewer and a review-verifier is roles-four-skills, returned to the team as unsupported (only roles-four-skills-prior backs it).
- L3.12: The `principle-t`/`reviewing-principle-t` names are roles-principle-skill-names' prior wording. Routing records that rule as contradicted by skills-consistent-naming, which asks only for one consistent pattern, so the replacing rule fixes no scheme.
- L3.13: Per-skill descriptions and routes under `coding/reviewing/principles` are roles-principle-routing, returned to the team as unsupported (only roles-principle-routing-prior backs it).
- L3.14: The checks for an absent `domain` and a `type` of `principle` come from pf-no-domain-field and pf-type-field, both returned to the team as unsupported. The required-field check that remains rests on pf-frontmatter-complete.
- L3.15: "Follow the H1 directly" and "core idea in typically one to three sentences" are the prior wording of pf-title-heading and pf-statement, both replaced. No claim fixes the statement's length (R1.3), and an H1 is no longer required (pf-single-title, markdownlint-md025-front-matter-title).
- L3.16: "Answers a mistake agents repeat" is pf-bullet-for-a-repeated-mistake's prior condition. It is contradicted by claude-md-add-triggers-include-teammate and skills-identify-gaps, and replaced by pf-bullet-for-an-observed-gap, whose observed-gap check the review line keeps.
- L3.17: "Being last" and "its four columns" are pf-change-history's prior wording, which was replaced. No claim (the keepachangelog-* claims, markdownlint-md043-required-headings) fixes the history's position or its columns.
- L3.18: Checking "each named rule for citing its claims" is standard-research-cited, returned to the team as unsupported.
- L3.19: Each part of the lost sentence that is still missing is a returned rule: the citation (standard-research-cited); `routes`/`hosts/` (roles-every-part-roled); the four skills' names and routes (roles-four-skills, roles-principle-routing). The checks for roles, the unroled intro and history, names, keywords and reference placement are kept.
- L3.20: "Typically in one to three sentences" is pf-statement's prior wording. No claim fixes the statement's length (R1.3).
- L3.21: The how-to now confirms the census of roled parts. "The four skills" is roles-four-skills, returned to the team as unsupported.
- L3.22: "`type: principle`" as a requirement is pf-type-field, which was returned, and "core idea" is pf-statement's replaced prior wording. The how-to still sets `type: principle` as a step, and every other element is kept in the build lines.
- L3.23: PEP 1's preamble, Astro's collection schemas and JSON Schema `const` have no research claim (R1.6 removed them), and pf-no-domain-field and pf-type-field were returned. "The three rules stay MUST" rested on them. pf-frontmatter-complete keeps its MUST from skills-frontmatter-required and json-schema-required.
- L3.24: "Kept as written for the owner to decide" contradicts the routing, which replaces pf-title-heading from named claims, and the owner list, which is empty. The author-prompt says no rule keeps its prior wording.
- L3.25: MD041 and markdownlint custom rules have no research claim (R1.6). The MD025 half is kept in pf-single-title and pf-format-checks-tool-enforced (markdownlint-md025-front-matter-title).
- L3.26: "Kept as written for the owner to decide" contradicts the routing, which replaces pf-statement from named claims, and the empty owner list.
- L3.27: NN/g's inverted pyramid, Google's weight on the opening sentence, PEP 1's ~200-word abstract and Google's three-to-five-sentence paragraphs have no research claim (R1.6). Microsoft's "lead with what's most important" and the SHOULD strength are kept (ms-lead-with-most-important).
- L3.28: "Microsoft finds the first screen the most read" and "Google treats the opening sentence as the most important" have no research claim (R1.6). Lost in the Middle, IFScale and nng-first-lines-more-gazes are kept.
- L3.29: second-check.md records no partial confirmation of the IFScale claim. Its one correction refutes claude-code-important-wont-fix. The rationale gives the strength from the claim's own trust basis, a single preprint.
- L3.30: "Nygard allows bullets only for visual style, never for fragments" has no research claim; the adr-* claims cover rationale, context forces and length. The rest of the sentence is kept.
- L3.31: The rationale now says Diátaxis's explanation "gives the why" (diataxis-explanation-deepens). No adr-* claim says "a decision's motivation is one of the hardest things to track", so that part was not added.
- L3.32: second-check.md records no partial confirmation of a Nygard claim; it confirms adr-one-or-two-pages. The rationale gives the strength from the claims being advice.
- L3.34: second-check.md records no partial confirmation of a skill-authoring claim. The rationale gives the SHOULD from the claims being advice.
- L3.35: "Kept as written for the owner to decide" contradicts the routing, which makes pf-brevity the `principle-body-line-cap` slot, and the owner list, which is empty. The ~50-line figure stands as this cookbook's slot setting in `## Slots` and in the reviewer line.
- L3.36: The routing (Slots: principle-body-line-cap) makes the cap the team's slot setting, not an owner question. The rationale says it is "the team's setting", and the owner list is empty.
- L3.37: "Kept as written for the owner to decide" contradicts the routing, which replaces pf-change-history, and the empty owner list. Keep a Changelog's three practices and MD043 are kept. "A final `## Change History` heading" is the replaced rule's prior wording, and no claim fixes it.
- L3.38: The draft now says "the model reads the text whatever its headings" (context-eng-formatting-less-important). Three items have no research claim (R1.6), so they were not added: OpenAI reserving lint checks for CI; the AGENTS.md headings example; markdownlint custom rules and Vale `script`.
- L3.39: Beyond the one refutation (claude-code-important-wont-fix), second-check.md records no partial confirmations. The rationale says that claim was refuted in part and the rest is advice, so the rule is SHOULD.
- L3.40: The evaluator-optimizer pattern and the Agent Skills specification have no research claim (R1.6), and roles-four-skills was returned. On-demand loading and moving detail into separate files are kept (skills-progressive-disclosure, skills-overview-points-to-detail).
- L3.41: The rationale now says Microsoft keeps list items fairly short (ms-list-length). "Cursor splits large rules into composable ones" has no research claim.
- L3.42: "Kept as written for the owner to decide" contradicts the routing: roles-vocabulary, roles-every-part-roled and roles-principle-routing are returned as unsupported; roles-principle-skill-names is replaced from skills-consistent-naming; the owner list is empty.
- L3.43: "No outside source bears on them" is false for roles-principle-skill-names, which rests on skills-consistent-naming. The other three rules were returned, so the sentence has nothing left to describe.
- L3.44: NN/g's Inverted Pyramid article is not a research source; R1.6 says references hold only research-claim evidence.
- L3.45: PEP 1 is not a research source (R1.6).
- L3.46: MD041, MD013 and Custom Rules are not research sources (R1.6). MD025 and MD043 are kept.
- L3.47: Vale's metric, occurrence and script pages are not research sources (R1.6). The research cites Vale's Styles page, which is kept and covers metric, occurrence and existence.
- L3.48: JSON Schema `const` is not a research source (R1.6); the type check rests on json-schema-enum. The object page is kept.
- L3.49: Astro's Content collections page is not a research source (R1.6).
- L3.50: Building effective agents is not a research source (R1.6). Effective context engineering is kept.
- L3.51: GitHub Copilot's custom instructions page is not a research source (R1.6).
- L3.52: Google's Paragraphs page is not a research source (R1.6). Headings and titles is kept.
- L3.53: Microsoft's Scannable content page is not a research source (R1.6). Top 10 tips and Lists are kept.
- L3.54: pep-preamble-required, skill-frontmatter-required and astro-frontmatter-schema are not claims in research.json (R1.6). pf-frontmatter-complete keeps its MUST and every required field from skills-frontmatter-required and json-schema-required.
- L3.57: pf-format-checks-tool-enforced now lists the single title "with a front-matter `title` counted as its top-level heading" and cites markdownlint-md025-front-matter-title. Checking the H1 against the front-matter title is pf-title-heading's replaced prior wording. markdownlint-custom-rules-frontmatter, codex-lint-in-ci, vale-metric-formulas and vale-script are not claims in research.json.
- L3.58: The rule and rationale now say the model reads the text whatever its headings, and that a required structure serves authors and tools (context-eng-formatting-less-important). "Lint checks belong to CI" rests on codex-lint-in-ci and agentsmd-any-headings, which are not research claims.
- L3.59: "So it compiles to a builder, a reviewer and their two verifiers" is roles-four-skills, returned as unsupported. evaluator-optimizer and agentskills-progressive-disclosure are not research claims. The rest of standard-roled-parts is kept.
- L3.60: A `domain` field and a non-`principle` type as findings come from pf-no-domain-field and pf-type-field, both returned as unsupported. The missing-field finding is kept.
- L3.61: "Not the core idea" and "runs well past the typical one to three sentences" are pf-statement's replaced prior wording. No claim fixes the statement's length (R1.3).
- L3.62: The two-to-seven bound is now in the reviewer line (ms-list-length). "Bullets that are fragments" is the value of the `bullet-sentence-form` slot (routing: Slots); the line names the team's setting rather than fixing the value.
- L3.63: "Bullets added for no mistake agents make" is pf-bullet-for-a-repeated-mistake's replaced condition, contradicted by claude-md-add-triggers-include-teammate and skills-identify-gaps. The line keeps the observed-gap form that the replacing rule supports.
- L3.65: "Not last" and "lacks the Version, Date, Author and Summary columns" are pf-change-history's replaced prior wording, and no claim fixes the history's position or columns. Skipped versions, missing dates and oldest-first order are kept.
- L3.66: "A named rule that cites no claim" is standard-research-cited, returned to the team as unsupported.
- L3.67: Each part that is still missing is a returned rule: "an unknown role" (roles-vocabulary); "a rule with no claim cited" (standard-research-cited); "`routes` or `hosts/` set" (roles-every-part-roled); "skill names and routes that differ from the ones the rules give" (roles-four-skills, roles-principle-routing). roles-principle-skill-names now fixes no names, per skills-consistent-naming.
