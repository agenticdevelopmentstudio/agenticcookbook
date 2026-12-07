--- draft-3.md
+++ draft.md
@@ -83,8 +83,8 @@
 
 ### Summary, conformance and scope
 
-- **gf-summary-statement**: A guideline MUST open, directly under its title, with a summary of its purpose and contents (claims: rfc7322-abstract-required, rfc7322-order-required, iso-scope-mandatory)
-- **summary-complete-in-itself**: The summary SHOULD be succinct and complete in itself, so it can be read without the rest of the guideline (claims: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary)
+- **gf-summary-statement**: A guideline MUST open, directly under its title, with a summary statement of its purpose and contents, ahead of the body (claims: rfc7322-abstract-required, rfc7322-order-required, iso-scope-mandatory)
+- **summary-complete-in-itself**: The summary SHOULD be succinct and complete in itself, a concise overview a reader can take without the body or the rest of the guideline (claims: rfc7322-abstract-complete-in-itself, iso-scope-succinct-summary)
 - **summary-leads-with-most-important**: The summary SHOULD lead with what matters most to its reader (claim: ms-lead-with-most-important)
 - **conformance-statement**: A guideline MUST include a conformance statement that says what following it requires (claims: w3c-include-conformance-clause, w3c-conformance-clause-defines-requirements)
 - **guideline-defines-scope**: A guideline MUST state its scope (claims: w3c-define-scope, iso-scope-mandatory)
@@ -94,13 +94,13 @@
 
 ### Parts, slots and labels
 
-- **gf-roled-parts**: Each part of a guideline but its intro and its change history SHOULD carry one role, shown by its heading, from `rules`, `slots`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and `references`, where `slots` is the `## Slots` part, read by the builder and the reviewer (claims: diataxis-four-forms, w3c-label-in-heading, w3c-optional-features-own-section)
+- **gf-roled-parts**: Each part of a guideline but its intro and its change history SHOULD be labelled with the form of documentation it holds, by carrying one role, shown by its heading, from `rules`, `slots`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and `references`, where `slots` is the `## Slots` part, read by the builder and the reviewer (claims: diataxis-four-forms, w3c-label-in-heading, w3c-optional-features-own-section)
 - **declare-values-left-to-implementer**: Each value a guideline leaves to the team SHOULD be declared in the `## Slots` part as one item, `` - `kebab-name`: … ``, whose name identifies it and whose text says what the value is and how the team states it, and named by the rule that uses it in place of a value (claims: w3c-discretionary-items, w3c-variability-discretionary-defined, w3c-optional-features-own-section, w3c-optional-feature-designation, w3c-variability-identifier-per-item, iso-supplier-values-stated, iso-unspecified-values-how-stated, c11-implementation-defined, c11-implementation-choices-listed, vale-params, vale-config-without-touching-rules, eslint-options-schema, eslint-default-options)
 - **range-for-left-values**: A slot SHOULD give the range or set of values it permits, where it can, rather than leave its value open (claim: w3c-range-for-implementation-values)
-- **informative-part-says-so**: Each informative part SHOULD say that it is informative in its first sentence, so that its content is told apart from the normative content (claims: w3c-label-normative-informative, mos-distinguish-informative, mos-informative-say-so)
+- **informative-part-says-so**: A guideline SHOULD clearly distinguish its normative content from its informative content, with each informative part saying that it is informative in its first sentence (claims: w3c-label-normative-informative, mos-distinguish-informative, mos-informative-say-so)
 - **informative-text-not-normative-sounding**: An informative part SHOULD NOT use language that reads as a requirement (claims: w3c-no-normative-language-in-informative, mos-informative-say-so)
 - **examples-are-non-normative**: An example MUST NOT state a requirement (claim: iso-examples-no-requirements)
-- **notes-and-figures-non-normative**: A note or a figure SHOULD NOT be normative (claim: mos-examples-informative)
+- **notes-and-figures-non-normative**: A guideline SHOULD NOT make any example, diagram, figure or note normative (claim: mos-examples-informative)
 
 ### Requirement style
 
@@ -118,7 +118,7 @@
 
 ### Writing each rule
 
-- **one-requirement-per-rule**: Each rule SHOULD state one requirement (claims: nasa-one-thought, nasa-single-shall)
+- **one-requirement-per-rule**: A rule SHOULD express only one thought, so each rule states one requirement (claims: nasa-one-thought, nasa-single-shall)
 - **rule-specific-and-unambiguous**: Each rule SHOULD be specific and unambiguous (claims: agree-specific-unambiguous, nasa-clear-unambiguous)
 - **rules-are-verifiable**: Each rule SHOULD be worded so that keeping it can be objectively verified (claims: iso-requirements-verifiable, nasa-verifiable-by-four-methods, iom-compliance-evaluable)
 - **no-subjective-terms**: A rule SHOULD NOT use a subjective or unverifiable term such as "adequate", "sufficient" or "user-friendly" (claims: iso-no-subjective-phrases, nasa-unverifiable-terms)
@@ -138,8 +138,8 @@
 - **gf-rule-cites-research**: Each rule SHOULD link explicitly to the research claims that support it (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
 - **gf-research-folder**: A guideline SHOULD keep the research it was written from in the layout the team sets in `research-record-layout` (claims: agree-explicit-evidence-link, iom-evidence-and-gaps)
 - **conv-rationale-to-references**: A rule's reasons and background SHOULD be kept out of the rule's own statement and placed in the rationale and references parts (claims: diataxis-explanation-bounded, nasa-one-thought)
-- **conv-one-source-per-topic**: A topic SHOULD be written once, in one guideline (claims: iso-avoid-duplication, w3c-reuse-not-rewrite)
-- **link-instead-of-repeating**: A guideline SHOULD refer to a requirement or concept another document defines by linking to it rather than restating it (claims: iso-by-reference, diataxis-reference-links-out, w3c-reuse-not-rewrite)
+- **conv-one-source-per-topic**: A guideline SHOULD NOT duplicate what existing documentation already says, so a topic is written once, in one guideline (claims: iso-avoid-duplication, w3c-reuse-not-rewrite)
+- **link-instead-of-repeating**: A guideline SHOULD link to material held in another document rather than contain it, referring to a requirement or concept another document defines by linking to it rather than restating it (claims: iso-by-reference, diataxis-reference-links-out, w3c-reuse-not-rewrite)
 - **references-marked-normative-or-informative**: The references part MUST mark each reference as normative or informative (claim: rfc7322-references-marked)
 
 ### Change history
@@ -149,8 +149,8 @@
 - **change-history-explains-changes**: Each change history entry SHOULD state the noteworthy changes from the previous version (claims: w3c-process-document-new-features, w3c-process-document-substantive-changes, iso-foreword-significant-changes, kac-entry-documents-noteworthy-difference)
 - **change-history-dates-each-version**: Each change history entry SHOULD show its version's release date (claim: kac-release-date)
 - **change-history-newest-first**: The change history SHOULD list the latest version first (claim: kac-latest-first)
-- **change-history-not-commit-log**: The change history SHOULD NOT be a log of commits (claim: kac-not-commit-log)
-- **released-versions-immutable**: The content of a released version MUST NOT be modified (claim: semver-released-immutable)
+- **change-history-not-commit-log**: A change history entry SHOULD NOT be a commit-log diff, so the change history is never a log of commits (claim: kac-not-commit-log)
+- **released-versions-immutable**: Once a version of a guideline is released, its contents MUST NOT be modified (claim: semver-released-immutable)
 
 ## Slots
 
@@ -163,18 +163,18 @@
 This part is informative: it describes one way to keep the rules above.
 
 - **Start from the meta.** Fill in the fields the team's `required-meta-fields` setting lists. In this cookbook the setting is the field list in `guide/introduction/conventions.md`, and `cookr validate` checks it.
-- **Give the title once, then the summary.** Set the title in the meta `title` and write no H1 of your own in any part file, put the summary directly under the title, and open it with the action a reader takes. The source folder then keeps `single-h1`; the doc form that `cookr compile` writes does not, because it carries both the meta `title` and an H1, this guideline's own doc included. That is a constraint of this cookbook's tooling, not of the rule: the compiler writes that H1 and the `/lint-artifact` frontmatter check FM-11 requires it to match the title, and the team settles the conflict in its tooling.
-- **Say what conforming means, then what is covered.** One paragraph names the normative part and how its keywords are read; another states the scope as plain description and links the guidelines that own neighbouring concerns.
-- **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. After `cookr convert`, `cookr roles set` gives each part its role; the intro and the history carry none.
+- **Write the H1 and the summary next.** Copy the frontmatter `title` into the H1 word for word, then write the summary statement directly under it: the action a reader takes, first, in a paragraph that stands without the rest of the doc. In this cookbook the intro part carries an H1 that matches the meta `title`: the source format puts the H1 in the intro part, and the `/lint-artifact` frontmatter check FM-11 checks that it matches. So neither the source folder nor the compiled doc keeps `single-h1`, this guideline included, and that is the stated reason this cookbook does not keep the rule, which its should strength allows. A guideline written outside this tooling keeps `single-h1` by giving its title once, as the meta `title` or as an H1 on its first line.
+- **Say what conforming means, and what the guideline covers.** After the summary, one paragraph names the normative part and how its keywords are read; another states the scope as a plain description, leaving every requirement to the rules. The scope paragraph also links the guidelines that own neighbouring concerns.
+- **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. `cookr roles set` gives each a role after `cookr convert`; the intro and the history carry none.
 - **Open each informative part with a label.** A first sentence such as "This part is informative" does it, and the rest of the part then avoids requirement keywords.
 - **Group a long rules part.** H3 headings inside `## Rules` keep each list short enough to scan, and every rule stays a bullet of that one part.
-- **Write one rule to a bullet.** Give it a kebab-case name, state one requirement as subject, keyword and action, and put the reasons in the rationale part.
+- **Write one rule to a bullet.** Name it in kebab-case, state one requirement with one RFC 2119 keyword in uppercase, and end it with its citation. Write the requirement as subject, keyword and action, and put the reasons in the rationale part.
 - **Read the strength from the evidence.** The rule takes the strength of the weakest claim it cites, as [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d) describes.
 - **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record.
 - **Leave unfixed values to a slot.** When no source fixes a value, add a `## Slots` item, `` - `kebab-name`: what it is and what values it takes ``, and let the rule name the slot in backticks. `cookr roles check` reports a slot no rule names.
 - **Write the build bar from the rules.** In this cookbook the build bar restates each named rule as one line, `` - `rule-name`: … ``.
-- **Keep names once they ship.** Link to a rule by its name, and when a rule is retired, keep it with a deprecation note.
-- **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules, citations not at the end, and slots no rule names; `cookr validate` checks the meta, links, research and the index.
+- **Keep names once they ship.** A rule's name is how other docs and reviews link to it; a rename comes only with a new version, and rules are never numbered by position. Link to a rule by its name, and when a rule is retired, keep it with a deprecation note.
+- **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules and citations not at the end, and `cookr validate` checks the frontmatter, links, research and the index. `cookr roles check` also reports a slot no rule names.
 - **Record each version.** `cookr bump <folder> --summary "..."` writes the version, the `modified` date and a change history entry in the layout of the team's `change-history-format` setting.
 
 ## Examples
@@ -218,7 +218,7 @@
 - **index-foreign-keys**: Every foreign-key column MUST have an index (claim: fk-index-postgres), on every table.
 ```
 
-One team's `change-history-format` setting, a table, newest first:
+One team's `change-history-format` setting, a table, newest first, where each version is one change history row:
 
 ```markdown
 | Version | Date | Author | Summary |
@@ -234,11 +234,12 @@
 - Meta that leaves out a field the team's `required-meta-fields` setting lists, or holds one it refuses.
 - More than one top-level heading, a front-matter `title` counted as one.
 - A skipped heading level.
-- A part missing from the shared layout, or a structure no tool checks.
+- A part missing from the shared layout.
+- Structure checked only by eye, where a schema, linter or `cookr` check could check it.
 
 ### Opening
 
-- No summary under the title, or one that leans on the rest of the doc or buries what matters most.
+- A summary that is not directly under the H1, that needs the body to make sense, or that buries the most important information.
 - No conformance statement, no scope statement, or a scope statement that is not at the start.
 - A requirement, permission or recommendation inside the scope statement, or a scope written as anything but plain statements of fact.
 
@@ -252,9 +253,11 @@
 
 ### Rules
 
-- Requirements written in mixed styles, or a rule hard to pick out from the text around it.
+- Requirements in no consistent style, guidance as unbroken prose, list items of mixed structure, overlong lists, or key rules that are hard to find.
+- A bullet in a `rules` part that has no kebab-case name, states no RFC 2119 keyword, or shares its name with another rule.
 - A requirement keyword where nothing is actually required, or one that imposes a method.
-- A rule with two requirements, a vague or subjective term, no way to check it, or no stated circumstance where its subject leaves one open.
+- A rule that states more than one requirement, is vague or ambiguous, cannot be checked, does not state precisely the action it requires, or does not say when it applies.
+- A rule that uses a subjective term.
 - A rule with no name, a name used twice, a name changed between versions, or a reference to a rule by its position.
 - A retired rule removed without a deprecation note.
 - A rule with no citation, or a cited id not in the research record.
@@ -265,7 +268,7 @@
 - A topic written a second time, or a concept restated instead of linked.
 - A reference not marked normative or informative.
 - A change history not in the layout of the team's `change-history-format` setting, a version with no entry, an entry with no date or no account of what changed, entries oldest first, or a list of commits.
-- A released version whose content was edited in place.
+- A rule renamed or numbered by position, or a released version's content changed, without a new version.
 
 ## A complete review must establish
 
@@ -287,8 +290,8 @@
 
 ### Summary, conformance and scope
 
-- `gf-summary-statement`: a summary of purpose and contents sits directly under the title.
-- `summary-complete-in-itself`: the summary is succinct and reads on its own.
+- `gf-summary-statement`: a summary statement appears immediately after the H1. It sits directly under the title, ahead of the body, and gives the guideline's purpose and contents.
+- `summary-complete-in-itself`: the summary is a concise overview that stands without the body.
 - `summary-leads-with-most-important`: the summary opens with what matters most.
 - `conformance-statement`: a conformance statement says what following the guideline requires.
 - `guideline-defines-scope`: the guideline states its scope.
@@ -298,13 +301,13 @@
 
 ### Parts, slots and labels
 
-- `gf-roled-parts`: every part but the intro and the change history carries one listed role, `slots` included where values are left to the team.
+- `gf-roled-parts`: each part is labelled with the form of documentation it holds. Every part but the intro and the change history carries one listed role, `slots` included where values are left to the team.
 - `declare-values-left-to-implementer`: every value left to the team is one named item of `## Slots` saying what it is and how it is stated, and its rule names the slot instead of fixing a value.
 - `range-for-left-values`: each slot gives its permitted range or set of values where one can be given.
 - `informative-part-says-so`: each informative part says so in its first sentence.
 - `informative-text-not-normative-sounding`: no informative part reads as a requirement.
 - `examples-are-non-normative`: no example states a requirement.
-- `notes-and-figures-non-normative`: no note or figure is normative.
+- `notes-and-figures-non-normative`: no example, diagram, figure or note is made normative.
 
 ### Requirement style
 
@@ -333,7 +336,7 @@
 ### Names
 
 - `gf-named-rules`: each rule has a unique, readable name.
-- `stable-rule-identifiers`: no rule's name changed from the previous version.
+- `stable-rule-identifiers`: rule names are unchanged across revisions.
 - `no-positional-rule-identifiers`: no rule is identified by its position.
 - `retired-rule-marked-not-dropped`: each retired rule is kept and marked deprecated.
 
@@ -354,7 +357,7 @@
 - `change-history-dates-each-version`: each entry shows its release date.
 - `change-history-newest-first`: the latest version comes first.
 - `change-history-not-commit-log`: no entry is a list of commits.
-- `released-versions-immutable`: no released version's content was edited.
+- `released-versions-immutable`: no released version's contents were modified.
 
 ## Rationale
 
@@ -369,7 +372,7 @@
 ### Summary, conformance and scope
 
 - **The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, in a required position, complete in itself because it is read in isolation; ISO makes the scope mandatory and succinct enough to serve as an abstract; Microsoft's style guide leads with what matters most.
-- **Readers are told what conforming means and what is covered.** The W3C QA Framework requires a conformance clause and a scope, and ISO makes the scope mandatory. ISO's directives bar requirements, permissions and recommendations from the scope, which is why that rule is a MUST NOT. The W3C's techniques for the scope, placing it at the start and writing it as statements of fact, are suggestions, so those rules stand at SHOULD.
+- **A reader is told what conforming means and what is covered.** The W3C QA Framework describes a conformance clause as a high-level description of what is required of implementations, asks a specification to define its scope, and keeps requirements out of the scope section. It requires a conformance clause and a scope, and ISO makes the scope mandatory. ISO's directives bar requirements, permissions and recommendations from the scope, which is why that rule is a MUST NOT. The W3C's techniques for the scope, placing it at the start and writing it as statements of fact, are suggestions, so those rules stand at SHOULD.
 
 ### Parts, slots and labels
 
@@ -380,15 +383,17 @@
 
 ### Requirement style and lists
 
-- **One style, easy to spot.** The W3C requires one consistent style for conformance requirements, and advises keeping it throughout so readers can tell requirements from the rest; AGREE II rates whether key recommendations are easy to identify. A consistent style and an easy-to-find rule are one practice, and the advisory and rating sources set its strength at SHOULD.
+- **Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart. It advises keeping that style throughout so readers can tell requirements from the rest. Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify. A consistent style and an easy-to-find rule are one practice, and the advisory and rating sources set its strength at SHOULD.
 - **Keywords help but are not the only style.** RFC 8174 says normative text does not require the RFC 2119 keywords, which are used for clarity, and the W3C lists them as one style among several that makes requirements easy to spot. That evidence supports the keywords as a recommendation, not an obligation.
-- **Keywords are used with care.** RFC 2119 limits its imperatives to where they are actually required and forbids using them to impose a method. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
-- **Lists are scannable.** Microsoft organises text into discrete components, both Microsoft and Google keep list items parallel, and Microsoft keeps lists to two to seven items where possible, while Google never uses a list of one.
+- **Keywords are a tool, not decoration.** RFC 2119 asks that its imperatives be used with care and sparingly, only where required for interoperation or to limit harm, and never to impose a method that is not required. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
+- **Lists are scannable.** Microsoft's style guide organises text into discrete components to support scanning, Google's gives every item of a list the same structure where it can, and Microsoft keeps a list to between two and, if possible, seven items. Google never uses a list of one.
 
 ### Writing each rule
 
 - **One clear, verifiable thought.** NASA's checklist asks for one thought per statement and a single "shall", clear and unambiguous wording, and requirements that can be shown by test, demonstration, inspection or analysis, free of terms such as adequate and user-friendly. ISO requires requirements to be objectively verifiable and bars subjective phrases, the IOM asks that compliance can be evaluated, and AGREE II rates specific, unambiguous recommendations.
+- **A rule is worded so compliance can be judged, and says what it asks and when.** NASA's checklist asks whether the system can be tested, demonstrated, inspected or analysed against each requirement; the IOM's standard for trustworthy guidelines asks that strong recommendations be worded so compliance can be evaluated, in a standardized form that states precisely the action and the circumstances in which it applies; and the W3C QA Framework describes test assertions as measurable or testable statements.
 - **Test assertions find gaps.** The W3C counts writing test assertions as good practice, since they uncover inconsistencies, ambiguities, gaps and untestable statements.
+- **Each rule carries its reasons and its evidence, kept apart from it.** NASA's checklist asks that each requirement be accompanied by an intelligible rationale with its assumptions; the IOM asks for a summary of the relevant evidence and its gaps for each recommendation, and AGREE II appraises a guideline on the explicit link from its recommendations to their evidence.
 - **Each rule has its reasons.** NASA asks for an intelligible rationale, assumptions included, captured with each requirement, and the IOM asks for the reasoning behind each recommendation and a summary of its evidence and gaps. Diátaxis warns that explanation absorbs instruction, and NASA flags a paragraph that mixes requirement and rationale, so the reasons sit in this part rather than in the rule.
 
 ### Names
@@ -399,7 +404,7 @@
 
 - **Each rule links to its evidence.** AGREE II rates an explicit link between recommendations and their evidence, and the IOM asks for a summary of the evidence and its gaps; both are quality criteria, so the rule stands at SHOULD. Where that evidence is kept is not fixed by any source, so it is the `research-record-layout` slot.
 - **One home per topic.** ISO asks documents to avoid duplication and to invoke a requirement by reference, the W3C reuses what other documents define, and Diátaxis has reference material link out to other forms. RFC 7322 requires each reference to be marked normative or informative.
-- **Each version is recorded and then left alone.** The W3C Process requires new features and substantive changes to be documented, and ISO's Foreword states the significant changes from the previous edition. Keep a Changelog gives every version an entry, newest first, with its release date, documenting the noteworthy difference rather than a commit log. No source fixes the layout, so it is the `change-history-format` slot. SemVer forbids changing a released version.
+- **Versions are fixed once released, and each is recorded.** Semantic Versioning forbids modifying a released version's contents. The W3C Process requires new features and substantive changes to be documented publicly, and ISO's Foreword states the significant changes from the previous edition. Keep a Changelog has an entry for every version, the latest first, with each release's date displayed, and calls commit-log diffs a bad changelog because they are full of noise. No source fixes the layout, so it is the `change-history-format` slot.
 
 ## References
 
