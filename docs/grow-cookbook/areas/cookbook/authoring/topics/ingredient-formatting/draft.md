---
id: 2c5ee8e0-9da5-4b44-9f87-51962abe76ab
title: "Ingredient Formatting"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-21
modified: 2026-11-21
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How a cookbook ingredient is laid out: frontmatter, title, the team's section order, what each section holds, and per-platform target sizes, links and event names."
platforms: []
tags:
  - cookbook
  - authoring
  - ingredient
  - formatting
  - slots
depends-on: []
related:
  - e48a04d7-c479-427d-9d8e-fe9e9b990c77
  - 04fe1298-3880-4584-8a4a-c7a538eb5193
  - 99eb40d3-98a6-4213-9fee-f8a62694dba4
  - 456f23bd-4523-47e8-9541-073ac046f2ad
  - 0eab597e-13c6-4678-ac9f-4384d1aec25d
references:
  - https://www.rfc-editor.org/rfc/rfc7322.txt
  - https://www.rfc-editor.org/rfc/rfc8126.txt
  - https://www.rfc-editor.org/rfc/rfc2119.txt
  - https://www.w3.org/TR/qaframe-spec/
  - https://www.w3.org/TR/act-rules-format/
  - https://semver.org/
  - https://keepachangelog.com/en/1.1.0/
  - https://www.rfc-editor.org/rfc/rfc3339.txt
  - https://design-system.service.gov.uk/components/button/
  - https://design-system.service.gov.uk/components/details/
  - https://github.com/alphagov/govuk-design-system-backlog/blob/master/docs/DESIGN_SYSTEM_CONTENT_PATTERN.md
  - https://design-system.service.gov.uk/components/button/nunjucks/
  - https://carbondesignsystem.com/components/button/usage/
  - https://carbondesignsystem.com/components/button/accessibility/
  - https://carbondesignsystem.com/contributing/component-checklist
  - https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
  - https://nathanacurtis.substack.com/p/component-specifications-1492ca4c94c
  - https://designnotes.blog.gov.uk/2018/11/05/how-we-document-components-and-patterns-in-the-gov-uk-design-system/
  - https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md
  - https://github.com/DavidAnson/markdownlint/blob/main/doc/CustomRules.md
  - https://docs.vale.sh/checks/occurrence
  - https://docs.vale.sh/checks/script
  - https://json-schema.org/understanding-json-schema/reference/object
  - https://json-schema.org/understanding-json-schema/reference/array
  - https://respec.org/docs/
  - https://www.w3.org/TR/WCAG22/
  - https://www.w3.org/WAI/ARIA/apg/patterns/button/
  - https://developer.apple.com/design/human-interface-guidelines/buttons
  - https://developer.apple.com/design/human-interface-guidelines/accessibility
  - https://developer.android.com/guide/topics/ui/accessibility/apps
  - https://support.google.com/accessibility/android/answer/7101858
  - https://learn.microsoft.com/en-us/windows/apps/design/input/guidelines-for-targeting
  - https://fluent2.microsoft.design/components/web/react/core/button/usage
  - https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app
  - https://developer.android.com/training/app-links
  - https://developer.android.com/guide/topics/resources/localization
  - https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
  - https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast
  - https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics
  - https://support.google.com/analytics/answer/9267744?hl=en
  - https://developer.apple.com/app-store/app-privacy-details/
  - https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
  - https://openfeature.dev/specification/sections/flag-evaluation
  - https://developer.apple.com/documentation/os/generating-log-messages-from-your-code
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-21"
triggers:
  - recipe-authoring
  - artifact-authoring
---

# Ingredient Formatting

An ingredient is a component spec: give it the frontmatter fields and the sections the team lists, in the team's order, under the headings the team names, and state in one line any carried section that has nothing to say. Overview, Behavioral Requirements and Accessibility are the core every ingredient carries, together with its security and privacy considerations; take target sizes, deep links and analytics event names from each platform's own guidelines, not from one default.

An ingredient conforms to this guideline when it keeps every MUST rule in `## Rules` and keeps each SHOULD rule or records why it does not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers the structure of a cookbook ingredient, the atomic component spec in `cookbook/ingredients/` for UI elements, infrastructure patterns and autonomous dev bots: its frontmatter, its title, its section list and order, which sections may be omitted and how an omission is marked, what each section holds, and which checks a tool can decide. Keyword case and the lint severity a keyword gives belong to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad); rule ownership, strength, slots and renames belong to [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d); the layout of a guideline belongs to [adc.guideline.cookbook.authoring.guideline-formatting](cookbook:99eb40d3-98a6-4213-9fee-f8a62694dba4).

## Rules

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

## Slots

- `ingredient-required-fields`: the frontmatter fields an ingredient's meta holds, named one by one; it takes a list of field names.
- `ingredient-section-order`: the sections an ingredient carries and their order, which of them are optional, and the subset a component recipe carries; it takes an ordered list of section headings, each marked required or optional, and the subset for a component recipe.
- `requirement-name-format`: the form of a behavioral requirement's name; it takes a naming pattern, such as kebab-case words.
- `appearance-properties`: the visual properties the Appearance section gives a value for; it takes a list of property names, such as colour, typography and spacing.
- `component-state-rows`: the interaction states the States section covers when the component takes them; it takes a list of state names, such as default, hover, pressed, focused, selected and disabled.
- `test-vector-id-format`: the form of a test vector's ID; it takes an ID pattern, such as a prefix and a number.

## How to keep the rules

This part is informative: it describes one way to keep the rules above.

### Saying a section has nothing to say

A required section with nothing to say keeps its heading and one line, such as "This component has no user interface, so it has no accessibility requirements of its own." A platform with nothing to add gets one line under Platform Notes, such as "tvOS: no additional considerations." A rendered form, such as a compiled skill, may drop the empty section; the source keeps it, so a reader can tell "nothing to say" from "forgotten".

### Giving target sizes per platform

Each platform publishes its own figures, so one number for all is wrong on at least one of them:

| Platform | Minimum target |
|----------|----------------|
| iOS, iPadOS, macOS, tvOS, watchOS | the default and minimum control sizes Apple gives for that platform; a button hit region of at least 44x44 pt |
| visionOS | a button hit region of at least 60x60 pt |
| Android | 48x48 dp |
| Windows | a 7.5 mm square (40x40 px at 135 PPI and 1.0x scale) |
| Web | 24x24 CSS px at WCAG 2.2 Level AA; 44x44 CSS px at Level AAA |

### Checking the structure with a tool

A heading-structure rule such as markdownlint's MD043 holds a set of files to one list of headings, with wildcards for optional runs, and reports a file whose headings differ. A custom markdownlint rule or a Vale `occurrence` or `script` check can count sections or look for a missing one. A JSON Schema with `required` and `prefixItems` can check frontmatter fields and an ordered section list once they are extracted.

## Examples

This part is informative: the examples below show the rules applied, and the text inside them is sample text.

A behavioral requirement, named, with its level stated by a keyword:

```markdown
- **ordered-list**: The control MUST keep its messages in the order they arrived.
```

A test vector that names the requirement it checks and pairs an input with its expected outcome:

```markdown
| ID | Requirement | Input | Expected |
|----|-------------|-------|----------|
| tv-01 | ordered-list | three messages arrive in order | they are shown in arrival order (passed) |
| tv-02 | ordered-list | the list is empty | inapplicable |
```

A Privacy section for a component that collects nothing:

```markdown
## Privacy

This component collects no data: nothing leaves the device.
```

Analytics event names that fit Firebase and Google Analytics, and one that does not:

```markdown
- `chat_message_sent` fits.
- `chat.message.sent` does not: a dot is not allowed.
```

## What a reviewer looks for

### The file and its sections

- Frontmatter missing a field the team's `ingredient-required-fields` setting lists.
- An H1 that differs from the frontmatter `title`.
- Sections out of the order the team's `ingredient-section-order` setting gives, or under a heading the list does not use.
- A required section dropped instead of kept with one line saying there is nothing to say.
- Requirement keywords in informative text, or informative text not labelled.

### Content

- An Overview that does not say what the component is, when to use it, when not to use it, or how it helps users.
- Behavioral requirements without keywords, in mixed styles, or without names in the team's form.
- No statement of security and privacy considerations.
- Appearance contrast given for the default state only.
- An Accessibility section without role, name, state announcements, keyboard interaction or focus order, or with one target size for every platform.
- Test vectors without expected outcomes, without the requirement they check, or with no failed or inapplicable case.
- A deep link through a custom URL scheme where a universal link or App Link would serve.
- Analytics event names with dots, or longer than 40 characters.
- A feature flag without its default.
- A Change History with dates outside ISO 8601, oldest first, or a released version edited.

## A complete review must establish

- Every MUST rule is kept, with no exception: `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `security-and-privacy-considerations-stated`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `tmpl-feature-flags-table`, `analytics-event-names-fit-platform-limits`, `released-version-immutable`
- Every SHOULD rule was checked, and is kept or the review says why not: `if-frontmatter-complete`, `if-title-heading`, `if-section-order`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `normative-and-informative-distinguished`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `component-research-summarized`, `behavioral-requirements-named`, `deprecated-features-identified`, `if-appearance`, `appearance-contrast-in-all-states`, `if-states`, `tmpl-states-table`, `states-include-hover-and-selected`, `accessibility-role-from-apg`, `accessibility-keyboard-interaction`, `accessibility-focus-order-documented`, `accessibility-not-applicable-stated`, `per-platform-target-sizes`, `tmpl-accessibility-options`, `accessibility-options-include-text-size`, `if-test-vectors`, `tmpl-test-vector-id-format`, `test-vectors-table`, `test-vectors-map-to-requirements`, `test-vectors-cover-pass-fail-inapplicable`, `if-edge-cases`, `assumptions-and-limitations-stated`, `out-of-scope-cases-stated`, `if-configuration`, `configuration-marks-required-and-defaults`, `if-platform-notes`, `tmpl-platform-notes-platforms`, `platform-notes-none-stated`, `deep-links-use-verified-https-links`, `tmpl-logging-subsystem-category`, `tmpl-localization-table`, `tmpl-analytics-events`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `if-design-decisions`, `tmpl-design-decisions-approved`, `if-compliance`, `compliance-status-includes-inapplicable`, `if-change-history`, `change-history-iso-dates`, `change-history-latest-first`
- Every MAY rule used is applied as written: `informative-sections-labelled`, `section-structure-machine-checked`, `requirement-keywords-without-section-flagged`, `tmpl-appearance-properties`, `disabled-state-exempt-from-contrast`
- Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it.

A review passes when it establishes every item above.

## A build must establish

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

## Rationale

This part is informative: it gives the reasons and sources behind the rules.

- **The team sets the lists.** JSON Schema's `required` names the properties an object must carry while leaving the rest optional, and the ACT Rules Format and RFC 7322 each name their required items and mark the rest optional. None of them says which fields or sections an ingredient holds, so the field list, the section order, the requirement-name and test-vector-ID forms, the appearance properties and the state list are slots the team fills.
- **A short required core.** RFC 2119 keeps imperatives for where they are needed and defines MAY as truly optional; the W3C QA Framework asks that optional features be identified; Nathan Curtis warns against delaying work with guidelines. Overview, Behavioral Requirements, Accessibility and the security and privacy statement stand at MUST because RFC 7322, the QA Framework, WCAG and ReSpec each require their counterpart.
- **Say nothing in one line.** RFC 8126 asks for an explicit "no actions" statement and keeps empty sections, which the RFC Editor may later remove; Apple's guidelines say "no additional considerations" where a platform adds nothing.
- **Each platform sets its own sizes.** Apple, Android, Windows and WCAG publish different minimum targets, and Apple's differ by platform, so one figure is wrong somewhere. Apple and Android both prefer verified web links to custom URL schemes, which Apple names a potential attack vector.
- **Names that the platform accepts.** Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics drops an event whose name is longer, so the limit is enforced, not advisory.
- **Tests from requirements.** The ACT Rules Format pairs each example with its expected outcome and asks for passed, failed and inapplicable cases; the QA Framework derives test assertions from requirements.
- **A record of changes.** Keep a Changelog lists the latest version first with ISO dates, Semantic Versioning forbids changing a released version, and the ACT Rules Format marks its change history non-normative.

## References

This part is informative: it lists the sources behind the rules.

- [RFC 7322: RFC Style Guide](https://www.rfc-editor.org/rfc/rfc7322.txt) (RFC Editor)
- [RFC 8126: Guidelines for Writing an IANA Considerations Section in RFCs](https://www.rfc-editor.org/rfc/rfc8126.txt) (IETF)
- [RFC 2119: Key words for use in RFCs to Indicate Requirement Levels](https://www.rfc-editor.org/rfc/rfc2119.txt) (IETF)
- [RFC 3339: Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.txt) (IETF)
- [QA Framework: Specification Guidelines](https://www.w3.org/TR/qaframe-spec/) (W3C)
- [Accessibility Conformance Testing (ACT) Rules Format 1.1](https://www.w3.org/TR/act-rules-format/) (W3C)
- [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) (W3C)
- [Button Pattern (ARIA Authoring Practices Guide)](https://www.w3.org/WAI/ARIA/apg/patterns/button/) (W3C)
- [ReSpec Documentation](https://respec.org/docs/) (ReSpec)
- [Semantic Versioning 2.0.0](https://semver.org/) (semver.org)
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) (keepachangelog.com)
- [Button](https://design-system.service.gov.uk/components/button/) (GOV.UK Design System)
- [Details](https://design-system.service.gov.uk/components/details/) (GOV.UK Design System)
- [Button: Nunjucks macro options](https://design-system.service.gov.uk/components/button/nunjucks/) (GOV.UK Design System)
- [Design System content pattern](https://github.com/alphagov/govuk-design-system-backlog/blob/master/docs/DESIGN_SYSTEM_CONTENT_PATTERN.md) (alphagov)
- [How we document components and patterns in the GOV.UK Design System](https://designnotes.blog.gov.uk/2018/11/05/how-we-document-components-and-patterns-in-the-gov-uk-design-system/) (Design in government)
- [Button: usage](https://carbondesignsystem.com/components/button/usage/) (Carbon Design System)
- [Button: accessibility](https://carbondesignsystem.com/components/button/accessibility/) (Carbon Design System)
- [Component checklist](https://carbondesignsystem.com/contributing/component-checklist) (Carbon Design System)
- [Button: usage (Fluent 2)](https://fluent2.microsoft.design/components/web/react/core/button/usage) (Microsoft)
- [Component Specifications](https://nathanacurtis.substack.com/p/component-specifications-1492ca4c94c) (Nathan Curtis)
- [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (Michael Nygard, Cognitect)
- [MD043 - Required heading structure](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md) (markdownlint)
- [Custom Rules](https://github.com/DavidAnson/markdownlint/blob/main/doc/CustomRules.md) (markdownlint)
- [occurrence](https://docs.vale.sh/checks/occurrence) (Vale)
- [script](https://docs.vale.sh/checks/script) (Vale)
- [object (Understanding JSON Schema)](https://json-schema.org/understanding-json-schema/reference/object) (json-schema.org)
- [array (Understanding JSON Schema)](https://json-schema.org/understanding-json-schema/reference/array) (json-schema.org)
- [Buttons (Human Interface Guidelines)](https://developer.apple.com/design/human-interface-guidelines/buttons) (Apple)
- [Accessibility (Human Interface Guidelines)](https://developer.apple.com/design/human-interface-guidelines/accessibility) (Apple)
- [Defining a custom URL scheme for your app](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app) (Apple)
- [Generating log messages from your code](https://developer.apple.com/documentation/os/generating-log-messages-from-your-code) (Apple)
- [App privacy details on the App Store](https://developer.apple.com/app-store/app-privacy-details/) (Apple)
- [Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/apps) (Android Developers)
- [Touch target size](https://support.google.com/accessibility/android/answer/7101858) (Android Accessibility Help)
- [Handling Android App Links](https://developer.android.com/training/app-links) (Android Developers)
- [Localize your app](https://developer.android.com/guide/topics/resources/localization) (Android Developers)
- [Provide information for Google Play's Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) (Play Console Help)
- [FirebaseAnalytics (Android API reference)](https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics) (Firebase)
- [[GA4] Collection and configuration limits](https://support.google.com/analytics/answer/9267744?hl=en) (Google Analytics Help)
- [Guidelines for touch targeting](https://learn.microsoft.com/en-us/windows/apps/design/input/guidelines-for-targeting) (Microsoft Learn)
- [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) (MDN)
- [prefers-contrast](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast) (MDN)
- [Flag Evaluation API (OpenFeature specification)](https://openfeature.dev/specification/sections/flag-evaluation) (OpenFeature)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-21 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation, from the ingredient-formatting research |
