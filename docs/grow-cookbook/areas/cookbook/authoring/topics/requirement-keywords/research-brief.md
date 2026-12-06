# Research brief: requirement-keywords

- **Area:** `cookbook/authoring`
- **Topic:** `requirement-keywords` (existing, integrated once; this is a whole-topic re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`; the old run is archived in `run-1/`)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/requirement-keywords`
- **Base commit:** `b4b0dac67452d9cbce20f757133c7d0043293b2a` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain technical writing; method practitioner and standards sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner ruling Q13: "Its bar is How-to / troubleshooting with no escalation.").

## Scope

The cookbook's rules for requirement keywords in its own artifacts: which
normative keywords a rule uses (RFC 2119 / RFC 8174, BCP 14), in which case
they carry their defined meaning, how a requirement with no keyword is read,
and how a rule's keyword sets the severity of a lint finding when an artifact
fails the check that rule states, and which severities block
`/approve-artifact`. The formatting topics of this area cite this topic for
keyword case and severity and never restate either.

**Not this topic's, cite never restate:**
- who owns a statement, what earns a rule its strength, how a value no source
  fixes becomes a slot, and how rules are renamed and merged:
  `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`.
- the structure every guideline shares (meta, roled parts, named rules, the
  `## Slots` part, research, compliance section, change history):
  `cookbook/guidelines/cookbook/authoring/guideline-formatting`.


## Research questions (from the area plan, verbatim)

1. Best practice: how do standards bodies and style guides use normative keywords: which words, in which case, one keyword per requirement, and how is a requirement with no keyword read?
2. Known solutions: how do Vale (its error, warning and suggestion levels), markdownlint, ESLint and other linters derive a finding's severity, and how does a spec linter tie a rule's MUST, SHOULD or MAY to that severity and to blocking a merge or an approval?
3. Platform guidelines: what do RFC 2119 and RFC 8174 (BCP 14) say about keyword case and the boilerplate that invokes them, and what do the IETF's and W3C's conformance conventions add on how conformance is reported?
4. The expert's view: what do standards editors and linter maintainers say about lowercase keywords in normative text, and about mapping requirement levels to lint severities?
5. **RFC 2119 keyword case**: find what RFC 8174 and standards practice say about uppercase-only meaning, and state whether only the uppercase keywords carry normative meaning in a cookbook rule and whether a lowercase "must" in rule text is flagged.
6. **Keyword lint severity mapping**: find how linters and spec checkers set a finding's severity from a requirement level, and state the severity each keyword gives a failed check (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) and which severities block `/approve-artifact`.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the standards bodies and tools whose
conventions define requirement keywords and lint severities: the IETF (RFC
2119, RFC 8174, BCP 14, the RFC Editor), the W3C (conformance conventions,
QA Framework), ISO/IEC Directives Part 2 (verbal forms), and the linters'
own documentation (Vale, markdownlint, ESLint, Spectral).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, the vendors' own documentation) come before secondary ones; a secondary source only for what no primary source covers, said so in the claim's trust basis.
- This is fresh research. The artifact's present `research/` is replaced by yours: never copy a claim, quote or verdict from it, and never treat the rules below, or any cookbook text, as a source.
- Verify every rule below. Each is quoted **verbatim**, with the file it is in and the base commit, as a claim to check, never as a source. The rule's citation, at the end of its bullet in the file, is left out of the quote: it pointed at the research being replaced.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Settle each verdict by the rules in the research prompt (rule 2 strength, then rule 4 slot, then a real split). A MUST is `supported` only by a source that requires the practice; sources that recommend it make the rule `contradicted`, to be written at SHOULD. A rule that fixes a value (a number, a cap, a list a team could choose otherwise) that the sources support having but do not fix is a `slot`, naming its `-prior` claim.
- A rule that is a tool's behaviour (what `cookr` compiles, indexes or validates) rather than a practice: judge whether the research supports the practice it encodes; where no outside source speaks to it at all, it is `unsupported` with its `-prior` claim, and research.md says why.
- Find what the topic is missing: practice the research finds that no rule covers, each a `new` verdict naming the rule stage 3 will write, at the strength its sources support.
- A rule's `-prior` claim: `url` `git:b4b0dac67452d9cbce20f757133c7d0043293b2a:cookbook/guidelines/cookbook/authoring/requirement-keywords/rules.md`, `title` `requirement-keywords (rules.md)`.

## Rules to verify

Each rule below is named; the names are fixed from here on. Rules marked
**no RFC keyword** have no MUST, SHOULD or MAY in their text (outside code
spans).

### From `cookbook/guidelines/cookbook/authoring/requirement-keywords/rules.md` at `b4b0dac67452d9cbce20f757133c7d0043293b2a`

1. **gf-rfc-keywords**:
   > Requirements within the guideline MUST use RFC 2119 keywords (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) to indicate obligation levels.

2. **gf-rfc-keywords-uppercase**:
   > Keywords MUST be written in UPPERCASE when used normatively; bold adds no meaning, so a bold lowercase keyword states no requirement.

3. **use-rfc-2119-keywords-for-behavioral-requirements**:
   > An artifact MUST follow this convention: Use RFC 2119 keywords for all behavioral requirements: MUST, MUST NOT, SHOULD, SHOULD NOT and MAY.

4. **rule-uses-rfc-2119-keywords**:
   > **Use RFC 2119 keywords** for requirements — MUST, MUST NOT, SHOULD, SHOULD NOT, MAY.

5. **must-is-absolute-requirement**:
   > A builder or reviewer MUST treat a rule's MUST as an absolute requirement and its MUST NOT as an absolute prohibition, from which no deviation is permitted.

6. **should-is-recommendation**:
   > A builder or reviewer MUST treat a rule's SHOULD as a recommendation, a preferred but not obligatory course, and its SHOULD NOT as a negative recommendation, a course deprecated but not prohibited; valid reasons to deviate can exist, and a builder who deviates MUST first understand and carefully weigh the full implications.

7. **may-is-optional-behavior**:
   > A builder or reviewer MUST treat a rule's MAY as marking an item RFC 2119 calls 'truly optional': a course of action permitted, not obligatory.

8. **follow-must-address-should-checks**:
   > A builder or reviewer MUST follow every MUST check, and MUST address every SHOULD check unless there is a documented reason to skip it.

9. **approve-on-zero-fail**:
   > `/approve-artifact` MUST run `/lint-artifact` on a cookbook artifact and stamp the frontmatter with approval metadata only when it passes with zero FAIL findings; when it fails, it MUST report the issues and MUST NOT approve.

10. **keywords-meaningful-only-in-uppercase**:
   > Where the cookbook follows BCP 14 as RFC 8174 states it, a reader MUST take only the UPPERCASE form of a keyword as carrying its defined meaning; the same word not capitalized has its normal English meaning and states no requirement, so changing a keyword's case is a material change to the requirement. A document that declares a different convention, as WHATWG Infra's willful violation of RFC 8174 gives the lowercase forms the same meaning, is read by its declaration.

11. **lowercase-keyword-in-rule-text-flagged**:
   > Where only UPPERCASE keywords carry meaning, the linter SHOULD flag a keyword word written in lowercase in a named rule's text for manual review, since a document rarely avoids every ordinary-sense use, a keyword used in its ordinary sense is an editorial error to reword, and fixing it by changing its case changes the requirement.

12. **state-the-keyword-interpretation**:
   > A document that uses the keywords SHOULD state their interpretation near its beginning, either by citing RFC 2119 with the BCP 14 boilerplate, which names the keywords and says they carry that meaning only in all capitals, or by specifying its own interpretation, as Bikeshed's generated conformance text declares its keywords are not in uppercase; a linter SHOULD warn when keywords are present and that statement is missing.

13. **state-how-keywordless-text-is-read**:
   > A document SHOULD state its requirements in one consistent style and tell readers which styles it uses and how to tell them apart, because normative text does not need a keyword: an 'is' statement or an algorithm step can be MUST-equivalent, and everything outside assertions, diagrams, examples and notes can be normative.

14. **no-keywords-in-non-normative-text**:
   > Informative content, such as examples, notes and sections marked informative, SHOULD NOT use the keywords in any case; requirements belong only in normative text, and a linter MAY flag a keyword found in a non-normative section.

15. **keyword-sets-finding-severity**:
   > By default a lint check SHOULD take its finding's severity from the keyword of the rule it checks: a broken MUST or MUST NOT is a FAIL, the analogue of an error, a serious problem; a missed SHOULD or SHOULD NOT is a WARN, a problem below error; a MAY gives no finding beyond, at most, a note of an opportunity to improve. The level stays configurable per check.

16. **warn-findings-do-not-block**:
   > By default WARN findings SHOULD NOT fail a lint run or block approval; only FAIL findings do.

17. **one-keyword-per-requirement**:
   > Each requirement SHOULD take the form subject, one keyword, operation, in the active form 'X MUST do Y' rather than the passive 'X MUST be Y'.

18. **use-core-keyword-subset**:
   > Rules SHOULD limit themselves to MUST, MUST NOT, SHOULD, SHOULD NOT (the negative form of SHOULD) and MAY, using MUST rather than SHALL.

19. **no-mixed-case-negation-or-may-not**:
   > A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT.

20. **one-keyword-set-never-mixed**:
   > An artifact SHOULD use one keyword set, the RFC 2119 set or the ISO/IEC verbal forms, and never mix the two, nor use 'must' and 'shall' together; the ISO/IEC forms are keywords by definition rather than typography, and work without capitals only because those verbs are never used in non-standard senses.

21. **keywords-only-where-required**:
   > An author SHOULD use the keywords with care and sparingly, only where a requirement actually needs one, so that marking them distinctly keeps conformance requirements easy to spot and helps readers focus on what is and is not a requirement. Sources differ on formatting beyond case: the W3C Manual of Style asks for an em element with the rfc2119 class, and a spec editor recommends dropping that requirement.

The devteam's text adds no rule: the area has no speciality (`reference.json`
is `[]`), so no speciality sentence is quoted under this topic.

## What to look for that no rule covers

For example (each only if the research finds it): a keyword's meaning stated where the document invokes it (the boilerplate);
negated keywords; a rule that carries two keywords; the severity of a finding
a reviewer, not a tool, raises.
