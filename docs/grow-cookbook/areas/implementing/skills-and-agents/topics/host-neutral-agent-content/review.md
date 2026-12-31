# Review: host-neutral-agent-content

## Findings

none

## Checked

- Scope: every hunk of diff-2.md was read against the current parts; every line of the parts is in draft.md, and no disputes.md exists, so no finding was disputed.
- Citations: every named rule ends with one citation; all 83 cited claims exist in research.json and are named by a verdict, no verdict's claim is left uncited, and no `-prior` claim is cited.
- `should-name-exact-external-tools`: the rule, its look-for line and both bars now ask for the same three things, and the fragile-operation clause follows `spec-guide-exact-command-when-fragile`, whose basis records an exact shell command as the source's example.
- `should-validate-against-the-specification`: the rule, its look-for line and both bars all ask for a pass; the added claim `spec-name-and-description-required` reports what the reference validator refuses, and a verdict names it. The rule stays at SHOULD.
- The new rationale sentence on failing validation after a recorded departure from `should-prefer-specification-fields` agrees with `reference-validator-rejects-extra-fields`.
- `supported-hosts` and `host-sharing-mechanism`: both are declared, named by their rules and without a default; the changed text fixes no value for the team.
- The import row of the ways table agrees with `anthropic-import-instead-of-link-on-windows`, which covers only the root instruction file, and stands under the section's 2026-12-31 date.
- "Running in each host": the SkillsBench sentence agrees with `harness-choice-changes-skill-benefit`, and the LH-Bench sentence with `small-ablation-gain-differs-by-harness`, including that it is underpowered.
- "Capabilities only some hosts have": the changed sentence says only that some capabilities have no fallback, the part of `superpowers-some-capabilities-are-essential` that the second check left standing, and its rule is a SHOULD.
- The summary and the intro give the same definition of a host.
- `guidelines roles check`: ok, 20 rules, no findings.

## Rulings

- R1.1: fixed — the slot now takes an import where the host has one, its link value covers any shared content, and the dated table has an import row limited to Claude Code's root instruction file.
- R1.2: fixed — the clause is now "the command for a fragile operation given exactly" in the rule and its three lines, and the rationale gives the Agent Skills guide's reason.
- R1.3: fixed — both look-for lines carry the wording asked for, at the width of their rules and bars.
- R1.4: fixed — the rule now says "SHOULD pass validation against the Agent Skills specification", and its three lines ask for the same outcome.
- R1.5: fixed — the first paragraph says "host" throughout, limits the wording clause to a host's built-in tool, and names the exception for a condition, fallback or constraint.
- R1.6: fixed — a host is now an agent tool or product that loads the content, with VS Code among the examples, and the summary and `supported-hosts` match.
- R1.7: fixed — the rationale now reports pass rates with skills, clearly different for two of the three models and nearly the same for the third.
- R1.8: fixed — the recommendation is gone; the clause says only why the rule accepts a stated constraint.
- R1.9: fixed — a tool whose exact name differs between the intended environments is now given as a reason to depart.
- R1.10: fixed — the bullet now says that asking for the text as well is an inference from one host's behavior, and that no source found gives it as a rule.

## Lint

`cookbook-project guidelines lint`: "adc.guideline.implementing.skills-and-agents.host-neutral-agent-content: no formatting problem", exit 0, no warnings.

lint: clean

verdict: pass
