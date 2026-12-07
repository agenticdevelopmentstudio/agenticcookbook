# Review: requirement-keywords

## Findings

- `rules.md`, `should-is-recommendation`, and its line in `a-build-must-establish.md`: the MUST outruns the claims it cites. The rule names SHOULD and SHOULD NOT, then says "a builder who deviates MUST first understand and carefully weigh the full implications", which covers deviating from a SHOULD NOT as well. The cited claim `rfc2119-should-not-weigh-before-implementing` puts that weighing at "should" ("its full implications should be understood and weighed"). Only `rfc2119-should-weigh-before-deviating` supports "must". The build-bar line repeats the overreach: "every deviation from a SHOULD or SHOULD NOT was made only after its implications were weighed". No other MUST rule outruns its claims. I checked `must-is-absolute-requirement`, `may-is-optional-behavior` and `keywords-meaningful-only-in-uppercase`. Fix: keep the MUST weighing for deviating from a SHOULD only. State the weighing before doing what a SHOULD NOT advises against at SHOULD, as its own rule or clause citing `rfc2119-should-not-weigh-before-implementing`. Match the build-bar and review-bar lines to that split.
- `rules.md`, `follow-must-address-should-checks`: the rule restates practices that other rules already require, at a different strength.
  - "as well as following every check of an absolute requirement" is the practice of `must-is-absolute-requirement` (MUST), restated here at SHOULD. That reads as if following MUST checks were only recommended.
  - "after understanding and weighing its full implications" is the weighing that `should-is-recommendation` requires at MUST, restated here at SHOULD.

  Both are overlaps left as separate rules (criteria 5). Separately, `rationale.md` says "a current BCP expects a documented reason". The second check refuted `rfc9325-document-compelling-reasons` because RFC 9325 sets that expectation only for designers of new application protocols, not for everyone who departs from a recommendation. Fix: cut the rule to what only it requires. A builder or reviewer SHOULD document the reason for skipping a SHOULD check, and skipping one leaves conformance at the MUST level (claims `rfc9325-document-compelling-reasons`, `qa-conformance-levels`, `rfc2119-should-weigh-before-deviating`). Leave following MUST checks to `must-is-absolute-requirement` and the weighing to `should-is-recommendation`. Narrow the rationale bullet to RFC 9325's stated scope, for example "one BCP expects designers who depart from it to document compelling reasons". Update the build-bar line ("every SHOULD check is addressed, or skipped with a documented reason after its implications were weighed") to match.
- `a-build-must-establish.md`, the line for `keywords-meaningful-only-in-uppercase`: "every keyword meant to carry its BCP 14 meaning is uppercase, unless the document declares another convention". The rule binds a reader: "a reader MUST take only the UPPERCASE form … as carrying its defined meaning". The build-bar line turns it into a writing requirement at MUST, and the review bar lists the rule under MUST. As a result:
  - it fixes UPPERCASE as the default case, a value the routing made the slot `keyword-case-convention`;
  - it duplicates `keyword-case-follows-convention` (SHOULD) at a higher strength.

  Fix: rewrite the line in reader terms, for example "every keyword is read by the document's declared convention; under RFC 8174 only the uppercase form carries its defined meaning and a lowercase one states no requirement". Leave the case a keyword is written in to `keyword-case-follows-convention`.
- `rules.md`, `one-keyword-set-never-mixed` (and its build-bar line): the rule offers "the RFC 2119 set or the ISO/IEC verbal forms" as equal choices. That contradicts `use-core-keyword-subset` ("using MUST rather than SHALL") and the intro, which fixes the RFC 2119 / BCP 14 keywords. An artifact that chose the ISO set would satisfy one rule and break the other. Fix: rewrite the rule so it requires keeping to the one set `use-core-keyword-subset` names and never mixing in another set's verbs, such as 'shall' beside 'must'. Move the ISO explanation (keywords by definition, working without capitals; `sperberg-mcqueen-iso-without-uppercase`, `duerst-shall-rare-in-prose`) to the rationale. Alternatively, merge the rule into `use-core-keyword-subset` at SHOULD and record the merge in renames.json.
- `rules.md`, compound rules that bundle two requirements in one named rule. This breaks recipe-quality `behavioral-requirements` `must-not-bundle-behaviors-into-one-requirement` and guideline-formatting `one-requirement-per-rule`, and it leaves each build-bar line checking two things. The instances:
  - `should-is-recommendation`: how a builder or reviewer reads SHOULD/SHOULD NOT, plus the builder's duty to weigh before deviating.
  - `follow-must-address-should-checks`: addressing SHOULD checks, plus following MUST checks (see the overlap finding above).
  - `approve-on-zero-fail`: the approval gate, plus reporting the issues on failure.
  - `state-the-keyword-interpretation`: the document states its interpretation, plus "a linter SHOULD warn when … that statement is missing".
  - `state-how-keywordless-text-is-read`: "state its requirements in one consistent style", plus "tell readers which styles it uses and how to tell them apart".
  - `no-keywords-in-non-normative-text`: informative content SHOULD NOT use keywords, plus "a linter MAY flag a keyword found in a non-normative section".
  - `no-mixed-case-negation-or-may-not`: no 'MUST not', plus no 'MAY NOT'.
  - `one-keyword-set-never-mixed`: use one set, plus never mix 'must' and 'shall'.

  Fix: split each second requirement into its own named rule, each ending in its own citation and with its own build-bar line, or drop the second clause where another rule already holds it. For example, the linter clauses become linter rules citing `idnits-boilerplate-warning` and `atkins-lint-unmarked-keywords`, and the consistent-style half of `state-how-keywordless-text-is-read` cites `qa-whatever-style-stick-to-it`.
- `references.md` and `artifact.json` `meta.references`: the reference list is not the research's source list.
  - 12 references are cited by no claim and listed in no research source. They are carried over from the old text: OASIS keyword guidelines (`https://www.oasis-open.org/?p=3585`), ETSI requirements FAQ, plainlanguage.gov "Shall and must", W3C wiki RfcKeywords, ReSpec documentation, the idnits source (`raw.githubusercontent.com/ietf-tools/idnits`), spec-prod 0016, spec-prod 0024, Vale MinAlertLevel, github.com/DavidAnson/markdownlint, github.com/DavidAnson/markdownlint-cli2, and GitHub "Editing your configuration of default setup".
  - Sources the claims do cite are missing: `https://unpkg.com/markdownlint@0.40.0/README.md` (`markdownlint-error-warning-config`) and `https://unpkg.com/markdownlint-cli2@0.23.2/README.md` (`markdownlint-cli2-exit-codes`).
  - `references.md` misattributes the mailing-list posts. It names Marcos Caceres for spec-prod 0024, but his cited post is 0020 (`caceres-avoid-lowercase-in-non-normative`). It leaves 0020 (Caceres), 0021 (Martin J. Dürst) and 0022 (Tab Atkins Jr.) unattributed.

  Fix: make `meta.references` and `references.md` exactly the research's `sources` list. Drop the 12 uncited entries, add the two unpkg READMEs, and label each spec-prod post with the author research.json gives it.

## Checked

- Every rule ends with exactly one citation and nothing after it. Every cited claim exists in research.json and is named by some verdict. No rule cites a `-prior` claim.
- Every claim of every `supported` or `new` verdict is cited by some rule, and every non-prior claim a verdict names is used.
- Contradicted rules (routing "Replace"): `gf-rfc-keywords`, with `use-rfc-2119-keywords-for-behavioral-requirements` and `rule-uses-rfc-2119-keywords` merged into it, `follow-must-address-should-checks` and `approve-on-zero-fail` are rewritten at SHOULD from the claims their routing names, not in their prior words. The merged `gf-rfc-keywords` sits at SHOULD, the lowest of the three.
- `follow-must-address-should-checks` cites the refuted `rfc9325-document-compelling-reasons` and carries no MUST, as criteria 3 requires.
- Slot: `keyword-case-convention` is declared in `## Slots` with its values (all capitals per RFC 8174, lowercase per Infra/Bikeshed, bold lowercase per the QA Framework). `keyword-case-follows-convention` names the slot rather than fixing a value, at SHOULD (weakest cited claim `iesg-declare-lowercase-convention`).
- renames.json maps all three merged or renamed names (`use-rfc-2119-keywords-for-behavioral-requirements`, `rule-uses-rfc-2119-keywords` → `gf-rfc-keywords`; `gf-rfc-keywords-uppercase` → `keyword-case-follows-convention`), and `rule_aliases` in artifact.json mirrors it.
- Owner list has no real splits and routing has no leave-outs, so nothing is owed on either.
- The new rules `label-normative-and-informative-content` and `non-keyword-verbs-in-informative-text` are present at SHOULD, citing their verdicts' claims.
- `keyword-sets-finding-severity`, `warn-findings-do-not-block` and `approve-on-zero-fail` stay at SHOULD as defaults with configurable levels, as research.md says the linter consensus supports.
- `a-build-must-establish.md` has exactly one line per named rule (21) and names nothing else. `cookr roles check` reports ok with no findings, 21 rules and four skills.
- `a-complete-review-must-establish.md` sorts each rule under MUST or SHOULD in line with its keyword in `rules.md`.
- Parts are roled per gf-roled-parts. The intro states the keyword interpretation and scope. Informative parts are labelled as such, and `references.md` marks each reference normative or informative.
- The informative parts use no keyword in its own voice. Keywords appear only in the examples' quoted specimen sentences and in the reading table's keyword column, as mention rather than use.
- Frontmatter: `summary` is 147 characters and describes the new text (declared case convention, keywordless and informative text, severity, approval). `tags` add `keyword-case` and `normative-text`. `platforms` is empty, as fits a cookbook-authoring topic. `related` names guideline-formatting, recipe-quality behavioral-requirements and rule-ownership-and-strength, which the text links or relies on.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/requirement-keywords` (guideline, against `guideline-formatting/rules.md`):

- PASS FM-01 to FM-13 (frontmatter, UUID, index entry, type, semver, required fields, license, copyright, dates, summary, H1, links resolve, Change History, no placeholders)
- PASS GF-01 summary statement after the H1; GF-02 structured guidance (21 named rules); GF-03 every rule uses RFC 2119 keywords; GF-04 Rules, Slots, review-focus and build-bar parts present with conformance statement and scope
- WARN no-keywords-in-non-normative-text (self-check): the informative Examples part has MUST in its quoted sample sentences. These are quoted demonstrations, and an explicit "quoted, not binding" note would remove the ambiguity.
- Summary: Pass 18 | Warn 1 | Fail 0, RESULT: CLEAN. Repo-wide `cookr validate` errors (`unknown-claim` under `guidelines/testing/...`) do not concern this artifact.

lint: clean

verdict: fail
