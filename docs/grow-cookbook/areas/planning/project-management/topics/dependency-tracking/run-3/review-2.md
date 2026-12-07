# Review: dependency-tracking

## Findings

none

## Checked

- `rationale.md`, second paragraph: the new text names where the "must" wording comes from. It quotes NTT DATA ("every dependency must have an owner", `ntt-owner-and-date`) and Project One (an "achievable and agreed delivery date", regular monitoring: `projectone-date-agreed-supplier-consumer`, `projectone-regular-monitoring`) correctly. It names APM / INCOSE UK as a practitioner SIG that disclaims an official APM position, which matches research.json's trust basis "the SIG disclaims an official APM position". It also says no primary source fixes a dependency record's fields. This matches the research limitation and the strength rule, so no rule is a MUST.
- `rules.md`: `reduce-dependencies-before-tracking` is renamed to `minimise-dependencies-between-teams`, and the new name matches the rule text and its four claims (`govs002-minimise-dependencies`, `dora-loosely-coupled`, `less-feature-teams-minimise`, `magennis-each-dependency-halves`). The old name no longer appears in any part file.
- `renames.json` maps `reduce-dependencies-before-tracking` to `minimise-dependencies-between-teams`, and `artifact.json` carries the same alias in `rule_aliases`.
- `a-build-must-establish.md`, `a-complete-review-must-establish.md` (the SHOULD list and the rule-specific line) and `what-a-reviewer-looks-for.md` all use the new name. The rewritten rule-specific review line no longer suggests an ordering and does not go beyond the rule's SHOULD.
- `intro.md` scope paragraph: running the risk register is handed to risk tracking with the link `cookbook:a55182ef-3144-407c-b64a-6377f37f5c63`, alongside the milestone-scheduling and record-linking hand-offs.
- `rules.md`, `at-risk-dependency-logged-as-risk`: the risk register is linked inline to risk tracking before the citation, the rule stays at SHOULD, and its citations (`apm-risk-with-management-plan`, `ntt-risk-drives-rag-escalation`) are unchanged.
- `cookr roles check` on the guideline compiles all role outputs (builder, build-verifier, reviewer, review-verifier) without error.

## Rulings

- R1.1: fixed — the rationale now limits the "must" wording to the NTT DATA and Project One consultancy articles and the APM / INCOSE UK SIG, notes the SIG's disclaimer, and says no standard or method owner mandates it and no primary source fixes a record's fields. This matches the requested fix and the research.
- R1.2: fixed — the rule is renamed `minimise-dependencies-between-teams`. renames.json and artifact.json `rule_aliases` record the old name, and the build bar, both review-bar lists and the rule-specific review line are updated.
- R1.3: fixed — risk tracking is linked both in the intro's scope paragraph and inline in `at-risk-dependency-logged-as-risk`.

## Lint

lint-artifact v2.0.2 on `cookbook/guidelines/planning/project-management/dependency-tracking` (type guideline; compiled with `cookr compile`; `cookr validate` reported "Validation passed").

- PASS: FM-01 to FM-13 (including FM-11a, links resolve), GF-01, GF-02, GF-03
- WARN: GF-04 — there is no `## Compliance` heading. The guideline uses "What a reviewer looks for", "A complete review must establish" and "A build must establish" instead.
- Summary: Pass 17 | Warn 1 | Fail 0 — RESULT: CLEAN
- `cookr validate` gave `prior-rule-kept` warnings for other guidelines only, outside this artifact.

lint: clean

verdict: pass
