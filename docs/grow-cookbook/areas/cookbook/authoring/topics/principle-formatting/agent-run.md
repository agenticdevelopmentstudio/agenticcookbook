# agent-run: principle-formatting research (fallback Agent, Opus)

The research team could not run (team_probe: missing distributions: PyYAML,
aiohttp, mcp, websockets), so the research ran as one fresh Opus Agent with
the `write_brief.py prompt research` text. Its reply, verbatim:

I wrote the two research files, and the cookr check prints `Research passed.` It also lists 8 "prior-rule-kept" warnings. They come from the artifact's existing rules, which still cite the cookbook's old text for pf-title-heading, pf-statement, pf-brevity, pf-change-history, roles-vocabulary, roles-every-part-roled and both roles-principle-* rules. cookr's fix is to re-run the topic under `/grow-cookbook` 1.5.0. The research files are not what it flags. Nothing is committed: the prompt said to write two files and edit nothing else.

Files:
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/principle-formatting/research/research.md

Claims per question (96 in all, 11 of them `-prior` claims):
- best-practices: 19
- known-solutions: 15
- platform-guidelines: 53
- experts-view: 9

There are no split verdicts, so `open_questions` is `[]`.

Verdicts (rule, verdict, claim ids):
- pf-frontmatter-complete, supported: skills-frontmatter-required, json-schema-required
- pf-no-domain-field, unsupported: pf-no-domain-field-prior
- pf-type-field, unsupported: pf-type-field-prior
- pf-summary-what-and-when, supported: skills-description-what-and-when, skills-best-description-what-and-when, skills-metadata-at-startup
- pf-title-heading, contradicted: pf-title-heading-prior, markdownlint-md025-front-matter-title, markdownlint-md025-single-title, google-unique-h1
- pf-single-title, supported: google-unique-h1, markdownlint-md025-single-title
- pf-statement, contradicted: pf-statement-prior, ms-lead-with-most-important, nng-most-important-first-two-paragraphs, google-heading-followed-by-content
- pf-statement-before-bullets, supported: nng-first-lines-more-gazes, ms-lead-with-most-important, ifscale-earlier-bias, lost-in-the-middle
- pf-key-guidance-first, supported: nng-most-important-first-two-paragraphs, ms-lead-with-most-important, wtd-skimmable, ifscale-earlier-bias, lost-in-the-middle
- pf-actionable-guidance, supported: rules-focused-actionable, claude-md-specific-concise, skills-degrees-of-freedom
- pf-bullet-right-altitude, supported: context-eng-right-altitude, skills-degrees-of-freedom
- pf-bullet-full-sentence, slot (bullet-sentence-form): pf-bullet-full-sentence-prior, ms-list-consistent-structure, google-list-parallel, ms-list-periods-complete-sentences
- pf-bullet-list-shape, supported: ms-list-length, ms-list-consistent-structure, google-list-parallel, google-list-not-one-item
- pf-state-why, supported: prompting-explain-why, adr-without-rationale, adr-context-forces, diataxis-explanation-deepens
- pf-only-what-the-agent-lacks, supported: skills-only-add-missing-context, skills-concise-is-key, claude-code-only-what-cant-work-out, context-eng-smallest-high-signal
- pf-no-copied-conventions, supported: rules-linter-not-style-guide, claude-code-already-knows, humanlayer-no-linter-job
- pf-bullet-for-a-repeated-mistake, contradicted: pf-bullet-for-a-repeated-mistake-prior, claude-md-add-triggers-include-teammate, skills-identify-gaps, claude-md-add-when-same-mistake, rules-add-on-repeated-mistake
- pf-brevity, slot (principle-body-line-cap): pf-brevity-prior, ms-be-brief, claude-md-under-200-lines, skills-body-under-500-lines, rules-under-500-lines, adr-one-or-two-pages, humanlayer-under-300-lines
- pf-always-loaded-budget, supported: claude-code-every-line-attention, claude-md-under-200-lines, codex-32kib-combined, codex-split-nested, skills-metadata-at-startup, context-eng-attention-budget, ifscale-density-degrades, chroma-context-rot, humanlayer-instruction-count
- pf-change-history, contradicted: pf-change-history-prior, keepachangelog-entry-per-version, keepachangelog-date-displayed, markdownlint-md043-required-headings
- pf-history-row-per-version, supported: keepachangelog-entry-per-version
- pf-history-dated, supported: keepachangelog-date-displayed
- pf-history-newest-first, supported: keepachangelog-latest-first
- pf-format-checks-tool-enforced, supported: wtd-docs-as-code, claude-code-deterministic-enforcement, skills-prefer-scripts, humanlayer-no-linter-job, json-schema-required, json-schema-enum, json-schema-no-additional-properties, markdownlint-md043-required-headings, markdownlint-md025-single-title, vale-occurrence, vale-metric, vale-existence
- pf-text-holds-untooled-guidance, supported: rules-linter-not-style-guide, humanlayer-no-linter-job, claude-code-deterministic-enforcement, context-eng-formatting-less-important
- standard-roled-parts, supported: skills-progressive-disclosure, skills-metadata-at-startup, claude-md-skills-load-on-demand
- standard-named-rules, supported: claude-md-headers-and-bullets, ms-list-consistent-structure
- standard-one-source-per-topic, supported: claude-md-contradictions, wtd-pointers-not-copies, rules-reference-not-copy
- standard-link-detail-not-copy, supported: rules-reference-not-copy, skills-overview-points-to-detail, wtd-pointers-not-copies, diataxis-explanation-absorbs
- standard-research-kept, supported: adr-without-rationale, adr-context-forces
- standard-research-cited, unsupported: standard-research-cited-prior
- roles-principle-may-be-roled, supported: skills-progressive-disclosure, claude-md-skills-load-on-demand
- roles-vocabulary, unsupported: roles-vocabulary-prior
- roles-intro-history-unroled, supported: keepachangelog-for-humans, claude-code-every-line-attention
- roles-every-part-roled, unsupported: roles-every-part-roled-prior
- roles-four-skills, unsupported: roles-four-skills-prior
- roles-principle-skill-names, contradicted: roles-principle-skill-names-prior, skills-consistent-naming
- roles-principle-routing, unsupported: roles-principle-routing-prior
- roles-rationale-references-linked, supported: skills-body-under-500-lines, skills-overview-points-to-detail, skills-references-one-level-deep, skills-progressive-disclosure
- no-conflicting-instructions, new: claude-md-contradictions
- consistent-terminology, new: skills-consistent-terminology
- no-time-sensitive-content, new: skills-no-time-sensitive
- test-against-agent-behaviour, new: skills-evaluations-first, skills-identify-gaps
- exceptionless-rules-enforced-outside-text, new: claude-code-deterministic-enforcement, claude-code-important-wont-fix
- link-detail-one-level-deep, new: skills-references-one-level-deep

Findings against conventions.md (owner ruling Q12): research.md records three, and conventions.md is unchanged.
- conventions.md requires a front-matter `title` plus a matching H1, but markdownlint MD025 by default counts those as two titles.
- conventions.md sizes `summary` at about 120 characters, which is tight for a description that must say both what the principle is about and when it applies.
- The Roles section says rationale and references "never" go to SKILL.md, but the sources support that only as a SHOULD.

Limitations in research.json:
- **standard-research-cited:** the clinical-guideline standards for it (AGREE II and the IOM standards) could not be fetched, so the rule is recorded as unsupported on this run's evidence.
- **Cursor rules page:** cursor.com/docs/context/rules now redirects to a Grok Build (xAI) page, which is cited under that publisher.
- **Independence:** no claim is multi-independent, because no two publishers hold the same quoted words.
- **Position evidence is mixed:** "the start of the context is best" holds among instructions, not for instructions against long documents.
