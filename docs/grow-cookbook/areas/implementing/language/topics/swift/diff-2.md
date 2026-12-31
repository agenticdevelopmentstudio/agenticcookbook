--- draft-1.md
+++ draft.md
@@ -103,7 +103,7 @@
 ### Optionals
 
 - **should-model-absence-with-optional**: A value that can be absent SHOULD have an `Optional` type rather than a sentinel value, which the type system cannot tell from a valid result. (claims: optional-models-absence, google-avoids-sentinels)
-- **should-unwrap-safely**: Code SHOULD unwrap with `if let`, `guard let`, optional chaining or `??`. (claim: unwrap-with-binding-or-chaining)
+- **should-unwrap-safely**: Code SHOULD handle a possible `nil` rather than unwrap it by force, for example with optional binding (`if let` or `guard let`) or optional chaining. (claim: unwrap-with-binding-or-chaining)
 - **should-guard-for-early-exit**: Code SHOULD use `guard` for early exit so the main path is not indented. (claim: guard-for-early-exit)
 - **should-not-declare-implicitly-unwrapped-optionals**: Code SHOULD NOT declare an implicitly unwrapped optional (`Type!`), except for a value that is set during class initialization or the UI lifecycle, such as an outlet, and does not become `nil` again. (claims: iuo-avoid-with-lifecycle-exceptions, iuo-used-in-class-initialization, linkedin-bans-force-operators, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
 - **should-keep-outlets-private**: An `@IBOutlet` SHOULD be `private`; this does not reach a property that another object sets from outside, such as one a calling view controller sets. (claims: outlets-private-opt-in, injected-iuo-set-by-other-object)
@@ -119,7 +119,7 @@
 - **must-mark-throws-and-try**: Each call that can throw MUST be marked `try`, and a function that lets an error propagate to its caller MUST be marked `throws`. (claim: try-and-handling-enforced)
 - **may-return-optional-for-single-obvious-failure**: A function that can fail MAY return an `Optional` instead of throwing when it has one obvious way to fail or when `nil` is the natural meaning of the result. (claim: optional-for-single-obvious-failure)
 - **should-model-related-failures-as-an-enum**: Errors are values of a type that conforms to `Error`; related failures SHOULD be modeled as an `enum`, or as a structure when the errors share common data. (claims: errors-as-enum, msr-generic-catch-common)
-- **should-throw-plain-error**: A throwing function SHOULD throw plain `Error`, and use typed throws (`throws(MyError)`) only where the error type is a stable, closed set, not merely the one kind of error thrown today: dependency-free code for a constrained environment such as embedded code that cannot allocate memory, an error that stays inside a module or package that always handles it, or generic code that only forwards the errors of the caller's components, such as a closure parameter. (claims: untyped-throws-default, typed-throws-three-cases, typed-throws-single-error-temptation)
+- **should-throw-plain-error**: A throwing function SHOULD throw plain `Error`, and use typed throws (`throws(MyError)`) only in one of three cases, not merely because there is one kind of error thrown today: dependency-free code that runs in a constrained environment, such as embedded code, or cannot allocate memory; an internal error that stays inside a module or package that always handles it; or generic code that only forwards the errors of the caller's components, such as a closure parameter. (claims: untyped-throws-default, typed-throws-three-cases, typed-throws-single-error-temptation)
 
 ### Handling errors
 
@@ -137,14 +137,14 @@
 
 ### Where a conformance is declared
 
-- **should-declare-own-conformance-in-one-of-two-places**: A type's own conformance to a protocol SHOULD be declared in one of the two places the sources recommend: in an extension of its own beside the type, which Kodeco prefers and LinkedIn finds cleaner unless a subclass must override the methods, or on the type's declaration with `// MARK: -` comments, which Mozilla asks for and SwiftLint's opt-in rule against same-file grouping extensions points to. (claims: conformance-extension-preferred, conformance-extension-cleaner-unless-overridden, conformance-extension-obscures, swiftlint-no-grouping-extension)
+- **should-declare-own-conformance-in-one-of-two-places**: A type's own conformance to a protocol SHOULD be declared in one of the two places the sources recommend: in an extension of its own, which Kodeco prefers and LinkedIn, writing of one in the same file, finds cleaner unless a subclass must override the methods, or on the type's declaration with `// MARK: -` comments, which Mozilla asks for. SwiftLint's opt-in rule flags an extension that groups a type's code in the type's own file. (claims: conformance-extension-preferred, conformance-extension-cleaner-unless-overridden, conformance-extension-obscures, swiftlint-no-grouping-extension)
 - **must-use-extension-for-conditional-conformance**: A conditional conformance MUST be declared in an extension. (claim: conditional-conformance-needs-extension)
 - **must-keep-synthesized-and-sendable-conformance-in-type-file**: A conformance the compiler synthesizes, such as `Equatable` or `Hashable`, and a checked `Sendable` conformance MUST be declared in the type's own file, on the type or in an extension there. (claims: synthesis-same-file, sendable-same-file)
 - **should-not-declare-retroactive-conformances**: Code SHOULD NOT conform another module's type to another module's protocol, because a second module declaring the same conformance clashes with it. (claim: retroactive-conformance-harm)
 
 ### What an extension cannot hold
 
-- **must-keep-in-declaration-what-extensions-cannot-hold**: The stored properties, property observers, designated initializers and deinitializer a type needs, for a conformance or otherwise, MUST be written in its declaration, not in an extension. (claim: extension-cannot-hold-storage-or-designated-init)
+- **must-keep-in-declaration-what-extensions-cannot-hold**: A type's stored instance properties and their observers, and a class's designated initializers and deinitializer, MUST be written in the type's declaration, not in an extension. (claim: extension-cannot-hold-storage-or-designated-init)
 - **should-keep-required-init-in-class-definition**: An initializer that a protocol requires of a non-final class SHOULD be written as a `required` initializer in the class definition, not in an extension. (claim: required-init-in-class-definition)
 - **should-keep-objc-members-out-of-generic-extensions**: The `@objc` members of a generic class SHOULD be written in the class, not in an extension of it. (claim: objc-members-not-in-generic-extension)
 - **must-keep-private-access-in-type-file**: An extension that uses its type's `private` members MUST be in the same file as the type. (claim: private-reaches-same-file-extensions)
@@ -166,7 +166,7 @@
 This section is informative: it shows how the rules above answer the usual questions of placement, in the order they come up.
 
 1. Name the file for the main type. A small helper type or a delegate protocol can sit beside it, where `fileprivate` still reaches it.
-2. Put everything the type stores, its designated initializers and its deinitializer in the declaration, with any member a subclass overrides.
+2. Put the type's stored instance properties and their observers in the declaration, and for a class also its designated initializers, its deinitializer and any member a subclass overrides.
 3. For each conformance, look first at what the language fixes:
 
 | Conformance or member | Where it goes |
@@ -243,7 +243,7 @@
 - `should-share-behavior-with-protocols`: Behavior is shared with protocols and extensions, not with a base class.
 - `should-mark-classes-final`: Classes are `final` unless subclassing is designed.
 - `should-model-absence-with-optional`: a sentinel value, such as `-1`, `""` or `NSNotFound`, where an optional fits.
-- `should-unwrap-safely`: optionals unwrapped with `if let`, `guard let`, chaining or `??` rather than by force.
+- `should-unwrap-safely`: optionals with a possible `nil` unwrapped by force rather than handled, for example unwrapped with `if let`, `guard let` or chaining.
 - `should-guard-for-early-exit`: `guard` is used for early exit.
 - `should-not-declare-implicitly-unwrapped-optionals`: a new implicitly unwrapped optional outside class initialization and the UI lifecycle, or one that can become `nil` later.
 - `should-keep-outlets-private`: an outlet that other types can reach.
@@ -253,7 +253,7 @@
 - `must-mark-throws-and-try`: a throwing call without `try`, or an error leaving a function that is not marked `throws`.
 - `may-return-optional-for-single-obvious-failure`: an optional result that hides several different reasons for failure.
 - `should-model-related-failures-as-an-enum`: Related failures are an enum that conforms to `Error`, or a structure where they share data.
-- `should-throw-plain-error`: Typed throws appear only where the closed error set is part of the design.
+- `should-throw-plain-error`: Typed throws appear only in dependency-free code that is constrained or cannot allocate memory, for an error that stays inside a module or package that always handles it, or in generic code that only forwards the caller's errors.
 - `should-pick-catch-try-or-propagate`: `try?` is used only where the reason for failure is irrelevant, and a swallowed error is not hiding a real problem. A discarded `let _ = try?` deserves a second look.
 - `must-make-do-catch-exhaustive`, `should-prefer-exhaustive-enum-catches`: a `do`/`catch` that is neither exhaustive nor in a throwing function, or a catch-all where a switch over the error enum would catch new cases.
 - `should-defer-cleanup`: Cleanup that must always run is in `defer`.
@@ -261,11 +261,11 @@
 - `should-omit-internal-keyword`: the word `internal` written on a declaration.
 - `must-mark-interface-members-public`: a member of a `public` type that callers outside the module need and that has no `public`.
 - `must-not-expose-more-restricted-types`: No declaration exposes a type with a lower access level.
-- `should-declare-own-conformance-in-one-of-two-places`: a conformance in neither place, such as an extension far from the type with no reason for it.
+- `should-declare-own-conformance-in-one-of-two-places`: a conformance in neither place, such as one in an extension that also holds unrelated members.
 - `must-use-extension-for-conditional-conformance`: a conformance that holds only for some type arguments, written on the type.
 - `must-keep-synthesized-and-sendable-conformance-in-type-file`: an empty `Equatable`, `Hashable` or `Sendable` extension in another file, or `@unchecked Sendable` added so that one could move there.
 - `should-not-declare-retroactive-conformances`: `@retroactive`, or an extension that joins a type and a protocol neither of which is this module's.
-- `must-keep-in-declaration-what-extensions-cannot-hold`: a stored property, a designated initializer or a deinitializer planned for an extension.
+- `must-keep-in-declaration-what-extensions-cannot-hold`: a stored instance property or its observer, or a class's designated initializer or deinitializer, planned for an extension.
 - `should-keep-required-init-in-class-definition`: a conformance extension of a non-final class whose protocol requires an initializer.
 - `should-keep-objc-members-out-of-generic-extensions`: `@objc` members in an extension of a generic class.
 - `must-keep-private-access-in-type-file`: a `private` member widened only because an extension moved to another file.
@@ -282,7 +282,7 @@
 - `should-share-behavior-with-protocols`: whether shared behavior uses protocols and extensions rather than class inheritance
 - `should-mark-classes-final`: whether every class not designed for subclassing is `final`
 - `should-model-absence-with-optional`: whether any sentinel value stands in for absence
-- `should-unwrap-safely`: whether optionals are unwrapped with `if let`, `guard let`, chaining or `??`
+- `should-unwrap-safely`: whether optionals with a possible `nil` are handled, for example unwrapped with `if let`, `guard let` or chaining, rather than unwrapped by force
 - `should-guard-for-early-exit`: whether early exits use `guard`
 - `should-not-declare-implicitly-unwrapped-optionals`: whether new code declares an implicitly unwrapped optional outside class initialization and the UI lifecycle
 - `should-keep-outlets-private`: whether each outlet is `private`
@@ -292,7 +292,7 @@
 - `must-mark-throws-and-try`: whether every throwing call is marked `try` and every function that lets an error propagate is `throws`
 - `may-return-optional-for-single-obvious-failure`: whether each optional result that stands for a failure has one obvious failure or a natural `nil`
 - `should-model-related-failures-as-an-enum`: whether related failures are an `enum` conforming to `Error`, or a structure where they share data
-- `should-throw-plain-error`: whether functions throw plain `Error` by default, and whether each typed throw has a stable, closed error set
+- `should-throw-plain-error`: whether functions throw plain `Error` by default, and whether each typed throw is in dependency-free code that is constrained or cannot allocate memory, is for an error that stays inside a module or package that always handles it, or only forwards the errors of a generic caller's components
 - `should-pick-catch-try-or-propagate`: whether each error is caught, turned into an optional only when the reason does not matter, or propagated to a better-placed caller
 - `must-make-do-catch-exhaustive`: whether every `do`/`catch` is exhaustive or sits in an enclosing `do`/`catch` or a throwing function
 - `should-prefer-exhaustive-enum-catches`: whether catches of a known error enum switch over the error enum rather than using a catch-all
@@ -301,11 +301,11 @@
 - `should-omit-internal-keyword`: whether any declaration spells out `internal`
 - `must-mark-interface-members-public`: whether every member meant for use outside the module is marked `public`
 - `must-not-expose-more-restricted-types`: whether any declaration exposes a type more restricted than itself
-- `should-declare-own-conformance-in-one-of-two-places`: whether each new conformance of the module's own type is in an extension of its own beside the type or on the type's declaration
+- `should-declare-own-conformance-in-one-of-two-places`: whether each new conformance of the module's own type is in an extension of its own or on the type's declaration
 - `must-use-extension-for-conditional-conformance`: whether every conditional conformance is in an extension
 - `must-keep-synthesized-and-sendable-conformance-in-type-file`: whether every synthesized and every checked `Sendable` conformance is in the type's file
 - `should-not-declare-retroactive-conformances`: whether any conformance joins another module's type to another module's protocol
-- `must-keep-in-declaration-what-extensions-cannot-hold`: whether stored properties, property observers, designated initializers and deinitializers are all in the declaration
+- `must-keep-in-declaration-what-extensions-cannot-hold`: whether stored instance properties and their observers, and a class's designated initializers and deinitializer, are all in the declaration
 - `should-keep-required-init-in-class-definition`: whether each protocol initializer of a non-final class is a `required` initializer in the class definition
 - `should-keep-objc-members-out-of-generic-extensions`: whether any extension of a generic class holds an `@objc` member
 - `must-keep-private-access-in-type-file`: whether every extension that uses a `private` member is in the type's file
@@ -323,7 +323,7 @@
 - `should-share-behavior-with-protocols`: behavior shared across structures uses protocols and protocol extensions, with no base class for it
 - `should-mark-classes-final`: every class is `final` unless a subclass is part of the design
 - `should-model-absence-with-optional`: no `-1`, `""`, `NSNotFound` or other sentinel stands for absence, or the code says why
-- `should-unwrap-safely`: optionals are unwrapped with `if let`, `guard let`, optional chaining or `??`
+- `should-unwrap-safely`: optionals with a possible `nil` are handled, for example unwrapped with `if let`, `guard let` or optional chaining, and not unwrapped by force, or the code says why
 - `should-guard-for-early-exit`: early exits use `guard`
 - `should-not-declare-implicitly-unwrapped-optionals`: every new implicitly unwrapped optional is set during class initialization or the UI lifecycle and is not set back to `nil`, or the code says why
 - `should-keep-outlets-private`: every `@IBOutlet` is `private`, or the code says why
@@ -333,7 +333,7 @@
 - `must-mark-throws-and-try`: the code compiles with every throwing call marked `try` and every function that lets an error propagate marked `throws`
 - `may-return-optional-for-single-obvious-failure`: every function that returns an optional for a failure has one obvious failure or a natural `nil`
 - `should-model-related-failures-as-an-enum`: related failures are cases of one `enum` conforming to `Error`, or a structure where they share data
-- `should-throw-plain-error`: functions throw plain `Error` unless the typed-throws case applies, and every `throws(SomeError)` is constrained embedded code avoiding allocation, an error internal to a library's module or package, or a generic closure's forwarded errors
+- `should-throw-plain-error`: functions throw plain `Error` unless the typed-throws case applies, and every `throws(SomeError)` is in dependency-free code that is embedded, otherwise constrained or avoiding allocation, is for an error internal to a library's module or package that always handles it, or only carries a generic closure's forwarded errors
 - `should-pick-catch-try-or-propagate`: every `try?` is where the failure reason does not matter, and other errors are caught or propagated
 - `must-make-do-catch-exhaustive`: every `do`/`catch` is exhaustive or sits in an enclosing `do`/`catch` or a throwing function
 - `should-prefer-exhaustive-enum-catches`: catches over a known error enum match its cases rather than a catch-all, or the code says why
@@ -342,11 +342,11 @@
 - `should-omit-internal-keyword`: no declaration spells out `internal`, or the repository's lint configuration asks for it
 - `must-mark-interface-members-public`: every member the interface needs is marked `public`, shown by code outside the module that compiles against it
 - `must-not-expose-more-restricted-types`: no declaration exposes a type with a more restrictive level than its own
-- `should-declare-own-conformance-in-one-of-two-places`: every conformance of the module's own type is in an extension of its own beside the type or on the type's declaration, or the code says why
+- `should-declare-own-conformance-in-one-of-two-places`: every conformance of the module's own type is in an extension of its own or on the type's declaration, or the code says why
 - `must-use-extension-for-conditional-conformance`: every conditional conformance is in an extension
 - `must-keep-synthesized-and-sendable-conformance-in-type-file`: every synthesized and every checked `Sendable` conformance is in the type's own file
 - `should-not-declare-retroactive-conformances`: no `@retroactive` conformance is declared, or the code says why
-- `must-keep-in-declaration-what-extensions-cannot-hold`: no extension declares a stored property, a property observer, a designated initializer or a deinitializer
+- `must-keep-in-declaration-what-extensions-cannot-hold`: no extension declares a stored instance property or its observer, or a class's designated initializer or deinitializer
 - `should-keep-required-init-in-class-definition`: every initializer a protocol requires of a non-final class is `required` in the class definition
 - `should-keep-objc-members-out-of-generic-extensions`: no extension of a generic class holds an `@objc` member
 - `must-keep-private-access-in-type-file`: every extension that uses a `private` member of its type is in the type's file
@@ -354,7 +354,7 @@
 - `should-keep-one-main-type-per-file`: every file holds one main top-level type, or the code says why
 - `may-keep-small-related-types-beside-main-type`: every further type in a file is a delegate protocol, a small helper or one of a group of small related types
 - `should-name-file-for-main-type`: every file is named for its main type or as `Type+Protocol.swift` for a conformance, or the code says why
-- `should-follow-strict-concurrency-guideline`: the code builds under Swift 6 strict concurrency, following that guideline
+- `should-follow-strict-concurrency-guideline`: the code builds under Swift 6 strict concurrency, following that guideline, or the code says why not, such as a module still at an earlier stage that guideline allows
 - `should-pass-repository-lint-and-tests`: lint and tests pass under the repository's own configuration
 
 ## Rationale
@@ -362,17 +362,17 @@
 This section is informative: it gives the evidence behind the rules, its limits and the conditions under which departing from a rule makes sense.
 
 - **Why these rules.** Value types keep a change local, and honest optionals, typed failure and narrow access let the compiler find bugs before the code runs: a throwing call without `try`, an error nobody handles, a type exposed above its access level, a new case in a known error enum and, in the Swift 6 language mode, a data race. Keeping them in one index guideline gives a reader (human or agent) a single place to start and the links to everything else Swift-specific. Naming the rules lets a reviewer check them quickly and spend attention on design.
-- **Types.** Apple's guidance is to choose structures by default. Value semantics keep a change local: a copy changed in one place is not visible elsewhere unless the code passes it back. Apple reserves classes for Objective-C interoperability and identity, and prefers protocols to a new inheritance relationship. The advice on `final` is not unanimous: Airbnb makes it the default, LinkedIn warns that care is needed in libraries, and Kodeco calls it optional in tutorials.
-- **Optionals.** The language guide directs code to an optional when a value can be absent, and Google avoids sentinels; neither forbids them, and the compiler cannot find them, so the rule recommends and does not require.
+- **Types.** Apple's guidance is to choose structures by default. Value semantics keep a change local: a copy changed in one place is not visible elsewhere unless the code passes it back. Apple reserves classes for Objective-C interoperability and identity, and prefers protocols to a new inheritance relationship. The language guide and Kodeco say always to use `let` for a value that will not change, and LinkedIn prefers it whenever possible; the rule recommends it, since a `var` is right where mutation is the point. The advice on `final` is not unanimous: Airbnb makes it the default, LinkedIn warns that care is needed in libraries, and Kodeco calls it optional in tutorials.
+- **Optionals.** The language guide directs code to an optional when a value can be absent, and Google avoids sentinels; neither forbids them, and the compiler cannot find them, so the rule recommends and does not require. Binding and chaining are the ways the sources name to handle a possible `nil`, not the only ones; what the rule advises against is unwrapping it by force. A `nil` that means a programmer error is the exception, and `should-not-force-unwrap` covers it.
 - **Force operators.** The language guide gives `!` a legitimate use, a `nil` that means a programmer error or corrupted state. Google and swift-format strongly discourage it and ask for a comment, LinkedIn alone rules it out, and Paul Hudson keeps it for code that is guaranteed safe, not 99% likely to be. The tools differ too: SwiftLint turns on its rules against `as!` and `try!` by default and leaves the rules on `!` and implicitly unwrapped optionals off, and swift-format leaves its rules on `!`, `try!` and implicitly unwrapped optionals off.
 - **Preconditions.** `preconditionFailure` prints its message only in playgrounds and debug (`-Onone`) builds and stops a release (`-O`) build without it. Under `-Ounchecked` the optimizer may assume it is never called.
 - **Implicitly unwrapped optionals and outlets.** The language guide names class initialization as their main use and warns against them where the value may become `nil` later; Google and Airbnb avoid them where possible, and Google allows them during a UI lifecycle. Private outlets rest on one SwiftLint rule that is off by default. No source was found for documenting where an injected value is set, so no rule asks for it.
-- **Throwing.** The compiler requires `try` and handling or propagation. It does not require a function that can fail to throw, and Google and LinkedIn return an optional for a single obvious failure. SE-0413 calls plain `throws` the better default for most Swift code and warns that a typed throw chosen for today's single error limits how the API can evolve.
+- **Throwing.** The compiler requires `try` and handling or propagation. It does not require a function that can fail to throw, and Google and LinkedIn return an optional for a single obvious failure. SE-0413 calls plain `throws` the better default for most Swift code and warns that a typed throw chosen for today's single error limits how the API can evolve. No source was found that allows typed throws only where the error type is a stable, closed set that is part of the design, so the rule names the proposal's three cases instead.
 - **Handling.** In one of two apps studied in 2016, `try?` was used 246 times and 124 of them threw the result away; that shows the misuse exists, not how common it is. A 2018 study of 2,733 projects found generic catch handlers common and developer-defined error types rare. A switch over a caught error finds new cases only when the thrown type is known, so with plain `throws` a general clause is still needed. Deferred blocks run in reverse order of appearance and cannot exit their scope.
 - **Access levels.** Airbnb asks for the strictest level possible, and LinkedIn and Kodeco prefer `private` to `fileprivate`. The default is `internal`. All three guides leave the word out. The members of a `public` type are `internal` unless marked. The compiler catches an interface member that is not marked `public`, but not a needless `public`.
 - **Conformances.** The sources truly split on where a type's own conformance goes, and the rule names both sides and settles neither. Kodeco keeps the protocol's methods grouped in an extension; Mozilla finds that extensions scatter a class's conformances through the file. SwiftLint's rule against same-file grouping extensions is off by default. The MUST rules on conditional, synthesized and checked `Sendable` conformances are facts of the language whichever side is chosen. Conforming another module's type to another module's protocol draws a compiler warning that can be silenced, so it is discouraged, not forbidden.
 - **Extensions.** The compiler's own error messages also stand behind the rules on `required` initializers and `@objc` members. Those two are stated as recommendations because the quoted messages cover less than the research claims drawn from them.
-- **Files.** Google and swift-protobuf describe one top-level type per file as a general habit with exceptions, the language guide calls it common and allows several, and SwiftLint's rule for it is off by default. Jordan Rose rejects a rigid version, because it pushes helpers from `fileprivate` to `internal`; the helper-type exception answers that. No measured evidence was found that the layout reduces defects or reading time, so it is a convention.
+- **Files.** Google and swift-protobuf describe one top-level type per file as a general habit with exceptions, the language guide calls it common and allows several, and SwiftLint's rule for it is off by default. Jordan Rose rejects a rigid version, because it pushes helpers from `fileprivate` to `internal`; the helper-type exception answers that. No measured evidence was found that the layout reduces defects or reading time, so it is a convention. The file names are Google's patterns; SwiftLint's `file_name` rule is off by default and asks only that the name match a type or extension in the file, so another matching name can be reasonable.
 - **Lint and tests.** The Swift project requires contributed code to pass its test suites, which is an example of the practice and not a rule for all Swift code. A SwiftLint opt-in rule does nothing until the repository's own configuration turns it on.
 
 ## References
