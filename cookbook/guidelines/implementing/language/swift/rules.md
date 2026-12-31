
### Types

- **should-start-with-value-types**: A new type SHOULD start as a `struct` (or `enum`) and move to a `class` only when it needs a class feature. It SHOULD be a class for identity (compared with `===`, or one shared mutable instance with its own life cycle, such as a file handle, a connection or a hardware intermediary), for Objective-C interoperability, or for inheritance from a framework class you are expected to subclass. (claims: apple-structures-by-default, value-types-preferred, apple-classes-for-identity-and-objc)
- **should-prefer-let**: Code SHOULD prefer `let` and immutable properties, and add `var` where mutation is the point. (claims: let-unless-value-changes, apple-structures-by-default)
- **should-share-behavior-with-protocols**: Code SHOULD share behavior across structures with protocols and protocol extensions, not with class inheritance. (claim: apple-protocols-share-behavior)
- **should-mark-classes-final**: Classes SHOULD be marked `final` unless a subclass is part of the design. (claims: final-by-default, final-when-override-not-intended)

### Optionals

- **should-model-absence-with-optional**: A value that can be absent SHOULD have an `Optional` type rather than a sentinel value, which the type system cannot tell from a valid result. (claims: optional-models-absence, google-avoids-sentinels)
- **should-guard-for-early-exit**: Code SHOULD use `guard` for early exit so the main path is not indented. (claim: guard-for-early-exit)
- **should-not-declare-implicitly-unwrapped-optionals**: Code SHOULD NOT declare an implicitly unwrapped optional (`Type!`), except for a value that is set during class initialization or the UI lifecycle, such as an outlet, and does not become `nil` again. (claims: iuo-avoid-with-lifecycle-exceptions, iuo-used-in-class-initialization, linkedin-bans-force-operators, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
- **should-keep-outlets-private**: An `@IBOutlet` SHOULD be `private`; this does not reach a property that another object sets from outside, such as one a calling view controller sets. (claims: outlets-private-opt-in, injected-iuo-set-by-other-object)

### Failures that stop the program

- **should-not-force-unwrap**: Code SHOULD NOT force-unwrap (`!`), force-cast (`as!`) or force-try (`try!`), except where a failure can only mean a programmer error or corrupted state from which the program cannot recover. A possible `nil` is handled instead, for example unwrapped with optional binding (`if let` or `guard let`) or optional chaining. (claims: unwrap-with-binding-or-chaining, force-unwrap-for-unrecoverable-failure, force-unwrap-discouraged-not-banned, linkedin-bans-force-operators, expert-force-unwrap-only-when-certain, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
- **should-comment-force-unwrap-invariant**: A force unwrap or force cast that stays in the code SHOULD carry a comment that describes the invariant that makes it safe. (claim: force-unwrap-discouraged-not-banned)
- **should-prefer-precondition-for-unrecoverable-failure**: Code that detects an unrecoverable condition SHOULD stop with a `precondition` function, such as `preconditionFailure`, or with `fatalError` when the message is dynamic, since a release build's crash report does not carry a precondition's message. (claims: unrecoverable-prefer-precondition, precondition-message-debug-only)

### Throwing errors

- **must-mark-throws-and-try**: Each call that can throw MUST be marked `try`, and a function that lets an error propagate to its caller MUST be marked `throws`. (claim: try-and-handling-enforced)
- **may-return-optional-for-single-obvious-failure**: A function that can fail MAY return an `Optional` instead of throwing when it has one obvious way to fail or when `nil` is the natural meaning of the result. (claim: optional-for-single-obvious-failure)
- **should-model-related-failures-as-an-enum**: Errors are values of a type that conforms to `Error`; related failures SHOULD be modeled as an `enum`, or as a structure when the errors share common data. (claims: errors-as-enum, msr-generic-catch-common)
- **should-throw-plain-error**: A throwing function SHOULD throw plain `Error`, and use typed throws (`throws(MyError)`) only in one of three cases, not merely because there is one kind of error thrown today: dependency-free code that runs in a constrained environment, such as embedded code, or cannot allocate memory; an internal error that stays inside a module or package that always handles it; or generic code that only forwards the errors of the caller's components, such as a closure parameter. (claims: untyped-throws-default, typed-throws-three-cases, typed-throws-single-error-temptation)

### Handling errors

- **should-pick-catch-try-or-propagate**: Code SHOULD handle an error with `do`/`catch` or let it propagate when the caller is better placed to decide, and SHOULD convert it to an optional with `try?` only when the reason does not matter. (claims: catch-propagate-or-try-optional, try-optional-silences-compiler)
- **must-make-do-catch-exhaustive**: A `do`/`catch` MUST be exhaustive, or sit in an enclosing `do`/`catch` that handles the rest or in a throwing function. (claim: catch-exhaustive-compile-error)
- **should-prefer-exhaustive-enum-catches**: Where the thrown type is a known enum, a `catch` SHOULD switch over every case, so that a case added later is a compile error, rather than use a catch-all that hides new cases. (claims: typed-catch-switch-finds-new-cases, enumerate-enum-cases-not-default, msr-generic-catch-common)
- **should-defer-cleanup**: Code SHOULD use `defer` for cleanup that must run on every exit, such as closing a file. (claim: defer-for-cleanup)

### Access levels

- **should-use-narrowest-access-level**: Each declaration SHOULD have the narrowest level that works: `private` for the enclosing declaration and its same-file extensions, `fileprivate` for the file, `internal` for the module, `package` for the Swift package, `public` only for what is meant to be API outside the module, and `open` only for classes designed for outside subclassing and overriding. (claims: access-levels-defined, strictest-access-level, package-level-for-cross-module-helpers, public-only-for-intended-api)
- **should-omit-internal-keyword**: A declaration at the `internal` level SHOULD omit the `internal` keyword, because `internal` is the default. (claim: omit-internal-keyword)
- **must-mark-interface-members-public**: Each member of a `public` type that is meant for use outside the module MUST be marked `public` itself, because the members of a `public` type are `internal` unless marked. (claim: public-members-opt-in)
- **must-not-expose-more-restricted-types**: A declaration MUST NOT expose a type with a more restrictive level than its own. (claim: no-more-restricted-type-exposed)

### Where a conformance is declared

- **should-declare-own-conformance-in-one-of-two-places**: A type's own conformance to a protocol SHOULD be declared in one of the two places the sources recommend: in an extension of its own, which Kodeco prefers and LinkedIn, writing of one in the same file, finds cleaner unless a subclass must override the methods, or on the type's declaration with `// MARK: -` comments, which Mozilla asks for. SwiftLint's opt-in rule flags an extension that groups a type's code in the type's own file. (claims: conformance-extension-preferred, conformance-extension-cleaner-unless-overridden, conformance-extension-obscures, swiftlint-no-grouping-extension)
- **must-use-extension-for-conditional-conformance**: A conditional conformance MUST be declared in an extension. (claim: conditional-conformance-needs-extension)
- **must-keep-synthesized-and-sendable-conformance-in-type-file**: A conformance the compiler synthesizes, such as `Equatable` or `Hashable`, and a checked `Sendable` conformance MUST be declared in the type's own file, on the type or in an extension there. (claims: synthesis-same-file, sendable-same-file)
- **should-not-declare-retroactive-conformances**: Code SHOULD NOT conform another module's type to another module's protocol, because a second module declaring the same conformance clashes with it. (claim: retroactive-conformance-harm)

### What an extension cannot hold

- **must-keep-in-declaration-what-extensions-cannot-hold**: A type's stored instance properties and their observers, and a class's designated initializers and deinitializer, MUST be written in the type's declaration, not in an extension. (claim: extension-cannot-hold-storage-or-designated-init)
- **should-keep-required-init-in-class-definition**: An initializer that a protocol requires of a non-final class SHOULD be written as a `required` initializer in the class definition, not in an extension. (claim: required-init-in-class-definition)
- **should-keep-objc-members-out-of-generic-extensions**: The `@objc` members of a generic class SHOULD be written in the class, not in an extension of it. (claim: objc-members-not-in-generic-extension)
- **must-keep-private-access-in-type-file**: An extension that uses its type's `private` members MUST be in the same file as the type. (claim: private-reaches-same-file-extensions)
- **must-declare-overridable-members-in-class**: A member that a subclass overrides MUST be declared in the class, not in an extension, unless it is exposed to Objective-C. (claim: extension-member-not-overridable)

### Files

- **should-keep-one-main-type-per-file**: A Swift source file SHOULD hold one main top-level type. (claims: one-top-level-type-per-file, separate-files-common-not-required, one-declaration-per-file-opt-in, rigid-one-type-per-file-criticized)
- **may-keep-small-related-types-beside-main-type**: A file MAY also hold its main type's delegate protocol or small helper types, or hold a group of small related types in place of one main type. (claims: small-related-types-may-share, one-declaration-per-file-opt-in)
- **should-name-file-for-main-type**: A file SHOULD be named for its main type, as `MyType.swift`, and a file that only adds a conformance as `MyType+MyProtocol.swift`. (claim: file-named-for-main-type)

### Project checks

- **should-follow-strict-concurrency-guideline**: Isolation and `Sendable` SHOULD follow the strict-concurrency guideline ([adc.guideline.implementing.concurrency.swift6-strict-concurrency](cookbook:344b69da-c901-4650-b49d-c2df0234103b)). (claim: swift6-prevents-data-races)
- **should-pass-repository-lint-and-tests**: Lint and tests SHOULD pass under the repository's own configuration. (claims: swift-project-tests-must-pass, swiftlint-config-per-repository)

