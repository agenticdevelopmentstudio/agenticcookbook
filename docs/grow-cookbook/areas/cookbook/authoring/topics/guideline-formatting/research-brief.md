# Research brief: guideline-formatting

- **Area:** `cookbook/authoring`
- **Topic:** `guideline-formatting` (existing, integrated once; this is a whole-topic re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`; the old run is archived in `run-1/`)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/guideline-formatting`
- **Base commit:** `b37bf7e88b235f11a88fdb7b91718061e31b00bd` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain technical writing; method practitioner and standards sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner ruling, Owner question 2: "no escalation for any topic. Each keeps its proposed bar.").

## Scope

The structure of a cookbook guideline: its meta (frontmatter), title, summary
statement, structured guidance, roled parts (the `rules`, `slots`, `how-to`,
`examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` and
`references` roles), named rules, the research each rule cites, its
compliance section, its `triggers` field and its change history.

**Not this topic's, cite never restate:**
- keyword case (RFC 8174) and the severity a rule's keyword gives a lint
  finding: `cookbook/guidelines/cookbook/authoring/requirement-keywords`
  (owner ruling Q10 + Q11). Judge only the structural part of a rule that
  rests on them (whether a guideline's requirements carry a normative keyword
  at all, one obligation per rule), and say so in the verdict's research.md
  line.
- the `triggers` vocabulary: `cookbook/guidelines/cookbook/authoring/activity-triggers`.
  Judge only whether a guideline carries the field and its shape.
- who owns a statement, what earns a rule its strength, how a value no source
  fixes becomes a slot, and how rules are renamed and merged:
  `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. This
  topic says how a guideline *lays out* those things (where a slot is
  declared, where a rule's citation sits), never restates the ownership and
  strength rules themselves.

**The `slots` role.** Since cookr 0.24.0 a guideline may carry a `## Slots`
part with role `slots`: it declares each value no source fixes, one item per
slot, ``- `kebab-name`: <what the value is>``, named in backticks by the rule
that requires it, and it goes to the builder and the reviewer
(`guide/introduction/conventions.md`, *Roles*, at the base commit). The
rules below (`gf-roled-parts`, `conv-role-values`, `conv-four-skills`) were
written before that role existed. Research how specifications declare the
values they leave to the implementer (question 6 below) and judge those
rules' role lists against it.

**The owner's ruling on `conventions.md` (Q12):** "if research on
principle-formatting or guideline-formatting finds against
`guide/introduction/conventions.md`, `conventions.md` changes to match the
research." Record each such finding as a verdict with its claims and a line
in research.md; `conventions.md` is changed after integration, never by the
research.

## Research questions (from the area plan, verbatim)

1. Best practice: how do style guides and docs-as-code practice structure a rule-bearing document: named rules, roled sections (rules, how-to, examples, review focus, bars, rationale, references) and a compliance section?
2. Known solutions: how do Vale, markdownlint and schema-validated docs check a guideline's frontmatter, heading, named-rule bullets and research folder shape, and which of the draft's 13 checks can a tool decide (the keyword and severity checks are cited from requirement-keywords)?
3. Platform guidelines: what do the IETF's and W3C's conventions for writing a specification, and Diátaxis's split of reference, how-to and explanation, say about structuring a document of normative rules?
4. The expert's view: what do standards editors and docs-as-code practitioners say about one rule per bullet, citing evidence per rule, and the failure modes of normative prose?
5. Where this research finds against `guide/introduction/conventions.md` (*The Standard*, *Roles*, *Research*, *Named Requirements*), record each finding with its claims: `conventions.md` changes to match the research (owner ruling Q12).

Added for this re-run (the `slots` role, above):

6. **Declared values left to the implementer**: find how specifications mark and gather the values or choices they leave to the implementer (the W3C QA Framework's Specification Guidelines on discretionary items and variability, ISO/IEC Directives Part 2 on values "to be specified", RFC "implementation-defined" or "local policy" values, linter rule options), whether a document gives them a part of their own with an identifier per value, and judge `gf-roled-parts`' role list against it.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the owners of the standards and tools a
rule-bearing document is written and checked with: the IETF (RFC 7322 style,
RFC 7991 xml2rfc, the RFC Editor's style guide), the W3C (Manual of Style,
QA Framework: Specification Guidelines, specification conformance
conventions), ISO/IEC Directives Part 2, Diátaxis, the Google developer
documentation style guide and the Microsoft Writing Style Guide, and the
tools' own documentation (Vale, markdownlint, JSON Schema).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain (technical writing; standards). Primary sources (specifications, standards, the tool vendors' own documentation) come before secondary ones; a secondary source only for what no primary source covers, said so in the claim's trust basis.
- This is fresh research. The artifact's present `research/` is replaced by yours: never copy a claim, quote or verdict from it, and never treat the rules below, or any cookbook text, as a source.
- Verify every rule below. Each is quoted **verbatim**, with the file it is in and the base commit, as a claim to check, never as a source. The rule's citation, at the end of its bullet in the file, is left out of the quote: it pointed at the research being replaced.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Settle each verdict by the rules in the research prompt (rule 2 strength, then rule 4 slot, then a real split). A MUST is `supported` only by a source that requires the practice; sources that recommend it make the rule `contradicted`, to be written at SHOULD.
- A rule that is a tool's behaviour (what `cookr` compiles or validates, such as which skills a role goes to or how they are named) rather than a writing practice: judge whether the research supports the practice it encodes; where no outside source speaks to it at all, it is `unsupported` with its `-prior` claim, and research.md says why.
- Find what the topic is missing: practice the research finds that no rule covers, each a `new` verdict naming the rule stage 3 will write, at the strength its sources support.
- A rule's `-prior` claim: `url` `git:b37bf7e88b235f11a88fdb7b91718061e31b00bd:cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`, `title` `guideline-formatting (rules.md)`.

## Rules to verify

Each rule below is named; the names are fixed from here on. Rules marked
**no RFC keyword** have no MUST, SHOULD or MAY in their text (outside code
spans).

### From `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md` at `b37bf7e88b235f11a88fdb7b91718061e31b00bd`

1. **gf-frontmatter-complete**:
   > All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`: id, title, type, version, status, language, created, modified, author, copyright, license, summary, platforms, tags, depends-on, related and references.

2. **no-domain-field**:
   > The meta MUST NOT carry a `domain` field.

3. **gf-type-field**:
   > The `type` field MUST be `guideline`.

4. **gf-title-heading**:
   > The first H1 heading MUST match the frontmatter `title` field exactly.
   >
   > **Applies when:** always.

5. **single-h1**:
   > A guideline SHOULD have one unique level-1 heading.

6. **no-skipped-heading-levels**:
   > A guideline SHOULD NOT skip levels of the heading hierarchy.

7. **gf-summary-statement**:
   > A summary statement MUST appear immediately after the H1 heading, ahead of the body.

8. **summary-complete-in-itself**:
   > The summary statement SHOULD be complete in itself, a concise overview a reader can take without the body.

9. **summary-leads-with-most-important**:
   > The summary statement SHOULD put the most important information first.

10. **conformance-and-scope-statement**:
   > A guideline SHOULD include a statement describing what is required of those who follow it.

11. **guideline-defines-scope**:
   > A guideline SHOULD define its scope.

12. **scope-holds-no-requirements**:
   > A guideline's scope statement SHOULD NOT include any requirements.

13. **gf-structured-guidance**:
   > The guideline MUST write its requirements in one consistent style that tells them apart from the rest of its text.

14. **guidance-in-discrete-components**:
   > A guideline SHOULD organise its guidance into discrete components: bulleted lists, tables or subsections.

15. **list-items-share-one-structure**:
   > Every item of a list SHOULD have the same structure, where possible.

16. **keep-rule-lists-short**:
   > A list SHOULD have at least two items and, if possible, no more than seven.

17. **key-rules-identifiable**:
   > A guideline's key rules SHOULD be easy to identify.

18. **gf-rfc-keywords**:
   > Requirements within the guideline MUST use RFC 2119 keywords (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) to indicate obligation levels. Keywords MUST be bold or uppercase when used normatively.
   >
   > **Applies when:** the guideline contains requirements or rules (not purely informational content).

19. **normative-keywords-only-where-required**:
   > A rule SHOULD use the RFC 2119 keywords with care and sparingly, only where they are required for interoperation or to limit harmful behaviour.

20. **keywords-impose-no-method**:
   > A rule MUST NOT use a normative keyword to impose a particular method where the method is not required.

21. **gf-named-rules**:
   > Every bullet in a `rules` part MUST be a named rule: `- **kebab-name**: … MUST|SHOULD|MAY …`, its name unique in the guideline and its obligation an RFC 2119 keyword.

22. **conv-named-rules**:
   > Each rule SHOULD be stated so that it can be uniquely referenced, by its name.

23. **one-requirement-per-rule**:
   > A rule SHOULD express only one thought.

24. **rule-specific-and-unambiguous**:
   > A rule SHOULD be specific and unambiguous.

25. **rules-are-verifiable**:
   > A rule SHOULD be worded so that compliance with it can be evaluated, by test, demonstration, inspection or analysis.

26. **rule-in-standardized-form**:
   > A rule SHOULD be written in a standardized form that states precisely the action it requires.

27. **rule-states-when-it-applies**:
   > A rule SHOULD state the circumstances in which it applies.

28. **rule-has-rationale**:
   > Each rule SHOULD be accompanied by an intelligible rationale, including its assumptions and a summary of the relevant evidence and its gaps.

29. **conv-rationale-to-references**:
   > A rule's rationale SHOULD be kept in a closely bounded rationale part, out of the rule's bullet.

30. **stable-rule-identifiers**:
   > A rule's name SHOULD stay the same across revisions.

31. **no-positional-rule-identifiers**:
   > A rule SHOULD NOT be identified by its position.

32. **gf-roled-parts**:
   > A roled guideline MUST give every part but the intro and the history a `role` in `artifact.json`, one of `rules`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` or `references`, and MUST have at least one part of each of `rules`, `review-focus`, `review-bar` and `build-bar`. It sets no `routes` and no `hosts/`, and does not live under `guidelines/reviewing/`.
   >
   > What each role holds (`guidelines/implementing/data/indexing` is a worked example; its parts are `rules`, `look-for`, `a-complete-review-must-establish` and `a-build-must-establish`, among others):
   >
   > | Role | Holds | Goes to |
   > |---|---|---|
   > | none (`intro`) | the summary statement | every skill |
   > | `rules` | the named rules | builder, reviewer |
   > | `how-to`, `examples` | how to keep the rules | builder |
   > | `review-focus` | what a reviewer looks for | reviewer |
   > | `review-bar` | what a complete review must establish | review-verifier |
   > | `build-bar` | what a complete build must establish: exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else | build-verifier |
   > | `rationale`, `references` | why, and the sources | each skill's references |
   > | none (`history`) | the change history | none |
   >
   > **Applies when:** any part of the guideline carries a `role`.

33. **conv-roled-parts**:
   > Each part of a guideline SHOULD be labelled with the form of documentation it holds.

34. **informative-part-says-so**:
   > Each informative part of a guideline SHOULD say so at its start.

35. **mark-normative-and-informative**:
   > A guideline SHOULD clearly distinguish its normative content from its informative content.

36. **informative-text-not-normative-sounding**:
   > An informative part SHOULD NOT use language that sounds normative.

37. **examples-are-non-normative**:
   > A guideline SHOULD NOT make any example, diagram or note normative.

38. **references-marked-normative-or-informative**:
   > A guideline's reference list SHOULD say whether each reference is normative or informative.

39. **conv-roled-artifact-complete** (**no RFC keyword**):
   > A roled artifact gives every other part a role, names each rule in its `rules` parts (`- **kebab-name**: … MUST|SHOULD|MAY …`), and sets no `routes` and no `hosts/`. `cookr validate` lists what is wrong.

40. **conv-role-values**:
   > Roles MUST be used as follows: A part may carry a `role` in `artifact.json`: `rules`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` or `references`. The intro and the history never carry one. An artifact with no role is compiled as it always was.

41. **conv-no-roles-under-reviewing**:
   > Roles MUST be placed as follows: A guideline with roles may live under any use-case folder but `guidelines/reviewing/`, which is folded into each topic and never roled; a principle may carry roles too, an ingredient or a recipe never.

42. **conv-four-skills**:
   > A roled artifact MUST compile as follows: It compiles to four skills, each the intro plus the parts of its roles:
   >
   > | Skill | Roles | Name |
   > |---|---|---|
   > | builder | `rules`, `how-to`, `examples` | `<use-case>-<tail>` |
   > | build-verifier | `build-bar` | `verifying-build-<tail>` |
   > | reviewer | `rules`, `review-focus` | `reviewing-<tail>` |
   > | review-verifier | `review-bar` | `verifying-review-<tail>` |
   >
   >

43. **conv-skill-names**:
   > The compiled skills MUST be named as follows: The builder keeps the name the artifact would have unroled; the other three replace only its use case: `guidelines/planning/data/t` gives `planning-data-t` and `reviewing-data-t`, and `principles/t`, which has no use case, keeps its type: `principle-t` and `reviewing-principle-t`. Two artifacts whose skills would share a name, after a long name is cut to the hosts' limit, are refused, each naming the other.

44. **conv-legacy-keeps-working**:
   > The cookbook MUST keep this true: An artifact written before this design keeps working as it is: an unroled artifact compiles as it always did, and one with no research is listed in `cookbook/research-exempt.json` until its research is written.

45. **gf-research-folder**:
   > The guideline MUST keep the research it was written from in `research/` in its folder: `research/research.json`, in the shape of the research-results document (`guidelines/researching/evidence/research-results-document`), and `research/research.md`, the same, readable, under the four question headings in this order: `## Best practices`, `## Known solutions`, `## Platform guidelines`, `## The expert's view`.
   >
   > Each claim in `research.json`'s `claims` list is the per-claim record: `id` (kebab-case, unique), `question` (`best-practices`, `known-solutions`, `platform-guidelines` or `experts-view`), `claim`, `citations` (each with `title`, `author`, `publisher`, `date`, `url`, `accessed`), `source_type`, `quote`, `generated_by`, `query`, `trust` (`{"score": 0-100, "basis"}`) and `independence` (`multi-independent`, `single` or `uncorroborated`). The `verdicts` list gives each rule checked a verdict, `supported`, `contradicted`, `unsupported` or `new`, and the claims it rests on, at least one; every claim a rule cites MUST be named by a verdict. A rule the research cannot support is recorded as a claim itself, its source the cookbook's own text at the topic's base commit, with an `unsupported` verdict (`contradicted` when the research finds against it) naming that claim; a rule kept for the owner cites it, and `cookr validate` passes it with an `owner-decides` warning naming the rule and the claim.
   >
   > **Applies when:** always, unless the guideline is listed in `cookbook/research-exempt.json` as a topic written before research-first whose research is still to come.

46. **gf-rule-cites-research**:
   > Each named rule MUST cite the claims of its research it stands on, once, at the end of its bullet: `(claim: <id>)`, or `(claims: <id>, <id>)` for several. Nothing follows the citation. Every id cited MUST be a claim in `research/research.json`. The citation names the claim, never the document (`cite-the-claim-not-the-document`), so a reader can follow a rule to the quote and source behind it.
   >
   > ```markdown
   > - **index-foreign-keys**: Every foreign-key column MUST have an index. (claims: fk-index-postgres, fk-index-sqlite)
   > ```
   >
   > **Applies when:** the guideline has a `research/` folder. In a roled guideline the named rules are its `rules` parts' bullets; in an unroled one, every named bullet that states MUST, SHOULD or MAY outside the intro and the history.

47. **conv-research-cited**:
   > Each rule SHOULD have an explicit link to its supporting evidence.

48. **conv-one-source-per-topic**:
   > A guideline SHOULD NOT duplicate what existing documentation already says.

49. **link-instead-of-repeating**:
   > A guideline SHOULD link to material held in another document rather than contain it.

50. **gf-change-history**:
   > The file MUST end with a `## Change History` section containing a table with columns: Version, Date, Author, Summary.

51. **change-history-entry-per-version**:
   > The change history SHOULD have an entry for every version.

52. **change-history-explains-changes**:
   > Each change history entry SHOULD explain, or link to an explanation of, the significant changes from the previous version.

53. **change-history-dates-each-version**:
   > The change history SHOULD show the date of each version.

54. **change-history-newest-first**:
   > The change history SHOULD put the latest version first.

55. **change-history-not-commit-log**:
   > A change history entry SHOULD NOT be a commit-log diff.

56. **released-versions-immutable**:
   > Once a version of a guideline is released, its contents MUST NOT be modified.

57. **gf-compliance-section**:
   > The guideline MAY include a `## Compliance` section listing evaluated compliance checks and their status. This is recommended when the guideline is referenced by compliance checks in other categories.
   >
   > **Applies when:** the guideline is referenced by one or more compliance check definitions.

58. **gf-triggers-field**:
   > The `triggers` field SHOULD be present in guideline frontmatter. It MUST be a YAML list of trigger names from the canonical taxonomy defined in `introduction/trigger-guide.md`. Empty list `[]` is acceptable for guidelines not yet classified.
   >
   > **Applies when:** always.

59. **check-guidelines-automatically**:
   > A guideline's structure SHOULD be checked automatically, with the same kind of tools and tests as code.

The devteam's text adds no rule: the area has no speciality (`reference.json`
is `[]`), so no speciality sentence is quoted under this topic.

## What to look for that no rule covers

For example (each only if the research finds it): where a document gathers
the values it leaves to the implementer, and how it names each; a rule's
applicability stated with the rule; rule identifiers that stay stable across
versions through aliases; normative versus informative parts marked as such.
