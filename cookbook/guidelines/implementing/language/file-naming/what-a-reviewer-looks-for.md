
Review every file and directory the change adds or renames, and every import it touches.

- `must-use-names-tools-require`: a new or renamed file that a compiler, loader or framework finds by name or path, under a name or path it does not look for and with nothing in the code that points the tool there.
- `should-not-use-tool-read-names-unintentionally`: a name that a tool gives a meaning to, where nothing in the change shows that the meaning is wanted.
- `should-follow-language-file-conventions`: a name that departs from the published convention of its language, platform or framework, with no project style guide that sets the other name, or with a tool that does not accept it.
- `should-name-files-for-their-contents`: a name no tool fixes that says neither what the code does nor the main thing it holds, one that would fit many other files, or an empty word such as `Util`.
- `should-choose-a-file-name-style`: names that no tool and no published convention fixes, in a project whose team has set no `file-name-style`.
- `should-keep-one-file-name-style`: a file or directory name that no tool and no published convention fixes, in a style other than `file-name-style`, outside the case `may-match-existing-names-for-new-files` allows.
- `may-match-existing-names-for-new-files`: a new file in its directory's older style where those files could feasibly be renamed; matching them is allowed only where they cannot.
- `should-not-differ-only-by-case`: a file or directory path that equals another once case is ignored, and a pair already there that is left unrepaired.
- `should-match-case-in-references`: an import whose directory or file name differs in case from what `git ls-files` prints.
- `should-make-case-only-renames-through-git`: a rename of case only, described in the change or made on disk, that Git does not show.
- `should-not-change-core-ignorecase`: a script, a setup step or an instruction that sets `core.ignoreCase` to a value that does not match the file system.
- `should-check-case-conflicts-automatically`: a repository where nothing finds paths that differ only by case before they are shared, or a change that removes such a check.
- `should-check-import-case-automatically`: a check of import case that the project's tools offer and that is not on.
- `may-lint-file-names`: a linter or task that checks a convention other than the one the project follows; the absence of a linter is not a finding.
- `should-exempt-tool-required-names-from-lint`: a file-name linter that reports a name another tool requires, or a file renamed to satisfy it.

