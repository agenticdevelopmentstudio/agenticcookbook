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
