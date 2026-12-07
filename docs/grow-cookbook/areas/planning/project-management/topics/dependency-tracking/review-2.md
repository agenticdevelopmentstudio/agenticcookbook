# Review: dependency-tracking

## Findings

none

## Checked

- `rules.md`: `track-dependency-availability-and-status` is gone. `review-dependencies-at-regular-points` now monitors each dependency's progress and status from agreement to fulfilment at the `dependency-review-cadence` points and controls changes to it, at SHOULD. It cites all five claims (`apm-monitor-throughout-life`, `projectone-regular-monitoring`, `ntt-review-regularly`, `azure-regular-review`, `kanban-guide-unblock-and-review`), and each one exists in research.json. SHOULD is no stronger than either of the merged rules.
- `renames.json` and `artifact.json` `rule_aliases` both map `track-dependency-availability-and-status` to `review-dependencies-at-regular-points`. The `dependency-review-cadence` line in `slots.md` names the surviving rule.
- `a-build-must-establish.md`, `a-complete-review-must-establish.md` (the SHOULD list and the slot line) and `what-a-reviewer-looks-for.md` no longer name the merged-away rule, and they describe the merged practice.
- "Timeline" is gone from `dependency-has-type-and-status` in `rules.md`, `intro.md`, `a-build-must-establish.md`, `what-a-reviewer-looks-for.md` and step 3 of `recording-and-tracking-a-dependency.md`. The date is left to `dependency-has-need-by-date`. The only "timeline" left in the parts is the tracker-view sense in `escalate-when-forecast-to-miss-need-by-date` and in Linear's description. Neither is a record field.
- `stale-status-is-a-signal` is now MAY and still rests only on `linear-update-staleness`. It moved to the MAY list in `a-complete-review-must-establish.md`, its build line reads "where used", and `what-a-reviewer-looks-for.md` reads "where the team marks one". In `rationale.md` it is described as a permission resting on Linear's optional feature. Step 4 of the how-to now makes marking optional. This now agrees with risk-tracking's `flag-overdue-risk-reviews` at MAY.
- `rationale.md`, third paragraph: the redundant "No source fixes a type vocabulary …" sentence is deleted.
- The text changed this round adds no claim beyond its citations. The rationale's "rules citing them stay at SHOULD or below" holds now that the Linear rule is MAY.
- Frontmatter: the summary is 155 characters and still matches the text. `related` lists the four sibling topics the intro links.

## Rulings

- R1.1: fixed — the two rules are merged into `review-dependencies-at-regular-points` at SHOULD with the union of their citations. The rename is recorded, and the slot line and the review, build and reviewer parts all match.
- R1.2: fixed — "timeline" is removed from `dependency-has-type-and-status` and from all five listed places, so the need-by date is the only date field.
- R1.3: fixed — `stale-status-is-a-signal` is MAY, and the review list, build line, rationale, reviewer text and how-to step are softened to match.
- R1.4: fixed — the repeated sentence is deleted from the third paragraph of `rationale.md`.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/dependency-tracking`, with cookr run from the adtoolkit rules-decide-phase-3 venv: CLEAN, 0 FAIL, 0 WARN. The frontmatter checks (FM-01 and FM-03 to FM-13) pass, and so do GF-01 to GF-03, `gf-named-rules` (30 named rules), the roled parts, `gf-rule-cites-research` and `gf-research-folder`. The repo-wide `cookr validate` fails, but none of its output mentions this artifact.

lint: clean

verdict: pass
