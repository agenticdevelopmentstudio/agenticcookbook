You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/decision-records`.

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
- R1.1: `rules.md`, **acknowledge-contradicted-decisions**: the contradicted rule is still in its prior words (criteria 5, contradicted rule replaced from its claims). The prior text was "A decision that changes or reverses an earlier recorded decision MUST acknowledge the change: it is written as a new record that names the earlier decision, and the earlier record is marked superseded, so no decision contradicts an earlier one unknowingly." The new text keeps that sentence nearly word for word: "A decision that changes or reverses an earlier recorded decision SHOULD be written as a new record that names the earlier decision and states why it changed, with the earlier record marked superseded, so that no decision contradicts an earlier one unknowingly." The only changes are MUST to SHOULD and the added "states why it changed". The same prior wording carries into `a-build-must-establish.md` ("no decision changes an earlier one without a new record naming it … and the earlier record marked superseded") and into the second bullet of `a-complete-review-must-establish.md`. That second bullet is left over from the prior MUST and only repeats the first bullet's SHOULD line. Fix: write the rule afresh from the routing's claims. What the claims support that the other supersession rules do not already require is `gcp-include-previous-decision` (an adjusted decision includes the previous decision and why it changed) and `azure-stored-openly` (an unrecorded change contradicts an earlier decision unknowingly). Write it from those at SHOULD, in new words. Rewrite its build line to match, and delete the extra review-bar bullet.
- R1.2: `rules.md`, the supersession rules overlap and are not merged (criteria 5, merge; overlapping-rules-merge-at-lower-strength). Three rules require the same practice: **acknowledge-contradicted-decisions**, **supersede-never-edit-accepted-records** and **supersession-links-both-ways**. Each instance:
    - (a) "a changed decision is a new record, not an edit". acknowledge says "SHOULD be written as a new record"; supersede-never-edit says "a changed decision is proposed as a new record that, once accepted, supersedes the old one".
    - (b) "the old record is marked superseded and points to its replacement". acknowledge says "with the earlier record marked superseded"; supersede-never-edit says "whose status alone is updated to point to it"; supersession-links-both-ways says "the superseded record's status SHOULD link to the record that replaces it".
    - (c) "the new record names the old one". acknowledge says "a new record that names the earlier decision"; supersession-links-both-ways says "the new record SHOULD name the one it supersedes".
    All three are SHOULD, so a merge changes no strength, but the practice is stated two or three times and is checked twice in `a-build-must-establish.md`. Fix: give each practice exactly one rule.
    - Keep (a) only in supersede-never-edit-accepted-records, and drop its "whose status alone is updated to point to it" clause.
    - Keep (b) and (c) only in supersession-links-both-ways.
    - Narrow acknowledge-contradicted-decisions to what remains: the new record says why the decision changed, as in the finding above. Alternatively, merge it into one of the other two and list the merged-away name in `renames.json`.
    Update the three build lines and the intro sentence that restates them.
- R1.3: `rules.md`, rule names that promise what the rule does not require (overpromising-name-renamed-with-alias; gf-named-rules). Each instance:
    - **capture-rationale-alternatives-and-decider** now requires only the reason for the decision. Alternatives are in alternatives-are-recorded and the decider is in decision-has-rationale-and-decider.
    - **decision-has-rationale-and-decider** now requires only naming who decided. The rationale is in capture-rationale-alternatives-and-decider.
      These two names both say "rationale … and decider" while each requires a different half. A reader cannot tell them apart by name, and they look like an unmerged overlap.
    - **decisions-findable-and-linked** requires only open storage with a history. Linking is decision-links-to-its-work.
    Fix: rename each to what it requires, for example `record-states-rationale`, `record-names-decider` and `decision-log-stored-openly-with-history`. Record each as `"old-name": "new-name"` in `renames.json`, which does not exist yet, and rename the matching lines in `a-build-must-establish.md` and `a-complete-review-must-establish.md`.
- R1.4: Informative parts and references carry old-text content that this topic's research does not hold (source fidelity: write from research.md and research.json alone; old-text-is-input-not-evidence). Fix: delete each statement, or reword it to what a cited claim says. Remove the references that no claim or research source uses from `references.md` and from `meta.references` in `artifact.json`. Each instance:
    - `rationale.md`, paragraph 1: "a later team either accepts a decision blindly or reverses it blindly" and "Writing the record also clarifies a group's thinking". No claim holds either.
    - `rationale.md`, paragraph 1: "the GDS Way" is listed among the sources that keep the earlier decision visible. The GDS Way is not a source of this research.
    - `rationale.md`, paragraph 2: "the GDS Way allows a clarification to update a record during implementation", "Henderson's teams find amending records works better for them" and "MADR marks its decision-makers field optional". The research has no GDS Way or Henderson source, and `madr-decision-makers-field` says nothing about the field being optional.
    - `rationale.md`, paragraph 3 contradicts paragraph 2. It says "A clarification does not edit an accepted record in place: every vendor source supersedes instead" after paragraph 2 said a clarification may update a record. It also says "A superseded record is kept and is not ever deleted", an absolute that **keep-superseded-records-in-log** states only at SHOULD.
    - `rationale.md`, paragraph 3: "The questions an earlier version left open for the owner are settled by the research". The research settles no earlier owner questions; it has `open_questions: []` and no record of the old ones.
    - `rationale.md`, paragraph 4: "One mining study of GitHub repositories found adoption of decision records low but growing" (no such source in the research) and "the Kanban Guide defines none either" (research.json `limitations` says the Kanban Guide was not read).
    - `writing-a-decision-record.md`:
      - step 1, "Spotify's teams reach such decisions through RFCs or engineering meetings": no claim holds it.
      - step 2, "MADR adds … optional decision-makers, consulted and informed metadata": consulted, informed and optional are not in the research.
      - step 6, "across repositories" (GitHub), "Jira's link types are configurable and none of its defaults expresses supersession" and "Linear relates issues as related, blocking or blocked": the research holds none of these, and its `limitations` says Linear's documentation was not read.
      - closing paragraph, "log4brains … searchable static site with a timeline": this rests on `log4brains-searchable`, which the second check refuted because its quote holds neither search nor a timeline.
      - closing paragraph, "uses MADR by default and needs no sequential file numbers": no claim holds it.
    - `references.md` and `artifact.json` `meta.references` list six sources that appear in no claim citation and no research source:
      - The GDS Way (`https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html`)
      - The Design Practice Repository Y-statement template (`https://github.com/socadk/design-practice-repository/...`)
      - The Thoughtworks Technology Radar (`https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records`)
      - Joel Parker Henderson's README (`https://raw.githubusercontent.com/joelparkerhenderson/...`)
      - RFC 7322 (`https://www.rfc-editor.org/rfc/rfc7322.txt`)
      - Atlassian's DACI decision template (`https://www.atlassian.com/software/confluence/templates/decision`)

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/review.md:
- `# Review: decision-records`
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
