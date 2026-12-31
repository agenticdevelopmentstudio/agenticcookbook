# Routing: host-neutral-agent-content

The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **should-choose-a-host-sharing-mechanism** (slot `host-sharing-mechanism`): declare `host-sharing-mechanism` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The Agent Skills client guide calls .agents/skills/ a widely adopted convention for sharing skills across clients, which the specification does not mandate. (agentskills.io; claim `agents-skills-directory-is-a-convention`)
  - from: Codex scans .agents/skills in every directory from the working directory up to the repository root. (OpenAI documentation (learn.chatgpt.com); claim `codex-scans-agents-skills`)
  - from: GitHub documents .github/skills, .claude/skills or .agents/skills as the project skill directories for Copilot. (GitHub Docs; claim `copilot-skill-directories`)
  - from: Gemini CLI documents .agents/skills/ as an alias that stays compatible across different AI tools. (Gemini CLI documentation; claim `gemini-agents-skills-alias`)
  - from: Grok Build also loads skills from the .claude/skills and .codex/skills directories, in the project and in the home folder. (docs.grok.com; claim `grok-build-loads-claude-and-codex-directories`)
  - from: Claude Code accepts a symlink to a directory elsewhere on disk as a skill folder in its enterprise, personal and project locations. (Claude Code Docs; claim `claude-follows-symlinked-skill-folders`)
  - from: Codex supports symlinked skill folders and follows the link target. (OpenAI documentation (learn.chatgpt.com); claim `codex-follows-symlinked-skill-folders`)
  - from: Ruler keeps one source of truth for agent instructions and distributes it to each tool's configuration files. (intellectronica/ruler repository on GitHub; claim `ruler-one-source-many-hosts`)
  - from: Rulesync generates configuration files for various AI development tools from unified rule files. (dyoshikawa/rulesync repository on GitHub; claim `rulesync-generates-per-tool-files`)
  - from: VS Code's documentation says skills are portable across skills-compatible agents, but supported locations and optional features vary by agent. (Visual Studio Code documentation; claim `vscode-portable-but-features-vary`)
- **should-name-the-supported-hosts** (slot `supported-hosts`): declare `supported-hosts` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The wshobson/agents guide names the seven coding tools that its content supports. (wshobson/agents repository on GitHub; claim `wshobson-names-supported-hosts`)
  - from: The specification's compatibility field can indicate the intended product, required system packages and network access needs. (agentskills.io; claim `spec-compatibility-names-intended-product`)
  - from: Anthropic tells authors to test a skill with every model they plan to use it with, because its effectiveness depends on the underlying model. (Claude Platform Docs; claim `anthropic-test-with-every-model-planned`)
  - from: The SkillsBench authors conclude that skills should be evaluated under multiple harnesses, because some harnesses reliably retrieve and use skills while others acknowledge the content without invoking it. (arXiv; claim `skills-need-evaluation-under-several-harnesses`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
