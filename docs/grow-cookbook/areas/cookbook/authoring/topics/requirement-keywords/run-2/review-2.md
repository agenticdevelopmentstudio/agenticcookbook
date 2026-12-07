# Review: requirement-keywords

## Findings

none

## Checked

- Scope: round 2, a scoped re-review. I reviewed the text diff-2.md shows changed, plus a factual check of every claim cited by a changed or new rule.
- `should-is-recommendation` now only says how a builder or reviewer reads SHOULD and SHOULD NOT. Its MUST stands on definitional claims. The weighing is split out:
  - `weigh-before-deviating-from-should` is at MUST, citing only `rfc2119-should-weigh-before-deviating`, whose quote reads "must be understood and carefully weighed".
  - `weigh-before-doing-what-should-not-advises` is at SHOULD, citing only `rfc2119-should-not-weigh-before-implementing`, whose quote reads "should be understood".
  - The build bar, the review bar (the first under MUST, the second under SHOULD) and "What a reviewer looks for" follow the split.
- `follow-must-address-should-checks` is cut to documenting a skipped SHOULD check and the conformance consequence, at SHOULD. It no longer restates following MUST checks or the weighing. It cites `rfc9325-document-compelling-reasons` (refuted, so no MUST), `qa-conformance-levels` and `rfc2119-should-weigh-before-deviating`. Its rationale bullet now limits RFC 9325 to "designers of new application protocols", which is the claim's quoted scope, and its build-bar line matches.
- The build-bar line for `keywords-meaningful-only-in-uppercase` now binds a reader: the document's declared convention, and under RFC 8174 only the uppercase form carries meaning. It no longer fixes the `keyword-case-convention` slot value or duplicates `keyword-case-follows-convention`.
- `one-keyword-set-never-mixed` is merged into `use-core-keyword-subset` at SHOULD. The merged rule no longer offers the ISO/IEC set as an equal choice, and it adds `iso-no-must-for-shall`, which supports the no-mixing clause. renames.json and `rule_aliases` in artifact.json both record `one-keyword-set-never-mixed` → `use-core-keyword-subset` and `no-mixed-case-negation-or-may-not` → `no-mixed-case-negation`.
- Decision recorded: the ISO explanation claims `sperberg-mcqueen-iso-without-uppercase` and `duerst-shall-rare-in-prose` (verdict `one-keyword-set-never-mixed`, supported) are now cited only in the rationale, not by a rule. Round 1 asked for exactly this move.
  - The claims explain why ISO's forms work without capitals. They state no practice, so no rule could rest on them.
  - The verdict's rule survives through its merge into `use-core-keyword-subset`.
  - Criteria 4 makes the verdict's `claims` list stage 2's record of the old rule, not a list to compare against citations.
  - For those reasons I did not raise this as a finding, and rule 3 bars asking to reverse the fix.
- Compound rules are split. Each new rule ends in its own citation, cites claims that exist and that a verdict names, and has its own build-bar line:
  - `failed-approval-reports-issues` (SHOULD). `github-code-scanning-error-fails-check` says "the error is reported in the check results".
  - `missing-interpretation-warned` (SHOULD, `idnits-boilerplate-warning`).
  - `keep-one-requirement-style` (SHOULD, `qa-whatever-style-stick-to-it`).
  - `non-normative-keyword-flagged` (MAY, `atkins-lint-unmarked-keywords`, which says "suggesting you either mark them up or reword").
  - `no-mixed-case-negation` and `no-may-not-for-prohibition` (SHOULD NOT).
  - The parent rules keep only their first requirement.
- No new rule merely restates another. `keep-one-requirement-style` (one requirement style) is distinct from `use-core-keyword-subset` (one keyword set). `non-normative-keyword-flagged` (non-normative sections, MAY) is distinct from `lowercase-keyword-in-rule-text-flagged` (named-rule text, SHOULD).
- Citation sweep over all 27 rules:
  - Every rule ends with a citation, and every cited claim exists in research.json and is named by some verdict.
  - No rule cites a `-prior` claim.
  - Every claim of a supported or new verdict is cited by some rule, except the two ISO explanation claims above.
- References: `meta.references` (26) and `references.md` (26) match research.json `sources` exactly, in both directions.
  - The 12 uncited entries are gone, and the two unpkg READMEs are added.
  - The spec-prod posts carry their research.json authors: 0020 Marcos Caceres, 0021 Martin J. Dürst, 0022 Tab Atkins Jr. 0024 is gone.
- The review bar lists the 5 MUST rules under MUST and the 21 SHOULD rules under SHOULD, and adds a MAY line for `non-normative-keyword-flagged`. The build bar has one line per rule (27 = 27). `cookr roles check` gives ok, 27 rules, no findings, four skills.
- The changed rationale bullets match their claims: RFC 2119's must/should weighing, idnits' warning, RFC 9325's scope, HTTP/1.1 per the QA Framework, GitHub reporting errors in the failed check, and ISO's forbidding 'must' for 'shall'. Their lowercase "must"/"should" report what RFC 2119 says. That is a mention, not a keyword used in the rationale's own voice, so it does not break `no-keywords-in-non-normative-text`.
- Frontmatter: `summary` is 147 characters and still describes the text. `version`, `modified` and the history are left to stage 5.

## Rulings

- R1.1: fixed — the weighing is split into `weigh-before-deviating-from-should` (MUST, `rfc2119-should-weigh-before-deviating`) and `weigh-before-doing-what-should-not-advises` (SHOULD, `rfc2119-should-not-weigh-before-implementing`), and the build bar, review bar and reviewer text match.
- R1.2: fixed — `follow-must-address-should-checks` is cut to the documented skip and the conformance level, with the MUST-following and weighing clauses removed. The rationale limits RFC 9325 to designers of new application protocols, and the build-bar line is updated.
- R1.3: fixed — the build-bar line is now in reader terms (the declared convention, uppercase-only under RFC 8174), which leaves the written case to `keyword-case-follows-convention`.
- R1.4: fixed — `one-keyword-set-never-mixed` is merged into `use-core-keyword-subset` at SHOULD without the ISO-as-equal choice. The ISO explanation is moved to the rationale, and the merge is recorded in renames.json and `rule_aliases`.
- R1.5: fixed — all eight compound rules are split or trimmed. The new rules are `weigh-before-deviating-from-should`, `failed-approval-reports-issues`, `missing-interpretation-warned`, `keep-one-requirement-style`, `non-normative-keyword-flagged` and `no-may-not-for-prohibition`. `follow-must-address-should-checks` lost its duplicate clauses, and `one-keyword-set-never-mixed` merged away. Each has its own citation and build-bar line.
- R1.6: fixed — `meta.references` and `references.md` equal research.json's 26 sources, and the spec-prod posts are attributed as research.json gives them.

## Lint

/lint-artifact on cookbook/guidelines/cookbook/authoring/requirement-keywords, with cookr run as the prompt specifies: Pass 34 | Warn 6 | Fail 0. RESULT: CLEAN.

- Checks:
  - `cookr compile` succeeded.
  - `cookr validate` passed Frontmatter & links, Index, Compiled docs, Neutrality, Host additions, Guideline twins, Guideline rules and Roles. Its Research section lists repo-wide "prior-rule-kept" warnings.
  - `cookr lint` passed phase A, the deterministic checks.
- WARNs, all advisory:
  1. informative-text-not-normative-sounding: lowercase must/should in the rationale and quoted keywords in the examples. Both are mentions, as recorded above.
  2. rule-in-standardized-form / conv-rationale-to-references: rule text gives reasons ("since …") in `gf-rfc-keywords`, `keywords-only-where-required`, `lowercase-keyword-in-rule-text-flagged` and `keyword-case-follows-convention`.
  3. gf-change-history: the Slots part is not yet recorded. That belongs to stage 5's `cookr bump`.
  4. There are 6 tags, where the conventions allow 1 to 5.
  5. The status is `draft` while approval is stamped, and the stamp predates the changes.
  6. The LLM pass flagged possible overlaps, tool-mechanism rules and rule names.
- No WARN was raised as a finding:
  - Most of the flagged text is unchanged this round, so it is outside a round-2 re-review.
  - Version and history are stage 5's.
  - The changed rationale's lowercase verbs are reported speech.

lint: clean

verdict: pass
