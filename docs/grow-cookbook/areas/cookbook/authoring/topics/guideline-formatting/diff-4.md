--- draft-3.md
+++ draft.md
@@ -105,7 +105,7 @@
 ### Requirement style
 
 - **consistent-requirement-style**: A guideline MUST write its requirements in one consistent style and explain how a reader tells them apart from the rest of its text (claim: w3c-consistent-requirement-style)
-- **gf-structured-guidance**: A guideline SHOULD make its key rules easy to identify by keeping the style of its requirements the same throughout (claims: w3c-stick-to-style, w3c-differentiate-requirements, agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
+- **gf-structured-guidance**: A guideline SHOULD make its key rules easy to identify (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)
 - **gf-rfc-keywords**: A rule SHOULD state its requirement level with an RFC 2119 keyword (claims: rfc8174-keywords-not-required, w3c-requirement-styles-vary, w3c-rfc-keywords-easy-to-spot, rfc8174-keywords-bring-clarity)
 - **normative-keywords-only-where-required**: A requirement keyword MUST be used only where the guideline actually requires what it states (claim: rfc2119-sparingly)
 - **keywords-impose-no-method**: A rule MUST NOT use a normative keyword to impose a particular method where that method is not required (claim: rfc2119-no-method)
@@ -172,9 +172,9 @@
 - **Write one rule to a bullet.** Name it in kebab-case, state one requirement with one RFC 2119 keyword in uppercase, and end it with its citation. Write the requirement as subject, keyword and action. A rule's subject usually says where it applies; an `**Applies when:**` line says so when the subject alone does not. The why goes in the rationale part, not in the rule's bullet.
 - **Indent what continues a rule.** A rule that needs a second paragraph, a table or a code block indents those lines under its bullet, so they stay part of it, and the citation still ends the last line.
 - **Read the strength from the evidence.** The rule takes the strength of the weakest claim it cites, as [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d) describes.
-- **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record. In this cookbook that record is `research/research.json`, and every id a rule cites is named by some verdict there, which `cookr validate` checks.
+- **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record. In this cookbook that record is `research/research.json`, and every id a rule cites is named by some verdict there, which `cookr validate` checks. Before you finish, look for a rule with no citation, a citation before its end, an id that is no claim in `research/research.json`, or a claim no verdict names; `cookr roles check` and `cookr validate` report them.
 - **Leave unfixed values to a slot.** When no source fixes a value, add a `## Slots` item, `` - `kebab-name`: what it is and what values it takes ``, and let the rule name the slot in backticks. `cookr roles check` reports a slot no rule names.
-- **Write the build bar from the rules.** In this cookbook the build bar, what a complete build must establish, has exactly one line per named rule and no other line naming anything else: each line, `` - `rule-name`: … ``, restates its rule. `cookr roles check` reports a rule with no line and a line that names no rule.
+- **Write the build bar from the rules.** In this cookbook the build bar, what a complete build must establish, has exactly one line per named rule and no other line naming anything else: each line, `` - `rule-name`: … ``, restates its rule. Then look for a build bar with a missing line for a rule, two lines for one rule, or a line naming something that is not a rule; `cookr roles check` reports a rule with no line and a line that names no rule.
 - **Keep names once they ship.** A rule's name is how other docs and reviews link to it, so it stays the same from one version to the next, a rename comes only with a new version, and a rule is not numbered by position. Link to a rule by its name. When a name has to change, `cookr roles rename` keeps the old name as an alias so links to it still resolve, and when a rule is retired, keep it with a deprecation note.
 - **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules and citations not at the end, and `cookr validate` checks the frontmatter, links, research and the index. `cookr roles check` also reports a slot no rule names.
 - **Record each version.** `cookr bump <folder> --summary "..."` writes the version and the `modified` date, and adds a change history entry, in the layout of the team's `change-history-format` setting, dated, with a summary a reader can follow.
@@ -252,7 +252,6 @@
 - A value left to the team declared outside `## Slots`, or a slot with no identifier, no description, no permitted range where one could be given, or no rule naming it.
 - An informative part that does not say so at its start, in its first sentence, or that reads as a requirement; a reference not marked normative or informative.
 - An example that states a requirement, or a note or figure made normative.
-- A build bar that misses the line for a rule, has two lines for one rule, or has a line naming something that is not a rule.
 
 ### Rule style
 
@@ -268,7 +267,7 @@
 - A rule with no test assertion, or with no rationale giving its reasoning, assumptions, evidence and gaps.
 - A rule with no name, a name used twice, a name changed between versions, or a reference to a rule by its position.
 - A retired rule removed without a deprecation note.
-- A rule with no citation, a citation before its end, a cited id that is no claim in the research record, or a cited claim that no verdict names.
+- A rule with no citation, a cited id that is no claim in the research record, or a cited claim that no verdict names.
 - A rule's reasons written into the rule instead of the rationale part.
 
 ### Sources and history
@@ -320,7 +319,7 @@
 ### Requirement style
 
 - `consistent-requirement-style`: every requirement is written in one consistent style that sets it apart, and the guideline says how a reader tells requirements from the rest of its text.
-- `gf-structured-guidance`: the requirement style stays the same throughout, so each key rule is easy to pick out.
+- `gf-structured-guidance`: each key rule is easy to pick out.
 - `gf-rfc-keywords`: each rule states its level with an RFC 2119 keyword.
 - `normative-keywords-only-where-required`: each keyword is used only where an obligation is required.
 - `keywords-impose-no-method`: no keyword imposes a method that is not required.
@@ -392,7 +391,7 @@
 
 ### Requirement style and lists
 
-- **Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart. It advises keeping that style throughout so readers can tell requirements from the rest. Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify. The consistent, explained style is the framework's requirement, so that rule is a MUST; keeping the style throughout is advice and an easy-to-find key rule is a rating item, so the rule that asks for both stands at SHOULD.
+- **Rules are told apart from everything else.** The W3C QA Framework requires conformance requirements in a consistent style, explained so a reader can tell them apart. Its reasons are that readers must be able to tell requirements from non-requirements to implement or review them, and that whatever style is chosen is stuck to. Diátaxis finds reference useful when it is consistent, and AGREE II appraises a guideline on whether its key recommendations are easy to identify. The consistent, explained style is the framework's requirement, so that rule is a MUST; an easy-to-find key rule is a rating item, so that rule stands at SHOULD.
 - **Keywords help but are not the only style.** RFC 8174 says normative text does not require the RFC 2119 keywords, which are used for clarity, and the W3C lists them as one style among several that makes requirements easy to spot. That evidence supports the keywords as a recommendation, not an obligation.
 - **Keywords are a tool, not decoration.** RFC 2119 asks that its imperatives be used with care and sparingly, only where required for interoperation or to limit harm, and never to impose a method that is not required. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
 - **Lists are scannable.** Microsoft's style guide organises text into discrete components to support scanning, Google's gives every item of a list the same structure where it can, and Microsoft keeps a list to between two and, if possible, seven items. Google never uses a list of one.
