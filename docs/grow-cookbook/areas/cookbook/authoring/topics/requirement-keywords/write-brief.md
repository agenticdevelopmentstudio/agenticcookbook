# Write brief: requirement-keywords

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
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

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- gf-rfc-keywords: contradicted (claims: gf-rfc-keywords-prior, rfc8174-keywords-not-required, qa-consistent-style-tell-readers, qa-keywords-easy-to-spot, atkins-is-statements-must-equivalent)
- gf-rfc-keywords-uppercase: slot (claims: gf-rfc-keywords-uppercase-prior, rfc8174-uppercase-only-meaning, rfc8174-lowercase-normal-meaning, rfc7322-cite-or-specify-interpretation, infra-lowercase-willful-violation, bikeshed-lowercase-conformance-text, qa-bold-lowercase-normative, iesg-declare-lowercase-convention)
- use-rfc-2119-keywords-for-behavioral-requirements: contradicted (claims: use-rfc-2119-keywords-for-behavioral-requirements-prior, rfc8174-keywords-not-required, qa-consistent-style-tell-readers, qa-keywords-easy-to-spot)
- rule-uses-rfc-2119-keywords: contradicted (claims: rule-uses-rfc-2119-keywords-prior, qa-requirements-imperative-mandatory, rfc8174-keywords-not-required, qa-keywords-easy-to-spot)
- must-is-absolute-requirement: supported (claims: rfc2119-must-absolute, rfc2119-must-not-absolute-prohibition, iso-requirement-no-deviation)
- should-is-recommendation: supported (claims: rfc2119-should-weigh-before-deviating, rfc2119-should-not-weigh-before-implementing, iso-recommendation-preferred)
- may-is-optional-behavior: supported (claims: rfc2119-may-truly-optional, iso-permission)
- follow-must-address-should-checks: contradicted (claims: follow-must-address-should-checks-prior, rfc2119-must-absolute, rfc2119-should-weigh-before-deviating, rfc9325-document-compelling-reasons, qa-conformance-levels)
- approve-on-zero-fail: contradicted (claims: approve-on-zero-fail-prior, eslint-error-for-merge-enforcement, github-code-scanning-error-fails-check, vale-only-errors-exit-nonzero, spectral-only-errors-fail)
- keywords-meaningful-only-in-uppercase: supported (claims: rfc8174-uppercase-only-meaning, rfc8174-lowercase-normal-meaning, infra-lowercase-willful-violation, rfc7322-cite-or-specify-interpretation, iesg-should-means-should-disagreement)
- lowercase-keyword-in-rule-text-flagged: supported (claims: sperberg-mcqueen-all-instances-fails, fantasai-ordinary-sense-editorial-error, atkins-lint-unmarked-keywords, eslint-warn-for-manual-review, atkins-all-uses-2119-confusing)
- state-the-keyword-interpretation: supported (claims: rfc2119-incorporate-phrase, rfc8174-boilerplate, rfc7322-cite-or-specify-interpretation, bikeshed-lowercase-conformance-text, idnits-boilerplate-warning)
- state-how-keywordless-text-is-read: supported (claims: qa-consistent-style-tell-readers, rfc8174-keywords-not-required, atkins-is-statements-must-equivalent, infra-must-implied-in-algorithm, infra-non-normative-by-default)
- no-keywords-in-non-normative-text: supported (claims: mos-no-keywords-in-informative, infra-keywords-not-in-non-normative, qa-avoid-normative-language-in-informative, caceres-avoid-lowercase-in-non-normative, atkins-lint-unmarked-keywords)
- keyword-sets-finding-severity: supported (claims: sarif-level-error, sarif-level-warning, sarif-level-note, eslint-severity-levels, eslint-error-for-merge-enforcement, qa-requirements-imperative-mandatory, qa-good-practices-should, vale-rule-levels, vale-level-configurable, markdownlint-error-warning-config, sarif-configuration-override)
- warn-findings-do-not-block: supported (claims: eslint-severity-levels, eslint-max-warnings, vale-only-errors-exit-nonzero, spectral-only-errors-fail, spectral-fail-severity, markdownlint-cli2-exit-codes, github-code-scanning-error-fails-check, github-threshold-configurable)
- one-keyword-per-requirement: supported (claims: qa-subject-keyword-operation)
- use-core-keyword-subset: supported (claims: infra-limit-to-core-keywords, atkins-infra-subset-good, rfc2119-must-absolute)
- no-mixed-case-negation-or-may-not: supported (claims: iso-no-may-not, rfc2119-must-not-absolute-prohibition, rfc8174-uppercase-only-meaning)
- one-keyword-set-never-mixed: supported (claims: iso-no-must-for-shall, qa-whatever-style-stick-to-it, sperberg-mcqueen-iso-without-uppercase, duerst-shall-rare-in-prose)
- keywords-only-where-required: supported (claims: rfc2119-use-sparingly, qa-keywords-easy-to-spot, sperberg-mcqueen-focuses-attention, mos-uppercase-em-rfc2119, atkins-drop-formatting-requirement)
- label-normative-and-informative-content: new (claims: qa-label-normative-informative, mos-examples-notes-informative, infra-non-normative-by-default, bikeshed-normative-except-marked)
- non-keyword-verbs-in-informative-text: new (claims: infra-non-normative-alternatives, iso-can-vs-may, iesg-rewording-reduces-clarity)

Second-check corrections, refuted (criteria 3 applies to these claims):
- rfc9325-document-compelling-reasons: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **gf-rfc-keywords** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Using the keywords is not required: normative text does not need them and much normative text does not use them. (IETF (RFC Editor); claim `rfc8174-keywords-not-required`)
  - from: Specifications state conformance requirements in several styles (RFC 2119 keywords, imperative voice, descriptive assertions) and should tell readers which styles are used. (W3C; claim `qa-consistent-style-tell-readers`)
  - from: RFC 2119 keywords are a technique (not a requirement) that makes conformance requirements easy to spot. (W3C; claim `qa-keywords-easy-to-spot`)
  - from: A spec editor holds that statements that something 'is' X, and 'To X:' algorithm steps, are MUST-equivalent though they carry no keyword, so keyword formatting alone misses many requirements. (W3C spec-prod mailing list archive; claim `atkins-is-statements-must-equivalent`)
- **use-rfc-2119-keywords-for-behavioral-requirements** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Using the keywords is not required: normative text does not need them and much normative text does not use them. (IETF (RFC Editor); claim `rfc8174-keywords-not-required`)
  - from: Specifications state conformance requirements in several styles (RFC 2119 keywords, imperative voice, descriptive assertions) and should tell readers which styles are used. (W3C; claim `qa-consistent-style-tell-readers`)
  - from: RFC 2119 keywords are a technique (not a requirement) that makes conformance requirements easy to spot. (W3C; claim `qa-keywords-easy-to-spot`)
- **rule-uses-rfc-2119-keywords** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: The W3C QA Framework writes its Requirements in the imperative and declares them mandatory, equivalent to MUST statements: an imperative with no keyword can carry MUST force when the document says so. (W3C; claim `qa-requirements-imperative-mandatory`)
  - from: Using the keywords is not required: normative text does not need them and much normative text does not use them. (IETF (RFC Editor); claim `rfc8174-keywords-not-required`)
  - from: RFC 2119 keywords are a technique (not a requirement) that makes conformance requirements easy to spot. (W3C; claim `qa-keywords-easy-to-spot`)
- **follow-must-address-should-checks** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: MUST, and its synonyms REQUIRED and SHALL, marks an absolute requirement of the specification. (IETF (RFC Editor); claim `rfc2119-must-absolute`)
  - from: SHOULD (RECOMMENDED) allows valid reasons to ignore an item in particular circumstances, but its full implications must be understood and carefully weighed before choosing a different course. (IETF (RFC Editor); claim `rfc2119-should-weigh-before-deviating`)
  - from: A BCP expects those who do not conform to its recommendations to provide documentation of compelling reasons; documentation of a deviation is expected, not required by the keyword definitions. (IETF (RFC Editor); claim `rfc9325-document-compelling-reasons`)
  - from: Conformance can be reported at two levels: meeting every MUST, or meeting every MUST and every SHOULD. (W3C; claim `qa-conformance-levels`)
- **approve-on-zero-fail** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Rules are set to error to enforce compliance in CI, pre-commit checks and pull-request merging, because an error makes the run exit non-zero. (ESLint; claim `eslint-error-for-merge-enforcement`)
  - from: GitHub code scanning fails a pull-request check by default on error-level findings (or critical/high security severity); lower severities are treated as warnings or notes and the check succeeds. (GitHub Docs; claim `github-code-scanning-error-fails-check`)
  - from: A Vale run exits 0 when no error-level alert is found; warnings and suggestions do not change the exit code. (Vale (vale.sh); claim `vale-only-errors-exit-nonzero`)
  - from: Spectral orders its severities error, warn, info, hint, and by default only errors cause a failure status code. (Stoplight (stoplightio/spectral on GitHub); claim `spectral-only-errors-fail`)

## Leave out

none

## Slots

- **gf-rfc-keywords-uppercase** (slot `keyword-case-convention`): declare `keyword-case-convention` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Under BCP 14 as RFC 8174 states it, the keywords have their defined meanings only when written in all capitals. (IETF (RFC Editor); claim `rfc8174-uppercase-only-meaning`)
  - from: Under BCP 14, the same words not capitalized have their normal English meanings and state no BCP 14 requirement. (IETF (RFC Editor); claim `rfc8174-lowercase-normal-meaning`)
  - from: The RFC Editor requires a document that uses the capitalized keywords to cite RFC 2119 if it uses that interpretation, or else to specify its own interpretation. (IAB (RFC Editor); claim `rfc7322-cite-or-specify-interpretation`)
  - from: WHATWG Infra declares that its keywords keep their meaning in lowercase, calling this a willful violation of RFC 8174. (WHATWG; claim `infra-lowercase-willful-violation`)
  - from: Bikeshed's generated conformance text invokes RFC 2119 and declares that the keywords do not appear in all uppercase in the document. (Speced (Bikeshed project); claim `bikeshed-lowercase-conformance-text`)
  - from: The W3C QA Framework itself declares that its keywords in bold lowercase have normative implications: case is a convention a document declares. (W3C; claim `qa-bold-lowercase-normative`)
  - from: A document whose lowercase keyword words carry their ordinary meaning should say so explicitly in its keyword boilerplate. (IETF Community Wiki; claim `iesg-declare-lowercase-convention`)
  - the old value, which returns as the team's setting: "Keywords MUST be written in UPPERCASE when used normatively; bold adds no meaning, so a bold lowercase keyword states no requirement."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: Informative parts carry requirement language, against this guideline's own `no-keywords-in-non-normative-text` ("Informative content ... SHOULD NOT use the keywords in any case; requirements belong only in normative text") and `non-keyword-verbs-in-informative-text`, and against guideline-formatting's `informative-text-not-normative-sounding` (recipe-quality cookbook-compliance). Every instance:
    1. `reading-a-keyword.md` (declared "This part is informative."), the sentence after the table: "Every deviation from a SHOULD or a SHOULD NOT is made only after its implications are weighed." This is a descriptive requirement in an informative part. It also flattens the two rules into one level: `weigh-before-deviating-from-should` is MUST and `weigh-before-doing-what-should-not-advises` is SHOULD, and the rationale explains why they differ.
    2. `rationale.md` (declared informative), the `weigh-before-deviating-from-should` bullet: "the full implications of departing from a SHOULD must be understood and carefully weighed" and "its implications should be understood and weighed before it is implemented". These are lowercase keyword words used in informative text.
    Fix: delete the sentence from `reading-a-keyword.md`, because the two named rules already state it at their own strengths and the table's Meaning column already describes it. In `rationale.md`, either quote RFC 2119's words as a quotation, marked with quotation marks, or reword with the non-keyword verbs (for example "RFC 2119 has the full implications of departing from a SHOULD understood and carefully weighed first, and asks only that a SHOULD NOT behavior's implications be understood and weighed before it is implemented").
- R1.2: Sibling guideline, for routing (criteria 7): `cookbook/guidelines/cookbook/recipe-quality/behavioral-requirements` (related to this guideline by UUID 04fe1298-…) still states the practices this topic's research contradicted or made a slot, so the two guidelines conflict (recipe-quality cross-recipe-consistency / cookbook-compliance). Every instance:
    1. `must-use-rfc-keywords-for-normative-statements` (MUST on keywords) conflicts with `gf-rfc-keywords` (SHOULD; normative text does not need the keywords).
    2. `must-write-rfc-keywords-in-all-caps` (fixes UPPERCASE) conflicts with the `keyword-case-convention` slot and `keyword-case-follows-convention`.
    3. In `must-use-keywords-with-defined-semantics`, the SHOULD and SHOULD NOT entries require that a deviation "MUST be documented". That conflicts with `follow-must-address-should-checks` (documenting a skip is SHOULD; the claim was refuted) and with RFC 2119's weighing as `should-is-recommendation` and the two weigh rules state it.
    4. That same rule lists REQUIRED, SHALL, SHALL NOT, RECOMMENDED and OPTIONAL as usable keywords. That conflicts with `use-core-keyword-subset` (the five core keywords, MUST rather than SHALL).
    Fix: route to the behavioral-requirements topic, to be aligned with this guideline. This topic has nothing to change for it.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`should-is-recommendation`: every deviation from a SHOULD or SHOULD NOT was made only after its implications were weighed" (moved to ['what-a-reviewer-looks-for', 'weigh-before-deviating-from-should', 'weigh-before-doing-what-should-not-advises']): judged fail by independent judge (opus): weigh-before-deviating-from-should keeps weighing before deviating from a SHOULD at MUST, but weighing before deviating from a SHOULD NOT, which this MUST rule's build line required, is now only a SHOULD (weigh-before-doing-what-should-not-advises, what-a-reviewer-looks-for); no rule or part of the artifact carries it at MUST.
- L2.2: Lossless failure: "**should-is-recommendation**: A builder or reviewer MUST treat a rule's SHOULD as a recommendation, a preferred but not obligatory course, and its SHOULD NOT as a negative recommendation, a course deprecated but not prohibited; valid reasons to deviate can exist, and a builder who deviates MUST first understand and carefully weigh the full implications. (claims: rfc2119-should-recommendation, rfc2119-should-not-recommendation, iso-should-preferred)" (moved to ['should-is-recommendation', 'weigh-before-deviating-from-should']): judged fail by independent judge (opus): should-is-recommendation keeps the treatment of SHOULD and SHOULD NOT and weigh-before-deviating-from-should keeps weighing before deviating from a SHOULD at MUST, but the MUST to weigh before deviating from a SHOULD NOT is weakened to SHOULD in weigh-before-doing-what-should-not-advises (also what-a-reviewer-looks-for); no rule or part carries it at MUST.
- L2.3: Lossless failure: "**no-mixed-case-negation-or-may-not**: A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT. (claims: idnits-mixed-case-not, idnits-may-not, oasis-may-not-not-keyword, iso-no-may-not)" (moved to ['no-mixed-case-negation', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): no-mixed-case-negation keeps the SHOULD NOT on 'MUST not' and that a prohibition is written MUST NOT, and what-a-reviewer-looks-for checks for no 'MAY NOT', but the reason that 'MAY NOT' is not a keyword and cannot express a prohibition is in neither target; no-may-not-for-prohibition carries it (examples also marks MAY NOT as not a keyword).

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.1: No claim supports weighing before deviating from a SHOULD NOT at MUST. The only claim on it, `rfc2119-should-not-weigh-before-implementing`, quotes RFC 2119: "the full implications should be understood and the case carefully weighed before implementing any behavior described with this label". That is a lowercase "should", not "must", so under the strength rule (criterion 3: a rule is at the strength of its weakest cited claim) it supports SHOULD only. `weigh-before-doing-what-should-not-advises` carries it at that strength, and the SHOULD case stays MUST in `weigh-before-deviating-from-should` (claim `rfc2119-should-weigh-before-deviating`, "must be understood and carefully weighed"). Restoring MUST for the SHOULD NOT case would add a strength no cited claim covers. The base sentence's MUST for SHOULD NOT rested on old text (`should-is-recommendation-prior`), which is never evidence.
- L2.2: Same evidence as L2.1. The base rule's "a builder who deviates MUST first understand and carefully weigh the full implications" applied MUST to deviating from a SHOULD NOT too, but `rfc2119-should-not-weigh-before-implementing` supports only SHOULD there (RFC 2119: "should be understood and the case carefully weighed"). Every other part of the sentence is carried: the treatment of SHOULD and SHOULD NOT and the valid reasons to deviate are in `should-is-recommendation` (MUST), and weighing before deviating from a SHOULD is in `weigh-before-deviating-from-should` (MUST, claim `rfc2119-should-weigh-before-deviating`). The SHOULD NOT case is in `weigh-before-doing-what-should-not-advises`, at the SHOULD its claim supports.

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "**no-mixed-case-negation-or-may-not**: A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT. (claims: idnits-mixed-case-not, idnits-may-not, oasis-may-not-not-keyword, iso-no-may-not)" (moved to ['no-mixed-case-negation', 'what-a-reviewer-looks-for']): the matched clause drops its SHOULD NOT (in "with no 'MUST not' and no 'MAY NOT' which is not a keyword and cannot express a prohibition")
