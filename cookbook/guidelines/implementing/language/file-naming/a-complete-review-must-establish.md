
- `must-use-names-tools-require`: whether every file that a compiler, loader or framework finds by name or path has the name and path it looks for, or is pointed to by the code
- `should-not-use-tool-read-names-unintentionally`: whether every name that a tool gives a meaning to is meant to have it
- `should-follow-language-file-conventions`: whether every file and directory follows the published convention of its language, platform or framework, or a project style guide that sets another name the tools accept
- `should-name-files-for-their-contents`: whether every file name that no tool fixes says, in words specific to it, what the code does or the main thing the file holds, and has no empty word such as `Util`
- `should-choose-a-file-name-style`: whether the team has set `file-name-style` for the names that no tool and no published convention fixes
- `should-keep-one-file-name-style`: whether all the file and directory names that no tool and no published convention fixes follow `file-name-style`, except where `may-match-existing-names-for-new-files` allows a directory's older style
- `may-match-existing-names-for-new-files`: whether every new file that takes its directory's existing style in place of the project's sits among files that cannot feasibly be renamed
- `should-not-differ-only-by-case`: whether any two file or directory paths in the repository differ only by case
- `should-match-case-in-references`: whether every import that names a file spells its directories and file name in the case Git records
- `should-make-case-only-renames-through-git`: whether every rename that changes only case is recorded by Git
- `should-not-change-core-ignorecase`: whether anything sets `core.ignoreCase` to a value that does not match the file system
- `should-check-case-conflicts-automatically`: whether an automated check finds paths that differ only by case before they are in the shared repository
- `should-check-import-case-automatically`: whether every check of import case that the project's tools offer is on
- `may-lint-file-names`: whether each file-name linter or task in use covers the convention the project follows
- `should-exempt-tool-required-names-from-lint`: whether every name another tool requires is exempt from the file-name linter

