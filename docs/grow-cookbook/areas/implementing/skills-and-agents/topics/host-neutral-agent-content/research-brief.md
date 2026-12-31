# Research brief: host-neutral-agent-content

- **Area:** `implementing/skills-and-agents`
- **Topic:** `host-neutral-agent-content` (new: no rules of its own yet; its folder holds only `research/` until stage 3)
- **Artifact:** `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`
- **Base commit:** `aa795f10ce224ad149e5a5a057d40af76d33ffaa` (`base.txt`)
- **Research type:** Technology / software (intent Do; domain agent-facing content loaded by several hosts; method open standards, host owners' documentation, published studies of instruction and skill files, practitioner sources); each figure on an effect takes the *Scientific / empirical* and *Statistical* bars
- **Research bar:** no escalation (owner approval 2026-12-31, Owner question 1).

## The topic

How to write skills, instructions and other agent-facing content that more than one agent command-line tool (a "host") can load: wording that assumes no one agent, naming the capability a step needs, one shared body with host differences as additions, what to do when only one host has a capability, which fields are portable, and how an author checks it.

**Not this topic's:**

- The root instruction file (whether to ship one, what it holds, how `AGENTS.md` and `CLAUDE.md` share one source): `cookbook/guidelines/planning/code-quality/agent-instruction-files`, linked and not restated.
- Each host's own files, keys, fields and precedence: the configuration topics and the structure references of this area. Host facts enter here only as evidence for a rule about shared content, or as dated reference material.
- General authoring craft (one purpose, descriptions, versioning): `authoring-skills-and-rules`, except what changes when several hosts load the content.
- Installing into a host's directory: `never-clobber-user-files`.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

The platforms this topic touches are the open standards (Agent Skills, AGENTS.md, the Model Context Protocol) and the host owners the questions name. Windows matters only for symlinks and paths in shared content.

## Research questions (from the area plan, verbatim)

1. Best practices: what do the sources recommend for skills, instructions and other agent content that more than one agent will load, and what do they recommend against?
2. Known solutions: how do the ways of serving several hosts from one source compare (an open standard's common format, a shared directory several hosts read, an import or a symlink, a generated or overlaid copy per host, a conversion tool), on what each host supports, what drifts, and what breaks on Windows or in a fresh clone?
3. Platform guidelines: what do the open standards (the Agent Skills specification, AGENTS.md, the Model Context Protocol) and the host owners (Anthropic for Claude Code, OpenAI for Codex, GitHub for Copilot, Google for Gemini CLI, Cursor, Moonshot for Kimi) document about which files, fields and directories they read, and about sharing content with other agents?
4. The expert's view: what do people who maintain skills or instructions for several agents say goes wrong (one product's tool names in shared text, forked copies that drift, lowest-common-denominator text, silent failure when a feature is missing), and what do they do instead?
5. **Host-neutral wording**: find what the sources say about writing instructions without assuming which agent reads them; state the rule, its exception for content explicitly about one agent, and how that content should mark itself.
6. **Capability naming in host-neutral content**: find what the standards and host owners say about naming tools in skill and instruction text; compare naming the capability with naming one product's tool, include any source that recommends exact tool names, and state when each applies.
7. **Shared content with host additions**: find what the sources say about one shared body with each host's differences added, against a forked copy per host; state what goes in the body, what goes in an addition, and when a separate copy is justified. The root instruction file's own rule stays in agent-instruction-files.
8. **Host-only capabilities**: find what the sources say an author does when a step needs a capability only one host has (leaving it out, moving it to that host's addition, a declared requirement, a stated condition with a fallback); state the rule and test whether the evidence supports an absolute "never" or something weaker.
9. **Portable fields in host-neutral content**: from the specification and each host's documentation, list which frontmatter fields, substitutions and directories are standard and which are extensions, and what each host documents it does with an unknown field; state the rule for using an extension, with the list dated and kept as reference material.
10. **Host-neutral content checks**: find how the sources establish that content works in more than one host (a specification validator, a run in each host, a scan for host names), and state what an author checks and what a reviewer looks for.
11. **Evidence for host-neutral content**: find any study or benchmark that ran the same skill or instruction file across different agents or models; record what each measured, its sample and date, apart from opinion, and say plainly where nothing has been measured.

## Missing subjects this run answers (from the area plan, verbatim)

1. **Host-neutral wording**: no artifact says that a skill or instruction should not assume which agent reads it unless it is explicitly about one agent, or how to tell the two kinds of content apart. Two configuration topics say it of `AGENTS.md` only.
2. **Capability naming in host-neutral content**: no artifact says to name the capability a step needs (search the files, run a command, start a separate agent, ask the user) instead of one product's tool, or when an exact tool name is still needed.
3. **Shared content with host additions**: no artifact says how skills and other agent content keep one shared body, with each host's differences as additions, instead of a forked copy per host. The one-canonical-file rule covers the root instruction file only.
4. **Host-only capabilities**: no artifact says what content does when a capability exists in one host only: leave it out, put it in that host's addition, or state a condition and a fallback.
5. **Portable fields in host-neutral content**: no artifact says which parts of a skill file (frontmatter fields, argument and path substitutions, directory names) an open standard defines, which are one host's extension, and what other hosts do with a field they do not know.
6. **Host-neutral content checks**: no artifact says how an author or reviewer establishes that content works in each host it claims to support, or finds a host assumption left in shared text.
7. **Evidence for host-neutral content**: no artifact says whether anything has been measured about the same skill or instruction across agents, or which advice is a vendor's convention or a practitioner's opinion.

## Overlaps with other artifacts (from the area plan, verbatim)

- **host-neutral-agent-content** and `cookbook/guidelines/planning/code-quality/agent-instruction-files`: "To serve both Claude Code and other agents from one source, you **SHOULD** keep a single canonical file and make the other a symlink" (`should-symlink-one-canonical-file`). That topic is the home of the root instruction file: whether to ship one, what it holds, and how `AGENTS.md` and `CLAUDE.md` share one source. The new topic links to it and covers how agent content of any kind is worded, and how skills and other bodies are shared.
- **host-neutral-agent-content** and **codex-configuration**, **kimi-configuration**, **copilot-configuration**: "`AGENTS.md` SHOULD be written as instructions for any agent, not for one tool, so other tools can read the same file" (`should-write-agents-md-for-any-agent`), "`AGENTS.md` SHOULD be written as agent-neutral instructions so other tools can share it" (`should-write-agent-neutral-agents-md`) and "Projects SHOULD prefer `AGENTS.md`, which is not tied to one tool and can be shared with other agents" (`should-prefer-agents-md`). The first two state one provision in two wordings, and it is Missing subject 1 narrowed to one file. The new topic is its home; those topics keep each host's paths, keys and precedence, and replace the restated rule with a link when their own research runs.
- **host-neutral-agent-content** and **authoring-skills-and-rules**: "A skill SHOULD reference its own supporting files with `${CLAUDE_SKILL_DIR}`" (`should-use-claude-skill-dir`) and "A skill SHOULD use `$ARGUMENTS`, `$0`, `$1` for input" (`should-use-arguments-variables`) are worded for every skill, but they name one host's variables. That topic stays the home of general authoring craft (one purpose, versioning, descriptions, error handling). The new topic holds only what changes when more than one host loads the content.
- **host-neutral-agent-content** and **skill-structure-reference**, **agent-structure-reference**, **rule-structure-reference**: these are explicitly about one host, whose files are their subject, so naming its fields is right there. The new topic links to them for that host's fields and restates none.
- **host-neutral-agent-content** and **codex-configuration**: "Skills MUST follow Skill structure reference" (`must-follow-skill-structure-reference`) sends Codex skills to a reference for Claude Code's files, which recommends `${CLAUDE_SKILL_DIR}` and `.claude/skills/`, while codex-configuration itself says "Repository skills SHOULD live under `.agents/skills`" (`should-put-repository-skills-under-agents-skills`). This is an existing contradiction of the kind Missing subject 4 describes (Owner question 5).
- **host-neutral-agent-content** and `cookbook/guidelines/cookbook/skills-and-agents/skill-checklist`: "The skill MUST reference its own supporting files using `${CLAUDE_SKILL_DIR}`, not hardcoded paths" (`must-use-claude-skill-dir-for-file-references`) is a MUST that only one host's skills can meet. The checklist is outside this area (Owner question 5).
- **host-neutral-agent-content** and `cookbook/principles/dry`: "SHOULD prefer code generation, configuration, or derivation over hand-synchronized copies of the same fact" (`should-prefer-derivation-over-synchronized-copies`) is the general principle behind Missing subject 3. The new topic links to it and says what it means for agent content.
- **host-neutral-agent-content** and **never-clobber-user-files**: installing into a host's directory is ruled there ("This applies whichever tool reads the directory"). The new topic says nothing about installing.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, vendor documentation) come before secondary ones; use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- A rule's strength is what its sources support: a MUST needs a source that requires the practice, not one that recommends it. A contradicted rule names the strength its sources support in research.md.
- Every rule listed below is a claim to check, never a source.
- Find what the topic is missing: practice the research finds that no listed rule covers gets a `new` verdict, within the topic as described above.
- The owner's own policies are never proposed as rules: a directory layout of `/agents/<type>/`, `/<host>/<type>/` and `/policies/`, and install scripts in `/setup`. A source supporting one is noted in research.md and makes no rule. The topic names no layout beyond the directories the standards and hosts document.

## Rules to verify

None: the topic is new. Every practice the research supports gets a `new` or `slot` verdict (or a `split`, only when all three of its conditions hold), under a kebab-case rule name. The wordings in Missing subjects and Overlaps are ideas to test, never evidence.
