# Routing: requirement-keywords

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
