# Research brief: file-naming

- **Area:** `implementing/language`
- **Topic:** `file-naming` (new: no rules of its own yet; its folder holds only `research/` until stage 3)
- **Artifact:** `cookbook/guidelines/implementing/language/file-naming`
- **Base commit:** `460cd17e17189a2fd55e1ce65f876d3c811764f7` (`base.txt`)
- **Research type:** Technology / software (intent Evaluate; domain file and directory names in source repositories; method language and framework owners' documentation and style guides, file system and Git documentation, published style guides, practitioner sources); any claim that one name style reads better takes the *Scientific / empirical* bar
- **Research bar:** no escalation (owner approval 2026-12-30, Owner question 1).

## The topic

How files and directories are named across languages: whether a language's or framework's own convention takes precedence over a house style, whether a repository keeps one consistent style for the names no convention covers, how names stay safe on case-insensitive file systems, and what is left to the team as a value.

**Not this topic's:**

- .NET identifier casing: `cookbook/guidelines/implementing/code-quality/naming`. What belongs together in a directory: `cookbook/guidelines/implementing/code-quality/shared-components-and-tiers`. Both are linked, not restated.
- A language's own file-name convention is stated in that language's topic where the area has one (swift, python, ruby, powershell, objective-c); this topic states the precedence rule and names conventions only as examples. One main type per file in Swift, and that file's name, is swift's.
- Trees shared between WSL and Windows: `cookbook/guidelines/implementing/platform-integration/wsl` keeps its own rule in this run; this topic is the home of the general one.
- Names unsafe for reasons other than case (reserved Windows names, forbidden characters, length): a later run.
- The owner approved the separator and case, where no convention applies, as a value slot with a stated range and no default, unless a source fixes one (Owner question 11).

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

The platforms this topic touches are file systems and version control (Apple's APFS, Windows NTFS, Linux file systems, Git) and the owners of the languages and frameworks named in the questions.

## Research questions (from the area plan, verbatim)

1. Best practices: what is current best practice for naming source files and directories so that people and tools can find them, and which parts of a name do the sources agree on (case, word separator, relation to the file's contents)?
2. Known solutions: how do the tools that check or depend on file names (linter file-name rules such as SwiftLint `file_name`, ESLint and RuboCop `Naming/FileName`, name linters such as ls-lint, and Git's own case handling) compare on what each enforces, its default, and what it misses?
3. Platform guidelines: what does each language's or framework's owner require or recommend for file and directory names: Swift, Python (PEP 8 modules and packages), Ruby and Rails (autoloading), Java and Kotlin, C# and .NET, JavaScript and TypeScript, Go, Rust, PowerShell, and frameworks that give a name meaning (Next.js, Angular, Rails)? For each, say whether the compiler, loader or tool depends on the name or the owner only recommends it.
4. The expert's view: what do practitioners say goes wrong with file names (mixed styles, a house style laid over a language's own, renames that break imports or links), and what do they advise instead?
5. **File naming precedence**: does a language's or framework's own convention take precedence over a house style, and at what strength? Treat apart a name a tool requires, where another name does not work, and a name an owner only recommends. State what applies in a repo that holds several languages.
6. **File naming consistency in a repo**: should a repo keep one consistent style for the names no language or framework convention covers, what evidence supports it, and does a new file follow the style around it or the style the team prefers?
7. **File naming on case-insensitive file systems**: how do the default macOS, Windows and Linux file systems and Git treat names that differ only by case; what breaks (one file lost on checkout, an import that resolves on one machine and fails on another, a rename Git does not record); and what do the Git, Apple and Microsoft documents say is the safe way to avoid such names, to make a rename that changes only case, and to detect both in continuous integration?
8. **File naming style as a team's choice**: where no language or framework convention applies, does any source fix the separator or the case of a name? If none does, state the value slot: its name, the set of values a team chooses from, and any limit the sources put on that set. The slot names no default unless a source fixes one.

## Missing subjects this run answers (from the area plan, verbatim)

4. **File naming precedence**: no artifact says whether a language's or framework's own file-name convention takes precedence over a house style. `cookbook/principles/principle-of-least-astonishment` says to follow platform naming conventions in general and does not name files or directories.
5. **File naming consistency in a repo**: no artifact says whether a repo keeps one style for the names no language convention covers, or what to do with a repo that already mixes styles.
6. **File naming on case-insensitive file systems**: one rule in the WSL topic covers names that differ only by case, in a tree shared with Windows only; no artifact covers macOS, continuous integration on Linux, references whose case differs from the file's, or a rename that changes only case.
7. **File naming style as a team's choice**: no artifact names the separator and case a repo uses where no language convention applies as a value the team sets, or gives the range it chooses from.

## Overlaps with other artifacts (from the area plan, verbatim)

- **file-naming** and `cookbook/guidelines/implementing/code-quality/naming`: "SHOULD use .NET's established casing conventions consistently: `PascalCase` for public symbols, `camelCase` for locals, and `_camelCase` for private fields" (`should-use-dotnet-casing-consistently`). All eight of its rules are about identifiers in code; it stays the home of .NET casing, and file-naming rules on files and directories only (Owner question 4).
- **file-naming** and `cookbook/guidelines/implementing/code-quality/shared-components-and-tiers`: "You SHOULD keep a directory cohesive: what is inside changes together and is reached through a small public surface" (`should-keep-directories-cohesive`), "You SHOULD group by concept, not by file type, so a reader finds a feature in one place" (`should-group-by-concept`) and "Every file SHOULD live inside a directory that names its purpose and belongs to a declared tier" (`should-keep-every-file-in-a-tier-directory`). It stays the home of what goes in a directory; file-naming rules on how the directory's name is spelled (Owner question 4).
- **file-naming** and `cookbook/guidelines/implementing/platform-integration/wsl`: "Two files that differ only by case can exist in WSL and collide in Windows, so names SHOULD NOT differ only by case in a tree shared with Windows" (`should-not-differ-only-by-case`) is Missing subject 6 for one platform (Owner question 5).
- **file-naming** and `cookbook/guidelines/implementing/code-quality/visual-studio-project-files`: "The file name MUST match exactly, including case, because Linux file systems are case-sensitive" (`must-match-directory-build-props-case`) is one tool's required name. It stays there, an instance of file-naming's precedence rule.
- **file-naming** and `cookbook/principles/principle-of-least-astonishment`: "SHOULD follow platform naming conventions even when you prefer a different style" (`should-follow-platform-naming-conventions`) is the principle Missing subject 4 applies to files; file-naming links it.
- **file-naming** and `cookbook/guidelines/planning/code-quality/framework-conventions`: "When the codebase follows framework conventions, those conventions **SHOULD** define the scope groups" (`should-default-to-conventional-units`) is about grouping an analysis, not naming. Checked; no shared rule.
- **file-naming** and the file names agent tools read: "The file name SHOULD be descriptive and lowercase kebab-case" (`should-name-rule-files-lowercase-kebab-case`, `cookbook/guidelines/implementing/skills-and-agents/rule-structure-reference`), "The filename MUST be lowercase kebab-case" (`must-name-agent-files-lowercase-kebab-case`, `cookbook/guidelines/implementing/skills-and-agents/agent-structure-reference`) and "The main file MUST be named `SKILL.md`" (`must-name-the-main-file-skill-md`, `cookbook/guidelines/implementing/skills-and-agents/skill-structure-reference`). These are one tool family's conventions and stay in their homes; file-naming does not generalise them into a default.
- **file-naming** and `cookbook/guidelines/implementing/data/naming-conventions`: "ALL identifiers MUST use `snake_case`" (`must-use-snake-case-identifiers`) is about database identifiers. Checked; no shared rule.
- **file-naming** and `cookbook/guidelines/implementing/code-quality/delete-what-you-supersede`: "After you change a type or a behavior, SHOULD reread the names that touch it, including parameter names, variable names, file names and test names" (`should-reread-touching-names`) is the home of a file name gone stale; file-naming links it.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, vendor documentation) come before secondary ones; use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- A rule's strength is what its sources support: a MUST needs a source that requires the practice, not one that recommends it. A contradicted rule names the strength its sources support in research.md.
- Every rule listed below is a claim to check, never a source.
- Find what the topic is missing: practice the research finds that no listed rule covers gets a `new` verdict, within the topic as described above.
- The owner's own policies are never proposed as rules: an exact Swift version pin, always using XcodeGen, no local Swift packages, nested types always in extensions, kebab-case as the default, a ban on hyphens in directory names, and a fixed list of allowed root files. A source supporting one is noted in research.md and makes no rule.

## Rules to verify

None: the topic is new. Every practice the research supports gets a `new` or `slot` verdict (or a `split`, only when all three of its conditions hold), under a kebab-case rule name.
