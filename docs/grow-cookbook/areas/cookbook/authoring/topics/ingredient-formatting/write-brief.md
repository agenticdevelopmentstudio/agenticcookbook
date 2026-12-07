# Write brief: ingredient-formatting

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting (existing topic, its current text in docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: **IF-R1-1** `artifact.json`, `meta.summary`: the summary is 163 characters, over the 160-character limit (criterion 6; template-conformance `must-keep-summary-single-line-and-short`). This is the only instance. Fix: shorten it, for example to "How a cookbook ingredient is laid out: frontmatter, title, the team's section order, what each section holds, per-platform target sizes, links and event names." (159 characters).
- R1.2: **IF-R1-2** `rules.md`: pairs of rules that require the same practice are left as separate rules (criterion 5, Merge). Every instance:
    - `tmpl-analytics-events` (SHOULD) and `analytics-event-names-fit-platform-limits` (MUST) both require event names of letters, digits and underscores that start with a letter, and both cite `firebase-event-name-chars`. The second adds the 1–40 length and applies only to Firebase and Google Analytics.
    - `if-platform-notes` ("considerations for each platform it targets") and `tmpl-platform-notes-platforms` ("an entry for each platform the ingredient targets") both require one Platform Notes entry per targeted platform, both at SHOULD.
    - `accessibility-not-applicable-stated` and `inapplicable-section-stated-not-omitted` both require a one-line "nothing to say" statement in a required section, both at SHOULD. Accessibility is required by `if-accessibility` (MUST), so the first rule is just the second applied to one section.
    - `tmpl-states-table` and `states-include-hover-and-selected` both set which states the States section covers, both at SHOULD (see also IF-R1-3).
    Fix: write each group as one rule at the lowest strength among them, and list each merged-away name in renames.json, mapping to the rule that survives. For analytics, the Firebase/Google Analytics case is the narrower carve-out, so it binds: keep it at MUST, with the length limit, inside the merged rule, and keep the general naming form at SHOULD. Move the Accessibility example into `how-to-keep-the-rules.md`, which already carries it. Update the review-bar and build-bar lines to match.
- R1.3: **IF-R1-3** `rules.md`, `states-include-hover-and-selected`: the rule fixes part of the value that the routing made the slot `component-state-rows`. It requires hover and selected states whatever the team's setting says. The team's setting (Default, Pressed, Disabled, Focused, Loading, per routing.md) holds neither, so this rule and `tmpl-states-table` contradict each other (criterion 5: a rule fixing a slot's value). This is the only instance. Fix: merge it into `tmpl-states-table` (IF-R1-2), citing `hig-visionos-states`. Name hover and selected only as examples in the `component-state-rows` slot description, which already lists them. Record `states-include-hover-and-selected` → `tmpl-states-table` in renames.json.
- R1.4: **IF-R1-4** `rationale.md`, the "Each platform sets its own sizes" bullet: "Apple and Android both prefer verified web links to custom URL schemes" goes beyond the research. `android-app-links-verified` says only that App Links are deep links verified against the app's website; no claim says Android prefers them. Only Apple's preference is sourced (`apple-universal-links-recommended`). This is the only instance in the informative parts. Fix: "Apple strongly recommends universal links over custom URL schemes, which it names a potential attack vector, and Android verifies App Links against the app's own website."
- R1.5: **IF-R1-5** (sibling: `cookbook/guidelines/cookbook/recipe-quality/template-conformance`, for the orchestrator to route there; not this topic's to fix): two of the sibling's rules conflict with this guideline:
    - `must-contain-template-sections-in-order` fixes the component-recipe section list and order at MUST. This guideline's `if-section-order` covers component recipes at SHOULD through the team's `ingredient-section-order` slot.
    - `must-match-title-to-heading` holds title/H1 sync at MUST. The research supports SHOULD here (`if-title-heading`, from `respec-title-h1-sync`).
    research.md already says template-conformance should drop its own list and point to this one. Fix, in the sibling: replace the fixed list with a reference to this guideline's slot, and bring the title rule into line with the research.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- IF-R1-2: the analytics merge is made (`tmpl-analytics-events` into `analytics-event-names-fit-platform-limits`, the 1 to 40 limit for Firebase and Google Analytics kept inside it), but at SHOULD, not with a MUST kept inside the merged rule: `overlapping-rules-merge-at-lower-strength` (MUST, owner ruling 2026-12-01) puts a merged rule at the lower of the merged rules' strengths, SHOULD here (`tmpl-analytics-events`), and `rule_merges.py` reads a survivor's strength as its strongest keyword, so a MUST inside it is `merged-above-lower-strength`; the narrower Firebase and Google Analytics case binds as the merged rule's content (claims firebase-event-name-chars, ga4-event-name-40-limit), not as a stronger keyword; the other three merges of IF-R1-2 are made as asked

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`short-required-core-labelled-optional-rest`: every section of the format is either required (unmarked in `if-section-order`; `## Appearance` and `## States` by UI ingredients only) or labelled optional (marked MAY there)" (moved to ['short-required-core-labelled-optional-rest', 'if-section-order', 'slots']): ['short-required-core-labelled-optional-rest', 'if-section-order', 'slots'] holds 47% of its content words; at least 80% needed
- L2.2: Lossless failure: "`present-section-uses-specified-heading`: each present section uses its specified heading and heading level" (moved to ['present-section-uses-specified-heading', 'behavioral-requirements-keyword-levels']): ['present-section-uses-specified-heading', 'behavioral-requirements-keyword-levels'] holds 62% of its content words; at least 80% needed
- L2.3: Lossless failure: "`informative-sections-labelled`: any section marked non-normative states no requirement" (moved to ['rationale', 'requirement-keywords-without-section-flagged', 'intro']): judged fail by independent judge (opus): No target says a non-normative section states no requirement. Carried by rule normative-and-informative-distinguished (keep requirement keywords out of informative text), its a-build-must-establish line and what-a-reviewer-looks-for.
- L2.4: Lossless failure: "`section-structure-machine-checked`: any tool check of the structure (heading list, required headings, frontmatter schema, ordered sections) passes" (moved to ['section-structure-machine-checked', 'how-to-keep-the-rules', 'slots']): judged fail by independent judge (opus): The targets only allow a tool check (MAY) and describe tools; nothing says that a structure check run on the ingredient must pass, and no rule or part carries that (none).
- L2.5: Lossless failure: "`requirement-keywords-without-section-flagged`: any tool check for RFC 2119 keywords without a `## Behavioral Requirements` section passes" (moved to ['requirement-keywords-without-section-flagged', 'a-build-must-establish']): ['requirement-keywords-without-section-flagged', 'a-build-must-establish'] holds 27% of its content words; at least 80% needed
- L2.6: Lossless failure: "`if-overview`: `## Overview` describes briefly what the component is" (moved to if-overview): 'if-overview' holds 75% of its content words; at least 80% needed
- L2.7: Lossless failure: "`behavioral-requirements-keyword-levels`: every requirement carries an RFC 2119 keyword giving its level: MUST, SHOULD or MAY" (moved to ['behavioral-requirements-keyword-levels', 'if-section-order']): ['behavioral-requirements-keyword-levels', 'if-section-order'] holds 73% of its content words; at least 80% needed
- L2.8: Lossless failure: "`behavioral-requirements-one-style`: every requirement is written in the same style, set apart from the section's other text" (moved to ['behavioral-requirements-one-style', 'short-required-core-labelled-optional-rest', 'if-title-heading']): judged fail by independent judge (opus): Rule behavioral-requirements-one-style keeps one style but drops "set apart from the section's other text". Partly carried by rule normative-and-informative-distinguished (normative told apart from informative text).
- L2.9: Lossless failure: "`appearance-contrast-in-all-states`: the colors given keep text at 4.5:1 and icons at 3:1 against their background in every interactive state" (moved to ['appearance-contrast-in-all-states', 'what-a-reviewer-looks-for', 'tmpl-accessibility-options']): judged fail by independent judge (opus): Rule appearance-contrast-in-all-states keeps 4.5:1 and 3:1 in every interactive state, but rule disabled-state-exempt-from-contrast now lets the disabled state fall below, weakening "every interactive state"; no rule or part restores it (none).
- L2.10: Lossless failure: "`states-include-hover-and-selected`: a component that can be hovered or selected has Hover and Selected rows" (moved to slots): judged fail by independent judge (opus): slots names hover and selected only as example values of component-state-rows, and tmpl-states-table defers to the team setting; the specific Hover and Selected rows for a hoverable or selectable component are carried by no rule or part (none).
- L2.11: Lossless failure: "`accessibility-role`: a UI ingredient's `## Accessibility` gives the component's role or trait" (moved to ['accessibility-role', 'slots']): ['accessibility-role', 'slots'] holds 67% of its content words; at least 80% needed
- L2.12: Lossless failure: "`accessibility-not-applicable-stated`: an infrastructure ingredient's `## Accessibility` says accessibility is out of scope for it, and why" (moved to ['a-complete-review-must-establish', 'intro', 'out-of-scope-cases-stated']): judged fail by independent judge (opus): out-of-scope-cases-stated keeps stating what is out of scope but not "and why", nor the Accessibility-section placement for an infrastructure ingredient. Partly carried by rule inapplicable-section-stated-not-omitted, its a-build-must-establish line, what-a-reviewer-looks-for, and how-to-keep-the-rules (its example gives a reason); none requires the why.
- L2.13: Lossless failure: "`test-vectors-table`: the vectors are a `| ID | Requirements | Input | Expected |` table" (moved to ['test-vectors-table', 'tmpl-test-vector-id-format', 'test-vectors-map-to-requirements']): judged fail by independent judge (opus) after its one retarget (no second retarget): The required `| ID | Requirements | Input | Expected |` table form is lost; rules tmpl-test-vector-id-format, test-vectors-map-to-requirements and test-vectors-table (and their a-build-must-establish lines) carry each column's content, and examples shows a similar table only as informative sample text, but none requires the table.
- L2.14: Lossless failure: "`tmpl-test-vector-id-format`: every test vector has a unique ID in the `component-001` form" (moved to tmpl-test-vector-id-format): judged fail by independent judge (opus): Rule tmpl-test-vector-id-format keeps the unique ID but defers its form to the team; the `component-001` form is carried by no rule or part (slots gives only "a prefix and a number" as an example) (none).
- L2.15: Lossless failure: "`test-vectors-map-to-requirements`: every test vector names in its Requirements column the named requirements it tests" (moved to ['a-complete-review-must-establish', 'test-vectors-map-to-requirements']): judged fail by independent judge (opus): Rule test-vectors-map-to-requirements keeps naming the requirement but drops "in its Requirements column"; only examples shows such a column, as sample text (none normative).
- L2.16: Lossless failure: "`test-vectors-cover-pass-fail-inapplicable`: each requirement has vectors expecting passed, failed and inapplicable" (moved to rationale): judged fail by independent judge (opus): rationale and rule test-vectors-cover-pass-fail-inapplicable ask for passed, failed and inapplicable cases across the vectors, not for each requirement; "each requirement" is carried by no rule or part (none).
- L2.17: Lossless failure: "`assumptions-and-limitations-stated`: `## Edge Cases` lists the known assumptions, limitations and exceptions" (moved to ['assumptions-and-limitations-stated', 'slots', 'if-edge-cases']): judged fail by independent judge (opus): Rule assumptions-and-limitations-stated keeps assumptions and limitations but not their place in Edge Cases, and "exceptions" became "known issues"; none carries those.
- L2.18: Lossless failure: "`out-of-scope-cases-stated`: `## Edge Cases` says which cases are out of scope, and why" (moved to ['a-complete-review-must-establish', 'out-of-scope-cases-stated', 'if-edge-cases']): judged fail by independent judge (opus): Rule out-of-scope-cases-stated keeps stating what is out of scope but drops "and why" and the Edge Cases placement; none carries them.
- L2.19: Lossless failure: "`tmpl-localization-table`: `## Localization` is a String Key, Default (en), Context table with each string's context" (moved to ['tmpl-localization-table', 'tmpl-feature-flags-table']): judged fail by independent judge (opus): Rule tmpl-localization-table keeps key, default English text and context per string but no longer requires the String Key, Default (en), Context table; none carries the table.
- L2.20: Lossless failure: "`tmpl-accessibility-options`: `## Accessibility Options` is an Option, Behavior table covering Reduce Motion, Increase Contrast, Differentiate Without Color and, where offered, Dynamic Type" (moved to ['tmpl-accessibility-options', 'if-configuration']): ['tmpl-accessibility-options', 'if-configuration'] holds 71% of its content words; at least 80% needed
- L2.21: Lossless failure: "`analytics-event-names-fit-platform-limits`: every event sent to Firebase Analytics has a name of letters, digits and underscores, starting with a letter, at most 40 characters" (moved to ['analytics-event-names-fit-platform-limits', 'what-a-reviewer-looks-for']): the matched clause drops the word(s) 'at most' (in 'longer than 40 characters.')
- L2.22: Lossless failure: "`privacy-states-none-collected`: the `## Privacy` of an ingredient that collects no data says that none is collected" (moved to ['privacy-states-none-collected', 'a-complete-review-must-establish']): the matched clause drops its negation (in 'An ingredient that collects no data SHOULD say so in its Privacy section.')
- L2.23: Lossless failure: "`privacy-states-encryption-in-transit`: `## Privacy` says whether data leaving the device is encrypted in transit" (moved to ['privacy-states-encryption-in-transit', 'rationale']): judged fail by independent judge (opus): Rule privacy-states-encryption-in-transit narrows "data leaving the device" to "collected data", which by tmpl-privacy-fields excludes data sent off the device only ephemerally; none carries the wider scope.
- L2.24: Lossless failure: "`tmpl-logging-subsystem-category`: any subsystem named is a large functional area and any category a specific area within it" (moved to ['tmpl-logging-subsystem-category', 'behavioral-requirements-named']): ['tmpl-logging-subsystem-category', 'behavioral-requirements-named'] holds 55% of its content words; at least 80% needed
- L2.25: Lossless failure: "**Approved**: yes | pending" (moved to tmpl-design-decisions-approved): 'tmpl-design-decisions-approved' holds 0% of its content words; at least 80% needed
- L2.26: Lossless failure: "`tmpl-design-decisions-approved`: each decision carries its status: pending until its stakeholders agree, then yes" (moved to ['tmpl-design-decisions-approved', 'if-section-order']): ['tmpl-design-decisions-approved', 'if-section-order'] holds 78% of its content words; at least 80% needed
- L2.27: Lossless failure: "`compliance-status-includes-inapplicable`: a check that does not apply is reported `inapplicable`, not passed" (moved to ['compliance-status-includes-inapplicable', 'if-compliance']): ['compliance-status-includes-inapplicable', 'if-compliance'] holds 57% of its content words; at least 80% needed
- L2.28: Lossless failure: "Every MUST rule was checked against the ingredient, with no exception: `if-applicability`, `if-frontmatter-complete`, `if-type-field`, `if-title-heading`, `if-section-order`, `component-recipe-sections-in-order`, `if-overview`, `if-behavioral-requirements`, `behavioral-requirements-keyword-levels`, `behavioral-requirements-one-style`, `if-appearance`, `if-states`, `if-accessibility`, `accessibility-role`, `accessibility-label`, `accessibility-state-announcements`, `if-test-vectors`, `if-edge-cases`, `if-configuration`, `accessibility-options-include-text-size`, `tmpl-feature-flags-table`, `analytics-event-names-fit-platform-limits`, `if-logging`, `if-platform-notes`, `if-reference-implementations`, `if-design-decisions`, `if-compliance`, `if-change-history`, `released-version-immutable`" (moved to ['if-frontmatter-complete', 'if-title-heading', 'a-complete-review-must-establish']): ['if-frontmatter-complete', 'if-title-heading', 'a-complete-review-must-establish'] holds 50% of its content words; at least 80% needed
- L2.29: Lossless failure: "Each finding names the section it is in and the rule it breaks." (moved to a-complete-review-must-establish): 'a-complete-review-must-establish' holds 17% of its content words; at least 80% needed
- L2.30: Lossless failure: "| Check | Tool | Limit |" (moved to ['section-structure-machine-checked', 'tmpl-analytics-events']): judged fail by independent judge (opus): The Check/Tool/Limit table is gone: the targets name tools but no limits per check. how-to-keep-the-rules carries some check-to-tool pairs and one limit (prefixItems once extracted); the rest of the Limit column is carried by none.
- L2.31: Lossless failure: "| Frontmatter comes first | Any front-matter reader (Jekyll and its kin) | It must be the first thing in the file, valid YAML between triple-dashed lines |" (moved to ['how-to-keep-the-rules', 'what-a-reviewer-looks-for']): ['how-to-keep-the-rules', 'what-a-reviewer-looks-for'] holds 21% of its content words; at least 80% needed
- L2.32: Lossless failure: "| Required frontmatter fields | JSON Schema `required` | Checks presence only; key order cannot be checked, since objects are unordered |" (moved to ['a-build-must-establish', 'if-frontmatter-complete']): ['a-build-must-establish', 'if-frontmatter-complete'] holds 38% of its content words; at least 80% needed
- L2.33: Lossless failure: "| `type: ingredient` | JSON Schema `const` | |" (moved to ['short-required-core-labelled-optional-rest', 'tmpl-accessibility-options']): judged fail by independent judge (opus): Neither target says `type: ingredient` can be checked with JSON Schema `const`, and no rule or part carries it (none).
- L2.34: Lossless failure: "| UI-only sections for UI ingredients | JSON Schema `if` / `then` / `else` | One schema applies the UI checks and skips them for infrastructure ingredients |" (moved to how-to-keep-the-rules): 'how-to-keep-the-rules' holds 38% of its content words; at least 80% needed
- L2.35: Lossless failure: "| Section order | JSON Schema `prefixItems` | Only once the sections are parsed into an ordered array |" (moved to ['how-to-keep-the-rules', 'section-structure-machine-checked']): ['how-to-keep-the-rules', 'section-structure-machine-checked'] holds 73% of its content words; at least 80% needed
- L2.36: Lossless failure: "| Heading list | markdownlint MD043 | Unspecified headings as wildcards: `*` zero or more, `+` one or more, `?` exactly one |" (moved to section-structure-machine-checked): 'section-structure-machine-checked' holds 46% of its content words; at least 80% needed
- L2.37: Lossless failure: "| Named optional sections, H1 equals the title | markdownlint custom rule, Vale `script` | Custom code |" (moved to ['how-to-keep-the-rules', 'rationale', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): how-to-keep-the-rules only has custom rules and Vale script counting or finding sections; checking named optional sections and that the H1 equals the title, and that this needs custom code, are carried by none.
- L2.38: Lossless failure: "| A required heading is present | Vale `occurrence` with `min` | |" (moved to section-structure-machine-checked): 'section-structure-machine-checked' holds 67% of its content words; at least 80% needed
- L2.39: Lossless failure: "| RFC 2119 keywords with no `## Behavioral Requirements` | A custom rule, as ReSpec does for a conformance section | |" (moved to ['a-build-must-establish', 'rationale']): ['a-build-must-establish', 'rationale'] holds 55% of its content words; at least 80% needed
- L2.40: Lossless failure: "| The document starts with an H1 | markdownlint MD041 | Does not compare the H1 with the front-matter `title` |" (moved to ['references', 'if-title-heading']): ['references', 'if-title-heading'] holds 36% of its content words; at least 80% needed
- L2.41: Lossless failure: "| One top-level heading | markdownlint MD025 | Treats a front-matter `title` as the H1, so by default flags the `# Title` after it |" (moved to ['a-build-must-establish', 'how-to-keep-the-rules']): ['a-build-must-establish', 'how-to-keep-the-rules'] holds 40% of its content words; at least 80% needed
- L2.42: Lossless failure: "A States table for a toggle that can be hovered and selected:" (moved to ['configuration-marks-required-and-defaults', 'states-include-hover-and-selected']): judged fail by independent judge (opus): The States example for a hoverable, selectable toggle is gone; tmpl-states-table defers states to the team setting and configuration-marks-required-and-defaults is unrelated. slots names hover and selected only as example values; none carries the example.
- L2.43: Lossless failure: "| State | Appearance change |" (moved to ['what-a-reviewer-looks-for', 'accessibility-state-announcements']): judged fail by independent judge (opus): The `| State | Appearance change |` table form is carried by no target and no rule or part (none).
- L2.44: Lossless failure: "| Default | Track grey, thumb left |" (moved to configuration-marks-required-and-defaults): 'configuration-marks-required-and-defaults' holds 20% of its content words; at least 80% needed
- L2.45: Lossless failure: "| Hover | Track one step darker |" (moved to slots): 'slots' holds 20% of its content words; at least 80% needed
- L2.46: Lossless failure: "| Pressed | Thumb grows 10% |" (moved to slots): 'slots' holds 25% of its content words; at least 80% needed
- L2.47: Lossless failure: "| Selected | Track accent color, thumb right |" (moved to ['tmpl-accessibility-options', 'slots']): ['tmpl-accessibility-options', 'slots'] holds 33% of its content words; at least 80% needed
- L2.48: Lossless failure: "| Disabled | 40% opacity, no hover or press |" (moved to ['slots', 'a-build-must-establish']): ['slots', 'a-build-must-establish'] holds 67% of its content words; at least 80% needed
- L2.49: Lossless failure: "| Focused | 2pt focus ring outside the track |" (moved to what-a-reviewer-looks-for): 'what-a-reviewer-looks-for' holds 33% of its content words; at least 80% needed
- L2.50: Lossless failure: "Conformance test vectors with all three outcomes for one requirement:" (moved to a-build-must-establish): a lead-in maps to the rules it introduced
- L2.51: Lossless failure: "| toggle-001 | must-announce-state | A screen reader focuses the toggle while it is on | "On" is announced: passed |" (moved to rationale): 'rationale' holds 25% of its content words; at least 80% needed
- L2.52: Lossless failure: "| toggle-002 | must-announce-state | The toggle announces nothing when focused | failed |" (moved to what-a-reviewer-looks-for): 'what-a-reviewer-looks-for' holds 18% of its content words; at least 80% needed
- L2.53: Lossless failure: "| toggle-003 | must-announce-state | The toggle is hidden from the accessibility tree by its container | inapplicable |" (moved to what-a-reviewer-looks-for): 'what-a-reviewer-looks-for' holds 18% of its content words; at least 80% needed
- L2.54: Lossless failure: "A Feature Flags section, in the template's table, each flag with its key and its default:" (moved to tmpl-feature-flags-table): judged fail by independent judge (opus): Rule tmpl-feature-flags-table keeps key and default per flag but not "in the template's table"; none carries the table.
- L2.55: Lossless failure: "| Flag Key | Default | Description |" (moved to tmpl-feature-flags-table): 'tmpl-feature-flags-table' holds 75% of its content words; at least 80% needed
- L2.56: Lossless failure: "| `{{app_prefix}}.component_name` | `true` | Enables this component |" (moved to ['slots', 'what-a-reviewer-looks-for']): ['slots', 'what-a-reviewer-looks-for'] holds 43% of its content words; at least 80% needed
- L2.57: Lossless failure: "**Storage**: None" (moved to a-build-must-establish): 'a-build-must-establish' holds 50% of its content words; at least 80% needed
- L2.58: Lossless failure: "**Retention**: None" (moved to a-build-must-establish): 'a-build-must-establish' holds 50% of its content words; at least 80% needed
- L2.59: Lossless failure: "**Encryption in transit**: Not applicable: nothing is transmitted" (moved to ['tmpl-privacy-fields', 'intro']): judged fail by independent judge (opus): Neither target mentions encryption in transit or marking it not applicable when nothing is transmitted. Rule privacy-states-encryption-in-transit carries the encryption field and examples carries "nothing leaves the device"; none carries the not-applicable statement.
- L2.60: Lossless failure: "| Event | Properties | When |" (moved to ['what-a-reviewer-looks-for', 'tmpl-appearance-properties', 'tmpl-analytics-events']): judged fail by independent judge (opus): The Event, Properties, When table form is carried by no target and no rule or part (none).
- L2.61: Lossless failure: "| `toggle_viewed` | `{}` | Component appears on screen |" (moved to if-section-order): 'if-section-order' holds 20% of its content words; at least 80% needed
- L2.62: Lossless failure: "| `toggle_changed` | `{ value: boolean }` | User changes the toggle |" (moved to ['a-build-must-establish', 'accessibility-role']): ['a-build-must-establish', 'accessibility-role'] holds 57% of its content words; at least 80% needed
- L2.63: Lossless failure: "**Decision**: The toggle animates its thumb over 150 ms." (moved to tmpl-design-decisions-approved): 'tmpl-design-decisions-approved' holds 14% of its content words; at least 80% needed
- L2.64: Lossless failure: "**Rationale**: Matches the platform switch." (moved to a-build-must-establish): 'a-build-must-establish' holds 25% of its content words; at least 80% needed
- L2.65: Lossless failure: "**Approved**: pending" (moved to tmpl-design-decisions-approved): 'tmpl-design-decisions-approved' holds 0% of its content words; at least 80% needed
- L2.66: Lossless failure: "An ingredient is a component spec laid out in one fixed order of named sections, from its frontmatter and title through Overview, Behavioral Requirements, Accessibility and Conformance Test Vectors to Compliance and Change History." (moved to ['a-build-must-establish', 'what-a-reviewer-looks-for']): ['a-build-must-establish', 'what-a-reviewer-looks-for'] holds 26% of its content words; at least 80% needed
- L2.67: Lossless failure: "Label each section required or optional; when a section you carry has nothing to say, say so in one line; and take target sizes, deep links and analytics event names from each platform's own guidelines, not from one default." (moved to ['intro', 'how-to-keep-the-rules']): judged fail by independent judge (opus): intro keeps the one-line "nothing to say" and the per-platform sources, but not "label each section required or optional". Carried by rule short-required-core-labelled-optional-rest and its a-build-must-establish line.
- L2.68: Lossless failure: "`if-section-order`, `short-required-core-labelled-optional-rest`: specification style guides and design-system templates fix an order of named sections so readers and tools can navigate them, but RFC 7322 only strongly recommends its order inside the body, the RFC series and the ACT Rules Format require only some of their sections and label the rest optional, and an experienced design-doc author warns that a template serves clarity, not the other way round." (moved to ['if-section-order', 'short-required-core-labelled-optional-rest', 'references']): ['if-section-order', 'short-required-core-labelled-optional-rest', 'references'] holds 38% of its content words; at least 80% needed
- L2.69: Lossless failure: "Labelling each section required or optional lets a reader find every optional one, as W3C asks of optional features; it is a SHOULD because the sources recommend it for their own formats rather than require it of every template." (moved to rationale): 'rationale' holds 40% of its content words; at least 80% needed
- L2.70: Lossless failure: "`present-section-uses-specified-heading`: PatternFly fixes each section's heading and level so information sits in consistently named sections; a renamed heading hides the section from readers and from heading checks." (moved to ['present-section-uses-specified-heading', 'a-build-must-establish']): ['present-section-uses-specified-heading', 'a-build-must-establish'] holds 37% of its content words; at least 80% needed
- L2.71: Lossless failure: "SHOULD, since only one design system's template states it." (moved to a-complete-review-must-establish): 'a-complete-review-must-establish' holds 11% of its content words; at least 80% needed
- L2.72: Lossless failure: "`inapplicable-section-stated-not-omitted`, `accessibility-not-applicable-stated`, `platform-notes-none-stated`, `privacy-states-none-collected`: IANA asks that a section with nothing to say be kept and say so, so that a later reader can tell a deliberate "none" from a section that was simply left out; Apple does the same for a platform with nothing extra and Google Play for an app that collects no data." (moved to ['inapplicable-section-stated-not-omitted', 'platform-notes-none-stated', 'a-build-must-establish']): ['inapplicable-section-stated-not-omitted', 'platform-notes-none-stated', 'a-build-must-establish'] holds 41% of its content words; at least 80% needed
- L2.73: Lossless failure: "They are SHOULD because GOV.UK and the RFC Editor drop such sections from what they publish, so the practice is one of drafting, not of every rendered form." (moved to ['how-to-keep-the-rules', 'rationale']): ['how-to-keep-the-rules', 'rationale'] holds 53% of its content words; at least 80% needed
- L2.74: Lossless failure: "`accessibility-not-applicable-stated`, `out-of-scope-cases-stated`: RFC 3552 requires its authors to say what is out of scope and why, so a reader knows the gap was a decision; SHOULD here, since that requirement is the IETF's for its security sections." (moved to ['inapplicable-section-stated-not-omitted', 'out-of-scope-cases-stated', 'a-build-must-establish']): ['inapplicable-section-stated-not-omitted', 'out-of-scope-cases-stated', 'a-build-must-establish'] holds 32% of its content words; at least 80% needed
- L2.75: Lossless failure: "`overview-states-when-to-use`, `overview-states-when-not-to-use`, `overview-states-why-to-use`: GOV.UK's template asks when to use a component and when not to, and PatternFly's asks how it is used, when and why, so a reader can choose the right component before reading its rules." (moved to ['overview-states-when-to-use', 'overview-states-when-not-to-use', 'how-to-keep-the-rules']): ['overview-states-when-to-use', 'overview-states-when-not-to-use', 'how-to-keep-the-rules'] holds 33% of its content words; at least 80% needed
- L2.76: Lossless failure: "Only the description is required by GOV.UK; the rest are prompts, hence SHOULD." (moved to short-required-core-labelled-optional-rest): 'short-required-core-labelled-optional-rest' holds 22% of its content words; at least 80% needed
- L2.77: Lossless failure: "SHOULD, since the Committee Note only recommends universal uniqueness." (moved to rationale): 'rationale' holds 25% of its content words; at least 80% needed
- L2.78: Lossless failure: "`appearance-contrast-in-all-states`: Fluent requires 4.5:1 text and 3:1 icon contrast in every interactive state, because a state change that drops contrast makes the control unreadable in that state." (moved to ['appearance-contrast-in-all-states', 'a-build-must-establish', 'rationale']): ['appearance-contrast-in-all-states', 'a-build-must-establish', 'rationale'] holds 73% of its content words; at least 80% needed
- L2.79: Lossless failure: "SHOULD, since it is one design system's requirement for its own buttons." (moved to references): 'references' holds 33% of its content words; at least 80% needed
- L2.80: Lossless failure: "`tmpl-states-table`, `states-include-hover-and-selected`: Apple requires a press state so a button does not feel unresponsive, and Flutter's and Material's state lists include hover and selected, and Fluent's includes selected; a row per state lets a builder style each one." (moved to ['tmpl-states-table', 'a-build-must-establish', 'references']): ['tmpl-states-table', 'a-build-must-establish', 'references'] holds 28% of its content words; at least 80% needed
- L2.81: Lossless failure: "SHOULD, because which states apply depends on the component." (moved to overview-states-when-to-use): 'overview-states-when-to-use' holds 33% of its content words; at least 80% needed
- L2.82: Lossless failure: "`accessibility-role-from-apg`: APG states the role for each pattern, so the role need not be invented; SHOULD, since a component may have no APG pattern or a platform name for the role." (moved to ['accessibility-role-from-apg', 'what-a-reviewer-looks-for']): ['accessibility-role-from-apg', 'what-a-reviewer-looks-for'] holds 63% of its content words; at least 80% needed
- L2.83: Lossless failure: "`accessibility-min-target-size`, `per-platform-target-sizes`, `tmpl-accessibility-min-tap-target`, `tmpl-platform-notes-platforms`: Apple asks for each platform's recommended minimum control size so controls are comfortable to tap and click; the platforms disagree on the value (Apple by platform, Android 48dp, Windows 40px, WCAG 24px at AA and 44px at AAA), so one value is wrong for most of them and each targeted platform needs its own entry." (moved to ['per-platform-target-sizes', 'if-platform-notes', 'a-build-must-establish']): ['per-platform-target-sizes', 'if-platform-notes', 'a-build-must-establish'] holds 59% of its content words; at least 80% needed
- L2.84: Lossless failure: "They are SHOULD because Apple and Android recommend rather than require their sizes." (moved to ['tmpl-deep-linking-patterns', 'tmpl-accessibility-min-tap-target', 'if-section-order']): judged fail by independent judge (opus): No target gives the reason for SHOULD (Apple and Android recommend rather than require sizes); rationale's "Each platform sets its own sizes" omits it. Carried by none.
- L2.85: Lossless failure: "`accessibility-keyboard-interaction`: APG's Button pattern documents keyboard interaction beside roles, states and properties, so a keyboard user's path is specified with the rest; SHOULD, since that is one APG page's layout." (moved to ['accessibility-keyboard-interaction', 'a-build-must-establish']): ['accessibility-keyboard-interaction', 'a-build-must-establish'] holds 42% of its content words; at least 80% needed
- L2.86: Lossless failure: "`test-vectors-table`, `tmpl-test-vector-id-format`, `test-vectors-map-to-requirements`: a test assertion carries a unique identifier and names the precise normative statement it tests (OASIS), and is derived from the requirements (W3C), so a failing vector points at its requirement in a bug report." (moved to ['test-vectors-table', 'tmpl-test-vector-id-format', 'a-build-must-establish']): ['test-vectors-table', 'tmpl-test-vector-id-format', 'a-build-must-establish'] holds 40% of its content words; at least 80% needed
- L2.87: Lossless failure: "SHOULD, since OASIS and W3C give these as recommendation and good practice." (moved to ['if-test-vectors', 'tmpl-appearance-properties']): ['if-test-vectors', 'tmpl-appearance-properties'] holds 62% of its content words; at least 80% needed
- L2.88: Lossless failure: "`test-vectors-cover-pass-fail-inapplicable`, `compliance-status-includes-inapplicable`: W3C's ACT and EARL outcome vocabularies include "inapplicable", so a check that cannot apply is not reported as a pass; SHOULD, since ACT requires the three outcomes only of its own rules." (moved to ['test-vectors-cover-pass-fail-inapplicable', 'compliance-status-includes-inapplicable', 'how-to-keep-the-rules']): ['test-vectors-cover-pass-fail-inapplicable', 'compliance-status-includes-inapplicable', 'how-to-keep-the-rules'] holds 57% of its content words; at least 80% needed
- L2.89: Lossless failure: "`assumptions-and-limitations-stated`: an ACT rule must list its known assumptions, limitations and exceptions, so an implementer knows where the rule stops; SHOULD here, since that requirement is ACT's for its own rules." (moved to ['assumptions-and-limitations-stated', 'section-structure-machine-checked']): ['assumptions-and-limitations-stated', 'section-structure-machine-checked'] holds 55% of its content words; at least 80% needed
- L2.90: Lossless failure: "`tmpl-deep-linking-patterns`, `deep-links-use-verified-https-links`: Apple strongly recommends universal links over custom URL schemes, which are a potential attack vector, and Android recommends App Links; both are recommendations, hence SHOULD." (moved to ['deep-links-use-verified-https-links', 'rationale']): judged fail by independent judge (opus): rule deep-links-use-verified-https-links and rationale keep Apple's recommendation and the attack vector, but lose "Android recommends App Links" (rationale says Android verifies them) and "both are recommendations, hence SHOULD". Carried by none.
- L2.91: Lossless failure: "`tmpl-localization-table`: Android asks that each string's context be described, because it is invaluable to the translator and gives a better translation; SHOULD, as Android's own advice." (moved to ['tmpl-localization-table', 'rationale']): ['tmpl-localization-table', 'rationale'] holds 61% of its content words; at least 80% needed
- L2.92: Lossless failure: "`tmpl-accessibility-options`: Apple asks apps to respond to Reduce Motion and Increase Contrast and not to convey information by color alone, and WCAG forbids color as the only means; the web reads the same settings through media features, so one table covers every platform." (moved to ['tmpl-accessibility-options', 'a-build-must-establish', 'rationale']): ['tmpl-accessibility-options', 'a-build-must-establish', 'rationale'] holds 53% of its content words; at least 80% needed
- L2.93: Lossless failure: "SHOULD, because which options apply depends on the component." (moved to tmpl-accessibility-options): 'tmpl-accessibility-options' holds 50% of its content words; at least 80% needed
- L2.94: Lossless failure: "`tmpl-analytics-events`, `analytics-event-names-fit-platform-limits`: the template's table is kept word for word for the owner, who decides whether its names should use dots or underscores; where events go to Firebase Analytics, which accepts only letters, digits and underscores, the MUST rule governs, so `tmpl-analytics-events` is a SHOULD such an ingredient departs from." (moved to ['analytics-event-names-fit-platform-limits', 'a-build-must-establish', 'what-a-reviewer-looks-for']): ['analytics-event-names-fit-platform-limits', 'a-build-must-establish', 'what-a-reviewer-looks-for'] holds 41% of its content words; at least 80% needed
- L2.95: Lossless failure: "`tmpl-privacy-fields`, `privacy-states-encryption-in-transit`: Apple counts data as collected only when it leaves the device and is kept longer than the request needs, and Google Play defines ephemeral processing and asks whether data is encrypted in transit, so these fields answer the stores' privacy questions." (moved to ['tmpl-privacy-fields', 'privacy-states-encryption-in-transit', 'rationale']): ['tmpl-privacy-fields', 'privacy-states-encryption-in-transit', 'rationale'] holds 63% of its content words; at least 80% needed
- L2.96: Lossless failure: "SHOULD, since `## Privacy` is itself optional in `if-section-order`." (moved to ['if-section-order', 'security-and-privacy-considerations-stated']): ['if-section-order', 'security-and-privacy-considerations-stated'] holds 60% of its content words; at least 80% needed
- L2.97: Lossless failure: "`tmpl-logging-subsystem-category`: Apple defines subsystem and category so that each message carries the context of its functional area; SHOULD, since both are optional on Apple's Logger and other platforms name them differently." (moved to ['tmpl-logging-subsystem-category', 'a-build-must-establish']): ['tmpl-logging-subsystem-category', 'a-build-must-establish'] holds 48% of its content words; at least 80% needed
- L2.98: Lossless failure: "`tmpl-design-decisions-approved`: a decision record carries its status, proposed until the stakeholders agree and accepted after (Nygard), so a reader can tell an agreed decision from a proposal." (moved to ['tmpl-design-decisions-approved', 'how-to-keep-the-rules', 'if-section-order']): the matched clause drops the word(s) 'after' (in 'proposed until its stakeholders agree')
- L2.99: Lossless failure: "SHOULD, since the source is one practitioner's practice." (moved to ['if-test-vectors', 'how-to-keep-the-rules']): ['if-test-vectors', 'how-to-keep-the-rules'] holds 57% of its content words; at least 80% needed
- L2.100: Lossless failure: "SHOULD, since a link by rdid still resolves." (moved to deep-links-use-verified-https-links): 'deep-links-use-verified-https-links' holds 33% of its content words; at least 80% needed
- L2.101: Lossless failure: "`change-history-iso-dates`: Keep a Changelog recommends ISO 8601 dates, an international standard, so every reader reads a date the same way." (moved to ['change-history-iso-dates', 'how-to-keep-the-rules', 'rationale']): ['change-history-iso-dates', 'how-to-keep-the-rules', 'rationale'] holds 50% of its content words; at least 80% needed
- L2.102: Lossless failure: "SHOULD, as Keep a Changelog's own recommendation." (moved to ['references', 'if-title-heading', 'if-test-vectors']): judged fail by independent judge (opus): The reason for SHOULD (Keep a Changelog's own recommendation) is in no target; rationale names Keep a Changelog for ISO dates without the level reason. Carried by none.
- L2.103: Lossless failure: "`section-structure-machine-checked`: a structural check a tool can decide (headings, required fields, order) need not be left to a reader; MD043's wildcards `*`, `+` and `?` stand for unspecified headings; a custom rule can name an optional section." (moved to ['section-structure-machine-checked', 'how-to-keep-the-rules', 'a-build-must-establish']): ['section-structure-machine-checked', 'how-to-keep-the-rules', 'a-build-must-establish'] holds 61% of its content words; at least 80% needed
- L2.104: Lossless failure: "`released-version-immutable`: Semantic Versioning forbids changing a released version, so every reader of a version sees the same text." (moved to ['released-version-immutable', 'rationale', 'if-title-heading']): judged fail by independent judge (opus): Rule released-version-immutable and rationale keep that Semantic Versioning forbids changing a released version, but drop "so every reader of a version sees the same text". Carried by none.
- L2.105: Lossless failure: "[RFC 3552: Guidelines for Writing RFC Text on Security Considerations](https://www.rfc-editor.org/rfc/rfc3552) (IETF)" (moved to ['references', 'a-build-must-establish']): ['references', 'a-build-must-establish'] holds 75% of its content words; at least 80% needed
- L2.106: Lossless failure: "[Evaluation and Report Language (EARL) 1.0 Schema](https://www.w3.org/TR/EARL10-Schema/) (W3C)" (moved to references): 'references' holds 47% of its content words; at least 80% needed
- L2.107: Lossless failure: "[Test Assertions Guidelines Version 1.0 (Committee Note 02)](http://docs.oasis-open.org/tag/guidelines/v1.0/cn02/guidelines-v1.0-cn02.html) (OASIS)" (moved to ['a-build-must-establish', 'rationale', 'references']): ['a-build-must-establish', 'rationale', 'references'] holds 36% of its content words; at least 80% needed
- L2.108: Lossless failure: "[RFC 9562: Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562) (IETF)" (moved to ['references', 'a-build-must-establish']): ['references', 'a-build-must-establish'] holds 57% of its content words; at least 80% needed
- L2.109: Lossless failure: "[MD025 - Multiple top-level headings in the same document](https://github.com/DavidAnson/markdownlint/blob/main/doc/md025.md) (markdownlint (GitHub))" (moved to ['references', 'a-build-must-establish']): ['references', 'a-build-must-establish'] holds 68% of its content words; at least 80% needed
- L2.110: Lossless failure: "[MD041 - First line in a file should be a top-level heading](https://github.com/DavidAnson/markdownlint/blob/main/doc/md041.md) (markdownlint (GitHub))" (moved to ['references', 'a-build-must-establish']): ['references', 'a-build-must-establish'] holds 60% of its content words; at least 80% needed
- L2.111: Lossless failure: "[JSON Schema Validation: A Vocabulary for Structural Validation of JSON (draft 2020-12)](https://json-schema.org/draft/2020-12/json-schema-validation) (JSON Schema)" (moved to references): 'references' holds 50% of its content words; at least 80% needed
- L2.112: Lossless failure: "[JSON Schema: A Media Type for Describing JSON Documents (draft 2020-12)](https://json-schema.org/draft/2020-12/json-schema-core) (JSON Schema)" (moved to references): 'references' holds 50% of its content words; at least 80% needed
- L2.113: Lossless failure: "[Front Matter](https://jekyllrb.com/docs/front-matter/) (jekyllrb.com)" (moved to references): 'references' holds 40% of its content words; at least 80% needed
- L2.114: Lossless failure: "[Flag Evaluation API (OpenFeature specification)](https://github.com/open-feature/spec/blob/main/specification/sections/01-flag-evaluation.md) (open-feature/spec (GitHub))" (moved to ['references', 'a-build-must-establish']): ['references', 'a-build-must-establish'] holds 43% of its content words; at least 80% needed
- L2.115: Lossless failure: "[PatternFly design guidelines (content design writing guide)](https://github.com/patternfly/patternfly-org/blob/main/packages/documentation-site/patternfly-docs/content/content-design/writing-guides/patternfly-design-guidelines.md) (patternfly-org (GitHub))" (moved to references): 'references' holds 44% of its content words; at least 80% needed
- L2.116: Lossless failure: "[Component documentation template](https://docs.publishing.service.gov.uk/repos/govuk-design-guide/components/*component-documentation-template.html) (GOV.UK Developer Documentation)" (moved to references): 'references' holds 45% of its content words; at least 80% needed
- L2.117: Lossless failure: "[Checkbox (Material Components for Android documentation)](https://github.com/material-components/material-components-android/blob/master/docs/components/Checkbox.md) (material-components-android (GitHub))" (moved to ['references', 'tmpl-accessibility-min-tap-target', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The Material Components Checkbox reference is in no target; references does not list it. Carried by none.
- L2.118: Lossless failure: "[WidgetState enum](https://api.flutter.dev/flutter/widgets/WidgetState.html) (Flutter API documentation)" (moved to references): 'references' holds 31% of its content words; at least 80% needed
- L2.119: Lossless failure: "[Typography - Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/typography) (Apple Developer)" (moved to references): judged fail by independent judge (opus): The Typography HIG reference is not in references. Carried by none.
- L2.120: Lossless failure: "[Logger](https://developer.apple.com/documentation/os/logger) (Apple Developer Documentation)" (moved to references): judged fail by independent judge (opus): The Logger API reference is replaced by Apple's "Generating log messages from your code" page; the Logger page itself is carried by none.
- L2.121: Lossless failure: "[FirebaseAnalytics.Event](https://firebase.google.com/docs/reference/android/com/google/firebase/analytics/FirebaseAnalytics.Event) (Firebase)" (moved to references): judged fail by independent judge (opus): The FirebaseAnalytics.Event reference is replaced by the FirebaseAnalytics class page in references; the Event page is carried by none.
- L2.122: Lossless failure: "[Media Queries Level 5](https://www.w3.org/TR/mediaqueries-5/) (W3C)" (moved to ['references', 'a-build-must-establish']): ['references', 'a-build-must-establish'] holds 67% of its content words; at least 80% needed
- L2.123: Lossless failure: "[Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) (industrialempathy.com)" (moved to references): 'references' holds 54% of its content words; at least 80% needed
- L2.124: Lossless failure: "**short-required-core-labelled-optional-rest**: The ingredient format SHOULD label every section either required or optional, so that every optional section can be found: the required sections are those `if-section-order` does not mark "(MAY omit)" or "(MAY: …)" (`## Appearance` and `## States` by UI ingredients only, per `if-appearance` and `if-states`), and the optional sections are those it marks. (claims: rfc-some-sections-required, rfc3552-security-section-required, rfc-security-considerations-required, act-required-items, act-optional-items, w3c-qa-label-optional-features)" (moved to ['short-required-core-labelled-optional-rest', 'if-section-order', 'a-build-must-establish']): ['short-required-core-labelled-optional-rest', 'if-section-order', 'a-build-must-establish'] holds 66% of its content words; at least 80% needed
- L2.125: Lossless failure: "**present-section-uses-specified-heading**: A section that is present SHOULD use its specified heading and heading level. (claim: patternfly-template-omit-but-fixed-headings)" (moved to ['present-section-uses-specified-heading', 'how-to-keep-the-rules']): ['present-section-uses-specified-heading', 'how-to-keep-the-rules'] holds 47% of its content words; at least 80% needed
- L2.126: Lossless failure: "**inapplicable-section-stated-not-omitted**: A section an ingredient carries that has nothing to say for it SHOULD say so in one line, as Apple's "No additional considerations for tvOS." does, rather than stand empty, so that a reader can tell a deliberate 'none' from an omission." (moved to ['inapplicable-section-stated-not-omitted', 'how-to-keep-the-rules', 'a-build-must-establish']): ['inapplicable-section-stated-not-omitted', 'how-to-keep-the-rules', 'a-build-must-establish'] holds 57% of its content words; at least 80% needed
- L2.127: Lossless failure: "This holds for the source, even where a published or rendered form drops the empty section, as the RFC Editor does at publication and GOV.UK's template does on its website. (claims: rfc-empty-iana-section-kept, rfc-editor-removes-empty-iana, govuk-template-empty-fields-hidden, rfc-no-actions-statement, w3c-qa-label-optional-features, apple-platform-considerations-none, play-form-even-if-no-data)" (moved to ['rationale', 'inapplicable-section-stated-not-omitted', 'a-build-must-establish']): ['rationale', 'inapplicable-section-stated-not-omitted', 'a-build-must-establish'] holds 67% of its content words; at least 80% needed
- L2.128: Lossless failure: "**informative-sections-labelled**: A section that states no requirements MAY be marked non-normative, with the line "This section is non-normative." (claim: respec-informative-marking)" (moved to ['informative-sections-labelled', 'a-build-must-establish', 'requirement-keywords-without-section-flagged']): judged fail by independent judge (opus): Rule informative-sections-labelled keeps the MAY marking but drops the exact line "This section is non-normative." and its condition (a section stating no requirements); none carries the line.
- L2.129: Lossless failure: "**section-structure-machine-checked**: An ingredient's structure MAY be checked by a tool rather than by a reader: its headings against a fixed list (markdownlint's MD043, whose wildcards `*`, `+` and `?` stand for unspecified headings), a required heading's absence (Vale's occurrence check), a missing required section or a section with no heading (as ReSpec lints a specification), and named optional sections by a custom rule (markdownlint custom rules, Vale's script check); its frontmatter fields with JSON Schema's `required`, and its section order with `prefixItems` once the sections are parsed into an ordered array, since a schema cannot check the order of an object's keys. (claims: md043-enforces-heading-structure, md043-wildcards-only, markdownlint-custom-rules, vale-occurrence-min-flags-absence, vale-script-arbitrary-rules, respec-privsec-lint, respec-headingless-lint, json-schema-required-properties, json-schema-prefixitems-positional, json-schema-objects-unordered)" (moved to ['section-structure-machine-checked', 'how-to-keep-the-rules', 'a-complete-review-must-establish']): ['section-structure-machine-checked', 'how-to-keep-the-rules', 'a-complete-review-must-establish'] holds 74% of its content words; at least 80% needed
- L2.130: Lossless failure: "**requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no `## Behavioral Requirements` section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing. (claim: respec-conformance-lint)" (moved to ['requirement-keywords-without-section-flagged', 'a-build-must-establish', 'rationale']): ['requirement-keywords-without-section-flagged', 'a-build-must-establish', 'rationale'] holds 78% of its content words; at least 80% needed
- L2.131: Lossless failure: "**if-overview**: The ingredient MUST have a `## Overview` section with a brief description of what the component is." (moved to ['if-overview', 'if-section-order']): ['if-overview', 'if-section-order'] holds 75% of its content words; at least 80% needed
- L2.132: Lossless failure: "**overview-states-why-to-use**: The `## Overview` SHOULD say why the component should be used. (claim: patternfly-usage-when-to-use)" (moved to ['a-complete-review-must-establish', 'overview-states-when-to-use', 'tmpl-states-table']): judged fail by independent judge (opus): None of the targets says the Overview gives why to use the component (a-complete-review-must-establish only lists the name). Carried by rule overview-states-why-to-use and its a-build-must-establish line.
- L2.133: Lossless failure: "**behavioral-requirements-keyword-levels**: Each requirement in `## Behavioral Requirements` MUST carry an RFC 2119 keyword that indicates whether it is mandatory (MUST), recommended (SHOULD) or optional (MAY). (claim: w3c-qa-indicate-levels)" (moved to ['behavioral-requirements-keyword-levels', 'tmpl-test-vector-id-format', 'privacy-states-encryption-in-transit']): the matched clause drops the number(s) 2119 (in 'Each behavioral requirement MUST state its level') | its MAY (in 'Each behavioral requirement MUST state its level')
- L2.134: Lossless failure: "**behavioral-requirements-one-style**: Every requirement in `## Behavioral Requirements` MUST be written in one consistent style that tells it apart from the section's other text. (claim: w3c-qa-consistent-requirement-style)" (moved to ['behavioral-requirements-one-style', 'a-build-must-establish', 'short-required-core-labelled-optional-rest']): judged fail by independent judge (opus): Rule behavioral-requirements-one-style keeps one style at MUST but drops "tells it apart from the section's other text". Partly carried, at SHOULD only, by rule normative-and-informative-distinguished.
- L2.135: Lossless failure: "**appearance-contrast-in-all-states**: The colors an `## Appearance` section gives SHOULD keep text at 4.5:1 and icons at 3:1 contrast against their background in every interactive state. (claim: fluent-contrast-in-all-states)" (moved to ['appearance-contrast-in-all-states', 'rationale', 'accessibility-role-from-apg']): judged fail by independent judge (opus): Rule appearance-contrast-in-all-states keeps the ratios in every interactive state, but rule disabled-state-exempt-from-contrast lets the disabled state fall below, weakening it; none restores it.
- L2.136: Lossless failure: "**states-include-hover-and-selected**: A component that can be hovered or selected SHOULD have Hover and Selected rows in its `## States` table. (claims: flutter-interactive-states, flutter-hover-state, flutter-selected-state, material-states-list, fluent-rest-selected-states)" (moved to ['tmpl-states-table', 'a-build-must-establish', 'slots']): ['tmpl-states-table', 'a-build-must-establish', 'slots'] holds 67% of its content words; at least 80% needed
- L2.137: Lossless failure: "**accessibility-role**: The `## Accessibility` section MUST give the component's role or trait (for example, button, heading, text field), the role assistive technologies determine programmatically." (moved to ['accessibility-role', 'what-a-reviewer-looks-for']): ['accessibility-role', 'what-a-reviewer-looks-for'] holds 50% of its content words; at least 80% needed
- L2.138: Lossless failure: "**Applies when:** UI ingredients; an infrastructure ingredient follows `accessibility-not-applicable-stated`. (claim: wcag-name-role-value)" (moved to ['inapplicable-section-stated-not-omitted', 'if-accessibility', 'accessibility-role']): ['inapplicable-section-stated-not-omitted', 'if-accessibility', 'accessibility-role'] holds 58% of its content words; at least 80% needed
- L2.139: Lossless failure: "**accessibility-state-announcements**: The `## Accessibility` section MUST state how each change to the component's states (for example, loading, disabled) is notified to assistive technologies." (moved to ['accessibility-state-announcements', 'a-complete-review-must-establish']): ['accessibility-state-announcements', 'a-complete-review-must-establish'] holds 58% of its content words; at least 80% needed
- L2.140: Lossless failure: "**accessibility-not-applicable-stated**: An infrastructure ingredient's `## Accessibility` section SHOULD say that accessibility is out of scope for it, and why, rather than stand empty. (claims: rfc3552-out-of-scope-stated, rfc-empty-iana-section-kept)" (moved to ['inapplicable-section-stated-not-omitted', 'a-build-must-establish']): ['inapplicable-section-stated-not-omitted', 'a-build-must-establish'] holds 43% of its content words; at least 80% needed
- L2.141: Lossless failure: "**per-platform-target-sizes**: The minimum target size the `## Accessibility` section gives SHOULD be stated for each platform from that platform's own guidelines, not as one value: Apple's per-platform control sizes (default and minimum: iOS and iPadOS 44x44 pt and 28x28 pt; macOS 28 and 20; tvOS 66 and 56; visionOS 60 and 28; watchOS 44 and 28), with a button's hit region at least 44x44 pt (60x60 pt in visionOS); Android's 48x48 dp, 8 dp apart; Windows' 7.5 mm square (40x40 pixels at 135 PPI and 1.0x scale); and on the web WCAG 2.2's 24 by 24 CSS pixels at Level AA, 44 by 44 at Level AAA. (claims: apple-strive-min-control-size, apple-min-control-size-per-platform, apple-button-hit-region-44, android-touch-target-48dp, android-touch-target-spacing, windows-touch-target-40, wcag-target-size-minimum-24, wcag-target-size-enhanced-44)" (moved to ['per-platform-target-sizes', 'how-to-keep-the-rules', 'a-build-must-establish']): ['per-platform-target-sizes', 'how-to-keep-the-rules', 'a-build-must-establish'] holds 61% of its content words; at least 80% needed
- L2.142: Lossless failure: "**test-vectors-table**: The `## Conformance Test Vectors` SHOULD be a table of `| ID | Requirements | Input | Expected |`: each vector's identifier, the requirements it tests, its input and its expected outcome. (claims: oasis-ta-identifier, oasis-ta-normative-source, act-examples-pass-fail-inapplicable)" (moved to ['test-vectors-table', 'a-build-must-establish']): ['test-vectors-table', 'a-build-must-establish'] holds 47% of its content words; at least 80% needed
- L2.143: Lossless failure: "**test-vectors-map-to-requirements**: Each test vector SHOULD name, in its Requirements column, the named requirements of `## Behavioral Requirements` it tests (the template's `do-something`). (claims: oasis-ta-normative-source, w3c-qa-test-assertions)" (moved to ['test-vectors-map-to-requirements', 'rationale', 'a-build-must-establish']): ['test-vectors-map-to-requirements', 'rationale', 'a-build-must-establish'] holds 67% of its content words; at least 80% needed
- L2.144: Lossless failure: "**test-vectors-cover-pass-fail-inapplicable**: The `## Conformance Test Vectors` section SHOULD give each requirement vectors whose expected outcome is passed, failed and inapplicable. (claims: act-examples-pass-fail-inapplicable, act-outcome-types)" (moved to ['test-vectors-cover-pass-fail-inapplicable', 'rationale']): judged fail by independent judge (opus): Rule test-vectors-cover-pass-fail-inapplicable asks for the three outcomes across the vectors, not for each requirement; carried by none.
- L2.145: Lossless failure: "**assumptions-and-limitations-stated**: The `## Edge Cases` section SHOULD also list the ingredient's known assumptions, limitations and exceptions. (claim: act-assumptions-listed)" (moved to ['assumptions-and-limitations-stated', 'short-required-core-labelled-optional-rest', 'if-edge-cases']): judged fail by independent judge (opus): Rule assumptions-and-limitations-stated drops the Edge Cases placement and turns "exceptions" into "known issues"; carried by none.
- L2.146: Lossless failure: "**out-of-scope-cases-stated**: The `## Edge Cases` section SHOULD say which cases are out of scope, and why. (claim: rfc3552-out-of-scope-stated)" (moved to ['out-of-scope-cases-stated', 'if-edge-cases']): judged fail by independent judge (opus): Rule out-of-scope-cases-stated drops "and why" and the Edge Cases placement; carried by none.
- L2.147: Lossless failure: "**tmpl-localization-table**: A `## Localization` section SHOULD list each string in a table of `| String Key | Default (en) | Context |`, its Context describing where the string is used, for the translator. (claim: android-string-context)" (moved to ['tmpl-localization-table', 'tmpl-platform-notes-platforms']): judged fail by independent judge (opus): Rule tmpl-localization-table keeps key, default English text and context for the translator but drops the required `| String Key | Default (en) | Context |` table; carried by none.
- L2.148: Lossless failure: "**tmpl-accessibility-options**: An `## Accessibility Options` section SHOULD document which accessibility display options the component responds to, in a table of `| Option | Behavior |` with rows for Reduce Motion (fewer automatic and repetitive animations, and motion triggered by interaction can be disabled unless it is essential), Increase Contrast (a higher-contrast color scheme), Differentiate Without Color (information conveyed by more than color alone) and, on Apple platforms that offer it, Dynamic Type (text the person resizes); on the web, Reduce Motion and Increase Contrast are read with the `prefers-reduced-motion` and `prefers-contrast` media features. (claims: apple-reduce-motion, apple-increase-contrast, apple-more-than-color, wcag-use-of-color, apple-dynamic-type, mq5-prefers-reduced-motion, mq5-prefers-contrast, wcag-animation-from-interactions)" (moved to ['tmpl-accessibility-options', 'a-build-must-establish', 'references']): ['tmpl-accessibility-options', 'a-build-must-establish', 'references'] holds 65% of its content words; at least 80% needed
- L2.149: Lossless failure: "**analytics-event-names-fit-platform-limits**: Where an ingredient's analytics events are sent to Firebase Analytics, each event name MUST hold only letters, digits and underscores, start with a letter and run to at most 40 characters. (claim: firebase-event-name-charset)" (moved to ['analytics-event-names-fit-platform-limits', 'a-build-must-establish', 'if-frontmatter-complete']): the matched clause drops its MUST; the word(s) 'only' (in 'An Analytics section SHOULD name each event in letters') | the word(s) 'at most' (in 'and run 1 to 40 characters where sent to Firebase')
- L2.150: Lossless failure: "**tmpl-privacy-fields**: A `## Privacy` section SHOULD state **Data collected** (None, or what is collected), **Storage** (where and how data is stored), **Transmission** (whether data leaves the device) and **Retention** (how long data is kept), so that a reader can tell whether data is collected: sent off the device and kept longer than servicing the request in real time needs, rather than processed ephemerally, in memory only. (claims: apple-collect-definition, play-ephemeral-processing)" (moved to ['tmpl-privacy-fields', 'a-build-must-establish', 'how-to-keep-the-rules']): ['tmpl-privacy-fields', 'a-build-must-establish', 'how-to-keep-the-rules'] holds 74% of its content words; at least 80% needed
- L2.151: Lossless failure: "**privacy-states-none-collected**: The `## Privacy` section of an ingredient that collects no data SHOULD say that no data is collected. (claim: play-form-even-if-no-data)" (moved to ['privacy-states-none-collected', 'inapplicable-section-stated-not-omitted', 'tmpl-test-vector-id-format']): the matched clause drops its negation (in 'An ingredient that collects no data SHOULD say so in its Privacy section.')
- L2.152: Lossless failure: "**privacy-states-encryption-in-transit**: A `## Privacy` section SHOULD also say whether data that leaves the device is encrypted in transit. (claim: play-encryption-in-transit)" (moved to ['privacy-states-encryption-in-transit', 'tmpl-privacy-fields']): judged fail by independent judge (opus): Rule privacy-states-encryption-in-transit narrows "data that leaves the device" to "collected data"; carried by none.
- L2.153: Lossless failure: "**tmpl-logging-subsystem-category**: Where the `## Logging` section names a subsystem and a category (both optional on Apple's Logger), they SHOULD carry Apple's meaning: the subsystem a large functional area of the app, the category a specific area within it (the template's `{{bundle_id}}` and `ComponentName`). (claims: apple-logger-subsystem-category, apple-logger-optional)" (moved to ['tmpl-logging-subsystem-category', 'rationale', 'a-build-must-establish']): ['tmpl-logging-subsystem-category', 'rationale', 'a-build-must-establish'] holds 62% of its content words; at least 80% needed
- L2.154: Lossless failure: "**tmpl-platform-notes-platforms**: `## Platform Notes` SHOULD carry an entry for each platform the ingredient targets among those the template lists (SwiftUI, Compose, React/Web, AppKit / UIKit, WinUI 3), since each platform's own guidelines differ (Apple, Android and Windows each set their own control and touch-target sizes). (claims: apple-strive-min-control-size, apple-min-control-size-per-platform, android-touch-target-48dp, windows-touch-target-40)" (moved to ['if-platform-notes', 'a-build-must-establish', 'how-to-keep-the-rules']): ['if-platform-notes', 'a-build-must-establish', 'how-to-keep-the-rules'] holds 62% of its content words; at least 80% needed
- L2.155: Lossless failure: "**tmpl-design-decisions-approved**: Each decision in `## Design Decisions` SHOULD carry its status: pending (proposed) until its stakeholders agree, then yes (accepted). (claim: nygard-adr-status)" (moved to tmpl-design-decisions-approved): judged fail by independent judge (opus): Rule tmpl-design-decisions-approved keeps the status meaning (proposed, then accepted) but drops the status values `pending` and `yes`; carried by none.
- L2.156: Lossless failure: "**compliance-status-includes-inapplicable**: The `## Compliance` status values SHOULD include `inapplicable`, for a check that does not apply to the ingredient, beside `passed` and `failed`. (claims: earl-outcome-values, act-outcome-types)" (moved to ['compliance-status-includes-inapplicable', 'a-build-must-establish', 'if-appearance']): ['compliance-status-includes-inapplicable', 'a-build-must-establish', 'if-appearance'] holds 54% of its content words; at least 80% needed
- L2.157: Lossless failure: "**released-version-immutable**: Once a version of an ingredient is released, its contents MUST NOT be modified; any modification MUST be released as a new version. (claim: semver-released-immutable)" (moved to ['released-version-immutable', 'if-frontmatter-complete']): the matched clause drops the number(s) 1x (in 'a change is released as a new version.') | its MUST (in 'a change is released as a new version.')
- L2.158: Lossless failure: "Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no user data is collected or shared (Google Play's Data safety form)." (moved to ['a-build-must-establish', 'how-to-keep-the-rules']): ['a-build-must-establish', 'how-to-keep-the-rules'] holds 39% of its content words; at least 80% needed
- L2.159: Lossless failure: "Name every targeted platform in `## Platform Notes`, and give the line to a platform with nothing extra, so a reader sees it was considered." (moved to ['intro', 'how-to-keep-the-rules']): judged fail by independent judge (opus): how-to-keep-the-rules keeps the one line for a platform with nothing to add, but no target asks that every targeted platform be named. Carried by rule if-platform-notes (and platform-notes-none-stated) and their a-build-must-establish lines.
- L2.160: Lossless failure: "For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it and why, for example "Not applicable: this ingredient has no user interface; it is a background sync service."" (moved to a-build-must-establish): 'a-build-must-establish' holds 33% of its content words; at least 80% needed
- L2.161: Lossless failure: "A line is not a heading with nothing under it: an empty section reads as an omission." (moved to how-to-keep-the-rules): 'how-to-keep-the-rules' holds 78% of its content words; at least 80% needed
- L2.162: Lossless failure: "Frontmatter first, complete, `type: ingredient`, and the H1 equal to the `title`." (moved to a-build-must-establish): 'a-build-must-establish' holds 12% of its content words; at least 80% needed
- L2.163: Lossless failure: "Sections in the prescribed order, each present one under its specified heading and level, and none left empty without a one-line "none"." (moved to a-build-must-establish): 'a-build-must-establish' holds 18% of its content words; at least 80% needed
- L2.164: Lossless failure: "Accessibility that gives role, label, how state changes are announced, keyboard interaction and a target size per platform, not one value; and, for an infrastructure ingredient, why accessibility is out of scope." (moved to a-build-must-establish): 'a-build-must-establish' holds 13% of its content words; at least 80% needed
- L2.165: Lossless failure: "States that include every state the component takes, hover and selected among them where they apply, with contrast holding in each." (moved to ['a-build-must-establish', 'slots', 'what-a-reviewer-looks-for']): ['a-build-must-establish', 'slots', 'what-a-reviewer-looks-for'] holds 50% of its content words; at least 80% needed
- L2.166: Lossless failure: "An ingredient that shows text carrying `## Accessibility Options` with its 200 percent text resizing." (moved to accessibility-options-include-text-size): judged fail by independent judge (opus): Rule accessibility-options-include-text-size keeps 200 percent but allows only 140 percent on watchOS, weakening it there; carried by none.
- L2.167: Lossless failure: "Edge cases that list assumptions, limitations and exceptions, and what is out of scope and why." (moved to a-build-must-establish): 'a-build-must-establish' holds 22% of its content words; at least 80% needed
- L2.168: Lossless failure: "Platform specifics taken from the platform: verified https deep links, Firebase-valid event names, Apple's meaning for subsystem and category, an entry per targeted platform." (moved to a-build-must-establish): 'a-build-must-establish' holds 29% of its content words; at least 80% needed
- L2.169: Lossless failure: "Privacy that says what is collected, kept, transmitted and encrypted, even when the answer is none." (moved to a-build-must-establish): 'a-build-must-establish' holds 20% of its content words; at least 80% needed
- L2.170: Lossless failure: "Design decisions that carry their status; compliance rows linked by UUID, with `inapplicable` for a check that does not apply." (moved to a-build-must-establish): 'a-build-must-establish' holds 25% of its content words; at least 80% needed
- L2.171: Lossless failure: "A Change History row per version with ISO 8601 dates, and no released version edited in place." (moved to ['what-a-reviewer-looks-for', 'a-complete-review-must-establish']): ['what-a-reviewer-looks-for', 'a-complete-review-must-establish'] holds 69% of its content words; at least 80% needed

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: **IF-R3-1** `rationale.md`, the "Verified links" bullet (changed by diff-3): "Android recommends App Links, verified against the app's own website; both are recommendations, hence SHOULD" is a factual error against `android-app-links-verified`, which says only that App Links are deep links verified against the app's website. No claim says Android recommends them. This brings back the wording IF-R1-4 removed in round 1. It is the only instance. Fix: "Apple strongly recommends universal links over custom URL schemes, which are a potential attack vector, and Android verifies App Links against the app's own website; SHOULD, as Apple's recommendation." Restating the old L2.90 sentence is not the fix. Dispute L2.90 instead.
- R3.2: **IF-R3-2** A rule stands below the strength its cited claims support. Each of these cites only claims that say "must" or "requires", yet stands at SHOULD. The brief sets a rule at the strength of its weakest cited claim, and none of these claims is refuted. Every instance:
    - `appearance-contrast-in-all-states`: `fluent-contrast-all-states` says "must pass", `wcag-contrast-text` and `wcag-contrast-non-text` say must (AA), and `carbon-text-contrast-except-disabled` says "requires". The rationale ("Contrast in every state") gives no reason for SHOULD.
    - `out-of-scope-cases-stated`: `qa-define-scope` says "must define its scope". `if-overview` cites the same claim at MUST. The rationale's SHOULD reason rests on RFC 3552, which has no claim.
    - `test-vectors-cover-pass-fail-inapplicable`: `act-examples-outcomes` says "must have one or more examples for passed, failed, and inapplicable".
    - `tmpl-test-vector-id-format`: `act-required-items` says "must consist of … Rule Identifier". `if-overview` cites the same claim at MUST. The SHOULD reason in "Tests from requirements" rests on OASIS, which has no claim.
    - `if-compliance`: its only claim is `act-examples-outcomes` (must).
    - `compliance-status-includes-inapplicable`: its only claim is `act-examples-outcomes` (must). The rationale discounts it because "ACT requires the three outcomes only of its own rules", but `if-overview` gets no such discount for `act-required-items` and `qa-define-scope`.
    Fix: raise each rule to MUST. Otherwise, cite a researched claim that sets it at SHOULD, or dispute the rule in disputes.md with the brief's reason.
- R3.3: **IF-R3-3** `rationale.md`, bullets rewritten by diff-3: the rationale credits sources that have no claim in `research/research.json`, so the reasons they give are not backed by the research. The cookr lint's LLM pass raises the same point (`cite-the-claim-not-the-document`). Every instance:
    - "A short required core": "an experienced design-doc author warns that a template serves clarity" (Design Docs at Google; no claim).
    - "Fixed headings": "PatternFly fixes each section's heading and level" (no PatternFly claim).
    - "Say nothing in one line": "Google Play for an app that collects no data" (`play-encryption-in-transit` covers only encryption in transit).
    - "Gaps as decisions": "RFC 3552 requires its authors to say what is out of scope and why" (no RFC 3552 claim; disputes.md, L2.12, concedes this).
    - "Choosing the component": "PatternFly's asks how it is used, when and why" (no PatternFly claim).
    - "A row per state": "Flutter's and Material's state lists include hover and selected" (no Flutter or Material state claim).
    - "Tests from requirements": "(OASIS)" and "OASIS and W3C give these as recommendation", the bullet's whole SHOULD reason (no OASIS claim).
    - "Three outcomes": "W3C's ACT and EARL outcome vocabularies" (no EARL claim).
    Fix: credit only researched claims (for example, `rfc7322-editor-removes-empty-iana` or the `govuk-*` and `hig-*` claims), or add claims for these sources to the research. Cut a sentence no claim can carry.

Disputes so far (disputes.md):

- L2.1: which sections are unmarked or MAY, and Appearance and States for UI ingredients only, are values of the `ingredient-section-order` slot (IF-R1-3, declare-values-left-to-implementer); `short-required-core-labelled-optional-rest` keeps the labelling of every section as required or optional, and no cited claim fixes a section list
- L2.124: as L2.1: the rule now says every section is labelled required or optional so every optional one can be found (rfc7322-required-sections-marked, qa-identify-optional-features), and the named sections and their marks stay in the slot; the old claims (rfc3552-*, w3c-qa-label-optional-features) are not in the research
- L2.4: requiring a tool check of the structure to "pass" adds a requirement no claim states: md043-heading-list, vale-occurrence and json-schema-required describe what a tool can check, so `section-structure-machine-checked` stays MAY, its check list restored in the how-to and build-bar
- L2.5: as L2.4: respec-rfc2119-no-conformance says ReSpec warns, not that the check must pass; `requirement-keywords-without-section-flagged` stays MAY, its ReSpec comparison restored in the how-to
- L2.6: "briefly" is a subjective term no-subjective-terms bars from a rule and no claim measures; "describes what the component is" is carried in `if-overview`
- L2.131: as L2.6: `if-overview` keeps "describes what the component is and the scope it covers" (rfc7322-introduction-required, qa-define-scope), without "brief"
- L2.10: Hover and Selected rows for every hoverable or selectable component are slot values (`component-state-rows`, IF-R1-3); hig-visionos-states covers visionOS only and the Flutter and Material claims are not in the research; `tmpl-states-table` covers each listed state the component takes, and the example shows a toggle's Hover and Selected rows
- L2.136: as L2.10
- L2.11: "or trait" and "a UI ingredient's" are not covered by wcag-name-role-value, which speaks of role; `accessibility-role` keeps the programmatically determined role, and the how-to carries the trait, the example roles and the UI-only scope as informative text
- L2.137: as L2.11: the example list (button, heading, text field) is informative and kept in the how-to, not in the MUST rule (examples-are-non-normative)
- L2.12: the "and why" an infrastructure ingredient gives is not covered by any claim `inapplicable-section-stated-not-omitted` cites (the RFC 3552 claim is not in the research); the rule keeps the one-line statement and the how-to carries the out-of-scope line and its reason
- L2.140: as L2.12; `accessibility-not-applicable-stated` was merged into `inapplicable-section-stated-not-omitted` in round 1 (renames.json)
- L2.14: the `component-001` ID form is the `test-vector-id-format` slot's value (IF-R1-3); `tmpl-test-vector-id-format` names the slot and the example shows a `toggle-001` form
- L2.17: placing the assumptions in `## Edge Cases` is a section-list choice no claim makes (act-assumptions asks only that they be listed); `assumptions-and-limitations-stated` lists them and the how-to names Edge Cases as one place for them
- L2.145: as L2.17
- L2.18: the "and why" of `out-of-scope-cases-stated` and its Edge Cases placement are not covered by qa-define-scope (the RFC 3552 claim is not in the research); the how-to and rationale carry both as informative text
- L2.146: as L2.18
- L2.23: play-encryption-in-transit speaks of collected data, not of all data leaving the device; `privacy-states-encryption-in-transit` keeps "collected data" at SHOULD
- L2.152: as L2.23
- L2.26: pending and yes are the template's words; nygard-adr-status gives proposed and accepted, which `tmpl-design-decisions-approved` uses; the how-to maps pending to proposed and yes to accepted, and the example shows the template's "**Approved**: pending"
- L2.155: as L2.26
- L2.28: the old MUST list names rules left out in rounds 1 and 2 (`if-applicability`, `if-type-field`, `if-logging`, `if-reference-implementations`, among others) or renamed (renames.json), and research set other strengths; the review-bar lists the current 11 MUST rules
- L2.71: the strength reason no longer holds: `present-section-uses-specified-heading` now stands on md043-heading-list, md043-mismatch-triggers and respec-section-heading-lint, not on one design system's template
- L2.79: the strength reason no longer holds: `appearance-contrast-in-all-states` now cites WCAG and Carbon besides Fluent; it stays SHOULD by its weakest claim, not because one design system states it
- L2.94: the template's analytics table is no longer kept word for word and no MUST governs Firebase names: `tmpl-analytics-events` was merged into `analytics-event-names-fit-platform-limits` at SHOULD (IF-R1-2, overlapping-rules-merge-at-lower-strength)
- L2.149: as L2.94 and IF-R1-2: the Firebase case binds as the merged SHOULD rule's content, not as a MUST
- L2.96: Privacy's being optional is now a value of the `ingredient-section-order` slot (IF-R1-3), not a fixed fact of `if-section-order`, so it cannot be the reason for the strength
- L2.100: the compliance link form (`tmpl-compliance-link-form`) was left out as unsupported in round 1; no rule remains for "a link by rdid still resolves" to explain
- L2.108: RFC 9562 supported only the compliance UUID link form, which was left out; no rule or rationale now uses it
- L2.170: "compliance rows linked by UUID" names the left-out `tmpl-compliance-link-form` (see L2.100); the rest of the sentence is restored in the review focus
