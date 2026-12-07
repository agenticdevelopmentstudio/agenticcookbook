# Integrate: requirement-keywords

## Lossless

The stop after round 3 is void. The second lossless failure (L3.1 to L3.42, now `lossless-3.void.md`) came from a defect in `cookr roles lossless`, not from the topic's content. The defect had two parts. First, the check did not strip a cited rule's citation before matching the rule against its prior quote in `research/research.json`, so rules the research routed away (returned or replaced) were reported missing. Second, it had no way to account for a reference line whose source the research dropped. adtoolkit 63b488e8 fixes both: such rules now count as `returned` or `replaced`, and such reference lines count as `retired`. Stage 5 is re-run with the fixed cookr. The moved entries written only to cover a routed rule or a dropped reference link are removed from `lossless.json` (20 entries: 1 returned, 5 replaced, 14 retired).
