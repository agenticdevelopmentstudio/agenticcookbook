
This part is informative: it describes one way to keep the rules above.

### Saying a section has nothing to say

- Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no user data is collected or shared (Google Play's Data safety form).
- Name every targeted platform in `## Platform Notes`, and give the line to a platform with nothing extra, so a reader sees it was considered.
- For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it and why, for example "Not applicable: this ingredient has no user interface; it is a background sync service."
- A line is not a heading with nothing under it: an empty section reads as an omission.
- Keep the line in the source even where a published or rendered form drops the empty section, as the RFC Editor does with an empty IANA section at publication and GOV.UK's template does with empty fields on its website, so that a reader of the source can tell a deliberate "none" from an omission.

### Accessibility for UI and infrastructure ingredients

The role, the label and the state announcements apply to UI ingredients. A role here is the role or, on Apple platforms, the trait the component exposes (for example, button, heading, text field), the role assistive technologies determine programmatically. State announcements cover each change to the component's states (for example, loading, disabled). An infrastructure ingredient has no role to give: its `## Accessibility` section says that accessibility is out of scope for it, and why, rather than stand empty, following `inapplicable-section-stated-not-omitted`.

### Giving target sizes per platform

Each platform publishes its own figures, so one number for all is wrong on at least one of them. Apple gives a default and a minimum control size for each platform:

| Platform | Minimum target |
|----------|----------------|
| iOS, iPadOS | control size 44x44 pt by default, 28x28 pt at minimum; a button hit region of at least 44x44 pt |
| macOS | control size 28 pt by default, 20 pt at minimum; a button hit region of at least 44x44 pt |
| tvOS | control size 66 pt by default, 56 pt at minimum |
| visionOS | control size 60 pt by default, 28 pt at minimum; a button hit region of at least 60x60 pt |
| watchOS | control size 44 pt by default, 28 pt at minimum |
| Android | 48x48 dp, 8 dp apart |
| Windows | a 7.5 mm square (40x40 pixels at 135 PPI and 1.0x scale) |
| Web | 24 by 24 CSS pixels at WCAG 2.2 Level AA; 44 by 44 CSS pixels at Level AAA |

The template's `## Platform Notes` lists SwiftUI, Compose, React/Web, AppKit / UIKit and WinUI 3. Give an entry for each platform the ingredient targets among them, since each platform's own guidelines differ: Apple, Android and Windows each set their own control and touch-target sizes.

### Edge cases, scope and assumptions

The template's `## Edge Cases` section is one place to keep them: it can also list the ingredient's known assumptions, limitations and exceptions, and say which cases are out of scope, and why, so a reader knows each gap was a decision.

### Filling the template's tables

- Conformance Test Vectors: the template's table is `| ID | Requirements | Input | Expected |`, each vector's identifier, the named requirements of `## Behavioral Requirements` it tests in its Requirements column (the template's `do-something`), its input and its expected outcome.
- Localization: the template's table is `| String Key | Default (en) | Context |`, each string's Context describing where the string is used, for the translator.
- Accessibility Options: the template's table is `| Option | Behavior |`, with rows for Reduce Motion, Increase Contrast, Differentiate Without Color and, on Apple platforms that offer it, Dynamic Type (text the person resizes).
- Logging: the template's line is Subsystem `{{bundle_id}}` and Category `ComponentName`; both are optional on Apple's Logger.
- Privacy: data counts as collected when it is sent off the device and kept longer than servicing the request in real time needs, rather than processed ephemerally, in memory only.
- Design Decisions: the template's entry ends with **Approved**: yes | pending. Pending is Nygard's proposed, kept until its stakeholders agree; yes is his accepted.

### Checking the structure with a tool

An ingredient's structure can be checked by a tool rather than by a reader: its headings against a fixed list (markdownlint's MD043, whose wildcards `*`, `+` and `?` stand for unspecified headings), a required heading's absence (Vale's occurrence check), a missing required section or a section with no heading (as ReSpec lints a specification), and named optional sections by a custom rule (markdownlint custom rules, Vale's script check); its frontmatter fields with JSON Schema's `required`, and its section order with `prefixItems` once the sections are parsed into an ordered array, since a schema cannot check the order of an object's keys. A tool can also warn when an ingredient uses RFC 2119 keywords but has no `## Behavioral Requirements` section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing.

| Check | Tool | Limit |
|---|---|---|
| Frontmatter comes first | Any front-matter reader (Jekyll and its kin) | It is the first thing in the file, valid YAML between triple-dashed lines |
| Required frontmatter fields | JSON Schema `required` | Checks presence only; key order cannot be checked, since objects are unordered |
| `type: ingredient` | JSON Schema `const` | |
| UI-only sections for UI ingredients | JSON Schema `if` / `then` / `else` | One schema applies the UI checks and skips them for infrastructure ingredients |
| Section order | JSON Schema `prefixItems` | Only once the sections are parsed into an ordered array |
| Heading list | markdownlint MD043 | Unspecified headings as wildcards: `*` zero or more, `+` one or more, `?` exactly one |
| Named optional sections, H1 equals the title | markdownlint custom rule, Vale `script` | Custom code |
| A required heading is present | Vale `occurrence` with `min` | |
| RFC 2119 keywords with no `## Behavioral Requirements` | A custom rule, as ReSpec does for a conformance section | |
| The document starts with an H1 | markdownlint MD041 | Does not compare the H1 with the front-matter `title` |
| One top-level heading | markdownlint MD025 | Treats a front-matter `title` as the H1, so by default flags the `# Title` after it |

