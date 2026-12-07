# Review: activity-triggers

## Findings

none

## Checked

- `rules.md` `load-by-activity-not-all` (changed this round) now says that each guideline is tagged with the activities it serves, using only closed-vocabulary values, and that guidelines load on top of a small always-loaded core. It points to `guideline-declares-activities` and `canonical-values-only` for the tagging requirement rather than restating it. Its requirement stays at SHOULD, so there is no unmerged overlap and no merge above the lower strength.
- The five claims `load-by-activity-not-all` added all exist in research.json, and a verdict names each one. `cc-memory-every-session-facts` is named by principles-always-loaded and keep-always-loaded-core-small. `cc-rules-no-paths-at-launch` is named by principles-always-loaded. `cc-rules-paths-frontmatter` is named by guideline-declares-activities. `z3919-nominate-candidate-term` and `z3919-candidates-not-admitted` are named by canonical-values-only. None is a `-prior` claim.
- The text added to `load-by-activity-not-all` follows those claims' quotes:
  - "keeps only what every session needs in its always-loaded tier" follows `cc-memory-every-session-facts`;
  - "loads unscoped rules at launch" follows `cc-rules-no-paths-at-launch`;
  - "declares a rule's scope in its frontmatter" follows `cc-rules-paths-frontmatter`;
  - the nomination of a candidate term follows `z3919-nominate-candidate-term`;
  - "not admitted until reviewed and approved" follows `z3919-candidates-not-admitted`.

  All are should-level or descriptive, and the rule is SHOULD.
- `rules.md` `measure-trigger-selection-with-labelled-tasks` (changed this round) adds the 27.5-39.5% agreement and description under-triggering as the reason for measuring. It cites `soler-monreal-consistency` (trust 60, a study of indexers using a controlled vocabulary; "in one study" keeps it at its scope) and `skill-creator-undertrigger` (trust 62). A verdict names both claims (fallback-when-tags-miss), and the second check refuted neither. The rule stays at SHOULD.
- `rationale.md`'s measuring entry (changed this round) adds "Tags and descriptions both miss (see `fallback-when-tags-miss`), so selection is measured as well as backed by a fallback". That matches the two rules.
- In `lossless.json`, the two triggers.yaml entries now follow `trigger-index-location` as well as `trigger-index-not-hand-edited` (and `regenerate-index-after-change`). routing.md returns all three rules (unsupported), and the prior text of `trigger-index-location` gives the path `cookbook/index/triggers.yaml`.
- The new drop reason for "No study backs 'most effective'…" in `lossless.json` is true on each point:
  - "most effective" occurs in research.json only in an unrelated context-engineering quote about agents;
  - the escalating-checkpoint-pattern verdict names only `fowler-two-stage-pipeline` (refuted, trust 46), `git-pre-commit-aborts` and `git-pre-push-prevents`;
  - `asvs-levels-increasing-depth` and `asvs-risk-reduction-vs-effort` state checking in proportion to stakes;
  - `check-cost-proportional-to-stakes` carries that practice at MAY and cites both.
- The changed lines are in the guideline folder: `rules.md` and `rationale.md` hold the draft.md text.
- `cookr roles check` reports ok, with 52 rules and no findings.
- The frontmatter `summary`, `tags`, `platforms` and `related` still describe the guideline. This round's changes alter none of them.

## Rulings

- L2.1: fixed — the entry now follows both `trigger-index-not-hand-edited` and `trigger-index-location`, whose prior text gives the path `cookbook/index/triggers.yaml`. routing.md returns both rules.
- L2.2: fixed — `load-by-activity-not-all`, one of the entry's targets, now says that each guideline is tagged with the activities it serves, using only values from the closed trigger vocabulary, and that guidelines load on top of a small always-loaded core. Every part of the sentence is in the targets.
- L2.3: disputed-accepted — no claim of research.json speaks of every agent host. The loading claims cover four hosts: Claude Code (`cc-rules-path-scoped-save-context`, `cc-rules-no-paths-at-launch`, `cc-skills-body-on-use`), Codex (`codex-skills-progressive-disclosure`), Cursor/Grok Build (`cursor-rule-types`) and Copilot (`copilot-applyto`, `copilot-both-files-used`). The research summary's "every agent host" lists only those same four. Restoring the unqualified universal would make the rationale say more than the claims, which breaks source fidelity, so the narrowed rationale is right. `lossless.json` still records this sentence as `moved` to rationale; as the dispute says, it should be re-recorded as `dropped` with this evidence before stage 5 re-judges it.
- L2.4: fixed — `measure-trigger-selection-with-labelled-tasks` now ties the 27.5-39.5% agreement (`soler-monreal-consistency`) and description under-triggering (`skill-creator-undertrigger`) to the need for a measurement as well as a fallback. The rationale says the same.
- L2.5: fixed — the drop reason no longer says the rationale states that no source gives a proportional-cost rule. It now names true evidence for both halves: "most effective" has no claim, and the "no source" half is contradicted by `asvs-levels-increasing-depth` and `asvs-risk-reduction-vs-effort`, which `check-cost-proportional-to-stakes` (MAY) cites.
- L2.6: fixed — the entry now follows `trigger-index-location` as well as `trigger-index-not-hand-edited` and `regenerate-index-after-change`. The path comes from `trigger-index-location`'s prior text, and routing.md returns all three rules.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/activity-triggers` (guideline v1.0.1, checked against `guideline-formatting/rules.md`, with cookr run from the adtoolkit rules-decide-phase-3 worktree):

- Fail: 0, Warn: 3. RESULT: CLEAN.
- Passed: FM-01 to FM-13 and FM-11a, GF-01 to GF-03, roled parts, named rules (52, kebab-case, each with an RFC 2119 keyword and claims), informative parts marked, references marked normative or informative, and GF-04 (covered by the review-bar and build-bar parts).
- `cookr validate` reports failures elsewhere (`rule-cites-nothing` under the testing guidelines) and none for this artifact.
- [WARN] `load-by-activity-not-all` is about 1,700 characters and carries its evidence inline (one-requirement-per-rule, conv-rationale-to-references).
- [WARN] Also long: `fallback-when-tags-miss`, `trigger-values-carry-key-terms`, `keep-always-loaded-core-small` and `measure-trigger-selection-with-labelled-tasks`.
- [WARN] keep-rule-lists-short: several subsections hold more than seven rules (SHOULD).

lint: clean

verdict: pass
