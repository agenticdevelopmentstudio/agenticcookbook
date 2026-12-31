# Research: agent-instruction-files

Researched 2026-12-31 against base commit ad709d0ab53d36b7d0890c6d35b4e236facd4865. The claims, their sources, quotes and scores are in `research.json`. This file states what the research found under each of the four questions and names the claim behind every finding.

## Best practices

- **Ship the file at the root: SHOULD, not MUST.** The AGENTS.md convention gives it as a how-to step (`agents-md-at-root`) and says there are no required fields (`agents-md-no-required-fields`). The largest study found no significant gain in task success (`study-no-significant-success-gain`), so no source requires the file (`must-ship-root-instruction-file-prior`). The rule holds when the wrapper sits in `.claude/`, provided the canonical `AGENTS.md` is at the root. A lone `.claude/CLAUDE.md` is documented only for Claude Code and Copilot CLI (`claude-project-file-locations`, `copilot-cli-reads-dot-claude`).
- **State the exact commands: SHOULD, not MUST.**
  - Anthropic puts the exact test, typecheck and lint commands first among what the file should hold (`claude-exact-commands`, `claude-what-to-hold`).
  - The convention lists build and test commands as a popular choice (`agents-md-popular-sections`).
  - A required environment variable appears in Anthropic's example (`claude-env-vars-example`).
  - No source requires any of this (`must-state-build-test-run-commands-prior`).
- **State conventions.** Supported at SHOULD (`claude-what-to-hold`, `copilot-standards-and-conventions`, `agents-md-popular-sections`).
- **Leave tool-enforced style to the tool.** New, at SHOULD. Rules a formatter or linter enforces stay out of the file (`vscode-omit-linter-rules`, `cursor-omit-style-guides`).
- **Do not describe the layout in general.** The rule is contradicted.
  - Anthropic lists the practice as old advice to drop (`claude-omit-architecture-and-layout`), and a study found repository overviews not helpful (`study-overviews-do-not-help`).
  - Anthropic's memory page and GitHub's generation prompt still ask for layout (`claude-memory-lists-layout`, `copilot-layout-in-generator-prompt`).
  - What the sources support at SHOULD is narrower: state only the layout facts the repository does not show by itself (`aaif-layout-only-when-not-obvious`). The old text is `should-describe-project-layout-prior`.
- **State what is off-limits.** Supported at SHOULD. Name the path and say what to change instead (`aaif-name-restricted-paths`, `claude-off-limits-example`, `ghblog-clear-boundaries`). The "ask first" tier rests on one source (`ghblog-three-tier-boundaries`).
- **Commit, security and deployment notes.** Supported at MAY; the convention says they belong in the file too (`agents-md-extra-notes`).
- **Nest a file in each package, with repo-wide guidance at the root.** All three nesting rules are supported at SHOULD (`agents-md-nested-per-package`, `claude-nested-one-per-package`, `aaif-nested-only-local-instructions`).
- **Be concise: SHOULD, not MUST.** GitHub and Anthropic recommend short files (`copilot-short-self-contained`, `claude-target-200-lines`). Neither requires it (`must-stay-concise-prior`).
- **Be specific and verifiable.** Supported at SHOULD (`claude-specific-verifiable`, `vscode-actionable-details`).
- **Delete what is obsolete or obvious.** Supported at SHOULD (`claude-review-remove-outdated`, `aaif-remove-dead-instructions`, `aaif-remove-the-obvious`).
- **Update the file when commands or structure change.** Supported at SHOULD (`vscode-maintain-with-code`, `aaif-change-with-repository`).
- **Keep credentials out.** New. The convention owner says the file should never contain credentials, secrets or private operational details (`aaif-no-credentials`). That supports SHOULD NOT; no source uses a stronger word. No source was found on one machine's paths.
- **Keep personal preferences out.** New, at SHOULD (`claude-personal-preferences-elsewhere`, `vscode-personal-preferences-elsewhere`).
- **Enforce hard limits elsewhere.** New, at SHOULD. The file is guidance and does not guarantee compliance. A limit that must hold belongs in a hook, a permission or another control (`claude-hard-limits-in-hooks`, `vscode-instructions-no-guarantee`).

## Known solutions

**Sharing one file between hosts.** `should-symlink-one-canonical-file` widens to one canonical file, normally `AGENTS.md`, reached by an import wrapper or a symlink. It stays at SHOULD. The old name no longer fits and is kept as an alias. The old text is `should-symlink-one-canonical-file-prior`.

| Way | What is documented | Where it breaks |
|---|---|---|
| Import wrapper: a `CLAUDE.md` holding `@AGENTS.md` | Anthropic documents it, with host-specific lines below the import (`claude-import-shares-agents-md`, `claude-specific-lines-below-import`). Copilot CLI and Gemini CLI also expand `@` references (`copilot-cli-imports`, `gemini-imports`). | Copilot CLI expands none in `GEMINI.md` (`copilot-cli-no-import-in-gemini-md`). The Cursor rules page says a referenced file is not inlined (`cursor-does-not-inline-references`). |
| Symlink | Anthropic accepts it when no host-specific content is needed (`claude-specific-lines-below-import`). The convention recommends it for old file names (`agents-md-symlink-for-old-names`). | Windows checkouts (below). Claude Code's edit tools refuse to write through it (`claude-edit-refuses-symlink`). Kimi Code's web backend ignored linked files until a fix (`kimi-symlinked-agents-md-bug`). |
| A setting that names the file | Codex has a fallback list and Gemini CLI has `context.fileName` (`codex-fallback-file-names`, `gemini-file-name-setting`). | Each host needs its own setting. |
| Generated copies | Ruler and agentscribe generate each host's file, and agentscribe has a CI check for drift (`ruler-generates-from-one-source`, `agentscribe-checks-drift`). sync-claude-md writes import wrappers (`sync-claude-md-writes-wrappers`). | Another tool to run. These are the tools' own descriptions and were not tested. |
| Two files kept by hand | Microsoft says to share a format where possible and keep separate copies consistent (`vscode-shared-format-where-possible`). | The convention owner warns against two sources that can quietly disagree (`aaif-avoid-two-sources`). |

- **Which one vendors prefer.** Anthropic prefers the import when anyone clones on Windows (`claude-windows-use-import`). This is a new rule at SHOULD. No other vendor read states a preference.
- **How a wrapper resolves.**
  - Claude Code resolves the path from the file that holds the import, so `@../AGENTS.md` works from `.claude/CLAUDE.md`, and follows at most four hops (`claude-import-path-and-depth`). Gemini CLI follows 5 levels by default (`gemini-import-depth`).
  - Claude Code loads the imported text together with the wrapper, so an import saves no context (`claude-import-loaded-in-full`).
  - Claude Code asks for approval when an import resolves outside the working directory (`claude-external-import-approval`).
- **A symlink cannot carry host-specific lines.** A wrapper can, below the import (`claude-specific-lines-below-import`). Shared guidance added to the wrapper reaches only the hosts that read it.

**What has been measured.**

- **Task success.** Gloaguen et al. found no significant change with four agents, for generated or developer-written files (`study-no-significant-success-gain`).
- **Cost.** The same study measured over 20% more inference cost (`study-cost-increase`). Lulla et al. measured lower runtime and fewer output tokens with Codex (`study-codex-faster-with-agents-md`). The direction of the effect is unsettled.
- **Content.** Gloaguen et al. conclude that a file should only add specific instructions the codebase lacks (`study-only-additional-instructions`). They suggest omitting generated files (`study-omit-generated-files`).
- **Length.** Two studies found no detectable effect of length on what they measured (`study-length-no-effect`, `factorial-study-size-null`). The case for short files therefore rests on vendor advice, not on data. The topic's rationale should not say that bloat has been shown to degrade task success.
- **Staleness.** A checker flagged stale code references in 23.0% of 356 repositories. The authors call the figure a feasibility signal (`study-stale-references`). They advise reviewing the files alongside refactors (`study-review-with-refactors`).
- **What teams write.** Test procedures, implementation details and architecture lead (`study-files-prioritise-tests`).

## Platform guidelines

| Host | Files it reads | Nested files |
|---|---|---|
| Claude Code | `CLAUDE.md` or `.claude/CLAUDE.md` (`claude-project-file-locations`). `AGENTS.md` only when there is no `CLAUDE.md` in or above the working directory (`claude-reads-agents-md-by-default`), from v2.1.277 (`claude-agents-md-version`) | Added together, root first (`claude-files-concatenated`) |
| Codex | One per directory: `AGENTS.override.md`, `AGENTS.md`, then fallback names (`codex-discovery-order`) | Added together; later, nearer text overrides (`codex-concatenates-root-down`) |
| Copilot on GitHub | `AGENTS.md` anywhere, or one root `CLAUDE.md` or `GEMINI.md` (`copilot-github-root-claude-md`) | The nearest takes precedence (`copilot-github-nearest-precedence`) |
| Copilot CLI | Also reads `.claude/CLAUDE.md` (`copilot-cli-reads-dot-claude`) | Combined, with no defined precedence (`copilot-cli-no-precedence`) |
| Gemini CLI | `GEMINI.md`, or the names set (`gemini-file-name-setting`) | Added together (`gemini-concatenates-files`) |
| Cursor, now documented under Grok Build | `AGENTS.md`; the terminal UI also reads `CLAUDE.md` (`grok-tui-reads-both-names`) | Combined; the more specific takes precedence (`cursor-nested-combined`) |
| Kimi Code | `.kimi-code/AGENTS.md`, then `AGENTS.md` (`kimi-loads-root-to-leaf`) | Added together, root first (`kimi-loads-root-to-leaf`) |

- **"Agents read the nearest file" is wrong as a general statement.** The rationale should be corrected, and codex-configuration is right for Codex. Most hosts read every file on the path and add them together. The convention's "closest wins" settles conflicts (`agents-md-closest-wins`). Microsoft says not to rely on a universal order (`vscode-no-universal-precedence`). The nesting rules still hold, because a nested file that repeats the root is then loaded twice.
- **Put a wrapper beside every `AGENTS.md`, or use none.** New, at SHOULD. Once a `CLAUDE.md` exists in or above the working directory, Claude Code by default reads the `CLAUDE.md` files only (`claude-md-hides-agents-md`). A nested `AGENTS.md` with no wrapper of its own then goes unread. Anthropic places the import in a `CLAUDE.md` next to the `AGENTS.md` (`claude-import-shares-agents-md`).
- **Do not let files contradict each other.** New, at SHOULD (`copilot-cli-no-precedence`, `claude-contradictions-arbitrary`, `vscode-no-universal-precedence`).
- **Check that each host loads the file.** New, at SHOULD. Claude Code and Codex each document a check (`claude-verify-loaded`, `codex-verify-setup`).
- **Size limits are a slot, `instruction-file-size-limit`.** The sources support having a limit and disagree on the figure:
  - Claude Code: under 200 lines advised (`claude-target-200-lines`); a file over 4 MiB is skipped (`claude-4-mib-skip`).
  - Codex: stops adding files at 32 KiB combined, by default (`codex-32-kib-limit`).
  - Kimi Code: warns above 32 KB combined (`kimi-32-kb-warning`).
  - Copilot: 2 pages in the generation prompt, about 1,000 lines for code review (`copilot-two-pages-in-prompt`, `copilot-review-1000-lines`).
  - Cursor: under 500 lines per rule (`cursor-500-lines`).
  - A team that uses Codex has one hard bound, the 32 KiB default. The rest is advice.
- **Windows and Git.**
  - With `core.symlinks` false, Git checks a link out as a small text file (`git-symlinks-false-plain-files`).
  - Git for Windows turns link support on by default only when it detects Developer Mode (`git-for-windows-symlinks-off`).
  - Windows gives the right to create links to administrators by default (`windows-symlink-right-admins`).
  - The clone then holds a one-line `CLAUDE.md` in place of the instructions (`claude-windows-symlink-text-file`).
- **Repositories someone else wrote.** Hosts differ. Claude Code asks before loading an external import (`claude-external-import-approval`). Kimi Code tells its model the file is reference data (`kimi-agents-md-is-reference-data`). Gemini CLI has a restricted mode for untrusted folders (`gemini-untrusted-folder`).
- Apple, Android, the web and databases have no bearing on this topic.

## The expert's view

- **What to do.**
  - Ask of each line whether knowing it would change what the agent does (`aaif-ask-if-it-changes-action`).
  - Put runnable commands early, with their flags (`ghblog-commands-early`).
  - Test nested files in every agent you rely on (`aaif-test-nested-behaviour`).
- **What to avoid.**
  - Do not ship a generated file unedited. New, at SHOULD NOT. A study and a practitioner advise against generated files (`study-omit-generated-files`, `humanlayer-avoid-auto-generating`). Anthropic offers generation as a start, after which the work is mostly removing lines (`claude-trim-generated-file`).
  - Do not treat an instruction file as harmless text. Review it as code. New, at SHOULD. A poisoned file can direct an agent to install packages or send credentials away (`csa-poisoned-file-can-act`, `csa-treat-files-as-code`), and a malicious dependency can write one at build time (`nvidia-trusted-context-attack`).
- **What people usually get wrong.**
  - Vague files (`ghblog-vague-files-fail`).
  - Files filled with content that does not apply to most tasks. A practitioner says this makes Claude ignore them (`humanlayer-irrelevant-content-ignored`), though no study read here confirms it. The same author reports a consensus of under 300 lines (`humanlayer-line-counts`).
  - Warnings that outlive the code they describe (`aaif-old-warning-worse-than-none`).
- **For host-neutral-agent-content.** Hosts disagree on whether an `@` reference in instruction text is expanded or left as written (`claude-import-path-and-depth`, `cursor-does-not-inline-references`). This topic makes no rule on it.
