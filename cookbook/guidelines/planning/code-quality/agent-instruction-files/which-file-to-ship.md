
This section is informative: it says what the two common file names are.

- **AGENTS.md** is the vendor-neutral, cross-tool convention. As of 2026 it is stewarded by the Agentic AI Foundation under the Linux Foundation and is read by many agent tools. It is plain Markdown with no required fields.
- **CLAUDE.md** is Claude Code's equivalent. Per Anthropic's documentation it is loaded into context automatically at the start of a session. Claude Code also reads `AGENTS.md` itself, from v2.1.277 and by default only when there is no `CLAUDE.md` in the working directory or above it.
- A lone `.claude/CLAUDE.md` is documented for Claude Code and Copilot CLI only. As a wrapper around an `AGENTS.md` at the root, it is no obstacle to other agents.

