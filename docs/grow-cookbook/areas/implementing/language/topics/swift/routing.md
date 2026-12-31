# Routing: swift

The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **must-model-absence-with-optional** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The language guide directs code to an optional type when a value can be absent. (Swift project; claim `optional-models-absence`)
  - from: Google's guide avoids sentinel values because the type system cannot tell them from valid results. (Google; claim `google-avoids-sentinels`)
- **must-not-force-unwrap** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The language guide gives force unwrapping a legitimate use: a nil that means a programmer error or corrupted state. (Swift project; claim `force-unwrap-for-unrecoverable-failure`)
  - from: Google and swift-format strongly discourage force unwrapping and ask for a comment, while forbidding try! with exceptions; neither bans every force unwrap. (Google; Swift project; claim `force-unwrap-discouraged-not-banned`)
  - from: LinkedIn's guide is the strict outlier: it rules out force unwraps, as! and try!, and allows implicitly unwrapped optionals only for outlets. (LinkedIn; claim `linkedin-bans-force-operators`)
  - from: For an unrecoverable condition Airbnb prefers precondition or fatalError, and fatalError when the message is dynamic, because a precondition's message is not in the crash report. (Airbnb; claim `unrecoverable-prefer-precondition`)
  - from: preconditionFailure prints its message only in playgrounds and -Onone builds, stops a -O build, and is assumed unreachable under -Ounchecked. (Apple Developer Documentation; claim `precondition-message-debug-only`)
  - from: Paul Hudson advises reserving force unwraps for code that is guaranteed safe, not merely very likely safe. (Hacking with Swift; claim `expert-force-unwrap-only-when-certain`)
  - from: SwiftLint turns on force_cast and force_try by default, as errors, and leaves force_unwrapping and implicitly_unwrapped_optional off. (SwiftLint; claim `swiftlint-force-rules-defaults`)
  - from: swift-format's rules against force unwraps, try! and implicitly unwrapped optionals are off by default. (Swift project; claim `swift-format-optional-rules-off`)
- **must-not-declare-implicitly-unwrapped-optionals** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Google and Airbnb say to avoid implicitly unwrapped optionals where possible, and Google allows them for values initialized during a UI lifecycle. (Google; Airbnb; claim `iuo-avoid-with-lifecycle-exceptions`)
  - from: The language guide names class initialization as the main use of implicitly unwrapped optionals and forbids them only where the value may become nil later. (Swift project; claim `iuo-used-in-class-initialization`)
  - from: LinkedIn's guide is the strict outlier: it rules out force unwraps, as! and try!, and allows implicitly unwrapped optionals only for outlets. (LinkedIn; claim `linkedin-bans-force-operators`)
  - from: SwiftLint turns on force_cast and force_try by default, as errors, and leaves force_unwrapping and implicitly_unwrapped_optional off. (SwiftLint; claim `swiftlint-force-rules-defaults`)
  - from: swift-format's rules against force unwraps, try! and implicitly unwrapped optionals are off by default. (Swift project; claim `swift-format-optional-rules-off`)
- **should-keep-injected-values-private-and-documented** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: SwiftLint has an off-by-default rule that outlets should be private. (SwiftLint; claim `outlets-private-opt-in`)
  - from: Google's allowed cases include a property set from outside by a calling view controller, which cannot be private. (Google; claim `injected-iuo-set-by-other-object`)
  - from: The language guide names class initialization as the main use of implicitly unwrapped optionals and forbids them only where the value may become nil later. (Swift project; claim `iuo-used-in-class-initialization`)
- **must-mark-throws-and-try** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The compiler rejects a throwing call not marked try, and only a throwing function may let an error propagate. (Swift project; claim `try-and-handling-enforced`)
  - from: Google and LinkedIn allow a function that can fail to return an optional instead of throwing, when the failure is single and obvious or nil is the natural meaning. (Google; LinkedIn; claim `optional-for-single-obvious-failure`)
- **must-mark-only-interface-members-public** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: A public type's members are internal unless each is explicitly marked public. (Swift project; claim `public-members-opt-in`)
  - from: The language guide advises, but does not require, keeping public and open for what is meant to be API; Airbnb likewise says to avoid needless public. (Swift project; Airbnb; claim `public-only-for-intended-api`)
- **should-use-appkit-and-uikit** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text. PROBLEM: dropped
  - from: Apple names SwiftUI the recommended technology for building app content and describes UIKit and AppKit as traditional alternatives. (Apple Developer Documentation; claim `apple-recommends-swiftui`)

## Leave out

none

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
