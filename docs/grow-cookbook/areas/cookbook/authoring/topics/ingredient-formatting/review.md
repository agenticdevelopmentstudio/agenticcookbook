# Review: ingredient-formatting

## Findings

- **IF-R1-1** `artifact.json`, `meta.summary`: the summary is 163 characters, over the 160-character limit (criterion 6; template-conformance `must-keep-summary-single-line-and-short`). This is the only instance. Fix: shorten it, for example to "How a cookbook ingredient is laid out: frontmatter, title, the team's section order, what each section holds, per-platform target sizes, links and event names." (159 characters).
- **IF-R1-2** `rules.md`: pairs of rules that require the same practice are left as separate rules (criterion 5, Merge). Every instance:
  - `tmpl-analytics-events` (SHOULD) and `analytics-event-names-fit-platform-limits` (MUST) both require event names of letters, digits and underscores that start with a letter, and both cite `firebase-event-name-chars`. The second adds the 1–40 length and applies only to Firebase and Google Analytics.
  - `if-platform-notes` ("considerations for each platform it targets") and `tmpl-platform-notes-platforms` ("an entry for each platform the ingredient targets") both require one Platform Notes entry per targeted platform, both at SHOULD.
  - `accessibility-not-applicable-stated` and `inapplicable-section-stated-not-omitted` both require a one-line "nothing to say" statement in a required section, both at SHOULD. Accessibility is required by `if-accessibility` (MUST), so the first rule is just the second applied to one section.
  - `tmpl-states-table` and `states-include-hover-and-selected` both set which states the States section covers, both at SHOULD (see also IF-R1-3).

  Fix: write each group as one rule at the lowest strength among them, and list each merged-away name in renames.json, mapping to the rule that survives. For analytics, the Firebase/Google Analytics case is the narrower carve-out, so it binds: keep it at MUST, with the length limit, inside the merged rule, and keep the general naming form at SHOULD. Move the Accessibility example into `how-to-keep-the-rules.md`, which already carries it. Update the review-bar and build-bar lines to match.
- **IF-R1-3** `rules.md`, `states-include-hover-and-selected`: the rule fixes part of the value that the routing made the slot `component-state-rows`. It requires hover and selected states whatever the team's setting says. The team's setting (Default, Pressed, Disabled, Focused, Loading, per routing.md) holds neither, so this rule and `tmpl-states-table` contradict each other (criterion 5: a rule fixing a slot's value). This is the only instance. Fix: merge it into `tmpl-states-table` (IF-R1-2), citing `hig-visionos-states`. Name hover and selected only as examples in the `component-state-rows` slot description, which already lists them. Record `states-include-hover-and-selected` → `tmpl-states-table` in renames.json.
- **IF-R1-4** `rationale.md`, the "Each platform sets its own sizes" bullet: "Apple and Android both prefer verified web links to custom URL schemes" goes beyond the research. `android-app-links-verified` says only that App Links are deep links verified against the app's website; no claim says Android prefers them. Only Apple's preference is sourced (`apple-universal-links-recommended`). This is the only instance in the informative parts. Fix: "Apple strongly recommends universal links over custom URL schemes, which it names a potential attack vector, and Android verifies App Links against the app's own website."
- **IF-R1-5** (sibling: `cookbook/guidelines/cookbook/recipe-quality/template-conformance`, for the orchestrator to route there; not this topic's to fix): two of the sibling's rules conflict with this guideline:
  - `must-contain-template-sections-in-order` fixes the component-recipe section list and order at MUST. This guideline's `if-section-order` covers component recipes at SHOULD through the team's `ingredient-section-order` slot.
  - `must-match-title-to-heading` holds title/H1 sync at MUST. The research supports SHOULD here (`if-title-heading`, from `respec-title-h1-sync`).

  research.md already says template-conformance should drop its own list and point to this one. Fix, in the sibling: replace the fixed list with a reference to this guideline's slot, and bring the title rule into line with the research.

## Checked

- Every rule ends with exactly one citation, `(claim: …)` or `(claims: …)`, with nothing after it. Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim (scripted check over all 69 rules).
- Every `supported`, `new`, `contradicted` and `slot` verdict has a rule under its own name or is listed in renames.json: `accessibility-min-target-size` and `tmpl-accessibility-min-tap-target` → `per-platform-target-sizes`; `tmpl-deep-linking-patterns` → `deep-links-use-verified-https-links`; `component-recipe-sections-in-order` → `if-section-order`. artifact.json `rule_aliases` matches renames.json.
- Every claim named by a `supported` or `new` verdict is cited by some rule. The one uncited claim, `act-implementations-optional`, belongs to the slot verdict `if-section-order`.
- None of the seven unsupported rules (`if-applicability`, `tmpl-approval-fields`, `if-type-field`, `template-carries-test-vectors`, `if-logging`, `if-reference-implementations`, `tmpl-compliance-link-form`) appears in the guideline, as routed.
- Strength:
  - Each MUST rule matches the MUST strength research.md gives: `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `security-and-privacy-considerations-stated`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `tmpl-feature-flags-table`, `analytics-event-names-fit-platform-limits` and `released-version-immutable` (MUST NOT).
  - `security-and-privacy-considerations-stated` is MUST "for a spec with normative content". Every ingredient has such content under `if-behavioral-requirements`, so the unconditional wording holds.
  - No MUST rule cites any of the four refuted claims (`rfc7322-order-strongly-recommended`, `wcag-target-size-aa`, `wcag-resize-text-200`, `hig-change-log`). The rules that cite them are at SHOULD.
  - The MAY rules (`informative-sections-labelled`, `section-structure-machine-checked`, `requirement-keywords-without-section-flagged`, `tmpl-appearance-properties`, `disabled-state-exempt-from-contrast`) match the MAY strength research.md gives.
- Each of the 14 contradicted rules is rewritten from its routed claims at SHOULD, in new words: `if-title-heading`, `if-appearance`, `if-states`, `if-test-vectors`, `if-edge-cases`, `if-configuration`, `accessibility-options-include-text-size` (with the watchOS 140 percent figure), `tmpl-analytics-events` (no dots, underscore form), `if-platform-notes`, `if-design-decisions`, `if-compliance`, `if-change-history`; `tmpl-accessibility-min-tap-target` and `tmpl-deep-linking-patterns` are merged into supported rules that are themselves at SHOULD.
- Slots:
  - All six slots are declared in `## Slots`, one item each: `ingredient-required-fields`, `ingredient-section-order`, `requirement-name-format`, `appearance-properties`, `component-state-rows`, `test-vector-id-format`.
  - Each slot is named by its rule.
  - No rule fixes a slot value except the case in IF-R1-3.
  - The component-recipe subset is folded into `ingredient-section-order`.
- The Android "8 dp apart" figure that research.md said to drop or source is absent.
- The owner list holds no real splits or open questions, and the text settles none.
- `## A build must establish` has exactly one line per named rule (69), and no line names anything else. `## A complete review must establish` lists every rule under its correct strength. `cookr roles check` is ok, with 69 rules and no findings.
- The informative parts (intro, how-to, examples, reviewer focus, references) agree with the rules. Each says it is informative. The only keyword in them is the MUST inside a sample code block, which is labelled as sample text.
- Frontmatter `tags`, `platforms` (empty, since this is cross-platform authoring) and `related` (UUIDs resolve; `cookr validate` reports nothing for this artifact) fit the new text. The version, modified date and history are left for stage 5, as the criteria require.
- Checked against the recipe-quality guidelines as they apply to a guideline: keywords are in capitals with their defined meanings, values are cited where the platforms set them (contrast ratios, target sizes, event-name limits), and nothing contradicts another guideline except IF-R1-5.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/ingredient-formatting` (cookr run as instructed): type guideline, checked against guideline-formatting. Pass 22, Warn 1, Fail 0.

- PASS: FM-01 to FM-13, FM-11a, GF-01 to GF-03, gf-roled-parts, gf-named-rules, gf-rule-cites-research, gf-research-folder, single-h1 / no-skipped-heading-levels.
- WARN: GF-04, no `## Compliance` section. The guideline carries review-bar and build-bar parts instead, as the guideline-formatting layout prescribes.
- RESULT: CLEAN. `cookr validate` reports no errors on this artifact; the errors it reports elsewhere in the repo are on other artifacts.

lint: clean

verdict: fail
