# requirement-keywords: stopped (2026-12-07)

`review_findings.py status`: rounds 3, allowed_rounds 5, next `stop`, why
"a second lossless failure".

## History

- Round 2 passed review. Stage 5 lossless then failed (L2.1–L2.3, lossless-2.md).
- Round 3, the extra round for that failure:
  - L2.3 was fixed in what-a-reviewer-looks-for.
  - L2.1 and L2.2 were disputed. The review accepted both disputes, so they are now `dropped` entries.
  - A fresh judge passed both `dropped` entries and the 4 re-judged moved entries.

## What failed

Stage 5 lossless again exits 1, on one entry (lossless-3.md, lossless-run.json):

> **no-mixed-case-negation-or-may-not**: A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT.

- **Targets [no-mixed-case-negation, what-a-reviewer-looks-for]:** cookr's tripwire says "the matched clause drops its SHOULD NOT".
- **Retarget refused:** the earlier judged fail's pin no longer matches its targets, because round 3 changed what-a-reviewer-looks-for.
- **Dry runs, file restored afterwards:** targets [no-mixed-case-negation, no-may-not-for-prohibition], in either order, still fail the tripwire with "the matched clause drops its negation (in "A rule SHOULD NOT write 'MAY NOT'")".
  - no-may-not-for-prohibition holds that clause word for word.
  - So the negation tripwire appears to refuse a target that carries the clause verbatim. That is a cookr check to look at (adtoolkit), not something the draft can fix by wording.
