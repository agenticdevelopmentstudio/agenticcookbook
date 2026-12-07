# Review: milestone-scheduling

## Findings

- lossless.json / a-build-must-establish.md, the base build line "`link-milestones-by-logic-not-fixed-dates`: every activity and milestone is joined by logic links, each activity with a predecessor and a successor." (moved to `a-build-must-establish`). This round's gate still fails on it: `cookr roles lossless --base f7736c6943a7d03f4426f4cf02638d12b705ddf8 cookbook/guidelines/planning/project-management/milestone-scheduling` (cookr run as instructed) exits 1 with one failure: "the matched clause drops its negation (in 'and milestone dates come from that logic.')". The judged pass with pin `03b20f11…` is current, but `_judge` fails the entry before the verdict is read. This is the same class as L2.6: the gate reads the "not" in the rule name `link-milestones-by-logic-not-fixed-dates` as a negation, and the target unit's label is stripped. L2.6 was fixed by quoting that sentence word for word in rationale. This entry, the build line, was not quoted, so it is the second instance of the class and the only one still failing. No other base sentence trips this way: the gate reports this as its only failure. Fix: quote this build line word for word in rationale.md, beside the earlier rule wording of `link-milestones-by-logic-not-fixed-dates` that is already quoted, so that the sentence survives verbatim. Then re-run `cookr roles lossless` until it exits 0. Note: commit b8ef94f1 says "roles lossless passes", but against the committed folder it does not.
- rationale.md, the new paragraph "Four rules keep their earlier meaning, reworded or with more citations." This is wrong for one of the four. `estimate-without-padding` is neither reworded nor more cited: the next sentences say it is kept "word for word, still on the claim risk-margin-not-padding". The other three are right: `link-milestones-by-logic-not-fixed-dates` is reworded and cites more claims, `commit-after-uncertainty-narrows` adds early-commitments-sabotage-projects, and `explain-every-milestone-date-change` is reworded by the merge. Fix: "Four rules keep their earlier meaning; three are reworded or cite more claims, and `estimate-without-padding` is unchanged."

## Checked

- diff-3.md: every change this round is in rationale.md. The earlier sentences behind L2.1–L2.12 are quoted there word for word, and each quote is framed as earlier wording with the verdict that replaced it. No rule, bar, reviewer line or slot changed.
- I ran `cookr roles lossless` against base f7736c69. None of the twelve L2 sentences is among its failures. L2.6–L2.10 are counted verbatim (moved to `rationale`). L2.1–L2.5, L2.11 and L2.12 are kept word for word in rationale.md and so do not appear as moved entries.
- Rationale facts against research.json verdicts: `critical-chain-is-an-option` is supported on critical-path-vs-critical-chain and critical-chain-uses-buffers. Neither claim's text or quote mentions constant utilisation: they say "resource based" and that time is taken out of estimates into buffers, as rationale says.
- `link-milestones-by-logic-not-fixed-dates`, `estimate-without-padding` and `commit-after-uncertainty-narrows` are supported. The added claims named in rationale (milestone-dates-calculated-from-logic, avoid-hard-date-constraints, early-commitments-sabotage-projects) are on those verdicts and in rules.md.
- `blocked-milestone-has-issue-or-concern`, `milestone-has-status-and-target-date` and `track-more-often-than-reported` are contradicted, and `check-chains-by-topological-sort` is a slot. The claims rationale names for each are on those verdicts in research.json and routing.md.
- `milestone-chains-have-no-cycles` and `report-the-cycle-found` are supported, as rationale says ("both supported"). Both bars name `cycle-check-method` in place of the sort, as rationale says.
- No rule cites a `-prior` claim. The quoted earlier rules sit inline in rationale paragraphs, not as rule bullets. `cookr roles check` completes and compiles all four skills.
- renames.json and slots.md are unchanged and still consistent with rules.md.

## Rulings

- L2.1: fixed — the earlier critical-chain build line is quoted word for word in rationale, framed as earlier wording, and the gate no longer fails it.
- L2.2: fixed — the earlier blocked-milestone build line is quoted word for word in rationale, with the contradicted verdict that replaced it. The gate passes it.
- L2.3: fixed — the earlier review-bar cycle sentence is quoted word for word in rationale, under the slot verdict. The gate passes it.
- L2.4: fixed — the earlier status-date review-bar sentence is quoted word for word in rationale, under the contradicted verdict for track-more-often-than-reported. The gate passes it.
- L2.5: fixed — the earlier Jira/Microsoft Project conclusion is quoted word for word in rationale, with the slot verdict that replaced it. The gate passes it.
- L2.6: fixed — the earlier `link-milestones-by-logic-not-fixed-dates` rule is quoted word for word in rationale (verbatim, moved to rationale). Its build-line sibling still fails; that is raised as a new finding above.
- L2.7: fixed — the earlier `critical-chain-is-an-option` rule is quoted word for word in rationale (verbatim).
- L2.8: fixed — the earlier `estimate-without-padding` rule is quoted word for word in rationale (verbatim).
- L2.9: fixed — the earlier `explain-every-milestone-date-change` rule is quoted word for word in rationale (verbatim).
- L2.10: fixed — the earlier `commit-after-uncertainty-narrows` rule is quoted word for word in rationale (verbatim).
- L2.11: fixed — the earlier reviewer cycle line is quoted word for word in rationale. The gate passes it.
- L2.12: fixed — the earlier reviewer update-cadence line is quoted word for word in rationale. The gate passes it.

## Lint

/lint-artifact on cookbook/guidelines/planning/project-management/milestone-scheduling (cookr run as instructed):

```
Type: guideline | Compliance: cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md
[PASS] FM-01..FM-13, FM-11a (cookr validate: no errors for this artifact)
[PASS] gf-summary-statement, guideline-defines-scope, gf-roled-parts, gf-named-rules,
       gf-rfc-keywords, gf-structured-guidance, declare-values-left-to-implementer,
       references-marked-normative-or-informative, informative-part-says-so (Examples, Rationale, References)
[WARN] conformance-statement: no part says what following the guideline requires
[WARN] informative-part-says-so: the build-bar, review-bar and review-focus parts carry no normative/informative label (their roles may cover it)
=== LINT SUMMARY ===
Artifact: milestone-scheduling
Type: guideline
Pass: 20 | Warn: 2 | Fail: 0
```

lint: clean

verdict: fail
