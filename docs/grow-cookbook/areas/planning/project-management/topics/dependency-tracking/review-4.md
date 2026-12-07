# Review: dependency-tracking

## Findings

none

## Checked

- `what-a-reviewer-looks-for.md`, third sentence, now reads "which can mark a dependency blocked or at risk", matching the `dependency-status-vocabulary` line in `slots.md`; a team using Linear's On track, At risk and Off track health (claim `linear-health-values`) now meets the check.
- `intro.md` opening paragraph now reads "Identify the delivery dependencies a team waits on, and the outward ones other projects raise on it, while it plans".
- `intro.md` scope sentence now covers "and the outward dependencies other projects raise on it", so the scope matches `identify-dependencies-during-planning`, its `a-build-must-establish.md` line, step 1 of `recording-and-tracking-a-dependency.md` and the first sentence of `what-a-reviewer-looks-for.md`.
- `identify-dependencies-during-planning` now reads "identify its dependencies while it plans its work", no longer clashing with the outward clause; it still cites `apm-document-type-source-spec-timeline`, whose quote names "type (inward/outward)", and the claim exists in research.json.
- The other changes in diff-4 (step 6 and the reviewer check moving "reaches/reached" to "passes/passed" the `blocked-dependency-escalation-threshold`; "rather than" to "not" in `keep-resolved-dependency-blockers`) were made under the lossless disputes and are outside this round's open findings; no new finding is raised on them per the scope of this round.

## Rulings

- R3.1: fixed — `what-a-reviewer-looks-for.md` now says the vocabulary "can mark a dependency blocked or at risk", matching the slot line.
- R3.2: fixed — `intro.md`'s opening paragraph and scope sentence both now name the outward dependencies other projects raise on the team, and `identify-dependencies-during-planning` now says "identify its dependencies", keeping its `apm-document-type-source-spec-timeline` citation.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/dependency-tracking` (guideline, compiled to scratch, checked against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`): CLEAN. Pass 31, Warn 4, Fail 0.
- [PASS] FM-01 to FM-13 (all 17 required meta fields, H1 matches title, links resolve, no placeholder text); GF-01, GF-02, GF-03 and the named-rule, RFC 2119, slot, research-citation, research-folder, informative-part, references and change-history-order rules. GF-04 not applicable (roled review and build parts stand in for `## Compliance`).
- [WARN] `one-requirement-per-rule`: some rules fold several requirements into one bullet (e.g. `identify-dependencies-during-planning`, `dependency-has-type-and-status`, `at-risk-dependency-logged-as-risk`).
- [WARN] `no-subjective-terms` / `rules-are-verifiable`: "clear, accountable owner", "brief reason", "enough text to recall its cause".
- [WARN] `informative-text-not-normative-sounding`: the informative "Recording and tracking" steps are imperatives.
- [WARN] `keep-rule-lists-short`: "A build must establish" has 27 items.
- `cookr validate` is red repo-wide from other artifacts (e.g. `guidelines/testing/flaky-test-prevention`); none of the lines read names this topic.

lint: clean

verdict: pass
