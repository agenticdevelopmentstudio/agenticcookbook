# Review: ingredient-formatting

## Findings

none

## Checked

- `artifact.json` `meta.summary` is 159 characters and describes the new text.
- `rules.md`: `tmpl-analytics-events`, `tmpl-platform-notes-platforms`, `accessibility-not-applicable-stated` and `states-include-hover-and-selected` are gone; each survivor (`analytics-event-names-fit-platform-limits`, `if-platform-notes`, `inapplicable-section-stated-not-omitted`, `tmpl-states-table`) is at SHOULD, the lowest strength of the rules merged into it.
- `rule_merges.py` against base `b4b0dac6` with `renames.json` reports seven merges and no problems (no `merged-above-lower-strength`, no `merge-target-missing`).
- `renames.json` and `artifact.json` `rule_aliases` both map all four merged-away names to their survivors.
- Merged rules cite only claims of research.json: `analytics-event-names-fit-platform-limits` (firebase-event-name-chars, ga4-event-name-40-limit), `if-platform-notes` (hig-no-additional-tvos, hig-accessibility-no-additional, hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm), `inapplicable-section-stated-not-omitted` (adds hig-accessibility-no-additional), `tmpl-states-table` (hig-visionos-states, hig-press-state); none cites a `-prior` claim.
- The merged analytics rule carries the narrower Firebase/Google Analytics 1-to-40 limit as its content, which firebase-event-name-chars and ga4-event-name-40-limit state.
- `tmpl-states-table` no longer competes with a rule fixing hover and selected; the `component-state-rows` slot in `slots.md` names hover and selected only as examples.
- `how-to-keep-the-rules.md` carries the no-user-interface Accessibility example, and the review bar (`what-a-reviewer-looks-for.md`) and build bar (`a-build-must-establish.md`) name it under `inapplicable-section-stated-not-omitted`.
- `a-complete-review-must-establish.md`: `analytics-event-names-fit-platform-limits` moved from the MUST list to the SHOULD list; no merged-away name remains in any list.
- `what-a-reviewer-looks-for.md` adds the States and Platform Notes lines for the merged rules, and the analytics line limits the 40-character bound to Firebase and Google Analytics, matching the rule.
- `rationale.md` deep-link sentence now matches apple-universal-links-recommended ("strongly recommended"), apple-url-scheme-attack-vector and android-app-links-verified (verified against the app's own website); no Android preference is claimed.
- `rationale.md` analytics sentence ("Google Analytics does not process an event whose name is longer") matches ga4-event-name-40-limit.
- No merged-away rule name appears anywhere in the guideline's parts outside `rule_aliases`.

## Rulings

- R1.1: fixed — the summary is now 159 characters and describes the new text.
- R1.2: disputed-accepted — the platform-notes, accessibility and states merges are made as asked; for analytics the author is right that `overlapping-rules-merge-at-lower-strength` (MUST, owner ruling 2026-12-01) puts the merged rule at the lower strength, SHOULD, so a MUST kept inside it would be a merge above the lower strength; the narrower Firebase/Google Analytics carve-out binds as the rule's content (the 1-to-40 limit), not as a stronger keyword.
- R1.3: fixed — `states-include-hover-and-selected` is merged into `tmpl-states-table`, recorded in renames.json, and hover and selected appear only as examples in the `component-state-rows` slot.
- R1.4: fixed — the rationale now says Apple strongly recommends universal links and Android verifies App Links against the app's website, as the cited claims state.
- R1.5: routed — belongs to sibling `cookbook/guidelines/cookbook/recipe-quality/template-conformance`; that sibling has no topic folder yet (the `cookbook/recipe-quality` area is unplanned, and area-plan.md already records that it drops its component-recipe list when next written), so the orchestrator records it in that sibling's write-brief.md when the topic is opened.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/ingredient-formatting` (cookr run as prescribed):

- Pass: 17 | Warn: 1 | Fail: 0
- FM-01 through FM-13, FM-11a, GF-01, GF-02, GF-03: PASS (frontmatter present and complete, id `2c5ee8e0-9da5-4b44-9f87-51962abe76ab` indexed, type guideline, version 1.0.1, MIT, H1 matches title, links resolve, Change History has 2 rows, no placeholder text, summary paragraph, structured body, RFC 2119 keywords).
- GF-04: WARN — no `## Compliance` section; the compiled v2 guideline has "What a reviewer looks for", "A complete review must establish" and "A build must establish" in its place, as expected.
- RESULT: CLEAN — artifact passes all checks.

lint: clean

verdict: pass
