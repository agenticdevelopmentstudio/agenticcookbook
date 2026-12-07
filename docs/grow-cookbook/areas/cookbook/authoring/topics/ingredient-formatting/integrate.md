# Integrate: ingredient-formatting

Not integrated. The topic stopped at stage 4: round 3 was the one round opened by the lossless failure after round 2, and it failed review. Under the skill, the topic stops there (`review_findings.py status`: `next: stop`, "the round the lossless failure opened failed").

## Rounds

- Round 1 failed review. Round 2 passed review.
- **Lossless after round 2** (`lossless-2.md`, L2.1 to L2.171) failed: 128 tripwires and 43 judged fails, run with cookr 8e03ec7c. Before judging, follows entries were used only for sentences restating a rule this run routed.
- **Round 3** (draft 7cb86eaf):
  - It answered all 171 L findings: 141 were carried and 30 disputed.
  - The reviewer (`review-3.md`) accepted every dispute except L2.90, which is still open, and raised three findings:
    - **IF-R3-1.** The rationale says "Android recommends App Links", but `android-app-links-verified` does not support that. The wording R1.4 removed is back.
    - **IF-R3-2.** Six rules stand at SHOULD although every claim they cite says must or requires: `appearance-contrast-in-all-states`, `out-of-scope-cases-stated`, `test-vectors-cover-pass-fail-inapplicable`, `tmpl-test-vector-id-format`, `if-compliance` and `compliance-status-includes-inapplicable`.
    - **IF-R3-3.** Eight rationale lines credit sources that have no claim in research.json.
- **Lossless after round 3** has not been judged. A pre-run of the round 3 artifact (lossless.json at fef6f9e6) had 71 entries the new text now carries, and they were removed. It still showed 27 tripwires, 9 judged fails, 54 stale and 66 unjudged entries.

## Rules below their research's strength (criterion 3.4)

- `analytics-event-names-fit-platform-limits` is SHOULD. Firebase's character set and the 40-character limit are hard platform limits. The rule is held at SHOULD because two overlapping rules merge at the lower strength (IF-R1-2).
- `appearance-contrast-in-all-states` is SHOULD. Its WCAG AA claims support MUST. The rule also gained a disabled-state exemption (`disabled-state-exempt-from-contrast`, MAY).
- The rest of the IF-R3-2 six are listed above.
- `accessibility-options-include-text-size`: the watchOS figure is lower than 200 percent (a judged lossless fail).

## Sibling conflict (R1.5)

The `recipe-quality` and `template-conformance` guidelines state as MUST several items that this topic holds at SHOULD, for example the section order and the change history. That conflict belongs to the owner. Nothing was integrated, so nothing on main changed.
