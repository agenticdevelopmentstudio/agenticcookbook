
# Agent instruction files (AGENTS.md / CLAUDE.md)

A repository that coding agents work in keeps one instruction file at its root, `AGENTS.md` or a name every agent used there reads, that gives the exact commands, conventions and limits an agent cannot work out from the code. Agents that look for another file name are given the same text by a means they support, such as an import or a symbolic link, not by a second copy edited by hand. This is the agent equivalent of a good onboarding README.

It covers the instruction file itself: which file, where it sits, what it holds and leaves out, how long it is, how one text reaches several agents, and how it is kept true. How skills, agent definitions and prompts are worded for any agent, and each agent tool's own paths, settings and load order, have their own guidelines, linked under References.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping every SHOULD and SHOULD NOT rule or recording why the repository departs from it, and treating a MAY rule as permission. No rule here is a MUST, because the sources recommend these practices and none requires them.

