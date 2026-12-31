# Research: file-naming

Researched 2026-12-30 against base commit 460cd17e17189a2fd55e1ce65f876d3c811764f7. The claims, with their sources, quotes and scores, are in `research.json`. The brief listed no rules to verify, so every rule named here is new or a slot.

## Best practices

- **A recommended convention is a default, not a law.** PEP 8 says a project's own guide takes precedence over it (`project-guide-beats-pep8`). That limits `should-follow-language-file-conventions` to SHOULD. The conventions themselves are under *Platform guidelines*.
- **Name a file for what it contains** (`should-name-files-for-their-contents`, SHOULD).
  - Kotlin asks for a name that describes what the code does, and warns against words such as `Util` (`kotlin-name-describes-file`).
  - Angular asks the same, and uses the class name when the file holds a class (`angular-name-describes-contents`).
  - Google's C++ guide prefers `http_server_logs.h` to `logs.h` (`cpp-specific-file-names`).
- **Keep one style in a project** (`should-keep-one-file-name-style`, SHOULD).
  - Google's C++ and JavaScript guides both say of file names: follow the convention your project uses (`cpp-follow-project-file-convention`, `js-follow-project-file-convention`).
  - PEP 8 and Google's review standard say the same of style in general (`pep8-project-consistency`, `reviewer-style-matches-codebase`). Angular says it of style within one file (`angular-consistency-over-guide`).
- **A new file follows the names around it** (`should-match-existing-names-for-new-files`, SHOULD).
  - Google's documentation guide allows this when renaming everything is not feasible (`google-docs-match-existing-directory`).
  - WordPress asks first whether the old names can be changed, and otherwise accepts the existing style (`wordpress-match-existing-names`).
  - One source pulls the other way: Google's JavaScript guide has brand new files follow the guide whatever their neighbours do (`google-js-new-files-use-guide`). It is speaking of code style, and its file-name section defers to the project, so this is not a split.
- **The separator and case are the team's choice** (`should-choose-a-file-name-style`, slot `file-name-style`).
  - The guides disagree. Google's and WordPress's documentation guides use hyphens (`google-docs-lowercase-hyphens`, `wordpress-lowercase-names`). Google's TypeScript guide uses underscores (`google-ts-files-snake-case`), and its C++ guide falls back to them (`cpp-follow-project-file-convention`).
  - Values to choose from: kebab-case, snake_case, camelCase and PascalCase. These are the cases the linters offer (`unicorn-filename-case`, `biome-filenaming-convention`).
  - The one limit several guides share is lowercase (`google-docs-lowercase-names`, `wordpress-lowercase-names`, `js-follow-project-file-convention`). It favours kebab-case or snake_case, as a recommendation.
  - The slot has no default. Each source that fixes a value fixes it for its own language or for documentation pages.

## Known solutions

Checking names by tool is offered, not required, so `may-lint-file-names` stands at MAY (`dotnet-tools-enforce-conventions`). No name linter here is documented as finding two files that differ only by case.

| Tool | Checks | Default | Limits | Claim |
|---|---|---|---|---|
| ls-lint | File and directory names, any language | The team writes the rules | Names and patterns only | `ls-lint-any-language` |
| eslint-plugin-unicorn `filename-case` | Case of file and directory names | kebab-case | Only files ESLint lints; exempts names tools require | `unicorn-filename-case`, `unicorn-tool-required-exceptions` |
| Biome `useFilenamingConvention` | Case of JavaScript and TypeScript file names | Off; accepts several cases at once | Does not hold a repository to one style until configured | `biome-filenaming-convention` |
| RuboCop `Naming/FileName` | snake_case | On | Skips scripts with a shebang; matching the class inside is off | `rubocop-filename` |
| SwiftLint `file_name` | Name matches a declared type or extension | Off | Does not check a case style | `swiftlint-file-name-opt-in` |
| StyleCop SA1649 | Name matches the first type | Not established | Ignores partial classes | `stylecop-sa1649` |
| Ruff N999 | snake_case, valid module name | Not established | Python only | `ruff-invalid-module-name` |
| Rails `zeitwerk:check` | Names the loader expects | Run by hand | Rails only | `rails-zeitwerk-check` |

For case problems (`should-check-case-conflicts-automatically`, SHOULD):

- pre-commit's `check-case-conflict` hook finds names that would collide (`pre-commit-check-case-conflict`). Azure Repos can reject the push (`azure-avoid-case-conflicts`).
- Git only warns, at clone time, after the collision is in the repository (`git-clone-loses-colliding-file`).
- TypeScript and eslint-plugin-import report an import whose case is wrong, both by default (`typescript-consistent-import-casing`, `eslint-import-case-check`).
- The strength rests on Microsoft's advice to avoid the conflict. No source requires the check itself.

To repair a repository that already has a collision, rename or remove one of the paths (`atlassian-rename-colliding-path`). To repair a case change that Git missed, rename through a temporary name (`vercel-temporary-name-rename`). Setting `core.ignorecase` to false does not repair it (`vercel-ignorecase-does-not-repair`).

## Platform guidelines

**Names a tool reads** (`must-use-names-tools-require`, MUST). Another name does not work, or means something else:

- Rails: the file name has to match the constant (`rails-file-names-must-match-constants`).
- PowerShell: the module directory must match a file's base name, or the module is not recognised (`powershell-module-directory-must-match`).
- Next.js: a route is public only with a `page` or `route` file (`nextjs-page-and-route-files`).
- Go: an operating system or architecture suffix is a build constraint (`go-file-name-suffix-is-a-constraint`).
- Rust: the file path mirrors the module path, unless a `path` attribute overrides it (`rust-module-file-mirrors-path`).
- Java: the specification lets the host system enforce the match for public types, and does not require it (`java-host-may-enforce-file-name`).

**Names an owner recommends** (`should-follow-language-file-conventions`, SHOULD):

- Python: short, lowercase module names (`pep8-module-names`).
- Kotlin and Android: the class name, or upper camel case for the contents (`kotlin-single-class-file-name`, `android-kotlin-file-name`).
- Angular: hyphens (`angular-hyphenated-file-names`).
- Ruby: snake_case, from the community guide (`ruby-snake-case-files`).
- Swift: the primary entity, from Google's guide (`google-swift-file-names`).
- C#: Microsoft offers its conventions to take or modify (`dotnet-conventions-are-adaptable`). The page gives no file-name rule.

In a repository with several languages, these conventions differ, so each language's files follow their own. No source states this; it is an inference.

**Case** (`should-not-differ-only-by-case`, SHOULD NOT):

- macOS ignores case by default, and iOS does not (`apfs-case-insensitive-default`).
- Windows ignores case by default, and Microsoft says to treat `OSCAR` and `oscar` as the same name (`windows-do-not-assume-case-sensitivity`).
- Linux distinguishes case (`linux-case-sensitive-by-default`). ext4 can ignore it for chosen directories (`ext4-casefold-per-directory`).
- On checkout, the second of two such files overwrites the first, and two such folders are mixed together (`case-only-second-file-overwrites`). Git's release notes also record the lost file (`git-clone-loses-colliding-file`).
- Microsoft advises avoiding the situation (`azure-avoid-case-conflicts`). Go forbids it, but only in module zips (`go-modules-forbid-case-collisions`), so the general strength is SHOULD NOT.

**Case in references** (`should-match-case-in-references`, SHOULD). TypeScript reports a mismatch (`typescript-consistent-import-casing`). Python's import takes only a case-sensitive match, even where the file system ignores case (`python-import-is-case-sensitive`).

**Git's setting** (`should-not-change-core-ignorecase`, SHOULD NOT). Git sets `core.ignoreCase` itself, and warns against modifying it (`git-do-not-modify-ignorecase`). Microsoft warns of false conflicts and duplicate files (`wsl-ignorecase-false-warning`). Vercel offers the change without that warning (`vercel-ignorecase-does-not-repair`).

## The expert's view

- **The failure appears on someone else's machine.** One team's build passed on Windows and Mac and failed on Linux, because two folders differed only by case (`hanselman-linux-only-build-failure`). An import with the wrong case fails the same way: it works locally and breaks in a Linux build (`vercel-import-case-fails-on-linux`). Compare the import with what `git ls-files` prints.
- **Make a rename that changes only case through Git** (`should-make-case-only-renames-through-git`, SHOULD). Git keeps the name it already recorded (`git-ignorecase-remembers-old-name`), so a plain `mv` goes unnoticed. For a file, use `git mv` (`git-mv-records-case-rename`). For a directory, rename twice through a temporary name (`two-step-directory-case-rename`).
- **What to avoid.** Do not turn off `core.ignoreCase` to make a rename show up (`git-do-not-modify-ignorecase`). When a linter enforces a house style, exempt the names that tools require (`unicorn-tool-required-exceptions`).
- **What the evidence does not settle.** No study of file-name styles was found, so nothing here says that one style reads better.
