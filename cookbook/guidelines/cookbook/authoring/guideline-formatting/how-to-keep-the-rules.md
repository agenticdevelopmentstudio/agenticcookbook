
This part is informative: it describes one way to keep the rules above.

- **Start from the meta.** Fill in the fields the team's `required-meta-fields` setting lists. In this cookbook the setting is the field list in `guide/introduction/conventions.md`, and `cookr validate` checks it.
- **Give the title once, then the summary.** Set the title in the meta `title` and write no H1 of your own in any part file, put the summary directly under the title, and open it with the action a reader takes. The source folder then keeps `single-h1`; the doc form that `cookr compile` writes does not, because it carries both the meta `title` and an H1, this guideline's own doc included. That is a constraint of this cookbook's tooling, not of the rule: the compiler writes that H1 and the `/lint-artifact` frontmatter check FM-11 requires it to match the title, and the team settles the conflict in its tooling.
- **Say what conforming means, then what is covered.** One paragraph names the normative part and how its keywords are read; another states the scope as plain description and links the guidelines that own neighbouring concerns.
- **Lay out the parts in order.** Use `## Rules`, `## Slots` when the guideline leaves a value to the team, `## How to keep the rules`, `## Examples`, `## What a reviewer looks for`, `## A complete review must establish`, `## A build must establish`, `## Rationale`, `## References` and `## Change History`. After `cookr convert`, `cookr roles set` gives each part its role; the intro and the history carry none.
- **Open each informative part with a label.** A first sentence such as "This part is informative" does it, and the rest of the part then avoids requirement keywords.
- **Group a long rules part.** H3 headings inside `## Rules` keep each list short enough to scan, and every rule stays a bullet of that one part.
- **Write one rule to a bullet.** Give it a kebab-case name, state one requirement as subject, keyword and action, and put the reasons in the rationale part.
- **Read the strength from the evidence.** The rule takes the strength of the weakest claim it cites, as [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d) describes.
- **Cite at the end.** End the bullet with `(claim: <id>)` or `(claims: <id>, <id>)`, with nothing after it, not even a full stop. Each id is a claim in the folder's research record.
- **Leave unfixed values to a slot.** When no source fixes a value, add a `## Slots` item, `` - `kebab-name`: what it is and what values it takes ``, and let the rule name the slot in backticks. `cookr roles check` reports a slot no rule names.
- **Write the build bar from the rules.** In this cookbook the build bar restates each named rule as one line, `` - `rule-name`: … ``.
- **Keep names once they ship.** Link to a rule by its name, and when a rule is retired, keep it with a deprecation note.
- **Let the tools check it.** `cookr roles check <folder>` reports unnamed, duplicate and uncited rules, citations not at the end, and slots no rule names; `cookr validate` checks the meta, links, research and the index.
- **Record each version.** `cookr bump <folder> --summary "..."` writes the version, the `modified` date and a change history entry in the layout of the team's `change-history-format` setting.

