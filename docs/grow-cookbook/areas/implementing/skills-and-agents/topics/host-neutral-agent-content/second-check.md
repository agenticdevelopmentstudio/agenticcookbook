## registries-should-promote-agent-neutral-skills
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The paper states this as a recommendation ("should") and names Claude-to-Codex porting as the example.

## agents-md-made-for-any-tool
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## adopters-rewrite-skills-for-their-host
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: 12.2% is the customisation share, against 0.0% for evolution, in the paper's coding of 444 updated skills.

## superpowers-actions-not-tools
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says both that skills never name a specific tool and that this lets one body run on several hosts without edits.

## spec-compatibility-names-intended-product
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line sits under the specification's `compatibility` field heading.

## spec-most-skills-need-no-compatibility
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is a note in the `compatibility` section.

## claude-accepts-compatibility-without-acting
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The table row says Claude Code accepts the field but doesn't act on it.

## claude-specific-text-below-shared-import
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The section is about sharing one AGENTS.md with other tools, and its example uses a "## Claude Code" heading.

## wshobson-document-capability-gap
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source calls this a capability gap, not a portability problem.

## wshobson-actions-not-tools
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is a row in a table whose columns are "Don't write" and "Write instead".

## wshobson-hosts-differ-in-tool-vocabulary
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source names Codex's underlying GPT-5.x models.

## portability-defects-in-public-skills
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is category R6 of the study's defect taxonomy, with the same four checks.

## copilot-ignores-unrecognized-tools
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is on the Copilot custom agents configuration page and refers to an agent profile.

## spec-guide-name-particular-tools
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The particular tools or APIs are one of the listed things the agent wouldn't know.

## spec-guide-exact-command-when-fragile
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The example that follows gives an exact command and says not to modify it.

## anthropic-fully-qualified-mcp-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "always"; its format is ServerName:tool_name.

## mcp-tool-names-unique-only-per-server
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The strength matches (SHOULD). "latest" currently redirects to the 2026-07-28 version, which also says the server `name` SHOULD NOT be relied on for disambiguation.

## named-tool-in-context-file-raises-use
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The finding is stated in the paper's appendix A.2.

## openai-refer-to-tools-only-when-available
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both conditions, genuinely required and available, are in the source.

## client-guide-invocation-syntax-is-each-hosts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The guide is addressed to client implementers, so "up to you" means each client.

## defect-guideline-no-platform-assumptions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: G11 is in the study's guideline table. The 138,133 figure is not in the quote, but it is elsewhere in the same paper.

## superpowers-do-not-copy-model-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: `spawn_agent` is Codex's subagent call, and the source says to check against the current spawn allowlist.

## superpowers-do-not-edit-body-per-host
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source names the tool-mapping reference and the bootstrap injector as what a port adds.

## wshobson-one-source-with-adapters
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The shared source is specifically "the canonical Claude Code source format", which the claim leaves out.

## local-copies-miss-upstream-changes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The numbers and the "never locally updated" scope match.

## updated-copies-diverge-from-upstream
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The figures match. The paper measures this at the first post-adoption upstream update, using a 0.99 body-similarity threshold.

## one-body-behaviour-contract-rarely-changes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract says this holds across both customisation and evolution, from coding of 444 modifications.

## ruler-lists-drift-of-many-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both results are bullets in the README's list.

## superpowers-mapping-per-host
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source's "and/or" matches "or in both".

## superpowers-get-real-tool-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source adds that if the docs don't list the names, ask the model in a live session to list its tools.

## codex-host-settings-in-own-file
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The source says agents/openai.yaml configures "UI metadata in the ChatGPT desktop app", plus invocation policy and tool dependencies; the claim attributes the UI metadata to Codex. The separate file, invocation policy and tool dependencies are supported, so naming the ChatGPT desktop app for the UI metadata would fix it.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## openai-shared-guidance-plus-variant-references
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source's example is a deployment skill with one reference file per cloud provider.

## per-framework-compilation-raised-pass-rates
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The authors report gains on all four frameworks, +7.0 percentage points on average.

## compiled-format-does-not-transfer
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The three effects and their significance match (Kimi p=0.0063, GLM-5 p=0.857, DeepSeek-v4-flash p=0.2561).

## ruler-one-source-many-hosts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the README sentence.

## rulesync-generates-per-tool-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the README's description.

## agents-skills-directory-is-a-convention
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The guide says both that it is a widely-adopted convention and that the specification does not mandate where skills live.

## codex-scans-agents-skills
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source limits this to repositories, which the claim's "up to the repository root" implies.

## copilot-skill-directories
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three directories are listed for project skills. The cited URL now redirects to a new docs.github.com path.

## gemini-agents-skills-alias
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page calls it an interoperable path that remains compatible across AI tools.

## grok-build-loads-claude-and-codex-directories
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source lists the project and home paths for both.

## claude-follows-symlinked-skill-folders
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The three locations match. The page says plugin skills handle symlinks differently.

## codex-follows-symlinked-skill-folders
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## vscode-portable-but-features-vary
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence. The cited URL now redirects to /docs/agent-customization/agent-skills.

## git-checks-out-links-as-text-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: WebFetch cut the page off before this entry; the downloaded page has the sentence under `core.symlinks`.

## git-for-windows-disables-links-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page adds that support can be enabled with core.symlinks.

## anthropic-import-instead-of-link-on-windows
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is a constraint on choosing a CLAUDE.md symlink over the import.

## superpowers-missing-subagent-fallback
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This covers `subagent-driven-development`, which routes to `executing-plans`. The same row says `dispatching-parallel-agents` itself assumes a subagent tool.

## superpowers-native-tool-then-fallback
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The skill states the preference and the fallback condition in those terms.

## spec-state-prerequisites
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is one of the guide's tips for one-off commands; the next sentence points to `compatibility` for runtime-level requirements.

## superpowers-some-capabilities-are-essential
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The guide does call session-start injection "the one non-negotiable capability", but it is not the only one a host must have. Its checklist also marks file read/write/edit "Essential. No workaround." and shell commands "Essential.", and says a harness with neither a skill tool nor file-read cannot work.
- correction: refuted (quote-found yes, supports-claim partly); trust 64 -> 44; a rule citing it cannot carry MUST

## spec-name-and-description-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The validator code appends a separate error for each missing field.

## codex-requires-name-and-description
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The strength ("must") matches.

## claude-frontmatter-fields-all-optional
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the two sentences.

## spec-name-matches-directory
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is a bullet under the `name` field.

## claude-outside-only-spec-fields
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The table that follows covers claude.ai uploads, the Skills API and package_skill.py.

## claude-packaging-rejects-extra-fields
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page shows the resulting "Unexpected key(s) in SKILL.md frontmatter" error.

## reference-validator-rejects-extra-fields
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The code adds an error for any field not in ALLOWED_FIELDS.

## claude-ignores-unknown-fields-silently
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## spec-metadata-holds-extra-properties
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is under the `metadata` field; "can" matches the claim's strength.

## spec-allowed-tools-support-varies
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is under the `allowed-tools` field.

## codex-cli-omits-descriptions-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The version, product (Codex CLI) and "default" scope all match.

## codex-name-should-describe-the-task
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The advice is in the section on skill descriptions in Codex CLI.

## spec-relative-paths-from-skill-root
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the instruction.

## vscode-relative-paths
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the instruction.

## kimi-relative-paths
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is in the Kimi Code CLI skills documentation.

## claude-substitutes-its-own-variables
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both variables and both places match.

## anthropic-forward-slashes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## vscode-forward-slashes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## skills-ref-checks-frontmatter
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence follows `skills-ref validate ./my-skill` in the Validation section.

## gh-skill-validates-against-specification
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The command shown is `gh skill publish --dry-run`, introduced as using GitHub CLI. It also checks remote settings.

## skills-ref-is-for-demonstration
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the README's note.

## openai-validator-does-not-prove-quality
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## skills-need-evaluation-under-several-harnesses
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The authors also give long-trajectory failure modes from structured interfaces as a reason.

## harness-choice-changes-skill-benefit
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All six pass rates match. They are with-skills pass rates, as the claim says, not gains over a no-skill baseline.

## every-configuration-gained-from-skills
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The count, range and average match.

## small-ablation-gain-differs-by-harness
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Table 8 reports these as mean skill scores. The authors call the study underpowered, at 2 to 3 runs per harness (Codex 2, Gemini CLI 2).

## same-context-file-given-to-several-agents
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The file and agent pairings match.

## context-files-no-general-gain-across-agents
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says it holds for both LLM-generated and developer-committed files.

## anthropic-test-with-every-model-planned
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates both sentences.

## superpowers-transcript-proves-support
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source makes the transcript a MUST for a PR that adds a harness.

## wshobson-lints-for-host-tool-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The claim restates the sentence.

## wshobson-names-supported-hosts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The guide lists seven tools by name.
