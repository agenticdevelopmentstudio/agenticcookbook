# Research: swift

Researched 2026-12-30 against base commit `460cd17e17189a2fd55e1ce65f876d3c811764f7`. Each finding names its claim id; `research.json` holds the quotes, citations, trust scores and verdicts.

## Best practices

**Value types.** Start with a structure and use a class when identity, lifecycle or a framework needs one (`value-types-preferred`). Use `let` for a value that will not change (`let-unless-value-changes`); the language guide says "always", so the rule's SHOULD is safely met.

**Classes.** Mark a declaration `final` when it is not meant to be overridden (`final-when-override-not-intended`). Support is SHOULD: LinkedIn warns that `final` is hard to remove later in a library, and Kodeco calls it optional in tutorials.

**Optionals.** Unwrap with binding or chaining (`unwrap-with-binding-or-chaining`), and use `guard` for early exit (`guard-for-early-exit`).

**Errors.**

- A function that can fail need not throw. Google and LinkedIn return an optional for one obvious failure, or where `nil` is the natural meaning (`optional-for-single-obvious-failure`). `must-mark-throws-and-try` is therefore contradicted as worded. MUST stands for two narrower facts the compiler enforces: `try` at each throwing call, and `throws` on a function that lets an error out (`try-and-handling-enforced`).
- Use `try?` only when the reason for the failure does not matter (`catch-propagate-or-try-optional`).

**Lint and tests.** The Swift project requires its own contributions to pass its tests (`swift-project-tests-must-pass`). This is an example of the practice, not a rule for all Swift code, so SHOULD is right.

**Types per file.** Google and swift-protobuf say a file generally holds one top-level type (`one-top-level-type-per-file`), at SHOULD strength. A delegate protocol, small helper types or a group of small related types may share the file (`small-related-types-may-share`). No measured evidence that this layout reduces defects or reading time was found, in Swift or any other language: it is a convention.

**Rules whose strength changes.** These old texts are recorded as prior claims:

| Rule | Strength the sources support |
|---|---|
| `must-model-absence-with-optional` (`must-model-absence-with-optional-prior`) | SHOULD |
| `must-not-force-unwrap` (`must-not-force-unwrap-prior`) | SHOULD NOT, keeping the programmer-error exception |
| `must-not-declare-implicitly-unwrapped-optionals` (`must-not-declare-implicitly-unwrapped-optionals-prior`) | SHOULD NOT, with the exceptions below |
| `should-keep-injected-values-private-and-documented` (`should-keep-injected-values-private-and-documented-prior`) | SHOULD be `private`, for outlets only; nothing on documenting the injection point |
| `must-mark-throws-and-try` (`must-mark-throws-and-try-prior`) | MUST for `try` and for functions that let an error propagate; not for every function that can fail |
| `must-mark-only-interface-members-public` (`must-mark-only-interface-members-public-prior`) | MUST mark an interface member `public`; SHOULD NOT mark others |
| `should-use-appkit-and-uikit` (`should-use-appkit-and-uikit-prior`) | Against the rule: Apple recommends SwiftUI |

## Known solutions

**Style guides.**

- *Final:* Airbnb makes classes `final` by default and uses `open` to signal designed subclassing (`final-by-default`).
- *Sentinels:* Google avoids them because the type system cannot tell them from real results (`google-avoids-sentinels`). It says "avoided", not "forbidden".
- *Force operators:* Google and swift-format strongly discourage `!`, ask for a comment giving the invariant, and forbid `try!` with exceptions (`force-unwrap-discouraged-not-banned`). LinkedIn alone rules out all of them (`linkedin-bans-force-operators`).
- *Unrecoverable failure:* Airbnb prefers `precondition`, or `fatalError` when the message is dynamic (`unrecoverable-prefer-precondition`).
- *Implicitly unwrapped optionals:* Google and Airbnb avoid them where possible; Google allows values set during a UI lifecycle (`iuo-avoid-with-lifecycle-exceptions`), including one set by another view controller, which cannot be `private` (`injected-iuo-set-by-other-object`).
- *Enums:* Airbnb lists every case rather than using `default` (`enumerate-enum-cases-not-default`).
- *Access:* use the strictest level possible (`strictest-access-level`) and leave out the word `internal` (`omit-internal-keyword`). "State the narrowest level" should not be read as "write `internal`".

**Tools: on by default or opt-in.**

| Practice | SwiftLint | swift-format |
|---|---|---|
| No `as!` | On, error (`swiftlint-force-rules-defaults`) | No rule named for it alone |
| No `try!` | On, error (`swiftlint-force-rules-defaults`) | Off (`swift-format-optional-rules-off`) |
| No `!` | Opt-in (`swiftlint-force-rules-defaults`) | Off (`swift-format-optional-rules-off`) |
| No implicitly unwrapped optional | Opt-in (`swiftlint-force-rules-defaults`) | Off (`swift-format-optional-rules-off`) |
| Private outlets | Opt-in (`outlets-private-opt-in`) | None found |
| One declaration per file | Opt-in (`one-declaration-per-file-opt-in`) | None found |
| File named for its type | Opt-in (`file-named-for-main-type`) | None found |
| No same-file grouping extensions | Opt-in (`swiftlint-no-grouping-extension`) | None found |
| No retroactive conformance | None found | On (`retroactive-conformance-harm`) |

An opt-in rule does nothing until the repository's own configuration turns it on (`swiftlint-config-per-repository`).

**Conformance in an extension: the sources split.** Kodeco prefers a separate extension per conformance (`conformance-extension-preferred`). LinkedIn finds it the cleaner separation unless a subclass must override the methods (`conformance-extension-cleaner-unless-overridden`). SwiftLint's opt-in `no_grouping_extension` flags even a same-file conformance extension (`swiftlint-no-grouping-extension`), and Mozilla tells its developers not to do it (`conformance-extension-obscures`, below). This is the one open question for the owner.

**File names.** A file is named for its main type, and a file that adds a conformance is `Type+Protocol.swift` (`file-named-for-main-type`).

## Platform guidelines

Only Apple's platforms and the Swift project matter here. Android, Windows and the web have no bearing beyond Swift's own support for them.

**Types.** Apple says to use structures by default (`apple-structures-by-default`), classes for Objective-C interoperability or identity (`apple-classes-for-identity-and-objc`), and protocols before class inheritance (`apple-protocols-share-behavior`).

**Optionals.**

- The guide directs code to an optional when a value may be absent (`optional-models-absence`). It does not forbid sentinels, and the compiler cannot detect them.
- `!` is legitimate where `nil` means a programmer error (`force-unwrap-for-unrecoverable-failure`).
- `preconditionFailure` prints its message only in debug builds, and is assumed unreachable under `-Ounchecked` (`precondition-message-debug-only`). A release crash therefore does not carry the message.
- Implicitly unwrapped optionals have a main use, class initialization, and must not be used where the value may become `nil` again (`iuo-used-in-class-initialization`).

**Errors.**

- Use an enum for simple errors, and a structure when the errors share data (`errors-as-enum`).
- An error that nothing handles is a compile error (`catch-exhaustive-compile-error`). An enclosing `do`/`catch` also satisfies it.
- A `switch` over a caught error finds new cases only when the thrown type is known (`typed-catch-switch-finds-new-cases`). With plain `throws` a general clause is still needed, so `should-prefer-exhaustive-enum-catches` applies to typed errors.
- `defer` is for cleanup however the scope is left (`defer-for-cleanup`).
- Plain `throws` is the better default (`untyped-throws-default`), and typed throws has three uses (`typed-throws-three-cases`).

**Access.** The levels are as the rule describes (`access-levels-defined`), and `package` shares an API inside one package (`package-level-for-cross-module-helpers`). No declaration may use a more restricted type (`no-more-restricted-type-exposed`). A public type's members stay internal until marked (`public-members-opt-in`), and only the intended API needs marking (`public-only-for-intended-api`).

**Concurrency.** The Swift 6 mode prevents data races at compile time (`swift6-prevents-data-races`). The detail belongs to the strict-concurrency guideline.

**UI framework.** Apple calls SwiftUI the recommended technology and UIKit and AppKit traditional approaches (`apple-recommends-swiftui`). This is a choice of framework, not a language rule.

**When a conformance cannot go in an extension, or changes meaning.** These are facts of the language, whichever side of the split is chosen:

- Stored properties, designated initializers and deinitializers stay in the declaration (`extension-cannot-hold-storage-or-designated-init`).
- On a non-final class, a protocol's required initializer stays in the class definition, and is not synthesized in an extension (`required-init-in-class-definition`).
- An extension of a generic class cannot hold `@objc` members (`objc-members-not-in-generic-extension`).
- Synthesized `Equatable`, `Hashable` and similar conformances must be in the type's file (`synthesis-same-file`), and so must checked `Sendable` (`sendable-same-file`).
- `private` members are visible only to extensions in the same file (`private-reaches-same-file-extensions`).
- A subclass cannot override a member declared in an extension unless it is exposed to Objective-C (`extension-member-not-overridable`).
- A conditional conformance requires an extension (`conditional-conformance-needs-extension`).
- Conforming another module's type to another module's protocol is warned against (`retroactive-conformance-harm`). The warning can be silenced, so this is SHOULD NOT.

**Types per file.** The language guide calls separate files common and allows several types in one (`separate-files-common-not-required`), which rules out a MUST.

**What the compiler enforces among the seven MUST rules.**

| Rule | Enforced by the compiler |
|---|---|
| `must-make-do-catch-exhaustive` | Yes; it only restates a compile error |
| `must-not-expose-more-restricted-types` | Yes; it only restates a compile error |
| `must-mark-throws-and-try` | Partly: `try`, and handling or propagating |
| `must-mark-only-interface-members-public` | Partly: an unmarked member is not visible outside; an extra `public` is not caught |
| `must-model-absence-with-optional` | No |
| `must-not-force-unwrap` | No |
| `must-not-declare-implicitly-unwrapped-optionals` | No |

Of the 18 SHOULD rules, the compiler enforces none. It warns about a local `var` that is never mutated.

## The expert's view

**What to do.** Force unwrap only when the code is guaranteed safe, not 99% likely to be (`expert-force-unwrap-only-when-certain`).

**What to avoid.**

- Typed throws just because there is one kind of error today. It ties the API to that error (`typed-throws-single-error-temptation`).
- Extensions as a substitute for `// MARK:` or as a way to shrink a large class. Mozilla argues that they scatter a class's conformances and hide that it does too much (`conformance-extension-obscures`).
- One type per file as an iron rule. Jordan Rose says it pushes helpers from `fileprivate` to `internal` (`rigid-one-type-per-file-criticized`). The helper-type exceptions answer that objection, so the rule stands at SHOULD.

**What people get wrong.**

- They use `try?` to quiet the compiler. In one app studied in 2016, 124 of 246 uses threw the result away (`try-optional-silences-compiler`). That is one old app, not a rate.
- They catch everything generically and rarely define their own error types, in a study of 2,733 projects (`msr-generic-catch-common`).
