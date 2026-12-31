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
summary: "The Swift language rules this cookbook expects (value types, optionals, error handling, access control) and an index of the Swift concurrency, testing, lint and preview guidelines."
platforms:
  - ios
  - macos
languages:
  - swift
tags:
  - language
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
  - 7c8d5c06-af21-41f1-86db-ed5809c2d38d
  - 8aa22a6b-2328-4a2d-8fe3-53c339390808
  - a7ce3621-2fed-478f-8767-b186014c5923
  - 51e1f37a-919e-4e42-b439-ffdf0c2ef2e8
references:
  - https://developer.apple.com/documentation/swift/choosing-between-structures-and-classes
  - https://docs.swift.org/swift-book/documentation/the-swift-programming-language/errorhandling/
  - https://docs.swift.org/swift-book/documentation/the-swift-programming-language/accesscontrol/
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-19"
triggers:
  - new-module
  - refactor
  - error-handling
---

This is the entry point for Swift work. It states the language rules that apply to all Swift code and links the guidelines that cover the rest.

## Rules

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
## What a reviewer looks for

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
## A complete review must establish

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
## A build must establish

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
## Why this matters

Value types, honest optionals, typed failure and narrow access are what let the compiler find bugs that other languages find in production. Keeping them in one index guideline gives a reader (human or agent) a single place to start and the links to everything else Swift-specific.

## Why a review checklist

Most Swift review comments repeat the same four themes. Naming them lets a reviewer check them quickly and spend attention on design.

## Related Swift guidelines

- Adopt Swift 6 strict concurrency incrementally ([adc.guideline.implementing.concurrency.swift6-strict-concurrency](cookbook:344b69da-c901-4650-b49d-c2df0234103b)) for actors, `Sendable` and isolation.
- Swift Testing ([adc.guideline.implementing.testing.swift-testing](cookbook:2f199ad0-218e-41fe-b793-be7e8657f197)) for writing tests.
- [adc.guideline.implementing.code-quality.linting](cookbook:775da457-30c7-47de-b179-0fae8a8b779d) for the lint configuration.
- [adc.guideline.implementing.ui.previews](cookbook:40ba1017-cec3-42f0-bd89-63a29eb3dd4d) for UI previews.
- Use AppKit and UIKit, not SwiftUI ([adc.guideline.implementing.platform-integration.prefer-explicit-apple-apis](cookbook:095b33a1-2835-4ed5-bf01-f1e492148819)) for the choice of UI framework, and AppKit and UIKit patterns ([adc.guideline.implementing.ui.appkit-and-uikit-patterns](cookbook:8aa22a6b-2328-4a2d-8fe3-53c339390808)) for using them.
- [adc.guideline.implementing.language.objective-c](cookbook:7c8d5c06-af21-41f1-86db-ed5809c2d38d) when Swift and Objective-C share a target.
- Xcode project hygiene ([adc.guideline.implementing.code-quality.xcode-project-hygiene](cookbook:187a80eb-e2e5-4a6c-8d14-aa591840abe6)) for project settings.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.1 | 2026-11-19 | Mike Fullerton | Devteam's review text moved in (R7) |
| 1.1.0 | 2026-11-19 | Mike Fullerton | Roles on parts; named rules; reviewer and build bars written from its own rules |
| 1.0.2 | 2026-11-19 | Mike Fullerton | Fold guidelines/reviewing/language/swift into this topic; its text this lacked added unroled as introduction, types, optionals-2, errors, access-control-2, linked-reviews, why-this-matters-2 |
| 1.0.1 | 2026-11-07 | Mike Fullerton | State the rules with RFC 2119 keywords |
| 1.0.0 | 2026-10-09 | Mike Fullerton | Initial creation |
