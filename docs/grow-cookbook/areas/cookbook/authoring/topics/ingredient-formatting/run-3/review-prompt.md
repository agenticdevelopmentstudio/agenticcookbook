You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/ingredient-formatting`.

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
- L2.1: Lossless failure: "`short-required-core-labelled-optional-rest`: every section of the format is either required (unmarked in `if-section-order`; `## Appearance` and `## States` by UI ingredients only) or labelled optional (marked MAY there)": judged fail by independent judge (opus): The prior if-section-order quote says nothing of Appearance and States being required by UI ingredients only; that is carried by if-appearance and if-states.
- L2.2: Lossless failure: "`section-structure-machine-checked`: any tool check of the structure (heading list, required headings, frontmatter schema, ordered sections) passes" (moved to ['section-structure-machine-checked', 'how-to-keep-the-rules', 'slots']): judged fail by independent judge (opus): The targets keep that a tool may check the structure, but not that every check run passes; that is carried by if-frontmatter-complete, if-section-order, present-section-uses-specified-heading and a-build-must-establish, outside `to`.
- L2.3: Lossless failure: "`accessibility-role`: a UI ingredient's `## Accessibility` gives the component's role or trait" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the build check that a UI ingredient's Accessibility gives the role is weakened; it is carried by accessibility-role and a-build-must-establish, outside `to`.
- L2.4: Lossless failure: "`accessibility-label`: a UI ingredient's `## Accessibility` states the component's label requirements" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the build check that a UI ingredient's Accessibility states its label is weakened; it is carried by accessibility-label and a-build-must-establish, outside `to`.
- L2.5: Lossless failure: "`assumptions-and-limitations-stated`: `## Edge Cases` lists the known assumptions, limitations and exceptions" (moved to ['assumptions-and-limitations-stated', 'slots', 'if-edge-cases']): judged fail by independent judge (opus): The targets drop the location: assumptions-and-limitations-stated is no longer tied to `## Edge Cases`, and if-edge-cases covers error handling only; the Edge Cases location is carried by what-a-reviewer-looks-for and how-to-keep-the-rules, outside `to`.
- L2.6: Lossless failure: "`tmpl-accessibility-options`: `## Accessibility Options` is an Option, Behavior table covering Reduce Motion, Increase Contrast, Differentiate Without Color and, where offered, Dynamic Type" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the SHOULD build check on the Option, Behavior table and its rows is weakened; the options are carried by tmpl-accessibility-options and a-build-must-establish, outside `to`.
- L2.7: Lossless failure: "`privacy-states-encryption-in-transit`: `## Privacy` says whether data leaving the device is encrypted in transit" (moved to ['privacy-states-encryption-in-transit', 'rationale']): judged fail by independent judge (opus): privacy-states-encryption-in-transit now covers only collected data (sent off the device and kept), narrower than any data leaving the device; no rule or part carries the wider scope.
- L2.8: Lossless failure: "`tmpl-logging-subsystem-category`: any subsystem named is a large functional area and any category a specific area within it" (moved to ['tmpl-logging-subsystem-category', 'behavioral-requirements-named']): judged fail by independent judge (opus): tmpl-logging-subsystem-category now binds only on Apple platforms, narrowing the unconditional check; the unconditional form is carried by the tmpl-logging-subsystem-category line of a-build-must-establish, outside `to` (behavioral-requirements-named carries none of it).
- L2.9: Lossless failure: "`tmpl-platform-notes-platforms`: each targeted platform the template lists has an entry" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the SHOULD check of an entry per targeted platform is weakened; it is carried by if-platform-notes and a-build-must-establish, outside `to`.
- L2.10: Lossless failure: "**Approved**: yes | pending" (moved to how-to-keep-the-rules): judged fail by independent judge (opus): how-to-keep-the-rules is informative, so the requirement that a decision carry its Approved status is weakened; it is carried by tmpl-design-decisions-approved (and examples), outside `to`.
- L2.11: Lossless failure: "| `type: ingredient` | JSON Schema `const` | |": judged fail by independent judge (opus): The prior is if-type-field only; checking it with a JSON Schema const is not in it, and no rule or part carries a const check.
- L2.12: Lossless failure: "An ingredient is a component spec laid out in one fixed order of named sections, from its frontmatter and title through Overview, Behavioral Requirements, Accessibility and Conformance Test Vectors to Compliance and Change History.": judged fail by independent judge (opus): The prior gives the section order, but not that an ingredient is a component spec; that characterisation is carried by intro.
- L2.13: Lossless failure: "`behavioral-requirements-named`: OASIS gives each test assertion a unique identifier that maps it to the statement it tests; a unique name does that for a requirement and its test vectors.": judged fail by independent judge (opus): The prior gives the reason (map each test vector to its requirement), but not the OASIS test-assertion identifier; no rule or part carries OASIS.
- L2.14: Lossless failure: "SHOULD, since the Committee Note only recommends universal uniqueness.": judged fail by independent judge (opus): The prior states SHOULD, not the reason that the Committee Note only recommends universal uniqueness; no rule or part carries it.
- L2.15: Lossless failure: "`tmpl-accessibility-min-tap-target` keeps the template's 44×44pt word for word; which default the template should give is the owner's open question.": judged fail by independent judge (opus): The prior quotes the template's items, not that the template value is kept word for word or that the default is the owner's open question; no rule or part carries that.
- L2.16: Lossless failure: "`template-carries-test-vectors`: W3C suggests that the template for new proposals carry a section for test assertions, so every new spec starts with a place for them; SHOULD, since W3C gives it as advice.": judged fail by independent judge (opus): The prior gives the template rule and its purpose, not W3C's suggestion or that SHOULD follows from W3C's advice; no rule or part carries that reason.
- L2.17: Lossless failure: "`tmpl-deep-linking-patterns` keeps the template's table word for word; whether its Apple row should show a universal link is the owner's open question.": judged fail by independent judge (opus): The prior quotes the template table, not that the Apple row's universal link is the owner's open question; no rule or part carries that.
- L2.18: Lossless failure: "`tmpl-analytics-events`, `analytics-event-names-fit-platform-limits`: the template's table is kept word for word for the owner, who decides whether its names should use dots or underscores; where events go to Firebase Analytics, which accepts only letters, digits and underscores, the MUST rule governs, so `tmpl-analytics-events` is a SHOULD such an ingredient departs from.": judged fail by independent judge (opus): The prior quotes only the template table; the Firebase limit and that the MUST rule governs are carried by analytics-event-names-fit-platform-limits and rationale, and the owner's dots-or-underscores question by no part.
- L2.19: Lossless failure: "SHOULD, since `## Privacy` is itself optional in `if-section-order`." (moved to ['how-to-keep-the-rules', 'tmpl-privacy-fields']): judged fail by independent judge (opus): The reason for the SHOULD, that `## Privacy` is itself optional, is not in tmpl-privacy-fields or how-to-keep-the-rules; no rule or part carries it.
- L2.20: Lossless failure: "`tmpl-approval-fields`: kept word for word as the template has it, for the owner, who decides whether the template keeps them; no source and no required-field list prescribes them, hence SHOULD.": judged fail by independent judge (opus): The prior gives the fields at SHOULD, not that no source or required list prescribes them or that the owner decides; no rule or part carries that.
- L2.21: Lossless failure: "`tmpl-compliance-link-form`: a test assertion names the precise statement it tests (OASIS), and a UUID is unique across space and time (RFC 9562), so a link by UUID survives a check's rename.": judged fail by independent judge (opus): The prior gives the UUID link form, not the OASIS and RFC 9562 reason that a UUID link survives a rename; no rule or part carries it.
- L2.22: Lossless failure: "SHOULD, since a link by rdid still resolves.": judged fail by independent judge (opus): The prior states SHOULD, not the reason that a link by rdid still resolves; no rule or part carries it.
- L2.23: Lossless failure: "**requirement-keywords-without-section-flagged**: A tool MAY warn when an ingredient uses RFC 2119 keywords but has no `## Behavioral Requirements` section, as ReSpec warns when RFC 2119 keywords are present but the conformance section is missing. (claim: respec-conformance-lint)" (moved to ['requirement-keywords-without-section-flagged', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The rule keeps the tool warning, but its reason, as ReSpec warns when RFC 2119 keywords appear without a conformance section, is not in the rule or what-a-reviewer-looks-for; it is carried by how-to-keep-the-rules, outside `to`.
- L2.24: Lossless failure: "**overview-states-why-to-use**: The `## Overview` SHOULD say why the component should be used. (claim: patternfly-usage-when-to-use)" (moved to ['a-complete-review-must-establish', 'overview-states-when-to-use', 'tmpl-states-table']): judged fail by independent judge (opus): a-complete-review-must-establish only names the rule, and overview-states-when-to-use and tmpl-states-table do not say the Overview says why to use the component; that is carried by overview-states-why-to-use, a-build-must-establish and what-a-reviewer-looks-for, outside `to`.
- L2.25: Lossless failure: "**assumptions-and-limitations-stated**: The `## Edge Cases` section SHOULD also list the ingredient's known assumptions, limitations and exceptions. (claim: act-assumptions-listed)" (moved to ['assumptions-and-limitations-stated', 'short-required-core-labelled-optional-rest', 'if-edge-cases']): judged fail by independent judge (opus): The targets drop the location: assumptions-and-limitations-stated is no longer tied to `## Edge Cases`; the Edge Cases location is carried by what-a-reviewer-looks-for and how-to-keep-the-rules, outside `to`.
- L2.26: Lossless failure: "**privacy-states-encryption-in-transit**: A `## Privacy` section SHOULD also say whether data that leaves the device is encrypted in transit. (claim: play-encryption-in-transit)" (moved to ['privacy-states-encryption-in-transit', 'tmpl-privacy-fields']): judged fail by independent judge (opus): privacy-states-encryption-in-transit and tmpl-privacy-fields cover only collected data, narrower than data that leaves the device; no rule or part carries the wider scope.
- L2.27: Lossless failure: "**tmpl-design-decisions-approved**: Each decision in `## Design Decisions` SHOULD carry its status: pending (proposed) until its stakeholders agree, then yes (accepted). (claim: nygard-adr-status)" (moved to tmpl-design-decisions-approved): judged fail by independent judge (opus): tmpl-design-decisions-approved keeps proposed and accepted but loses the template's values pending and yes; these are carried by how-to-keep-the-rules and examples, outside `to`.
- L2.28: Lossless failure: "Write one line that names what is absent, in the section itself: "No additional considerations for tvOS." (Apple's per-platform sections), "This ingredient has no configurable options." (`## Configuration`), or, in `## Privacy`, that no user data is collected or shared (Google Play's Data safety form)." (moved to ['how-to-keep-the-rules']): judged fail by independent judge (opus): how-to-keep-the-rules keeps the one-line Privacy example but credits ReSpec, losing its Google Play Data safety form source; no rule or part carries that source.
- L2.29: Lossless failure: "For an infrastructure ingredient, say in `## Accessibility` that accessibility is out of scope for it and why, for example "Not applicable: this ingredient has no user interface; it is a background sync service."" (moved to ['how-to-keep-the-rules']): judged fail by independent judge (opus): how-to-keep-the-rules keeps the out-of-scope line and example but drops 'and why'; no rule or part carries the reason requirement.
- L2.30: Lossless failure: "Frontmatter first, complete, `type: ingredient`, and the H1 equal to the `title`.": judged fail by independent judge (opus): The prior is if-type-field only; frontmatter first and complete and the H1 equal to the title are carried by if-frontmatter-complete, if-section-order and if-title-heading.
- L2.31: Lossless failure: "Accessibility that gives role, label, how state changes are announced, keyboard interaction and a target size per platform, not one value; and, for an infrastructure ingredient, why accessibility is out of scope." (moved to what-a-reviewer-looks-for): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps the out-of-scope line for an infrastructure ingredient but loses why accessibility is out of scope; no rule or part carries the 'why' (dropped elsewhere as RFC 3552-based).
- L2.32: Lossless failure: "States that include every state the component takes, hover and selected among them where they apply, with contrast holding in each.": judged fail by independent judge (opus): The prior quotes the state table rule, not hover and selected or contrast in each state; those are carried by tmpl-states-table with the component-state-rows slot and appearance-contrast-in-all-states.
- L2.33: Lossless failure: "Design decisions that carry their status; compliance rows linked by UUID, with `inapplicable` for a check that does not apply." (moved to ['what-a-reviewer-looks-for', 'tmpl-design-decisions-approved']): judged fail by independent judge (opus): what-a-reviewer-looks-for and tmpl-design-decisions-approved keep status and inapplicable, but not compliance rows linked by UUID; no rule or part carries it (tmpl-compliance-link-form went back to the team).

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/review.md:
- `# Review: ingredient-formatting`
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
