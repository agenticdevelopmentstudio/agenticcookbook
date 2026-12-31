## agents-md-at-root
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Heading of the page's "how to use" steps. Method, for every block in this report: I used WebFetch only for the two PyPI pages. Every other citation was downloaded directly with curl and its full text searched, then the passage around the quote was read.

## agents-md-no-required-fields
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the page's FAQ, word for word.

## study-no-significant-success-gain
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are in the paper's concluding text; the page served is v3 of 29 Sep 2026.

## study-cost-increase
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the abstract, which adds that it holds for both LLM-generated and developer-committed files.

## study-codex-faster-with-agents-md
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the abstract of v2; the body gives the same 28.64% median reduction.

## claude-project-file-locations
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Set up a project CLAUDE.md".

## codex-discovery-order
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the project-scope step; a separate global step reads the Codex home directory first.

## copilot-github-root-claude-md
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It directly follows the paragraph on AGENTS.md files, so "alternatively" means instead of AGENTS.md.

## claude-reads-agents-md-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page adds that .claude/CLAUDE.md and CLAUDE.local.md also count for the check, while ~/.claude/CLAUDE.md and the managed file do not.

## claude-windows-use-import
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "you or anyone who clones the repository"; the claim drops only the "you".

## claude-import-shares-agents-md
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Opening sentence of "Share one file with other coding tools".

## claude-specific-lines-below-import
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts found in the same section. The page then lists editing and Windows constraints to check before choosing the symlink.

## claude-edit-refuses-symlink
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The "Editing" constraint in the symlink section.

## agents-md-symlink-for-old-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The FAQ's answer on migrating existing docs, with the example AGENT.md linked to AGENTS.md.

## aaif-avoid-two-sources
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source offers it as a "maintenance principle", in a passage on duplicating existing documentation.

## vscode-shared-format-where-possible
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the AGENTS.md part of the reference page.

## codex-fallback-file-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The list is project_doc_fallback_filenames in the Codex configuration.

## gemini-file-name-setting
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page's example lists AGENTS.md, CONTEXT.md and GEMINI.md.

## claude-import-path-and-depth
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Import additional files".

## claude-import-loaded-in-full
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the "Size" bullet; the troubleshooting section repeats it.

## claude-external-import-approval
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page adds that declining keeps the imports disabled and the dialog does not return.

## copilot-cli-imports
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also limits references to files inside the repository, or the custom instructions directory for local instructions.

## copilot-cli-no-import-in-gemini-md
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Referencing other files".

## copilot-cli-reads-dot-claude
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: A row of the locations table; the "|" in the quote stands for the cell boundary.

## gemini-imports
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Modularize context with imports".

## gemini-import-depth
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The stated reason is to prevent infinite recursion.

## cursor-does-not-inline-references
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page calls the product Grok Build, not Cursor. I checked that cursor.com/docs/rules.md redirects (308) to this page, so "the Cursor rules page" holds only in that sense.

## grok-tui-reads-both-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says it covers the Terminal UI, and adds the files in .grok/rules/ to the list.

## kimi-symlinked-agents-md-bug
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: A bug-fix entry in the changelog; the cited URL now redirects to https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.

## claude-agents-md-version
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: A note directly under the AGENTS.md table.

## agentscribe-checks-drift
- quote-found: source-unreachable
- supports-claim: yes
- citation 1: unreachable
- result: refuted
- note: Refuted only because the cited page could not be read: both WebFetch and a direct download got PyPI's "A required part of this site couldn't load" page. PyPI's own JSON record for the package (https://pypi.org/pypi/agentscribe/json, version 0.1.0) holds both quoted lines and supports the claim, so citing that URL would fix it.
- correction: refuted (quote-found source-unreachable, supports-claim yes); trust 50 -> 10; a rule citing it cannot carry MUST

## ruler-generates-from-one-source
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote runs three README bullets together and drops the first bullet's label and the bullet marks; the words are otherwise exact.

## sync-claude-md-writes-wrappers
- quote-found: source-unreachable
- supports-claim: yes
- citation 1: unreachable
- result: refuted
- note: Refuted only because the cited page could not be read: both WebFetch and a direct download got PyPI's "A required part of this site couldn't load" page. PyPI's own JSON record for the package (https://pypi.org/pypi/sync-claude-md/json, version 1.0.1) holds the quote and supports the claim, so citing that URL would fix it.
- correction: refuted (quote-found source-unreachable, supports-claim yes); trust 52 -> 12; a rule citing it cannot carry MUST

## claude-exact-commands
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The commands are the first of four bullets; the source does not say the order is a ranking, so read "first" as list position.

## claude-what-to-hold
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Set up a project CLAUDE.md".

## agents-md-popular-sections
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: A list under step 2, "Cover what matters".

## claude-env-vars-example
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the example file under "Keep CLAUDE.md short"; the variable is required for the integration tests.

## ghblog-commands-early
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The post is largely about agents.md files that give an agent a specific persona or job, so its fit to a general repository file is an inference.

## study-files-prioritise-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are in the abstract of v2, dated 9 Aug 2026.

## claude-omit-architecture-and-layout
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Last row of the table under "What you can stop doing". Anthropic's memory page still lists project layout and architectural decisions as content, so its two pages disagree.

## study-overviews-do-not-help
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the abstract. The appendix adds that context files can act as effective overviews when a repository has no documentation.

## aaif-layout-only-when-not-obvious
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are in the post.

## claude-memory-lists-layout
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "When to add to CLAUDE.md".

## copilot-layout-in-generator-prompt
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the prompt text the page supplies, just before its ProjectLayout block.

## copilot-short-self-contained
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Writing effective custom instructions".

## claude-target-200-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The troubleshooting section words it more softly: files over 200 lines "may reduce adherence".

## study-length-no-effect
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The appendix also finds no correlation between resolution rate and file length.

## factorial-study-size-null
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract's wording is no detectable contrast "after multiple-testing correction". It adds that the size null has Bayes-factor support, while the position and architecture nulls are only failures to reject.

## humanlayer-irrelevant-content-ignored
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is HumanLayer's own assertion, made about Claude Code's harness.

## codex-32-kib-limit
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The limit can be raised in the configuration.

## kimi-32-kb-warning
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The code adds a warning when the combined size is over the constant, and still returns the content in full.

## copilot-review-1000-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Given as a best practice in the Copilot code review tutorial.

## copilot-two-pages-in-prompt
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the Limitations block of the generator prompt.

## cursor-500-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page calls the product Grok Build; it is "the Cursor rules page" only through the cursor.com redirect, which I checked. The advice is about rules, not AGENTS.md by name.

## claude-4-mib-skip
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page adds that path-scoped rules and CLAUDE.md files in subdirectories have a smaller per-file limit of their own.

## humanlayer-line-counts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The same passage says Anthropic has no official length recommendation, which the current Anthropic page contradicts.

## claude-windows-symlink-text-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The "Windows" constraint in the symlink section.

## git-symlinks-false-plain-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The core.symlinks entry of the git-config manual.

## git-for-windows-symlinks-off
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page's "Short version" paragraph.

## windows-symlink-right-admins
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page sits in Microsoft's "previous versions" archive for Windows 10.

## claude-md-hides-agents-md
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: A row of the defaults table. The next row covers a CLAUDE.md that imports AGENTS.md, in which case both are read.

## claude-verify-loaded
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Either approach" refers to the import and the symlink described just above; the check is run in the next session.

## codex-verify-setup
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: First of several checks under "Verify your setup".

## aaif-test-nested-behaviour
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the part on one file or several.

## copilot-cli-no-precedence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "How multiple instruction files interact".

## vscode-no-universal-precedence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Resolve conflicting instructions".

## claude-contradictions-arbitrary
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the "Consistency" bullet, and repeated in troubleshooting for conflicts across files.

## vscode-omit-linter-rules
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: One of the page's writing tips.

## cursor-omit-style-guides
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page calls the product Grok Build; it is "the Cursor rules page" only through the cursor.com redirect, which I checked.

## claude-hard-limits-in-hooks
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "CLAUDE.md vs auto memory".

## vscode-instructions-no-guarantee
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the page's introduction.

## csa-treat-files-as-code
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The research note's own recommendation; the enforced controls it names are permissions, sandboxes and managed policy.

## aaif-no-credentials
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source's sentence ends "simply to save an agent from asking for them", which gives a motive the claim leaves out.

## claude-personal-preferences-elsewhere
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Set up a project CLAUDE.md"; the page points personal project preferences to CLAUDE.local.md.

## vscode-personal-preferences-elsewhere
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Manage project and personal instructions".

## csa-poisoned-file-can-act
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the note's opening summary.

## nvidia-trusted-context-attack
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The post presents work by the NVIDIA AI Red Team; the vulnerability it demonstrates was in OpenAI Codex.

## kimi-agents-md-is-reference-data
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The prompt template also tells the model to follow the file's "genuine project guidance", which the claim leaves out.

## gemini-untrusted-folder
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: First item in the page's list of what is disabled in an untrusted workspace.

## study-omit-generated-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the introduction of v3.

## humanlayer-avoid-auto-generating
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In the post's closing summary; earlier in the text it says "one of the highest leverage points".

## claude-trim-generated-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "Keep CLAUDE.md short", on not having to write the file from scratch.
