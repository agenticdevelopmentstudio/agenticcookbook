
### The file and its sections

- `if-frontmatter-complete`: the frontmatter holds every field the team's `ingredient-required-fields` setting lists.
- `if-title-heading`: the H1 and the frontmatter `title` are the same text.
- `if-section-order`: the sections follow the order the team's `ingredient-section-order` setting gives.
- `short-required-core-labelled-optional-rest`: the section list keeps few sections required and labels the rest optional.
- `present-section-uses-specified-heading`: each section carried uses the heading the list specifies.
- `inapplicable-section-stated-not-omitted`: a required section with nothing to say is kept with one line saying so.
- `informative-sections-labelled`: an informative section may open with a non-normative label.
- `normative-and-informative-distinguished`: normative and informative text are told apart, with no requirement keywords in informative text.
- `section-structure-machine-checked`: the headings and order may be checked by a tool.
- `requirement-keywords-without-section-flagged`: keywords with no requirements section may be flagged.

### Overview and requirements

- `if-overview`: an Overview describes the component and its scope.
- `overview-states-when-to-use`: the Overview says when to use the component.
- `overview-states-when-not-to-use`: the Overview says when not to use it and, where known, what to use instead.
- `overview-states-why-to-use`: the Overview says in one line how the component helps users.
- `component-research-summarized`: the research behind the component is summarised.
- `if-behavioral-requirements`: a Behavioral Requirements section states what conformance requires.
- `behavioral-requirements-keyword-levels`: each requirement states its level with an RFC 2119 keyword.
- `behavioral-requirements-one-style`: the requirements share one style.
- `behavioral-requirements-named`: each requirement has a unique name in the team's `requirement-name-format`.
- `deprecated-features-identified`: each deprecated feature is identified.
- `security-and-privacy-considerations-stated`: the security and privacy considerations are stated.

### Appearance, states and accessibility

- `if-appearance`: a visual component's ingredient names its parts and their visual properties in writing.
- `tmpl-appearance-properties`: values may be given for each property in the team's `appearance-properties`.
- `appearance-contrast-in-all-states`: text reaches 4.5:1 and icons and boundaries 3:1 in every interactive state.
- `disabled-state-exempt-from-contrast`: a disabled state may fall below those ratios.
- `if-states`: an interactive component's ingredient documents its states, a press state among them.
- `tmpl-states-table`: the States section covers each state in the team's `component-state-rows` that the component takes.
- `states-include-hover-and-selected`: hover and selected states are included where the component takes them.
- `if-accessibility`: an Accessibility section is present.
- `accessibility-role`: each part's role is given.
- `accessibility-role-from-apg`: the role matches the APG pattern where one exists.
- `accessibility-label`: how each part gets its accessible name is given.
- `accessibility-state-announcements`: how state changes and status messages are exposed is given.
- `accessibility-keyboard-interaction`: the keyboard interaction for each operable part is given.
- `accessibility-focus-order-documented`: the flow of focus is documented.
- `accessibility-not-applicable-stated`: an ingredient with no user interface says so in one line.
- `per-platform-target-sizes`: a minimum target size is given per targeted platform, from that platform's guidelines.
- `tmpl-accessibility-options`: the response to reduce-motion, increase-contrast and text-size settings, and meaning beyond colour, are given.
- `accessibility-options-include-text-size`: text enlarges to 200 percent, 140 percent on watchOS, without loss.

### Test vectors, edge cases and scope

- `if-test-vectors`: a Conformance Test Vectors section of sample tests is present.
- `tmpl-test-vector-id-format`: each vector has a unique ID in the team's `test-vector-id-format`.
- `test-vectors-table`: each vector pairs an input with its expected outcome.
- `test-vectors-map-to-requirements`: each vector names the requirement it checks.
- `test-vectors-cover-pass-fail-inapplicable`: the vectors include passed, failed and inapplicable outcomes.
- `if-edge-cases`: an Edge Cases section defines how errors are handled.
- `assumptions-and-limitations-stated`: assumptions, limitations and known issues are stated.
- `out-of-scope-cases-stated`: what is out of scope is stated.

### Configuration, platforms and links

- `if-configuration`: a Configuration table describes each option.
- `configuration-marks-required-and-defaults`: each option is marked required or optional, with its default.
- `if-platform-notes`: a Platform Notes section is present.
- `tmpl-platform-notes-platforms`: each targeted platform has an entry.
- `platform-notes-none-stated`: a platform with nothing to add says so in one line.
- `deep-links-use-verified-https-links`: links use universal links and App Links, not a custom URL scheme.

### Logging, localization, flags, analytics and privacy

- `tmpl-logging-subsystem-category`: an Apple Logging section names its subsystem and category.
- `tmpl-localization-table`: each string has its key, default English text and context.
- `tmpl-feature-flags-table`: each flag has its key and default.
- `tmpl-analytics-events`: event names use letters, digits and underscores and start with a letter.
- `analytics-event-names-fit-platform-limits`: event names sent to Firebase or Google Analytics are 1 to 40 such characters.
- `tmpl-privacy-fields`: data collected, storage, transmission and retention are given.
- `privacy-states-none-collected`: an ingredient that collects nothing says so.
- `privacy-states-encryption-in-transit`: whether collected data is encrypted in transit is said.

### Decisions, compliance and history

- `if-design-decisions`: significant decisions are recorded as short records.
- `tmpl-design-decisions-approved`: each decision carries its status.
- `if-compliance`: a Compliance section reports each check's outcome.
- `compliance-status-includes-inapplicable`: each outcome is passed, failed or inapplicable.
- `if-change-history`: a non-normative Change History records a version per merged change.
- `change-history-iso-dates`: each date is YYYY-MM-DD.
- `change-history-latest-first`: the latest version is listed first.
- `released-version-immutable`: no released version's content is changed.

