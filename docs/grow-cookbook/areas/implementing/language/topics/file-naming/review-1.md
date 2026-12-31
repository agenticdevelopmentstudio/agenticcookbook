# Review: file-naming

## Findings

- `intro.md`, first paragraph ("then the name its language's published convention gives it, and only then the team's own style"): this order contradicts `should-follow-language-file-conventions`, which lets the project's own style guide replace the published convention, as `project-guide-beats-pep8` says and as step 2 of `naming-a-new-file-or-directory.md` repeats. A reader who takes only the intro would never let a project guide outrank PEP 8. This is the only place that states the order without the exception. Fix: add it, for example "then the name its language's published convention gives it, unless the project's own style guide replaces that, and only then the team's `file-name-style`".
- `rules.md`, `should-make-case-only-renames-through-git`: the SHOULD covers the method as well as the outcome ("so that Git records it: with `git mv` for a file, and in two renames through a temporary name for a directory…"), but `rationale.md` says "Any other way that leaves the new name recorded in Git serves the same end", so the method is not required. The rule's lines in `what-a-reviewer-looks-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md` test only the outcome, so all three are narrower than the rule: a rename recorded another way passes them and departs from the rule. A keyword that imposes a method nobody requires is also against `keywords-impose-no-method` and `must-describe-observable-behavior`. Fix: require only that Git records the rename, and give the commands as examples ("such as with `git mv` for a file, or in two renames through a temporary name for a directory or for a change Git has already missed"). The three lines then match as they stand.
- Lines that test less than their rule, two instances. (1) `should-name-files-for-their-contents`: the rule and its look-for line rule out an empty word such as `Util`, but the lines in `a-complete-review-must-establish.md` and `a-build-must-establish.md` leave that out, so a name such as `http_header_util.h` passes both bars and breaks the rule. Fix: add "and has no empty word such as `Util`" to both bars. (2) `should-check-import-case-automatically`: the rule and both bars want the check on, but the line in `what-a-reviewer-looks-for.md` catches only a check "the project turns off", so it misses one that the project's tools offer and nobody has enabled. Fix: "a check of import case that the project's tools offer and that is not on".
- `rationale.md`, **Existing names** ("Google's JavaScript guide has brand new files follow its style whatever their neighbors do, which is why the permission stops where renaming is feasible"): the reason is attributed to the wrong source. `google-js-new-files-use-guide` says nothing about whether renaming is feasible. The limit comes from `google-docs-match-existing-directory` ("not feasible to change everything") and `wordpress-match-existing-names` ("If you cannot change existing filenames"). The research also says the JavaScript statement is about code style as a whole and does not change the advice on names. Fix: credit the limit to the two documentation guides, and give the JavaScript guide as the source that pulls the other way, about code style in general, and so a reason not to make matching the neighbors a recommendation.

## Checked

- Citations: all 15 rules end with one citation. Every cited claim exists in `research.json` and is named by a verdict, none is a `-prior` claim, and no claim a verdict names is left uncited.
- Strength: the one MUST cites only `rails-file-names-must-match-constants`, `nextjs-page-and-route-files` and `rust-module-file-mirrors-path`, all confirmed by the second check. No rule citing a refuted claim is above SHOULD.
- `must-use-names-tools-require`: moving the Go, PowerShell, Java and unicorn claims to SHOULD and SHOULD NOT rules keeps the MUST at what its sources state, and the exception for another path covers Rust's `path` attribute.
- Refuted claims: Java, PowerShell, Ruby, Kotlin, Python, Biome, RuboCop, SwiftLint and ls-lint are used only for the half their quote covers. The Go suffix example, `git mv` for a file and the lint exemption do use the half the quote lacks. The second check found that text on the cited page each time and the rules are at SHOULD or SHOULD NOT, so criterion 3 is met.
- `may-match-existing-names-for-new-files`: MAY is right, since both documentation guides permit the older style and neither asks for it. The rename is in `renames.json` and in `rule_aliases`.
- Slot: `file-name-style` is declared with a range and no default, is named by its rule, and no rule fixes its value. The text proposes none of what the owner ruled out: kebab-case as the default, a ban on hyphens in directory names, or a list of root files.
- Owner's homes: .NET identifier casing, directory contents, the Swift file rules and the WSL tree are linked and not restated. All five related ids resolve to the guidelines the text names.
- Overlap: no two rules require the same practice. The rules split out of one verdict (tool-read names, import case, lint exemption) each require something different.
- Departures: every SHOULD and SHOULD NOT rule has a reason to depart in the rule or the rationale.
- Coverage: every rule has one line in the look-for part and in each bar. Apart from the findings above, these lines match their rules in width.
- How-to, tools and examples: each says it is informative and states no requirement. The rename commands follow the cited sources, and the tools table agrees with the research.
- References: every source URL a claim cites is in both `references.md` and the frontmatter, with none extra, and the part marks them informative.
- Frontmatter: the summary says what the text covers and when it applies; tags and related fit. Empty `platforms` suits a guideline for any language, as in `code-quality/naming`.
- `guidelines roles check`: ok, 15 rules, no findings.
- `cookbook-project check` exits 1, with no error naming this topic's text. It reports generated indexes out of date, and this new guideline has no entry in `cookbook/index.json` yet; the author may not edit those files, so this is for the orchestrator to regenerate. Its other errors are in the siblings `swift`, `debug-mode` and `feature-flags`.

## Lint

`cookbook-project guidelines lint cookbook/guidelines/implementing/language/file-naming`: `adc.guideline.implementing.language.file-naming: no formatting problem`, exit 0, no errors and no warnings.

lint: clean

verdict: fail
