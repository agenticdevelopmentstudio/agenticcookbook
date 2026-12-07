--- draft-1.md
+++ draft.md
@@ -70,17 +70,6 @@
   - https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
   - https://openfeature.dev/specification/sections/flag-evaluation
   - https://developer.apple.com/documentation/os/generating-log-messages-from-your-code
-  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md
-  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md041.md
-  - https://json-schema.org/draft/2020-12/json-schema-validation
-  - https://json-schema.org/draft/2020-12/json-schema-core
-  - https://jekyllrb.com/docs/front-matter/
-  - https://github.com/open-feature/spec/blob/main/specification/sections/01-flag-evaluation.md
-  - https://docs.publishing.service.gov.uk/repos/govuk-design-guide/components/*component-documentation-template.html
-  - https://developer.apple.com/design/human-interface-guidelines/typography
-  - https://developer.apple.com/documentation/os/logger
-  - https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics.Event
-  - https://www.w3.org/TR/mediaqueries-5/
 approved-by: "approve-artifact v2.0.0"
 approved-date: "2026-11-21"
 triggers:
@@ -135,7 +124,7 @@
 
 - **if-appearance**: The ingredient for a visual component SHOULD carry an Appearance section that names the component's parts and their visual properties in writing, beside any design files. (claims: curtis-anatomy, curtis-specs-beyond-design-files)
 - **tmpl-appearance-properties**: The Appearance section MAY give a value for each property the team lists in its `appearance-properties` setting. (claim: curtis-anatomy)
-- **appearance-contrast-in-all-states**: The colours an Appearance section gives MUST keep text at a contrast ratio of at least 4.5:1, and icons and component boundaries at least 3:1, against their background in every interactive state. (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
+- **appearance-contrast-in-all-states**: The colours an Appearance section gives SHOULD keep text at 4.5:1 and icons and component boundaries at 3:1 contrast or more against their background in every interactive state. (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
 - **disabled-state-exempt-from-contrast**: A disabled state MAY fall below the contrast ratios `appearance-contrast-in-all-states` names. (claims: fluent-disabled-exempt, carbon-text-contrast-except-disabled)
 - **if-states**: The ingredient for an interactive component SHOULD carry a States section that documents its interaction states, a press state among them. (claims: hig-visionos-states, hig-press-state)
 - **tmpl-states-table**: The States section SHOULD cover each state in the team's `component-state-rows` setting that the component takes. (claims: hig-visionos-states, hig-press-state)
@@ -156,10 +145,10 @@
 ### Test vectors
 
 - **if-test-vectors**: An ingredient SHOULD carry a Conformance Test Vectors section of sample tests for its requirements. (claims: qa-sample-tests-good-practice, qa-test-assertions-good-practice, qa-good-practices-are-recommendations)
-- **tmpl-test-vector-id-format**: Each test vector an ingredient carries MUST carry an ID unique within the ingredient, in the form the team sets in its `test-vector-id-format` setting. (claim: act-required-items)
-- **test-vectors-table**: The Conformance Test Vectors SHOULD give, for each vector, its identifier, the requirements it tests, its input and its expected outcome. (claims: act-example-input-expected, act-required-items, qa-test-assertion-derived-from-requirements)
+- **tmpl-test-vector-id-format**: Each test vector an ingredient carries SHOULD carry an ID unique within the ingredient, in the form the team sets in its `test-vector-id-format` setting. (claim: act-required-items)
+- **test-vectors-table**: The Conformance Test Vectors SHOULD give, for each vector, its input and its expected outcome. (claim: act-example-input-expected)
 - **test-vectors-map-to-requirements**: Each test vector SHOULD name the named requirements of the Behavioral Requirements section it tests. (claims: act-required-items, qa-test-assertion-derived-from-requirements)
-- **test-vectors-cover-pass-fail-inapplicable**: The Conformance Test Vectors an ingredient carries MUST give each requirement vectors whose expected outcome is passed, failed and inapplicable. (claim: act-examples-outcomes)
+- **test-vectors-cover-pass-fail-inapplicable**: The Conformance Test Vectors an ingredient carries SHOULD give each requirement vectors whose expected outcome is passed, failed and inapplicable. (claim: act-examples-outcomes)
 
 ### Edge cases and scope
 
@@ -180,7 +169,8 @@
 - **tmpl-logging-subsystem-category**: Where an ingredient's Logging section names a subsystem and a category on Apple platforms, they SHOULD carry Apple's meaning: the subsystem a large functional area of the app, the category a component or module within it, in a naming convention of the team's choice. (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
 - **tmpl-localization-table**: A Localization section SHOULD give each user-facing string its key, its default English text and the context it is used in, for the translator. (claim: android-string-context)
 - **tmpl-feature-flags-table**: A Feature Flags section MUST give each flag's key and its default value. (claim: openfeature-flag-key-default)
-- **analytics-event-names-fit-platform-limits**: An Analytics section SHOULD name each event only in letters, digits and underscores, starting with a letter and with no dot, and, for an event sent to Firebase or Google Analytics, in at most 40 of them. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
+- **analytics-event-names-fit-platform-limits**: Where an ingredient's analytics events are sent to Firebase Analytics or Google Analytics, each event name MUST hold only letters, digits and underscores, start with a letter and run to at most 40 characters. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
+- **analytics-event-names-default-to-platform-limits**: Where an ingredient's Analytics section does not name the analytics platform its events are sent to, each event name SHOULD hold only letters, digits and underscores, start with a letter and run to at most 40 characters, so that it is valid if the events are sent to Firebase Analytics or Google Analytics. (claims: firebase-event-name-chars, ga4-event-name-40-limit)
 - **tmpl-privacy-fields**: A Privacy section SHOULD say what data is collected, where it is stored, how it is transmitted and how long it is retained, where collected means sent off the device and kept longer than needed to service the request in real time. (claims: apple-collect-definition, play-encryption-in-transit)
 - **privacy-states-none-collected**: The Privacy section of an ingredient that collects no data SHOULD say that no data is collected. (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
 - **privacy-states-encryption-in-transit**: The Privacy section SHOULD say whether collected data is encrypted in transit. (claim: play-encryption-in-transit)
@@ -190,7 +180,7 @@
 - **if-design-decisions**: An ingredient SHOULD record its significant design decisions in a Design Decisions section, as a collection of short records. (claim: nygard-adr-collection)
 - **tmpl-design-decisions-approved**: Each design decision SHOULD carry its status: proposed until its stakeholders agree, accepted once they do. (claim: nygard-adr-status)
 - **if-compliance**: An ingredient SHOULD carry a Compliance section that reports the outcome of each check it was judged against. (claim: act-examples-outcomes)
-- **compliance-status-includes-inapplicable**: The status values of a Compliance section an ingredient carries MUST include inapplicable, for a check that does not apply to the ingredient, beside passed and failed, so that such a check is reported inapplicable, not passed. (claim: act-examples-outcomes)
+- **compliance-status-includes-inapplicable**: The status values of a Compliance section an ingredient carries SHOULD include inapplicable, for a check that does not apply to the ingredient, beside passed and failed, so that such a check is reported inapplicable, not passed. (claim: act-examples-outcomes)
 - **if-change-history**: An ingredient SHOULD end with a Change History, marked non-normative, that records a version for each merged change. (claims: act-change-history-non-normative, curtis-versions-per-merge, hig-change-log)
 - **change-history-iso-dates**: Each Change History date SHOULD be written in the ISO 8601 form YYYY-MM-DD. (claims: keepachangelog-iso-date, rfc3339-iso-profile)
 - **change-history-latest-first**: The Change History SHOULD list the latest version first. (claims: keepachangelog-latest-first, hig-change-log)
@@ -211,15 +201,15 @@
 
 ### Saying a section has nothing to say
 
-- Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no user data is collected or shared (Google Play's Data safety form).
+- Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no data is collected or shared, as ReSpec's example privacy section says in one sentence that a specification introduces no new privacy or security concerns.
 - Name every targeted platform in `## Platform Notes`, and give the line to a platform with nothing extra, so a reader sees it was considered.
-- For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it and why, for example "Not applicable: this ingredient has no user interface; it is a background sync service."
+- For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it, for example "Not applicable: this ingredient has no user interface; it is a background sync service."
 - A line is not a heading with nothing under it: an empty section reads as an omission.
-- Keep the line in the source even where a published or rendered form drops the empty section, as the RFC Editor does with an empty IANA section at publication and GOV.UK's template does with empty fields on its website, so that a reader of the source can tell a deliberate "none" from an omission.
+- Keep the line in the source even where a published or rendered form drops the empty section, as the RFC Editor does with an empty IANA section at publication, so that a reader of the source can tell a deliberate "none" from an omission.
 
 ### Accessibility for UI and infrastructure ingredients
 
-The role, the label and the state announcements apply to UI ingredients. A role here is the role or, on Apple platforms, the trait the component exposes (for example, button, heading, text field), the role assistive technologies determine programmatically. State announcements cover each change to the component's states (for example, loading, disabled). An infrastructure ingredient has no role to give: its `## Accessibility` section says that accessibility is out of scope for it, and why, rather than stand empty, following `inapplicable-section-stated-not-omitted`.
+The role, the label and the state announcements apply to UI ingredients. A role here is the role or, on Apple platforms, the trait the component exposes (for example, button, heading, text field), the role assistive technologies determine programmatically. State announcements cover each change to the component's states (for example, loading, disabled). An infrastructure ingredient has no role to give: its `## Accessibility` section says that accessibility is out of scope for it, rather than stand empty, following `inapplicable-section-stated-not-omitted`.
 
 ### Giving target sizes per platform
 
@@ -240,14 +230,14 @@
 
 ### Edge cases, scope and assumptions
 
-The template's `## Edge Cases` section is one place to keep them: it can also list the ingredient's known assumptions, limitations and exceptions, and say which cases are out of scope, and why, so a reader knows each gap was a decision.
+The template's `## Edge Cases` section is one place to keep them: it can also list the ingredient's known assumptions, limitations and exceptions, and say which cases are out of scope, so a reader knows what the ingredient does not cover.
 
 ### Filling the template's tables
 
 - Conformance Test Vectors: the template's table is `| ID | Requirements | Input | Expected |`, each vector's identifier, the named requirements of `## Behavioral Requirements` it tests in its Requirements column (the template's `do-something`), its input and its expected outcome.
 - Localization: the template's table is `| String Key | Default (en) | Context |`, each string's Context describing where the string is used, for the translator.
 - Accessibility Options: the template's table is `| Option | Behavior |`, with rows for Reduce Motion, Increase Contrast, Differentiate Without Color and, on Apple platforms that offer it, Dynamic Type (text the person resizes).
-- Logging: the template's line is Subsystem `{{bundle_id}}` and Category `ComponentName`; both are optional on Apple's Logger.
+- Logging: the template's line is Subsystem `{{bundle_id}}` and Category `ComponentName`.
 - Privacy: data counts as collected when it is sent off the device and kept longer than servicing the request in real time needs, rather than processed ephemerally, in memory only.
 - Design Decisions: the template's entry ends with **Approved**: yes | pending. Pending is Nygard's proposed, kept until its stakeholders agree; yes is his accepted.
 
@@ -257,17 +247,12 @@
 
 | Check | Tool | Limit |
 |---|---|---|
-| Frontmatter comes first | Any front-matter reader (Jekyll and its kin) | It must be the first thing in the file, valid YAML between triple-dashed lines |
 | Required frontmatter fields | JSON Schema `required` | Checks presence only; key order cannot be checked, since objects are unordered |
-| `type: ingredient` | JSON Schema `const` | |
-| UI-only sections for UI ingredients | JSON Schema `if` / `then` / `else` | One schema applies the UI checks and skips them for infrastructure ingredients |
 | Section order | JSON Schema `prefixItems` | Only once the sections are parsed into an ordered array |
 | Heading list | markdownlint MD043 | Unspecified headings as wildcards: `*` zero or more, `+` one or more, `?` exactly one |
 | Named optional sections, H1 equals the title | markdownlint custom rule, Vale `script` | Custom code |
 | A required heading is present | Vale `occurrence` with `min` | |
 | RFC 2119 keywords with no `## Behavioral Requirements` | A custom rule, as ReSpec does for a conformance section | |
-| The document starts with an H1 | markdownlint MD041 | Does not compare the H1 with the front-matter `title` |
-| One top-level heading | markdownlint MD025 | Treats a front-matter `title` as the H1, so by default flags the `# Title` after it |
 
 ## Examples
 
@@ -381,7 +366,7 @@
 
 ### The file and its sections
 
-- Frontmatter first, complete, `type: ingredient`, and the H1 equal to the `title`.
+- An H1 that is not the same text as the frontmatter `title`.
 - Frontmatter missing a field the team's `ingredient-required-fields` setting lists.
 - Sections out of the prescribed order the team's `ingredient-section-order` setting gives, any present one not under its specified heading and level, or any left empty without a one-line "none" though none may be.
 - A required section, such as Accessibility for a component with no user interface, dropped instead of kept with one line saying there is nothing to say.
@@ -391,21 +376,21 @@
 
 - An Overview that does not say what the component is, when to use it, when not to use it, or how it helps users.
 - No statement of security and privacy considerations.
-- States that leave out a state the component takes from the team's `component-state-rows` setting, hover and selected among them where they apply, or contrast that does not hold in each interactive state.
-- Accessibility that does not give role, label, how state changes are announced, keyboard interaction, focus order and a target size per platform, not one value; and, for an infrastructure ingredient, why accessibility is out of scope.
+- States that leave out a state the component takes from the team's `component-state-rows` setting, or contrast that does not hold in each interactive state.
+- Accessibility that does not give role, label, how state changes are announced, keyboard interaction, focus order and a target size per platform, not one value; and, for an infrastructure ingredient, no line saying that accessibility is out of scope.
 - An ingredient that shows text without `## Accessibility Options` carrying its 200 percent text resizing.
 - Behavioral requirements not in one style, or not each named in the team's form and carrying the RFC 2119 keyword of its level, and test vectors that do not pair an input with its expected outcome, do not name the requirements they test, or do not cover passed, failed and inapplicable.
-- Edge cases that do not list assumptions, limitations and exceptions, and what is out of scope and why.
-- Platform specifics not taken from the platform: verified https deep links rather than a custom URL scheme, Firebase-valid event names with no dots and, for Firebase or Google Analytics, at most 40 characters, Apple's meaning for subsystem and category, an entry per targeted platform.
+- Edge cases that do not list assumptions, limitations and exceptions, and what is out of scope.
+- Platform specifics not taken from the platform: verified https deep links rather than a custom URL scheme, for an event sent to Firebase Analytics or Google Analytics, a name of letters, digits and underscores, starting with a letter, at most 40 characters, Apple's meaning for subsystem and category, an entry per targeted platform.
 - Privacy that does not say what is collected, kept, transmitted and whether it is encrypted in transit, even when the answer is none.
 - A feature flag without its default.
 - Design decisions without their status; compliance rows without `inapplicable` for a check that does not apply.
-- A Change History without a row per version with ISO 8601 dates, listed oldest first; or a released version edited in place though no released version may be.
+- A Change History without a row per version with ISO 8601 dates, listed latest first; or a released version edited in place though no released version may be.
 
 ## A complete review must establish
 
-- Every MUST rule is kept, with no exception: `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `security-and-privacy-considerations-stated`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `tmpl-feature-flags-table`, `released-version-immutable`, `appearance-contrast-in-all-states`, `out-of-scope-cases-stated`, `tmpl-test-vector-id-format`, `test-vectors-cover-pass-fail-inapplicable`, `compliance-status-includes-inapplicable`
-- Every SHOULD rule was checked, and is kept or the review says why not: `if-frontmatter-complete`, `if-title-heading`, `if-section-order`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `normative-and-informative-distinguished`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `component-research-summarized`, `behavioral-requirements-named`, `deprecated-features-identified`, `if-appearance`, `if-states`, `tmpl-states-table`, `accessibility-role-from-apg`, `accessibility-keyboard-interaction`, `accessibility-focus-order-documented`, `per-platform-target-sizes`, `tmpl-accessibility-options`, `accessibility-options-include-text-size`, `if-test-vectors`, `test-vectors-table`, `test-vectors-map-to-requirements`, `if-edge-cases`, `assumptions-and-limitations-stated`, `if-configuration`, `configuration-marks-required-and-defaults`, `if-platform-notes`, `platform-notes-none-stated`, `deep-links-use-verified-https-links`, `tmpl-logging-subsystem-category`, `tmpl-localization-table`, `analytics-event-names-fit-platform-limits`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `if-design-decisions`, `tmpl-design-decisions-approved`, `if-compliance`, `if-change-history`, `change-history-iso-dates`, `change-history-latest-first`
+- Every MUST rule is kept, with no exception: `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `security-and-privacy-considerations-stated`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `tmpl-feature-flags-table`, `released-version-immutable`, `out-of-scope-cases-stated`, `analytics-event-names-fit-platform-limits`
+- Every SHOULD rule was checked, and is kept or the review says why not: `if-frontmatter-complete`, `if-title-heading`, `if-section-order`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `normative-and-informative-distinguished`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `component-research-summarized`, `behavioral-requirements-named`, `deprecated-features-identified`, `if-appearance`, `appearance-contrast-in-all-states`, `if-states`, `tmpl-states-table`, `accessibility-role-from-apg`, `accessibility-keyboard-interaction`, `accessibility-focus-order-documented`, `per-platform-target-sizes`, `tmpl-accessibility-options`, `accessibility-options-include-text-size`, `if-test-vectors`, `tmpl-test-vector-id-format`, `test-vectors-table`, `test-vectors-map-to-requirements`, `test-vectors-cover-pass-fail-inapplicable`, `if-edge-cases`, `assumptions-and-limitations-stated`, `if-configuration`, `configuration-marks-required-and-defaults`, `if-platform-notes`, `platform-notes-none-stated`, `deep-links-use-verified-https-links`, `tmpl-logging-subsystem-category`, `tmpl-localization-table`, `analytics-event-names-default-to-platform-limits`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `if-design-decisions`, `tmpl-design-decisions-approved`, `if-compliance`, `compliance-status-includes-inapplicable`, `if-change-history`, `change-history-iso-dates`, `change-history-latest-first`
 - Every MAY rule used is applied as written: `informative-sections-labelled`, `section-structure-machine-checked`, `requirement-keywords-without-section-flagged`, `tmpl-appearance-properties`, `disabled-state-exempt-from-contrast`
 - Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.
 - Each finding names the section it is in and the rule it breaks.
@@ -464,7 +449,7 @@
 
 - `if-test-vectors`: a Conformance Test Vectors section of sample tests is present.
 - `tmpl-test-vector-id-format`: each vector has a unique ID in the team's `test-vector-id-format`.
-- `test-vectors-table`: each vector gives its identifier, the requirements it tests, its input and its expected outcome.
+- `test-vectors-table`: each vector gives its input and its expected outcome.
 - `test-vectors-map-to-requirements`: each vector names the named requirements it tests.
 - `test-vectors-cover-pass-fail-inapplicable`: each requirement has vectors expecting passed, failed and inapplicable.
 - `if-edge-cases`: an Edge Cases section defines how errors are handled.
@@ -484,7 +469,8 @@
 - `tmpl-logging-subsystem-category`: any subsystem named is a large functional area and any category a component or module within it.
 - `tmpl-localization-table`: each string has its key, default English text and context.
 - `tmpl-feature-flags-table`: each flag has its key and default.
-- `analytics-event-names-fit-platform-limits`: every event name has only letters, digits and underscores, starting with a letter, and at most 40 characters where sent to Firebase or Google Analytics.
+- `analytics-event-names-fit-platform-limits`: every event sent to Firebase Analytics or Google Analytics has a name of letters, digits and underscores, starting with a letter, at most 40 characters.
+- `analytics-event-names-default-to-platform-limits`: where the Analytics section names no analytics platform, every event name is letters, digits and underscores, starting with a letter, at most 40 characters.
 - `tmpl-privacy-fields`: data collected, storage, transmission and retention are given.
 - `privacy-states-none-collected`: the Privacy section of an ingredient that collects no data says that none is collected.
 - `privacy-states-encryption-in-transit`: whether collected data is encrypted in transit is said.
@@ -510,18 +496,18 @@
 - **Say nothing in one line.** `inapplicable-section-stated-not-omitted`, `platform-notes-none-stated`, `privacy-states-none-collected`: IANA asks that a section with nothing to say be kept and say so, so that a later reader can tell a deliberate "none" from a section that was simply left out; Apple says so in one line for a platform with nothing extra, and ReSpec's example says in one sentence that a specification introduces no new privacy or security concerns. They are SHOULD because the RFC Editor drops such a section from the published RFC, so the practice is one of drafting, not of every rendered form.
 - **Gaps as decisions.** `out-of-scope-cases-stated`, and the out-of-scope line of an infrastructure ingredient's Accessibility section: the W3C QA Framework requires a specification to define its scope, so readers know the topics it covers and its limits; it states this as a requirement, hence MUST. Being honest about gaps is the first step to filling them.
 - **Choosing the component.** `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`: GOV.UK's and Carbon's component pages say when to use a component and when not to, and GOV.UK's template has the overview say in one line how the component helps users. These are the sources' own page layouts, hence SHOULD.
-- **Contrast in every state.** `appearance-contrast-in-all-states`, `disabled-state-exempt-from-contrast`: Fluent requires a button's text to pass 4.5:1 and its icons 3:1 in every interactive state, WCAG sets 4.5:1 for text and 3:1 for interface components at Level AA, and Carbon requires 4.5:1 text contrast except in disabled states; each states it as a requirement, hence MUST, with the disabled state exempt.
+- **Contrast in every state.** `appearance-contrast-in-all-states`, `disabled-state-exempt-from-contrast`: Fluent requires a button's text to pass 4.5:1 and its icons 3:1 in every interactive state, WCAG sets 4.5:1 for text and 3:1 for interface components at Level AA, and Carbon requires 4.5:1 text contrast except in disabled states, so the disabled state is exempt. SHOULD, since it is one design system's requirement for its own buttons, Fluent's, and WCAG's ratios are Level AA thresholds for content, not a rule that each interactive state be specified.
 - **A row per state.** `if-states`, `tmpl-states-table`: Apple gives a custom button a press state always, and documents a button's interaction states, on visionOS Hover and Selected beside Idle and Unavailable; the list of states is the team's `component-state-rows` setting. SHOULD, because which states apply depends on the component.
 - **Roles from APG.** `accessibility-role-from-apg`: APG states the role for each pattern, so the role need not be invented; SHOULD, since a component may have no APG pattern or a platform name for the role.
 - **Each platform sets its own sizes.** `per-platform-target-sizes`, `if-platform-notes`: Apple asks for each platform's recommended minimum control size so controls are comfortable to tap and click; the platforms disagree on the value (Apple by platform, Android 48dp, Windows 40px, WCAG 24px at AA and 44px at AAA), so one value is wrong for most of them and each targeted platform needs its own entry. They are SHOULD because Apple and Android recommend rather than require their sizes.
 - **Keyboard beside roles.** `accessibility-keyboard-interaction`: APG's Button pattern documents keyboard interaction beside roles, states and properties, so a keyboard user's path is specified with the rest; SHOULD, since that is one APG page's layout.
-- **Tests from requirements.** `test-vectors-table`, `tmpl-test-vector-id-format`, `test-vectors-map-to-requirements`: a test assertion is derived from the specification's requirements, so each test traces back to a requirement (W3C), and an ACT rule must carry an identifier and a mapping to the accessibility requirements it tests. The identifier is MUST, as ACT requires it; the table and the mapping are SHOULD, since W3C gives sample tests and test assertions as good practices, which are recommendations.
-- **Three outcomes.** `test-vectors-cover-pass-fail-inapplicable`, `compliance-status-includes-inapplicable`: the ACT Rules Format requires examples whose outcomes are passed, failed and inapplicable, so a check that cannot apply is not reported as a pass; it states this as a requirement, hence MUST. No source requires a Compliance section of a component spec, so `if-compliance` is SHOULD.
+- **Tests from requirements.** `test-vectors-table`, `tmpl-test-vector-id-format`, `test-vectors-map-to-requirements`: a test assertion is derived from the specification's requirements, so each test traces back to a requirement (W3C), and an ACT rule must carry an identifier and a mapping to the accessibility requirements it tests. All three are SHOULD: ACT requires the rule's own identifier, not one on each example, and W3C gives sample tests and test assertions as good practices, which are recommendations. The table gives each vector's input and expected outcome, as an ACT example pairs them; the identifier and the requirements a vector tests are rules of their own.
+- **Three outcomes.** `test-vectors-cover-pass-fail-inapplicable`, `compliance-status-includes-inapplicable`: the ACT Rules Format requires examples whose outcomes are passed, failed and inapplicable, so a check that cannot apply is not reported as a pass. SHOULD, since that requirement binds ACT rules, not specifications in general. No source requires a Compliance section of a component spec, so `if-compliance` is SHOULD, and a status rule inside that section stands no higher.
 - **Where a rule stops.** `assumptions-and-limitations-stated`: an ACT rule must list its known assumptions, limitations and exceptions, so an implementer knows where the rule stops; SHOULD here, since that requirement is ACT's for its own rules.
 - **Verified links.** `deep-links-use-verified-https-links`: Apple strongly recommends universal links over custom URL schemes, which are a potential attack vector, and Android verifies App Links against the app's own website; SHOULD, as Apple's recommendation.
 - **Context for translators.** `tmpl-localization-table`: Android asks that each string's context be described, because it is invaluable to the translator and gives a better translation; SHOULD, as Android's own advice.
 - **Display options.** `tmpl-accessibility-options`: Apple asks apps to respond to Reduce Motion and Increase Contrast and not to convey information by color alone, and WCAG forbids color as the only means; the web reads the same settings through media features, so one table covers every platform. SHOULD, because which options apply depends on the component.
-- **Names that the platform accepts.** `analytics-event-names-fit-platform-limits`: Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics does not process an event whose name is longer; the template's dotted names are invalid on Firebase. The rule stands at SHOULD, the strength of the template rule it absorbs.
+- **Names that the platform accepts.** `analytics-event-names-fit-platform-limits`: Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics does not process an event whose name is longer; the template's dotted names are invalid on Firebase. It is MUST, since the platform drops an event that breaks the limits, and it binds only events sent to those two platforms, whose limits these are. `analytics-event-names-default-to-platform-limits` asks the same of names whose platform the ingredient does not name, so that they stay valid if the events go to either; it is SHOULD, since such events may go to a platform whose limits differ.
 - **The stores' privacy questions.** `tmpl-privacy-fields`, `privacy-states-encryption-in-transit`: Apple counts data as collected only when it leaves the device and is kept longer than the request needs, and Google Play asks whether collected data is encrypted in transit, so these fields answer the stores' privacy questions.
 - **Context for log messages.** `tmpl-logging-subsystem-category`: Apple defines a subsystem as a large functional area of the app and a category as a component or module within it, and leaves their naming convention to the developer; SHOULD, since other platforms name them differently.
 - **Decision status.** `tmpl-design-decisions-approved`: a decision record carries its status, proposed until the stakeholders agree and accepted after (Nygard), so a reader can tell an agreed decision from a proposal. SHOULD, since the source is one practitioner's practice.
@@ -534,7 +520,7 @@
 
 ## References
 
-This part is informative: it lists the sources behind the rules, each marked normative or informative. A normative reference is a source whose claims a rule cites; an informative reference is one that only the how-to part or the examples draw on.
+This part is informative: it lists the sources behind the rules, each marked normative or informative. A normative reference is a source whose claims a rule cites; every source listed here is one.
 
 ### Normative references
 
@@ -583,20 +569,6 @@
 - [prefers-contrast](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast) (MDN)
 - [Flag Evaluation (OpenFeature specification site)](https://openfeature.dev/specification/sections/flag-evaluation) (OpenFeature)
 
-### Informative references
-
-- [Media Queries Level 5](https://www.w3.org/TR/mediaqueries-5/) (W3C)
-- [Component documentation template](https://docs.publishing.service.gov.uk/repos/govuk-design-guide/components/*component-documentation-template.html) (GOV.UK Developer Documentation)
-- [MD025 - Multiple top-level headings in the same document](https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md) (markdownlint (GitHub))
-- [MD041 - First line in a file should be a top-level heading](https://github.com/DavidAnson/markdownlint/blob/main/doc/md041.md) (markdownlint (GitHub))
-- [JSON Schema Validation: A Vocabulary for Structural Validation of JSON (draft 2020-12)](https://json-schema.org/draft/2020-12/json-schema-validation) (JSON Schema)
-- [JSON Schema: A Media Type for Describing JSON Documents (draft 2020-12)](https://json-schema.org/draft/2020-12/json-schema-core) (JSON Schema)
-- [Front Matter](https://jekyllrb.com/docs/front-matter/) (jekyllrb.com)
-- [Typography - Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/typography) (Apple Developer)
-- [Logger](https://developer.apple.com/documentation/os/logger) (Apple Developer Documentation)
-- [FirebaseAnalytics.Event](https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics.Event) (Firebase)
-- [Flag Evaluation API (OpenFeature specification)](https://github.com/open-feature/spec/blob/main/specification/sections/01-flag-evaluation.md) (open-feature/spec (GitHub))
-
 ## Change History
 
 | Version | Date | Author | Summary |
