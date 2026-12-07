# Integrate: requirement-keywords

Not integrated: the topic stopped at stage 5 on a second lossless failure.

## Lossless

There are two recorded lossless failures. The first, after round 2 (`lossless-2.md`, L2.1 to L2.32), opened round 3. Round 3 passed review. The second, after round 3 (`lossless-3.md`, L3.1 to L3.42), stops the topic under the skill.

Part of both failures came from a defect in `cookr roles lossless`, which adtoolkit 63b488e8 fixes. The check did not strip a cited rule's citation before matching the rule against its prior quote in `research/research.json`, so rules the research had routed away were reported missing. It also had no way to account for a reference line whose source the research dropped. On 2026-12-06 stage 5 was re-run with the fixed cookr, and the entries that covered only a routed rule or a dropped reference link were removed from `lossless.json`: 20 entries, of which 1 was returned, 5 replaced and 14 retired.

The stop stands, because each failure kept real failures apart from the defect:
- **L2.** The rationale sentences that name ETSI, Bikeshed and idnits/OASIS.
- **L3.** Six failures still hold against the fixed cookr:
  - two judged fails: `gf-rfc-keywords-uppercase` (the fixed UPPERCASE requirement is now a SHOULD that follows the team's `keyword-case-convention` slot), and `should-is-recommendation` (weighing before a SHOULD NOT is now a SHOULD);
  - four tripwires:
    - `state-how-keywordless-text-is-read`: "one consistent style" is now split from it into `keep-one-requirement-style`.
    - `use-core-keyword-subset`: the rule now describes the five keywords instead of naming them.
    - `one-keyword-set-never-mixed`: the same.
    - The review-focus line: "bold adds none".
- **Another defect, not counted.** One L3 failure, the build-bar list line, came from a second cookr defect: a rule name inside a code span lends a negation or a number. The coordinator is fixing that one.

## Re-classification (2026-12-06, after cookr `follows`)

The stop is confirmed. `reclassification.md` sorts both deciding records into three classes:

| Record | (a) | (b) | (c) | Total |
|---|---|---|---|---|
| lossless-2 | 8 | 14 | 10 | 32 |
| lossless-3 | 10 | 14 | 18 | 42 |

- **A genuine loss:** `should-is-recommendation` is a supported rule that was not routed, yet weighing before a SHOULD NOT dropped from MUST to SHOULD (L2.26, L3.33).
- **(b):** 4 of the 14 in each record are routed by no rule. The other 10 are reference lines, which the fixed cookr now retires.
- **One rule per `follows` entry:** each names a single rule, so a sentence that restates several routed rules cannot pass (L2.6, L2.32, L3.12, L3.41).

No re-run was made, since none could void the stop.
