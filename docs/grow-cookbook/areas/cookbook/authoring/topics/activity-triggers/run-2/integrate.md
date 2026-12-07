# Integrate: activity-triggers

Not integrated. The topic stopped at stage 4. A lossless failure after round 2 opened one extra round, round 3, and round 3 failed review. Under the skill the topic stops there (`review_findings.py status`: `next: stop`, "the round the lossless failure opened failed").

## Rounds

- **Round 1** (41a1aa04): 56 rules (5 MUST, 41 SHOULD, 10 MAY), with a new `slots` part declaring `triggers-per-guideline` and one other slot. Seven unsupported rules were left out and two contradicted rules were rewritten at SHOULD. The review (986dbdea) failed with 5 findings:
  - R1.1, overlapping rules (5 cases).
  - R1.2, `retired-value-points-to-successor` above the "may" claim it cited.
  - R1.3, `repeat-runs-for-a-rate` and `log-loaded-guidelines` below their research.
  - R1.4, a "state why no existing value covers it" requirement no claim states.
  - R1.5, `few-focused-triggers` naming only the slot's maximum.
- **Round 2** (5d10008c): 55 rules (5 MUST, 42 SHOULD, 8 MAY). `trigger-filtered-on-demand` was merged into `load-by-activity-not-all`, and `trigger-one-meaning-one-label` was renamed `trigger-one-meaning`. All five findings were fixed, and the review passed with no new findings (570605f1).
- **Lossless after round 2** failed (8f82d99d, `lossless-2.md`, L2.1 to L2.64), checked with cookr 997334ea through every step of stage 5:
  - The map (31ae9648) added 6 moved entries for sentences round 2 reworded. It made 6 follows entries for restatements of rules the research returned (`one-to-five-triggers`, `order-specific-to-general`, `triggers-empty-until-classified`, `triggers-guideline-only`, `regenerate-index-after-change`, `trigger-index-not-hand-edited`), and tuned targets for 9 entries.
  - One judge judged all 161 entries, including the 45 below the 80% bar or on a tripwire: 109 passed and 52 failed (8663dc9c).
  - One retarget each went through for entries 8, 24, 25, 52 and 124. A fresh judge passed all five. cookr refused retargets to the judge's named carriers for entries 34, 35, 41, 83, 84, 90, 132 and 141. The other fails named no carrier.
  - The final run had 64 failures: 18 judged fails, plus 46 entries that fail cookr's word bar or a tripwire. 17 of the 46 were judged pass; cookr fails a sentence on the word bar or a tripwire even when it carries a judged pass.
- **Round 3** (60307b83): 55 rules (5 MUST, 42 SHOULD, 8 MAY). It carried 22 L findings and disputed 42. The reviewer ruled all 64 fixed or disputed-accepted, none open. The review (`review-3.md`) failed with 3 new findings, all in text the round changed to answer the lossless check:
  - R3.1: "slower second stage" in `pre-pr-audit` and "before it is admitted" in `triggers-from-canonical-taxonomy` bring back overlaps round 1 removed. The first also rests on the refuted `fowler-two-stage-pipeline`.
  - R3.2: the `load-by-activity-not-all` build line says guidelines "load only when an activity's trigger selects them". That contradicts `fallback-when-tags-miss` and `filter-only-when-corpus-outgrows-context`.
  - R3.3: the rationale says more than `lost-middle-position-degrades` and `cc-memory-size-200` claim.

## Strength

Round 1 raised `repeat-runs-for-a-rate` and `log-loaded-guidelines` from MAY to SHOULD (R1.3). After that, neither the round 3 reviewer nor the author found a rule below the strength its research supports. `pre-pr-audit` and `escalating-checkpoint-pattern` stay at SHOULD, capped by the refuted `fowler-two-stage-pipeline`.

## Conventions

The round 1 author found that the triggers row of `guide/introduction/conventions.md` goes past this research. The row says triggers are MUST canonical, one to five, ordered most specific first, on guidelines only, and `[]` until classified. The research returned the count, order, guideline-only and `[]` rules, and replaced `canonical-values-only` at SHOULD. `guide/introduction/trigger-guide.md` likewise gives "10-20" guidelines per query, which no source supports. Neither file was edited: the owner's Q12 ruling named guideline-formatting and principle-formatting only, and this topic did not integrate.
