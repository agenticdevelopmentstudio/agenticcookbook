# Review: flaky-test-prevention

## Findings

- The text changed this round says twice that the shuffled-run rule lives only in properties-of-good-tests and is not restated here. Yet this guideline still states `run-tests-in-random-order`, which it must keep because the verdict is `new`. Both statements contradict the rule beside them (recipe-quality completeness/clarity):
  - `rules.md`, the paragraph under **Isolation and order**: "…[properties-of-good-tests], which also holds the checks that shuffle a suite's order and set the shuffle's seed. This guideline does not restate those rules: shared mutable state and order dependence appear here only as causes…". The next bullet is `run-tests-in-random-order`, a shuffled-run-with-seed rule.
  - `intro.md`, second paragraph: properties-of-good-tests "sets out … and the shuffled runs that find order-dependent tests; this guideline names them only as causes of flakiness and links there for the rules". The shuffled runs are not only named as a cause here. They are a rule here.

  Fix: in both places, limit "not restated" to isolation and order independence (shared mutable state, order dependence). Then say that this guideline keeps `run-tests-in-random-order`, at the MAY that properties-of-good-tests gives shuffled runs (`check-order-independence-with-shuffled-runs`, `reproduce-shuffled-runs-from-seed`), because this topic's research also asks that the seed be reported or set. `rationale.md`'s **Isolation and order** bullet already says this correctly.

## Checked

- R1.1: the `rationale.md` **Causes** sentence now says that the unquoted shares are those of the causes after the top three, which agrees with step 1 and `luo-top-three-causes`.
- R1.2: the `look-for.md` `no-real-network-in-unit-tests` line is one clause ("instead of a test double at the boundary").
- R1.3: it is recorded under "From flaky-test-prevention's review" in `docs/grow-cookbook/areas/testing/topics/flaky-test-quarantine/write-brief.md`.
- Merge of the isolation rules: `no-shared-mutable-state` and `order-independent-tests` are gone. The retired rules `must-not-share-mutable-state` and `must-not-depend-on-execution-order` map to `guard-against-reported-flakiness-causes` in both `renames.json` and `artifact.json` `rule_aliases`, with the same mapping. The survivor is SHOULD, the same strength as the merged SHOULD NOT rules, so the merge does not raise strength. Its list of causes now names shared mutable state and lack of isolation.
- The guard rule's two new citations, `tests-isolated-from-each-other` and `clean-shared-state-fixes-order-dependence`, exist in research.json. Verdicts name them, and both are advice-level, so they support SHOULD.
- Isolation homed in properties-of-good-tests: that guideline has `should-be-isolated` (SHOULD, no shared mutable state, order-independent), `check-order-independence-with-shuffled-runs` (MAY) and `reproduce-shuffled-runs-from-seed` (MAY). So the link and the claim that the rules have their home there are accurate.
- `run-tests-in-random-order` lowered to MAY. This matches the strength the home guideline gives the same practice (cross-recipe-consistency), and `rationale.md` explains the change. Its claims are advice-level ("can help"), so MAY does not overstate them. The look-for, review and build lines were rewritten to match a MAY ("where the suite runs in a random order, its seed is reported or set").
- No look-for, review or build line still names a removed rule. Each of the 15 rules has one line in each of the three parts.
- Every rule ends with one `(claims:` citation. Every cited id exists and some verdict names it, and no rule cites a `-prior` claim (checked by script). Every verdict has its rule, or a rename that maps it to one.
- Strength: no rule is MUST. Every rule is at or below the strength of its weakest claim.
- Frontmatter: the `summary` was rewritten to match the new text and is 149 characters. `related` keeps properties-of-good-tests (e5af9ba5-…).
- `preventing-flaky-tests.md` step 2 was rewritten as "Shake the order". It is informative, its tool claims are unchanged, and it links the isolation rules to their home.
- `cookr roles check`: ok, with 15 rules, no findings and four roled skills.

## Rulings

- R1.1: fixed — the Causes sentence now says that the unquoted shares are those of the causes after the top three.
- R1.2: fixed — the look-for line is reduced to one clause naming a test double at the boundary.
- R1.3: routed — it belongs to sibling `adc.guideline.testing.flaky-test-quarantine` and is recorded in that sibling's write-brief.md.

## Lint

lint-artifact v2.0.2 on `cookbook/guidelines/testing/flaky-test-prevention` (1.1.1): `cookr validate` passed. Pass: 36 | Warn: 6 | Fail: 0. RESULT: CLEAN.
Warnings:
- keep-rule-lists-short: the "Isolation and order" and "Before merge" subsections hold one rule each.
- list-items-share-one-structure: `should-quarantine-flaky-tests-immediately` and `should-not-rely-on-system-clock` are shaped differently from the other rules.
- rule-in-standardized-form: `should-not-rely-on-system-clock`.
- one-requirement-per-rule: `guard-against-reported-flakiness-causes`.
- no-subjective-terms: "immediately", "soon", "overly strict", "wherever possible", and "the level at which engineers stop trusting".
- change-history-explains-changes: the 1.1.1 entry.

lint: clean

verdict: fail
