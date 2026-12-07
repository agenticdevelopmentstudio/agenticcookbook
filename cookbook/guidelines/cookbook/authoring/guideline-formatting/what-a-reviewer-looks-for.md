
### Layout

- Meta that leaves out a field the team's `required-meta-fields` setting lists, or holds one it refuses.
- More than one top-level heading, a front-matter `title` counted as one.
- A skipped heading level.
- A part missing from the shared layout.
- Structure checked only by eye, where a schema, linter or `cookr` check could check it.

### Opening

- A summary that is not directly under the H1, that needs the body to make sense, or that buries the most important information.
- No conformance statement, no scope statement, or a scope statement that is not at the start.
- A requirement, permission or recommendation inside the scope statement, or a scope written as anything but plain statements of fact.

### Parts and slots

- A part with no role, or with a role outside the list, other than the intro and the change history.
- A value the guideline leaves to the team that is fixed in a rule, left unstated, or missing from `## Slots`.
- A value left to the team declared outside `## Slots`, or a slot with no identifier, no description, no permitted range where one could be given, or no rule naming it.
- An informative part that does not say so in its first sentence, or that reads as a requirement.
- An example that states a requirement, or a note or figure made normative.

### Rules

- Requirements in no consistent style, guidance as unbroken prose, list items of mixed structure, overlong lists, or key rules that are hard to find.
- A bullet in a `rules` part that has no kebab-case name, states no RFC 2119 keyword, or shares its name with another rule.
- A requirement keyword where nothing is actually required, or one that imposes a method.
- A rule that states more than one requirement, is vague or ambiguous, cannot be checked, does not state precisely the action it requires, or does not say when it applies.
- A rule that uses a subjective term.
- A rule with no name, a name used twice, a name changed between versions, or a reference to a rule by its position.
- A retired rule removed without a deprecation note.
- A rule with no citation, or a cited id not in the research record.
- A rule's reasons written into the rule instead of the rationale part.

### Sources and history

- A topic written a second time, or a concept restated instead of linked.
- A reference not marked normative or informative.
- A change history not in the layout of the team's `change-history-format` setting, a version with no entry, an entry with no date or no account of what changed, entries oldest first, or a list of commits.
- A rule renamed or numbered by position, or a released version's content changed, without a new version.

