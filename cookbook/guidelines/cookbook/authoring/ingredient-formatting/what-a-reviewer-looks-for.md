
### The file and its sections

- Frontmatter missing a field the team's `ingredient-required-fields` setting lists.
- An H1 that differs from the frontmatter `title`.
- Sections out of the order the team's `ingredient-section-order` setting gives, or under a heading the list does not use.
- A required section, such as Accessibility for a component with no user interface, dropped instead of kept with one line saying there is nothing to say.
- Requirement keywords in informative text, or informative text not labelled.

### Content

- A States section missing a state from the team's `component-state-rows` setting that the component takes.
- Platform Notes without an entry for each targeted platform.
- An Overview that does not say what the component is, when to use it, when not to use it, or how it helps users.
- Behavioral requirements without keywords, in mixed styles, or without names in the team's form.
- No statement of security and privacy considerations.
- Appearance contrast given for the default state only.
- An Accessibility section without role, name, state announcements, keyboard interaction or focus order, or with one target size for every platform.
- Test vectors without expected outcomes, without the requirement they check, or with no failed or inapplicable case.
- A deep link through a custom URL scheme where a universal link or App Link would serve.
- Analytics event names with dots, or, for Firebase or Google Analytics, longer than 40 characters.
- A feature flag without its default.
- A Change History with dates outside ISO 8601, oldest first, or a released version edited.

