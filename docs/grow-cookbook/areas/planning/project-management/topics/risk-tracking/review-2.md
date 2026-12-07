# Review: risk-tracking

## Findings

none

## Checked

- slots.md declares the three slots under the names routing.md gives them: `risk-review-interval`, `risk-response-vocabulary`, `risk-tolerance-threshold`.
- Every reference to a slot now uses the slot's name. The rules are `risk-review-cadence` (`risk-review-interval`), `response-from-team-vocabulary` (`risk-response-vocabulary`) and `escalate-risks-beyond-tolerance` (`risk-tolerance-threshold`). The parts are a-build-must-establish.md, a-complete-review-must-establish.md (the slot line), keeping-a-risk-register.md (steps 4 and 6) and what-a-reviewer-looks-for.md (the last sentence). No rule names itself any more.
- artifact.json `rule_aliases` still maps the three slot-verdict names to the rules that name those slots. `cookr roles rule` resolves them to `risk-review-cadence`, `response-from-team-vocabulary` and `escalate-risks-beyond-tolerance`. That mapping is correct, because each slot verdict's rule is the rule that names the slot. This round's split did not rewrite the slot identifiers through these aliases. stage-3.md also forbids editing artifact.json by hand. So the leftover aliases cause no defect.
- renames.json now holds exactly the five real rule renames, and each target is a current rule: `risk-identification-and-attention-flagging` → `identify-risks-from-any-source`, `link-concerns-to-related-elements` → `risk-names-what-it-concerns`, `concern-has-status-and-raiser` → `risk-names-its-raiser`, `no-concern-open-without-review` → `no-open-risk-without-review`, `risk-response-triage` → `response-from-team-vocabulary`. The three slot-name entries are gone.
- `escalate-early-without-blame` now says "in good time". orange-book-timely-escalation ("timely escalation of risks") supports this. The rule cites prince2-escalation-not-failure only for the "good practice, not failure" part, the part that holds for risks. Its build line now reads "escalated in good time, not held back", which matches the rule.
- The text changed this round is faithful to its claims. The intro's "treat escalation in good time as good practice, not failure" and the rationale's "the Orange Book asks for escalation in good time, and PRINCE2 says escalating is not a failure" both match orange-book-timely-escalation and the part of prince2-escalation-not-failure that the second check did not refute. what-a-reviewer-looks-for.md's "escalated in good time rather than held back" matches the rule.
- `track-risks-in-the-team-tracker` now cites scrum-controls-risk-by-iteration. The claim exists in research.json and is named by that rule's supported verdict. The rule stays at MAY, which fits the claim's indirect trust basis.
- The new summary is 156 characters and describes the new text ("escalate in time").
- `cookr roles check` exits 0, and `cookr validate --research` passes.

## Rulings

- R1.1: fixed — The slot identifiers and every slot reference in slots.md, rules.md, a-build-must-establish.md, a-complete-review-must-establish.md, keeping-a-risk-register.md and what-a-reviewer-looks-for.md use the routing names again. The `rule_aliases` entries left in artifact.json correctly map the slot verdicts to the rules that name them, and this round's split did not rewrite through them.
- R1.2: fixed — renames.json lists the five real rule renames and no longer lists the three slot names.
- R1.3: fixed — The rule now reads "in good time", which orange-book-timely-escalation supports. The build line reads "escalated in good time, not held back", not "when its exposure was first seen".
- R1.4: fixed — scrum-controls-risk-by-iteration is cited on `track-risks-in-the-team-tracker`, which stays at MAY.

## Lint

/lint-artifact v2.0.2 on cookbook/guidelines/planning/project-management/risk-tracking (guideline, version 1.0.2): Pass 48, Warn 3, Fail 0. RESULT: CLEAN. cookr validate passed. Every FM-01 to FM-13 check passed, as did every guideline-formatting check, including gf-roled-parts, declare-values-left-to-implementer (3 slots, each named by the rule that uses it), gf-rule-cites-research and retired-rule-marked-not-dropped.

The three warnings:
- change-history-entry-per-version and change-history-explains-changes: the history is stale (it says 30 rules; the guideline has 36). This is for stage 5's `cookr bump`.
- no-subjective-terms and rules-are-verifiable: the rules use "too many", "in good time", "most capable", "significant", "simply" and "up to date".
- test-assertion-per-rule and rule-has-rationale: there is no per-rule assertion or rationale. This is consistent with the team layout.

cookr lint Phase A (deterministic checks) also passed for all 401 artifacts.

lint: clean

verdict: pass
