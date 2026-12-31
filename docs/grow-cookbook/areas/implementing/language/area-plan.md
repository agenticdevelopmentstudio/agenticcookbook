# implementing/language: area plan

What an implementer follows when writing in a given language. The area holds
five accepted guidelines written before research-first, all listed in
`cookbook/research-exempt.json` with no `research/`:
`cookbook/guidelines/implementing/language/swift` (v1.1.1),
`cookbook/guidelines/implementing/language/objective-c` (v1.1.0),
`cookbook/guidelines/implementing/language/powershell` (v1.1.0),
`cookbook/guidelines/implementing/language/python` (v1.1.1) and
`cookbook/guidelines/implementing/language/ruby` (v1.1.0). This plan adds one
new topic, `cookbook/guidelines/implementing/language/file-naming`: how files
and directories are named across languages. The present run takes two topics
through stages 2 to 5, swift and file-naming. The other four are measured and
planned here so the area's plan is whole, and their research waits for a later
run (Owner question 2).

## Topics

| Topic | Path | Survivor | Copies | Specialities | Research type |
|---|---|---|---|---|---|
| swift | `cookbook/guidelines/implementing/language/swift` (existing, v1.1.1, research-exempt) | itself | none | `language/swift` | Technology / software (intent Evaluate; domain the Swift language and how Swift source is laid out; method the language reference, the accepted Swift Evolution proposals, Apple's documentation, published style guides and linter rule documentation, practitioner sources); any claim that a layout reduces defects or reading time takes the *Scientific / empirical* bar |
| file-naming | `cookbook/guidelines/implementing/language/file-naming` (new) | itself | none | none | Technology / software (intent Evaluate; domain file and directory names in source repositories; method language and framework owners' documentation and style guides, file system and Git documentation, published style guides, practitioner sources); any claim that one name style reads better takes the *Scientific / empirical* bar |
| objective-c | `cookbook/guidelines/implementing/language/objective-c` (existing, v1.1.0, research-exempt) | itself | none | `language/objective-c` | Technology / software (intent Evaluate; domain Objective-C under ARC and its import into Swift; method the Clang and Apple documentation, practitioner sources) |
| powershell | `cookbook/guidelines/implementing/language/powershell` (existing, v1.1.0, research-exempt) | itself | none | `language/powershell` | Technology / software (intent Evaluate; domain PowerShell scripts and modules; method Microsoft's documentation, the PSScriptAnalyzer rules, practitioner sources) |
| python | `cookbook/guidelines/implementing/language/python` (existing, v1.1.1, research-exempt) | itself | none | `language/python` | Technology / software (intent Evaluate; domain Python packaging, typing, processes, paths and exceptions; method the Python documentation, the PEPs, the packaging guide, practitioner sources) |
| ruby | `cookbook/guidelines/implementing/language/ruby` (existing, v1.1.0, research-exempt) | itself | none | `language/ruby` | Technology / software (intent Evaluate; domain Ruby programs and gems; method the Ruby, Bundler and RuboCop documentation, the community style guide, practitioner sources) |

The worklist (`docs/grow-cookbook/worklist.json`) has no row for any topic of
the area and maps no building speciality to it. `A/reference.json` has five
rows (format 3), one speciality on each existing topic. No topic has a copy,
so nothing is folded.

## Gaps

`run_gaps.py` measured all five existing topics (`A/run_gaps.json`):
`why_empty` is null, `building` is empty, and `unmeasured.py` lists no row (no
new topic claimed by a speciality, no building speciality, nothing marked here,
no mark conflict).

This area's gaps: 0

Every topic measured 0 pieces, 0 held and 0 lacking. The zero says nothing
about the topics. Each of the five specialities is only its topic's two review
sections, copied whole ("Review focus" and "A complete review must
establish", listed in each row's `copied`), and a format-3 reference leaves
copied sections out, so each `A/reference/language--<topic>.txt` holds no text
to measure. The measure shows neither that a topic is complete nor that it is
correct. The area's gaps are therefore the **Missing subjects**, judged by hand
against the topics' text (Owner question 13).

What each existing topic holds, counted from its `rules.md`:

| Topic | Rules | MUST | SHOULD | Rules citing a claim |
|---|---|---|---|---|
| swift | 25 | 7 | 18 | 0 |
| objective-c | 29 | 9 | 20 | 0 |
| powershell | 21 | 12 | 9 | 0 |
| python | 36 | 6 | 30 | 0 |
| ruby | 32 | 17 | 15 | 0 |

### file-naming (new)

No speciality claims the topic, so there is no speciality text to quote.
`run_gaps.py` lists it in `r9_missing`, because it is `new` and the worklist has
no row for it. No R9 measure was run: an R9 measure sets a claimed speciality's
reference text against a candidate survivor, and this topic has no reference
text (Owner question 12). The nearest existing artifact is
`cookbook/guidelines/implementing/code-quality/naming`, found by the search
below; it holds eight rules on .NET identifiers and none on files.

Neighbours were found by a whole-cookbook search: `grep` over `cookbook/`
(`versions/` left out) for file name, filename, kebab, snake_case,
case-insensitive, case-sensitive, directory name, folder name, ignorecase,
"git mv", "only by case", "per file" and "one entity". The hits that touch
either topic of this run are under **Overlaps**.

## Missing subjects

1. **Swift protocol conformance in extensions**: swift says to share behavior with protocols and protocol extensions, and nothing on where a type's own conformance to a protocol is declared, nor when the language does not allow it in an extension.
2. **Swift types per file**: swift says nothing on how many types a file holds or what a file's main type is; the only rule near it is swift-testing's, for test suites alone.
3. **Swift rule strength**: swift states 7 rules at MUST and 18 at SHOULD with no research; no artifact says, from evidence, which the language or its owner requires and which are recommended.
4. **File naming precedence**: no artifact says whether a language's or framework's own file-name convention takes precedence over a house style. `cookbook/principles/principle-of-least-astonishment` says to follow platform naming conventions in general and does not name files or directories.
5. **File naming consistency in a repo**: no artifact says whether a repo keeps one style for the names no language convention covers, or what to do with a repo that already mixes styles.
6. **File naming on case-insensitive file systems**: one rule in the WSL topic covers names that differ only by case, in a tree shared with Windows only; no artifact covers macOS, continuous integration on Linux, references whose case differs from the file's, or a rename that changes only case.
7. **File naming style as a team's choice**: no artifact names the separator and case a repo uses where no language convention applies as a value the team sets, or gives the range it chooses from.
8. **Objective-C rule strength**: objective-c states 9 rules at MUST and 20 at SHOULD with no research.
9. **PowerShell rule strength**: powershell states 12 rules at MUST and 9 at SHOULD with no research.
10. **Python rule strength**: python states 6 rules at MUST and 30 at SHOULD with no research, and two of its subjects are ruled on at another strength in `cookbook/guidelines/implementing/code-quality` (see Overlaps).
11. **Ruby rule strength**: ruby states 17 rules at MUST and 15 at SHOULD with no research.
12. **Kotlin, TypeScript and C# entry points**: the area has no topic for three languages the cookbook writes rules for elsewhere (linting, TypeScript strictness, .NET naming, nullable reference types).

## Overlaps

The area has no copy, so `copy_check.py` lists nothing to fold. The overlaps
below are rules on the same ground. By `one-home-per-concept` each concept has
one home, which the others link to and do not restate.

- **file-naming** and `cookbook/guidelines/implementing/code-quality/naming`: "SHOULD use .NET's established casing conventions consistently: `PascalCase` for public symbols, `camelCase` for locals, and `_camelCase` for private fields" (`should-use-dotnet-casing-consistently`). All eight of its rules are about identifiers in code; it stays the home of .NET casing, and file-naming rules on files and directories only (Owner question 4).
- **file-naming** and `cookbook/guidelines/implementing/code-quality/shared-components-and-tiers`: "You SHOULD keep a directory cohesive: what is inside changes together and is reached through a small public surface" (`should-keep-directories-cohesive`), "You SHOULD group by concept, not by file type, so a reader finds a feature in one place" (`should-group-by-concept`) and "Every file SHOULD live inside a directory that names its purpose and belongs to a declared tier" (`should-keep-every-file-in-a-tier-directory`). It stays the home of what goes in a directory; file-naming rules on how the directory's name is spelled (Owner question 4).
- **file-naming** and `cookbook/guidelines/implementing/platform-integration/wsl`: "Two files that differ only by case can exist in WSL and collide in Windows, so names SHOULD NOT differ only by case in a tree shared with Windows" (`should-not-differ-only-by-case`) is Missing subject 6 for one platform (Owner question 5).
- **file-naming** and `cookbook/guidelines/implementing/code-quality/visual-studio-project-files`: "The file name MUST match exactly, including case, because Linux file systems are case-sensitive" (`must-match-directory-build-props-case`) is one tool's required name. It stays there, an instance of file-naming's precedence rule.
- **file-naming** and `cookbook/principles/principle-of-least-astonishment`: "SHOULD follow platform naming conventions even when you prefer a different style" (`should-follow-platform-naming-conventions`) is the principle Missing subject 4 applies to files; file-naming links it.
- **file-naming** and `cookbook/guidelines/planning/code-quality/framework-conventions`: "When the codebase follows framework conventions, those conventions **SHOULD** define the scope groups" (`should-default-to-conventional-units`) is about grouping an analysis, not naming. Checked; no shared rule.
- **file-naming** and the file names agent tools read: "The file name SHOULD be descriptive and lowercase kebab-case" (`should-name-rule-files-lowercase-kebab-case`, `cookbook/guidelines/implementing/skills-and-agents/rule-structure-reference`), "The filename MUST be lowercase kebab-case" (`must-name-agent-files-lowercase-kebab-case`, `cookbook/guidelines/implementing/skills-and-agents/agent-structure-reference`) and "The main file MUST be named `SKILL.md`" (`must-name-the-main-file-skill-md`, `cookbook/guidelines/implementing/skills-and-agents/skill-structure-reference`). These are one tool family's conventions and stay in their homes; file-naming does not generalise them into a default.
- **file-naming** and `cookbook/guidelines/implementing/data/naming-conventions`: "ALL identifiers MUST use `snake_case`" (`must-use-snake-case-identifiers`) is about database identifiers. Checked; no shared rule.
- **file-naming** and `cookbook/guidelines/implementing/code-quality/delete-what-you-supersede`: "After you change a type or a behavior, SHOULD reread the names that touch it, including parameter names, variable names, file names and test names" (`should-reread-touching-names`) is the home of a file name gone stale; file-naming links it.
- **swift** and `cookbook/guidelines/implementing/testing/swift-testing`: "You SHOULD follow one-entity-per-file: one suite `struct` per file, with nested helpers in an `extension`" (`should-follow-one-entity-per-file`) is Missing subject 2 for test suites, uncited (Owner question 7).
- **swift** and `cookbook/guidelines/implementing/platform-integration/prefer-explicit-apple-apis`: swift says "The UI framework SHOULD be AppKit and UIKit, not SwiftUI" (`should-use-appkit-and-uikit`); the topic it links says "AppKit (macOS) and UIKit (iOS) MUST be used for all UI code" (`must-use-appkit-and-uikit`). One concept, two homes, two strengths (Owner question 8).
- **swift** and `cookbook/guidelines/planning/code-quality/interface-cohesion`: "For Swift `public` / `open` declarations, the analysis **SHOULD** pay special attention to protocol + extension pairs" (`should-attend-to-protocol-extension-pairs`) is about grouping an analysis, not where a conformance is written. Checked; no shared rule.
- **swift** and `cookbook/guidelines/implementing/concurrency/swift6-strict-concurrency`: swift links it for isolation and `Sendable` and restates nothing. Where a `Sendable` conformance may be declared is part of swift's question 5, and what `Sendable` requires stays there.
- **python** and `cookbook/guidelines/implementing/code-quality/file-paths`: python says "SHOULD use `pathlib.Path`, not string concatenation or `os.path`" (`should-use-pathlib`); file-paths says "`pathlib.Path` MUST be used, not `os.path`" (`must-use-pathlib-not-os-path`). The same provision at two strengths (Owner question 9).
- **python** and `cookbook/guidelines/implementing/code-quality/type-hints`: python says "SHOULD annotate every function signature and every public attribute" (`should-annotate-signatures-and-public-attributes`); type-hints says "Type hints MAY be used but are not required" (`may-use-type-hints`). They contradict (Owner question 9).
- **powershell** and `cookbook/guidelines/implementing/code-quality/shell-scripts`: powershell links it for the general script rules (`should-follow-shell-script-rules`). Checked; no rule restated.

copy_check.py implementing/language: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result 0bf3640c00b5

## Proposed topics

| Topic | Action | Artifact | Why |
|---|---|---|---|
| swift | kept | `cookbook/guidelines/implementing/language/swift` | Research-exempt; this run researches its 25 rules so each holds at its supported strength, and asks where a conformance is declared and how many types a file holds (Missing subjects 1 to 3). |
| file-naming | new | `cookbook/guidelines/implementing/language/file-naming` | No artifact rules on how files and directories are named across languages; Missing subjects 4 to 7. No worklist row and no speciality claims it; its nearest existing artifact, `cookbook/guidelines/implementing/code-quality/naming`, rules on .NET identifiers only, so it is linked and not extended. |
| objective-c | kept | `cookbook/guidelines/implementing/language/objective-c` | Research-exempt; researched in a later run so each rule holds at its supported strength (Missing subject 8). |
| powershell | kept | `cookbook/guidelines/implementing/language/powershell` | Research-exempt; researched in a later run so each rule holds at its supported strength (Missing subject 9). |
| python | kept | `cookbook/guidelines/implementing/language/python` | Research-exempt; researched in a later run so each rule holds at its supported strength and its two disagreements with code-quality topics are settled (Missing subject 10). |
| ruby | kept | `cookbook/guidelines/implementing/language/ruby` | Research-exempt; researched in a later run so each rule holds at its supported strength (Missing subject 11). |

## Research questions

The research brief of each existing topic quotes every rule the artifact holds
now, verbatim, and the research gives each a verdict by
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. Old
cookbook text is input to the research, never its evidence. A citation is
never written from memory: its page is fetched and its quote is found on that
page. No rule carries a team's words, and a rule the research cannot support
returns to the team. The policies listed in Owner question 10 are never
proposed as rules.

### swift

1. Best practices: what is current best practice in Swift for choosing value types, handling optionals, reporting and catching errors, and setting access levels, and which of the topic's 25 rules does it support, contradict or leave unsupported?
2. Known solutions: how do the published Swift style guides (Google's, Airbnb's, Kodeco's, LinkedIn's) and the rules of SwiftLint and swift-format compare on the topic's rules, on conformances in extensions and on types per file; and which rules does a tool turn on by default, and which must a project opt into?
3. Platform guidelines: what do the Swift project and Apple say on each: *The Swift Programming Language*, the API Design Guidelines, the accepted Swift Evolution proposals (typed throws, the `package` access level, synthesized conformances), and Apple's articles on choosing structures and on adopting protocols?
4. The expert's view: what do experienced Swift developers say people get wrong with these features (force unwraps, `try?` that hides a failure, typed throws used too widely, extensions used only to divide a file), and what do they advise instead?
5. **Swift protocol conformance in extensions**: should a type's conformance to a protocol be declared in an extension of its own rather than on the type's declaration, and at what strength do the sources say so? When can it not be, or when does it change what the code means: check stored properties, required initializers on non-final classes, synthesized `Equatable`, `Hashable` and `Codable`, `Sendable`, overriding a member declared in an extension, members exposed to Objective-C, and access to `private` members from another file. State the exceptions in the rule.
6. **Swift types per file** (hosted in swift; file-naming shares the question of what the file is then named): is one main type per file supported by published style guides, linter rules or measured evidence, and at what strength? Which small helpers, nested types and extensions do the sources allow beside the main type, and what do they say the file is then named? Say plainly if no measured evidence exists.
7. **Swift rule strength**: for each of the 25 rules, find whether the compiler enforces it, the language's owner requires or recommends it, or only style guides hold it, and state the strength each takes; weigh the seven MUST rules first, mark each that only restates a compile error, and weigh the choice of UI framework apart from the language rules.

### file-naming (new)

1. Best practices: what is current best practice for naming source files and directories so that people and tools can find them, and which parts of a name do the sources agree on (case, word separator, relation to the file's contents)?
2. Known solutions: how do the tools that check or depend on file names (linter file-name rules such as SwiftLint `file_name`, ESLint and RuboCop `Naming/FileName`, name linters such as ls-lint, and Git's own case handling) compare on what each enforces, its default, and what it misses?
3. Platform guidelines: what does each language's or framework's owner require or recommend for file and directory names: Swift, Python (PEP 8 modules and packages), Ruby and Rails (autoloading), Java and Kotlin, C# and .NET, JavaScript and TypeScript, Go, Rust, PowerShell, and frameworks that give a name meaning (Next.js, Angular, Rails)? For each, say whether the compiler, loader or tool depends on the name or the owner only recommends it.
4. The expert's view: what do practitioners say goes wrong with file names (mixed styles, a house style laid over a language's own, renames that break imports or links), and what do they advise instead?
5. **File naming precedence**: does a language's or framework's own convention take precedence over a house style, and at what strength? Treat apart a name a tool requires, where another name does not work, and a name an owner only recommends. State what applies in a repo that holds several languages.
6. **File naming consistency in a repo**: should a repo keep one consistent style for the names no language or framework convention covers, what evidence supports it, and does a new file follow the style around it or the style the team prefers?
7. **File naming on case-insensitive file systems**: how do the default macOS, Windows and Linux file systems and Git treat names that differ only by case; what breaks (one file lost on checkout, an import that resolves on one machine and fails on another, a rename Git does not record); and what do the Git, Apple and Microsoft documents say is the safe way to avoid such names, to make a rename that changes only case, and to detect both in continuous integration?
8. **File naming style as a team's choice**: where no language or framework convention applies, does any source fix the separator or the case of a name? If none does, state the value slot: its name, the set of values a team chooses from, and any limit the sources put on that set. The slot names no default unless a source fixes one.

### objective-c

1. Best practices: what is current best practice for ownership, nullability and Swift-facing API in Objective-C that still ships?
2. Known solutions: how do the Clang static analyzer, the compiler's nullability and ARC warnings and the published Objective-C style guides compare on what each finds?
3. Platform guidelines: what do the Clang ARC specification and Apple's documentation require on ownership qualifiers, bridging casts, nullability and refining an API for Swift?
4. The expert's view: what do experienced Objective-C developers say teams get wrong when a target mixes Swift and Objective-C, and what do they advise instead?
5. **Objective-C rule strength**: for each rule the topic holds, find whether the compiler enforces it, Apple or Clang requires it, or it is recommended, and state the strength each takes.

### powershell

1. Best practices: what is current best practice for strict mode, error handling, pipeline output and state-changing commands in PowerShell 7?
2. Known solutions: how do PSScriptAnalyzer's rules, Pester and the community style guides compare on what each checks?
3. Platform guidelines: what does Microsoft's documentation require or recommend on strict mode, preference variables, approved verbs, `ShouldProcess` and native command errors?
4. The expert's view: what do experienced PowerShell authors say scripts get wrong (errors that do not stop, stray output, unchecked exit codes), and what do they advise instead?
5. **PowerShell rule strength**: for each rule the topic holds, find whether Microsoft requires or recommends it, and state the strength each takes; weigh the twelve MUST rules first.

### python

1. Best practices: what is current best practice for packaging, typing, running processes, handling paths and raising exceptions in Python?
2. Known solutions: how do the build back ends, the type checkers and the linters that check these rules compare on what each enforces?
3. Platform guidelines: what do the Python documentation, the PEPs and the packaging guide require or recommend on each, for the interpreter versions now supported?
4. The expert's view: what do experienced Python developers say teams get wrong on these subjects, and what do they advise instead?
5. **Python rule strength**: for each rule the topic holds, find whether the language's owners require or recommend it, and state the strength each takes; check `must-pass-utf-8-encoding` against the default encoding of the interpreters now supported, and settle the strength of `pathlib` and of type annotations, on which `cookbook/guidelines/implementing/code-quality/file-paths` and `cookbook/guidelines/implementing/code-quality/type-hints` disagree with this topic.

### ruby

1. Best practices: what is current best practice for string literals, processes, value objects, errors and dependencies in Ruby?
2. Known solutions: how do RuboCop's default cops, Standard and the community style guide compare on these rules?
3. Platform guidelines: what do the Ruby, RubyGems and Bundler documents require or recommend on each, for the Ruby versions now supported?
4. The expert's view: what do experienced Ruby developers say teams get wrong on these subjects, and what do they advise instead?
5. **Ruby rule strength**: for each rule the topic holds, find whether the language's owners require it, a tool enforces it or style guides recommend it, and state the strength each takes; weigh the seventeen MUST rules first.

### No host

1. **Kotlin, TypeScript and C# entry points** (carried, no host): what would an entry-point guideline for each of these languages hold that no existing artifact does?

## Owner questions

1. Research bar for every topic: no escalation is proposed. Each stays at the *Technology / software* bar, intent *Evaluate*; a claim that a layout or a name style measurably helps readers or reduces defects takes the *Scientific / empirical* bar.
2. Which topics this run takes: swift, then file-naming, through stages 2 to 5 (`--topic swift`, `--topic file-naming`). objective-c, powershell, python and ruby are planned here as `kept` and wait for a later run; until then `stage_status.py` shows each owing research. Approve that order, or name another.
3. The new topic's place and name: `cookbook/guidelines/implementing/language/file-naming`, beside the language topics because the first question it answers is what each language already expects. The plan proposes this place over `cookbook/guidelines/implementing/code-quality/`, where naming lives. Approve it, or name another.
4. Homes beside the two code-quality neighbours: the plan proposes that `cookbook/guidelines/implementing/code-quality/naming` stays the home of .NET identifier casing and `cookbook/guidelines/implementing/code-quality/shared-components-and-tiers` the home of what belongs together in a directory. file-naming rules on how files and directories are named, and links both. Approve these homes, or say a rule moves.
5. Names that differ only by case: `cookbook/guidelines/implementing/platform-integration/wsl` holds `should-not-differ-only-by-case` for trees shared with Windows. The plan proposes that file-naming becomes the home of the general rule, and that the WSL topic is left unedited by this run and turned into a link when its own area is grown. Until then the WSL case is stated in both. Approve that, or ask for the WSL edit in this run.
6. Where a language's own file-name convention is stated: the plan proposes that a convention belongs to its language's topic where the area has one (a Swift file's name goes in swift), and that file-naming states the precedence rule, links those topics and names other languages' conventions only as examples. Approve that, or say file-naming holds them all.
7. **Swift types per file**: swift and file-naming both touch it. The plan proposes swift as the home of the rule on one main type per file and of what the file is then named, with file-naming linking it, at whatever strength the research supports, and leaves swift-testing's `should-follow-one-entity-per-file` unedited in this run. If the research supports less than SHOULD, the two disagree until swift-testing is researched. Approve that, or ask for the swift-testing edit in this run.
8. The UI framework rule contradicts itself across two topics: swift says AppKit and UIKit SHOULD be used, and `cookbook/guidelines/implementing/platform-integration/prefer-explicit-apple-apis` says they MUST. The plan proposes that the concept's home is prefer-explicit-apple-apis, that swift keeps a link and no rule of its own, and that the MUST is judged when that topic is researched. Approve that, or say swift keeps the rule.
9. Two python rules disagree with code-quality topics: `pathlib` is SHOULD in python and MUST in `cookbook/guidelines/implementing/code-quality/file-paths`; annotations are SHOULD in python and MAY in `cookbook/guidelines/implementing/code-quality/type-hints`. The plan proposes to change nothing now and let python's research settle both in the later run. Approve that, or rule now.
10. What stays the owner's own policy and is never proposed for the cookbook: an exact Swift version pin, always using XcodeGen, no local Swift packages, nested types always in extensions, kebab-case as the default, a ban on hyphens in directory names, and a fixed list of allowed root files. The plan proposes that a source supporting one of these is noted in the research and still makes no rule. Confirm the list.
11. The value slot: the plan expects file-naming to leave the separator and case to the team where no language or framework convention applies, as a slot with a stated range and no default. Approve that, or say the cookbook names a default if a source fixes one.
12. The R9 measure `run_gaps.py` lists as missing for file-naming (`r9_missing`): the topic is new with no worklist row, and no speciality claims it, so there is no reference text to measure against a candidate survivor and none was run. The plan proposes going on without it. Approve that, or add a worklist row for the topic (a `kind` of `none` owes no R9).
13. The measure is empty: all five specialities only copy their topics' review sections, so the gap total of 0 shows nothing about what the topics lack. The plan proposes to rest on the hand-judged Missing subjects. Approve that, or ask for speciality text to be written first.
14. **Kotlin, TypeScript and C# entry points**: a candidate new topic for each language, answered by no topic of this area. The plan proposes none now, and carries the subject with no host for a later plan. Approve that, or ask for the topics.
15. Two subjects seen while planning and left out, because the agreed scope does not name them: Swift identifier naming (the API Design Guidelines), on which swift has no rule, and names unsafe for other reasons than case (reserved Windows names, forbidden characters, length). The plan proposes to leave both for a later run. Approve that, or add either to this run's questions.

## Step-4 re-check

### On 1.7.22

First plan for this area: nothing to back up and no older digest to compare.
The area has five specialities (five reference rows, format 3), no building
speciality, no copy and no R9 file. Every verdict list is `[]`.

First check (`stage_status.py --first-check`, `A/first-check.txt`), run on the
saved reports after the plan was first written:

- unmeasured.py implementing/language: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check implementing/language: changed, exit 1; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 2; gap_total_rows 0; measured_total 0; missing_subjects 12; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 28eaaa2a157beec0a4c881b7f81536435d35543d
- stage_status.py implementing/language: next plan; plan_sections 1; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 1; cite_moved 0; stale_verdicts 0; result 9df7f2313696

First check's `new_keys` 0, `changes` 2, `cleared` 0. Both changes are this
plan's own: `missing_subjects` went from 0 to 12, and `r9_missing` gained
file-naming. What the plan did: the R9 row is explained under **Gaps** and
handed to the owner as this plan's Owner question 12; the `plan_sections` row
(a second bold phrase in Missing subject 10) was reworded; the `host_check` row
(Swift types per file shares a word with both swift and file-naming) is settled
by hosting it in swift and naming file-naming in the item and in this plan's
Owner question 7; step 1.3 was re-run (`run_gaps.py --hints`), which saved the
report again.

Hand-off check, after the plan's final edit:

- unmeasured.py implementing/language: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check implementing/language: unchanged, exit 0; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 0; gap_total_rows 0; measured_total 0; missing_subjects 12; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 6fed7eff71c49e048128f60230a154dbd7f6245d
- run_gaps.py --check-homes implementing/language: check_homes [] (exit 0)
- run_gaps.py --check-verdicts implementing/language: check_verdicts [] (exit 0)
- copy_check.py implementing/language: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result 0bf3640c00b5
- stage_status.py implementing/language: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

This plan cites artifacts in `cookbook/guidelines/implementing/skills-and-agents`
and `cookbook/guidelines/planning/code-quality`, whose areas are being planned
at the same time. It cites neither area's plan, so no plan hash is recorded.
