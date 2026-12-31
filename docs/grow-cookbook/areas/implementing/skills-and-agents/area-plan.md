# implementing/skills-and-agents: area plan

How to write, configure and ship the content an AI coding agent loads: skills,
agent files, rule files and instruction files. The area holds ten accepted
guidelines written before research-first, all listed in
`cookbook/research-exempt.json` with no `research/`. This plan adds one new
topic, `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`:
how to write skills, instructions and other agent-facing content that more than
one agent command-line tool (a "host") can load. The new topic is the reason
for this plan and is the only topic the present run takes through stages 2 to
5; the ten existing topics are measured and planned here so the area's plan is
whole, and their research waits for a later run (Owner question 2).

Not proposed for the cookbook: the directory layout `/agents/<type>/`,
`/<host>/<type>/` and `/policies/`, and install scripts in `/setup`. By
`team-owns-contracts-and-settings` in
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, a team's
paths are its own settings, so they stay the owner's policy.

## Topics

| Topic | Path | Survivor | Copies | Specialities | Research type |
|---|---|---|---|---|---|
| host-neutral-agent-content | `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content` (new) | itself | none | none | Technology / software (intent Do; domain agent-facing content loaded by several hosts; method open standards, host owners' documentation, published studies of instruction and skill files, practitioner sources); each figure on an effect takes the *Scientific / empirical* and *Statistical* bars |
| authoring-skills-and-rules | `cookbook/guidelines/implementing/skills-and-agents/authoring-skills-and-rules` (existing, v1.1.0, research-exempt) | itself | none | `claude-code/authoring-skills-and-rules` | Technology / software (intent Do; domain writing skills, agent files and rule files; method host owners' authoring guidance, practitioner sources) |
| skill-structure-reference | `cookbook/guidelines/implementing/skills-and-agents/skill-structure-reference` (existing, v1.2.0, research-exempt) | itself | none | `claude-code/skill-structure-reference` | Technology / software (intent Know; domain one host's skill files; method the host owner's documentation) |
| agent-structure-reference | `cookbook/guidelines/implementing/skills-and-agents/agent-structure-reference` (existing, v1.2.0, research-exempt) | itself | none | `claude-code/agent-structure-reference` | Technology / software (intent Know; domain one host's subagent files; method the host owner's documentation) |
| rule-structure-reference | `cookbook/guidelines/implementing/skills-and-agents/rule-structure-reference` (existing, v1.1.1, research-exempt) | itself | none | `claude-code/rule-structure-reference` | Technology / software (intent Know; domain one host's rule files; method the host owner's documentation) |
| codex-configuration | `cookbook/guidelines/implementing/skills-and-agents/codex-configuration` (existing, v1.1.0, research-exempt) | itself | none | `llm-tooling/codex-configuration` | Technology / software (intent Do; domain Codex settings and instruction files; method the host owner's documentation) |
| copilot-configuration | `cookbook/guidelines/implementing/skills-and-agents/copilot-configuration` (existing, v1.1.1, research-exempt) | itself | none | `llm-tooling/copilot-configuration` | Technology / software (intent Do; domain Copilot instruction and prompt files; method the host owner's documentation) |
| kimi-configuration | `cookbook/guidelines/implementing/skills-and-agents/kimi-configuration` (existing, v1.1.0, research-exempt) | itself | none | `llm-tooling/kimi-configuration` | Technology / software (intent Do; domain Kimi Code settings, instruction files and skills; method the host owner's documentation and source) |
| context-and-memory-management | `cookbook/guidelines/implementing/skills-and-agents/context-and-memory-management` (existing, v1.1.0, research-exempt) | itself | none | none | Technology / software (intent Do; domain agent context windows and persistent memory; method studies of long-context behaviour, host owners' documentation); each figure takes the *Scientific / empirical* and *Statistical* bars |
| performance | `cookbook/guidelines/implementing/skills-and-agents/performance` (existing, v1.1.1, research-exempt) | itself | none | `claude-code/performance` | Technology / software (intent Decide; domain speed and token cost of agent extensions; method host owners' documentation, published measurements) |
| never-clobber-user-files | `cookbook/guidelines/implementing/skills-and-agents/never-clobber-user-files` (existing, v1.1.1, research-exempt) | itself | none | `llm-tooling/never-clobber-user-files` | Technology / software (intent Do; domain installing into directories a user also edits; method packaging standards and package managers' documentation) |

The worklist (`docs/grow-cookbook/worklist.json`) has no row for any topic of
the area and maps no building speciality to it. No topic has a copy, so nothing
is folded.

## Gaps

`run_gaps.py` measured the nine topics a speciality stands on
(`A/run_gaps.json`, reference format 3). `why_empty` is null, `building` is
empty, and `unmeasured.py` lists no row: no new topic claimed by a speciality,
no building speciality, nothing marked here, no mark conflict.

This area's gaps: 0

Zero says nothing about whether the nine topics are correct. Each of the nine
specialities is roled: its *Review focus* and *A complete review must
establish* are copied whole from its topic, `speciality_reference.py` leaves
both out (each `A/reference.json` row's `copied` names them), and no speciality
has any other text of its own. So every reference file is blank and every topic
measures 0 pieces, 0 held, 0 lacking. Had the copied text been measured, the
measure would have been circular. The measure shows only that the devteam holds
no text the topics lack.

- context-and-memory-management: no speciality names it, so it has no gaps file and was not measured.
- host-neutral-agent-content (new): no speciality claims it, so there is no text to quote. `run_gaps.py` lists it in `r9_missing`, because it is `new` with no worklist row. No R9 measure was run: that measure sets a speciality's text against a candidate survivor, and there is no such text (Owner question 7). The nearest existing artifact is `cookbook/guidelines/implementing/skills-and-agents/authoring-skills-and-rules`.

The area's real gaps are the Missing subjects, judged by hand. Neighbours were
found by a search of the whole cookbook, version folders aside, for
host-neutral, agent-neutral, vendor-neutral, cross-agent, open standard, other
agents, other tools, symlink, Agent Skills, and the host names Codex, Copilot,
Cursor, Gemini and Kimi. The hits that touch the new topic are under
**Overlaps**.

## Missing subjects

1. **Host-neutral wording**: no artifact says that a skill or instruction should not assume which agent reads it unless it is explicitly about one agent, or how to tell the two kinds of content apart. Two configuration topics say it of `AGENTS.md` only.
2. **Capability naming in host-neutral content**: no artifact says to name the capability a step needs (search the files, run a command, start a separate agent, ask the user) instead of one product's tool, or when an exact tool name is still needed.
3. **Shared content with host additions**: no artifact says how skills and other agent content keep one shared body, with each host's differences as additions, instead of a forked copy per host. The one-canonical-file rule covers the root instruction file only.
4. **Host-only capabilities**: no artifact says what content does when a capability exists in one host only: leave it out, put it in that host's addition, or state a condition and a fallback.
5. **Portable fields in host-neutral content**: no artifact says which parts of a skill file (frontmatter fields, argument and path substitutions, directory names) an open standard defines, which are one host's extension, and what other hosts do with a field they do not know.
6. **Host-neutral content checks**: no artifact says how an author or reviewer establishes that content works in each host it claims to support, or finds a host assumption left in shared text.
7. **Evidence for host-neutral content**: no artifact says whether anything has been measured about the same skill or instruction across agents, or which advice is a vendor's convention or a practitioner's opinion.
8. **Authoring scope and evidence**: authoring-skills-and-rules states one host's variables and commands as rules for every skill, with no research for them or for their strengths.
9. **Structure reference currency**: skill-structure-reference, agent-structure-reference and rule-structure-reference restate one host's documentation with no research, so nothing shows that their fields and limits are still current.
10. **Codex evidence**: codex-configuration has no research for its paths, keys, limits or rule strengths.
11. **Copilot evidence**: copilot-configuration has no research for its paths, keys, precedence or rule strengths.
12. **Kimi home directory**: kimi-configuration records that its sources disagree on the home directory's name, and leaves the disagreement open.
13. **Context and memory evidence**: context-and-memory-management states many of its rules at MUST with no research for any.
14. **Performance evidence**: performance has no research for its advice on scripts, model choice and progressive loading, or for its line limits.
15. **Never-clobber evidence**: never-clobber-user-files has no research, though package managers have long documented how they treat files a user has changed.
16. **Lifecycle hooks**: no topic says how to write and test a host's hooks; performance only recommends using two kinds of them.
17. **Plugin packaging**: no topic says how to package, version and distribute a set of skills, agents and hooks through a host's plugin system.
18. **Claude Code, Gemini CLI and Cursor setup**: Codex, Copilot and Kimi each have a configuration topic, and these three hosts have none.

## Overlaps

The area has no copy, so `copy_check.py` lists nothing to fold. By
`one-home-per-concept`, each concept below keeps one home and the others link to
it.

What the new topic touches:

- **host-neutral-agent-content** and `cookbook/guidelines/planning/code-quality/agent-instruction-files`: "To serve both Claude Code and other agents from one source, you **SHOULD** keep a single canonical file and make the other a symlink" (`should-symlink-one-canonical-file`). That topic is the home of the root instruction file: whether to ship one, what it holds, and how `AGENTS.md` and `CLAUDE.md` share one source. The new topic links to it and covers how agent content of any kind is worded, and how skills and other bodies are shared.
- **host-neutral-agent-content** and **codex-configuration**, **kimi-configuration**, **copilot-configuration**: "`AGENTS.md` SHOULD be written as instructions for any agent, not for one tool, so other tools can read the same file" (`should-write-agents-md-for-any-agent`), "`AGENTS.md` SHOULD be written as agent-neutral instructions so other tools can share it" (`should-write-agent-neutral-agents-md`) and "Projects SHOULD prefer `AGENTS.md`, which is not tied to one tool and can be shared with other agents" (`should-prefer-agents-md`). The first two state one provision in two wordings, and it is Missing subject 1 narrowed to one file. The new topic is its home; those topics keep each host's paths, keys and precedence, and replace the restated rule with a link when their own research runs.
- **host-neutral-agent-content** and **authoring-skills-and-rules**: "A skill SHOULD reference its own supporting files with `${CLAUDE_SKILL_DIR}`" (`should-use-claude-skill-dir`) and "A skill SHOULD use `$ARGUMENTS`, `$0`, `$1` for input" (`should-use-arguments-variables`) are worded for every skill, but they name one host's variables. That topic stays the home of general authoring craft (one purpose, versioning, descriptions, error handling). The new topic holds only what changes when more than one host loads the content.
- **host-neutral-agent-content** and **skill-structure-reference**, **agent-structure-reference**, **rule-structure-reference**: these are explicitly about one host, whose files are their subject, so naming its fields is right there. The new topic links to them for that host's fields and restates none.
- **host-neutral-agent-content** and **codex-configuration**: "Skills MUST follow Skill structure reference" (`must-follow-skill-structure-reference`) sends Codex skills to a reference for Claude Code's files, which recommends `${CLAUDE_SKILL_DIR}` and `.claude/skills/`, while codex-configuration itself says "Repository skills SHOULD live under `.agents/skills`" (`should-put-repository-skills-under-agents-skills`). This is an existing contradiction of the kind Missing subject 4 describes (Owner question 5).
- **host-neutral-agent-content** and `cookbook/guidelines/cookbook/skills-and-agents/skill-checklist`: "The skill MUST reference its own supporting files using `${CLAUDE_SKILL_DIR}`, not hardcoded paths" (`must-use-claude-skill-dir-for-file-references`) is a MUST that only one host's skills can meet. The checklist is outside this area (Owner question 5).
- **host-neutral-agent-content** and `cookbook/principles/dry`: "SHOULD prefer code generation, configuration, or derivation over hand-synchronized copies of the same fact" (`should-prefer-derivation-over-synchronized-copies`) is the general principle behind Missing subject 3. The new topic links to it and says what it means for agent content.
- **host-neutral-agent-content** and **never-clobber-user-files**: installing into a host's directory is ruled there ("This applies whichever tool reads the directory"). The new topic says nothing about installing.

Between existing topics, for their later run:

- **performance** and **rule-structure-reference** both hold a rule named `should-keep-rule-files-under-200-lines`, each with the limit "under 200 lines / ~8KB".
- **authoring-skills-and-rules** and **rule-structure-reference** both rule on imperative tone (`should-use-rfc-2119-keywords-in-rules`, `should-use-an-imperative-tone`), on listing file paths (`should-list-every-referenced-file-path`, `should-list-every-referenced-file`) and on vague wording (`should-avoid-subjective-language`, `should-not-use-vague-directives`).
- **performance** and **context-and-memory-management** both rule against loading context early (`should-not-front-load-skill-reference-material`, `must-not-front-load-context`).

copy_check.py implementing/skills-and-agents: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result 98cfc6150d86

## Proposed topics

| Topic | Action | Artifact | Why |
|---|---|---|---|
| host-neutral-agent-content | new | `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content` | No artifact says how to write agent content that more than one host can load; Missing subjects 1 to 7. No worklist row and no speciality claims it. Nearest existing artifact: `cookbook/guidelines/implementing/skills-and-agents/authoring-skills-and-rules`, which is written for one host. |
| authoring-skills-and-rules | kept | `cookbook/guidelines/implementing/skills-and-agents/authoring-skills-and-rules` | Research-exempt; Missing subject 8. Waits for a later run. |
| skill-structure-reference | kept | `cookbook/guidelines/implementing/skills-and-agents/skill-structure-reference` | Research-exempt; Missing subject 9. Waits for a later run. |
| agent-structure-reference | kept | `cookbook/guidelines/implementing/skills-and-agents/agent-structure-reference` | Research-exempt; Missing subject 9. Waits for a later run. |
| rule-structure-reference | kept | `cookbook/guidelines/implementing/skills-and-agents/rule-structure-reference` | Research-exempt; Missing subject 9. Waits for a later run. |
| codex-configuration | kept | `cookbook/guidelines/implementing/skills-and-agents/codex-configuration` | Research-exempt; Missing subject 10. Waits for a later run. |
| copilot-configuration | kept | `cookbook/guidelines/implementing/skills-and-agents/copilot-configuration` | Research-exempt; Missing subject 11. Waits for a later run. |
| kimi-configuration | kept | `cookbook/guidelines/implementing/skills-and-agents/kimi-configuration` | Research-exempt; Missing subject 12. Waits for a later run. |
| context-and-memory-management | kept | `cookbook/guidelines/implementing/skills-and-agents/context-and-memory-management` | Research-exempt; Missing subject 13. Waits for a later run. |
| performance | kept | `cookbook/guidelines/implementing/skills-and-agents/performance` | Research-exempt; Missing subject 14. Waits for a later run. |
| never-clobber-user-files | kept | `cookbook/guidelines/implementing/skills-and-agents/never-clobber-user-files` | Research-exempt; Missing subject 15. Waits for a later run. |

## Research questions

The research brief of each existing topic quotes every rule the artifact holds
now, verbatim, and the research gives each a verdict by
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. Old
cookbook text is input to the research, never its evidence. A citation is never
written from memory: its page is fetched and its quote is found on that page.
No rule carries a team's words or a team's directory layout.

### host-neutral-agent-content (new)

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

### authoring-skills-and-rules

1. Best practices: what is current best practice for writing a skill, an agent file and a rule file?
2. Known solutions: how do the published authoring guides, skill generators and skill linters compare on structure, descriptions, versioning and testing?
3. Platform guidelines: what do the host owners and the Agent Skills specification say about descriptions, length, arguments, supporting files and tool restrictions?
4. The expert's view: what do experienced skill authors say people get wrong, and what to do instead?
5. **Authoring scope and evidence**: for each rule, find whether it holds for any host or for one only and what strength its sources support; mark the one-host rules as such, or move them to that host's structure reference, linking host-neutral-agent-content for the shared case.

### skill-structure-reference

1. Best practices: what is current best practice for laying out a skill directory and its frontmatter?
2. Known solutions: how do the published skill collections and validators compare on layout and fields?
3. Platform guidelines: what do the host owner's documentation and the Agent Skills specification say now about each field, location, substitution and limit?
4. The expert's view: what do skill authors say goes wrong with fields, locations and invocation control?
5. **Structure reference currency**: check every field, path, limit and default in skill-structure-reference, agent-structure-reference and rule-structure-reference against the host's documentation as it is on the day of the research, record what changed, and say whether a table or a link to the documentation serves readers better.

### agent-structure-reference

1. Best practices: what is current best practice for defining a subagent (prompt, tools, permissions, turn limits)?
2. Known solutions: how do published subagent collections and frameworks compare on format and tool access?
3. Platform guidelines: what does the host owner's documentation say now about each field, location and permission mode, and about combining `tools` with `disallowedTools`?
4. The expert's view: what do practitioners say goes wrong with subagent definitions, and what to do instead?

### rule-structure-reference

1. Best practices: what is current best practice for a rule file's structure, size and scope?
2. Known solutions: how do the hosts' rule mechanisms compare on scoping a rule to files and on loading it?
3. Platform guidelines: what does the host owner's documentation say now about rule locations, frontmatter (`globs` or another field) and size?
4. The expert's view: what do practitioners say goes wrong with rule files, and what to do instead?

### codex-configuration

1. Best practices: what is current best practice for configuring Codex for a team?
2. Known solutions: how do the configuration layers, profiles, skills and custom prompts compare, and when is each used?
3. Platform guidelines: what does OpenAI's documentation say now about `config.toml`, `AGENTS.md` discovery and limits, skills locations and trust?
4. The expert's view: what do practitioners say teams get wrong when configuring Codex?
5. **Codex evidence**: for each path, key, limit and rule the topic holds, find the documentation that states it and the strength it supports; settle whether `must-follow-skill-structure-reference` should point at the open specification instead of another host's reference.

### copilot-configuration

1. Best practices: what is current best practice for giving Copilot project guidance?
2. Known solutions: how do repository instructions, path instructions, prompt files, `AGENTS.md` and skills compare in Copilot, and when is each used?
3. Platform guidelines: what does GitHub's and VS Code's documentation say now about each file, key and precedence order?
4. The expert's view: what do practitioners say teams get wrong with Copilot instructions?
5. **Copilot evidence**: for each path, key, precedence statement and rule the topic holds, find the documentation that states it and the strength it supports.

### kimi-configuration

1. Best practices: what is current best practice for configuring Kimi Code?
2. Known solutions: how do its project, user, extra and built-in skill levels compare with other hosts' levels?
3. Platform guidelines: what do Moonshot's documentation and source say now about the config file, `AGENTS.md` and skills directories?
4. The expert's view: what do practitioners say goes wrong with paths and skill shadowing?
5. **Kimi home directory**: find which home directory the current release uses and since which version, and state what a script does about older versions.

### context-and-memory-management

1. Best practices: what is current best practice for managing an agent's context and persistent memory?
2. Known solutions: how do compaction, subagents, memory files and retrieval compare on what they preserve and cost?
3. Platform guidelines: what do the model and host owners say about context limits, compaction and memory?
4. The expert's view: what do practitioners say goes wrong in long sessions, and what to do instead?
5. **Context and memory evidence**: for each rule, find the study or documentation behind it and the strength it supports; weigh every MUST.

### performance

1. Best practices: what is current best practice for making agent extensions fast and cheap in tokens?
2. Known solutions: how do scripts, hooks, smaller models and progressive loading compare on measured time, tokens and correctness?
3. Platform guidelines: what do the host owners say about model choice, progressive disclosure and size limits?
4. The expert's view: what do practitioners say goes wrong when optimizing (downgrading a model unmeasured, loading everything early)?
5. **Performance evidence**: for each rule and each number the topic holds, find what measured or documented it and the strength it supports; a number no source fixes becomes a value slot.

### never-clobber-user-files

1. Best practices: what is current best practice for installing files into a directory the user also edits?
2. Known solutions: how do package managers and dotfile tools (dpkg, RPM, Homebrew, chezmoi, GNU Stow) treat an existing or edited file, and what do they record?
3. Platform guidelines: what do the packaging standards and the hosts' own plugin documentation say about ownership, namespacing and uninstalling?
4. The expert's view: what do packagers say goes wrong with overwrites and uninstalls, and what to do instead?
5. **Never-clobber evidence**: for each rule, find the packaging policy or documentation behind it and the strength it supports; label any MUST that rests on a safety duty.

### No host

1. **Lifecycle hooks**: carried, no host. How are a host's hooks written, tested and kept safe, and which hook events do several hosts share?
2. **Plugin packaging**: carried, no host. How are skills, agents and hooks packaged, versioned and distributed through each host's plugin system?
3. **Claude Code, Gemini CLI and Cursor setup**: carried, no host. What does a team need to know to configure each of these hosts, as the area already says for three others?

## Owner questions

1. Research bar for every topic: no escalation is proposed. Each stays at the *Technology / software* bar; each figure on a measured effect takes the *Scientific / empirical* and *Statistical* bars.
2. Which topics this run takes: only host-neutral-agent-content goes through stages 2 to 5 (`--topic host-neutral-agent-content`). The ten existing topics are planned here as `kept`, and their research waits for a later run; until then `stage_status.py` shows each owing research. Approve that order, or name another.
3. The new topic's name and place: `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`, where "host" means the agent tool that loads the content, the word the cookbook's own conventions and checks use. Approve them, or name others.
4. Rule homes: the plan proposes that `cookbook/guidelines/planning/code-quality/agent-instruction-files` keeps the root instruction file, including one canonical file for `AGENTS.md` and `CLAUDE.md`; that the configuration topics and structure references keep each host's own files and keys; and that the new topic holds only the rules for content several hosts load. The near-identical rules on neutral `AGENTS.md` text in codex-configuration and kimi-configuration become links in their later run. Approve these homes, or say a rule moves.
5. Existing one-host rules worded for everyone: `should-use-claude-skill-dir` and `should-use-arguments-variables` in authoring-skills-and-rules, `must-follow-skill-structure-reference` in codex-configuration, and `must-use-claude-skill-dir-for-file-references` in `cookbook/guidelines/cookbook/skills-and-agents/skill-checklist` will disagree with the new topic until they are corrected. The plan proposes leaving them as they are in this run, correcting the first three in this area's later run, and leaving the checklist to its own area. Approve that, or ask for them sooner.
6. What stays out: the directory layout (`/agents/<type>/`, `/<host>/<type>/`, `/policies/`) and install scripts in `/setup` stay your own policy, and the new topic names no layout of its own beyond the directories the standards and hosts document. Confirm.
7. The R9 measure `run_gaps.py` lists as missing for host-neutral-agent-content (`r9_missing`): no speciality claims the topic, so there is no text to measure and none was run. Approve going on without it, or add a worklist row for the topic (a `kind` of `none` owes no R9).
8. **Structure reference currency**: the subject belongs equally to skill-structure-reference, agent-structure-reference and rule-structure-reference. The plan puts its question in skill-structure-reference and has it cover all three. Approve that, or ask for one each.
9. **Lifecycle hooks**: a candidate `new` topic no existing topic answers. The plan proposes leaving it for a later run.
10. **Plugin packaging**: a candidate `new` topic no existing topic answers. The plan proposes leaving it for a later run.
11. **Claude Code, Gemini CLI and Cursor setup**: candidate `new` configuration topics no existing topic answers. The plan proposes leaving them for a later run.

## Step-4 re-check

### On 1.7.22

First plan for this area: nothing to back up and no older digest to compare.
The area has nine specialities (reference format 3, every one with no text of
its own), no building speciality, no copy and no R9 file. The devteam checkout
is the sibling of the main cookbook checkout, passed as `--devteam`, because
this repo is a worktree.

First check (`stage_status.py --first-check`, `A/first-check.txt`), run on the
saved reports after the plan was first written:

- unmeasured.py implementing/skills-and-agents: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check implementing/skills-and-agents: changed, exit 1; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 2; gap_total_rows 0; measured_total 0; missing_subjects 18; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 4d25a858e83f93860824f18dc6a8135db0679345
- stage_status.py implementing/skills-and-agents: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

First check's `new_keys` 0, `changes` 2, `cleared` 0. Both changes come from
this plan: `missing_subjects` went from 0 to 18, and `r9_missing` gained
host-neutral-agent-content, the `new` row with no worklist entry. The R9 row is
explained under **Gaps** and handed over as Owner question 7. Step 1.3 was run
again (`run_gaps.py --hints`), which saved the report with both.

Hand-off check, after the plan's final edit:

- unmeasured.py implementing/skills-and-agents: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check implementing/skills-and-agents: unchanged, exit 0; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 0; gap_total_rows 0; measured_total 0; missing_subjects 18; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 17f4a30ed7a159fc4a94f594d4bd760e57f2692f
- run_gaps.py --check-homes implementing/skills-and-agents: exit 0, no row
- run_gaps.py --check-verdicts implementing/skills-and-agents: exit 0, no row
- copy_check.py implementing/skills-and-agents: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result 98cfc6150d86
- stage_status.py implementing/skills-and-agents: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

This plan cites no other area plan, so no plan hash is recorded. Two other
areas were being planned in the same worktree at the same time; nothing here
rests on their text.
