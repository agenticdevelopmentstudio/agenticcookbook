# Review: exploratory-testing-charters

## Findings

none

## Checked

- The topic's `renames.json` now exists. It has seven entries: the six R1.1 named, with `anomaly-carries-all-four-parts` now pointing at the new name, plus `report-anomaly-where-what-expected-repeatable` -> `report-anomaly-where-observed-expected`. It matches `artifact.json` `rule_aliases` entry for entry.
- `report-anomaly-where-observed-expected` (SHOULD) no longer asks for repeatability or cites `pg-mozilla-at-will`. Every remaining citation is one the rule cited before. Repeatability now lives only in `repeatability-states-retry` (SHOULD). It still cites `pg-mozilla-at-will` and `bp-rst-already-reported`, and its added wording "how repeatable the problem was: whether it reproduced at will, occasionally or not at all" follows `pg-mozilla-at-will`'s quote. So `pg-mozilla-at-will` still has a rule.
- The rename is carried through: `a-build-must-establish.md`, `a-complete-review-must-establish.md` and `what-a-reviewer-looks-for.md` use the new name and wording. No guideline part still names `report-anomaly-where-what-expected-repeatable` or `anomaly-carries-all-four-parts`. The intro's "and how repeatable it was" sums up the finding rules as a whole and is now covered by `repeatability-states-retry`.
- `rationale.md` now credits the ten-minute heuristic to the Rapid Software Testing guide, which matches `bp-rst-ten-minute`.
- `rationale.md` has dropped the to-do-sheet rule from the SHOULD list and says it is a MAY. That matches `dispatch-sessions-as-todo-charters` and `ks-sbtm-todo-sheets`, which gives to-do sheets as "one way to dispatch" testers.
- `cookr validate` passed. The summary (`Exploratory testing: charter and time-box each session, …`) is unchanged and still describes the text.

## Rulings

- R1.1: fixed — the topic's `renames.json` is written with the renamed-away rules and kept in step with `rule_aliases`. It also records both anomaly names mapping to `report-anomaly-where-observed-expected`.
- R1.2: fixed — the anomaly rule is renamed `report-anomaly-where-observed-expected` and drops repeatability and `pg-mozilla-at-will`. Repeatability stays only in `repeatability-states-retry`, and both bars and the review focus are updated.
- R1.3: fixed — the ten-minute heuristic is credited to the Rapid Software Testing guide, and the to-do-sheet rule is taken out of the SHOULD list and stated as a MAY.

## Lint

/lint-artifact v2.0.2 on `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters` (run with cookr as the prompt gives it, compiled to the scratchpad; `cookr validate` passed): CLEAN.
- Shared checks FM-01 to FM-13: all pass.
- Guideline checks GF-01 to GF-03 and the named rules: all pass. They cover the summary, scope and conformance statement, named rules with RFC 2119 keywords and research citations, roled parts, the two declared slots, the research folder, Change History and references marked informative.
- GF-04 (Compliance section): WARN. There is no `## Compliance` section; the roled review-bar and build-bar parts do that job.
- Summary: Pass 29, Warn 1, Fail 0.

lint: clean

verdict: pass
