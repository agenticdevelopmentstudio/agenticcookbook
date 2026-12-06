## json-schema-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says "However, one can provide a list of required properties using the `required` keyword." The frontmatter example is the claim's own application of it.

## json-schema-properties-not-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says this word for word, next to the `required` keyword discussion.

## act-required-items
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full required list also includes Applicability, Expectations, Background, Examples, Rule Versions, ACT Rules Format Version and Glossary. The claim says "among them", so it is still correct.

## respec-title-h1-sync
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In section 8.7 the docs say "Keep the <title> and any <h1 id="title"> in sync — ReSpec warns if they differ". The notes in section 8.3 say the same thing.

## rfc7322-order-strongly-recommended
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only the body ("strongly recommended", and exceptions may be questioned). The claim's second half ("only outside the body is the order required") is not in the quote. The source does say "Outside the body of the memo, the order above is required", so quoting that sentence as well would fix this.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## rfc7322-required-sections-marked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 4 marks required elements "[Required]". An asterisk marks the sections the RFC Editor supplies.

## md043-heading-list
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The rule "is triggered when the headings in a file do not match the array of headings passed to the rule". The quoted sentence follows that.

## act-optional-items
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: After "An ACT Rule MAY also contain:" each optional item is labeled "(optional)".

## act-implementations-optional
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The text says "may contain a list of implementations", and Implementations is also labeled "(optional)" in the MAY list.

## govuk-backlog-overview-helps-users
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is a bullet under the template's "[Overview]" heading, which says to use the overview section to do this.

## qa-test-assertion-derived-from-requirements
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says a test assertion is "contained within or derived from" the requirements. That gives the traceback the claim describes.

## curtis-anatomy
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence goes on: "and can describe visual attributes (like text color) and configured properties". That supports the visual-properties part.

## curtis-specs-beyond-design-files
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The article presents this as the reason for writing component specs beside the Figma files.

## hig-visionos-states
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page lists Idle, Hover, Selected and Unavailable, each shown as an image. The page renders through JavaScript, so I checked it through Apple's JSON data for the same page.

## hig-press-state
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The text is "Always include a press state for a custom button." It goes on to say that without one a button can feel unresponsive.

## hig-control-size-table
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The table values match exactly. The page frames them as sizes to "strive to meet".

## android-touch-target-48dp
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The wording is "we recommend", which matches the claim's strength.

## ms-touch-target-7-5mm
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source puts it as "In general, set your touch target size to 7.5mm square range". It is a general guideline, which the claim's "sets" fairly reflects.

## wcag-target-size-aa
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: SC 2.5.8 (Level AA) says "at least 24 by 24 CSS pixels, except when" Spacing, Equivalent, Inline, User agent control or Essential applies. The claim states a flat "must" and drops these exceptions, the spacing exception most importantly.
- correction: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST

## qa-sample-tests-good-practice
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is labeled a Good Practice, not a Requirement, in QA Framework: Specification Guidelines.

## qa-test-assertions-good-practice
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source has "Good Practice 12: Write test assertions." word for word.

## qa-good-practices-are-recommendations
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source states this distinction directly.

## act-examples-outcomes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The text is "Each rule must have one or more examples for passed, failed, and inapplicable outcomes." The "must" is emphasized in the source.

## qa-error-handling
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is labeled Good Practice 23, so it is a recommendation.

## govuk-options-table
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Nunjucks options page introduces the options table with this sentence.

## govuk-options-required-marked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source has this sentence word for word, and the table descriptions carry "Required".

## apple-universal-links-recommended
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence appears word for word. The page renders through JavaScript, so I checked it through Apple's JSON data for the same page.

## apple-url-scheme-attack-vector
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source has the quote word for word. It goes on to say to limit available actions and to test with malformed URLs.

## wcag-resize-text-200
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: SC 1.4.4 (AA) excludes "captions and images of text" and says "without assistive technology". The claim states a flat "Text must resize" and drops both qualifiers.
- correction: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST

## hig-text-200
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The word "Ideally" supports reading this as a recommendation rather than a requirement.

## firebase-event-name-chars
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the logEvent `name` parameter (@Size min=1, max=40). A dot is excluded because only alphanumerics and underscores are allowed.

## hig-no-additional-tvos
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Buttons page has "#Platform considerations" followed by "No additional considerations for tvOS."

## hig-accessibility-no-additional
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line appears under "Platform considerations" and is followed by a visionOS subsection.

## nygard-adr-collection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence says an ADR "is a short text file", which supports "short".

## keepachangelog-latest-first
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source has both sentences word for word.

## hig-change-log
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is one row of the Buttons page's change log. It cannot show that "each" HIG page has one, or that entries run latest first. The page itself does end with a "Change log" Date/Changes table, ordered newest first from December 16, 2025 back to June 5, 2023.
- correction: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

## act-change-history-non-normative
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Appendix 3: Change History is the last appendix and is marked "This section is non-normative."

## curtis-versions-per-merge
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "typically", which the claim softens only slightly.

## rfc7322-security-considerations-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is section 4.8.5, which points to BCP 72.

## respec-privsec-section
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the privsec-section lint rule (5.13.18). It defaults to off but is on by default for W3C specs.

## qa-distinguish-normative-informative
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is labeled Good Practice 2, which supports "should".

## qa-avoid-normative-language-informative
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source has this sentence word for word.

## qa-deprecated-features
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote comes from "Requirement 12: Identify deprecated features", so it is a requirement and not only a good practice.

## govuk-option-default-stated
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Defaults to "submit"" appears inside the button `type` option's description.

## govuk-research-section
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under the template's "Research on this [component/pattern]" heading.

## carbon-focus-flow-documented
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is an item on Carbon's component checklist.

## fluent-disabled-exempt
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source has this sentence word for word.

## carbon-text-contrast-except-disabled
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is an item on Carbon's component checklist.
