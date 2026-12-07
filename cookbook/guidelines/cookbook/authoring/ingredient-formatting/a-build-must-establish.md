
### The file and its sections

- `if-frontmatter-complete`: the frontmatter holds every field the team's `ingredient-required-fields` setting lists.
- `if-title-heading`: the H1 and the frontmatter `title` are the same text.
- `if-section-order`: the sections follow the order the team's `ingredient-section-order` setting gives.
- `short-required-core-labelled-optional-rest`: the section list keeps few sections required and labels every section either required or optional, so every optional section can be found.
- `present-section-uses-specified-heading`: each present section uses its specified heading and heading level.
- `inapplicable-section-stated-not-omitted`: a section carried with nothing to say, such as Accessibility for a component with no user interface, says so in one line and is kept in the source.
- `informative-sections-labelled`: a section that states no requirements may be marked "This section is non-normative."
- `normative-and-informative-distinguished`: normative and informative text are told apart, and any section marked non-normative states no requirement and uses no requirement keyword.
- `section-structure-machine-checked`: the heading list, required headings, frontmatter schema and ordered sections may be checked by a tool.
- `requirement-keywords-without-section-flagged`: RFC 2119 keywords without a `## Behavioral Requirements` section may be flagged by a tool.

### Overview and requirements

- `if-overview`: an Overview describes what the component is and the scope it covers.
- `overview-states-when-to-use`: the Overview says when to use the component.
- `overview-states-when-not-to-use`: the Overview says when not to use it and, where known, what to use instead.
- `overview-states-why-to-use`: the Overview says why the component should be used, in one line on how it helps users.
- `component-research-summarized`: the research behind the component is summarised.
- `if-behavioral-requirements`: a Behavioral Requirements section states what conformance requires.
- `behavioral-requirements-keyword-levels`: every requirement carries an RFC 2119 keyword giving its level: MUST, SHOULD or MAY.
- `behavioral-requirements-one-style`: every requirement is written in the same style, set apart from the section's other text.
- `behavioral-requirements-named`: each requirement has a unique name in the team's `requirement-name-format`.
- `deprecated-features-identified`: each deprecated feature is identified.
- `security-and-privacy-considerations-stated`: the security and privacy considerations are stated.

### Appearance, states and accessibility

- `if-appearance`: a visual component's ingredient names its parts and their visual properties in writing.
- `tmpl-appearance-properties`: values may be given for each property in the team's `appearance-properties`.
- `appearance-contrast-in-all-states`: the colours given keep text at 4.5:1 and icons and boundaries at 3:1 against their background in every interactive state.
- `disabled-state-exempt-from-contrast`: a disabled state may fall below those ratios.
- `if-states`: an interactive component's ingredient documents its states, a press state among them.
- `tmpl-states-table`: the States section covers each state in the team's `component-state-rows` that the component takes.
- `if-accessibility`: an Accessibility section is present.
- `accessibility-role`: a UI ingredient's `## Accessibility` gives each user interface part's role or trait, the one assistive technologies determine programmatically.
- `accessibility-role-from-apg`: the role matches the APG pattern where one exists.
- `accessibility-label`: a UI ingredient's `## Accessibility` states how each user interface part gets its accessible name, its label.
- `accessibility-state-announcements`: how each change of state, such as loading or disabled, is notified, and how status messages are exposed, is given.
- `accessibility-keyboard-interaction`: `## Accessibility` describes the component's keyboard interaction for each operable part.
- `accessibility-focus-order-documented`: the flow of focus is documented.
- `per-platform-target-sizes`: a minimum target size is given per targeted platform, from that platform's guidelines.
- `tmpl-accessibility-options`: the response to Reduce Motion, Increase Contrast, Differentiate Without Color and, on Apple platforms, Dynamic Type is documented.
- `accessibility-options-include-text-size`: text enlarges to 200 percent, 140 percent on watchOS, without loss.

### Test vectors, edge cases and scope

- `if-test-vectors`: a Conformance Test Vectors section of sample tests is present.
- `tmpl-test-vector-id-format`: each vector has a unique ID in the team's `test-vector-id-format`.
- `test-vectors-table`: each vector gives its input and its expected outcome.
- `test-vectors-map-to-requirements`: each vector names the named requirements it tests.
- `test-vectors-cover-pass-fail-inapplicable`: each requirement has vectors expecting passed, failed and inapplicable.
- `if-edge-cases`: an Edge Cases section defines how errors are handled.
- `assumptions-and-limitations-stated`: the known assumptions, limitations, exceptions and known issues are listed.
- `out-of-scope-cases-stated`: what is out of scope is stated.

### Configuration, platforms and links

- `if-configuration`: a Configuration table describes each option.
- `configuration-marks-required-and-defaults`: each option is marked required or optional, with its default.
- `if-platform-notes`: a Platform Notes section has an entry for each targeted platform.
- `platform-notes-none-stated`: a platform with nothing to add says so in one line.
- `deep-links-use-verified-https-links`: links use universal links and App Links, not a custom URL scheme.

### Logging, localization, flags, analytics and privacy

- `tmpl-logging-subsystem-category`: where the Logging section names a subsystem and a category on Apple platforms, the subsystem is a large functional area and the category a component or module within it.
- `tmpl-localization-table`: each string has its key, default English text and context.
- `tmpl-feature-flags-table`: each flag has its key and default.
- `analytics-event-names-fit-platform-limits`: every event sent to Firebase Analytics or Google Analytics has a name of letters, digits and underscores, starting with a letter, at most 40 characters.
- `analytics-event-names-default-to-platform-limits`: where the Analytics section names no analytics platform, every event name is letters, digits and underscores, starting with a letter, at most 40 characters.
- `tmpl-privacy-fields`: data collected, storage, transmission and retention are given.
- `privacy-states-none-collected`: the Privacy section of an ingredient that collects no data says that none is collected.
- `privacy-states-encryption-in-transit`: whether collected data is encrypted in transit is said.

### Decisions, compliance and history

- `if-design-decisions`: significant decisions are recorded as short records.
- `tmpl-design-decisions-approved`: each decision carries its status, proposed until its stakeholders agree, then accepted.
- `if-compliance`: a Compliance section reports each check's outcome.
- `compliance-status-includes-inapplicable`: a check that does not apply is reported inapplicable, not passed.
- `if-change-history`: a non-normative Change History records a version per merged change.
- `change-history-iso-dates`: each date is YYYY-MM-DD.
- `change-history-latest-first`: the latest version is listed first.
- `released-version-immutable`: no released version's contents are modified; a modification is released as a new version.

