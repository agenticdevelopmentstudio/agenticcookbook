--- draft-2.md
+++ draft.md
@@ -101,7 +101,7 @@
 - **informative-sections-labelled**: A section that states no requirements MAY be marked non-normative with the line "This section is non-normative." (claims: respec-informative-class, act-change-history-non-normative)
 - **normative-and-informative-distinguished**: An ingredient SHOULD make clear which of its text is normative and which informative, so that a section marked non-normative states no requirement and uses no requirement keyword. (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
 - **section-structure-machine-checked**: An ingredient's headings and section order MAY be checked by a tool such as a heading-structure lint rule, a custom lint rule or a schema. (claims: md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems)
-- **requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no Behavioral Requirements section. (claim: respec-rfc2119-no-conformance)
+- **requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no Behavioral Requirements section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing. (claim: respec-rfc2119-no-conformance)
 
 ### Overview
 
@@ -409,7 +409,7 @@
 - `inapplicable-section-stated-not-omitted`: a section carried with nothing to say, such as Accessibility for a component with no user interface, says so in one line and is kept in the source.
 - `informative-sections-labelled`: a section that states no requirements may be marked "This section is non-normative."
 - `normative-and-informative-distinguished`: normative and informative text are told apart, and any section marked non-normative states no requirement and uses no requirement keyword.
-- `section-structure-machine-checked`: the heading list, required headings, frontmatter schema and ordered sections may be checked by a tool.
+- `section-structure-machine-checked`: the heading list, required headings, frontmatter schema and ordered sections may be checked by a tool, and any such check that is run passes.
 - `requirement-keywords-without-section-flagged`: RFC 2119 keywords without a `## Behavioral Requirements` section may be flagged by a tool.
 
 ### Overview and requirements
@@ -435,9 +435,9 @@
 - `if-states`: an interactive component's ingredient documents its states, a press state among them.
 - `tmpl-states-table`: the States section covers each state in the team's `component-state-rows` that the component takes.
 - `if-accessibility`: an Accessibility section is present.
-- `accessibility-role`: each part's role, the one assistive technologies determine programmatically, is given.
+- `accessibility-role`: a UI ingredient's `## Accessibility` gives each user interface part's role or trait, the one assistive technologies determine programmatically.
 - `accessibility-role-from-apg`: the role matches the APG pattern where one exists.
-- `accessibility-label`: how each part gets its accessible name is given.
+- `accessibility-label`: a UI ingredient's `## Accessibility` states how each user interface part gets its accessible name, its label.
 - `accessibility-state-announcements`: how each change of state, such as loading or disabled, is notified, and how status messages are exposed, is given.
 - `accessibility-keyboard-interaction`: `## Accessibility` describes the component's keyboard interaction for each operable part.
 - `accessibility-focus-order-documented`: the flow of focus is documented.
