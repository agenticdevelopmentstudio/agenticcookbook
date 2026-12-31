## optional-models-absence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The guide says to "declare it as an optional value" when absence must be represented. The passage does not mention sentinels, and the claim does not say it does.

## google-avoids-sentinels
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are in the "Optional Types" section. The recorded quote drops only a parenthetical example (an index of -1).

## force-unwrap-for-unrecoverable-failure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are in the "Force Unwrapping" section and describe the use as legitimate for programmer error or corrupted state.

## force-unwrap-discouraged-not-banned
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- citation 2: holds-quote
- result: refuted
- note: Each source holds its own two parts, but the only try! text quoted is swift-format's flat "is forbidden", with no exceptions and nothing from Google. The pages do support the claim: Google says "In general, with exceptions noted below, force-`try!` is forbidden", and swift-format exempts test code, so quoting those lines would fix it. Google also waives the comment when safety is extremely clear from the surrounding code, and in tests.
- correction: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

## linkedin-bans-force-operators
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: Rules 3.5.1 and 3.5.2 fully support the bans and the outlet-only exception. "The strict outlier" compares LinkedIn with other guides, which this single source cannot show; dropping those words would make the claim supported.
- correction: refuted (quote-found yes, supports-claim partly); trust 60 -> 40; a rule citing it cannot carry MUST

## unrecoverable-prefer-precondition
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts appear in Airbnb's preconditions-and-asserts rule and match the claim's scope and reason.

## precondition-message-debug-only
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page body is loaded by JavaScript, so WebFetch and plain HTML may show no text; I read it from Apple's own data file for the same page. The three build modes are listed as quoted, and the message parameter is described as printed "in a playground or -Onone build".

## expert-force-unwrap-only-when-certain
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The article adds that even 99.999% certainty is not enough, which matches "not merely very likely safe".

## swiftlint-force-rules-defaults
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- citation 4: holds-quote
- result: refuted
- note: Each page holds its own part, and the on/off defaults are supported. The quote says nothing about "as errors"; the force_cast and force_try pages do list default severity "error", so adding that text to the quote would fix it.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## swift-format-optional-rules-off
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The three entries are false in RuleRegistry.rules. The file does not itself say "default"; that comes from its role as the generated rule registry.

## iuo-avoid-with-lifecycle-exceptions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Google holds the first two parts and Airbnb the third. Google's exception is worded for "User-interface objects", slightly narrower than the claim's "values".

## iuo-used-in-class-initialization
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are adjacent in The Basics. The next sentence, "Always use a normal optional type if you need to check for a `nil` value during the lifetime of a variable", restates the same limit.

## outlets-private-opt-in
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The private_outlet page gives the description and "Enabled by default: No".

## injected-iuo-set-by-other-object
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports the allowed case of a property initialized externally by a calling view controller. "Which cannot be private" is the researcher's inference; Google's passage says nothing about access level.
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

## try-and-handling-enforced
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The diagnostic is declared as an ERROR in DiagnosticsSema.def, and the ErrorHandling chapter holds the propagation rule.

## optional-for-single-obvious-failure
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- citation 2: holds-quote
- result: refuted
- note: Google's part is supported. The quoted LinkedIn sentence says only that "some exceptions" exist and never states the "nil is the natural meaning" condition; LinkedIn's next sentence does ("When the result should semantically potentially be `nil`..."), so quoting it would fix this.
- correction: refuted (quote-found yes, supports-claim partly); trust 82 -> 62; a rule citing it cannot carry MUST

## public-members-opt-in
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the chapter's "Important" note and states the claim directly.

## public-only-for-intended-api
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- citation 2: holds-quote
- result: refuted
- note: The language guide states when open or public is needed ("only if you want it to become part of your framework's API"); it does not advise restricting them. The quoted Airbnb line covers only `public` inside `internal` types, not needless public in general; Airbnb's broader line, "Access control should be at the strictest level possible", is not quoted.
- correction: refuted (quote-found yes, supports-claim partly); trust 85 -> 65; a rule citing it cannot carry MUST

## apple-recommends-swiftui
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page is rendered by JavaScript and WebFetch returned only its title, so I read Apple's own data file for the same page. The quote stops before a link; the full text is "SwiftUI is the recommended technology for building apps on all Apple platforms", so "building apps" is more exact than "building app content".

## conformance-extension-preferred
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in the "Protocol Conformance" section, and "prefer" matches the claim's strength.

## conformance-extension-cleaner-unless-overridden
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 3.6 defines method #1 as MARK comments and method #2 as an extension in the same source file, which matches the claim.

## conformance-extension-obscures
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports the advice against extensions for conformance, but not "use MARK comments instead". The next sentence on the page says that ("Instead use `// MARK: -` to add sensible break lines within a file"), so extending the quote would fix it.
- correction: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST

## swiftlint-no-grouping-extension
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The rule and its off-by-default status are supported. "Its triggering example is a conformance extension" is inaccurate: the page lists four triggering examples and only `extension Tea: Error {}` adds a conformance; the first is a plain `extension Fruit {}`. Constrained extensions (`extension Box where T: Vegetable {}`) are not flagged.
- correction: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

## extension-cannot-hold-storage-or-designated-init
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both parts are in the Extensions chapter. The limit on designated initializers and deinitializers is stated for classes.

## required-init-in-class-definition
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The two diagnostics support the `required` initializer rule and the ban on synthesizing in an extension of a non-final class. Neither names Decodable: the protocol requirement is only a placeholder (%1), and nothing near it in the file ties it to Decodable.
- correction: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST

## objc-members-not-in-generic-extension
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The diagnostic supports the first half, that extensions of generic classes cannot contain '@objc' members. The conclusion that an Objective-C protocol's methods cannot be implemented there is an inference the source does not state.
- correction: refuted (quote-found yes, supports-claim partly); trust 90 -> 70; a rule citing it cannot carry MUST

## synthesis-same-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: SE-0185 holds the same-file rule for Equatable and Hashable, and DiagnosticsSema.def declares the cross-file case as an ERROR.

## sendable-same-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page body is loaded by JavaScript; I read it from Apple's own data file for the same page. Both sentences are there, and the surrounding text says @unchecked Sendable is "without any compiler enforcement".

## private-reaches-same-file-extensions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is SE-0169's proposed-change text, and "so long as ... in the same source file" matches the claim's condition.

## extension-member-not-overridable
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is declared as an ERROR, and a companion note reads "add '@objc' to make this declaration overridable", which fits the claim's Objective-C qualifier.

## conditional-conformance-needs-extension
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in SE-0169's Motivation section and states both halves of the claim.

## retroactive-conformance-harm
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- citation 2: holds-quote
- result: refuted
- note: The quote supports the clash risk and that swift-format forbids `@retroactive`, but not the compiler warning (SE-0364 states it elsewhere: "This proposal adds a warning"). "By default" is in neither cited page; a better source is swift-format's RuleRegistry+Generated.swift, which lists "AvoidRetroactiveConformances": true.
- correction: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST

## one-top-level-type-per-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Each guide holds its own part. "In general" and "For the most part" match the claim's strength, and both pages go on to list exceptions.

## separate-files-common-not-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Access Control chapter states both halves in one sentence.

## one-declaration-per-file-opt-in
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports the rule and its off-by-default status, but not the allowance for nested types and extensions. The page's non-triggering examples do show it (`class Foo {} extension Foo {}` and `struct S { struct N {} }`), so quoting them would fix it.
- correction: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

## rigid-one-type-per-file-criticized
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The post describes its author as "the main person behind the original private/internal/public access control". The access-level effect is one of the reasons given; the main one is that types often do not correspond to component boundaries.

## small-related-types-may-share
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Google holds the delegate-protocol and helper-type parts, and swift-protobuf holds the group of small related types.

## file-named-for-main-type
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Google holds both naming patterns. SwiftLint's file_name rule supports only the weaker point that the name should match some type or extension in the file, and it is off by default.

## omit-internal-keyword
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: Each guide holds its own part. LinkedIn and Kodeco give the default as the reason in the quote; Airbnb gives it in its example comment ("internal access control is implied if no other access control level is specified").
