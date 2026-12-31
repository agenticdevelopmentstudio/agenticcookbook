
Review changed Swift against the rules above, then against the guidelines it links for concurrency, testing and lint.

- `should-start-with-value-types`: A new class has a stated reason: identity, Objective-C interoperability or required inheritance. Otherwise it should be a struct or enum. Structs, enums and protocols are preferred.
- `should-prefer-let`: a `var` where nothing mutates it, or a mutable property that could be `let`.
- `should-share-behavior-with-protocols`: Behavior is shared with protocols and extensions, not with a base class.
- `should-mark-classes-final`: Classes are `final` unless subclassing is designed.
- `should-model-absence-with-optional`: a sentinel value, such as `-1`, `""` or `NSNotFound`, where an optional fits.
- `should-guard-for-early-exit`: `guard` is used for early exit.
- `should-not-declare-implicitly-unwrapped-optionals`: a new implicitly unwrapped optional outside class initialization and the UI lifecycle, or one that can become `nil` later.
- `should-keep-outlets-private`: an outlet that other types can reach.
- `should-not-force-unwrap`: a new `!`, `try!` or `as!` on a value that is only very likely to be there, or whose failure the program could recover from; a possible `nil` taken by force rather than handled, for example with `if let`, `guard let` or chaining.
- `should-comment-force-unwrap-invariant`: a new `!` or `as!` without a comment that says what makes it safe, or why a failure is a programmer error.
- `should-prefer-precondition-for-unrecoverable-failure`: a precondition whose dynamic message someone expects to read in a release crash report.
- `must-mark-throws-and-try`: a throwing call without `try`, or an error leaving a function that is not marked `throws`.
- `may-return-optional-for-single-obvious-failure`: an optional result that hides several different reasons for failure.
- `should-model-related-failures-as-an-enum`: Related failures are an enum that conforms to `Error`, or a structure where they share data.
- `should-throw-plain-error`: Typed throws appear only in dependency-free code that runs in a constrained environment or cannot allocate memory, for an internal error that stays inside a module or package that always handles it, or in generic code that only forwards the errors of the caller's components.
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

