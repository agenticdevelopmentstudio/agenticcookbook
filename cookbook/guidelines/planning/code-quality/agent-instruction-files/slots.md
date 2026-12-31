
- `instruction-file-size-limit`: the largest size the team accepts for its instruction files, named by `should-set-instruction-file-size-limit`; the team states it as a number of lines or a size in bytes, and says whether it applies to one file or to all the files an agent loads together. Its range ends where an agent the team uses stops loading the text, which for Codex is 32 KiB for the combined files unless its setting is changed; published advice for one file runs from under 200 lines to about 1,000. It has no default.

