# Review: dependency-tracking

## Findings

- `rules.md` line 48, `reduce-dependencies-before-tracking`: this round added the clause "before the dependencies that remain are tracked". None of the rule's cited claims holds it. reduce-dependencies-by-team-design and less-minimise-dependencies-feature-teams say teams and architecture minimise dependencies between teams. each-dependency-halves-on-time-chance says each dependency halves the chance of finishing on time. None of them orders reducing before tracking, so the clause fails source fidelity (criterion 2: every word added to a rule must be covered by a claim it cites). It is the only instance in the changed text. It also leaves the rule out of step with its build line (`a-build-must-establish.md` line 28), which R1.1 matched to the rule word for word and which does not carry the clause. Fix: remove the clause so the rule reads as it did in round 2. Dispute L2.6 in disputes.md instead: the only word the tripwire finds missing, "before", is still in the rule's own name `reduce-dependencies-before-tracking`, and no cited claim can cover adding it to the rule's text.

## Checked

- The guideline folder matches draft.md. `rules.md` is the draft's `## Rules` section. The examples row, the rationale paragraph and the new review bullet match the diff.
- `cookr roles lossless <folder> --base f7736c69… --draft` reports `missing: []` and judged-fail 0. No tripwire fails for L2.1, L2.3, L2.5 or L2.6. The 11 entries it reports are `stale` (pins that need re-judging), and the `### Finding and recording dependencies` entry is `unused` now that the heading is back verbatim. Both are stage 5's to handle (re-judge, or tidy lossless.json), not the author's.
- `a-complete-review-must-establish.md` line 4 (new): the check "the team structure was considered for dependencies it could remove" asks no more than `reduce-dependencies-before-tracking`, and it says outright that removing any one dependency is not required. It is consistent with R1.1.
- `rationale.md` (changed paragraph): the earlier MUST text of `dependency-has-type-and-status` and `blocked-dependency-linked-to-affected-work` is recorded as history. The demotion to SHOULD agrees with routing.md, which marks both rules contradicted and says to write them from the research at the strength it supports. Lossless reports both base rules as `replaced`. No rule cites a `-prior` claim.
- `rules.md` headings: `dependency-has-type-and-status` moved under "Finding and recording dependencies", and a new "Owners and need-by dates" heading sits over the owner and need-by rules. No rule text or citation changed apart from line 48, and the slot name `dependency-type-vocabulary` is unchanged.
- `examples.md` line 12: "4 days" in the Days blocked column. This restores the base figure and agrees with the MAY rule `count-days-dependency-blocked`.
- `cookr roles check`: ok. 28 rules, no findings, and all four role skills compile.

## Rulings

- L2.1: fixed — `a-complete-review-must-establish.md` line 4 now holds the sentence's words and the check passes the tripwire.
- L2.2: fixed — `rationale.md` now states the earlier text as written: "two MUST rules, each kept with no exception", with both rules' content. The demotion to SHOULD is the replacement routing.md records for these contradicted rules, and lossless accounts for it as `replaced`.
- L2.3: fixed — the examples row reads "4 days" again.
- L2.4: fixed — `rationale.md` keeps "The two MUST rules were the prior text kept for the owner…", with its MUST and its "two", and adds that the routing has settled the question at SHOULD.
- L2.5: fixed — the heading `### Finding and recording dependencies` is back verbatim in `rules.md`, and lossless now lists its moved entry as unused.
- L2.6: open — the tripwire passes, but only because the rule text gained "before the dependencies that remain are tracked", which no cited claim covers (see Findings). The author's rule for a lost sentence no cited claim can cover is to dispute it, not to add it uncovered.

## Lint

/lint-artifact (against `guideline-formatting/rules.md`) on `cookbook/guidelines/planning/project-management/dependency-tracking`: Pass 27, Warn 3, Fail 0. `RESULT: CLEAN — artifact passes all checks.` `cookr validate` reports nothing against this artifact.

The three warnings:
- GF-04: there is no `## Compliance` section. "A complete review must establish" and "A build must establish" carry the checks.
- keep-rule-lists-short: "A build must establish" is a single list of 28 items.
- informative-part-says-so: the first sentences of Slots, What a reviewer looks for, A complete review must establish and A build must establish do not say the part is informative.

lint: clean

verdict: fail
