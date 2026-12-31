# Owner list: swift

Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

- **should-declare-conformance-in-own-extension**: Should a type's own conformance to a protocol be declared in an extension of its own, or on the type's declaration with MARK comments?
  - side 1:
    - Kodeco's guide prefers a separate extension for each protocol conformance added to a model. (Kodeco; claim `conformance-extension-preferred`)
    - LinkedIn finds a same-file extension the cleaner separation, except where a subclass must override the methods. (LinkedIn; claim `conformance-extension-cleaner-unless-overridden`)
  - side 2:
    - Mozilla's Firefox for iOS team tells developers not to use extensions to manage protocol conformance, and to use MARK comments instead. (Mozilla (firefox-ios wiki); claim `conformance-extension-obscures`)
    - SwiftLint has an off-by-default rule against same-file extensions of a type, and its triggering example is a conformance extension. (SwiftLint; claim `swiftlint-no-grouping-extension`)

## Open questions

none
