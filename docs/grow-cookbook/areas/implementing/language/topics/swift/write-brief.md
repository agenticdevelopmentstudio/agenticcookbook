# Write brief: swift

Today is 2026-12-30.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/swift (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/swift/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/routing.md (what the rules settled; below).
cookbook-project, run exactly as: /Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (one line that says what the
   new text covers and when it applies, as conventions.md has it), `tags`,
   `platforms` and `related` to match the new guideline. The summary has no
   size limit (cookbook-project cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookbook-project guidelines bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/swift/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookbook-project guidelines roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookbook-project check` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (one line that says what the new text covers and when it applies, with no size limit: cookbook-project cuts it at 1,024 characters), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookbook-project guidelines bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- should-start-with-value-types: supported (claims: apple-structures-by-default, value-types-preferred)
- should-use-classes-only-for-class-features: supported (claims: apple-classes-for-identity-and-objc, value-types-preferred)
- should-prefer-let: supported (claims: let-unless-value-changes, apple-structures-by-default)
- should-share-behavior-with-protocols: supported (claims: apple-protocols-share-behavior)
- should-mark-classes-final: supported (claims: final-by-default, final-when-override-not-intended)
- must-model-absence-with-optional: contradicted (claims: must-model-absence-with-optional-prior, optional-models-absence, google-avoids-sentinels)
- should-unwrap-safely: supported (claims: unwrap-with-binding-or-chaining)
- should-guard-for-early-exit: supported (claims: guard-for-early-exit)
- must-not-force-unwrap: contradicted (claims: must-not-force-unwrap-prior, force-unwrap-for-unrecoverable-failure, force-unwrap-discouraged-not-banned, linkedin-bans-force-operators, unrecoverable-prefer-precondition, precondition-message-debug-only, expert-force-unwrap-only-when-certain, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
- must-not-declare-implicitly-unwrapped-optionals: contradicted (claims: must-not-declare-implicitly-unwrapped-optionals-prior, iuo-avoid-with-lifecycle-exceptions, iuo-used-in-class-initialization, linkedin-bans-force-operators, swiftlint-force-rules-defaults, swift-format-optional-rules-off)
- should-keep-injected-values-private-and-documented: contradicted (claims: should-keep-injected-values-private-and-documented-prior, outlets-private-opt-in, injected-iuo-set-by-other-object, iuo-used-in-class-initialization)
- must-mark-throws-and-try: contradicted (claims: must-mark-throws-and-try-prior, try-and-handling-enforced, optional-for-single-obvious-failure)
- should-model-related-failures-as-an-enum: supported (claims: errors-as-enum, msr-generic-catch-common)
- should-pick-catch-try-or-propagate: supported (claims: catch-propagate-or-try-optional, try-optional-silences-compiler)
- must-make-do-catch-exhaustive: supported (claims: catch-exhaustive-compile-error)
- should-prefer-exhaustive-enum-catches: supported (claims: typed-catch-switch-finds-new-cases, enumerate-enum-cases-not-default, msr-generic-catch-common)
- should-defer-cleanup: supported (claims: defer-for-cleanup)
- should-throw-plain-error: supported (claims: untyped-throws-default)
- should-limit-typed-throws: supported (claims: typed-throws-three-cases, typed-throws-single-error-temptation)
- should-state-narrowest-access-level: supported (claims: access-levels-defined, strictest-access-level, package-level-for-cross-module-helpers)
- must-not-expose-more-restricted-types: supported (claims: no-more-restricted-type-exposed)
- must-mark-only-interface-members-public: contradicted (claims: must-mark-only-interface-members-public-prior, public-members-opt-in, public-only-for-intended-api)
- should-follow-strict-concurrency-guideline: supported (claims: swift6-prevents-data-races)
- should-use-appkit-and-uikit: contradicted (claims: should-use-appkit-and-uikit-prior, apple-recommends-swiftui)
- should-pass-repository-lint-and-tests: supported (claims: swift-project-tests-must-pass, swiftlint-config-per-repository)
- should-declare-conformance-in-own-extension: split (claims: conformance-extension-preferred, conformance-extension-cleaner-unless-overridden, conformance-extension-obscures, swiftlint-no-grouping-extension)
- must-keep-in-declaration-what-extensions-cannot-hold: new (claims: extension-cannot-hold-storage-or-designated-init, required-init-in-class-definition, objc-members-not-in-generic-extension)
- must-keep-synthesized-and-sendable-conformance-in-type-file: new (claims: synthesis-same-file, sendable-same-file)
- must-keep-private-access-in-type-file: new (claims: private-reaches-same-file-extensions)
- must-declare-overridable-members-in-class: new (claims: extension-member-not-overridable)
- must-use-extension-for-conditional-conformance: new (claims: conditional-conformance-needs-extension)
- should-not-declare-retroactive-conformances: new (claims: retroactive-conformance-harm)
- should-keep-one-main-type-per-file: new (claims: one-top-level-type-per-file, separate-files-common-not-required, one-declaration-per-file-opt-in, rigid-one-type-per-file-criticized)
- may-keep-small-related-types-beside-main-type: new (claims: small-related-types-may-share, one-declaration-per-file-opt-in)
- should-name-file-for-main-type: new (claims: file-named-for-main-type)
- should-omit-internal-keyword: new (claims: omit-internal-keyword)

Second-check corrections, refuted (criteria 3 applies to these claims):
- force-unwrap-discouraged-not-banned: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- linkedin-bans-force-operators: refuted (quote-found yes, supports-claim partly); trust 60 -> 40; a rule citing it cannot carry MUST
- swiftlint-force-rules-defaults: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- injected-iuo-set-by-other-object: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- optional-for-single-obvious-failure: refuted (quote-found yes, supports-claim partly); trust 82 -> 62; a rule citing it cannot carry MUST
- public-only-for-intended-api: refuted (quote-found yes, supports-claim partly); trust 85 -> 65; a rule citing it cannot carry MUST
- conformance-extension-obscures: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST
- swiftlint-no-grouping-extension: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST
- required-init-in-class-definition: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST
- objc-members-not-in-generic-extension: refuted (quote-found yes, supports-claim partly); trust 90 -> 70; a rule citing it cannot carry MUST
- retroactive-conformance-harm: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST
- one-declaration-per-file-opt-in: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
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

Routing:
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
- **should-use-appkit-and-uikit** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Apple names SwiftUI the recommended technology for building app content and describes UIKit and AppKit as traditional alternatives. (Apple Developer Documentation; claim `apple-recommends-swiftui`)

## Leave out

none

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Owner decisions (area plan approved 2026-12-30)

- **should-use-appkit-and-uikit leaves this guideline** (Owner question 8). The choice of UI framework has one home, `cookbook/guidelines/implementing/platform-integration/prefer-explicit-apple-apis`. Write no rule on it here: keep the link to that guideline, and state neither AppKit and UIKit nor SwiftUI as the choice. This overrides the routing's Replace entry for that rule. Account for its base sentences in `lossless.json` with `follows` entries naming it. `owner_list.py` will report that one rule `dropped`; that is expected and is the only problem it may report.
- One main type per file, and what the file is then named, is this guideline's rule (Owner questions 6 and 7). The sibling topic `file-naming`, not yet written, will link here; do not link to it yet. Leave `swift-testing` unedited.
- Never propose as a rule: an exact Swift version, XcodeGen, no local Swift packages, nested types always in extensions (Owner question 10).
- The author role file is read from the teams source repository, because the installed copy is missing (approved by the owner 2026-12-30).

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `rules.md`, `must-keep-in-declaration-what-extensions-cannot-hold`: the MUST covers every stored property and property observer, but Swift only bars instance ones from an extension. `extension C { static let shared = C() }` and `extension C { static var n = 0 { didSet { … } } }` both compile (checked with `swiftc`), so ordinary, legal code breaks a MUST. The rule also drops the scope the second check noted for `extension-cannot-hold-storage-or-designated-init`: the limit on designated initializers and deinitializers is stated for classes, and a structure's extension may add an initializer. Instances: the rule; `look-for.md` ("a stored property, a designated initializer or a deinitializer planned for an extension"); `a-complete-review-must-establish.md`; `a-build-must-establish.md` ("no extension declares a stored property, a property observer …"); `placing-a-type-and-its-conformances.md` step 2 ("everything the type stores, its designated initializers and its deinitializer"). Fix: say "stored instance properties and their observers" and "a class's designated initializers and deinitializer" in all five places.
- R1.2: `rules.md`, `should-declare-own-conformance-in-one-of-two-places`: side 1 is narrowed to an extension "beside the type", and that is credited to Kodeco. `conformance-extension-preferred` says only "a separate extension"; the same-file condition is LinkedIn's alone. The narrowing also contradicts `should-name-file-for-main-type`, which approves a file that only adds a conformance (`MyType+MyProtocol.swift`): code that follows the file rule for its own type fails the conformance rule. Instances: the rule; `look-for.md` ("an extension far from the type with no reason for it"); `a-complete-review-must-establish.md` and `a-build-must-establish.md` ("in an extension of its own beside the type"). Fix: write side 1 as "in an extension of its own", with same-file attributed only to LinkedIn, and make the three other lines match, so a `Type+Protocol.swift` file is within side 1. Keep the split unsettled.
- R1.3: `rules.md`, rule text that no cited claim supports. Every instance found:
    - `should-throw-plain-error`: "only where the error type is a stable, closed set" is in no claim of research.json; it is carried over from the old `should-limit-typed-throws`. It also contradicts the rule's own third case, since generic code that forwards a caller's errors has no closed error set. The same phrase is the test in `look-for.md` ("only where the closed error set is part of the design") and `a-complete-review-must-establish.md` ("whether each typed throw has a stable, closed error set"), while `a-build-must-establish.md` tests the three cases, so a build that passes its bar can fail the review. Fix: state the three cases of `typed-throws-three-cases` as the condition, keep "not merely the one kind of error thrown today", drop the closed-set wording in all three files, and mark the affected `lossless.json` entries revised.
    - `should-unwrap-safely`: `??` is in no claim and nowhere in the research; `unwrap-with-binding-or-chaining` covers binding and chaining. The claim's condition, "when it handles a possible nil", is also lost, so the unscoped rule forbids the force unwrap that `should-not-force-unwrap` allows for a programmer error. Instances of both: the rule, `look-for.md`, `a-complete-review-must-establish.md`, `a-build-must-establish.md`. Fix: scope the rule to code that handles a possible `nil`, require binding or chaining rather than force, and drop `??` as a named requirement.
    - `should-declare-own-conformance-in-one-of-two-places`: SwiftLint's rule is said to "point to" the type's declaration with `// MARK: -` comments. `swiftlint-no-grouping-extension` says only that extensions should not group code in one file; MARK is Mozilla's advice. Fix: say that SwiftLint's opt-in rule flags same-file grouping extensions, and leave MARK to Mozilla.
- R1.4: `a-build-must-establish.md`, `should-follow-strict-concurrency-guideline`: the line requires that "the code builds under Swift 6 strict concurrency", which is stricter than its SHOULD rule and than the guideline it points to. That guideline has modules adopt strict concurrency incrementally and stay in Swift 5 mode with checks as warnings until those are clear (`should-adopt-incrementally-per-module`, `should-flip-to-swift-6-only-when-warnings-clear`), so a module partway through a correct migration fails this bar. Fix: require that isolation and `Sendable` follow the strict-concurrency guideline at the stage the module has reached, or that the code says why not.
- R1.5: `rationale.md`: behavioral-requirements' `must-explain-rationale-for-should-requirements` asks each SHOULD rule for the reason a departure is allowed, inline or in the rationale. Three rules have none in either place: `should-prefer-let` (research.md: the language guide says "always", so SHOULD is safely met), `should-unwrap-safely` (the exception is a `nil` that means a programmer error), and `should-name-file-for-main-type` (Google's naming patterns; SwiftLint's `file_name` rule is off by default and asks only that the name match some type or extension in the file). Fix: add one sentence for each to the Types, Optionals and Files bullets.

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R2.1: `a-build-must-establish.md` and `a-complete-review-must-establish.md`, `should-throw-plain-error` (both lines changed this round): the bars restate two of the three typed-throws cases more narrowly than the rule and than `typed-throws-three-cases`, so code that keeps the rule fails its bar. Every instance:
      - build bar, "an error internal to a library's module or package": the claim and the rule say "a module or package", with no library. An internal error of an app's own module keeps the rule and fails the bar.
      - build bar, "only carries a generic closure's forwarded errors": the claim says "errors that come from user components", and the rule gives a closure parameter only as an example. A generic wrapper declared `throws(Base.Failure)`, which forwards its base iterator's errors and takes no closure, keeps the rule and fails the bar.
      - review bar, "only forwards the errors of a generic caller's components": the forwarding code is what is generic, not the caller.
    Fix: use the rule's own words in both lines: "an error that stays inside a module or package that always handles it" and "generic code that only forwards the errors of the caller's components". `look-for.md` already says this correctly.
- R2.2: `rules.md`, `should-unwrap-safely` (reworded this round): binding and chaining are now only examples, so the one thing the rule still asks is not to unwrap a possible `nil` by force, and `rationale.md` says so ("what the rule advises against is unwrapping it by force"). `should-not-force-unwrap` already requires that practice at the same strength, with the exception for a programmer error written in; `should-unwrap-safely` has that exception only in the rationale. This is an unmerged overlap (criterion 5). Instances: the two rules, and their paired lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`, which each test for force unwraps twice. Fix: merge `should-unwrap-safely` into `should-not-force-unwrap` at SHOULD NOT, keep its exception, add there that a possible `nil` is handled instead, for example with optional binding or optional chaining, and cite `unwrap-with-binding-or-chaining` too; merge the paired lines and the rationale sentences, and map the old name in `renames.json`. This keeps what R1.3 asked for: `??` stays unnamed and is not ruled out.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none
