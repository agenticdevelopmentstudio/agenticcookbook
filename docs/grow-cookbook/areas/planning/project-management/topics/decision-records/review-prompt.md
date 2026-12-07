You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/decision-records`.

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
- L2.1: Lossless failure: "`acknowledge-contradicted-decisions`: no decision changes an earlier one without a new record naming it and the earlier record marked superseded." (moved to ['what-a-reviewer-looks-for']): the matched clause drops its negation; the number(s) 1; the word(s) 'without' (in 'that a record adjusting an earlier decision includes the previous decision and why it changed')
- L2.2: Lossless failure: "The MUST rule is kept, with no exception: `acknowledge-contradicted-decisions`: every decision that changes or reverses an earlier one is a new record that names it, and the earlier record is marked superseded." (moved to ['rationale', 'what-a-reviewer-looks-for', 'writing-a-decision-record']): judged fail by independent judge (opus): The MUST level and 'with no exception' are lost: the rule is now SHOULD and the guideline says it has no MUST rule. The practice itself is carried at SHOULD by rules acknowledge-contradicted-decisions, supersede-never-edit-accepted-records and supersession-links-both-ways and by a-complete-review-must-establish; no part keeps it at MUST.
- L2.3: Lossless failure: "Without a recorded motivation, a later team either accepts a decision blindly or reverses it blindly, and a decision that is never recorded is likely to be forgotten, debated again or contradicted without anyone knowing." (moved to ['rationale']): 'rationale' holds 68% of its content words; at least 80% needed
- L2.4: Lossless failure: "Writing the record also clarifies a group's thinking, and brevity matters most." (moved to ['rationale']): 'rationale' holds 50% of its content words; at least 80% needed
- L2.5: Lossless failure: "That is why the minimum is context, decision and consequences, why the rationale and the losing options go in, and why the one firm rule is that a changed decision acknowledges the one it changes." (moved to ['rationale', 'intro']): judged fail by independent judge (opus): Rationale keeps the minimum, the rationale and losing options, and the acknowledgement, but drops 'the one firm rule': it now calls the acknowledgement a recommendation. Rule acknowledge-contradicted-decisions carries it only at SHOULD; no part keeps it as a firm rule.
- L2.6: Lossless failure: "The acknowledgement is the strongest consensus in the research: AWS, Microsoft, Google Cloud, Nygard, Fowler, the GDS Way and PEP 1 all keep the earlier decision visible." (moved to ['rationale']): the matched clause drops the number(s) 1 (in 'Keeping the earlier decision visible is the strongest consensus in the research')
- L2.7: Lossless failure: "Nygard's original record and the GOV.UK template have no alternatives section, and MADR marks its decision-makers field optional, so the research supports naming the decider and recording alternatives as recommendations." (moved to ['rationale', 'record-names-decider', 'what-a-reviewer-looks-for']): the matched clause drops its negation (in 'and the UK government template lists its fields without an alternatives section')
- L2.8: Lossless failure: "Immutability is a recommendation too: the GDS Way allows a clarification to update a record during implementation, and Henderson's teams find amending records works better for them, while Microsoft, AWS and Fowler keep accepted records unchanged." (moved to ['rationale']): 'rationale' holds 59% of its content words; at least 80% needed
- L2.9: Lossless failure: "One mining study of GitHub repositories found adoption of decision records low but growing, which is context, not support." (moved to ['rationale']): 'rationale' holds 43% of its content words; at least 80% needed
- L2.10: Lossless failure: "The Scrum and Kanban Guides define no decision record, and the primary texts of PMBOK, ISO 21502, PRINCE2, SAFe and LeSS were not reachable." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps that the Scrum Guide defines no decision record and that PMBOK, ISO 21502, PRINCE2, SAFe and LeSS were not reachable, but no longer says the Kanban Guide defines no decision record: it is now 'not read or not reachable'. No rule or part carries the Kanban claim.
- L2.11: Lossless failure: "The GDS Way, *Architecture decisions*: https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html" (moved to ['references']): 'references' holds 38% of its content words; at least 80% needed
- L2.12: Lossless failure: "Design Practice Repository, *Y-statement ADR template*: https://github.com/socadk/design-practice-repository/blob/master/artifact-templates/DPR-ArchitecturalDecisionRecordYForm.md" (moved to ['references']): 'references' holds 38% of its content words; at least 80% needed
- L2.13: Lossless failure: "Thoughtworks Technology Radar, *Lightweight Architecture Decision Records*: https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records" (moved to ['references']): 'references' holds 47% of its content words; at least 80% needed
- L2.14: Lossless failure: "Joel Parker Henderson, *Architecture decision record*: https://raw.githubusercontent.com/joelparkerhenderson/architecture-decision-record/main/README.md" (moved to ['references']): 'references' holds 47% of its content words; at least 80% needed
- L2.15: Lossless failure: "RFC 7322, *RFC Style Guide*: https://www.rfc-editor.org/rfc/rfc7322.txt" (moved to ['references']): 'references' holds 38% of its content words; at least 80% needed
- L2.16: Lossless failure: "Atlassian, DACI decision template and Decisions blueprint: https://www.atlassian.com/software/confluence/templates/decision, https://confluence.atlassian.com/doc/decisions-blueprint-339739406.html" (moved to ['references']): judged fail by independent judge (opus): references keeps the Decisions blueprint URL but replaces the DACI decision template URL (atlassian.com/software/confluence/templates/decision) with the DACI play page; no rule or part carries the template URL.
- L2.17: Lossless failure: "**supersede-never-edit-accepted-records**: An accepted decision record SHOULD NOT be edited to change its decision; a changed decision is proposed as a new record that, once accepted, supersedes the old one, whose status alone is updated to point to it. (claims: accepted-records-immutable, adr-tools-supersede-command, clarifications-may-amend)" (moved to ['supersede-never-edit-accepted-records', 'intro']): judged fail by independent judge (opus): The rule keeps no edit of an accepted record and supersession by a new record, but drops that the old record's status alone is updated to point to the new one; intro does not say so either. supersession-links-both-ways carries the status pointing to the replacement, and writing-a-decision-record says log4brains changes only a record's status (informative); no rule keeps 'status alone'.
- L2.18: Lossless failure: "Above all, checks that no decision contradicts an earlier one without a new record that names it, that no accepted record was edited to change its decision, and that each superseded record's status links to its replacement." (moved to ['intro', 'rationale']): the matched clause drops the word(s) 'without' (in 'A later decision that changes an earlier one never silently contradicts it') | its negation (in 'Microsoft and Fowler supersede an accepted record rather than edit it')
- L2.19: Lossless failure: "Spotify's teams reach such decisions through RFCs or engineering meetings and write the record of the outcome." (moved to ['record-significant-decisions-only']): 'record-significant-decisions-only' holds 46% of its content words; at least 80% needed
- L2.20: Lossless failure: "MADR adds Decision Drivers, Considered Options with pros and cons, and optional decision-makers, consulted and informed metadata." (moved to ['writing-a-decision-record']): 'writing-a-decision-record' holds 71% of its content words; at least 80% needed
- L2.21: Lossless failure: "On GitHub a pull request links to its issues by a keyword in its description or a commit message, across repositories." (moved to ['writing-a-decision-record']): judged fail by independent judge (opus): writing-a-decision-record keeps that a pull request links to its issues by a keyword in its description or a commit message, but drops 'across repositories'; no rule or part carries it.
- L2.22: Lossless failure: "Jira's link types are configurable and none of its defaults expresses supersession; Linear relates issues as related, blocking or blocked." (moved to ['writing-a-decision-record']): 'writing-a-decision-record' holds 40% of its content words; at least 80% needed
- L2.23: Lossless failure: "Tools that keep a log: adr-tools creates numbered records in the repository; log4brains publishes repository records as a searchable static site with a timeline, uses MADR by default and needs no sequential file numbers; Confluence's Decisions blueprint indexes a space's decisions as a decision log." (moved to ['writing-a-decision-record', 'rationale']): judged fail by independent judge (opus): writing-a-decision-record keeps adr-tools, log4brains publishing a static website and Confluence's blueprint, but loses that log4brains' site is searchable with a timeline, uses MADR by default and needs no sequential file numbers; rationale says only that the research fixes no numbering scheme. No rule or part carries the rest.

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
