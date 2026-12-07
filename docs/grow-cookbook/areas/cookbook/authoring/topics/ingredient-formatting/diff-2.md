--- draft-1.md
+++ draft.md
@@ -10,7 +10,7 @@
 author: Mike Fullerton
 copyright: 2026 Mike Fullerton
 license: MIT
-summary: "How a cookbook ingredient is laid out: frontmatter, title, the team's section order, what each section holds, and per-platform target sizes, links and event names."
+summary: "How a cookbook ingredient is laid out: frontmatter, title, the team's section order, what each section holds, per-platform target sizes, links and event names."
 platforms: []
 tags:
   - cookbook
@@ -97,7 +97,7 @@
 - **if-section-order**: An ingredient, and a component recipe with the subset of sections it carries, SHOULD carry its sections in the order the team sets in its `ingredient-section-order` setting. (claims: rfc7322-order-strongly-recommended, md043-heading-list, act-required-items, act-optional-items)
 - **short-required-core-labelled-optional-rest**: The section list an ingredient follows SHOULD keep its required sections few and label every other section optional. (claims: rfc7322-required-sections-marked, qa-identify-optional-features, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines)
 - **present-section-uses-specified-heading**: Each section an ingredient carries SHOULD use the heading the section list specifies for it. (claims: md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint)
-- **inapplicable-section-stated-not-omitted**: A required section that has nothing to say SHOULD be kept with one line saying so, even where a rendered form may later drop it. (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos)
+- **inapplicable-section-stated-not-omitted**: A required section that has nothing to say SHOULD be kept with one line saying so, even where a rendered form may later drop it. (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos, hig-accessibility-no-additional)
 - **informative-sections-labelled**: An informative section MAY open with a line saying it is non-normative. (claims: respec-informative-class, act-change-history-non-normative)
 - **normative-and-informative-distinguished**: An ingredient SHOULD make clear which of its text is normative and which informative, and keep requirement keywords out of its informative text. (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
 - **section-structure-machine-checked**: An ingredient's headings and section order MAY be checked by a tool such as a heading-structure lint rule, a custom lint rule or a schema. (claims: md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems)
@@ -128,7 +128,6 @@
 - **disabled-state-exempt-from-contrast**: A disabled state MAY fall below the contrast ratios `appearance-contrast-in-all-states` names. (claims: fluent-disabled-exempt, carbon-text-contrast-except-disabled)
 - **if-states**: The ingredient for an interactive component SHOULD carry a States section that documents its interaction states, a press state among them. (claims: hig-visionos-states, hig-press-state)
 - **tmpl-states-table**: The States section SHOULD cover each state in the team's `component-state-rows` setting that the component takes. (claims: hig-visionos-states, hig-press-state)
-- **states-include-hover-and-selected**: The States section SHOULD include hover and selected states where the component takes them. (claim: hig-visionos-states)
 
 ### Accessibility
 
@@ -139,7 +138,6 @@
 - **accessibility-state-announcements**: The Accessibility section MUST say how changes of state and status messages are exposed to assistive technology. (claims: wcag-name-role-value, wcag-status-messages)
 - **accessibility-keyboard-interaction**: The Accessibility section SHOULD give the keyboard interaction for each operable part. (claims: apg-button-keyboard, wcag-keyboard, carbon-keyboard)
 - **accessibility-focus-order-documented**: The Accessibility section SHOULD document how focus moves through the component. (claim: carbon-focus-flow-documented)
-- **accessibility-not-applicable-stated**: An ingredient with no user interface SHOULD say so in its Accessibility section in one line. (claims: rfc8126-no-actions-statement, qa-identify-optional-features, hig-accessibility-no-additional)
 - **per-platform-target-sizes**: The Accessibility section SHOULD give the minimum target size for each platform the ingredient targets, taken from that platform's own guidelines rather than one value for all. (claims: hig-control-size-table, hig-button-hit-region, android-touch-target-48dp, google-help-48dp-material, ms-touch-target-7-5mm, wcag-target-size-aa, wcag-target-size-aaa)
 - **tmpl-accessibility-options**: An Accessibility Options section SHOULD say how the component responds to the reduce-motion, increase-contrast and text-size settings, and how it conveys meaning without colour alone. (claims: hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast)
 - **accessibility-options-include-text-size**: An ingredient that shows text SHOULD say in its Accessibility Options how that text enlarges to 200 percent, 140 percent on watchOS, without loss of content or function. (claims: wcag-resize-text-200, hig-text-200)
@@ -162,8 +160,7 @@
 
 - **if-configuration**: An ingredient whose component takes options SHOULD carry a Configuration table describing each option that customises its appearance, content or behaviour. (claims: govuk-options-table, govuk-options-required-marked)
 - **configuration-marks-required-and-defaults**: The Configuration table SHOULD mark each option required or optional and give its default. (claims: govuk-options-required-marked, govuk-option-default-stated)
-- **if-platform-notes**: An ingredient SHOULD carry a Platform Notes section of considerations for each platform it targets. (claims: hig-no-additional-tvos, hig-accessibility-no-additional)
-- **tmpl-platform-notes-platforms**: Platform Notes SHOULD carry an entry for each platform the ingredient targets, since platforms set different values. (claims: hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm)
+- **if-platform-notes**: An ingredient SHOULD carry a Platform Notes section with an entry for each platform it targets. (claims: hig-no-additional-tvos, hig-accessibility-no-additional, hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm)
 - **platform-notes-none-stated**: A targeted platform with nothing to add SHOULD say so in one line. (claims: hig-no-additional-tvos, hig-accessibility-no-additional)
 - **deep-links-use-verified-https-links**: An ingredient that opens from a link SHOULD use universal links on Apple platforms and verified App Links on Android rather than a custom URL scheme, which is a potential attack vector. (claims: apple-universal-links-recommended, apple-url-scheme-attack-vector, android-app-links-verified)
 
@@ -172,8 +169,7 @@
 - **tmpl-logging-subsystem-category**: Where an ingredient carries a Logging section on Apple platforms, it SHOULD name the subsystem and category its messages are logged under, in a naming convention of the team's choice. (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
 - **tmpl-localization-table**: A Localization section SHOULD give each user-facing string its key, its default English text and the context it is used in, for the translator. (claim: android-string-context)
 - **tmpl-feature-flags-table**: A Feature Flags section MUST give each flag's key and its default value. (claim: openfeature-flag-key-default)
-- **tmpl-analytics-events**: An Analytics section SHOULD name each event in letters, digits and underscores, starting with a letter, such as `component_name_viewed`, never with a dot. (claim: firebase-event-name-chars)
-- **analytics-event-names-fit-platform-limits**: An event sent to Firebase or Google Analytics MUST have a name of 1 to 40 letters, digits or underscores that starts with a letter. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
+- **analytics-event-names-fit-platform-limits**: An Analytics section SHOULD name each event in letters, digits and underscores, starting with a letter and with no dot, and, for an event sent to Firebase or Google Analytics, in 1 to 40 of them. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
 - **tmpl-privacy-fields**: A Privacy section SHOULD say what data is collected, where it is stored, how it is transmitted and how long it is retained, where collected means sent off the device and kept longer than needed to service the request in real time. (claims: apple-collect-definition, play-encryption-in-transit)
 - **privacy-states-none-collected**: An ingredient that collects no data SHOULD say so in its Privacy section. (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
 - **privacy-states-encryption-in-transit**: The Privacy section SHOULD say whether collected data is encrypted in transit. (claim: play-encryption-in-transit)
@@ -263,11 +259,13 @@
 - Frontmatter missing a field the team's `ingredient-required-fields` setting lists.
 - An H1 that differs from the frontmatter `title`.
 - Sections out of the order the team's `ingredient-section-order` setting gives, or under a heading the list does not use.
-- A required section dropped instead of kept with one line saying there is nothing to say.
+- A required section, such as Accessibility for a component with no user interface, dropped instead of kept with one line saying there is nothing to say.
 - Requirement keywords in informative text, or informative text not labelled.
 
 ### Content
 
+- A States section missing a state from the team's `component-state-rows` setting that the component takes.
+- Platform Notes without an entry for each targeted platform.
 - An Overview that does not say what the component is, when to use it, when not to use it, or how it helps users.
 - Behavioral requirements without keywords, in mixed styles, or without names in the team's form.
 - No statement of security and privacy considerations.
@@ -275,14 +273,14 @@
 - An Accessibility section without role, name, state announcements, keyboard interaction or focus order, or with one target size for every platform.
 - Test vectors without expected outcomes, without the requirement they check, or with no failed or inapplicable case.
 - A deep link through a custom URL scheme where a universal link or App Link would serve.
-- Analytics event names with dots, or longer than 40 characters.
+- Analytics event names with dots, or, for Firebase or Google Analytics, longer than 40 characters.
 - A feature flag without its default.
 - A Change History with dates outside ISO 8601, oldest first, or a released version edited.
 
 ## A complete review must establish
 
-- Every MUST rule is kept, with no exception: `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `security-and-privacy-considerations-stated`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `tmpl-feature-flags-table`, `analytics-event-names-fit-platform-limits`, `released-version-immutable`
-- Every SHOULD rule was checked, and is kept or the review says why not: `if-frontmatter-complete`, `if-title-heading`, `if-section-order`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `normative-and-informative-distinguished`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `component-research-summarized`, `behavioral-requirements-named`, `deprecated-features-identified`, `if-appearance`, `appearance-contrast-in-all-states`, `if-states`, `tmpl-states-table`, `states-include-hover-and-selected`, `accessibility-role-from-apg`, `accessibility-keyboard-interaction`, `accessibility-focus-order-documented`, `accessibility-not-applicable-stated`, `per-platform-target-sizes`, `tmpl-accessibility-options`, `accessibility-options-include-text-size`, `if-test-vectors`, `tmpl-test-vector-id-format`, `test-vectors-table`, `test-vectors-map-to-requirements`, `test-vectors-cover-pass-fail-inapplicable`, `if-edge-cases`, `assumptions-and-limitations-stated`, `out-of-scope-cases-stated`, `if-configuration`, `configuration-marks-required-and-defaults`, `if-platform-notes`, `tmpl-platform-notes-platforms`, `platform-notes-none-stated`, `deep-links-use-verified-https-links`, `tmpl-logging-subsystem-category`, `tmpl-localization-table`, `tmpl-analytics-events`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `if-design-decisions`, `tmpl-design-decisions-approved`, `if-compliance`, `compliance-status-includes-inapplicable`, `if-change-history`, `change-history-iso-dates`, `change-history-latest-first`
+- Every MUST rule is kept, with no exception: `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `security-and-privacy-considerations-stated`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `tmpl-feature-flags-table`, `released-version-immutable`
+- Every SHOULD rule was checked, and is kept or the review says why not: `if-frontmatter-complete`, `if-title-heading`, `if-section-order`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `normative-and-informative-distinguished`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `component-research-summarized`, `behavioral-requirements-named`, `deprecated-features-identified`, `if-appearance`, `appearance-contrast-in-all-states`, `if-states`, `tmpl-states-table`, `accessibility-role-from-apg`, `accessibility-keyboard-interaction`, `accessibility-focus-order-documented`, `per-platform-target-sizes`, `tmpl-accessibility-options`, `accessibility-options-include-text-size`, `if-test-vectors`, `tmpl-test-vector-id-format`, `test-vectors-table`, `test-vectors-map-to-requirements`, `test-vectors-cover-pass-fail-inapplicable`, `if-edge-cases`, `assumptions-and-limitations-stated`, `out-of-scope-cases-stated`, `if-configuration`, `configuration-marks-required-and-defaults`, `if-platform-notes`, `platform-notes-none-stated`, `deep-links-use-verified-https-links`, `tmpl-logging-subsystem-category`, `tmpl-localization-table`, `analytics-event-names-fit-platform-limits`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `if-design-decisions`, `tmpl-design-decisions-approved`, `if-compliance`, `compliance-status-includes-inapplicable`, `if-change-history`, `change-history-iso-dates`, `change-history-latest-first`
 - Every MAY rule used is applied as written: `informative-sections-labelled`, `section-structure-machine-checked`, `requirement-keywords-without-section-flagged`, `tmpl-appearance-properties`, `disabled-state-exempt-from-contrast`
 - Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.
 
@@ -297,7 +295,7 @@
 - `if-section-order`: the sections follow the order the team's `ingredient-section-order` setting gives.
 - `short-required-core-labelled-optional-rest`: the section list keeps few sections required and labels the rest optional.
 - `present-section-uses-specified-heading`: each section carried uses the heading the list specifies.
-- `inapplicable-section-stated-not-omitted`: a required section with nothing to say is kept with one line saying so.
+- `inapplicable-section-stated-not-omitted`: a required section with nothing to say, such as Accessibility for a component with no user interface, is kept with one line saying so.
 - `informative-sections-labelled`: an informative section may open with a non-normative label.
 - `normative-and-informative-distinguished`: normative and informative text are told apart, with no requirement keywords in informative text.
 - `section-structure-machine-checked`: the headings and order may be checked by a tool.
@@ -325,7 +323,6 @@
 - `disabled-state-exempt-from-contrast`: a disabled state may fall below those ratios.
 - `if-states`: an interactive component's ingredient documents its states, a press state among them.
 - `tmpl-states-table`: the States section covers each state in the team's `component-state-rows` that the component takes.
-- `states-include-hover-and-selected`: hover and selected states are included where the component takes them.
 - `if-accessibility`: an Accessibility section is present.
 - `accessibility-role`: each part's role is given.
 - `accessibility-role-from-apg`: the role matches the APG pattern where one exists.
@@ -333,7 +330,6 @@
 - `accessibility-state-announcements`: how state changes and status messages are exposed is given.
 - `accessibility-keyboard-interaction`: the keyboard interaction for each operable part is given.
 - `accessibility-focus-order-documented`: the flow of focus is documented.
-- `accessibility-not-applicable-stated`: an ingredient with no user interface says so in one line.
 - `per-platform-target-sizes`: a minimum target size is given per targeted platform, from that platform's guidelines.
 - `tmpl-accessibility-options`: the response to reduce-motion, increase-contrast and text-size settings, and meaning beyond colour, are given.
 - `accessibility-options-include-text-size`: text enlarges to 200 percent, 140 percent on watchOS, without loss.
@@ -353,8 +349,7 @@
 
 - `if-configuration`: a Configuration table describes each option.
 - `configuration-marks-required-and-defaults`: each option is marked required or optional, with its default.
-- `if-platform-notes`: a Platform Notes section is present.
-- `tmpl-platform-notes-platforms`: each targeted platform has an entry.
+- `if-platform-notes`: a Platform Notes section has an entry for each targeted platform.
 - `platform-notes-none-stated`: a platform with nothing to add says so in one line.
 - `deep-links-use-verified-https-links`: links use universal links and App Links, not a custom URL scheme.
 
@@ -363,8 +358,7 @@
 - `tmpl-logging-subsystem-category`: an Apple Logging section names its subsystem and category.
 - `tmpl-localization-table`: each string has its key, default English text and context.
 - `tmpl-feature-flags-table`: each flag has its key and default.
-- `tmpl-analytics-events`: event names use letters, digits and underscores and start with a letter.
-- `analytics-event-names-fit-platform-limits`: event names sent to Firebase or Google Analytics are 1 to 40 such characters.
+- `analytics-event-names-fit-platform-limits`: event names use letters, digits and underscores, start with a letter, and run 1 to 40 characters where sent to Firebase or Google Analytics.
 - `tmpl-privacy-fields`: data collected, storage, transmission and retention are given.
 - `privacy-states-none-collected`: an ingredient that collects nothing says so.
 - `privacy-states-encryption-in-transit`: whether collected data is encrypted in transit is said.
@@ -387,8 +381,8 @@
 - **The team sets the lists.** JSON Schema's `required` names the properties an object must carry while leaving the rest optional, and the ACT Rules Format and RFC 7322 each name their required items and mark the rest optional. None of them says which fields or sections an ingredient holds, so the field list, the section order, the requirement-name and test-vector-ID forms, the appearance properties and the state list are slots the team fills.
 - **A short required core.** RFC 2119 keeps imperatives for where they are needed and defines MAY as truly optional; the W3C QA Framework asks that optional features be identified; Nathan Curtis warns against delaying work with guidelines. Overview, Behavioral Requirements, Accessibility and the security and privacy statement stand at MUST because RFC 7322, the QA Framework, WCAG and ReSpec each require their counterpart.
 - **Say nothing in one line.** RFC 8126 asks for an explicit "no actions" statement and keeps empty sections, which the RFC Editor may later remove; Apple's guidelines say "no additional considerations" where a platform adds nothing.
-- **Each platform sets its own sizes.** Apple, Android, Windows and WCAG publish different minimum targets, and Apple's differ by platform, so one figure is wrong somewhere. Apple and Android both prefer verified web links to custom URL schemes, which Apple names a potential attack vector.
-- **Names that the platform accepts.** Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics drops an event whose name is longer, so the limit is enforced, not advisory.
+- **Each platform sets its own sizes.** Apple, Android, Windows and WCAG publish different minimum targets, and Apple's differ by platform, so one figure is wrong somewhere. Apple strongly recommends universal links over custom URL schemes, which it names a potential attack vector, and Android verifies App Links against the app's own website.
+- **Names that the platform accepts.** Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics does not process an event whose name is longer.
 - **Tests from requirements.** The ACT Rules Format pairs each example with its expected outcome and asks for passed, failed and inapplicable cases; the QA Framework derives test assertions from requirements.
 - **A record of changes.** Keep a Changelog lists the latest version first with ISO dates, Semantic Versioning forbids changing a released version, and the ACT Rules Format marks its change history non-normative.
 
