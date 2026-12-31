
This section is informative: it compares the ways the sources describe, as documented on 2026-12-31. Hosts change these often.

| Way | Documented for | Where it stops working |
|---|---|---|
| A directory several hosts read, such as `.agents/skills` | Codex, Copilot, Gemini CLI | A convention, not part of the specification; a host that does not read it needs another way |
| A host reading another host's directory, such as `.claude/skills` | Copilot, Grok Build | Only the hosts that chose to |
| A symbolic link to the skill folder | Claude Code, Codex | Windows clones where Git has links disabled |
| An import of the shared file | Claude Code, for its root instruction file | Hosts and kinds of content with no documented import |
| A copy or file generated per host | Tools such as Ruler and Rulesync | A copy is out of date until it is generated again |

