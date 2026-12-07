--- draft-1.md
+++ draft.md
@@ -76,7 +76,7 @@
 ### Layout and checking
 
 - **gf-frontmatter-complete**: A guideline's meta SHOULD match the team's `required-meta-fields` setting, holding every field it lists and refusing an unlisted field when the setting says to (claims: json-schema-required, json-schema-additional-properties, rfc7322-required-elements)
-- **single-h1**: A guideline SHOULD have exactly one top-level heading, its title, given by the front-matter `title` or written as the file's first line (claims: google-single-h1, mdl-md025-single-title, mdl-md025-front-matter-title, mdl-md041-first-line-heading)
+- **single-h1**: A guideline SHOULD have exactly one top-level heading, its title, where a front-matter `title` counts as that heading, so the title is either the front-matter `title` or an H1 on the file's first line and never both (claims: google-single-h1, mdl-md025-single-title, mdl-md025-front-matter-title, mdl-md041-first-line-heading)
 - **no-skipped-heading-levels**: A guideline's headings SHOULD NOT skip a level (claims: google-no-skipped-levels, wai-skipping-heading-ranks, mdl-md001-heading-increment)
 - **consistent-reference-layout**: Guidelines SHOULD share one layout of parts and headings (claims: diataxis-reference-consistent, mdl-md043-required-headings)
 - **check-guidelines-automatically**: A guideline's structure SHOULD be checked automatically, with the same kind of tools and tests as code (claims: wtd-docs-as-code, mdl-md043-required-headings, mdl-custom-rules, vale-rule-per-file)
@@ -87,23 +87,24 @@
 - **summary-complete-in-itself**: The summary SHOULD be succinct and complete in itself, so it can be read without the rest of the guideline (claims: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary)
 - **summary-leads-with-most-important**: The summary SHOULD lead with what matters most to its reader (claim: ms-lead-with-most-important)
 - **conformance-statement**: A guideline MUST include a conformance statement that says what following it requires (claims: w3c-include-conformance-clause, w3c-conformance-clause-defines-requirements)
-- **guideline-defines-scope**: A guideline MUST state its scope at its beginning (claims: w3c-define-scope, iso-scope-mandatory, w3c-scope-at-beginning)
-- **scope-holds-no-requirements**: The scope statement MUST NOT contain requirements (claims: w3c-scope-no-requirements, iso-scope-no-requirements)
+- **guideline-defines-scope**: A guideline MUST state its scope (claims: w3c-define-scope, iso-scope-mandatory)
+- **scope-at-beginning**: The scope statement SHOULD come at the beginning of the guideline (claim: w3c-scope-at-beginning)
+- **scope-holds-no-requirements**: The scope statement MUST NOT contain requirements, permissions or recommendations (claim: iso-scope-no-requirements)
+- **scope-states-facts**: The scope statement SHOULD be written as simple, direct statements of fact (claim: w3c-scope-no-requirements)
 
 ### Parts, slots and labels
 
-- **gf-roled-parts**: Each part of a guideline but its intro and its change history SHOULD carry one role, shown by its heading, from `rules`, `slots`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and `references`, where `slots` is a `## Slots` part, read by the builder and the reviewer, that declares the values no source fixes, one item per slot written `` - `kebab-name`: … `` (claims: diataxis-four-forms, w3c-label-in-heading, w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, c11-implementation-choices-listed, vale-params)
-- **declare-values-left-to-implementer**: Each value a guideline leaves to the team SHOULD be declared as a slot that says what the value is and how the team states it, and named by the rule that uses it in place of a value (claims: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options)
+- **gf-roled-parts**: Each part of a guideline but its intro and its change history SHOULD carry one role, shown by its heading, from `rules`, `slots`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and `references`, where `slots` is the `## Slots` part, read by the builder and the reviewer (claims: diataxis-four-forms, w3c-label-in-heading, w3c-optional-features-own-section)
+- **declare-values-left-to-implementer**: Each value a guideline leaves to the team SHOULD be declared in the `## Slots` part as one item, `` - `kebab-name`: … ``, whose name identifies it and whose text says what the value is and how the team states it, and named by the rule that uses it in place of a value (claims: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options)
 - **range-for-left-values**: A slot SHOULD give the range or set of values it permits, where it can, rather than leave its value open (claim: w3c-range-for-implementation-values)
-- **mark-normative-and-informative**: A guideline SHOULD make clear which of its content is normative and which is informative (claims: w3c-label-normative-informative, mos-distinguish-informative)
-- **informative-part-says-so**: Each informative part SHOULD say that it is informative in its first sentence (claims: mos-informative-say-so, w3c-label-normative-informative)
+- **informative-part-says-so**: Each informative part SHOULD say that it is informative in its first sentence, so that its content is told apart from the normative content (claims: w3c-label-normative-informative, mos-distinguish-informative, mos-informative-say-so)
 - **informative-text-not-normative-sounding**: An informative part SHOULD NOT use language that reads as a requirement (claims: w3c-no-normative-language-in-informative, mos-informative-say-so)
-- **examples-are-non-normative**: An example or a note MUST NOT state a requirement (claims: iso-examples-no-requirements, mos-examples-informative)
+- **examples-are-non-normative**: An example MUST NOT state a requirement (claim: iso-examples-no-requirements)
+- **notes-and-figures-non-normative**: A note or a figure SHOULD NOT be normative (claim: mos-examples-informative)
 
 ### Requirement style
 
-- **gf-structured-guidance**: A guideline MUST state its requirements in one consistent style that sets them apart from the rest of its text (claims: w3c-consistent-requirement-style, w3c-differentiate-requirements, w3c-stick-to-style)
-- **key-rules-identifiable**: Each rule SHOULD be easy to pick out where it stands (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
+- **gf-structured-guidance**: A guideline SHOULD state its requirements in one style, kept throughout, that sets each of them apart from the rest of its text so a reader can pick it out where it stands (claims: w3c-consistent-requirement-style, w3c-differentiate-requirements, w3c-stick-to-style, agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
 - **gf-rfc-keywords**: A rule SHOULD state its requirement level with an RFC 2119 keyword (claims: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity)
 - **normative-keywords-only-where-required**: A requirement keyword MUST be used only where the guideline actually requires what it states (claim: rfc2119-sparingly)
 - **keywords-impose-no-method**: A requirement keyword MUST NOT be used to impose a method that the required outcome does not need (claim: rfc2119-no-method)
@@ -143,9 +144,9 @@
 
 ### Change history
 
-- **gf-change-history**: A guideline SHOULD document the changes of each version in a change history laid out as the team sets in `change-history-format` (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-per-version)
+- **gf-change-history**: A guideline's change history SHOULD be laid out as the team sets in `change-history-format` (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes)
 - **change-history-entry-per-version**: The change history SHOULD have an entry for every version (claim: kac-entry-per-version)
-- **change-history-explains-changes**: Each change history entry SHOULD state the noteworthy changes from the previous version (claims: w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference)
+- **change-history-explains-changes**: Each change history entry SHOULD state the noteworthy changes from the previous version (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference)
 - **change-history-dates-each-version**: Each change history entry SHOULD show its version's release date (claim: kac-release-date)
 - **change-history-newest-first**: The change history SHOULD list the latest version first (claim: kac-latest-first)
 - **change-history-not-commit-log**: The change history SHOULD NOT be a log of commits (claim: kac-not-commit-log)
@@ -162,7 +163,7 @@
 This part is informative: it describes one way to keep the rules above.
 
 - **Start from the meta.** Fill in the fields the team's `required-meta-fields` setting lists. In this cookbook the setting is the field list in `guide/introduction/conventions.md`, and `cookr validate` checks it.
-- **Write the title, then the summary.** Let the front-matter `title` and the H1 agree, put the summary directly under the H1, and open it with the action a reader takes.
+- **Give the title once, then the summary.** Set the title in the meta `title` and write no H1 of your own in any part file, put the summary directly under the title, and open it with the action a reader takes.
 - **Say what conforming means, then what is covered.** One paragraph names the normative part and how its keywords are read; another states the scope as plain description and links the guidelines that own neighbouring concerns.
 - **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. After `cookr convert`, `cookr roles set` gives each part its role; the intro and the history carry none.
 - **Open each informative part with a label.** A first sentence such as "This part is informative" does it, and the rest of the part then avoids requirement keywords.
@@ -171,7 +172,7 @@
 - **Read the strength from the evidence.** The rule takes the strength of the weakest claim it cites, as [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d) describes.
 - **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record.
 - **Leave unfixed values to a slot.** When no source fixes a value, add a `## Slots` item, `` - `kebab-name`: what it is and what values it takes ``, and let the rule name the slot in backticks. `cookr roles check` reports a slot no rule names.
-- **Write the build bar from the rules.** One line per named rule, `` - `rule-name`: … ``, and no line naming anything else.
+- **Write the build bar from the rules.** In this cookbook the build bar restates each named rule as one line, `` - `rule-name`: … ``.
 - **Keep names once they ship.** Link to a rule by its name, and when a rule is retired, keep it with a deprecation note.
 - **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules, citations not at the end, and slots no rule names; `cookr validate` checks the meta, links, research and the index.
 - **Record each version.** `cookr bump <folder> --summary "..."` writes the version, the `modified` date and a change history entry in the layout of the team's `change-history-format` setting.
@@ -231,47 +232,46 @@
 ### Layout
 
 - Meta that leaves out a field the team's `required-meta-fields` setting lists, or holds one it refuses.
-- More than one top-level heading, or a title heading that disagrees with the front-matter `title`.
+- More than one top-level heading, a front-matter `title` counted as one.
 - A skipped heading level.
 - A part missing from the shared layout, or a structure no tool checks.
 
 ### Opening
 
 - No summary under the title, or one that leans on the rest of the doc or buries what matters most.
-- No conformance statement, or no scope statement at the start.
-- A requirement, permission or recommendation inside the scope statement.
+- No conformance statement, no scope statement, or a scope statement that is not at the start.
+- A requirement, permission or recommendation inside the scope statement, or a scope written as anything but plain statements of fact.
 
 ### Parts and slots
 
 - A part with no role, or with a role outside the list, other than the intro and the change history.
 - A value the guideline leaves to the team that is fixed in a rule, left unstated, or missing from `## Slots`.
-- A slot with no identifier, no description, no permitted range where one could be given, or no rule naming it.
-- An informative part that does not say so at its start, or that reads as a requirement.
-- An example or note that states a requirement.
+- A value left to the team declared outside `## Slots`, or a slot with no identifier, no description, no permitted range where one could be given, or no rule naming it.
+- An informative part that does not say so in its first sentence, or that reads as a requirement.
+- An example that states a requirement, or a note or figure made normative.
 
 ### Rules
 
-- Requirements written in mixed styles, or hard to tell apart from the text around them.
+- Requirements written in mixed styles, or a rule hard to pick out from the text around it.
 - A requirement keyword where nothing is actually required, or one that imposes a method.
 - A rule with two requirements, a vague or subjective term, no way to check it, or no stated circumstance where its subject leaves one open.
 - A rule with no name, a name used twice, a name changed between versions, or a reference to a rule by its position.
 - A retired rule removed without a deprecation note.
-- A rule with no citation, a citation not at its end, or a cited id not in the research record.
+- A rule with no citation, or a cited id not in the research record.
 - A rule's reasons written into the rule instead of the rationale part.
 
 ### Sources and history
 
 - A topic written a second time, or a concept restated instead of linked.
 - A reference not marked normative or informative.
-- A version with no change history entry, an entry with no date or no account of what changed, entries oldest first, or a list of commits.
+- A change history not in the layout of the team's `change-history-format` setting, a version with no entry, an entry with no date or no account of what changed, entries oldest first, or a list of commits.
 - A released version whose content was edited in place.
 
 ## A complete review must establish
 
-- Every MUST rule is kept, with no exception: `gf-summary-statement`, `conformance-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `examples-are-non-normative`, `gf-structured-guidance`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`
-- Every SHOULD rule was checked, and is kept or the review says why not: `gf-frontmatter-complete`, `single-h1`, `no-skipped-heading-levels`, `consistent-reference-layout`, `check-guidelines-automatically`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `gf-roled-parts`, `declare-values-left-to-implementer`, `range-for-left-values`, `mark-normative-and-informative`, `informative-part-says-so`, `informative-text-not-normative-sounding`, `key-rules-identifiable`, `gf-rfc-keywords`, `rule-in-standardized-form`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `no-subjective-terms`, `test-assertion-per-rule`, `rule-states-when-it-applies`, `rule-has-rationale`, `gf-named-rules`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `retired-rule-marked-not-dropped`, `gf-rule-cites-research`, `gf-research-folder`, `conv-rationale-to-references`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `gf-change-history`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`
+- Every MUST rule is kept, with no exception: `gf-summary-statement`, `conformance-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `examples-are-non-normative`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`
+- Every SHOULD rule was checked, and is kept or the review says why not: `gf-frontmatter-complete`, `single-h1`, `no-skipped-heading-levels`, `consistent-reference-layout`, `check-guidelines-automatically`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `scope-at-beginning`, `scope-states-facts`, `gf-roled-parts`, `declare-values-left-to-implementer`, `range-for-left-values`, `informative-part-says-so`, `informative-text-not-normative-sounding`, `notes-and-figures-non-normative`, `gf-structured-guidance`, `gf-rfc-keywords`, `rule-in-standardized-form`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `no-subjective-terms`, `test-assertion-per-rule`, `rule-states-when-it-applies`, `rule-has-rationale`, `gf-named-rules`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `retired-rule-marked-not-dropped`, `gf-rule-cites-research`, `gf-research-folder`, `conv-rationale-to-references`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `gf-change-history`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`
 - Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.
-- The build bar has exactly one line per named rule and no other line naming anything.
 
 A review passes when it establishes every item above.
 
@@ -280,7 +280,7 @@
 ### Layout and checking
 
 - `gf-frontmatter-complete`: the meta holds every field the team's `required-meta-fields` setting lists, and no field it refuses.
-- `single-h1`: the guideline has exactly one top-level heading, its title.
+- `single-h1`: the guideline has exactly one top-level heading, its title, counting a front-matter `title` as that heading.
 - `no-skipped-heading-levels`: no heading skips a level.
 - `consistent-reference-layout`: the guideline's parts and headings follow the layout guidelines share.
 - `check-guidelines-automatically`: the guideline's structure is checked by a tool.
@@ -291,23 +291,24 @@
 - `summary-complete-in-itself`: the summary is succinct and reads on its own.
 - `summary-leads-with-most-important`: the summary opens with what matters most.
 - `conformance-statement`: a conformance statement says what following the guideline requires.
-- `guideline-defines-scope`: a scope statement sits at the start.
-- `scope-holds-no-requirements`: the scope statement holds no requirement.
+- `guideline-defines-scope`: the guideline states its scope.
+- `scope-at-beginning`: the scope statement sits at the start.
+- `scope-holds-no-requirements`: the scope statement holds no requirement, permission or recommendation.
+- `scope-states-facts`: the scope statement is plain statements of fact.
 
 ### Parts, slots and labels
 
 - `gf-roled-parts`: every part but the intro and the change history carries one listed role, `slots` included where values are left to the team.
-- `declare-values-left-to-implementer`: every value left to the team is a declared slot, and its rule names the slot instead of fixing a value.
+- `declare-values-left-to-implementer`: every value left to the team is one named item of `## Slots` saying what it is and how it is stated, and its rule names the slot instead of fixing a value.
 - `range-for-left-values`: each slot gives its permitted range or set of values where one can be given.
-- `mark-normative-and-informative`: normative and informative content are told apart.
 - `informative-part-says-so`: each informative part says so in its first sentence.
 - `informative-text-not-normative-sounding`: no informative part reads as a requirement.
-- `examples-are-non-normative`: no example or note states a requirement.
+- `examples-are-non-normative`: no example states a requirement.
+- `notes-and-figures-non-normative`: no note or figure is normative.
 
 ### Requirement style
 
-- `gf-structured-guidance`: every requirement is written in one style that sets it apart.
-- `key-rules-identifiable`: each rule is easy to pick out.
+- `gf-structured-guidance`: every requirement is written in one style that sets it apart, so each rule is easy to pick out.
 - `gf-rfc-keywords`: each rule states its level with an RFC 2119 keyword.
 - `normative-keywords-only-where-required`: every keyword marks a real requirement.
 - `keywords-impose-no-method`: no keyword imposes a method the outcome does not need.
@@ -362,24 +363,24 @@
 ### Layout and checking
 
 - **Meta fields are a team's setting.** JSON Schema's `required` lists the properties an object has to carry, and `additionalProperties` decides what happens to one it does not list; the RFC Style Guide likewise lists an RFC's elements and marks the required ones. None of them says which fields a guideline's meta holds, so the list is the `required-meta-fields` slot. A second check found the JSON Schema claim only partly supported, which is one reason the rule stands at SHOULD.
-- **One title, one hierarchy.** Google's style guide uses one unique level-1 heading per page and never skips a level, and the W3C accessibility tutorial calls skipped ranks confusing. markdownlint treats a front-matter `title` as the top-level heading, reports a second one (MD025), expects a first-line heading only at should strength (MD041) and flags a skipped level (MD001).
+- **One title, one hierarchy.** Google's style guide uses one unique level-1 heading per page and never skips a level, and the W3C accessibility tutorial calls skipped ranks confusing. markdownlint treats a front-matter `title` as the top-level heading and reports any top-level heading after it (MD025), so a front-matter `title` and an H1 are two titles; it expects a first-line heading only at should strength (MD041) and flags a skipped level (MD001).
 - **A shared layout can be checked.** Diátaxis finds reference material useful when it is consistent, markdownlint's MD043 holds a set of files to one heading structure, and Docs as Code checks documentation with the tools used on code, custom markdownlint rules and Vale styles among them.
 
 ### Summary, conformance and scope
 
 - **The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, in a required position, complete in itself because it is read in isolation; ISO makes the scope mandatory and succinct enough to serve as an abstract; Microsoft's style guide leads with what matters most.
-- **Readers are told what conforming means and what is covered.** The W3C QA Framework requires a conformance clause and a scope, at the start of the document. Both the W3C and ISO keep requirements out of the scope, which holds statements of fact.
+- **Readers are told what conforming means and what is covered.** The W3C QA Framework requires a conformance clause and a scope, and ISO makes the scope mandatory. ISO's directives bar requirements, permissions and recommendations from the scope, which is why that rule is a MUST NOT. The W3C's techniques for the scope, placing it at the start and writing it as statements of fact, are suggestions, so those rules stand at SHOULD.
 
 ### Parts, slots and labels
 
 - **Parts follow the forms of documentation.** Diátaxis names four forms and organises documentation around them, and the W3C suggests putting a part's label in its heading.
-- **Values left to the team have a part of their own.** The W3C lists optional features in a section of their own, each with a unique designation, and calls an identifier for each discretionary item good practice. ISO requires the values a supplier chooses to be stated and says how unspecified values are stated, C gathers every implementation-defined choice in one annex, and Vale and ESLint let a rule name the values a project sets its own way, declared in a schema and merged over defaults. The earlier role lists had no role for this, so `slots` joins them.
+- **Values left to the team have a part of their own.** The W3C lists optional features in a section of their own, each with a unique designation, and calls an identifier for each discretionary item good practice. ISO requires the values a supplier chooses to be stated and says how unspecified values are stated, C gathers every implementation-defined choice in one annex, and Vale and ESLint let a rule name the values a project sets its own way, declared in a schema and merged over defaults. The earlier role lists had no role for this, so `slots` joins them; the role rule names the part, and the declaration rule says what goes in it.
 - **A slot narrows its value where it can.** The W3C asks for a range or set of permitted values rather than an open value, if possible.
-- **Informative text is labelled and sounds informative.** The W3C asks for normative and informative content to be labelled, the Manual of Style has each informative section say so at its start and avoid requirement keywords, and both the Manual of Style and ISO keep requirements out of examples and notes.
+- **Informative text is labelled and sounds informative.** The W3C asks for normative and informative content to be labelled, and the Manual of Style has each informative section say so at its start and avoid requirement keywords; saying so in the first sentence is the narrower of the two, so it is the rule. ISO's directives bar requirements from examples, a MUST NOT; the Manual of Style, which advises rather than requires, keeps notes and figures informative, so that rule stands at SHOULD NOT.
 
 ### Requirement style and lists
 
-- **One style, easy to spot.** The W3C requires one consistent style for conformance requirements, explained so readers can tell requirements from the rest, and kept throughout. AGREE II rates whether key recommendations are easy to identify.
+- **One style, easy to spot.** The W3C requires one consistent style for conformance requirements, and advises keeping it throughout so readers can tell requirements from the rest; AGREE II rates whether key recommendations are easy to identify. A consistent style and an easy-to-find rule are one practice, and the advisory and rating sources set its strength at SHOULD.
 - **Keywords help but are not the only style.** RFC 8174 says normative text does not require the RFC 2119 keywords, which are used for clarity, and the W3C lists them as one style among several that makes requirements easy to spot. That evidence supports the keywords as a recommendation, not an obligation.
 - **Keywords are used with care.** RFC 2119 limits its imperatives to where they are actually required and forbids using them to impose a method. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
 - **Lists are scannable.** Microsoft organises text into discrete components, both Microsoft and Google keep list items parallel, and Microsoft keeps lists to two to seven items where possible, while Google never uses a list of one.
