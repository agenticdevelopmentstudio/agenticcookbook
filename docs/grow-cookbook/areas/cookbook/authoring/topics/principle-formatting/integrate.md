# Integrate: principle-formatting

Not integrated: the topic stopped at stage 5 on a second lossless failure.

## Review

Rounds 1 to 3 ended with a passing review at round 3. Round 4 was the round the first lossless failure opened, and its scoped review passed: 0 new findings, 6 L findings fixed and 61 disputed-accepted.

## Lossless

There are two recorded lossless failures.

- **The first, after round 3** (`lossless-3.md`, L3.1 to L3.67), was run with the fixed cookr (adtoolkit 63b488e8 and 9e51bece). It had 44 tripwires no target could meet and 23 judged fails. Entries 46 and 73 were each retargeted once and then judged pass. This failure opened round 4.
- **The second, after round 4** (`lossless-4.md`), had 106 failures after targets were re-tuned:
  - 43 tripwires no target can meet;
  - 5 judged fails;
  - 54 stale verdicts and 4 unjudged entries, which were not re-judged because the tripwires already decide the result.

  It stops the topic under the skill.

The round 4 review upheld every disputed L finding, on four grounds:
- the content belongs to a rule returned to the team;
- the content is a replaced rule's prior wording;
- the evidence or reference is not a claim in `research.json` (R1.6);
- "partly confirmed" or "kept for the owner" text that the second check and the empty owner list contradict.

`cookr roles lossless` has no way to record an upheld dispute, and a topic's own base sentence can never be `obsolete`. So text dropped on those grounds still counts as a tripwire. Examples:
- the reference lines for MD041, `const`, Astro, Building effective agents, GitHub Copilot, Google Paragraphs and Microsoft Scannable content;
- the H1-matches-title requirement;
- the statement's one to three sentences;
- the fixed Change History columns;
- the ~50-line body cap, now the `principle-body-line-cap` slot.

## Re-classification (2026-12-06, after cookr `follows`)

The stop is confirmed. `reclassification.md` sorts the 106 failures in `lossless-4.md` into three classes:

| Class | Count |
|---|---|
| (a) restates a returned or replaced rule, which `follows` covers | 13 |
| (b) dropped because its evidence is no research claim, or owner-kept or "partly confirmed" text with an empty owner list | 31 |
| (c) not shown to be (a) or (b) | 62 |

None of the 62 (c) loses supported content. 41 are still carried, failing only on stale or unjudged verdicts or matcher artifacts. The other 21 mix a routed rule's prior text with carried text.

A stop is void only if no deciding failure is (c), and (b) counts as genuine unless a rule routes it. No rule routes these 31 (b). They cannot be accounted as `follows` or `moved`, so no re-run could void the stop, and none was made.
