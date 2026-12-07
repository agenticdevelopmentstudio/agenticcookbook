# Review: milestone-scheduling

## Findings

none

## Checked

- Diff-2 changes only the five lines R1.1 named. Each matches the requested fix word for word. No other text changed.
- `a-build-must-establish.md`, line `one-place-for-the-target-date`: it now carries both parts of the rule in `rules.md`, the single place and "every level of schedule reporting drawn from that one schedule". That follows claim `single-schedule-dataset`.
- `a-build-must-establish.md`, line `link-milestones-by-logic-not-fixed-dates`: it now requires each milestone date to be calculated through logic, not placed by a fixed date. That matches the rule and claim `milestone-dates-calculated-from-logic`.
- `a-build-must-establish.md`, line `schedule-has-start-and-finish-milestones`: it now carries "no work before the start milestone and all of the scope done before the finish milestone". That matches the rule and claims `start-and-finish-milestones` and `sequence-with-logic`.
- `a-complete-review-must-establish.md`, line 11: it now carries both parts of `document-schedule-changes`. Every change made during statusing is documented, and every salient one is justified with its effect. This follows claim `schedule-narrative-explains-changes`. The line also keeps the key-milestone date explanation.
- `what-a-reviewer-looks-for.md`, line 16: it now flags a change made during statusing that is not documented. This covers the first requirement of `document-schedule-changes`.
- The changed lines bring in no new requirement beyond what their rules state. They also make no rule stronger than its SHOULD.
- The published guideline files match `draft.md` on every changed line.

## Rulings

- R1.1: fixed — all four instances were rewritten as the finding asked: the three build-bar lines, the complete-review line and the reviewer-focus bullet. Each bar line now carries every requirement of its rule.

## Lint

Linted the compiled artifact with cookr, run as instructed. `cookr validate` reports no findings for this artifact.
- FM-01 to FM-13: all pass. Frontmatter is complete, the id is in `index.json`, related UUIDs and in-text links resolve, and there is no placeholder text.
- GF-01 to GF-03: pass.
- GF-04: WARN. There is no `## Compliance` section, but the current format no longer asks for one. The review and build bars do that job here.

```
=== LINT SUMMARY ===
Artifact: milestone-scheduling
Type: guideline
Pass: 17 | Warn: 1 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: pass
