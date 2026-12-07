
### The file, its frontmatter and its title

- **if-frontmatter-complete**: An ingredient's frontmatter SHOULD hold every field the team lists in its `ingredient-required-fields` setting. (claims: json-schema-required, json-schema-properties-not-required, act-required-items)
- **if-title-heading**: An ingredient's H1 heading and its frontmatter `title` SHOULD stay the same text. (claim: respec-title-h1-sync)

### The section list

- **if-section-order**: An ingredient, and a component recipe with the subset of sections it carries, SHOULD carry its sections in the order the team sets in its `ingredient-section-order` setting. (claims: rfc7322-order-strongly-recommended, md043-heading-list, act-required-items, act-optional-items)
- **short-required-core-labelled-optional-rest**: The section list an ingredient follows SHOULD keep its required sections few and label every other section optional. (claims: rfc7322-required-sections-marked, qa-identify-optional-features, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines)
- **present-section-uses-specified-heading**: Each section an ingredient carries SHOULD use the heading the section list specifies for it. (claims: md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint)
- **inapplicable-section-stated-not-omitted**: A required section that has nothing to say SHOULD be kept with one line saying so, even where a rendered form may later drop it. (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos)
- **informative-sections-labelled**: An informative section MAY open with a line saying it is non-normative. (claims: respec-informative-class, act-change-history-non-normative)
- **normative-and-informative-distinguished**: An ingredient SHOULD make clear which of its text is normative and which informative, and keep requirement keywords out of its informative text. (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
- **section-structure-machine-checked**: An ingredient's headings and section order MAY be checked by a tool such as a heading-structure lint rule, a custom lint rule or a schema. (claims: md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems)
- **requirement-keywords-without-section-flagged**: A checker MAY flag an ingredient that uses requirement keywords but has no section stating its requirements. (claim: respec-rfc2119-no-conformance)

### Overview

- **if-overview**: An ingredient MUST carry an Overview that describes the component and the scope it covers. (claims: rfc7322-introduction-required, qa-define-scope, act-required-items)
- **overview-states-when-to-use**: The Overview SHOULD say when to use the component. (claims: govuk-button-when-to-use, carbon-when-to-use)
- **overview-states-when-not-to-use**: The Overview SHOULD say when not to use the component and, where known, what to use instead. (claims: govuk-details-when-not-to-use, carbon-when-not-to-use, govuk-backlog-when-not-to-use, hupe-when-not-to-use)
- **overview-states-why-to-use**: The Overview SHOULD say in one line how the component helps its users. (claims: rfc7322-introduction-required, govuk-backlog-overview-helps-users)
- **component-research-summarized**: An ingredient SHOULD summarise the research that supports the component. (claim: govuk-research-section)

### Behavioral requirements

- **if-behavioral-requirements**: An ingredient MUST carry a Behavioral Requirements section stating what conforming to it requires. (claims: qa-conformance-clause-required, respec-conformance-needed)
- **behavioral-requirements-keyword-levels**: Each behavioral requirement MUST state its level, mandatory, recommended or optional, with the RFC 2119 keywords. (claims: qa-mandatory-recommended-optional, act-rfc2119-terminology, rfc2119-must-absolute)
- **behavioral-requirements-one-style**: An ingredient's behavioral requirements MUST all be written in one consistent style. (claim: qa-consistent-requirement-style)
- **behavioral-requirements-named**: Each behavioral requirement SHOULD carry a name unique within the ingredient, in the form the team sets in its `requirement-name-format` setting, so a test can name the requirement it checks. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
- **deprecated-features-identified**: A version of an ingredient SHOULD identify each feature it deprecates. (claim: qa-deprecated-features)
- **security-and-privacy-considerations-stated**: An ingredient MUST state the security and privacy considerations of what it specifies. (claims: rfc7322-security-considerations-required, respec-privsec-section)

### Appearance and states

- **if-appearance**: The ingredient for a visual component SHOULD carry an Appearance section that names the component's parts and their visual properties in writing, beside any design files. (claims: curtis-anatomy, curtis-specs-beyond-design-files)
- **tmpl-appearance-properties**: The Appearance section MAY give a value for each property the team lists in its `appearance-properties` setting. (claim: curtis-anatomy)
- **appearance-contrast-in-all-states**: The Appearance section SHOULD give text a contrast ratio of at least 4.5:1 and icons and component boundaries at least 3:1, in every interactive state. (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
- **disabled-state-exempt-from-contrast**: A disabled state MAY fall below the contrast ratios `appearance-contrast-in-all-states` names. (claims: fluent-disabled-exempt, carbon-text-contrast-except-disabled)
- **if-states**: The ingredient for an interactive component SHOULD carry a States section that documents its interaction states, a press state among them. (claims: hig-visionos-states, hig-press-state)
- **tmpl-states-table**: The States section SHOULD cover each state in the team's `component-state-rows` setting that the component takes. (claims: hig-visionos-states, hig-press-state)
- **states-include-hover-and-selected**: The States section SHOULD include hover and selected states where the component takes them. (claim: hig-visionos-states)

### Accessibility

- **if-accessibility**: An ingredient MUST carry an Accessibility section. (claims: qa-accessibility-considered, wcag-name-role-value, carbon-wcag-aa-must)
- **accessibility-role**: The Accessibility section MUST give the role each user interface part exposes to assistive technology. (claim: wcag-name-role-value)
- **accessibility-role-from-apg**: Where the ARIA Authoring Practices Guide has a pattern for the component, the role SHOULD be the one that pattern gives. (claim: apg-button-role)
- **accessibility-label**: The Accessibility section MUST say how each user interface part gets its accessible name. (claims: wcag-name-role-value, apg-button-label)
- **accessibility-state-announcements**: The Accessibility section MUST say how changes of state and status messages are exposed to assistive technology. (claims: wcag-name-role-value, wcag-status-messages)
- **accessibility-keyboard-interaction**: The Accessibility section SHOULD give the keyboard interaction for each operable part. (claims: apg-button-keyboard, wcag-keyboard, carbon-keyboard)
- **accessibility-focus-order-documented**: The Accessibility section SHOULD document how focus moves through the component. (claim: carbon-focus-flow-documented)
- **accessibility-not-applicable-stated**: An ingredient with no user interface SHOULD say so in its Accessibility section in one line. (claims: rfc8126-no-actions-statement, qa-identify-optional-features, hig-accessibility-no-additional)
- **per-platform-target-sizes**: The Accessibility section SHOULD give the minimum target size for each platform the ingredient targets, taken from that platform's own guidelines rather than one value for all. (claims: hig-control-size-table, hig-button-hit-region, android-touch-target-48dp, google-help-48dp-material, ms-touch-target-7-5mm, wcag-target-size-aa, wcag-target-size-aaa)
- **tmpl-accessibility-options**: An Accessibility Options section SHOULD say how the component responds to the reduce-motion, increase-contrast and text-size settings, and how it conveys meaning without colour alone. (claims: hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast)
- **accessibility-options-include-text-size**: An ingredient that shows text SHOULD say in its Accessibility Options how that text enlarges to 200 percent, 140 percent on watchOS, without loss of content or function. (claims: wcag-resize-text-200, hig-text-200)

### Test vectors

- **if-test-vectors**: An ingredient SHOULD carry a Conformance Test Vectors section of sample tests for its requirements. (claims: qa-sample-tests-good-practice, qa-test-assertions-good-practice, qa-good-practices-are-recommendations)
- **tmpl-test-vector-id-format**: Each test vector SHOULD carry an ID unique within the ingredient, in the form the team sets in its `test-vector-id-format` setting. (claim: act-required-items)
- **test-vectors-table**: Each test vector SHOULD pair an input with its expected outcome. (claims: act-example-input-expected, act-required-items)
- **test-vectors-map-to-requirements**: Each test vector SHOULD name the requirement it checks. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
- **test-vectors-cover-pass-fail-inapplicable**: The test vectors SHOULD include cases whose outcomes are passed, failed and inapplicable. (claim: act-examples-outcomes)

### Edge cases and scope

- **if-edge-cases**: An ingredient SHOULD carry an Edge Cases section that defines how errors are handled. (claims: qa-error-handling, qa-good-practices-are-recommendations)
- **assumptions-and-limitations-stated**: An ingredient SHOULD state its assumptions, its limitations and its known issues. (claims: act-assumptions, govuk-known-issues, hupe-known-issues, hupe-honest-gaps)
- **out-of-scope-cases-stated**: An ingredient SHOULD state what is out of its scope. (claim: qa-define-scope)

### Configuration and platforms

- **if-configuration**: An ingredient whose component takes options SHOULD carry a Configuration table describing each option that customises its appearance, content or behaviour. (claims: govuk-options-table, govuk-options-required-marked)
- **configuration-marks-required-and-defaults**: The Configuration table SHOULD mark each option required or optional and give its default. (claims: govuk-options-required-marked, govuk-option-default-stated)
- **if-platform-notes**: An ingredient SHOULD carry a Platform Notes section of considerations for each platform it targets. (claims: hig-no-additional-tvos, hig-accessibility-no-additional)
- **tmpl-platform-notes-platforms**: Platform Notes SHOULD carry an entry for each platform the ingredient targets, since platforms set different values. (claims: hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm)
- **platform-notes-none-stated**: A targeted platform with nothing to add SHOULD say so in one line. (claims: hig-no-additional-tvos, hig-accessibility-no-additional)
- **deep-links-use-verified-https-links**: An ingredient that opens from a link SHOULD use universal links on Apple platforms and verified App Links on Android rather than a custom URL scheme, which is a potential attack vector. (claims: apple-universal-links-recommended, apple-url-scheme-attack-vector, android-app-links-verified)

### Logging, localization, feature flags, analytics and privacy

- **tmpl-logging-subsystem-category**: Where an ingredient carries a Logging section on Apple platforms, it SHOULD name the subsystem and category its messages are logged under, in a naming convention of the team's choice. (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
- **tmpl-localization-table**: A Localization section SHOULD give each user-facing string its key, its default English text and the context it is used in, for the translator. (claim: android-string-context)
- **tmpl-feature-flags-table**: A Feature Flags section MUST give each flag's key and its default value. (claim: openfeature-flag-key-default)
- **tmpl-analytics-events**: An Analytics section SHOULD name each event in letters, digits and underscores, starting with a letter, such as `component_name_viewed`, never with a dot. (claim: firebase-event-name-chars)
- **analytics-event-names-fit-platform-limits**: An event sent to Firebase or Google Analytics MUST have a name of 1 to 40 letters, digits or underscores that starts with a letter. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
- **tmpl-privacy-fields**: A Privacy section SHOULD say what data is collected, where it is stored, how it is transmitted and how long it is retained, where collected means sent off the device and kept longer than needed to service the request in real time. (claims: apple-collect-definition, play-encryption-in-transit)
- **privacy-states-none-collected**: An ingredient that collects no data SHOULD say so in its Privacy section. (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
- **privacy-states-encryption-in-transit**: The Privacy section SHOULD say whether collected data is encrypted in transit. (claim: play-encryption-in-transit)

### Design decisions, compliance and change history

- **if-design-decisions**: An ingredient SHOULD record its significant design decisions in a Design Decisions section, as a collection of short records. (claim: nygard-adr-collection)
- **tmpl-design-decisions-approved**: Each design decision SHOULD carry its status: proposed until its stakeholders agree, accepted once they do. (claim: nygard-adr-status)
- **if-compliance**: An ingredient SHOULD carry a Compliance section that reports the outcome of each check it was judged against. (claim: act-examples-outcomes)
- **compliance-status-includes-inapplicable**: A Compliance outcome SHOULD be one of passed, failed and inapplicable. (claim: act-examples-outcomes)
- **if-change-history**: An ingredient SHOULD end with a Change History, marked non-normative, that records a version for each merged change. (claims: act-change-history-non-normative, curtis-versions-per-merge, hig-change-log)
- **change-history-iso-dates**: Each Change History date SHOULD be written in the ISO 8601 form YYYY-MM-DD. (claims: keepachangelog-iso-date, rfc3339-iso-profile)
- **change-history-latest-first**: The Change History SHOULD list the latest version first. (claims: keepachangelog-latest-first, hig-change-log)
- **released-version-immutable**: The content of a released version MUST NOT be changed; a change is released as a new version. (claim: semver-release-immutable)

