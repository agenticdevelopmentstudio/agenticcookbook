# Review: activity-triggers

## Findings

- `rules.md` and `a-build-must-establish.md`: this round's lossless edits bring back overlaps that round 1 fixed (R1.1(2) and R1.1(3); review-2 recorded both repeats as removed). Criteria 5 says two rules requiring the same practice are a finding. Every instance: (1) `pre-pr-audit` now says "as a slower second stage after the fast commit build", and its build line says "as a second stage after the commit check". Both repeat `escalating-checkpoint-pattern`, which holds the escalation ("each later checkpoint running a broader, slower set ... the way a two-stage pipeline puts a slower second stage after its fast first stage"), and that rule's build line ("each later checkpoint runs a broader, slower set of checks than the one before it"). The added clause also rests only on `fowler-two-stage-pipeline`, which the second check refuted because its quote does not hold the slower second stage. (2) `triggers-from-canonical-taxonomy` now says the editor "reviews every new or nominated value before it is admitted to the vocabulary", and its build line says "every new value was reviewed by the editor before it was admitted". Both repeat the hold-until-approved practice that R1.1(3) gave to `candidate-values-marked-until-approved` ("held apart from the admitted values until the vocabulary's editors approve it", claim z3919-candidates-not-admitted). Fix: remove "as a slower second stage after the fast commit build" from `pre-pr-audit` and "as a second stage after the commit check" from its build line; `escalating-checkpoint-pattern` already carries L2.47's second stage. Remove "before it is admitted to the vocabulary" from `triggers-from-canonical-taxonomy` and "before it was admitted" from its build line; `candidate-values-marked-until-approved` already carries L2.50's hold until approval.
- `a-build-must-establish.md`, the `load-by-activity-not-all` line now reads "guidelines load only when an activity's trigger selects them". That says more than the rule: the rule says an agent loads the guidelines its triggers select "not every guideline", and it has no "only". The line also contradicts two other rules of this guideline. `fallback-when-tags-miss` (SHOULD) requires selection by description over all guidelines when the triggers miss. `filter-only-when-corpus-outgrows-context` (MAY) lets a corpus that fits the prompt load whole. A build that keeps either rule would fail this line. The line also repeats itself ("... and the agent loads the guidelines its activity's triggers select"). Fix: scope the "only" to those two rules, for example "apart from the fallback of `fallback-when-tags-miss` and a whole corpus under `filter-only-when-corpus-outgrows-context`, guidelines load only when an activity's trigger selects them, not every guideline", and drop the repeated clause.
- `rationale.md`, the new text in the `load-by-activity-not-all`, `principles-always-loaded`, `log-loaded-guidelines` entry says more than its claims. Every instance: (1) "the published evaluations the research draws on, Lost in the Middle and Chroma's context-rot report, both find models less reliable as input grows longer". Claim `lost-middle-position-degrades` says only that performance degrades with the *position* of relevant information in long inputs, and the same entry says exactly that one sentence earlier. `lost-middle-more-documents-marginal` reports small gains, not a loss. Only `chroma-context-rot-nonuniform` finds a decline as input grows. (2) "Claude Code finds that a longer instruction file reduces adherence". Claim `cc-memory-size-200` says files over 200 lines "may reduce adherence", and its trust basis says the effect is "stated without a published measurement", so "finds" turns an unmeasured "may" into a finding. Fix: make (1) say that Chroma's report finds performance falling as input grows and that Lost in the Middle finds it sensitive to where the relevant information sits; make (2) say "Claude Code warns that a file over 200 lines may reduce adherence".

## Checked

- Every rule's citations (55 rules) exist in research.json. Each cited claim is named by some verdict, and no rule cites a `-prior` claim. The new citation `skills-bp-metadata-preloaded` on `trigger-values-carry-key-terms` qualifies on all three counts and supports "hosts preload only that text".
- `fallback-when-tags-miss`'s new "four rule activation modes (always, by description, by file pattern and by mention)" matches `cursor-rule-types`.
- `trigger-single-canonical-label`'s second MUST ("each trigger value MUST have no more than one canonical label") matches `skos-s14-one-preflabel` and `skos-primer-one-preferred-label`.
- `retired-value-marked-retrieval-only`'s second MUST (the dated status change) matches `z3919-retained-term-marked` ("the date of its change in status must be recorded").
- `canonical-values-only` now carries the merged `add-trigger-to-guide-first` (nominate a candidate instead of writing an unlisted value) at SHOULD, as the routing replaced it from z3919-nominate-candidate-term and z3919-candidates-not-admitted. No `-prior` wording or citation returns.
- `trigger-scope-note-per-value` "(when it fires)", `vocabulary-periodic-review` "never finished" (z3919-continuing-maintenance), `triggers-field-in-meta` and `keep-always-loaded-core-small` ("one host, Codex ... another, Claude Code") and `principles-always-loaded` ("the foundation that applies to every task") each add wording their cited claims support. No rule's strength changed.
- `intro.md` ("only values admitted to the cookbook's closed trigger vocabulary", "reject unlisted trigger values with tooling") agrees with `canonical-values-only` and `validate-trigger-values-mechanically`.
- The new Examples paragraph uses `writing-tests` and `api-integration`, which are both rows of the canonical table in `guide/introduction/trigger-guide.md`. That file exists, as the review focus's new parenthesis says, and the new text carries no count.
- The rewritten build lines (`canonical-values-only`, `trigger-single-canonical-label`, `trigger-scope-note-per-value`, the rename, retire and retired-value lines, and `vocabulary-periodic-review`) each match their rules. The review-focus reorder of the review-policy item changes no meaning.
- The rationale's new "Copilot has `applyTo`, and Pinecone filters by metadata" (copilot-applyto, pinecone-in-filter) and the closing Z39.19/SKOS list (no examples) match their claims.
- research.json has no SKOS or Z39.19 claim about an example for each value, no `ev-human-cant-pick-tool`, and no OpenAI file search, IFScale, RAG-MCP, Stack Overflow create-tags, raw skill-creator, advanced-tool-use, IIR-PDF or Z39.19 download/6484 source. The disputes that rest on those absences hold.
- `cookr roles check` returns ok, with 55 rules and no findings. The review bar lists all 55 rules once each (5 MUST, 42 SHOULD, 8 MAY), and routing, owner-list and renames.json are honoured. Frontmatter `summary` (149 characters), `tags` and `related` still describe the guideline.

## Rulings

- L2.1: disputed-accepted — no claim places the field after `approved-date`. That placement is the cookbook's convention, kept in how-to step 3 and in the rationale, and the `triggers` field itself is kept by `triggers-field-in-meta`.
- L2.2: fixed — the merged `trigger-filtered-on-demand` content ("guidelines load only when an activity's trigger selects them") is now in `load-by-activity-not-all`'s build line. Its unscoped "only" is a new finding above.
- L2.3: disputed-accepted — "light checks during active work" comes only from `escalating-checkpoint-pattern-prior`, and a `-prior` claim is never evidence.
- L2.4: disputed-accepted — no claim covers "once" or "before the pull request is opened". github-required-status-checks gives "before changes merge", which the rule says, and the flagged number is a matcher artifact.
- L2.5: disputed-accepted — R1.4 removed the stated-reason requirement because no claim states it, and the editor's first decision is in `triggers-from-canonical-taxonomy`.
- L2.6: disputed-accepted — research.json has no claim asking for an example for each value. The definition and the scope note ("when it fires") are carried.
- L2.7: disputed-accepted — "no two values share a meaning" is the constraint R1.1(4) gave to `trigger-single-canonical-label`. `trigger-values-not-redundant` states z3919-unambiguous-definition as given.
- L2.8: disputed-accepted — the routing replaced `canonical-values-only` at SHOULD from z3919-nominate-candidate-term and z3919-candidates-not-admitted, so the old MUST bar cannot return. The review focus now names the canonical table.
- L2.9: disputed-accepted — the stated reason was removed by R1.4. The editor's review is in `triggers-from-canonical-taxonomy`, and the hold until approval is in `candidate-values-marked-until-approved`.
- L2.10: disputed-accepted — "an example" has no claim (see L2.6), and every other item is carried by its own rule.
- L2.11: fixed — the rename, retire, retired-value and no-delete build lines now state each item: the dated rename, the old value kept as an alternative label, the considered change or retirement, the dated status change, and no delete without retagging.
- L2.12: disputed-accepted — "examples" has no claim and "why no existing value covers it" was removed by R1.4. Step 2 now says "after the editor has reviewed it and it is in the table".
- L2.13: disputed-accepted — `order-specific-to-general` was returned to its team as unsupported, and criteria 5 says its absence is never a finding.
- L2.14: disputed-accepted — `triggers-empty-until-classified` was returned to its team as unsupported.
- L2.15: disputed-accepted — "most specific first" is the returned `order-specific-to-general`. The example list is kept.
- L2.16: fixed — the intro carries the whole sentence again ("only values admitted to the cookbook's closed trigger vocabulary", "a small always-loaded core").
- L2.17: fixed — the intro now says to "reject unlisted trigger values with tooling", matching `validate-trigger-values-mechanically`.
- L2.18: disputed-accepted — `tune-recall-first` was returned to its team as unsupported.
- L2.19: fixed — the rationale now says every agent host the research covers loads context selectively, which its host claims support.
- L2.20: fixed — `fallback-when-tags-miss` names Cursor/Grok Build's four activation modes, as `cursor-rule-types` gives them.
- L2.21: disputed-accepted — OpenAI file search is not a source in research.json. `applyTo` and Pinecone's metadata filter are in the rationale.
- L2.22: disputed-accepted — IFScale and RAG-MCP are not sources in research.json. The sentence the author added for this finding misstates Lost in the Middle, which is a new finding above.
- L2.23: disputed-accepted — "examples" has no claim. The rest is in the rationale's closing Z39.19/SKOS sentence.
- L2.24: disputed-accepted — the routing dropped the unsupported counts and made the stale totals into slots (`pre-commit-set-size`, `triggers-per-guideline`).
- L2.25: disputed-accepted — "most effective" comes only from a `-prior` claim, and the rationale already says that no source states a proportional-cost rule.
- L2.26: disputed-accepted — the sentence described the prior text and its open questions, which the routing has settled. It describes the routing, not the guideline.
- L2.27: disputed-accepted — research.json holds Z39.19 at download/12591, which the references use. The download/6484 URL is not a source.
- L2.28: disputed-accepted — research.json holds skill-creator at its github.com blob URL, which the references use, and "advanced tool use" is not a source. Contextual Retrieval is kept.
- L2.29: disputed-accepted — OpenAI File search is not a source. The Pinecone reference is kept.
- L2.30: disputed-accepted — the create-tags privilege page is not a source. The tagging and tag-synonym sources are kept.
- L2.31: disputed-accepted — IFScale and RAG-MCP are not sources. Lost in the Middle and Context Rot are referenced.
- L2.32: disputed-accepted — the yorku PDF is not a source. The IIR chapter 8 pages that research.json holds are referenced.
- L2.33: disputed-accepted — tool-search documentation is not a source, and the frontmatter references list every host document research.json holds.
- L2.34: disputed-accepted — "10-20" is an unsupported count that the routing dropped. Loading by activity is carried.
- L2.35: disputed-accepted — the sentence cited only a `-prior` claim, and its supported part (cc-rules-skills-for-task-specific) is in the rationale.
- L2.36: fixed — "loading all of them wastes context and dilutes signal" now opens `load-by-activity-not-all`'s reason, backed by ctx-eng-finite-resource and ctx-eng-smallest-high-signal.
- L2.37: disputed-accepted — lost-middle-more-documents-marginal says "more than 20", and its quote has no 50.
- L2.38: disputed-accepted — "~12" is an unsupported count. The Examples part now has the `writing-tests` query "instead of all of them".
- L2.39: disputed-accepted — no claim covers "after `approved-date`", and `triggers-field-in-meta` now names "one agent host's rules" with the replacement claim ids.
- L2.40: disputed-accepted — "few, universal, load-bearing" stood on a `-prior` claim alone.
- L2.41: fixed — `principles-always-loaded` now says principles are "the foundation that applies to every task".
- L2.42: fixed — `keep-always-loaded-core-small` now says "one host, Codex ... and another, Claude Code".
- L2.43: disputed-accepted — "~12" is unsupported, and the rest is now in the Examples part.
- L2.44: fixed — the Examples part now has the `api-integration` query that returns the networking and security guidelines.
- L2.45: disputed-accepted — R1.3(2) raised `log-loaded-guidelines` to SHOULD from cc-instructionsloaded-log, and restoring MAY would put it below its research.
- L2.46: disputed-accepted — "most effective" and "lightweight guardrails during active work" come only from a `-prior` claim. The staging and both sets are kept.
- L2.47: disputed-accepted — "once", "before a pull request is opened" and the example checks have no claim, and the second stage is `escalating-checkpoint-pattern`'s. The clause re-added to `pre-pr-audit` for this finding is a new finding above.
- L2.48: disputed-accepted — R1.4 removed the stated-reason requirement.
- L2.49: fixed — `canonical-values-only` now says "when no existing trigger value fits, an author nominates a new value as a candidate ... rather than write an unlisted value into a guideline".
- L2.50: fixed — the editor's review is in `triggers-from-canonical-taxonomy`, and the hold until approval is in `candidate-values-marked-until-approved`. The repeated "before it is admitted" is a new finding above.
- L2.51: disputed-accepted — no claim covers an example for each value. The ISO 25964-1/SKOS practice, the definition, the scope note and the preferred value are carried.
- L2.52: fixed — `trigger-single-canonical-label` now states "each trigger value MUST have no more than one canonical label".
- L2.53: disputed-accepted — the MUST NOT would bring back the overlap with `trigger-single-canonical-label` that R1.1(4) removed.
- L2.54: disputed-accepted — research.json has no `ev-human-cant-pick-tool`. The rule keeps z3919-scope-note-uses.
- L2.55: fixed — `trigger-values-carry-key-terms` now says "until a guideline loads, only that text stands for it in matching", and cites skills-bp-metadata-preloaded.
- L2.56: fixed — `retired-value-marked-retrieval-only` now states the dated status change at MUST, as z3919-retained-term-marked's "must be recorded" supports.
- L2.57: fixed — `vocabulary-periodic-review` now says "a vocabulary is never finished".
- L2.58: disputed-accepted — R1.3(1) raised `repeat-runs-for-a-rate` to SHOULD from skill-creator-split-and-repeat.
- L2.59: fixed — the review focus now flags a value "not in the canonical table in `guide/introduction/trigger-guide.md`".
- L2.60: disputed-accepted — R1.4 removed the stated reason. A value admitted with no editor's review is still flagged.
- L2.61: disputed-accepted — the cap of five is the slot `triggers-per-guideline` (R1.5), and so-five-tags-max is one product's cap.
- L2.62: disputed-accepted — `triggers-guideline-only` was returned to its team as unsupported.
- L2.63: disputed-accepted — "no example" has no claim, "two values with one meaning" is the R1.1(4) constraint flagged as "an activity with two canonical values", and the "1" is a matcher artifact.
- L2.64: fixed — the review-policy item now says "a review that did not count each value's guidelines against the policy's thresholds".

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/activity-triggers` (guideline, v1.0.1); compiled with cookr as instructed, and `cookr validate` passed.

```
Type: guideline | Compliance: cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md

[PASS] FM-01: frontmatter present
[PASS] FM-02: id is a UUID (1b7b83f9-...)
[PASS] FM-03: index entry matches folder (guidelines/cookbook/authoring/activity-triggers); cookr validate clean
[PASS] FM-04: type is guideline
[PASS] FM-05: version 1.0.1 is semver
[PASS] FM-06: required fields present (approved-by/approved-date are the approval stamp and not checked)
[PASS] FM-07: license MIT
[PASS] FM-08: copyright "2026 Mike Fullerton"
[PASS] FM-09: created/modified are ISO dates
[PASS] FM-10: summary is non-empty
[PASS] FM-11: H1 "Activity Triggers" matches title
[PASS] FM-11a: links resolve (cookr validate passed)
[PASS] FM-12: Change History present, 2 rows
[PASS] FM-13: no TODO/TBD/FIXME/placeholder text
[PASS] GF-01: summary statement directly under H1
[PASS] GF-02: structured guidance (rule bullets, tables, subsections)
[PASS] GF-03: rule bullets carry RFC 2119 keywords (63 occurrences)
[WARN] GF-04: no "## Compliance" section
       -> Add one only if a compliance check references this guideline.
[WARN] heading hygiene: "Measuring selection" is both a ### under Rules and a ## how-to part
       -> Rename one to avoid ambiguous anchors. The rule is single-h1/no-skipped-levels, and levels are not skipped.

=== LINT SUMMARY ===
Artifact: activity-triggers
Type: guideline
Pass: 17 | Warn: 2 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

`cookr roles check` also returned ok (55 rules, no findings).

lint: clean

verdict: fail
