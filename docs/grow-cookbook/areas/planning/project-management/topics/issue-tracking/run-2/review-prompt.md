You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/review-2.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/review-3.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/diff-4.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/issue-tracking`.

This is round 4 of at most 4: a scoped re-review, not a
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
- L3.1: Lossless failure: "`issue-records-minimum-fields`: every issue record carries its identifier, description, impact, owner, status and next steps or target date, and every defect gives steps to reproduce, expected and actual results." (moved to ['a-build-must-establish']): judged fail by independent judge (opus): The build bar drops the impact summary and the target date (next steps survive only as decisions and actions). Impact is carried only as a defect's severity by defect-has-severity-every-issue-has-status and define-issue-severity-levels; the target date appears only in the informative examples record; no rule carries either for every issue.
- L3.2: Lossless failure: "`issue-has-severity-and-status`: every issue has a severity and a status." (moved to ['defect-has-severity-every-issue-has-status']): judged fail by independent judge (opus): Severity on every issue is lost, and the MUST becomes a SHOULD: defect-has-severity-every-issue-has-status requires severity only of defects and lets tasks and enhancements carry none. No other rule or part requires severity on every issue; rationale only records the replacement.
- L3.3: Lossless failure: "`link-issues-to-findings`: an issue raised by a specialist finding links to that finding." (moved to ['rationale']): judged fail by independent judge (opus): Rationale only records the old rule's history and states no requirement. The link from an issue to the finding that raised it is carried by link-issues-to-related-records (rule) and its lines in a-build-must-establish and a-complete-review-must-establish.
- L3.4: Lossless failure: "`identify-assess-severity-and-triage`: every new issue is categorized, assessed for severity by impact, prioritized and decided on." (moved to ['identify-assess-severity-and-triage']): judged fail by independent judge (opus): The target rule assesses severity only when the issue is a defect, losing severity for every new issue, and replaces deciding on the issue with organizing it to be actioned. Parts of the decision are carried by every-issue-has-one-owner (by whom), close-unplanned-work-definitively (whether) and severity-informs-priority (when); no rule or part requires severity for non-defect issues.
- L3.5: Lossless failure: "`define-issue-severity-levels`: the project's severity scale is defined, small, and leveled by impact alone." (moved to ['rationale']): judged fail by independent judge (opus): Rationale only records the old wording as history; 'small' and 'impact alone' are no longer required. define-issue-severity-levels (rule and build-bar line) carries a defined scale with levels described by impact and what-a-reviewer-looks-for flags levels judged by something other than impact; no rule or part requires the severity scale to be small.
- L3.6: Lossless failure: "`escalate-critical-issues`: every critical issue gets immediate attention and a notice beyond the triage queue." (moved to ['a-build-must-establish']): judged fail by independent judge (opus): The notice beyond the triage queue becomes a notice beyond the assignee, a narrower reach (a triager satisfies it). The escalate-critical-issues rule (Mozilla Release Management example, not hidden from those steering the project) and escalation-level-set-by-severity (a critical issue goes to release management, managers or the project board) carry parts of the wider notice.
- L3.7: Lossless failure: "`critical-issue-owned-or-escalated`: every critical issue is owned within the stated time or escalated." (moved to ['intro']): judged fail by independent judge (opus): The intro does not say a critical issue is owned within the stated time or escalated. That is carried by critical-issue-owned-or-escalated (rule and its a-build-must-establish line), a-complete-review-must-establish, triaging-a-new-issue step 5 and what-a-reviewer-looks-for.
- L3.8: Lossless failure: "`escalate-unresolved-after-time-limit`: every issue unresolved past the agreed time is escalated by the agreed procedure." (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): The review bar lets an issue past the agreed time be justified instead of escalated, and drops 'by the agreed procedure'. escalate-unresolved-after-time-limit (rule and build-bar line) carries escalation with the same justify alternative, escalation-path-documented and escalation-level-set-by-severity carry the procedure; none requires escalation without the alternative.
- L3.9: Lossless failure: "`verify-resolution-before-close`: every fix is confirmed by the reporter, a named verifier or a test before its issue closes." (moved to ['verify-resolution-before-close']): judged fail by independent judge (opus): The target drops a test as an accepted way to confirm a fix, changing the scope of the old choice. Rationale records the drop only as earlier text; no rule or part names a test.
- L3.10: Lossless failure: "`communicate-resolution-to-stakeholders`: where the project tells stakeholders, each resolution is communicated to them." (moved to ['a-build-must-establish']): judged fail by independent judge (opus): Communication to stakeholders is narrowed to the reporter. communicate-resolution-to-stakeholders (rule and build-bar line), close-duplicates-linking-canonical and closing-an-issue carry telling the reporter only; no rule or part carries wider stakeholders.
- L3.11: Lossless failure: "Every critical issue reviewed got immediate attention and a notice beyond the triage queue, and was owned within the stated time or escalated." (moved to ['a-complete-review-must-establish', 'rationale']): judged fail by independent judge (opus): The review bar's notice beyond the triage queue becomes a notice beyond the assignee, a narrower reach; rationale only records the change. The escalate-critical-issues rule (Mozilla Release Management example, not hidden from those steering) and escalation-level-set-by-severity carry parts of the wider notice; owned-or-escalated is kept.
- L3.12: Lossless failure: "The escalation process is written down, and every issue unresolved past the agreed time was escalated by it." (moved to ['a-complete-review-must-establish']): judged fail by independent judge (opus): The review bar accepts a justified staying-open in place of escalation, weakening it. escalate-unresolved-after-time-limit carries the same alternative and escalation-path-documented the written process; no rule or part requires escalation without the alternative.
- L3.13: Lossless failure: "Confirm the fix, by the reporter, a named verifier or a test, as the project has chosen." (moved to ['closing-an-issue']): judged fail by independent judge (opus): The how-to drops a test as a way to confirm the fix. Rationale records the drop only as earlier text; no rule or part names a test.
- L3.14: Lossless failure: "Tell its stakeholders how it was resolved, where the project does so." (moved to ['closing-an-issue']): judged fail by independent judge (opus): Telling stakeholders is narrowed to telling the reporter. communicate-resolution-to-stakeholders and close-duplicates-linking-canonical carry the reporter only; none carries wider stakeholders.
- L3.15: Lossless failure: "The rule `link-issues-to-findings`, kept as the owner's text, uses its own term: a *specialist finding* is a finding reported by a specialist reviewer, one of a team of reviewers that each check one subject, such as security or accessibility." (moved to ['rationale']): judged fail by independent judge (opus): The specialist-finding definition is kept, but rationale says the rule was kept under the name link-issues-to-related-records, misnaming link-issues-to-findings. No part names link-issues-to-findings as the rule that used the term.
- L3.16: Lossless failure: "The trackers differ: Bugzilla and Google Issue Tracker carry both fields, Jira ships only priority with descriptions that read as severity, GitHub ships neither by default (teams add them as labels or a project field), and Linear has a fixed five-level priority and no severity." (moved to ['rationale']): the matched clause drops its negation (in 'and Linear has a fixed five-level priority')
- L3.17: Lossless failure: "Mozilla's four levels and Atlassian's three share the same criteria (data loss, breadth of impact and whether a workaround exists), which is why the rules ask for a defined scale but leave the scale to the project." (moved to ['rationale', 'examples']): the matched clause drops the number(s) 3 (in "Mozilla's four levels and GitLab's four")
- L3.18: Lossless failure: "A peer-reviewed study finds that people filing issues inflate their priority, and Mozilla says severity should not be set by people filing bugs." (moved to ['rationale']): judged fail by independent judge (opus): Rationale no longer asserts that a peer-reviewed study finds filers inflate priority; it reports that as earlier text with no source found. Mozilla's statement is kept; no rule or part carries the study's finding.
- L3.19: Lossless failure: "Spolsky's rule is that only the person who opened a bug closes it; Jira and Google use a verifier and Atlassian a test, so the rules name all three and leave the choice to the project." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps the source facts but says the rules no longer name a test and no longer leave a three-way choice to the project. No rule or part carries a test as a confirmer.
- L3.20: Lossless failure: "Two rules are kept in their earlier wording for the owner to decide." (moved to ['rationale']): judged fail by independent judge (opus): Rationale now says the research settles both rules, so that they are no longer kept for the owner to decide. No part keeps them open for the owner.
- L3.21: Lossless failure: "Which severity scale to adopt, whether tasks and enhancements carry a severity, the escalation time limit and its target, who confirms a fix, and whether priority is required are open for the owner." (moved to ['rationale']): judged fail by independent judge (opus): Rationale records these questions as formerly open and closes most of them by research; no part says the owner still decides them, and only whether priority is required is left unsettled.
- L3.22: Lossless failure: "**one-tracker-everyone-uses**: Every project, whatever its size, SHOULD keep its issues in one tracker or issue log that everyone on the team uses, with filing kept light enough that people do not go around it. (claims: bug-database-everyone-uses, pmbok-issue-log)" (moved to ['one-tracker-everyone-uses', 'a-build-must-establish']): judged fail by independent judge (opus): The rule now excepts a weekend project, so 'every project, whatever its size' is narrowed. Rationale records the old scope only as earlier text; no rule or part carries it.
- L3.23: Lossless failure: "**issue-records-minimum-fields**: An issue record SHOULD carry at least a unique identifier, a description, a summary of its impact, its owner, its current status and its next steps or target date, and a defect's description SHOULD give the steps to reproduce it, what was expected and what was seen instead. (claims: issue-log-minimum-fields, spolsky-three-things)" (moved to ['issue-records-minimum-fields', 'a-complete-review-must-establish']): judged fail by independent judge (opus): The rule drops the impact summary and the target date. defect-has-severity-every-issue-has-status and define-issue-severity-levels carry impact only as a defect's severity; the informative examples record shows a target date; no rule requires either for every issue.
- L3.24: Lossless failure: "**link-issues-to-findings**: A team SHOULD do this: link issues to specialist findings when applicable (claim: link-issues-to-findings-prior)" (moved to ['rationale', 'link-fix-change-to-issue']): judged fail by independent judge (opus): Neither target carries it: rationale only records history and link-fix-change-to-issue covers fixing changes. The link is carried by link-issues-to-related-records (SHOULD link an issue to the records that raised it) and its lines in a-build-must-establish and a-complete-review-must-establish.
- L3.25: Lossless failure: "**identify-assess-severity-and-triage**: Each new issue SHOULD be triaged: identified, categorized by kind and owning area, assessed for severity by its impact, prioritized, and decided on whether, when and by whom it is worked. (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect, linear-triage-inbox)" (moved to ['identify-assess-severity-and-triage']): judged fail by independent judge (opus): Severity is now assessed only for defects, and deciding whether, when and by whom becomes organizing the issue to be actioned. every-issue-has-one-owner (by whom), close-unplanned-work-definitively (whether) and severity-informs-priority (when) carry parts; no rule or part requires severity for non-defect issues.
- L3.26: Lossless failure: "**every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner once it is triaged, and stay owned by one person until it is closed. (claim: issue-has-one-owner)" (moved to ['every-issue-has-one-owner', 'a-build-must-establish', 'triage-has-a-named-owner']): the matched clause drops the number(s) 1x (in 'Each issue SHOULD be assigned to exactly one owner')
- L3.27: Lossless failure: "**severity-set-by-assessor-not-reporter**: An issue's severity SHOULD be set by those who assess the issue, not by the person who filed it, because people filing issues inflate the priority of their own. (claim: priority-inflation)" (moved to ['severity-set-by-assessor-not-reporter', 'rationale']): judged fail by independent judge (opus): The reason, that filers inflate the priority of their own issues, is dropped; rationale reports it only as an unsourced earlier reason. No rule or part carries it.
- L3.28: Lossless failure: "**escalate-critical-issues**: An issue at the most severe level SHOULD get the immediate attention of anyone who can reasonably help, and a notice beyond the triage queue, as Mozilla notifies Release Management of its S1 and S2 bugs. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee)" (moved to ['escalate-critical-issues']): judged fail by independent judge (opus): The notice beyond the triage queue becomes a notice beyond the assignee, a narrower reach. escalate-critical-issues keeps the Mozilla Release Management example and adds not hiding it from those steering; escalation-level-set-by-severity routes a critical issue to release management, managers or the project board.
- L3.29: Lossless failure: "**escalate-unresolved-after-time-limit**: An issue that stays unresolved past an agreed time, which trackers tie to its priority, SHOULD be escalated by the agreed escalation procedure. (claim: escalate-unresolved-after-time)" (moved to ['escalate-unresolved-after-time-limit', 'a-build-must-establish', 'what-a-reviewer-looks-for']): the matched clause drops the word(s) 'after' (in 'or an issue unresolved past the agreed time and neither escalated nor justified.')
- L3.30: Lossless failure: "**verify-resolution-before-close**: A fix SHOULD be confirmed, by the reporter, a named verifier or a test, before the issue is closed. (claim: verify-resolution)" (moved to ['verify-resolution-before-close']): judged fail by independent judge (opus): The rule drops a test as an accepted way to confirm a fix. Rationale records the drop only as earlier text; no rule or part names a test.
- L3.31: Lossless failure: "**communicate-resolution-to-stakeholders**: Once an issue is resolved, its stakeholders MAY be told how it was resolved. (claim: communicate-resolution)" (moved to ['rationale', 'communicate-resolution-to-stakeholders']): judged fail by independent judge (opus): Telling stakeholders is narrowed to telling the reporter; rationale records the narrowing. close-duplicates-linking-canonical and closing-an-issue carry the reporter only; none carries wider stakeholders.
- L3.32: Lossless failure: "**close-duplicates-linking-canonical**: A duplicate issue SHOULD be closed with a link to the original issue and its reporter told, since important issues are often filed again. (claims: close-duplicates-link-canonical, duplicates-refiled)" (moved to ['close-duplicates-linking-canonical', 'rationale']): judged fail by independent judge (opus): The reason, that important issues are often filed again, is dropped; rationale reports it only as unsourced earlier text. No rule or part carries it.
- L3.33: Lossless failure: "**close-unplanned-work-definitively**: Work the team will not do SHOULD be closed as not planned, with an honest explanation, rather than left open. (claim: close-not-planned-definitively)" (moved to ['close-unplanned-work-definitively']): judged fail by independent judge (opus): The rule asks only for an explanation, dropping 'honest'. No rule or part requires the explanation to be honest (only the claim name close-unwanted-honestly).
- L3.34: Lossless failure: "An issue record missing its identifier, description, impact, owner, status or next step, or a defect report without steps to reproduce, the expected result and the actual one." (moved to ['what-a-reviewer-looks-for']): judged fail by independent judge (opus): The reviewer list no longer flags a missing impact. Only the 'defect with no severity' line of what-a-reviewer-looks-for carries impact, for defects; none for other issues.
- L3.35: Lossless failure: "No written escalation process, or an issue unresolved past the agreed time and not escalated." (moved to ['what-a-reviewer-looks-for']): judged fail by independent judge (opus): The reviewer now flags only an issue neither escalated nor justified, accepting justification in place of escalation. escalate-unresolved-after-time-limit carries the same alternative; none flags a merely justified issue.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/review.md:
- `# Review: issue-tracking`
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
