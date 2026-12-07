You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/ingredient-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/ingredient-formatting/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/ingredient-formatting`.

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
- R1.1: **IF-R1-1** `artifact.json`, `meta.summary`: the summary is 163 characters, over the 160-character limit (criterion 6; template-conformance `must-keep-summary-single-line-and-short`). This is the only instance. Fix: shorten it, for example to "How a cookbook ingredient is laid out: frontmatter, title, the team's section order, what each section holds, per-platform target sizes, links and event names." (159 characters).
- R1.2: **IF-R1-2** `rules.md`: pairs of rules that require the same practice are left as separate rules (criterion 5, Merge). Every instance:
    - `tmpl-analytics-events` (SHOULD) and `analytics-event-names-fit-platform-limits` (MUST) both require event names of letters, digits and underscores that start with a letter, and both cite `firebase-event-name-chars`. The second adds the 1–40 length and applies only to Firebase and Google Analytics.
    - `if-platform-notes` ("considerations for each platform it targets") and `tmpl-platform-notes-platforms` ("an entry for each platform the ingredient targets") both require one Platform Notes entry per targeted platform, both at SHOULD.
    - `accessibility-not-applicable-stated` and `inapplicable-section-stated-not-omitted` both require a one-line "nothing to say" statement in a required section, both at SHOULD. Accessibility is required by `if-accessibility` (MUST), so the first rule is just the second applied to one section.
    - `tmpl-states-table` and `states-include-hover-and-selected` both set which states the States section covers, both at SHOULD (see also IF-R1-3).
    Fix: write each group as one rule at the lowest strength among them, and list each merged-away name in renames.json, mapping to the rule that survives. For analytics, the Firebase/Google Analytics case is the narrower carve-out, so it binds: keep it at MUST, with the length limit, inside the merged rule, and keep the general naming form at SHOULD. Move the Accessibility example into `how-to-keep-the-rules.md`, which already carries it. Update the review-bar and build-bar lines to match.
- R1.3: **IF-R1-3** `rules.md`, `states-include-hover-and-selected`: the rule fixes part of the value that the routing made the slot `component-state-rows`. It requires hover and selected states whatever the team's setting says. The team's setting (Default, Pressed, Disabled, Focused, Loading, per routing.md) holds neither, so this rule and `tmpl-states-table` contradict each other (criterion 5: a rule fixing a slot's value). This is the only instance. Fix: merge it into `tmpl-states-table` (IF-R1-2), citing `hig-visionos-states`. Name hover and selected only as examples in the `component-state-rows` slot description, which already lists them. Record `states-include-hover-and-selected` → `tmpl-states-table` in renames.json.
- R1.4: **IF-R1-4** `rationale.md`, the "Each platform sets its own sizes" bullet: "Apple and Android both prefer verified web links to custom URL schemes" goes beyond the research. `android-app-links-verified` says only that App Links are deep links verified against the app's website; no claim says Android prefers them. Only Apple's preference is sourced (`apple-universal-links-recommended`). This is the only instance in the informative parts. Fix: "Apple strongly recommends universal links over custom URL schemes, which it names a potential attack vector, and Android verifies App Links against the app's own website."
- R1.5: **IF-R1-5** (sibling: `cookbook/guidelines/cookbook/recipe-quality/template-conformance`, for the orchestrator to route there; not this topic's to fix): two of the sibling's rules conflict with this guideline:
    - `must-contain-template-sections-in-order` fixes the component-recipe section list and order at MUST. This guideline's `if-section-order` covers component recipes at SHOULD through the team's `ingredient-section-order` slot.
    - `must-match-title-to-heading` holds title/H1 sync at MUST. The research supports SHOULD here (`if-title-heading`, from `respec-title-h1-sync`).
    research.md already says template-conformance should drop its own list and point to this one. Fix, in the sibling: replace the fixed list with a reference to this guideline's slot, and bring the title rule into line with the research.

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
