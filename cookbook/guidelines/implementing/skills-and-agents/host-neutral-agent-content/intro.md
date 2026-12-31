
# Host-neutral agent content

Content that several hosts load is written once, for any of them: it describes the action it wants, not a host's built-in tool for it. What differs by host is kept beside the shared text, except a condition, fallback or constraint, which stays in it. A run in each supported host shows that the content works there.

It covers skills, instructions and other text written for agents that more than one host can load: its wording, its one shared body and the additions for each host, the ways to share it, the frontmatter and paths of a shared skill, and how it is checked. A host is an agent tool or product that loads the content, such as Claude Code, Codex or VS Code. Shared content is content meant for more than one host, and a shared skill is a skill meant for more than one. The root instruction file, each host's own files, keys and fields, general skill authoring, and installing into a user's directories each have their own guideline, linked under References.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping the MUST rule, keeping every SHOULD and SHOULD NOT rule or recording why the content departs from it, and treating a MAY rule as permission.

