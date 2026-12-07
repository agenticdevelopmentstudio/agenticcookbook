# Write brief: ingredient-formatting

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting (existing)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- if-applicability: unsupported (claims: if-applicability-prior)
- if-frontmatter-complete: slot (claims: if-frontmatter-complete-prior, json-schema-required, json-schema-properties-not-required, act-required-items)
- tmpl-approval-fields: unsupported (claims: tmpl-approval-fields-prior)
- if-type-field: unsupported (claims: if-type-field-prior)
- if-title-heading: contradicted (claims: if-title-heading-prior, respec-title-h1-sync)
- if-section-order: slot (claims: if-section-order-prior, rfc7322-order-strongly-recommended, rfc7322-required-sections-marked, md043-heading-list, act-required-items, act-optional-items, act-implementations-optional, govuk-backlog-overview-helps-users)
- short-required-core-labelled-optional-rest: supported (claims: rfc7322-required-sections-marked, qa-identify-optional-features, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines)
- present-section-uses-specified-heading: supported (claims: md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint)
- inapplicable-section-stated-not-omitted: supported (claims: rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos)
- informative-sections-labelled: supported (claims: respec-informative-class, act-change-history-non-normative)
- section-structure-machine-checked: supported (claims: md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems)
- requirement-keywords-without-section-flagged: supported (claims: respec-rfc2119-no-conformance)
- component-recipe-sections-in-order: slot (claims: component-recipe-sections-in-order-prior, rfc7322-order-strongly-recommended, md043-heading-list)
- if-overview: supported (claims: rfc7322-introduction-required, qa-define-scope, act-required-items)
- overview-states-when-to-use: supported (claims: govuk-button-when-to-use, carbon-when-to-use)
- overview-states-when-not-to-use: supported (claims: govuk-details-when-not-to-use, carbon-when-not-to-use, govuk-backlog-when-not-to-use, hupe-when-not-to-use)
- overview-states-why-to-use: supported (claims: rfc7322-introduction-required, govuk-backlog-overview-helps-users)
- if-behavioral-requirements: supported (claims: qa-conformance-clause-required, respec-conformance-needed)
- behavioral-requirements-keyword-levels: supported (claims: qa-mandatory-recommended-optional, act-rfc2119-terminology, rfc2119-must-absolute)
- behavioral-requirements-one-style: supported (claims: qa-consistent-requirement-style)
- behavioral-requirements-named: slot (claims: behavioral-requirements-named-prior, act-required-items, qa-test-assertion-derived-from-requirements)
- if-appearance: contradicted (claims: if-appearance-prior, curtis-anatomy, curtis-specs-beyond-design-files)
- tmpl-appearance-properties: slot (claims: tmpl-appearance-properties-prior, curtis-anatomy)
- appearance-contrast-in-all-states: supported (claims: fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled)
- if-states: contradicted (claims: if-states-prior, hig-visionos-states, hig-press-state)
- tmpl-states-table: slot (claims: tmpl-states-table-prior, hig-visionos-states, hig-press-state)
- states-include-hover-and-selected: supported (claims: hig-visionos-states)
- if-accessibility: supported (claims: qa-accessibility-considered, wcag-name-role-value, carbon-wcag-aa-must)
- accessibility-role: supported (claims: wcag-name-role-value)
- accessibility-role-from-apg: supported (claims: apg-button-role)
- accessibility-label: supported (claims: wcag-name-role-value, apg-button-label)
- accessibility-state-announcements: supported (claims: wcag-name-role-value, wcag-status-messages)
- accessibility-min-target-size: supported (claims: wcag-target-size-aa, hig-button-hit-region, android-touch-target-48dp)
- accessibility-not-applicable-stated: supported (claims: rfc8126-no-actions-statement, qa-identify-optional-features, hig-accessibility-no-additional)
- accessibility-keyboard-interaction: supported (claims: apg-button-keyboard, wcag-keyboard, carbon-keyboard)
- per-platform-target-sizes: supported (claims: hig-control-size-table, hig-button-hit-region, android-touch-target-48dp, google-help-48dp-material, ms-touch-target-7-5mm, wcag-target-size-aa, wcag-target-size-aaa)
- tmpl-accessibility-min-tap-target: contradicted (claims: tmpl-accessibility-min-tap-target-prior, hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm, wcag-target-size-aa)
- if-test-vectors: contradicted (claims: if-test-vectors-prior, qa-sample-tests-good-practice, qa-test-assertions-good-practice, qa-good-practices-are-recommendations, act-examples-outcomes)
- test-vectors-table: supported (claims: act-example-input-expected, act-required-items)
- tmpl-test-vector-id-format: slot (claims: tmpl-test-vector-id-format-prior, act-required-items)
- test-vectors-map-to-requirements: supported (claims: act-required-items, qa-test-assertion-derived-from-requirements)
- test-vectors-cover-pass-fail-inapplicable: supported (claims: act-examples-outcomes)
- template-carries-test-vectors: unsupported (claims: template-carries-test-vectors-prior)
- if-edge-cases: contradicted (claims: if-edge-cases-prior, qa-error-handling, qa-good-practices-are-recommendations)
- assumptions-and-limitations-stated: supported (claims: act-assumptions, govuk-known-issues, hupe-known-issues, hupe-honest-gaps)
- out-of-scope-cases-stated: supported (claims: qa-define-scope)
- if-configuration: contradicted (claims: if-configuration-prior, govuk-options-table, govuk-options-required-marked)
- tmpl-deep-linking-patterns: contradicted (claims: tmpl-deep-linking-patterns-prior, apple-universal-links-recommended, apple-url-scheme-attack-vector)
- deep-links-use-verified-https-links: supported (claims: apple-universal-links-recommended, apple-url-scheme-attack-vector, android-app-links-verified)
- tmpl-localization-table: supported (claims: android-string-context)
- tmpl-accessibility-options: supported (claims: hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast)
- accessibility-options-include-text-size: contradicted (claims: accessibility-options-include-text-size-prior, wcag-resize-text-200, hig-text-200)
- tmpl-feature-flags-table: supported (claims: openfeature-flag-key-default)
- tmpl-analytics-events: contradicted (claims: tmpl-analytics-events-prior, firebase-event-name-chars)
- analytics-event-names-fit-platform-limits: supported (claims: firebase-event-name-chars, ga4-event-name-40-limit)
- tmpl-privacy-fields: supported (claims: apple-collect-definition, play-encryption-in-transit)
- privacy-states-none-collected: supported (claims: respec-privsec-none-example, rfc8126-empty-sections-kept)
- privacy-states-encryption-in-transit: supported (claims: play-encryption-in-transit)
- if-logging: unsupported (claims: if-logging-prior)
- tmpl-logging-subsystem-category: supported (claims: apple-log-subsystem, apple-log-category, apple-log-any-convention)
- if-platform-notes: contradicted (claims: if-platform-notes-prior, hig-no-additional-tvos, hig-accessibility-no-additional)
- tmpl-platform-notes-platforms: supported (claims: hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm)
- platform-notes-none-stated: supported (claims: hig-no-additional-tvos, hig-accessibility-no-additional)
- if-reference-implementations: unsupported (claims: if-reference-implementations-prior)
- if-design-decisions: contradicted (claims: if-design-decisions-prior, nygard-adr-collection)
- tmpl-design-decisions-approved: supported (claims: nygard-adr-status)
- if-compliance: contradicted (claims: if-compliance-prior, act-examples-outcomes)
- tmpl-compliance-link-form: unsupported (claims: tmpl-compliance-link-form-prior)
- compliance-status-includes-inapplicable: supported (claims: act-examples-outcomes)
- if-change-history: contradicted (claims: if-change-history-prior, keepachangelog-latest-first, hig-change-log, act-change-history-non-normative, curtis-versions-per-merge)
- change-history-iso-dates: supported (claims: keepachangelog-iso-date, rfc3339-iso-profile)
- released-version-immutable: supported (claims: semver-release-immutable)
- security-and-privacy-considerations-stated: new (claims: rfc7322-security-considerations-required, respec-privsec-section)
- normative-and-informative-distinguished: new (claims: qa-distinguish-normative-informative, qa-avoid-normative-language-informative)
- deprecated-features-identified: new (claims: qa-deprecated-features)
- configuration-marks-required-and-defaults: new (claims: govuk-options-required-marked, govuk-option-default-stated)
- component-research-summarized: new (claims: govuk-research-section)
- accessibility-focus-order-documented: new (claims: carbon-focus-flow-documented)
- disabled-state-exempt-from-contrast: new (claims: fluent-disabled-exempt, carbon-text-contrast-except-disabled)
- change-history-latest-first: new (claims: keepachangelog-latest-first, hig-change-log)

Second-check corrections, refuted (criteria 3 applies to these claims):
- rfc7322-order-strongly-recommended: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- wcag-target-size-aa: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST
- wcag-resize-text-200: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST
- hig-change-log: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **if-title-heading** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: ReSpec asks that the document title and the H1 title be kept in sync, and warns when they differ. (ReSpec (W3C community); claim `respec-title-h1-sync`)
- **if-appearance** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A component specification breaks the component into its named parts (its anatomy), from which its visual properties are given. (Substack (Nathan Curtis); claim `curtis-anatomy`)
  - from: Design files alone do not tell an implementer everything; a written spec is needed beside them. (Substack (Nathan Curtis); claim `curtis-specs-beyond-design-files`)
- **if-states** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Apple documents a button's interaction states visually, and on visionOS they include Hover and Selected beside Idle and Unavailable. (Apple Developer; claim `hig-visionos-states`)
  - from: Apple: a custom button always has a press state. (Apple Developer; claim `hig-press-state`)
- **tmpl-accessibility-min-tap-target** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Apple sets a default and a minimum control size for each of its platforms, and they differ by platform. (Apple Developer; claim `hig-control-size-table`)
  - from: Android recommends a touch target of at least 48dp by 48dp for each interactive element. (Android Developers; claim `android-touch-target-48dp`)
  - from: Windows sets touch targets to a 7.5mm square (40x40 pixels at 135 PPI and 1.0x scale). (Microsoft Learn; claim `ms-touch-target-7-5mm`)
  - from: On the web, pointer targets must be at least 24 by 24 CSS pixels (WCAG 2.2 Level AA). (W3C; claim `wcag-target-size-aa`)
- **if-test-vectors** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Writing sample code or tests for a specification is a recommended good practice, not a requirement. (W3C; claim `qa-sample-tests-good-practice`)
  - from: Writing test assertions, testable statements of behaviour, is a recommended good practice. (W3C; claim `qa-test-assertions-good-practice`)
  - from: In the W3C specification guidelines, Requirements are needed for conformance while Good Practices are recommendations only. (W3C; claim `qa-good-practices-are-recommendations`)
  - from: An ACT rule must give examples whose outcomes are passed, failed and inapplicable. (W3C; claim `act-examples-outcomes`)
- **if-edge-cases** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Defining how errors are handled is a recommended good practice for a specification. (W3C; claim `qa-error-handling`)
  - from: In the W3C specification guidelines, Requirements are needed for conformance while Good Practices are recommendations only. (W3C; claim `qa-good-practices-are-recommendations`)
- **if-configuration** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GOV.UK's options table describes each option that customises a component's appearance, content and behaviour. (GOV.UK Design System; claim `govuk-options-table`)
  - from: GOV.UK documents a component's configurable options in a table and marks the ones the component needs as Required. (GOV.UK Design System; claim `govuk-options-required-marked`)
- **tmpl-deep-linking-patterns** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Apple accepts custom URL schemes for deep links but strongly recommends universal links. (Apple Developer Documentation; claim `apple-universal-links-recommended`)
  - from: Apple warns that a custom URL scheme is a potential attack vector and its parameters must be validated. (Apple Developer Documentation; claim `apple-url-scheme-attack-vector`)
- **accessibility-options-include-text-size** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Text must resize up to 200 percent without loss of content or function (WCAG Level AA). (W3C; claim `wcag-resize-text-200`)
  - from: Apple recommends, but does not require, that text enlarge by at least 200 percent (140 percent on watchOS). (Apple Developer; claim `hig-text-200`)
- **tmpl-analytics-events** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Firebase Analytics event names hold 1 to 40 letters, digits or underscores and start with a letter; a dot is not allowed. (Firebase; claim `firebase-event-name-chars`)
- **if-platform-notes** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Apple's HIG pages carry a 'Platform considerations' section and, for a platform with nothing to add, say so in one line. (Apple Developer; claim `hig-no-additional-tvos`)
  - from: Apple's accessibility page states in one line the platforms with nothing to add. (Apple Developer; claim `hig-accessibility-no-additional`)
- **if-design-decisions** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Architecturally significant decisions are kept as a collection of short records. (Cognitect; claim `nygard-adr-collection`)
- **if-compliance** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: An ACT rule must give examples whose outcomes are passed, failed and inapplicable. (W3C; claim `act-examples-outcomes`)
- **if-change-history** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A change log lists the latest version first and shows each version's release date. (keepachangelog.com; claim `keepachangelog-latest-first`)
  - from: Each Apple HIG page ends with a change log table of dates and changes, latest first. (Apple Developer; claim `hig-change-log`)
  - from: The ACT Rules Format ends with a change history appendix, marked non-normative. (W3C; claim `act-change-history-non-normative`)
  - from: A component spec records a version each time a change to it is merged. (Substack (Nathan Curtis); claim `curtis-versions-per-merge`)

## Leave out

- **if-applicability** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "This category applies to any file with `type: ingredient` in its frontmatter. All files in `ingredients/` (and its subdirectories) MUST have this type, except `_template.md`."
- **tmpl-approval-fields** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "An ingredient's frontmatter SHOULD carry the template's approval fields: the template's frontmatter carries two fields the draft's required list lacks: "approved-by: \"\"" and "approved-date: \"\""."
- **if-type-field** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The `type` field MUST be `ingredient`.

**Applies when:** always."
- **template-carries-test-vectors** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The ingredient template, `_template.md`, SHOULD carry a `## Conformance Test Vectors` section, so that each new ingredient starts with a place for its test vectors."
- **if-logging** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The ingredient MUST have a `## Logging` section defining: subsystem, category, and a table of log events with columns: Event, Level, Message.

**Applies when:** always."
- **if-reference-implementations** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The ingredient MUST NOT carry an authored `## Reference Implementations` section. The code that implements it is recorded in its cookbook's `index.json` with `cookr implements <uuid|rdid> <location> --platform <p>` (`--remove <location>` drops a row), and `cookr confirm <uuid|rdid>` records it as conforming to the current version. A compiled doc or skill shows those rows as a derived `## Reference Implementations` section after `## Platform Notes`. `platform` is one of `macos`, `ios`, `apple`, `web`, `android`, `windows`, `linux`, `python`; a location is a repo-relative file, a directory ending with `/` (which claims every source file below it), or a URL. Every recorded location MUST exist, unless the row is `planned`.

**Applies when:** the repo's `.cookr.json` declares `roots` (a cookbook that lives beside its source). `cookr validate` checks that every recorded location exists."
- **tmpl-compliance-link-form** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Each row of the `## Compliance` table (`| Check | Status | Category |`) SHOULD link the precise check it reports on by that check's UUID: `[adc.check.<document>.<check-name>](cookbook:<check-uuid>)`."

## Slots

- **if-frontmatter-complete** (slot `ingredient-required-fields`): declare `ingredient-required-fields` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: JSON Schema's 'required' keyword lists the properties an object must have, such as a frontmatter's required fields. (json-schema.org; claim `json-schema-required`)
  - from: Properties a schema defines are optional unless named in 'required', so a schema labels its required core and leaves the rest optional. (json-schema.org; claim `json-schema-properties-not-required`)
  - from: A W3C ACT rule must carry a fixed set of items, among them a descriptive title, an identifier, a description and a mapping to the accessibility requirements it tests. (W3C; claim `act-required-items`)
  - the old value, which returns as the team's setting: "All required meta fields (the frontmatter of the compiled doc) MUST be present per `guide/introduction/conventions.md`. There is no `domain` field.

The artifact's `id` is its identity: every link to it stores that UUID. Its rdid and folder path are held in the cookbook's `index.json`, never in the artifact; `cookr validate` fails when the index and the folders disagree.

**Applies when:** always.

**Required fields:** id, title, type, version, status, language, created, modified, author, copyright, license, summary, platforms, tags, depends-on, related, references."
- **if-section-order** (slot `ingredient-section-order`): declare `ingredient-section-order` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Within the body of a document the RFC section order is strongly recommended, not required; only outside the body is the order required. (RFC Editor; claim `rfc7322-order-strongly-recommended`)
  - from: The RFC style guide lists a document's sections and marks which of them are required; the rest are optional. (RFC Editor; claim `rfc7322-required-sections-marked`)
  - from: markdownlint's MD043 checks a file's headings against a fixed list, enforcing one heading structure across a set of files. (markdownlint; claim `md043-heading-list`)
  - from: A W3C ACT rule must carry a fixed set of items, among them a descriptive title, an identifier, a description and a mapping to the accessibility requirements it tests. (W3C; claim `act-required-items`)
  - from: The ACT Rules Format labels its optional items as optional, apart from the required ones. (W3C; claim `act-optional-items`)
  - from: Listing the implementations of a rule is optional in the ACT Rules Format. (W3C; claim `act-implementations-optional`)
  - from: The GOV.UK component template has the overview explain in one line how the component helps users. (alphagov (GOV.UK Design System backlog); claim `govuk-backlog-overview-helps-users`)
  - the old value, which returns as the team's setting: "Ingredients MUST follow this section order. Optional sections (marked MAY) can be omitted entirely but MUST NOT appear out of order.

1. YAML frontmatter
2. `# Title`
3. `## Overview`
4. `## Behavioral Requirements`
5. `## Appearance`
6. `## States`
7. `## Accessibility`
8. `## Conformance Test Vectors`
9. `## Edge Cases`
10. `## Configuration`
11. `## Deep Linking` (MAY omit)
12. `## Localization` (MAY omit)
13. `## Accessibility Options` (MAY omit)
14. `## Feature Flags` (MAY omit)
15. `## Analytics` (MAY omit)
16. `## Privacy` (MAY omit)
17. `## Logging`
18. `## Platform Notes`
19. `## Reference Implementations` (MAY: derived from `index.json` when compiled; never authored)
20. `## Design Decisions`
21. `## Compliance`
22. `## Change History`"
- **component-recipe-sections-in-order** (slot `ingredient-section-order`): declare `ingredient-section-order` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Within the body of a document the RFC section order is strongly recommended, not required; only outside the body is the order required. (RFC Editor; claim `rfc7322-order-strongly-recommended`)
  - from: markdownlint's MD043 checks a file's headings against a fixed list, enforcing one heading structure across a set of files. (markdownlint; claim `md043-heading-list`)
  - the old value, which returns as the team's setting: "- **must-contain-template-sections-in-order**: The recipe MUST contain all sections defined in the standard template, in the prescribed order.
  - For component recipes, the required sections in order are: **Overview**, **Behavioral Requirements**, **Appearance**, **States**, **Accessibility**, **Conformance Test Vectors**, **Edge Cases**."
- **behavioral-requirements-named** (slot `requirement-name-format`): declare `requirement-name-format` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: A W3C ACT rule must carry a fixed set of items, among them a descriptive title, an identifier, a description and a mapping to the accessibility requirements it tests. (W3C; claim `act-required-items`)
  - from: A test assertion is derived from the specification's requirements, so each test traces back to a requirement. (W3C; claim `qa-test-assertion-derived-from-requirements`)
  - the old value, which returns as the team's setting: "Each requirement SHOULD carry a unique name in bold kebab-case, `**must-do-something**: Component MUST ...`, so that each test vector can map to the requirement it tests."
- **tmpl-appearance-properties** (slot `appearance-properties`): declare `appearance-properties` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: A component specification breaks the component into its named parts (its anatomy), from which its visual properties are given. (Substack (Nathan Curtis); claim `curtis-anatomy`)
  - the old value, which returns as the team's setting: "An `## Appearance` section MAY give a value for each visual property the template lists: corner radius; padding (vertical × horizontal); font (weight, size); background (color value or description); foreground/text (color value or description); border (width, color, if any); shadow (offset, blur, color, if any); and min/max size (constraints, if any)."
- **tmpl-states-table** (slot `component-state-rows`): declare `component-state-rows` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Apple documents a button's interaction states visually, and on visionOS they include Hover and Selected beside Idle and Unavailable. (Apple Developer; claim `hig-visionos-states`)
  - from: Apple: a custom button always has a press state. (Apple Developer; claim `hig-press-state`)
  - the old value, which returns as the team's setting: "A `## States` section SHOULD be a table of `| State | Appearance change |` with a row for each state the component takes; the template's rows are Default, Pressed, Disabled, Focused and Loading."
- **tmpl-test-vector-id-format** (slot `test-vector-id-format`): declare `test-vector-id-format` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: A W3C ACT rule must carry a fixed set of items, among them a descriptive title, an identifier, a description and a mapping to the accessibility requirements it tests. (W3C; claim `act-required-items`)
  - the old value, which returns as the team's setting: "Each test vector SHOULD carry a unique ID in the template's form, `component-001`."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: **Rules set above the strength the research gives them** (criterion 3, research.md's stated strengths; question 2). Four rules were raised from SHOULD to MUST although the claims they cite don't support MUST for an ingredient:
    - `rules.md` `appearance-contrast-in-all-states` (MUST). research.md supports it at SHOULD. WCAG's 4.5:1 and 3:1 are AA thresholds for content, not a rule that each interactive state be specified. The "every interactive state" part rests only on Fluent's requirement for its own buttons. Fix: SHOULD.
    - `rules.md` `test-vectors-cover-pass-fail-inapplicable` (MUST). research.md says "supported at SHOULD". Its only claim, act-examples-outcomes, has the trust basis "the MUST binds ACT rules, not specifications in general". Fix: SHOULD.
    - `rules.md` `compliance-status-includes-inapplicable` (MUST). It cites only act-examples-outcomes, with the same ACT-only basis. `if-compliance` cites the same claim at SHOULD, and a status rule inside an optional section cannot sit higher than that section's evidence. Fix: SHOULD.
    - `rules.md` `tmpl-test-vector-id-format` (MUST). act-required-items requires the ACT rule's own identifier, not identifiers on its examples or test vectors. research.md puts test vectors at SHOULD. Fix: SHOULD.
    - **Places to change in step:**
      - Move all four from the MUST line of `a-complete-review-must-establish.md` to its SHOULD line.
      - Rewrite the matching `rationale.md` bullets, which say "hence MUST": "Contrast in every state" (line 10), "Three outcomes" (line 16), and "Tests from requirements" ("The identifier is MUST, as ACT requires it", line 15).
- R1.2: **Unmerged overlap** (criterion 5). `rules.md` `test-vectors-table` requires each vector's "identifier" and "the requirements it tests". Those duplicate `tmpl-test-vector-id-format` (the identifier) and `test-vectors-map-to-requirements` (the requirements a vector tests). `a-build-must-establish.md` line 52 repeats the overlap. Fix: either cut `test-vectors-table` down to the input and expected outcome, or merge the three into one rule at SHOULD and record the merged-away names in `renames.json`.
- R1.3: **`analytics-event-names-fit-platform-limits` is too weak and too broad** (question 4, criteria 2 and 3).
    - **Too weak.** research.md supports this rule at MUST "since the platform drops an event that breaks the limits". The rule it absorbs, `tmpl-analytics-events`, is contradicted and is rewritten at research's strength. Its prior SHOULD is old text, and old text is never evidence. Both halves of the merge therefore stand at MUST, and so does the merge. The `rationale.md` line 21 reason, "SHOULD, the strength of the template rule it absorbs", is wrong for the same reason.
    - **Too broad.** `rules.md` line 84 also applies Firebase's character set ("only in letters, digits and underscores, starting with a letter and with no dot") to every event on every platform. The Firebase and Google Analytics claims bind only events sent to those platforms.
    - **Fix.**
      - Make it a MUST scoped to events sent to Firebase Analytics or Google Analytics: 1 to 40 letters, digits or underscores, starting with a letter.
      - Update the matching lines in `rationale.md`, `what-a-reviewer-looks-for.md` and `a-build-must-establish.md` (line 72). Move it to the MUST line of `a-complete-review-must-establish.md`.
      - Note for the orchestrator: `rule_merges.py` reads the base's prior SHOULD for `tmpl-analytics-events` and will report this as merged above the lower strength. That is a defect in the tool, which treats old text as evidence, not a fault in the text.
- R1.4: **`what-a-reviewer-looks-for.md` contradicts or goes beyond the rules.** There are four instances:
    - Line 23, "listed oldest first", contradicts `change-history-latest-first`. Fix: "latest first".
    - Line 4, "`type: ingredient`", restates `if-type-field`, which the routing returned to the team. Fix: drop it, and leave the field list to the `ingredient-required-fields` slot.
    - Line 14, "hover and selected among them where they apply", fixes part of the `component-state-rows` slot's value (criterion 5). Fix: drop the clause.
    - Line 18, "what is out of scope and why", and line 15, "why accessibility is out of scope", demand a reason that no rule requires. `out-of-scope-cases-stated` requires only that the cases be stated, and the "why" comes from RFC 3552, which has no claim. Fix: drop "and why" on line 18, and on line 15 ask only that the section say accessibility is out of scope.
- R1.5: **`how-to-keep-the-rules.md` credits sources the research doesn't hold, and goes beyond its rules.** There are five instances:
    - Line 6 credits the no-data-collected line to "Google Play's Data safety form". The only Play claim, play-encryption-in-transit, is about encryption in transit. Fix: credit ReSpec's one-sentence "no new privacy or security concerns" example (respec-privsec-none-example), or drop the credit.
    - Line 10 says "GOV.UK's template does with empty fields on its website". No claim says this. Fix: drop the GOV.UK clause and keep the RFC Editor clause.
    - Line 8 ("out of scope for it and why"), line 14 ("and why") and line 35 ("out of scope, and why") demand a reason that no rule requires, as in the previous finding. Fix: drop "and why".
    - Line 54, the tool-table row "`type: ingredient` | JSON Schema `const`", fixes the value of `if-type-field`, which was returned to the team. Fix: drop the row, or make it name the team's `ingredient-required-fields` setting instead of a value.
- R1.6: **References with no research behind them** (criterion 2). `references.md` and `artifact.json` `meta.references` (they match, 55 entries each) list 11 sources that are neither a source nor a claim citation in `research/research.json`:
    - markdownlint MD025;
    - markdownlint MD041;
    - JSON Schema Validation 2020-12;
    - JSON Schema Core 2020-12;
    - Jekyll Front Matter;
    - the OpenFeature Flag Evaluation API;
    - the GOV.UK `*component-documentation-template` page;
    - HIG Typography;
    - Apple `Logger`;
    - `FirebaseAnalytics.Event`;
    - Media Queries Level 5.
    Fix: remove each from both lists, or add the claim it supports to the research.

## Round 2 step-7 problem (rule_merges.py, exit 1)

- **merged-above-lower-strength**: survivor `analytics-event-names-fit-platform-limits` is MUST, but
  renames.json merges base `tmpl-analytics-events` (SHOULD) into it. A survivor ranks no higher than
  the weakest base rule merged into it (stage 3, rule 8). Fix without loosening the R1.3 MUST:
  do not merge a weaker base rule into a stronger survivor. For example, carry the base SHOULD rule's
  content in a rule at SHOULD, and make the Firebase/GA MUST a rule no base SHOULD rule is renamed
  into; then update renames.json and lossless.json to match. `rule_merges.py` must exit 0 before review.

## Lost sentences in the draft before round 2

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json (a `moved` or `follows` entry, or, for a deliberate drop, a `dropped` entry whose reason names its evidence).

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is a `dropped` entry whose reason names the claims that refute it or leave it unsupported, never added uncovered.

- "**tmpl-analytics-events**: An ingredient's `## Analytics` section SHOULD follow the template's table: "| Event | Properties | When |" with rows "| `component_name.viewed` | `{}` | Component appears on screen |" and "| `component_name.interacted` | `{ action: string }` | User interacts with component |". (claim: tmpl-analytics-events-prior)"

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`short-required-core-labelled-optional-rest`: every section of the format is either required (unmarked in `if-section-order`; `## Appearance` and `## States` by UI ingredients only) or labelled optional (marked MAY there)": judged fail by independent judge (opus): The prior if-section-order quote says nothing of Appearance and States being required by UI ingredients only; that is carried by if-appearance and if-states.
- L2.2: Lossless failure: "`section-structure-machine-checked`: any tool check of the structure (heading list, required headings, frontmatter schema, ordered sections) passes" (moved to ['section-structure-machine-checked', 'how-to-keep-the-rules', 'slots']): judged fail by independent judge (opus): The targets keep that a tool may check the structure, but not that every check run passes; that is carried by if-frontmatter-complete, if-section-order, present-section-uses-specified-heading and a-build-must-establish, outside `to`.
- L2.3: Lossless failure: "`accessibility-role`: a UI ingredient's `## Accessibility` gives the component's role or trait" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the build check that a UI ingredient's Accessibility gives the role is weakened; it is carried by accessibility-role and a-build-must-establish, outside `to`.
- L2.4: Lossless failure: "`accessibility-label`: a UI ingredient's `## Accessibility` states the component's label requirements" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the build check that a UI ingredient's Accessibility states its label is weakened; it is carried by accessibility-label and a-build-must-establish, outside `to`.
- L2.5: Lossless failure: "`assumptions-and-limitations-stated`: `## Edge Cases` lists the known assumptions, limitations and exceptions" (moved to ['assumptions-and-limitations-stated', 'slots', 'if-edge-cases']): judged fail by independent judge (opus): The targets drop the location: assumptions-and-limitations-stated is no longer tied to `## Edge Cases`, and if-edge-cases covers error handling only; the Edge Cases location is carried by what-a-reviewer-looks-for and how-to-keep-the-rules, outside `to`.
- L2.6: Lossless failure: "`tmpl-accessibility-options`: `## Accessibility Options` is an Option, Behavior table covering Reduce Motion, Increase Contrast, Differentiate Without Color and, where offered, Dynamic Type" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the SHOULD build check on the Option, Behavior table and its rows is weakened; the options are carried by tmpl-accessibility-options and a-build-must-establish, outside `to`.
- L2.7: Lossless failure: "`privacy-states-encryption-in-transit`: `## Privacy` says whether data leaving the device is encrypted in transit" (moved to ['privacy-states-encryption-in-transit', 'rationale']): judged fail by independent judge (opus): privacy-states-encryption-in-transit now covers only collected data (sent off the device and kept), narrower than any data leaving the device; no rule or part carries the wider scope.
- L2.8: Lossless failure: "`tmpl-logging-subsystem-category`: any subsystem named is a large functional area and any category a specific area within it" (moved to ['tmpl-logging-subsystem-category', 'behavioral-requirements-named']): judged fail by independent judge (opus): tmpl-logging-subsystem-category now binds only on Apple platforms, narrowing the unconditional check; the unconditional form is carried by the tmpl-logging-subsystem-category line of a-build-must-establish, outside `to` (behavioral-requirements-named carries none of it).
- L2.9: Lossless failure: "`tmpl-platform-notes-platforms`: each targeted platform the template lists has an entry" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the SHOULD check of an entry per targeted platform is weakened; it is carried by if-platform-notes and a-build-must-establish, outside `to`.
- L2.10: Lossless failure: "**Approved**: yes | pending" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the requirement that a decision carry its Approved status is weakened; it is carried by tmpl-design-decisions-approved (and examples), outside `to`.
- L2.11: Lossless failure: "| `type: ingredient` | JSON Schema `const` | |": judged fail by independent judge (opus): The prior is if-type-field only; checking it with a JSON Schema const is not in it, and no rule or part carries a const check.
- L2.12: Lossless failure: "An ingredient is a component spec laid out in one fixed order of named sections, from its frontmatter and title through Overview, Behavioral Requirements, Accessibility and Conformance Test Vectors to Compliance and Change History.": judged fail by independent judge (opus): The prior gives the section order, but not that an ingredient is a component spec; that characterisation is carried by intro.
- L2.13: Lossless failure: "`behavioral-requirements-named`: OASIS gives each test assertion a unique identifier that maps it to the statement it tests; a unique name does that for a requirement and its test vectors.": judged fail by independent judge (opus): The prior gives the reason (map each test vector to its requirement), but not the OASIS test-assertion identifier; no rule or part carries OASIS.
- L2.14: Lossless failure: "SHOULD, since the Committee Note only recommends universal uniqueness.": judged fail by independent judge (opus): The prior states SHOULD, not the reason that the Committee Note only recommends universal uniqueness; no rule or part carries it.
- L2.15: Lossless failure: "`tmpl-accessibility-min-tap-target` keeps the template's 44×44pt word for word; which default the template should give is the owner's open question.": judged fail by independent judge (opus): The prior quotes the template's items, not that the template value is kept word for word or that the default is the owner's open question; no rule or part carries that.
- L2.16: Lossless failure: "`template-carries-test-vectors`: W3C suggests that the template for new proposals carry a section for test assertions, so every new spec starts with a place for them; SHOULD, since W3C gives it as advice.": judged fail by independent judge (opus): The prior gives the template rule and its purpose, not W3C's suggestion or that SHOULD follows from W3C's advice; no rule or part carries that reason.
- L2.17: Lossless failure: "`tmpl-deep-linking-patterns` keeps the template's table word for word; whether its Apple row should show a universal link is the owner's open question.": judged fail by independent judge (opus): The prior quotes the template table, not that the Apple row's universal link is the owner's open question; no rule or part carries that.
- L2.18: Lossless failure: "`tmpl-analytics-events`, `analytics-event-names-fit-platform-limits`: the template's table is kept word for word for the owner, who decides whether its names should use dots or underscores; where events go to Firebase Analytics, which accepts only letters, digits and underscores, the MUST rule governs, so `tmpl-analytics-events` is a SHOULD such an ingredient departs from.": judged fail by independent judge (opus): The prior quotes only the template table; the Firebase limit and that the MUST rule governs are carried by analytics-event-names-fit-platform-limits and rationale, and the owner's dots-or-underscores question by no part.
- L2.19: Lossless failure: "SHOULD, since `## Privacy` is itself optional in `if-section-order`." (moved to ['how-to-keep-the-rules', 'tmpl-privacy-fields']): judged fail by independent judge (opus): The reason for the SHOULD, that `## Privacy` is itself optional, is not in tmpl-privacy-fields or how-to-keep-the-rules; no rule or part carries it.
- L2.20: Lossless failure: "`tmpl-approval-fields`: kept word for word as the template has it, for the owner, who decides whether the template keeps them; no source and no required-field list prescribes them, hence SHOULD.": judged fail by independent judge (opus): The prior gives the fields at SHOULD, not that no source or required list prescribes them or that the owner decides; no rule or part carries that.
- L2.21: Lossless failure: "`tmpl-compliance-link-form`: a test assertion names the precise statement it tests (OASIS), and a UUID is unique across space and time (RFC 9562), so a link by UUID survives a check's rename.": judged fail by independent judge (opus): The prior gives the UUID link form, not the OASIS and RFC 9562 reason that a UUID link survives a rename; no rule or part carries it.
- L2.22: Lossless failure: "SHOULD, since a link by rdid still resolves.": judged fail by independent judge (opus): The prior states SHOULD, not the reason that a link by rdid still resolves; no rule or part carries it.
- L2.23: Lossless failure: "**requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no `## Behavioral Requirements` section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing. (claim: respec-conformance-lint)" (moved to ['requirement-keywords-without-section-flagged', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The rule keeps the tool warning, but its reason, as ReSpec warns when RFC 2119 keywords appear without a conformance section, is not in the rule or what-a-reviewer-looks-for; it is carried by how-to-keep-the-rules, outside `to`.
- L2.24: Lossless failure: "**overview-states-why-to-use**: The `## Overview` SHOULD say why the component should be used. (claim: patternfly-usage-when-to-use)" (moved to ['a-complete-review-must-establish', 'overview-states-when-to-use', 'tmpl-states-table']): judged fail by independent judge (opus): a-complete-review-must-establish only names the rule, and overview-states-when-to-use and tmpl-states-table do not say the Overview says why to use the component; that is carried by overview-states-why-to-use, a-build-must-establish and what-a-reviewer-looks-for, outside `to`.
- L2.25: Lossless failure: "**assumptions-and-limitations-stated**: The `## Edge Cases` section SHOULD also list the ingredient's known assumptions, limitations and exceptions. (claim: act-assumptions-listed)" (moved to ['assumptions-and-limitations-stated', 'short-required-core-labelled-optional-rest', 'if-edge-cases']): judged fail by independent judge (opus): The targets drop the location: assumptions-and-limitations-stated is no longer tied to `## Edge Cases`; the Edge Cases location is carried by what-a-reviewer-looks-for and how-to-keep-the-rules, outside `to`.
- L2.26: Lossless failure: "**privacy-states-encryption-in-transit**: A `## Privacy` section SHOULD also say whether data that leaves the device is encrypted in transit. (claim: play-encryption-in-transit)" (moved to ['privacy-states-encryption-in-transit', 'tmpl-privacy-fields']): judged fail by independent judge (opus): privacy-states-encryption-in-transit and tmpl-privacy-fields cover only collected data, narrower than data that leaves the device; no rule or part carries the wider scope.
- L2.27: Lossless failure: "**tmpl-design-decisions-approved**: Each decision in `## Design Decisions` SHOULD carry its status: pending (proposed) until its stakeholders agree, then yes (accepted). (claim: nygard-adr-status)" (moved to tmpl-design-decisions-approved): judged fail by independent judge (opus): tmpl-design-decisions-approved keeps proposed and accepted but loses the template's values pending and yes; these are carried by how-to-keep-the-rules and examples, outside `to`.
- L2.28: Lossless failure: "Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no user data is collected or shared (Google Play's Data safety form)." (moved to ['how-to-keep-the-rules']): judged fail by independent judge (opus): how-to-keep-the-rules keeps the one-line Privacy example but credits ReSpec, losing its Google Play Data safety form source; no rule or part carries that source.
- L2.29: Lossless failure: "For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it and why, for example "Not applicable: this ingredient has no user interface; it is a background sync service."" (moved to ['how-to-keep-the-rules']): judged fail by independent judge (opus): how-to-keep-the-rules keeps the out-of-scope line and example but drops 'and why'; no rule or part carries the reason requirement.
- L2.30: Lossless failure: "Frontmatter first, complete, `type: ingredient`, and the H1 equal to the `title`.": judged fail by independent judge (opus): The prior is if-type-field only; frontmatter first and complete and the H1 equal to the title are carried by if-frontmatter-complete, if-section-order and if-title-heading.
- L2.31: Lossless failure: "Accessibility that gives role, label, how state changes are announced, keyboard interaction and a target size per platform, not one value; and, for an infrastructure ingredient, why accessibility is out of scope." (moved to what-a-reviewer-looks-for): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps the out-of-scope line for an infrastructure ingredient but loses why accessibility is out of scope; no rule or part carries the 'why' (dropped elsewhere as RFC 3552-based).
- L2.32: Lossless failure: "States that include every state the component takes, hover and selected among them where they apply, with contrast holding in each.": judged fail by independent judge (opus): The prior quotes the state table rule, not hover and selected or contrast in each state; those are carried by tmpl-states-table with the component-state-rows slot and appearance-contrast-in-all-states.
- L2.33: Lossless failure: "Design decisions that carry their status; compliance rows linked by UUID, with `inapplicable` for a check that does not apply." (moved to ['what-a-reviewer-looks-for', 'tmpl-design-decisions-approved']): judged fail by independent judge (opus): what-a-reviewer-looks-for and tmpl-design-decisions-approved keep status and inapplicable, but not compliance rows linked by UUID; no rule or part carries it (tmpl-compliance-link-form went back to the team).

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R3.1: `a-build-must-establish.md`, the `section-structure-machine-checked` line (changed this round): the clause "and any such check that is run passes" makes the build check stronger than both its own rule and the rules the checks enforce. `section-structure-machine-checked` is a MAY that says only that a tool may check the structure. Its claims (md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems) describe what tools can check. None says that every check run must pass. The checks cover `if-frontmatter-complete`, `if-section-order` and `present-section-uses-specified-heading`, which are all SHOULD. Under the intro, an ingredient may depart from a SHOULD if it records why. Such an ingredient fails an MD043 or schema check, yet this line says the check must pass. That is a merge above the lower strength (criterion 5). It is the only instance in the changed text. Fix: remove the clause so the line restates its MAY rule again. To resolve L2.2, set the base sentence's `to` in `lossless.json` to the parts the judge named as carrying "passes": `if-frontmatter-complete`, `if-section-order` and `present-section-uses-specified-heading`, along with `section-structure-machine-checked` and `a-build-must-establish`. Do not add the requirement to a part.

Disputes so far (disputes.md):

- L2.5: act-assumptions requires that the known assumptions, limitations and exceptions be listed, but no claim places the list in `## Edge Cases`; the section is a template layout choice the team's `ingredient-section-order` slot governs, so `assumptions-and-limitations-stated` carries the list without the location, and how-to-keep-the-rules ("Edge cases, scope and assumptions") gives `## Edge Cases` as one place to keep it.
- L2.25: as L2.5: act-assumptions, govuk-known-issues, hupe-known-issues and hupe-honest-gaps support listing assumptions, limitations, exceptions and known issues, and none ties the list to a section named Edge Cases; adding the location to the rule would add words no cited claim covers.
- L2.6: the rows (Reduce Motion, Increase Contrast, Differentiate Without Color, Dynamic Type) are carried at SHOULD by `tmpl-accessibility-options` and its build line, now in `to`; the `| Option | Behavior |` table form is the template's layout, which no claim (hig-reduce-motion, hig-increase-contrast, hig-more-than-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast) prescribes, so it stays informative in how-to-keep-the-rules.
- L2.7: play-encryption-in-transit asks "whether or not all of the user data collected by your app is encrypted in transit": the claim covers collected data only, so `privacy-states-encryption-in-transit` cannot widen to all data leaving the device without words its claim does not cover.
- L2.26: as L2.7: the rule's only claim, play-encryption-in-transit, speaks of collected data; the base's wider "data that leaves the device" has no claim behind it.
- L2.8: apple-log-subsystem, apple-log-category and apple-log-any-convention describe Apple's Logger only; no claim gives subsystem and category a meaning on other platforms, so `tmpl-logging-subsystem-category` binds where the Logging section names them on Apple platforms, and its build line stays the rule's restatement.
- L2.27: nygard-adr-status names the statuses proposed and accepted, which the rule now uses; the template's values pending and yes are the template's labels for them, which no claim gives, so the mapping is kept in how-to-keep-the-rules ("Design Decisions": "Pending is Nygard's proposed ... yes is his accepted"), now in `to`.
- L2.28: research.json holds no claim for Google Play's Data safety form saying no data is collected (play-form-even-if-no-data is not in this run's research), and review round 1 had the credit removed for that reason; the practice, a one-line "no data is collected" in `## Privacy`, is kept and credited to respec-privsec-none-example, which `privacy-states-none-collected` cites.
- L2.29: the "and why" rests on RFC 3552, which research.json holds no claim for (review round 1); qa-define-scope supports stating what is out of scope, not why, so the how-to keeps the out-of-scope line and its example without a reason requirement.
- L2.31: as L2.29: no claim requires an infrastructure ingredient to say why accessibility is out of scope; the reviewer line keeps "no line saying that accessibility is out of scope", carried by `inapplicable-section-stated-not-omitted` (rfc8126-no-actions-statement, hig-accessibility-no-additional) and `out-of-scope-cases-stated` (qa-define-scope).
- L2.33: "linked by UUID" restates `tmpl-compliance-link-form`, which research returned unsupported (research.json's limitations: no outside source speaks to the compliance link form); the rest of the line, status per decision and `inapplicable` for a check that does not apply, is carried by `tmpl-design-decisions-approved` and `compliance-status-includes-inapplicable` (act-examples-outcomes).
