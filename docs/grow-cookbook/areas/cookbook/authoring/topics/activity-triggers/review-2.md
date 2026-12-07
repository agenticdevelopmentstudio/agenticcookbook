# Review: activity-triggers

## Findings

none

## Checked

- `rules.md` `log-loaded-guidelines` now cites `(claims: cc-instructionsloaded-log, cc-hooks-instructionsloaded-observability)`. Both claims exist in research.json. The added text (eager and lazy loads, path-matched loads included, observability, never a gate that blocks or decides a load) follows the hook quote ("fires at session start for eagerly loaded files and again later when files are lazily loaded … conditional rules with `paths:` frontmatter match … doesn't support blocking or decision control … for observability purposes"). It stays at SHOULD.
- `rules.md` `trigger-change-history` merges `significant-changes-in-history-note` and `rename-dated-in-history-note` at SHOULD, the strength of all three. It carries every claim the merged rules cited: `z3919-history-note-date-of-entry`, `z3919-history-note-date-added`, `skos-primer-historynote`, `z3919-scope-changes-history-notes` and `z3919-modified-term-history-and-use-reference`. Each is a should or a description, and the second check refuted none of them. "Meaning, form or scope" follows `skos-primer-historynote` and `z3919-scope-changes-history-notes`, and the dated rename or modification follows `z3919-modified-term-history-and-use-reference`.
- `rules.md` `guideline-declares-activities` absorbs `triggers-field-in-meta` at SHOULD and keeps all five claims (`cc-rules-paths-frontmatter`, `copilot-applyto`, `cursor-description-decides`, `skills-bp-description-critical`, `skill-creator-description-primary`). The two removed claims were a subset, so none was dropped.
- `rename-keeps-old-value-as-alias` still cites `z3919-modified-term-history-and-use-reference` for the USE reference. The merge moved only the dating half into `trigger-change-history`.
- `renames.json` and `artifact.json` `rule_aliases` both map `triggers-field-in-meta` to `guideline-declares-activities`, and `significant-changes-in-history-note` and `rename-dated-in-history-note` to `trigger-change-history`.
- `a-build-must-establish.md`, `a-complete-review-must-establish.md` and `rationale.md` no longer name the three merged-away rules. Their lines for the surviving rules describe the merged text. `changing-the-vocabulary.md` names none of them. The only other mentions are in `lossless.json`, which records earlier drafts.
- `cookr roles check` reports ok with 52 rules and no findings.
- Frontmatter `summary`, `tags` and `related` still describe the guideline; the merges change none of them.

## Rulings

- R1.1: fixed — `log-loaded-guidelines` cites `cc-hooks-instructionsloaded-observability` and states, at SHOULD, that the log covers eager and lazy loads (path-matched included) and is for observability, not a gate.
- R1.2: fixed — both groups are merged at SHOULD into `trigger-change-history` and `guideline-declares-activities`. Every claim is carried, the narrower terms are kept, and the merged-away names are in `renames.json` and `rule_aliases`. They are gone from the build and review bars and from the rationale.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/activity-triggers` (guideline v1.0.1, checked against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`):

- Pass: 23 | Warn: 2 | Fail: 0. RESULT: CLEAN.
- The checks that passed: FM-01 to FM-13 and FM-11a, GF-01 to GF-03, conformance-statement, guideline-defines-scope, gf-roled-parts, gf-named-rules, declare-values-left-to-implementer, informative-part-says-so, references-marked-normative-or-informative and gf-change-history.
- [WARN] no-subjective-terms: `review-tests-the-vocabulary` uses "adequate selection".
- [WARN] scope-holds-no-requirements: the intro puts the scope and the conformance statement in one paragraph.
- `cookr validate` reported nothing for this artifact.

lint: clean

verdict: pass
