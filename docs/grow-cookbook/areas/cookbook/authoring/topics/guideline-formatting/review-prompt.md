You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/guideline-formatting/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/guideline-formatting`.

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
- R1.1: `rules.md`, the MUST rules that cite an advisory claim (criteria 2 and 3, strength rule): four MUST rules cite a claim whose source only suggests or advises, so each rule is stronger than its weakest cited claim. Every instance:
    - **guideline-defines-scope** (MUST) cites `w3c-scope-at-beginning`, a W3C QA Framework *technique* ("Include the scope section in the beginning of the document"; trust basis "W3C Recommendation technique"). Research treats techniques as suggestions (`w3c-optional-features-own-section`, same kind, is read as "suggests"). The "at its beginning" half of the rule rests on this claim alone.
    - **scope-holds-no-requirements** (MUST NOT) cites `w3c-scope-no-requirements`, also a W3C technique (trust basis "W3C Recommendation technique"), beside the mandating `iso-scope-no-requirements`.
    - **examples-are-non-normative** (MUST NOT) cites `mos-examples-informative`, from the W3C Manual of Style, which by research's own record "holds no requirements for W3C publications, so it advises" (`mos-distinguish-informative` trust basis, same source).
    - **gf-structured-guidance** (MUST) cites `w3c-stick-to-style`, a technique the claim itself reads as advice ("The W3C advises ... it should stick to it"), and `w3c-differentiate-requirements`, a rationale sentence ("It is important ..."), beside the mandating `w3c-consistent-requirement-style`.
    Fix: either lower each of the four to SHOULD / SHOULD NOT (and move them, in `a-complete-review-must-establish.md`, from the MUST list to the SHOULD list), or keep MUST on the mandating claims only and carry the advisory claims in a separate SHOULD rule so they keep a rule (for guideline-defines-scope: MUST define its scope on `w3c-define-scope`, `iso-scope-mandatory`, and a SHOULD rule placing it at the beginning on `w3c-scope-at-beginning`). The other six MUST rules (`gf-summary-statement`, `conformance-statement`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`) cite only mandating claims and are right.
- R1.2: `rules.md`, unmerged overlaps (criterion 5, merge): rules requiring the same practice are left as separate rules. Every instance:
    - **gf-roled-parts** and **declare-values-left-to-implementer**: gf-roled-parts defines the `slots` part as one "that declares the values no source fixes, one item per slot written `` - `kebab-name`: … ``" and cites the same values-left-to-the-implementer claims (`w3c-optional-features-own-section`, `w3c-variability-identifier-per-item`, `iso-supplier-values-stated`, `c11-implementation-choices-listed`, `vale-params`), while declare-values-left-to-implementer requires the same declaration. Fix: gf-roled-parts keeps only the role list (with `slots` named in it) on its role claims, and the slot declaration and item form live in declare-values-left-to-implementer alone (or merge them, at SHOULD). This also takes gf-roled-parts back to one requirement (one-requirement-per-rule).
    - **gf-change-history**, **change-history-entry-per-version** and **change-history-explains-changes**: gf-change-history requires a guideline to "document the changes of each version", which is what the other two require (all three cite `kac-entry-per-version` or the W3C/ISO change claims). Fix: narrow gf-change-history to the layout ("laid out as the team sets in `change-history-format`") so the per-version entry and the account of changes are stated once each, or merge at SHOULD.
    - **gf-structured-guidance** and **key-rules-identifiable**: a consistent style "that sets them apart from the rest of its text" and each rule "easy to pick out where it stands" are the same practice (requirements distinguishable from the rest). Fix: merge into one rule at the lower strength, SHOULD, citing both rules' claims, and record `key-rules-identifiable` (or the merged-away name) in renames.json.
    - **mark-normative-and-informative** and **informative-part-says-so**: both require informative content to be marked as such; informative-part-says-so is the narrower carve-out (say so in the first sentence). Fix: merge at SHOULD with the narrower carve-out binding, and record the merged-away name in renames.json.
- R1.3: `rules.md` **single-h1**, `how-to-keep-the-rules.md` "Write the title, then the summary", `what-a-reviewer-looks-for.md` Layout bullet 2 (replace routing, criterion 5; rule-specific-and-unambiguous): the replacement for the contradicted `gf-title-heading` is ambiguous, and the informative and reviewer parts still carry the prior rule. single-h1 says the title is "given by the front-matter `title` or written as the file's first line" without saying whether a front-matter `title` plus an H1 is one top-level heading or two; its own claim `mdl-md025-front-matter-title` says the front-matter title *is* the top-level heading and a later H1 is reported. The how-to then says "Let the front-matter `title` and the H1 agree", and the review focus lists "a title heading that disagrees with the front-matter `title`", which is the prior gf-title-heading ("The first H1 heading MUST match the frontmatter `title` field exactly") restated as a check. Fix: write single-h1 so it has one reading of the front-matter-title-plus-H1 case, consistent with `mdl-md025-front-matter-title`, and make the how-to and the review-focus bullet follow it; drop the "disagrees with the front-matter `title`" check, which no current rule states.
- R1.4: `what-a-reviewer-looks-for.md` and `a-complete-review-must-establish.md`, checks no rule states (criterion 5, leave out; completeness): the reviewer parts check cookr mechanics that the routing left out (`conv-roled-artifact-complete` and the other cookr-mechanics rules returned to the team) and that no rule in `## Rules` requires. Every instance: review focus "a citation not at its end" (Rules bullet 6; gf-rule-cites-research requires only an explicit link to the claims); review bar "The build bar has exactly one line per named rule and no other line naming anything" (no rule requires a build bar at all); and the title-agreement check named in the finding above. Fix: drop these checks from the reviewer parts, or state each as a rule from research claims; the how-to may still describe cookr's conventions as informative text.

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
