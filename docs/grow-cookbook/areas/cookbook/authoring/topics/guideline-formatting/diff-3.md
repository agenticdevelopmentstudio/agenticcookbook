--- draft-2.md
+++ draft.md
@@ -163,7 +163,7 @@
 This part is informative: it describes one way to keep the rules above.
 
 - **Start from the meta.** Fill in the fields the team's `required-meta-fields` setting lists. In this cookbook the setting is the field list in `guide/introduction/conventions.md`, and `cookr validate` checks it.
-- **Give the title once, then the summary.** Set the title in the meta `title` and write no H1 of your own in any part file, put the summary directly under the title, and open it with the action a reader takes.
+- **Give the title once, then the summary.** Set the title in the meta `title` and write no H1 of your own in any part file, put the summary directly under the title, and open it with the action a reader takes. The source folder then keeps `single-h1`; the doc form that `cookr compile` writes does not, because it carries both the meta `title` and an H1, this guideline's own doc included. That is a constraint of this cookbook's tooling, not of the rule: the compiler writes that H1 and the `/lint-artifact` frontmatter check FM-11 requires it to match the title, and the team settles the conflict in its tooling.
 - **Say what conforming means, then what is covered.** One paragraph names the normative part and how its keywords are read; another states the scope as plain description and links the guidelines that own neighbouring concerns.
 - **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. After `cookr convert`, `cookr roles set` gives each part its role; the intro and the history carry none.
 - **Open each informative part with a label.** A first sentence such as "This part is informative" does it, and the rest of the part then avoids requirement keywords.
