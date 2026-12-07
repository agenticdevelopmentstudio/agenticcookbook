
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
- A build bar that misses the line for a rule, has two lines for one rule, or has a line naming something that is not a rule.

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
- A rule with no citation, a citation before its end, a cited id that is no claim in the research record, or a cited claim that no verdict names.
- A rule's reasons written into the rule instead of the rationale part.

### Sources and history

- A topic written a second time.
- Text that repeats what another document already says instead of linking to it.
- A change history not in the layout of the team's `change-history-format` setting, such as one in the wrong section or missing a column, a version with no entry or no dated entry, an entry that does not explain its changes, entries oldest-first, or a commit-log dump.
- A released version's content changed without a new version.

