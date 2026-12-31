--- draft-2.md
+++ draft.md
@@ -103,14 +103,13 @@
 ### Optionals
 
 - **should-model-absence-with-optional**: A value that can be absent SHOULD have an `Optional` type rather than a sentinel value, which the type system cannot tell from a valid result. (claims: optional-models-absence, google-avoids-sentinels)
-- **should-unwrap-safely**: Code SHOULD handle a possible `nil` rather than unwrap it by force, for example with optional binding (`if let` or `guard let`) or optional chaining. (claim: unwrap-with-binding-or-chaining)
 - **should-guard-for-early-exit**: Code SHOULD use `guard` for early exit so the main path is not indented. (claim: guard-for-early-exit)
 - **should-not-declare-implicitly-unwrapped-optionals**: Code SHOULD NOT declare an implicitly unwrapped optional (`Type!`), except for a value that is set during class initialization or the UI lifecycle, such as an outlet, and does not become `nil` again. (claims: iuo-avoid-with-lifecycle-exceptions, iuo-used-in-class-initialization, linkedin-bans-force-operators, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
 - **should-keep-outlets-private**: An `@IBOutlet` SHOULD be `private`; this does not reach a property that another object sets from outside, such as one a calling view controller sets. (claims: outlets-private-opt-in, injected-iuo-set-by-other-object)
 
 ### Failures that stop the program
 
-- **should-not-force-unwrap**: Code SHOULD NOT force-unwrap (`!`), force-cast (`as!`) or force-try (`try!`), except where a failure can only mean a programmer error or corrupted state from which the program cannot recover. (claims: force-unwrap-for-unrecoverable-failure, force-unwrap-discouraged-not-banned, linkedin-bans-force-operators, expert-force-unwrap-only-when-certain, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
+- **should-not-force-unwrap**: Code SHOULD NOT force-unwrap (`!`), force-cast (`as!`) or force-try (`try!`), except where a failure can only mean a programmer error or corrupted state from which the program cannot recover. A possible `nil` is handled instead, for example unwrapped with optional binding (`if let` or `guard let`) or optional chaining. (claims: unwrap-with-binding-or-chaining, force-unwrap-for-unrecoverable-failure, force-unwrap-discouraged-not-banned, linkedin-bans-force-operators, expert-force-unwrap-only-when-certain, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
 - **should-comment-force-unwrap-invariant**: A force unwrap or force cast that stays in the code SHOULD carry a comment that describes the invariant that makes it safe. (claim: force-unwrap-discouraged-not-banned)
 - **should-prefer-precondition-for-unrecoverable-failure**: Code that detects an unrecoverable condition SHOULD stop with a `precondition` function, such as `preconditionFailure`, or with `fatalError` when the message is dynamic, since a release build's crash report does not carry a precondition's message. (claims: unrecoverable-prefer-precondition, precondition-message-debug-only)
 
@@ -243,17 +242,16 @@
 - `should-share-behavior-with-protocols`: Behavior is shared with protocols and extensions, not with a base class.
 - `should-mark-classes-final`: Classes are `final` unless subclassing is designed.
 - `should-model-absence-with-optional`: a sentinel value, such as `-1`, `""` or `NSNotFound`, where an optional fits.
-- `should-unwrap-safely`: optionals with a possible `nil` unwrapped by force rather than handled, for example unwrapped with `if let`, `guard let` or chaining.
 - `should-guard-for-early-exit`: `guard` is used for early exit.
 - `should-not-declare-implicitly-unwrapped-optionals`: a new implicitly unwrapped optional outside class initialization and the UI lifecycle, or one that can become `nil` later.
 - `should-keep-outlets-private`: an outlet that other types can reach.
-- `should-not-force-unwrap`: a new `!`, `try!` or `as!` on a value that is only very likely to be there, or whose failure the program could recover from.
+- `should-not-force-unwrap`: a new `!`, `try!` or `as!` on a value that is only very likely to be there, or whose failure the program could recover from; a possible `nil` taken by force rather than handled, for example with `if let`, `guard let` or chaining.
 - `should-comment-force-unwrap-invariant`: a new `!` or `as!` without a comment that says what makes it safe, or why a failure is a programmer error.
 - `should-prefer-precondition-for-unrecoverable-failure`: a precondition whose dynamic message someone expects to read in a release crash report.
 - `must-mark-throws-and-try`: a throwing call without `try`, or an error leaving a function that is not marked `throws`.
 - `may-return-optional-for-single-obvious-failure`: an optional result that hides several different reasons for failure.
 - `should-model-related-failures-as-an-enum`: Related failures are an enum that conforms to `Error`, or a structure where they share data.
-- `should-throw-plain-error`: Typed throws appear only in dependency-free code that is constrained or cannot allocate memory, for an error that stays inside a module or package that always handles it, or in generic code that only forwards the caller's errors.
+- `should-throw-plain-error`: Typed throws appear only in dependency-free code that runs in a constrained environment or cannot allocate memory, for an internal error that stays inside a module or package that always handles it, or in generic code that only forwards the errors of the caller's components.
 - `should-pick-catch-try-or-propagate`: `try?` is used only where the reason for failure is irrelevant, and a swallowed error is not hiding a real problem. A discarded `let _ = try?` deserves a second look.
 - `must-make-do-catch-exhaustive`, `should-prefer-exhaustive-enum-catches`: a `do`/`catch` that is neither exhaustive nor in a throwing function, or a catch-all where a switch over the error enum would catch new cases.
 - `should-defer-cleanup`: Cleanup that must always run is in `defer`.
@@ -282,17 +280,16 @@
 - `should-share-behavior-with-protocols`: whether shared behavior uses protocols and extensions rather than class inheritance
 - `should-mark-classes-final`: whether every class not designed for subclassing is `final`
 - `should-model-absence-with-optional`: whether any sentinel value stands in for absence
-- `should-unwrap-safely`: whether optionals with a possible `nil` are handled, for example unwrapped with `if let`, `guard let` or chaining, rather than unwrapped by force
 - `should-guard-for-early-exit`: whether early exits use `guard`
 - `should-not-declare-implicitly-unwrapped-optionals`: whether new code declares an implicitly unwrapped optional outside class initialization and the UI lifecycle
 - `should-keep-outlets-private`: whether each outlet is `private`
-- `should-not-force-unwrap`: whether any `!`, `try!` or `as!` appears where failure is not a programmer error or corrupted state
+- `should-not-force-unwrap`: whether any `!`, `try!` or `as!` appears where failure can mean anything but a programmer error or corrupted state from which the program cannot recover, and whether optionals with a possible `nil` are handled instead, for example unwrapped with `if let`, `guard let` or chaining
 - `should-comment-force-unwrap-invariant`: whether each force unwrap and force cast has a comment that describes its invariant
 - `should-prefer-precondition-for-unrecoverable-failure`: whether each detected unrecoverable condition stops with a precondition, or with `fatalError` where the message is dynamic
 - `must-mark-throws-and-try`: whether every throwing call is marked `try` and every function that lets an error propagate is `throws`
 - `may-return-optional-for-single-obvious-failure`: whether each optional result that stands for a failure has one obvious failure or a natural `nil`
 - `should-model-related-failures-as-an-enum`: whether related failures are an `enum` conforming to `Error`, or a structure where they share data
-- `should-throw-plain-error`: whether functions throw plain `Error` by default, and whether each typed throw is in dependency-free code that is constrained or cannot allocate memory, is for an error that stays inside a module or package that always handles it, or only forwards the errors of a generic caller's components
+- `should-throw-plain-error`: whether functions throw plain `Error` by default, and whether each typed throw is in dependency-free code that runs in a constrained environment or cannot allocate memory, is for an internal error that stays inside a module or package that always handles it, or is in generic code that only forwards the errors of the caller's components
 - `should-pick-catch-try-or-propagate`: whether each error is caught, turned into an optional only when the reason does not matter, or propagated to a better-placed caller
 - `must-make-do-catch-exhaustive`: whether every `do`/`catch` is exhaustive or sits in an enclosing `do`/`catch` or a throwing function
 - `should-prefer-exhaustive-enum-catches`: whether catches of a known error enum switch over the error enum rather than using a catch-all
@@ -323,17 +320,16 @@
 - `should-share-behavior-with-protocols`: behavior shared across structures uses protocols and protocol extensions, with no base class for it
 - `should-mark-classes-final`: every class is `final` unless a subclass is part of the design
 - `should-model-absence-with-optional`: no `-1`, `""`, `NSNotFound` or other sentinel stands for absence, or the code says why
-- `should-unwrap-safely`: optionals with a possible `nil` are handled, for example unwrapped with `if let`, `guard let` or optional chaining, and not unwrapped by force, or the code says why
 - `should-guard-for-early-exit`: early exits use `guard`
 - `should-not-declare-implicitly-unwrapped-optionals`: every new implicitly unwrapped optional is set during class initialization or the UI lifecycle and is not set back to `nil`, or the code says why
 - `should-keep-outlets-private`: every `@IBOutlet` is `private`, or the code says why
-- `should-not-force-unwrap`: every `!`, `try!` and `as!` marks a programmer error or corrupted state, or the code says why
+- `should-not-force-unwrap`: every `!`, `try!` and `as!` marks a failure that can only mean a programmer error or corrupted state from which the program cannot recover, and optionals with a possible `nil` are handled instead, for example unwrapped with `if let`, `guard let` or optional chaining, or the code says why
 - `should-comment-force-unwrap-invariant`: every force unwrap and force cast has a comment that describes its invariant, or its safety is recorded elsewhere in the code
 - `should-prefer-precondition-for-unrecoverable-failure`: every detected unrecoverable condition calls a `precondition` function, or `fatalError` where its message is dynamic
 - `must-mark-throws-and-try`: the code compiles with every throwing call marked `try` and every function that lets an error propagate marked `throws`
 - `may-return-optional-for-single-obvious-failure`: every function that returns an optional for a failure has one obvious failure or a natural `nil`
 - `should-model-related-failures-as-an-enum`: related failures are cases of one `enum` conforming to `Error`, or a structure where they share data
-- `should-throw-plain-error`: functions throw plain `Error` unless the typed-throws case applies, and every `throws(SomeError)` is in dependency-free code that is embedded, otherwise constrained or avoiding allocation, is for an error internal to a library's module or package that always handles it, or only carries a generic closure's forwarded errors
+- `should-throw-plain-error`: functions throw plain `Error` unless the typed-throws case applies, and every `throws(SomeError)` is in dependency-free code that runs in a constrained environment, such as embedded code, or cannot allocate memory, is for an internal error, of a library or an app, that stays inside a module or package that always handles it, or is in generic code that only forwards the errors of the caller's components, such as a closure parameter
 - `should-pick-catch-try-or-propagate`: every `try?` is where the failure reason does not matter, and other errors are caught or propagated
 - `must-make-do-catch-exhaustive`: every `do`/`catch` is exhaustive or sits in an enclosing `do`/`catch` or a throwing function
 - `should-prefer-exhaustive-enum-catches`: catches over a known error enum match its cases rather than a catch-all, or the code says why
@@ -363,8 +359,8 @@
 
 - **Why these rules.** Value types keep a change local, and honest optionals, typed failure and narrow access let the compiler find bugs before the code runs: a throwing call without `try`, an error nobody handles, a type exposed above its access level, a new case in a known error enum and, in the Swift 6 language mode, a data race. Keeping them in one index guideline gives a reader (human or agent) a single place to start and the links to everything else Swift-specific. Naming the rules lets a reviewer check them quickly and spend attention on design.
 - **Types.** Apple's guidance is to choose structures by default. Value semantics keep a change local: a copy changed in one place is not visible elsewhere unless the code passes it back. Apple reserves classes for Objective-C interoperability and identity, and prefers protocols to a new inheritance relationship. The language guide and Kodeco say always to use `let` for a value that will not change, and LinkedIn prefers it whenever possible; the rule recommends it, since a `var` is right where mutation is the point. The advice on `final` is not unanimous: Airbnb makes it the default, LinkedIn warns that care is needed in libraries, and Kodeco calls it optional in tutorials.
-- **Optionals.** The language guide directs code to an optional when a value can be absent, and Google avoids sentinels; neither forbids them, and the compiler cannot find them, so the rule recommends and does not require. Binding and chaining are the ways the sources name to handle a possible `nil`, not the only ones; what the rule advises against is unwrapping it by force. A `nil` that means a programmer error is the exception, and `should-not-force-unwrap` covers it.
-- **Force operators.** The language guide gives `!` a legitimate use, a `nil` that means a programmer error or corrupted state. Google and swift-format strongly discourage it and ask for a comment, LinkedIn alone rules it out, and Paul Hudson keeps it for code that is guaranteed safe, not 99% likely to be. The tools differ too: SwiftLint turns on its rules against `as!` and `try!` by default and leaves the rules on `!` and implicitly unwrapped optionals off, and swift-format leaves its rules on `!`, `try!` and implicitly unwrapped optionals off.
+- **Optionals.** The language guide directs code to an optional when a value can be absent, and Google avoids sentinels; neither forbids them, and the compiler cannot find them, so the rule recommends and does not require.
+- **Force operators.** The language guide gives `!` a legitimate use, a `nil` that means a programmer error or corrupted state. Google and swift-format strongly discourage it and ask for a comment, LinkedIn alone rules it out, and Paul Hudson keeps it for code that is guaranteed safe, not 99% likely to be. Binding and chaining are the ways the sources name to handle a possible `nil`, not the only ones. The tools differ too: SwiftLint turns on its rules against `as!` and `try!` by default and leaves the rules on `!` and implicitly unwrapped optionals off, and swift-format leaves its rules on `!`, `try!` and implicitly unwrapped optionals off.
 - **Preconditions.** `preconditionFailure` prints its message only in playgrounds and debug (`-Onone`) builds and stops a release (`-O`) build without it. Under `-Ounchecked` the optimizer may assume it is never called.
 - **Implicitly unwrapped optionals and outlets.** The language guide names class initialization as their main use and warns against them where the value may become `nil` later; Google and Airbnb avoid them where possible, and Google allows them during a UI lifecycle. Private outlets rest on one SwiftLint rule that is off by default. No source was found for documenting where an injected value is set, so no rule asks for it.
 - **Throwing.** The compiler requires `try` and handling or propagation. It does not require a function that can fail to throw, and Google and LinkedIn return an optional for a single obvious failure. SE-0413 calls plain `throws` the better default for most Swift code and warns that a typed throw chosen for today's single error limits how the API can evolve. No source was found that allows typed throws only where the error type is a stable, closed set that is part of the design, so the rule names the proposal's three cases instead.
