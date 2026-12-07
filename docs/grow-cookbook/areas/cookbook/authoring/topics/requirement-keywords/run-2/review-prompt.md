You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/requirement-keywords/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/requirement-keywords/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/requirement-keywords`.

This is round 3 of at most 4: a scoped re-review, not a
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
- L2.1: Lossless failure: "`gf-rfc-keywords-uppercase`: every keyword used normatively is written in UPPERCASE" (moved to ['keyword-case-follows-convention', 'lowercase-keyword-in-rule-text-flagged']): judged fail by independent judge (opus): The fixed UPPERCASE requirement is lost: keyword-case-follows-convention (SHOULD) and its build-bar line now take the case from the team's keyword-case-convention slot, which only offers all capitals as one option; keywords-meaningful-only-in-uppercase covers reading, not writing, and no rule or part requires UPPERCASE.
- L2.2: Lossless failure: "`approve-on-zero-fail`: approval metadata is stamped only after `/lint-artifact` reports zero FAIL findings, and a failing run reports its issues without approving" (moved to ['what-a-reviewer-looks-for', 'approve-on-zero-fail']): the matched clause drops the word(s) 'after' (in 'By default `/approve-artifact` SHOULD run `/lint-artifact` on a cookbook artifact and stamp the frontmatter with approval metadata only when it passes with zero FAIL findings') | the word(s) 'without' (in 'and `/approve-artifact` stamping approval only at zero FAIL findings and reporting the issues when it fails.')
- L2.3: Lossless failure: "`keywords-meaningful-only-in-uppercase`: every keyword meant to carry its BCP 14 meaning is uppercase, unless the document declares another convention" (moved to ['keywords-meaningful-only-in-uppercase', 'a-complete-review-must-establish']): the matched clause drops the number(s) 14 (in 'a reader MUST take only the UPPERCASE form of a keyword as carrying its defined meaning') | the word(s) 'unless' (in 'A document that declares a different convention')
- L2.4: Lossless failure: "`use-core-keyword-subset`: rules use MUST, MUST NOT, SHOULD, SHOULD NOT and MAY, and MUST rather than SHALL" (moved to ['a-complete-review-must-establish', 'use-core-keyword-subset']): the matched clause drops its MUST (in 'Every SHOULD rule was checked') | its negation; its MAY, MUST NOT, SHOULD NOT (in '`follow-must-address-should-checks`')
- L2.5: Lossless failure: "`one-keyword-set-never-mixed`: the artifact uses one keyword set and never mixes 'must' and 'shall'" (moved to rationale): the matched clause drops its negation (in 'so an artifact uses one keyword set') | its negation; its MUST (in 'so an artifact uses one keyword set')
- L2.6: Lossless failure: "Every MUST rule is kept, with no exception: `gf-rfc-keywords`, `gf-rfc-keywords-uppercase`, `use-rfc-2119-keywords-for-behavioral-requirements`, `rule-uses-rfc-2119-keywords`, `must-is-absolute-requirement`, `should-is-recommendation`, `may-is-optional-behavior`, `follow-must-address-should-checks`, `approve-on-zero-fail`, `keywords-meaningful-only-in-uppercase`" (moved to ['what-a-reviewer-looks-for', 'a-complete-review-must-establish', 'intro']): judged fail by independent judge (opus): gf-rfc-keywords, the uppercase rule (now keyword-case-follows-convention), follow-must-address-should-checks and approve-on-zero-fail (with failed-approval-reports-issues) moved from the MUST list to the SHOULD list of a-complete-review-must-establish, so 'kept with no exception' is weakened to 'checked'; no rule or part keeps them at MUST.
- L2.7: Lossless failure: "Every SHOULD rule was checked, and is kept or the change says why not: `lowercase-keyword-in-rule-text-flagged`, `state-the-keyword-interpretation`, `state-how-keywordless-text-is-read`, `no-keywords-in-non-normative-text`, `keyword-sets-finding-severity`, `warn-findings-do-not-block`, `one-keyword-per-requirement`, `use-core-keyword-subset`, `no-mixed-case-negation-or-may-not`, `one-keyword-set-never-mixed`, `keywords-only-where-required`" (moved to ['a-complete-review-must-establish', 'use-core-keyword-subset']): the matched clause drops its negation (in '`no-mixed-case-negation`') | the number(s) 1 (in "using the absolute-requirement keyword rather than its synonym 'shall' and never mixing in another set's verbs")
- L2.8: Lossless failure: "`state-the-keyword-interpretation`, `state-how-keywordless-text-is-read`: RFC 7322 asks a document to cite RFC 2119 or give its own interpretation, and the W3C QA Framework asks a specification to say which requirement styles it uses." (moved to ['state-the-keyword-interpretation', 'rationale', 'a-complete-review-must-establish']): the matched clause drops the number(s) 7322 (in 'either by citing RFC 2119 with the BCP 14 boilerplate')
- L2.9: Lossless failure: "`no-keywords-in-non-normative-text`: the W3C QA Framework, the W3C Manual of Style, WHATWG Infra and ETSI keep requirement language out of informative text." (moved to ['rationale', 'state-how-keywordless-text-is-read']): judged fail by independent judge (opus): ETSI is dropped as a source that keeps requirement language out of informative text; the rationale names only the W3C QA Framework, the W3C Manual of Style and WHATWG Infra, and no rule or part names ETSI (nor does the research).
- L2.10: Lossless failure: "`keyword-sets-finding-severity`, `warn-findings-do-not-block`, `approve-on-zero-fail`: Vale, ESLint, markdownlint, SARIF, Bikeshed and GitHub code scanning all separate errors from warnings, and by default only errors fail a run." (moved to ['rationale', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Bikeshed is dropped from the tools that separate errors from warnings and fail only on errors; the rationale names Spectral instead, and no rule or part cites Bikeshed for severity.
- L2.11: Lossless failure: "`one-keyword-per-requirement`, `use-core-keyword-subset`, `no-mixed-case-negation-or-may-not`, `one-keyword-set-never-mixed`: the W3C QA Framework, WHATWG Infra, IETF idnits, OASIS and ISO/IEC each narrow the forms a requirement can take so that it reads one way." (moved to ['rationale', 'a-complete-review-must-establish']): the matched clause drops its negation (in '`no-mixed-case-negation`') | its negation (in 'so an artifact uses one keyword set')
- L2.12: Lossless failure: "[W3C wiki: RfcKeywords](https://www.w3.org/wiki/RfcKeywords)" (moved to references): 'references' holds 56% of its content words; at least 80% needed
- L2.13: Lossless failure: "[OASIS: Keyword Guidelines for OASIS Specifications and Standards](https://www.oasis-open.org/?p=3585)" (moved to ['references', 'rationale', 'intro']): ['references', 'rationale', 'intro'] holds 69% of its content words; at least 80% needed
- L2.14: Lossless failure: "[ETSI: What about requirements in ETSI deliverables?](https://portal.etsi.org/Services/editHelp/Search/FAQs/Requirements)" (moved to references): 'references' holds 29% of its content words; at least 80% needed
- L2.15: Lossless failure: "[plainlanguage.gov: Shall and must](https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/conversational/shall-and-must.md)" (moved to ['references', 'use-core-keyword-subset', 'reading-a-keyword']): ['references', 'use-core-keyword-subset', 'reading-a-keyword'] holds 56% of its content words; at least 80% needed
- L2.16: Lossless failure: "[fantasai: RFC2119 Styling (spec-prod 0016)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0016.html)" (moved to references): the matched clause drops the number(s) 0016 (in 'spec-prod 0019)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0019.html')
- L2.17: Lossless failure: "[Marcos Caceres: Re: RFC2119 Styling (spec-prod 0024)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0024.html)" (moved to references): the matched clause drops the number(s) 0024 (in 'spec-prod 0020)](https://lists.w3.org/Archives/Public/spec-prod/2023AprJun/0020.html')
- L2.18: Lossless failure: "[ReSpec documentation](https://respec.org/docs/)" (moved to references): 'references' holds 50% of its content words; at least 80% needed
- L2.19: Lossless failure: "[IETF idnits](https://raw.githubusercontent.com/ietf-tools/idnits/main/idnits)" (moved to references): 'references' holds 55% of its content words; at least 80% needed
- L2.20: Lossless failure: "[Vale: MinAlertLevel](https://vale.sh/docs/keys/minalertlevel)" (moved to references): 'references' holds 62% of its content words; at least 80% needed
- L2.21: Lossless failure: "[GitHub: Editing your configuration of default setup](https://docs.github.com/en/code-security/code-scanning/managing-your-code-scanning-configuration/editing-your-configuration-of-default-setup)" (moved to ['references', 'keyword-sets-finding-severity']): judged fail by independent judge (opus): The GitHub 'Editing your configuration of default setup' reference is gone; keyword-sets-finding-severity keeps 'configurable per check' but no rule or part cites this page.
- L2.22: Lossless failure: "**gf-rfc-keywords**: Requirements within the guideline MUST use RFC 2119 keywords (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) to indicate obligation levels. (claim: gf-rfc-keywords-prior)" (moved to ['a-complete-review-must-establish', 'may-is-optional-behavior', 'a-build-must-establish']): judged fail by independent judge (opus): gf-rfc-keywords is weakened from MUST to SHOULD and now says normative text need not use the keywords; no rule or part keeps the MUST (a-build-must-establish keeps the content unkeyed, a-complete-review-must-establish lists it as a SHOULD rule).
- L2.23: Lossless failure: "**gf-rfc-keywords-uppercase**: Keywords MUST be written in UPPERCASE when used normatively; bold adds no meaning, so a bold lowercase keyword states no requirement. (claims: uppercase-only-meaning, oasis-uppercase-only, oasis-case-change-is-material)" (moved to ['keyword-case-follows-convention', 'what-a-reviewer-looks-for', 'keywords-meaningful-only-in-uppercase']): judged fail by independent judge (opus): The MUST to write keywords in UPPERCASE becomes keyword-case-follows-convention at SHOULD, with the case set by the keyword-case-convention slot; 'bold adds no meaning, so a bold lowercase keyword states no requirement' survives only as one slot option (slots, 'emphasis adding no meaning'), and keywords-meaningful-only-in-uppercase keeps only the reading side.
- L2.24: Lossless failure: "**use-rfc-2119-keywords-for-behavioral-requirements**: An artifact MUST follow this convention: Use RFC 2119 keywords for all behavioral requirements: MUST, MUST NOT, SHOULD, SHOULD NOT and MAY. (claim: use-rfc-2119-keywords-for-behavioral-requirements-prior)" (moved to ['what-a-reviewer-looks-for', 'use-rfc-2119-keywords-for-behavioral-requirements', 'lowercase-keyword-in-rule-text-flagged']): the matched clause drops its MUST (in 'the UPPERCASE form where the cookbook follows RFC 8174.') | its negation; its MAY, MUST, MUST NOT, SHOULD NOT (in 'A rule SHOULD state each behavioral requirement with an RFC 2119 keyword to indicate its obligation level')
- L2.25: Lossless failure: "**rule-uses-rfc-2119-keywords**: **Use RFC 2119 keywords** for requirements — MUST, MUST NOT, SHOULD, SHOULD NOT, MAY. (claim: rule-uses-rfc-2119-keywords-prior)" (moved to ['intro', 'lowercase-keyword-in-rule-text-flagged']): the matched clause drops the number(s) 2119 (in 'This guideline covers which keywords a rule uses') | its MUST (in 'MUST NOT SHOULD SHOULD NOT and MAY in this guideline carry the meanings RFC 2119 defines')
- L2.26: Lossless failure: "**should-is-recommendation**: A builder or reviewer MUST treat a rule's SHOULD as a recommendation, a preferred but not obligatory course, and its SHOULD NOT as a negative recommendation, a course deprecated but not prohibited; valid reasons to deviate can exist, and a builder who deviates MUST first understand and carefully weigh the full implications. (claims: rfc2119-should-recommendation, rfc2119-should-not-recommendation, iso-should-preferred)" (moved to ['should-is-recommendation', 'weigh-before-deviating-from-should', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Weighing before deviating from a SHOULD NOT is weakened from MUST to SHOULD: weigh-before-deviating-from-should keeps the MUST only for SHOULD, while weigh-before-doing-what-should-not-advises carries the SHOULD NOT case at SHOULD; should-is-recommendation keeps the rest.
- L2.27: Lossless failure: "**follow-must-address-should-checks**: A builder or reviewer MUST follow every MUST check, and MUST address every SHOULD check unless there is a documented reason to skip it. (claims: rfc2119-must-absolute-requirement, rfc2119-should-recommendation, qa-indicate-levels, qa-conformance-classes-by-level)" (moved to ['what-a-reviewer-looks-for', 'use-rfc-2119-keywords-for-behavioral-requirements', 'should-is-recommendation']): the matched clause drops its MUST (in 'every SHOULD check addressed') | its MUST; the word(s) 'unless' (in 'every SHOULD check addressed')
- L2.28: Lossless failure: "**approve-on-zero-fail**: `/approve-artifact` MUST run `/lint-artifact` on a cookbook artifact and stamp the frontmatter with approval metadata only when it passes with zero FAIL findings; when it fails, it MUST report the issues and MUST NOT approve. (claims: vale-only-errors-nonzero, eslint-error-for-ci, github-check-fails-on-error, bikeshed-die-on)" (moved to ['approve-on-zero-fail', 'what-a-reviewer-looks-for']): the matched clause drops its MUST (in 'By default `/approve-artifact` SHOULD run `/lint-artifact` on a cookbook artifact and stamp the frontmatter with approval metadata only when it passes with zero FAIL findings') | its MUST (in "with no 'MUST not' and no 'MAY NOT' a SHOULD NOT behavior implemented only after weighing it")
- L2.29: Lossless failure: "**state-how-keywordless-text-is-read**: A document SHOULD state its requirements in one consistent style and tell readers which styles it uses and how to tell them apart, because normative text does not need a keyword: an 'is' statement or an algorithm step can be MUST-equivalent, and everything outside assertions, diagrams, examples and notes can be normative. (claims: qa-consistent-style-explain, keywords-not-required-for-normative-text, infra-no-keywords-in-non-normative, tab-keywordless-must-equivalent)" (moved to ['state-how-keywordless-text-is-read', 'a-complete-review-must-establish']): the matched clause drops the number(s) 1 (in 'A document SHOULD tell readers which requirement styles it uses and how to tell them apart')
- L2.30: Lossless failure: "**no-mixed-case-negation-or-may-not**: A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT. (claims: idnits-mixed-case-not, idnits-may-not, oasis-may-not-not-keyword, iso-no-may-not)" (moved to ['what-a-reviewer-looks-for', 'use-core-keyword-subset', 'no-mixed-case-negation-or-may-not']): judged fail by independent judge (opus): The SHOULD NOT on 'MAY NOT' with its reason (not a keyword, cannot express a prohibition) is not in the targets: what-a-reviewer-looks-for only lists 'no MAY NOT' and the alias resolves to no-mixed-case-negation; no-may-not-for-prohibition (rule and its a-build-must-establish line) carries the missing content.
- L2.31: Lossless failure: "**one-keyword-set-never-mixed**: An artifact SHOULD use one keyword set, the RFC 2119 set or the ISO/IEC verbal forms, and never mix the two, nor use 'must' and 'shall' together; the ISO/IEC forms are keywords by definition rather than typography, and work without capitals only because those verbs are never used in non-standard senses. (claims: oasis-never-mix-keyword-sets, iso-no-must-for-shall, plainlanguage-must-not-shall, oasis-iso-keywords-by-definition, sperberg-mcqueen-iso-avoids-nonstandard-senses)" (moved to ['rationale', 'use-core-keyword-subset', 'lowercase-keyword-in-rule-text-flagged']): the matched clause drops the number(s) 1 (in "using the absolute-requirement keyword rather than its synonym 'shall' and never mixing in another set's verbs") | its SHOULD (in 'so an artifact uses one keyword set') | the word(s) 'only' (in 'The ISO/IEC forms work without capitals because ISO takes great care that those verbs are never used in non-standard senses')
- L2.32: Lossless failure: "Checks that every requirement carries an RFC 2119 keyword, written in UPPERCASE where it is used normatively, since only the UPPERCASE form carries its defined meaning and bold adds none; that each keyword is read as RFC 2119 defines it; and that `/approve-artifact` stamps approval only at zero FAIL findings." (moved to ['what-a-reviewer-looks-for', 'a-build-must-establish']): judged fail by independent judge (opus): UPPERCASE where used normatively is replaced by the case the keyword-case-convention sets, and 'bold adds none' is absent from the targets; only slots (keyword-case-convention, 'emphasis adding no meaning') carries the bold point, as one option. The rest (keyword read as RFC 2119 defines, approval at zero FAIL) is kept.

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
