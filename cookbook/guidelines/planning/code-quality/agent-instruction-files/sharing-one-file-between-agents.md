
This section is informative: it compares the ways an agent that reads another file name can be given the canonical file.

| Way | What it offers | Where it breaks |
|---|---|---|
| Import wrapper: a `CLAUDE.md` holding `@AGENTS.md` | Documented by Anthropic. Lines for that one agent can stand below the import. Copilot CLI and Gemini CLI also expand `@` references. | Copilot CLI expands none in `GEMINI.md`, and the Cursor rules page says a referenced file is not inlined. |
| Symbolic link | Accepted by Anthropic where no lines for one agent are needed, and recommended by the AGENTS.md convention for old file names. | On Windows, Git can check the link out as a one-line text file. Claude Code's edit tools refuse to write through it and point to the link's target. |
| A setting that names the file | Codex has a list of fallback names, and Gemini CLI has `context.fileName`. | Each agent needs its own setting. |
| Files generated from one source | Ruler applies one directory of instructions to the files of the agents it supports. | One more tool to run. |

Guidance for every agent that is added to a wrapper, below its import, reaches only the agents that read the wrapper. Claude Code resolves the import path from the file that holds it, and loads the imported text along with the wrapper, so an import saves no context.

