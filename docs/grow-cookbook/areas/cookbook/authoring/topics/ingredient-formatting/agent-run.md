The research for `ingredient-formatting` passes: the cookr validate line prints `Research passed.`. I wrote only the two named files.

It also warns that 20 rules in the topic's existing `rules.md` still cite their `-prior` claims (`prior-rule-kept`). Those are the current rules part, which the writer step rewrites, not a research defect.

**Files**
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.md

**Claims per question** (148 in total)

| Question | Claims |
|---|---|
| best-practices | 57 |
| known-solutions | 26 |
| platform-guidelines | 51 |
| experts-view | 14 |

**Verdicts**
- 72 verdicts on the listed rules plus 8 new ones: 43 supported, 15 contradicted, 7 unsupported, 7 slot and 8 new.
- There are no splits, so `open_questions` is empty.
- Every claim is named by at least one verdict.
- Every `-prior` claim's `claim` field is the rule text verbatim from the brief.

**Quotes**
- I re-checked every web quote against the downloaded pages.
- Seven Apple quotes (HIG and the URL-scheme page) join a heading, image captions or table cells into one quote. The page stores them as separate pieces, so a plain text match misses them; I confirmed each by hand on the page.
- One Curtis quote was corrected to the page's exact wording.

**Limitations** (recorded in research.json)
- The Android "8 dp apart" spacing named in `per-platform-target-sizes` was not found on any fetched Android page. research.md tells the author to drop it or find a source for it.
- Material's pages render only with JavaScript, so they could not be fetched.

**Verdict lines** (rule | verdict | claim ids)
1. if-applicability | unsupported | if-applicability-prior
2. if-frontmatter-complete | slot ingredient-required-fields | if-frontmatter-complete-prior, json-schema-required, json-schema-properties-not-required, act-required-items
3. tmpl-approval-fields | unsupported | tmpl-approval-fields-prior
4. if-type-field | unsupported | if-type-field-prior
5. if-title-heading | contradicted | if-title-heading-prior, respec-title-h1-sync
6. if-section-order | slot ingredient-section-order | if-section-order-prior, rfc7322-order-strongly-recommended, rfc7322-required-sections-marked, md043-heading-list, act-required-items, act-optional-items, act-implementations-optional, govuk-backlog-overview-helps-users
7. short-required-core-labelled-optional-rest | supported | rfc7322-required-sections-marked, qa-identify-optional-features, act-optional-items, json-schema-properties-not-required, rfc2119-may-truly-optional, rfc2119-imperatives-sparingly, curtis-dont-delay-with-guidelines
8. present-section-uses-specified-heading | supported | md043-heading-list, md043-mismatch-triggers, respec-section-heading-lint
9. inapplicable-section-stated-not-omitted | supported | rfc8126-no-actions-statement, rfc8126-empty-sections-kept, rfc7322-editor-removes-empty-iana, qa-identify-optional-features, hig-no-additional-tvos
10. informative-sections-labelled | supported | respec-informative-class, act-change-history-non-normative
11. section-structure-machine-checked | supported | md043-heading-list, md043-wildcards, markdownlint-custom-rules, vale-occurrence, vale-script, respec-section-heading-lint, json-schema-required, json-schema-prefixitems
12. requirement-keywords-without-section-flagged | supported | respec-rfc2119-no-conformance
13. component-recipe-sections-in-order | slot ingredient-section-order | component-recipe-sections-in-order-prior, rfc7322-order-strongly-recommended, md043-heading-list
14. if-overview | supported | rfc7322-introduction-required, qa-define-scope, act-required-items
15. overview-states-when-to-use | supported | govuk-button-when-to-use, carbon-when-to-use
16. overview-states-when-not-to-use | supported | govuk-details-when-not-to-use, carbon-when-not-to-use, govuk-backlog-when-not-to-use, hupe-when-not-to-use
17. overview-states-why-to-use | supported | rfc7322-introduction-required, govuk-backlog-overview-helps-users
18. if-behavioral-requirements | supported | qa-conformance-clause-required, respec-conformance-needed
19. behavioral-requirements-keyword-levels | supported | qa-mandatory-recommended-optional, act-rfc2119-terminology, rfc2119-must-absolute
20. behavioral-requirements-one-style | supported | qa-consistent-requirement-style
21. behavioral-requirements-named | slot requirement-name-format | behavioral-requirements-named-prior, act-required-items, qa-test-assertion-derived-from-requirements
22. if-appearance | contradicted | if-appearance-prior, curtis-anatomy, curtis-specs-beyond-design-files
23. tmpl-appearance-properties | slot appearance-properties | tmpl-appearance-properties-prior, curtis-anatomy
24. appearance-contrast-in-all-states | supported | fluent-contrast-all-states, wcag-contrast-text, wcag-contrast-non-text, carbon-text-contrast-except-disabled
25. if-states | contradicted | if-states-prior, hig-visionos-states, hig-press-state
26. tmpl-states-table | slot component-state-rows | tmpl-states-table-prior, hig-visionos-states, hig-press-state
27. states-include-hover-and-selected | supported | hig-visionos-states
28. if-accessibility | supported | qa-accessibility-considered, wcag-name-role-value, carbon-wcag-aa-must
29. accessibility-role | supported | wcag-name-role-value
30. accessibility-role-from-apg | supported | apg-button-role
31. accessibility-label | supported | wcag-name-role-value, apg-button-label
32. accessibility-state-announcements | supported | wcag-name-role-value, wcag-status-messages
33. accessibility-min-target-size | supported | wcag-target-size-aa, hig-button-hit-region, android-touch-target-48dp
34. accessibility-not-applicable-stated | supported | rfc8126-no-actions-statement, qa-identify-optional-features, hig-accessibility-no-additional
35. accessibility-keyboard-interaction | supported | apg-button-keyboard, wcag-keyboard, carbon-keyboard
36. per-platform-target-sizes | supported | hig-control-size-table, hig-button-hit-region, android-touch-target-48dp, google-help-48dp-material, ms-touch-target-7-5mm, wcag-target-size-aa, wcag-target-size-aaa
37. tmpl-accessibility-min-tap-target | contradicted | tmpl-accessibility-min-tap-target-prior, hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm, wcag-target-size-aa
38. if-test-vectors | contradicted | if-test-vectors-prior, qa-sample-tests-good-practice, qa-test-assertions-good-practice, qa-good-practices-are-recommendations, act-examples-outcomes
39. test-vectors-table | supported | act-example-input-expected, act-required-items
40. tmpl-test-vector-id-format | slot test-vector-id-format | tmpl-test-vector-id-format-prior, act-required-items
41. test-vectors-map-to-requirements | supported | act-required-items, qa-test-assertion-derived-from-requirements
42. test-vectors-cover-pass-fail-inapplicable | supported | act-examples-outcomes
43. template-carries-test-vectors | unsupported | template-carries-test-vectors-prior
44. if-edge-cases | contradicted | if-edge-cases-prior, qa-error-handling, qa-good-practices-are-recommendations
45. assumptions-and-limitations-stated | supported | act-assumptions, govuk-known-issues, hupe-known-issues, hupe-honest-gaps
46. out-of-scope-cases-stated | supported | qa-define-scope
47. if-configuration | contradicted | if-configuration-prior, govuk-options-table, govuk-options-required-marked
48. tmpl-deep-linking-patterns | contradicted | tmpl-deep-linking-patterns-prior, apple-universal-links-recommended, apple-url-scheme-attack-vector
49. deep-links-use-verified-https-links | supported | apple-universal-links-recommended, apple-url-scheme-attack-vector, android-app-links-verified
50. tmpl-localization-table | supported | android-string-context
51. tmpl-accessibility-options | supported | hig-reduce-motion, wcag-animation-interactions, hig-increase-contrast, hig-more-than-color, wcag-use-of-color, hig-dynamic-type, mdn-prefers-reduced-motion, mdn-prefers-contrast
52. accessibility-options-include-text-size | contradicted | accessibility-options-include-text-size-prior, wcag-resize-text-200, hig-text-200
53. tmpl-feature-flags-table | supported | openfeature-flag-key-default
54. tmpl-analytics-events | contradicted | tmpl-analytics-events-prior, firebase-event-name-chars
55. analytics-event-names-fit-platform-limits | supported | firebase-event-name-chars, ga4-event-name-40-limit
56. tmpl-privacy-fields | supported | apple-collect-definition, play-encryption-in-transit
57. privacy-states-none-collected | supported | respec-privsec-none-example, rfc8126-empty-sections-kept
58. privacy-states-encryption-in-transit | supported | play-encryption-in-transit
59. if-logging | unsupported | if-logging-prior
60. tmpl-logging-subsystem-category | supported | apple-log-subsystem, apple-log-category, apple-log-any-convention
61. if-platform-notes | contradicted | if-platform-notes-prior, hig-no-additional-tvos, hig-accessibility-no-additional
62. tmpl-platform-notes-platforms | supported | hig-control-size-table, android-touch-target-48dp, ms-touch-target-7-5mm
63. platform-notes-none-stated | supported | hig-no-additional-tvos, hig-accessibility-no-additional
64. if-reference-implementations | unsupported | if-reference-implementations-prior
65. if-design-decisions | contradicted | if-design-decisions-prior, nygard-adr-collection
66. tmpl-design-decisions-approved | supported | nygard-adr-status
67. if-compliance | contradicted | if-compliance-prior, act-examples-outcomes
68. tmpl-compliance-link-form | unsupported | tmpl-compliance-link-form-prior
69. compliance-status-includes-inapplicable | supported | act-examples-outcomes
70. if-change-history | contradicted | if-change-history-prior, keepachangelog-latest-first, hig-change-log, act-change-history-non-normative, curtis-versions-per-merge
71. change-history-iso-dates | supported | keepachangelog-iso-date, rfc3339-iso-profile
72. released-version-immutable | supported | semver-release-immutable
73. security-and-privacy-considerations-stated | new | rfc7322-security-considerations-required, respec-privsec-section
74. normative-and-informative-distinguished | new | qa-distinguish-normative-informative, qa-avoid-normative-language-informative
75. deprecated-features-identified | new | qa-deprecated-features
76. configuration-marks-required-and-defaults | new | govuk-options-required-marked, govuk-option-default-stated
77. component-research-summarized | new | govuk-research-section
78. accessibility-focus-order-documented | new | carbon-focus-flow-documented
79. disabled-state-exempt-from-contrast | new | fluent-disabled-exempt, carbon-text-contrast-except-disabled
80. change-history-latest-first | new | keepachangelog-latest-first, hig-change-log

**Strengths for the author** (as given in research.md)
- Every contradicted rule is written at SHOULD.
- Four contradicted rules also change content:
  - `tmpl-accessibility-min-tap-target`: one value per platform instead of a single 44x44pt.
  - `tmpl-deep-linking-patterns`: an https universal link for Apple instead of a custom URL scheme.
  - `tmpl-analytics-events`: event names with underscores instead of dots.
  - `accessibility-options-include-text-size`: SHOULD, with Apple's 140% figure for watchOS.
- The section order and the reasons for the MAY-omit sections rest on what each section depends on, since no source gives a reason for any order.
- The 7-section list in `component-recipe-sections-in-order` is the first 7 body sections of the ingredient order. `template-conformance` drops its own list when it is next written.
