# Write brief: ingredient-formatting

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/current.md)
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

## From ingredient-formatting's review (run-3, round 3)

The stopped run's last review (run-3/review-3.md) failed on one finding, which the artifact still holds. Fix it in this round:

- R3.1: `a-build-must-establish.md`, the `section-structure-machine-checked` line: the clause "and any such check that is run passes" makes the build check stronger than both its own rule and the rules the checks enforce. `section-structure-machine-checked` is a MAY that says only that a tool may check the structure; none of its claims says every check run must pass, and the checks cover `if-frontmatter-complete`, `if-section-order` and `present-section-uses-specified-heading`, all SHOULD. Fix: remove the clause so the line restates its MAY rule, and in `lossless.json` add `if-frontmatter-complete`, `if-section-order` and `present-section-uses-specified-heading` to that base sentence's `to` (beside `section-structure-machine-checked` and `a-build-must-establish`). Do not add the requirement to a part.

## Lossless entries failed before round 1

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "`tmpl-accessibility-options`: `## Accessibility Options` is an Option, Behavior table covering Reduce Motion, Increase Contrast, Differentiate Without Color and, where offered, Dynamic Type" (moved to ['tmpl-accessibility-options', 'a-build-must-establish', 'how-to-keep-the-rules']): judged fail by independent judge (opus): tmpl-accessibility-options keeps the four options at SHOULD, but the Option, Behavior table form is lost at that level: only how-to-keep-the-rules and examples, both informative, carry the table; no rule carries it.
- "**Approved**: yes | pending" (moved to ['how-to-keep-the-rules', 'examples']): judged fail by independent judge (opus): how-to-keep-the-rules and examples keep the '**Approved**: yes | pending' form only informatively, weaker than the build-bar check; tmpl-design-decisions-approved carries the status itself at SHOULD (proposed until agreed, then accepted), and no rule carries the literal field.
- "Every SHOULD rule was checked, and each one the ingredient does not keep is named with the reason given: `tmpl-approval-fields`, `short-required-core-labelled-optional-rest`, `present-section-uses-specified-heading`, `inapplicable-section-stated-not-omitted`, `overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`, `behavioral-requirements-named`, `appearance-contrast-in-all-states`, `tmpl-states-table`, `states-include-hover-and-selected`, `accessibility-role-from-apg`, `accessibility-min-target-size`, `accessibility-not-applicable-stated`, `accessibility-keyboard-interaction`, `per-platform-target-sizes`, `tmpl-accessibility-min-tap-target`, `test-vectors-table`, `tmpl-test-vector-id-format`, `test-vectors-map-to-requirements`, `test-vectors-cover-pass-fail-inapplicable`, `template-carries-test-vectors`, `assumptions-and-limitations-stated`, `out-of-scope-cases-stated`, `tmpl-deep-linking-patterns`, `deep-links-use-verified-https-links`, `tmpl-localization-table`, `tmpl-accessibility-options`, `tmpl-analytics-events`, `tmpl-privacy-fields`, `privacy-states-none-collected`, `privacy-states-encryption-in-transit`, `tmpl-logging-subsystem-category`, `tmpl-platform-notes-platforms`, `platform-notes-none-stated`, `tmpl-design-decisions-approved`, `tmpl-compliance-link-form`, `compliance-status-includes-inapplicable`, `change-history-iso-dates`" (moved to ['a-complete-review-must-establish', 'intro', 'appearance-contrast-in-all-states']): judged fail by independent judge (opus): a-complete-review-must-establish keeps 'every SHOULD rule checked, kept or the reason given' with the current list (aliases resolved, out-of-scope-cases-stated now MUST), but the checks of tmpl-approval-fields, template-carries-test-vectors and tmpl-compliance-link-form are lost: those rules were returned and the entry carries no follows for them, and no rule or part carries them.
- "**tmpl-accessibility-options**: An `## Accessibility Options` section SHOULD document which accessibility display options the component responds to, in a table of `| Option | Behavior |` with rows for Reduce Motion (fewer automatic and repetitive animations, and motion triggered by interaction can be disabled unless it is essential), Increase Contrast (a higher-contrast color scheme), Differentiate Without Color (information conveyed by more than color alone) and, on Apple platforms that offer it, Dynamic Type (text the person resizes); on the web, Reduce Motion and Increase Contrast are read with the `prefers-reduced-motion` and `prefers-contrast` media features. (claims: apple-reduce-motion, apple-increase-contrast, apple-more-than-color, wcag-use-of-color, apple-dynamic-type, mq5-prefers-reduced-motion, mq5-prefers-contrast, wcag-animation-from-interactions)" (moved to ['tmpl-accessibility-options', 'a-build-must-establish', 'references']): judged fail by independent judge (opus): tmpl-accessibility-options keeps the options, their meanings and the web media features at SHOULD, but drops 'in a table of | Option | Behavior |': no rule carries the table form; only how-to-keep-the-rules and examples carry it, informatively.
- "Frontmatter first, complete, `type: ingredient`, and the H1 equal to the `title`." (moved to ['if-frontmatter-complete', 'if-title-heading', 'if-section-order']): judged fail by independent judge (opus): if-frontmatter-complete keeps complete frontmatter and the follows priors keep `type: ingredient` and the H1 equal to the title, but 'frontmatter first' is lost: if-section-order now gives only the team's order, the entry does not follow if-section-order (whose prior lists YAML frontmatter first), and only the informative intro mentions it.
