# Research: ingredient-formatting

The structure of a cookbook ingredient, the atomic component spec in `cookbook/ingredients/` for UI elements, infrastructure patterns and dev bots: its frontmatter, title, section list and order, which sections may be omitted and how, what each section holds, and which checks a tool can decide. Researched 2026-12-06 against base commit `b4b0dac67452d9cbce20f757133c7d0043293b2a`. research.json holds every claim, its quote, citation, trust score and independence; this file gives the findings readably and names the claim ids.

Keyword case, and the lint severity a keyword gives, belong to `requirement-keywords`; rule ownership and strength mechanics belong to `rule-ownership-and-strength`. Where a rule here rests on those, only its structural part is judged.

## Best practices

**A short required core, the rest labelled optional.** Standards for specifications mark which of their sections are required and leave the rest optional: the RFC style guide lists its sections and says "Some of these sections are required, as noted" (`rfc7322-required-sections-marked`); the W3C ACT Rules Format names its required items and then lists the optional ones, each labelled "(optional)" (`act-required-items`, `act-optional-items`); the W3C specification guidelines ask that every optional feature be labelled so all can be found (`qa-identify-optional-features`). MAY means "truly optional" (`rfc2119-may-truly-optional`), and imperatives are to be used "with care and sparingly" (`rfc2119-imperatives-sparingly`). This supports `short-required-core-labelled-optional-rest` at SHOULD.

**Section order is recommended, not required, and no source fixes the list.** RFC 7322 says its body order is "strongly recommended", not required (`rfc7322-order-strongly-recommended`). GOV.UK, Carbon, Fluent, Apple's HIG and the ACT Rules Format each use a different section list. The sources support having a fixed list and order, but none fixes the ingredient's list, so `if-section-order` becomes the slot `ingredient-section-order`: the team keeps its 22-item list as the setting (`if-section-order-prior`). The strength the sources support for following the order is SHOULD.

*Why each section sits where it does, and why some may be omitted (brief question 5).* No source states a reason for any design system's order, so this rests on what each section depends on:

- **Overview** first, because it says what the component is, when to use it and when not to (`rfc7322-introduction-required`, `govuk-button-when-to-use`, `govuk-details-when-not-to-use`).
- **Behavioral Requirements** next. The requirements are what the later sections refer back to: the test vectors name them, and the Compliance section reports on them (`qa-test-assertion-derived-from-requirements`).
- **Appearance** and **States** follow, because they describe how the required behaviour looks.
- **Accessibility** follows the states it must announce (`wcag-name-role-value`).
- **Conformance Test Vectors** come after every requirement they test.
- **Edge Cases** and **Configuration** close the core.
- **The six MAY-omit sections** (Deep Linking, Localization, Accessibility Options, Feature Flags, Analytics, Privacy) are features many components lack. They may be omitted for the same reason ACT labels its optional items (`act-optional-items`).
- **Logging** and **Platform Notes** hold per-platform implementation detail.
- **Reference Implementations** is derived, never authored; ACT likewise makes a list of implementations optional (`act-implementations-optional`).
- **Design Decisions**, **Compliance** and **Change History** are records about the spec rather than parts of it. They sit last, as ACT puts its change history in a closing non-normative appendix (`act-change-history-non-normative`).

*The component-recipe list (brief question 6).* `component-recipe-sections-in-order` lists Overview, Behavioral Requirements, Appearance, States, Accessibility, Conformance Test Vectors and Edge Cases. Those are the first seven body sections of the ingredient order, in the same order, so the two lists agree. The seven-section list is a subset of the same slot, `ingredient-section-order` (`component-recipe-sections-in-order-prior`). `template-conformance` drops its own list when it is next written and points to this one.

**A section with nothing to say stays, with a one-line "none".** IETF's current practice keeps an empty section and states in it that there is nothing to do. The explicit statement shows the authors decided it deliberately, and that the section was not simply omitted (`rfc8126-no-actions-statement`, `rfc8126-empty-sections-kept`). The older practice was for the RFC Editor to remove such a section at publication, but the draft still had to carry it (`rfc7322-editor-removes-empty-iana`). The W3C guidelines say to state "no optional features" rather than say nothing (`qa-identify-optional-features`). Apple's HIG writes "No additional considerations for tvOS." (`hig-no-additional-tvos`). This supports `inapplicable-section-stated-not-omitted`, `accessibility-not-applicable-stated` and `platform-notes-none-stated` at SHOULD. The rule to say "none" holds for the source, even where a rendered form drops the empty section.

**Opening: what, when, when not, why.** RFC 7322 requires an Introduction that gives the document's motivation and applicability (`rfc7322-introduction-required`). The W3C guidelines require a defined scope (`qa-define-scope`), and ACT requires a title and a description (`act-required-items`). Together these support `if-overview` at MUST.

Design systems open with when to use a component (`govuk-button-when-to-use`, `carbon-when-to-use`) and when not to (`govuk-details-when-not-to-use`, `carbon-when-not-to-use`, `govuk-backlog-when-not-to-use`). The GOV.UK template's overview explains "in one line, how the component/pattern helps users" (`govuk-backlog-overview-helps-users`). These support `overview-states-when-to-use`, `overview-states-when-not-to-use` and `overview-states-why-to-use` at SHOULD.

**Requirements.** The W3C specification guidelines require several things, at MUST:

- a conformance clause (`qa-conformance-clause-required`), which supports `if-behavioral-requirements`;
- an indication of which requirements are mandatory, recommended or optional (`qa-mandatory-recommended-optional`), which supports `behavioral-requirements-keyword-levels`; ACT expresses this with RFC 2119 keywords (`act-rfc2119-terminology`, `rfc2119-must-absolute`);
- one consistent, distinguishable style for requirements (`qa-consistent-requirement-style`), which supports `behavioral-requirements-one-style`.

`behavioral-requirements-named` is supported as a practice, since each test must trace to a requirement (`qa-test-assertion-derived-from-requirements`) and ACT rules carry identifiers (`act-required-items`). No source fixes a naming form, though, so it becomes the slot `requirement-name-format`, and the team keeps bold kebab-case as its setting (`behavioral-requirements-named-prior`).

**Test vectors are recommended, not required, for a specification.** The W3C guidelines make "Write sample code or tests" and "Write test assertions" Good Practices (`qa-sample-tests-good-practice`, `qa-test-assertions-good-practice`), and Good Practices are recommendations only (`qa-good-practices-are-recommendations`). ACT requires passed, failed and inapplicable examples, but only of ACT rules (`act-examples-outcomes`). So `if-test-vectors` is contradicted at MUST, and the author writes it at **SHOULD**.

The following are supported at SHOULD:

- `test-vectors-table`: each example pairs an input with its expected outcome (`act-example-input-expected`).
- `test-vectors-map-to-requirements`: tests derive from requirements (`qa-test-assertion-derived-from-requirements`).
- `test-vectors-cover-pass-fail-inapplicable`: `act-examples-outcomes`.

`tmpl-test-vector-id-format` becomes the slot `test-vector-id-format`: an identifier is supported (`act-required-items`), but no source fixes `component-001`.

**Edge cases, assumptions, scope.** "Define an error handling mechanism" is a Good Practice (`qa-error-handling`, `qa-good-practices-are-recommendations`), so `if-edge-cases` is contradicted at MUST, and the author writes it at **SHOULD**.

`assumptions-and-limitations-stated` is supported. ACT rules must list "known assumptions, limitations or any exceptions" (`act-assumptions`), and GOV.UK keeps a Known issues section (`govuk-known-issues`). `out-of-scope-cases-stated` is supported by the required scope (`qa-define-scope`).

**Accessibility is considered in every spec.** The W3C guidelines say accessibility "must be considered in the specification of all Web technologies" (`qa-accessibility-considered`). WCAG 4.1.2 at Level A requires every UI component's role, name and state changes to be exposed (`wcag-name-role-value`), and Carbon requires WCAG AA (`carbon-wcag-aa-must`). This supports `if-accessibility` at MUST.

Carbon's component checklist asks that "Flow of focus is clearly documented" (`carbon-focus-flow-documented`). This is a **new** rule, `accessibility-focus-order-documented`, at SHOULD.

**Contrast in every state, with disabled exempt.** Carbon's checklist requires 4.5:1 for all text "with the exceptions of disabled states" (`carbon-text-contrast-except-disabled`), and Fluent says the same of disabled buttons (`fluent-disabled-exempt`). This is a **new** rule, `disabled-state-exempt-from-contrast`, at MAY: a disabled state may fall below the contrast the other states keep.

**Change history, dates, immutability.** None of the following sources requires a change history:

- Keep a Changelog puts the latest version first, with its date (`keepachangelog-latest-first`).
- Every HIG page ends with a Change log table (`hig-change-log`).
- ACT ends with a non-normative change history (`act-change-history-non-normative`).
- Component specs record a version per merge (`curtis-versions-per-merge`).

So `if-change-history` is contradicted at MUST, and the author writes it at **SHOULD**. Ordering the history latest first is a **new** rule, `change-history-latest-first`, at SHOULD.

`change-history-iso-dates` is supported at SHOULD (`keepachangelog-iso-date`, `rfc3339-iso-profile`). Apple's change log uses dates like "December 16, 2025", so ISO dates are a choice, not universal practice.

`released-version-immutable` is supported at MUST: "the contents of that version MUST NOT be modified" (`semver-release-immutable`).

**Further practices no rule covers:**

- `security-and-privacy-considerations-stated` (**new**, MUST for a spec with normative content). Every RFC must contain a security considerations section (`rfc7322-security-considerations-required`), and W3C requires privacy and security considerations of specifications with normative content (`respec-privsec-section`).
- `normative-and-informative-distinguished` (**new**, SHOULD). This rests on `qa-distinguish-normative-informative` and `qa-avoid-normative-language-informative`.
- `deprecated-features-identified` (**new**, SHOULD). A new version names what it deprecates, or says nothing was deprecated (`qa-deprecated-features`).
- `component-research-summarized` (**new**, SHOULD). GOV.UK's template summarises "the research that supports this component" (`govuk-research-section`).

**The compliance section.** ACT's outcomes are passed, failed and inapplicable (`act-examples-outcomes`). That supports `compliance-status-includes-inapplicable`, and finds against `if-compliance`'s `partial` value. No source requires a compliance section in a component spec, so `if-compliance` is contradicted, and the author writes it at **SHOULD**, with the inapplicable status.

**The design decisions section.** Nygard keeps decision records and marks each one's status (`nygard-adr-collection`, `nygard-adr-status`), which supports `tmpl-design-decisions-approved`. No source requires a decisions section in a spec, so `if-design-decisions` is contradicted at MUST, and the author writes it at **SHOULD**.

**Rules no source speaks to.** These rules are this cookbook's own design. No outside source speaks to them, so each is `unsupported` and returns to the team with its `-prior` claim:

- `if-applicability`: the `type: ingredient` membership of `ingredients/`.
- `tmpl-approval-fields`: the `approved-by` / `approved-date` frontmatter pair.
- `if-type-field`: the `type` field's value.
- `template-carries-test-vectors`: what `_template.md` carries.
- `if-logging`: a required Logging section. Apple documents how to name a logger (below), but no source asks a component spec to carry a logging section.
- `if-reference-implementations`: cookr's `index.json` records and its derived section.
- `tmpl-compliance-link-form`: the `cookbook:` UUID link form for checks.

`if-frontmatter-complete` is supported as a practice: a schema names its required fields, and leaves the rest optional (`json-schema-required`, `json-schema-properties-not-required`, `act-required-items`). No source fixes which fields, so it becomes the slot `ingredient-required-fields`, and the team keeps its 17-field list (`if-frontmatter-complete-prior`).

## Known solutions

**Checking structure with tools.** Several existing tools check document structure. These support `section-structure-machine-checked` (MAY):

- **markdownlint MD043** checks a file's headings against a fixed list. It "can be used to enforce a standard heading structure for a set of files" (`md043-heading-list`), and it fires when the headings do not match (`md043-mismatch-triggers`).
  - Its wildcards `*`, `+` and `?` stand for unspecified headings (`md043-wildcards`). It has no form for a *named* optional heading.
  - Custom markdownlint rules can do everything the built-in rules can (`markdownlint-custom-rules`), so a team can write a rule that knows its named optional sections.
- **Vale** checks headings in two ways:
  - its `occurrence` check sets a minimum or maximum number of times a token appears, so it can require a heading (`vale-occurrence`);
  - its `script` check runs arbitrary logic (`vale-script`).
- **JSON Schema** checks the frontmatter and the section order:
  - `required` lists the frontmatter fields that must be present (`json-schema-required`). Defined properties are otherwise optional (`json-schema-properties-not-required`).
  - `prefixItems` checks an array position by position (`json-schema-prefixitems`). Section order can therefore be checked once the sections are parsed into an ordered array; no keyword orders an object's keys.
- **ReSpec**, the W3C's specification tool, has three relevant lints:
  - a section with no heading (`respec-section-heading-lint`);
  - RFC 2119 keywords without a conformance section (`respec-rfc2119-no-conformance`);
  - a missing privacy and security section (`respec-privsec-section`).

The ReSpec lint for keywords without a conformance section supports `requirement-keywords-without-section-flagged` (MAY).

MD043 enforces each heading as given, and ReSpec warns on a section with no heading. Both support `present-section-uses-specified-heading` at SHOULD (`md043-heading-list`, `md043-mismatch-triggers`, `respec-section-heading-lint`).

**Labelling non-normative sections.** ReSpec's `informative` class prepends the standard line "This section is non-normative." (`respec-informative-class`), and the ACT Rules Format marks its change history the same way (`act-change-history-non-normative`). This supports `informative-sections-labelled` at MAY.

**Title and H1.** ReSpec asks that the `<title>` and the H1 be kept in sync, and it *warns* when they differ (`respec-title-h1-sync`). The practice is supported at warning strength, so `if-title-heading` is contradicted at MUST, and the author writes it at **SHOULD**.

**Configuration tables.** GOV.UK documents each component's options in a table (`govuk-options-table`). It marks the options the component needs as "Required" (`govuk-options-required-marked`), and it states each option's default (`govuk-option-default-stated`). That table is documentation practice, not a requirement, so `if-configuration` is contradicted at MUST, and the author writes it at **SHOULD**. The new rule `configuration-marks-required-and-defaults` (SHOULD) records marking the required options and stating each default.

**Feature flags.** The OpenFeature specification requires every flag evaluation to take a flag key and a default value (`openfeature-flag-key-default`). This supports `tmpl-feature-flags-table` at MUST.

**A "none" privacy statement.** ReSpec's example privacy section reads "This specification introduces no new privacy or security concerns…" (`respec-privsec-none-example`). Together with IETF's practice of keeping empty sections (`rfc8126-empty-sections-kept`), this supports `privacy-states-none-collected` at SHOULD.

## Platform guidelines

**Target sizes differ by platform.** Each platform owner sets its own minimum target size:

- **Apple** gives a default and a minimum control size per platform (`hig-control-size-table`):
  - iOS and iPadOS: 44x44 pt and 28x28 pt;
  - macOS: 28 and 20;
  - tvOS: 66 and 56;
  - visionOS: 60 and 28;
  - watchOS: 44 and 28.

  A button's hit region is at least 44x44 pt, or 60x60 pt in visionOS (`hig-button-hit-region`).
- **Android** recommends at least 48x48 dp (`android-touch-target-48dp`), and Material components in Compose pad themselves to that size (`google-help-48dp-material`).
- **Windows** sets a 7.5 mm square: 40x40 pixels at 135 PPI and 1.0x scale (`ms-touch-target-7-5mm`).
- **The web**, under WCAG 2.2, sets 24 by 24 CSS pixels at Level AA (`wcag-target-size-aa`) and 44 by 44 at Level AAA (`wcag-target-size-aaa`).

This supports `per-platform-target-sizes` and `accessibility-min-target-size` at SHOULD. The Android "8 dp apart" spacing in `per-platform-target-sizes` was not found on a fetched Android page, so the author should drop that figure or source it.

`tmpl-accessibility-min-tap-target` is **contradicted**: the template's single "Minimum tap target: 44×44pt" is wrong outside iOS (`hig-control-size-table`, `android-touch-target-48dp`, `ms-touch-target-7-5mm`, `wcag-target-size-aa`). The author replaces it with a per-platform item.

`tmpl-platform-notes-platforms` is supported at SHOULD: one entry per targeted platform, because the platforms' guidelines differ (`hig-control-size-table`, `android-touch-target-48dp`, `ms-touch-target-7-5mm`).

**Role, label, states, keyboard.** The following are supported:

- `accessibility-role`, `accessibility-label` and `accessibility-state-announcements`, at MUST. WCAG 4.1.2 requires each UI component's name and role to be determinable, and its state changes to be notified (`wcag-name-role-value`). Status messages must also reach assistive technologies without moving focus (`wcag-status-messages`).
- `accessibility-role-from-apg` and `accessibility-label`, by the ARIA Authoring Practices button pattern. It gives a button the role `button` and an accessible label (`apg-button-role`, `apg-button-label`).
- `accessibility-keyboard-interaction`, at SHOULD. The APG pattern documents keyboard interaction (Space and Enter activate) beside roles, states and properties (`apg-button-keyboard`), as does Carbon (`carbon-keyboard`). WCAG requires all functionality to be keyboard operable (`wcag-keyboard`).

**States.** Apple documents button states visually. It says to "Always include a press state for a custom button" (`hig-press-state`). On visionOS it shows four states: Idle, Hover, Selected and Unavailable (`hig-visionos-states`).

This supports `states-include-hover-and-selected`. States are documented and recommended, but no source requires a States section, so `if-states` is contradicted at MUST, and the author writes it at **SHOULD**. The row list becomes the slot `component-state-rows`, and the team keeps Default, Pressed, Disabled, Focused and Loading as its setting (`tmpl-states-table-prior`).

**Contrast.** Fluent 2 requires button text at 4.5:1 and icons at 3:1 "in all interactive states" (`fluent-contrast-all-states`). WCAG sets 4.5:1 for text and 3:1 for UI components (`wcag-contrast-text`, `wcag-contrast-non-text`). This supports `appearance-contrast-in-all-states` at SHOULD.

**Accessibility options.** These sources support `tmpl-accessibility-options` at SHOULD:

- Apple:
  - Reduce Motion reduces automatic and repetitive animation (`hig-reduce-motion`);
  - Increase Contrast gives a higher-contrast scheme (`hig-increase-contrast`);
  - information is conveyed by more than colour alone (`hig-more-than-color`);
  - Dynamic Type is the systemwide text size (`hig-dynamic-type`).
- WCAG:
  - motion triggered by interaction can be disabled (`wcag-animation-interactions`);
  - colour is never the only means of conveying information (`wcag-use-of-color`).
- On the web, `prefers-reduced-motion` and `prefers-contrast` read the user's settings (`mdn-prefers-reduced-motion`, `mdn-prefers-contrast`).

`accessibility-options-include-text-size` is **contradicted** at MUST. WCAG 1.4.4 requires 200 percent text resize for web content at Level AA (`wcag-resize-text-200`). Apple only says "Ideally" 200 percent, and 140 percent on watchOS (`hig-text-200`). The sources split on requiring it, so the author writes it at **SHOULD**, with Apple's watchOS figure.

**Deep links.** Apple accepts custom URL schemes, but "universal links are strongly recommended" (`apple-universal-links-recommended`). It also warns that a URL scheme is "a potential attack vector into your app" (`apple-url-scheme-attack-vector`). Android App Links are deep links verified against the app's own website (`android-app-links-verified`).

This supports `deep-links-use-verified-https-links` at SHOULD. It **contradicts** `tmpl-deep-linking-patterns`, whose Apple row is `{{app_scheme}}://component-name`; the author replaces that row with an https universal link.

**Localization.** Android asks that each string's context be described for the translator (`android-string-context`). This supports `tmpl-localization-table` and its Context column.

**Analytics.** Firebase event names hold 1 to 40 letters, digits or underscores, and start with a letter (`firebase-event-name-chars`). Google Analytics does not process a longer name (`ga4-event-name-40-limit`). This supports `analytics-event-names-fit-platform-limits` at MUST, since the platform drops an event that breaks the limits.

It **contradicts** `tmpl-analytics-events`: the template's dotted names, such as `component_name.viewed`, are invalid on Firebase. The author changes them to an underscore form, such as `component_name_viewed`.

**Privacy.** Apple defines "collect" as sending data off the device and keeping it longer than servicing the request in real time needs (`apple-collect-definition`). This supports the distinction `tmpl-privacy-fields` draws.

Google Play's data safety section asks whether collected data is encrypted in transit (`play-encryption-in-transit`). This supports `privacy-states-encryption-in-transit` at SHOULD.

**Logging.** On Apple platforms, a logger's subsystem names a large functional area (`apple-log-subsystem`), and its category names a component within it (`apple-log-category`). Apple says to "Use any convention you want for these strings" (`apple-log-any-convention`). This supports `tmpl-logging-subsystem-category` at SHOULD. No platform owner asks a spec to carry a Logging section (see `if-logging` above).

**Platform considerations.** Apple's HIG pages carry a Platform considerations section. A platform with nothing to add is given one line (`hig-no-additional-tvos`, `hig-accessibility-no-additional`). That is practice, not a requirement, so `if-platform-notes` is contradicted at MUST, and the author writes it at **SHOULD**.

## The expert's view

**Specify the parts, not just the picture.** Nathan Curtis, a design-systems practitioner, describes a component spec as starting from an anatomy that "breaks down a component into parts, itemizes and names each one" (`curtis-anatomy`). He warns that design files "don't reveal everything you need to know" (`curtis-specs-beyond-design-files`).

That supports describing appearance, but as a recommendation. `if-appearance` is contradicted at MUST, and the author writes it at **SHOULD**. Its property list becomes the slot `appearance-properties`: no source fixes which properties, so the team keeps its eight as the setting (`tmpl-appearance-properties-prior`).

**Keep the spec lean.** Curtis advises: "Don't get stuck delaying or complicating specs with guidelines" (`curtis-dont-delay-with-guidelines`). RFC 2119 asks that imperatives be used sparingly (`rfc2119-imperatives-sparingly`). Both argue for the short required core.

**Say when not to use it, and admit the gaps.** The GOV.UK team documents "when not to use it" and what to use instead (`hupe-when-not-to-use`). It puts known problems under a "Known issues" heading (`hupe-known-issues`), because "Being honest about gaps is the first step to filling them" (`hupe-honest-gaps`).

**Record decisions with a status.** Nygard keeps significant decisions as a collection of short records (`nygard-adr-collection`). Each record is "proposed" until stakeholders agree, then "accepted", and later "deprecated" or "superseded" (`nygard-adr-status`). The cookbook's `pending` and `yes` map to proposed and accepted.

**Keep informative text informative.** "Try to avoid language that sounds normative in an informative section" (`qa-avoid-normative-language-informative`).

**What people usually get wrong:**

- Making every section a MUST, when the sources require only a core and recommend the rest.
- Copying one platform's value, such as 44x44pt, everywhere.
- Event names the analytics platform silently drops.
- Custom URL schemes where verified links are recommended.
- Leaving out a section silently instead of saying "none".
