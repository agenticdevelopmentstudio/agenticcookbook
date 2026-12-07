---
id: 51a6fb7d-6668-4e64-9bc0-aa5b568092a3
title: "Principle Formatting"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-21
modified: 2026-11-21
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How a cookbook principle is shaped: full frontmatter, one title, the key point first, actionable bullets, its reasons, a dated history, slots and roled parts."
platforms: []
tags:
  - principle
  - artifact-formatting
  - cookbook
  - authoring
depends-on: []
related:
  - dccc22a6-94f3-4cfc-8b30-bae18c56f6f0
  - 2945503d-8e92-44ca-bc64-20285eb29296
  - 99eb40d3-98a6-4213-9fee-f8a62694dba4
  - 456f23bd-4523-47e8-9541-073ac046f2ad
references:
  - https://code.claude.com/docs/en/memory
  - https://code.claude.com/docs/en/best-practices
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - https://learn.chatgpt.com/docs/agent-configuration/agents-md
  - https://docs.grok.com/build/agents-window/rules
  - https://diataxis.fr/explanation/
  - https://developers.google.com/style/lists
  - https://developers.google.com/style/headings
  - https://learn.microsoft.com/en-us/style-guide/scannable-content/lists
  - https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice
  - https://keepachangelog.com/en/1.1.0/
  - https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
  - https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
  - https://www.writethedocs.org/guide/docs-as-code/
  - https://www.writethedocs.org/guide/writing/docs-principles/
  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md
  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md
  - https://docs.vale.sh/topics/styles
  - https://json-schema.org/understanding-json-schema/reference/object
  - https://json-schema.org/understanding-json-schema/reference/enum
  - https://arxiv.org/abs/2307.03172
  - https://arxiv.org/abs/2507.11538
  - https://www.trychroma.com/research/context-rot
  - https://www.humanlayer.dev/blog/writing-a-good-claude-md
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-21"
triggers:
  - artifact-authoring
---

# Principle Formatting

A cookbook principle is a short Markdown artifact that agents load. It carries every required frontmatter field and one title, and puts its core idea, the most important point, first with the reason it holds. Its bullets are specific and of one shape, it holds only what the agent lacks, it is sized against what the agent always loads, and it leaves to tools every check a script can decide. It keeps a dated change history with the newest version first.

A principle conforms to this guideline when it keeps every MUST rule in `## Rules` and keeps each SHOULD rule or records why it does not. The keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers how a principle artifact in this cookbook is written: its frontmatter, title, opening statement, bullets, length, change history, links to detail, research folder and, when it carries them, its roled parts. How a guideline is laid out belongs to [adc.guideline.cookbook.authoring.guideline-formatting](cookbook:99eb40d3-98a6-4213-9fee-f8a62694dba4), and which frontmatter fields the cookbook requires is set in `guide/introduction/conventions.md`.

## Rules

- **pf-frontmatter-complete**: Every required frontmatter field of a principle MUST be present, per the cookbook's conventions, each meeting that field's stated rules, so a schema's `required` list can check that none is missing (claims: skills-frontmatter-required, json-schema-required)
- **pf-summary-what-and-when**: A principle's frontmatter `summary` SHOULD say both what the principle is about and when it applies, because until a compiled skill is triggered its name and description are the only part of it loaded at startup, and the request is matched against them (claims: skills-description-what-and-when, skills-best-description-what-and-when, skills-metadata-at-startup)
- **pf-single-title**: A principle SHOULD have exactly one level-1 heading, the first heading of the document, serving as its one title, where a front-matter `title` counts as that heading, so it SHOULD NOT have both a front-matter `title` and an H1, nor a second level-1 heading (claims: google-unique-h1, markdownlint-md025-single-title, markdownlint-md025-front-matter-title)
- **pf-statement**: A principle SHOULD open its body with its most important point, front-loaded for scanning, as content placed directly under the title rather than another heading, and SHOULD put that statement before its bullets, since readers give the first lines the most gazes and models under many instructions favour the earlier ones (claims: ms-lead-with-most-important, nng-most-important-first-two-paragraphs, google-heading-followed-by-content, nng-first-lines-more-gazes, ifscale-earlier-bias, lost-in-the-middle)
- **pf-key-guidance-first**: A principle SHOULD put the bullets that matter most before the rest, so a skimming reader meets the key point first and models, which favour earlier instructions and use the middle of a long context worst, meet it where they use it best (claims: nng-most-important-first-two-paragraphs, ms-lead-with-most-important, wtd-skimmable, ifscale-earlier-bias, lost-in-the-middle)
- **pf-actionable-guidance**: When its statement alone is not self-evident in practice, a principle SHOULD include bullet points with practical applications that translate the idea into focused, actionable guidance, specific and concise enough to be followed consistently and matched to how fragile the task is (claims: rules-focused-actionable, claude-md-specific-concise, skills-degrees-of-freedom)
- **pf-bullet-right-altitude**: Each bullet SHOULD be specific enough to guide behaviour yet flexible enough to serve as a strong heuristic, neither a vague platitude nor a brittle hard-coded step (claims: context-eng-right-altitude, skills-degrees-of-freedom)
- **pf-bullet-sentence-form**: Every bullet of a principle SHOULD share one structure, in the form the team's `bullet-sentence-form` setting gives (claims: ms-list-consistent-structure, google-list-parallel, ms-list-periods-complete-sentences)
- **pf-bullet-list-shape**: A principle's list of bullets SHOULD hold two to seven fairly short items and SHOULD NOT make a single point a list of one, holding at least two and, where it can, no more than seven (claims: ms-list-length, google-list-not-one-item)
- **pf-state-why**: A principle SHOULD say why it holds, the motivation and the forces behind it and not only what to do, so the agent can target its behaviour and a later reader need not blindly accept or blindly change it (claims: prompting-explain-why, adr-without-rationale, adr-context-forces, diataxis-explanation-deepens)
- **pf-only-what-the-agent-lacks**: A principle SHOULD hold only what the agent does not already have and could not work out by itself, the smallest set of high-signal guidance that yields the behaviour wanted, and its bullets SHOULD NOT copy in a common style convention the agent already knows, since every loaded token competes with the rest (claims: skills-only-add-missing-context, skills-concise-is-key, claude-code-only-what-cant-work-out, context-eng-smallest-high-signal, claude-code-already-knows)
- **pf-bullet-for-an-observed-gap**: A bullet SHOULD answer a gap seen when the agent runs without it, such as a mistake it makes a second time or context a new teammate would need, and the gaps SHOULD be found by running the agent without the guidance and writing evaluations before extensive content (claims: claude-md-add-triggers-include-teammate, skills-identify-gaps, claude-md-add-when-same-mistake, rules-add-on-repeated-mistake, skills-evaluations-first)
- **pf-brevity**: A principle SHOULD be brief, giving just enough information, and its body SHOULD stay within the team's `principle-body-line-cap` setting (claims: ms-be-brief, claude-md-under-200-lines, skills-body-under-500-lines, rules-under-500-lines, adr-one-or-two-pages, humanlayer-under-300-lines)
- **pf-always-loaded-budget**: A principle that loads on every task SHOULD be sized together with everything else the agent always loads, not one file alone, against the hosts' limits for that total (Claude Code targets under 200 lines per always-loaded file, and Codex stops adding instruction files once their combined size reaches 32 KiB by default), because every always-loaded line takes attention on every task and accuracy falls as instructions and input grow, while a principle compiled to skills loads only its name and description until triggered (claims: claude-code-every-line-attention, claude-md-under-200-lines, codex-32kib-combined, codex-split-nested, skills-metadata-at-startup, context-eng-attention-budget, ifscale-density-degrades, chroma-context-rot, humanlayer-instruction-count)
- **pf-change-history**: A principle SHOULD keep a change history of its versions under a heading the team requires, so a heading check such as markdownlint MD043 can confirm it is there (claims: keepachangelog-entry-per-version, markdownlint-md043-required-headings)
- **pf-history-row-per-version**: The change history SHOULD have an entry for every version (claim: keepachangelog-entry-per-version)
- **pf-history-dated**: Each change history entry SHOULD show its version's release date (claim: keepachangelog-date-displayed)
- **pf-history-newest-first**: The change history SHOULD list the latest version first (claim: keepachangelog-latest-first)
- **pf-format-checks-tool-enforced**: Each format check a script can decide SHOULD be run by a tool the way code checks are run, such as a schema, a linter or CI, not left to the agent, the principle's prose or a reviewer, and the principle's text SHOULD hold only guidance no tool can check, copying in no rule a linter checks, since the model reads the text whatever its headings or exact formatting, so a required structure serves authors and tools: the required and refused frontmatter fields and a field's allowed values by schema, the required headings and the single title (a front-matter `title` counted as the top-level heading) by a Markdown linter, and counts of sentences, words or lines, how often a token appears, length and density limits over a block's counts, and banned forms by a prose linter (claims: wtd-docs-as-code, claude-code-deterministic-enforcement, skills-prefer-scripts, humanlayer-no-linter-job, rules-linter-not-style-guide, context-eng-formatting-less-important, json-schema-required, json-schema-enum, json-schema-no-additional-properties, markdownlint-md043-required-headings, markdownlint-md025-single-title, markdownlint-md025-front-matter-title, vale-occurrence, vale-metric, vale-existence)
- **exceptionless-rules-enforced-outside-text**: A requirement that must hold every time, with no exception, SHOULD be enforced by a hook, a deny rule or a setting rather than stated only in the principle's text, and a line the agent keeps ignoring SHOULD NOT be answered with added emphasis alone (claims: claude-code-deterministic-enforcement, claude-code-important-wont-fix)
- **no-conflicting-instructions**: A principle SHOULD NOT hold instructions that contradict each other or contradict another loaded artifact, and outdated or conflicting instructions SHOULD be removed, because the model may follow either one (claim: claude-md-contradictions)
- **consistent-terminology**: A principle SHOULD choose one term for each concept and use it throughout (claim: skills-consistent-terminology)
- **no-time-sensitive-content**: A principle SHOULD NOT hold information that will become outdated (claim: skills-no-time-sensitive)
- **standard-roled-parts**: A principle the cookbook adds or rewrites SHOULD give each part but the intro and the change history a role, so each skill compiled from it loads only the parts its task needs (claims: skills-progressive-disclosure, skills-metadata-at-startup, claude-md-skills-load-on-demand)
- **standard-named-rules**: Each rule of a roled principle SHOULD be its own bullet of a `rules` part, `- **kebab-name**: … MUST|SHOULD|MAY …`, one rule to a bullet, grouped under the part's heading rather than written as dense paragraphs, the bullets all of one structure (claims: claude-md-headers-and-bullets, ms-list-consistent-structure)
- **standard-one-source-per-topic**: A principle's topic SHOULD be written once, in one folder, so the same guidance is never stated twice, in diverging or contradicting forms (claims: claude-md-contradictions, wtd-pointers-not-copies)
- **standard-link-detail-not-copy**: Detailed guidance such as procedures and reference material SHOULD live in the artifact that owns it and be linked from the principle, not copied in (claims: rules-reference-not-copy, skills-overview-points-to-detail, wtd-pointers-not-copies, diataxis-explanation-absorbs)
- **link-detail-one-level-deep**: Detail a principle links to SHOULD be linked directly from it, one level deep, not reached through a file that links on (claim: skills-references-one-level-deep)
- **standard-research-kept**: A principle SHOULD be written from research kept in its folder's `research/`, so the reasons and forces behind it stay recoverable (claims: adr-without-rationale, adr-context-forces)
- **roles-principle-may-be-roled**: A principle MAY carry roles, as a guideline does, and is then compiled to skills whose bodies load only when a task calls for them (claims: skills-progressive-disclosure, claude-md-skills-load-on-demand)
- **roles-intro-history-unroled**: The intro and the change history of a roled principle SHOULD NOT carry a role: the intro leads with the main point, which every compiled skill gets, and the change history is written for people, so none of the skills an agent loads gets it, since a part every skill loads costs attention on every task (claims: ms-lead-with-most-important, keepachangelog-for-humans, claude-code-every-line-attention)
- **roles-principle-skill-names**: The skills a roled principle compiles to SHOULD be named by one consistent pattern (claim: skills-consistent-naming)
- **roles-rationale-references-linked**: A roled principle's `rationale` and `references` parts SHOULD go to each skill's linked reference files, not its SKILL.md, so the body loaded on activation stays a short overview pointing to detail (claims: skills-body-under-500-lines, skills-overview-points-to-detail, skills-references-one-level-deep, skills-progressive-disclosure)

## Slots

- `bullet-sentence-form`: the one form every bullet of a principle takes, such as a complete sentence or a fragment; the team states it as that form, with how a bullet of that form is punctuated.
- `principle-body-line-cap`: the most lines a principle's body may hold, not counting its frontmatter and its change history; the team states it as a line count, the figure the cap should name depending on whether its principles load always, on every task, or as skills.

## How to keep the rules

This part is informative: it gives one way to keep the rules with this cookbook's tools.

- Start from the frontmatter block in `guide/introduction/conventions.md`, and write a `summary` that says what the principle covers and when it applies.
- Write the principle's one title as the front-matter `title`, use no `# Title` H1 and no other level-1 heading anywhere in the body, and leave markdownlint MD025 at its default, which reports any H1 after a front-matter title. Owner ruling Q12 has the research govern here: where the cookbook's conventions still ask for an H1 matching the `title`, the conventions change to match this guideline.
- Write the statement first, as the paragraph a reader who stops there still acts on, and give the reason the principle holds in it or in the bullet it explains.
- Write each bullet in the team's `bullet-sentence-form` as a concrete action, most important first. When a bullet needs a procedure, a table or a worked case, link the guideline that holds it directly instead of copying it in.
- Before adding a bullet, run the agent without it and note what it gets wrong or lacks. Leave out conventions the agent already follows and anything a linter checks.
- When the principle loads on every task, count it with every other always-loaded file and weigh that total against the hosts' limits, and keep its body within the team's `principle-body-line-cap`.
- Let tools decide what they can: `cookr validate` for the frontmatter, the roles and the citations, and a markdownlint or Vale rule for headings, the title and counts. Keep the reviewer for whether the statement holds the core idea, leading with the main point, and whether the bullets are actionable.
- For a roled principle, give every part but the intro and the change history one role with `cookr roles set`, then run `cookr roles check` to confirm the census of roled parts and the four skills it compiles to, and that every rule has its build line.
- Record each new version with `cookr bump <folder> --summary "<what changed>"`, which adds a dated entry to the change history, newest first.

## Examples

This part is informative: it shows a short principle that keeps the rules.

A short principle, shown as its compiled doc with the frontmatter cut to the fields the rules name (the front-matter `title` is its one title, and `##` marks the change history; every other required field is present in the real file):

```text
title: "Explicit Over Implicit"
type: principle
summary: "Make behaviour visible in code and config; apply it when choosing between a convention and a declaration."

State what code does where a reader looks for it. Hidden behaviour is the
behaviour nobody reviews, so it is the first to break unnoticed.

- Declare a dependency where it is used instead of resolving it from a global.
- Name a default in configuration instead of burying it in a constructor.
- Link the dependency-injection guideline for how; this principle says only why.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.0 | 2026-11-21 | Name | Adds the configuration bullet |
| 1.0.0 | 2026-04-04 | Name | Initial creation |
```

The principle has one title, the statement opens the body and says why, the bullets share one structure, the third links the detail rather than copying it, and the history has a dated entry per version, newest first.

## What a reviewer looks for

This part is informative: it lists what a review of a principle looks for.

- A missing required frontmatter field
- A `summary` that names the subject but not when the principle applies
- More than one title: a front-matter `title` and an H1, a second level-1 heading, or a heading placed before the title
- A body that does not open with the statement, a statement that does not lead with the most important point, or bullets or a heading placed before the statement
- The most important bullets buried below the rest
- A statement that is not self-evident in practice with no bullets applying it
- Bullets that are vague platitudes or brittle hard-coded steps, bullets that do not share one structure in the team's `bullet-sentence-form`, long items, and a list of one item and any other list outside two to seven fairly short items
- Guidance with no reason given for it
- Text the agent already knows, has or could work out: copied style conventions, or bullets added for no gap the agent shows without them, such as a mistake agents make
- Two terms for one concept, content that will go out of date, or instructions that contradict each other
- A body longer than the team's `principle-body-line-cap` allows, or principles whose always-loaded total is not weighed against the hosts' limits
- Detailed guidance copied in from a guideline instead of linked, linked through a file that links on, or the same guidance stated in two artifacts in different forms
- A change history that is not under a required heading, skips a version, lacks a date on an entry, or lists the oldest first
- A check a script can decide left to prose or to the reviewer, a linter's job copied into the text, or an exceptionless requirement left to emphasis in the text
- Research missing from the principle's `research/` folder
- In a roled principle: another part with no role, an intro or change history that carries one, a rule bullet that is not `- **kebab-name**: …` with an RFC 2119 keyword, `rationale` or `references` placed in a SKILL.md, or skill names that follow no one consistent pattern

## A complete review must establish

This part is informative: it lists what a complete review of a principle covers.

- Every required frontmatter field was checked against `guide/introduction/conventions.md`
- The `summary` was read for both what the principle covers and when it applies
- The document was checked for exactly one title, a front-matter `title` counted as one, and for any other level-1 heading
- The statement was confirmed to open the body, to lead with the most important point, and to come before any other heading and the bullets
- The statement was weighed for whether it is self-evident in practice, and if not, for bullets that apply it
- Each bullet was read for being specific yet usable as a heuristic and for the team's `bullet-sentence-form`, the list for its length, and the order for the most important bullets first
- The principle was checked for the reason it holds
- Each bullet was weighed for whether the agent already has it or could work it out alone, whether it copies a style convention the agent knows, and whether it answers a gap the agent shows without it
- The text was checked for one term per concept, for content that will go out of date, and for instructions that contradict each other
- The body's length was counted against the team's `principle-body-line-cap`, and, for a principle that loads on every task, its share of the always-loaded total was weighed against the hosts' limits
- The topic was checked for a single folder, and detailed guidance for being linked one level deep, not copied, and for agreeing with the artifact that owns it
- The change history was checked for a required heading, an entry per version, a date on each entry and newest-first order
- Each format check was checked for a tool that decides it, any left to prose or review, or copied into the text as a linter's job, was reported, and each exceptionless requirement was checked for enforcement outside the text
- The principle's `research/` folder was checked for being present
- For a roled principle: the role of every part but the intro and the change history, the unroled intro and change history, every rule's name and keyword, the placement of `rationale` and `references`, and the four skills' names for one consistent pattern were checked
- Each finding names the rule it breaks

## A build must establish

- `pf-frontmatter-complete`: every frontmatter field the conventions require is present and meets its stated rules
- `pf-summary-what-and-when`: the `summary` says what the principle covers and when it applies
- `pf-single-title`: the principle has one title, used once, a front-matter `title` counted as one, and no second level-1 heading
- `pf-statement`: the body opens under the title with the most important point, before any other heading and before the bullets
- `pf-key-guidance-first`: the bullets that matter most come first
- `pf-actionable-guidance`: unless the statement is self-evident in practice, bullets apply it as focused, actionable guidance
- `pf-bullet-right-altitude`: each bullet is specific enough to guide behaviour yet flexible enough to serve as a heuristic
- `pf-bullet-sentence-form`: every bullet shares one structure, in the team's `bullet-sentence-form`
- `pf-bullet-list-shape`: the list holds two to seven fairly short items, and no list has one item
- `pf-state-why`: the principle says why it holds
- `pf-only-what-the-agent-lacks`: the principle holds only what the agent lacks, with no style convention the agent already knows copied in
- `pf-bullet-for-an-observed-gap`: each bullet answers a gap seen when the agent runs without it
- `pf-brevity`: the body is brief and within the team's `principle-body-line-cap`
- `pf-always-loaded-budget`: a principle that loads on every task was sized with everything else always loaded, against the hosts' limits
- `pf-change-history`: the principle keeps a change history under a heading the team requires
- `pf-history-row-per-version`: the change history has an entry for every version
- `pf-history-dated`: each change history entry shows its version's date
- `pf-history-newest-first`: the change history lists the latest version first
- `pf-format-checks-tool-enforced`: every format check a script can decide is run by a schema, a linter or CI, and the text holds only guidance no tool can check
- `exceptionless-rules-enforced-outside-text`: each requirement with no exception is enforced by a hook, deny rule or setting, not by emphasis in the text
- `no-conflicting-instructions`: no two instructions contradict each other or another loaded artifact
- `consistent-terminology`: each concept has one term, used throughout
- `no-time-sensitive-content`: the principle holds nothing that will go out of date
- `standard-roled-parts`: each part but the intro and the change history of a principle the cookbook adds or rewrites has a role
- `standard-named-rules`: each rule is its own `- **kebab-name**: … MUST|SHOULD|MAY …` bullet of a `rules` part
- `standard-one-source-per-topic`: the topic is written once, in one folder
- `standard-link-detail-not-copy`: detailed guidance is linked from the artifact that owns it, not copied in
- `link-detail-one-level-deep`: linked detail is reached directly, one level deep
- `standard-research-kept`: the principle's research is kept in its folder's `research/`
- `roles-principle-may-be-roled`: a principle that carries roles is compiled to skills that load its parts on demand
- `roles-intro-history-unroled`: the intro and the change history carry no role
- `roles-principle-skill-names`: the principle's skills follow one consistent naming pattern
- `roles-rationale-references-linked`: `rationale` and `references` are in linked reference files, not a SKILL.md

## Rationale

This part is informative: it gives the reasons and sources behind the rules.

- `pf-frontmatter-complete`: Anthropic's Agent Skills format requires named frontmatter fields with stated validation rules, and JSON Schema's `required` keyword names the properties a document must have, so required fields are checked by schema. The skills format states a requirement, not advice, so the rule is a MUST.
- `pf-summary-what-and-when`: Until a skill is triggered only its name and description occupy context, and Anthropic's skill overview and authoring guide both ask that the description say what the skill does and when to use it. The authoring guide states it as advice, so the rule is a SHOULD. Research finds the cookbook conventions' ~120-character `summary` tight for that job, and under owner ruling Q12 the conventions change to match the research.
- `pf-single-title`: Google gives each page a unique level-1 heading used once, and markdownlint MD025 treats an h1 on the first line, or a front-matter title, as the title and reports a second. No outside source requires the H1 to equal the frontmatter title, or asks for an H1 that repeats it. A style guide and a linter default are advice, so the rule is a SHOULD. The cookbook conventions still ask for both, and owner ruling Q12 settles that clash: where research finds against the conventions, the conventions change to match the research, so a principle keeps one title.
- `pf-statement`, `pf-key-guidance-first`: Microsoft leads with what is most important, NN/g puts the most important points in the first two paragraphs and finds the first lines get the most gazes, Write the Docs writes key points first for skimming, and Google follows a heading with content. Models favour earlier instructions under many instructions (IFScale) and use the middle of a long context worst (Lost in the Middle). Lost in the Middle also finds the end used well and IFScale is one preprint, so the position evidence favours the start only among instructions. Each source recommends, so the rules are SHOULD. No source fixes the statement's length.
- `pf-actionable-guidance`, `pf-bullet-right-altitude`: Anthropic sets instructions at an altitude specific enough to guide behaviour yet flexible enough to give strong heuristics, and matches how specific an instruction is to the task's fragility; Claude Code finds specific, concise instructions followed more consistently; the Cursor-style rules page asks for focused, actionable rules. Each is advice.
- `pf-bullet-sentence-form`, `pf-bullet-list-shape`: Microsoft makes a list's items consistent in structure and Google gives every item one syntax and structure, so the bullets share one form; Microsoft keeps a list to at least two and, where it can, no more than seven fairly short items, and Google never makes a list of one. Microsoft also allows items that are not complete sentences, so no source fixes the sentence form, and it is the `bullet-sentence-form` slot.
- `pf-state-why`, `standard-research-kept`: Anthropic finds the motivation behind an instruction yields better-targeted responses, Diátaxis's explanation deepens understanding of its subject, and Nygard notes that a newcomer without a decision's rationale can only blindly accept or blindly change it, so he keeps the forces behind a decision in its context section.
- `pf-only-what-the-agent-lacks`: Anthropic asks for the smallest set of high-signal tokens holding only context the model does not already have, every loaded token competing with the rest; and Claude Code keeps an always-loaded file to what the model cannot find or work out itself and says it already knows most of what authors want to write.
- `pf-bullet-for-an-observed-gap`: Claude Code adds an instruction when the model makes a mistake a second time, or for context a new teammate would need; the Cursor-style rules page adds rules when the agent repeats a mistake; Anthropic runs the model without the guidance, documents its failures or missing context, and writes evaluations before extensive content. A repeated mistake is one gap among several, so the rule names the observed gap.
- `pf-brevity`, `pf-always-loaded-budget`: No source fixes a line count for a principle, so the cap is the `principle-body-line-cap` slot. Microsoft asks for just enough information. The budgets the sources give: Claude Code under 200 lines per always-loaded file, a practitioner guide under 300, a SKILL.md body and a Cursor-style rule under 500, Nygard one or two pages, and Codex stops loading instruction files at 32 KiB combined by default and says to split them across nested directories. Every always-loaded line costs attention on every task, every token depletes the attention budget, performance degrades as input grows, and accuracy falls with the instruction count.
- `pf-change-history`, `pf-history-row-per-version`, `pf-history-dated`, `pf-history-newest-first`: Keep a Changelog has an entry for every version, shows each one's release date and lists the latest first, and MD043 checks a file's headings against a required list. These are recommendations, so the outside evidence holds them at SHOULD, and no source fixes the history's heading, its place last in the file, or its four columns of Version, Date, Author and Summary, so a history kept as a table is checked for a row per version, a date on each row and newest-first order.
- `pf-format-checks-tool-enforced`, `exceptionless-rules-enforced-outside-text`: Docs as code tests documentation with the same tools as code; Claude Code puts what must happen every time in a hook, deny rule or setting and says emphasis probably won't fix a line the model keeps ignoring; Anthropic prefers scripts for deterministic work; the Cursor-style rules page sends that work to a linter rather than into the rules; a practitioner guide never gives a model a linter's job; and Anthropic finds a prompt's exact formatting matters less as models improve, so the model reads the content whatever its headings. markdownlint (MD025, MD043), Vale (`occurrence`, `metric`, `existence`) and JSON Schema (`required`, `enum`, refusing unlisted properties) decide the structural checks. The second check refuted the emphasis claim in part, so that rule cannot be a MUST, and the rest is advice.
- `no-conflicting-instructions`, `consistent-terminology`, `no-time-sensitive-content`: When two instructions contradict, the model may pick either, and Claude Code asks for outdated or conflicting ones to be removed; Anthropic's skill guide asks for one term used throughout and for no information that will become outdated.
- `standard-roled-parts`, `roles-principle-may-be-roled`, `roles-rationale-references-linked`, `link-detail-one-level-deep`: Skills use progressive disclosure, so only what a task needs occupies context; until a skill is triggered only its name and description load; Claude Code moves task-specific instructions into skills loaded on demand; and Anthropic keeps a SKILL.md body under 500 lines as an overview pointing to detail in files linked one level deep, because nested references may be read only in part. A roled principle compiles to a builder, a reviewer and their two verifiers.
- `standard-named-rules`, `roles-principle-skill-names`: Claude Code finds instructions under headers and bullets easier to follow than dense paragraphs, Microsoft keeps a list's items to one structure, and Anthropic recommends one consistent naming pattern for skills, offering the gerund form as a consideration only. No research claim backs a check for a named rule that cites no claim: the evidence-citation standards (AGREE II, IOM) could not be fetched, so that rule is recorded unsupported.
- `standard-one-source-per-topic`, `standard-link-detail-not-copy`: When two instructions contradict, Claude may pick either, so a topic is written in one place; the Cursor-style rules page references a file instead of copying it; Write the Docs points to one copy to prevent parallel maintenance; Anthropic points SKILL.md to detail in separate files; Diátaxis warns that explanation absorbs instruction and reference material, which belongs in its own place.
- `roles-intro-history-unroled`: The intro leads with the most important point, so the main point comes first and reaches every reader of every skill; a change history is written for people, not machines, and every line an agent always loads costs attention on every task, so the history stays out of the skills.

## References

This part is informative: the sources the research drew on. Each is an informative reference; none is normative.

- [Claude Code: memory](https://code.claude.com/docs/en/memory)
- [Claude Code: best practices](https://code.claude.com/docs/en/best-practices)
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Agent Skills best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Codex: custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), OpenAI
- [Grok Build: rules (Cursor-style rules)](https://docs.grok.com/build/agents-window/rules)
- [Diátaxis: explanation](https://diataxis.fr/explanation/)
- [Google style guide: lists](https://developers.google.com/style/lists)
- [Google style guide: headings](https://developers.google.com/style/headings)
- [Microsoft style guide: lists](https://learn.microsoft.com/en-us/style-guide/scannable-content/lists)
- [Microsoft style guide: top 10 tips](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice)
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/)
- [Nygard: Documenting architecture decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [NN/g: F-shaped pattern of reading](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)
- [Write the Docs: docs as code](https://www.writethedocs.org/guide/docs-as-code/)
- [Write the Docs: documentation principles](https://www.writethedocs.org/guide/writing/docs-principles/)
- [markdownlint MD025](https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md)
- [markdownlint MD043](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md)
- [Vale: styles](https://docs.vale.sh/topics/styles)
- [JSON Schema: object](https://json-schema.org/understanding-json-schema/reference/object)
- [JSON Schema: enum](https://json-schema.org/understanding-json-schema/reference/enum)
- [Liu et al.: Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [IFScale: How Many Instructions Can LLMs Follow at Once](https://arxiv.org/abs/2507.11538)
- [Chroma: context rot](https://www.trychroma.com/research/context-rot)
- [HumanLayer: writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-21 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation, written from its research |
