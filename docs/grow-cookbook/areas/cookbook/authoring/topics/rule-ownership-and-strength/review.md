# Review: rule-ownership-and-strength

## Findings

- `cookbook/index.json` and `cookbook/guidelines/INDEX.md`: the guideline is not registered. Its id `0eab597e-13c6-4678-ac9f-4384d1aec25d` does not appear in `cookbook/index.json`, and `guidelines/INDEX.md` has no line for it. That breaks template-conformance `must-have-index-entry-and-matching-rdid`, and it is why whole-cookbook `cookr validate` reports `guidelines` index drift. It is also lint FM-03 below. Fix: add the index.json entry `{"implementations": [], "kind": "guideline", "path": "guidelines/cookbook/authoring/rule-ownership-and-strength", "rdid": "adc.guideline.cookbook.authoring.rule-ownership-and-strength"}`, as the sibling drafts did, and regenerate `guidelines/INDEX.md` with `cookr update`.
- `rules.md`, `team-differs-from-should-only-with-reason-never-from-must`: the rule cites `rfc2026-variance-recorded`, and that claim argues against it. The claim and its quote ("the IESG may enter a particular specification into ... the standards track even though some of the requirements of this document have not or will not be met") allow a recorded departure from requirements. The rule says a team MUST NOT differ "from a cookbook MUST at all". A rule cannot follow from a claim that permits what the rule forbids (source fidelity: every rule follows from the claims it cites). The weakest citation of this MUST NOT rule is therefore a permission. This is the only rule that cites a claim running against it. Fix: remove `rfc2026-variance-recorded` from this rule's citation. Keep the claim cited by moving it to `differ-from-should-with-reason`, the MAY rule, whose permission to differ with a record it does support. The rationale already explains the variance and leaves the conformance question to the owner, so it needs no change.
- `rationale.md`: two bullets state as fact the parts of claims that the second check refuted.
  - The `one-owner-per-statement-kind` … bullet says "IANA names one change controller per registered value". The second check found that RFC 8126 only advises naming a change controller, and advises one per value only for registries that accept outside registrations (`rfc8126-change-controller-named`, refuted).
  - The `overpromising-name-renamed-with-alias` bullet says "HTTP keeps x-gzip as a deprecated alias of gzip". The second check found that RFC 9110 never calls x-gzip deprecated or an alias, and says only that recipients SHOULD treat the two as equivalent (`rfc9110-deprecated-alias`, refuted).

  Fix: reword both to what the sources hold. IANA must know who may change a registration, and RFC 8126 advises naming a change controller. HTTP recipients treat x-gzip as equivalent to gzip. Say, as the `rule-has-named-change-owner` and safety bullets already do, that the second check found the claim only partly supported.
- `intro.md`, second paragraph: "belongs to the Requirement Keywords guideline" names a sibling by its title. Cross-recipe-consistency `must-reference-siblings-by-uuid` requires an in-text `[<rdid>](cookbook:<uuid>)` link, and the sibling guidelines `guideline-formatting` and `activity-triggers` use that form. Fix: link it as `[adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad)`.
- `what-a-reviewer-looks-for.md`: the review focus does not match the strengths and set of the named rules. Every instance:
  - Wrong strength: the first sentence, the unconditional checks, holds the SHOULD rules `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings` and `misplaced-statement` ("each statement sits in the layer that owns its kind ..."). It puts them beside the MUST checks instead of in the "For each SHOULD rule" sentence.
  - Missing MUST rules: `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength` do not appear.
  - Missing SHOULD rules: `rule-has-named-change-owner`, `safety-must-used-sparingly` and `contradicted-rule-is-replaced` do not appear.
  - No backing rule: it checks "a rule's strength set by its weakest claim", which no named rule states. `strength-follows-evidence` says mandating sources give MUST, split sources or a tool convention give SHOULD, and a labelled safety duty may stay MUST. No claim states a "weakest claim" principle either.

  Fix: move the ownership and misplacement checks into the SHOULD sentence. Add the two MUST rules and the three missing SHOULD rules. State the strength check in `strength-follows-evidence`'s own terms.
- `setting-a-rule-s-strength.md`, step 2: the how-to does not match `strength-follows-evidence`. It drops the rule's "or a tool convention give SHOULD", whether a tool convention earns SHOULD being an open owner question that the rule keeps as written. It also adds two things no rule or claim states: "take the strength the weakest of them supports" and "a permission gives MAY". A how-to holds how to keep the rules (gf-roled-parts), so it may not add to them or change them. Fix: restate step 2 in the rule's terms ("sources that mandate it give MUST; split sources or a tool convention give SHOULD"). Drop the weakest-claim and permission clauses, or back them with a named rule that cites research.

## Checked

- `cookr roles check`: ok, 28 rules, no findings. The four compiled skills (builder, build-verifier, reviewer, review-verifier) are produced.
- Whole-cookbook `cookr validate`: the only rows naming this artifact are the two expected `owner-decides` warnings, for `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength`. The Roles and Research checks pass. The run fails only on index drift, which is in Findings.
- Every one of the 27 verdict rule names is a named rule in `## Rules`. The one added rule, `safety-must-used-sparingly`, is a new name split out of the `safety-must-labelled-ungraded` verdict.
- Every rule ends with one `(claim: …)` or `(claims: …)` citation with nothing after it. Every cited id exists in research.json, and some verdict names each one.
- Every claim named by a `supported` or `new` verdict is cited by at least one rule. The only claims left uncited are `grade-no-recommendation-when-too-speculative` and `grade-lowest-critical-outcome-sets-certainty`, which only `unsupported` verdicts name, and `rfc8174-normative-without-keywords`, which no verdict names.
- Strength rule: no MUST or MUST NOT rule cites any of the eight refuted claims (`gps-overuse-warned`, `iso-supplier-chosen-characteristics-stated`, `iso-profiles-limited-and-designated`, `w3c-no-option-for-indecision`, `w3c-identify-deprecated-features`, `rfc9110-deprecated-alias`, `rfc8126-change-controller-named`, `iso-identical-wording-identical-provisions`). Every rule citing one is at SHOULD or MAY. No claim had its citation dropped.
- Apart from the `team-differs-...` citation in Findings, the MUST rules rest on mandating claims:
  - `safety-must-labelled-ungraded`: "users must be able to clearly distinguish".
  - `old-text-is-input-not-evidence`: GRADE says expert opinion is not evidence, WHO requires unreviewed recommendations to be updated, and the BMJ says "structures need to be in place".
  - `no-slot-for-safety-requirements`: ISO/IEC says "not acceptable in the case of health and safety requirements".
- Owner-list rules: `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength` keep their prior text word for word. Each carries exactly the lead-in owner-list.md lists and cites only its `-prior` claim.
- Open questions are left unsettled: the tool-convention ground, recorded reason versus weighing, the overpromising trigger, safety-MUST criteria, differing from a MUST without claiming conformance, and where unsupported rules go and at what strength overlapping rules merge. The rationale names each one as the owner's.
- Frontmatter:
  - The summary is 154 characters and describes the new text.
  - The tags (`authoring`, `rule-ownership`, `rule-strength`, `value-slots`, `evidence`) fit the text and share `authoring` with the siblings.
  - `platforms: []` matches every authoring sibling.
  - `related` holds the UUIDs of requirement-keywords and guideline-formatting, and both resolve in index.json.
  - `references` lists every source a cited claim uses. The only research source missing, RFC 8174, backs no cited claim.
- Structure: there is an intro with the summary statement and a conformance statement. Every non-intro, non-history part has a valid role, including rules, how-to, examples, review-focus, review-bar, build-bar, rationale and references. Change History comes last. Every informative part says so at its start.
- The build bar has exactly one line per named rule (28) and names nothing else.
- The review bar sorts the rules correctly: 6 MUST, 20 SHOULD and 2 MAY, matching each rule's keyword.
- The rationale has a bullet for all 28 rules, so every SHOULD rule has its rationale (behavioral-requirements `must-explain-rationale-for-should-requirements`).
- RFC 2119 keywords are uppercase in every rule. No rule uses a weaker synonym.
- The examples are informative and illustrate the rules: a misplaced path, a slot with its identifier, range and default, a labelled safety duty, and a rename with an alias.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` (compiled cleanly):

```
[PASS] FM-01: Frontmatter present (artifact.json meta)
[PASS] FM-02: id is a valid UUID (0eab597e-13c6-4678-ac9f-4384d1aec25d)
[FAIL] FM-03: Index entry matches folder
       -> No entry in cookbook/index.json, cookbook/index/ or cookbook/index.md
          (no match for the id or "rule-ownership"). The artifact is unregistered.
[PASS] FM-04: type is guideline
[PASS] FM-05: version 1.0.0
[PASS] FM-06: All required fields present; no domain field
[PASS] FM-07: license MIT
[PASS] FM-08: copyright "2026 Mike Fullerton"
[PASS] FM-09: created/modified are ISO dates
[PASS] FM-10: summary is non-empty
[PASS] FM-11: H1 "Rule Ownership and Strength" matches title
[WARN] FM-11a: Links resolve
       -> related holds two UUIDs (456f23bd…, 99eb40d3…); not confirmed by the linter
          (this review confirmed both resolve in cookbook/index.json)
[PASS] FM-12: Change History has a 1.0.0 row
[PASS] FM-13: No TODO/TBD/FIXME/placeholder text
[PASS] GF-01: Summary statement follows H1
[PASS] GF-02: Structured guidance (28 named bullets under subsections)
[PASS] GF-03: RFC 2119 keywords in all 28 rules
[PASS] gf-named-rules: 28 named kebab-case rules, names unique
[PASS] gf-roled-parts: every part has a valid role; rules, review-focus, review-bar, build-bar present; no routes
[PASS] build-bar: 28 one-per-rule lines match the 28 rules
[PASS] gf-research-folder: research.json and research.md present, four headings in order
[PASS] gf-rule-cites-research: every cited claim id exists and is covered by a verdict
[WARN] no-skipped-heading-levels
       -> rules.md opens at ### under the H1 (the compiler supplies ## Rules)
[WARN] GF-04: Compliance section
       -> no ## Compliance part; roled guidelines carry compliance in the bars

=== LINT SUMMARY ===
Artifact: rule-ownership-and-strength
Type: guideline
Pass: 21 | Warn: 3 | Fail: 1
RESULT: NOT CLEAN — 1 failing check.
```

lint: fail 1

verdict: fail
