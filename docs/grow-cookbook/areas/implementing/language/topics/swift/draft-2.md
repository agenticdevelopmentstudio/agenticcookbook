---
id: e0fa9d85-2143-4869-bea9-e085bc4c2f9d
title: "Swift"
type: guideline
version: 1.1.1
status: accepted
language: en
created: 2026-10-09
modified: 2026-11-19
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "The Swift language rules for all Swift code: value types and classes, optionals and force unwrapping, throwing and handling errors, access levels, where a protocol conformance is declared, what an extension cannot hold, and one main type per file and its name; plus an index of the Swift concurrency, testing, lint, preview and UI guidelines. Applies when writing, refactoring or reviewing Swift."
platforms:
  - ios
  - macos
languages:
  - swift
tags:
  - swift
  - value-types
  - optionals
  - errors
  - access-control
depends-on: []
related:
  - 344b69da-c901-4650-b49d-c2df0234103b
  - 2f199ad0-218e-41fe-b793-be7e8657f197
  - 775da457-30c7-47de-b179-0fae8a8b779d
  - 40ba1017-cec3-42f0-bd89-63a29eb3dd4d
  - 095b33a1-2835-4ed5-bf01-f1e492148819
  - 187a80eb-e2e5-4a6c-8d14-aa591840abe6
  - 7c8d5c06-af21-41f1-86db-ed5809c2d38d
  - 8aa22a6b-2328-4a2d-8fe3-53c339390808
  - a7ce3621-2fed-478f-8767-b186014c5923
  - 51e1f37a-919e-4e42-b439-ffdf0c2ef2e8
references:
  - https://developer.apple.com/documentation/swift/choosing-between-structures-and-classes
  - https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ClassesAndStructures.md
  - https://raw.githubusercontent.com/kodecocodes/swift-style-guide/main/README.markdown
  - https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md
  - https://raw.githubusercontent.com/linkedin/swift-style-guide/master/README.md
  - https://raw.githubusercontent.com/airbnb/swift/master/README.md
  - https://raw.githubusercontent.com/swiftlang/swift/main/docs/OptimizationTips.rst
  - https://raw.githubusercontent.com/google/swift/gh-pages/index.md
  - https://developer.apple.com/documentation/xcode/addressing-crashes-from-swift-runtime-errors
  - https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ControlFlow.md
  - https://raw.githubusercontent.com/swiftlang/swift-format/main/Documentation/RuleDocumentation.md
  - https://developer.apple.com/documentation/swift/preconditionfailure(_:file:line:)
  - https://www.hackingwithswift.com/books/understanding-swift/when-should-you-force-unwrap-optionals-in-swift
  - https://realm.github.io/SwiftLint/private_outlet.html
  - https://raw.githubusercontent.com/swiftlang/swift/main/include/swift/AST/DiagnosticsSema.def
  - https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ErrorHandling.md
  - https://developer.apple.com/documentation/swift/error
  - https://www.hackingwithswift.com/books/understanding-swift/when-should-you-use-optional-try
  - https://fernandocastor.github.io/general/2016/05/19/usage-of-swift-error-handling.html
  - https://2018.msrconf.org/details/msr-2018-papers/23/How-Swift-Developers-Handle-Errors
  - https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0413-typed-throws.md
  - https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AccessControl.md
  - https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0386-package-access-modifier.md
  - https://raw.githubusercontent.com/swiftlang/swift-migration-guide/main/Guide.docc/DataRaceSafety.md
  - https://www.swift.org/contributing/
  - https://raw.githubusercontent.com/realm/SwiftLint/main/README.md
  - https://realm.github.io/SwiftLint/force_cast.html
  - https://realm.github.io/SwiftLint/force_try.html
  - https://realm.github.io/SwiftLint/force_unwrapping.html
  - https://realm.github.io/SwiftLint/implicitly_unwrapped_optional.html
  - https://raw.githubusercontent.com/swiftlang/swift-format/main/Sources/SwiftFormat/Core/RuleRegistry+Generated.swift
  - https://github.com/mozilla-mobile/firefox-ios/wiki/When-To-Use-Extensions
  - https://realm.github.io/SwiftLint/no_grouping_extension.html
  - https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Extensions.md
  - https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0185-synthesize-equatable-hashable.md
  - https://developer.apple.com/documentation/swift/sendable
  - https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0169-improve-interaction-between-private-declarations-and-extensions.md
  - https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0364-retroactive-conformance-warning.md
  - https://raw.githubusercontent.com/apple/swift-protobuf/main/Documentation/STYLE_GUIDELINES.md
  - https://realm.github.io/SwiftLint/one_declaration_per_file.html
  - https://forums.swift.org/t/one-type-per-file-helpful-or-harmful/70524
  - https://realm.github.io/SwiftLint/file_name.html
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - new-module
  - refactor
  - error-handling
---

This is the entry point for Swift work. It states the language rules that apply to all Swift code and links the guidelines that cover the rest.

It covers value types and classes, optionals, failures that stop the program, throwing and handling errors, access levels, where a type's conformance to a protocol is declared, what an extension cannot hold, how many main types a file holds and what the file is named. Isolation and `Sendable` in depth, writing tests, lint configuration, UI previews, the choice of UI framework and Objective-C itself each have their own guideline, linked under References.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping every MUST and MUST NOT rule, keeping every SHOULD and SHOULD NOT rule or recording why the code departs from it, and treating a MAY rule as permission.

## Rules

### Types

- **should-start-with-value-types**: A new type SHOULD start as a `struct` (or `enum`) and move to a `class` only when it needs a class feature. It SHOULD be a class for identity (compared with `===`, or one shared mutable instance with its own life cycle, such as a file handle, a connection or a hardware intermediary), for Objective-C interoperability, or for inheritance from a framework class you are expected to subclass. (claims: apple-structures-by-default, value-types-preferred, apple-classes-for-identity-and-objc)
- **should-prefer-let**: Code SHOULD prefer `let` and immutable properties, and add `var` where mutation is the point. (claims: let-unless-value-changes, apple-structures-by-default)
- **should-share-behavior-with-protocols**: Code SHOULD share behavior across structures with protocols and protocol extensions, not with class inheritance. (claim: apple-protocols-share-behavior)
- **should-mark-classes-final**: Classes SHOULD be marked `final` unless a subclass is part of the design. (claims: final-by-default, final-when-override-not-intended)

### Optionals

- **should-model-absence-with-optional**: A value that can be absent SHOULD have an `Optional` type rather than a sentinel value, which the type system cannot tell from a valid result. (claims: optional-models-absence, google-avoids-sentinels)
- **should-unwrap-safely**: Code SHOULD handle a possible `nil` rather than unwrap it by force, for example with optional binding (`if let` or `guard let`) or optional chaining. (claim: unwrap-with-binding-or-chaining)
- **should-guard-for-early-exit**: Code SHOULD use `guard` for early exit so the main path is not indented. (claim: guard-for-early-exit)
- **should-not-declare-implicitly-unwrapped-optionals**: Code SHOULD NOT declare an implicitly unwrapped optional (`Type!`), except for a value that is set during class initialization or the UI lifecycle, such as an outlet, and does not become `nil` again. (claims: iuo-avoid-with-lifecycle-exceptions, iuo-used-in-class-initialization, linkedin-bans-force-operators, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
- **should-keep-outlets-private**: An `@IBOutlet` SHOULD be `private`; this does not reach a property that another object sets from outside, such as one a calling view controller sets. (claims: outlets-private-opt-in, injected-iuo-set-by-other-object)

### Failures that stop the program

- **should-not-force-unwrap**: Code SHOULD NOT force-unwrap (`!`), force-cast (`as!`) or force-try (`try!`), except where a failure can only mean a programmer error or corrupted state from which the program cannot recover. (claims: force-unwrap-for-unrecoverable-failure, force-unwrap-discouraged-not-banned, linkedin-bans-force-operators, expert-force-unwrap-only-when-certain, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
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

## Placing a type and its conformances

This section is informative: it shows how the rules above answer the usual questions of placement, in the order they come up.

1. Name the file for the main type. A small helper type or a delegate protocol can sit beside it, where `fileprivate` still reaches it.
2. Put the type's stored instance properties and their observers in the declaration, and for a class also its designated initializers, its deinitializer and any member a subclass overrides.
3. For each conformance, look first at what the language fixes:

| Conformance or member | Where it goes |
|---|---|
| Conditional, such as `Box: Equatable where T: Equatable` | An extension |
| Synthesized `Equatable` or `Hashable` | The type's file, on the type or in an extension |
| Checked `Sendable` | The type's file, on the type or in an extension |
| An initializer the protocol requires of a non-final class | The class definition, marked `required` |
| `@objc` members of a generic class | The class |
| Another module's type to another module's protocol | Avoided, since a second module may declare the same one |
| Any other conformance of your own type | One of the two places the sources recommend |

4. An extension in another file sees the type's `internal` members, not its `private` ones, so an extension that needs a `private` member stays in the type's file.

## Examples

This section is informative; the code illustrates the rules and is not a required form.

An absence as an optional, an early exit, and an enum of related failures:

```swift
enum ConfigError: Error {
    case missingKey(String)
    case notANumber(String)
}

// A single obvious failure: the key is not there.
func index(of key: String, in keys: [String]) -> Int? {
    keys.firstIndex(of: key)
}

// Two related failures the caller may tell apart.
func port(in settings: [String: String]) throws -> Int {
    guard let text = settings["port"] else { throw ConfigError.missingKey("port") }
    guard let port = Int(text) else { throw ConfigError.notANumber(text) }
    return port
}
```

A force unwrap that stays, with its invariant, and an unrecoverable condition the code detects:

```swift
import Foundation

// Invariant: the literal is a valid URL, so nil here is a typing mistake.
let supportPage = URL(string: "https://example.com/support")!

func day(at index: Int) -> String {
    let days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    precondition(days.indices.contains(index), "day index out of range")
    return days[index]
}
```

A public type whose members are marked one by one, and a conditional conformance in an extension:

```swift
public struct Box<Content> {
    public let content: Content
    var openCount = 0            // internal: not part of the interface

    public init(content: Content) { self.content = content }
}

extension Box: Equatable where Content: Equatable {}
```

## What a reviewer looks for

Review changed Swift against the rules above, then against the guidelines it links for concurrency, testing and lint.

- `should-start-with-value-types`: A new class has a stated reason: identity, Objective-C interoperability or required inheritance. Otherwise it should be a struct or enum. Structs, enums and protocols are preferred.
- `should-prefer-let`: a `var` where nothing mutates it, or a mutable property that could be `let`.
- `should-share-behavior-with-protocols`: Behavior is shared with protocols and extensions, not with a base class.
- `should-mark-classes-final`: Classes are `final` unless subclassing is designed.
- `should-model-absence-with-optional`: a sentinel value, such as `-1`, `""` or `NSNotFound`, where an optional fits.
- `should-unwrap-safely`: optionals with a possible `nil` unwrapped by force rather than handled, for example unwrapped with `if let`, `guard let` or chaining.
- `should-guard-for-early-exit`: `guard` is used for early exit.
- `should-not-declare-implicitly-unwrapped-optionals`: a new implicitly unwrapped optional outside class initialization and the UI lifecycle, or one that can become `nil` later.
- `should-keep-outlets-private`: an outlet that other types can reach.
- `should-not-force-unwrap`: a new `!`, `try!` or `as!` on a value that is only very likely to be there, or whose failure the program could recover from.
- `should-comment-force-unwrap-invariant`: a new `!` or `as!` without a comment that says what makes it safe, or why a failure is a programmer error.
- `should-prefer-precondition-for-unrecoverable-failure`: a precondition whose dynamic message someone expects to read in a release crash report.
- `must-mark-throws-and-try`: a throwing call without `try`, or an error leaving a function that is not marked `throws`.
- `may-return-optional-for-single-obvious-failure`: an optional result that hides several different reasons for failure.
- `should-model-related-failures-as-an-enum`: Related failures are an enum that conforms to `Error`, or a structure where they share data.
- `should-throw-plain-error`: Typed throws appear only in dependency-free code that is constrained or cannot allocate memory, for an error that stays inside a module or package that always handles it, or in generic code that only forwards the caller's errors.
- `should-pick-catch-try-or-propagate`: `try?` is used only where the reason for failure is irrelevant, and a swallowed error is not hiding a real problem. A discarded `let _ = try?` deserves a second look.
- `must-make-do-catch-exhaustive`, `should-prefer-exhaustive-enum-catches`: a `do`/`catch` that is neither exhaustive nor in a throwing function, or a catch-all where a switch over the error enum would catch new cases.
- `should-defer-cleanup`: Cleanup that must always run is in `defer`.
- `should-use-narrowest-access-level`: Each new declaration has the narrowest level that works. Every `public` or `open` member is part of an intended interface.
- `should-omit-internal-keyword`: the word `internal` written on a declaration.
- `must-mark-interface-members-public`: a member of a `public` type that callers outside the module need and that has no `public`.
- `must-not-expose-more-restricted-types`: No declaration exposes a type with a lower access level.
- `should-declare-own-conformance-in-one-of-two-places`: a conformance in neither place, such as one in an extension that also holds unrelated members.
- `must-use-extension-for-conditional-conformance`: a conformance that holds only for some type arguments, written on the type.
- `must-keep-synthesized-and-sendable-conformance-in-type-file`: an empty `Equatable`, `Hashable` or `Sendable` extension in another file, or `@unchecked Sendable` added so that one could move there.
- `should-not-declare-retroactive-conformances`: `@retroactive`, or an extension that joins a type and a protocol neither of which is this module's.
- `must-keep-in-declaration-what-extensions-cannot-hold`: a stored instance property or its observer, or a class's designated initializer or deinitializer, planned for an extension.
- `should-keep-required-init-in-class-definition`: a conformance extension of a non-final class whose protocol requires an initializer.
- `should-keep-objc-members-out-of-generic-extensions`: `@objc` members in an extension of a generic class.
- `must-keep-private-access-in-type-file`: a `private` member widened only because an extension moved to another file.
- `must-declare-overridable-members-in-class`: a method in an extension that a subclass or a test double overrides.
- `should-keep-one-main-type-per-file`, `may-keep-small-related-types-beside-main-type`: a second large top-level type in a file, or a helper moved to its own file and widened from `fileprivate` to `internal` for it.
- `should-name-file-for-main-type`: a file whose name matches no type or extension in it.
- `should-follow-strict-concurrency-guideline`: Concurrency: isolation and `Sendable` follow the strict-concurrency guideline.
- `should-pass-repository-lint-and-tests`: Lint and tests pass under the repository's own configuration. The linked concurrency, lint and test guidelines are satisfied; the UI-framework guideline, also linked, owns the choice of UI framework.

## A complete review must establish

- `should-start-with-value-types`: whether each new type starts as a `struct` or `enum` unless it needs a class feature, and whether each new class is there for identity, Objective-C interoperability or required inheritance
- `should-prefer-let`: whether `let` and immutable properties are used wherever mutation is not the point
- `should-share-behavior-with-protocols`: whether shared behavior uses protocols and extensions rather than class inheritance
- `should-mark-classes-final`: whether every class not designed for subclassing is `final`
- `should-model-absence-with-optional`: whether any sentinel value stands in for absence
- `should-unwrap-safely`: whether optionals with a possible `nil` are handled, for example unwrapped with `if let`, `guard let` or chaining, rather than unwrapped by force
- `should-guard-for-early-exit`: whether early exits use `guard`
- `should-not-declare-implicitly-unwrapped-optionals`: whether new code declares an implicitly unwrapped optional outside class initialization and the UI lifecycle
- `should-keep-outlets-private`: whether each outlet is `private`
- `should-not-force-unwrap`: whether any `!`, `try!` or `as!` appears where failure is not a programmer error or corrupted state
- `should-comment-force-unwrap-invariant`: whether each force unwrap and force cast has a comment that describes its invariant
- `should-prefer-precondition-for-unrecoverable-failure`: whether each detected unrecoverable condition stops with a precondition, or with `fatalError` where the message is dynamic
- `must-mark-throws-and-try`: whether every throwing call is marked `try` and every function that lets an error propagate is `throws`
- `may-return-optional-for-single-obvious-failure`: whether each optional result that stands for a failure has one obvious failure or a natural `nil`
- `should-model-related-failures-as-an-enum`: whether related failures are an `enum` conforming to `Error`, or a structure where they share data
- `should-throw-plain-error`: whether functions throw plain `Error` by default, and whether each typed throw is in dependency-free code that is constrained or cannot allocate memory, is for an error that stays inside a module or package that always handles it, or only forwards the errors of a generic caller's components
- `should-pick-catch-try-or-propagate`: whether each error is caught, turned into an optional only when the reason does not matter, or propagated to a better-placed caller
- `must-make-do-catch-exhaustive`: whether every `do`/`catch` is exhaustive or sits in an enclosing `do`/`catch` or a throwing function
- `should-prefer-exhaustive-enum-catches`: whether catches of a known error enum switch over the error enum rather than using a catch-all
- `should-defer-cleanup`: whether cleanup that must run on every exit is in `defer`
- `should-use-narrowest-access-level`: whether each new declaration has the narrowest access level that works, and whether every `public` or `open` member belongs to the intended interface
- `should-omit-internal-keyword`: whether any declaration spells out `internal`
- `must-mark-interface-members-public`: whether every member meant for use outside the module is marked `public`
- `must-not-expose-more-restricted-types`: whether any declaration exposes a type more restricted than itself
- `should-declare-own-conformance-in-one-of-two-places`: whether each new conformance of the module's own type is in an extension of its own or on the type's declaration
- `must-use-extension-for-conditional-conformance`: whether every conditional conformance is in an extension
- `must-keep-synthesized-and-sendable-conformance-in-type-file`: whether every synthesized and every checked `Sendable` conformance is in the type's file
- `should-not-declare-retroactive-conformances`: whether any conformance joins another module's type to another module's protocol
- `must-keep-in-declaration-what-extensions-cannot-hold`: whether stored instance properties and their observers, and a class's designated initializers and deinitializer, are all in the declaration
- `should-keep-required-init-in-class-definition`: whether each protocol initializer of a non-final class is a `required` initializer in the class definition
- `should-keep-objc-members-out-of-generic-extensions`: whether any extension of a generic class holds an `@objc` member
- `must-keep-private-access-in-type-file`: whether every extension that uses a `private` member is in the type's file
- `must-declare-overridable-members-in-class`: whether every overridden member is declared in the class or exposed to Objective-C
- `should-keep-one-main-type-per-file`: whether each file holds one main top-level type
- `may-keep-small-related-types-beside-main-type`: whether every further type in a file is a delegate protocol, a small helper or one of a group of small related types
- `should-name-file-for-main-type`: whether each file is named for its main type, or as `Type+Protocol.swift` for a conformance
- `should-follow-strict-concurrency-guideline`: whether isolation and `Sendable` follow the strict-concurrency guideline
- `should-pass-repository-lint-and-tests`: whether lint and tests pass under the repository's own configuration

## A build must establish

- `should-start-with-value-types`: every new type is a `struct` or `enum` unless it needs a class feature, and every class exists for identity, Objective-C interoperability or inheritance from a framework class meant to be subclassed, and the code says which
- `should-prefer-let`: every `var` and mutable property is mutated somewhere, or the code says why not
- `should-share-behavior-with-protocols`: behavior shared across structures uses protocols and protocol extensions, with no base class for it
- `should-mark-classes-final`: every class is `final` unless a subclass is part of the design
- `should-model-absence-with-optional`: no `-1`, `""`, `NSNotFound` or other sentinel stands for absence, or the code says why
- `should-unwrap-safely`: optionals with a possible `nil` are handled, for example unwrapped with `if let`, `guard let` or optional chaining, and not unwrapped by force, or the code says why
- `should-guard-for-early-exit`: early exits use `guard`
- `should-not-declare-implicitly-unwrapped-optionals`: every new implicitly unwrapped optional is set during class initialization or the UI lifecycle and is not set back to `nil`, or the code says why
- `should-keep-outlets-private`: every `@IBOutlet` is `private`, or the code says why
- `should-not-force-unwrap`: every `!`, `try!` and `as!` marks a programmer error or corrupted state, or the code says why
- `should-comment-force-unwrap-invariant`: every force unwrap and force cast has a comment that describes its invariant, or its safety is recorded elsewhere in the code
- `should-prefer-precondition-for-unrecoverable-failure`: every detected unrecoverable condition calls a `precondition` function, or `fatalError` where its message is dynamic
- `must-mark-throws-and-try`: the code compiles with every throwing call marked `try` and every function that lets an error propagate marked `throws`
- `may-return-optional-for-single-obvious-failure`: every function that returns an optional for a failure has one obvious failure or a natural `nil`
- `should-model-related-failures-as-an-enum`: related failures are cases of one `enum` conforming to `Error`, or a structure where they share data
- `should-throw-plain-error`: functions throw plain `Error` unless the typed-throws case applies, and every `throws(SomeError)` is in dependency-free code that is embedded, otherwise constrained or avoiding allocation, is for an error internal to a library's module or package that always handles it, or only carries a generic closure's forwarded errors
- `should-pick-catch-try-or-propagate`: every `try?` is where the failure reason does not matter, and other errors are caught or propagated
- `must-make-do-catch-exhaustive`: every `do`/`catch` is exhaustive or sits in an enclosing `do`/`catch` or a throwing function
- `should-prefer-exhaustive-enum-catches`: catches over a known error enum match its cases rather than a catch-all, or the code says why
- `should-defer-cleanup`: cleanup that must run on every exit is in `defer`
- `should-use-narrowest-access-level`: every declaration has the narrowest access level that works, and every `public` member belongs to the interface
- `should-omit-internal-keyword`: no declaration spells out `internal`, or the repository's lint configuration asks for it
- `must-mark-interface-members-public`: every member the interface needs is marked `public`, shown by code outside the module that compiles against it
- `must-not-expose-more-restricted-types`: no declaration exposes a type with a more restrictive level than its own
- `should-declare-own-conformance-in-one-of-two-places`: every conformance of the module's own type is in an extension of its own or on the type's declaration, or the code says why
- `must-use-extension-for-conditional-conformance`: every conditional conformance is in an extension
- `must-keep-synthesized-and-sendable-conformance-in-type-file`: every synthesized and every checked `Sendable` conformance is in the type's own file
- `should-not-declare-retroactive-conformances`: no `@retroactive` conformance is declared, or the code says why
- `must-keep-in-declaration-what-extensions-cannot-hold`: no extension declares a stored instance property or its observer, or a class's designated initializer or deinitializer
- `should-keep-required-init-in-class-definition`: every initializer a protocol requires of a non-final class is `required` in the class definition
- `should-keep-objc-members-out-of-generic-extensions`: no extension of a generic class holds an `@objc` member
- `must-keep-private-access-in-type-file`: every extension that uses a `private` member of its type is in the type's file
- `must-declare-overridable-members-in-class`: every overridden member is declared in its class or exposed to Objective-C
- `should-keep-one-main-type-per-file`: every file holds one main top-level type, or the code says why
- `may-keep-small-related-types-beside-main-type`: every further type in a file is a delegate protocol, a small helper or one of a group of small related types
- `should-name-file-for-main-type`: every file is named for its main type or as `Type+Protocol.swift` for a conformance, or the code says why
- `should-follow-strict-concurrency-guideline`: the code builds under Swift 6 strict concurrency, following that guideline, or the code says why not, such as a module still at an earlier stage that guideline allows
- `should-pass-repository-lint-and-tests`: lint and tests pass under the repository's own configuration

## Rationale

This section is informative: it gives the evidence behind the rules, its limits and the conditions under which departing from a rule makes sense.

- **Why these rules.** Value types keep a change local, and honest optionals, typed failure and narrow access let the compiler find bugs before the code runs: a throwing call without `try`, an error nobody handles, a type exposed above its access level, a new case in a known error enum and, in the Swift 6 language mode, a data race. Keeping them in one index guideline gives a reader (human or agent) a single place to start and the links to everything else Swift-specific. Naming the rules lets a reviewer check them quickly and spend attention on design.
- **Types.** Apple's guidance is to choose structures by default. Value semantics keep a change local: a copy changed in one place is not visible elsewhere unless the code passes it back. Apple reserves classes for Objective-C interoperability and identity, and prefers protocols to a new inheritance relationship. The language guide and Kodeco say always to use `let` for a value that will not change, and LinkedIn prefers it whenever possible; the rule recommends it, since a `var` is right where mutation is the point. The advice on `final` is not unanimous: Airbnb makes it the default, LinkedIn warns that care is needed in libraries, and Kodeco calls it optional in tutorials.
- **Optionals.** The language guide directs code to an optional when a value can be absent, and Google avoids sentinels; neither forbids them, and the compiler cannot find them, so the rule recommends and does not require. Binding and chaining are the ways the sources name to handle a possible `nil`, not the only ones; what the rule advises against is unwrapping it by force. A `nil` that means a programmer error is the exception, and `should-not-force-unwrap` covers it.
- **Force operators.** The language guide gives `!` a legitimate use, a `nil` that means a programmer error or corrupted state. Google and swift-format strongly discourage it and ask for a comment, LinkedIn alone rules it out, and Paul Hudson keeps it for code that is guaranteed safe, not 99% likely to be. The tools differ too: SwiftLint turns on its rules against `as!` and `try!` by default and leaves the rules on `!` and implicitly unwrapped optionals off, and swift-format leaves its rules on `!`, `try!` and implicitly unwrapped optionals off.
- **Preconditions.** `preconditionFailure` prints its message only in playgrounds and debug (`-Onone`) builds and stops a release (`-O`) build without it. Under `-Ounchecked` the optimizer may assume it is never called.
- **Implicitly unwrapped optionals and outlets.** The language guide names class initialization as their main use and warns against them where the value may become `nil` later; Google and Airbnb avoid them where possible, and Google allows them during a UI lifecycle. Private outlets rest on one SwiftLint rule that is off by default. No source was found for documenting where an injected value is set, so no rule asks for it.
- **Throwing.** The compiler requires `try` and handling or propagation. It does not require a function that can fail to throw, and Google and LinkedIn return an optional for a single obvious failure. SE-0413 calls plain `throws` the better default for most Swift code and warns that a typed throw chosen for today's single error limits how the API can evolve. No source was found that allows typed throws only where the error type is a stable, closed set that is part of the design, so the rule names the proposal's three cases instead.
- **Handling.** In one of two apps studied in 2016, `try?` was used 246 times and 124 of them threw the result away; that shows the misuse exists, not how common it is. A 2018 study of 2,733 projects found generic catch handlers common and developer-defined error types rare. A switch over a caught error finds new cases only when the thrown type is known, so with plain `throws` a general clause is still needed. Deferred blocks run in reverse order of appearance and cannot exit their scope.
- **Access levels.** Airbnb asks for the strictest level possible, and LinkedIn and Kodeco prefer `private` to `fileprivate`. The default is `internal`. All three guides leave the word out. The members of a `public` type are `internal` unless marked. The compiler catches an interface member that is not marked `public`, but not a needless `public`.
- **Conformances.** The sources truly split on where a type's own conformance goes, and the rule names both sides and settles neither. Kodeco keeps the protocol's methods grouped in an extension; Mozilla finds that extensions scatter a class's conformances through the file. SwiftLint's rule against same-file grouping extensions is off by default. The MUST rules on conditional, synthesized and checked `Sendable` conformances are facts of the language whichever side is chosen. Conforming another module's type to another module's protocol draws a compiler warning that can be silenced, so it is discouraged, not forbidden.
- **Extensions.** The compiler's own error messages also stand behind the rules on `required` initializers and `@objc` members. Those two are stated as recommendations because the quoted messages cover less than the research claims drawn from them.
- **Files.** Google and swift-protobuf describe one top-level type per file as a general habit with exceptions, the language guide calls it common and allows several, and SwiftLint's rule for it is off by default. Jordan Rose rejects a rigid version, because it pushes helpers from `fileprivate` to `internal`; the helper-type exception answers that. No measured evidence was found that the layout reduces defects or reading time, so it is a convention. The file names are Google's patterns; SwiftLint's `file_name` rule is off by default and asks only that the name match a type or extension in the file, so another matching name can be reasonable.
- **Lint and tests.** The Swift project requires contributed code to pass its test suites, which is an example of the practice and not a rule for all Swift code. A SwiftLint opt-in rule does nothing until the repository's own configuration turns it on.

## References

The strict-concurrency guideline below is normative, because `should-follow-strict-concurrency-guideline` asks code to follow it; every other reference is informative.

### Related Swift guidelines

- Adopt Swift 6 strict concurrency incrementally ([adc.guideline.implementing.concurrency.swift6-strict-concurrency](cookbook:344b69da-c901-4650-b49d-c2df0234103b)) for actors, `Sendable` and isolation.
- Swift Testing ([adc.guideline.implementing.testing.swift-testing](cookbook:2f199ad0-218e-41fe-b793-be7e8657f197)) for writing tests.
- [adc.guideline.implementing.code-quality.linting](cookbook:775da457-30c7-47de-b179-0fae8a8b779d) for the lint configuration.
- [adc.guideline.implementing.ui.previews](cookbook:40ba1017-cec3-42f0-bd89-63a29eb3dd4d) for UI previews.
- [adc.guideline.implementing.platform-integration.prefer-explicit-apple-apis](cookbook:095b33a1-2835-4ed5-bf01-f1e492148819) for the choice of UI framework, and AppKit and UIKit patterns ([adc.guideline.implementing.ui.appkit-and-uikit-patterns](cookbook:8aa22a6b-2328-4a2d-8fe3-53c339390808)) for using them.
- [adc.guideline.implementing.language.objective-c](cookbook:7c8d5c06-af21-41f1-86db-ed5809c2d38d) when Swift and Objective-C share a target.
- Xcode project hygiene ([adc.guideline.implementing.code-quality.xcode-project-hygiene](cookbook:187a80eb-e2e5-4a6c-8d14-aa591840abe6)) for project settings.

### Sources

- Apple Developer Documentation: [Choosing Between Structures and Classes](https://developer.apple.com/documentation/swift/choosing-between-structures-and-classes); [Addressing crashes from Swift runtime errors](https://developer.apple.com/documentation/xcode/addressing-crashes-from-swift-runtime-errors); [preconditionFailure(_:file:line:)](https://developer.apple.com/documentation/swift/preconditionfailure(_:file:line:)); [Error](https://developer.apple.com/documentation/swift/error); [Sendable](https://developer.apple.com/documentation/swift/sendable)
- Swift project: [The Swift Programming Language: Structures and Classes](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ClassesAndStructures.md); [The Swift Programming Language: The Basics](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/TheBasics.md); [Writing High-Performance Swift Code](https://raw.githubusercontent.com/swiftlang/swift/main/docs/OptimizationTips.rst); [The Swift Programming Language: Control Flow](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ControlFlow.md); [swift-format Lint and Format Rules](https://raw.githubusercontent.com/swiftlang/swift-format/main/Documentation/RuleDocumentation.md); [DiagnosticsSema.def](https://raw.githubusercontent.com/swiftlang/swift/main/include/swift/AST/DiagnosticsSema.def); [The Swift Programming Language: Error Handling](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/ErrorHandling.md); [SE-0413: Typed throws](https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0413-typed-throws.md); [The Swift Programming Language: Access Control](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/AccessControl.md); [SE-0386: New access modifier: package](https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0386-package-access-modifier.md); [Swift 6 Concurrency Migration Guide: Data Race Safety](https://raw.githubusercontent.com/swiftlang/swift-migration-guide/main/Guide.docc/DataRaceSafety.md); [Contributing](https://www.swift.org/contributing/); [RuleRegistry+Generated.swift](https://raw.githubusercontent.com/swiftlang/swift-format/main/Sources/SwiftFormat/Core/RuleRegistry+Generated.swift); [The Swift Programming Language: Extensions](https://raw.githubusercontent.com/swiftlang/swift-book/main/TSPL.docc/LanguageGuide/Extensions.md); [SE-0185: Synthesizing Equatable and Hashable conformance](https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0185-synthesize-equatable-hashable.md); [SE-0169: Improve Interaction Between private Declarations and Extensions](https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0169-improve-interaction-between-private-declarations-and-extensions.md); [SE-0364: Warning for Retroactive Conformances of External Types](https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0364-retroactive-conformance-warning.md)
- Kodeco: [The Official Kodeco Swift Style Guide](https://raw.githubusercontent.com/kodecocodes/swift-style-guide/main/README.markdown)
- LinkedIn: [LinkedIn's Official Swift Style Guide](https://raw.githubusercontent.com/linkedin/swift-style-guide/master/README.md)
- Airbnb: [Airbnb Swift Style Guide](https://raw.githubusercontent.com/airbnb/swift/master/README.md)
- Google: [Swift Style Guide](https://raw.githubusercontent.com/google/swift/gh-pages/index.md)
- Hacking with Swift: [When should you force unwrap optionals in Swift?](https://www.hackingwithswift.com/books/understanding-swift/when-should-you-force-unwrap-optionals-in-swift); [When should you use optional try?](https://www.hackingwithswift.com/books/understanding-swift/when-should-you-use-optional-try)
- SwiftLint: [Private Outlets (private_outlet)](https://realm.github.io/SwiftLint/private_outlet.html); [SwiftLint README](https://raw.githubusercontent.com/realm/SwiftLint/main/README.md); [Force Cast (force_cast)](https://realm.github.io/SwiftLint/force_cast.html); [Force Try (force_try)](https://realm.github.io/SwiftLint/force_try.html); [Force Unwrapping (force_unwrapping)](https://realm.github.io/SwiftLint/force_unwrapping.html); [Implicitly Unwrapped Optional (implicitly_unwrapped_optional)](https://realm.github.io/SwiftLint/implicitly_unwrapped_optional.html); [No Grouping Extension (no_grouping_extension)](https://realm.github.io/SwiftLint/no_grouping_extension.html); [One Declaration per File (one_declaration_per_file)](https://realm.github.io/SwiftLint/one_declaration_per_file.html); [File Name (file_name)](https://realm.github.io/SwiftLint/file_name.html)
- fernandocastor.github.io: [Usage of Swift error handling](https://fernandocastor.github.io/general/2016/05/19/usage-of-swift-error-handling.html)
- MSR 2018: [How Swift Developers Handle Errors](https://2018.msrconf.org/details/msr-2018-papers/23/How-Swift-Developers-Handle-Errors)
- Mozilla (firefox-ios wiki): [When To Use Extensions](https://github.com/mozilla-mobile/firefox-ios/wiki/When-To-Use-Extensions)
- Apple (swift-protobuf): [SwiftProtobuf Style Guidelines](https://raw.githubusercontent.com/apple/swift-protobuf/main/Documentation/STYLE_GUIDELINES.md)
- Swift Forums: [One type per file: helpful or harmful?](https://forums.swift.org/t/one-type-per-file-helpful-or-harmful/70524)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.1 | 2026-11-19 | Mike Fullerton | Devteam's review text moved in (R7) |
| 1.1.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.2 | 2026-11-19 | Mike Fullerton | Fold guidelines/reviewing/language/swift into this topic; its text this lacked added unroled as introduction, types, optionals-2, errors, access-control-2, linked-reviews, why-this-matters-2 |
| 1.0.1 | 2026-11-07 | Mike Fullerton | State the rules with RFC 2119 keywords |
| 1.0.0 | 2026-10-09 | Mike Fullerton | Initial creation |
