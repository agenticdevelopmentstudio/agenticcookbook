# Research brief: rule-ownership-and-strength

- **Area:** `cookbook/authoring`
- **Topic:** `rule-ownership-and-strength` (new, added 2026-12-01; owner rulings Q14 and Q15)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`
- **Base commit:** `d040e674f811de019a3cb4b72a10fb082be70738` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Decide; domain standards and knowledge
  governance; method standards-body, guideline-methodology and practitioner sources). Bar: How-to /
  troubleshooting, no escalation; a claim resting on a measured effect takes the Scientific /
  empirical bar (owner ruling Q14).

## The topic

Who decides each kind of statement an agent follows, and what evidence earns a rule its strength.
Three layers write statements: the engine (mechanism, decided by code and tests), the cookbook
(claims about practice, decided by evidence) and a team (its contracts and settings: paths, enums,
budgets, scales, vocabulary, decided by its author). The topic states which layer owns which kind of
statement; what earns MUST, what earns SHOULD, and whether a stated safety duty may stay MUST; what
becomes of a prior rule that research contradicts or cannot support; how a guideline names a value
no source fixes and who fills it; when a consumer may be stricter than, or differ from, a guideline;
one home per concept; what a verifier's bar may hold; and how a rule is renamed and overlapping rules
merged. It answers five subjects that have no host of their own (owner ruling Q15): **Prior text as
evidence**, **Value slots**, **Stricter consumers**, **One home per concept** and **Bar reach**.

What a keyword obliges (RFC 2119 meaning, case, lint severity) is `requirement-keywords`' ground:
cite it, never restate it. The topic is new: it has no part files and no speciality's text is quoted
under it (the area has no speciality).

## Research questions (from the area plan, verbatim)

1. Best practice: how do standards bodies and guideline methodologies decide the strength of a recommendation from its evidence, and what do they do with a recommendation the evidence does not support?
2. Known solutions: how do GRADE (strong and conditional recommendations, certainty of evidence), the Oxford CEBM levels of evidence, and other evidence-grading schemes tie strength to evidence, and how do linters and policy engines keep a rule's owner and a configurable value apart?
3. Platform guidelines: what do RFC 2119 and RFC 8174 (BCP 14), the IETF's and W3C's conventions (normative versus informative text, conformance clauses, the W3C QA Framework, profiles), and ISO/IEC drafting rules (ISO/IEC Directives Part 2, "shall be specified by the user") say about who decides a requirement and its values?
4. The expert's view: what do standards editors and guideline methodologists say about prior guidance as evidence, about consumers stricter than a base standard, and about one home per concept?
5. **Strength follows evidence**: find how RFC 2119/8174 and evidence-grading schemes (GRADE, Oxford CEBM) relate recommendation strength to the evidence behind it, and state what earns MUST, what earns SHOULD, and whether a stated safety duty may stay MUST.
6. **Statement ownership by kind**: find how standards split normative text, informative text and the implementer's conformance statement (ICS/PICS), and state which layer owns which kind of statement.
7. **Rule renames and merges**: find rename-with-alias and deprecation practice (IETF registry deprecation, HTTP field aliases, semantic versioning) and how overlapping requirements are reconciled, and state how a rule is renamed and at which strength overlapping rules merge.

### The no-host subjects this topic answers (owner ruling Q15, verbatim from the plan)

8. **Prior text as evidence**: Find how GRADE and systematic-review practice treat prior guidance and expert opinion, and how guideline bodies retire unsupported recommendations, and state whether old text can support a rule and where a contradicted or unsupported rule goes.
9. **Value slots**: Find how RFCs leave values implementation-defined or to local policy, and how ISO standards leave values "to be specified by the user", and state how a guideline names a slot and who fills it.
10. **Stricter consumers**: Find how W3C and IETF profiles tighten a base specification and how conformance clauses treat deviations, and state when a consumer may differ from a MUST or a SHOULD and what it records.
11. **One home per concept**: Find single-source-of-truth and reuse-by-reference practice (DITA conref, normative references), and state how a concept gets one home and how neighbours refer to it.
12. **Bar reach**: Find how conformance assessment divides what one assessor can attest from system-level checks (ISO/IEC 17000 series, separation of duties), and state what a specialist's bar may hold.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the standards bodies and guideline methodologies that decide who
owns a requirement and what earns its strength: IETF (RFC 2119, RFC 8174, RFC 7322, RFC 8126 on
registry deprecation, RFC 9110 on field names and aliases), W3C (the QA Framework: Specification
Guidelines, the Process Document on normative and informative references, profiles), ISO/IEC
(Directives Part 2's verbal forms and "to be specified" clauses, ISO/IEC 17000 on conformity
assessment, conformance statements such as ICS/PICS in ISO/IEC 9646), and the evidence-grading
methodologies (GRADE, Oxford CEBM levels of evidence, guideline-development handbooks such as the
WHO and NICE manuals). The known solutions include linters and policy engines that separate a rule
from its configuration (ESLint rule options and severities, Vale, Open Policy Agent data versus
policy), DITA conref and keyref, and semantic versioning's deprecation practice.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its
  source catalogue for the domain. Primary sources (specifications, standards, methodology
  handbooks) come before secondary ones.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Verify every rule listed below. Each is quoted **verbatim**, with the file it is in, as a claim to
  check, never as a source. Never restate or summarize a rule.
- `supported` means supported at the rule's stated strength. A rule marked *no RFC keyword* states
  its obligation in plain words; judge it at the strength its words carry, and say in research.md
  what strength the sources support.
- A rule the research cannot support or finds against is recorded as its own `<rule-name>-prior`
  claim, `source_type` `prior cookbook text`, its one citation `title`
  `rule-ownership-and-strength (<file>)`, `author` `Agentic Developer Cookbook`, `publisher`
  `agenticcookbook`, `date` `n.d.`, `url` `git:<commit>:<file>`, where `<commit>` and `<file>` are
  the ones named with the rule below.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new`
  verdict naming the kebab-case rule stage 3 will write and the strength its sources support. Each of
  questions 5 to 12 owes at least one verdict (a listed rule's, or a `new` one).
- If the research finds against `guide/introduction/conventions.md` (*Who Decides What*), record it
  as a finding (a `contradicted` or `unsupported` verdict and a note in research.md).
  `conventions.md` is not changed in this stage.
- What the research leaves to a policy choice goes in `open_questions`, one entry per question.

## The rules to verify

Each rule is quoted verbatim from its file. The names are fixed from here on.

### From `docs/superpowers/plans/2026-11-26-rules-decide.md` in the teamtesting repo, at commit `694ba13d8164c643f8d2c4ad4299c4a7fd4af8be` (section *The rules*, the eight rules the owner accepted on 2026-12-01)

1. **engine-owns-mechanism** (no RFC keyword; a table row): "| Engine | Mechanism; it knows no team | Code and tests |"
2. **cookbook-owns-practice-claims** (no RFC keyword; a table row): "| Cookbook | Claims about practice | Evidence |"
3. **team-owns-contracts-and-settings** (no RFC keyword; a table row): "| Team | Its contracts and settings: paths, enums, budgets, scales, vocabulary | The team's author |"
4. **one-owner-per-statement-kind** (no RFC keyword): "Each statement has one owner, by its kind."
5. **strength-follows-evidence** (keywords named, not used normatively): "Strength follows evidence: mandating sources give MUST, split sources or a tool convention give SHOULD, and a stated safety duty may stay MUST, labelled as one."
6. **old-text-is-input-not-evidence** (no RFC keyword): "Old text is an input, never evidence."
7. **contradicted-rule-is-replaced** (no RFC keyword): "A contradicted rule is replaced by the researched claim."
8. **unsupported-rule-returns-to-team** (no RFC keyword): "An unsupported rule leaves the cookbook and returns to the team as its own policy."
9. **slot-where-no-source-fixes-value** (no RFC keyword): "Where no source fixes a value, the cookbook names a slot and the team fills it."
10. **team-may-be-stricter** (no RFC keyword): "A team may be stricter than its cookbook."
11. **differ-from-should-with-reason** (keyword named, not used normatively): "Against a SHOULD it may differ with a recorded reason."
12. **differ-from-must-fails-lint** (keyword named, not used normatively): "Against a MUST it fails lint."
13. **one-home-per-concept** (no RFC keyword): "One home per concept; a neighbouring topic links to it."
14. **bar-holds-only-what-specialist-establishes** (no RFC keyword): "A bar holds only what its specialist can establish."
15. **overpromising-name-renamed-with-alias** (no RFC keyword): "An overpromising rule name is renamed with an alias"
16. **overlapping-rules-merge-at-lower-strength** (no RFC keyword): "and overlapping rules merge at the lower strength."

### From `guide/introduction/conventions.md` at the base commit (section *Who Decides What*)

17. **misplaced-statement** (no RFC keyword): "A statement in the wrong layer is misplaced: a practice claim that lives only in a team, or a team's contract written into a guideline as if it were practice."
18. **team-differs-from-should-only-with-reason-never-from-must** (keyword named): "it differs from a SHOULD only with a recorded reason, and never from a MUST."

(The section's other sentences repeat rules 1 to 4, 9 and 10 in other words; their verdicts are those
rules'.)

### Not this topic's rules

- What MUST, SHOULD and MAY oblige, keyword case and the severity a keyword gives a failed check are
  `requirement-keywords`' rules, researched there; cite that topic, never verify them again.
- "The devteam stays the reference: a team differs only where it declares a difference." (the same
  checklist) is a statement about the teams, a team-layer policy, not a claim about authoring
  practice; no verdict is owed.
- `conventions.md` *One Source Per Topic* (copies of one topic folded into a survivor) is the
  cookbook's existing convention; rule 13 extends it to one concept ruled by two topics. Quote it
  if the research needs it, as context, not as a source.
