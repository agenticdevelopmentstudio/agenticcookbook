
### Layout and checking

- `gf-frontmatter-complete`: the meta holds every field the team's `required-meta-fields` setting lists, and no field it refuses.
- `single-h1`: the guideline has exactly one top-level heading, its title, counting a front-matter `title` as that heading.
- `no-skipped-heading-levels`: no heading level is skipped.
- `consistent-reference-layout`: the guideline's parts and headings follow the layout guidelines share.
- `check-guidelines-automatically`: the guideline's structure is checked by a tool.

### Summary, conformance and scope

- `gf-summary-statement`: a summary statement appears immediately after the H1 or the front-matter title, ahead of the body, and gives the guideline's purpose and contents.
- `summary-complete-in-itself`: the summary is a concise overview that stands without the body.
- `summary-leads-with-most-important`: the summary puts the most important information first.
- `conformance-statement`: a conformance statement says what following the guideline requires.
- `guideline-defines-scope`: the guideline states its scope.
- `scope-at-beginning`: the scope statement sits at the start.
- `scope-holds-no-requirements`: the scope statement holds no requirement, permission or recommendation.
- `scope-states-facts`: the scope statement is plain statements of fact.

### Parts, slots and labels

- `gf-roled-parts`: each part is labelled with the form of documentation it holds. Every part but the intro and the change history carries one listed role, `slots` included where values are left to the team.
- `declare-values-left-to-implementer`: every value left to the team is one named item of `## Slots` saying what it is and how it is stated, and its rule names the slot instead of fixing a value.
- `range-for-left-values`: each slot gives its permitted range or set of values where one can be given.
- `informative-part-says-so`: each informative part says so in its first sentence.
- `informative-text-not-normative-sounding`: no informative part reads as a requirement.
- `examples-are-non-normative`: no example states a requirement.
- `notes-and-figures-non-normative`: no note, diagram or figure is made normative.

### Requirement style

- `consistent-requirement-style`: every requirement is written in one consistent style that sets it apart, and the guideline says how a reader tells requirements from the rest of its text.
- `gf-structured-guidance`: the requirement style stays the same throughout, so each key rule is easy to pick out.
- `gf-rfc-keywords`: each rule states its level with an RFC 2119 keyword.
- `normative-keywords-only-where-required`: each keyword is used only where an obligation is required.
- `keywords-impose-no-method`: no keyword imposes a method that is not required.
- `rule-in-standardized-form`: each rule reads subject, keyword, action.

### Lists

- `guidance-in-discrete-components`: the guidance is in headings, bulleted lists, tables and subsections a reader can scan.
- `list-items-share-one-structure`: the items of each list share one structure.
- `keep-rule-lists-short`: no list has one item, and lists run to seven items where they can.

### Writing each rule

- `one-requirement-per-rule`: each rule states one requirement.
- `rule-specific-and-unambiguous`: each rule is specific and has one reading.
- `rules-are-verifiable`: keeping each rule can be objectively verified.
- `no-subjective-terms`: no rule uses a subjective or unverifiable term.
- `test-assertion-per-rule`: each rule has a test assertion.
- `rule-states-when-it-applies`: each rule whose subject leaves it open states when it applies.
- `rule-has-rationale`: each rule has a rationale with its reasoning, assumptions, evidence and gaps.

### Names

- `gf-named-rules`: each rule has a unique, readable name.
- `stable-rule-identifiers`: rule names are unchanged across revisions.
- `no-positional-rule-identifiers`: no rule is identified by its position.
- `retired-rule-marked-not-dropped`: each retired rule is kept and marked deprecated.

### Evidence and sources

- `gf-rule-cites-research`: each rule links to the research claims that support it.
- `gf-research-folder`: the research record follows the team's `research-record-layout` setting.
- `conv-rationale-to-references`: no rule's statement holds its reasons or background.
- `conv-one-source-per-topic`: the topic is written once, in one guideline.
- `link-instead-of-repeating`: concepts defined elsewhere are linked, not restated.
- `references-marked-normative-or-informative`: each reference is marked normative or informative.

### Change history

- `gf-change-history`: the change history follows the team's `change-history-format` setting.
- `change-history-entry-per-version`: every version has an entry.
- `change-history-explains-changes`: each entry states its version's noteworthy changes.
- `change-history-dates-each-version`: each version's date is shown.
- `change-history-newest-first`: the latest version comes first.
- `change-history-not-commit-log`: no entry is a list of commits.
- `released-versions-immutable`: no released version's contents were modified.

