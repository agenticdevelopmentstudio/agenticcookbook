
### The file and its sections

- An H1 that is not the same text as the frontmatter `title`.
- Frontmatter missing a field the team's `ingredient-required-fields` setting lists.
- Sections out of the prescribed order the team's `ingredient-section-order` setting gives, any present one not under its specified heading and level, or any left empty without a one-line "none" though none may be.
- A required section, such as Accessibility for a component with no user interface, dropped instead of kept with one line saying there is nothing to say.
- Requirement keywords in informative text, or informative text not labelled.

### Content

- An Overview that does not say what the component is, when to use it, when not to use it, or how it helps users.
- No statement of security and privacy considerations.
- States that leave out a state the component takes from the team's `component-state-rows` setting, or contrast that does not hold in each interactive state.
- Accessibility that does not give role, label, how state changes are announced, keyboard interaction, focus order and a target size per platform, not one value; and, for an infrastructure ingredient, no line saying that accessibility is out of scope.
- An ingredient that shows text without `## Accessibility Options` carrying its 200 percent text resizing.
- Behavioral requirements not in one style, or not each named in the team's form and carrying the RFC 2119 keyword of its level, and test vectors that do not pair an input with its expected outcome, do not name the requirements they test, or do not cover passed, failed and inapplicable.
- An ingredient that does not list its known assumptions, limitations, exceptions and known issues, or does not state what is out of its scope; an Edge Cases section that does not define how errors are handled.
- Platform specifics not taken from the platform: verified https deep links rather than a custom URL scheme, for an event sent to Firebase Analytics or Google Analytics, a name of letters, digits and underscores, starting with a letter, at most 40 characters, Apple's meaning for subsystem and category, an entry per targeted platform.
- Privacy that does not say what is collected, kept, transmitted and whether it is encrypted in transit, even when the answer is none.
- A feature flag without its default.
- Design decisions without their status; compliance rows without `inapplicable` for a check that does not apply.
- A Change History without a row per version with ISO 8601 dates, listed latest first; or a released version edited in place though no released version may be.

