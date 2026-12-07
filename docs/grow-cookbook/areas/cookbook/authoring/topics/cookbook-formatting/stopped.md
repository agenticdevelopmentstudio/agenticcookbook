# cookbook-formatting: stopped (2026-12-07)

`review_findings.py status`: rounds 2, allowed_rounds 4, next `stop`, why
"the round the lossless failure opened failed".

## History

- Round 1 passed review with no findings. Stage 5 lossless then failed with 20 failures (lossless-1.md). This was its first lossless failure, so it earned one extra round.
- Round 2, the round that failure opened:
  - The author fixed L1.1–L1.7, L1.9, L1.10, L1.12, L1.13 and L1.15–L1.20.
  - The author ran three retargets with cookr: L1.6, L1.7 and L1.17.
  - The author disputed L1.8, L1.11 and L1.14. The review accepted all three, and they are now `dropped` entries.

## What failed

The round 2 review failed on two new findings, both in `what-a-reviewer-looks-for.md` (review-2.md):

1. Round 2 added two clauses that tie slot values to the values the examples use:
   - `structure.kind` limited to the four `structure-kinds` values;
   - the `rdid-pattern` limited to lowercase letters, digits and hyphens.

   A team that sets these slots differently would then get a valid manifest flagged. The fix is to delete both clauses.
2. `extended-objects-use-unevaluatedproperties` is now MAY, but the reviewer-focus line still flags an `allOf`-extended object that is closed with `additionalProperties` and gives no reason. The fix is to drop the clause, or apply it only where the schema takes the rule.

The skill gives a lossless failure exactly one round, and that round failed, so the topic stops. Both fixes are small reviewer-focus edits.
