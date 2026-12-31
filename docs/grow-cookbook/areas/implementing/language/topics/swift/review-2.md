# Review: swift

## Findings

- `a-build-must-establish.md` and `a-complete-review-must-establish.md`, `should-throw-plain-error` (both lines changed this round): the bars restate two of the three typed-throws cases more narrowly than the rule and than `typed-throws-three-cases`, so code that keeps the rule fails its bar. Every instance:
    - build bar, "an error internal to a library's module or package": the claim and the rule say "a module or package", with no library. An internal error of an app's own module keeps the rule and fails the bar.
    - build bar, "only carries a generic closure's forwarded errors": the claim says "errors that come from user components", and the rule gives a closure parameter only as an example. A generic wrapper declared `throws(Base.Failure)`, which forwards its base iterator's errors and takes no closure, keeps the rule and fails the bar.
    - review bar, "only forwards the errors of a generic caller's components": the forwarding code is what is generic, not the caller.
  Fix: use the rule's own words in both lines: "an error that stays inside a module or package that always handles it" and "generic code that only forwards the errors of the caller's components". `look-for.md` already says this correctly.
- `rules.md`, `should-unwrap-safely` (reworded this round): binding and chaining are now only examples, so the one thing the rule still asks is not to unwrap a possible `nil` by force, and `rationale.md` says so ("what the rule advises against is unwrapping it by force"). `should-not-force-unwrap` already requires that practice at the same strength, with the exception for a programmer error written in; `should-unwrap-safely` has that exception only in the rationale. This is an unmerged overlap (criterion 5). Instances: the two rules, and their paired lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md`, which each test for force unwraps twice. Fix: merge `should-unwrap-safely` into `should-not-force-unwrap` at SHOULD NOT, keep its exception, add there that a possible `nil` is handled instead, for example with optional binding or optional chaining, and cite `unwrap-with-binding-or-chaining` too; merge the paired lines and the rationale sentences, and map the old name in `renames.json`. This keeps what R1.3 asked for: `??` stays unnamed and is not ruled out.

## Checked

- Scope: every changed line of `diff-2.md`, against the claims its rule cites and the second check's notes on them.
- `must-keep-in-declaration-what-extensions-cannot-hold`: the new wording matches the claim's quote and the second check's class-only note. A static stored property and a static observed property in a class extension, and an initializer in a structure's extension, all typecheck with `swiftc`, and the rule no longer forbids them.
- `should-declare-own-conformance-in-one-of-two-places`: each side is credited to its own source, the split is still unsettled at SHOULD, and the SwiftLint sentence says no more than the part of its claim the second check supported.
- `should-throw-plain-error` in `rules.md` and `look-for.md`: the three cases match `typed-throws-three-cases`, and the limit on today's single error matches `typed-throws-single-error-temptation`.
- Citations: the changed rules keep their citations, every cited claim exists, none is a `-prior` claim, and no MUST rests on a refuted claim.
- `rationale.md`: the added sentences on `let`, on a `nil` that means a programmer error, on typed throws and on file names agree with `let-unless-value-changes`, `force-unwrap-for-unrecoverable-failure`, `typed-throws-three-cases` and `file-named-for-main-type` with its second-check note.
- `lossless.json`: the entries for the dropped closed-set and `??` wording are marked `revised` with the claims that support the change.
- `guidelines roles check`: ok, 38 rules, no findings.

## Rulings

- R1.1: fixed — the rule and the other four places now say stored instance properties and their observers, and limit designated initializers and deinitializers to classes.
- R1.2: fixed — side 1 is "an extension of its own", same-file is attributed only to LinkedIn, the three other lines match, and a `Type+Protocol.swift` file is within side 1.
- R1.3: fixed — the closed-set condition, `??` and the SwiftLint link to MARK are gone everywhere they were listed, and the unwrap rule is scoped to a possible `nil`; the wording that replaced them raises the two new findings above.
- R1.4: fixed — the line now accepts a module at an earlier stage the strict-concurrency guideline allows, when the code says so.
- R1.5: fixed — the Types, Optionals and Files bullets each give the reason a departure is allowed.

## Lint

`cookbook-project guidelines lint cookbook/guidelines/implementing/language/swift`: `adc.guideline.implementing.language.swift: no formatting problem`, exit 0, no errors and no warnings.

lint: clean

verdict: fail
