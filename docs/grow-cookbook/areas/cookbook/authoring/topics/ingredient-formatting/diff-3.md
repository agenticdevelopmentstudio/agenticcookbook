--- draft-2.md
+++ draft.md
@@ -70,6 +70,24 @@
   - https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
   - https://openfeature.dev/specification/sections/flag-evaluation
   - https://developer.apple.com/documentation/os/generating-log-messages-from-your-code
+  - https://www.rfc-editor.org/rfc/rfc3552
+  - https://www.w3.org/TR/EARL10-Schema/
+  - http://docs.oasis-open.org/tag/guidelines/v1.0/cn02/guidelines-v1.0-cn02.html
+  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md
+  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md041.md
+  - https://json-schema.org/draft/2020-12/json-schema-validation
+  - https://json-schema.org/draft/2020-12/json-schema-core
+  - https://jekyllrb.com/docs/front-matter/
+  - https://github.com/open-feature/spec/blob/main/specification/sections/01-flag-evaluation.md
+  - https://github.com/patternfly/patternfly-org/blob/main/packages/documentation-site/patternfly-docs/content/content-design/writing-guides/patternfly-design-guidelines.md
+  - https://docs.publishing.service.gov.uk/repos/govuk-design-guide/components/*component-documentation-template.html
+  - https://github.com/material-components/material-components-android/blob/master/docs/components/Checkbox.md
+  - https://api.flutter.dev/flutter/widgets/WidgetState.html
+  - https://developer.apple.com/design/human-interface-guidelines/typography
+  - https://developer.apple.com/documentation/os/logger
+  - https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics.Event
+  - https://www.w3.org/TR/mediaqueries-5/
+  - https://www.industrialempathy.com/posts/design-docs-at-google/
 approved-by: "approve-artifact v2.0.0"
 approved-date: "2026-11-21"
 triggers:
@@ -79,7 +97,7 @@
 
 # Ingredient Formatting
 
-An ingredient is a component spec: give it the frontmatter fields and the sections the team lists, in the team's order, under the headings the team names, and state in one line any carried section that has nothing to say. Overview, Behavioral Requirements and Accessibility are the core every ingredient carries, together with its security and privacy considerations; take target sizes, deep links and analytics event names from each platform's own guidelines, not from one default.
+An ingredient is a component spec laid out in the order of named sections the team sets, from its frontmatter and title through Overview, Behavioral Requirements, Accessibility and Conformance Test Vectors to Compliance and Change History, under the headings the team names. Label each section required or optional; when a section you carry has nothing to say, say so in one line; and take target sizes, deep links and analytics event names from each platform's own guidelines, not from one default. Overview, Behavioral Requirements and Accessibility are the core every ingredient carries, together with its security and privacy considerations.
 
 An ingredient conforms to this guideline when it keeps every MUST rule in `## Rules` and keeps each SHOULD rule or records why it does not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.
 
@@ -95,27 +113,27 @@
 ### The section list
 
 - **if-section-order**: An ingredient, and a component recipe with the subset of sections it carries, SHOULD carry its sections in the order the team sets in its `ingredient-section-order` setting. (claims: rfc7322-order-strongly-recommended, md043-heading-list, act-required-items, act-optional-items)
-- **short-required-core-labelled-optional-rest**: The section list an ingredient follows SHOULD keep its required sections few and label every other section optional. (claims: rfc7322-required-sections-marked, qa-identify-optional-features, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines)
-- **present-section-uses-specified-heading**: Each section an ingredient carries SHOULD use the heading the section list specifies for it. (claims: md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint)
-- **inapplicable-section-stated-not-omitted**: A required section that has nothing to say SHOULD be kept with one line saying so, even where a rendered form may later drop it. (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos, hig-accessibility-no-additional)
-- **informative-sections-labelled**: An informative section MAY open with a line saying it is non-normative. (claims: respec-informative-class, act-change-history-non-normative)
-- **normative-and-informative-distinguished**: An ingredient SHOULD make clear which of its text is normative and which informative, and keep requirement keywords out of its informative text. (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
+- **short-required-core-labelled-optional-rest**: The section list an ingredient follows SHOULD keep its required sections few and label every section either required or optional, so that every optional section can be found. (claims: rfc7322-required-sections-marked, qa-identify-optional-features, act-required-items, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines)
+- **present-section-uses-specified-heading**: Each section an ingredient carries SHOULD use the heading and heading level the section list specifies for it. (claims: md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint)
+- **inapplicable-section-stated-not-omitted**: A section an ingredient carries that has nothing to say SHOULD say so in one line rather than stand empty, and be kept in the source even where a published or rendered form drops the empty section. (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos, hig-accessibility-no-additional)
+- **informative-sections-labelled**: A section that states no requirements MAY be marked non-normative with the line "This section is non-normative." (claims: respec-informative-class, act-change-history-non-normative)
+- **normative-and-informative-distinguished**: An ingredient SHOULD make clear which of its text is normative and which informative, so that a section marked non-normative states no requirement and uses no requirement keyword. (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
 - **section-structure-machine-checked**: An ingredient's headings and section order MAY be checked by a tool such as a heading-structure lint rule, a custom lint rule or a schema. (claims: md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems)
-- **requirement-keywords-without-section-flagged**: A checker MAY flag an ingredient that uses requirement keywords but has no section stating its requirements. (claim: respec-rfc2119-no-conformance)
+- **requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no Behavioral Requirements section. (claim: respec-rfc2119-no-conformance)
 
 ### Overview
 
-- **if-overview**: An ingredient MUST carry an Overview that describes the component and the scope it covers. (claims: rfc7322-introduction-required, qa-define-scope, act-required-items)
+- **if-overview**: An ingredient MUST carry an Overview that describes what the component is and the scope it covers. (claims: rfc7322-introduction-required, qa-define-scope, act-required-items)
 - **overview-states-when-to-use**: The Overview SHOULD say when to use the component. (claims: govuk-button-when-to-use, carbon-when-to-use)
 - **overview-states-when-not-to-use**: The Overview SHOULD say when not to use the component and, where known, what to use instead. (claims: govuk-details-when-not-to-use, carbon-when-not-to-use, govuk-backlog-when-not-to-use, hupe-when-not-to-use)
-- **overview-states-why-to-use**: The Overview SHOULD say in one line how the component helps its users. (claims: rfc7322-introduction-required, govuk-backlog-overview-helps-users)
+- **overview-states-why-to-use**: The Overview SHOULD say why the component should be used: in one line, how it helps its users. (claims: rfc7322-introduction-required, govuk-backlog-overview-helps-users)
 - **component-research-summarized**: An ingredient SHOULD summarise the research that supports the component. (claim: govuk-research-section)
 
 ### Behavioral requirements
 
 - **if-behavioral-requirements**: An ingredient MUST carry a Behavioral Requirements section stating what conforming to it requires. (claims: qa-conformance-clause-required, respec-conformance-needed)
-- **behavioral-requirements-keyword-levels**: Each behavioral requirement MUST state its level, mandatory, recommended or optional, with the RFC 2119 keywords. (claims: qa-mandatory-recommended-optional, act-rfc2119-terminology, rfc2119-must-absolute)
-- **behavioral-requirements-one-style**: An ingredient's behavioral requirements MUST all be written in one consistent style. (claim: qa-consistent-requirement-style)
+- **behavioral-requirements-keyword-levels**: Each behavioral requirement MUST carry an RFC 2119 keyword that indicates whether it is mandatory (MUST), recommended (SHOULD) or optional (MAY). (claims: qa-mandatory-recommended-optional, act-rfc2119-terminology, rfc2119-must-absolute)
+- **behavioral-requirements-one-style**: Every behavioral requirement MUST be written in one consistent style that tells it apart from the section's other text. (claim: qa-consistent-requirement-style)
 - **behavioral-requirements-named**: Each behavioral requirement SHOULD carry a name unique within the ingredient, in the form the team sets in its `requirement-name-format` setting, so a test can name the requirement it checks. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
 - **deprecated-features-identified**: A version of an ingredient SHOULD identify each feature it deprecates. (claim: qa-deprecated-features)
 - **security-and-privacy-considerations-stated**: An ingredient MUST state the security and privacy considerations of what it specifies. (claims: rfc7322-security-considerations-required, respec-privsec-section)
@@ -124,7 +142,7 @@
 
 - **if-appearance**: The ingredient for a visual component SHOULD carry an Appearance section that names the component's parts and their visual properties in writing, beside any design files. (claims: curtis-anatomy, curtis-specs-beyond-design-files)
 - **tmpl-appearance-properties**: The Appearance section MAY give a value for each property the team lists in its `appearance-properties` setting. (claim: curtis-anatomy)
-- **appearance-contrast-in-all-states**: The Appearance section SHOULD give text a contrast ratio of at least 4.5:1 and icons and component boundaries at least 3:1, in every interactive state. (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
+- **appearance-contrast-in-all-states**: The colours an Appearance section gives SHOULD keep text at a contrast ratio of at least 4.5:1, and icons and component boundaries at least 3:1, against their background in every interactive state. (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
 - **disabled-state-exempt-from-contrast**: A disabled state MAY fall below the contrast ratios `appearance-contrast-in-all-states` names. (claims: fluent-disabled-exempt, carbon-text-contrast-except-disabled)
 - **if-states**: The ingredient for an interactive component SHOULD carry a States section that documents its interaction states, a press state among them. (claims: hig-visionos-states, hig-press-state)
 - **tmpl-states-table**: The States section SHOULD cover each state in the team's `component-state-rows` setting that the component takes. (claims: hig-visionos-states, hig-press-state)
@@ -132,28 +150,28 @@
 ### Accessibility
 
 - **if-accessibility**: An ingredient MUST carry an Accessibility section. (claims: qa-accessibility-considered, wcag-name-role-value, carbon-wcag-aa-must)
-- **accessibility-role**: The Accessibility section MUST give the role each user interface part exposes to assistive technology. (claim: wcag-name-role-value)
+- **accessibility-role**: The Accessibility section MUST give the role each user interface part exposes, the role assistive technologies determine programmatically. (claim: wcag-name-role-value)
 - **accessibility-role-from-apg**: Where the ARIA Authoring Practices Guide has a pattern for the component, the role SHOULD be the one that pattern gives. (claim: apg-button-role)
 - **accessibility-label**: The Accessibility section MUST say how each user interface part gets its accessible name. (claims: wcag-name-role-value, apg-button-label)
-- **accessibility-state-announcements**: The Accessibility section MUST say how changes of state and status messages are exposed to assistive technology. (claims: wcag-name-role-value, wcag-status-messages)
+- **accessibility-state-announcements**: The Accessibility section MUST state how each change to the component's states is notified to assistive technologies, and how its status messages are exposed to them. (claims: wcag-name-role-value, wcag-status-messages)
 - **accessibility-keyboard-interaction**: The Accessibility section SHOULD give the keyboard interaction for each operable part. (claims: apg-button-keyboard, wcag-keyboard, carbon-keyboard)
 - **accessibility-focus-order-documented**: The Accessibility section SHOULD document how focus moves through the component. (claim: carbon-focus-flow-documented)
 - **per-platform-target-sizes**: The Accessibility section SHOULD give the minimum target size for each platform the ingredient targets, taken from that platform's own guidelines rather than one value for all. (claims: hig-control-size-table, hig-button-hit-region, android-touch-target-48dp, google-help-48dp-material, ms-touch-target-7-5mm, wcag-target-size-aa, wcag-target-size-aaa)
-- **tmpl-accessibility-options**: An Accessibility Options section SHOULD say how the component responds to the reduce-motion, increase-contrast and text-size settings, and how it conveys meaning without colour alone. (claims: hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast)
+- **tmpl-accessibility-options**: An Accessibility Options section SHOULD document which accessibility display options the component responds to: Reduce Motion (fewer automatic and repetitive animations, and motion triggered by interaction can be disabled unless it is essential), Increase Contrast (a higher-contrast colour scheme), Differentiate Without Color (information conveyed by more than colour alone) and, on Apple platforms, Dynamic Type (the systemwide text size); on the web, Reduce Motion and Increase Contrast are read with the `prefers-reduced-motion` and `prefers-contrast` media features. (claims: hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast)
 - **accessibility-options-include-text-size**: An ingredient that shows text SHOULD say in its Accessibility Options how that text enlarges to 200 percent, 140 percent on watchOS, without loss of content or function. (claims: wcag-resize-text-200, hig-text-200)
 
 ### Test vectors
 
 - **if-test-vectors**: An ingredient SHOULD carry a Conformance Test Vectors section of sample tests for its requirements. (claims: qa-sample-tests-good-practice, qa-test-assertions-good-practice, qa-good-practices-are-recommendations)
 - **tmpl-test-vector-id-format**: Each test vector SHOULD carry an ID unique within the ingredient, in the form the team sets in its `test-vector-id-format` setting. (claim: act-required-items)
-- **test-vectors-table**: Each test vector SHOULD pair an input with its expected outcome. (claims: act-example-input-expected, act-required-items)
-- **test-vectors-map-to-requirements**: Each test vector SHOULD name the requirement it checks. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
-- **test-vectors-cover-pass-fail-inapplicable**: The test vectors SHOULD include cases whose outcomes are passed, failed and inapplicable. (claim: act-examples-outcomes)
+- **test-vectors-table**: The Conformance Test Vectors SHOULD give, for each vector, its identifier, the requirements it tests, its input and its expected outcome. (claims: act-example-input-expected, act-required-items, qa-test-assertion-derived-from-requirements)
+- **test-vectors-map-to-requirements**: Each test vector SHOULD name the named requirements of the Behavioral Requirements section it tests. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
+- **test-vectors-cover-pass-fail-inapplicable**: The Conformance Test Vectors SHOULD give each requirement vectors whose expected outcome is passed, failed and inapplicable. (claim: act-examples-outcomes)
 
 ### Edge cases and scope
 
 - **if-edge-cases**: An ingredient SHOULD carry an Edge Cases section that defines how errors are handled. (claims: qa-error-handling, qa-good-practices-are-recommendations)
-- **assumptions-and-limitations-stated**: An ingredient SHOULD state its assumptions, its limitations and its known issues. (claims: act-assumptions, govuk-known-issues, hupe-known-issues, hupe-honest-gaps)
+- **assumptions-and-limitations-stated**: An ingredient SHOULD list its known assumptions, limitations and exceptions, and its known issues. (claims: act-assumptions, govuk-known-issues, hupe-known-issues, hupe-honest-gaps)
 - **out-of-scope-cases-stated**: An ingredient SHOULD state what is out of its scope. (claim: qa-define-scope)
 
 ### Configuration and platforms
@@ -166,12 +184,12 @@
 
 ### Logging, localization, feature flags, analytics and privacy
 
-- **tmpl-logging-subsystem-category**: Where an ingredient carries a Logging section on Apple platforms, it SHOULD name the subsystem and category its messages are logged under, in a naming convention of the team's choice. (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
+- **tmpl-logging-subsystem-category**: Where an ingredient's Logging section names a subsystem and a category on Apple platforms, they SHOULD carry Apple's meaning: the subsystem a large functional area of the app, the category a component or module within it, in a naming convention of the team's choice. (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
 - **tmpl-localization-table**: A Localization section SHOULD give each user-facing string its key, its default English text and the context it is used in, for the translator. (claim: android-string-context)
 - **tmpl-feature-flags-table**: A Feature Flags section MUST give each flag's key and its default value. (claim: openfeature-flag-key-default)
-- **analytics-event-names-fit-platform-limits**: An Analytics section SHOULD name each event in letters, digits and underscores, starting with a letter and with no dot, and, for an event sent to Firebase or Google Analytics, in 1 to 40 of them. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
+- **analytics-event-names-fit-platform-limits**: An Analytics section SHOULD name each event only in letters, digits and underscores, starting with a letter and with no dot, and, for an event sent to Firebase or Google Analytics, in at most 40 of them. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
 - **tmpl-privacy-fields**: A Privacy section SHOULD say what data is collected, where it is stored, how it is transmitted and how long it is retained, where collected means sent off the device and kept longer than needed to service the request in real time. (claims: apple-collect-definition, play-encryption-in-transit)
-- **privacy-states-none-collected**: An ingredient that collects no data SHOULD say so in its Privacy section. (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
+- **privacy-states-none-collected**: The Privacy section of an ingredient that collects no data SHOULD say that no data is collected. (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
 - **privacy-states-encryption-in-transit**: The Privacy section SHOULD say whether collected data is encrypted in transit. (claim: play-encryption-in-transit)
 
 ### Design decisions, compliance and change history
@@ -179,11 +197,11 @@
 - **if-design-decisions**: An ingredient SHOULD record its significant design decisions in a Design Decisions section, as a collection of short records. (claim: nygard-adr-collection)
 - **tmpl-design-decisions-approved**: Each design decision SHOULD carry its status: proposed until its stakeholders agree, accepted once they do. (claim: nygard-adr-status)
 - **if-compliance**: An ingredient SHOULD carry a Compliance section that reports the outcome of each check it was judged against. (claim: act-examples-outcomes)
-- **compliance-status-includes-inapplicable**: A Compliance outcome SHOULD be one of passed, failed and inapplicable. (claim: act-examples-outcomes)
+- **compliance-status-includes-inapplicable**: The Compliance status values SHOULD include inapplicable, for a check that does not apply to the ingredient, beside passed and failed, so that such a check is reported inapplicable, not passed. (claim: act-examples-outcomes)
 - **if-change-history**: An ingredient SHOULD end with a Change History, marked non-normative, that records a version for each merged change. (claims: act-change-history-non-normative, curtis-versions-per-merge, hig-change-log)
 - **change-history-iso-dates**: Each Change History date SHOULD be written in the ISO 8601 form YYYY-MM-DD. (claims: keepachangelog-iso-date, rfc3339-iso-profile)
 - **change-history-latest-first**: The Change History SHOULD list the latest version first. (claims: keepachangelog-latest-first, hig-change-log)
-- **released-version-immutable**: The content of a released version MUST NOT be changed; a change is released as a new version. (claim: semver-release-immutable)
+- **released-version-immutable**: Once a version of an ingredient is released, its contents MUST NOT be modified, and any modification MUST be released as a new version. (claim: semver-release-immutable)
 
 ## Slots
 
@@ -200,23 +218,63 @@
 
 ### Saying a section has nothing to say
 
-A required section with nothing to say keeps its heading and one line, such as "This component has no user interface, so it has no accessibility requirements of its own." A platform with nothing to add gets one line under Platform Notes, such as "tvOS: no additional considerations." A rendered form, such as a compiled skill, may drop the empty section; the source keeps it, so a reader can tell "nothing to say" from "forgotten".
+- Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no user data is collected or shared (Google Play's Data safety form).
+- Name every targeted platform in `## Platform Notes`, and give the line to a platform with nothing extra, so a reader sees it was considered.
+- For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it and why, for example "Not applicable: this ingredient has no user interface; it is a background sync service."
+- A line is not a heading with nothing under it: an empty section reads as an omission.
+- Keep the line in the source even where a published or rendered form drops the empty section, as the RFC Editor does with an empty IANA section at publication and GOV.UK's template does with empty fields on its website, so that a reader of the source can tell a deliberate "none" from an omission.
+
+### Accessibility for UI and infrastructure ingredients
+
+The role, the label and the state announcements apply to UI ingredients. A role here is the role or, on Apple platforms, the trait the component exposes (for example, button, heading, text field), the role assistive technologies determine programmatically. State announcements cover each change to the component's states (for example, loading, disabled). An infrastructure ingredient has no role to give: its `## Accessibility` section says that accessibility is out of scope for it, and why, rather than stand empty, following `inapplicable-section-stated-not-omitted`.
 
 ### Giving target sizes per platform
 
-Each platform publishes its own figures, so one number for all is wrong on at least one of them:
+Each platform publishes its own figures, so one number for all is wrong on at least one of them. Apple gives a default and a minimum control size for each platform:
 
 | Platform | Minimum target |
 |----------|----------------|
-| iOS, iPadOS, macOS, tvOS, watchOS | the default and minimum control sizes Apple gives for that platform; a button hit region of at least 44x44 pt |
-| visionOS | a button hit region of at least 60x60 pt |
-| Android | 48x48 dp |
-| Windows | a 7.5 mm square (40x40 px at 135 PPI and 1.0x scale) |
-| Web | 24x24 CSS px at WCAG 2.2 Level AA; 44x44 CSS px at Level AAA |
+| iOS, iPadOS | control size 44x44 pt by default, 28x28 pt at minimum; a button hit region of at least 44x44 pt |
+| macOS | control size 28 pt by default, 20 pt at minimum; a button hit region of at least 44x44 pt |
+| tvOS | control size 66 pt by default, 56 pt at minimum |
+| visionOS | control size 60 pt by default, 28 pt at minimum; a button hit region of at least 60x60 pt |
+| watchOS | control size 44 pt by default, 28 pt at minimum |
+| Android | 48x48 dp, 8 dp apart |
+| Windows | a 7.5 mm square (40x40 pixels at 135 PPI and 1.0x scale) |
+| Web | 24 by 24 CSS pixels at WCAG 2.2 Level AA; 44 by 44 CSS pixels at Level AAA |
+
+The template's `## Platform Notes` lists SwiftUI, Compose, React/Web, AppKit / UIKit and WinUI 3. Give an entry for each platform the ingredient targets among them, since each platform's own guidelines differ: Apple, Android and Windows each set their own control and touch-target sizes.
+
+### Edge cases, scope and assumptions
+
+The template's `## Edge Cases` section is one place to keep them: it can also list the ingredient's known assumptions, limitations and exceptions, and say which cases are out of scope, and why, so a reader knows each gap was a decision.
+
+### Filling the template's tables
+
+- Conformance Test Vectors: the template's table is `| ID | Requirements | Input | Expected |`, each vector's identifier, the named requirements of `## Behavioral Requirements` it tests in its Requirements column (the template's `do-something`), its input and its expected outcome.
+- Localization: the template's table is `| String Key | Default (en) | Context |`, each string's Context describing where the string is used, for the translator.
+- Accessibility Options: the template's table is `| Option | Behavior |`, with rows for Reduce Motion, Increase Contrast, Differentiate Without Color and, on Apple platforms that offer it, Dynamic Type (text the person resizes).
+- Logging: the template's line is Subsystem `{{bundle_id}}` and Category `ComponentName`; both are optional on Apple's Logger.
+- Privacy: data counts as collected when it is sent off the device and kept longer than servicing the request in real time needs, rather than processed ephemerally, in memory only.
+- Design Decisions: the template's entry ends with **Approved**: yes | pending. Pending is Nygard's proposed, kept until its stakeholders agree; yes is his accepted.
 
 ### Checking the structure with a tool
 
-A heading-structure rule such as markdownlint's MD043 holds a set of files to one list of headings, with wildcards for optional runs, and reports a file whose headings differ. A custom markdownlint rule or a Vale `occurrence` or `script` check can count sections or look for a missing one. A JSON Schema with `required` and `prefixItems` can check frontmatter fields and an ordered section list once they are extracted.
+An ingredient's structure can be checked by a tool rather than by a reader: its headings against a fixed list (markdownlint's MD043, whose wildcards `*`, `+` and `?` stand for unspecified headings), a required heading's absence (Vale's occurrence check), a missing required section or a section with no heading (as ReSpec lints a specification), and named optional sections by a custom rule (markdownlint custom rules, Vale's script check); its frontmatter fields with JSON Schema's `required`, and its section order with `prefixItems` once the sections are parsed into an ordered array, since a schema cannot check the order of an object's keys. A tool can also warn when an ingredient uses RFC 2119 keywords but has no `## Behavioral Requirements` section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing.
+
+| Check | Tool | Limit |
+|---|---|---|
+| Frontmatter comes first | Any front-matter reader (Jekyll and its kin) | It is the first thing in the file, valid YAML between triple-dashed lines |
+| Required frontmatter fields | JSON Schema `required` | Checks presence only; key order cannot be checked, since objects are unordered |
+| `type: ingredient` | JSON Schema `const` | |
+| UI-only sections for UI ingredients | JSON Schema `if` / `then` / `else` | One schema applies the UI checks and skips them for infrastructure ingredients |
+| Section order | JSON Schema `prefixItems` | Only once the sections are parsed into an ordered array |
+| Heading list | markdownlint MD043 | Unspecified headings as wildcards: `*` zero or more, `+` one or more, `?` exactly one |
+| Named optional sections, H1 equals the title | markdownlint custom rule, Vale `script` | Custom code |
+| A required heading is present | Vale `occurrence` with `min` | |
+| RFC 2119 keywords with no `## Behavioral Requirements` | A custom rule, as ReSpec does for a conformance section | |
+| The document starts with an H1 | markdownlint MD041 | Does not compare the H1 with the front-matter `title` |
+| One top-level heading | markdownlint MD025 | Treats a front-matter `title` as the H1, so by default flags the `# Title` after it |
 
 ## Examples
 
@@ -231,51 +289,124 @@
 A test vector that names the requirement it checks and pairs an input with its expected outcome:
 
 ```markdown
-| ID | Requirement | Input | Expected |
-|----|-------------|-------|----------|
-| tv-01 | ordered-list | three messages arrive in order | they are shown in arrival order (passed) |
+| ID | Requirements | Input | Expected |
+|----|--------------|-------|----------|
+| tv-01 | ordered-list | three messages arrive in order | they are shown in arrival order: passed |
 | tv-02 | ordered-list | the list is empty | inapplicable |
 ```
 
+Conformance test vectors with all three outcomes for one requirement, their IDs in another form the team's `test-vector-id-format` might set:
+
+```markdown
+| ID | Requirements | Input | Expected |
+|----|--------------|-------|----------|
+| toggle-001 | announces-state | A screen reader focuses the toggle while it is on | "On" is announced: passed |
+| toggle-002 | announces-state | A screen reader focuses the toggle while it is off | The toggle announces nothing when focused: failed |
+| toggle-003 | announces-state | The toggle is hidden from the accessibility tree by its container | inapplicable |
+```
+
+A States table for a toggle that can be hovered and selected, where the team's `component-state-rows` lists those states:
+
+```markdown
+| State | Appearance change |
+|-------|-------------------|
+| Default | Track grey, thumb left |
+| Hover | Track one step darker |
+| Pressed | Thumb grows 10% |
+| Selected | Track accent color, thumb right |
+| Disabled | 40% opacity, no hover or press |
+| Focused | 2pt focus ring outside the track |
+```
+
+An Accessibility Options section:
+
+```markdown
+| Option | Behavior |
+|--------|----------|
+| Reduce Motion | The thumb moves without animation |
+| Increase Contrast | The track uses the high-contrast palette |
+| Differentiate Without Color | The on state also shows a check mark in the thumb |
+| Dynamic Type | The label grows with the person's text size |
+```
+
+A Localization section:
+
+```markdown
+| String Key | Default (en) | Context |
+|------------|--------------|---------|
+| `toggle.label.notifications` | Notifications | Label beside the toggle on the settings screen |
+```
+
+A Feature Flags section, in the template's table, each flag with its key and its default:
+
+```markdown
+| Flag Key | Default | Description |
+|----------|---------|-------------|
+| `{{app_prefix}}.component_name` | `true` | Enables this component |
+```
+
+A Logging section, in the template's line:
+
+```markdown
+Subsystem: `{{bundle_id}}` | Category: `ComponentName`
+```
+
 A Privacy section for a component that collects nothing:
 
 ```markdown
 ## Privacy
 
-This component collects no data: nothing leaves the device.
-```
-
-Analytics event names that fit Firebase and Google Analytics, and one that does not:
-
-```markdown
-- `chat_message_sent` fits.
-- `chat.message.sent` does not: a dot is not allowed.
+- **Data collected**: None
+- **Storage**: None
+- **Transmission**: No data leaves the device
+- **Retention**: None
+- **Encryption in transit**: Not applicable: nothing is transmitted
+```
+
+Event names that Firebase Analytics accepts:
+
+```markdown
+| Event | Properties | When |
+|-------|------------|------|
+| `toggle_viewed` | `{}` | Component appears on screen |
+| `toggle_changed` | `{ value: boolean }` | User changes the toggle |
+```
+
+A name such as `chat_message_sent` fits too; `chat.message.sent` does not, since a dot is not allowed.
+
+A Design Decisions entry with its status, in the template's form, where pending stands for proposed:
+
+```markdown
+**Decision**: The toggle animates its thumb over 150 ms.
+**Rationale**: Matches the platform switch.
+**Approved**: pending
 ```
 
 ## What a reviewer looks for
 
 ### The file and its sections
 
+- Frontmatter first, complete, `type: ingredient`, and the H1 equal to the `title`.
 - Frontmatter missing a field the team's `ingredient-required-fields` setting lists.
-- An H1 that differs from the frontmatter `title`.
-- Sections out of the order the team's `ingredient-section-order` setting gives, or under a heading the list does not use.
+- Sections out of the order the team's `ingredient-section-order` setting gives, or a present section not under its specified heading and level, or one left empty without a one-line "none".
 - A required section, such as Accessibility for a component with no user interface, dropped instead of kept with one line saying there is nothing to say.
 - Requirement keywords in informative text, or informative text not labelled.
 
 ### Content
 
-- A States section missing a state from the team's `component-state-rows` setting that the component takes.
-- Platform Notes without an entry for each targeted platform.
 - An Overview that does not say what the component is, when to use it, when not to use it, or how it helps users.
 - Behavioral requirements without keywords, in mixed styles, or without names in the team's form.
 - No statement of security and privacy considerations.
-- Appearance contrast given for the default state only.
-- An Accessibility section without role, name, state announcements, keyboard interaction or focus order, or with one target size for every platform.
-- Test vectors without expected outcomes, without the requirement they check, or with no failed or inapplicable case.
-- A deep link through a custom URL scheme where a universal link or App Link would serve.
-- Analytics event names with dots, or, for Firebase or Google Analytics, longer than 40 characters.
+- States that leave out a state the component takes from the team's `component-state-rows` setting, hover and selected among them where they apply, or contrast that does not hold in each interactive state.
+- Accessibility that does not give role, label, how state changes are announced, keyboard interaction, focus order and a target size per platform, not one value; and, for an infrastructure ingredient, why accessibility is out of scope.
+- An ingredient that shows text without `## Accessibility Options` carrying its 200 percent text resizing.
+- Test vectors without expected outcomes, without the requirements they test, or with no failed or inapplicable case.
+- Edge cases that do not list assumptions, limitations and exceptions, and what is out of scope and why.
+- Platform specifics not taken from the platform: verified https deep links rather than a custom URL scheme, Firebase-valid event names with no dots and, for Firebase or Google Analytics, at most 40 characters, Apple's meaning for subsystem and category, an entry per targeted platform.
+- Privacy that does not say what is collected, kept, transmitted and whether it is encrypted in transit, even when the answer is none.
 - A feature flag without its default.
-- A Change History with dates outside ISO 8601, oldest first, or a released version edited.
+- Design decisions without their status; compliance rows without `inapplicable` for a check that does not apply.
+- A Change History without a row per version with ISO 8601 dates, listed oldest first, or with a released version edited in place.
 
 ## A complete review must establish
 
@@ -283,6 +414,7 @@
 - Every SHOULD rule was checked, and is kept or the review says why not: `if-frontmatter-complete`, `if-title-heading`, `if-section-order`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `normative-and-informative-distinguished`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `component-research-summarized`, `behavioral-requirements-named`, `deprecated-features-identified`, `if-appearance`, `appearance-contrast-in-all-states`, `if-states`, `tmpl-states-table`, `accessibility-role-from-apg`, `accessibility-keyboard-interaction`, `accessibility-focus-order-documented`, `per-platform-target-sizes`, `tmpl-accessibility-options`, `accessibility-options-include-text-size`, `if-test-vectors`, `tmpl-test-vector-id-format`, `test-vectors-table`, `test-vectors-map-to-requirements`, `test-vectors-cover-pass-fail-inapplicable`, `if-edge-cases`, `assumptions-and-limitations-stated`, `out-of-scope-cases-stated`, `if-configuration`, `configuration-marks-required-and-defaults`, `if-platform-notes`, `platform-notes-none-stated`, `deep-links-use-verified-https-links`, `tmpl-logging-subsystem-category`, `tmpl-localization-table`, `analytics-event-names-fit-platform-limits`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `if-design-decisions`, `tmpl-design-decisions-approved`, `if-compliance`, `compliance-status-includes-inapplicable`, `if-change-history`, `change-history-iso-dates`, `change-history-latest-first`
 - Every MAY rule used is applied as written: `informative-sections-labelled`, `section-structure-machine-checked`, `requirement-keywords-without-section-flagged`, `tmpl-appearance-properties`, `disabled-state-exempt-from-contrast`
 - Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.
+- Each finding names the section it is in and the rule it breaks.
 
 A review passes when it establishes every item above.
 
@@ -293,24 +425,24 @@
 - `if-frontmatter-complete`: the frontmatter holds every field the team's `ingredient-required-fields` setting lists.
 - `if-title-heading`: the H1 and the frontmatter `title` are the same text.
 - `if-section-order`: the sections follow the order the team's `ingredient-section-order` setting gives.
-- `short-required-core-labelled-optional-rest`: the section list keeps few sections required and labels the rest optional.
-- `present-section-uses-specified-heading`: each section carried uses the heading the list specifies.
-- `inapplicable-section-stated-not-omitted`: a required section with nothing to say, such as Accessibility for a component with no user interface, is kept with one line saying so.
-- `informative-sections-labelled`: an informative section may open with a non-normative label.
-- `normative-and-informative-distinguished`: normative and informative text are told apart, with no requirement keywords in informative text.
-- `section-structure-machine-checked`: the headings and order may be checked by a tool.
-- `requirement-keywords-without-section-flagged`: keywords with no requirements section may be flagged.
+- `short-required-core-labelled-optional-rest`: the section list keeps few sections required and labels every section either required or optional, so every optional section can be found.
+- `present-section-uses-specified-heading`: each present section uses its specified heading and heading level.
+- `inapplicable-section-stated-not-omitted`: a section carried with nothing to say, such as Accessibility for a component with no user interface, says so in one line and is kept in the source.
+- `informative-sections-labelled`: a section that states no requirements may be marked "This section is non-normative."
+- `normative-and-informative-distinguished`: normative and informative text are told apart, and any section marked non-normative states no requirement and uses no requirement keyword.
+- `section-structure-machine-checked`: the heading list, required headings, frontmatter schema and ordered sections may be checked by a tool.
+- `requirement-keywords-without-section-flagged`: RFC 2119 keywords with no `## Behavioral Requirements` section may be flagged by a tool.
 
 ### Overview and requirements
 
-- `if-overview`: an Overview describes the component and its scope.
+- `if-overview`: an Overview describes what the component is and the scope it covers.
 - `overview-states-when-to-use`: the Overview says when to use the component.
 - `overview-states-when-not-to-use`: the Overview says when not to use it and, where known, what to use instead.
-- `overview-states-why-to-use`: the Overview says in one line how the component helps users.
+- `overview-states-why-to-use`: the Overview says why the component should be used, in one line on how it helps users.
 - `component-research-summarized`: the research behind the component is summarised.
 - `if-behavioral-requirements`: a Behavioral Requirements section states what conformance requires.
-- `behavioral-requirements-keyword-levels`: each requirement states its level with an RFC 2119 keyword.
-- `behavioral-requirements-one-style`: the requirements share one style.
+- `behavioral-requirements-keyword-levels`: every requirement carries an RFC 2119 keyword giving its level: MUST, SHOULD or MAY.
+- `behavioral-requirements-one-style`: every requirement is written in the same style, set apart from the section's other text.
 - `behavioral-requirements-named`: each requirement has a unique name in the team's `requirement-name-format`.
 - `deprecated-features-identified`: each deprecated feature is identified.
 - `security-and-privacy-considerations-stated`: the security and privacy considerations are stated.
@@ -319,30 +451,30 @@
 
 - `if-appearance`: a visual component's ingredient names its parts and their visual properties in writing.
 - `tmpl-appearance-properties`: values may be given for each property in the team's `appearance-properties`.
-- `appearance-contrast-in-all-states`: text reaches 4.5:1 and icons and boundaries 3:1 in every interactive state.
+- `appearance-contrast-in-all-states`: the colours given keep text at 4.5:1 and icons and boundaries at 3:1 against their background in every interactive state.
 - `disabled-state-exempt-from-contrast`: a disabled state may fall below those ratios.
 - `if-states`: an interactive component's ingredient documents its states, a press state among them.
 - `tmpl-states-table`: the States section covers each state in the team's `component-state-rows` that the component takes.
 - `if-accessibility`: an Accessibility section is present.
-- `accessibility-role`: each part's role is given.
+- `accessibility-role`: each part's role, the one assistive technologies determine programmatically, is given.
 - `accessibility-role-from-apg`: the role matches the APG pattern where one exists.
 - `accessibility-label`: how each part gets its accessible name is given.
-- `accessibility-state-announcements`: how state changes and status messages are exposed is given.
+- `accessibility-state-announcements`: how each change of state, such as loading or disabled, is notified, and how status messages are exposed, is given.
 - `accessibility-keyboard-interaction`: the keyboard interaction for each operable part is given.
 - `accessibility-focus-order-documented`: the flow of focus is documented.
 - `per-platform-target-sizes`: a minimum target size is given per targeted platform, from that platform's guidelines.
-- `tmpl-accessibility-options`: the response to reduce-motion, increase-contrast and text-size settings, and meaning beyond colour, are given.
+- `tmpl-accessibility-options`: the response to Reduce Motion, Increase Contrast, Differentiate Without Color and, on Apple platforms, Dynamic Type is documented.
 - `accessibility-options-include-text-size`: text enlarges to 200 percent, 140 percent on watchOS, without loss.
 
 ### Test vectors, edge cases and scope
 
 - `if-test-vectors`: a Conformance Test Vectors section of sample tests is present.
 - `tmpl-test-vector-id-format`: each vector has a unique ID in the team's `test-vector-id-format`.
-- `test-vectors-table`: each vector pairs an input with its expected outcome.
-- `test-vectors-map-to-requirements`: each vector names the requirement it checks.
-- `test-vectors-cover-pass-fail-inapplicable`: the vectors include passed, failed and inapplicable outcomes.
+- `test-vectors-table`: each vector gives its identifier, the requirements it tests, its input and its expected outcome.
+- `test-vectors-map-to-requirements`: each vector names the named requirements it tests.
+- `test-vectors-cover-pass-fail-inapplicable`: each requirement has vectors expecting passed, failed and inapplicable.
 - `if-edge-cases`: an Edge Cases section defines how errors are handled.
-- `assumptions-and-limitations-stated`: assumptions, limitations and known issues are stated.
+- `assumptions-and-limitations-stated`: the known assumptions, limitations, exceptions and known issues are listed.
 - `out-of-scope-cases-stated`: what is out of scope is stated.
 
 ### Configuration, platforms and links
@@ -355,36 +487,56 @@
 
 ### Logging, localization, flags, analytics and privacy
 
-- `tmpl-logging-subsystem-category`: an Apple Logging section names its subsystem and category.
+- `tmpl-logging-subsystem-category`: any subsystem named is a large functional area and any category a component or module within it.
 - `tmpl-localization-table`: each string has its key, default English text and context.
 - `tmpl-feature-flags-table`: each flag has its key and default.
-- `analytics-event-names-fit-platform-limits`: event names use letters, digits and underscores, start with a letter, and run 1 to 40 characters where sent to Firebase or Google Analytics.
+- `analytics-event-names-fit-platform-limits`: every event name has only letters, digits and underscores, starting with a letter, and at most 40 characters where sent to Firebase or Google Analytics.
 - `tmpl-privacy-fields`: data collected, storage, transmission and retention are given.
-- `privacy-states-none-collected`: an ingredient that collects nothing says so.
+- `privacy-states-none-collected`: the Privacy section of an ingredient that collects no data says that none is collected.
 - `privacy-states-encryption-in-transit`: whether collected data is encrypted in transit is said.
 
 ### Decisions, compliance and history
 
 - `if-design-decisions`: significant decisions are recorded as short records.
-- `tmpl-design-decisions-approved`: each decision carries its status.
+- `tmpl-design-decisions-approved`: each decision carries its status, proposed until its stakeholders agree, then accepted.
 - `if-compliance`: a Compliance section reports each check's outcome.
-- `compliance-status-includes-inapplicable`: each outcome is passed, failed or inapplicable.
+- `compliance-status-includes-inapplicable`: a check that does not apply is reported inapplicable, not passed.
 - `if-change-history`: a non-normative Change History records a version per merged change.
 - `change-history-iso-dates`: each date is YYYY-MM-DD.
 - `change-history-latest-first`: the latest version is listed first.
-- `released-version-immutable`: no released version's content is changed.
+- `released-version-immutable`: no released version's contents are modified; a modification is released as a new version.
 
 ## Rationale
 
 This part is informative: it gives the reasons and sources behind the rules.
 
 - **The team sets the lists.** JSON Schema's `required` names the properties an object must carry while leaving the rest optional, and the ACT Rules Format and RFC 7322 each name their required items and mark the rest optional. None of them says which fields or sections an ingredient holds, so the field list, the section order, the requirement-name and test-vector-ID forms, the appearance properties and the state list are slots the team fills.
-- **A short required core.** RFC 2119 keeps imperatives for where they are needed and defines MAY as truly optional; the W3C QA Framework asks that optional features be identified; Nathan Curtis warns against delaying work with guidelines. Overview, Behavioral Requirements, Accessibility and the security and privacy statement stand at MUST because RFC 7322, the QA Framework, WCAG and ReSpec each require their counterpart.
-- **Say nothing in one line.** RFC 8126 asks for an explicit "no actions" statement and keeps empty sections, which the RFC Editor may later remove; Apple's guidelines say "no additional considerations" where a platform adds nothing.
-- **Each platform sets its own sizes.** Apple, Android, Windows and WCAG publish different minimum targets, and Apple's differ by platform, so one figure is wrong somewhere. Apple strongly recommends universal links over custom URL schemes, which it names a potential attack vector, and Android verifies App Links against the app's own website.
-- **Names that the platform accepts.** Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics does not process an event whose name is longer.
-- **Tests from requirements.** The ACT Rules Format pairs each example with its expected outcome and asks for passed, failed and inapplicable cases; the QA Framework derives test assertions from requirements.
-- **A record of changes.** Keep a Changelog lists the latest version first with ISO dates, Semantic Versioning forbids changing a released version, and the ACT Rules Format marks its change history non-normative.
+- **A short required core.** `if-section-order`, `short-required-core-labelled-optional-rest`: specification style guides and design-system templates fix an order of named sections so readers and tools can navigate them, but RFC 7322 only strongly recommends its order inside the body, the RFC series and the ACT Rules Format require only some of their sections and label the rest optional, and an experienced design-doc author warns that a template serves clarity, not the other way round. RFC 2119 keeps imperatives for where they are needed and defines MAY as truly optional; Nathan Curtis warns against delaying work with guidelines. Labelling each section required or optional lets a reader find every optional one, as W3C asks of optional features; it is a SHOULD because the sources recommend it for their own formats rather than require it of every template. Overview, Behavioral Requirements, Accessibility and the security and privacy statement stand at MUST because RFC 7322, the QA Framework, WCAG and ReSpec each require their counterpart.
+- **Fixed headings.** `present-section-uses-specified-heading`: PatternFly fixes each section's heading and level so information sits in consistently named sections; a renamed heading hides the section from readers and from heading checks such as markdownlint's MD043 and ReSpec's lint.
+- **Say nothing in one line.** `inapplicable-section-stated-not-omitted`, `platform-notes-none-stated`, `privacy-states-none-collected`: IANA asks that a section with nothing to say be kept and say so, so that a later reader can tell a deliberate "none" from a section that was simply left out; Apple does the same for a platform with nothing extra and Google Play for an app that collects no data. They are SHOULD because GOV.UK and the RFC Editor drop such sections from what they publish, so the practice is one of drafting, not of every rendered form.
+- **Gaps as decisions.** `out-of-scope-cases-stated`, and the out-of-scope line of an infrastructure ingredient's Accessibility section: RFC 3552 requires its authors to say what is out of scope and why, so a reader knows the gap was a decision; SHOULD here, since that requirement is the IETF's for its security sections.
+- **Choosing the component.** `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`: GOV.UK's template asks when to use a component and when not to, and PatternFly's asks how it is used, when and why, so a reader can choose the right component before reading its rules. Only the description is required by GOV.UK; the rest are prompts, hence SHOULD.
+- **Contrast in every state.** `appearance-contrast-in-all-states`: Fluent requires 4.5:1 text and 3:1 icon contrast in every interactive state, because a state change that drops contrast makes the control unreadable in that state.
+- **A row per state.** `tmpl-states-table`: Apple requires a press state so a button does not feel unresponsive, and Flutter's and Material's state lists include hover and selected, and Fluent's includes selected; a row per state lets a builder style each one. SHOULD, because which states apply depends on the component.
+- **Roles from APG.** `accessibility-role-from-apg`: APG states the role for each pattern, so the role need not be invented; SHOULD, since a component may have no APG pattern or a platform name for the role.
+- **Each platform sets its own sizes.** `per-platform-target-sizes`, `if-platform-notes`: Apple asks for each platform's recommended minimum control size so controls are comfortable to tap and click; the platforms disagree on the value (Apple by platform, Android 48dp, Windows 40px, WCAG 24px at AA and 44px at AAA), so one value is wrong for most of them and each targeted platform needs its own entry. They are SHOULD because Apple and Android recommend rather than require their sizes.
+- **Keyboard beside roles.** `accessibility-keyboard-interaction`: APG's Button pattern documents keyboard interaction beside roles, states and properties, so a keyboard user's path is specified with the rest; SHOULD, since that is one APG page's layout.
+- **Tests from requirements.** `test-vectors-table`, `tmpl-test-vector-id-format`, `test-vectors-map-to-requirements`: a test assertion carries a unique identifier and names the precise normative statement it tests (OASIS), and is derived from the requirements (W3C), so a failing vector points at its requirement in a bug report. SHOULD, since OASIS and W3C give these as recommendation and good practice, and the Committee Note only recommends universal uniqueness.
+- **Three outcomes.** `test-vectors-cover-pass-fail-inapplicable`, `compliance-status-includes-inapplicable`: W3C's ACT and EARL outcome vocabularies include "inapplicable", so a check that cannot apply is not reported as a pass; SHOULD, since ACT requires the three outcomes only of its own rules.
+- **Where a rule stops.** `assumptions-and-limitations-stated`: an ACT rule must list its known assumptions, limitations and exceptions, so an implementer knows where the rule stops; SHOULD here, since that requirement is ACT's for its own rules.
+- **Verified links.** `deep-links-use-verified-https-links`: Apple strongly recommends universal links over custom URL schemes, which are a potential attack vector, and Android recommends App Links, verified against the app's own website; both are recommendations, hence SHOULD.
+- **Context for translators.** `tmpl-localization-table`: Android asks that each string's context be described, because it is invaluable to the translator and gives a better translation; SHOULD, as Android's own advice.
+- **Display options.** `tmpl-accessibility-options`: Apple asks apps to respond to Reduce Motion and Increase Contrast and not to convey information by color alone, and WCAG forbids color as the only means; the web reads the same settings through media features, so one table covers every platform. SHOULD, because which options apply depends on the component.
+- **Names that the platform accepts.** `analytics-event-names-fit-platform-limits`: Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics does not process an event whose name is longer.
+- **The stores' privacy questions.** `tmpl-privacy-fields`, `privacy-states-encryption-in-transit`: Apple counts data as collected only when it leaves the device and is kept longer than the request needs, and Google Play defines ephemeral processing and asks whether data is encrypted in transit, so these fields answer the stores' privacy questions.
+- **Context for log messages.** `tmpl-logging-subsystem-category`: Apple defines subsystem and category so that each message carries the context of its functional area; SHOULD, since both are optional on Apple's Logger and other platforms name them differently.
+- **Decision status.** `tmpl-design-decisions-approved`: a decision record carries its status, proposed until the stakeholders agree and accepted after (Nygard), so a reader can tell an agreed decision from a proposal. SHOULD, since the source is one practitioner's practice.
+- **A record of changes.** `change-history-iso-dates`: Keep a Changelog recommends ISO 8601 dates, an international standard, so every reader reads a date the same way; SHOULD, as Keep a Changelog's own recommendation. Keep a Changelog also lists the latest version first, and the ACT Rules Format marks its change history non-normative.
+- **One requirement style.** `behavioral-requirements-one-style`: the W3C QA Framework requires requirements to be written in one consistent style, with an explanation of how to tell them apart from other text, so a reader and a tool can find every requirement; it states this as a requirement, hence MUST.
+- **Name, role and state.** `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`: WCAG 2.2 Level A requires that every user interface component's name and role be programmatically determinable and that changes to its states be notified to assistive technologies, and Level AA that status messages be exposed to them; an ingredient that leaves any of these out leaves the builder to guess what WCAG requires, hence MUST.
+- **Flags need a default.** `tmpl-feature-flags-table`: OpenFeature's flag evaluation API takes a flag key and a default value on every evaluation, so a flag documented without either cannot be evaluated as written.
+- **Released means fixed.** `released-version-immutable`: Semantic Versioning forbids changing a released version, so every reader of a version sees the same text.
+- **Checks a tool can decide.** `section-structure-machine-checked`: a structural check a tool can decide (headings, required fields, order) need not be left to a reader; MD043's wildcards `*`, `+` and `?` stand for unspecified headings; a custom rule can name an optional section.
 
 ## References
 
@@ -394,9 +546,13 @@
 - [RFC 8126: Guidelines for Writing an IANA Considerations Section in RFCs](https://www.rfc-editor.org/rfc/rfc8126.txt) (IETF)
 - [RFC 2119: Key words for use in RFCs to Indicate Requirement Levels](https://www.rfc-editor.org/rfc/rfc2119.txt) (IETF)
 - [RFC 3339: Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.txt) (IETF)
+- [RFC 3552: Guidelines for Writing RFC Text on Security Considerations](https://www.rfc-editor.org/rfc/rfc3552) (IETF)
 - [QA Framework: Specification Guidelines](https://www.w3.org/TR/qaframe-spec/) (W3C)
 - [Accessibility Conformance Testing (ACT) Rules Format 1.1](https://www.w3.org/TR/act-rules-format/) (W3C)
+- [Evaluation and Report Language (EARL) 1.0 Schema](https://www.w3.org/TR/EARL10-Schema/) (W3C)
+- [Test Assertions Guidelines Version 1.0 (Committee Note 02)](http://docs.oasis-open.org/tag/guidelines/v1.0/cn02/guidelines-v1.0-cn02.html) (OASIS)
 - [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) (W3C)
+- [Media Queries Level 5](https://www.w3.org/TR/mediaqueries-5/) (W3C)
 - [Button Pattern (ARIA Authoring Practices Guide)](https://www.w3.org/WAI/ARIA/apg/patterns/button/) (W3C)
 - [ReSpec Documentation](https://respec.org/docs/) (ReSpec)
 - [Semantic Versioning 2.0.0](https://semver.org/) (semver.org)
@@ -406,22 +562,34 @@
 - [Button: Nunjucks macro options](https://design-system.service.gov.uk/components/button/nunjucks/) (GOV.UK Design System)
 - [Design System content pattern](https://github.com/alphagov/govuk-design-system-backlog/blob/master/docs/DESIGN_SYSTEM_CONTENT_PATTERN.md) (alphagov)
 - [How we document components and patterns in the GOV.UK Design System](https://designnotes.blog.gov.uk/2018/11/05/how-we-document-components-and-patterns-in-the-gov-uk-design-system/) (Design in government)
+- [Component documentation template](https://docs.publishing.service.gov.uk/repos/govuk-design-guide/components/*component-documentation-template.html) (GOV.UK Developer Documentation)
 - [Button: usage](https://carbondesignsystem.com/components/button/usage/) (Carbon Design System)
 - [Button: accessibility](https://carbondesignsystem.com/components/button/accessibility/) (Carbon Design System)
 - [Component checklist](https://carbondesignsystem.com/contributing/component-checklist) (Carbon Design System)
 - [Button: usage (Fluent 2)](https://fluent2.microsoft.design/components/web/react/core/button/usage) (Microsoft)
+- [PatternFly design guidelines (content design writing guide)](https://github.com/patternfly/patternfly-org/blob/main/packages/documentation-site/patternfly-docs/content/content-design/writing-guides/patternfly-design-guidelines.md) (patternfly-org (GitHub))
+- [Checkbox (Material Components for Android documentation)](https://github.com/material-components/material-components-android/blob/master/docs/components/Checkbox.md) (material-components-android (GitHub))
+- [WidgetState enum](https://api.flutter.dev/flutter/widgets/WidgetState.html) (Flutter API documentation)
 - [Component Specifications](https://nathanacurtis.substack.com/p/component-specifications-1492ca4c94c) (Nathan Curtis)
 - [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (Michael Nygard, Cognitect)
+- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) (industrialempathy.com)
 - [MD043 - Required heading structure](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md) (markdownlint)
+- [MD025 - Multiple top-level headings in the same document](https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md) (markdownlint (GitHub))
+- [MD041 - First line in a file should be a top-level heading](https://github.com/DavidAnson/markdownlint/blob/main/doc/md041.md) (markdownlint (GitHub))
 - [Custom Rules](https://github.com/DavidAnson/markdownlint/blob/main/doc/CustomRules.md) (markdownlint)
 - [occurrence](https://docs.vale.sh/checks/occurrence) (Vale)
 - [script](https://docs.vale.sh/checks/script) (Vale)
 - [object (Understanding JSON Schema)](https://json-schema.org/understanding-json-schema/reference/object) (json-schema.org)
 - [array (Understanding JSON Schema)](https://json-schema.org/understanding-json-schema/reference/array) (json-schema.org)
+- [JSON Schema Validation: A Vocabulary for Structural Validation of JSON (draft 2020-12)](https://json-schema.org/draft/2020-12/json-schema-validation) (JSON Schema)
+- [JSON Schema: A Media Type for Describing JSON Documents (draft 2020-12)](https://json-schema.org/draft/2020-12/json-schema-core) (JSON Schema)
+- [Front Matter](https://jekyllrb.com/docs/front-matter/) (jekyllrb.com)
 - [Buttons (Human Interface Guidelines)](https://developer.apple.com/design/human-interface-guidelines/buttons) (Apple)
 - [Accessibility (Human Interface Guidelines)](https://developer.apple.com/design/human-interface-guidelines/accessibility) (Apple)
+- [Typography - Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/typography) (Apple Developer)
 - [Defining a custom URL scheme for your app](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app) (Apple)
 - [Generating log messages from your code](https://developer.apple.com/documentation/os/generating-log-messages-from-your-code) (Apple)
+- [Logger](https://developer.apple.com/documentation/os/logger) (Apple Developer Documentation)
 - [App privacy details on the App Store](https://developer.apple.com/app-store/app-privacy-details/) (Apple)
 - [Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/apps) (Android Developers)
 - [Touch target size](https://support.google.com/accessibility/android/answer/7101858) (Android Accessibility Help)
@@ -429,11 +597,13 @@
 - [Localize your app](https://developer.android.com/guide/topics/resources/localization) (Android Developers)
 - [Provide information for Google Play's Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) (Play Console Help)
 - [FirebaseAnalytics (Android API reference)](https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics) (Firebase)
+- [FirebaseAnalytics.Event](https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics.Event) (Firebase)
 - [[GA4] Collection and configuration limits](https://support.google.com/analytics/answer/9267744?hl=en) (Google Analytics Help)
 - [Guidelines for touch targeting](https://learn.microsoft.com/en-us/windows/apps/design/input/guidelines-for-targeting) (Microsoft Learn)
 - [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) (MDN)
 - [prefers-contrast](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast) (MDN)
-- [Flag Evaluation API (OpenFeature specification)](https://openfeature.dev/specification/sections/flag-evaluation) (OpenFeature)
+- [Flag Evaluation (OpenFeature specification site)](https://openfeature.dev/specification/sections/flag-evaluation) (OpenFeature)
+- [Flag Evaluation API (OpenFeature specification)](https://github.com/open-feature/spec/blob/main/specification/sections/01-flag-evaluation.md) (open-feature/spec (GitHub))
 
 ## Change History
 
