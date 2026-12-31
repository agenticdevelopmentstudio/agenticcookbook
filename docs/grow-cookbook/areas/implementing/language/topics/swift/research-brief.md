# Research brief: swift

- **Area:** `implementing/language`
- **Topic:** `swift` (existing, v1.1.1, research-exempt)
- **Artifact:** `cookbook/guidelines/implementing/language/swift`
- **Base commit:** `460cd17e17189a2fd55e1ce65f876d3c811764f7` (`base.txt`)
- **Research type:** Technology / software (intent Evaluate; domain the Swift language and how Swift source is laid out; method the language reference, the accepted Swift Evolution proposals, Apple's documentation, published style guides and linter rule documentation, practitioner sources); any claim that a layout reduces defects or reading time takes the *Scientific / empirical* bar
- **Research bar:** no escalation (owner approval 2026-12-30, Owner question 1).

## The topic

The entry point for Swift work: the language rules that apply to all Swift code (value types, optionals, errors, access levels), where a type's conformance to a protocol is declared, how many main types a file holds and what the file is then named, with links to the guidelines that cover the rest.

**Not this topic's:**

- The choice of UI framework. The owner approved `cookbook/guidelines/implementing/platform-integration/prefer-explicit-apple-apis` as its one home: `should-use-appkit-and-uikit` still gets a verdict from the evidence, and swift will keep a link and no rule of its own.
- What `Sendable` and isolation require: `cookbook/guidelines/implementing/concurrency/swift6-strict-concurrency`. Where a `Sendable` conformance may be declared is this topic's.
- Test suites per file: `cookbook/guidelines/implementing/testing/swift-testing`, left unedited in this run.
- Swift identifier naming and entry points for other languages: a later run.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

The platforms this topic touches are Apple's and the Swift project's own (swift.org, Swift Evolution, developer.apple.com). Android, Windows and the web have no bearing on it beyond Swift's own support for them; say so in one line.

## Research questions (from the area plan, verbatim)

1. Best practices: what is current best practice in Swift for choosing value types, handling optionals, reporting and catching errors, and setting access levels, and which of the topic's 25 rules does it support, contradict or leave unsupported?
2. Known solutions: how do the published Swift style guides (Google's, Airbnb's, Kodeco's, LinkedIn's) and the rules of SwiftLint and swift-format compare on the topic's rules, on conformances in extensions and on types per file; and which rules does a tool turn on by default, and which must a project opt into?
3. Platform guidelines: what do the Swift project and Apple say on each: *The Swift Programming Language*, the API Design Guidelines, the accepted Swift Evolution proposals (typed throws, the `package` access level, synthesized conformances), and Apple's articles on choosing structures and on adopting protocols?
4. The expert's view: what do experienced Swift developers say people get wrong with these features (force unwraps, `try?` that hides a failure, typed throws used too widely, extensions used only to divide a file), and what do they advise instead?
5. **Swift protocol conformance in extensions**: should a type's conformance to a protocol be declared in an extension of its own rather than on the type's declaration, and at what strength do the sources say so? When can it not be, or when does it change what the code means: check stored properties, required initializers on non-final classes, synthesized `Equatable`, `Hashable` and `Codable`, `Sendable`, overriding a member declared in an extension, members exposed to Objective-C, and access to `private` members from another file. State the exceptions in the rule.
6. **Swift types per file** (hosted in swift; file-naming shares the question of what the file is then named): is one main type per file supported by published style guides, linter rules or measured evidence, and at what strength? Which small helpers, nested types and extensions do the sources allow beside the main type, and what do they say the file is then named? Say plainly if no measured evidence exists.
7. **Swift rule strength**: for each of the 25 rules, find whether the compiler enforces it, the language's owner requires or recommends it, or only style guides hold it, and state the strength each takes; weigh the seven MUST rules first, mark each that only restates a compile error, and weigh the choice of UI framework apart from the language rules.

## Missing subjects this run answers (from the area plan, verbatim)

1. **Swift protocol conformance in extensions**: swift says to share behavior with protocols and protocol extensions, and nothing on where a type's own conformance to a protocol is declared, nor when the language does not allow it in an extension.
2. **Swift types per file**: swift says nothing on how many types a file holds or what a file's main type is; the only rule near it is swift-testing's, for test suites alone.
3. **Swift rule strength**: swift states 7 rules at MUST and 18 at SHOULD with no research; no artifact says, from evidence, which the language or its owner requires and which are recommended.

## Overlaps with other artifacts (from the area plan, verbatim)

- **swift** and `cookbook/guidelines/implementing/testing/swift-testing`: "You SHOULD follow one-entity-per-file: one suite `struct` per file, with nested helpers in an `extension`" (`should-follow-one-entity-per-file`) is Missing subject 2 for test suites, uncited (Owner question 7).
- **swift** and `cookbook/guidelines/implementing/platform-integration/prefer-explicit-apple-apis`: swift says "The UI framework SHOULD be AppKit and UIKit, not SwiftUI" (`should-use-appkit-and-uikit`); the topic it links says "AppKit (macOS) and UIKit (iOS) MUST be used for all UI code" (`must-use-appkit-and-uikit`). One concept, two homes, two strengths (Owner question 8).
- **swift** and `cookbook/guidelines/planning/code-quality/interface-cohesion`: "For Swift `public` / `open` declarations, the analysis **SHOULD** pay special attention to protocol + extension pairs" (`should-attend-to-protocol-extension-pairs`) is about grouping an analysis, not where a conformance is written. Checked; no shared rule.
- **swift** and `cookbook/guidelines/implementing/concurrency/swift6-strict-concurrency`: swift links it for isolation and `Sendable` and restates nothing. Where a `Sendable` conformance may be declared is part of swift's question 5, and what `Sendable` requires stays there.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, vendor documentation) come before secondary ones; use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- A rule's strength is what its sources support: a MUST needs a source that requires the practice, not one that recommends it. A contradicted rule names the strength its sources support in research.md.
- Every rule listed below is a claim to check, never a source.
- Find what the topic is missing: practice the research finds that no listed rule covers gets a `new` verdict, within the topic as described above.
- The owner's own policies are never proposed as rules: an exact Swift version pin, always using XcodeGen, no local Swift packages, nested types always in extensions, kebab-case as the default, a ban on hyphens in directory names, and a fixed list of allowed root files. A source supporting one is noted in research.md and makes no rule.

## Rules to verify

The topic holds 25 named rules. Each keeps the name it has. The rules, verbatim from `cookbook/guidelines/implementing/language/swift/rules.md` at `460cd17e17189a2fd55e1ce65f876d3c811764f7`:

- **should-start-with-value-types**: Code SHOULD start with a `struct` (or `enum`) and move to a `class` only when it needs a class feature.
  - Apple's guidance is to choose structures by default.
- **should-use-classes-only-for-class-features**: Code SHOULD use a class for identity (compare with `===`, one shared mutable instance such as a file handle, a connection or a hardware intermediary), for Objective-C interoperability, or for inheritance from a framework class you are expected to subclass.
- **should-prefer-let**: Code SHOULD prefer `let` and immutable properties, and add `var` where mutation is the point.
  - Value semantics keep a change local: a copy changed in one place is not visible elsewhere unless the code passes it back.
- **should-share-behavior-with-protocols**: Code SHOULD share behavior across structures with protocols and protocol extensions, not with class inheritance.
- **should-mark-classes-final**: Classes SHOULD be marked `final` unless a subclass is part of the design.
- **must-model-absence-with-optional**: Code MUST model absence with `Optional`, not with sentinel values such as `-1`, `""` or `NSNotFound`.
- **should-unwrap-safely**: Code SHOULD unwrap with `if let`, `guard let`, optional chaining or `??`.
- **should-guard-for-early-exit**: Code SHOULD use `guard` for early exit so the main path is not indented.
- **must-not-force-unwrap**: Code MUST NOT force-unwrap (`!`) or use `try!` or `as!` except where failure is a programmer error that should crash, and then SHOULD prefer `preconditionFailure` with a message.
- **must-not-declare-implicitly-unwrapped-optionals**: New Swift code MUST NOT declare implicitly unwrapped optionals (`Type!`).
- **should-keep-injected-values-private-and-documented**: The legitimate case is a value injected before first use, such as an outlet; it SHOULD stay `private` and the code SHOULD document the injection point.
- **must-mark-throws-and-try**: A function that can fail MUST be marked `throws`, and each call site MUST be marked `try`.
- **should-model-related-failures-as-an-enum**: Errors are values of a type that conforms to `Error`; related failures SHOULD be modeled as an `enum`.
- **should-pick-catch-try-or-propagate**: Handle an error with `do`/`catch`, code SHOULD convert it to an optional with `try?` only when the reason does not matter, and let it propagate when the caller is better placed to decide.
- **must-make-do-catch-exhaustive**: A `do`/`catch` MUST be exhaustive or sit in a throwing function.
- **should-prefer-exhaustive-enum-catches**: A `catch` that matches every case of an enum by switch gets a compile error if a case is added later; code SHOULD prefer that to a catch-all that hides new cases.
- **should-defer-cleanup**: Code SHOULD use `defer` for cleanup that must run on every exit, such as closing a file.
  - Deferred blocks run in reverse order of appearance and cannot exit their scope.
- **should-throw-plain-error**: Most functions SHOULD throw plain `Error`.
- **should-limit-typed-throws**: Code SHOULD use typed throws (`throws(MyError)`) only where the error type is a stable, closed set: embedded code that avoids boxing, an error that is an internal detail of a library, or code that forwards the errors of a generic closure parameter.
- **should-state-narrowest-access-level**: Code SHOULD state the narrowest level that works: `private` for the enclosing declaration and its same-file extensions, `fileprivate` for the file, `internal` for the module, `package` for the Swift package, `public` for use outside the module, and `open` only for classes designed for outside subclassing and overriding.
  - The default is `internal`.
- **must-not-expose-more-restricted-types**: A declaration MUST NOT expose a type with a more restrictive level than its own.
- **must-mark-only-interface-members-public**: Code MUST mark each member that belongs to the interface and nothing else, because the public surface of a framework is an API you must keep.
  - The members of a `public` type are `internal` unless marked.
- **should-follow-strict-concurrency-guideline**: Isolation and `Sendable` SHOULD follow the strict-concurrency guideline ([adc.guideline.implementing.concurrency.swift6-strict-concurrency](cookbook:344b69da-c901-4650-b49d-c2df0234103b)).
- **should-use-appkit-and-uikit**: The UI framework SHOULD be AppKit and UIKit, not SwiftUI ([adc.guideline.implementing.platform-integration.prefer-explicit-apple-apis](cookbook:095b33a1-2835-4ed5-bf01-f1e492148819)).
- **should-pass-repository-lint-and-tests**: Lint and tests SHOULD pass under the repository's own configuration.

Rules with no RFC keyword in their text: none.

The review and build parts restate these same rules under the same names. They add no rule; they are quoted so a wording that differs is checked too.

From `cookbook/guidelines/implementing/language/swift/look-for.md`, verbatim:

Review changed Swift against the rules above, then against the guidelines it links for concurrency, testing and lint.

- `should-start-with-value-types`, `should-use-classes-only-for-class-features`: A new class has a stated reason: identity, Objective-C interoperability or required inheritance. Otherwise it should be a struct or enum.
- `should-mark-classes-final`: Classes are `final` unless subclassing is designed.
- `should-share-behavior-with-protocols`: Behavior is shared with protocols and extensions, not with a base class.
- `must-model-absence-with-optional`: No sentinel values where an optional fits.
- `must-not-force-unwrap`, `must-not-declare-implicitly-unwrapped-optionals`, `should-keep-injected-values-private-and-documented`: No new `!`, `try!` or `as!` without a comment that says why failure is a programmer error. No new implicitly unwrapped optional outside an injection point.
- `should-guard-for-early-exit`: `guard` is used for early exit.
- `must-mark-throws-and-try`, `should-model-related-failures-as-an-enum`: Failing functions are `throws` and every call is marked `try`. Related failures are an enum that conforms to `Error`.
- `should-pick-catch-try-or-propagate`: `try?` is used only where the reason for failure is irrelevant, and a swallowed error is not hiding a real problem.
- `should-defer-cleanup`: Cleanup that must always run is in `defer`.
- `should-limit-typed-throws`, `should-throw-plain-error`: Typed throws appear only where the closed error set is part of the design.
- `should-state-narrowest-access-level`: Each new declaration has the narrowest level that works.
- `must-not-expose-more-restricted-types`: No declaration exposes a type with a lower access level.
- `must-mark-only-interface-members-public`: Every `public` or `open` member is part of an intended interface.
- `should-follow-strict-concurrency-guideline`: Concurrency: isolation and `Sendable` follow the strict-concurrency guideline.
- `should-use-appkit-and-uikit`: UI framework: Use AppKit and UIKit, not SwiftUI ([adc.guideline.implementing.platform-integration.prefer-explicit-apple-apis](cookbook:095b33a1-2835-4ed5-bf01-f1e492148819)).
- `should-pass-repository-lint-and-tests`: Lint and tests pass under the repository's own configuration.
- `should-prefer-let`: a `var` where nothing mutates it, or a mutable property that could be `let`.
- `should-unwrap-safely`: optionals unwrapped with `if let`, `guard let`, chaining or `??` rather than by force.
- `must-make-do-catch-exhaustive`, `should-prefer-exhaustive-enum-catches`: a `do`/`catch` that is neither exhaustive nor in a throwing function, or a catch-all where a switch over the error enum would catch new cases.

From `cookbook/guidelines/implementing/language/swift/a-complete-review-must-establish.md`, verbatim:

- `should-start-with-value-types`: whether each new type starts as a `struct` or `enum` unless it needs a class feature
- `should-use-classes-only-for-class-features`: whether each new class is there for identity, Objective-C interoperability or required inheritance
- `should-prefer-let`: whether `let` and immutable properties are used wherever mutation is not the point
- `should-share-behavior-with-protocols`: whether shared behavior uses protocols and extensions rather than class inheritance
- `should-mark-classes-final`: whether every class not designed for subclassing is `final`
- `must-model-absence-with-optional`: whether any sentinel value stands in for absence
- `should-unwrap-safely`: whether optionals are unwrapped with `if let`, `guard let`, chaining or `??`
- `should-guard-for-early-exit`: whether early exits use `guard`
- `must-not-force-unwrap`: whether any `!`, `try!` or `as!` appears where failure is not a programmer error
- `must-not-declare-implicitly-unwrapped-optionals`: whether new code declares an implicitly unwrapped optional
- `should-keep-injected-values-private-and-documented`: whether each injected implicitly unwrapped value is `private` with its injection point documented
- `must-mark-throws-and-try`: whether every failing function is `throws` and every call site `try`
- `should-model-related-failures-as-an-enum`: whether related failures are an `enum` conforming to `Error`
- `should-pick-catch-try-or-propagate`: whether each error is caught, turned into an optional only when the reason does not matter, or propagated to a better-placed caller
- `must-make-do-catch-exhaustive`: whether every `do`/`catch` is exhaustive or sits in a throwing function
- `should-prefer-exhaustive-enum-catches`: whether catches switch over the error enum rather than using a catch-all
- `should-defer-cleanup`: whether cleanup that must run on every exit is in `defer`
- `should-throw-plain-error`: whether functions throw plain `Error` by default
- `should-limit-typed-throws`: whether each typed throw has a stable, closed error set
- `should-state-narrowest-access-level`: whether each new declaration has the narrowest access level that works
- `must-not-expose-more-restricted-types`: whether any declaration exposes a type more restricted than itself
- `must-mark-only-interface-members-public`: whether every `public` or `open` member belongs to the intended interface
- `should-follow-strict-concurrency-guideline`: whether isolation and `Sendable` follow the strict-concurrency guideline
- `should-use-appkit-and-uikit`: whether new UI uses AppKit and UIKit rather than SwiftUI
- `should-pass-repository-lint-and-tests`: whether lint and tests pass under the repository's own configuration
- `should-start-with-value-types`: structs, enums and protocols are preferred;
- `should-pass-repository-lint-and-tests`: concurrency, UI-framework, lint and test guidelines are satisfied.

From `cookbook/guidelines/implementing/language/swift/a-build-must-establish.md`, verbatim:

- `should-start-with-value-types`: every new type is a `struct` or `enum` unless it needs a class feature
- `should-use-classes-only-for-class-features`: every class exists for identity, Objective-C interoperability or inheritance from a framework class meant to be subclassed, and the code says which
- `should-prefer-let`: every `var` and mutable property is mutated somewhere, or the code says why not
- `should-share-behavior-with-protocols`: behavior shared across structures uses protocols and protocol extensions, with no base class for it
- `should-mark-classes-final`: every class is `final` unless a subclass is part of the design
- `must-model-absence-with-optional`: no `-1`, `""`, `NSNotFound` or other sentinel stands for absence
- `should-unwrap-safely`: optionals are unwrapped with `if let`, `guard let`, optional chaining or `??`
- `should-guard-for-early-exit`: early exits use `guard`
- `must-not-force-unwrap`: every `!`, `try!` and `as!` marks a programmer error, with `preconditionFailure` and a message preferred
- `must-not-declare-implicitly-unwrapped-optionals`: no new declaration is an implicitly unwrapped optional outside an injection point
- `should-keep-injected-values-private-and-documented`: every injected implicitly unwrapped value is `private` and its injection point is documented
- `must-mark-throws-and-try`: every function that can fail is `throws` and every call to it is marked `try`
- `should-model-related-failures-as-an-enum`: related failures are cases of one `enum` conforming to `Error`
- `should-pick-catch-try-or-propagate`: every `try?` is where the failure reason does not matter, and other errors are caught or propagated
- `must-make-do-catch-exhaustive`: every `do`/`catch` is exhaustive or sits in a throwing function
- `should-prefer-exhaustive-enum-catches`: catches over an error enum match its cases rather than a catch-all, or the code says why
- `should-defer-cleanup`: cleanup that must run on every exit is in `defer`
- `should-throw-plain-error`: functions throw plain `Error` unless the typed-throws case applies
- `should-limit-typed-throws`: every `throws(SomeError)` is embedded code avoiding boxing, a library-internal error, or a generic closure's forwarded errors
- `should-state-narrowest-access-level`: every declaration has the narrowest access level that works
- `must-not-expose-more-restricted-types`: no declaration exposes a type with a more restrictive level than its own
- `must-mark-only-interface-members-public`: every `public` member belongs to the interface and no other member is `public`
- `should-follow-strict-concurrency-guideline`: the code builds under Swift 6 strict concurrency, following that guideline
- `should-use-appkit-and-uikit`: UI is built with AppKit and UIKit, not SwiftUI, or the code says why
- `should-pass-repository-lint-and-tests`: lint and tests pass under the repository's own configuration

The speciality `language/swift` is those review sections copied whole; it adds no rule.
