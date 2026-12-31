# Research brief: agent-instruction-files

- **Area:** `planning/code-quality`
- **Topic:** `agent-instruction-files` (existing, v2.0.0, research-exempt)
- **Artifact:** `cookbook/guidelines/planning/code-quality/agent-instruction-files`
- **Base commit:** `ad709d0ab53d36b7d0890c6d35b4e236facd4865` (`base.txt`)
- **Research type:** Technology / software (intent Choose and do; domain the instruction files coding agents load; method the agent vendors' documentation, the AGENTS.md convention, Git and Windows documentation, published studies); each measured effect takes the *Scientific / empirical* and *Statistical* bars
- **Research bar:** no escalation (owner approval 2026-12-31, Owner question 1).

## The topic

The instruction file a repository ships for coding agents (`AGENTS.md`, `CLAUDE.md`): which file, where, what it holds, how long it is, how one text reaches each host, and how it is kept true.

**Not this topic's:**

- How skills, agent definitions and prompts are worded or built to suit any host: `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`, a new topic being researched in this same run. Note a finding on it and make no rule.
- Each host's own paths, keys and load order: that host's configuration topic, linked. They enter here only as evidence.
- The rules on this file that codex-configuration, copilot-configuration, kimi-configuration and performance hold: unchanged in this run (Owner question 5).
- The owner approved that the sharing rule may accept an import wrapper as well as a symlink if the evidence supports it, the old rule name kept as an alias (Owner question 3). The research decides; the plan does not.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

The platforms this topic touches are the hosts question 3 names, the AGENTS.md convention, Git, and Windows for symlinks. Android and the web have no bearing on it; say so in one line.

## Research questions (from the area plan, verbatim)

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

## Missing subjects this run answers (from the area plan, verbatim)

1. **Sharing one instruction file between hosts**: `should-symlink-one-canonical-file` accepts only a symlink from one file name to the other. No artifact compares it with a one-line import wrapper (a `.claude/CLAUDE.md` holding only `@../AGENTS.md`), says what each vendor documents for each, or says where each breaks: Windows checkouts of a symlink, hosts with no import syntax.
2. **Which instruction files each host loads**: the topic names two file names and one load order for every agent; no artifact sets the hosts side by side on the names each reads, the places it looks, and whether a nearer file replaces or adds to a farther one.
3. **Instruction file size limits**: `must-stay-concise` says "concise and high-signal" with no figure and no pointer to a host's own limit, so a reviewer cannot decide it.
4. **Measured effect of instruction files**: the topic lists a study (`arxiv.org/pdf/2602.11988`) among its references but no rule cites it, and its rationale calls the pruning advice "a practitioner heuristic, not a settled empirical result"; no artifact says what has been measured.
5. **Unsafe content in instruction files**: no rule says what the file must leave out (credentials, one machine's paths, one person's preferences) or that instructions in a repository someone else wrote are untrusted input.
6. **Instruction file rule strength**: the topic states three rules at MUST, ten at SHOULD and one at MAY with no research for any; its sharing and nesting advice may be a tool's convention, not a mandate.

## Overlaps with other artifacts (from the area plan, verbatim)

- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/copilot-configuration`: "A repository SHOULD NOT carry both an `AGENTS.md` and a `CLAUDE.md` or `GEMINI.md` with different content" (`should-not-carry-conflicting-agent-files`) and "Projects SHOULD prefer `AGENTS.md`, which is not tied to one tool and can be shared with other agents" (`should-prefer-agents-md`) state the purpose of `should-symlink-one-canonical-file`: "keep a single canonical file and make the other a symlink (e.g. `CLAUDE.md` → `AGENTS.md`) rather than maintaining two copies that drift".
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/codex-configuration`: "Each `AGENTS.md` file SHOULD be short" (`should-keep-agents-md-files-short`) and "Nested `AGENTS.md` files SHOULD add to the parent rather than repeat it" (`should-not-repeat-parent-in-nested-agents-md`) restate, for one host, "The file **MUST** stay concise and high-signal" (`must-stay-concise`) and "Nested files **SHOULD** hold only what differs for that package" (`should-keep-only-differences-in-nested-files`). The first pair differs in strength.
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/kimi-configuration`: "`AGENTS.md` SHOULD be placed at the root or in the subdirectory it covers" (`should-place-agents-md-where-it-applies`) restates `should-keep-repo-wide-guidance-at-root` with `should-nest-per-package-files`.
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/performance`: "CLAUDE.md SHOULD contain only project identity, directory structure, and workflow pointers" (`should-keep-claude-md-to-identity-structure-and-pointers`) contradicts "The instruction file **MUST** state the exact commands to build, test, and run the project" (`must-state-build-test-run-commands`) and `should-state-conventions`. Handed to the owner (Owner question 5).
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/context-and-memory-management`: "Memory files **MUST** stay concise and high-signal" (`must-keep-memory-files-concise`) and "Memory files SHOULD be pruned regularly" (`should-prune-memory-regularly`) rule on memory an agent writes for itself. Same words, another file; link, no merge.
- **agent-instruction-files** and `cookbook/guidelines/implementing/documentation/writing-comments-and-docs`: "When a change alters behavior, you SHOULD update the comments, docstrings, README sections and instruction files that describe it in that same change" (`should-update-docs-in-the-same-change`) covers `should-review-on-structure-change` for one kind of change; link.
- **agent-instruction-files** and `cookbook/guidelines/implementing/skills-and-agents/rule-structure-reference`: "Vague rules SHOULD be avoided" (`should-avoid-vague-rules`) and `should-avoid-duplicating-claude-md` rule on separate rule files; `should-be-specific-and-verifiable` says the same of the instruction file. Link, no merge.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, vendor documentation) come before secondary ones; use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- A rule's strength is what its sources support: a MUST needs a source that requires the practice, not one that recommends it. A contradicted rule names the strength its sources support in research.md.
- Every rule listed below is a claim to check, never a source.
- Find what the topic is missing: practice the research finds that no listed rule covers gets a `new` verdict, within the topic as described above.
- The owner's own policies are never proposed as rules: a directory layout of `/agents/<type>/`, `/<host>/<type>/` and `/policies/`, install scripts in `/setup`, and a fixed list of allowed root files. A source supporting one is noted in research.md and makes no rule.

## Rules to verify

The topic holds 14 named rules. Each keeps the name it has. The rules, verbatim from `cookbook/guidelines/planning/code-quality/agent-instruction-files/rules.md` at `ad709d0ab53d36b7d0890c6d35b4e236facd4865`:

- **must-ship-root-instruction-file**: A repository consumed by AI coding agents **MUST** ship at least one such machine-targeted instruction file (AGENTS.md or CLAUDE.md) at the repo root that tells an agent how to build, test, and run the project, plus the conventions and boundaries a new teammate would need.
- **should-symlink-one-canonical-file**: To serve both Claude Code and other agents from one source, you **SHOULD** keep a single canonical file and make the other a symlink (e.g. `CLAUDE.md` → `AGENTS.md`) rather than maintaining two copies that drift.
- **must-state-build-test-run-commands**: The instruction file **MUST** state the exact commands to build, test, and run the project (e.g. `npm test`, `make build`), including any required setup or environment variables.
- **should-state-conventions**: The instruction file **SHOULD** state code style, naming, and project-specific patterns the agent must follow.
- **should-describe-project-layout**: The instruction file **SHOULD** describe the project layout — where source, tests, and config live — so the agent navigates without guessing.
- **should-state-out-of-scope**: The instruction file **SHOULD** state what is off-limits: files or directories not to edit, commands not to run, and any "ask first" actions.
- **may-include-commit-security-deploy-notes**: The instruction file **MAY** include commit/PR conventions, security gotchas, and deployment steps.
- **should-nest-per-package-files**: For multi-package repos you **SHOULD** place a scoped instruction file inside each package.
- **should-keep-repo-wide-guidance-at-root**: The root file **SHOULD** hold repo-wide guidance.
- **should-keep-only-differences-in-nested-files**: Nested files **SHOULD** hold only what differs for that package, to avoid duplication.
- **must-stay-concise**: The file **MUST** stay concise and high-signal — keep durable, load-bearing instructions only.
- **should-delete-obsolete-instructions**: You **SHOULD** delete instructions that are obsolete, obvious, or contradicted by the code.
- **should-be-specific-and-verifiable**: Every instruction **SHOULD** be specific and verifiable (a command, a path, a named rule) rather than vague aspiration ("write clean code").
- **should-review-on-structure-change**: You **SHOULD** review the file whenever build/test commands or project structure change, treating it as code that rots.

The other parts restate these same rules, or give facts and reasons for them. They are quoted so that a wording that differs, and each fact stated, is checked too.

From `cookbook/guidelines/planning/code-quality/agent-instruction-files/intro.md`, verbatim:

# Agent instruction files (AGENTS.md / CLAUDE.md)

A repository consumed by AI coding agents **MUST** ship a machine-targeted instruction file at its root that tells an agent how to build, test, and run the project, plus the conventions and boundaries a new teammate would need. This is the agent equivalent of a good onboarding README.

From `cookbook/guidelines/planning/code-quality/agent-instruction-files/which-file-to-ship.md`, verbatim:

- **AGENTS.md** is the vendor-neutral, cross-tool convention. As of 2026 it is stewarded by the Agentic AI Foundation under the Linux Foundation and is read by many agent tools. (Adoption breadth is broad but cross-vendor counts come from project maintainers — treat specific repo-count figures as vendor-reported, not independently audited.)
- **CLAUDE.md** is Claude Code's equivalent. Per Anthropic's documentation it is loaded into context automatically at the start of a session.

From `cookbook/guidelines/planning/code-quality/agent-instruction-files/rationale.md`, verbatim:

- `should-symlink-one-canonical-file`: two maintained copies drift; a symlink keeps one source.
- `should-nest-per-package-files`: Agents read the **nearest** file up the directory tree, so the closest one takes precedence over the root file.
- `must-stay-concise`: A widely-reported failure mode is that bloated, stale instruction files get partially ignored and can degrade task success.
- `should-delete-obsolete-instructions`: Note this is a practitioner heuristic, not a settled empirical result; the durable principle is signal-to-noise.

From `cookbook/guidelines/planning/code-quality/agent-instruction-files/look-for.md`, verbatim:

- `must-ship-root-instruction-file`: an AGENTS.md or CLAUDE.md at the repository root, or its absence in a repo agents work in
- `should-symlink-one-canonical-file`: whether AGENTS.md and CLAUDE.md are two separately edited copies or one file and a symlink to it
- `must-state-build-test-run-commands`: the exact build, test and run commands, with setup and environment variables, in the file — or prose standing in for them
- `should-state-conventions`: code style, naming and project-specific patterns stated in the file
- `should-describe-project-layout`: where source, tests and config live, described in the file
- `should-state-out-of-scope`: files or directories not to edit, commands not to run, and "ask first" actions, listed in the file
- `may-include-commit-security-deploy-notes`: commit/PR conventions, security gotchas or deployment steps, when present, kept accurate
- `should-nest-per-package-files`: in a multi-package repo, a scoped instruction file inside each package
- `should-keep-repo-wide-guidance-at-root`: repo-wide guidance held in the root file rather than repeated per package
- `should-keep-only-differences-in-nested-files`: nested files that repeat root guidance instead of holding only what differs
- `must-stay-concise`: bloat, stale or non-load-bearing instructions in the file
- `should-delete-obsolete-instructions`: instructions that are obsolete, obvious, or contradicted by the code
- `should-be-specific-and-verifiable`: vague aspirations ("write clean code") where a command, path or named rule belongs
- `should-review-on-structure-change`: a change to build/test commands or project structure that leaves the file unchanged

From `cookbook/guidelines/planning/code-quality/agent-instruction-files/a-complete-review-must-establish.md`, verbatim:

- `must-ship-root-instruction-file`: whether the repository root holds at least one machine-targeted instruction file covering build, test, run, conventions and boundaries
- `should-symlink-one-canonical-file`: whether a repo serving both Claude Code and other agents keeps one canonical file with the other a symlink
- `must-state-build-test-run-commands`: whether the file states the exact build, test and run commands, including required setup and environment variables
- `should-state-conventions`: whether the file states code style, naming and project-specific patterns
- `should-describe-project-layout`: whether the file says where source, tests and config live
- `should-state-out-of-scope`: whether the file states what is off-limits and which actions need asking first
- `may-include-commit-security-deploy-notes`: whether any commit/PR, security or deployment notes the file carries are correct
- `should-nest-per-package-files`: whether each package of a multi-package repo has its own scoped instruction file
- `should-keep-repo-wide-guidance-at-root`: whether repo-wide guidance lives in the root file
- `should-keep-only-differences-in-nested-files`: whether nested files hold only what differs for their package
- `must-stay-concise`: whether the file is concise and high-signal, holding only durable, load-bearing instructions
- `should-delete-obsolete-instructions`: whether the file still holds instructions that are obsolete, obvious, or contradicted by the code
- `should-be-specific-and-verifiable`: whether every instruction is specific and verifiable
- `should-review-on-structure-change`: whether the file was updated with the change to build/test commands or project structure

From `cookbook/guidelines/planning/code-quality/agent-instruction-files/a-build-must-establish.md`, verbatim:

- `must-ship-root-instruction-file`: the repository root holds an AGENTS.md or CLAUDE.md covering how to build, test and run the project, plus its conventions and boundaries
- `should-symlink-one-canonical-file`: where both files exist, one is a symlink to the other, or the repo says why not
- `must-state-build-test-run-commands`: the file states the exact build, test and run commands and any required setup or environment variables
- `should-state-conventions`: the file states code style, naming and project-specific patterns, or the repo says why not
- `should-describe-project-layout`: the file says where source, tests and config live, or the repo says why not
- `should-state-out-of-scope`: the file lists what is off-limits and the "ask first" actions, or the repo says why not
- `may-include-commit-security-deploy-notes`: any commit/PR, security or deployment notes in the file match the project
- `should-nest-per-package-files`: each package of a multi-package repo has a scoped instruction file, or the repo says why not
- `should-keep-repo-wide-guidance-at-root`: repo-wide guidance is in the root file, or the repo says why not
- `should-keep-only-differences-in-nested-files`: no nested file repeats the root file's guidance, or the repo says why
- `must-stay-concise`: every instruction in the file is durable and load-bearing
- `should-delete-obsolete-instructions`: no instruction is obsolete, obvious, or contradicted by the code, or the repo says why it stays
- `should-be-specific-and-verifiable`: every instruction names a command, a path or a rule, or the repo says why not
- `should-review-on-structure-change`: the file matches the current build/test commands and project structure

