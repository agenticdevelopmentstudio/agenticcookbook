# Write brief: issue-tracking

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- one-tracker-everyone-uses: supported (claims: bug-database-everyone-uses, avoid-extra-fields, prince2-issue-register)
- issue-covers-more-than-defects: supported (claims: prince2-issue-broad, issue-tracks-more-than-bugs)
- issue-records-minimum-fields: supported (claims: prince2-issue-register, spolsky-three-things, issue-has-one-owner, tracker-status-workflows)
- defect-has-severity-every-issue-has-status: supported (claims: triage-sets-severity-on-every-defect, task-may-have-no-severity, tracker-status-workflows)
- issue-has-severity-and-status: contradicted (claims: task-may-have-no-severity, triage-sets-severity-on-every-defect, tracker-status-workflows, issue-has-severity-and-status-prior)
- keep-priority-scale-small: supported (claims: linear-priority-five-levels, avoid-extra-fields, jira-priority-conflates-severity)
- link-issues-to-findings: supported (claims: references-between-records, regressions-marked-explicitly)
- identify-assess-severity-and-triage: supported (claims: triage-identifies-categorizes-prioritizes, severity-describes-impact, triage-sets-severity-on-every-defect)
- triage-has-a-named-owner: supported (claims: triage-has-named-owner)
- triage-new-issues-promptly: slot (claims: triage-within-time-bound, untriaged-is-visible, triage-new-issues-promptly-prior)
- every-issue-has-one-owner: supported (claims: issue-has-one-owner)
- severity-kept-apart-from-priority: supported (claims: severity-separate-from-priority, severity-describes-impact, jira-priority-conflates-severity)
- define-issue-severity-levels: slot (claims: severity-levels-defined, prince2-severity-scale, issue-severity-apart-from-incident-severity, define-issue-severity-levels-prior)
- severity-set-by-assessor-not-reporter: supported (claims: severity-set-by-assessor)
- severity-change-needs-rationale: supported (claims: severity-change-needs-rationale)
- track-resolution-status: supported (claims: tracker-status-workflows, scrum-impediments-removed, kanban-active-management, review-issues-regularly)
- flag-stale-issues: slot (claims: stale-issues-flagged, stale-auto-close, flag-stale-issues-prior)
- escalate-critical-issues: supported (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, transparent-with-significant-issues)
- critical-issue-owned-or-escalated: slot (claims: escalate-critical-full-attention, linear-sla-by-priority, severity-sets-resolution-target, critical-issue-owned-or-escalated-prior)
- escalation-path-documented: supported (claims: escalation-procedure-documented, prince2-severity-to-role)
- escalate-unresolved-after-time-limit: supported (claims: open-severe-issues-reviewed-past-limit, linear-sla-by-priority, prince2-manage-by-exception)
- resolved-issue-references-resolution: supported (claims: jira-resolution-field-unresolved, prince2-issue-register, prince2-decision-rationale-recorded)
- record-resolution-reason: supported (claims: resolution-reason-from-fixed-set, itil-known-error)
- link-fix-change-to-issue: supported (claims: link-fix-to-issue)
- verify-resolution-before-close: supported (claims: verify-resolution, only-opener-closes)
- communicate-resolution-to-stakeholders: supported (claims: tell-reporter-the-outcome, only-opener-closes)
- close-duplicates-linking-canonical: supported (claims: close-duplicates-link-canonical, tracker-duplicate-closes-to-original)
- close-unplanned-work-definitively: supported (claims: close-as-not-planned, close-unwanted-honestly)
- keep-closed-issues-as-history: supported (claims: closed-issues-kept-searchable, lessons-from-resolved-issues)
- mark-regressions-explicitly: new (claims: regressions-marked-explicitly)
- assign-higher-severity-when-unsure: new (claims: higher-severity-when-unsure)
- severity-informs-priority: new (claims: severity-informs-priority)
- escalation-level-set-by-severity: new (claims: prince2-severity-to-role, critical-notifies-beyond-assignee, prince2-manage-by-exception)
- close-unanswered-info-requests: new (claims: close-unanswered-info-requests, spolsky-three-things)

Second-check corrections, refuted (criteria 3 applies to these claims):
- severity-sets-resolution-target: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST
- higher-severity-when-unsure: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **issue-has-severity-and-status** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Severity is required of defects only: tasks and enhancements may carry no severity at all. (Mozilla (Firefox Source Docs); claim `task-may-have-no-severity`)
  - from: Triage sets a severity on every defect, so that no critical defect is missed. (Mozilla (Firefox Source Docs); GitLab Inc.; claim `triage-sets-severity-on-every-defect`)
  - from: Trackers move each issue through a defined set of statuses from backlog to a closed state. (GitHub Docs; Linear; Google (Google Issue Tracker); claim `tracker-status-workflows`)

## Leave out

none

## Slots

- **triage-new-issues-promptly** (slot `triage-time-limit`): declare `triage-time-limit` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Mozilla assesses new bugs daily and expects every new bug to be triaged, or under active investigation, within one week of filing. (Mozilla (Firefox Source Docs); claim `triage-within-time-bound`)
  - from: An issue awaiting triage is visibly marked as such, by a label or by an unset default value that triagers look for. (Kubernetes project; Mozilla (MozillaWiki); claim `untriaged-is-visible`)
  - the old value, which returns as the team's setting: "**triage-new-issues-promptly**: A new issue SHOULD be triaged within a stated time, Mozilla's being one week, and until then be visibly marked or held apart as awaiting triage. (claims: triage-within-time-bound, untriaged-is-visible)"
- **define-issue-severity-levels** (slot `issue-severity-scale`): declare `issue-severity-scale` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Projects define a small severity scale of about four levels, each described by user impact, data loss and whether a workaround exists; the levels and their wording differ by project. (Mozilla (MozillaWiki); GitLab Inc.; claim `severity-levels-defined`)
  - from: PRINCE2 leaves the severity scale to each project's issue management approach, giving a 1 to 5 scale or minor to critical as examples. (prince2.wiki; claim `prince2-severity-scale`)
  - from: Issue severity is defined separately from production-incident severity. (GitLab Inc.; claim `issue-severity-apart-from-incident-severity`)
  - the old value, which returns as the team's setting: "**define-issue-severity-levels**: A project SHOULD define a small severity scale whose levels are described by user impact, data loss and whether a workaround exists, judged by impact alone, so that being a regression neither raises nor lowers an issue's level. (claims: severity-levels-defined, regression-not-severity)"
- **flag-stale-issues** (slot `stale-issue-age`): declare `stale-issue-age` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Issues without activity for a set time are flagged as stale or stalled, and closed if nothing changes; the time differs by project. (Kubernetes project; Mozilla (Firefox Source Docs); claim `stale-issues-flagged`)
  - from: Trackers and their bots close issues that see no activity for a set period. (Linear; Kubernetes project; claim `stale-auto-close`)
  - the old value, which returns as the team's setting: "**flag-stale-issues**: An issue that goes a set time without activity MAY be flagged as stale, as Kubernetes does after 90 days, so that it does not age unnoticed. (claims: stale-issues-flagged, kanban-active-management)"
- **critical-issue-owned-or-escalated** (slot `critical-issue-assignment-time`): declare `critical-issue-assignment-time` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The most severe issues get the immediate attention of everyone who can help and are assigned quickly. (Mozilla (Firefox Source Docs); Kubernetes project; claim `escalate-critical-full-attention`)
  - from: Linear attaches a time limit to an issue by its priority (24 hours for urgent, a week for high) and notifies subscribers before and when it is breached. (Linear; claim `linear-sla-by-priority`)
  - from: GitLab ties each severity to a completion target (its severity 1 bugs within the current release, its infrastructure severity 1 within a week); the targets are its own. (GitLab Inc.; claim `severity-sets-resolution-target`)
  - the old value, which returns as the team's setting: "**critical-issue-owned-or-escalated**: A critical issue SHOULD be assigned to one owner within a short, stated time (Mozilla assigns S1 bugs within two business days) or else be escalated, so that it is never left without an owner. (claims: escalate-critical-full-attention, critical-notifies-beyond-assignee, issue-has-one-owner)"

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `what-a-reviewer-looks-for.md` line 4 and `triaging-a-new-issue.md` step 4 still carry the earlier text of `define-issue-severity-levels`, which the research left without a source (research.md: "No source says a regression's severity is neither raised nor lowered by its being a regression"; the rationale says the same). Instances: (1) the review focus flags "levels judged by something other than impact, such as being a regression"; (2) the how-to assesses severity "whoever filed it and whether or not it is a regression". Both put back the unsupported "regression does not change severity" requirement in parts a reviewer and a builder act on. Fix: in the review focus, end the item at "levels judged by something other than impact" (the unmarked regression is already flagged in the next item); in step 4, drop "and whether or not it is a regression" (the step already marks the regression in its own field, which is what `mark-regressions-explicitly` asks).
- R1.2: `closing-an-issue.md` contradicts the rules it shows how to keep. Instances: (1) step 1 confirms the fix "by the reporter, a named verifier or a test", but `verify-resolution-before-close` names only the reporter or a named verifier (claims `verify-resolution`, `only-opener-closes`), and the rationale says this research does not support a test; (2) step 4 tells "its stakeholders" how the issue was resolved, but `communicate-resolution-to-stakeholders` names the reporter, and the rationale says the sources speak of the reporter, not wider stakeholders. Fix: step 1 "Confirm the fix, by the reporter or a named verifier."; step 4 "Tell its reporter how it was resolved, where the project does so."
- R1.3: The review parts are stricter than `escalate-unresolved-after-time-limit`, which lets an issue past the agreed point be escalated for review *or* have its staying open justified (claim `open-severe-issues-reviewed-past-limit`; the build bar line says "escalated for review or justified"). Instances: (1) `a-complete-review-must-establish.md` line 6, "every issue unresolved past the agreed time was escalated by it"; (2) `what-a-reviewer-looks-for.md` line 9, "an issue unresolved past the agreed time and not escalated". A reviewer would fail a justified open issue the rule allows. Fix: "…was escalated for review or its staying open justified" and "…neither escalated nor justified".
- R1.4: `rationale.md`, last paragraph: "so `defect-has-severity-every-issue-has-status`, a MUST, is merged into `defect-has-severity-every-issue-has-status` at SHOULD" names the survivor as its own merged-away rule. The contradicted MUST rule was `issue-has-severity-and-status` (renames.json maps it to the survivor). Fix: "so `issue-has-severity-and-status`, a MUST, is replaced by `defect-has-severity-every-issue-has-status` at SHOULD".
- R1.5: `link-issues-to-findings` keeps the team's term in its name. research.md asks that the rewritten rule "name the records that raised the issue in general, without a team's words", and `rationale.md` says the rule "no longer uses that term", but the rule name (in `rules.md` and the build-bar line) still says "findings", so the rationale's statement is false of the text. Fix: rename the rule to a general name such as `link-issues-to-related-records` in `rules.md` and `a-build-must-establish.md`, add `"link-issues-to-findings": "link-issues-to-related-records"` to renames.json (and `rule_aliases` as cookr keeps them), and keep the rationale's sentence true of the new name.
- R1.6: The informative parts state facts the research does not hold, with nothing marking them as the earlier research's. Instances: (1) `examples.md`, "Atlassian uses three levels, Critical, Major and Minor"; (2) `rationale.md` paragraph 2, "Mozilla's four levels and Atlassian's three" (no Atlassian severity scale in research.json); (3) `rationale.md` paragraph 1, "Mozilla, Linear and Chromium all give it an explicit owner" (claim `triage-has-named-owner` is Mozilla and Linear; Chromium is in no claim); (4) `rationale.md` paragraph 2, "GitHub ships neither by default (teams add them as labels or a project field), and Linear has a fixed five-level priority and no severity" (research holds Jira's priority-only scheme and Linear's five priority levels, nothing on GitHub or Linear lacking severity); (5) `rationale.md` paragraph 4, "Jira, GitHub, Google Issue Tracker and FogBugz all record why an issue closed" (claim `resolution-reason-from-fixed-set` is Jira, GitHub and Google; FogBugz is in no claim). Fix: drop each unsupported item or restate it from the claims (for (3) "Mozilla and Linear", for (5) "Jira, GitHub and Google Issue Tracker"), or mark it explicitly as what the earlier research found.

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: `rules.md`, `every-issue-has-one-owner`, and its line in `a-build-must-establish.md`: this round narrowed the rule to issues that have been triaged. Instances: (1) the rule now says "assigned to exactly one owner once it is triaged" and cites `triage-has-named-owner`; (2) the build bar now says "every triaged issue has exactly one owner until it closes". The cited claim `issue-has-one-owner` says the opposite: "every bug needs to be assigned to exactly one person at all times, until it is closed". `triage-has-named-owner` is about who triages, not about an issue's owner, so it does not support the narrowing. `rationale.md` paragraph 5 still names "assigned the one owner once the issue is triaged" as the earlier text that Spolsky's "at all times" replaced, so the change puts back the prior wording and makes the rationale false of the rule. It also disagrees with the review parts ("An issue with no owner…"). Fix: restore "Each issue SHOULD be assigned to exactly one owner, and stay owned by one person at all times until it is closed (claim: issue-has-one-owner)", and in the build bar "every issue has exactly one owner until it closes".

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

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

## Round 4 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R4.1: R4.1: `rationale.md`, the quoted earlier text that this round added. It says it quotes the earlier text "word for word", but the rename pass that applied `renames.json` rewrote the old rule names inside those quotes. The quotes now name rules that did not exist in the earlier text. The guideline differs from `draft.md` at these points. Every instance:
    - (1) In the earlier build bar, "`defect-has-severity-every-issue-has-status`: every issue has a severity and a status." The draft has `issue-has-severity-and-status`.
    - (2) In the earlier build bar, "`link-issues-to-related-records`: an issue raised by a specialist finding links to that finding." The draft has `link-issues-to-findings`.
    - (3) In the earlier introduction, "The rule `link-issues-to-related-records`, kept as the owner's text, uses its own term". The draft has `link-issues-to-findings`.
    Two more instances of the same class sit in the paragraph before the quotes, which this round did not change:
    - (4) "kept then as the owner's text under the name `link-issues-to-related-records`". This is L3.15.
    - (5) "so `defect-has-severity-every-issue-has-status`, a MUST, is replaced by `defect-has-severity-every-issue-has-status` at SHOULD". This says a rule replaces itself.
    Fix: write old rule names so the rename pass leaves them alone. The bold `**link-issues-to-findings**:` form survived where the backticked form did not, or the name can be plain text. Then check the converted folder against the draft, not only the draft.
- R4.2: R4.2: `rationale.md`, the quoted earlier rules that this round added. They reproduce superseded rules in the named-rule form of a `rules` part. Each is a bold `**name**:` with an RFC 2119 keyword (SHOULD or MAY) and a claim citation. Inside the guideline, they cite claims that are not in research.json, and one cites a `-prior` claim. Criteria 2 says every cited claim exists, and criteria 5 says no rule may cite a `-prior` claim. Several also reuse a live rule's name with text that contradicts the live rule. Every instance:
    - `**one-tracker-everyone-uses**`, which cites `pmbok-issue-log`, not in research.json.
    - `**issue-records-minimum-fields**`, which cites `issue-log-minimum-fields`, not in research.json.
    - `**every-issue-has-one-owner**`.
    - `**severity-set-by-assessor-not-reporter**`, which cites `priority-inflation`, not in research.json.
    - `**escalate-unresolved-after-time-limit**`, which cites `escalate-unresolved-after-time`, not in research.json.
    - `**verify-resolution-before-close**`.
    - `**communicate-resolution-to-stakeholders**`, which cites `communicate-resolution`, not in research.json.
    - `**link-issues-to-findings**`, which cites `link-issues-to-findings-prior`.
    The unbolded quotes of `identify-assess-severity-and-triage`, `escalate-critical-issues`, `close-duplicates-linking-canonical` and `close-unplanned-work-definitively` also carry SHOULD in an informative part, under live rule names.
    The archive enters every compiled skill's reference files. `cookr lint` flags it as an archive of earlier rules, bars and steps (`document-the-process-not-a-conclusion`).
    Fix: drop the verbatim archive. Settle each lost sentence through disputes.md, as the brief's lossless section directs. If any history stays in `rationale.md`, paraphrase it without the `**name**:` form, without keywords and without claim citations.
- R4.3: R4.3: `rationale.md`. The added sentence "this research found no source for GitHub shipping neither field, for Linear having no severity" contradicts the earlier sentence of the same part, "GitHub, Jira and Linear ship no severity field". That earlier sentence is presented as this research's finding, in the paragraph on the contradicted rule. research.md and research.json support only Jira's having no severity field (claim `jira-priority-conflates-severity`). No claim covers GitHub or Linear.
    Fix: make the earlier sentence say that Jira's default scheme ships no severity field (claim `jira-priority-conflates-severity`), and drop GitHub and Linear from it.
- R4.4: R4.4: `rationale.md`, the text this round added. It refers to the review process, which a reader of the guideline cannot follow. Every instance:
    - "as the round 2 review found";
    - "This research and its routing replaced them";
    - "the routing settled the two rules and the open questions, as said above".
    Fix: name the claim alone, for example "claim `issue-has-one-owner` replaced it with one owner at all times until the issue is closed". Drop the references to reviews and routing.
