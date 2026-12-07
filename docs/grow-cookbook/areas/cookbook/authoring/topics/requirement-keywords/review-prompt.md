You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/requirement-keywords`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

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

The findings still open, to rule on:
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

1. Rule on every open finding above, in `## Rulings`, one line each:
   `- <id>: fixed|disputed-accepted|routed|open — <reason>`.
   - `fixed`: the change resolves it.
   - `disputed-accepted`: the author disputed it in disputes.md and is
     right. A dispute you reject is `open`, with why.
   - `routed`: the finding belongs to a named sibling topic and was recorded
     in that sibling's write-brief.md if it has not passed stage 4, or in its
     integrate.md if it has. Name the sibling in the reason.
   - `open`: it still stands.
2. Raise a new finding only on text the diff shows changed this round, or for
   a factual error against a cited claim (name the claim). Nothing else is
   reviewed again.
3. Never ask to reverse a fix an earlier round asked for unless you cite the
   claim that makes that fix wrong.
A new finding names every instance of its class in the changed text. A rule
returned to its team (left out) and the choice on a real split are never
findings (criteria 5); an unmerged overlap and a merge above the lower
strength are.

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/review.md:
- `# Review: requirement-keywords`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the /lint-artifact result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.
