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
summary: "How a cookbook principle is shaped: complete frontmatter, one title, its most important point first, actionable bullets, a dated history, slots and roled parts."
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
  - https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
  - https://keepachangelog.com/en/1.1.0/
  - https://www.writethedocs.org/guide/docs-as-code/
  - https://www.writethedocs.org/guide/writing/docs-principles/
  - https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md025.md
  - https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md043.md
  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md
  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md
  - https://docs.vale.sh/topics/styles
  - https://json-schema.org/understanding-json-schema/reference/object
  - https://json-schema.org/understanding-json-schema/reference/enum
  - https://code.claude.com/docs/en/memory
  - https://code.claude.com/docs/en/best-practices
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - https://cursor.com/docs/context/rules
  - https://docs.grok.com/build/agents-window/rules
  - https://developers.openai.com/codex/guides/agents-md
  - https://learn.chatgpt.com/docs/agent-configuration/agents-md
  - https://diataxis.fr/explanation/
  - https://developers.google.com/style/headings
  - https://developers.google.com/style/lists
  - https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice
  - https://learn.microsoft.com/en-us/style-guide/scannable-content/lists
  - https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
  - https://arxiv.org/abs/2307.03172
  - https://arxiv.org/abs/2507.11538
  - https://research.trychroma.com/context-rot
  - https://www.trychroma.com/research/context-rot
  - https://www.humanlayer.dev/blog/writing-a-good-claude-md
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-21"
triggers:
  - artifact-authoring
---

# Principle Formatting

A cookbook principle is a short Markdown artifact that agents load. It opens with complete frontmatter, one title and a statement that leads with its most important point, follows with specific bullets, says why it holds, and ends with a dated change history, newest first. It holds only what the agent cannot work out for itself and no tool can check; when it loads on every task, it is sized against everything an agent always loads, and a roled principle's parts carry roles so each skill compiled from it loads only what its task needs.

A principle conforms to this guideline when it keeps every MUST rule in `## Rules` and keeps each SHOULD rule or records why it does not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers how a principle artifact in this cookbook is laid out and written: its frontmatter, title, statement, bullets, length, change history, roled parts, rule names and skill names, and which of its checks belong to tools. How a guideline is laid out belongs to [adc.guideline.cookbook.authoring.guideline-formatting](cookbook:99eb40d3-98a6-4213-9fee-f8a62694dba4), and the meaning of each requirement keyword to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad). The frontmatter fields themselves are listed in `guide/introduction/conventions.md`.

## Rules

- **pf-frontmatter-complete**: Every frontmatter field `guide/introduction/conventions.md` requires MUST be present. (claims: skills-frontmatter-required, json-schema-required)
- **pf-summary-what-and-when**: The frontmatter `summary` SHOULD say both what the principle is about and when it applies, because a compiled skill's name and description are the only part of it loaded at startup. (claims: skills-description-what-and-when, skills-best-description-what-and-when, skills-metadata-at-startup)
- **pf-single-title**: A principle SHOULD have exactly one title, one top-level heading serving as its title, where a frontmatter `title` counts as that heading, so the title is either the frontmatter `title` or a level-1 heading on the first line of the document, never both, and no second level-1 heading follows it. (claims: google-unique-h1, markdownlint-md025-single-title, markdownlint-md025-front-matter-title)
- **pf-statement**: The paragraph directly after the title, the statement, SHOULD lead with the principle's most important point and come before any other heading and before the bullets, since the first lines of a page get the most gazes, models under many instructions favour the earlier ones, and models use the middle of a long context worst. (claims: ms-lead-with-most-important, nng-most-important-first-two-paragraphs, google-heading-followed-by-content, nng-first-lines-more-gazes, ifscale-earlier-bias, lost-in-the-middle)
- **pf-key-guidance-first**: A principle SHOULD put the bullets that matter most before the rest, since skimmable writing puts the key point first, models under many instructions favour the earlier ones, and models use the middle of a long context worst. (claims: nng-most-important-first-two-paragraphs, ms-lead-with-most-important, wtd-skimmable, ifscale-earlier-bias, lost-in-the-middle)
- **pf-actionable-guidance**: When the statement alone is not self-evident in practice, the principle SHOULD include bullet points with practical applications of it, translating the statement into focused, actionable guidance. (claims: rules-focused-actionable, claude-md-specific-concise, skills-degrees-of-freedom)
- **pf-bullet-right-altitude**: Each bullet SHOULD be specific enough to guide a decision yet flexible enough to work as a heuristic. (claims: context-eng-right-altitude, skills-degrees-of-freedom)
- **pf-bullet-sentence-form**: Each bullet SHOULD be written in the sentence form the team's `bullet-sentence-form` setting names, every bullet of a list in the same form. (claims: ms-list-consistent-structure, google-list-parallel, ms-list-periods-complete-sentences)
- **pf-bullet-list-shape**: A list of bullets SHOULD hold two to seven fairly short items, at least two and, where it can, no more than seven, all of one structure. (claims: ms-list-length, ms-list-consistent-structure, google-list-parallel, google-list-not-one-item)
- **pf-state-why**: A principle SHOULD say why it holds (the motivation, the constraints or the design decision behind it), not only what to do, so the agent can target its behaviour and a later reader need not blindly accept or blindly change it. (claims: prompting-explain-why, adr-without-rationale, adr-context-forces, diataxis-explanation-deepens)
- **pf-only-what-the-agent-lacks**: A principle's text SHOULD hold only the guidance the agent could not work out for itself and no tool can check, the smallest high-signal set that produces the behaviour wanted, since the model reads the text whatever its headings; it SHOULD NOT copy in common style conventions the agent already knows or anything a linter can check. (claims: skills-only-add-missing-context, skills-concise-is-key, claude-code-only-what-cant-work-out, context-eng-smallest-high-signal, rules-linter-not-style-guide, claude-code-already-knows, humanlayer-no-linter-job, claude-code-deterministic-enforcement, context-eng-formatting-less-important)
- **pf-bullet-for-an-observed-gap**: A bullet SHOULD be added for a gap the agent shows when it runs the task without it, such as making the same mistake again or lacking context a new teammate would need, so each bullet answers an observed failure or missing context rather than an imagined one. (claims: claude-md-add-triggers-include-teammate, skills-identify-gaps, claude-md-add-when-same-mistake, rules-add-on-repeated-mistake, skills-evaluations-first)
- **pf-brevity**: A principle's body, excluding its frontmatter and change history, SHOULD give just enough information, running to no more lines than the team's `principle-body-line-cap` setting. (claims: ms-be-brief, claude-md-under-200-lines, skills-body-under-500-lines, rules-under-500-lines, adr-one-or-two-pages, humanlayer-under-300-lines)
- **pf-always-loaded-budget**: Principles that load on every task SHOULD be sized against the budget for everything an agent always loads, not one file alone, because every always-loaded line takes some of the agent's attention on every task and instruction-following accuracy falls as instruction density grows; the hosts set that budget (Claude Code targets under 200 lines per always-loaded file, and Codex stops adding instruction files once their combined size reaches 32 KiB by default), and of a principle compiled to skills only each skill's name and description load at startup. (claims: claude-code-every-line-attention, claude-md-under-200-lines, codex-32kib-combined, codex-split-nested, skills-metadata-at-startup, context-eng-attention-budget, ifscale-density-degrades, chroma-context-rot, humanlayer-instruction-count)
- **pf-change-history**: A principle SHOULD keep a change history in a section under a required heading, so a tool such as markdownlint MD043 can check that the section is there. (claims: keepachangelog-entry-per-version, keepachangelog-date-displayed, markdownlint-md043-required-headings)
- **pf-history-row-per-version**: The change history SHOULD have an entry (a row, in a table) for every version. (claim: keepachangelog-entry-per-version)
- **pf-history-dated**: Each change history entry SHOULD show its version's date. (claim: keepachangelog-date-displayed)
- **pf-history-newest-first**: The change history SHOULD list the latest version first. (claim: keepachangelog-latest-first)
- **pf-format-checks-tool-enforced**: Each format check a script can decide (the required fields and the `type` value by schema, the required headings, the single title with a front-matter `title` counted as its top-level heading, sentence, word or line counts, how often a token appears, and structural checks such as paragraphs per section) SHOULD be enforced by a tool run the way code checks are run (a schema, a linter or CI), not left to the agent's prose or to a reviewer. (claims: wtd-docs-as-code, claude-code-deterministic-enforcement, skills-prefer-scripts, humanlayer-no-linter-job, json-schema-required, json-schema-enum, json-schema-no-additional-properties, markdownlint-md043-required-headings, markdownlint-md025-single-title, markdownlint-md025-front-matter-title, vale-occurrence, vale-metric, vale-existence)
- **exceptionless-rules-enforced-outside-text**: A requirement that has to hold every time, without exception, SHOULD be enforced outside the principle's text, by a hook, a deny rule, a setting or a check, not by adding emphasis to the text, since the model may decide a guideline does not apply. (claims: claude-code-deterministic-enforcement, claude-code-important-wont-fix)
- **no-conflicting-instructions**: A principle SHOULD NOT state an instruction that contradicts another of its own or of the instructions loaded with it, since the model may then pick either one arbitrarily. (claim: claude-md-contradictions)
- **consistent-terminology**: A principle SHOULD choose one term for each concept and use it throughout. (claim: skills-consistent-terminology)
- **no-time-sensitive-content**: A principle SHOULD NOT hold information that will become outdated, such as guidance tied to a date or to a version expected to change. (claim: skills-no-time-sensitive)
- **standard-roled-parts**: A principle the cookbook adds or rewrites SHOULD give each part but the intro and the history a role, each skill compiled from it loading only the parts its task needs. (claims: skills-progressive-disclosure, skills-metadata-at-startup, claude-md-skills-load-on-demand)
- **standard-named-rules**: Each rule of a roled principle SHOULD be its own bullet of a `rules` part, `- **kebab-name**: … MUST|SHOULD|MAY …`, one rule to a bullet, grouped under the part's heading rather than written as dense paragraphs. (claims: claude-md-headers-and-bullets, ms-list-consistent-structure)
- **standard-one-source-per-topic**: A principle's topic SHOULD be written once, in one folder, so the same guidance is never stated twice in diverging forms. (claims: claude-md-contradictions, wtd-pointers-not-copies, rules-reference-not-copy)
- **standard-link-detail-not-copy**: Detailed guidance SHOULD live in the artifact that owns it and be linked from the principle, not copied in. (claims: rules-reference-not-copy, skills-overview-points-to-detail, wtd-pointers-not-copies, diataxis-explanation-absorbs)
- **link-detail-one-level-deep**: Detailed material a principle or its skill links to SHOULD be linked directly from it, one level deep, not through a file that links on, since nested references may be read only in part. (claim: skills-references-one-level-deep)
- **standard-research-kept**: A principle SHOULD be written from research kept in its folder's `research/`, so the motivation and design decisions behind it stay recoverable. (claims: adr-without-rationale, adr-context-forces)
- **roles-principle-may-be-roled**: A principle MAY carry roles, as a guideline does, and is then compiled to skills whose bodies load only when a task calls for them. (claims: skills-progressive-disclosure, claude-md-skills-load-on-demand)
- **roles-intro-history-unroled**: The intro and the history SHOULD NOT carry a role: the intro holds the statement, which every compiled skill gets, and the history is written for people, so none of the skills an agent loads gets it. (claims: keepachangelog-for-humans, claude-code-every-line-attention)
- **roles-principle-skill-names**: A principle's skills SHOULD be named by one consistent naming pattern, the same for every principle. (claim: skills-consistent-naming)
- **roles-rationale-references-linked**: A roled principle's `rationale` and `references` parts SHOULD go to each skill's linked reference files, not its SKILL.md, so the body loaded on activation stays short. (claims: skills-body-under-500-lines, skills-overview-points-to-detail, skills-references-one-level-deep, skills-progressive-disclosure)

## Slots

- `bullet-sentence-form`: the sentence form every bullet of a principle's lists takes; it takes full sentences or fragments, one of the two for every bullet of a list. This cookbook's team sets it to a full sentence, not a fragment.
- `principle-body-line-cap`: the most lines a principle's body, excluding frontmatter and change history, runs to; it takes a whole number of lines, at or under the per-file budgets the hosts set (under 200 lines for an always-loaded file, under 500 for a skill body). This cookbook's team sets it to ~50 lines.

## How to keep the rules

This part is informative: it shows one way to write a principle that keeps the rules.

- Start from the frontmatter block in `guide/introduction/conventions.md`, set `type: principle`, and write a `summary` that names the principle's subject and the decisions it applies to.
- Give the principle one title and no other level-1 heading. This cookbook's own format is the one recorded exception to `pf-single-title`: `guide/introduction/conventions.md` puts an H1 in the intro part, written as the frontmatter `title` word for word, and the `/lint-artifact` frontmatter check FM-11 checks that the two match. markdownlint MD025 treats a front-matter title and a later H1 as two titles, so a principle in this format does not keep `pf-single-title`, and the conventions are the recorded reason. Whether the conventions change is the owner's to decide (research Q12).
- Write the statement first, as the paragraph a reader who stops there still acts on, its most important point leading. Put the reason the principle holds in it or in the bullet it explains.
- Write each bullet in the team's `bullet-sentence-form` (in this cookbook, a full sentence) naming a concrete action, most important first. When a bullet needs a procedure, a table or a worked case, link the guideline that holds it instead of copying it in.
- Before adding a bullet, run the task without it and note the failure or missing context it answers. Leave out common conventions the agent knows and anything a linter already checks.
- Use one term for each concept, drop anything tied to a date or a soon-to-change version, and check that no bullet contradicts another or an instruction loaded with it.
- When the principle loads on every task, count it with the others that do, not alone, and measure that total against the hosts' own limits.
- Let tools decide what they can: run `cookr validate` for the frontmatter, the type, the roles and the citations, and a markdownlint or Vale rule for headings and counts. Keep the reviewer for whether the statement leads with the most important point and whether the bullets are actionable.
- For a roled principle, give every part but the intro and the history one role with `cookr roles set`, then run `cookr roles check` to confirm the census of roled parts and that every rule has its build line.
- Record each new version with `cookr bump <folder> --summary "<what changed>"`, which adds a dated entry to the change history.

## Examples

This part is informative: it shows a principle that keeps every rule but `pf-single-title`, which it departs from for the recorded exception the how-to names.

A short principle, shown as its compiled doc with the frontmatter cut to the fields the rules name (`#` marks the title and `##` the history; every other required field is present in the real file):

```text
---
title: "Explicit Over Implicit"
type: principle
summary: "Make behaviour visible in code and config; apply it when choosing between a convention and a declaration."
---

# Explicit Over Implicit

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

The statement opens the body, leads with its most important point and says why, each bullet is a full sentence (this cookbook's `bullet-sentence-form` setting), the third links the detail rather than copying it, and the history has a dated entry per version, newest first. The frontmatter `title` and the matching H1 are this cookbook's format, the recorded exception to `pf-single-title`; a principle outside that format would keep only one of the two.

## What a reviewer looks for

This part is informative: it lists what a review of a principle looks for.

- A missing required frontmatter field
- A `summary` that names the subject but not when the principle applies
- More than one title: a frontmatter `title` and an H1 without the recorded exception, a second level-1 heading, or a heading before the title
- A body that does not open with the statement, a statement that does not lead with the most important point, or bullets or a heading placed before the statement
- The most important bullets buried below the rest
- A statement that is not self-evident in practice with no bullets applying it
- Bullets that are vague platitudes or brittle hard-coded steps, bullets outside the team's `bullet-sentence-form`, or a list outside two to seven fairly short items: one item, more than seven where fewer would do, long items, or mixed structure
- Guidance with no reason given for it
- Text the agent could work out alone or a tool can check: copied style conventions, lint rules, or bullets added for no gap the agent shows when run without them
- Two terms for one concept, content that will go out of date, or instructions that contradict each other
- A body past the team's `principle-body-line-cap` (in this cookbook, ~50 lines), or principles whose always-loaded total is not weighed against the hosts' limits
- Detailed guidance copied in from a guideline instead of linked, linked through a file that links on, or the same guidance stated in two artifacts in different forms
- No change history under a required heading, a version with no entry, an entry with no date, or the oldest listed first
- A check a script can decide left to prose or to the reviewer, or an exceptionless requirement left to emphasis in the text
- Research missing from the principle's `research/` folder
- In a roled principle: an intro or history that carries a role, another part with no role, a rule bullet that is not `- **kebab-name**: …` with an RFC 2119 keyword, `rationale` or `references` placed in a SKILL.md, or skill names that follow no one consistent pattern

## A complete review must establish

This part is informative: it lists what a complete review covers.

- Every required frontmatter field was checked against `guide/introduction/conventions.md`
- The `summary` was read for both what the principle is about and when it applies
- The document was checked for exactly one title, a frontmatter `title` counted as one, and for any other level-1 heading
- The statement was confirmed to follow the title directly, to lead with the most important point, and to come before any other heading and the bullets
- The statement was weighed for whether it is self-evident in practice, and if not, for bullets that apply it
- Each bullet was read for being specific yet usable as a heuristic and for the team's `bullet-sentence-form`, the list for its length and structure, and the order for the most important bullets first
- The principle was checked for the reason it holds
- Each bullet was weighed for whether the agent could work it out alone, whether a tool or linter already checks it, and whether it answers a gap the agent shows when run without it
- The text was checked for one term per concept, for content that will go out of date, and for instructions that contradict each other
- The body's length was counted against the team's `principle-body-line-cap`, and, for a principle that loads on every task, its share of the always-loaded total was weighed against the hosts' limits
- The topic was checked for a single folder, and detailed guidance for being linked one level deep, not copied, and for agreeing with the artifact that owns it
- The change history was checked for a required heading, for an entry per version, for a date on each entry and for newest-first order
- Each format check was checked for a tool that decides it, any left to prose or review was reported, and each exceptionless requirement was checked for enforcement outside the text
- The principle's `research/` folder was checked for being present
- For a roled principle: the role of every part but the intro and the history, the unroled intro and history, every rule's name and keyword, the placement of `rationale` and `references`, and the skills' names for one consistent pattern were checked
- Each finding names the rule it breaks

## A build must establish

- `pf-frontmatter-complete`: every frontmatter field `guide/introduction/conventions.md` requires is present
- `pf-summary-what-and-when`: the `summary` says what the principle is about and when it applies
- `pf-single-title`: the document has one title, its top-level heading, a frontmatter `title` counted as that heading
- `pf-statement`: the paragraph directly after the title is the statement, leads with the most important point, and comes before any other heading and the bullets
- `pf-key-guidance-first`: the most important bullets come first
- `pf-actionable-guidance`: unless the statement is self-evident in practice, bullets give its practical applications
- `pf-bullet-right-altitude`: each bullet is specific enough to guide a decision yet flexible enough to work as a heuristic
- `pf-bullet-sentence-form`: each bullet is in the form the team's `bullet-sentence-form` setting names
- `pf-bullet-list-shape`: each list holds two to seven fairly short items, at least two and no more than seven where it can, all of one structure
- `pf-state-why`: the principle says why it holds
- `pf-only-what-the-agent-lacks`: the text holds only guidance the agent could not work out for itself and no tool or linter checks, and copies in no common style convention the agent already knows
- `pf-bullet-for-an-observed-gap`: each bullet answers a failure or missing context the agent shows when it runs the task without it
- `pf-brevity`: the body, without frontmatter and change history, is within the team's `principle-body-line-cap`
- `pf-always-loaded-budget`: a principle that loads on every task was sized with everything else always loaded, against the hosts' limits
- `pf-change-history`: the file keeps a change history under a required heading a tool checks
- `pf-history-row-per-version`: the history has an entry for every version
- `pf-history-dated`: each history entry shows its version's date
- `pf-history-newest-first`: the history lists the latest version first
- `pf-format-checks-tool-enforced`: every check a script can decide is run by a schema, linter or CI
- `exceptionless-rules-enforced-outside-text`: each requirement that must hold every time is enforced outside the text
- `no-conflicting-instructions`: no instruction contradicts another of the principle's or one loaded with it
- `consistent-terminology`: each concept has one term, used throughout
- `no-time-sensitive-content`: the principle holds nothing that will go out of date
- `standard-roled-parts`: a principle added or rewritten gives each part but the intro and the history a role
- `standard-named-rules`: each rule of a roled principle is its own `- **kebab-name**: …` bullet of a `rules` part, with an RFC 2119 keyword
- `standard-one-source-per-topic`: the topic is written once, in one folder
- `standard-link-detail-not-copy`: detailed guidance lives in the artifact that owns it and is linked, not copied
- `link-detail-one-level-deep`: linked detail is reached directly, one level deep
- `standard-research-kept`: the principle's research is in its folder's `research/`
- `roles-principle-may-be-roled`: a roled principle compiles to skills like a roled guideline
- `roles-intro-history-unroled`: neither the intro nor the history carries a role
- `roles-principle-skill-names`: the principle's skills follow one consistent naming pattern
- `roles-rationale-references-linked`: `rationale` and `references` reach each skill's linked reference files, not its SKILL.md

## Rationale

This part is informative: it gives the reasons and sources behind the rules.

- `pf-frontmatter-complete`: Anthropic's Agent Skills format requires named frontmatter fields with stated validation rules, and JSON Schema's `required` keyword names the properties a document must have, so required fields are checked by schema. The skills format states a requirement, not advice, so the rule is a MUST.
- `pf-summary-what-and-when`: Until a skill is triggered only its name and description occupy context, and Anthropic's skill overview and authoring guide both ask that the description say what the skill does and when to use it. The authoring guide states this as advice, so the rule is a SHOULD.
- `pf-single-title`: Google's style guide gives each page a unique level-1 heading used only once, and markdownlint MD025 treats an h1 on the first line, or a front-matter title, as the document's title and reports a second one. A style guide and a linter's default are advice, so the rule is a SHOULD. No source requires an H1 that repeats the frontmatter title: the sources support one title, not a duplicate of it. This cookbook's conventions keep both, which is the exception the how-to records; whether they change is the owner's (research Q12).
- `pf-statement`: Microsoft tells writers to lead with what is most important, NN/g puts the most important points in the first two paragraphs, and Google follows a heading with content rather than with another heading. Eyetracking finds the first lines of a page get the most gazes; models under many instructions favour the earlier ones (IFScale), and models use the middle of a long context worst (Lost in the Middle). Lost in the Middle finds the end used as well as the start, and IFScale is a single preprint, so the position evidence favours the start only among instructions, and each source is a recommendation: the rule is a SHOULD. No source fixes the statement's length.
- `pf-key-guidance-first`: Microsoft, NN/g and Write the Docs all put the key point first for skimming readers, and the same IFScale and Lost in the Middle findings apply to the order of the bullets, with the same limits, so the rule is a SHOULD.
- `pf-actionable-guidance`, `pf-bullet-right-altitude`, `pf-bullet-sentence-form`, `pf-bullet-list-shape`: Anthropic's context-engineering guidance sets instructions at an altitude specific enough to guide behaviour yet flexible enough to give strong heuristics; Claude Code finds specific, concise instructions followed more consistently, and Anthropic's skill guide matches how specific an instruction is to the task's fragility; the Cursor-style rules page asks for focused, actionable rules. Microsoft keeps a list to two to seven fairly short items (at least two and, where possible, no more than seven) of one structure, and Google gives every item of a list the same structure and never uses a list of one. Microsoft also allows list items that are not complete sentences, so no source fixes the sentence form, and it is the `bullet-sentence-form` slot. Each is advice, so the rules are SHOULD.
- `pf-state-why`, `standard-research-kept`: Anthropic finds that the motivation behind an instruction yields better-targeted responses, Diátaxis's explanation deepens understanding of a subject including its reasons, so it gives the why, and Nygard notes that a newcomer without a decision's rationale can only blindly accept it or blindly change it, and keeps the forces behind a decision in its context section. None of these is a requirement, so neither rule is a MUST.
- `pf-only-what-the-agent-lacks`: Anthropic's skill guide adds only context the model lacks, every loaded token competing with the rest; Claude Code writes down only what the model cannot find or would rediscover, says the model already knows most of what authors are tempted to write, and puts what must happen every time into a hook or setting; Anthropic asks for the smallest set of high-signal tokens and finds a prompt's exact formatting less important as models improve, so the model reads the text whatever its headings; the Cursor-style rules page says to use a linter rather than copy style guides, since the agent already knows common style conventions, and to add rules only when the agent makes the same mistake repeatedly, and a practitioner guide says never to give an LLM a linter's job. Each is advice, so the rule is a SHOULD.
- `pf-bullet-for-an-observed-gap`: Claude Code lists a mistake made a second time as one trigger for adding an instruction and context a new teammate would need as another; the Cursor-style rules page adds rules only when the agent makes the same mistake repeatedly; Anthropic's evaluation-driven method runs the model without the guidance, documents its failures or missing context, and writes evaluations before extensive content so instructions solve observed problems. A repeated mistake is one gap among several, so the rule names the observed gap, at SHOULD.
- `pf-brevity`, `pf-always-loaded-budget`: No source fixes a per-principle line count, so the cap is the `principle-body-line-cap` slot. The length evidence sets budgets: Claude Code targets under 200 lines per always-loaded file, Anthropic keeps a SKILL.md body and the Cursor-style rules page a rule under 500 lines, a practitioner guide reports under 300, Nygard keeps a decision record to one or two pages, and Codex stops adding instruction files at 32 KiB combined by default and says to split them across nested directories. Every always-loaded line costs attention on every task, every token depletes the attention budget, performance degrades as input grows, and instruction-following accuracy falls with the instruction count. Microsoft asks for just enough information without fixing a length. Which figure a principle's cap names depends on whether principles load always or as skills, which is the team's setting.
- `pf-change-history`, `pf-history-row-per-version`, `pf-history-dated`, `pf-history-newest-first`: Keep a Changelog has an entry for every version, shows each version's release date and lists the latest first, and MD043 checks a file's headings against a required list. These are recommendations, so the rules are SHOULD, and no source fixes the history's heading, position or columns.
- `pf-format-checks-tool-enforced`, `exceptionless-rules-enforced-outside-text`: Docs as code treats documentation with the same tools as code, including automated tests; Claude Code puts what must happen every time into a hook, deny rule or setting rather than instructions the model may not apply, and says adding emphasis probably won't fix a line the model keeps ignoring; Anthropic's skill guide prefers scripts for deterministic operations; a practitioner guide says never to give an LLM a linter's job. markdownlint (MD025, MD043), Vale (`occurrence`, `metric`, `existence`) and JSON Schema (`required`, `enum`, refusing unlisted properties) decide the structural checks; MD025 counts a front-matter title as the top-level heading. The model reads the text whatever its headings, so a required structure serves authors and tools. The second check refuted the emphasis claim in part, and the rest is advice, so the rules are SHOULD.
- `no-conflicting-instructions`, `consistent-terminology`, `no-time-sensitive-content`: When two instructions contradict, the model may pick either, and Claude Code asks authors to remove outdated or conflicting instructions; Anthropic's skill guide asks for one term used throughout and for no information that will become outdated. Each is a recommendation, so each rule is a SHOULD.
- `standard-roled-parts`, `roles-principle-may-be-roled`, `roles-rationale-references-linked`, `link-detail-one-level-deep`: Skills use progressive disclosure, so only the content relevant to a task occupies context; until a skill is triggered only its name and description load; Claude Code moves task-specific instructions into skills that load on demand; and Anthropic's skill guide keeps a SKILL.md body under 500 lines as an overview pointing to detail in separate files, linked one level deep because nested references may be read only in part.
- `standard-named-rules`: Claude Code finds instructions grouped under headers and bullets easier to follow than dense paragraphs, and Microsoft keeps the items of a list fairly short and of one structure.
- `standard-one-source-per-topic`, `standard-link-detail-not-copy`: When two instructions contradict, the model may pick either; the Cursor-style rules page references a file instead of copying it; Write the Docs points to one copy to prevent parallel maintenance; Anthropic's skill guide points SKILL.md to detail in separate files; Diátaxis warns that explanation absorbs instruction and reference material, which belongs in its own document.
- `roles-intro-history-unroled`: A change history is written for people, not machines, and every line an agent always loads costs attention on every task, so the history stays out of the skills.
- `roles-principle-skill-names`: Anthropic recommends consistent naming patterns for skills and offers gerund form only as a consideration, so the rule asks for one pattern at SHOULD and fixes no scheme.

## References

This part is informative: it lists the sources behind the rules. Every reference here is informative; none is normative.

### Informative references

- [F-Shaped Pattern of Reading on the Web](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/), Nielsen Norman Group
- [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions), Michael Nygard
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/)
- [Docs as code](https://www.writethedocs.org/guide/docs-as-code/) and [Documentation principles](https://www.writethedocs.org/guide/writing/docs-principles/), Write the Docs
- markdownlint: [MD025](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md025.md) ([GitHub page](https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md)), [MD043](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md043.md) ([GitHub page](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md))
- Vale: [Styles](https://docs.vale.sh/topics/styles)
- JSON Schema: [object](https://json-schema.org/understanding-json-schema/reference/object), [enum](https://json-schema.org/understanding-json-schema/reference/enum)
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) and [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices), Anthropic
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), Anthropic
- [Cursor Rules](https://cursor.com/docs/context/rules), Cursor; the URL now redirects to [Rules](https://docs.grok.com/build/agents-window/rules), Grok Build documentation (xAI)
- [Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md), OpenAI; the URL now redirects to [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), OpenAI (Codex documentation)
- [Explanation](https://diataxis.fr/explanation/), Diátaxis
- Google: [Headings and titles](https://developers.google.com/style/headings), [Lists](https://developers.google.com/style/lists)
- Microsoft: [Top 10 tips for Microsoft style and voice](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice), [Lists](https://learn.microsoft.com/en-us/style-guide/scannable-content/lists)
- [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538) (IFScale)
- [Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Context Rot](https://research.trychroma.com/context-rot) ([current page](https://www.trychroma.com/research/context-rot)), Chroma
- [Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md), HumanLayer

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-21 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation, written from its research |
