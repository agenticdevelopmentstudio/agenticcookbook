# ingredient-formatting: stopped (2026-12-07)

`review_findings.py status`: rounds 3, allowed_rounds 4, next `stop`, why
"the round the lossless failure opened failed".

## History

- Round 1 failed review with 6 findings.
- Round 2:
  - The author's first draft failed step 7 (`rule_merges.py`, merged-above-lower-strength).
  - A fresh author made the alias `tmpl-analytics-events` point to the new SHOULD rule `analytics-event-names-default-to-platform-limits`.
  - The draft then passed review.
- Stage 5 lossless failed with 33 failures (lossless-2.md): 19 moved and 14 follows. All 49 dropped entries passed. This was its first lossless failure, so it earned one extra round. No retarget was used, because several of the failures were carried by no rule or part.
- Round 3, the round that failure opened:
  - The author answered L2.1–L2.33. It changed targets, changed `follows` entries to `moved`, recorded 11 new `dropped` entries and wrote 11 dispute lines. The review accepted all 11 disputes.
  - Draft-lossless sent back 0 sentences.

## What failed

The round 3 review failed on one new finding (review-3.md). L2.2 stays open because of it.

- Round 3 added "and any such check that is run passes" to the `section-structure-machine-checked` line of `a-build-must-establish.md`.
- That rule is a MAY. None of its claims says every check that is run must pass.
- The checks enforce SHOULD rules (`if-frontmatter-complete`, `if-section-order`, `present-section-uses-specified-heading`), so the clause sets the build bar above their strength.
- The fix: remove the clause, and add those three rules to the base sentence's `to` in `lossless.json`.

The skill gives a lossless failure exactly one round, and that round failed, so the topic stops.
