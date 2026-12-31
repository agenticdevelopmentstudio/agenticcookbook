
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

