# Review: project-record-linking

## Findings

none

## Checked

- Scope of this round: diff-4.md adds three paragraphs to `rationale.md` and nothing else. Rules, slots, how-to, review-bar, build-bar, references and frontmatter are unchanged.
- Each new paragraph quotes, word for word, the base (f7736c69) sentence named in L3.1, L3.2 and L3.3. That includes its original claim parenthetical, and each quote matches the `sentence` of the failing entry in lossless-3.md and lossless-run.json character for character.
- `lossless.json` now sends those three base sentences to `rationale`. They no longer go to the rules, nor to `a-complete-review-must-establish` (the target that caused the 'instead' miss for L3.2).
- `cookr roles lossless <folder> --base f7736c6943a7d03f4426f4cf02638d12b705ddf8` run now gives `failures: []` and `missing: []`. Its counts are verbatim 3, reworded-judged 31, reworded-unjudged 0, judged-fail 0, stale 0 and obsolete-unjudged 0. The run wrote nothing to the folder (checksum before and after is the same).
- Each new paragraph says the rule's "wording … is unchanged, and only its citations moved". That is true for all three. The current text in `rules.md` of `two-way-link-recorded-once-shown-both-ways`, `link-instead-of-copy` and `close-or-supersede-never-delete` matches the quoted base wording word for word at the same strength (SHOULD), and only the claim lists differ.
- The new paragraphs say the quoted claim ids are the earlier research's, not this research's. Read as a warning that the parenthetical is the old citation and not this research's, this is right. Some ids (`ks-two-way-link-recorded-once`, `ks-github-dependencies-both-directions`, `ks-backlinks-computed`, `pg-github-single-source-and-blockers`) are not in this research.json at all. Others share an id with a claim here but are not what the current rule cites (for example `ks-adr-tools-reverse-link`, `bp-supersede-and-link-both`). The rules' own citations are authoritative (criterion 4), and none of the quoted parentheticals is a rule.
- No rule cites a `-prior` claim (`rules.md` has no `-prior`). Every claim the rules cite exists: `cookr roles check` is ok, with 18 rules, no findings and four skills. `cookr validate --research` on the folder passes.
- The added text is informative Rationale, and it is labelled as the earlier text. It adds no requirement and changes no rule's strength.

## Rulings

- L3.1: fixed — the base sentence of `two-way-link-recorded-once-shown-both-ways` is now quoted word for word in Rationale, and lossless.json sends it there. The lossless run reports no failure.
- L3.2: fixed — the base sentence of `link-instead-of-copy` is now quoted word for word in Rationale, and lossless.json sends it to `rationale` only. The lossless run reports no failure.
- L3.3: fixed — the base sentence of `close-or-supersede-never-delete`, including its "rather than deleted", is quoted word for word in Rationale, and lossless.json sends it there. The lossless run reports no failure.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/project-record-linking` (type guideline, against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`), with cookr run as the prompt gives:

- Shared checks FM-01 to FM-13, including FM-11a: all PASS. `cookr validate` reports nothing for this artifact.
- Guideline checks GF-01, GF-02, GF-03 and GF-04 PASS. So do `gf-named-rules`, `gf-rule-cites-research`, `gf-roled-parts`, `declare-values-left-to-implementer` (`dangling-link-severity` is declared and named by its rule), `informative-part-says-so` and the change-history checks.
- WARN `keep-rule-lists-short`: Slots has one item. The how-to has 8 items and "A build must establish" has 18.
- WARN `change-history-explains-changes` and `change-history-entry-per-version`: the 1.0.1 and 1.0.0 rows both describe creation. Change History is left to stage 5's `cookr bump` (criterion 6).
- WARN `conv-rationale-to-references`: Rationale holds long verbatim quotes of the earlier text. The lossless check requires these quotes.
- Summary: Pass 24, Warn 3, Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
