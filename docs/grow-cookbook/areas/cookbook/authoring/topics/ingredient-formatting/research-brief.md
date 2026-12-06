# Research brief: ingredient-formatting

- **Area:** `cookbook/authoring`
- **Topic:** `ingredient-formatting` (existing, integrated once; this is a whole-topic re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`; the old run is archived in `run-1/`)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/ingredient-formatting`
- **Base commit:** `b4b0dac67452d9cbce20f757133c7d0043293b2a` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain technical writing; method practitioner and standards sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner ruling, Owner question 3: "no escalation for any topic. Each keeps its proposed bar.").

## Scope

The structure of a cookbook ingredient: the atomic component spec in
`cookbook/ingredients/`, for UI elements, infrastructure patterns and
autonomous dev bots. Its frontmatter, its title, its section list and
order, which sections may be omitted and how an omission is marked, what
each section holds, and which checks a tool can decide.

**Not this topic's, cite never restate:**
- keyword case (RFC 8174) and the severity a rule's keyword gives a lint
  finding: `cookbook/guidelines/cookbook/authoring/requirement-keywords`
  (owner ruling Q10 + Q11). Judge only the structural part of a rule that
  rests on them, and say so in the verdict's research.md line.
- who owns a statement, what earns a rule its strength, how a value no source
  fixes becomes a slot, and how rules are renamed and merged:
  `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`.


## Research questions (from the area plan, verbatim)

1. Best practice: how do component specification templates (design-system component pages, interface specs) order their sections, and which sections may be omitted for a component without UI?
2. Known solutions: how do JSON Schema, markdownlint's required-headings rule and Vale check a long fixed section order with optional sections, and which of the draft's 17 checks can a tool decide?
3. Platform guidelines: what do published design-system documentation guides (Material, Apple Human Interface Guidelines, Fluent) and W3C's specification conventions require of a component specification's sections?
4. The expert's view: what do specification authors say about long mandatory templates, empty sections and "not applicable" markers?
5. **Ingredient section order rationale**: for each of the 21 sections, find the reason its place and its MAY-omit status rest on, and state the order and the optional set the research supports.
6. `template-conformance`'s component-recipe section list (Overview, Behavioral Requirements, Appearance, States, Accessibility, Conformance Test Vectors, Edge Cases) moves here (owner ruling Q8): research it with the ingredient template's sections, state how the two lists reconcile, and record that `template-conformance` drops the list when it is next written.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the published design-system
documentation guides (Material Design, Apple Human Interface Guidelines,
Microsoft Fluent), the W3C's specification conventions (including WAI-ARIA
Authoring Practices for component patterns), and the tools' own
documentation (JSON Schema, markdownlint, Vale).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, the vendors' own documentation) come before secondary ones; a secondary source only for what no primary source covers, said so in the claim's trust basis.
- This is fresh research. The artifact's present `research/` is replaced by yours: never copy a claim, quote or verdict from it, and never treat the rules below, or any cookbook text, as a source.
- Verify every rule below. Each is quoted **verbatim**, with the file it is in and the base commit, as a claim to check, never as a source. The rule's citation, at the end of its bullet in the file, is left out of the quote: it pointed at the research being replaced.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Settle each verdict by the rules in the research prompt (rule 2 strength, then rule 4 slot, then a real split). A MUST is `supported` only by a source that requires the practice; sources that recommend it make the rule `contradicted`, to be written at SHOULD. A rule that fixes a value (a number, a cap, a list a team could choose otherwise) that the sources support having but do not fix is a `slot`, naming its `-prior` claim.
- A rule that is a tool's behaviour (what `cookr` compiles, indexes or validates) rather than a practice: judge whether the research supports the practice it encodes; where no outside source speaks to it at all, it is `unsupported` with its `-prior` claim, and research.md says why.
- Find what the topic is missing: practice the research finds that no rule covers, each a `new` verdict naming the rule stage 3 will write, at the strength its sources support.
- A rule's `-prior` claim: `url` `git:b4b0dac67452d9cbce20f757133c7d0043293b2a:cookbook/guidelines/cookbook/authoring/ingredient-formatting/rules.md`, `title` `ingredient-formatting (rules.md)`.

## Rules to verify

Each rule below is named; the names are fixed from here on. Rules marked
**no RFC keyword** have no MUST, SHOULD or MAY in their text (outside code
spans).

### From `cookbook/guidelines/cookbook/authoring/ingredient-formatting/rules.md` at `b4b0dac67452d9cbce20f757133c7d0043293b2a`

1. **if-applicability**:
   > This category applies to any file with `type: ingredient` in its frontmatter. All files in `ingredients/` (and its subdirectories) MUST have this type, except `_template.md`.

2. **if-frontmatter-complete**:
   > All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`. There is no `domain` field.
   >
   > The artifact's `id` is its identity: every link to it stores that UUID. Its rdid and folder path are held in the cookbook's `index.json`, never in the artifact; `cookr validate` fails when the index and the folders disagree.
   >
   > **Applies when:** always.
   >
   > **Required fields:** id, title, type, version, status, language, created, modified, author, copyright, license, summary, platforms, tags, depends-on, related, references.

3. **tmpl-approval-fields**:
   > An ingredient's frontmatter SHOULD carry the template's approval fields: the template's frontmatter carries two fields the draft's required list lacks: "approved-by: \"\"" and "approved-date: \"\"".

4. **if-type-field**:
   > The `type` field MUST be `ingredient`.
   >
   > **Applies when:** always.

5. **if-title-heading**:
   > The first H1 heading MUST match the frontmatter `title` field exactly.
   >
   > **Applies when:** always.

6. **if-section-order**:
   > Ingredients MUST follow this section order. Optional sections (marked MAY) can be omitted entirely but MUST NOT appear out of order.
   >
   > 1. YAML frontmatter
   > 2. `# Title`
   > 3. `## Overview`
   > 4. `## Behavioral Requirements`
   > 5. `## Appearance`
   > 6. `## States`
   > 7. `## Accessibility`
   > 8. `## Conformance Test Vectors`
   > 9. `## Edge Cases`
   > 10. `## Configuration`
   > 11. `## Deep Linking` (MAY omit)
   > 12. `## Localization` (MAY omit)
   > 13. `## Accessibility Options` (MAY omit)
   > 14. `## Feature Flags` (MAY omit)
   > 15. `## Analytics` (MAY omit)
   > 16. `## Privacy` (MAY omit)
   > 17. `## Logging`
   > 18. `## Platform Notes`
   > 19. `## Reference Implementations` (MAY: derived from `index.json` when compiled; never authored)
   > 20. `## Design Decisions`
   > 21. `## Compliance`
   > 22. `## Change History`

7. **short-required-core-labelled-optional-rest**:
   > The ingredient format SHOULD label every section either required or optional, so that every optional section can be found: the required sections are those `if-section-order` does not mark "(MAY omit)" or "(MAY: …)" (`## Appearance` and `## States` by UI ingredients only, per `if-appearance` and `if-states`), and the optional sections are those it marks.

8. **present-section-uses-specified-heading**:
   > A section that is present SHOULD use its specified heading and heading level.

9. **inapplicable-section-stated-not-omitted**:
   > A section an ingredient carries that has nothing to say for it SHOULD say so in one line, as Apple's "No additional considerations for tvOS." does, rather than stand empty, so that a reader can tell a deliberate 'none' from an omission. This holds for the source, even where a published or rendered form drops the empty section, as the RFC Editor does at publication and GOV.UK's template does on its website.

10. **informative-sections-labelled**:
   > A section that states no requirements MAY be marked non-normative, with the line "This section is non-normative."

11. **section-structure-machine-checked**:
   > An ingredient's structure MAY be checked by a tool rather than by a reader: its headings against a fixed list (markdownlint's MD043, whose wildcards `*`, `+` and `?` stand for unspecified headings), a required heading's absence (Vale's occurrence check), a missing required section or a section with no heading (as ReSpec lints a specification), and named optional sections by a custom rule (markdownlint custom rules, Vale's script check); its frontmatter fields with JSON Schema's `required`, and its section order with `prefixItems` once the sections are parsed into an ordered array, since a schema cannot check the order of an object's keys.

12. **requirement-keywords-without-section-flagged**:
   > A tool MAY warn when an ingredient uses RFC 2119 keywords but has no `## Behavioral Requirements` section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing.

13. **component-recipe-sections-in-order**:
   > - **must-contain-template-sections-in-order**: The recipe MUST contain all sections defined in the standard template, in the prescribed order.
   >   - For component recipes, the required sections in order are: **Overview**, **Behavioral Requirements**, **Appearance**, **States**, **Accessibility**, **Conformance Test Vectors**, **Edge Cases**.

14. **if-overview**:
   > The ingredient MUST have a `## Overview` section with a brief description of what the component is.
   >
   > **Applies when:** always.

15. **overview-states-when-to-use**:
   > The `## Overview` SHOULD say when to use the component.

16. **overview-states-when-not-to-use**:
   > The `## Overview` SHOULD say when not to use the component.

17. **overview-states-why-to-use**:
   > The `## Overview` SHOULD say why the component should be used.

18. **if-behavioral-requirements**:
   > The ingredient MUST have a `## Behavioral Requirements` section that states its conformance requirements.
   >
   > **Applies when:** always.

19. **behavioral-requirements-keyword-levels**:
   > Each requirement in `## Behavioral Requirements` MUST carry an RFC 2119 keyword that indicates whether it is mandatory (MUST), recommended (SHOULD) or optional (MAY).

20. **behavioral-requirements-one-style**:
   > Every requirement in `## Behavioral Requirements` MUST be written in one consistent style that tells it apart from the section's other text.

21. **behavioral-requirements-named**:
   > Each requirement SHOULD carry a unique name in bold kebab-case, `**must-do-something**: Component MUST ...`, so that each test vector can map to the requirement it tests.

22. **if-appearance**:
   > The ingredient MUST have a `## Appearance` section defining visual properties: corner radius, padding, font, background, foreground, border, shadow, and size constraints.
   >
   > **Applies when:** UI ingredients (components, panels, windows). MAY be omitted for infrastructure ingredients.

23. **tmpl-appearance-properties**:
   > An `## Appearance` section MAY give a value for each visual property the template lists: corner radius; padding (vertical × horizontal); font (weight, size); background (color value or description); foreground/text (color value or description); border (width, color, if any); shadow (offset, blur, color, if any); and min/max size (constraints, if any).

24. **appearance-contrast-in-all-states**:
   > The colors an `## Appearance` section gives SHOULD keep text at 4.5:1 and icons at 3:1 contrast against their background in every interactive state.

25. **if-states**:
   > The ingredient MUST have a `## States` section with a table defining visual state changes (default, pressed, disabled, focused, loading, etc.).
   >
   > **Applies when:** UI ingredients with interactive states. MAY be omitted for infrastructure ingredients.

26. **tmpl-states-table**:
   > A `## States` section SHOULD be a table of `| State | Appearance change |` with a row for each state the component takes; the template's rows are Default, Pressed, Disabled, Focused and Loading.

27. **states-include-hover-and-selected**:
   > A component that can be hovered or selected SHOULD have Hover and Selected rows in its `## States` table.

28. **if-accessibility**:
   > The ingredient MUST have a `## Accessibility` section.
   >
   > **Applies when:** always.

29. **accessibility-role**:
   > The `## Accessibility` section MUST give the component's role or trait (for example, button, heading, text field), the role assistive technologies determine programmatically.
   >
   > **Applies when:** UI ingredients; an infrastructure ingredient follows `accessibility-not-applicable-stated`.

30. **accessibility-role-from-apg**:
   > Where the ARIA Authoring Practices Guide has a pattern for the component, the role given SHOULD be the one that pattern states (a button has role `button`).

31. **accessibility-label**:
   > The `## Accessibility` section MUST state the component's label requirements: the name assistive technologies determine programmatically for it.
   >
   > **Applies when:** UI ingredients; an infrastructure ingredient follows `accessibility-not-applicable-stated`.

32. **accessibility-state-announcements**:
   > The `## Accessibility` section MUST state how each change to the component's states (for example, loading, disabled) is notified to assistive technologies.
   >
   > **Applies when:** UI ingredients; an infrastructure ingredient follows `accessibility-not-applicable-stated`.

33. **accessibility-min-target-size**:
   > The `## Accessibility` section SHOULD give the component's minimum target size.

34. **accessibility-not-applicable-stated**:
   > An infrastructure ingredient's `## Accessibility` section SHOULD say that accessibility is out of scope for it, and why, rather than stand empty.

35. **accessibility-keyboard-interaction**:
   > The `## Accessibility` section SHOULD describe the component's keyboard interaction, beside its role, states and properties.

36. **per-platform-target-sizes**:
   > The minimum target size the `## Accessibility` section gives SHOULD be stated for each platform from that platform's own guidelines, not as one value: Apple's per-platform control sizes (default and minimum: iOS and iPadOS 44x44 pt and 28x28 pt; macOS 28 and 20; tvOS 66 and 56; visionOS 60 and 28; watchOS 44 and 28), with a button's hit region at least 44x44 pt (60x60 pt in visionOS); Android's 48x48 dp, 8 dp apart; Windows' 7.5 mm square (40x40 pixels at 135 PPI and 1.0x scale); and on the web WCAG 2.2's 24 by 24 CSS pixels at Level AA, 44 by 44 at Level AAA.

37. **tmpl-accessibility-min-tap-target**:
   > An ingredient's `## Accessibility` section SHOULD hold the template's items: "- Role/trait (e.g., button, heading, text field)
   > - Label requirements
   > - Announce state changes (e.g., loading, disabled)
   > - Minimum tap target: 44×44pt"

38. **if-test-vectors**:
   > The ingredient MUST have a `## Conformance Test Vectors` section whose vectors each pair an input with the outcome expected for it.
   >
   > **Applies when:** always.

39. **test-vectors-table**:
   > The `## Conformance Test Vectors` SHOULD be a table of `| ID | Requirements | Input | Expected |`: each vector's identifier, the requirements it tests, its input and its expected outcome.

40. **tmpl-test-vector-id-format**:
   > Each test vector SHOULD carry a unique ID in the template's form, `component-001`.

41. **test-vectors-map-to-requirements**:
   > Each test vector SHOULD name, in its Requirements column, the named requirements of `## Behavioral Requirements` it tests (the template's `do-something`).

42. **test-vectors-cover-pass-fail-inapplicable**:
   > The `## Conformance Test Vectors` section SHOULD give each requirement vectors whose expected outcome is passed, failed and inapplicable.

43. **template-carries-test-vectors**:
   > The ingredient template, `_template.md`, SHOULD carry a `## Conformance Test Vectors` section, so that each new ingredient starts with a place for its test vectors.

44. **if-edge-cases**:
   > The ingredient MUST have a `## Edge Cases` section describing boundary conditions, error states, and unexpected input scenarios.
   >
   > **Applies when:** always.

45. **assumptions-and-limitations-stated**:
   > The `## Edge Cases` section SHOULD also list the ingredient's known assumptions, limitations and exceptions.

46. **out-of-scope-cases-stated**:
   > The `## Edge Cases` section SHOULD say which cases are out of scope, and why.

47. **if-configuration**:
   > The ingredient MUST have a `## Configuration` section with a table listing configurable options: Option, Type, Default, Description. If the ingredient has no configurable options, the section MUST be present with a note stating "This ingredient has no configurable options."
   >
   > **Applies when:** always.

48. **tmpl-deep-linking-patterns**:
   > An ingredient's `## Deep Linking` section SHOULD follow the template's table: "| Platform | URL Pattern |" with rows "| Apple | `{{app_scheme}}://component-name` |", "| Android | `https://{{app_domain}}/component-name` |", "| Web | `/component-name` |".

49. **deep-links-use-verified-https-links**:
   > The deep links a `## Deep Linking` section defines SHOULD be verified https links: universal links on Apple platforms and App Links on Android. Apple accepts a custom URL scheme but strongly recommends universal links, and a custom URL scheme is a potential attack vector into the app.

50. **tmpl-localization-table**:
   > A `## Localization` section SHOULD list each string in a table of `| String Key | Default (en) | Context |`, its Context describing where the string is used, for the translator.

51. **tmpl-accessibility-options**:
   > An `## Accessibility Options` section SHOULD document which accessibility display options the component responds to, in a table of `| Option | Behavior |` with rows for Reduce Motion (fewer automatic and repetitive animations, and motion triggered by interaction can be disabled unless it is essential), Increase Contrast (a higher-contrast color scheme), Differentiate Without Color (information conveyed by more than color alone) and, on Apple platforms that offer it, Dynamic Type (text the person resizes); on the web, Reduce Motion and Increase Contrast are read with the `prefers-reduced-motion` and `prefers-contrast` media features.

52. **accessibility-options-include-text-size**:
   > An ingredient that shows text MUST state in `## Accessibility Options` how its text resizes up to 200 percent without loss of content or function (WCAG Level AA), so that section, which `if-section-order` lets other ingredients omit, is present in it.

53. **tmpl-feature-flags-table**:
   > A `## Feature Flags` section MUST give each flag its key and its default value.

54. **tmpl-analytics-events**:
   > An ingredient's `## Analytics` section SHOULD follow the template's table: "| Event | Properties | When |" with rows "| `component_name.viewed` | `{}` | Component appears on screen |" and "| `component_name.interacted` | `{ action: string }` | User interacts with component |".

55. **analytics-event-names-fit-platform-limits**:
   > Where an ingredient's analytics events are sent to Firebase Analytics, each event name MUST hold only letters, digits and underscores, start with a letter and run to at most 40 characters.

56. **tmpl-privacy-fields**:
   > A `## Privacy` section SHOULD state **Data collected** (None, or what is collected), **Storage** (where and how data is stored), **Transmission** (whether data leaves the device) and **Retention** (how long data is kept), so that a reader can tell whether data is collected: sent off the device and kept longer than servicing the request in real time needs, rather than processed ephemerally, in memory only.

57. **privacy-states-none-collected**:
   > The `## Privacy` section of an ingredient that collects no data SHOULD say that no data is collected.

58. **privacy-states-encryption-in-transit**:
   > A `## Privacy` section SHOULD also say whether data that leaves the device is encrypted in transit.

59. **if-logging**:
   > The ingredient MUST have a `## Logging` section defining: subsystem, category, and a table of log events with columns: Event, Level, Message.
   >
   > **Applies when:** always.

60. **tmpl-logging-subsystem-category**:
   > Where the `## Logging` section names a subsystem and a category (both optional on Apple's Logger), they SHOULD carry Apple's meaning: the subsystem a large functional area of the app, the category a specific area within it (the template's `{{bundle_id}}` and `ComponentName`).

61. **if-platform-notes**:
   > The ingredient MUST have a `## Platform Notes` section with per-platform implementation guidance. At minimum: SwiftUI, Compose, React/Web.
   >
   > **Applies when:** always. Single-platform ingredients list only the target platform.

62. **tmpl-platform-notes-platforms**:
   > `## Platform Notes` SHOULD carry an entry for each platform the ingredient targets among those the template lists (SwiftUI, Compose, React/Web, AppKit / UIKit, WinUI 3), since each platform's own guidelines differ (Apple, Android and Windows each set their own control and touch-target sizes).

63. **platform-notes-none-stated**:
   > A platform in `## Platform Notes` with nothing to add SHOULD say so in one line, as Apple's "No additional considerations for tvOS." does.

64. **if-reference-implementations**:
   > The ingredient MUST NOT carry an authored `## Reference Implementations` section. The code that implements it is recorded in its cookbook's `index.json` with `cookr implements <uuid|rdid> <location> --platform <p>` (`--remove <location>` drops a row), and `cookr confirm <uuid|rdid>` records it as conforming to the current version. A compiled doc or skill shows those rows as a derived `## Reference Implementations` section after `## Platform Notes`. `platform` is one of `macos`, `ios`, `apple`, `web`, `android`, `windows`, `linux`, `python`; a location is a repo-relative file, a directory ending with `/` (which claims every source file below it), or a URL. Every recorded location MUST exist, unless the row is `planned`.
   >
   > **Applies when:** the repo's `.cookr.json` declares `roots` (a cookbook that lives beside its source). `cookr validate` checks that every recorded location exists.

65. **if-design-decisions**:
   > The ingredient MUST have a `## Design Decisions` section. Each decision follows the format: **Decision**: Description. **Rationale**: Why. **Approved**: yes | pending.
   >
   > **Applies when:** always. New ingredients start with an empty section; decisions are added as they arise.

66. **tmpl-design-decisions-approved**:
   > Each decision in `## Design Decisions` SHOULD carry its status: pending (proposed) until its stakeholders agree, then yes (accepted).

67. **if-compliance**:
   > The ingredient MUST have a `## Compliance` section with a table containing columns: Check, Status, Category. Status values: `passed`, `failed`, `partial`. Each check links to its definition in the relevant compliance category file.
   >
   > **Applies when:** always.

68. **tmpl-compliance-link-form**:
   > Each row of the `## Compliance` table (`| Check | Status | Category |`) SHOULD link the precise check it reports on by that check's UUID: `[adc.check.<document>.<check-name>](cookbook:<check-uuid>)`.

69. **compliance-status-includes-inapplicable**:
   > The `## Compliance` status values SHOULD include `inapplicable`, for a check that does not apply to the ingredient, beside `passed` and `failed`.

70. **if-change-history**:
   > The file MUST end with a `## Change History` section containing a table with columns: Version, Date, Author, Summary.
   >
   > **Applies when:** always.

71. **change-history-iso-dates**:
   > Each `## Change History` date SHOULD be an ISO 8601 date.

72. **released-version-immutable**:
   > Once a version of an ingredient is released, its contents MUST NOT be modified; any modification MUST be released as a new version.

The devteam's text adds no rule: the area has no speciality (`reference.json`
is `[]`), so no speciality sentence is quoted under this topic.

## What to look for that no rule covers

For example (each only if the research finds it): how a component spec states the values left to the implementer (tokens,
sizes, timings); conformance test vectors; a section an infrastructure or bot
ingredient has that a UI one lacks.
