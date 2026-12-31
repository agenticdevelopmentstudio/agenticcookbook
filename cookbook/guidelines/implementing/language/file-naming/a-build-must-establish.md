
- `must-use-names-tools-require`: every file that a compiler, loader or framework finds by name or path has the name and path it looks for, or the code gives the tool the other path
- `should-not-use-tool-read-names-unintentionally`: every name that a tool gives a meaning to is meant to have it, or the reason for keeping the name is recorded
- `should-follow-language-file-conventions`: every file and directory follows the published convention of its language, platform or framework, or a project style guide that sets another name the tools accept, or the reason is recorded
- `should-name-files-for-their-contents`: every file name that no tool fixes says, in words specific to it, what the code does or the main thing the file holds, and has no empty word such as `Util`, or the reason is recorded
- `should-choose-a-file-name-style`: `file-name-style` has a value set by the team, or the reason it has none is recorded, such as that tools and conventions fix every name
- `should-keep-one-file-name-style`: every file and directory name that no tool and no published convention fixes follows `file-name-style`, or its directory's older style where `may-match-existing-names-for-new-files` allows it, or the reason is recorded
- `may-match-existing-names-for-new-files`: every new file that takes its directory's existing style in place of the project's sits among files that cannot feasibly be renamed
- `should-not-differ-only-by-case`: no two file or directory paths in the repository differ only by case, or the reason is recorded
- `should-match-case-in-references`: every import that names a file spells its directories and file name as `git ls-files` prints them, or the reason is recorded
- `should-make-case-only-renames-through-git`: every rename that changes only case shows in Git, with the new name in `git ls-files`, or the reason is recorded
- `should-not-change-core-ignorecase`: nothing sets `core.ignoreCase` to a value that does not match the file system, or the reason is recorded
- `should-check-case-conflicts-automatically`: an automated check finds paths that differ only by case before they are in the shared repository, or the reason there is none is recorded
- `should-check-import-case-automatically`: every check of import case that the project's tools offer is on, or the reason it is off is recorded
- `may-lint-file-names`: each file-name linter or task in use covers the convention the project follows
- `should-exempt-tool-required-names-from-lint`: every name another tool requires is exempt from the file-name linter, or the reason is recorded

