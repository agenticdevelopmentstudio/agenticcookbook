# Review: task-breakdown

## Findings

none

## Checked

- diff-3.md: the only change this round is in rationale.md. The retired rule names in the "Three rules came word for word …" paragraph and the merge paragraph are now plain text, not code. The wording is otherwise unchanged.
- The folder's rationale.md now names each retired rule under its own name, once each: task-has-assignee-and-priority, break-down-assign-and-prioritize-tasks, split-large-estimates and blocker-states-reason. The text no longer says that a rule absorbs or replaces itself.
- Every non-empty line of every part of the folder appears in draft.md: rules, intro, both how-tos, reviewer focus, review bar, build bar, examples, rationale and references. I checked this with a script. The folder and the draft no longer differ.
- The survivors the rationale names (`task-sized-hours-to-a-few-days`, `blocked-task-references-blocker`, `defer-assignment-until-work-starts`) match renames.json and artifact.json `rule_aliases`.
- `cookr roles check` reports ok, 30 rules, no findings.

## Rulings

- R2.1: fixed — the four retired names are written without code formatting, so the alias rewrite leaves them alone. The folder's rationale.md now reads as draft.md does, and each name appears under its own name.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/task-breakdown` (cookr run as prescribed):

- Shared checks FM-01 to FM-13: all PASS. The repo-wide `cookr validate` fails, but none of its findings concern task-breakdown, and `cookr validate --research` passes on the folder.
- Guideline checks: GF-01, GF-02, GF-03, named rules, research citations, roled parts, scope and conformance, informative markers, references and change history all PASS.
- WARN keep-rule-lists-short: "Task wording" holds 8 rules, which is over the seven-item guide.
- WARN informative-text-not-normative-sounding: the rationale talks about keywords ("carries no MUST", "SHOULDs").
- WARN scope-at-beginning / scope-holds-no-requirements: the scope and the conformance sentence share the second intro paragraph.
- WARN test-assertion-per-rule: no rule has its own test assertion. The review parts cover the rules only as a whole.
- LINT SUMMARY: Pass 25 | Warn 4 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
