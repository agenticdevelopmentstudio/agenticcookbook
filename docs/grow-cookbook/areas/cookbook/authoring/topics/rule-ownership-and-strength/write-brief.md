# Write brief: rule-ownership-and-strength

Today is 2026-12-01.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength (new topic)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/owner-list.md.
cookr, this checkout's own (never an installed one): PYTHONPATH=/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/skills/cookr/cli /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P -m cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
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
   research.json that some verdict names. Prior rule names (the names the
   verdicts key on) are fixed; new rules may be named and renamed freely.
5. The owner list (owner-list.md): a prior rule listed there keeps its prior
   text word for word, citing `<rule>-prior`. Only its wording is exempt from
   review, nothing else. Where the prior text has no RFC keyword, one lead-in
   in front of it carries the keyword the old text implied ("In TypeScript,
   the panel MUST be reached this way:"); owner-list.md lists the lead-in, and
   it is the one change accepted. An open question listed there is the
   owner's: the text does not settle it, and it is never a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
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
- leaves every rule on the owner list below worded exactly as its prior
  text, citing its `<rule-name>-prior` claim: `(claim: <rule-name>-prior)`.
  Where the prior text has no MUST, SHOULD or MAY, put one lead-in in front of
  it carrying the keyword the old text implied, and keep the text after it
  word for word;
- settles none of the open questions on the owner list;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft. Never edit research, the owner list or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- engine-owns-mechanism: supported (claims: opa-decouples-policy-from-service, eslint-rule-validates-an-expectation, eslint-project-owns-configuration)
- cookbook-owns-practice-claims: supported (claims: grade-strength-reflects-confidence-net-benefit, grade-expert-opinion-not-evidence, bmj-opinion-without-basis-untrustworthy, w3c-normative-content-defines-conformance)
- team-owns-contracts-and-settings: supported (claims: eslint-project-owns-configuration, eslint-rule-defaults-merged-with-user-options, w3c-discretionary-items, iso-supplier-chosen-characteristics-stated, c-implementation-defined-documented, rfc2119-no-imposed-method)
- one-owner-per-statement-kind: supported (claims: rfc8126-change-controller-named, w3c-normative-content-defines-conformance, iso-commercial-conditions-excluded, opa-decouples-policy-from-service)
- strength-follows-evidence: supported (claims: grade-strength-reflects-confidence-net-benefit, grade-weak-recommendation-under-uncertainty, grade-net-benefit-and-certainty-set-strength, grade-confidence-and-strength-are-separate, grade-strong-despite-low-evidence-paradigms, grade-life-threatening-paradigm, gps-ungraded-statements-must-be-distinguishable, rfc2119-must-only-where-required-or-harm, rfc2026-recommended-from-accepted-wisdom, who-conditional-allows-local-adaptation)
- old-text-is-input-not-evidence: supported (claims: grade-expert-opinion-not-evidence, who-unreviewed-recommendations-updated, bmj-opinion-without-basis-untrustworthy, bmj-keep-opinion-apart-from-evidence)
- contradicted-rule-is-replaced: supported (claims: who-contradicting-evidence-changes-recommendation-through-review, w3c-identify-deprecated-features, eslint-deprecated-rule-names-replacement)
- unsupported-rule-returns-to-team: unsupported (claims: unsupported-rule-returns-to-team-prior, grade-no-recommendation-when-too-speculative, gps-ungraded-statements-must-be-distinguishable, who-unreviewed-recommendations-updated)
- slot-where-no-source-fixes-value: supported (claims: w3c-discretionary-items, iso-supplier-chosen-characteristics-stated, c-implementation-defined-documented, rfc2026-applicability-statement-fixes-values, eslint-rule-defaults-merged-with-user-options, rfc9110-recommended-floor-value)
- team-may-be-stricter: supported (claims: rfc9325-floor-not-ceiling, rfc2026-applicability-statement-fixes-values, w3c-derived-profiles-do-not-contradict, iso-profiles-limited-and-designated)
- differ-from-should-with-reason: supported (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2026-recommended-from-accepted-wisdom, eslint-disable-comment-carries-reason)
- differ-from-must-fails-lint: supported (claims: rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, eslint-error-severity-fails-run, w3c-derived-profiles-do-not-contradict)
- one-home-per-concept: supported (claims: iso-avoid-duplication-refer, iso-repetition-risks-inconsistency, w3c-reference-not-rewrite, dita-conref-reuses-content, whatwg-infra-shared-concepts-referenced, dry-single-authoritative-representation)
- bar-holds-only-what-specialist-establishes: supported (claims: iso-requirements-objectively-verifiable, nist-conformity-assessment-demonstrates-specified-requirements, nist-assessor-parties, iso-neutrality-assessment-requirements-limited, w3c-ics-is-not-conformance)
- overpromising-name-renamed-with-alias: supported (claims: rfc9110-deprecated-alias, eslint-deprecated-rule-names-replacement, rfc8126-deprecated-entries-stay-annotated, semver-deprecation-is-a-versioned-change)
- overlapping-rules-merge-at-lower-strength: unsupported (claims: overlapping-rules-merge-at-lower-strength-prior, grade-lowest-critical-outcome-sets-certainty, iso-identical-wording-identical-provisions)
- misplaced-statement: supported (claims: w3c-normative-content-defines-conformance, iso-commercial-conditions-excluded, bmj-keep-opinion-apart-from-evidence, rfc8126-change-controller-named)
- team-differs-from-should-only-with-reason-never-from-must: supported (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, rfc2026-variance-recorded)
- safety-must-labelled-ungraded: new (claims: gps-ungraded-statements-must-be-distinguishable, gps-overuse-warned, grade-strong-despite-low-evidence-paradigms)
- slot-states-permitted-range: new (claims: w3c-slot-gives-permitted-range, iso-supplier-chosen-characteristics-stated, rfc9110-recommended-floor-value, eslint-rule-defaults-merged-with-user-options)
- slot-has-identifier: new (claims: variability-identify-each-discretionary-item, iso-profiles-limited-and-designated)
- no-slot-for-safety-requirements: new (claims: iso-no-free-choice-for-safety)
- slots-justified-not-indecision: new (claims: w3c-no-option-for-indecision, variability-justify-discretion, iso-profiles-limited-and-designated)
- team-states-its-choices: new (claims: w3c-ics-records-implementation-choices, c-implementation-defined-documented, iso-supplier-chosen-characteristics-stated)
- retired-rule-kept-annotated: new (claims: rfc8126-deprecated-entries-stay-annotated, w3c-identify-deprecated-features, rfc9110-deprecated-alias, semver-deprecation-is-a-versioned-change)
- rule-has-named-change-owner: new (claims: rfc8126-change-controller-named)
- same-wording-same-provision: new (claims: iso-identical-wording-identical-provisions, w3c-same-phrase-same-meaning)

Second-check corrections, refuted (criteria 3 applies to these claims):
- gps-overuse-warned: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- iso-supplier-chosen-characteristics-stated: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- iso-profiles-limited-and-designated: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- w3c-no-option-for-indecision: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- w3c-identify-deprecated-features: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- rfc9110-deprecated-alias: refuted (quote-found yes, supports-claim partly); trust 85 -> 65; a rule citing it cannot carry MUST
- rfc8126-change-controller-named: refuted (quote-found yes, supports-claim partly); trust 82 -> 62; a rule citing it cannot carry MUST
- iso-identical-wording-identical-provisions: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
For each rule below, only the rule's wording is exempt from review; everything else about it is reviewed as usual.

## Prior rules the research could not support

- **unsupported-rule-returns-to-team** — verdict `unsupported` (claims: unsupported-rule-returns-to-team-prior, grade-no-recommendation-when-too-speculative, gps-ungraded-statements-must-be-distinguishable, who-unreviewed-recommendations-updated). Prior text, kept word for word: "An unsupported rule leaves the cookbook and returns to the team as its own policy." It has no RFC keyword: stage 3 keeps it word for word and may put one lead-in in front of it carrying the keyword the old text implied.
  - against: When confidence is too low, a GRADE panel makes no recommendation at all rather than handing the question to someone else.
  - against: GRADE methodologists say users must be able to tell whether a recommendation rests on graded evidence; a good practice statement is labelled, for example 'Ungraded'.
  - against: WHO requires recommendations that were not based on rigorous evidence review to be updated by its evidence process, giving priority to contested areas and areas with new evidence.
- **overlapping-rules-merge-at-lower-strength** — verdict `unsupported` (claims: overlapping-rules-merge-at-lower-strength-prior, grade-lowest-critical-outcome-sets-certainty, iso-identical-wording-identical-provisions). Prior text, kept word for word: "and overlapping rules merge at the lower strength." It has no RFC keyword: stage 3 keeps it word for word and may put one lead-in in front of it carrying the keyword the old text implied.
  - against: When several critical outcomes bear on one recommendation, GRADE takes the lowest certainty among them as the overall certainty.
  - against: ISO/IEC uses identical wording for identical provisions and avoids synonyms.

## Open questions

- Where an unsupported rule goes: back to the team as its own policy (the rule as written), kept in the cookbook as a clearly labelled ungraded statement (GRADE good practice statements), or dropped with no recommendation (GRADE 6.1.4); the sources allow the last two and say nothing of the first.
- At which strength overlapping rules merge: the lower (the rule as written), or the strength the merged rule's own evidence supports after it is re-researched; GRADE's 'lowest quality of evidence for any of the critical outcomes' is the nearest analogue but is about certainty, not about merging rules.
- Whether a tool convention alone earns SHOULD (strength-follows-evidence): no source names a tool convention as a ground for a recommendation; RFC 2026 counts 'generally accepted technical wisdom', which the owner may read as covering it.
- Whether a recorded reason is required to differ from a SHOULD or only that the implications be weighed (RFC 2119 asks only weighing; RFC 9325 and RFC 2026 ask for documented or justified reasons); the same question is open in requirement-keywords.
- What makes a rule name 'overpromising' and so due for a rename: no source defines the trigger; RFC 9110 and ESLint rename for other reasons (a registered alias, a replaced rule).
- Whether a safety-duty MUST needs GRADE-style criteria (a paradigmatic situation with low regret if later evidence disagrees) or only a label; GRADE gives both, the rule as written gives only the label.
- Whether a team may differ from a MUST by not claiming conformance (ISO/IEC 3.3.3 ties 'no deviation' to claiming conformance; RFC 2026 9.1 allows a recorded variance), or never, as conventions.md says.

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `cookbook/index.json` and `cookbook/guidelines/INDEX.md`: the guideline is not registered. Its id `0eab597e-13c6-4678-ac9f-4384d1aec25d` does not appear in `cookbook/index.json`, and `guidelines/INDEX.md` has no line for it. That breaks template-conformance `must-have-index-entry-and-matching-rdid`, and it is why whole-cookbook `cookr validate` reports `guidelines` index drift. It is also lint FM-03 below. Fix: add the index.json entry `{"implementations": [], "kind": "guideline", "path": "guidelines/cookbook/authoring/rule-ownership-and-strength", "rdid": "adc.guideline.cookbook.authoring.rule-ownership-and-strength"}`, as the sibling drafts did, and regenerate `guidelines/INDEX.md` with `cookr update`.
- R1.2: `rules.md`, `team-differs-from-should-only-with-reason-never-from-must`: the rule cites `rfc2026-variance-recorded`, and that claim argues against it. The claim and its quote ("the IESG may enter a particular specification into ... the standards track even though some of the requirements of this document have not or will not be met") allow a recorded departure from requirements. The rule says a team MUST NOT differ "from a cookbook MUST at all". A rule cannot follow from a claim that permits what the rule forbids (source fidelity: every rule follows from the claims it cites). The weakest citation of this MUST NOT rule is therefore a permission. This is the only rule that cites a claim running against it. Fix: remove `rfc2026-variance-recorded` from this rule's citation. Keep the claim cited by moving it to `differ-from-should-with-reason`, the MAY rule, whose permission to differ with a record it does support. The rationale already explains the variance and leaves the conformance question to the owner, so it needs no change.
- R1.3: `rationale.md`: two bullets state as fact the parts of claims that the second check refuted.
    - The `one-owner-per-statement-kind` … bullet says "IANA names one change controller per registered value". The second check found that RFC 8126 only advises naming a change controller, and advises one per value only for registries that accept outside registrations (`rfc8126-change-controller-named`, refuted).
    - The `overpromising-name-renamed-with-alias` bullet says "HTTP keeps x-gzip as a deprecated alias of gzip". The second check found that RFC 9110 never calls x-gzip deprecated or an alias, and says only that recipients SHOULD treat the two as equivalent (`rfc9110-deprecated-alias`, refuted).
    Fix: reword both to what the sources hold. IANA must know who may change a registration, and RFC 8126 advises naming a change controller. HTTP recipients treat x-gzip as equivalent to gzip. Say, as the `rule-has-named-change-owner` and safety bullets already do, that the second check found the claim only partly supported.
- R1.4: `intro.md`, second paragraph: "belongs to the Requirement Keywords guideline" names a sibling by its title. Cross-recipe-consistency `must-reference-siblings-by-uuid` requires an in-text `[<rdid>](cookbook:<uuid>)` link, and the sibling guidelines `guideline-formatting` and `activity-triggers` use that form. Fix: link it as `[adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad)`.
- R1.5: `what-a-reviewer-looks-for.md`: the review focus does not match the strengths and set of the named rules. Every instance:
    - Wrong strength: the first sentence, the unconditional checks, holds the SHOULD rules `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings` and `misplaced-statement` ("each statement sits in the layer that owns its kind ..."). It puts them beside the MUST checks instead of in the "For each SHOULD rule" sentence.
    - Missing MUST rules: `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength` do not appear.
    - Missing SHOULD rules: `rule-has-named-change-owner`, `safety-must-used-sparingly` and `contradicted-rule-is-replaced` do not appear.
    - No backing rule: it checks "a rule's strength set by its weakest claim", which no named rule states. `strength-follows-evidence` says mandating sources give MUST, split sources or a tool convention give SHOULD, and a labelled safety duty may stay MUST. No claim states a "weakest claim" principle either.
    Fix: move the ownership and misplacement checks into the SHOULD sentence. Add the two MUST rules and the three missing SHOULD rules. State the strength check in `strength-follows-evidence`'s own terms.
- R1.6: `setting-a-rule-s-strength.md`, step 2: the how-to does not match `strength-follows-evidence`. It drops the rule's "or a tool convention give SHOULD", whether a tool convention earns SHOULD being an open owner question that the rule keeps as written. It also adds two things no rule or claim states: "take the strength the weakest of them supports" and "a permission gives MAY". A how-to holds how to keep the rules (gf-roled-parts), so it may not add to them or change them. Fix: restate step 2 in the rule's terms ("sources that mandate it give MUST; split sources or a tool convention give SHOULD"). Drop the weakest-claim and permission clauses, or back them with a named rule that cites research.

Lint failed (`lint: fail 1`): fix each lint error in the draft. The review's `## Lint` section:

````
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
````

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- R1.1: registering the guideline in `cookbook/index.json` and regenerating `guidelines/INDEX.md` (and the lint FM-03 failure it causes) is not the draft's to fix: the write brief says "Edit only the draft", the author's role forbids touching indexes ("Touch indexes, `triggers.yaml`, or approval metadata | That is the cookbook's file-management job, not authoring"; Method step 6), and conventions.md assigns the index entry to `cookr update` at integration; no text in the guideline can change it, so it belongs to the integrate stage
