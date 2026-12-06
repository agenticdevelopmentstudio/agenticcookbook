# Research brief: principle-formatting

- **Area:** `cookbook/authoring`
- **Topic:** `principle-formatting` (existing, integrated once; this is a whole-topic re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`; the old run is archived in `run-1/`)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/principle-formatting`
- **Base commit:** `b4b0dac67452d9cbce20f757133c7d0043293b2a` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain technical writing; method practitioner and standards sources).
- **Research bar:** How-to / troubleshooting, no escalation (owner ruling, Owner question 1: "no escalation for any topic. Each keeps its proposed bar.").

## Scope

The structure of a cookbook **principle** artifact, a short, always-loaded
statement of an engineering principle: its meta (frontmatter), its title
heading, its one-paragraph statement, its actionable guidance, its change
history, its length, and the parts of the cookbook's standard
(`guide/introduction/conventions.md`, *The Standard* and *Roles*) that
govern a principle.

**Not this topic's, cite never restate:**
- keyword case (RFC 8174) and the severity a rule's keyword gives a lint
  finding: `cookbook/guidelines/cookbook/authoring/requirement-keywords`
  (owner ruling Q10 + Q11). Judge only the structural part of a rule that
  rests on them, and say so in the verdict's research.md line.
- who owns a statement, what earns a rule its strength, how a value no source
  fixes becomes a slot, and how rules are renamed and merged:
  `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`.
- the structure every guideline shares (meta, roled parts, named rules, the
  `## Slots` part, research, compliance section, change history):
  `cookbook/guidelines/cookbook/authoring/guideline-formatting`.

**The owner's ruling on `conventions.md` (Q12):** "if research on
principle-formatting or guideline-formatting finds against
`guide/introduction/conventions.md`, `conventions.md` changes to match the
research." Record each such finding as a verdict with its claims and a line
in research.md; `conventions.md` is changed after integration, never by the
research.

## Research questions (from the area plan, verbatim)

1. Best practice: what structure do style guides and docs-as-code practice give a short, always-loaded statement of principle (frontmatter, title, one-sentence statement, actionable guidance, change history), and how short should it be?
2. Known solutions: how do markdownlint, Vale and front-matter schema checks (JSON Schema over YAML) verify the required fields, heading and length of a short document, and which of the draft's 7 checks can a tool decide and which need a reviewer (the severity of each follows requirement-keywords)?
3. Platform guidelines: what do the Diátaxis framework, the Google developer documentation style guide and the Microsoft Writing Style Guide say about a principle-like "explanation" page, and what do Anthropic's and other agent hosts' guidance say about the length of always-loaded context?
4. The expert's view: what do documentation and agent-context practitioners say about the cost of long always-loaded instructions, and where does a length cap help or hurt?
5. **Principle brevity evidence**: find the evidence for a line or token cap on an always-loaded principle (agent instruction-following studies, host guidance on memory files), state the cap the evidence supports, or record that the about-50-lines cap is unsupported.
6. Where this research finds against `guide/introduction/conventions.md` (*The Standard*, *Roles*), record each finding with its claims: `conventions.md` changes to match the research (owner ruling Q12).

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are Diátaxis, the Google developer
documentation style guide, the Microsoft Writing Style Guide, the agent
hosts whose guidance governs always-loaded context (Anthropic's Claude Code
memory and skills documentation, OpenAI's AGENTS.md and Codex guidance,
Cursor rules), and the tools' own documentation (markdownlint, Vale, JSON
Schema).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, the vendors' own documentation) come before secondary ones; a secondary source only for what no primary source covers, said so in the claim's trust basis.
- This is fresh research. The artifact's present `research/` is replaced by yours: never copy a claim, quote or verdict from it, and never treat the rules below, or any cookbook text, as a source.
- Verify every rule below. Each is quoted **verbatim**, with the file it is in and the base commit, as a claim to check, never as a source. The rule's citation, at the end of its bullet in the file, is left out of the quote: it pointed at the research being replaced.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Settle each verdict by the rules in the research prompt (rule 2 strength, then rule 4 slot, then a real split). A MUST is `supported` only by a source that requires the practice; sources that recommend it make the rule `contradicted`, to be written at SHOULD. A rule that fixes a value (a number, a cap, a list a team could choose otherwise) that the sources support having but do not fix is a `slot`, naming its `-prior` claim.
- A rule that is a tool's behaviour (what `cookr` compiles, indexes or validates) rather than a practice: judge whether the research supports the practice it encodes; where no outside source speaks to it at all, it is `unsupported` with its `-prior` claim, and research.md says why.
- Find what the topic is missing: practice the research finds that no rule covers, each a `new` verdict naming the rule stage 3 will write, at the strength its sources support.
- A rule's `-prior` claim: `url` `git:b4b0dac67452d9cbce20f757133c7d0043293b2a:cookbook/guidelines/cookbook/authoring/principle-formatting/rules.md`, `title` `principle-formatting (rules.md)`.

## Rules to verify

Each rule below is named; the names are fixed from here on. Rules marked
**no RFC keyword** have no MUST, SHOULD or MAY in their text (outside code
spans).

### From `cookbook/guidelines/cookbook/authoring/principle-formatting/rules.md` at `b4b0dac67452d9cbce20f757133c7d0043293b2a`

1. **pf-frontmatter-complete**:
   > All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`.

2. **pf-no-domain-field**:
   > The frontmatter MUST NOT have a `domain` field.

3. **pf-type-field**:
   > The `type` field MUST be `principle`.

4. **pf-summary-what-and-when**:
   > The frontmatter `summary` SHOULD say both what the principle is about and when it applies, because a compiled skill's name and description are the only part of it loaded at startup.

5. **pf-title-heading**:
   > The first H1 heading MUST match the frontmatter `title` field exactly.

6. **pf-single-title**:
   > A principle SHOULD have exactly one level-1 heading, the first heading of the document, serving as its title.

7. **pf-statement**:
   > A concise statement paragraph MUST appear immediately after the H1 heading. This is the principle's core idea — typically 1-3 sentences.

8. **pf-statement-before-bullets**:
   > A principle SHOULD put its statement before its bullets, since readers read the first screen and the opening sentence most and models use the start of their context best.

9. **pf-key-guidance-first**:
   > A principle SHOULD put the bullets that matter most before the rest, since the first screen is the most read, models use the start of their context best and they favour earlier instructions.

10. **pf-actionable-guidance**:
   > When the statement alone is not self-evident in practice, the principle SHOULD include bullet points with practical applications of the idea, translating the statement into focused, actionable guidance.

11. **pf-bullet-right-altitude**:
   > Each bullet SHOULD be specific enough to guide a decision yet flexible enough to work as a heuristic.

12. **pf-bullet-full-sentence**:
   > Each bullet SHOULD be written as a full sentence, not a fragment.

13. **pf-bullet-list-shape**:
   > The list of bullets SHOULD hold two to seven short items of one structure.

14. **pf-state-why**:
   > A principle SHOULD say why it holds (the motivation, the constraints or the design decision behind it), not only what to do, so the agent can target its behaviour and a later reader need not blindly accept or blindly change it.

15. **pf-only-what-the-agent-lacks**:
   > A principle SHOULD hold only what the agent could not work out for itself, the smallest set of high-signal guidance that produces the behaviour wanted.

16. **pf-no-copied-conventions**:
   > A principle SHOULD NOT copy in common style conventions the agent already knows or a linter can check.

17. **pf-bullet-for-a-repeated-mistake**:
   > A bullet SHOULD be added only when agents repeat the same mistake without it.

18. **pf-brevity**:
   > Principles SHOULD be concise. The body (excluding frontmatter and Change History) SHOULD NOT exceed ~50 lines. Principles are philosophical anchors, not exhaustive guides — detailed guidance belongs in guidelines.

19. **pf-always-loaded-budget**:
   > Principles that load on every task SHOULD be sized against the budget for everything an agent always loads, not one file alone, because every always-loaded line takes some of the agent's attention on every task and instruction-following accuracy falls as instruction density grows; the hosts set that budget (Claude Code targets under 200 lines per always-loaded file, and Codex stops adding instruction files once their combined size reaches 32 KiB by default), and of a principle compiled to skills only each skill's name and description load at startup.

20. **pf-change-history**:
   > The file MUST end with a `## Change History` section containing a table with columns: Version, Date, Author, Summary.

21. **pf-history-row-per-version**:
   > The Change History SHOULD have a row for every version.

22. **pf-history-dated**:
   > Each Change History row SHOULD show its version's date.

23. **pf-history-newest-first**:
   > The Change History SHOULD list the latest version first.

24. **pf-format-checks-tool-enforced**:
   > Each format check a script can decide (the required fields and the `type` value by schema, the required headings, the H1 against the front-matter title, sentence, word or line counts, how often a token appears, and structural checks such as paragraphs per section) SHOULD be enforced by a tool run the way code checks are run (a schema, a linter or CI), not left to the agent's prose or to a reviewer.

25. **pf-text-holds-untooled-guidance**:
   > A principle's text SHOULD hold only the guidance no tool can check, since the agent reads the text whatever its headings, so a required structure serves authors and tools, and formatting and lint checks belong to CI and enforcement rather than to the agent.

26. **standard-roled-parts**:
   > A principle the cookbook adds or rewrites SHOULD give each part a role, so it compiles to a builder, a reviewer and their two verifiers, each skill loading only the parts its task needs.

27. **standard-named-rules**:
   > Each rule of a roled principle SHOULD be its own bullet of a `rules` part, `- **kebab-name**: … MUST|SHOULD|MAY …`, one rule to a bullet, grouped under the part's heading rather than written as dense paragraphs.

28. **standard-one-source-per-topic**:
   > A principle's topic SHOULD be written once, in one folder, so the same guidance is never stated twice in diverging forms.

29. **standard-link-detail-not-copy**:
   > Detailed guidance SHOULD live in the artifact that owns it and be linked from the principle, not copied in.

30. **standard-research-kept**:
   > A principle SHOULD be written from research kept in its folder's `research/`, so the motivation and design decisions behind it stay recoverable.

31. **standard-research-cited**:
   > Each named rule of a principle SHOULD cite the claims it stands on, so the motivation behind each rule stays recoverable.

32. **roles-principle-may-be-roled**:
   > A principle MAY carry roles, as a guideline does, and is then compiled to skills whose bodies load only when a task calls for them.

33. **roles-vocabulary**:
   > In a principle, a role MAY be given this way: A part may carry a `role` in `artifact.json`: `rules`, `how-to`, `examples`, `review-focus`, `review-bar`, `build-bar`, `rationale` or `references`.

34. **roles-intro-history-unroled**:
   > The intro and the history SHOULD NOT carry a role: the intro holds the main point, which every compiled skill gets, and the history is written for people, so none of the skills an agent loads gets it.

35. **roles-every-part-roled** (**no RFC keyword**):
   > A roled artifact gives every other part a role, names each rule in its `rules` parts (`- **kebab-name**: … MUST|SHOULD|MAY …`), and sets no `routes` and no `hosts/`.

36. **roles-four-skills**:
   > A roled principle SHOULD compile to four skills, each the intro plus the parts of its roles: a builder (`rules`, `how-to`, `examples`), a build-verifier (`build-bar`), a reviewer (`rules`, `review-focus`) and a review-verifier (`review-bar`), the build-verifier grading the builder's work against its bar and the review-verifier the reviewer's.

37. **roles-principle-skill-names**:
   > A principle's skills MUST be named this way: `principles/t`, which has no use case, keeps its type: `principle-t` and `reviewing-principle-t`.

38. **roles-principle-routing**:
   > A principle's skills MUST be routed this way: Each skill has its own description and routes under its own use case, with the artifact's own use case below it (`coding/reviewing/planning/data`; a principle's `coding/reviewing/principles`).

39. **roles-rationale-references-linked**:
   > A roled principle's `rationale` and `references` parts SHOULD go to each skill's linked reference files, not its SKILL.md, so the body loaded on activation stays short.

The devteam's text adds no rule: the area has no speciality (`reference.json`
is `[]`), so no speciality sentence is quoted under this topic.

## What to look for that no rule covers

For example (each only if the research finds it): where a principle states its applicability; how a principle links the
guidelines that apply it; what an always-loaded statement leaves out.
