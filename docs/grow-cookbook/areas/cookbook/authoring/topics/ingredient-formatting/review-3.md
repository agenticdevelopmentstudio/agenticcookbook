# Review: ingredient-formatting

## Findings

- **IF-R3-1** `rationale.md`, the "Verified links" bullet (changed by diff-3): "Android recommends App Links, verified against the app's own website; both are recommendations, hence SHOULD" is a factual error against `android-app-links-verified`, which says only that App Links are deep links verified against the app's website. No claim says Android recommends them. This brings back the wording IF-R1-4 removed in round 1. It is the only instance. Fix: "Apple strongly recommends universal links over custom URL schemes, which are a potential attack vector, and Android verifies App Links against the app's own website; SHOULD, as Apple's recommendation." Restating the old L2.90 sentence is not the fix. Dispute L2.90 instead.
- **IF-R3-2** A rule stands below the strength its cited claims support. Each of these cites only claims that say "must" or "requires", yet stands at SHOULD. The brief sets a rule at the strength of its weakest cited claim, and none of these claims is refuted. Every instance:
  - `appearance-contrast-in-all-states`: `fluent-contrast-all-states` says "must pass", `wcag-contrast-text` and `wcag-contrast-non-text` say must (AA), and `carbon-text-contrast-except-disabled` says "requires". The rationale ("Contrast in every state") gives no reason for SHOULD.
  - `out-of-scope-cases-stated`: `qa-define-scope` says "must define its scope". `if-overview` cites the same claim at MUST. The rationale's SHOULD reason rests on RFC 3552, which has no claim.
  - `test-vectors-cover-pass-fail-inapplicable`: `act-examples-outcomes` says "must have one or more examples for passed, failed, and inapplicable".
  - `tmpl-test-vector-id-format`: `act-required-items` says "must consist of … Rule Identifier". `if-overview` cites the same claim at MUST. The SHOULD reason in "Tests from requirements" rests on OASIS, which has no claim.
  - `if-compliance`: its only claim is `act-examples-outcomes` (must).
  - `compliance-status-includes-inapplicable`: its only claim is `act-examples-outcomes` (must). The rationale discounts it because "ACT requires the three outcomes only of its own rules", but `if-overview` gets no such discount for `act-required-items` and `qa-define-scope`.

  Fix: raise each rule to MUST. Otherwise, cite a researched claim that sets it at SHOULD, or dispute the rule in disputes.md with the brief's reason.
- **IF-R3-3** `rationale.md`, bullets rewritten by diff-3: the rationale credits sources that have no claim in `research/research.json`, so the reasons they give are not backed by the research. The cookr lint's LLM pass raises the same point (`cite-the-claim-not-the-document`). Every instance:
  - "A short required core": "an experienced design-doc author warns that a template serves clarity" (Design Docs at Google; no claim).
  - "Fixed headings": "PatternFly fixes each section's heading and level" (no PatternFly claim).
  - "Say nothing in one line": "Google Play for an app that collects no data" (`play-encryption-in-transit` covers only encryption in transit).
  - "Gaps as decisions": "RFC 3552 requires its authors to say what is out of scope and why" (no RFC 3552 claim; disputes.md, L2.12, concedes this).
  - "Choosing the component": "PatternFly's asks how it is used, when and why" (no PatternFly claim).
  - "A row per state": "Flutter's and Material's state lists include hover and selected" (no Flutter or Material state claim).
  - "Tests from requirements": "(OASIS)" and "OASIS and W3C give these as recommendation", the bullet's whole SHOULD reason (no OASIS claim).
  - "Three outcomes": "W3C's ACT and EARL outcome vocabularies" (no EARL claim).

  Fix: credit only researched claims (for example, `rfc7322-editor-removes-empty-iana` or the `govuk-*` and `hig-*` claims), or add claims for these sources to the research. Cut a sentence no claim can carry.

## Checked

- **diff-3, the whole change.** I read the intro, the 23 reworded rules, and the new how-to sections (saying "none", accessibility for UI and infrastructure, target tables, edge cases and scope, the template's tables, tool checks). I also read the examples (the three-outcome toggle vectors, the States table with Hover and Selected, the Accessibility Options, Localization, Feature Flags, Logging, Privacy, Firebase and Design Decisions examples), what-a-reviewer-looks-for, a-build-must-establish, the per-rule rationale bullets and the new references.
- **Strength of every rule against its cited claims.** I read each claim's text and quote in `research/research.json`. The MUST rules cite MUST claims. None of the refuted claims (`rfc7322-order-strongly-recommended`, `wcag-target-size-aa`, `wcag-resize-text-200`, `hig-change-log`) carries a MUST. `accessibility-options-include-text-size` stays at SHOULD, as `hig-text-200` recommends. `analytics-event-names-fit-platform-limits` at SHOULD is the owner's ruling, IF-R1-2, accepted in round 2. The rules below their claims' strength are IF-R3-2.
- **The brief's other checks.** No rule cites a `-prior` claim, and every cited claim exists. Every supported or new claim has a rule. Slots carry the team's values (`ingredient-section-order`, `component-state-rows`, `test-vector-id-format` and the rest). The eight merges in renames.json stand at the lower strength, and I found no unmerged overlap. The owner list has no splits. The summary is 159 characters (at most 160).
- **disputes.md.** I checked each disputed L2 finding against the brief's rule that a word added to a rule must be covered by a cited claim. I accepted every dispute but one. L2.90's resolution restates an unsupported claim (IF-R3-1), so it stays open.
- **cookr roles lossless (round 3).** 80 L2 sentences now pass. The FAIL and STALE ones are mostly target mismatches, because `lossless.json` still points at round-2 parts. I judged each one on substance, by whether a rule or part now carries its content (Rulings). The `to` targets must be retargeted and lossless re-run before stage 4 can pass, because the tool still reports these sentences as failures.
  - Seven failures are on text that round 3 itself wrote: the inapplicable-section "no section … is empty" sentence, feature-flags key and default (73%), the four privacy fields, `tmpl-platform-notes-platforms`, `released-version-immutable` (77% after its one retarget), the "Logging, Platform Notes and Reference Implementations" heading, and the behavioral-requirements/test-vectors summary sentence.
  - The content of all seven is carried by `inapplicable-section-stated-not-omitted`, `tmpl-feature-flags-table`, `tmpl-privacy-fields`, `if-platform-notes` and how-to-keep-the-rules, and the released-version rule. So they are target errors, not losses, and are not findings.

## Rulings

- L2.1: disputed-accepted — which sections are required is the value of the `ingredient-section-order` slot (IF-R1-3 routing); the rule keeps "label every section either required or optional", as rfc7322-required-sections-marked and qa-identify-optional-features state
- L2.2: fixed — rule present-section-uses-specified-heading and its build line now say "heading and heading level"
- L2.3: fixed — the normative-and-informative-distinguished rule and build line now say a section marked non-normative states no requirement
- L2.4: disputed-accepted — "passes" would add a requirement no cited claim (md043-*, vale-*, json-schema-*) states; the rule stays MAY
- L2.5: disputed-accepted — as L2.4: respec-rfc2119-no-conformance says a tool warns, not that the ingredient must pass; the rule stays MAY
- L2.6: fixed — the round-3 lossless run passes it ("what the component is" is in if-overview), so its dispute is moot
- L2.7: fixed — the build line now reads "every requirement carries an RFC 2119 keyword giving its level: MUST, SHOULD or MAY"
- L2.8: fixed — rule behavioral-requirements-one-style and its build line now say "set apart from the section's other text"
- L2.9: fixed — the appearance-contrast-in-all-states rule and build line keep 4.5:1 and 3:1 against the background in every interactive state
- L2.10: disputed-accepted — Hover and Selected are values of the `component-state-rows` slot (IF-R1-3); what-a-reviewer-looks-for and examples now carry them where they apply
- L2.11: disputed-accepted — "or trait" and the example roles are not in wcag-name-role-value; how-to-keep-the-rules carries them informatively
- L2.12: disputed-accepted — "and why" is covered by no cited claim (no RFC 3552 claim is in research.json); how-to-keep-the-rules carries the infrastructure line and its reason
- L2.13: fixed — how-to-keep-the-rules ("Filling the template's tables") now gives the `| ID | Requirements | Input | Expected |` table; test-vectors-table carries its columns
- L2.14: disputed-accepted — the `component-001` form is the value of the `test-vector-id-format` slot
- L2.15: fixed — how-to-keep-the-rules now names the Requirements column; rule test-vectors-map-to-requirements names the requirements
- L2.16: fixed — rule test-vectors-cover-pass-fail-inapplicable now says "each requirement"
- L2.17: disputed-accepted — the Edge Cases placement is a section-list choice (slot); "exceptions" is now in the rule and how-to-keep-the-rules gives the placement
- L2.18: disputed-accepted — "and why" and the Edge Cases placement are not in qa-define-scope; how-to-keep-the-rules carries both informatively
- L2.19: fixed — how-to-keep-the-rules and examples now give the `| String Key | Default (en) | Context |` table
- L2.20: fixed — how-to-keep-the-rules now gives the `| Option | Behavior |` table with the four options; the rule names them
- L2.21: fixed — the round-3 lossless run passes it
- L2.22: fixed — the round-3 lossless run passes it
- L2.23: disputed-accepted — play-encryption-in-transit asks about collected data, so the rule cannot widen to all data leaving the device
- L2.24: fixed — the round-3 lossless run passes it
- L2.25: fixed — how-to-keep-the-rules carries "**Approved**: yes | pending"
- L2.26: disputed-accepted — nygard-adr-status says proposed and accepted; how-to-keep-the-rules maps pending and yes onto them
- L2.27: fixed — the round-3 lossless run passes it
- L2.28: disputed-accepted — the old MUST list names rules returned to their team (if-applicability, if-type-field) or renamed; a-complete-review-must-establish lists today's MUST rules
- L2.29: fixed — the round-3 lossless run passes it
- L2.30: fixed — the round-3 lossless run passes it
- L2.31: fixed — the how-to check table keeps the row "Frontmatter comes first … It is the first thing in the file"; informative text carries no requirement keyword (normative-and-informative-distinguished)
- L2.32: fixed — the round-3 lossless run passes it
- L2.33: fixed — the round-3 lossless run passes it
- L2.34: fixed — the round-3 lossless run passes it
- L2.35: fixed — the round-3 lossless run passes it
- L2.36: fixed — the round-3 lossless run passes it
- L2.37: fixed — the round-3 lossless run passes it
- L2.38: fixed — the round-3 lossless run passes it
- L2.39: fixed — the round-3 lossless run passes it
- L2.40: fixed — the round-3 lossless run passes it
- L2.41: fixed — the round-3 lossless run passes it
- L2.42: fixed — examples now has the States table for a toggle that can be hovered and selected
- L2.43: fixed — the round-3 lossless run passes it
- L2.44: fixed — the round-3 lossless run passes it
- L2.45: fixed — the round-3 lossless run passes it
- L2.46: fixed — the round-3 lossless run passes it
- L2.47: fixed — the round-3 lossless run passes it
- L2.48: fixed — the round-3 lossless run passes it
- L2.49: fixed — the round-3 lossless run passes it
- L2.50: fixed — examples now has the three-outcome vectors for one requirement
- L2.51: fixed — examples carries the toggle-001 row (passed)
- L2.52: fixed — examples carries the toggle-002 row (failed)
- L2.53: fixed — examples carries the toggle-003 row (inapplicable)
- L2.54: fixed — the round-3 lossless run passes it
- L2.55: fixed — the round-3 lossless run passes it
- L2.56: fixed — the round-3 lossless run passes it
- L2.57: fixed — the round-3 lossless run passes it
- L2.58: fixed — the round-3 lossless run passes it
- L2.59: fixed — the round-3 lossless run passes it
- L2.60: fixed — the round-3 lossless run passes it
- L2.61: fixed — the round-3 lossless run passes it
- L2.62: fixed — the round-3 lossless run passes it
- L2.63: fixed — the round-3 lossless run passes it
- L2.64: fixed — the round-3 lossless run passes it
- L2.65: fixed — the round-3 lossless run passes it
- L2.66: fixed — intro.md now opens with this sentence, the order being the team's
- L2.67: fixed — the round-3 lossless run passes it
- L2.68: fixed — rationale.md "A short required core" carries it
- L2.69: fixed — the round-3 lossless run passes it
- L2.70: fixed — rationale.md "Fixed headings" carries it
- L2.71: disputed-accepted — the old strength reason named a fixed template; the strength now follows the cited md043/respec claims
- L2.72: fixed — rationale.md "Say nothing in one line" carries it, under the surviving rule names
- L2.73: fixed — the round-3 lossless run passes it
- L2.74: fixed — rationale.md "Gaps as decisions" carries it
- L2.75: fixed — rationale.md "Choosing the component" carries it
- L2.76: fixed — the round-3 lossless run passes it
- L2.77: fixed — rationale.md "Tests from requirements" carries it
- L2.78: fixed — the round-3 lossless run passes it
- L2.79: disputed-accepted — the sentence gave a SHOULD reason the cited claims do not; but see IF-R3-2: with no such reason, the rule is below its claims' strength
- L2.80: fixed — rationale.md "A row per state" carries it under tmpl-states-table
- L2.81: fixed — the round-3 lossless run passes it
- L2.82: fixed — rationale.md "Roles from APG" carries it
- L2.83: fixed — rationale.md "Each platform sets its own sizes" carries it under the surviving names
- L2.84: fixed — the round-3 lossless run passes it
- L2.85: fixed — rationale.md "Keyboard beside roles" carries it
- L2.86: fixed — rationale.md "Tests from requirements" carries it
- L2.87: fixed — rationale.md "Tests from requirements" carries it
- L2.88: fixed — rationale.md "Three outcomes" carries it
- L2.89: fixed — rationale.md "Where a rule stops" carries it
- L2.90: open — restored only by restating "Android recommends App Links … both are recommendations", which R1.4 removed and android-app-links-verified does not support (IF-R3-1); dispute it instead
- L2.91: fixed — the round-3 lossless run passes it
- L2.92: fixed — the round-3 lossless run passes it
- L2.93: fixed — the round-3 lossless run passes it
- L2.94: disputed-accepted — the analytics merge is made at SHOULD by the owner ruling (IF-R1-2, accepted in round 2); no owner question about dots remains
- L2.95: fixed — the round-3 lossless run passes it
- L2.96: disputed-accepted — the reason relied on the fixed section list, now the `ingredient-section-order` slot; play-encryption-in-transit alone sets SHOULD
- L2.97: fixed — rationale.md "Context for log messages" carries it
- L2.98: fixed — rationale.md "Decision status" carries it
- L2.99: fixed — the round-3 lossless run passes it
- L2.100: disputed-accepted — it gave the strength of tmpl-compliance-link-form, which was unsupported and returned to its team
- L2.101: fixed — the round-3 lossless run passes it
- L2.102: fixed — rationale.md "A record of changes" carries it
- L2.103: fixed — rationale.md "Checks a tool can decide" carries it
- L2.104: fixed — rationale.md "Released means fixed" carries it
- L2.105: fixed — the round-3 lossless run passes it
- L2.106: fixed — the round-3 lossless run passes it
- L2.107: fixed — the round-3 lossless run passes it
- L2.108: disputed-accepted — RFC 9562 served only tmpl-compliance-link-form, which was returned to its team
- L2.109: fixed — the round-3 lossless run passes it
- L2.110: fixed — the round-3 lossless run passes it
- L2.111: fixed — the round-3 lossless run passes it
- L2.112: fixed — the round-3 lossless run passes it
- L2.113: fixed — the round-3 lossless run passes it
- L2.114: fixed — the round-3 lossless run passes it
- L2.115: fixed — the round-3 lossless run passes it
- L2.116: fixed — the round-3 lossless run passes it
- L2.117: fixed — the round-3 lossless run passes it
- L2.118: fixed — the round-3 lossless run passes it
- L2.119: fixed — the round-3 lossless run passes it
- L2.120: fixed — the round-3 lossless run passes it
- L2.121: fixed — the round-3 lossless run passes it
- L2.122: fixed — the round-3 lossless run passes it
- L2.123: fixed — the round-3 lossless run passes it
- L2.124: disputed-accepted — as L2.1: the required/optional marks are the `ingredient-section-order` slot's value
- L2.125: fixed — rule present-section-uses-specified-heading now says "heading and heading level"
- L2.126: fixed — rule inapplicable-section-stated-not-omitted ("rather than stand empty") and how-to-keep-the-rules (Apple's tvOS line, deliberate "none") carry it
- L2.127: fixed — the rule now keeps the line in the source where a rendered form drops it; how-to-keep-the-rules names the RFC Editor and GOV.UK
- L2.128: fixed — rule informative-sections-labelled now carries it, at MAY
- L2.129: fixed — rule section-structure-machine-checked (MAY) and how-to-keep-the-rules' tool list carry it
- L2.130: fixed — rule requirement-keywords-without-section-flagged now carries it; how-to-keep-the-rules names ReSpec's warning
- L2.131: disputed-accepted — "brief" is a subjective term no cited claim states
- L2.132: fixed — rule overview-states-why-to-use now says "why the component should be used"
- L2.133: fixed — the round-3 lossless run passes it
- L2.134: fixed — rule behavioral-requirements-one-style now carries it
- L2.135: fixed — rule appearance-contrast-in-all-states carries it
- L2.136: disputed-accepted — as L2.10: Hover and Selected are `component-state-rows` values
- L2.137: disputed-accepted — as L2.11: "or trait" and the examples are in how-to-keep-the-rules, not in the MUST rule
- L2.138: fixed — how-to-keep-the-rules says role, label and announcements apply to UI ingredients and an infrastructure one follows inapplicable-section-stated-not-omitted
- L2.139: fixed — rule accessibility-state-announcements and how-to-keep-the-rules (loading, disabled) carry it
- L2.140: disputed-accepted — as L2.12
- L2.141: fixed — the how-to target-size table now gives every platform's figures; the rule requires them per platform
- L2.142: fixed — rule test-vectors-table carries the columns and how-to-keep-the-rules the table
- L2.143: fixed — rule test-vectors-map-to-requirements and how-to-keep-the-rules (Requirements column, `do-something`) carry it
- L2.144: fixed — rule test-vectors-cover-pass-fail-inapplicable now carries it
- L2.145: disputed-accepted — as L2.17
- L2.146: disputed-accepted — as L2.18
- L2.147: fixed — how-to-keep-the-rules and examples now give the localization table
- L2.148: fixed — the round-3 lossless run passes it
- L2.149: disputed-accepted — as IF-R1-2 (accepted in round 2): the merged rule stands at SHOULD
- L2.150: fixed — rule tmpl-privacy-fields names the four fields and the collected definition; examples gives "Data collected: None"
- L2.151: fixed — the round-3 lossless run passes it
- L2.152: disputed-accepted — as L2.23
- L2.153: fixed — the round-3 lossless run passes it
- L2.154: fixed — the round-3 lossless run passes it
- L2.155: disputed-accepted — as L2.26
- L2.156: fixed — the round-3 lossless run passes it
- L2.157: fixed — the round-3 lossless run passes it
- L2.158: fixed — the round-3 lossless run passes it
- L2.159: fixed — the round-3 lossless run passes it
- L2.160: fixed — the round-3 lossless run passes it
- L2.161: fixed — the round-3 lossless run passes it
- L2.162: fixed — the round-3 lossless run passes it
- L2.163: fixed — what-a-reviewer-looks-for now carries it
- L2.164: fixed — what-a-reviewer-looks-for now carries it
- L2.165: fixed — the round-3 lossless run passes it
- L2.166: fixed — what-a-reviewer-looks-for now carries it; the rule's 140 percent on watchOS is hig-text-200's own figure
- L2.167: fixed — what-a-reviewer-looks-for now carries it
- L2.168: fixed — what-a-reviewer-looks-for now carries it
- L2.169: fixed — what-a-reviewer-looks-for now carries it
- L2.170: disputed-accepted — the UUID link served tmpl-compliance-link-form, returned to its team; what-a-reviewer-looks-for carries the rest
- L2.171: fixed — what-a-reviewer-looks-for now carries it

## Lint

`/lint-artifact` on `cookbook/guidelines/cookbook/authoring/ingredient-formatting` (cookr run with `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p <agenticcookbook>`) passed 23 checks, with 1 warning and 0 failures.
- WARN `references-marked-normative-or-informative`: the References part is marked informative as a whole, but no single reference carries a mark.
- `cookr lint`'s deterministic phase A passed all 401 artifacts. `cookr validate` reports no link problems for this artifact.

lint: clean

verdict: fail
