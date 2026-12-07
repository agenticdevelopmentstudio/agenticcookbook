# Write brief: requirement-keywords

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords (existing topic, its current text in docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: `rules.md`, `should-is-recommendation`, and its line in `a-build-must-establish.md`: the MUST outruns the claims it cites. The rule names SHOULD and SHOULD NOT, then says "a builder who deviates MUST first understand and carefully weigh the full implications", which covers deviating from a SHOULD NOT as well. The cited claim `rfc2119-should-not-weigh-before-implementing` puts that weighing at "should" ("its full implications should be understood and weighed"). Only `rfc2119-should-weigh-before-deviating` supports "must". The build-bar line repeats the overreach: "every deviation from a SHOULD or SHOULD NOT was made only after its implications were weighed". No other MUST rule outruns its claims. I checked `must-is-absolute-requirement`, `may-is-optional-behavior` and `keywords-meaningful-only-in-uppercase`. Fix: keep the MUST weighing for deviating from a SHOULD only. State the weighing before doing what a SHOULD NOT advises against at SHOULD, as its own rule or clause citing `rfc2119-should-not-weigh-before-implementing`. Match the build-bar and review-bar lines to that split.
- R1.2: `rules.md`, `follow-must-address-should-checks`: the rule restates practices that other rules already require, at a different strength.
    - "as well as following every check of an absolute requirement" is the practice of `must-is-absolute-requirement` (MUST), restated here at SHOULD. That reads as if following MUST checks were only recommended.
    - "after understanding and weighing its full implications" is the weighing that `should-is-recommendation` requires at MUST, restated here at SHOULD.
    Both are overlaps left as separate rules (criteria 5). Separately, `rationale.md` says "a current BCP expects a documented reason". The second check refuted `rfc9325-document-compelling-reasons` because RFC 9325 sets that expectation only for designers of new application protocols, not for everyone who departs from a recommendation. Fix: cut the rule to what only it requires. A builder or reviewer SHOULD document the reason for skipping a SHOULD check, and skipping one leaves conformance at the MUST level (claims `rfc9325-document-compelling-reasons`, `qa-conformance-levels`, `rfc2119-should-weigh-before-deviating`). Leave following MUST checks to `must-is-absolute-requirement` and the weighing to `should-is-recommendation`. Narrow the rationale bullet to RFC 9325's stated scope, for example "one BCP expects designers who depart from it to document compelling reasons". Update the build-bar line ("every SHOULD check is addressed, or skipped with a documented reason after its implications were weighed") to match.
- R1.3: `a-build-must-establish.md`, the line for `keywords-meaningful-only-in-uppercase`: "every keyword meant to carry its BCP 14 meaning is uppercase, unless the document declares another convention". The rule binds a reader: "a reader MUST take only the UPPERCASE form … as carrying its defined meaning". The build-bar line turns it into a writing requirement at MUST, and the review bar lists the rule under MUST. As a result:
    - it fixes UPPERCASE as the default case, a value the routing made the slot `keyword-case-convention`;
    - it duplicates `keyword-case-follows-convention` (SHOULD) at a higher strength.
    Fix: rewrite the line in reader terms, for example "every keyword is read by the document's declared convention; under RFC 8174 only the uppercase form carries its defined meaning and a lowercase one states no requirement". Leave the case a keyword is written in to `keyword-case-follows-convention`.
- R1.4: `rules.md`, `one-keyword-set-never-mixed` (and its build-bar line): the rule offers "the RFC 2119 set or the ISO/IEC verbal forms" as equal choices. That contradicts `use-core-keyword-subset` ("using MUST rather than SHALL") and the intro, which fixes the RFC 2119 / BCP 14 keywords. An artifact that chose the ISO set would satisfy one rule and break the other. Fix: rewrite the rule so it requires keeping to the one set `use-core-keyword-subset` names and never mixing in another set's verbs, such as 'shall' beside 'must'. Move the ISO explanation (keywords by definition, working without capitals; `sperberg-mcqueen-iso-without-uppercase`, `duerst-shall-rare-in-prose`) to the rationale. Alternatively, merge the rule into `use-core-keyword-subset` at SHOULD and record the merge in renames.json.
- R1.5: `rules.md`, compound rules that bundle two requirements in one named rule. This breaks recipe-quality `behavioral-requirements` `must-not-bundle-behaviors-into-one-requirement` and guideline-formatting `one-requirement-per-rule`, and it leaves each build-bar line checking two things. The instances:
    - `should-is-recommendation`: how a builder or reviewer reads SHOULD/SHOULD NOT, plus the builder's duty to weigh before deviating.
    - `follow-must-address-should-checks`: addressing SHOULD checks, plus following MUST checks (see the overlap finding above).
    - `approve-on-zero-fail`: the approval gate, plus reporting the issues on failure.
    - `state-the-keyword-interpretation`: the document states its interpretation, plus "a linter SHOULD warn when … that statement is missing".
    - `state-how-keywordless-text-is-read`: "state its requirements in one consistent style", plus "tell readers which styles it uses and how to tell them apart".
    - `no-keywords-in-non-normative-text`: informative content SHOULD NOT use keywords, plus "a linter MAY flag a keyword found in a non-normative section".
    - `no-mixed-case-negation-or-may-not`: no 'MUST not', plus no 'MAY NOT'.
    - `one-keyword-set-never-mixed`: use one set, plus never mix 'must' and 'shall'.
    Fix: split each second requirement into its own named rule, each ending in its own citation and with its own build-bar line, or drop the second clause where another rule already holds it. For example, the linter clauses become linter rules citing `idnits-boilerplate-warning` and `atkins-lint-unmarked-keywords`, and the consistent-style half of `state-how-keywordless-text-is-read` cites `qa-whatever-style-stick-to-it`.
- R1.6: `references.md` and `artifact.json` `meta.references`: the reference list is not the research's source list.
    - 12 references are cited by no claim and listed in no research source. They are carried over from the old text: OASIS keyword guidelines (`https://www.oasis-open.org/?p=3585`), ETSI requirements FAQ, plainlanguage.gov "Shall and must", W3C wiki RfcKeywords, ReSpec documentation, the idnits source (`raw.githubusercontent.com/ietf-tools/idnits`), spec-prod 0016, spec-prod 0024, Vale MinAlertLevel, github.com/DavidAnson/markdownlint, github.com/DavidAnson/markdownlint-cli2, and GitHub "Editing your configuration of default setup".
    - Sources the claims do cite are missing: `https://unpkg.com/markdownlint@0.40.0/README.md` (`markdownlint-error-warning-config`) and `https://unpkg.com/markdownlint-cli2@0.23.2/README.md` (`markdownlint-cli2-exit-codes`).
    - `references.md` misattributes the mailing-list posts. It names Marcos Caceres for spec-prod 0024, but his cited post is 0020 (`caceres-avoid-lowercase-in-non-normative`). It leaves 0020 (Caceres), 0021 (Martin J. Dürst) and 0022 (Tab Atkins Jr.) unattributed.
    Fix: make `meta.references` and `references.md` exactly the research's `sources` list. Drop the 12 uncited entries, add the two unpkg READMEs, and label each spec-prod post with the author research.json gives it.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none
