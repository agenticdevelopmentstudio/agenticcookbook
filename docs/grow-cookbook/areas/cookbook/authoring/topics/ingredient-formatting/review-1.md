# Review: ingredient-formatting

## Findings

- `rules.md` `if-change-history`, with its line in `a-build-must-establish.md` ("a non-normative Change History") and the `if-change-history` entry in `a-complete-review-must-establish.md`: the clause "marked non-normative" makes labelling the Change History non-normative a SHOULD. Its only support is `act-change-history-non-normative`, which describes how ACT marks its own appendix. research.md rates that practice on the same claim (with `respec-informative-class`) at MAY: "This supports `informative-sections-labelled` at MAY". The SHOULD research.md gives `if-change-history` is for carrying a change history ("None of the following sources requires a change history … the author writes it at **SHOULD**"), not for labelling it. As written, the clause outruns its claim, and it also sets one section's labelling above the guideline's own MAY rule for the same practice. I checked every other rule for a clause above its claims' strength, and this is the only one. Fix: drop "marked non-normative" from `if-change-history` and from its build line, leaving the labelling to `informative-sections-labelled` (MAY). The rule can keep citing `act-change-history-non-normative` for the closing change history, or drop the citation. Alternatively, state the clause at MAY ("and MAY mark it non-normative").
- `what-a-reviewer-looks-for.md`, the line "Edge cases that do not list assumptions, limitations and exceptions, and what is out of scope.": this ties `assumptions-and-limitations-stated` and `out-of-scope-cases-stated` to the Edge Cases section, but neither rule names a section. The disputes accepted in the last run (L2.5, L2.25: `act-assumptions`, `govuk-known-issues`, `hupe-known-issues` and `hupe-honest-gaps` name no section) say the claims do not either, and `how-to-keep-the-rules.md` gives Edge Cases only as "one place to keep them". A reviewer following this line would flag an ingredient that states its scope in the Overview or elsewhere. The line also leaves out what `if-edge-cases` asks of the section, error handling. This is the only reviewer or build line that places a rule's content in a section the rule does not name. Fix: reword it to something like "An ingredient that does not list its known assumptions, limitations, exceptions and known issues, or does not state what is out of its scope; an Edge Cases section that does not define how errors are handled."

## Checked

- **Citations (criterion 2).** A script over `rules.md` and research.json found the following:
  - All 66 rules end with exactly one `(claim: …)` or `(claims: …)` citation.
  - Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim.
  - Every claim of every `supported` or `new` verdict is cited by a rule. The only verdict-named claim left uncited is `act-implementations-optional`, from the `if-section-order` slot verdict, and it is about the returned Reference Implementations section.
- **Every verdict has a home.** Each `supported`, `new`, `contradicted` and `slot` verdict's rule is in `rules.md` under its own name or under its renames.json survivor. None of the seven `unsupported` rules appears (criterion 5).
- **renames.json and `rule_aliases`.** All 8 entries map to rules that exist. The old names no longer appear as rules, and the artifact's `rule_aliases` matches renames.json.
  - `accessibility-min-target-size` and `tmpl-accessibility-min-tap-target` → `per-platform-target-sizes`
  - `accessibility-not-applicable-stated` → `inapplicable-section-stated-not-omitted`
  - `states-include-hover-and-selected` → `tmpl-states-table`
  - `tmpl-platform-notes-platforms` → `if-platform-notes`
  - `component-recipe-sections-in-order` → `if-section-order`
  - `tmpl-deep-linking-patterns` → `deep-links-use-verified-https-links`
  - `tmpl-analytics-events` → `analytics-event-names-default-to-platform-limits`
  - Each merge is at SHOULD, the lowest strength among the merged rules.
- **Refuted claims (criterion 3).** `rfc7322-order-strongly-recommended`, `wcag-target-size-aa`, `wcag-resize-text-200` and `hig-change-log` are cited only by SHOULD rules: `if-section-order`, `per-platform-target-sizes`, `accessibility-options-include-text-size`, `if-change-history` and `change-history-latest-first`. No citation was dropped.
- **MUST rules against research.md.** Each of the 13 MUST rules is at a strength research.md gives its claims:
  - `if-overview` (line 30)
  - `if-behavioral-requirements`, `behavioral-requirements-keyword-levels` and `behavioral-requirements-one-style` (lines 34–38, numbered W3C Requirements)
  - `security-and-privacy-considerations-stated` (line 77; every ingredient has normative content)
  - `if-accessibility` (line 56)
  - `accessibility-role`, `accessibility-label` and `accessibility-state-announcements` (line 154)
  - `out-of-scope-cases-stated` (`qa-define-scope`, Requirement 2)
  - `tmpl-feature-flags-table` (line 126)
  - `analytics-event-names-fit-platform-limits` (line 184)
  - `released-version-immutable` (line 73)
- **SHOULD and MAY rules.** These match research.md's stated strengths, including the routed contradicted rules: `if-title-heading`, `if-appearance`, `if-states`, `if-test-vectors`, `if-edge-cases`, `if-configuration`, `if-platform-notes`, `if-design-decisions`, `if-compliance` and `if-change-history`, all at SHOULD. The new MAY rule `disabled-state-exempt-from-contrast` is the narrower carve-out of `appearance-contrast-in-all-states`, and that rule cites the same Carbon exception.
- **Contradicted rules replaced (criterion 5).** Each of the 14 contradicted rules is written from the claims its routing entry names, not in prior words.
  - The single 44x44pt target, the `{{app_scheme}}://` deep link and the dotted event names are gone.
  - The examples use underscore event names.
  - The Android "8 dp apart" figure that research.md asked the author to drop is absent.
- **Slots (criterion 5).** All six slots the routing makes are declared in `slots.md`, one item each, and each is named by its rule without a fixed value: `ingredient-required-fields`, `ingredient-section-order` (including the component-recipe subset), `requirement-name-format`, `appearance-properties`, `component-state-rows` and `test-vector-id-format`. Examples that show a slot's value say they show one setting the team might choose.
- **Overlaps.** I found no other unmerged duplicates:
  - `platform-notes-none-stated` governs an entry inside Platform Notes, not a section.
  - `privacy-states-none-collected` is the narrower Privacy carve-out of `inapplicable-section-stated-not-omitted`, with its own content, and binds there.
  - The two analytics-name rules have disjoint conditions: platform named as Firebase or Google Analytics (MUST), or no platform named (SHOULD).
  - `if-states` (the section, with a press state) and `tmpl-states-table` (coverage against the team's list) ask different things.
  - `if-overview` (the scope covered) and `out-of-scope-cases-stated` (the scope's limits) ask for different statements, both at MUST.
- **Owner list.** There are no real splits and no open questions, so no rule needs to stand at SHOULD naming both sides.
- **Roled parts.** `cookr roles check` returns ok: 66 rules and no findings.
  - `a-build-must-establish.md` has exactly one line per rule.
  - The three lists in `a-complete-review-must-establish.md` hold exactly the 13 MUST, 48 SHOULD and 5 MAY rules.
  - The run-3 R3.1 fix is in: the `section-structure-machine-checked` build line now restates its MAY and has no "passes" clause.
  - The `tmpl-logging-subsystem-category` build line carries "on Apple platforms".
- **Informative parts.** How to keep the rules, Examples and Rationale state no requirement keyword as a requirement. Their figures match the claims: Apple's control-size table, Android's 48 dp, Windows' 7.5 mm, and WCAG's 24 and 44 CSS px. Accepted disputes (the `| Option | Behavior |` table and the `**Approved**: yes | pending` field) are kept informative only.
- **Frontmatter (criterion 6).**
  - `summary` is 159 characters and describes the new text.
  - `tags` add `slots`, and `platforms` is empty, which fits an authoring guideline.
  - The five `related` UUIDs resolve in index.json: template-conformance, behavioral-requirements, guideline-formatting, requirement-keywords and rule-ownership-and-strength.
  - `references` equals research.json's 44 `sources` exactly.
  - Version, modified date and history are left to stage 5.
- **Sibling topics (criterion 7).** No finding falls on a sibling. research.md notes that `template-conformance` will drop its own component-recipe list and point to this slot when that topic is next written, and `related` already links it.

## Lint

I ran /lint-artifact on `cookbook/guidelines/cookbook/authoring/ingredient-formatting`, with cookr run from the adtoolkit rules-decide-phase-3 venv and `-p` set to the agenticcookbook root.

- Shared checks: FM-01 through FM-13, including FM-11a, all PASS. `cookr validate` found no unresolved links and no index drift.
- Guideline checks: GF-01 through GF-04, rule naming and part labels all PASS. All 66 rules carry an RFC 2119 keyword and cite their claims.
- Pass: 22 | Warn: 0 | Fail: 0. The skill reported "RESULT: CLEAN".
- `cookr roles check` returned ok: 66 rules and no findings.

lint: clean

verdict: fail
