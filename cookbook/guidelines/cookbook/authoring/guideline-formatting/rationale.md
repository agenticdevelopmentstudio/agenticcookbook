
This part is informative: it gives the reasons and sources behind the rules.

### Layout and checking

- **Meta fields are a team's setting.** JSON Schema's `required` lists the properties an object has to carry, and `additionalProperties` decides what happens to one it does not list; the RFC Style Guide likewise lists an RFC's elements and marks the required ones. None of them says which fields a guideline's meta holds, so the list is the `required-meta-fields` slot. A second check found the JSON Schema claim only partly supported, which is one reason the rule stands at SHOULD.
- **One title, one hierarchy.** Google's style guide uses one unique level-1 heading per page and never skips a level, and the W3C accessibility tutorial calls skipped ranks confusing. markdownlint treats a front-matter `title` as the top-level heading and reports any top-level heading after it (MD025), so a front-matter `title` and an H1 are two titles; it expects a first-line heading only at should strength (MD041) and flags a skipped level (MD001).
- **A shared layout can be checked.** Diátaxis finds reference material useful when it is consistent, markdownlint's MD043 holds a set of files to one heading structure, and Docs as Code checks documentation with the tools used on code, custom markdownlint rules and Vale styles among them.

### Summary, conformance and scope

- **The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, in a required position, complete in itself because it is read in isolation; ISO makes the scope mandatory and succinct enough to serve as an abstract; Microsoft's style guide leads with what matters most.
- **Readers are told what conforming means and what is covered.** The W3C QA Framework requires a conformance clause and a scope, and ISO makes the scope mandatory. ISO's directives bar requirements, permissions and recommendations from the scope, which is why that rule is a MUST NOT. The W3C's techniques for the scope, placing it at the start and writing it as statements of fact, are suggestions, so those rules stand at SHOULD.

### Parts, slots and labels

- **Parts follow the forms of documentation.** Diátaxis names four forms and organises documentation around them, and the W3C suggests putting a part's label in its heading.
- **Values left to the team have a part of their own.** The W3C lists optional features in a section of their own, each with a unique designation, and calls an identifier for each discretionary item good practice. ISO requires the values a supplier chooses to be stated and says how unspecified values are stated, C gathers every implementation-defined choice in one annex, and Vale and ESLint let a rule name the values a project sets its own way, declared in a schema and merged over defaults. The earlier role lists had no role for this, so `slots` joins them; the role rule names the part, and the declaration rule says what goes in it.
- **A slot narrows its value where it can.** The W3C asks for a range or set of permitted values rather than an open value, if possible.
- **Informative text is labelled and sounds informative.** The W3C asks for normative and informative content to be labelled, and the Manual of Style has each informative section say so at its start and avoid requirement keywords; saying so in the first sentence is the narrower of the two, so it is the rule. ISO's directives bar requirements from examples, a MUST NOT; the Manual of Style, which advises rather than requires, keeps notes and figures informative, so that rule stands at SHOULD NOT.

### Requirement style and lists

- **One style, easy to spot.** The W3C requires one consistent style for conformance requirements, and advises keeping it throughout so readers can tell requirements from the rest; AGREE II rates whether key recommendations are easy to identify. A consistent style and an easy-to-find rule are one practice, and the advisory and rating sources set its strength at SHOULD.
- **Keywords help but are not the only style.** RFC 8174 says normative text does not require the RFC 2119 keywords, which are used for clarity, and the W3C lists them as one style among several that makes requirements easy to spot. That evidence supports the keywords as a recommendation, not an obligation.
- **Keywords are used with care.** RFC 2119 limits its imperatives to where they are actually required and forbids using them to impose a method. The IOM asks for a standardized form stating the action and when it applies, and the W3C gives the form subject, keyword, operation.
- **Lists are scannable.** Microsoft organises text into discrete components, both Microsoft and Google keep list items parallel, and Microsoft keeps lists to two to seven items where possible, while Google never uses a list of one.

### Writing each rule

- **One clear, verifiable thought.** NASA's checklist asks for one thought per statement and a single "shall", clear and unambiguous wording, and requirements that can be shown by test, demonstration, inspection or analysis, free of terms such as adequate and user-friendly. ISO requires requirements to be objectively verifiable and bars subjective phrases, the IOM asks that compliance can be evaluated, and AGREE II rates specific, unambiguous recommendations.
- **Test assertions find gaps.** The W3C counts writing test assertions as good practice, since they uncover inconsistencies, ambiguities, gaps and untestable statements.
- **Each rule has its reasons.** NASA asks for an intelligible rationale, assumptions included, captured with each requirement, and the IOM asks for the reasoning behind each recommendation and a summary of its evidence and gaps. Diátaxis warns that explanation absorbs instruction, and NASA flags a paragraph that mixes requirement and rationale, so the reasons sit in this part rather than in the rule.

### Names

- **Rules are named and keep their names.** ISO gives each cross-referenced list item a unique identifier, the W3C gives each discretionary item and optional feature one, and markdownlint identifies each rule by a code and readable aliases. The Manual of Style warns against breaking anchors between versions, ISO dates references to numbered clauses because later editions renumber them, and ESLint marks a retired rule deprecated rather than dropping it.

### Evidence, sources and history

- **Each rule links to its evidence.** AGREE II rates an explicit link between recommendations and their evidence, and the IOM asks for a summary of the evidence and its gaps; both are quality criteria, so the rule stands at SHOULD. Where that evidence is kept is not fixed by any source, so it is the `research-record-layout` slot.
- **One home per topic.** ISO asks documents to avoid duplication and to invoke a requirement by reference, the W3C reuses what other documents define, and Diátaxis has reference material link out to other forms. RFC 7322 requires each reference to be marked normative or informative.
- **Each version is recorded and then left alone.** The W3C Process requires new features and substantive changes to be documented, and ISO's Foreword states the significant changes from the previous edition. Keep a Changelog gives every version an entry, newest first, with its release date, documenting the noteworthy difference rather than a commit log. No source fixes the layout, so it is the `change-history-format` slot. SemVer forbids changing a released version.

