
### The file, its frontmatter and its title

- **if-frontmatter-complete**: An ingredient's frontmatter SHOULD be complete, holding every field the team lists in its `ingredient-required-fields` setting. (claims: json-schema-required, json-schema-properties-not-required, act-required-items)
- **if-title-heading**: An ingredient's H1 heading and its frontmatter `title` SHOULD stay the same text. (claim: respec-title-h1-sync)

### The section list

- **if-section-order**: An ingredient, and a component recipe with the subset of sections it carries, SHOULD carry its sections in the order the team sets in its `ingredient-section-order` setting. (claims: rfc7322-order-strongly-recommended, md043-heading-list, act-required-items, act-optional-items)
- **short-required-core-labelled-optional-rest**: The section list an ingredient follows SHOULD keep its required sections few and label every section either required or optional, so that every optional section can be found. (claims: rfc7322-required-sections-marked, qa-identify-optional-features, act-required-items, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines)
- **present-section-uses-specified-heading**: Each section an ingredient carries SHOULD use the heading and heading level the section list specifies for it. (claims: md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint)
- **inapplicable-section-stated-not-omitted**: A section an ingredient carries that has nothing to say SHOULD say so in one line rather than stand empty, and be kept in the source even where a published or rendered form drops the empty section. (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos, hig-accessibility-no-additional)
- **informative-sections-labelled**: A section that states no requirements MAY be marked non-normative with the line "This section is non-normative." (claims: respec-informative-class, act-change-history-non-normative)
- **normative-and-informative-distinguished**: An ingredient SHOULD make clear which of its text is normative and which informative, so that a section marked non-normative states no requirement and uses no requirement keyword. (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
- **section-structure-machine-checked**: An ingredient's headings and section order MAY be checked by a tool such as a heading-structure lint rule, a custom lint rule or a schema. (claims: md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems)
- **requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no Behavioral Requirements section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing. (claim: respec-rfc2119-no-conformance)

### Overview

- **if-overview**: An ingredient MUST carry an Overview that gives a brief description of what the component is and the scope it covers. (claims: rfc7322-introduction-required, qa-define-scope, act-required-items)
- **overview-states-when-to-use**: The Overview SHOULD say when to use the component. (claims: govuk-button-when-to-use, carbon-when-to-use)
- **overview-states-when-not-to-use**: The Overview SHOULD say when not to use the component and, where known, what to use instead. (claims: govuk-details-when-not-to-use, carbon-when-not-to-use, govuk-backlog-when-not-to-use, hupe-when-not-to-use)
- **overview-states-why-to-use**: The Overview SHOULD say why the component should be used: in one line, how it helps its users. (claims: rfc7322-introduction-required, govuk-backlog-overview-helps-users)
- **component-research-summarized**: An ingredient SHOULD summarise the research that supports the component. (claim: govuk-research-section)

### Behavioral requirements

- **if-behavioral-requirements**: An ingredient MUST carry a Behavioral Requirements section stating what conforming to it requires. (claims: qa-conformance-clause-required, respec-conformance-needed)
- **behavioral-requirements-keyword-levels**: Each behavioral requirement MUST carry an RFC 2119 keyword that indicates whether it is mandatory (MUST), recommended (SHOULD) or optional (MAY). (claims: qa-mandatory-recommended-optional, act-rfc2119-terminology, rfc2119-must-absolute)
- **behavioral-requirements-one-style**: Every behavioral requirement MUST be written in one consistent style that tells it apart from the section's other text. (claim: qa-consistent-requirement-style)
- **behavioral-requirements-named**: Each behavioral requirement SHOULD carry a name unique within the ingredient, in the form the team sets in its `requirement-name-format` setting, so a test can name the requirement it checks. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
- **deprecated-features-identified**: A version of an ingredient SHOULD identify each feature it deprecates. (claim: qa-deprecated-features)
- **security-and-privacy-considerations-stated**: An ingredient MUST state the security and privacy considerations of what it specifies. (claims: rfc7322-security-considerations-required, respec-privsec-section)

### Appearance and states

- **if-appearance**: The ingredient for a visual component SHOULD carry an Appearance section that names the component's parts and their visual properties in writing, beside any design files. (claims: curtis-anatomy, curtis-specs-beyond-design-files)
- **tmpl-appearance-properties**: The Appearance section MAY give a value for each property the team lists in its `appearance-properties` setting. (claim: curtis-anatomy)
- **appearance-contrast-in-all-states**: The colours an Appearance section gives SHOULD keep text at 4.5:1 and icons and component boundaries at 3:1 contrast or more against their background, the contrast holding in every interactive state. (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
- **disabled-state-exempt-from-contrast**: A disabled state MAY fall below the contrast ratios `appearance-contrast-in-all-states` names. (claims: fluent-disabled-exempt, carbon-text-contrast-except-disabled)
- **if-states**: The ingredient for an interactive component SHOULD carry a States section that documents its interaction states, a press state among them. (claims: hig-visionos-states, hig-press-state)
- **tmpl-states-table**: The States section SHOULD include each state in the team's `component-state-rows` setting that applies to the component, which is each state the component takes. (claims: hig-visionos-states, hig-press-state)

### Accessibility

- **if-accessibility**: An ingredient MUST carry an Accessibility section. (claims: qa-accessibility-considered, wcag-name-role-value, carbon-wcag-aa-must)
- **accessibility-role**: The Accessibility section MUST give the role each user interface part exposes, the role assistive technologies determine programmatically. (claim: wcag-name-role-value)
- **accessibility-role-from-apg**: Where the ARIA Authoring Practices Guide has a pattern for the component, the role SHOULD be the one that pattern gives. (claim: apg-button-role)
- **accessibility-label**: The Accessibility section MUST say how each user interface part gets its accessible name. (claims: wcag-name-role-value, apg-button-label)
- **accessibility-state-announcements**: The Accessibility section MUST state how each change to the component's states is notified to assistive technologies, and how its status messages are exposed to them. (claims: wcag-name-role-value, wcag-status-messages)
- **accessibility-keyboard-interaction**: The Accessibility section SHOULD give the keyboard interaction for each operable part. (claims: apg-button-keyboard, wcag-keyboard, carbon-keyboard)
- **accessibility-focus-order-documented**: The Accessibility section SHOULD document how focus moves through the component. (claim: carbon-focus-flow-documented)
- **per-platform-target-sizes**: The Accessibility section SHOULD give the minimum target size for each platform the ingredient targets, taken from that platform's own guidelines rather than one value for all. (claims: hig-control-size-table, hig-button-hit-region, android-touch-target-48dp, google-help-48dp-material, ms-touch-target-7-5mm, wcag-target-size-aa, wcag-target-size-aaa)
- **tmpl-accessibility-options**: An Accessibility Options section SHOULD document which accessibility display options the component responds to: Reduce Motion (fewer automatic and repetitive animations, and motion triggered by interaction can be disabled unless it is essential), Increase Contrast (a higher-contrast colour scheme), Differentiate Without Color (information conveyed by more than colour alone) and, on Apple platforms, Dynamic Type (the systemwide text size); on the web, Reduce Motion and Increase Contrast are read with the `prefers-reduced-motion` and `prefers-contrast` media features. (claims: hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast)
- **accessibility-options-include-text-size**: An ingredient that shows text SHOULD say in its Accessibility Options how that text enlarges to 200 percent, 140 percent on watchOS, without loss of content or function. (claims: wcag-resize-text-200, hig-text-200)

### Test vectors

- **if-test-vectors**: An ingredient SHOULD carry a Conformance Test Vectors section of sample tests for its requirements. (claims: qa-sample-tests-good-practice, qa-test-assertions-good-practice, qa-good-practices-are-recommendations)
- **tmpl-test-vector-id-format**: Each test vector an ingredient carries SHOULD carry an ID unique within the ingredient, in the form the team sets in its `test-vector-id-format` setting. (claim: act-required-items)
- **test-vectors-table**: The Conformance Test Vectors SHOULD give, for each vector, its input and its expected outcome. (claim: act-example-input-expected)
- **test-vectors-map-to-requirements**: Each test vector SHOULD name the named requirements of the Behavioral Requirements section it tests. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
- **test-vectors-cover-pass-fail-inapplicable**: The Conformance Test Vectors an ingredient carries SHOULD give each requirement vectors whose expected outcome is passed, failed and inapplicable. (claim: act-examples-outcomes)

### Edge cases and scope

- **if-edge-cases**: An ingredient SHOULD carry an Edge Cases section that defines how errors are handled. (claims: qa-error-handling, qa-good-practices-are-recommendations)
- **assumptions-and-limitations-stated**: An ingredient SHOULD list its known assumptions, limitations and exceptions, and its known issues. (claims: act-assumptions, govuk-known-issues, hupe-known-issues, hupe-honest-gaps)
- **out-of-scope-cases-stated**: An ingredient MUST state what is out of its scope. (claim: qa-define-scope)

### Configuration and platforms

- **if-configuration**: An ingredient whose component takes options SHOULD carry a Configuration table describing each option that customises its appearance, content or behaviour. (claims: govuk-options-table, govuk-options-required-marked)
- **configuration-marks-required-and-defaults**: The Configuration table SHOULD mark each option required or optional and give its default. (claims: govuk-options-required-marked, govuk-option-default-stated)
- **if-platform-notes**: An ingredient SHOULD carry a Platform Notes section with an entry for each platform it targets. (claims: hig-no-additional-tvos, hig-accessibility-no-additional, hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm)
- **platform-notes-none-stated**: A targeted platform with nothing to add SHOULD say so in one line. (claims: hig-no-additional-tvos, hig-accessibility-no-additional)
- **deep-links-use-verified-https-links**: An ingredient that opens from a link SHOULD use universal links on Apple platforms and verified App Links on Android rather than a custom URL scheme, which is a potential attack vector. (claims: apple-universal-links-recommended, apple-url-scheme-attack-vector, android-app-links-verified)

### Logging, localization, feature flags, analytics and privacy

- **tmpl-logging-subsystem-category**: Where an ingredient's Logging section names a subsystem and a category on Apple platforms, they SHOULD carry Apple's meaning: the subsystem a large functional area of the app, the category a component or module within it, in a naming convention of the team's choice. (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
- **tmpl-localization-table**: A Localization section SHOULD give each user-facing string its key, its default English text and the context it is used in, for the translator. (claim: android-string-context)
- **tmpl-feature-flags-table**: A Feature Flags section MUST give each flag's key and its default value. (claim: openfeature-flag-key-default)
- **analytics-event-names-fit-platform-limits**: Where an ingredient's analytics events are sent to Firebase Analytics or Google Analytics, each event name MUST hold only letters, digits and underscores, start with a letter and run to at most 40 characters. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
- **analytics-event-names-default-to-platform-limits**: Where an ingredient's Analytics section does not name the analytics platform its events are sent to, each event name SHOULD hold only letters, digits and underscores, start with a letter and run to at most 40 characters, so that it is valid if the events are sent to Firebase Analytics or Google Analytics. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
- **tmpl-privacy-fields**: A Privacy section SHOULD say what data is collected, where it is stored, how it is transmitted and how long it is retained, where collected means sent off the device and kept longer than needed to service the request in real time. (claims: apple-collect-definition, play-encryption-in-transit)
- **privacy-states-none-collected**: The Privacy section of an ingredient that collects no data SHOULD say that no data is collected. (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
- **privacy-states-encryption-in-transit**: The Privacy section SHOULD say whether collected data is encrypted in transit. (claim: play-encryption-in-transit)

### Design decisions, compliance and change history

- **if-design-decisions**: An ingredient SHOULD record its significant design decisions in a Design Decisions section, as a collection of short records. (claim: nygard-adr-collection)
- **tmpl-design-decisions-approved**: Each design decision SHOULD carry its status: proposed until its stakeholders agree, accepted once they do. (claim: nygard-adr-status)
- **if-compliance**: An ingredient SHOULD carry a Compliance section that reports the outcome of each check it was judged against. (claim: act-examples-outcomes)
- **compliance-status-includes-inapplicable**: The status values of a Compliance section an ingredient carries SHOULD include inapplicable, for a check that does not apply to the ingredient, beside passed and failed, so that such a check is reported inapplicable, not passed. (claim: act-examples-outcomes)
- **if-change-history**: An ingredient SHOULD end with a Change History, marked non-normative, that records a version for each merged change. (claims: act-change-history-non-normative, curtis-versions-per-merge, hig-change-log)
- **change-history-iso-dates**: Each Change History date SHOULD be written in the ISO 8601 form YYYY-MM-DD. (claims: keepachangelog-iso-date, rfc3339-iso-profile)
- **change-history-latest-first**: The Change History SHOULD list the latest version first. (claims: keepachangelog-latest-first, hig-change-log)
- **released-version-immutable**: Once a version of an ingredient is released, its contents MUST NOT be modified, and any modification MUST be released as a new version. (claim: semver-release-immutable)

