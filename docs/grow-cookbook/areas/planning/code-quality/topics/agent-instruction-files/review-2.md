# Review: agent-instruction-files

## Findings

none

## Checked

- `rationale.md`, Length: each vendor statement matches its claim (`claude-target-200-lines`, `copilot-review-1000-lines`, limited to code review as the claim is, and `kimi-32-kb-warning`). "No study read here has shown such an effect" agrees with `study-length-no-effect` and `factorial-study-size-null`, and no other study claim in research.json reports an effect of length.
- `rationale.md`, Deleting instructions: the four statements match `aaif-ask-if-it-changes-action`, `claude-review-remove-outdated`, `aaif-remove-dead-instructions` with `aaif-remove-the-obvious`, and `study-only-additional-instructions`. The 23.0% figure is unchanged and matches `study-stale-references`.
- `rationale.md`, A wrapper beside every `AGENTS.md`: the new reason to depart follows from `claude-md-hides-agents-md` and `claude-reads-agents-md-by-default`; the rule and its three lines keep their simple form, as the finding asked.
- `look-for.md`: the three changed lines are as wide as their rules and both bars. The changed `should-share-one-canonical-file` line, which no finding asked for, now tests whether the agent reaches the canonical file, as the rule does; its import example matches `cursor-does-not-inline-references` and `copilot-cli-no-import-in-gemini-md`.
- `intro.md` and the `summary` in `artifact.json`: both now give an import and a symbolic link as examples, so neither excludes a setting that names the file or generated files.
- `lossless.json`: the two prior sentences removed from the rationale are recorded as `dropped`, each with a reason naming its claims and a passing judgment.
- The prior words "bloated" and "signal-to-noise" are gone from the guideline's parts.

## Rulings

- R1.1: fixed — the Length bullet attributes the warnings to the three vendors, says no study read has shown the effect, and gives the practitioner's statement as one about content that does not apply to most tasks.
- R1.2: fixed — the prior sentence is replaced by the reason the cited claims give, with each source attributed, and its removal is recorded in lossless.json with the claims.
- R1.3: fixed — the root-file line no longer catches a root `AGENTS.md`, and the out-of-scope line asks for an alternative only "where there is one".
- R1.4: fixed — the intro says "by a means they support, such as" and "not by a second copy edited by hand", and the summary says "such as by import or symbolic link".
- R1.5: fixed — the rationale gives an `AGENTS.md` that no session reads with a `CLAUDE.md` in its working directory or above it as a reason to depart, and the rule is unchanged.

## Lint

`guidelines lint`: "no formatting problem". `guidelines roles check`: ok, 24 rules, no findings.

lint: clean

verdict: pass
