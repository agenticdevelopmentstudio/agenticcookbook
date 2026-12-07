# Review: task-breakdown

## Findings

none

## Checked

- R1.1 fix, every instance: `rules.md` **task-sized-hours-to-a-few-days** now reads "hours to a few days"; so do `a-build-must-establish.md` (line `task-sized-hours-to-a-few-days`), `a-complete-review-must-establish.md` bullet 4 and `what-a-reviewer-looks-for.md` bullet 6. No "couple of days" is left in any part.
- `rationale.md` paragraph 2 now attributes each figure to its source. Spolsky gives 2 to 16 hours a task (`small-tasks-hours-to-days`) and DORA no more than a few days a feature (`not-small-enough-is-the-pitfall`), with a week as too big in both. The sources' range is now stated as hours to a few days, which matches both claims' quotes.
- New text this round, "at planning or refinement" in **task-sized-hours-to-a-few-days**: it follows from cited claims `refinement-breaks-down-and-sizes` (Scrum Guide refinement breaks items into smaller ones) and `decompose-to-one-day-or-less` (Sprint Planning decomposes items into work of one day or less). It stays at SHOULD. The citation is unchanged and still ends the rule, and every cited id exists in research.json.
- The rule still matches its name, and its build-bar, review-bar and review-focus lines all state the same bound.
- `cookr roles check` gives ok, 30 rules, no findings and four skills generated.

## Rulings

- R1.1: fixed — every one of the five named instances now says "hours to a few days", and the rationale attributes 2 to 16 hours to Spolsky and a few days to DORA, as the cited claims state.
- R1.2: routed — this finding belongs to the sibling `issue-tracking` (**every-issue-has-one-owner**), not to task-breakdown, whose text needs no change. issue-tracking has passed stage 4 (review-2 verdict pass), so the finding goes in its integrate.md. That file does not exist yet, and this reviewer may write only this review.md, so the orchestrator must record the finding there.

## Lint

lint-artifact v2.0.2 on cookbook/guidelines/planning/project-management/task-breakdown (type: guideline; compliance file: guideline-formatting rules.md).

- PASS: FM-01 to FM-13 (frontmatter, UUID, rdid, index entry, related UUIDs, Change History, no placeholders), the summary, scope and conformance rules, gf-roled-parts, gf-named-rules, gf-rule-cites-research, gf-research-folder, gf-rfc-keywords, gf-structured-guidance, single-h1, no-skipped-heading-levels, references-marked-normative-or-informative, the change-history rules, stable-rule-identifiers, no-positional-rule-identifiers and examples-are-non-normative.
- WARN informative-part-says-so: "What a reviewer looks for", "A complete review must establish" and "A build must establish" do not open with an informative or normative statement.
- WARN keep-rule-lists-short: the Milestones group holds a single rule.
- WARN one-requirement-per-rule: `task-sized-hours-to-a-few-days` and `blocked-task-references-blocker` each hold several requirements.
- WARN no-subjective-terms: "brief note", "small enough" and "specific enough".
- Not checkable from the files: released-versions-immutable.
- Summary: Pass 28, Warn 4, Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
