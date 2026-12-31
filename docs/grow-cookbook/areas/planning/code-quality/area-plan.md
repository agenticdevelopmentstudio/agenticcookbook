# planning/code-quality: area plan

What to settle about code before it is written, and how to divide a codebase.
The area holds nineteen accepted guidelines written before research-first, all
listed in `cookbook/research-exempt.json` with no `research/`. The owner has
agreed the scope of this run: one topic,
`cookbook/guidelines/planning/code-quality/agent-instruction-files` (v2.0.0),
goes through stages 2 to 5, so that its rules rest on research and its sharing
rule is tested against the import wrapper it does not now accept. The other
eighteen topics are measured and planned here so the area's plan is whole, and
their research waits for a later run (Owner question 2).

Twelve of the topics are the lenses of one method, splitting a codebase into
"scope groups"; the other seven are separate decisions made before coding.

## Topics

| Topic | Path | Survivor | Copies | Specialities | Research type |
|---|---|---|---|---|---|
| agent-instruction-files | `cookbook/guidelines/planning/code-quality/agent-instruction-files` (existing, v2.0.0, 14 rules) | itself | none | none | Technology / software (intent Choose and do; domain the instruction files coding agents load; method the agent vendors' documentation, the AGENTS.md convention, Git and Windows documentation, published studies); each measured effect takes the *Scientific / empirical* and *Statistical* bars |
| algorithmic-complexity | `cookbook/guidelines/planning/code-quality/algorithmic-complexity` (existing, v1.2.0, 14 rules) | itself | none | `decomposition/algorithmic-complexity` | Technology / software (intent Evaluate; domain algorithm analysis as a sign of where code divides; method algorithm texts, runtime owners' documentation) |
| app-interactions | `cookbook/guidelines/planning/code-quality/app-interactions` (existing, v1.1.1, 13 rules) | itself | none | `decomposition/app-interactions` | Technology / software (intent Evaluate; domain in-process communication and coupling; method coupling literature, framework owners' documentation) |
| cross-cutting-detection | `cookbook/guidelines/planning/code-quality/cross-cutting-detection` (existing, v1.1.0, 12 rules) | itself | none | `decomposition/cross-cutting-detection` | Technology / software (intent Evaluate; domain cross-cutting concerns; method the aspect-oriented and separation-of-concerns literature, framework owners' documentation) |
| dependency-clusters | `cookbook/guidelines/planning/code-quality/dependency-clusters` (existing, v1.1.0, 11 rules) | itself | none | `decomposition/dependency-clusters` | Technology / software (intent Evaluate; domain import graphs and software clustering; method published clustering studies, tool documentation); each threshold takes the *Scientific / empirical* bar |
| dotnet-target-framework | `cookbook/guidelines/planning/code-quality/dotnet-target-framework` (existing, v2.0.0, 11 rules) | itself | none | none | Technology / software (intent Choose; domain .NET release support; method Microsoft's support policy and documentation) |
| essential-vs-accidental-complexity | `cookbook/guidelines/planning/code-quality/essential-vs-accidental-complexity` (existing, v1.1.0, 11 rules) | itself | none | none | Technology / software (intent Understand; domain software complexity; method Brooks's text, its critics, studies of coding agents); each measured effect takes the *Scientific / empirical* bar |
| framework-conventions | `cookbook/guidelines/planning/code-quality/framework-conventions` (existing, v1.1.1, 8 rules) | itself | none | `decomposition/framework-conventions` | Technology / software (intent Evaluate; domain framework project structure; method framework owners' documentation) |
| interface-cohesion | `cookbook/guidelines/planning/code-quality/interface-cohesion` (existing, v1.1.1, 7 rules) | itself | none | `decomposition/interface-cohesion` | Technology / software (intent Evaluate; domain module interfaces and cohesion; method cohesion literature, language owners' documentation) |
| kotlin-multiplatform | `cookbook/guidelines/planning/code-quality/kotlin-multiplatform` (existing, v1.1.0, 21 rules) | itself | none | none | Technology / software (intent Choose and do; domain Kotlin Multiplatform; method JetBrains' and Google's documentation, release notes) |
| lifecycle-patterns | `cookbook/guidelines/planning/code-quality/lifecycle-patterns` (existing, v1.1.1, 15 rules) | itself | none | `decomposition/lifecycle-patterns` | Technology / software (intent Evaluate; domain object ownership and teardown; method platform owners' documentation, design literature) |
| module-boundaries | `cookbook/guidelines/planning/code-quality/module-boundaries` (existing, v1.1.1, 8 rules) | itself | none | `decomposition/module-boundaries` | Technology / software (intent Evaluate; domain build targets and packages; method build tool documentation, modularity literature) |
| purpose-classification | `cookbook/guidelines/planning/code-quality/purpose-classification` (existing, v1.1.1, 10 rules) | itself | none | `decomposition/purpose-classification` | Technology / software (intent Evaluate; domain single purpose and cohesion; method cohesion and modularity literature) |
| reuse-before-build | `cookbook/guidelines/planning/code-quality/reuse-before-build` (existing, v1.1.0, 8 rules) | itself | none | none | Technology / software (intent Choose; domain software reuse; method reuse studies, registry owners' documentation, supply-chain guidance) |
| runtime-conditions | `cookbook/guidelines/planning/code-quality/runtime-conditions` (existing, v1.2.0, 9 rules) | itself | none | `decomposition/runtime-conditions` | Technology / software (intent Evaluate; domain permissions, entitlements, version gates and flags; method platform owners' documentation) |
| spec-driven-development | `cookbook/guidelines/planning/code-quality/spec-driven-development` (existing, v1.2.0, 17 rules) | itself | none | none | Technology / software (intent Do; domain specifying work before an agent codes it; method agent vendors' guidance, spec tool documentation, studies); each measured effect takes the *Scientific / empirical* bar |
| system-dependencies | `cookbook/guidelines/planning/code-quality/system-dependencies` (existing, v1.2.0, 7 rules) | itself | none | `decomposition/system-dependencies` | Technology / software (intent Evaluate; domain OS frameworks and third-party SDKs; method platform owners' documentation, adapter literature) |
| system-interactions | `cookbook/guidelines/planning/code-quality/system-interactions` (existing, v1.1.1, 6 rules) | itself | none | `decomposition/system-interactions` | Technology / software (intent Evaluate; domain OS callbacks and entry points; method platform owners' documentation) |
| windows-ui-framework-and-deployment | `cookbook/guidelines/planning/code-quality/windows-ui-framework-and-deployment` (existing, v1.1.0, 25 rules) | itself | none | none | Technology / software (intent Choose; domain Windows UI frameworks and packaging; method Microsoft's documentation and support policies) |

The worklist (`docs/grow-cookbook/worklist.json`) has no row for any topic of
the area and maps no building speciality to it. Twelve specialities of the
speciality map stand on the area's topics (`A/reference.json`, twelve rows,
format 3). No topic has a copy, so nothing is folded, and no other plan merges
anything in.

## Gaps

`run_gaps.py` measured the twelve topics a speciality stands on
(`A/run_gaps.json`): 0 pieces, 0 held, 0 lacking at each. `why_empty` is null,
`building` is empty, and `unmeasured.py` lists no row (no new topic claimed by a
speciality, no building speciality, nothing marked here, no mark conflict).

This area's gaps: 0

That zero shows nothing about whether a topic is right or complete. Each of the
twelve specialities is roled: its *Review focus* and *A complete review must
establish* are copied whole from its topic's own reviewer skills
(`A/reference.json`, `copied`), so the reference leaves both out, and no other
section of its own is left. Every reference file is empty and there was nothing
to measure. No sentence is quoted because none exists, and there was no verdict
to record.

The other seven topics have no speciality, so no gaps file names them:
agent-instruction-files, dotnet-target-framework,
essential-vs-accidental-complexity, kotlin-multiplatform, reuse-before-build,
spec-driven-development and windows-ui-framework-and-deployment.

The area's gaps therefore come from its subjects, judged by hand against each
topic's text and a search of the whole cookbook, and stand under
**Missing subjects**.

Three contradictions inside or between topics were found while reading, and
the research must settle each:

- `cookbook/guidelines/planning/code-quality/dotnet-target-framework`: its support table gives .NET 8 and .NET 9 an end of support of 2026-11-10, which has passed, while `multi-target-libraries` offers `<TargetFrameworks>net8.0;net10.0</TargetFrameworks>` as its example and `avoid-eol-targets` says a project "**MUST NOT** newly target a framework whose end-of-support date has passed".
- `cookbook/guidelines/planning/code-quality/agent-instruction-files`: its rationale says "Agents read the **nearest** file up the directory tree, so the closest one takes precedence over the root file", while `cookbook/guidelines/implementing/skills-and-agents/codex-configuration` says of Codex that "The files are concatenated from the root down, so a file closer to the working directory overrides a farther one". One says the nearest file is read, the other that all are.
- `cookbook/guidelines/planning/code-quality/reuse-before-build` holds one provision at a weaker strength than its neighbours (Owner question 7).

## Missing subjects

1. **Sharing one instruction file between hosts**: `should-symlink-one-canonical-file` accepts only a symlink from one file name to the other. No artifact compares it with a one-line import wrapper (a `.claude/CLAUDE.md` holding only `@../AGENTS.md`), says what each vendor documents for each, or says where each breaks: Windows checkouts of a symlink, hosts with no import syntax.
2. **Which instruction files each host loads**: the topic names two file names and one load order for every agent; no artifact sets the hosts side by side on the names each reads, the places it looks, and whether a nearer file replaces or adds to a farther one.
3. **Instruction file size limits**: `must-stay-concise` says "concise and high-signal" with no figure and no pointer to a host's own limit, so a reviewer cannot decide it.
4. **Measured effect of instruction files**: the topic lists a study (`arxiv.org/pdf/2602.11988`) among its references but no rule cites it, and its rationale calls the pruning advice "a practitioner heuristic, not a settled empirical result"; no artifact says what has been measured.
5. **Unsafe content in instruction files**: no rule says what the file must leave out (credentials, one machine's paths, one person's preferences) or that instructions in a repository someone else wrote are untrusted input.
6. **Instruction file rule strength**: the topic states three rules at MUST, ten at SHOULD and one at MAY with no research for any; its sharing and nesting advice may be a tool's convention, not a mandate.
7. **Complexity threshold for an algorithmic scope group**: algorithmic-complexity gives code of "O(n log n) or worse" its own scope group and flags triple nesting, with no source for either line.
8. **Coupling thresholds for dependency clusters**: dependency-clusters states a coupling ratio above 0.6, one below 0.3 and a fan-in of 10 or more with no source and no way for a team to set its own.
9. **Dotnet version support dates**: dotnet-target-framework names .NET versions and dates verified on 2026-06-09; no rule says what a project already on a version past its date does.
10. **Measured effect of agents on accidental complexity**: essential-vs-accidental-complexity rules on what coding agents do and do not reduce, from argument, with no measurement.
11. **Sharing threshold for framework conventions**: framework-conventions moves a unit to a shared group at "three or more feature modules" with no source.
12. **Size threshold for interface cohesion**: interface-cohesion separates an implementation at "50+ files" with no source.
13. **Kotlin Multiplatform release status**: kotlin-multiplatform rests its shared UI rules on Compose Multiplatform releases of May 2025 and May 2026, facts that age.
14. **Size threshold for module boundaries**: module-boundaries flags a target of "200+ files" with no source.
15. **Framework count for system dependencies**: system-dependencies draws lines at "three or more OS-specific frameworks" and "more than 2–3 files" with no source.
16. **Windows UI framework support status**: windows-ui-framework-and-deployment rests on a Microsoft FAQ revised 2026-05-28 and on which devices the Windows App SDK supports, facts that age.
17. **Scope group vocabulary**: all twelve lens topics rule on a "scope group" and none defines it, says how large one is, or says what it is for.
18. **Order between the decomposition lenses**: dependency-clusters calls the import graph "the most objective structural signal", framework-conventions calls conventions "the strongest guide" and module-boundaries calls a declared target the "primary" candidate; no artifact says which decides when they disagree.
19. **Quality attribute requirements**: a search of the guidelines and principles for quality attributes and non-functional requirements found them only as a reason to write a decision record; no artifact says to state how fast, available or secure the code must be before its structure is chosen.
20. **Minimum OS version choice on iOS and Android**: dotnet-target-framework rules on choosing a version by its support window; for the oldest iOS or Android release a project supports, the cookbook says only to set and pin the value (`should-set-deployment-target-explicitly` in xcode-project-hygiene, `pin-target-and-avoid-deprecated-apis` in prefer-explicit-apple-apis), not how to choose it.
21. **Legacy code migration planning**: a search for legacy code and stepwise replacement found no artifact on how to plan the replacement of an existing system in steps while it stays in use.

## Overlaps

The area has no copy, so `copy_check.py` lists nothing to fold. The overlaps
below are topics whose rules cover the same ground. By `one-home-per-concept`
one topic holds each rule and the others link to it.

- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/copilot-configuration`: "A repository SHOULD NOT carry both an `AGENTS.md` and a `CLAUDE.md` or `GEMINI.md` with different content" (`should-not-carry-conflicting-agent-files`) and "Projects SHOULD prefer `AGENTS.md`, which is not tied to one tool and can be shared with other agents" (`should-prefer-agents-md`) state the purpose of `should-symlink-one-canonical-file`: "keep a single canonical file and make the other a symlink (e.g. `CLAUDE.md` → `AGENTS.md`) rather than maintaining two copies that drift".
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/codex-configuration`: "Each `AGENTS.md` file SHOULD be short" (`should-keep-agents-md-files-short`) and "Nested `AGENTS.md` files SHOULD add to the parent rather than repeat it" (`should-not-repeat-parent-in-nested-agents-md`) restate, for one host, "The file **MUST** stay concise and high-signal" (`must-stay-concise`) and "Nested files **SHOULD** hold only what differs for that package" (`should-keep-only-differences-in-nested-files`). The first pair differs in strength.
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/kimi-configuration`: "`AGENTS.md` SHOULD be placed at the root or in the subdirectory it covers" (`should-place-agents-md-where-it-applies`) restates `should-keep-repo-wide-guidance-at-root` with `should-nest-per-package-files`.
- **host-neutral wording**, checked: codex-configuration's `should-write-agents-md-for-any-agent` and kimi-configuration's `should-write-agent-neutral-agents-md` rule that the text suit any agent. That is the ground of host-neutral-agent-content, the topic `implementing/skills-and-agents/area-plan.md` proposes, not of this one (Owner question 4).
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/performance`: "CLAUDE.md SHOULD contain only project identity, directory structure, and workflow pointers" (`should-keep-claude-md-to-identity-structure-and-pointers`) contradicts "The instruction file **MUST** state the exact commands to build, test, and run the project" (`must-state-build-test-run-commands`) and `should-state-conventions`. Handed to the owner (Owner question 5).
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/context-and-memory-management`: "Memory files **MUST** stay concise and high-signal" (`must-keep-memory-files-concise`) and "Memory files SHOULD be pruned regularly" (`should-prune-memory-regularly`) rule on memory an agent writes for itself. Same words, another file; link, no merge.
- **agent-instruction-files** and `cookbook/guidelines/implementing/documentation/writing-comments-and-docs`: "When a change alters behavior, you SHOULD update the comments, docstrings, README sections and instruction files that describe it in that same change" (`should-update-docs-in-the-same-change`) covers `should-review-on-structure-change` for one kind of change; link.
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/rule-structure-reference`: "Vague rules SHOULD be avoided" (`should-avoid-vague-rules`) and `should-avoid-duplicating-claude-md` rule on separate rule files; `should-be-specific-and-verifiable` says the same of the instruction file. Link, no merge.
- **reuse-before-build** and `cookbook/principles/open-source-preference` and `cookbook/guidelines/implementing/security/dependency-security`: all three rule that a suggested package is verified before use, at different strengths (Owner question 7). `cookbook/guidelines/implementing/code-quality/shared-components-and-tiers` holds the search inside one's own repository (`should-search-before-creating`).
- **lifecycle-patterns** and `cookbook/guidelines/implementing/ui/appkit-and-uikit-patterns`: "A `Timer.scheduledTimer()` **MUST** be invalidated" (`must-invalidate-timers`) is a coding rule inside an analysis lens; the UI topic already holds "setup MUST be paired with teardown (observers, timers, notification registrations)" (`must-pair-appearance-work-and-teardown`). For lifecycle-patterns' own run.
- **dependency-clusters**, **interface-cohesion**, **module-boundaries**, **purpose-classification**, **framework-conventions**: each names its own first candidate for a scope group (Missing subject 18). No rule is a copy of another.
- **cross-cutting-detection** and **system-dependencies**, **app-interactions**: the latter two send widespread dependencies and shared singletons to cross-cutting-detection by name, so the rule has one home. No overlap to settle.
- **spec-driven-development** and `cookbook/guidelines/planning/project-management/task-breakdown`: checked; one rules an agent's spec before code, the other how planned work is split.

copy_check.py planning/code-quality: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result fb087b253df6

## Proposed topics

| Topic | Action | Artifact | Why |
|---|---|---|---|
| agent-instruction-files | kept | `cookbook/guidelines/planning/code-quality/agent-instruction-files` | Research-exempt, no speciality. The one topic this run takes through stages 2 to 5: Missing subjects 1 to 6, first of them the import wrapper `should-symlink-one-canonical-file` does not accept. |
| algorithmic-complexity | kept | `cookbook/guidelines/planning/code-quality/algorithmic-complexity` | Research-exempt, no reference URL; researched in a later run (Missing subject 7). |
| app-interactions | kept | `cookbook/guidelines/planning/code-quality/app-interactions` | Research-exempt, no reference URL; researched in a later run. |
| cross-cutting-detection | kept | `cookbook/guidelines/planning/code-quality/cross-cutting-detection` | Research-exempt, no reference URL; researched in a later run. |
| dependency-clusters | kept | `cookbook/guidelines/planning/code-quality/dependency-clusters` | Research-exempt, no reference URL; states numeric thresholds with no source (Missing subject 8); researched in a later run. |
| dotnet-target-framework | kept | `cookbook/guidelines/planning/code-quality/dotnet-target-framework` | Research-exempt; its support table and one rule's example have aged (Missing subject 9); researched in a later run. |
| essential-vs-accidental-complexity | kept | `cookbook/guidelines/planning/code-quality/essential-vs-accidental-complexity` | Research-exempt; researched in a later run (Missing subject 10). |
| framework-conventions | kept | `cookbook/guidelines/planning/code-quality/framework-conventions` | Research-exempt, no reference URL; states a numeric threshold with no source (Missing subject 11); researched in a later run. |
| interface-cohesion | kept | `cookbook/guidelines/planning/code-quality/interface-cohesion` | Research-exempt, no reference URL; states a numeric threshold with no source (Missing subject 12); researched in a later run. |
| kotlin-multiplatform | kept | `cookbook/guidelines/planning/code-quality/kotlin-multiplatform` | Research-exempt; rests on dated release facts (Missing subject 13); researched in a later run. |
| lifecycle-patterns | kept | `cookbook/guidelines/planning/code-quality/lifecycle-patterns` | Research-exempt, no reference URL; researched in a later run. |
| module-boundaries | kept | `cookbook/guidelines/planning/code-quality/module-boundaries` | Research-exempt, no reference URL; states a numeric threshold with no source (Missing subject 14); researched in a later run. |
| purpose-classification | kept | `cookbook/guidelines/planning/code-quality/purpose-classification` | Research-exempt, no reference URL; researched in a later run. |
| reuse-before-build | kept | `cookbook/guidelines/planning/code-quality/reuse-before-build` | Research-exempt, no reference URL; differs in strength from two neighbours on one provision (Owner question 7); researched in a later run. |
| runtime-conditions | kept | `cookbook/guidelines/planning/code-quality/runtime-conditions` | Research-exempt, no reference URL; researched in a later run. |
| spec-driven-development | kept | `cookbook/guidelines/planning/code-quality/spec-driven-development` | Research-exempt; researched in a later run. |
| system-dependencies | kept | `cookbook/guidelines/planning/code-quality/system-dependencies` | Research-exempt, no reference URL; states numeric thresholds with no source (Missing subject 15); researched in a later run. |
| system-interactions | kept | `cookbook/guidelines/planning/code-quality/system-interactions` | Research-exempt, no reference URL; researched in a later run. |
| windows-ui-framework-and-deployment | kept | `cookbook/guidelines/planning/code-quality/windows-ui-framework-and-deployment` | Research-exempt; rests on dated support facts (Missing subject 16); researched in a later run. |

## Research questions

The research brief of each topic quotes every rule the artifact holds now,
verbatim, and the research gives each a verdict by
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. Old
cookbook text is input to the research, never its evidence. A citation is
never written from memory: its page is fetched and its quote is found on that
page. No rule carries a team's words.

### agent-instruction-files

1. Best practices: what do the agent vendors and the AGENTS.md convention say an instruction file must hold (build, test and run commands, conventions, layout, limits), what do they say to leave out, and which of the fourteen rules does each support?
2. Known solutions: how do the ways of giving several agents one set of instructions compare: a symlink, a one-line import wrapper, a setting that adds a fallback file name, a generated copy checked for drift, and two files kept by hand?
3. Platform guidelines: what do the owners of the hosts (Claude Code, Codex, GitHub Copilot, Gemini CLI, Cursor, Kimi) say in their current documentation about the instruction file they read, and what do Git and Microsoft say about symlinks in a Windows checkout?
4. The expert's view: what do practitioners who keep these files say teams get wrong (copies that drift, files that grow, commands that no longer run, vague advice), and what to do instead?
5. **Sharing one instruction file between hosts**: how is one canonical instruction file best shared with a host that reads a different file name? Compare a symlink with a one-line import wrapper, for example a `.claude/CLAUDE.md` holding only `@../AGENTS.md`, and answer each part from a fetched page:
   - what does each vendor document or recommend for a symlink, and for an import, and does any prefer one;
   - how is an import path resolved, how deep may imports go, is the imported text loaded in full at the start, and is any approval asked for;
   - where does the symlink break: a Windows checkout without symlink support or permission, archives and copies that flatten links, tools that refuse or overwrite a linked file;
   - where does the wrapper break: hosts with no import syntax, a host that reads the wrapper's file name and shows the import line as plain text, nested files, a wrapper that gathers content of its own;
   - may the wrapper sit in `.claude/` rather than at the root, and does `must-ship-root-instruction-file` still hold when it does;
   - when does a host need host-specific lines beside the shared text, which a symlink cannot carry and a wrapper can.
   State whether `should-symlink-one-canonical-file` stands, widens to one canonical file reached by either means, or is replaced, and at which strength. If its name no longer fits, the old name is kept as an alias (`overpromising-name-renamed-with-alias`).
6. **Which instruction files each host loads**: for each host in question 3, find the file names, the places looked in, the load order, and whether a nearer file replaces or adds to a farther one; settle the contradiction with codex-configuration recorded under **Gaps**, and say how the nesting rules hold where files are added together.
7. **Instruction file size limits**: find each host's documented limit or advised length and what happens past it; say whether a figure can be a rule, or is a slot a team fills within a stated range.
8. **Measured effect of instruction files**: find the studies that measured agents with and without an instruction file (starting with `arxiv.org/abs/2602.11988`, which the topic already lists), what each measured, on which agents and tasks, and which rules the figures support or contradict.
9. **Unsafe content in instruction files**: find what vendors and security sources say about credentials, machine-specific paths and personal preferences in a shared file, the place each host gives for personal instructions, and the risk of instruction files in a repository someone else wrote.
10. **Instruction file rule strength**: for each rule the topic holds, find whether the sources mandate it, recommend it or only report a convention, and state the strength each takes; weigh the three at MUST (`must-ship-root-instruction-file`, `must-state-build-test-run-commands`, `must-stay-concise`).

Limit of this topic: the instruction file itself, meaning which file, where,
what it holds, how long, and how one text reaches each host. How skills, agent
definitions and prompts are worded or built to suit any host belongs to
host-neutral-agent-content, the topic `implementing/skills-and-agents/area-plan.md`
proposes; the research notes a finding on that and the topic links, never rules
on it. Each host's own paths, keys and load order stay in that host's
configuration topic, which this one links.

### algorithmic-complexity

1. Best practices: what do algorithm and performance sources say to record about the algorithms a change introduces?
2. Known solutions: how do profilers, benchmark harnesses and static complexity checkers compare at finding performance-critical code?
3. Platform guidelines: what do Apple, Android, Microsoft and the web engines say about costly work, parallel code and accelerated libraries (Accelerate, BLAS, NumPy)?
4. The expert's view: what do performance engineers say people get wrong when they judge code by its loops?
5. **Complexity threshold for an algorithmic scope group**: does any source tie a complexity class to dividing code, and if none does, is the line dropped or made a slot?

### app-interactions

1. Best practices: what do coupling and cohesion sources say in-process communication shows about where components divide?
2. Known solutions: how do delegates, notifications, reactive streams, shared stores and dependency injection compare on the coupling each creates?
3. Platform guidelines: what do Apple, Android, Microsoft and the Redux and React documentation say about notifications, coordinators, singletons and store slices?
4. The expert's view: what do practitioners say teams get wrong about implicit coupling, and which sources support the "3+ levels" line for completion chains?

### cross-cutting-detection

1. Best practices: what do sources on separation of concerns say marks a cross-cutting concern from shared infrastructure?
2. Known solutions: how do middleware, aspects, decorators and injection compare as homes for logging, authorization and analytics?
3. Platform guidelines: what do framework owners (ASP.NET Core, Spring, Angular, Apple) say about where each such concern lives?
4. The expert's view: what do practitioners say goes wrong with global singletons, and do the topic's three MUST-level rules on authorization and composition roots have a mandating source?

### dependency-clusters

1. Best practices: what do studies of software clustering say an import graph shows about module structure?
2. Known solutions: how do dependency analysers (madge, dependency-cruiser, NDepend, jdeps and similar) and published clustering algorithms compare?
3. Platform guidelines: what do language and build tool owners say about import cycles, and which forbid them?
4. The expert's view: what do practitioners say import counts miss, and is keeping a cycle's files together a MUST?
5. **Coupling thresholds for dependency clusters**: find any study that supports a ratio of 0.6 or 0.3 or a fan-in of 10; where none fixes a value, name a slot with its permitted range.

### dotnet-target-framework

1. Best practices: what does current guidance say about choosing a target framework for an application and for a library?
2. Known solutions: how do single targeting, multi-targeting and `netstandard2.0` compare on support, reach and cost?
3. Platform guidelines: what does Microsoft's support policy say now about each release's tier, length and end date, and about `global.json` roll-forward?
4. The expert's view: what do library authors and maintainers say teams get wrong when they raise a target?
5. **Dotnet version support dates**: re-read the policy and state today's versions and dates; replace the examples that name a release past its date; find what a project already on one should do.

### essential-vs-accidental-complexity

1. Best practices: how do current sources use Brooks's distinction in design, and what do its critics say?
2. Known solutions: how do the published ways of separating the two (functional core, code generation, isolation of the domain) compare?
3. Platform guidelines: what do the coding agent vendors say an agent may be left to decide and what a person must?
4. The expert's view: what do experienced designers say people get wrong when they apply the split?
5. **Measured effect of agents on accidental complexity**: find what studies measured about agents on boilerplate against design work, and which of the topic's rules on agents they support.

### framework-conventions

1. Best practices: what do sources say about following a framework's own structure when dividing code?
2. Known solutions: how do grouping by layer and grouping by feature compare, and what does each framework's generator produce?
3. Platform guidelines: what do the owners of Rails, Angular, Next.js, SwiftUI, Android and ASP.NET Core say about project structure and lazy loading?
4. The expert's view: when do practitioners say a convention should give way?
5. **Sharing threshold for framework conventions**: does any source support moving a unit to a shared place at three users, and is it a rule or a slot?

### interface-cohesion

1. Best practices: what do cohesion and module design sources say belongs behind one interface?
2. Known solutions: how do barrel files, umbrella headers, facades and package exports compare as an interface boundary?
3. Platform guidelines: what do Swift, Kotlin, Java, TypeScript and .NET owners say about public surface and access control?
4. The expert's view: what do practitioners say goes wrong with barrels and with types placed by definition rather than by use?
5. **Size threshold for interface cohesion**: does any source support separating an implementation at 50 files, and is it a rule or a slot?

### kotlin-multiplatform

1. Best practices: what do JetBrains and Google now say to share and to keep on each platform?
2. Known solutions: how do `expect`/`actual`, interfaces with injection, SKIE and Kotlin's Swift export compare?
3. Platform guidelines: what do the Kotlin, Android and Apple documentation say about source sets, framework export and accessibility?
4. The expert's view: what do teams that shipped it say they got wrong?
5. **Kotlin Multiplatform release status**: state the present status of the parts the rules rest on, and word each rule so it does not age with a release.

### lifecycle-patterns

1. Best practices: what do ownership and resource management sources say about objects created and released together?
2. Known solutions: how do scoped ownership, dispose patterns, cancellation bags and structured concurrency compare?
3. Platform guidelines: what do Apple, Android, .NET, React and RxSwift say about teardown, timers and observers?
4. The expert's view: what do practitioners say is most often leaked, and which of these rules are analysis and which are coding rules with a home elsewhere?

### module-boundaries

1. Best practices: what do modularity sources say a declared build target shows about structure?
2. Known solutions: how do Swift packages, Gradle modules, npm workspaces, Cargo workspaces and .NET projects compare as boundaries?
3. Platform guidelines: what do Android, Apple, Gradle and Microsoft say about the size and number of modules and the place of tests?
4. The expert's view: what do teams say they got wrong by splitting too far or too late?
5. **Size threshold for module boundaries**: does any source support flagging a target at 200 files, and is it a rule or a slot?

### purpose-classification

1. Best practices: what do sources on cohesion and single responsibility say about giving each file one purpose?
2. Known solutions: how do published file and module classifications compare with the topic's categories?
3. Platform guidelines: what do framework and build tool owners say about where configuration, test doubles and build scripts live?
4. The expert's view: what do practitioners say goes wrong with one-category labels, and does a mandating source support build tooling always standing alone?

### reuse-before-build

1. Best practices: what do studies of reuse and of trivial packages say about when to take a dependency?
2. Known solutions: how do package registries, code search and dependency health tools compare at showing a candidate is real and maintained?
3. Platform guidelines: what do npm, PyPI, NuGet, OpenSSF and the platform owners say about checking a package before adding it?
4. The expert's view: what do practitioners say teams and agents get wrong, and at which strength does the check on a package an agent suggested hold?

### runtime-conditions

1. Best practices: what do sources say to record about the permissions, versions, flags and settings code needs to run?
2. Known solutions: how do feature flag systems, capability checks and configuration schemas compare at making a condition visible?
3. Platform guidelines: what do Apple, Android, Microsoft and the web platform say about permissions, entitlements and version checks?
4. The expert's view: what do practitioners say is missed when a change adds a condition?

### spec-driven-development

1. Best practices: what do the agent vendors and spec tools now say a spec holds and when one is worth writing?
2. Known solutions: how do the published flows (GitHub Spec Kit, Kiro, plan modes, written design documents) compare?
3. Platform guidelines: what do Anthropic, OpenAI, GitHub and AWS say in their own guidance on planning before coding?
4. The expert's view: what do practitioners say goes wrong (over-long specs, specs that go stale, ceremony for small changes), and which studies measured any effect?

### system-dependencies

1. Best practices: what do sources say about isolating operating system and third-party dependencies?
2. Known solutions: how do adapters, ports, wrappers and direct use compare?
3. Platform guidelines: what do Apple, Android, Microsoft and the web platform say about hardware, storage and network access?
4. The expert's view: what do practitioners say about wrapping an SDK too early or never?
5. **Framework count for system dependencies** (hosted here; dependency-clusters shares a word with it but measures imports inside a project): does any source support the lines at three frameworks or two to three files, and are they rules or slots?

### system-interactions

1. Best practices: what do sources say about keeping entry points and system callbacks thin?
2. Known solutions: how do delegates, scenes, services, workers and extensions compare as seams?
3. Platform guidelines: what do Apple, Android and Microsoft say about lifecycle callbacks, background work and inter-process communication?
4. The expert's view: what do practitioners say goes wrong in an overgrown application delegate?

### windows-ui-framework-and-deployment

1. Best practices: what does current guidance say about choosing a Windows UI framework and a deployment model?
2. Known solutions: how do WinUI 3, WPF, WinForms, UWP, .NET MAUI and React Native for Desktop compare, and packaged, external location and unpackaged deployment?
3. Platform guidelines: what does Microsoft now document on support, package identity, build tools and mixing frameworks?
4. The expert's view: what do Windows developers say teams get wrong, and which of the topic's MUST rules has a mandating source?
5. **Windows UI framework support status**: state the present status of each framework and device target, and word each rule so it does not age with an FAQ.

### No host

- **Scope group vocabulary** (carried, no host): what do sources call the unit a codebase is divided into, how is it defined, and which one topic should define it for the twelve lenses?
- **Order between the decomposition lenses** (carried, no host): what do sources say decides when import structure, declared modules, conventions and purpose disagree?
- **Quality attribute requirements** (carried, no host): what do sources say to state about performance, availability and security before structure is chosen, and in what form?
- **Minimum OS version choice on iOS and Android** (carried, no host): what do Apple, Google and practitioners say decides the oldest release a project supports?
- **Legacy code migration planning** (carried, no host): what do sources say about planning a stepwise replacement of a system in use?

## Owner questions

1. Research bar for every topic: no escalation is proposed. Each stays at the *Technology / software* bar; each measured effect or numeric threshold takes the *Scientific / empirical* and *Statistical* bars.
2. Which topics this run takes: only agent-instruction-files goes through stages 2 to 5 (`--topic agent-instruction-files`), as already agreed. The other eighteen are `kept` here with their questions and wait for a later run; until then `stage_status.py` shows each owing research. Approve the plan on that footing.
3. The sharing rule: the plan does not decide between the symlink and the import wrapper. It proposes that the research settle it, and that where the sources support both, the rule become "one canonical file, reached by a symlink or a one-line import", with the old rule name kept as an alias. Approve that a wrapper may be accepted if the evidence supports it.
4. The line with host-neutral-agent-content, the new topic `implementing/skills-and-agents/area-plan.md` proposes: this topic keeps the instruction file itself (which file, where, what it holds, how it is shared with each host) and links to that one for how skills, agents and prompts are written for any host. That plan draws the same line from its side. Approve it.
5. Host topics that restate or contradict this one: codex-configuration, copilot-configuration, kimi-configuration and performance hold rules on the same file (**Overlaps**), and performance's `should-keep-claude-md-to-identity-structure-and-pointers` contradicts `must-state-build-test-run-commands`. The plan proposes that agent-instruction-files be the home of the rules on the file, that the configuration topics keep each host's own paths, keys and load order, that this run change none of the four, and that each restated rule become a link, or be corrected, when its own area's plan runs it. Approve that, or say the performance rule is corrected now.
6. Five subjects have no host in the area. The plan proposes no topic for any of them in this run; each is a candidate `new` topic for a later one:
   - **Scope group vocabulary**
   - **Order between the decomposition lenses**
   - **Quality attribute requirements**
   - **Minimum OS version choice on iOS and Android**
   - **Legacy code migration planning**
7. One provision at two strengths: reuse-before-build says "You **SHOULD NOT** install a package name an AI suggested without verifying it"; `cookbook/principles/open-source-preference` says "MUST NOT install a package name an AI suggested without verifying it"; `cookbook/guidelines/implementing/security/dependency-security` says "An agent MUST NOT install a hallucinated or abandoned name". The plan proposes dependency-security as the one home, settled when reuse-before-build is researched, not now. Approve that.
8. The aged .NET example: dotnet-target-framework offers `net8.0;net10.0` though its own table ends .NET 8 support on 2026-11-10. The plan leaves it for that topic's own run, since this run edits one topic. Approve waiting, or ask for that topic to be taken next.
9. **Framework count for system dependencies**: the subject shares a word with both system-dependencies and dependency-clusters. The plan puts its question in system-dependencies, which states the count. Approve that.

## Step-4 re-check

### On 1.7.22

First plan for this area: nothing to back up and no older digest to compare.
The area has twelve specialities (format 3, every reference empty) and no
building speciality, no copy and no R9 file. No verdict was owed, so there is
no `A/held.json`.

First check (`stage_status.py --first-check`, `A/first-check.txt`), run on the
saved reports after the plan was first written:

- unmeasured.py planning/code-quality: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check planning/code-quality: changed, exit 1; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 1; gap_total_rows 0; measured_total 0; missing_subjects 21; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report f34c64977bb1397e559efe59a626b0e89591eba5
- stage_status.py planning/code-quality: next plan; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 2; cite_moved 0; stale_verdicts 0; result 7e7dac87b88e

First check's `new_keys` 0, `changes` 1, `cleared` 0. The change is this plan's
own: `missing_subjects` went from 0 to 21 (the **Missing subjects** above).
What the plan did: step 1.3 was re-run (`run_gaps.py --hints`), which saved the
report again. The two `host_check` rows were settled by renaming subject 9 so it
names its topic, and by naming both topics that share a word with subject 15
(Owner question 9).

Two other plans were being written in the same worktree at the time.
`implementing/skills-and-agents` was read once and its hash is recorded below:
it names this topic the home of the instruction file and shares Owner question
4's line. The language area's plan is not cited. Neither was followed further.

Hand-off check, after the plan's final edit:

- unmeasured.py planning/code-quality: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check planning/code-quality: unchanged, exit 0; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 0; gap_total_rows 0; measured_total 0; missing_subjects 21; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report bf5a908b9c11edfdb807e4aaa10705134b78e6d4
- stage_status.py planning/code-quality: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

Other plans cited, at the hash read:

- `implementing/skills-and-agents/area-plan.md 8589d83ff5e72646de39788e60fe2a3f1856a746`

