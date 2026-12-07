# Review: milestone-scheduling

## Findings

none

## Checked

- diff-2.md changes exactly two lines, both the R1.1 instances, and introduces no new absolute or normative-sounding wording in informative text.
- `taking-a-status-update.md` step 1 now reads "the date the update is as of, rather than today or the last save". That matches `status-date-is-not-view-or-save-date` (SHOULD NOT, claim: status-date-not-view-date), and the step still states the claim's substance.
- `building-a-milestone-schedule.md` step 7 now reads "From then on a date moves through the team's change control, and so does each allocation of contingency". It no longer states `keep-a-baseline-and-report-variance` (SHOULD, claim: baseline-and-variance) or `contingency-under-change-control` (SHOULD, claim: contingency-under-change-control) more strongly than the rules do.
- disputes.md records the two lossless-check entries (L-status-date, L-change-control) as deliberate R1.1 rewordings, each with `revised` naming the claims. These are consistent with the fix and need no reversal.
- The changed lines contain no factual error against the cited claims.
- The other informative parts that restate these rules (`a-build-must-establish.md`, `a-complete-review-must-establish.md`, `what-a-reviewer-looks-for.md`) were unchanged this round. They describe what the work must establish or what a reviewer looks for, and are not new text for review.

## Rulings

- R1.1: fixed — both instances are reworded as asked: step 1 uses "rather than" in place of "never simply", and step 7 drops "only". Each step now matches the SHOULD / SHOULD NOT strength of the rules it restates.

## Lint

/lint-artifact on cookbook/guidelines/planning/project-management/milestone-scheduling (cookr run as prescribed, compiled to scratchpad): Pass: all checks run | Warn: 0 | Fail: 0. RESULT: CLEAN. FM-01..FM-13 and GF-01..GF-04 pass. GF-04 notes the structure uses Rules/Slots/review and build bars instead of `## Compliance`. The repo-wide `cookr validate` reports undeclared-slot and prior-rule-kept rows on other artifacts (a planning sibling with `dependency-revie…`/`blocked-dependen…` rules, likely dependency-tracking, and guidelines under implementing). None of these rule names appear in milestone-scheduling, so they are not this topic's.
lint: clean

verdict: pass
