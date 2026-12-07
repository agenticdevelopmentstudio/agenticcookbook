# Integrate: cookbook-formatting

Not integrated. The topic stopped at stage 4. A lossless failure after round 2 opened one extra round, round 3, and round 3 failed review. Under the skill the topic stops there (`review_findings.py status`: `next: stop`, "the round the lossless failure opened failed").

## Rounds

- **Round 1** (09e7d4d2) failed review with 2 findings.
- **Round 2** (5ae45490): 37 rules. `schema-format-const` was merged into `cf-format-is-integer`. Round 2 passed review (9c9fa332).
- **Lossless after round 2** failed (7ed424b9, `lossless-2.md`, L2.1 to L2.47). It had 38 tripwires and 9 judged fails. The judge passed 90 of 103 judged entries.
  - Four follows entries named rules that this run renamed into slot rules: `schema-required-identity`, `schema-format-const-2`, `schema-rdid-pattern` and `schema-structure-kind-enum`. Those rules were not routed away, so these entries were remade as moved entries to the renamed rule plus `slots`, and three of them then passed.
  - Retargeting entries 78 and 110 was refused by the deterministic check.
- **Round 3** (c960e524): 38 rules. `extended-objects-use-unevaluatedproperties` was split out of `closed-objects-keep-an-extension-point`.
  - The round answered all 47 L findings. The reviewer ruled 29 fixed and 18 disputed-accepted, with none left open.
  - The review (`review-3.md`) raised one new finding. The round added an RFC 4122 link to `references.md` and to `meta.references`, and RFC 4122 is not a source in research.json.
- **Lossless after round 3** was not judged. A pre-run with cookr bb40287e (4e685a46) removed 16 entries the new text carries. It left 6 tripwires: five are sentences of disputed findings (L2.2, L2.8, L2.27, L2.39, L2.47), and the sixth is the old `closed-objects-keep-an-extension-point` rule. It also left 56 stale and 26 unjudged entries. With those tripwires the lossless check would have failed a second time.

## Strength

Neither round-3 reviewer nor author finds a rule below the strength its research supports.
- `cf-uuid-format` is SHOULD although its claims read as MUST-grade. The research sets it at SHOULD because no source requires a UUID.
- The rules about the team's values (slots) are SHOULD because the research gives no strength for them.

## Conventions

No disagreement with `guide/introduction/conventions.md`. Dates are stricter under RFC 3339.
