# Write brief: agent-instruction-files

Today is 2026-12-31.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/planning/code-quality/agent-instruction-files (existing)
Research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/planning/code-quality/agent-instruction-files/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/routing.md (what the rules settled; below).
cookbook-project, run exactly as: /Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (one line that says what the
   new text covers and when it applies, as conventions.md has it), `tags`,
   `platforms` and `related` to match the new guideline. The summary has no
   size limit (cookbook-project cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookbook-project guidelines bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/planning/code-quality/topics/agent-instruction-files/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookbook-project guidelines roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookbook-project check` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (one line that says what the new text covers and when it applies, with no size limit: cookbook-project cuts it at 1,024 characters), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookbook-project guidelines bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- must-ship-root-instruction-file: contradicted (claims: must-ship-root-instruction-file-prior, agents-md-at-root, agents-md-no-required-fields, study-no-significant-success-gain, study-cost-increase, study-codex-faster-with-agents-md, claude-project-file-locations, codex-discovery-order, copilot-github-root-claude-md, claude-reads-agents-md-by-default)
- should-symlink-one-canonical-file: contradicted (claims: should-symlink-one-canonical-file-prior, claude-windows-use-import, claude-import-shares-agents-md, claude-specific-lines-below-import, claude-edit-refuses-symlink, agents-md-symlink-for-old-names, aaif-avoid-two-sources, vscode-shared-format-where-possible, codex-fallback-file-names, gemini-file-name-setting, claude-import-path-and-depth, claude-import-loaded-in-full, claude-external-import-approval, copilot-cli-imports, copilot-cli-no-import-in-gemini-md, copilot-cli-reads-dot-claude, gemini-imports, gemini-import-depth, cursor-does-not-inline-references, grok-tui-reads-both-names, kimi-symlinked-agents-md-bug, claude-agents-md-version, agentscribe-checks-drift, ruler-generates-from-one-source, sync-claude-md-writes-wrappers)
- must-state-build-test-run-commands: contradicted (claims: must-state-build-test-run-commands-prior, claude-exact-commands, claude-what-to-hold, agents-md-popular-sections, agents-md-no-required-fields, claude-env-vars-example, ghblog-commands-early, study-files-prioritise-tests)
- should-state-conventions: supported (claims: claude-what-to-hold, copilot-standards-and-conventions, agents-md-popular-sections)
- should-describe-project-layout: contradicted (claims: should-describe-project-layout-prior, claude-omit-architecture-and-layout, study-overviews-do-not-help, aaif-layout-only-when-not-obvious, claude-memory-lists-layout, copilot-layout-in-generator-prompt)
- should-state-out-of-scope: supported (claims: ghblog-clear-boundaries, ghblog-three-tier-boundaries, aaif-name-restricted-paths, claude-off-limits-example)
- may-include-commit-security-deploy-notes: supported (claims: agents-md-extra-notes)
- should-nest-per-package-files: supported (claims: agents-md-nested-per-package, claude-nested-one-per-package, agents-md-closest-wins, copilot-github-nearest-precedence, cursor-nested-combined)
- should-keep-repo-wide-guidance-at-root: supported (claims: claude-nested-one-per-package, aaif-nested-only-local-instructions)
- should-keep-only-differences-in-nested-files: supported (claims: claude-nested-one-per-package, aaif-nested-only-local-instructions, claude-files-concatenated, codex-concatenates-root-down, gemini-concatenates-files, cursor-nested-combined, kimi-loads-root-to-leaf)
- must-stay-concise: contradicted (claims: must-stay-concise-prior, copilot-short-self-contained, claude-target-200-lines, study-length-no-effect, factorial-study-size-null, humanlayer-irrelevant-content-ignored)
- should-delete-obsolete-instructions: supported (claims: claude-review-remove-outdated, aaif-remove-dead-instructions, aaif-remove-the-obvious, aaif-ask-if-it-changes-action, study-only-additional-instructions, study-stale-references)
- should-be-specific-and-verifiable: supported (claims: claude-specific-verifiable, vscode-actionable-details, ghblog-vague-files-fail)
- should-review-on-structure-change: supported (claims: vscode-maintain-with-code, aaif-change-with-repository, study-review-with-refactors, study-stale-references, aaif-old-warning-worse-than-none)
- should-set-instruction-file-size-limit: slot (claims: claude-target-200-lines, codex-32-kib-limit, kimi-32-kb-warning, copilot-review-1000-lines, copilot-two-pages-in-prompt, cursor-500-lines, claude-4-mib-skip, humanlayer-line-counts)
- should-import-instead-of-symlink-for-windows-clones: new (claims: claude-windows-use-import, claude-windows-symlink-text-file, git-symlinks-false-plain-files, git-for-windows-symlinks-off, windows-symlink-right-admins)
- should-put-the-wrapper-beside-every-agents-md: new (claims: claude-md-hides-agents-md, claude-reads-agents-md-by-default, claude-import-shares-agents-md, sync-claude-md-writes-wrappers)
- should-verify-each-host-loads-the-file: new (claims: claude-verify-loaded, codex-verify-setup, aaif-test-nested-behaviour)
- should-not-contradict-across-instruction-files: new (claims: copilot-cli-no-precedence, vscode-no-universal-precedence, claude-contradictions-arbitrary)
- should-leave-tool-enforced-style-to-the-tool: new (claims: vscode-omit-linter-rules, cursor-omit-style-guides)
- should-enforce-hard-limits-outside-the-file: new (claims: claude-hard-limits-in-hooks, vscode-instructions-no-guarantee, csa-treat-files-as-code)
- should-not-hold-credentials: new (claims: aaif-no-credentials)
- should-keep-personal-preferences-out: new (claims: claude-personal-preferences-elsewhere, vscode-personal-preferences-elsewhere)
- should-review-instruction-files-as-code: new (claims: csa-treat-files-as-code, csa-poisoned-file-can-act, nvidia-trusted-context-attack, claude-external-import-approval, kimi-agents-md-is-reference-data, gemini-untrusted-folder)
- should-not-ship-a-generated-file-unedited: new (claims: study-omit-generated-files, humanlayer-avoid-auto-generating, claude-trim-generated-file)

Second-check corrections, refuted (criteria 3 applies to these claims):
- agentscribe-checks-drift: refuted (quote-found source-unreachable, supports-claim yes); trust 50 -> 10; a rule citing it cannot carry MUST
- sync-claude-md-writes-wrappers: refuted (quote-found source-unreachable, supports-claim yes); trust 52 -> 12; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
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

## Owner decisions (area plan approved 2026-12-31)

- **Sharing** (Owner question 3). The owner approved accepting an import wrapper as well as a symlink where the evidence supports it, with the rule becoming one canonical file reached by either means and the old name kept as an alias (`renames.json`). The research supports it. Keep one rule for sharing; the Windows advice may be its own rule only if it asks for something the sharing rule does not.
- **Homes** (Owner questions 4 and 5). This topic is the home of the instruction file: which file, where, what it holds, how it is shared. How skills, agents and prompts are worded for any host is `cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content`, a new guideline being written in this same run: link it, restate none of it. Each host's own paths, keys and load order stay in its configuration topic. `codex-configuration`, `copilot-configuration`, `kimi-configuration` and `performance` are not edited in this run; do not describe `performance` as agreeing.
- Never propose as a rule a directory layout (`/agents/<type>/`, `/<host>/<type>/`, `/policies/`), install scripts in `/setup`, or a fixed list of allowed root files.
- Keep it small and precise: the owner wants each piece of guidance minimal for its topic. Merge rules that ask for one practice.
- The author role file is read from the teams source repository, because the installed copy is missing (approved by the owner 2026-12-30).

## Lessons from this run's earlier reviews (swift, file-naming)

- Every word of a rule is covered by a claim it cites; a claim the second check refuted cannot carry MUST, and its uncovered half is not leaned on. `agentscribe-checks-drift` and `sync-claude-md-writes-wrappers` were refuted because their pages could not be read: name neither tool.
- A contradicted rule is written at the strength its sources support, under its own name; a MUST name on a SHOULD rule is renamed through `renames.json`.
- Correct the old rationale's "Agents read the nearest file": most hosts add the files together from the root down.
- Each rule's look-for, review-bar and build-bar lines say the same thing at the same width as the rule. A bar narrower than its rule was a finding in every review.
- A rule requires the outcome, not one method, unless the sources require the method; commands are examples ("such as").
- A rule must not forbid ordinary, legal practice: test each against a counterexample.
- No two rules require the same practice; every SHOULD rule has its reason for departing in the rule or the rationale.

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `rationale.md`, **Length** (`should-stay-concise`, `should-set-instruction-file-size-limit`): two statements do not match the research. (a) "nothing here says that a long file can degrade task success" is false against claims this guideline cites: `copilot-review-1000-lines` says that beyond about 1,000 lines "the quality of responses may deteriorate", and `kimi-32-kb-warning` says large files "may impact performance". What the research supports is that no study read has shown such an effect. (b) "one practitioner reports the failure mode that bloated instruction files get partially ignored" keeps the prior text's word "bloated"; `humanlayer-irrelevant-content-ignored` is about content that is not universally applicable to the tasks at hand, not about size, and it is an assertion, not a reported observation. Fix: say that vendors warn of worse results from long files but no study read here has shown it, and that one practitioner says content that does not apply to most tasks makes Claude more likely to ignore the file's instructions.
- R1.2: `rationale.md`, **Deleting instructions** (`should-delete-obsolete-instructions`): the opening sentence, "Note this is a practitioner heuristic, not a settled empirical result; the durable principle is signal-to-noise", is the prior text word for word. "This" has nothing to refer to, no claim states a signal-to-noise principle, and "practitioner heuristic" misdescribes the rule's evidence, which is vendor and convention-owner advice (`claude-review-remove-outdated`, `aaif-remove-dead-instructions`, `aaif-remove-the-obvious`, `aaif-ask-if-it-changes-action`) plus a study's conclusion (`study-only-additional-instructions`). Fix: replace it with the reason those claims give: an instruction earns its place only if knowing it changes what the agent does; Anthropic and the convention's owner advise removing the rest, and Gloaguen et al. conclude that a file should hold only what the codebase does not. Record the revision and its claims for the lossless check.
- R1.3: `look-for.md`: two lines are wider than their rules, so a reviewer would report what the rule allows. (a) `should-ship-root-instruction-file`: "or one under a name that some agent used there does not read" also catches a root `AGENTS.md` in a repository where one agent, such as Gemini CLI with its default setting, reads another name. The rule and both bars accept `AGENTS.md` without that condition. Fix: "no instruction file at the root of a repository agents work in, or only one that is not `AGENTS.md` and whose name some agent used there does not read". (b) `should-state-out-of-scope`: "a restricted path that is not named or lacks the thing to change instead" drops the "where there is something" of the rule and both bars, so it catches a production config that has no alternative to edit. Fix: add "where there is one".
- R1.4: `intro.md`, first paragraph, and the `summary` in `artifact.json`: both give an import or a symbolic link as the only ways to share the text, and the intro adds "not by a second copy". `should-share-one-canonical-file` also accepts a setting that names the file and files generated from the one source, and a generated file is a second copy. The overview therefore excludes two ways the rule allows. Fix: in the intro, "are given the same text by a means they support, such as an import or a symbolic link, not by a second copy edited by hand"; in the summary, "sharing one text between agents, such as by import or symbolic link".
- R1.5: `rules.md`, `should-put-the-wrapper-beside-every-agents-md` (with its lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`, and its rationale): the condition "where a repository has a `CLAUDE.md`" is wider than the cited claims, and no reason to depart covers the difference. `claude-md-hides-agents-md` and `claude-reads-agents-md-by-default` hide an `AGENTS.md` only when a `CLAUDE.md` is in the working directory or above it. With a `CLAUDE.md` only in `packages/api/`, a session in `packages/web/` still reads `packages/web/AGENTS.md`, yet the rule asks for a wrapper there. Fix: keep the rule's simple form, which research.md supports, and add this case to the rationale as a reason to depart: an `AGENTS.md` that no session reads with a `CLAUDE.md` in its working directory or above it needs no wrapper.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none
