---
id: 5aad79dd-4d0e-463e-8059-39da2fef63b3
title: "Agent instruction files (AGENTS.md / CLAUDE.md)"
type: guideline
version: 2.0.0
status: accepted
language: en
created: 2026-06-09
modified: 2026-11-19
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "The instruction file a repository ships for coding agents (AGENTS.md, CLAUDE.md): having one at the root, sharing one text between agents, such as by import or symbolic link, nested files per package, what the file holds (commands, conventions, limits) and leaves out (credentials, personal preferences, linter rules), its length, and keeping it true, reviewed and loaded. Applies when creating, sharing, trimming or reviewing an agent instruction file, or when changing the commands or structure it describes."
platforms: []
tags:
  - agents
  - documentation
  - ai-workflow
  - monorepo
depends-on: []
related:
  - e114c41c-d203-454c-bc7c-cc128f6ebadd
  - dccc22a6-94f3-4cfc-8b30-bae18c56f6f0
  - 049f1f69-2051-4070-9d55-842eb2116cf8
  - e8870c2b-ae55-4e48-a4e7-081d65f27418
  - 4f4ed7a2-a26f-40f2-b863-51715b5c470c
  - e858e124-8774-450f-ab7a-9b27a6965660
  - 775da457-30c7-47de-b179-0fae8a8b779d
references:
  - https://agents.md/
  - https://code.claude.com/docs/en/memory.md
  - https://code.claude.com/docs/en/best-practices.md
  - https://code.visualstudio.com/docs/agent-customization/custom-instructions
  - https://aaif.io/blog/writing-an-effective-agents-md
  - https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
  - https://code.claude.com/docs/en/large-codebases.md
  - https://docs.grok.com/build/agents-window/rules.md
  - https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions
  - https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference
  - https://learn.chatgpt.com/docs/agent-configuration/agents-md.md
  - https://geminicli.com/docs/cli/gemini-md.md
  - https://raw.githubusercontent.com/intellectronica/ruler/main/README.md
  - https://arxiv.org/html/2602.11988
  - https://arxiv.org/abs/2605.10039
  - https://arxiv.org/html/2601.20404
  - https://arxiv.org/html/2606.09090
  - https://arxiv.org/abs/2511.12884
  - https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions
  - https://docs.github.com/en/copilot/tutorials/customize-code-review
  - https://geminicli.com/docs/reference/memport.md
  - https://docs.grok.com/build/features/project-rules.md
  - https://raw.githubusercontent.com/MoonshotAI/kimi-code/main/packages/agent-core-v2/src/features/agentProfile/agent/context.ts
  - https://www.kimi.com/code/docs/en/kimi-code-cli/release-notes/changelog.html
  - https://raw.githubusercontent.com/MoonshotAI/kimi-code/main/packages/agent-core-v2/src/features/agentProfile/catalog/project-information.md
  - https://git-scm.com/docs/git-config
  - https://gitforwindows.org/symbolic-links
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/create-symbolic-links
  - https://geminicli.com/docs/cli/trusted-folders.md
  - https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/
  - https://www.humanlayer.dev/blog/writing-a-good-claude-md
  - https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/
  - https://developer.nvidia.com/blog/mitigating-indirect-agents-md-injection-attacks-in-agentic-environments/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - new-module
  - configuration
---

A repository that coding agents work in keeps one instruction file at its root, `AGENTS.md` or a name every agent used there reads, that gives the exact commands, conventions and limits an agent cannot work out from the code. Agents that look for another file name are given the same text by a means they support, such as an import or a symbolic link, not by a second copy edited by hand. This is the agent equivalent of a good onboarding README.

It covers the instruction file itself: which file, where it sits, what it holds and leaves out, how long it is, how one text reaches several agents, and how it is kept true. How skills, agent definitions and prompts are worded for any agent, and each agent tool's own paths, settings and load order, have their own guidelines, linked under References.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping every SHOULD and SHOULD NOT rule or recording why the repository departs from it, and treating a MAY rule as permission. No rule here is a MUST, because the sources recommend these practices and none requires them.

## Rules

### Which file, and how agents share it

- **should-ship-root-instruction-file**: A repository that coding agents work in SHOULD have an instruction file for them at its root: `AGENTS.md`, or another name, such as `CLAUDE.md`, when every agent used there reads that name. (claims: agents-md-at-root, agents-md-no-required-fields, codex-discovery-order, claude-project-file-locations, claude-reads-agents-md-by-default, copilot-github-root-claude-md)
- **should-share-one-canonical-file**: Where the agents used in a repository read different file names, the guidance they share SHOULD be kept in one canonical file, normally `AGENTS.md`, that each other agent reaches by a means it supports, such as an import line (`@AGENTS.md` in a `CLAUDE.md`), a symbolic link, a setting that names the file, or a tool that generates the other files from the one source. It is not kept in copies edited by hand. (claims: claude-import-shares-agents-md, claude-specific-lines-below-import, agents-md-symlink-for-old-names, aaif-avoid-two-sources, vscode-shared-format-where-possible, codex-fallback-file-names, gemini-file-name-setting, copilot-cli-imports, gemini-imports, ruler-generates-from-one-source, copilot-cli-no-import-in-gemini-md, cursor-does-not-inline-references)
- **should-import-instead-of-symlink-for-windows-clones**: Where anyone clones the repository on Windows, an import SHOULD be used instead of a symbolic link to give the canonical file to an agent that follows imports. (claims: claude-windows-use-import, claude-windows-symlink-text-file, git-symlinks-false-plain-files, git-for-windows-symlinks-off, windows-symlink-right-admins)
- **should-put-the-wrapper-beside-every-agents-md**: Where a repository has a `CLAUDE.md`, every `AGENTS.md` in it SHOULD have a `CLAUDE.md` beside it, or in `.claude/` for the one at the root, that brings it in by an import or a symbolic link. (claims: claude-md-hides-agents-md, claude-reads-agents-md-by-default, claude-import-shares-agents-md, claude-specific-lines-below-import, claude-project-file-locations)
- **should-verify-each-host-loads-the-file**: When an instruction file is set up, nested or shared between agents, each agent the repository relies on SHOULD be checked to load it, for example with `/context all` in Claude Code or by asking Codex to summarize its current instructions. (claims: claude-verify-loaded, codex-verify-setup, aaif-test-nested-behaviour)

### What the file holds

- **should-state-build-test-run-commands**: The instruction file SHOULD give the exact commands, with their flags, that the project has for building, testing, typechecking and linting it and for its common workflows, such as running it, and any setup those commands need, such as an environment variable. (claims: claude-exact-commands, claude-what-to-hold, agents-md-popular-sections, claude-env-vars-example, ghblog-commands-early)
- **should-state-conventions**: The instruction file SHOULD state the code style, naming, and project-specific patterns the agent is to follow, apart from what a formatter or linter enforces. (claims: claude-what-to-hold, copilot-standards-and-conventions, agents-md-popular-sections, vscode-omit-linter-rules)
- **should-describe-only-non-obvious-layout**: The instruction file SHOULD describe the project's layout only where the structure carries meaning that file and directory names do not reveal, and not as a copied directory listing. (claims: aaif-layout-only-when-not-obvious, claude-omit-architecture-and-layout, study-overviews-do-not-help)
- **should-state-out-of-scope**: The instruction file SHOULD state what is off-limits: files or directories not to edit, named by path and with what to change instead where there is something, commands not to run, and any "ask first" actions. (claims: ghblog-clear-boundaries, ghblog-three-tier-boundaries, aaif-name-restricted-paths, claude-off-limits-example)
- **may-include-commit-security-deploy-notes**: The instruction file MAY include commit/PR conventions, security gotchas, and deployment steps that a new teammate would be told, as long as they match the project. (claims: agents-md-extra-notes, aaif-change-with-repository)

### What stays out of the file

- **should-leave-tool-enforced-style-to-the-tool**: The instruction file SHOULD NOT repeat rules that a formatter or linter enforces for the project. (claims: vscode-omit-linter-rules, cursor-omit-style-guides)
- **should-not-hold-credentials**: An instruction file SHOULD NOT contain credentials, secrets or private operational details. (claim: aaif-no-credentials)
- **should-keep-personal-preferences-out**: An instruction file that a team shares SHOULD NOT hold one person's preferences, unless the team wants them too. (claims: claude-personal-preferences-elsewhere, vscode-personal-preferences-elsewhere)
- **should-enforce-hard-limits-outside-the-file**: A limit that has to hold whatever the agent decides SHOULD be enforced by a control outside the instruction file, such as a hook, a permission, a sandbox or managed policy, and not only stated in the file. (claims: claude-hard-limits-in-hooks, vscode-instructions-no-guarantee, csa-treat-files-as-code)

### Several files in one repository

- **should-nest-per-package-files**: In a multi-package repo, each package that has instructions of its own SHOULD have a scoped instruction file inside it. (claims: agents-md-nested-per-package, claude-nested-one-per-package, aaif-nested-only-local-instructions, agents-md-closest-wins, copilot-github-nearest-precedence, cursor-nested-combined)
- **should-keep-only-differences-in-nested-files**: In a repository with nested instruction files the root file SHOULD hold the repo-wide guidance and nested files only what differs for their own package or directory to avoid duplication. (claims: claude-nested-one-per-package, aaif-nested-only-local-instructions, claude-files-concatenated, codex-concatenates-root-down, gemini-concatenates-files, cursor-nested-combined, kimi-loads-root-to-leaf)
- **should-not-contradict-across-instruction-files**: Instruction files that an agent can load together SHOULD NOT contradict each other. (claims: copilot-cli-no-precedence, vscode-no-universal-precedence, claude-contradictions-arbitrary)

### How the file is written

- **should-be-specific-and-verifiable**: Every instruction SHOULD be specific and verifiable (a command, a path, a named rule) rather than vague aspiration ("write clean code"). (claims: claude-specific-verifiable, vscode-actionable-details, ghblog-vague-files-fail)
- **should-stay-concise**: The instruction file SHOULD stay concise, written as short, self-contained statements. (claims: copilot-short-self-contained, claude-target-200-lines)
- **should-set-instruction-file-size-limit**: Instruction files SHOULD stay within the team's `instruction-file-size-limit`. (claims: claude-target-200-lines, codex-32-kib-limit, kimi-32-kb-warning, copilot-review-1000-lines, copilot-two-pages-in-prompt, cursor-500-lines, claude-4-mib-skip, humanlayer-line-counts)

### How the file is kept true and safe

- **should-delete-obsolete-instructions**: The team SHOULD delete instructions that are obsolete, obvious from the repository, contradicted by the code, or without effect on what the agent does, or correct the ones that are still needed. (claims: claude-review-remove-outdated, aaif-remove-dead-instructions, aaif-remove-the-obvious, aaif-ask-if-it-changes-action, study-only-additional-instructions, study-stale-references, aaif-change-with-repository)
- **should-review-on-structure-change**: The instruction file SHOULD be reviewed as code that rots whenever build/test commands, project structure or dependencies change, along with that change, and updated where it no longer matches. (claims: vscode-maintain-with-code, aaif-change-with-repository, study-review-with-refactors, study-stale-references, aaif-old-warning-worse-than-none)
- **should-review-instruction-files-as-code**: An instruction file SHOULD be reviewed as code is: a code owner reviews each change, the change is scanned for hidden Unicode characters, and a file from an untrusted source is reviewed before an agent runs with it. (claims: csa-treat-files-as-code, csa-poisoned-file-can-act, nvidia-trusted-context-attack, claude-external-import-approval, kimi-agents-md-is-reference-data, gemini-untrusted-folder)
- **should-not-ship-a-generated-file-unedited**: An instruction file that a model drafted SHOULD NOT be shipped until it has been edited down to what the repository does not already say. (claims: study-omit-generated-files, humanlayer-avoid-auto-generating, claude-trim-generated-file, study-only-additional-instructions)

## Slots

- `instruction-file-size-limit`: the largest size the team accepts for its instruction files, named by `should-set-instruction-file-size-limit`; the team states it as a number of lines or a size in bytes, and says whether it applies to one file or to all the files an agent loads together. Its range ends where an agent the team uses stops loading the text, which for Codex is 32 KiB for the combined files unless its setting is changed; published advice for one file runs from under 200 lines to about 1,000. It has no default.

## Which file to ship

This section is informative: it says what the two common file names are.

- **AGENTS.md** is the vendor-neutral, cross-tool convention. As of 2026 it is stewarded by the Agentic AI Foundation under the Linux Foundation and is read by many agent tools. It is plain Markdown with no required fields.
- **CLAUDE.md** is Claude Code's equivalent. Per Anthropic's documentation it is loaded into context automatically at the start of a session. Claude Code also reads `AGENTS.md` itself, from v2.1.277 and by default only when there is no `CLAUDE.md` in the working directory or above it.
- A lone `.claude/CLAUDE.md` is documented for Claude Code and Copilot CLI only. As a wrapper around an `AGENTS.md` at the root, it is no obstacle to other agents.

## Sharing one file between agents

This section is informative: it compares the ways an agent that reads another file name can be given the canonical file.

| Way | What it offers | Where it breaks |
|---|---|---|
| Import wrapper: a `CLAUDE.md` holding `@AGENTS.md` | Documented by Anthropic. Lines for that one agent can stand below the import. Copilot CLI and Gemini CLI also expand `@` references. | Copilot CLI expands none in `GEMINI.md`, and the Cursor rules page says a referenced file is not inlined. |
| Symbolic link | Accepted by Anthropic where no lines for one agent are needed, and recommended by the AGENTS.md convention for old file names. | On Windows, Git can check the link out as a one-line text file. Claude Code's edit tools refuse to write through it and point to the link's target. |
| A setting that names the file | Codex has a list of fallback names, and Gemini CLI has `context.fileName`. | Each agent needs its own setting. |
| Files generated from one source | Ruler applies one directory of instructions to the files of the agents it supports. | One more tool to run. |

Guidance for every agent that is added to a wrapper, below its import, reaches only the agents that read the wrapper. Claude Code resolves the import path from the file that holds it, and loads the imported text along with the wrapper, so an import saves no context.

## Examples

This section is informative; the files illustrate the rules and are not required forms.

A root `AGENTS.md`:

```markdown
## Commands

- Build: `npm run build`
- Test one file: `npm test -- path/to/file.test.ts`
- Integration tests need `DATABASE_URL` set; see `.env.example`

## Limits

- Never edit files under `packages/*/generated/`. Run `npm run codegen` in the package instead.
- Ask first before adding a dependency.
```

A wrapper at `.claude/CLAUDE.md` for the same repository:

```markdown
@../AGENTS.md
```

A wrapper beside a nested file, at `packages/api/CLAUDE.md`:

```markdown
@AGENTS.md
```

| Instruction | Reading |
|---|---|
| "Run `npm test` before committing", not "Test your changes" | The reader can check whether it was done |
| "Format with two-space indentation", where the formatter does it | The tool already enforces it, so the line adds nothing |
| A copied tree of `src/` | The agent reads the names itself |
| "`lib/` is vendored; its patches live in `patches/`" | The names alone do not say so |

## What a reviewer looks for

Review the instruction files themselves, every change to them, and any change to the commands, structure or dependencies they describe.

- `should-ship-root-instruction-file`: no instruction file at the root of a repository agents work in, or only one that is not `AGENTS.md` and whose name some agent used there does not read.
- `should-share-one-canonical-file`: shared guidance in two files that are each edited by hand, or an agent that has no means it supports of reaching the canonical file, such as one given an import line it does not expand.
- `should-import-instead-of-symlink-for-windows-clones`: a symbolic link that gives the canonical file to an agent that follows imports, in a repository someone clones on Windows.
- `should-put-the-wrapper-beside-every-agents-md`: an `AGENTS.md` with no `CLAUDE.md` beside it, or in `.claude/` for the one at the root, that brings it in by an import or a symbolic link, in a repository that has a `CLAUDE.md` anywhere.
- `should-verify-each-host-loads-the-file`: an instruction file that is newly set up, nested or shared, with no sign that each agent the repository relies on was seen to load it.
- `should-state-build-test-run-commands`: a build, test, typecheck, lint or common workflow command, or the setup it needs, that is missing from the file, or prose or a bare tool name standing in for it.
- `should-state-conventions`: a code style, naming or project-specific pattern that the agent is to follow, enforced by no formatter or linter, and that the file does not state.
- `should-describe-only-non-obvious-layout`: a directory listing copied into the file, or a description of the layout that repeats what the names already say.
- `should-state-out-of-scope`: a file or directory not to edit, a command not to run or an "ask first" action that the file leaves out, or a restricted path that is not named, or that lacks the thing to change instead where there is one.
- `may-include-commit-security-deploy-notes`: commit/PR conventions, security gotchas or deployment steps, when present, that a new teammate would not need to be told or that are not kept accurate for the project; the absence of such notes is not a finding.
- `should-leave-tool-enforced-style-to-the-tool`: an instruction that restates a rule the project's formatter or linter enforces.
- `should-not-hold-credentials`: a credential, a secret or a private operational detail in an instruction file.
- `should-keep-personal-preferences-out`: one person's preference in a shared instruction file, with nothing to show that the team wants it.
- `should-enforce-hard-limits-outside-the-file`: a limit that has to hold whatever the agent decides and that only the instruction file states.
- `should-nest-per-package-files`: in a multi-package repo, a package with instructions of its own and no scoped instruction file inside it.
- `should-keep-only-differences-in-nested-files`: repo-wide guidance that is not held in the root file, or nested files that repeat root guidance per package instead of holding only what differs for their own package or directory.
- `should-not-contradict-across-instruction-files`: an instruction that contradicts one in another instruction file the same agent can load with it, such as the root file.
- `should-be-specific-and-verifiable`: vague aspirations ("write clean code") where a command, path or named rule belongs.
- `should-stay-concise`: long passages, or instructions that make sense only when read with others.
- `should-set-instruction-file-size-limit`: a team that has set no `instruction-file-size-limit`, or instruction files that exceed it.
- `should-delete-obsolete-instructions`: instructions that are obsolete, obvious from the repository, contradicted by the code, or that would not change what the agent does.
- `should-review-on-structure-change`: a change to the build or test commands, the project's structure or its dependencies that leaves the instruction file unchanged, or only partly updated, where it no longer matches, because a statement in it is now wrong or something is now missing, or that shows no sign the file was reviewed.
- `should-review-instruction-files-as-code`: a change to an instruction file that no code owner reviews or that is not scanned for hidden Unicode characters, or an agent run with an unreviewed file from an untrusted source.
- `should-not-ship-a-generated-file-unedited`: a model's draft of an instruction file, such as the output of Claude Code's `/init`, that still restates what the repository says.

## A complete review must establish

- `should-ship-root-instruction-file`: whether the repository root holds an instruction file, either `AGENTS.md` or one under a name that every agent used there reads
- `should-share-one-canonical-file`: whether the guidance shared by agents that read different file names is in one canonical file, which each other agent reaches by a means it supports, and not in copies edited by hand
- `should-import-instead-of-symlink-for-windows-clones`: whether, in a repository someone clones on Windows, an import is used instead of a symbolic link to give the canonical file to every agent that follows imports
- `should-put-the-wrapper-beside-every-agents-md`: whether, in a repository that has a `CLAUDE.md`, every `AGENTS.md` has a `CLAUDE.md` beside it, or in `.claude/` for the one at the root, that brings it in by an import or a symbolic link
- `should-verify-each-host-loads-the-file`: whether each agent the repository relies on was checked to load every instruction file that the change sets up, nests or shares
- `should-state-build-test-run-commands`: whether the file gives the exact commands, with their flags, that the project has for building, testing, typechecking and linting it and for its common workflows, such as running it, and any setup those commands need, such as an environment variable
- `should-state-conventions`: whether the file states the code style, naming and project-specific patterns that the agent is to follow and no formatter or linter enforces
- `should-describe-only-non-obvious-layout`: whether everything the file says about the layout is a meaning that file and directory names do not reveal, with no copied directory listing
- `should-state-out-of-scope`: whether the file states what is off-limits: files or directories not to edit, by path and with what to change instead where there is something, commands not to run, and any "ask first" actions
- `may-include-commit-security-deploy-notes`: whether any commit/PR conventions, security gotchas and deployment steps or notes the file carries are ones a new teammate would be told and are correct for the project
- `should-leave-tool-enforced-style-to-the-tool`: whether any instruction repeats a rule that a formatter or linter enforces for the project
- `should-not-hold-credentials`: whether any instruction file contains credentials, secrets or private operational details
- `should-keep-personal-preferences-out`: whether a shared instruction file holds one person's preferences that the team does not also want
- `should-enforce-hard-limits-outside-the-file`: whether every limit that has to hold whatever the agent decides is enforced by a control outside the instruction file
- `should-nest-per-package-files`: whether each package of a multi-package repo that has instructions of its own has a scoped instruction file inside it
- `should-keep-only-differences-in-nested-files`: whether the root file holds the repo-wide guidance, and nested files hold only what differs for their own package or directory, repeating none of the root file's guidance
- `should-not-contradict-across-instruction-files`: whether any two instruction files that an agent can load together contradict each other
- `should-be-specific-and-verifiable`: whether every instruction is specific and verifiable
- `should-stay-concise`: whether the file is concise, written as short, self-contained statements
- `should-set-instruction-file-size-limit`: whether the team has set `instruction-file-size-limit` and the instruction files stay within it
- `should-delete-obsolete-instructions`: whether the file still holds instructions that are obsolete, obvious from the repository, contradicted by the code, or that would not change what the agent does
- `should-review-on-structure-change`: whether the instruction file was reviewed along with each change to the build or test commands, the project's structure or its dependencies, and updated where it no longer matched
- `should-review-instruction-files-as-code`: whether a code owner reviews each change to an instruction file, the change is scanned for hidden Unicode characters, and a file from an untrusted source is reviewed before an agent runs with it
- `should-not-ship-a-generated-file-unedited`: whether every instruction file that a model drafted was edited down to what the repository does not already say

## A build must establish

- `should-ship-root-instruction-file`: the repository root holds an instruction file, either `AGENTS.md` or one under a name that every agent used there reads, or the repo says why not
- `should-share-one-canonical-file`: the guidance shared by agents that read different file names is in one canonical file, which each other agent reaches by a means it supports, and not in copies edited by hand, or the repo says why not
- `should-import-instead-of-symlink-for-windows-clones`: in a repository someone clones on Windows, an import is used instead of a symbolic link to give the canonical file to every agent that follows imports, or the repo says why not
- `should-put-the-wrapper-beside-every-agents-md`: in a repository that has a `CLAUDE.md`, every `AGENTS.md` has a `CLAUDE.md` beside it, or in `.claude/` for the one at the root, that brings it in by an import or a symbolic link, or the repo says why not
- `should-verify-each-host-loads-the-file`: each agent the repository relies on was checked to load every instruction file that was set up, nested or shared, or the repo says why not
- `should-state-build-test-run-commands`: the file gives the exact commands, with their flags, that the project has for building, testing, typechecking and linting it and for its common workflows, such as running it, and any setup those commands need, such as an environment variable, or the repo says why not
- `should-state-conventions`: the file states the code style, naming and project-specific patterns that the agent is to follow and no formatter or linter enforces, or the repo says why not
- `should-describe-only-non-obvious-layout`: everything the file says about the layout is a meaning that file and directory names do not reveal, with no copied directory listing, or the repo says why not
- `should-state-out-of-scope`: the file lists what is off-limits: files or directories not to edit, by path and with what to change instead where there is something, commands not to run, and any "ask first" actions, or the repo says why not
- `may-include-commit-security-deploy-notes`: any commit/PR conventions, security gotchas and deployment steps or notes in the file are ones a new teammate would be told and match the project
- `should-leave-tool-enforced-style-to-the-tool`: no instruction repeats a rule that a formatter or linter enforces for the project, or the repo says why not
- `should-not-hold-credentials`: no instruction file contains credentials, secrets or private operational details, or the repo says why not
- `should-keep-personal-preferences-out`: no shared instruction file holds one person's preferences that the team does not also want, or the repo says why not
- `should-enforce-hard-limits-outside-the-file`: every limit that has to hold whatever the agent decides is enforced by a control outside the instruction file, or the repo says why not
- `should-nest-per-package-files`: each package of a multi-package repo that has instructions of its own has a scoped instruction file inside it, or the repo says why not
- `should-keep-only-differences-in-nested-files`: the root file holds the repo-wide guidance, and each nested file holds only what differs for its own package or directory and repeats none of the root file's guidance, or the repo says why not
- `should-not-contradict-across-instruction-files`: no two instruction files that an agent can load together contradict each other, or the repo says why not
- `should-be-specific-and-verifiable`: every instruction is specific and verifiable, as one that names a command, a path or a rule is, or the repo says why not
- `should-stay-concise`: the file is concise, written as short, self-contained statements, or the repo says why not
- `should-set-instruction-file-size-limit`: `instruction-file-size-limit` has a value set by the team, and the instruction files stay within it, or the repo says why not
- `should-delete-obsolete-instructions`: no instruction is obsolete, obvious from the repository, contradicted by the code, or without effect on what the agent does, or the repo says why not
- `should-review-on-structure-change`: the instruction file was reviewed along with each change to the build or test commands, the project's structure or its dependencies, and matches them now, or the repo says why not
- `should-review-instruction-files-as-code`: a code owner reviews each change to an instruction file, the change is scanned for hidden Unicode characters, and a file from an untrusted source is reviewed before an agent runs with it, or the repo says why not
- `should-not-ship-a-generated-file-unedited`: every instruction file that a model drafted was edited down to what the repository does not already say, or the repo says why not

## Rationale

This section is informative: it gives the evidence behind the rules, its limits and the conditions under which departing from a rule makes sense.

- **A file at the root.** The AGENTS.md convention gives this as a step and has no required fields. Gloaguen et al. found no significant change in task success from instruction files, with an inference cost over 20% higher, while Lulla et al. found lower runtime and fewer output tokens with Codex. The benefit is therefore not settled, and a repository whose agents need nothing beyond the code has a reason to go without. One used only with agents that read `.claude/CLAUDE.md` has a reason to keep its file there.
- **One canonical file.** The convention's owner warns against two sources that can quietly disagree: two maintained copies drift, while an import or a symlink keeps one source. Microsoft accepts separate copies where no shared format is possible, if they are kept consistent; that is the reason to depart.
- **Imports on Windows.** Git writes a symbolic link as a small text file unless `core.symlinks` is on, so the clone holds one line in place of the instructions. Anthropic is the only vendor read that states a preference. A team whose Windows machines all have links turned on has a reason to depart.
- **A wrapper beside every `AGENTS.md`.** Once a `CLAUDE.md` sits in the working directory or above it, Claude Code by default reads the `CLAUDE.md` files only, so an `AGENTS.md` without a wrapper goes unread. An `AGENTS.md` that no session reads with a `CLAUDE.md` in its working directory or above it is read without a wrapper, which is a reason to depart, and so is a repository where Claude Code is not used, or is set to read both.
- **Checking that the file loads.** Agents find and combine files in different ways, and their documentation changes often. An agent that offers no way to see what it loaded is a reason to depart.
- **Commands and conventions.** Anthropic lists the exact test, typecheck and lint commands among what an agent cannot work out from the code, and the convention lists build and test commands as a popular choice, not a requirement. A command the repository already makes plain is a reason to depart, and so is a convention every file in it shows.
- **Layout.** Anthropic's best-practices page calls describing the layout old advice to drop, and Gloaguen et al. found repository overviews not helpful. Anthropic's memory page and GitHub's prompt for generating instructions still ask for the layout, so the rule keeps the part that the names do not show. A repository with no other description of its structure has a reason to depart.
- **Limits.** A warning not to edit generated files helps only if the agent can tell which they are, hence the path. The "ask first" tier rests on one analysis of public files. A repository with nothing off-limits has nothing to state.
- **What stays out.** A rule the linter enforces costs context and adds nothing; one the agent keeps breaking before the linter runs is a reason to depart. The advice on credentials rests on one article by the convention's owner, and an operational detail that agents need and the team accepts sharing is a reason to depart. A shared file reaches everyone who clones the repository, so one person's preferences reach them too, and a repository with one user has a reason to depart.
- **Hard limits.** An instruction file is context for the model and does not guarantee compliance. A limit for which no control exists can only be stated, which is a reason to depart.
- **Nested files.** Most agents do not read only the **nearest** file up the directory tree. Claude Code, Codex, Gemini CLI, Cursor and Kimi Code add the files together, and Claude Code, Codex and Kimi Code do so from the root down, so a nested file that repeats the root is loaded twice. Where the files conflict, the closest one takes precedence over the root file in Codex, in Cursor and in Copilot on GitHub, and the convention says the same; the sources do not show this for the other agents. A team whose agent reads only the nearest file has a reason to repeat what it needs there, and a small package can be covered by a line in the root file.
- **Contradictions.** Claude may pick either of two contradictory instructions, Copilot CLI defines no general order, and Microsoft warns against relying on one. A root instruction that names the part it applies to leaves a nested file free to say something else without a contradiction. A team whose agents all document that the nearer file wins has a reason to depart.
- **Specific instructions.** GitHub's analysis of public files says most fail because they are too vague. Guidance that is a matter of judgment, with no command or path to name, is a reason to depart.
- **Length.** The case for a short file rests on vendor advice. Anthropic says that longer files reduce adherence, GitHub that responses may get worse beyond about 1,000 lines in code review, and Kimi Code that large files may impact performance. No study read here has shown such an effect: two found no detectable effect of length on what they measured. One practitioner says that content which does not apply to most tasks makes Claude more likely to ignore the file's instructions. The vendors' figures disagree and count different things, which is why the limit is the team's to set. A statement that needs its context to be understood, or a file that no agent in use cuts off and that is worth its length, is a reason to depart.
- **Deleting instructions.** An instruction earns its place only if knowing it changes what the agent does. Anthropic advises removing outdated instructions, the convention's owner advises removing those that no longer affect decisions or are obvious from the repository, and Gloaguen et al. conclude that a file should hold only what the codebase does not. A checker flagged stale code references in 23.0% of 356 repositories, which its authors treat as a sign of the problem and not a precise rate. An obvious instruction that agents still get wrong has a reason to stay.
- **Reviewing the file with the code.** The file is code that rots: an old warning about a path that has moved is worse than none. A change that touches nothing the file mentions is a reason to skip the review.
- **Instruction files as code.** A poisoned file can direct an agent to install packages or send credentials away, and a malicious dependency can write one at build time. Agent tools differ in how far they protect against this: Claude Code asks before it loads an import from outside the working directory, and Gemini CLI has a restricted mode for untrusted folders. A repository with one maintainer has no second person to review, which is a reason to depart.
- **Generated drafts.** Gloaguen et al. suggest omitting generated files, and Anthropic offers `/init` as a start, after which the work is mostly removing lines. A repository with little written about it, where the draft is the only description, is a reason to depart.

## References

Every reference below is informative.

### Related guidelines

- [adc.principle.explicit-over-implicit](cookbook:e114c41c-d203-454c-bc7c-cc128f6ebadd) for stating what a reader would otherwise have to guess.
- [adc.guideline.implementing.skills-and-agents.host-neutral-agent-content](cookbook:049f1f69-2051-4070-9d55-842eb2116cf8) for how skills, agents and prompts are worded for any agent tool.
- [adc.guideline.implementing.skills-and-agents.authoring-skills-and-rules](cookbook:dccc22a6-94f3-4cfc-8b30-bae18c56f6f0) for writing skills and rule files.
- [adc.guideline.implementing.skills-and-agents.codex-configuration](cookbook:e8870c2b-ae55-4e48-a4e7-081d65f27418), [adc.guideline.implementing.skills-and-agents.copilot-configuration](cookbook:4f4ed7a2-a26f-40f2-b863-51715b5c470c) and [adc.guideline.implementing.skills-and-agents.kimi-configuration](cookbook:e858e124-8774-450f-ab7a-9b27a6965660) for each tool's own paths, settings and load order.
- [adc.guideline.implementing.code-quality.linting](cookbook:775da457-30c7-47de-b179-0fae8a8b779d) for setting up linters.

### Sources

- Agentic AI Foundation (Linux Foundation): [AGENTS.md](https://agents.md/); [Writing an effective AGENTS.md](https://aaif.io/blog/writing-an-effective-agents-md)
- Anthropic (Claude Code Docs): [How Claude remembers your project](https://code.claude.com/docs/en/memory.md); [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices.md); [Monorepos and large repos](https://code.claude.com/docs/en/large-codebases.md)
- Microsoft (Visual Studio Code documentation): [Custom instructions in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions); [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- GitHub Docs: [Adding repository custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions); [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions); [Adding custom instructions for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions); [Using custom instructions to unlock the power of Copilot code review](https://docs.github.com/en/copilot/tutorials/customize-code-review)
- Grok Build documentation (formerly the Cursor docs): [Rules (Agents Window; the page cursor.com/docs/rules.md redirects to)](https://docs.grok.com/build/agents-window/rules.md); [AGENTS.md (Terminal UI)](https://docs.grok.com/build/features/project-rules.md)
- OpenAI (Codex documentation): [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md.md)
- Google (Gemini CLI documentation): [Provide context with GEMINI.md files](https://geminicli.com/docs/cli/gemini-md.md); [Memory Import Processor](https://geminicli.com/docs/reference/memport.md); [Trusted Folders](https://geminicli.com/docs/cli/trusted-folders.md)
- GitHub repository intellectronica/ruler: [Ruler: Centralise Your AI Coding Assistant Instructions (README)](https://raw.githubusercontent.com/intellectronica/ruler/main/README.md)
- arXiv: [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? (v3)](https://arxiv.org/html/2602.11988); [Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](https://arxiv.org/abs/2605.10039); [Context Rot in AI-Assisted Software Development: Repurposing Documentation Consistency for AI Configuration Artifacts](https://arxiv.org/html/2606.09090); [Agent READMEs: An Empirical Study of Context Files for Agentic Coding (v2)](https://arxiv.org/abs/2511.12884)
- arXiv (JAWs 2026): [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents (v2)](https://arxiv.org/html/2601.20404)
- Moonshot AI (kimi-code source repository): [kimi-code: agentProfile/agent/context.ts](https://raw.githubusercontent.com/MoonshotAI/kimi-code/main/packages/agent-core-v2/src/features/agentProfile/agent/context.ts); [kimi-code: agentProfile/catalog/project-information.md](https://raw.githubusercontent.com/MoonshotAI/kimi-code/main/packages/agent-core-v2/src/features/agentProfile/catalog/project-information.md)
- Moonshot AI (Kimi Code documentation): [Kimi Code CLI changelog](https://www.kimi.com/code/docs/en/kimi-code-cli/release-notes/changelog.html)
- Git project: [git-config: core.symlinks](https://git-scm.com/docs/git-config)
- Git for Windows project: [Git for Windows vs symbolic links](https://gitforwindows.org/symbolic-links)
- Microsoft Learn: [Create symbolic links (security policy setting)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/create-symbolic-links)
- GitHub Blog: [How to write a great agents.md: Lessons from over 2,500 repositories](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/)
- HumanLayer Blog: [Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md)
- Cloud Security Alliance: [Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents](https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/)
- NVIDIA Technical Blog: [Mitigating Indirect AGENTS.md Injection Attacks in Agentic Environments](https://developer.nvidia.com/blog/mitigating-indirect-agents-md-injection-attacks-in-agentic-environments/)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 2.0.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.1 | 2026-06-10 | Mike Fullerton | Add recovered Tier-1 research sources (adversarially-audited) |
| 1.0.0 | 2026-06-09 | Mike Fullerton | Initial creation |
