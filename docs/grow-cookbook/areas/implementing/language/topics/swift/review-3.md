# Review: swift

## Findings

none

## Checked

- Scope: every changed line of `diff-3.md`, against the claims its rule cites and the second check's notes on them.
- `should-not-force-unwrap`: the merged rule stays at SHOULD NOT, the strength both rules had, and keeps the exception for a programmer error or corrupted state. The added sentence says no more than `unwrap-with-binding-or-chaining` supports, and names binding and chaining only as examples, so `??` is neither required nor ruled out.
- The force-unwrap lines in `look-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md` test the rule's own condition, a failure that can only mean a programmer error or unrecoverable corrupted state. The build bar's "or the code says why" fits a SHOULD NOT rule.
- `should-throw-plain-error`: the look-for line and both bars now name the same three cases as the rule and `typed-throws-three-cases`; none is narrower than the rule.
- `rationale.md`: the sentence on binding and chaining moved from the Optionals bullet to the Force operators bullet, beside the exception it depends on, and nothing still refers to the removed rule.
- Merge record: `should-unwrap-safely` maps to `should-not-force-unwrap` in both `renames.json` and `rule_aliases` in `artifact.json`. Outside those, `lossless.json`, the research and the saved 1.1.0 version, no cookbook file names the old rule.
- Citations: all 37 rules end with their citation; every cited claim exists, is named by a verdict and is not a `-prior` claim. The only other claim left uncited is `apple-recommends-swiftui`, which belongs to the rule the owner removed.
- Coverage of the bars: each of the 37 rules has its line in `look-for.md` and in both bars.
- `guidelines roles check`: ok, 37 rules, no findings.

## Rulings

- R2.1: fixed — both bars now use the rule's own cases: an internal error, of a library or an app, that stays inside a module or package that always handles it, and generic code that only forwards the errors of the caller's components, with a closure parameter only as an example.
- R2.2: fixed — `should-unwrap-safely` is merged into `should-not-force-unwrap` at SHOULD NOT with its exception kept and `unwrap-with-binding-or-chaining` cited; the paired lines and the rationale are merged, and the old name is mapped in `renames.json`.

## Lint

`cookbook-project guidelines lint cookbook/guidelines/implementing/language/swift`: `adc.guideline.implementing.language.swift: no formatting problem`, exit 0, no errors and no warnings.

lint: clean

verdict: pass
