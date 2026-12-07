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
2026-12-01. That ruling settles each of the six questions below in favour of the rule as
written. Each side names the claims, by id, in
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength/research/research.json`,
so the ruling can be revisited.

1. **Where an unsupported rule goes.**
   - For "returns to the team as its own policy": `owner-ruling-unsupported-rule-returns-to-team`
     (the owner's ruling); `eslint-project-owns-configuration` (ESLint keeps a project's
     settings in the project's own configuration).
   - Against: `grade-no-recommendation-when-too-speculative` (GRADE makes no recommendation);
     `gps-ungraded-statements-must-be-distinguishable` (GRADE keeps it, labelled ungraded);
     `who-unreviewed-recommendations-updated` (WHO re-reviews it).
   - Ruled: returns to the team (rule `unsupported-rule-returns-to-team`).
2. **At which strength overlapping rules merge.**
   - For "the lower": `owner-ruling-overlapping-rules-merge-at-lower-strength`;
     `grade-lowest-critical-outcome-sets-certainty` (GRADE takes the lowest certainty).
   - Against: `iso-identical-wording-identical-provisions` (ISO/IEC: one provision, one
     wording, which implies re-deciding the merged rule on its own evidence).
   - Ruled: the lower strength (rule `overlapping-rules-merge-at-lower-strength`).
3. **Whether a tool convention alone earns SHOULD.**
   - For: `rfc2026-recommended-from-accepted-wisdom` (an IETF Recommended level may rest on
     generally accepted technical wisdom).
   - Against: `grade-expert-opinion-not-evidence` (GRADE does not count opinion as evidence).
   - Ruled: it earns SHOULD (rule `strength-follows-evidence`).
4. **Whether a deviation from a SHOULD needs a recorded reason.**
   - For: `rfc9325-differ-with-documented-reasons`; `rfc2026-variance-recorded`.
   - Against: `rfc2119-should-weigh-before-differing` (RFC 2119 asks only that the
     implications be weighed).
   - Ruled: a recorded reason (rule `differ-from-should-with-reason`).
5. **Whether a safety-duty MUST needs GRADE-style criteria or only a label.**
   - For the label: `gps-ungraded-statements-must-be-distinguishable`; `gps-overuse-warned`.
   - For criteria: `grade-strong-despite-low-evidence-paradigms` (GRADE's five paradigmatic
     situations).
   - Ruled: the label, used sparingly (rules `safety-must-labelled-ungraded`,
     `safety-must-used-sparingly`).
6. **Whether a team may differ from a MUST.**
   - For "never": `owner-ruling-team-never-breaks-a-must`; `rfc2119-must-absolute`;
     `iso-requirement-no-deviation-if-conformance-claimed`.
   - Against: `rfc2026-variance-recorded` (the IETF allows a recorded variance even from a
     requirement).
   - Ruled: never (rule `team-never-breaks-a-must`).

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

- **What makes a rule name "overpromising".** No source defines the trigger, on either
  side, so it is not a split between sources. Rule `overpromising-name-renamed-with-alias`
  rests on `rfc9110-deprecated-alias` and `eslint-deprecated-rule-names-replacement` for the
  rename itself; the trigger is an assumption parked in the rules-decide contract's
  issues.md, which the owner can reverse there.

- `cookbook/guidelines/cookbook/recipe-quality/template-conformance` has two uncited MUSTs
  (`must-open-body-with-h1`, `must-match-title-to-heading`). The topic is listed in
  `research-exempt.json`, so its rules wait for its own research run.
