# Routing: agent-instruction-files

The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **must-ship-root-instruction-file** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The AGENTS.md convention tells a project to create an AGENTS.md file at the root of its repository. (Agentic AI Foundation (Linux Foundation); claim `agents-md-at-root`)
  - from: The AGENTS.md convention has no required fields; it is plain Markdown with any headings. (Agentic AI Foundation (Linux Foundation); claim `agents-md-no-required-fields`)
  - from: Gloaguen et al., with four coding agents on SWE-bench and their CTXbench benchmark, found LLM-generated context files marginally negative and developer-written ones marginally positive for task success, neither statistically significant. (arXiv; claim `study-no-significant-success-gain`)
  - from: Gloaguen et al. found that providing context files increased inference cost by over 20% on average without generally improving task success. (arXiv; claim `study-cost-increase`)
  - from: Lulla et al., on 10 repositories and 124 pull requests, found AGENTS.md associated with a 28.64% lower median runtime and 16.58% fewer output tokens, with comparable task completion behaviour. (arXiv (JAWs 2026); claim `study-codex-faster-with-agents-md`)
  - from: Claude Code accepts a project CLAUDE.md at either ./CLAUDE.md or ./.claude/CLAUDE.md. (Anthropic (Claude Code Docs); claim `claude-project-file-locations`)
  - from: Codex walks from the project root down to the working directory and, in each directory, checks AGENTS.override.md, then AGENTS.md, then any configured fallback names, including at most one file per directory. (OpenAI (Codex documentation); claim `codex-discovery-order`)
  - from: On GitHub, Copilot accepts, as an alternative to AGENTS.md, a single CLAUDE.md or GEMINI.md file stored in the root of the repository. (GitHub Docs; claim `copilot-github-root-claude-md`)
  - from: Claude Code by default reads AGENTS.md only when there is no CLAUDE.md in the working directory or above it. (Anthropic (Claude Code Docs); claim `claude-reads-agents-md-by-default`)
- **should-symlink-one-canonical-file** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Anthropic says to use the @AGENTS.md import instead of a symlink if anyone who clones the repository works on Windows. (Anthropic (Claude Code Docs); claim `claude-windows-use-import`)
  - from: Anthropic says that when Claude isn't reading AGENTS.md directly, it can stay the one file every tool shares by putting an @AGENTS.md import in a CLAUDE.md next to it. (Anthropic (Claude Code Docs); claim `claude-import-shares-agents-md`)
  - from: Anthropic says to add Claude-specific instructions below the import, and that a symlink also works when no Claude-specific content is needed. (Anthropic (Claude Code Docs); claim `claude-specific-lines-below-import`)
  - from: Claude Code reads CLAUDE.md through a symlink, but its Edit and Write tools refuse to write through it and point to the link's target instead. (Anthropic (Claude Code Docs); claim `claude-edit-refuses-symlink`)
  - from: The AGENTS.md convention recommends renaming an existing file to AGENTS.md and creating a symbolic link for backward compatibility. (Agentic AI Foundation (Linux Foundation); claim `agents-md-symlink-for-old-names`)
  - from: The convention owner says to avoid creating two sources of repository guidance that can quietly disagree. (Agentic AI Foundation (Linux Foundation); claim `aaif-avoid-two-sources`)
  - from: Microsoft says a team using several harnesses should choose a shared supported format where possible and keep any separate copies consistent. (Microsoft (Visual Studio Code documentation); claim `vscode-shared-format-where-possible`)
  - from: Codex can treat another file name as an instructions file when that name is added to its fallback list. (OpenAI (Codex documentation); claim `codex-fallback-file-names`)
  - from: Gemini CLI reads a different context file name, or a list of names, through the context.fileName property in settings.json. (Google (Gemini CLI documentation); claim `gemini-file-name-setting`)
  - from: Claude Code resolves a relative import path from the file containing the import and follows nested imports to at most four hops. (Anthropic (Claude Code Docs); claim `claude-import-path-and-depth`)
  - from: In Claude Code, imports do not reduce the context cost of a long file, because imported files load together with the CLAUDE.md that imports them. (Anthropic (Claude Code Docs); claim `claude-import-loaded-in-full`)
  - from: Claude Code treats a project-level import as external when its path resolves outside the working directory, and asks for approval the first time an interactive session meets one. (Anthropic (Claude Code Docs); claim `claude-external-import-approval`)
  - from: Copilot CLI includes another file from .github/copilot-instructions.md, AGENTS.md or CLAUDE.md through @ followed by a relative path. (GitHub Docs; claim `copilot-cli-imports`)
  - from: Copilot CLI does not expand file references in GEMINI.md or *.instructions.md files. (GitHub Docs; claim `copilot-cli-no-import-in-gemini-md`)
  - from: Copilot CLI reads CLAUDE.md as agent instructions and also uses .claude/CLAUDE.md. (GitHub Docs; claim `copilot-cli-reads-dot-claude`)
  - from: Gemini CLI imports other files into GEMINI.md with the @file.md syntax, by relative or absolute path. (Google (Gemini CLI documentation); claim `gemini-imports`)
  - from: Gemini CLI has a configurable maximum import depth, 5 levels by default. (Google (Gemini CLI documentation); claim `gemini-import-depth`)
  - from: The Cursor rules page says a file mentioned in a rule is not inlined into the prompt, in the editor, the terminal UI and cloud agents alike. (Grok Build documentation (formerly the Cursor docs); claim `cursor-does-not-inline-references`)
  - from: The Grok Build terminal UI reads AGENTS.md and CLAUDE.md, among other names, within each directory. (Grok Build documentation (formerly the Cursor docs); claim `grok-tui-reads-both-names`)
  - from: Kimi Code's web backend ignored AGENTS.md files installed as symbolic links until a release fixed it. (Moonshot AI (Kimi Code documentation); claim `kimi-symlinked-agents-md-bug`)
  - from: Reading AGENTS.md directly requires Claude Code v2.1.277 or later, and in sessions that cannot read it Anthropic says to import it from a CLAUDE.md. (Anthropic (Claude Code Docs); claim `claude-agents-md-version`)
  - from: The agentscribe tool generates other tools' instruction files from AGENTS.md and has a check command that fails in CI when a generated file is out of date. (PyPI; claim `agentscribe-checks-drift`)
  - from: Ruler keeps instructions in a .ruler/ directory and applies them to the configuration files of the supported agents. (GitHub repository intellectronica/ruler; claim `ruler-generates-from-one-source`)
  - from: The sync-claude-md tool keeps, beside every AGENTS.md it finds, a CLAUDE.md containing an @AGENTS.md reference. (PyPI; claim `sync-claude-md-writes-wrappers`)
- **must-state-build-test-run-commands** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Anthropic says CLAUDE.md works best when it holds what Claude could not work out from the code, first the exact test, typecheck and lint commands. (Anthropic (Claude Code Docs); claim `claude-exact-commands`)
  - from: Anthropic says a project CLAUDE.md should hold build and test commands, coding standards, architectural decisions, naming conventions and common workflows. (Anthropic (Claude Code Docs); claim `claude-what-to-hold`)
  - from: The AGENTS.md convention names a project overview, build and test commands, code style guidelines, testing instructions and security considerations as popular sections to add. (Agentic AI Foundation (Linux Foundation); claim `agents-md-popular-sections`)
  - from: The AGENTS.md convention has no required fields; it is plain Markdown with any headings. (Agentic AI Foundation (Linux Foundation); claim `agents-md-no-required-fields`)
  - from: Anthropic's example CLAUDE.md states a required environment variable among its gotchas. (Anthropic (Claude Code Docs); claim `claude-env-vars-example`)
  - from: GitHub's analysis advises putting executable commands in an early section, with flags and options and not just tool names. (GitHub Blog; claim `ghblog-commands-early`)
  - from: A study of 2,303 agent context files found that developers prioritise functional context, such as test procedures (75.9%), implementation details (70.8%) and architecture (68.1%). (arXiv; claim `study-files-prioritise-tests`)
- **should-describe-project-layout** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Anthropic lists describing the architecture and file layout in CLAUDE.md as old advice to drop, because Claude reads the repository itself. (Anthropic (Claude Code Docs); claim `claude-omit-architecture-and-layout`)
  - from: Gloaguen et al. found that repository overviews in context files are not helpful, although instructions in the files are well followed. (arXiv; claim `study-overviews-do-not-help`)
  - from: The convention owner says repository structure is useful in the file when it carries meaning that filenames alone do not reveal, and that a copied directory listing adds much less. (Agentic AI Foundation (Linux Foundation); claim `aaif-layout-only-when-not-obvious`)
  - from: Anthropic's memory page lists build commands, conventions and project layout among the facts to keep in CLAUDE.md. (Anthropic (Claude Code Docs); claim `claude-memory-lists-layout`)
  - from: GitHub's prompt for generating Copilot instructions asks for key facts about the layout and architecture of the codebase, so the agent finds where to make changes with minimal searching. (GitHub Docs; claim `copilot-layout-in-generator-prompt`)
- **must-stay-concise** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitHub says custom instructions should be short, self-contained statements. (GitHub Docs; claim `copilot-short-self-contained`)
  - from: Anthropic advises a target under 200 lines per CLAUDE.md file, saying longer files consume more context and reduce adherence. (Anthropic (Claude Code Docs); claim `claude-target-200-lines`)
  - from: Gloaguen et al. found that the length of context files had no significant impact on their results. (arXiv; claim `study-length-no-effect`)
  - from: McMillan's factorial study of 1,650 Claude Code sessions found that none of four structural variables, file size among them, had a detectable effect on compliance with a trivial target annotation. (arXiv; claim `factorial-study-size-null`)
  - from: HumanLayer says that the more a CLAUDE.md holds that is not universally applicable to the tasks at hand, the more likely Claude is to ignore the instructions in it. (HumanLayer Blog; claim `humanlayer-irrelevant-content-ignored`)

## Leave out

none

## Slots

- **should-set-instruction-file-size-limit** (slot `instruction-file-size-limit`): declare `instruction-file-size-limit` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Anthropic advises a target under 200 lines per CLAUDE.md file, saying longer files consume more context and reduce adherence. (Anthropic (Claude Code Docs); claim `claude-target-200-lines`)
  - from: Codex stops adding instruction files once their combined size reaches project_doc_max_bytes, 32 KiB by default. (OpenAI (Codex documentation); claim `codex-32-kib-limit`)
  - from: Kimi Code's source recommends at most 32 KB of combined AGENTS.md text and warns above it that large files increase cost and may impact performance. (Moonshot AI (kimi-code source repository); claim `kimi-32-kb-warning`)
  - from: GitHub advises, for Copilot code review, a maximum of about 1,000 lines in any single instruction file, beyond which the quality of responses may deteriorate. (GitHub Docs; claim `copilot-review-1000-lines`)
  - from: GitHub's prompt for generating Copilot instructions limits them to no longer than 2 pages. (GitHub Docs; claim `copilot-two-pages-in-prompt`)
  - from: The Cursor rules page advises keeping rules under 500 lines. (Grok Build documentation (formerly the Cursor docs); claim `cursor-500-lines`)
  - from: Claude Code skips a CLAUDE.md file over 4 MiB. (Anthropic (Claude Code Docs); claim `claude-4-mib-skip`)
  - from: HumanLayer reports a general consensus that under 300 lines is best for CLAUDE.md, and that its own root file is under sixty lines. (HumanLayer Blog; claim `humanlayer-line-counts`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
