# Write brief: host-neutral-agent-content

Today is 2026-12-31.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content (new topic)
Research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/skills-and-agents/host-neutral-agent-content/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/routing.md (what the rules settled; below).
cookbook-project, run exactly as: /Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (one line that says what the
   new text covers and when it applies, as conventions.md has it), `tags`,
   `platforms` and `related` to match the new guideline. The summary has no
   size limit (cookbook-project cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookbook-project guidelines bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/skills-and-agents/topics/host-neutral-agent-content/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookbook-project guidelines roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookbook-project check` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (one line that says what the new text covers and when it applies, with no size limit: cookbook-project cuts it at 1,024 characters), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookbook-project guidelines bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- should-write-for-any-agent: new (claims: registries-should-promote-agent-neutral-skills, agents-md-made-for-any-tool, adopters-rewrite-skills-for-their-host, superpowers-actions-not-tools)
- should-mark-content-for-one-agent: new (claims: spec-compatibility-names-intended-product, spec-most-skills-need-no-compatibility, claude-accepts-compatibility-without-acting, claude-specific-text-below-shared-import, wshobson-document-capability-gap)
- should-name-the-action-not-the-host-tool: new (claims: superpowers-actions-not-tools, wshobson-actions-not-tools, wshobson-hosts-differ-in-tool-vocabulary, portability-defects-in-public-skills, copilot-ignores-unrecognized-tools)
- should-name-exact-external-tools: new (claims: spec-guide-name-particular-tools, spec-guide-exact-command-when-fragile, anthropic-fully-qualified-mcp-names, mcp-tool-names-unique-only-per-server, named-tool-in-context-file-raises-use, openai-refer-to-tools-only-when-available)
- should-not-write-one-hosts-invocation-syntax: new (claims: client-guide-invocation-syntax-is-each-hosts, superpowers-actions-not-tools)
- should-not-hardcode-model-names: new (claims: defect-guideline-no-platform-assumptions, portability-defects-in-public-skills, superpowers-do-not-copy-model-names)
- should-keep-one-shared-body: new (claims: superpowers-actions-not-tools, superpowers-do-not-edit-body-per-host, wshobson-one-source-with-adapters, local-copies-miss-upstream-changes, updated-copies-diverge-from-upstream, one-body-behaviour-contract-rarely-changes, ruler-lists-drift-of-many-files)
- should-put-host-differences-in-additions: new (claims: superpowers-mapping-per-host, superpowers-get-real-tool-names, claude-specific-text-below-shared-import, codex-host-settings-in-own-file, openai-shared-guidance-plus-variant-references)
- may-generate-host-copies-from-one-source: new (claims: per-framework-compilation-raised-pass-rates, compiled-format-does-not-transfer, wshobson-one-source-with-adapters, ruler-one-source-many-hosts, rulesync-generates-per-tool-files)
- should-choose-a-host-sharing-mechanism: slot (claims: agents-skills-directory-is-a-convention, codex-scans-agents-skills, copilot-skill-directories, gemini-agents-skills-alias, grok-build-loads-claude-and-codex-directories, claude-follows-symlinked-skill-folders, codex-follows-symlinked-skill-folders, ruler-one-source-many-hosts, rulesync-generates-per-tool-files, vscode-portable-but-features-vary)
- should-not-depend-on-symlinks-in-windows-clones: new (claims: git-checks-out-links-as-text-files, git-for-windows-disables-links-by-default, anthropic-import-instead-of-link-on-windows)
- should-state-a-condition-and-fallback-for-host-only-capabilities: new (claims: superpowers-missing-subagent-fallback, superpowers-native-tool-then-fallback, wshobson-document-capability-gap, spec-state-prerequisites, superpowers-some-capabilities-are-essential, openai-refer-to-tools-only-when-available)
- must-include-name-and-description: new (claims: spec-name-and-description-required, codex-requires-name-and-description, claude-frontmatter-fields-all-optional, spec-name-matches-directory)
- should-prefer-specification-fields: new (claims: claude-outside-only-spec-fields, claude-packaging-rejects-extra-fields, reference-validator-rejects-extra-fields, claude-ignores-unknown-fields-silently, spec-metadata-holds-extra-properties)
- should-not-rely-on-an-extension-field: new (claims: claude-ignores-unknown-fields-silently, spec-allowed-tools-support-varies, vscode-portable-but-features-vary, claude-accepts-compatibility-without-acting)
- should-give-skills-names-that-describe-the-task: new (claims: codex-cli-omits-descriptions-by-default, codex-name-should-describe-the-task)
- should-use-relative-paths-for-bundled-files: new (claims: spec-relative-paths-from-skill-root, vscode-relative-paths, kimi-relative-paths, claude-substitutes-its-own-variables)
- should-use-forward-slashes-in-paths: new (claims: anthropic-forward-slashes, vscode-forward-slashes)
- should-validate-against-the-specification: new (claims: skills-ref-checks-frontmatter, gh-skill-validates-against-specification, skills-ref-is-for-demonstration, openai-validator-does-not-prove-quality)
- should-run-content-in-each-supported-host: new (claims: skills-need-evaluation-under-several-harnesses, harness-choice-changes-skill-benefit, every-configuration-gained-from-skills, small-ablation-gain-differs-by-harness, same-context-file-given-to-several-agents, context-files-no-general-gain-across-agents, anthropic-test-with-every-model-planned, superpowers-transcript-proves-support, openai-validator-does-not-prove-quality)
- should-scan-shared-content-for-host-assumptions: new (claims: wshobson-lints-for-host-tool-names, portability-defects-in-public-skills, defect-guideline-no-platform-assumptions)
- should-name-the-supported-hosts: slot (claims: wshobson-names-supported-hosts, spec-compatibility-names-intended-product, anthropic-test-with-every-model-planned, skills-need-evaluation-under-several-harnesses)

Second-check corrections, refuted (criteria 3 applies to these claims):
- codex-host-settings-in-own-file: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- superpowers-some-capabilities-are-essential: refuted (quote-found yes, supports-claim partly); trust 64 -> 44; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **should-choose-a-host-sharing-mechanism** (slot `host-sharing-mechanism`): declare `host-sharing-mechanism` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The Agent Skills client guide calls .agents/skills/ a widely adopted convention for sharing skills across clients, which the specification does not mandate. (agentskills.io; claim `agents-skills-directory-is-a-convention`)
  - from: Codex scans .agents/skills in every directory from the working directory up to the repository root. (OpenAI documentation (learn.chatgpt.com); claim `codex-scans-agents-skills`)
  - from: GitHub documents .github/skills, .claude/skills or .agents/skills as the project skill directories for Copilot. (GitHub Docs; claim `copilot-skill-directories`)
  - from: Gemini CLI documents .agents/skills/ as an alias that stays compatible across different AI tools. (Gemini CLI documentation; claim `gemini-agents-skills-alias`)
  - from: Grok Build also loads skills from the .claude/skills and .codex/skills directories, in the project and in the home folder. (docs.grok.com; claim `grok-build-loads-claude-and-codex-directories`)
  - from: Claude Code accepts a symlink to a directory elsewhere on disk as a skill folder in its enterprise, personal and project locations. (Claude Code Docs; claim `claude-follows-symlinked-skill-folders`)
  - from: Codex supports symlinked skill folders and follows the link target. (OpenAI documentation (learn.chatgpt.com); claim `codex-follows-symlinked-skill-folders`)
  - from: Ruler keeps one source of truth for agent instructions and distributes it to each tool's configuration files. (intellectronica/ruler repository on GitHub; claim `ruler-one-source-many-hosts`)
  - from: Rulesync generates configuration files for various AI development tools from unified rule files. (dyoshikawa/rulesync repository on GitHub; claim `rulesync-generates-per-tool-files`)
  - from: VS Code's documentation says skills are portable across skills-compatible agents, but supported locations and optional features vary by agent. (Visual Studio Code documentation; claim `vscode-portable-but-features-vary`)
- **should-name-the-supported-hosts** (slot `supported-hosts`): declare `supported-hosts` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The wshobson/agents guide names the seven coding tools that its content supports. (wshobson/agents repository on GitHub; claim `wshobson-names-supported-hosts`)
  - from: The specification's compatibility field can indicate the intended product, required system packages and network access needs. (agentskills.io; claim `spec-compatibility-names-intended-product`)
  - from: Anthropic tells authors to test a skill with every model they plan to use it with, because its effectiveness depends on the underlying model. (Claude Platform Docs; claim `anthropic-test-with-every-model-planned`)
  - from: The SkillsBench authors conclude that skills should be evaluated under multiple harnesses, because some harnesses reliably retrieve and use skills while others acknowledge the content without invoking it. (arXiv; claim `skills-need-evaluation-under-several-harnesses`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Owner decisions (area plan approved 2026-12-31)

- **Homes** (Owner question 4). The root instruction file, including how `AGENTS.md` and `CLAUDE.md` share one source, is `cookbook/guidelines/planning/code-quality/agent-instruction-files`, which is being researched in this same run: link it and restate none of its rules. Each host's own files, keys and fields stay in the configuration topics and structure references: link them. This guideline holds only the rules for content several hosts load.
- **Out** (Owner question 6). Never propose as a rule a directory layout such as `/agents/<type>/`, `/<host>/<type>/` or `/policies/`, or install scripts in `/setup`. Name no directory beyond those the standards and hosts document, and only as dated examples.
- **One-host rules elsewhere** (Owner question 5). `authoring-skills-and-rules`, `codex-configuration` and `skill-checklist` hold rules this guideline will disagree with; they are left unedited in this run. Do not describe them as agreeing.
- Keep it small and precise: the owner wants each piece of guidance minimal for its topic. Merge rules that ask for one practice, and drop reference tables that only list one host's facts, unless a rule needs them; date what you keep.
- The author role file is read from the teams source repository, because the installed copy is missing (approved by the owner 2026-12-30).

## Lessons from this run's earlier reviews (swift, file-naming)

- Every word of a rule is covered by a claim it cites; a claim the second check refuted cannot carry MUST, and its uncovered half is not leaned on.
- Each rule's look-for, review-bar and build-bar lines say the same thing at the same width as the rule. A bar narrower than its rule was a finding in every review.
- A rule requires the outcome, not one method, unless the sources require the method; commands are examples ("such as").
- A rule must not forbid ordinary, legal practice: test each against a counterexample.
- No two rules require the same practice; every SHOULD rule has its reason for departing in the rule or the rationale.
- The intro and rationale state exceptions the rules state, and credit each reason to the source that gives it.

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `slots.md`, `host-sharing-mechanism`, with `ways-to-share-one-body.md`: the permitted values are a directory, a symbolic link to the skill folder, and a generated copy or file. They leave out an import, which `should-not-depend-on-symlinks-in-windows-clones` itself offers in place of a link (claim `anthropic-import-instead-of-link-on-windows`), so a team that follows that rule cannot state its mechanism in the slot. The link value also names only a skill folder, although the guideline covers instructions and other text. The table of ways has no import row either. Fix: add an import, where the host has one, to the slot's values; let the link value cover shared content that is not a skill; add a dated import row to the table, saying that the source describes it for the root instruction file.
- R1.2: `rules.md`, `should-name-exact-external-tools`, with its look-for, review-bar and build-bar lines: "SHOULD name that tool exactly: ... and a fragile operation by its exact steps" adds a second requirement that does not fit its subject, since an operation is not an external tool. As written, a fragile operation is covered only where the work needs an external tool. The claim `spec-guide-exact-command-when-fragile` speaks of fragile operations in general, and its example is an exact shell command. The rationale bullet "Exact external tools" does not explain the fragile clause at all. Fix: narrow the clause to the tool, such as "the command for a fragile operation is given exactly", in the rule and its three lines, and give its reason in the rationale.
- R1.3: `what-a-reviewer-looks-for.md`: two look-for lines are not as wide as their rules and bars. `should-state-a-condition-and-fallback-for-host-only-capabilities` looks for "neither a fallback nor the constraint stated", so it passes a capability that has an equivalent and states only the constraint; the rule and both bars accept the constraint only "where there is no equivalent". `should-not-hardcode-model-names` looks for any "model's name in an instruction", where the rule and both bars say "hardcodes". Fix: "with no fallback stated or, where there is no equivalent, no constraint stated", and "a model's name hardcoded in an instruction of shared content".
- R1.4: `a-complete-review-must-establish.md` and `a-build-must-establish.md`, `should-validate-against-the-specification`, with its look-for line: all three also require the skill to pass ("and passes", "or that fails the validation"), while the rule asks only that it be validated. Fix: state the outcome in the rule, such as "SHOULD pass validation against the Agent Skills specification", so that the four texts ask for the same thing.
- R1.5: `intro.md`, first paragraph: "what differs by tool is kept beside the shared text, not in it" states no exception, but `should-put-host-differences-in-additions` keeps a condition, fallback or constraint in the shared body. "Not one tool's name for it" likewise reads as covering every tool, but `should-name-exact-external-tools` asks for exact names of external tools; the paragraph uses "tool" for the host, while the rules use it for what a host or an MCP server offers. Fix: say "host" for the agent tool throughout the paragraph, limit the wording clause to a host's built-in tools, and name the exception for conditions, fallbacks and constraints.
- R1.6: `intro.md`, second paragraph, and the `summary` in `artifact.json`: a host is defined as "one agent command-line tool". The rules and the rationale rest on hosts that this definition leaves out: VS Code (claims `vscode-portable-but-features-vary`, `vscode-relative-paths`, `vscode-forward-slashes`), and Copilot's custom agents and project skills, which their claims do not limit to a command line. Fix: define a host as an agent tool or product that loads the content, such as Claude Code, Codex or VS Code, and match the summary to it.
- R1.7: `rationale.md`, "Running in each host": "the same model gained differently under different harnesses" is not what `harness-choice-changes-skill-benefit` says. The claim reports pass rates with skills, not gains over a run without them, and for one of its three models the two rates are nearly equal (67.3% against 66.5% for GPT-5.5). Fix: say that with skills two of the three models compared reached clearly different pass rates under different harnesses, and the third nearly the same.
- R1.8: `rationale.md`, "Capabilities only some hosts have": "a host without one is better left out of `supported-hosts`" is a recommendation in an informative part. No rule makes it and no claim supports it; the rule asks for the constraint to be stated in that case. Fix: delete the clause, or say only that such a capability is why the rule accepts a stated constraint.
- R1.9: `rationale.md`, "Exact external tools": it gives no reason for departing from this SHOULD. "Work that any of several tools does equally well needs no particular one" describes work the rule already excludes ("Where the work needs a particular external tool"). It is the only SHOULD or SHOULD NOT rule without a reason to depart. Fix: add one, such as a tool whose exact name differs between the environments the content is meant for.
- R1.10: `rationale.md`, "Who the content is for": "Claude Code does not act on it, so the text says it too" gives as settled that naming the product only in `compatibility` is not enough, and the look-for line reports a skill that does only that. The specification offers the field for exactly this, and research.json's limitations record that no source gives a rule for how such content marks itself beyond that field and a headed section. The bullet marks neither the inference nor the gap, although other bullets mark theirs. Fix: say that asking for the text as well as the field is an inference from one host's behavior, and that no source gives it as a rule.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none
