# Write brief: principle-formatting

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/principle-formatting/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: `rules.md`: the R1.2(b) change left two rules that both forbid copying style conventions into a principle's text. They require the same practice, and both are SHOULD.
    - `pf-only-what-the-agent-lacks` keeps "its bullets SHOULD NOT copy in a common style convention the agent already knows".
    - `pf-format-checks-tool-enforced` gained "copying in no style guide or rule a linter checks". It also gained the `rules-linter-not-style-guide` citation, whose quote is "Use a linter instead. Agent already knows common style conventions." So both rules now rest on the same reason, the agent already knowing common style conventions.
    - The repeat also appears in `what-a-reviewer-looks-for.md`. Line 12 has "copied style conventions" and line 17 has "a style guide or a linter's job copied into the text". The paired lines in `a-complete-review-must-establish.md` (line 11, "whether it copies a style convention the agent knows") and `a-build-must-establish.md` carry the same split.
    - **Fix:** state the style-convention prohibition in one rule, at SHOULD. Keep it in `pf-only-what-the-agent-lacks`, which cites `claude-code-already-knows`. Drop "style guide or" from `pf-format-checks-tool-enforced`, so that it reads "copying in no rule a linter checks", and keep `rules-linter-not-style-guide` there to back using a linter. In `what-a-reviewer-looks-for.md` line 17, write "a linter's job copied into the text" in place of "a style guide or a linter's job copied into the text".

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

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

## Round 4 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L3.5: "`pf-change-history` is kept as written for the owner to decide" describes the guideline's own process, not a practice, and it no longer holds: the routing replaced `pf-change-history` from keepachangelog-entry-per-version, keepachangelog-date-displayed and markdownlint-md043-required-headings. The practice the sentence reports is carried, not lost: an entry for every version by **pf-history-row-per-version** (keepachangelog-entry-per-version), each dated by **pf-history-dated** (keepachangelog-date-displayed), the latest first by **pf-history-newest-first** (keepachangelog-latest-first), and a required heading by **pf-change-history** (markdownlint-md043-required-headings). No claim fixes the heading as "final": MD043 checks a required list of headings, not their order at the end. The rationale's change-history bullet now says no source fixes the history's place last in the file. The sentence is recorded as `dropped`.
- L3.6: The Vale `script` link is a source research.json does not hold. Its 27 `sources` name only Vale's styles page, and no claim rests on the `script` check: the Vale claims are vale-occurrence, vale-metric and vale-existence. The metric and occurrence checks are carried by **pf-format-checks-tool-enforced** (vale-metric, vale-occurrence) and by the rationale's tool-checks bullet. The sentence is recorded as `dropped`.
- L3.7: The JSON Schema `const` link is a source research.json does not hold. Its 27 `sources` name only JSON Schema's object and enum pages, and a field's allowed values rest on json-schema-enum. The object page is carried by References and by **pf-format-checks-tool-enforced** (json-schema-required, json-schema-no-additional-properties). The sentence is recorded as `dropped`.
- L3.8: "Building effective agents" is a source research.json does not hold, and no claim rests on it. Its 27 `sources` do not list that page, and the base's evaluator-optimizer claim is not among research.json's claims. **standard-roled-parts** rests on skills-progressive-disclosure, skills-metadata-at-startup and claude-md-skills-load-on-demand. "Effective context engineering for AI agents" is carried in References. The sentence is recorded as `dropped`.
