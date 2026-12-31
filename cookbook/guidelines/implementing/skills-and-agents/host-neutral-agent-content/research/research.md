# Research: host-neutral-agent-content

Researched 2026-12-31 against base commit aa795f10ce224ad149e5a5a057d40af76d33ffaa. The claims, with their sources, quotes and scores, are in `research.json`. The brief listed no rules to verify, so every rule named here is new or a slot. A "host" is one agent command-line tool.

## Best practices

- **Write for any agent** (`should-write-for-any-agent`, SHOULD).
  - A study of reused skills recommends agent-neutral designs, having often seen skills written for one agent and later ported to others (`registries-should-promote-agent-neutral-skills`).
  - The cost shows in the copies: 12.2% of sampled customisations repackage a skill for its host, usually by rewriting frontmatter or swapping local tools (`adopters-rewrite-skills-for-their-host`).
- **Name exact external tools** (`should-name-exact-external-tools`, SHOULD). This is the other half of *name the action* under *The expert's view*. The two do not conflict: one is about a host's built-in tools, the other about commands, libraries and MCP tools, which do not depend on the host.
  - The Agent Skills guide lists the particular tools or APIs to use among the things a skill should tell the agent (`spec-guide-name-particular-tools`). It asks for prescriptive steps where an operation is fragile (`spec-guide-exact-command-when-fragile`).
  - OpenAI limits this: refer to a tool only when the workflow needs it and the target environment has it (`openai-refer-to-tools-only-when-available`).
- **State what the content needs.** Prerequisites belong in `SKILL.md`, not in an assumption about the environment (`spec-state-prerequisites`). This supports `should-state-a-condition-and-fallback-for-host-only-capabilities`.
- **Run the content in each host it claims to support** (`should-run-content-in-each-supported-host`, SHOULD).
  - The SkillsBench authors ask for evaluation under several harnesses (`skills-need-evaluation-under-several-harnesses`).
  - Anthropic says to test with every model the author plans to use (`anthropic-test-with-every-model-planned`).
- **Do not hardcode model names** (`should-not-hardcode-model-names`, SHOULD NOT). A study of 138,133 skill files makes this a guideline, along with platform paths and OS commands (`defect-guideline-no-platform-assumptions`).
- **What stays in the shared body.** Edits to copied skills mostly fit them to local environments. How a skill talks to the user, watches state and recovers from failure rarely changes (`one-body-behaviour-contract-rarely-changes`). That suggests the behaviour belongs in the body and the environment in an addition.

## Known solutions

- **Ways to serve several hosts from one source** (`should-choose-a-host-sharing-mechanism`, slot `host-sharing-mechanism`). The sources support having one source and fix no mechanism.

  | Mechanism | What supports it | Where it breaks |
  |---|---|---|
  | A shared directory, `.agents/skills/` | A convention, not part of the specification (`agents-skills-directory-is-a-convention`); documented by Codex, Copilot and Gemini CLI | Claude Code documents only its own directories |
  | A host reading another host's directory | Copilot (`copilot-skill-directories`), Grok Build (`grok-build-loads-claude-and-codex-directories`) | Only the hosts that chose to |
  | A symlinked skill folder | Claude Code (`claude-follows-symlinked-skill-folders`), Codex (`codex-follows-symlinked-skill-folders`) | Windows clones, below |
  | A generated copy per host | Ruler (`ruler-one-source-many-hosts`), Rulesync (`rulesync-generates-per-tool-files`), adapters (`wshobson-one-source-with-adapters`) | A copy is stale until it is generated again |

- **Hand-kept copies drift** (`should-keep-one-shared-body`, SHOULD).
  - Of reused skills never updated locally, 40.2% missed an upstream change (`local-copies-miss-upstream-changes`).
  - Where both sides changed, 62.3% diverged (`updated-copies-diverge-from-upstream`).
  - These are copies from a registry, not forks per host, so applying the figures to forks is an inference.
- **A separate copy is justified when it is generated** (`may-generate-host-copies-from-one-source`, MAY).
  - SkCC reports higher pass rates for skills compiled per framework (`per-framework-compilation-raised-pass-rates`), and different effects of one compiled format on different models (`compiled-format-does-not-transfer`).
  - The authors tested their own tool, and the compiled skills also gained safety constraints. This supports MAY, not SHOULD.
- **What has been measured across agents.**
  - SkillsBench: every one of 18 model-harness configurations gained from curated skills (`every-configuration-gained-from-skills`), and the same model gained differently under different harnesses (`harness-choice-changes-skill-benefit`).
  - LH-Bench: a small, underpowered ablation points the same way (`small-ablation-gain-differs-by-harness`).
  - Context files: the same file was given to several agents (`same-context-file-given-to-several-agents`), with no general gain in success and a higher cost (`context-files-no-general-gain-across-agents`). Naming a tool in the file raised its use (`named-tool-in-context-file-raises-use`).
  - **Not measured:** nothing found compares neutral wording with host-specific wording of the same content. That advice is practitioner opinion.
- **Checking tools** (`should-validate-against-the-specification`, SHOULD).
  - `skills-ref validate` checks frontmatter and naming (`skills-ref-checks-frontmatter`), though its README calls it a demonstration (`skills-ref-is-for-demonstration`). `gh skill publish --dry-run` checks against the same specification (`gh-skill-validates-against-specification`).
  - Neither runs the skill. OpenAI says of its own validator that it does not prove good decisions (`openai-validator-does-not-prove-quality`).
- **Scanning for host assumptions** (`should-scan-shared-content-for-host-assumptions`, SHOULD). The 138K-file study looks for model names, platform paths, platform tool calls and OS commands (`portability-defects-in-public-skills`). One project lints for Claude tool names (`wshobson-lints-for-host-tool-names`).

## Platform guidelines

- **Required fields** (`must-include-name-and-description`, MUST).
  - The standard's validator reports either field missing as an error (`spec-name-and-description-required`), and OpenAI says the file must include both (`codex-requires-name-and-description`). `name` must match the directory (`spec-name-matches-directory`).
  - Claude Code requires neither (`claude-frontmatter-fields-all-optional`), so a skill can work there and be invalid elsewhere.
- **Prefer the specification's fields** (`should-prefer-specification-fields`, SHOULD). As of 2026-12-31 they are `name`, `description`, `license`, `compatibility`, `metadata` and the experimental `allowed-tools`.
  - Anthropic says only these can be used outside Claude Code (`claude-outside-only-spec-fields`), and its packaging refuses others (`claude-packaging-rejects-extra-fields`). So does the reference validator (`reference-validator-rejects-extra-fields`).
  - Extra properties go in `metadata` (`spec-metadata-holds-extra-properties`).
  - The strength is SHOULD: the specification does not forbid extra fields, and hosts document extensions of their own.
- **Do not rely on an extension field** (`should-not-rely-on-an-extension-field`, SHOULD NOT).
  - Claude Code ignores an unknown field without an error (`claude-ignores-unknown-fields-silently`). Support for `allowed-tools` may vary (`spec-allowed-tools-support-varies`), as do optional features generally (`vscode-portable-but-features-vary`).
  - A control the skill needs to be correct or safe can therefore vanish unseen. That conclusion is an inference from these claims.
- **Paths** (`should-use-relative-paths-for-bundled-files`, `should-use-forward-slashes-in-paths`, both SHOULD).
  - The specification, VS Code and Kimi Code CLI all ask for relative paths (`spec-relative-paths-from-skill-root`, `vscode-relative-paths`, `kimi-relative-paths`). `${CLAUDE_SKILL_DIR}` is Claude Code's own substitution (`claude-substitutes-its-own-variables`), so it belongs in content for that host.
  - Anthropic and VS Code ask for forward slashes (`anthropic-forward-slashes`, `vscode-forward-slashes`).
- **Symlinks on Windows** (`should-not-depend-on-symlinks-in-windows-clones`, SHOULD NOT).
  - With `core.symlinks` false, Git writes a link as a small text file (`git-checks-out-links-as-text-files`). Git for Windows disables links by default (`git-for-windows-disables-links-by-default`), except where it detects Developer Mode.
  - Anthropic says to use an import instead when anyone clones on Windows (`anthropic-import-instead-of-link-on-windows`).
- **Content about one agent marks itself** (`should-mark-content-for-one-agent`, SHOULD).
  - The `compatibility` field can name the intended product (`spec-compatibility-names-intended-product`), and most skills do not need it (`spec-most-skills-need-no-compatibility`).
  - Claude Code does not act on the field (`claude-accepts-compatibility-without-acting`), so the body should say it too.
- **Host settings live outside the shared body** (`should-put-host-differences-in-additions`, SHOULD). Codex keeps its own in `agents/openai.yaml` (`codex-host-settings-in-own-file`). Anthropic puts Claude-specific text below the shared import (`claude-specific-text-below-shared-import`).
- **MCP tools.** Anthropic asks for fully qualified names (`anthropic-fully-qualified-mcp-names`). The protocol leaves prefixing to each client (`mcp-tool-names-unique-only-per-server`), so naming the server and the tool is safer than copying one host's prefixed form.
- **Names that describe the task** (`should-give-skills-names-that-describe-the-task`, SHOULD). Codex CLI now lists names without descriptions by default (`codex-cli-omits-descriptions-by-default`), and OpenAI says to put the task in the name (`codex-name-should-describe-the-task`).
- **Invocation syntax** (`should-not-write-one-hosts-invocation-syntax`, SHOULD NOT). The standard's client guide leaves `/skill-name` or `$skill-name` to each client (`client-guide-invocation-syntax-is-each-hosts`). The rule for authors is an inference.
- **The format's intent.** AGENTS.md was named to work for anyone (`agents-md-made-for-any-tool`). It gives no rule on wording.
- **Copilot** ignores unrecognized names in an agent profile's tools field (`copilot-ignores-unrecognized-tools`). A wrong name there does no harm, and gives no sign either.

| Host | Project skill directories documented on 2026-12-31 | Claim |
|---|---|---|
| Codex | `.agents/skills` | `codex-scans-agents-skills` |
| Copilot | `.github/skills`, `.claude/skills`, `.agents/skills` | `copilot-skill-directories` |
| Gemini CLI | `.gemini/skills`, `.agents/skills` | `gemini-agents-skills-alias` |
| Grok Build | also `.claude/skills`, `.codex/skills` | `grok-build-loads-claude-and-codex-directories` |
| Claude Code | `.claude/skills` | `claude-follows-symlinked-skill-folders` |

## The expert's view

These come from two projects that ship one skill set to several hosts. They are experience, not measurement, so none is above SHOULD.

- **Name the action, not the host's tool** (`should-name-the-action-not-the-host-tool`, SHOULD).
  - Superpowers never names a specific tool, and credits that for one body running on every host (`superpowers-actions-not-tools`).
  - The wshobson/agents guide writes "Search for pattern X." where others name a tool (`wshobson-actions-not-tools`). Its reason is that hosts differ in tool vocabulary (`wshobson-hosts-differ-in-tool-vocabulary`), a statement OpenAI's documentation was not found to confirm.
- **Keep one body, and put the translation beside it.**
  - Do not edit a skill to fit a host (`superpowers-do-not-edit-body-per-host`). Keep real tool names in a file per host (`superpowers-mapping-per-host`), taken from the host and never invented (`superpowers-get-real-tool-names`).
  - OpenAI's skill-creator shows the same shape for variants such as cloud providers (`openai-shared-guidance-plus-variant-references`).
  - Ruler's maintainers list inconsistent guidance and duplicated effort as the cost of separate files (`ruler-lists-drift-of-many-files`).
- **A capability only one host has** (`should-state-a-condition-and-fallback-for-host-only-capabilities`, SHOULD). The evidence does not support an absolute "never".
  - Prefer the native tool, and fall back when there is none (`superpowers-native-tool-then-fallback`).
  - Without subagents, do the work inline or report the gap, and never invent a call (`superpowers-missing-subagent-fallback`).
  - With no equivalent, document the constraint in the body (`wshobson-document-capability-gap`).
  - Some capabilities have no fallback, and then the host is not supported (`superpowers-some-capabilities-are-essential`).
- **Say which hosts are supported** (`should-name-the-supported-hosts`, slot `supported-hosts`). One project names its seven (`wshobson-names-supported-hosts`). No source fixes which hosts or how many; the team chooses.
- **Prove support with a run.** Superpowers accepts a new host only with a session transcript (`superpowers-transcript-proves-support`). That binds its own contributors, so the general rule stays SHOULD.
- **What people get wrong:** copying a model name from a skill into a call (`superpowers-do-not-copy-model-names`), taking a file that loads for one that works, and trusting a field that the host ignores.
