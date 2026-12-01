# Review: rule-ownership-and-strength

## Findings

none

## Checked

- `cookr roles check`: ok, 28 rules, no findings. All four compiled skills are produced.
- Whole-cookbook `cookr validate`: passes, exit 0. Index drift is `ok` for `guidelines/INDEX.md`. The only rows that name this artifact are the two expected `owner-decides` warnings, for `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength`.
- `cookbook/index.json` holds `0eab597e-13c6-4678-ac9f-4384d1aec25d` with path `guidelines/cookbook/authoring/rule-ownership-and-strength` and rdid `adc.guideline.cookbook.authoring.rule-ownership-and-strength`. `guidelines/INDEX.md` lists it at line 401.
- `rules.md`: `rfc2026-variance-recorded` is gone from `team-differs-from-should-only-with-reason-never-from-must` and now sits on `differ-from-should-with-reason` (MAY), where its permission to depart from a requirement with a record fits. The claim is still cited. The MUST NOT rule now cites only mandating claims (`rfc2119-must-absolute`, `iso-requirement-no-deviation-if-conformance-claimed`) plus the two SHOULD-reason claims.
- `rationale.md`, ownership bullet: it now says IANA must know who is authorized to change a registered value and that RFC 8126 advises naming a change controller. Both match the quote and `trust.basis` of `rfc8126-change-controller-named`. It says the second check found the claim only partly supported.
- `rationale.md`, `overpromising-name-renamed-with-alias` bullet: it now says HTTP recipients treat x-gzip as equivalent to gzip, which matches the quote of `rfc9110-deprecated-alias`. It notes the claim was found only partly supported. Its "cannot carry MUST" agrees with the rule's SHOULD.
- `intro.md`: the sibling is linked as `[adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad)`. The UUID resolves in index.json (validate's link check passes).
- `what-a-reviewer-looks-for.md`:
  - The MUST sentence holds exactly the 6 MUST rules, including the two owner-list rules.
  - The SHOULD sentence covers all 20 SHOULD rules. The ownership and misplacement checks moved into it, and `rule-has-named-change-owner`, `safety-must-used-sparingly` and `contradicted-rule-is-replaced` were added.
  - The strength check is in `strength-follows-evidence`'s own terms, tool-convention clause included. No "weakest claim" check remains.
  - The new MAY sentence covers both MAY rules. Its "tightens rather than contradicting" rests on `w3c-derived-profiles-do-not-contradict`, which `team-may-be-stricter` cites.
- `setting-a-rule-s-strength.md`, step 2: it restates `strength-follows-evidence` ("sources that mandate it give MUST; split sources or a tool convention give SHOULD"). The weakest-claim and permission-gives-MAY clauses are dropped.
- The review bar still sorts 6 MUST, 20 SHOULD and 2 MAY, matching the keywords in `rules.md` after this round's citation move.
- Owner-list rules: both keep their prior text word for word behind their listed lead-ins, citing only their `-prior` claims. The open questions stay unsettled: the tool-convention ground stays in step 2 and in the reviewer text as the rule states it.

## Rulings

- R1.1: fixed — the author disputed it as the integrate stage's job, but the entry was registered this round (commit b916bc2d "register in index via cookr update"): index.json holds the exact entry asked for, `guidelines/INDEX.md` lists the guideline, and `cookr validate` reports no guidelines index drift.
- R1.2: fixed — `rfc2026-variance-recorded` moved from the MUST NOT rule to `differ-from-should-with-reason`, as asked.
- R1.3: fixed — both rationale bullets now state only what the sources hold and say that the second check found the claims only partly supported.
- R1.4: fixed — intro links requirement-keywords by `[rdid](cookbook:uuid)`.
- R1.5: fixed — the review focus now has exactly the 6 MUST rules in its MUST sentence, all 20 SHOULD rules in its SHOULD sentence and the 2 MAY rules in its MAY sentence. Its strength check is stated in `strength-follows-evidence`'s terms.
- R1.6: fixed — step 2 is restated in the rule's terms, with no weakest-claim or permission clause.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` (compiled with `cookr compile`; whole-cookbook `cookr validate` passed):

- [PASS] FM-01 to FM-13, including FM-03 (the index entry now exists with the matching path and rdid) and FM-11a (links resolve).
- [PASS] GF-01, GF-02, gf-research-folder, gf-rule-cites-research, gf-change-history.
- [WARN] gf-triggers-field: no `triggers` field in the frontmatter.
- [WARN] conv-research-cited: `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength` cite their `-prior` claims. The owner list requires this, so it is not a finding.
- [WARN] rule-specific-and-unambiguous: the same two owner-list rules read awkwardly behind their lead-ins. Their wording is exempt under the owner list, so it is not a finding.
- [WARN] one-requirement-per-rule: `team-differs-from-should-only-with-reason-never-from-must` joins two requirements. The rule's text did not change this round and no cited claim makes it wrong, so it is not reviewed again.
- [WARN] GF-04: no `## Compliance` section.

```
=== LINT SUMMARY ===
Artifact: rule-ownership-and-strength
Type: guideline
Pass: 24 | Warn: 5 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: pass
