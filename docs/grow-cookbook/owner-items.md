# Owner items

The questions only the owner can settle, for the areas re-run under the rules
(`planning/project-management`, `testing/quality-assurance`, `cookbook/authoring`,
and `testing/test-quality`). Each item names its sources on both sides.

Gathered 2026-12-07 from every topic's `owner-list.md` under `docs/grow-cookbook/areas/`
(20 files) and from whole-cookbook `cookr validate`, which prints no `owner-decides`.

## Open: real splits

None. Nineteen of the twenty owner lists read `## Real splits` / `none`. The twentieth,
`cookbook/authoring/topics/rule-ownership-and-strength`, holds the items below, which the
owner has already ruled on.

## Settled by the owner

The owner accepted the eight rules of `rule-ownership-and-strength` as written on
2026-12-01. That ruling settles each of that topic's open questions in favour of the rule
as written. The sources are kept here so the ruling can be revisited.

1. **Where an unsupported rule goes.**
   - For the rule (returns to the team as its own policy): the owner's design; no external source.
   - Against: GRADE makes no recommendation when confidence is too low (GRADE handbook 6.1.4);
     GRADE good practice statements keep it, labelled ungraded; WHO requires unreviewed
     recommendations to be updated by its evidence process.
   - Ruled: returns to the team.
2. **At which strength overlapping rules merge.**
   - For the rule (the lower): GRADE takes the lowest certainty among critical outcomes as the
     overall certainty (the nearest analogue, about certainty and not merging).
   - Against: ISO/IEC Directives Part 2 use identical wording for identical provisions, which
     implies re-deciding the merged rule on its own evidence.
   - Ruled: the lower strength.
3. **Whether a tool convention alone earns SHOULD.**
   - For: RFC 2026 counts "generally accepted technical wisdom".
   - Against: no source names a tool convention as a ground for a recommendation.
   - Ruled: as written in strength-follows-evidence.
4. **Whether a deviation from a SHOULD needs a recorded reason.**
   - For: RFC 9325 and RFC 2026 ask for documented or justified reasons.
   - Against: RFC 2119 asks only that the implications be weighed.
   - Ruled: a recorded reason.
5. **What makes a rule name "overpromising".**
   - For the rule's trigger (claims more than the rule requires or its bar can establish): no source.
   - Against: RFC 9110 and ESLint rename only for other reasons (a registered alias, a replaced rule).
   - Ruled: overpromising-name-renamed-with-alias stands as written. The trigger is the
     contract's parked assumption (it claims more than its rule requires or its bar can
     establish), which the owner can still reverse.
6. **Whether a safety-duty MUST needs GRADE-style criteria or only a label.**
   - For criteria: GRADE asks for a paradigmatic situation with low regret if later evidence disagrees.
   - For the label alone: the rule as written.
   - Ruled: the label.
7. **Whether a team may differ from a MUST.**
   - For "never": conventions.md; ISO/IEC 3.3.3 ties "no deviation" to claiming conformance.
   - Against: RFC 2026 9.1 allows a recorded variance.
   - Ruled: never, as conventions.md says.

## Settled by the rules, not the owner

These looked like owner items and were settled from the research. None is a split.

- **issue-tracking vs task-breakdown on ownership.** issue-tracking's owner rule now covers
  defects (`every-defect-has-one-owner`, SHOULD, claim `issue-has-one-owner`, Spolsky on bugs);
  task-breakdown's `defer-assignment-until-work-starts` covers backlog tasks.
- **conventions.md `# Title` and "~120 chars" vs principle-formatting and guideline-formatting.**
  The research wins: one title (claims `google-unique-h1`, `markdownlint-md025-*`), and a summary that says
  what and when (claims `skills-description-what-and-when`). conventions.md 2.9.0 and cookr
  (adtoolkit 8c166b0b) now agree.
- **ingredient-formatting** stopped on a review finding and was re-run to integration at 2.0.0.

## Not owner items

- `cookbook/guidelines/cookbook/recipe-quality/template-conformance` has two uncited MUSTs
  (`must-open-body-with-h1`, `must-match-title-to-heading`). The topic is listed in
  `research-exempt.json`, so its rules wait for its own research run.
