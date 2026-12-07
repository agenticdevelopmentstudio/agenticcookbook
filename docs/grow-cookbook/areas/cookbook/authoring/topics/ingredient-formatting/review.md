# Review: ingredient-formatting

## Findings

- `a-build-must-establish.md`, the `section-structure-machine-checked` line (changed this round): the clause "and any such check that is run passes" makes the build check stronger than both its own rule and the rules the checks enforce. `section-structure-machine-checked` is a MAY that says only that a tool may check the structure. Its claims (md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems) describe what tools can check. None says that every check run must pass. The checks cover `if-frontmatter-complete`, `if-section-order` and `present-section-uses-specified-heading`, which are all SHOULD. Under the intro, an ingredient may depart from a SHOULD if it records why. Such an ingredient fails an MD043 or schema check, yet this line says the check must pass. That is a merge above the lower strength (criterion 5). It is the only instance in the changed text. Fix: remove the clause so the line restates its MAY rule again. To resolve L2.2, set the base sentence's `to` in `lossless.json` to the parts the judge named as carrying "passes": `if-frontmatter-complete`, `if-section-order` and `present-section-uses-specified-heading`, along with `section-structure-machine-checked` and `a-build-must-establish`. Do not add the requirement to a part.

## Checked

- **`requirement-keywords-without-section-flagged` (changed).** The added reason, "as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing", follows its cited claim `respec-rfc2119-no-conformance`, whose quote is "ReSpec will warn you if RFC 2119 keywords are present but the conformance section is missing". The rule stays MAY and still ends with its citation. The base's `respec-conformance-lint` claim is not in research.json, so citing `respec-rfc2119-no-conformance` is correct.
- **`accessibility-role` and `accessibility-label` build lines (changed).**
  - Both now carry the UI-ingredient scope and restate MUST rules, so the build check is no longer only in the informative how-to.
  - "role or trait" adds no requirement. how-to-keep-the-rules already defines a role as "the role or, on Apple platforms, the trait", and the line still ties it to what assistive technologies determine programmatically (`wcag-name-role-value`).
  - "its label" names the accessible name the rule asks for (`wcag-name-role-value`, `apg-button-label`).
- **Drops recorded in `lossless.json`.** Each drop reason holds against research.json:
  - No claim cites OASIS, RFC 9562, RFC 3552 or JSON Schema `const`, and none names `play-form-even-if-no-data`. A string search of research.json finds none of them.
  - research.json `limitations` says that no outside source speaks to a type field, approval fields or a compliance link form.
  - routing.md returns `if-type-field`, `tmpl-approval-fields`, `template-carries-test-vectors` and `tmpl-compliance-link-form` to the team, unsupported.
  - owner-list.md has no open questions, so the "owner's open question" sentences describe no live question.
- **Remapped `to` lists.** Each new target carries the content the judge found outside `to`:
  - `if-appearance` and `if-states` scope Appearance to visual components and States to interactive ones.
  - The `ingredient-section-order` slot's returned value puts YAML frontmatter first.
  - `if-platform-notes` is the survivor of `tmpl-platform-notes-platforms` in renames.json.
  - `overview-states-why-to-use` keeps its own rule.
  - `tmpl-design-decisions-approved` and the how-to "Design Decisions" line carry the status and the template's yes | pending labels.
  - `tmpl-states-table` with the `component-state-rows` slot (default, hover, pressed, focused, selected, disabled) and `appearance-contrast-in-all-states` carry the reviewer's States line.
- **Dispute evidence.** Every claim the disputes quote was read in research.json:
  - `act-assumptions` names no section.
  - `play-encryption-in-transit` says "all of the user data collected by your app".
  - `apple-log-subsystem`, `apple-log-category` and `apple-log-any-convention` are Apple Logger documentation only.
  - `nygard-adr-status` gives "proposed" and "accepted".
  - `qa-define-scope` asks for the scope to be defined, with no reason.
  - The six accessibility-option claims speak to behaviour, not table form.
- **Not raised (not changed this round, and no claim it contradicts):** the `a-build-must-establish` line for `tmpl-logging-subsystem-category` omits the rule's "on Apple platforms" condition. The L2.8 dispute calls that line the rule's restatement, but it is wider than the rule. This is noted for the author; it is not a finding under rule 2.
- **Frontmatter.** `summary` (159 characters) still describes the text, and `platforms` is empty, which fits an authoring guideline. Version, modified date and history are left to stage 5.
- **Owner list and routing.** There are no real splits and no open questions. No rule routed "leave out" reappears, and every slot routing names is declared in `## Slots` and named by its rule.

## Rulings

- L2.1: fixed — `to` now includes `if-appearance` (visual component) and `if-states` (interactive component), whose conditions carry "by UI ingredients only"; the order part follows `if-section-order`.
- L2.2: open — `to` now names `a-build-must-establish`, but the change added "and any such check that is run passes" to the build line, which no claim supports and which is stronger than the SHOULD rules it checks (see Findings); the carriers the judge named (`if-frontmatter-complete`, `if-section-order`, `present-section-uses-specified-heading`) are still not in `to`.
- L2.3: fixed — `to` now includes the MUST rule `accessibility-role` and its build line, which gives a UI ingredient's `## Accessibility` the role or trait of each user interface part.
- L2.4: fixed — `to` now includes the MUST rule `accessibility-label` and its build line, which states how each user interface part of a UI ingredient gets its accessible name, its label.
- L2.5: disputed-accepted — `act-assumptions` ("must list any known assumptions, limitations or any exceptions…") names no section, so tying the list to `## Edge Cases` would go beyond the claim; the section layout belongs to the team's `ingredient-section-order` slot, and how-to-keep-the-rules gives Edge Cases as one place to keep the list.
- L2.6: disputed-accepted — the rows stay at SHOULD in `tmpl-accessibility-options` and its build line, both now in `to`; none of hig-reduce-motion, hig-increase-contrast, hig-more-than-color, hig-dynamic-type, mdn-prefers-reduced-motion or mdn-prefers-contrast prescribes an `| Option | Behavior |` table, so the table form is rightly informative.
- L2.7: disputed-accepted — `play-encryption-in-transit` quotes "all of the user data collected by your app", so the rule cannot reach data that leaves the device without being collected.
- L2.8: disputed-accepted — `apple-log-subsystem`, `apple-log-category` and `apple-log-any-convention` are Apple Logger documentation only, so the rule's Apple scope is what the claims support (its build line remains wider, as noted under Checked).
- L2.9: fixed — `to` now includes `if-platform-notes`, the renames.json survivor of `tmpl-platform-notes-platforms`, which at SHOULD asks for an entry for each targeted platform.
- L2.10: fixed — `to` now includes `tmpl-design-decisions-approved`, which normatively requires each decision's status; the how-to line keeps the template's yes | pending labels and maps them to Nygard's accepted and proposed.
- L2.11: fixed — the drop is recorded with a correct reason: research.json `limitations` says no outside source speaks to a type field, research.json holds no JSON Schema `const` claim, and round 1 (R1.5) removed the row.
- L2.12: fixed — `to` is now `intro`, which keeps "a component spec", and the order follows `if-section-order` and its slot.
- L2.13: fixed — the drop is recorded correctly: research.json holds no OASIS claim; the practice stays in `behavioral-requirements-named` on act-required-items and qa-test-assertion-derived-from-requirements.
- L2.14: fixed — the drop is recorded correctly: no OASIS Committee Note claim exists; the rule's SHOULD rests on its cited claims.
- L2.15: fixed — the drop is recorded correctly: owner-list.md has no open question, and the practice is carried by `per-platform-target-sizes` (renames.json survivor of `tmpl-accessibility-min-tap-target`).
- L2.16: fixed — the drop is recorded correctly: routing.md returns `template-carries-test-vectors` to the team as unsupported, and its absence is never a finding (criterion 5).
- L2.17: fixed — the drop is recorded correctly: owner-list.md has no open question; `tmpl-deep-linking-patterns` was replaced (contradicted) and survives as `deep-links-use-verified-https-links`.
- L2.18: fixed — the drop is recorded correctly: `firebase-event-name-chars` refutes the dotted names, there is no owner question, and the practice is carried by the two analytics rules.
- L2.19: fixed — the drop is recorded correctly: section optionality is now the team's `ingredient-section-order` setting, and `tmpl-privacy-fields`' SHOULD rests on apple-collect-definition and play-encryption-in-transit.
- L2.20: fixed — the drop is recorded correctly: routing.md returns `tmpl-approval-fields` unsupported, and research.json `limitations` says no source speaks to approval fields.
- L2.21: fixed — the drop is recorded correctly: routing.md returns `tmpl-compliance-link-form` unsupported, and research.json holds no OASIS or RFC 9562 claim.
- L2.22: fixed — the drop is recorded correctly, for the same reason as L2.21.
- L2.23: fixed — the rule now carries the ReSpec reason, worded from its cited claim `respec-rfc2119-no-conformance`.
- L2.24: fixed — `to` is now `overview-states-why-to-use`, which keeps the Overview saying why the component should be used.
- L2.25: disputed-accepted — as L2.5: act-assumptions, govuk-known-issues, hupe-known-issues and hupe-honest-gaps tie the list to no section named Edge Cases.
- L2.26: disputed-accepted — as L2.7: `play-encryption-in-transit` covers collected data only.
- L2.27: fixed — the dispute is right, and `to` now includes how-to-keep-the-rules, whose Design Decisions line maps pending and yes to Nygard's proposed and accepted (`nygard-adr-status`).
- L2.28: disputed-accepted — research.json holds no `play-form-even-if-no-data` claim, round 1 (R1.5) removed the credit, and the practice is credited to `respec-privsec-none-example`.
- L2.29: disputed-accepted — "and why" rests on RFC 3552, for which research.json holds no claim; `qa-define-scope` supports stating the scope, not the reason; round 1 (R1.4, R1.5) removed it.
- L2.30: fixed — `to` now names `if-frontmatter-complete` (complete), `if-title-heading` (H1 equals title) and `if-section-order`, whose slot value puts the frontmatter first, and `type: ingredient` follows `if-type-field`, which was returned unsupported.
- L2.31: disputed-accepted — as L2.29: no claim requires the reason, and the reviewer line keeps the out-of-scope line under `inapplicable-section-stated-not-omitted` and `out-of-scope-cases-stated`.
- L2.32: fixed — `to` now includes the `slots` part, whose `component-state-rows` example lists hover and selected, beside `tmpl-states-table` and `appearance-contrast-in-all-states`; round 1 (R1.4) removed the hover and selected wording from the reviewer line.
- L2.33: disputed-accepted — "linked by UUID" restates `tmpl-compliance-link-form`, which routing.md returned unsupported, so its absence is never a finding (criterion 5); status and `inapplicable` are carried by `tmpl-design-decisions-approved` and `compliance-status-includes-inapplicable`.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/ingredient-formatting` (guideline, v1.0.1), compiled with `cookr compile --out` and checked with `cookr validate`, using the adtoolkit worktree's cookr as instructed:
- Result: Pass 17 | Warn 1 | Fail 0. RESULT: CLEAN.
- `cookr validate`: links resolve. Its `prior-rule-kept` notices concern other artifacts, under `guidelines/implementing`, and none concern this one.
- WARN GF-04: no `## Compliance` section. Conformance is stated in the intro and `## Rules`, so this is not an error.

lint: clean

verdict: fail
