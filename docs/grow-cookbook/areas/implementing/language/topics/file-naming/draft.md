---
id: d487efe4-95dc-4788-960c-a76df85afde0
title: "File naming"
type: guideline
version: 1.0.0
status: draft
language: en
created: 2026-12-30
modified: 2026-12-30
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How files and directories in a source repository are named, in any language: the names a compiler, loader or framework reads, the published convention of a language or framework, one team-chosen style for the names nothing else fixes, names that differ only by case, the case of import paths, renames that change only case and Git's core.ignoreCase, and the checks and linters for all of these. Applies when creating, renaming or reviewing files and directories."
platforms: []
tags:
  - naming
  - files
  - case-sensitivity
  - git
depends-on: []
related:
  - 34486fb8-8a0b-4538-a40a-13124155cd56
  - 56394d2f-b784-4771-92a4-faacc037c609
  - e0fa9d85-2143-4869-bea9-e085bc4c2f9d
  - 6aa54d1a-1888-4107-9e8d-1c2f0ef0c320
  - 775da457-30c7-47de-b179-0fae8a8b779d
references:
  - https://guides.rubyonrails.org/autoloading_and_reloading_constants.html
  - https://learn.microsoft.com/en-us/powershell/scripting/developer/module/installing-a-powershell-module
  - https://nextjs.org/docs/app/getting-started/project-structure
  - https://pkg.go.dev/cmd/go
  - https://doc.rust-lang.org/reference/items/modules.html
  - https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html
  - https://peps.python.org/pep-0008/
  - https://kotlinlang.org/docs/coding-conventions.html
  - https://developer.android.com/kotlin/style-guide
  - https://rubystyle.guide/
  - https://angular.dev/style-guide
  - https://google.github.io/swift/
  - https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions
  - https://google.github.io/styleguide/cppguide.html
  - https://google.github.io/styleguide/jsguide.html
  - https://developers.google.com/style/filenames
  - https://make.wordpress.org/docs/style-guide/formatting/filenames/
  - https://google.github.io/eng-practices/review/reviewer/standard.html
  - https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html
  - https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file
  - https://learn.microsoft.com/en-us/windows/wsl/case-sensitivity
  - https://docs.kernel.org/admin-guide/ext4.html
  - https://learn.microsoft.com/en-us/azure/devops/repos/git/case-sensitivity
  - https://raw.githubusercontent.com/git/git/master/Documentation/RelNotes/2.20.0.adoc
  - https://go.dev/ref/mod
  - https://support.atlassian.com/bitbucket-cloud/kb/warning-the-following-paths-have-collided-during-clone-in-bitbucket-cloud/
  - https://www.hanselman.com/blog/git-is-casesensitive-and-your-filesystem-may-not-be-weird-folder-merging-on-windows
  - https://www.typescriptlang.org/tsconfig/
  - https://vercel.com/kb/guide/how-do-i-resolve-a-module-not-found-error
  - https://peps.python.org/pep-0235/
  - https://raw.githubusercontent.com/import-js/eslint-plugin-import/main/docs/rules/no-unresolved.md
  - https://raw.githubusercontent.com/git/git/master/Documentation/config/core.adoc
  - https://adamj.eu/tech/2022/12/09/git-change-case-of-filenames/
  - https://github.com/pre-commit/pre-commit-hooks
  - https://raw.githubusercontent.com/sindresorhus/eslint-plugin-unicorn/main/docs/rules/filename-case.md
  - https://biomejs.dev/linter/rules/use-filenaming-convention/
  - https://docs.rubocop.org/rubocop/latest/cops_naming.html
  - https://realm.github.io/SwiftLint/file_name.html
  - https://raw.githubusercontent.com/DotNetAnalyzers/StyleCopAnalyzers/master/documentation/SA1649.md
  - https://docs.astral.sh/ruff/rules/invalid-module-name/
  - https://ls-lint.org/2.3/configuration/the-rules.html
  - https://google.github.io/styleguide/tsguide.html
approved-by: ""
approved-date: ""
triggers:
  - new-module
  - refactor
  - code-review
---

A file takes the name its tools read, then the name its language's published convention gives it, unless the project's own style guide replaces that, and only then the team's one style, its `file-name-style`. Names that differ only by case are avoided, because macOS and Windows treat them as one file by default and Linux does not.

It covers the names of files and directories in a source repository, in any language: which source of a name comes first, one style for the names nothing else fixes, names and imports whose case matters, renames that change only case, and checking all of these by tool. The casing of identifiers in .NET code, what belongs together in a directory, one main type per Swift file and that file's name, and a tree shared between Windows and WSL each have their own guideline, linked under References. Names that are unsafe for reasons other than case are not covered.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping the MUST rule, keeping every SHOULD and SHOULD NOT rule or recording why the repository departs from it, and treating a MAY rule as permission.

## Rules

### Names a tool or a convention gives

- **must-use-names-tools-require**: Where a compiler, loader or framework finds a file by its name or path, the file MUST have the name and path that tool looks for, unless the code gives the tool another path, as Rust's `path` attribute does. In Rails the file name matches the constant the file defines and the directories act as namespaces, in Next.js a route is public only once its folder has a `page` or `route` file, and in Rust the file's path mirrors the module path. (claims: rails-file-names-must-match-constants, nextjs-page-and-route-files, rust-module-file-mirrors-path)
- **should-not-use-tool-read-names-unintentionally**: A file SHOULD NOT have a name that a tool gives a meaning to unless that meaning is wanted, such as a Go file name whose suffix adds a build constraint, or a Next.js `page` or `route` file, which makes its route public. (claims: go-file-name-suffix-is-a-constraint, nextjs-page-and-route-files)
- **should-follow-language-file-conventions**: A file or directory SHOULD follow the naming convention published for its language, platform or framework, unless the project's own style guide sets another name that the tools reading it accept. Examples are short, all-lowercase Python module names, a Kotlin file with a single class named for that class, snake_case Ruby files, hyphens in Angular file names, a Java file named for its class, which the host system may enforce, and a PowerShell module directory named for a file in it. (claims: pep8-module-names, project-guide-beats-pep8, dotnet-conventions-are-adaptable, kotlin-single-class-file-name, android-kotlin-file-name, ruby-snake-case-files, angular-hyphenated-file-names, java-host-may-enforce-file-name, powershell-module-directory-must-match)

### Names left to the project

- **should-name-files-for-their-contents**: A file whose name no tool fixes SHOULD be named for what its code does or for the main thing it holds, such as its class, in words specific to it: `http_server_logs.h` rather than `logs.h`, and no empty word such as `Util`. (claims: kotlin-name-describes-file, angular-name-describes-contents, cpp-specific-file-names, google-swift-file-names)
- **should-choose-a-file-name-style**: The team SHOULD set `file-name-style`, the separator and case of the file and directory names that no tool and no published convention fixes. (claims: cpp-follow-project-file-convention, js-follow-project-file-convention, google-docs-lowercase-hyphens, google-docs-lowercase-names, wordpress-lowercase-names, google-ts-files-snake-case, angular-hyphenated-file-names, unicorn-filename-case, biome-filenaming-convention)
- **should-keep-one-file-name-style**: Across a project, the file and directory names that no tool and no published convention fixes SHOULD all follow the project's one style, its `file-name-style`, except where `may-match-existing-names-for-new-files` allows a directory's older style. (claims: pep8-project-consistency, cpp-follow-project-file-convention, js-follow-project-file-convention, reviewer-style-matches-codebase, angular-consistency-over-guide)
- **may-match-existing-names-for-new-files**: A new file MAY take the style its directory's existing names already use, in place of the project's style, where renaming those files is not feasible. (claims: google-docs-match-existing-directory, wordpress-match-existing-names, google-js-new-files-use-guide)

### Names and case

- **should-not-differ-only-by-case**: Two paths in a repository SHOULD NOT differ only by case, in a file name or in a directory name. A pair that is already there is repaired by renaming or removing one of the two. (claims: windows-do-not-assume-case-sensitivity, azure-avoid-case-conflicts, case-only-second-file-overwrites, git-clone-loses-colliding-file, apfs-case-insensitive-default, linux-case-sensitive-by-default, ext4-casefold-per-directory, go-modules-forbid-case-collisions, atlassian-rename-colliding-path, hanselman-linux-only-build-failure)
- **should-match-case-in-references**: An import that names a file SHOULD spell each directory and file name in the case Git records, which `git ls-files` prints. (claims: vercel-import-case-fails-on-linux, typescript-consistent-import-casing, python-import-is-case-sensitive, eslint-import-case-check)
- **should-make-case-only-renames-through-git**: On a file system that ignores case, a rename that changes only case SHOULD be made so that Git records it, such as with `git mv` for a file, or in two renames through a temporary name for a directory or for a change Git has already missed. (claims: git-ignorecase-remembers-old-name, git-mv-records-case-rename, two-step-directory-case-rename, vercel-temporary-name-rename)
- **should-not-change-core-ignorecase**: Git's `core.ignoreCase` SHOULD NOT be changed to a value that does not match the file system, such as `false` on one that ignores case. That change alone does not repair a rename Git has already missed. (claims: git-do-not-modify-ignorecase, wsl-ignorecase-false-warning, vercel-ignorecase-does-not-repair)

### Checking names by tool

- **should-check-case-conflicts-automatically**: A repository SHOULD have an automated check that finds paths differing only by case before they are in the shared repository, such as pre-commit's `check-case-conflict` hook or the Azure Repos setting that rejects the push. Git's own warning comes only when the repository is cloned. (claims: azure-avoid-case-conflicts, pre-commit-check-case-conflict, git-clone-loses-colliding-file)
- **should-check-import-case-automatically**: A project whose tools can report an import in the wrong case SHOULD keep that check on, such as TypeScript's `forceConsistentCasingInFileNames` or `no-unresolved` of eslint-plugin-import. (claims: typescript-consistent-import-casing, eslint-import-case-check)
- **may-lint-file-names**: A project MAY check its file names with a linter or a framework's own task where one covers the convention it follows. (claims: dotnet-tools-enforce-conventions, unicorn-filename-case, biome-filenaming-convention, rubocop-filename, swiftlint-file-name-opt-in, stylecop-sa1649, ruff-invalid-module-name, ls-lint-any-language, rails-zeitwerk-check)
- **should-exempt-tool-required-names-from-lint**: Where a linter enforces a file-name style, the names that other tools require SHOULD be exempt from it. (claim: unicorn-tool-required-exceptions)

## Slots

- `file-name-style`: the separator and case of the file and directory names that no tool and no published convention fixes, named by `should-choose-a-file-name-style` and `should-keep-one-file-name-style`; the team states it as one of kebab-case (`user-profile`), snake_case (`user_profile`), camelCase (`userProfile`) or PascalCase (`UserProfile`). It has no default.

## Naming a new file or directory

This section is informative: it shows the order in which the rules answer the question of a name.

1. Ask whether a tool finds the file by its name or path. If one does, the name is settled.
2. Otherwise look for the convention of the file's language or framework, and for a project style guide that replaces it. In a repository with several languages, each file is looked up under its own language.
3. For the words of a name still open, take what the file's code does or the main thing it holds.
4. For the separator and case still open, take `file-name-style`. A directory of old names in another style, which cannot feasibly be renamed, is the one case where a new file can follow its neighbors instead.
5. Compare the name with the names already there, ignoring case, and check that no tool reads a meaning into it that you do not want.

## Changing only the case of a name

This section is informative: it shows commands that keep the case rules on a file system that ignores case.

One file:

```
git mv readme.txt README.txt
```

A directory, through a temporary name:

```
git mv Header header-tmp
git mv header-tmp header
```

A file whose new case is on disk but was missed by Git, also through a temporary name:

```
git mv header.tsx header-tmp.tsx
git mv header-tmp.tsx Header.tsx
```

`git status` then lists the rename, and `git ls-files` prints the name Git records, which is the spelling imports use.

## Tools that check names

This section is informative: it lists what each tool named in the research checks. Of these, only the first four concern case conflicts or the case of imports; no name linter in the table is documented as finding two files that differ only by case.

| Tool | What it checks | Limits |
|---|---|---|
| pre-commit `check-case-conflict` | Names that would collide on a file system that ignores case | None recorded |
| Azure Repos case enforcement | Pushes that would create a case conflict | Azure Repos only |
| TypeScript `forceConsistentCasingInFileNames` | An import whose case differs from the file's | TypeScript programs |
| eslint-plugin-import `no-unresolved` | An import path whose case differs from the file's | Files ESLint lints |
| ls-lint | File and directory names, against patterns the team writes | Name patterns only |
| eslint-plugin-unicorn `filename-case` | Case of file and directory names | Its default, kebab-case, is the tool's choice |
| Biome `useFilenamingConvention` | Case of file names | By default accepts several cases, so one style takes configuration |
| RuboCop `Naming/FileName` | snake_case Ruby file names | Skips scripts with a shebang |
| Ruff N999 | snake_case, valid Python module names | Python only |
| SwiftLint `file_name` | A name that matches a type or extension in the file | Does not check a case style |
| StyleCop.Analyzers SA1649 | A C# file name that matches the first type in the file | C# only |
| Rails `zeitwerk:check` | Names the Rails loader expects | Rails only, for manual checks |

## Examples

This section is informative; the names illustrate the rules and are not required forms.

| Name | Reading |
|---|---|
| `app/dashboard/page.js` in Next.js | The framework reads the name, so a team style of PascalCase does not change it |
| `user-profile.ts` for Angular's `UserProfile` | Angular's convention gives the hyphen, and the name reflects the class |
| `http_server_logs.h`, not `logs.h` | The name says which logs |
| `Header.tsx` beside `header.tsx` | One of the two is lost when the repository is cloned onto a file system that ignores case |
| `import Header from './header'` for `Header.tsx` | Can resolve on macOS and Windows and fail in a Linux build; `./Header` works on both |

## What a reviewer looks for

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

## A complete review must establish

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

## A build must establish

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

## Rationale

This section is informative: it gives the evidence behind the rules, its limits and the conditions under which departing from a rule makes sense.

- **Names tools read.** Rails and Rust find code by file name and path, and Next.js makes a route public by the name of a file, so another name does not work and the rule is the one MUST here. Rust's `path` attribute shows that a tool can be told of another path. A name can also gain a meaning nobody wanted, as with Go's suffixes; that rule is a recommendation, because the name does no harm where the tool never reads the file.
- **Published conventions.** The owners recommend these names and do not require them. PEP 8 gives a project's own guide precedence over it, and Microsoft offers its C# conventions to take or to modify, so a project guide is the reason to depart. Java's specification lets the host system require the match and does not itself require it. PowerShell's documentation words the match of a module directory's name and a file in it as a requirement, so a project guide is no reason to depart there; it stands here and not under the MUST rule because the quoted source covers the match and not what happens without it. The Ruby convention is a community guide's. No source was found that states a rule for a repository with several languages; that each file follows its own language's convention is an inference from the separate conventions.
- **Names for contents.** Kotlin, Angular and Google's C++ and Swift guides each say this for their own language, and as advice. A name a convention fixes on other grounds, or one already known across the project, is a reason to depart.
- **One style, and which one.** Google's C++ and JavaScript guides say to follow the project's convention for file names. PEP 8 and Google's review standard say it of style in general, and Angular of style within a file, so those three support it by extension. The guides disagree on the separator: hyphens in Angular's guide and in Google's and WordPress's documentation guides, snake_case in Google's TypeScript guide, and an underscore as the C++ fallback. That is why the style is the team's to set and has no default. Several of the guides ask for lowercase, which favors kebab-case or snake_case. No study of file-name styles was found, so nothing here says that one reads better. A project whose tools and conventions fix every name has no need of the setting, and a style can be left mixed while old names are being changed.
- **Existing names.** Google's and WordPress's documentation guides allow a new file to follow older names where those cannot be changed, and do not ask for it, so the rule is a permission, and one that stops where renaming is feasible. Google's JavaScript guide pulls the other way: it has brand new files follow its style whatever their neighbors do. It speaks of code style in general, and it is one more reason not to make matching the neighbors a recommendation.
- **Names that differ only by case.** Windows and macOS ignore case by default, while Linux and iOS distinguish it. On a file system that ignores case, the second of two such files overwrites the first at checkout, and two such directories are mixed together. One team's build passed on Windows and Mac and failed on Linux for this reason. Microsoft advises avoiding such names. Go forbids them, but only in module zips, so the general rule is a recommendation. A repository that is only ever checked out on file systems that distinguish case is the reason to depart; ext4 can ignore case for chosen directories, so Linux alone does not settle that.
- **Case in imports.** An import in the wrong case can work on a Mac or Windows machine and fail in a Linux build. TypeScript reports the mismatch, and Python's PEP 235 describes a case-sensitive search. The evidence is about imports, so the rule does not reach other references. A project that builds only where case is ignored has a reason to depart.
- **Renames that change only case.** Git keeps the name it recorded when the file on disk differs only by case, so a plain `mv` goes unnoticed. Git's own `git mv` page does not cover this case, so the steps rest on practitioners and on Vercel. Any other way that leaves the new name recorded in Git serves the same end, so the rule asks for that outcome and gives the commands as examples. A file that Git does not track has no recorded name to change, which is a reason to depart.
- **`core.ignoreCase`.** Git relies on this value matching the file system and warns that modifying it may have unexpected results; Microsoft warns of errors, false conflicts and duplicate files. Vercel offers `false` as a way to make Git report case differences, without that warning, and says that it does not repair a rename already missed. A short, deliberate use of it to see such differences is the departure that source supports.
- **Checks for case.** No source requires an automated check for case conflicts. The recommendation rests on Microsoft's advice to avoid them, on its setting that prevents them, and on Git warning only at clone time, once the pair is already in the repository. A host or a repository that cannot run a check has a reason to depart. A check of import case can be turned off where another tool in the project already reports the same mismatch.
- **Linters.** Microsoft says that tools can help a team enforce its conventions, and the linters are offered, not required, so using one is a permission. The exemption for names tools require rests on the reason one linter gives for its option to ignore files, and it is not needed where the linter never reads those files.

## References

Every reference below is informative.

### Related guidelines

- [adc.guideline.implementing.code-quality.naming](cookbook:34486fb8-8a0b-4538-a40a-13124155cd56) for the casing of .NET identifiers.
- [adc.guideline.implementing.code-quality.shared-components-and-tiers](cookbook:56394d2f-b784-4771-92a4-faacc037c609) for what belongs together in a directory.
- [adc.guideline.implementing.language.swift](cookbook:e0fa9d85-2143-4869-bea9-e085bc4c2f9d) for one main type per Swift file and the name of that file.
- [adc.guideline.implementing.platform-integration.wsl](cookbook:6aa54d1a-1888-4107-9e8d-1c2f0ef0c320) for a tree shared between Windows and WSL.
- [adc.guideline.implementing.code-quality.linting](cookbook:775da457-30c7-47de-b179-0fae8a8b779d) for setting up linters.

### Sources

- Rails Guides: [Autoloading and Reloading Constants](https://guides.rubyonrails.org/autoloading_and_reloading_constants.html)
- Microsoft: [Installing a PowerShell Module](https://learn.microsoft.com/en-us/powershell/scripting/developer/module/installing-a-powershell-module); [.NET Coding Conventions - C#](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions); [Naming Files, Paths, and Namespaces](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file); [Case Sensitivity (Windows Subsystem for Linux)](https://learn.microsoft.com/en-us/windows/wsl/case-sensitivity); [Case sensitivity - Azure Repos](https://learn.microsoft.com/en-us/azure/devops/repos/git/case-sensitivity); [TSConfig Reference: forceConsistentCasingInFileNames](https://www.typescriptlang.org/tsconfig/)
- Next.js documentation: [Project structure and organization](https://nextjs.org/docs/app/getting-started/project-structure)
- pkg.go.dev: [go command documentation](https://pkg.go.dev/cmd/go)
- doc.rust-lang.org: [The Rust Reference: Modules](https://doc.rust-lang.org/reference/items/modules.html)
- Oracle: [The Java Language Specification, Java SE 21, chapter 7](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html)
- Python Software Foundation: [PEP 8 - Style Guide for Python Code](https://peps.python.org/pep-0008/); [PEP 235 - Import on Case-Insensitive Platforms](https://peps.python.org/pep-0235/)
- Kotlin documentation (JetBrains): [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html)
- Google: [Kotlin style guide](https://developer.android.com/kotlin/style-guide); [Google Swift Style Guide](https://google.github.io/swift/); [Google C++ Style Guide: File Names](https://google.github.io/styleguide/cppguide.html); [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html); [Filenames and file types (Google developer documentation style guide)](https://developers.google.com/style/filenames); [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html); [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html)
- rubystyle.guide: [The Ruby Style Guide](https://rubystyle.guide/)
- angular.dev: [Angular coding style guide](https://angular.dev/style-guide)
- WordPress.org: [Filenames, file formats, and types (Documentation Style Guide)](https://make.wordpress.org/docs/style-guide/formatting/filenames/)
- Apple Developer Documentation Archive: [Apple File System Guide: Frequently Asked Questions](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html)
- The Linux Kernel documentation: [ext4 General Information](https://docs.kernel.org/admin-guide/ext4.html)
- git/git repository: [Git 2.20 Release Notes](https://raw.githubusercontent.com/git/git/master/Documentation/RelNotes/2.20.0.adoc); [git-config documentation: core.ignoreCase (Documentation/config/core.adoc)](https://raw.githubusercontent.com/git/git/master/Documentation/config/core.adoc)
- go.dev: [Go Modules Reference](https://go.dev/ref/mod)
- Atlassian Support: [Resolve warning "the following paths have collided" during clone in Bitbucket Cloud](https://support.atlassian.com/bitbucket-cloud/kb/warning-the-following-paths-have-collided-during-clone-in-bitbucket-cloud/)
- hanselman.com: [Git is case-sensitive and your filesystem may not be - Weird folder merging on Windows](https://www.hanselman.com/blog/git-is-casesensitive-and-your-filesystem-may-not-be-weird-folder-merging-on-windows)
- Vercel Knowledge Base: [How do I resolve a "Module not found" error?](https://vercel.com/kb/guide/how-do-i-resolve-a-module-not-found-error)
- import-js/eslint-plugin-import repository: [eslint-plugin-import: import/no-unresolved](https://raw.githubusercontent.com/import-js/eslint-plugin-import/main/docs/rules/no-unresolved.md)
- adamj.eu: [Git: How to change the case of filenames](https://adamj.eu/tech/2022/12/09/git-change-case-of-filenames/)
- pre-commit/pre-commit-hooks repository: [pre-commit-hooks](https://github.com/pre-commit/pre-commit-hooks)
- sindresorhus/eslint-plugin-unicorn repository: [eslint-plugin-unicorn: filename-case](https://raw.githubusercontent.com/sindresorhus/eslint-plugin-unicorn/main/docs/rules/filename-case.md)
- biomejs.dev: [Biome: useFilenamingConvention](https://biomejs.dev/linter/rules/use-filenaming-convention/)
- docs.rubocop.org: [RuboCop: Naming cops](https://docs.rubocop.org/rubocop/latest/cops_naming.html)
- SwiftLint rule directory: [SwiftLint: File Name](https://realm.github.io/SwiftLint/file_name.html)
- DotNetAnalyzers/StyleCopAnalyzers repository: [SA1649: File name should match first type name](https://raw.githubusercontent.com/DotNetAnalyzers/StyleCopAnalyzers/master/documentation/SA1649.md)
- docs.astral.sh: [Ruff: invalid-module-name (N999)](https://docs.astral.sh/ruff/rules/invalid-module-name/)
- ls-lint.org: [ls-lint: The Rules](https://ls-lint.org/2.3/configuration/the-rules.html)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-12-30 | Mike Fullerton | Initial creation |
