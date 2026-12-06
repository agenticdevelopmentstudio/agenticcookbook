# Research: principle-formatting

Researched 2026-12-06. The topic is the structure of a cookbook principle: its meta, title, statement, guidance bullets, change history, length, and the parts of `guide/introduction/conventions.md` (The Standard, Roles) that govern a principle. Keyword case, rule ownership and strength, and the structure every guideline shares belong to other topics.

Outside practice supports most of a principle's shape at SHOULD strength. Five rules state a strength the sources do not reach: pf-title-heading, pf-statement, pf-change-history, pf-bullet-for-a-repeated-mistake and roles-principle-skill-names. Two rules fix values no source fixes, so each becomes a slot: the ~50-line body cap and full-sentence bullets. Seven rules state the cookbook's own vocabulary or compiler behaviour, which no outside source speaks to. Six practices no rule covers are new. No real split was found, so there are no open questions.

## Best practices

- **Change history.** Keep a Changelog has an entry for every version (keepachangelog-entry-per-version). It shows each version's release date (keepachangelog-date-displayed) and puts the latest version first (keepachangelog-latest-first). These support pf-history-row-per-version, pf-history-dated and pf-history-newest-first.
  - Its wording is "should", and it fixes no heading, no position at the end of the file and no column set. So pf-change-history's MUST, with its fixed `## Change History` heading and Version/Date/Author/Summary columns, is supported only at SHOULD, for a dated, per-version history.
  - The required heading itself can be checked by a tool (markdownlint-md043-required-headings).
  - Keep a Changelog also says changelogs are written for people, not machines (keepachangelog-for-humans). This bears on roles-intro-history-unroled: an agent gains nothing from loading the history.
- **Say why.** Nygard wrote architecture decision records because a reader who lacks a decision's rationale can only blindly accept it or blindly change it (adr-without-rationale). The record keeps the forces behind the decision beside it (adr-context-forces).
  - This supports pf-state-why, which uses the same "blindly accept or blindly change" reasoning.
  - It also supports standard-research-kept: the reasons a rule exists are kept where a later reader can recover them.
- **Main point first.** Eyetracking finds the first lines of a page get more gazes than later lines (nng-first-lines-more-gazes). Nielsen Norman Group advises putting the most important points in the first two paragraphs (nng-most-important-first-two-paragraphs). Write the Docs asks for newspaper-style writing, not a novel (wtd-skimmable).
  - These support pf-statement-before-bullets and pf-key-guidance-first for human readers.
  - They support leading with the main point at recommendation strength, not a MUST that a 1-3 sentence paragraph come straight after the H1 (see pf-statement under Platform guidelines).
- **One copy, pointers elsewhere.** Write the Docs says documentation need not exist everywhere readers look, only pointers to it, so the same information is not maintained in parallel (wtd-pointers-not-copies). This supports standard-one-source-per-topic and standard-link-detail-not-copy.
  - Its ARID principle adds a nuance: strictly applying DRY to documentation does not work (wtd-arid). That is about restating code in prose, not about writing a topic twice.
- **Length.** Nygard keeps a decision record to one or two pages (adr-one-or-two-pages). This is a short-document bound, not a line count.

## Known solutions

- **Docs as code.** Documentation is written and checked with the tools code uses, including automated tests (wtd-docs-as-code). This frames pf-format-checks-tool-enforced. Each check that rule lists has an existing tool:
  - Required meta fields: JSON Schema's `required` (json-schema-required). This also supports pf-frontmatter-complete as a checkable requirement.
  - A forbidden field such as `domain`: `additionalProperties: false` (json-schema-no-additional-properties).
  - The allowed `type` value: `enum` (json-schema-enum).
  - Required headings: markdownlint MD043 (markdownlint-md043-required-headings).
  - One title: markdownlint MD025 (markdownlint-md025-single-title).
  - Counts of sentences, words, lines or tokens: Vale's occurrence and metric checks (vale-occurrence, vale-metric).
  - Banned forms: Vale's existence check (vale-existence).
- **Title.** markdownlint MD025 treats an h1 on the first line as the document's title and reports a second one (markdownlint-md025-single-title).
  - Where the front matter carries a `title`, MD025 treats that title as the top-level heading and reports any h1 after it, unless the option is turned off (markdownlint-md025-front-matter-title). A front-matter title plus a matching H1 is two titles to the default tool.
  - So the tooling supports pf-single-title (one title) but finds against pf-title-heading's MUST that an H1 restate the front-matter title.
  - Finding against conventions.md (owner ruling Q12, recorded, not applied): conventions.md requires both a `title` and a matching H1. This collides with MD025's default.
- **The cookbook's own schema and compiler.** pf-no-domain-field and pf-type-field are the cookbook's own schema values; the tools above can check them, but no source says which values to pick. roles-vocabulary, roles-every-part-roled, roles-four-skills and roles-principle-routing describe cookr's own role vocabulary and compiler output. No outside source speaks to any of these, so each is unsupported and recorded as its prior text (pf-no-domain-field-prior, pf-type-field-prior, roles-vocabulary-prior, roles-every-part-roled-prior, roles-four-skills-prior, roles-principle-routing-prior).

## Platform guidelines

- **Meta and description (Anthropic Agent Skills).** A skill's frontmatter has required fields with validation rules (skills-frontmatter-required). This supports pf-frontmatter-complete at MUST.
  - The description must say both what the skill does and when to use it, because the request is matched against it (skills-description-what-and-when, skills-best-description-what-and-when).
  - Until a skill is triggered, only its name and description are in context (skills-metadata-at-startup).
  - Together these support pf-summary-what-and-when.
  - Finding against conventions.md (Q12): conventions.md sizes `summary` at about 120 characters. A description that must say both what and when is allowed up to 1,024 characters, so the ~120 figure is tight for that job.
- **Progressive disclosure (Anthropic Agent Skills).** Skills load only the content relevant to the task (skills-progressive-disclosure). Claude Code says task-specific instructions that need not always be in context belong in skills, which load on demand (claude-md-skills-load-on-demand).
  - These support standard-roled-parts and roles-principle-may-be-roled: a part a task does not need stays out of context.
  - SKILL.md is an overview that points to detailed files read only when needed (skills-overview-points-to-detail). Its body is kept under 500 lines (skills-body-under-500-lines), and reference files link one level deep from it (skills-references-one-level-deep).
  - These support roles-rationale-references-linked at SHOULD.
  - Finding against conventions.md (Q12): its Roles section says rationale and references "never" go to SKILL.md. The sources support this as a recommendation.
- **Skill names.** Anthropic recommends consistent naming patterns and offers gerund form as a consideration, with noun phrases acceptable (skills-consistent-naming). That supports a consistent scheme at SHOULD. It does not support roles-principle-skill-names' MUST for one fixed scheme.
- **Only what the agent lacks (Anthropic, Cursor).** Several independent statements support pf-only-what-the-agent-lacks and pf-no-copied-conventions:
  - Add only context Claude does not already have (skills-only-add-missing-context).
  - Once a body loads, every token competes with other context (skills-concise-is-key).
  - Write down only what Claude cannot find in the repo or would rediscover each session (claude-code-only-what-cant-work-out).
  - Claude already knows most of what authors are tempted to write (claude-code-already-knows).
  - Good context is the smallest set of high-signal tokens (context-eng-smallest-high-signal).
  - The Cursor-style rules page says to use a linter, since the agent already knows common style conventions (rules-linter-not-style-guide).
- **Specific, actionable guidance at the right altitude (Anthropic, Cursor).** Rules should be focused and actionable (rules-focused-actionable). Specific, concise instructions are followed more consistently (claude-md-specific-concise). Specificity should match the task's fragility (skills-degrees-of-freedom). Instructions should be specific enough to guide yet flexible enough to work as heuristics (context-eng-right-altitude).
  - These support pf-actionable-guidance and pf-bullet-right-altitude; the last uses the same words.
- **Structure (Anthropic).** Related instructions grouped under headers and bullets are easier to follow than dense paragraphs (claude-md-headers-and-bullets). With consistent list structure (ms-list-consistent-structure), this supports standard-named-rules' shape: one rule to a bullet under a heading. Keyword case is requirement-keywords' topic.
- **Why (Anthropic).** Giving the motivation behind an instruction helps the model deliver more targeted responses (prompting-explain-why). This supports pf-state-why for the agent reader.
- **Position (Anthropic).** Long documents go above the query and instructions (prompting-longform-at-top). This orders documents against instructions, not instructions among themselves, so it does not weaken pf-statement-before-bullets or pf-key-guidance-first. It does limit the "models use the start of their context best" reasoning (see The expert's view).
- **Always-loaded budget (Anthropic, OpenAI, Cursor).**
  - Claude Code loads CLAUDE.md into every session, so every line takes some attention on every task (claude-code-every-line-attention). It targets under 200 lines per file (claude-md-under-200-lines).
  - Codex stops adding instruction files once their combined size reaches 32 KiB by default (codex-32kib-combined), and says to split across nested directories at the cap (codex-split-nested).
  - Each token depletes the attention budget (context-eng-attention-budget).
  - These support pf-always-loaded-budget, which names the same two host figures.
- **Length caps.** The hosts set per-file ceilings: 200 lines per CLAUDE.md (claude-md-under-200-lines), 500 lines per SKILL.md body (skills-body-under-500-lines) and 500 lines per rule (rules-under-500-lines). Microsoft says be brief and prune every excess word, without a number (ms-be-brief).
  - Every source supports keeping a principle short, and every number differs. None fixes ~50 lines for a principle's body.
  - So pf-brevity becomes slot principle-body-line-cap, with its old value kept as pf-brevity-prior.
- **Lists (Microsoft, Google).** A list has two to seven fairly short items (ms-list-length), not one (google-list-not-one-item), with all items consistent in structure (ms-list-consistent-structure, google-list-parallel). This supports pf-bullet-list-shape.
  - Neither guide requires full sentences. Microsoft punctuates items that are not complete sentences differently (ms-list-periods-complete-sentences); Google asks only for one structure per list.
  - So pf-bullet-full-sentence becomes slot bullet-sentence-form: a list holds one form, and which form is the team's setting (pf-bullet-full-sentence-prior).
- **Title and statement (Google, Microsoft).** Google uses one unique h1 per page (google-unique-h1). With MD025 this supports pf-single-title.
  - Google says a heading is followed by content (google-heading-followed-by-content). Microsoft says lead with what is most important (ms-lead-with-most-important). These support a statement that leads, at SHOULD.
  - So pf-statement's MUST, with its 1-3 sentence form, is contradicted in strength: write it at SHOULD (pf-statement-prior).
- **Explanation (Diataxis).** A principle reads as explanation: it deepens understanding of a subject, its reasons included (diataxis-explanation-deepens). This adds support for pf-state-why.
  - Explanation tends to absorb other material (diataxis-explanation-absorbs). With rules-reference-not-copy and skills-overview-points-to-detail, this supports standard-link-detail-not-copy and the "detail belongs in guidelines" clause of pf-brevity.
- **One source (Anthropic, Cursor).** When two instructions contradict each other, Claude may pick one arbitrarily (claude-md-contradictions). Referencing a file instead of copying it keeps rules from going stale (rules-reference-not-copy). This supports standard-one-source-per-topic.
- **When to add guidance (Anthropic, Cursor).** The Cursor-style rules page adds rules only when the agent repeats a mistake (rules-add-on-repeated-mistake). Claude Code lists a repeated mistake as one trigger (claude-md-add-when-same-mistake), beside others such as context a new teammate would need (claude-md-add-triggers-include-teammate). Anthropic's skill method starts from failures or missing context found by running without the guidance (skills-identify-gaps).
  - The sources support adding guidance for observed gaps, of which a repeated mistake is one. So the "only" in pf-bullet-for-a-repeated-mistake is contradicted (pf-bullet-for-a-repeated-mistake-prior).
- **Enforce, don't state (Anthropic).** What must happen every time belongs in a hook, deny rule or setting, since instructions are guidelines the model may decide not to apply (claude-code-deterministic-enforcement). Prefer scripts for deterministic operations (skills-prefer-scripts).
  - These support pf-format-checks-tool-enforced. With claude-code-deterministic-enforcement, rules-linter-not-style-guide and humanlayer-no-linter-job, they also support pf-text-holds-untooled-guidance.
  - The model reads content whatever its exact formatting (context-eng-formatting-less-important). This supports that rule's point that required structure serves authors and tools.
- **New practices no listed rule covers:**
  - no-conflicting-instructions (SHOULD): remove contradictory or outdated instructions (claude-md-contradictions).
  - consistent-terminology (SHOULD): one term per concept (skills-consistent-terminology).
  - no-time-sensitive-content (SHOULD): leave out information that will go stale (skills-no-time-sensitive).
  - test-against-agent-behaviour (SHOULD): build evaluations first and write guidance for observed gaps (skills-evaluations-first, skills-identify-gaps).
  - exceptionless-rules-enforced-outside-text (SHOULD): a rule that can have no exceptions goes into a hook or check, since emphasis will not make the model obey it (claude-code-deterministic-enforcement, claude-code-important-wont-fix).
  - link-detail-one-level-deep (SHOULD): detail files link directly from the loaded body (skills-references-one-level-deep).

## The expert's view

An expert would tell us to keep always-loaded text short, put what matters first, and move every mechanical check into tools.

- **Length costs accuracy.** Performance degrades as input grows, even on simple tasks (chroma-context-rot). Instruction-following accuracy falls as instruction density rises; the best frontier models reach about 68% at 500 instructions (ifscale-density-degrades). A practitioner restates this as a general rule (humanlayer-instruction-count). These support pf-always-loaded-budget's reasoning that density, not one file, is what to budget.
- **Position.** Models use information at the start or end of a long context best and the middle worst (lost-in-the-middle). Under many instructions they favour earlier ones (ifscale-earlier-bias).
  - These support pf-statement-before-bullets and pf-key-guidance-first for the model reader.
  - The evidence is narrower than those rules' wording. lost-in-the-middle favours the end as well as the start, and Anthropic puts long documents before instructions (prompting-longform-at-top). Only the earlier-instruction bias favours the start among instructions.
- **No fixed number.** A practitioner reports consensus on under 300 lines for an always-loaded file and keeps their own under sixty (humanlayer-under-300-lines). Their figure differs from the hosts' 200 and 500, which is further reason pf-brevity's ~50 is a team setting (slot principle-body-line-cap), not a sourced value.
- **What people get wrong.** They write for the linter's job in prose (humanlayer-no-linter-job). They copy conventions the agent already knows (rules-linter-not-style-guide, claude-code-already-knows). They shout IMPORTANT at a rule the model keeps ignoring, when the file has grown too long or the rule needs a hook (claude-code-important-wont-fix).
- **Not established.** Per-rule evidence citation (standard-research-cited) has precedent in clinical-guideline standards, but none of those pages could be fetched. No fetched source speaks to it, so it is unsupported on this run's evidence (standard-research-cited-prior). The gap is noted under limitations in research.json.
