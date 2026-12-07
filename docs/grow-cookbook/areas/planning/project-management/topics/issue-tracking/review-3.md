# Review: issue-tracking

## Findings

none

## Checked

- diff-3.md is empty. The round-3 commit (c0f55234, "lossless round") changed no guideline text. It touched only `lossless.json` and the topic's `draft-lossless.json`, so no rule, bar, focus, how-to, example or rationale text is open to a new finding this round. There is no disputes.md.
- In `lossless.json`, the seven base sentences that L2.1 to L2.7 judged as failing under `follows` were taken out of `follows`. They are now `moved` entries, retargeted to the parts the judge's own notes named as carrying their content. Each entry keeps its `follows` rule for the part that went back to the team.
- L2.1's sentence now targets `a-complete-review-must-establish`. Bullet 2 there carries separate fields, the defined scale (the `issue-severity-scale` slot, whose levels are each described by impact) and severity set by an assessor rather than the reporter.
- L2.2's sentence also targets `a-complete-review-must-establish`. Bullet 3 there carries the time limit (`triage-time-limit`), the named triager or rotation, the awaiting-triage mark and exactly one owner.
- L2.3's sentence also targets `a-complete-review-must-establish`. Bullet 4 there carries immediate attention, raising the issue beyond its assignee and the owned-or-escalated test. "Beyond the triage queue" became "beyond its assignee", which is the wording of the claim `critical-notifies-beyond-assignee` and matches the judged-pass dropped entry for **escalate-critical-issues**.
- L2.4's sentence now targets `triaging-a-new-issue`. Step 5 there carries the owner within `critical-issue-assignment-time`, or escalation by the documented path.
- L2.5's sentence now targets `what-a-reviewer-looks-for`. Bullet 5 there carries one field for both severity and priority, and the undefined scale. "Levels judged by something other than impact, such as being a regression" is the returned part of **define-issue-severity-levels**: research limitations say no source holds that a regression neither raises nor lowers severity. The entry's `follows` covers it, so its absence from the target is not a finding (criteria 5).
- L2.6's sentence now targets `what-a-reviewer-looks-for`. Bullet 7 there carries all three clauses.
- L2.7's sentence now targets `what-a-reviewer-looks-for`. Bullet 8 there carries both clauses.
- I ran `cookr roles lossless --base f7736c69` and it exits 1. Its counts: judged-fail 0, reworded-unjudged 7, missing 0, 164 checked. The only failures left are these seven retargeted entries, each marked "reworded, and no judged pass". They are waiting for the independent judge's verdict on the new targets. That pinned judging is the pipeline's own step, not a review finding, and this review writes no verdicts into `lossless.json`.
- `cookr roles check` on the folder compiles all the roles: build-verifier, reviewer and review-verifier.
- `integrate.md` holds task-breakdown's routed R1.2 against **every-issue-has-one-owner**. The orchestrator handles it at the integrate step. It is not one of this round's open findings, and this round changed no text it touches.

## Rulings

- L2.1: fixed — the sentence is now `moved` to `a-complete-review-must-establish`, whose bullet 2 carries separate fields, the defined scale and assessor-set severity, as the judge's note named. Only the returned **define-issue-severity-levels** part stays under `follows`.
- L2.2: fixed — the sentence is now `moved` to `a-complete-review-must-establish`, whose bullet 3 carries the named triager or rotation and exactly one owner, as the judge's note named.
- L2.3: fixed — the sentence is now `moved` to `a-complete-review-must-establish`, whose bullet 4 carries immediate attention, raising beyond the assignee (the `critical-notifies-beyond-assignee` wording) and owned-or-escalated.
- L2.4: fixed — the sentence is now `moved` to `triaging-a-new-issue`, whose step 5 carries escalation by the documented path, as the judge's note named.
- L2.5: fixed — the sentence is now `moved` to `what-a-reviewer-looks-for`, whose bullet 5 carries one field for both severity and priority and the undefined scale. The regression clause is the returned part of **define-issue-severity-levels**, kept under `follows`.
- L2.6: fixed — the sentence is now `moved` to `what-a-reviewer-looks-for`, whose bullet 7 carries "no named person or rotation triages", as the judge's note named.
- L2.7: fixed — the sentence is now `moved` to `what-a-reviewer-looks-for`, whose bullet 8 carries "no owner or more than one" for every issue, as the judge's note named.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking` (guideline, v1.0.3, checked against `guideline-formatting/rules.md`). cookr compiled the guideline to the scratchpad. No file was changed.

- PASS: FM-01 to FM-12. That covers the frontmatter, the UUID, the index entry and rdid, semver, MIT, the copyright, the dates, the summary, the H1 matching the title, and a Change History.
- PASS: FM-11a (all 4 `related` UUIDs and the in-text `cookbook:` links resolve) and FM-13 (no placeholder text).
- PASS: GF-01 to GF-04 (summary statement, structured parts, an RFC keyword in every rule, the conformance statement). Also PASS: roled parts, single H1, no skipped heading levels, informative parts saying so, list lengths, and the change history.
- WARN: no-subjective-terms. Some rules use unmeasured words: "promptly", "light enough", "actively managed", "few", "small", "reasonably help".
- WARN: one-requirement-per-rule. Some rules bundle several requirements, for example `issue-records-minimum-fields`, `track-resolution-status` and `escalate-critical-issues`.
- The whole-repo `cookr validate` fails on rules in other artifacts. It reports nothing for this one.
- Summary: Pass 40 | Warn 2 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
