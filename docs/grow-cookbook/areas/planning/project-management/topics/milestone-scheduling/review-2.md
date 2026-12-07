# Review: milestone-scheduling

## Findings

none

## Checked

- rules.md, `consider-tracking-more-often-than-reported`: now "A team MAY track progress in the schedule more often than it reports it…", at the MAY that `consider-tracking-finer-than-reporting`'s `trust.basis` supports; it is the only claim cited.
- The build bar's line for that rule is now conditional ("where the team tracks progress more often than it reports it, …"). The clause is gone from the review bar's status-date bullet and from the reviewer focus. The rationale now calls the rule "a MAY".
- rules.md, `at-risk-milestone-names-its-risk`: `github-status-updates` is dropped from its citation. The remaining claims (`schedule-narrative-explains-changes`, `variance-root-cause-and-impact`, `linear-project-health-updates`, `prince2-highlight-reports-issues`, `prince2-issue-includes-concern`) carry the SHOULD.
- rules.md, `status-update-carries-status-and-target-date` is merged into `explain-every-milestone-date-change`. That rule now covers the update's status, the status of the key milestone dates (finish date included), the explanation of changes and the optional milestone date. It cites the union of both rules' claims and stays at SHOULD.
- In that merge, `github-status-updates` supports the status clause, which its basis allows; only its message is optional. `linear-milestones-optional-date` (basis: vendor documentation, no limit) supports the optional-date clause. No claim is cited above its strength.
- renames.json maps `status-update-carries-status-and-target-date` and `milestone-has-status-and-target-date` to `explain-every-milestone-date-change`. artifact.json `rule_aliases` carries the three old base names: `check-chains-by-topological-sort`, `milestone-has-status-and-target-date` and `track-more-often-than-reported`. `status-update-carries-status-and-target-date` existed only in draft 1, never in the base.
- The build bar, review bar and reviewer focus are brought into line with the merge. The separate `status-update-carries-…` build-bar line is gone. The review bar and reviewer focus now ask for "a status and the status of the key milestone dates, the finish date included". The milestone date stays optional.
- rationale.md, paragraphs 2 and 6: old rules are named by their old names: "check-chains-by-topological-sort", "milestone-has-status-and-target-date" and "track-more-often-than-reported". Each new name matches renames.json.
- rationale.md, paragraph 6 says in one sentence that the routing settled the open questions. owner-list.md confirms it lists no real split and no open question.
- intro.md and rationale.md now link `[adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660)`, and artifact.json `related` carries `23e55c7c-c16e-40d1-88a0-4b51148d2660`.
- what-a-reviewer-looks-for.md, the cycle bullet: the parenthetical with the slot's old value is deleted. The bullet reads "no check over the links by the team's `cycle-check-method`".
- R1.4(b) dispute: the "earlier second check" paragraph is a sentence of the topic's own base (current.md line 293). Under stage 5's lossless rules (references/stage-5.md, Step 1.2), `obsolete` is open only to a folded copy's sentence, and `follows` only to a sentence restating a returned or replaced rule. This paragraph is neither, so it has to survive. The draft labels it the earlier research's second check, separate from this research's check, and no rule rests on it.
- Every claim cited in rules.md exists in research.json. No rule cites a `-prior` claim.
- `cookr roles check` on the folder completes and compiles all four skills.

## Rulings

- R1.1: fixed — the rule is MAY; the build bar is conditional; the clause is out of the review bar and reviewer focus; the rationale says MAY.
- R1.2: fixed — `github-status-updates` is dropped from `at-risk-milestone-names-its-risk`'s citation.
- R1.3: fixed — the two rules are merged into `explain-every-milestone-date-change` at SHOULD, the merged-away name is recorded in renames.json, and the bars and reviewer focus match.
- R1.4: disputed-accepted — (a) and (c) are fixed. For (b), the author is right: the paragraph is a base sentence that the lossless gate cannot account for as obsolete or follows. It is labelled as the earlier check's history, and no rule rests on it.
- R1.5: fixed — both parts link project-record-linking by UUID, and `related` carries it.
- R1.6: fixed — the parenthetical is deleted.

## Lint

/lint-artifact on cookbook/guidelines/planning/project-management/milestone-scheduling (cookr run as instructed):

```
FM-01..FM-13, GF-01..GF-04, gf-summary-statement, gf-rfc-keywords, gf-named-rules,
gf-rule-cites-research, gf-roled-parts, declare-values-left-to-implementer,
guideline-defines-scope, references-marked-normative-or-informative, gf-research-folder: PASS
=== LINT SUMMARY ===
Artifact: milestone-scheduling
Type: guideline
Pass: 24 | Warn: 0 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: pass
