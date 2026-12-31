---
id: 049f1f69-2051-4070-9d55-842eb2116cf8
title: "Host-neutral agent content"
type: guideline
version: 1.0.0
status: draft
language: en
created: 2026-12-31
modified: 2026-12-31
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How to write skills, instructions and other agent content that more than one agent tool or product (a host) loads: describing actions instead of one host's tools, naming exact external tools, one shared body with an addition per host, ways to share it, conditions and fallbacks for capabilities only some hosts have, portable SKILL.md frontmatter and paths, and checking the content in each supported host. Applies when writing, porting or reviewing agent content meant for several hosts."
platforms: []
tags:
  - agents
  - skills
  - portability
  - authoring
depends-on: []
related:
  - 5aad79dd-4d0e-463e-8059-39da2fef63b3
  - dccc22a6-94f3-4cfc-8b30-bae18c56f6f0
  - fe0daac0-1ba7-4c93-a47e-e42e75612cf6
  - 8b9def90-2153-45ba-9dcc-fa2aa3bf745e
  - e8870c2b-ae55-4e48-a4e7-081d65f27418
  - 4f4ed7a2-a26f-40f2-b863-51715b5c470c
  - e858e124-8774-450f-ab7a-9b27a6965660
  - 5358bc26-ea8f-4dd0-94d1-22dc1c6ad291
references:
  - https://arxiv.org/html/2607.00911
  - https://agentskills.io/skill-creation/using-scripts.md
  - https://agentskills.io/skill-creation/best-practices.md
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
  - https://arxiv.org/html/2602.12670v4
  - https://arxiv.org/html/2608.08453
  - https://arxiv.org/html/2603.22744v2
  - https://arxiv.org/html/2602.11988
  - https://arxiv.org/html/2605.03353
  - https://raw.githubusercontent.com/intellectronica/ruler/main/README.md
  - https://raw.githubusercontent.com/dyoshikawa/rulesync/main/README.md
  - https://raw.githubusercontent.com/wshobson/agents/main/docs/authoring.md
  - https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-skills
  - https://agentskills.io/specification.md
  - https://raw.githubusercontent.com/agentskills/agentskills/main/skills-ref/README.md
  - https://raw.githubusercontent.com/agentskills/agentskills/main/skills-ref/src/skills_ref/validator.py
  - https://learn.chatgpt.com/docs/build-skills
  - https://code.claude.com/docs/en/skills.md
  - https://docs.github.com/en/copilot/reference/custom-agents-configuration
  - https://code.visualstudio.com/docs/copilot/customization/agent-skills
  - https://code.claude.com/docs/en/memory.md
  - https://raw.githubusercontent.com/openai/codex/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md
  - https://agents.md/
  - https://modelcontextprotocol.io/specification/latest/server/tools
  - https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md
  - https://moonshotai.github.io/kimi-cli/en/customization/skills.html
  - https://agentskills.io/client-implementation/adding-skills-support.md
  - https://geminicli.com/docs/cli/skills/
  - https://docs.grok.com/build/agents-window/skills
  - https://git-scm.com/docs/git-config
  - https://gitforwindows.org/symbolic-links
  - https://raw.githubusercontent.com/obra/superpowers/main/docs/porting-to-a-new-harness.md
  - https://raw.githubusercontent.com/obra/superpowers/main/skills/using-git-worktrees/SKILL.md
  - https://raw.githubusercontent.com/obra/superpowers/main/AGENTS.md
  - https://raw.githubusercontent.com/obra/superpowers/main/skills/using-superpowers/references/codex-tools.md
approved-by: ""
approved-date: ""
triggers:
  - skill-authoring
  - code-review
---

# Host-neutral agent content

Content that several hosts load is written once, for any of them: it describes the action it wants, not a host's built-in tool for it. What differs by host is kept beside the shared text, except a condition, fallback or constraint, which stays in it. A run in each supported host shows that the content works there.

It covers skills, instructions and other text written for agents that more than one host can load: its wording, its one shared body and the additions for each host, the ways to share it, the frontmatter and paths of a shared skill, and how it is checked. A host is an agent tool or product that loads the content, such as Claude Code, Codex or VS Code. Shared content is content meant for more than one host, and a shared skill is a skill meant for more than one. The root instruction file, each host's own files, keys and fields, general skill authoring, and installing into a user's directories each have their own guideline, linked under References.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping the MUST rule, keeping every SHOULD and SHOULD NOT rule or recording why the content departs from it, and treating a MAY rule as permission.

## Rules

### Who the content is for

- **should-write-for-any-agent**: Content for agents SHOULD either be written for any agent or say in its own text which product it is meant for, such as with a heading that names the host. A skill can also name the product in its `compatibility` field, which most skills do not need and which not every host acts on. (claims: registries-should-promote-agent-neutral-skills, agents-md-made-for-any-tool, adopters-rewrite-skills-for-their-host, spec-compatibility-names-intended-product, spec-most-skills-need-no-compatibility, claude-accepts-compatibility-without-acting, claude-specific-text-below-shared-import)
- **should-name-the-supported-hosts**: Shared content, or the collection it belongs to, SHOULD name the hosts it supports, which the team sets in `supported-hosts`. (claims: wshobson-names-supported-hosts, spec-compatibility-names-intended-product, anthropic-test-with-every-model-planned, skills-need-evaluation-under-several-harnesses)

### Wording

- **should-name-the-action-not-the-host-tool**: An instruction in shared content SHOULD describe the action it wants, such as "search for pattern X" or "invoke a skill", without naming a host's built-in tool or using one host's syntax for invoking a skill, such as `/skill-name` or `$skill-name`. The tools field of a Copilot agent profile is no such instruction: names it does not recognize are ignored there. (claims: superpowers-actions-not-tools, wshobson-actions-not-tools, wshobson-hosts-differ-in-tool-vocabulary, portability-defects-in-public-skills, copilot-ignores-unrecognized-tools, client-guide-invocation-syntax-is-each-hosts)
- **should-name-exact-external-tools**: Where the work needs a particular external tool, such as a command, an API or an MCP tool, and the target environment has it, shared content SHOULD name that tool exactly: an MCP tool together with its server, and the command for a fragile operation given exactly. (claims: spec-guide-name-particular-tools, spec-guide-exact-command-when-fragile, anthropic-fully-qualified-mcp-names, mcp-tool-names-unique-only-per-server, named-tool-in-context-file-raises-use, openai-refer-to-tools-only-when-available)
- **should-not-hardcode-model-names**: An instruction in shared content SHOULD NOT hardcode the name of a model, such as `gpt-4o`. (claims: defect-guideline-no-platform-assumptions, portability-defects-in-public-skills, superpowers-do-not-copy-model-names)
- **should-state-a-condition-and-fallback-for-host-only-capabilities**: Where shared content uses a capability that not every supported host has, it SHOULD make the use conditional on the capability and say what happens without it: a fallback, such as doing a subagent's work inline, or, where there is no equivalent, the constraint this puts on users of the other hosts. (claims: superpowers-missing-subagent-fallback, superpowers-native-tool-then-fallback, wshobson-document-capability-gap, spec-state-prerequisites, superpowers-some-capabilities-are-essential, openai-refer-to-tools-only-when-available)

### One source for several hosts

- **should-keep-one-shared-body**: Content that serves several hosts SHOULD have one shared body, with no copy of it edited by hand to fit a host. (claims: superpowers-actions-not-tools, superpowers-do-not-edit-body-per-host, wshobson-one-source-with-adapters, local-copies-miss-upstream-changes, updated-copies-diverge-from-upstream, one-body-behaviour-contract-rarely-changes, ruler-lists-drift-of-many-files)
- **should-put-host-differences-in-additions**: What differs from host to host, such as the real names of a host's tools or its own settings, SHOULD be kept in an addition for the host it concerns, outside the shared body, with every tool name taken from the host and none invented. A condition, fallback or constraint that `should-state-a-condition-and-fallback-for-host-only-capabilities` asks for stays in the shared body. (claims: superpowers-mapping-per-host, superpowers-get-real-tool-names, claude-specific-text-below-shared-import, codex-host-settings-in-own-file, openai-shared-guidance-plus-variant-references, superpowers-native-tool-then-fallback, wshobson-document-capability-gap)
- **may-generate-host-copies-from-one-source**: The copy or the files that a host needs MAY be generated from the one shared source. (claims: per-framework-compilation-raised-pass-rates, compiled-format-does-not-transfer, wshobson-one-source-with-adapters, ruler-one-source-many-hosts, rulesync-generates-per-tool-files)
- **should-choose-a-host-sharing-mechanism**: The team SHOULD set `host-sharing-mechanism`, the way the shared body reaches each supported host. The locations that hosts read vary, so one way does not always reach them all. (claims: agents-skills-directory-is-a-convention, codex-scans-agents-skills, copilot-skill-directories, gemini-agents-skills-alias, grok-build-loads-claude-and-codex-directories, claude-follows-symlinked-skill-folders, codex-follows-symlinked-skill-folders, ruler-one-source-many-hosts, rulesync-generates-per-tool-files, vscode-portable-but-features-vary)
- **should-not-depend-on-symlinks-in-windows-clones**: Where anyone clones the repository on Windows, shared content SHOULD NOT depend on a symbolic link kept in Git, which can be checked out there as a small text file; an import, where the host has one, can take the link's place. (claims: git-checks-out-links-as-text-files, git-for-windows-disables-links-by-default, anthropic-import-instead-of-link-on-windows)

### Shared skill files

- **must-include-name-and-description**: The `SKILL.md` frontmatter of a shared skill MUST have a `description` and a `name` that matches the name of its parent directory, although Claude Code makes both fields optional. (claims: spec-name-and-description-required, codex-requires-name-and-description, claude-frontmatter-fields-all-optional, spec-name-matches-directory)
- **should-prefer-specification-fields**: The frontmatter of a shared skill SHOULD have only the fields that the Agent Skills specification defines, with any other property placed under `metadata`. (claims: claude-outside-only-spec-fields, claude-packaging-rejects-extra-fields, reference-validator-rejects-extra-fields, spec-metadata-holds-extra-properties)
- **should-not-rely-on-a-field-a-host-may-ignore**: A shared skill SHOULD NOT rely on a frontmatter field that a supported host may ignore, such as a field the specification does not define, the experimental `allowed-tools`, or `compatibility`. (claims: claude-ignores-unknown-fields-silently, spec-allowed-tools-support-varies, vscode-portable-but-features-vary, claude-accepts-compatibility-without-acting)
- **should-give-skills-names-that-describe-the-task**: The name of a shared skill SHOULD describe its task, unless its users always mention the skill explicitly. A host can list skills without their descriptions, as Codex CLI does by default since version 0.176.0. (claims: codex-cli-omits-descriptions-by-default, codex-name-should-describe-the-task)
- **should-use-relative-paths-for-bundled-files**: A shared skill SHOULD refer to the files bundled with it by paths relative to the skill's root, where its `SKILL.md` is, and not through a variable that one host substitutes, such as Claude Code's `${CLAUDE_SKILL_DIR}`. (claims: spec-relative-paths-from-skill-root, vscode-relative-paths, kimi-relative-paths, claude-substitutes-its-own-variables)
- **should-use-forward-slashes-in-paths**: A path in shared content SHOULD be written with `/` separators, not with `\`. (claims: anthropic-forward-slashes, vscode-forward-slashes)

### Checking the content

- **should-validate-against-the-specification**: A shared skill SHOULD pass validation against the Agent Skills specification, such as with `gh skill publish --dry-run` of the GitHub CLI, or with `skills-ref validate`, which its owners offer as a demonstration. (claims: skills-ref-checks-frontmatter, spec-name-and-description-required, gh-skill-validates-against-specification, skills-ref-is-for-demonstration)
- **should-scan-shared-content-for-host-assumptions**: Shared content SHOULD be scanned for assumptions about one host or platform, such as the names of one host's tools, hardcoded model names and platform-specific paths. (claims: wshobson-lints-for-host-tool-names, portability-defects-in-public-skills, defect-guideline-no-platform-assumptions)
- **should-run-content-in-each-supported-host**: Shared content SHOULD be run in every host it claims to support, with each model it is planned for. A skill that passes a validator has not been shown to work. (claims: skills-need-evaluation-under-several-harnesses, harness-choice-changes-skill-benefit, every-configuration-gained-from-skills, small-ablation-gain-differs-by-harness, same-context-file-given-to-several-agents, context-files-no-general-gain-across-agents, anthropic-test-with-every-model-planned, superpowers-transcript-proves-support, openai-validator-does-not-prove-quality)

## Slots

- `supported-hosts`: the hosts that the shared content supports, named by `should-name-the-supported-hosts`; the team states it as a list of two or more hosts by name. It has no default.
- `host-sharing-mechanism`: the way the shared body reaches each supported host, named by `should-choose-a-host-sharing-mechanism`; the team states it as one or more of a directory that several hosts read, a symbolic link to the shared content, an import of the shared file where the host has one, and a copy or file generated for the host, saying which host each one serves. It has no default.

## Placing a piece of text

This section is informative: it shows one order of questions that leads to the places the rules give.

1. Does the text make sense for one product only? Then it is that product's content, and it says so.
2. Does it name something built into a host, such as a file-reading tool? Then the shared body describes the action, and the real name goes in that host's addition.
3. Does it name something outside every host, such as `git` or an MCP server's tool? Then the exact name stays in the shared body.
4. Does it use something that only some supported hosts have, such as subagents? Then the shared body carries the condition and the fallback or constraint.

An addition can be a file that maps actions to one host's tool names, a file that only that host reads, or a reference that the shared body links where it becomes relevant.

## Ways to share one body

This section is informative: it compares the ways the sources describe, as documented on 2026-12-31. Hosts change these often.

| Way | Documented for | Where it stops working |
|---|---|---|
| A directory several hosts read, such as `.agents/skills` | Codex, Copilot, Gemini CLI | A convention, not part of the specification; a host that does not read it needs another way |
| A host reading another host's directory, such as `.claude/skills` | Copilot, Grok Build | Only the hosts that chose to |
| A symbolic link to the skill folder | Claude Code, Codex | Windows clones where Git has links disabled |
| An import of the shared file | Claude Code, for its root instruction file | Hosts and kinds of content with no documented import |
| A copy or file generated per host | Tools such as Ruler and Rulesync | A copy is out of date until it is generated again |

## Examples

This section is informative; the texts illustrate the rules and are not required forms.

| In one host's terms | For any host |
|---|---|
| "Call the `Grep` tool with pattern X." | "Search for pattern X." |
| "Run `/release-notes`." | "Invoke the release-notes skill." |
| "Dispatch a subagent for each file." | "Where the host has subagents, dispatch one for each file; otherwise do the files one after another." |
| `${CLAUDE_SKILL_DIR}/scripts/check.py` | `scripts/check.py` |
| "Use the search tool." for an MCP tool | "Use the `search` tool of the `tickets` MCP server." |

## What a reviewer looks for

Review the shared text the change touches, the additions beside it, and the claims it makes about hosts.

- `should-write-for-any-agent`: content that works only for one product and does not say so in its own text, or says so only in `compatibility`.
- `should-name-the-supported-hosts`: shared content where neither it nor its collection names the hosts it supports, or where the names differ from `supported-hosts`.
- `should-name-the-action-not-the-host-tool`: an instruction in shared content that names a host's built-in tool, or that invokes a skill in one host's syntax.
- `should-name-exact-external-tools`: work that needs a particular external tool the target environment has, with the tool left vague, an MCP tool named without its server, or the command for a fragile operation not given exactly.
- `should-not-hardcode-model-names`: a model's name hardcoded in an instruction of shared content.
- `should-state-a-condition-and-fallback-for-host-only-capabilities`: a capability that some supported host lacks, used without a condition, or with no fallback stated or, where there is no equivalent, no constraint stated.
- `should-keep-one-shared-body`: a second copy of the shared body, edited by hand for one host.
- `should-put-host-differences-in-additions`: text in the shared body that differs from host to host, other than a condition, fallback or constraint, and a tool name in an addition that was invented and not taken from the host.
- `may-generate-host-copies-from-one-source`: a host's copy presented as generated that does not come from the one shared source; generating copies, or not, is no finding.
- `should-choose-a-host-sharing-mechanism`: shared content whose team has set no `host-sharing-mechanism`, or has set one that leaves out a supported host.
- `should-not-depend-on-symlinks-in-windows-clones`: a symbolic link kept in Git that shared content depends on, in a repository that someone clones on Windows.
- `must-include-name-and-description`: a shared skill whose frontmatter lacks `name` or `description`, or whose `name` differs from its parent directory's name.
- `should-prefer-specification-fields`: a frontmatter field of a shared skill that the specification does not define and that is not under `metadata`.
- `should-not-rely-on-a-field-a-host-may-ignore`: a shared skill that relies on a frontmatter field a supported host may ignore.
- `should-give-skills-names-that-describe-the-task`: a shared skill whose name does not describe its task, unless its users always mention it explicitly.
- `should-use-relative-paths-for-bundled-files`: a bundled file referred to by an absolute path, by a path relative to somewhere other than the skill's root, or through a variable that one host substitutes.
- `should-use-forward-slashes-in-paths`: a path in shared content written with `\`.
- `should-validate-against-the-specification`: a shared skill that has not been validated against the specification, or that does not pass.
- `should-scan-shared-content-for-host-assumptions`: shared content that nothing scans for assumptions about one host or platform.
- `should-run-content-in-each-supported-host`: a host claimed as supported with no run of the content there, a planned model with no run, or a validator's pass offered as proof that the content works.

## A complete review must establish

- `should-write-for-any-agent`: whether all content for agents is either written for any agent or says in its own text which product it is meant for
- `should-name-the-supported-hosts`: whether the shared content, or its collection, names the hosts it supports, and they are those in `supported-hosts`
- `should-name-the-action-not-the-host-tool`: whether every instruction in shared content describes its action without naming a host's built-in tool or using one host's syntax for invoking a skill
- `should-name-exact-external-tools`: whether every particular external tool that the work needs and the target environment has is named exactly, an MCP tool with its server and the command for a fragile operation given exactly
- `should-not-hardcode-model-names`: whether any instruction in shared content hardcodes a model's name
- `should-state-a-condition-and-fallback-for-host-only-capabilities`: whether every use of a capability that not every supported host has is conditional, and says the fallback or, where there is no equivalent, the constraint
- `should-keep-one-shared-body`: whether the content has one shared body and no copy of it edited by hand to fit a host
- `should-put-host-differences-in-additions`: whether everything that differs from host to host, other than a condition, fallback or constraint, is in an addition for the host it concerns, outside the shared body, and every tool name there was taken from the host, with none invented
- `may-generate-host-copies-from-one-source`: whether every copy or file presented as generated for a host comes from the one shared source
- `should-choose-a-host-sharing-mechanism`: whether the team has set `host-sharing-mechanism` and it covers each supported host
- `should-not-depend-on-symlinks-in-windows-clones`: whether, in a repository that anyone clones on Windows, shared content depends on a symbolic link kept in Git
- `must-include-name-and-description`: whether every shared skill has a `description` and a `name` that matches its parent directory's name
- `should-prefer-specification-fields`: whether the frontmatter of every shared skill has only fields the specification defines, with any other property under `metadata`
- `should-not-rely-on-a-field-a-host-may-ignore`: whether any shared skill relies on a frontmatter field that a supported host may ignore
- `should-give-skills-names-that-describe-the-task`: whether the name of every shared skill describes its task, or its users always mention the skill explicitly
- `should-use-relative-paths-for-bundled-files`: whether every reference to a bundled file is a path relative to the skill's root, with no variable that one host substitutes
- `should-use-forward-slashes-in-paths`: whether every path in shared content uses `/` separators
- `should-validate-against-the-specification`: whether every shared skill passes validation against the specification
- `should-scan-shared-content-for-host-assumptions`: whether the shared content has been scanned for assumptions about one host or platform
- `should-run-content-in-each-supported-host`: whether the content has been run in every host it claims to support, with each model it is planned for, and no validator's pass stands in for a run

## A build must establish

- `should-write-for-any-agent`: all content for agents is written for any agent or says in its own text which product it is meant for, or the reason is recorded
- `should-name-the-supported-hosts`: the shared content, or its collection, names the hosts it supports, and they are those in `supported-hosts`, or the reason is recorded
- `should-name-the-action-not-the-host-tool`: every instruction in shared content describes its action without naming a host's built-in tool or using one host's syntax for invoking a skill, or the reason is recorded
- `should-name-exact-external-tools`: every particular external tool that the work needs and the target environment has is named exactly, an MCP tool with its server and the command for a fragile operation given exactly, or the reason is recorded
- `should-not-hardcode-model-names`: no instruction in shared content hardcodes a model's name, or the reason is recorded
- `should-state-a-condition-and-fallback-for-host-only-capabilities`: every use of a capability that not every supported host has is conditional, and says the fallback or, where there is no equivalent, the constraint, or the reason is recorded
- `should-keep-one-shared-body`: the content has one shared body and no copy of it is edited by hand to fit a host, or the reason is recorded
- `should-put-host-differences-in-additions`: everything that differs from host to host, other than a condition, fallback or constraint, is in an addition for the host it concerns, outside the shared body, and every tool name there was taken from the host, with none invented, or the reason is recorded
- `may-generate-host-copies-from-one-source`: every copy or file generated for a host comes from the one shared source
- `should-choose-a-host-sharing-mechanism`: `host-sharing-mechanism` has a value set by the team that covers each supported host, or the reason is recorded
- `should-not-depend-on-symlinks-in-windows-clones`: in a repository that anyone clones on Windows, no shared content depends on a symbolic link kept in Git, or the reason is recorded
- `must-include-name-and-description`: every shared skill has a `description` and a `name` that matches its parent directory's name
- `should-prefer-specification-fields`: the frontmatter of every shared skill has only fields the specification defines, with any other property under `metadata`, or the reason is recorded
- `should-not-rely-on-a-field-a-host-may-ignore`: no shared skill relies on a frontmatter field that a supported host may ignore, or the reason is recorded
- `should-give-skills-names-that-describe-the-task`: the name of every shared skill describes its task, or its users always mention the skill explicitly, or the reason is recorded
- `should-use-relative-paths-for-bundled-files`: every reference to a bundled file is a path relative to the skill's root, with no variable that one host substitutes, or the reason is recorded
- `should-use-forward-slashes-in-paths`: every path in shared content uses `/` separators, or the reason is recorded
- `should-validate-against-the-specification`: every shared skill passes validation against the specification, or the reason is recorded
- `should-scan-shared-content-for-host-assumptions`: the shared content has been scanned for assumptions about one host or platform, or the reason is recorded
- `should-run-content-in-each-supported-host`: the content has been run in every host it claims to support, with each model it is planned for, or the reason is recorded; a validator's pass is not such a run

## Rationale

This section is informative: it gives the evidence behind the rules, its limits and the conditions under which departing from a rule makes sense.

- **What has not been measured.** No study was found that compares neutral wording with host-specific wording of the same content. The advice on wording and on one body comes mainly from two projects that serve several hosts, Superpowers and wshobson/agents, and from studies of public skills, so it is recommended and not required.
- **Who the content is for.** A study of reused skills often saw skills written for one agent and later ported to others, and recommends agent-neutral designs; 12.2% of the customizations it sampled repackaged a skill for its host. Content about one product is legitimate, and the rule asks only that it say so. The specification's `compatibility` field can name the product, but Claude Code does not act on it. Asking for the text to say it as well is an inference from that one host's behavior; no source found gives it as a rule. Content that only its author will ever load, in one host, has a reason to leave this out.
- **Supported hosts.** wshobson/agents names the seven tools it supports. No source says which hosts or how many, so the list is the team's to set. Content still being tried out, with no support promised to anyone, has a reason to have no list yet.
- **Actions, not tools.** Superpowers credits this wording for one body that runs on several hosts without edits. The other project's reason, that the models under Codex have no `Read`, `Edit` or `Bash` vocabulary, was not confirmed in OpenAI's documentation. The Agent Skills client guide leaves the syntax for invoking a skill to each client; that authors therefore avoid it is an inference. An instruction whose subject is one host's tool, such as a comparison of hosts, is a reason to depart.
- **Exact external tools.** A command or an MCP tool does not belong to a host, so naming it is no host assumption. The Agent Skills guide asks authors to be prescriptive where an operation is fragile, and its example is an exact shell command. One study found that naming a tool in a context file raises its use, and OpenAI limits such references to tools the work needs and the environment has. Anthropic asks for fully qualified MCP names. The protocol makes a tool's name unique only within its server and leaves prefixes to each client, so the server and the tool are named, and one host's prefixed form is not copied. Work that any of several tools does equally well needs no particular one. A tool whose exact name differs between the environments the content is meant for is a reason to depart.
- **Model names.** A study of 138,133 public skill files gives this as a guideline, drawn from pattern matching whose precision was not reported. Superpowers warns against copying a model's name from a skill into a call without checking that the session allows it. Content whose subject is a particular model has a reason to depart.
- **Capabilities only some hosts have.** Superpowers prefers a native tool and falls back when there is none; without subagents it does the work inline or reports the gap, and never invents a call. wshobson/agents documents the constraint in the skill body when nothing is equivalent. The Agent Skills guide asks for prerequisites to be stated, speaking of the environment, and the rule extends that to hosts. Superpowers also calls text injection at the start of each session non-negotiable, so some capabilities have no fallback, which is why the rule accepts a stated constraint. A capability whose absence changes nothing for the user is a reason to depart.
- **One shared body.** Of 1,295 reused skills never updated locally, 40.2% missed a later upstream change, and where both sides had changed, 62.3% diverged. Those were copies of registry skills, so applying the figures to copies per host is an inference. The same study found that how a skill talks to its user and recovers from failure rarely changes, while customization fits it to a local environment, which suggests what to share and what to add. Ruler's maintainers name inconsistent guidance and duplicated effort as the cost of separate files, in arguing for their own tool. A copy handed over for good to a team that maintains it alone is a reason to depart.
- **Additions.** Superpowers keeps the map from actions to tool names in a file per host, or in the text its integration injects, and takes the names from the host. Codex reads a skill's invocation policy and tool dependencies from a separate file. Anthropic puts Claude-specific text below the shared import; that advice is about the root instruction file, and OpenAI's advice to link variant references from a shared `SKILL.md` has cloud providers as its example, so both are extended here. A host with no way to load an addition is a reason to depart.
- **Generated copies.** The authors of SkCC report higher pass rates for skills compiled for each framework, 7.0 percentage points on average, and different effects of one compiled format on different models. They tested their own tool, and the compiled skills also gained safety constraints, so this supports a permission and not a recommendation.
- **Choosing a way to share.** The sources support one source and fix no way to deliver it. The Agent Skills client guide calls `.agents/skills` a widely adopted convention that the specification does not mandate. A team whose readers each place the files themselves has a reason to set nothing.
- **Symbolic links.** With `core.symlinks` false, Git writes a link as a small text file, and Git for Windows disables links by default, except where it detects Developer Mode. Anthropic advises an import in place of a link for Windows clones, speaking of the root instruction file. A team whose Windows clones all have links enabled has a reason to depart.
- **Name and description.** The reference validator reports an error for a skill without either field, OpenAI says the file must include both, and the specification says the name must match the directory. This is the one MUST: a skill without them can load in Claude Code and still be invalid elsewhere.
- **Specification fields.** Anthropic's packaging and the reference validator refuse other fields. The specification does not itself forbid them, and hosts document extensions of their own, so a field that one host acts on and no tool in use refuses is a reason to depart.
- **Fields a host may ignore.** Claude Code ignores an unknown field without an error, and the specification says that support for `allowed-tools` may vary. That a control can therefore disappear unseen is an inference. A skill relies on a field when its result is wrong or unsafe without it; a field that only improves the skill where it works is not relied on. What other hosts do with an unknown field was not found. A skill whose installation already checks that the field is honored has a reason to depart.
- **Names.** Codex CLI lists skills by name and location, without descriptions, by default, and OpenAI advises mentioning the skill explicitly or giving it a name that describes the task. A name already well known to its users is a reason to depart.
- **Paths.** The specification, VS Code and Kimi Code CLI each ask for relative paths. Claude Code substitutes `${CLAUDE_SKILL_DIR}`, and the specification defines no such variable; no other host was run to see what it does with one. A supported host shown to resolve relative paths from somewhere else is a reason to depart. Anthropic says that paths with `/` work on every platform and that Windows-style paths cause errors on Unix; a command that runs only on Windows and needs `\` is a reason to depart.
- **Validating and scanning.** Validators check frontmatter and names, not behavior, and the README of `skills-ref` says it is for demonstration only. Scanning rests on one study's checks and one project's lint, and a pattern can report a name that is meant to be there. Content small enough to read in full for these assumptions has a reason to skip the scan, and a skill still being drafted has a reason to wait with validation. A skill that departs from `should-prefer-specification-fields` for a recorded reason can fail validation for that same reason.
- **Running in each host.** In SkillsBench, all 18 combinations of model and harness gained from curated skills, by 4.1 to 25.7 points. With skills, two of the three models compared reached clearly different pass rates under different harnesses, and the third nearly the same. A small ablation in LH-Bench suggests that the gain differs by harness, but it is underpowered. A study that gave the same context files to several agents found no general gain in success and a higher cost, so content that loads is not content that helps. Anthropic asks for a test with every model planned, and Superpowers accepts a new host only with a session transcript, a rule for its own contributors. A host the team cannot get access to is a reason to depart, and then the record says that the content was not run there.

## References

Every reference below is informative.

### Related guidelines

- [adc.guideline.planning.code-quality.agent-instruction-files](cookbook:5aad79dd-4d0e-463e-8059-39da2fef63b3) for the root instruction file, and how `AGENTS.md` and `CLAUDE.md` share one source.
- [adc.guideline.implementing.skills-and-agents.authoring-skills-and-rules](cookbook:dccc22a6-94f3-4cfc-8b30-bae18c56f6f0) for authoring Claude Code skills, agents and rule files; some of its rules are for Claude Code alone and differ from the ones here.
- [adc.guideline.implementing.skills-and-agents.skill-structure-reference](cookbook:fe0daac0-1ba7-4c93-a47e-e42e75612cf6) and [adc.guideline.implementing.skills-and-agents.agent-structure-reference](cookbook:8b9def90-2153-45ba-9dcc-fa2aa3bf745e) for Claude Code's skill and agent files and their fields.
- [adc.guideline.implementing.skills-and-agents.codex-configuration](cookbook:e8870c2b-ae55-4e48-a4e7-081d65f27418), [adc.guideline.implementing.skills-and-agents.copilot-configuration](cookbook:4f4ed7a2-a26f-40f2-b863-51715b5c470c) and [adc.guideline.implementing.skills-and-agents.kimi-configuration](cookbook:e858e124-8774-450f-ab7a-9b27a6965660) for each host's own files and settings.
- [adc.guideline.implementing.skills-and-agents.never-clobber-user-files](cookbook:5358bc26-ea8f-4dd0-94d1-22dc1c6ad291) for installing into a user's directories.

### Sources

- arXiv: [From Registry to Repository: How AI Agent Skills Are Written, Adapted, and Maintained (v2)](https://arxiv.org/html/2607.00911); [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks (v4)](https://arxiv.org/html/2602.12670v4); [What Keeps Agent Skills from Being Reusable? Evidence from 138K SKILL.md Files](https://arxiv.org/html/2608.08453); [LH-Bench: Skill-Grounded Evaluation of Long-Horizon Agents on Subjective Enterprise Tasks (v2)](https://arxiv.org/html/2603.22744v2); [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? (v3)](https://arxiv.org/html/2602.11988); [SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents (v4)](https://arxiv.org/html/2605.03353)
- agentskills.io: [Using scripts in skills](https://agentskills.io/skill-creation/using-scripts.md); [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices.md); [Specification](https://agentskills.io/specification.md); [How to add skills support to your agent](https://agentskills.io/client-implementation/adding-skills-support.md)
- Claude Platform Docs: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- intellectronica/ruler repository on GitHub: [Ruler README](https://raw.githubusercontent.com/intellectronica/ruler/main/README.md)
- dyoshikawa/rulesync repository on GitHub: [Rulesync README](https://raw.githubusercontent.com/dyoshikawa/rulesync/main/README.md)
- wshobson/agents repository on GitHub: [Authoring portable plugin content](https://raw.githubusercontent.com/wshobson/agents/main/docs/authoring.md)
- GitHub Docs: [Adding agent skills for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-skills); [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- agentskills/agentskills repository on GitHub: [skills-ref README](https://raw.githubusercontent.com/agentskills/agentskills/main/skills-ref/README.md); [skills-ref validator.py](https://raw.githubusercontent.com/agentskills/agentskills/main/skills-ref/src/skills_ref/validator.py)
- OpenAI documentation (learn.chatgpt.com): [Build skills](https://learn.chatgpt.com/docs/build-skills)
- Claude Code Docs: [Extend Claude with skills](https://code.claude.com/docs/en/skills.md); [How Claude remembers your project](https://code.claude.com/docs/en/memory.md)
- Microsoft: [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-skills); [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference.md)
- openai/codex repository on GitHub: [skill-creator SKILL.md](https://raw.githubusercontent.com/openai/codex/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md)
- agents.md: [AGENTS.md](https://agents.md/)
- modelcontextprotocol.io: [Tools (Model Context Protocol specification)](https://modelcontextprotocol.io/specification/latest/server/tools)
- Kimi Code CLI documentation: [Agent Skills](https://moonshotai.github.io/kimi-cli/en/customization/skills.html)
- Google: [Agent Skills](https://geminicli.com/docs/cli/skills/)
- docs.grok.com: [Agent Skills (Agents Window)](https://docs.grok.com/build/agents-window/skills)
- git-scm.com: [git-config Documentation](https://git-scm.com/docs/git-config)
- gitforwindows.org: [Git for Windows vs symbolic links](https://gitforwindows.org/symbolic-links)
- obra/superpowers repository on GitHub: [Porting Superpowers to a New Harness](https://raw.githubusercontent.com/obra/superpowers/main/docs/porting-to-a-new-harness.md); [using-git-worktrees SKILL.md](https://raw.githubusercontent.com/obra/superpowers/main/skills/using-git-worktrees/SKILL.md); [Superpowers contributor guidelines (AGENTS.md)](https://raw.githubusercontent.com/obra/superpowers/main/AGENTS.md); [Codex tool reference (codex-tools.md)](https://raw.githubusercontent.com/obra/superpowers/main/skills/using-superpowers/references/codex-tools.md)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-12-31 | Mike Fullerton | Initial creation |
