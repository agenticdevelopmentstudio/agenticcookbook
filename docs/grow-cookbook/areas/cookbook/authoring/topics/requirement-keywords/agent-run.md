I wrote both research files from fresh research, and `cookr validate --research` prints `Research passed.`

Files (no other file was edited, nothing was committed):
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/research/research.md

Validate also printed a warning under the pass: "3 rule(s) still citing the cookbook's old text". The rules are gf-rfc-keywords, use-rfc-2119-keywords-for-behavioral-requirements and rule-uses-rfc-2119-keywords. They are contradicted, and the current rules.md still cites their `-prior` claims. Rewriting those rules at SHOULD clears it.

Claims: 78 in all, 6 of them `-prior` claims.

| Question | Claims | Of which `-prior` |
|---|---|---|
| best-practices | 22 | 4 |
| known-solutions | 19 | 1 |
| platform-guidelines | 23 | 1 |
| experts-view | 14 | 0 |

Verdicts: 23 in all (21 listed rules and 2 new). There are no splits, so `open_questions` is `[]`.
- gf-rfc-keywords, contradicted (sources support SHOULD): gf-rfc-keywords-prior, rfc8174-keywords-not-required, qa-consistent-style-tell-readers, qa-keywords-easy-to-spot, atkins-is-statements-must-equivalent
- gf-rfc-keywords-uppercase, slot `keyword-case-convention`: gf-rfc-keywords-uppercase-prior, rfc8174-uppercase-only-meaning, rfc8174-lowercase-normal-meaning, rfc7322-cite-or-specify-interpretation, infra-lowercase-willful-violation, bikeshed-lowercase-conformance-text, qa-bold-lowercase-normative, iesg-declare-lowercase-convention
- use-rfc-2119-keywords-for-behavioral-requirements, contradicted (SHOULD): use-rfc-2119-keywords-for-behavioral-requirements-prior, rfc8174-keywords-not-required, qa-consistent-style-tell-readers, qa-keywords-easy-to-spot
- rule-uses-rfc-2119-keywords, contradicted (SHOULD; it has no keyword but reads as mandatory): rule-uses-rfc-2119-keywords-prior, qa-requirements-imperative-mandatory, rfc8174-keywords-not-required, qa-keywords-easy-to-spot
- must-is-absolute-requirement, supported: rfc2119-must-absolute, rfc2119-must-not-absolute-prohibition, iso-requirement-no-deviation
- should-is-recommendation, supported: rfc2119-should-weigh-before-deviating, rfc2119-should-not-weigh-before-implementing, iso-recommendation-preferred
- may-is-optional-behavior, supported: rfc2119-may-truly-optional, iso-permission
- follow-must-address-should-checks, contradicted (the MUST half is supported; the documented-reason half only at SHOULD): follow-must-address-should-checks-prior, rfc2119-must-absolute, rfc2119-should-weigh-before-deviating, rfc9325-document-compelling-reasons, qa-conformance-levels
- approve-on-zero-fail, contradicted (gating on errors is a configurable default, so SHOULD): approve-on-zero-fail-prior, eslint-error-for-merge-enforcement, github-code-scanning-error-fails-check, vale-only-errors-exit-nonzero, spectral-only-errors-fail
- keywords-meaningful-only-in-uppercase, supported: rfc8174-uppercase-only-meaning, rfc8174-lowercase-normal-meaning, infra-lowercase-willful-violation, rfc7322-cite-or-specify-interpretation, iesg-should-means-should-disagreement
- lowercase-keyword-in-rule-text-flagged, supported: sperberg-mcqueen-all-instances-fails, fantasai-ordinary-sense-editorial-error, atkins-lint-unmarked-keywords, eslint-warn-for-manual-review, atkins-all-uses-2119-confusing
- state-the-keyword-interpretation, supported: rfc2119-incorporate-phrase, rfc8174-boilerplate, rfc7322-cite-or-specify-interpretation, bikeshed-lowercase-conformance-text, idnits-boilerplate-warning
- state-how-keywordless-text-is-read, supported: qa-consistent-style-tell-readers, rfc8174-keywords-not-required, atkins-is-statements-must-equivalent, infra-must-implied-in-algorithm, infra-non-normative-by-default
- no-keywords-in-non-normative-text, supported: mos-no-keywords-in-informative, infra-keywords-not-in-non-normative, qa-avoid-normative-language-in-informative, caceres-avoid-lowercase-in-non-normative, atkins-lint-unmarked-keywords
- keyword-sets-finding-severity, supported: sarif-level-error, sarif-level-warning, sarif-level-note, eslint-severity-levels, eslint-error-for-merge-enforcement, qa-requirements-imperative-mandatory, qa-good-practices-should, vale-rule-levels, vale-level-configurable, markdownlint-error-warning-config, sarif-configuration-override
- warn-findings-do-not-block, supported: eslint-severity-levels, eslint-max-warnings, vale-only-errors-exit-nonzero, spectral-only-errors-fail, spectral-fail-severity, markdownlint-cli2-exit-codes, github-code-scanning-error-fails-check, github-threshold-configurable
- one-keyword-per-requirement, supported: qa-subject-keyword-operation
- use-core-keyword-subset, supported: infra-limit-to-core-keywords, atkins-infra-subset-good, rfc2119-must-absolute
- no-mixed-case-negation-or-may-not, supported: iso-no-may-not, rfc2119-must-not-absolute-prohibition, rfc8174-uppercase-only-meaning
- one-keyword-set-never-mixed, supported: iso-no-must-for-shall, qa-whatever-style-stick-to-it, sperberg-mcqueen-iso-without-uppercase, duerst-shall-rare-in-prose
- keywords-only-where-required, supported: rfc2119-use-sparingly, qa-keywords-easy-to-spot, sperberg-mcqueen-focuses-attention, mos-uppercase-em-rfc2119, atkins-drop-formatting-requirement
- label-normative-and-informative-content, new (SHOULD): qa-label-normative-informative, mos-examples-notes-informative, infra-non-normative-by-default, bikeshed-normative-except-marked
- non-keyword-verbs-in-informative-text, new (SHOULD): infra-non-normative-alternatives, iso-can-vs-may, iesg-rewording-reduces-clarity

Where the evidence is weaker (all recorded under limitations in research.json):
- **ISO edition:** the ISO/IEC Annex H quotes come from the 2004 edition in an IETF list archive, because iso.org returned 403.
- **idnits:** its warning is quoted from a 2017 list post, not from the tool's documentation.
- **Severity mapping:** no source maps the keywords to lint severities directly. keyword-sets-finding-severity is an inference from SARIF, the W3C QA Framework and the linters.
- **"MUST not":** no source names this mixed case itself.
- **SARIF override note:** WebFetch fetched the SARIF page, but its excerpts never reached section 3.51. The quote is checked against the full page text.

Every non-prior quote matches the text of its fetched source, ignoring whitespace and typographic quote marks.
