--- draft-2.md
+++ draft.md
@@ -65,9 +65,9 @@
 
 # Guideline Formatting
 
-A cookbook guideline opens with its title and a summary that stands alone, says what conforming to it means and what it covers, gives each of its parts one role, declares in a `## Slots` part the values it leaves to the team, states each requirement as one named rule that cites the research it stands on, labels what is informative, and records every version in a change history.
-
-A guideline conforms to this one when it keeps every MUST rule in `## Rules` and keeps each SHOULD rule or records why it does not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. Only `## Rules` is normative. `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.
+A cookbook guideline opens with its title and a summary that stands alone, says what conforming to it means and what it covers, gives each of its parts one role, declares in a `## Slots` part the values it leaves to the team, states each requirement as one named rule with an RFC 2119 keyword that ends by citing the research claims it stands on, labels what is informative, and records every version in a change history.
+
+A guideline conforms to this one when it keeps every MUST rule in `## Rules` and keeps each recommended SHOULD rule or records why it does not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. Only `## Rules` is normative. `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.
 
 This guideline covers how a guideline artifact in this cookbook is laid out: its meta, headings, summary, conformance and scope statements, parts and their roles, slots, named rules and their research citations, normative and informative labels, references and change history. The meaning of each requirement keyword belongs to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad), the trigger vocabulary to [adc.guideline.cookbook.authoring.activity-triggers](cookbook:1b7b83f9-3b8a-46f7-81b7-9a55291a23a2), the shape of a research record to [adc.guideline.researching.evidence.research-results-document](cookbook:2795e06d-b081-43ac-97d9-20ff3d0a93b1), and who owns a rule and what earns its strength to [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d). What cookr itself checks, such as the `type`, `domain` and `triggers` fields and the skills a roled guideline compiles to, is described in `guide/introduction/conventions.md`.
 
@@ -104,7 +104,8 @@
 
 ### Requirement style
 
-- **gf-structured-guidance**: A guideline SHOULD make its key rules and every other requirement easy to identify by writing them in one consistent style kept throughout that tells them apart from the rest of its text (claims: w3c-consistent-requirement-style, w3c-differentiate-requirements, w3c-stick-to-style, agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
+- **consistent-requirement-style**: A guideline MUST write its requirements in one consistent style and explain how a reader tells them apart from the rest of its text (claim: w3c-consistent-requirement-style)
+- **gf-structured-guidance**: A guideline SHOULD make its key rules easy to identify by keeping the style of its requirements the same throughout (claims: w3c-stick-to-style, w3c-differentiate-requirements, agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
 - **gf-rfc-keywords**: A rule SHOULD state its requirement level with an RFC 2119 keyword (claims: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity)
 - **normative-keywords-only-where-required**: A requirement keyword MUST be used only where the guideline actually requires what it states (claim: rfc2119-sparingly)
 - **keywords-impose-no-method**: A rule MUST NOT use a normative keyword to impose a particular method where that method is not required (claim: rfc2119-no-method)
@@ -165,18 +166,19 @@
 - **Start from the frontmatter.** Fill every required field the team's `required-meta-fields` setting lists, and give a new artifact a new UUID as its `id`. In this cookbook the setting is the field list in `guide/introduction/conventions.md`, which sets `type: guideline` and leaves `domain` out, and `cookr validate` checks it. Leave `approved-by` and `approved-date` as `""` until approval stamps them.
 - **Give the title once, then the summary.** Give the guideline its title once, as the frontmatter `title` or as an H1 on the file's first line, never both, since a frontmatter `title` already counts as the top-level heading; that keeps `single-h1`. Then write the summary statement directly under the title: the action a reader takes, first, in a paragraph that stands without the rest of the doc.
 - **Say what conforming means, and what the guideline covers.** After the summary, one paragraph names the normative part and how its keywords are read; another states the scope as a plain description, leaving every requirement to the rules. The scope paragraph also links the guidelines that own neighbouring concerns.
-- **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. `cookr roles set` gives each a role after `cookr convert`; the intro and the history carry none.
+- **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. `cookr roles set` gives each a role after `cookr convert`; the intro and the history carry none. In this cookbook the intro, which holds the summary statement, goes to every skill compiled from the guideline, the history to none, and the rationale and references, the why and the sources, to each skill's references rather than its body; `guide/introduction/conventions.md` lists the skill each other role goes to.
 - **Open each informative part with a label.** A first sentence such as "This part is informative" does it, and the rest of the part then avoids requirement keywords.
 - **Group a long rules part.** H3 headings inside `## Rules` keep each list short enough to scan, and every rule stays a bullet of that one part.
 - **Write one rule to a bullet.** Name it in kebab-case, state one requirement with one RFC 2119 keyword in uppercase, and end it with its citation. Write the requirement as subject, keyword and action. A rule's subject usually says where it applies; an `**Applies when:**` line says so when the subject alone does not. The why goes in the rationale part, not in the rule's bullet.
 - **Indent what continues a rule.** A rule that needs a second paragraph, a table or a code block indents those lines under its bullet, so they stay part of it, and the citation still ends the last line.
 - **Read the strength from the evidence.** The rule takes the strength of the weakest claim it cites, as [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d) describes.
-- **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record.
+- **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record. In this cookbook that record is `research/research.json`, and every id a rule cites is named by some verdict there, which `cookr validate` checks.
 - **Leave unfixed values to a slot.** When no source fixes a value, add a `## Slots` item, `` - `kebab-name`: what it is and what values it takes ``, and let the rule name the slot in backticks. `cookr roles check` reports a slot no rule names.
-- **Write the build bar from the rules.** In this cookbook the build bar restates each named rule as one line, `` - `rule-name`: … ``.
+- **Write the build bar from the rules.** In this cookbook the build bar, what a complete build must establish, has exactly one line per named rule and no other line naming anything else: each line, `` - `rule-name`: … ``, restates its rule. `cookr roles check` reports a rule with no line and a line that names no rule.
 - **Keep names once they ship.** A rule's name is how other docs and reviews link to it, so it stays the same from one version to the next, a rename comes only with a new version, and a rule is not numbered by position. Link to a rule by its name. When a name has to change, `cookr roles rename` keeps the old name as an alias so links to it still resolve, and when a rule is retired, keep it with a deprecation note.
 - **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules and citations not at the end, and `cookr validate` checks the frontmatter, links, research and the index. `cookr roles check` also reports a slot no rule names.
-- **Record each version.** `cookr bump <folder> --summary "..."` writes the version, the `modified` date and a change history entry in the layout of the team's `change-history-format` setting.
+- **Record each version.** `cookr bump <folder> --summary "..."` writes the version and the `modified` date, and adds a change history entry, in the layout of the team's `change-history-format` setting, dated, with a summary a reader can follow.
+- **Keep the research in the folder.** In this cookbook the `research-record-layout` setting is the `research/` folder `guide/introduction/conventions.md` describes, `research/research.json` and `research/research.md` in their documented shape, with every claim a rule cites named by a verdict. Every guideline keeps the research it was written from there, always, unless `cookbook/research-exempt.json` lists it as a topic written before research-first whose research is still to come.
 
 ## Examples
 
@@ -250,10 +252,12 @@
 - A value left to the team declared outside `## Slots`, or a slot with no identifier, no description, no permitted range where one could be given, or no rule naming it.
 - An informative part that does not say so at its start, in its first sentence, or that reads as a requirement; a reference not marked normative or informative.
 - An example that states a requirement, or a note or figure made normative.
+- A build bar that misses the line for a rule, has two lines for one rule, or has a line naming something that is not a rule.
 
 ### Rule style
 
 - Requirements in no consistent style, guidance as unbroken prose, list items of mixed structure, overlong lists, or key rules that are hard to find.
+- Requirements whose style is not explained, so a reader cannot tell them apart from the rest of the text.
 - A rule whose level is not stated with an RFC 2119 keyword.
 - A requirement keyword where nothing is actually required, or one that imposes a method.
 - A rule that states more than one requirement, is vague or ambiguous, cannot be checked, does not state precisely the action it requires, or does not say when it applies.
@@ -264,7 +268,7 @@
 - A rule with no test assertion, or with no rationale giving its reasoning, assumptions, evidence and gaps.
 - A rule with no name, a name used twice, a name changed between versions, or a reference to a rule by its position.
 - A retired rule removed without a deprecation note.
-- A rule with no citation, or a cited id not in the research record.
+- A rule with no citation, a citation before its end, a cited id that is no claim in the research record, or a cited claim that no verdict names.
 - A rule's reasons written into the rule instead of the rationale part.
 
 ### Sources and history
@@ -276,7 +280,7 @@
 
 ## A complete review must establish
 
-- Every MUST rule is kept, with no exception: `gf-summary-statement`, `conformance-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `examples-are-non-normative`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`
+- Every MUST rule is kept, with no exception: `gf-summary-statement`, `consistent-requirement-style`, `conformance-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `examples-are-non-normative`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`
 - Every SHOULD rule was checked, and is kept or the review says why not: `gf-frontmatter-complete`, `single-h1`, `no-skipped-heading-levels`, `consistent-reference-layout`, `check-guidelines-automatically`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `scope-at-beginning`, `scope-states-facts`, `gf-roled-parts`, `declare-values-left-to-implementer`, `range-for-left-values`, `informative-part-says-so`, `informative-text-not-normative-sounding`, `notes-and-figures-non-normative`, `gf-structured-guidance`, `gf-rfc-keywords`, `rule-in-standardized-form`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `no-subjective-terms`, `test-assertion-per-rule`, `rule-states-when-it-applies`, `rule-has-rationale`, `gf-named-rules`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `retired-rule-marked-not-dropped`, `gf-rule-cites-research`, `gf-research-folder`, `conv-rationale-to-references`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `gf-change-history`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`
 - Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.
 
@@ -315,7 +319,8 @@
 
 ### Requirement style
 
-- `gf-structured-guidance`: every requirement is written in one style that sets it apart, so each rule is easy to pick out.
+- `consistent-requirement-style`: every requirement is written in one consistent style that sets it apart, and the guideline says how a reader tells requirements from the rest of its text.
+- `gf-structured-guidance`: the requirement style stays the same throughout, so each key rule is easy to pick out.
 - `gf-rfc-keywords`: each rule states its level with an RFC 2119 keyword.
 - `normative-keywords-only-where-required`: each keyword is used only where an obligation is required.
 - `keywords-impose-no-method`: no keyword imposes a method that is not required.
@@ -375,7 +380,7 @@
 
 ### Summary, conformance and scope
 
-- **The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, in a required position, complete in itself because it is read in isolation; ISO makes the scope mandatory and succinct enough to serve as an abstract; Microsoft's style guide leads with what matters most.
+- **The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, in a required position, complete in itself because it is read in isolation; ISO makes the scope mandatory and succinct enough to serve as an abstract; Microsoft's style guide leads with what matters most, placing important words near the beginning so they are easy to spot.
 - **A reader is told what conforming means and what is covered.** The W3C QA Framework describes a conformance clause as a high-level description of what is required of implementations, asks a specification to define its scope, and keeps requirements out of the scope section. It requires a conformance clause and a scope, and ISO makes the scope mandatory. ISO's directives bar requirements, permissions and recommendations from the scope, which is why that rule is a MUST NOT. The W3C's techniques for the scope, placing it at the start and writing it as statements of fact, are suggestions, so those rules stand at SHOULD.
 
 ### Parts, slots and labels
@@ -387,7 +392,7 @@
 
 ### Requirement style and lists
 
-- **Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart. It advises keeping that style throughout so readers can tell requirements from the rest. Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify. A consistent style and an easy-to-find rule are one practice, and the advisory and rating sources set its strength at SHOULD.
+- **Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart. It advises keeping that style throughout so readers can tell requirements from the rest. Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify. The consistent, explained style is the framework's requirement, so that rule is a MUST; keeping the style throughout is advice and an easy-to-find key rule is a rating item, so the rule that asks for both stands at SHOULD.
 - **Keywords help but are not the only style.** RFC 8174 says normative text does not require the RFC 2119 keywords, which are used for clarity, and the W3C lists them as one style among several that makes requirements easy to spot. That evidence supports the keywords as a recommendation, not an obligation.
 - **Keywords are a tool, not decoration.** RFC 2119 asks that its imperatives be used with care and sparingly, only where required for interoperation or to limit harm, and never to impose a method that is not required. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
 - **Lists are scannable.** Microsoft's style guide organises text into discrete components to support scanning, Google's gives every item of a list the same structure where it can, and Microsoft keeps a list to between two and, if possible, seven items. Google never uses a list of one.
