# agent-instruction-files: research run

The research team could not run (`team_probe.py researchteam`: "myteams is not on PATH"), so one fresh Opus agent
ran the `research` prompt on 2026-12-31. It reported 116 claims (best-practices 35, known-solutions 25,
platform-guidelines 41, experts-view 15), 5 of them prior text, and verdicts on the 14 rules (9 supported,
5 contradicted), 1 slot and 10 new, no split. `check --research` passed once the topic left `research-exempt.json`.
The verdicts and claim ids are in `research/research.json`. What it told the author:

- "Agents read the nearest file" is wrong as a general statement: most hosts add the files together from the root down.
- Claude Code reads `AGENTS.md` itself (v2.1.277 and later) and by default stops once a `CLAUDE.md` sits in or above the working directory, so a root wrapper hides a nested `AGENTS.md` that has no wrapper of its own.
- Two studies measured no effect of file length; the case for short files rests on vendor advice.
- The credentials rule rests on one article by the convention's owner.
- Kimi's load order and size threshold come from its source code, not its documentation.
- Cursor's rules page redirected to the Grok Build documentation, and is cited from there.
- No source was found on archives flattening symlinks or on machine-specific paths in a shared file.
- No claim is `multi-independent`.
