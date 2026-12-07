---
id: 99eb40d3-98a6-4213-9fee-f8a62694dba4
title: "Guideline Formatting"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-21
modified: 2026-11-21
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How a cookbook guideline is laid out: summary and scope, roled parts with slots, named rules citing their research, labelled informative parts, change history."
platforms: []
tags:
  - cookbook
  - authoring
  - guideline
  - formatting
  - research
  - slots
depends-on: []
related:
  - 2795e06d-b081-43ac-97d9-20ff3d0a93b1
  - e48a04d7-c479-427d-9d8e-fe9e9b990c77
  - 456f23bd-4523-47e8-9541-073ac046f2ad
  - 1b7b83f9-3b8a-46f7-81b7-9a55291a23a2
  - 0eab597e-13c6-4678-ac9f-4384d1aec25d
references:
  - https://learn.microsoft.com/en-us/style-guide/scannable-content/
  - https://learn.microsoft.com/en-us/style-guide/scannable-content/lists
  - https://developers.google.com/style/lists
  - https://developers.google.com/style/headings
  - https://www.writethedocs.org/guide/docs-as-code/
  - https://keepachangelog.com/en/1.1.0/
  - https://semver.org/
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC3001530/
  - https://www.uspreventiveservicestaskforce.org/Home/GetFileByID/2530
  - https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/
  - https://www.nasa.gov/reference/4-2-technical-requirements-definition/
  - https://diataxis.fr/
  - https://diataxis.fr/reference/
  - https://diataxis.fr/explanation/
  - https://www.w3.org/TR/qaframe-spec/
  - https://www.w3.org/TR/spec-variability/
  - https://www.w3.org/guide/manual-of-style/
  - https://www.w3.org/policies/process/
  - https://www.w3.org/WAI/tutorials/page-structure/headings/
  - https://www.rfc-editor.org/rfc/rfc2119.txt
  - https://www.rfc-editor.org/rfc/rfc8174.txt
  - https://www.rfc-editor.org/rfc/rfc7322.txt
  - https://www.cta.tech/media/1ebl2xah/iso-iec-directives-part-2.pdf
  - https://metanorma.github.io/mn-samples-iso/documents/directives/part2/document.pdf
  - https://port70.net/~nsz/c/c11/n1570.html
  - https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/Rules.md
  - https://raw.githubusercontent.com/DavidAnson/markdownlint/main/README.md
  - https://docs.vale.sh/topics/styles/
  - https://eslint.org/docs/latest/extend/custom-rules
  - https://json-schema.org/understanding-json-schema/reference/object
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-21"
triggers:
  - artifact-authoring
---

# Guideline Formatting

A cookbook guideline opens with its title and a summary that stands alone, says what conforming to it means and what it covers, gives each of its parts one role, declares in a `## Slots` part the values it leaves to the team, states each requirement as one named rule with an RFC 2119 keyword that ends by citing the research claims it stands on, labels what is informative, and records every version in a change history.

A guideline conforms to this one when it keeps every MUST rule in `## Rules` and keeps each recommended SHOULD rule or records why it does not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. Only `## Rules` is normative. `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers how a guideline artifact in this cookbook is laid out: its meta, headings, summary, conformance and scope statements, parts and their roles, slots, named rules and their research citations, normative and informative labels, references and change history. The meaning of each requirement keyword belongs to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad), the trigger vocabulary to [adc.guideline.cookbook.authoring.activity-triggers](cookbook:1b7b83f9-3b8a-46f7-81b7-9a55291a23a2), the shape of a research record to [adc.guideline.researching.evidence.research-results-document](cookbook:2795e06d-b081-43ac-97d9-20ff3d0a93b1), and who owns a rule and what earns its strength to [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d). What cookr itself checks, such as the `type`, `domain` and `triggers` fields and the skills a roled guideline compiles to, is described in `guide/introduction/conventions.md`.

## Rules

### Layout and checking

- **gf-frontmatter-complete**: A guideline's meta SHOULD match the team's `required-meta-fields` setting, holding every field it lists and refusing an unlisted field when the setting says to (claims: json-schema-required, json-schema-additional-properties, rfc7322-required-elements)
- **single-h1**: A guideline SHOULD have exactly one unique level-1 heading, its title, given as a front-matter `title` or as an H1 on the file's first line, where a front-matter `title` counts as a top-level heading (claims: google-single-h1, mdl-md025-single-title, mdl-md025-front-matter-title, mdl-md041-first-line-heading)
- **no-skipped-heading-levels**: A guideline's headings SHOULD NOT skip a level (claims: google-no-skipped-levels, wai-skipping-heading-ranks, mdl-md001-heading-increment)
- **consistent-reference-layout**: Guidelines SHOULD share one layout of parts and headings (claims: diataxis-reference-consistent, mdl-md043-required-headings)
- **check-guidelines-automatically**: A guideline's structure SHOULD be checked automatically, with the same kind of tools and tests as code (claims: wtd-docs-as-code, mdl-md043-required-headings, mdl-custom-rules, vale-rule-per-file)

### Summary, conformance and scope

- **gf-summary-statement**: A guideline MUST have a summary statement of its purpose and contents that appears immediately after the H1 heading or the front-matter `title`, ahead of the body (claims: rfc7322-abstract-required, rfc7322-order-required, iso-scope-mandatory)
- **summary-complete-in-itself**: The summary SHOULD be succinct and complete in itself, a concise overview a reader can take without the body or the rest of the guideline (claims: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary)
- **summary-leads-with-most-important**: The summary statement SHOULD put the most important information first, leading with what matters most to its reader (claim: ms-lead-with-most-important)
- **conformance-statement**: A guideline MUST include a conformance statement that says what following it requires (claims: w3c-include-conformance-clause, w3c-conformance-clause-defines-requirements)
- **guideline-defines-scope**: A guideline MUST state its scope (claims: w3c-define-scope, iso-scope-mandatory)
- **scope-at-beginning**: The scope statement SHOULD come at the beginning of the guideline (claim: w3c-scope-at-beginning)
- **scope-holds-no-requirements**: The scope statement MUST NOT contain requirements, permissions or recommendations (claim: iso-scope-no-requirements)
- **scope-states-facts**: The scope statement SHOULD be written as simple, direct statements of fact (claim: w3c-scope-no-requirements)

### Parts, slots and labels

- **gf-roled-parts**: Each part of a guideline but its intro and its change history SHOULD be labelled with the form of documentation it holds, by carrying one role, shown by its heading, from `rules`, `slots`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and `references`, where `slots` is the `## Slots` part, read by the builder and the reviewer (claims: diataxis-four-forms, w3c-label-in-heading, w3c-optional-features-own-section)
- **declare-values-left-to-implementer**: Each value a guideline leaves to the team SHOULD be declared in the `## Slots` part as one item, `` - `kebab-name`: … ``, whose name identifies it and whose text says what the value is and how the team states it, and named by the rule that uses it in place of a value (claims: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options)
- **range-for-left-values**: A slot SHOULD give the range or set of values it permits, where it can, rather than leave its value open (claim: w3c-range-for-implementation-values)
- **informative-part-says-so**: A guideline SHOULD clearly distinguish its normative content from its informative content by having each informative part of it say so at its start in its first sentence (claims: w3c-label-normative-informative, mos-distinguish-informative, mos-informative-say-so)
- **informative-text-not-normative-sounding**: An informative part SHOULD NOT use language that sounds normative or reads as a requirement (claims: w3c-no-normative-language-in-informative, mos-informative-say-so)
- **examples-are-non-normative**: An example MUST NOT state a requirement (claim: iso-examples-no-requirements)
- **notes-and-figures-non-normative**: A guideline SHOULD NOT make any note, diagram or figure normative (claim: mos-examples-informative)

### Requirement style

- **consistent-requirement-style**: A guideline MUST write its requirements in one consistent style and explain how a reader tells them apart from the rest of its text (claim: w3c-consistent-requirement-style)
- **gf-structured-guidance**: A guideline SHOULD make its key rules easy to identify (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
- **gf-rfc-keywords**: A rule SHOULD state its requirement level with an RFC 2119 keyword (claims: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity)
- **normative-keywords-only-where-required**: A requirement keyword MUST be used only where the guideline actually requires what it states (claim: rfc2119-sparingly)
- **keywords-impose-no-method**: A rule MUST NOT use a normative keyword to impose a particular method where that method is not required (claim: rfc2119-no-method)
- **rule-in-standardized-form**: Each rule SHOULD be written in a standardized form that states precisely the action it requires: its subject, then its keyword, then that action (claims: iom-standardized-form, w3c-requirement-form)

### Lists

- **guidance-in-discrete-components**: A guideline's text SHOULD be organised into discrete components, such as headings, lists and tables, so a reader can scan it (claim: ms-discrete-components)
- **list-items-share-one-structure**: Every item in a list SHOULD take the same structure, where possible (claims: google-list-same-structure, ms-list-consistent-structure)
- **keep-rule-lists-short**: A list SHOULD hold at least two items and, where it can, no more than seven (claims: ms-list-two-to-seven, google-no-single-item-list)

### Writing each rule

- **one-requirement-per-rule**: A rule SHOULD express only one thought, so each rule states one requirement (claims: nasa-one-thought, nasa-single-shall)
- **rule-specific-and-unambiguous**: Each rule SHOULD be specific and unambiguous (claims: agree-specific-unambiguous, nasa-clear-unambiguous)
- **rules-are-verifiable**: Each rule SHOULD be worded so that keeping it can be objectively verified (claims: iso-requirements-verifiable, nasa-verifiable-by-four-methods, iom-compliance-evaluable)
- **no-subjective-terms**: A rule SHOULD NOT use a subjective or unverifiable term such as "adequate", "sufficient" or "user-friendly" (claims: iso-no-subjective-phrases, nasa-unverifiable-terms)
- **test-assertion-per-rule**: Each rule SHOULD have a test assertion that states how keeping it is checked (claims: w3c-write-test-assertions, w3c-test-assertions-find-gaps)
- **rule-states-when-it-applies**: Each rule SHOULD state the circumstances in which it applies, where its subject alone does not (claim: iom-standardized-form)
- **rule-has-rationale**: Each rule SHOULD be accompanied by an intelligible rationale that gives its reasoning and assumptions and a summary of the relevant evidence and its gaps (claims: nasa-intelligible-rationale, nasa-rationale-captured, iom-reasoning-per-recommendation, iom-evidence-and-gaps)

### Names

- **gf-named-rules**: Each rule SHOULD carry a unique, readable name by which other text refers to it (claims: iso-list-item-unique-identifier, w3c-variability-identifier-per-item, w3c-optional-feature-designation, mdl-rule-names-and-aliases)
- **stable-rule-identifiers**: A rule's name SHOULD stay the same from one version to the next (claims: mos-keep-anchors-across-versions, mdl-rule-names-and-aliases)
- **no-positional-rule-identifiers**: A rule SHOULD NOT be identified by its position in a list or a clause (claim: iso-dated-references-renumbering)
- **retired-rule-marked-not-dropped**: A retired rule SHOULD be kept and marked deprecated rather than silently dropped (claims: eslint-deprecated-rule, mdl-rule-names-and-aliases)

### Evidence and sources

- **gf-rule-cites-research**: Each rule SHOULD link explicitly to the research claims that support it (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
- **gf-research-folder**: A guideline SHOULD keep the research it was written from in the layout the team sets in `research-record-layout` (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
- **conv-rationale-to-references**: A rule's reasons and background SHOULD be kept out of the rule's own statement and placed in the rationale and references parts (claims: diataxis-explanation-bounded, nasa-one-thought)
- **conv-one-source-per-topic**: A guideline SHOULD NOT duplicate what existing documentation already says, so a topic is written once, in one guideline (claims: iso-avoid-duplication, w3c-reuse-not-rewrite)
- **link-instead-of-repeating**: A guideline SHOULD link to material held in another document rather than contain it, invoking a requirement defined elsewhere by reference, not by repetition (claims: iso-by-reference, diataxis-reference-links-out)
- **references-marked-normative-or-informative**: The references part MUST mark each reference as normative or informative (claim: rfc7322-references-marked)

### Change history

- **gf-change-history**: A guideline's change history SHOULD be laid out as the team sets in `change-history-format` (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes)
- **change-history-entry-per-version**: The change history SHOULD have an entry for every version (claim: kac-entry-per-version)
- **change-history-explains-changes**: Each change history entry SHOULD state the noteworthy changes from the previous version (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference)
- **change-history-dates-each-version**: Each change history entry SHOULD show its version's release date (claim: kac-release-date)
- **change-history-newest-first**: The change history SHOULD list the latest version first (claim: kac-latest-first)
- **change-history-not-commit-log**: A change history entry SHOULD NOT be a commit-log diff (claim: kac-not-commit-log)
- **released-versions-immutable**: Once a version of a guideline is released, its contents MUST NOT be modified (claim: semver-released-immutable)

## Slots

- `required-meta-fields`: the fields a guideline's meta holds, named one by one, and whether a field outside that list is refused; it takes a list of field names and a yes or no for unlisted fields.
- `research-record-layout`: where a guideline keeps the research it was written from and in what shape; it takes the files of the research record, their formats and the headings a readable copy is written under.
- `change-history-format`: how a guideline's change history is laid out; it takes the heading of the change history part and the fields each entry carries, such as version, date, author and summary.

## How to keep the rules

This part is informative: it describes one way to keep the rules above.

- **Start from the frontmatter.** Fill every required field the team's `required-meta-fields` setting lists, and give a new artifact a new UUID as its `id`. In this cookbook the setting is the field list in `guide/introduction/conventions.md`, which sets `type: guideline` and leaves `domain` out, and `cookr validate` checks it. Leave `approved-by` and `approved-date` as `""` until approval stamps them.
- **Give the title once, then the summary.** Give the guideline its title once, as the frontmatter `title` or as an H1 on the file's first line, never both, since a frontmatter `title` already counts as the top-level heading; that keeps `single-h1`. Then write the summary statement directly under the title: the action a reader takes, first, in a paragraph that stands without the rest of the doc.
- **Say what conforming means, and what the guideline covers.** After the summary, one paragraph names the normative part and how its keywords are read; another states the scope as a plain description, leaving every requirement to the rules. The scope paragraph also links the guidelines that own neighbouring concerns.
- **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. `cookr roles set` gives each a role after `cookr convert`; the intro and the history carry none. In this cookbook the intro, which holds the summary statement, goes to every skill compiled from the guideline, the history to none, and the rationale and references, the why and the sources, to each skill's references rather than its body; `guide/introduction/conventions.md` lists the skill each other role goes to.
- **Open each informative part with a label.** A first sentence such as "This part is informative" does it, and the rest of the part then avoids requirement keywords.
- **Group a long rules part.** H3 headings inside `## Rules` keep each list short enough to scan, and every rule stays a bullet of that one part.
- **Write one rule to a bullet.** Name it in kebab-case, state one requirement with one RFC 2119 keyword in uppercase, and end it with its citation. Write the requirement as subject, keyword and action. A rule's subject usually says where it applies; an `**Applies when:**` line says so when the subject alone does not. The why goes in the rationale part, not in the rule's bullet.
- **Indent what continues a rule.** A rule that needs a second paragraph, a table or a code block indents those lines under its bullet, so they stay part of it, and the citation still ends the last line.
- **Read the strength from the evidence.** The rule takes the strength of the weakest claim it cites, as [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d) describes.
- **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record. In this cookbook that record is `research/research.json`, and every id a rule cites is named by some verdict there, which `cookr validate` checks. Before you finish, look for a rule with no citation, a citation before its end, an id that is no claim in `research/research.json`, or a claim no verdict names; `cookr roles check` and `cookr validate` report them.
- **Leave unfixed values to a slot.** When no source fixes a value, add a `## Slots` item, `` - `kebab-name`: what it is and what values it takes ``, and let the rule name the slot in backticks. `cookr roles check` reports a slot no rule names.
- **Write the build bar from the rules.** In this cookbook the build bar, what a complete build must establish, has exactly one line per named rule and no other line naming anything else: each line, `` - `rule-name`: … ``, restates its rule. Then look for a build bar with a missing line for a rule, two lines for one rule, or a line naming something that is not a rule; `cookr roles check` reports a rule with no line and a line that names no rule.
- **Keep names once they ship.** A rule's name is how other docs and reviews link to it, so it stays the same from one version to the next, a rename comes only with a new version, and a rule is not numbered by position. Link to a rule by its name. When a name has to change, `cookr roles rename` keeps the old name as an alias so links to it still resolve, and when a rule is retired, keep it with a deprecation note.
- **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules and citations not at the end, and `cookr validate` checks the frontmatter, links, research and the index. `cookr roles check` also reports a slot no rule names.
- **Record each version.** `cookr bump <folder> --summary "..."` writes the version and the `modified` date, and adds a change history entry, in the layout of the team's `change-history-format` setting, dated, with a summary a reader can follow.
- **Keep the research in the folder.** In this cookbook the `research-record-layout` setting is the `research/` folder `guide/introduction/conventions.md` describes, `research/research.json` and `research/research.md` in their documented shape, with every claim a rule cites named by a verdict. Every guideline keeps the research it was written from there, always, unless `cookbook/research-exempt.json` lists it as a topic written before research-first whose research is still to come.

## Examples

This part is informative: the examples below show the rules applied, and the rule text inside them is sample text.

A rules part with two named rules, each citing its claims at its end:

```markdown
## Rules

- **index-foreign-keys**: Every foreign-key column MUST have an index. (claims: fk-index-postgres, fk-index-sqlite)
- **name-indexes-by-columns**: An index SHOULD be named for the table and columns it covers. (claim: index-naming-convention)
```

The build-bar lines that go with them, one per rule:

```markdown
## A build must establish

- `index-foreign-keys`: every foreign-key column has an index.
- `name-indexes-by-columns`: every index is named for its table and columns.
```

A slot, and the rule that names it rather than fixing a value:

```markdown
## Rules

- **index-name-prefix**: An index SHOULD be named with the prefix the team sets in `index-prefix`. (claim: index-naming-convention)

## Slots

- `index-prefix`: the prefix every index name starts with; it takes a short lowercase word such as `idx` or `ix`.
```

A rule that is not named, and one whose citation is not at its end, both of which `cookr roles check` reports:

```markdown
- Every foreign-key column MUST have an index. (claim: fk-index-postgres)
- **index-foreign-keys**: Every foreign-key column MUST have an index (claim: fk-index-postgres), on every table.
```

One team's `change-history-format` setting, a table, newest first, where each version is one change history row:

```markdown
| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.0 | 2026-12-06 | Mike Fullerton | Added the slots role and the rules for values left to the team |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation |
```

## What a reviewer looks for

### Layout

- Meta that leaves out a field the team's `required-meta-fields` setting lists, or holds one it refuses.
- More than one top-level heading or more than one H1, a front-matter `title` counted as one, or a skipped heading level.
- A part missing from the shared layout.
- Structure checked only by eye, where a schema, linter or `cookr` check could check it.

### Opening

- A summary that is not directly under the title, that needs the body to make sense, or that buries the most important information.
- No conformance statement saying what following the guideline requires, no scope statement, or a scope statement that is not at the start.
- A requirement, permission or recommendation inside the scope statement, or a scope written as anything but plain statements of fact.

### Parts and slots

- A part with no role, or with a role outside the list, other than the intro and the change history.
- A value the guideline leaves to the team that is fixed in a rule, left unstated, or missing from `## Slots`.
- A value left to the team declared outside `## Slots`, or a slot with no identifier, no description, no permitted range where one could be given, or no rule naming it.
- An informative part that does not say so at its start, in its first sentence, or that reads as a requirement; a reference not marked normative or informative.
- An example that states a requirement, or a note or figure made normative.

### Rule style

- Requirements in no consistent style, guidance as unbroken prose, list items of mixed structure, overlong lists, or key rules that are hard to find.
- Requirements whose style is not explained, so a reader cannot tell them apart from the rest of the text.
- A rule whose level is not stated with an RFC 2119 keyword.
- A requirement keyword where nothing is actually required, or one that imposes a method.
- A rule that states more than one requirement, is vague or ambiguous, cannot be checked, does not state precisely the action it requires, or does not say when it applies.
- A rule that uses a subjective term.

### Each rule's name, check and reasons

- A rule with no test assertion, or with no rationale giving its reasoning, assumptions, evidence and gaps.
- A rule with no name, a name used twice, a name changed between versions, or a reference to a rule by its position.
- A retired rule removed without a deprecation note.
- A rule with no citation, a cited id that is no claim in the research record, or a cited claim that no verdict names.
- A rule's reasons written into the rule instead of the rationale part.

### Sources and history

- A topic written a second time.
- Text that repeats what another document already says instead of linking to it.
- A change history not in the layout of the team's `change-history-format` setting, such as one in the wrong section or missing a column, a version with no entry or no dated entry, an entry that does not explain its changes, entries oldest-first, or a commit-log dump.
- A released version's content changed without a new version.

## A complete review must establish

- Every MUST rule is kept, with no exception: `gf-summary-statement`, `consistent-requirement-style`, `conformance-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `examples-are-non-normative`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`
- Every SHOULD rule was checked, and is kept or the review says why not: `gf-frontmatter-complete`, `single-h1`, `no-skipped-heading-levels`, `consistent-reference-layout`, `check-guidelines-automatically`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `scope-at-beginning`, `scope-states-facts`, `gf-roled-parts`, `declare-values-left-to-implementer`, `range-for-left-values`, `informative-part-says-so`, `informative-text-not-normative-sounding`, `notes-and-figures-non-normative`, `gf-structured-guidance`, `gf-rfc-keywords`, `rule-in-standardized-form`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `no-subjective-terms`, `test-assertion-per-rule`, `rule-states-when-it-applies`, `rule-has-rationale`, `gf-named-rules`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `retired-rule-marked-not-dropped`, `gf-rule-cites-research`, `gf-research-folder`, `conv-rationale-to-references`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `gf-change-history`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`
- Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.

A review passes when it establishes every item above.

## A build must establish

### Layout and checking

- `gf-frontmatter-complete`: the meta holds every field the team's `required-meta-fields` setting lists, and no field it refuses.
- `single-h1`: the guideline has exactly one top-level heading, its title, counting a front-matter `title` as that heading.
- `no-skipped-heading-levels`: no heading level is skipped.
- `consistent-reference-layout`: the guideline's parts and headings follow the layout guidelines share.
- `check-guidelines-automatically`: the guideline's structure is checked by a tool.

### Summary, conformance and scope

- `gf-summary-statement`: a summary statement appears immediately after the H1 or the front-matter title, ahead of the body, and gives the guideline's purpose and contents.
- `summary-complete-in-itself`: the summary is a concise overview that stands without the body.
- `summary-leads-with-most-important`: the summary puts the most important information first.
- `conformance-statement`: a conformance statement says what following the guideline requires.
- `guideline-defines-scope`: the guideline states its scope.
- `scope-at-beginning`: the scope statement sits at the start.
- `scope-holds-no-requirements`: the scope statement holds no requirement, permission or recommendation.
- `scope-states-facts`: the scope statement is plain statements of fact.

### Parts, slots and labels

- `gf-roled-parts`: each part is labelled with the form of documentation it holds. Every part but the intro and the change history carries one listed role, `slots` included where values are left to the team.
- `declare-values-left-to-implementer`: every value left to the team is one named item of `## Slots` saying what it is and how it is stated, and its rule names the slot instead of fixing a value.
- `range-for-left-values`: each slot gives its permitted range or set of values where one can be given.
- `informative-part-says-so`: each informative part says so in its first sentence.
- `informative-text-not-normative-sounding`: no informative part reads as a requirement.
- `examples-are-non-normative`: no example states a requirement.
- `notes-and-figures-non-normative`: no note, diagram or figure is made normative.

### Requirement style

- `consistent-requirement-style`: every requirement is written in one consistent style that sets it apart, and the guideline says how a reader tells requirements from the rest of its text.
- `gf-structured-guidance`: each key rule is easy to pick out.
- `gf-rfc-keywords`: each rule states its level with an RFC 2119 keyword.
- `normative-keywords-only-where-required`: each keyword is used only where an obligation is required.
- `keywords-impose-no-method`: no keyword imposes a method that is not required.
- `rule-in-standardized-form`: each rule reads subject, keyword, action.

### Lists

- `guidance-in-discrete-components`: the guidance is in headings, bulleted lists, tables and subsections a reader can scan.
- `list-items-share-one-structure`: the items of each list share one structure.
- `keep-rule-lists-short`: no list has one item, and lists run to seven items where they can.

### Writing each rule

- `one-requirement-per-rule`: each rule states one requirement.
- `rule-specific-and-unambiguous`: each rule is specific and has one reading.
- `rules-are-verifiable`: keeping each rule can be objectively verified.
- `no-subjective-terms`: no rule uses a subjective or unverifiable term.
- `test-assertion-per-rule`: each rule has a test assertion.
- `rule-states-when-it-applies`: each rule whose subject leaves it open states when it applies.
- `rule-has-rationale`: each rule has a rationale with its reasoning, assumptions, evidence and gaps.

### Names

- `gf-named-rules`: each rule has a unique, readable name.
- `stable-rule-identifiers`: rule names are unchanged across revisions.
- `no-positional-rule-identifiers`: no rule is identified by its position.
- `retired-rule-marked-not-dropped`: each retired rule is kept and marked deprecated.

### Evidence and sources

- `gf-rule-cites-research`: each rule links to the research claims that support it.
- `gf-research-folder`: the research record follows the team's `research-record-layout` setting.
- `conv-rationale-to-references`: no rule's statement holds its reasons or background.
- `conv-one-source-per-topic`: the topic is written once, in one guideline.
- `link-instead-of-repeating`: concepts defined elsewhere are linked, not restated.
- `references-marked-normative-or-informative`: each reference is marked normative or informative.

### Change history

- `gf-change-history`: the change history follows the team's `change-history-format` setting.
- `change-history-entry-per-version`: every version has an entry.
- `change-history-explains-changes`: each entry states its version's noteworthy changes.
- `change-history-dates-each-version`: each version's date is shown.
- `change-history-newest-first`: the latest version comes first.
- `change-history-not-commit-log`: no entry is a list of commits.
- `released-versions-immutable`: no released version's contents were modified.

## Rationale

This part is informative: it gives the reasons and sources behind the rules.

### Layout and checking

- **Meta fields are a team's setting.** JSON Schema's `required` lists the properties an object has to carry, and `additionalProperties` decides what happens to one it does not list; the RFC Style Guide likewise lists an RFC's elements and marks the required ones. None of them says which fields a guideline's meta holds, so the list is the `required-meta-fields` slot. A second check found the JSON Schema claim only partly supported, which is one reason the rule stands at SHOULD.
- **One title, one hierarchy, as the documentation norms have it.** Google's style guide uses one unique level-1 heading per page and never skips a level, and the W3C accessibility tutorial calls skipped ranks confusing. markdownlint treats a frontmatter `title` as the document's top-level heading and reports any top-level heading after it (MD025), so a frontmatter `title` and an H1 are two titles; MD041 checks that a document has a title, expecting a first-line heading only at should strength, MD001 flags a skipped level, and a custom rule can check what the built-ins lack.
- **A shared layout can be checked.** Diátaxis finds reference material useful when it is consistent, markdownlint's MD043 holds a set of files to one heading structure, and Docs as Code checks documentation with the tools used on code, custom markdownlint rules and Vale styles among them.

### Summary, conformance and scope

- **The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, in a required position, complete in itself because it is read in isolation; ISO makes the scope mandatory and succinct enough to serve as an abstract; Microsoft's style guide leads with what matters most, placing important words near the beginning so they are easy to spot.
- **A reader is told what conforming means and what is covered.** The W3C QA Framework describes a conformance clause as a high-level description of what is required of implementations, asks a specification to define its scope, and keeps requirements out of the scope section. It requires a conformance clause and a scope, and ISO makes the scope mandatory. ISO's directives bar requirements, permissions and recommendations from the scope, which is why that rule is a MUST NOT. The W3C's techniques for the scope, placing it at the start and writing it as statements of fact, are suggestions, so those rules stand at SHOULD.

### Parts, slots and labels

- **Parts follow the forms of documentation.** Each part is labelled with the form it holds because Diátaxis names four forms of documentation and organises documentation around them. The W3C suggests putting a part's label in its heading.
- **Values left to the team have a part of their own.** The W3C lists optional features in a section of their own, each with a unique designation, and calls an identifier for each discretionary item good practice. ISO requires the values a supplier chooses to be stated and says how unspecified values are stated, C gathers every implementation-defined choice in one annex, and Vale and ESLint let a rule name the values a project sets its own way, declared in a schema and merged over defaults. The earlier role lists had no role for this, so `slots` joins them; the role rule names the part, and the declaration rule says what goes in it.
- **A slot narrows its value where it can.** The W3C asks for a range or set of permitted values rather than an open value, if possible.
- **Normative and informative are labelled, and informative text sounds informative.** The W3C asks for normative and informative content to be labelled, so normative content is told apart from informative content, and the Manual of Style asks that informative material be clearly distinguished, that each informative section say so at its start and avoid requirement keywords, and that no figure, example or note be made normative; the W3C warns against informative text that sounds normative, and RFC 7322 has a reference list mark each reference normative or informative; saying so in the first sentence is the narrower of the two, so it is the rule. ISO's directives bar requirements from examples, a MUST NOT; the Manual of Style, which advises rather than requires, keeps notes and figures informative, so that rule stands at SHOULD NOT.

### Requirement style and lists

- **Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart. Its reasons are that readers must be able to tell requirements from non-requirements to implement or review them, and that whatever style is chosen is stuck to. Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify. The consistent, explained style is the framework's requirement, so that rule is a MUST; an easy-to-find key rule is a rating item, so that rule stands at SHOULD.
- **Keywords help but are not the only style.** RFC 8174 says normative text does not require the RFC 2119 keywords, which are used for clarity, and the W3C lists them as one style among several that makes requirements easy to spot. That evidence supports the keywords as a recommendation, not an obligation.
- **Keywords are a tool, not decoration.** RFC 2119 asks that its imperatives be used with care and sparingly, only where required for interoperation or to limit harm, and never to impose a method that is not required. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
- **Lists are scannable.** Microsoft's style guide organises text into discrete components to support scanning, Google's gives every item of a list the same structure where it can, and Microsoft keeps a list to between two and, if possible, seven items. Google never uses a list of one.

### Writing each rule

- **One clear, verifiable, testable thought, worded so compliance can be judged, saying what it asks and when.** NASA's requirements checklist asks for one thought per statement and a single "shall", and flags a paragraph that holds both requirements and rationale; it asks for clear and unambiguous wording free of terms such as adequate and user-friendly, and for requirements verifiable by test, demonstration, inspection or analysis, asking whether the system can be tested, demonstrated, inspected or analysed against each requirement. ISO requires requirements to be objectively verifiable and bars subjective phrases, and AGREE II rates specific, unambiguous recommendations. The IOM's standard for trustworthy guidelines asks that strong recommendations be worded so compliance can be evaluated, in a standardized form that states precisely the action and the circumstances in which it applies. The W3C QA Framework recommends writing test assertions for each requirement and counts them good practice, since they uncover inconsistencies, ambiguities, gaps and untestable statements.
- **Each rule carries its reasons and its evidence, kept apart from it.** NASA's checklist asks that each requirement be accompanied by an intelligible rationale with its assumptions; the IOM asks for a summary of the relevant evidence and its gaps for each recommendation, and AGREE II appraises a guideline on the explicit link from its recommendations to their evidence. NASA also asks that the rationale be captured with each requirement, and the IOM asks for the reasoning behind each recommendation. Diátaxis keeps explanation closely bounded rather than mixed with instruction, warning that explanation absorbs instruction, and NASA flags a paragraph that mixes requirement and rationale, so the reasons sit in this part rather than in the rule.

### Names

- **Rules are named and keep their names.** ISO gives each cross-referenced list item a unique identifier, the W3C gives each discretionary item and optional feature one, and markdownlint identifies each rule by a code and readable aliases. The Manual of Style warns against breaking anchors between versions, ISO dates references to numbered clauses because later editions renumber them, and ESLint marks a retired rule deprecated rather than dropping it.

### Evidence, sources and history

- **Each rule links to its evidence.** AGREE II rates an explicit link between recommendations and their evidence, and the IOM asks for a summary of the evidence and its gaps; both are quality criteria, so the rule stands at SHOULD. Where that evidence is kept is not fixed by any source, so it is the `research-record-layout` slot.
- **One home per topic.** ISO asks documents to avoid duplication and to invoke a requirement by reference, the W3C reuses what other documents define, and Diátaxis has reference material link out to other forms.
- **Versions are fixed once released, and each is recorded.** Semantic Versioning forbids modifying a released version's contents. The W3C Process requires new features and substantive changes to be documented publicly, and ISO's Foreword states the significant changes from the previous edition. Keep a Changelog has an entry for every version, the latest first, with each release's date displayed, and calls commit-log diffs a bad changelog because they are full of noise. No source fixes the layout, so it is the `change-history-format` slot.

## References

This part is informative: it lists the sources behind the rules, each marked normative or informative.

### Normative references

- [RFC 2119: Key words for use in RFCs to Indicate Requirement Levels](https://www.rfc-editor.org/rfc/rfc2119.txt) (IETF)
- [RFC 8174: Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words](https://www.rfc-editor.org/rfc/rfc8174.txt) (IETF)

### Informative references

- [RFC 7322: RFC Style Guide](https://www.rfc-editor.org/rfc/rfc7322.txt) (IETF, RFC Editor)
- [QA Framework: Specification Guidelines](https://www.w3.org/TR/qaframe-spec/) (W3C)
- [Variability in Specifications](https://www.w3.org/TR/spec-variability/) (W3C)
- [W3C Manual of Style](https://www.w3.org/guide/manual-of-style/) (W3C)
- [W3C Process Document](https://www.w3.org/policies/process/) (W3C)
- [Headings (Page Structure Tutorial)](https://www.w3.org/WAI/tutorials/page-structure/headings/) (W3C Web Accessibility Initiative)
- [ISO/IEC Directives, Part 2 (ninth edition, 2021, redline)](https://www.cta.tech/media/1ebl2xah/iso-iec-directives-part-2.pdf) (ISO/IEC, copy hosted by the Consumer Technology Association)
- [ISO/IEC Directives, Part 2 (eighth edition, 2018, sample rendering)](https://metanorma.github.io/mn-samples-iso/documents/directives/part2/document.pdf) (ISO/IEC, rendering hosted by Metanorma)
- [N1570 Committee Draft: ISO/IEC 9899:201x Programming languages — C](https://port70.net/~nsz/c/c11/n1570.html) (ISO/IEC JTC1/SC22/WG14)
- [AGREE II: advancing guideline development, reporting and evaluation in health care](https://pmc.ncbi.nlm.nih.gov/articles/PMC3001530/) (CMAJ)
- [Clinical Practice Guidelines We Can Trust: Standards for Developing Trustworthy Clinical Practice Guidelines](https://www.uspreventiveservicestaskforce.org/Home/GetFileByID/2530) (Institute of Medicine)
- [Appendix C: How to Write a Good Requirement](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/) (NASA Systems Engineering Handbook)
- [4.2 Technical Requirements Definition](https://www.nasa.gov/reference/4-2-technical-requirements-definition/) (NASA Systems Engineering Handbook)
- [Scannable content - Microsoft Style Guide](https://learn.microsoft.com/en-us/style-guide/scannable-content/) (Microsoft Learn)
- [Lists - Microsoft Style Guide](https://learn.microsoft.com/en-us/style-guide/scannable-content/lists) (Microsoft Learn)
- [Lists](https://developers.google.com/style/lists) (Google developer documentation style guide)
- [Headings and titles](https://developers.google.com/style/headings) (Google developer documentation style guide)
- [Diátaxis](https://diataxis.fr/), [Reference](https://diataxis.fr/reference/) and [Explanation](https://diataxis.fr/explanation/) (diataxis.fr)
- [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/) (Write the Docs)
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) (keepachangelog.com)
- [Semantic Versioning 2.0.0](https://semver.org/) (semver.org)
- [markdownlint Rules](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/Rules.md) and [README](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/README.md) (markdownlint)
- [Styles](https://docs.vale.sh/topics/styles/) (Vale)
- [Custom Rules](https://eslint.org/docs/latest/extend/custom-rules) (ESLint)
- [Understanding JSON Schema: object](https://json-schema.org/understanding-json-schema/reference/object) (json-schema.org)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-21 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation |
