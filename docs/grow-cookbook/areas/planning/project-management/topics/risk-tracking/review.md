# Review: risk-tracking

## Findings

none

## Checked

- diff-2.md is empty. I reviewed the round's change from the placement commit 16f39169, which touches only slots.md, rules.md, a-build-must-establish.md, a-complete-review-must-establish.md, what-a-reviewer-looks-for.md and `rule_aliases` in artifact.json.
- `## Slots` now declares the three routed slots by name: `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold`. No slot id collides with a rule name.
- Each slot is named by its rule. `risk-review-cadence` reads "at its `risk-review-interval`", `response-from-team-vocabulary` reads "from its `risk-response-vocabulary`", and `escalate-risks-beyond-tolerance` reads "the team's `risk-tolerance-threshold`". Each rule's strength (SHOULD) and citations are unchanged.
- The build-bar lines of the three rules, the review-bar slot line and the Escalation bullet of what-a-reviewer-looks-for.md all name the routed slots. The review bar now reads "`risk-review-cadence` against `risk-review-interval`", and the same pattern holds for the other two.
- `rule_aliases` in artifact.json no longer maps the three slot ids. The five real renames remain, including `risk-response-triage` → `response-from-team-vocabulary`.
- No rule fixes a slot's value. The changed text adds no new value.
- `cookr roles check` returns ok: 36 rules, no findings.
- The author kept the three slot entries in renames.json, and I checked why. owner_list.py `_status` resolves each slot verdict's `rule` (the slot name) through `resolve`, which reads renames.json and then `rule_aliases`. It returns `dropped` when no rule is found, then checks that the slot is declared and named in the rule's body. renames.json is the topic workspace's record and is not published, so these entries do not turn slot ids into rule aliases of the guideline.

## Rulings

- R1.1: disputed-accepted — the slots, rules, bars, Escalation bullet and `rule_aliases` are fixed as asked. The author is right that the renames.json entries must stay: owner_list.py resolves each slot verdict's rule name through renames.json and would report `dropped` without them. The file is not published, so keeping the entries breaks nothing the finding objected to.

## Lint

/lint-artifact on cookbook/guidelines/planning/project-management/risk-tracking (type guideline): Pass 24 | Warn 4 | Fail 0, RESULT: CLEAN. `cookr validate` reported nothing for this artifact.
- The shared checks FM-01 through FM-13 all pass.
- These guideline checks pass: GF-01, conformance and scope, GF-02 named rules, GF-03 RFC keywords, rule-cites-research, roled parts and `declare-values-left-to-implementer` (the three slots are declared and named), informative parts, references marked informative, heading levels and Change History. GF-04 is N/A.
- WARN `no-subjective-terms`: "too many", "significant", "most capable" and "clear" in four rules.
- WARN `keep-rule-lists-short`: the generated bar lists are long.
- WARN `one-requirement-per-rule`: `distinguish-immediate-action-from-monitoring`, `risk-review-cadence` and `no-open-risk-without-review` each combine requirements.
- WARN `change-history-explains-changes`: the 1.0.1 entry's "30 rules" count is stale (history is left for stage 5).

lint: clean

verdict: pass
