# Review: task-breakdown

## Findings

- `cookbook/guidelines/planning/project-management/task-breakdown/rationale.md`, the "Three rules came word for word …" paragraph, the sentence added this round: "step 6 now keeps the ordering and leaves a waiting task without an assignee or a priority of its own." This describes step 6 wrongly. Step 6 (breaking-work-into-tasks.md) says a waiting task "is not yet given an assignee, and its priority field may stay empty". It also still lets the backlog be ordered "by the tracker's priority levels", and a task ordered that way does have a priority. `defer-assignment-until-work-starts` says the same: a waiting task "needs neither an assignee nor a priority of its own". The rationale says step 6 removes the priority, but step 6 only allows the field to stay empty. This is the only instance in the changed text. Fix: reword the clause to match step 6, e.g. "step 6 now keeps the ordering, gives a waiting task no assignee yet, and lets its priority field stay empty." Leave the quoted earlier step unchanged, because that quote is what clears L3.1.

## Checked

- diff-4.md changes three places: the `task-sized-hours-to-a-few-days` rule, the blocked-task bullet in what-a-reviewer-looks-for (plus one new bullet), and the second, third and fourth paragraphs of the rationale. Nothing else changed.
- `task-sized-hours-to-a-few-days` now holds, word for word, the wording of the two rules merged into it at base f7736c69 (`task-sized-hours-to-a-few-days`, `split-large-estimates`). It also keeps the widened break-down sentence from `break-down-assign-and-prioritize-tasks`. Every part is SHOULD, the lowest strength among them, and it cites the union of the claims, so the merge is not raised above its weakest rule (criterion 5). The sentences overlap, but they stay inside one rule and add no requirement. Each still follows from what it cites: `small-tasks-hours-to-days` (Spolsky: a one-week task "is not breaking it down enough"), `not-small-enough-is-the-pitfall` (DORA: over a week is too big) and `linear-break-up-large-estimates`.
- The blocked-task reviewer bullet is again exactly the base text ("… with no specific blocker, or with no note giving the reason; resolved blocker notes discarded."). The new bullet, "A blocker note that does not name both the cause … and whom or what the task waits on.", matches `blocked-task-references-blocker` and the review bar.
- The rationale's new list of which rule cites which partly-supported claim matches rules.md. `trackers-record-blocked-by-links` is cited by `blocked-task-references-blocker` and `blocker-links-the-blocking-item`, and at base by `mark-blocked-tasks`. `waiting-for-names-whom` is cited by `blocked-task-references-blocker`, and at base by `mark-blocked-tasks`. `wbs-hundred-percent-rule` is cited by `breakdown-covers-all-scope`, and at base also by `work-package-activities-add-up`, which now cites `wbs-activities-add-up`.
- "The no-overlap rule comes from the same Wikipedia summary" matches claim `wbs-no-overlap`, which cites en.wikipedia.org "Work breakdown structure".
- "The earlier research found no source stating the other two … This research holds the second only as a recommendation or an option … still finds no source stating the third" is consistent with the base rationale, routing (`task-milestone-must-exist` returned, `blocked-task-references-blocker` replaced) and renames.json.
- The quoted earlier how-to step ("order the backlog, as a ranked list or by the tracker's priority levels, and give each todo an assignee and a priority") is word for word base step 6.
- Every non-empty line of every part of the folder (except history.md) appears in draft.md (scripted check: 0 missing).
- `cookr roles check` reports ok, 30 rules, no findings.
- Frontmatter summary (155 characters), tags and related still match the text. The round changed nothing that bears on them.

## Rulings

- L3.1: fixed — the rationale now quotes the base step 6 word for word ("The earlier how-to step told the reader to order the backlog, as a ranked list or by the tracker's priority levels, and give each todo an assignee and a priority"), so the sentence is carried where it is explained, not only against the task-has-assignee-and-priority check quote.
- L3.2: fixed — the base sentence "The 100% rule and the 80-hour rule come from Wikipedia's summary of the PMI standard, and PRINCE2 from the PRINCE2 wiki, because the primary texts could not be fetched." is restored word for word, with "100%". The no-overlap source is now its own sentence.
- L3.3: fixed — the rationale now gives "no source stating the other two; trackers only offer existing milestones to pick" as the earlier research's finding. It then says this research holds the second only as a recommendation, and still finds no source for the third. Nothing in the base sentence is lost or misstated.
- L3.4: fixed — the base wording "A task SHOULD be small enough to finish in hours to a couple of days; a task of a week or more has not been broken down enough." is now in the rule `task-sized-hours-to-a-few-days` itself, at SHOULD. The requirement is no longer carried only by a quote in the rationale.
- L3.5: fixed — "a task estimated at a week or more SHOULD be broken into smaller tasks" is now in the rule `task-sized-hours-to-a-few-days` at SHOULD. The rationale now says "The merged rule carries all three at SHOULD".
- L3.6: fixed — the reviewer bullet is restored word for word to the base text, so "resolved blocker notes discarded" again matches its source without a dropped negation. The added "both cause and whom or what" check is a separate bullet.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/task-breakdown`, with cookr run as the prompt prescribes:

- Shared checks FM-01 to FM-13 and FM-11a: all PASS. The repo-wide `cookr validate` fails, but none of its rows names task-breakdown.
- Guideline checks: GF-01 to GF-04, gf-roled-parts, gf-named-rules / gf-rule-cites-research, informative-part-says-so, conformance-statement and guideline-defines-scope, and references-marked-normative-or-informative: all PASS.
- WARN keep-rule-lists-short: "Task wording" holds 8 rules, one over the seven-item guide.
- WARN one-requirement-per-rule: `task-sized-hours-to-a-few-days` states three requirements and repeats itself. Its wording now carries the merged rules word for word, because that is what clears L3.4 and L3.5. A WARN is not an error.
- WARN gf-rule-cites-research: several rules carry 8 claim citations. This notes how heavily they are cited and is not a failure.
- LINT SUMMARY: Pass 23 | Warn 3 | Fail 0. RESULT: CLEAN.

lint: clean

verdict: fail
