# Routing: principle-formatting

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
