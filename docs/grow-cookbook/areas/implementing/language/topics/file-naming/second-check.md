## rails-file-names-must-match-constants
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The "because the autoloader finds constants by file name" clause is not in the quote, but it is the subject of the cited page (Rails' autoloading guide).

## powershell-module-directory-must-match
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only the directory-name requirement. That a module breaking it is not recognised comes from an unquoted sentence just before: "If a module is not well-formed, Windows PowerShell does not recognize it as a module." Adding that sentence to the quote would cover the claim.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## nextjs-page-and-route-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states the public-route condition directly, and it shows the reserved names page and route carrying meaning.

## go-file-name-suffix-is-a-constraint
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is only the second half of the sentence and never mentions file names or the patterns. The unquoted first half has them: "If a file's name, after stripping the extension and a possible _test suffix, matches any of the following patterns: *_GOOS *_GOARCH *_GOOS_GOARCH". The source supports the claim if the quote is extended. Checked in the full page text, because WebFetch cut the page off before this passage.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## rust-module-file-mirrors-path
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The preceding sentence confirms the external-file scope: "A module without a body is loaded from an external file."

## java-host-may-enforce-file-name
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote stops before its conditions and never says "public". The source applies it "If and only if packages are stored in a file system", and if the type is either declared public or referred to by code in other compilation units of its package. The claim omits the file-system condition and the second trigger.
- correction: refuted (quote-found yes, supports-claim partly); trust 90 -> 70; a rule citing it cannot carry MUST

## unicorn-tool-required-exceptions
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only the remark about tools needing special names. The exemption is in unquoted text on the same page about the `ignore` option: "This option lets you ignore those files or directories."
- correction: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

## pep8-module-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote covers every part of the claim at the same "should" strength.

## project-guide-beats-pep8
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states the precedence. The "so ... not binding" clause is a fair inference for PEP 8 but does not establish the same for other owners' guides.

## kotlin-single-class-file-name
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only the single-class case. The rule for other files is in the unquoted sentences that follow: "choose a name describing what the file contains ... Use upper camel case".
- correction: refuted (quote-found yes, supports-claim partly); trust 87 -> 67; a rule citing it cannot carry MUST

## android-kotlin-file-name
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only the single-class case. The next, unquoted sentence covers other files and has an exception the claim omits: "apply PascalCase (camelCase is acceptable if the filename is plural)".
- correction: refuted (quote-found yes, supports-claim partly); trust 85 -> 65; a rule citing it cannot carry MUST

## ruby-snake-case-files
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers files only. Directories are in a separate, unquoted rule on the same page: "Use snake_case for naming directories, e.g. lib/hello_world/hello_world.rb."
- correction: refuted (quote-found yes, supports-claim partly); trust 76 -> 56; a rule citing it cannot carry MUST

## angular-hyphenated-file-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states the rule directly.

## google-swift-file-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source qualifies the rule with "In general", which the claim drops; the meaning is unchanged.

## dotnet-conventions-are-adaptable
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says the conventions are "not an authoritative list", which backs "not as a requirement".

## kotlin-name-describes-file
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The claim is written as a rule for files in any language, but the source states it only as a Kotlin coding convention. The wording matches otherwise; attributing the claim to Kotlin's conventions would fix it.
- correction: refuted (quote-found yes, supports-claim partly); trust 86 -> 66; a rule citing it cannot carry MUST

## angular-name-describes-contents
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both halves of the claim are in the quote.

## cpp-specific-file-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "In general, make your filenames very specific". Checked in the full page text, because WebFetch cut the page off before this section.

## pep8-project-consistency
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states the ranking. The page then ranks consistency within one module or function highest of all.

## cpp-follow-project-file-convention
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three parts of the claim are in the quote. Checked in the full page text, because WebFetch cut the page off before this section.

## js-follow-project-file-convention
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Lowercase is a "must" in the source; the claim's "allows lowercase names" is slightly weaker but not wrong.

## reviewer-style-matches-codebase
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The preceding sentence limits this to style points "not in the style guide", which matches the claim's scope.

## angular-consistency-over-guide
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The rule is about consistency inside a single file, as the claim says; it does not address consistency of file names across a project.

## google-docs-match-existing-directory
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source limits the exception to directories already using underscores and adds "in all other situations, use hyphens".

## wordpress-match-existing-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The "first asks" step is implied by the quote's "If you cannot change existing filenames" and stated in the sentence before it.

## google-js-new-files-use-guide
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The final clause of the claim is the researcher's inference, and a fair one. Checked in the full page text, because WebFetch cut the page off before section 8.4.2.

## windows-do-not-assume-case-sensitivity
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Every part of the claim is in the quote.

## azure-avoid-case-conflicts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote gives both the advice and the setting that prevents such pushes.

## case-only-second-file-overwrites
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states both outcomes. The page notes these systems are case-insensitive "by default".

## git-clone-loses-colliding-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The version is not in the quote, but the cited document is the Git 2.20 Release Notes, under "Updates since v2.19".

## apfs-case-insensitive-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states both platforms directly. The page is an archived Apple document from 2018.

## linux-case-sensitive-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quoted bullet sits under the page's "Standard behavior:" heading.

## ext4-casefold-per-directory
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentences confirm it is switched on per directory with the +F attribute on an empty directory, and that the filesystem needs the casefold feature.

## go-modules-forbid-case-collisions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states both the rule and its reason. Checked in the full page text, because WebFetch cut the page off before this section.

## atlassian-rename-colliding-path
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only renaming or removing a path. The alternative is in an unquoted sentence soon after: "you will need to clone and work on this repo in a case-sensitive environment instead."
- correction: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

## hanselman-linux-only-build-failure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote gives the merge, the separation on Linux and the failure. The passing builds are stated elsewhere on the page: "The build was working great on Windows and Mac...but failing on Linux."

## typescript-consistent-import-casing
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports the behaviour and its reason but not "on by default". The entry's separate metadata, outside the quote, says "Default: true". Checked in the full page text, because WebFetch cut the page off before this entry.
- correction: refuted (quote-found yes, supports-claim partly); trust 90 -> 70; a rule citing it cannot carry MUST

## vercel-import-case-fails-on-linux
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The preceding sentence supplies the Linux link: "Vercel builds run on a case-sensitive Linux filesystem." In a direct download the cited URL redirected to vercel.com/docs/deployments/troubleshoot-a-build#module-not-found-errors, so the citation may need updating.

## python-import-is-case-sensitive
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote begins at "Else" and omits the PYTHONCASEOK condition and the case-insensitive-platform scope. Both are in unquoted text just before it: "If the PYTHONCASEOK environment variable exists, same as before: silently accept the first case-insensitive match".
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## eslint-import-case-check
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states the default and the file-system condition.

## git-ignorecase-remembers-old-name
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only Git keeping the recorded name. That clone and init set the option is in an unquoted sentence that follows: "The default is false, except git-clone or git-init will probe and set core.ignoreCase true if appropriate when the repository is created."
- correction: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST

## git-mv-records-case-rename
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only plain mv going unnoticed. What git mv does is in an earlier, unquoted sentence: "This command both changes the file in the filesystem and stages the change in Git". The source also ties the plain-mv behaviour to core.ignoreCase.
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

## two-step-directory-case-rename
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page follows the quote with the commands git mv foo foo2, then git mv foo2 FOO.

## vercel-temporary-name-rename
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states the fix directly. In a direct download the cited URL redirected to vercel.com/docs/deployments/troubleshoot-a-build.

## git-do-not-modify-ignorecase
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "This variable" in the quote is core.ignoreCase; the text is in that option's entry.

## wsl-ignorecase-false-warning
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "This option" in the quote is core.ignorecase, named in the lines directly above.

## vercel-ignorecase-does-not-repair
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both halves of the claim are in the quote. In a direct download the cited URL redirected to vercel.com/docs/deployments/troubleshoot-a-build.

## pre-commit-check-case-conflict
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the hook's own description in the project's README.

## dotnet-tools-enforce-conventions
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers tools and code analysis but not CI. That is in an unquoted sentence later in the same section: "Then, each CI build notifies developers when they violate any of the rules."
- correction: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

## unicorn-filename-case
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports the check on file and directory names and the kebab-case default, but not the configurable parts. Those are in the page's unquoted options: case/cases, checkDirectories, directoryRoots and ignore.
- correction: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

## biome-filenaming-convention
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only the accepted names. That the rule is off is stated elsewhere on the page, unquoted: "This rule isn't recommended, so you need to enable it."
- correction: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

## rubocop-filename
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers snake_case and the shebang exception only. The page shows the other two parts outside the quote: "Enabled by default: Enabled" and "ExpectMatchingDefinition (default: false)". It also ignores .gemspec files, which the claim omits.
- correction: refuted (quote-found yes, supports-claim partly); trust 86 -> 66; a rule citing it cannot carry MUST

## swiftlint-file-name-opt-in
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers what the rule checks but not its default. The page's metadata, outside the quote, says "Enabled by default: No".
- correction: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

## stylecop-sa1649
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page adds limits the claim leaves out: partial classes and files with top-level statements are exempt, and the topLevelTypes setting decides which type counts as first.

## ruff-invalid-module-name
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the rule's "What it does" text, and the page heading gives the code N999.

## ls-lint-any-language
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only regex matching of file and directory names. The named cases are in an unquoted table on the page, and nothing I found on the cited page says the tool works for any language, so that part needs another source, such as the ls-lint home page or README (not checked).
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## rails-zeitwerk-check
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote states directly what the task checks.

## google-docs-lowercase-hyphens
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers hyphens and the search-engine reason only. Lowercase and easier finding come from the unquoted sentence before it: "Make file and directory names lowercase ... to make file searches easier and search results more useful."
- correction: refuted (quote-found yes, supports-claim partly); trust 70 -> 50; a rule citing it cannot carry MUST

## google-docs-lowercase-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote includes both the recommendation and the consistency exception.

## wordpress-lowercase-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The hyphen rule is qualified with "In general" and is worded for filenames; the lowercase rule covers files, folders and directories.

## google-ts-files-snake-case
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only snake_case files in Google's TypeScript guide. The cited page says nothing about Angular file names, so the comparison is unsupported; angular.dev/style-guide, cited by another claim, would be the source for that half.
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
