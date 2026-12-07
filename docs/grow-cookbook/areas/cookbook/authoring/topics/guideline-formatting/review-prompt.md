You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/guideline-formatting`.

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
- L2.1: Lossless failure: "`gf-research-folder`: `research/research.json` and `research/research.md` are present in the documented shape, and every cited claim is named by a verdict.": judged fail by independent judge (opus): 'Every cited claim is named by a verdict' is beyond the gf-research-folder prior, which names only the research files and their shape; no part carries the verdict requirement.
- L2.2: Lossless failure: "Every MUST rule is kept, with no exception: `gf-frontmatter-complete`, `no-domain-field`, `gf-type-field`, `gf-title-heading`, `gf-summary-statement`, `gf-structured-guidance`, `gf-rfc-keywords`, `keywords-impose-no-method`, `gf-named-rules`, `gf-roled-parts`, `conv-roled-artifact-complete`, `conv-role-values`, `conv-no-roles-under-reviewing`, `conv-four-skills`, `conv-skill-names`, `conv-legacy-keeps-working`, `gf-research-folder`, `gf-rule-cites-research`, `gf-change-history`, `released-versions-immutable`": judged fail by independent judge (opus): Names gf-summary-statement, gf-structured-guidance, keywords-impose-no-method and released-versions-immutable as MUST rules, none of them followed; the review bar's MUST line carries three, while gf-structured-guidance is carried only at SHOULD (gf-structured-guidance rule and the review bar's SHOULD line).
- L2.3: Lossless failure: "Every SHOULD rule is kept, or the review says why not: `single-h1`, `no-skipped-heading-levels`, `summary-complete-in-itself`, `summary-leads-with-most-important`, `conformance-and-scope-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `guidance-in-discrete-components`, `list-items-share-one-structure`, `keep-rule-lists-short`, `key-rules-identifiable`, `normative-keywords-only-where-required`, `conv-named-rules`, `one-requirement-per-rule`, `rule-specific-and-unambiguous`, `rules-are-verifiable`, `rule-in-standardized-form`, `rule-states-when-it-applies`, `rule-has-rationale`, `conv-rationale-to-references`, `stable-rule-identifiers`, `no-positional-rule-identifiers`, `conv-roled-parts`, `informative-part-says-so`, `mark-normative-and-informative`, `informative-text-not-normative-sounding`, `examples-are-non-normative`, `references-marked-normative-or-informative`, `conv-research-cited`, `conv-one-source-per-topic`, `link-instead-of-repeating`, `change-history-entry-per-version`, `change-history-explains-changes`, `change-history-dates-each-version`, `change-history-newest-first`, `change-history-not-commit-log`, `gf-triggers-field`, `check-guidelines-automatically`" (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): The base SHOULD list includes gf-triggers-field, which the current review bar's SHOULD line drops; no rule or part carries a triggers requirement (the intro only says cookr checks the `triggers` field per guide/introduction/conventions.md, at no requirement level).
- L2.4: Lossless failure: "The build bar has exactly one line per named rule and no other line naming anything.": judged fail by independent judge (opus): 'Exactly one line per named rule and no other line naming anything' is beyond the gf-roled-parts prior, which holds only the role list; how-to-keep-the-rules carries 'one line per rule' informatively and no part carries 'no other line'.
- L2.5: Lossless failure: "Set `triggers` to names from `guide/introduction/trigger-guide.md`, or `[]` when none fits.": judged fail by independent judge (opus): 'Or [] when none fits' changes the prior's condition (an empty list only when not yet classified); no rule or part carries it.
- L2.6: Lossless failure: "Every id is a claim in `research/research.json` that some verdict names.": judged fail by independent judge (opus): 'That some verdict names' is beyond the gf-rule-cites-research and gf-research-folder priors; no part carries a verdict requirement.
- L2.7: Lossless failure: "**Write the build bar from the rules.** It has exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else.": judged fail by independent judge (opus): 'Exactly one line per named rule and no line naming anything else' is beyond the gf-roled-parts prior; how-to-keep-the-rules carries 'one line per rule' and no part carries 'no line naming anything else'.
- L2.8: Lossless failure: "**Record each version.** `cookr bump <folder> --summary "..."` writes the version, the `modified` date and a row of the change history table, with the date and a summary a reader can follow.": judged fail by independent judge (opus): cookr bump writing the version and the modified date, and 'a summary a reader can follow', are beyond the gf-change-history prior; how-to-keep-the-rules 'Record each version' and change-history-explains-changes carry them.
- L2.9: Lossless failure: "A cookbook guideline carries complete frontmatter with `type: guideline`, opens with a summary statement under an H1 that matches its title, states each requirement as a named rule with an RFC 2119 keyword that ends by citing the research claims it stands on, and ends with a change history.": judged fail by independent judge (opus): The summary statement under the H1 is gf-summary-statement, which this entry does not follow; the intro and gf-summary-statement carry it.
- L2.10: Lossless failure: "A roled guideline gives every part but the intro and the history a role, and a guideline not listed in `cookbook/research-exempt.json` keeps the research it was written from in its folder.": judged fail by independent judge (opus): The cookbook/research-exempt.json exception is beyond the gf-roled-parts and gf-research-folder priors (their first paragraphs only); no rule or part carries it.
- L2.11: Lossless failure: "**The summary comes first and stands alone.** RFC 7322 requires every RFC to have an abstract, complete in itself, and Microsoft's style guide leads with what is most important, since the first screen is what is most likely to be read." (moved to ['rationale', 'summary-leads-with-most-important']): judged fail by independent judge (opus): The reason 'since the first screen is what is most likely to be read' is lost: the rationale and summary-leads-with-most-important keep only that Microsoft leads with what matters most, and no part carries it.
- L2.12: Lossless failure: "**A rule is worded so compliance can be judged, and says what it asks and when.** NASA's checklist asks whether the system can be tested, demonstrated, inspected or analysed against each requirement; the IOM's standard for trustworthy guidelines asks that strong recommendations be worded so compliance can be evaluated, in a standardized form that states precisely the action and the circumstances in which it applies; the W3C QA Framework describes test assertions as measurable or testable statements; and WCAG provides testable success criteria for each guideline." (moved to ['rationale', 'test-assertion-per-rule', 'rules-are-verifiable']): judged fail by independent judge (opus): The WCAG clause (WCAG provides testable success criteria for each guideline) is not carried by rationale, test-assertion-per-rule, rules-are-verifiable or any other part; the NASA, IOM and W3C test-assertion halves are carried by the Writing each rule rationale.
- L2.13: Lossless failure: "**gf-structured-guidance**: The guideline MUST write its requirements in one consistent style that tells them apart from the rest of its text. (claim: w3c-qa-consistent-requirement-style)": judged fail by independent judge (opus): The evidence does not refute MUST: w3c-consistent-requirement-style says the W3C QA Framework requires a consistent requirement style, and the reason rests on a merge decision, not a claim against it; gf-structured-guidance and the review bar carry the practice only at SHOULD.
- L2.14: Lossless failure: "| none (`intro`) | the summary statement | every skill |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list. Its 'the summary statement' is carried by the intro and gf-summary-statement.
- L2.15: Lossless failure: "| `rules` | the named rules | builder, reviewer |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.16: Lossless failure: "| `how-to`, `examples` | how to keep the rules | builder |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.17: Lossless failure: "| `review-focus` | what a reviewer looks for | reviewer |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.18: Lossless failure: "| `review-bar` | what a complete review must establish | review-verifier |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.19: Lossless failure: "| `build-bar` | what a complete build must establish: exactly one line per named rule, `` - `rule-name`: … ``, and no line naming anything else | build-verifier |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list. Its 'exactly one line per named rule and no line naming anything else' is beyond every prior; how-to-keep-the-rules carries only 'one line per rule'.
- L2.20: Lossless failure: "| `rationale`, `references` | why, and the sources | each skill's references |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list. 'Each skill's references' adds content no prior carries.
- L2.21: Lossless failure: "| none (`history`) | the change history | none |": judged fail by independent judge (opus): The 'goes to' column (which skill a role compiles to) is conv-four-skills content, which this entry does not follow and no part carries; the gf-roled-parts prior holds only the role list.
- L2.22: Lossless failure: "Each claim in `research.json`'s `claims` list is the per-claim record: `id` (kebab-case, unique), `question` (`best-practices`, `known-solutions`, `platform-guidelines` or `experts-view`), `claim`, `citations` (each with `title`, `author`, `publisher`, `date`, `url`, `accessed`), `source_type`, `quote`, `generated_by`, `query`, `trust` (`{"score": 0-100, "basis"}`) and `independence` (`multi-independent`, `single` or `uncorroborated`).": judged fail by independent judge (opus): The per-claim record's field names and values are beyond the gf-research-folder prior (its first paragraph only); neither the research-record-layout slot nor research-results-document lists them, so no part carries them.
- L2.23: Lossless failure: "The `verdicts` list gives each rule checked a verdict, `supported`, `contradicted`, `unsupported` or `new`, and the claims it rests on, at least one; every claim a rule cites MUST be named by a verdict.": judged fail by independent judge (opus): The verdicts list, its values and 'every claim a rule cites MUST be named by a verdict' are beyond the gf-research-folder prior; no rule or part carries them.
- L2.24: Lossless failure: "A rule the research cannot support is recorded as a claim itself, its source the cookbook's own text at the topic's base commit, with an `unsupported` verdict (`contradicted` when the research finds against it) naming that claim; a rule kept for the owner cites it, and `cookr validate` passes it with an `owner-decides` warning naming the rule and the claim.": judged fail by independent judge (opus): Recording an unsupported rule as its own claim with an unsupported or contradicted verdict, kept for the owner, is beyond the gf-research-folder prior; no rule or part carries it.
- L2.25: Lossless failure: "**Applies when:** always, unless the guideline is listed in `cookbook/research-exempt.json` as a topic written before research-first whose research is still to come. (claim: gf-research-folder-prior)": judged fail by independent judge (opus): The research-exempt.json exception is beyond the gf-research-folder prior (its first paragraph only); no rule or part carries it.
- L2.26: Lossless failure: "**Applies when:** the guideline has a `research/` folder.": judged fail by independent judge (opus): The Applies-when condition (the guideline has a research/ folder) is beyond the gf-rule-cites-research prior's first paragraph; no part carries it.
- L2.27: Lossless failure: "In a roled guideline the named rules are its `rules` parts' bullets; in an unroled one, every named bullet that states MUST, SHOULD or MAY outside the intro and the history. (claim: gf-rule-cites-research-prior)": judged fail by independent judge (opus): The roled/unroled scope of which bullets are named rules is beyond the gf-rule-cites-research prior's first paragraph; no part carries it.
- L2.28: Lossless failure: "A rule with no citation, a citation before its end, an id that is no claim in `research/research.json`, or a claim no verdict names.": judged fail by independent judge (opus): 'A claim no verdict names' is beyond the gf-rule-cites-research and gf-research-folder priors; no part carries a verdict requirement.
- L2.29: Lossless failure: "A build bar with a missing line for a rule, two lines for one rule, or a line naming something that is not a rule.": judged fail by independent judge (opus): 'A line naming something that is not a rule' and 'two lines for one rule' (one line per rule, no other line) are beyond the gf-roled-parts prior; how-to-keep-the-rules carries only 'one line per rule'.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/review.md:
- `# Review: guideline-formatting`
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
