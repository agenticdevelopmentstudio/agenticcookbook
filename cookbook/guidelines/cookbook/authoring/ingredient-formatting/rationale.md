
This part is informative: it gives the reasons and sources behind the rules.

- **The team sets the lists.** JSON Schema's `required` names the properties an object must carry while leaving the rest optional, and the ACT Rules Format and RFC 7322 each name their required items and mark the rest optional. None of them says which fields or sections an ingredient holds, so the field list, the section order, the requirement-name and test-vector-ID forms, the appearance properties and the state list are slots the team fills.
- **A short required core.** RFC 2119 keeps imperatives for where they are needed and defines MAY as truly optional; the W3C QA Framework asks that optional features be identified; Nathan Curtis warns against delaying work with guidelines. Overview, Behavioral Requirements, Accessibility and the security and privacy statement stand at MUST because RFC 7322, the QA Framework, WCAG and ReSpec each require their counterpart.
- **Say nothing in one line.** RFC 8126 asks for an explicit "no actions" statement and keeps empty sections, which the RFC Editor may later remove; Apple's guidelines say "no additional considerations" where a platform adds nothing.
- **Each platform sets its own sizes.** Apple, Android, Windows and WCAG publish different minimum targets, and Apple's differ by platform, so one figure is wrong somewhere. Apple strongly recommends universal links over custom URL schemes, which it names a potential attack vector, and Android verifies App Links against the app's own website.
- **Names that the platform accepts.** Firebase allows 1 to 40 letters, digits and underscores starting with a letter, and Google Analytics does not process an event whose name is longer.
- **Tests from requirements.** The ACT Rules Format pairs each example with its expected outcome and asks for passed, failed and inapplicable cases; the QA Framework derives test assertions from requirements.
- **A record of changes.** Keep a Changelog lists the latest version first with ISO dates, Semantic Versioning forbids changing a released version, and the ACT Rules Format marks its change history non-normative.

