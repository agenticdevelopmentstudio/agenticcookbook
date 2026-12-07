# Write brief: issue-tracking

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/issue-tracking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/issue-tracking/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

## From task-breakdown's review

R1.2 (task-breakdown review round 1; ruled `routed` in round 2, after issue-tracking's review round 2 passed):

- Sibling `issue-tracking` (routed there, criteria 7): its rule **every-issue-has-one-owner** ("Each issue SHOULD be assigned to exactly one person at all times until it is closed", claim `issue-has-one-owner`, a Spolsky quote about bugs) contradicts this guideline's **defer-assignment-until-work-starts** and its how-to step 6 ("A task still waiting in the backlog has no assignee yet") for any task tracked as an issue, as this guideline's own GitHub sub-issue and Linear examples are; task-breakdown's research contradicted the very practice of assigning every todo up front. Cookbook-compliance `must-not-contradict-applicable-guidelines` / `must-satisfy-all-applicable-guidelines-together`. Fix (in issue-tracking): narrow **every-issue-has-one-owner** to what its claim supports, a defect or bug report, or carve out a backlog task not yet started, linking to [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a); task-breakdown's text needs no change for this one.

## Lossless entries failed before round 1

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "**every-issue-has-one-owner**: Each issue SHOULD be assigned to exactly one owner once it is triaged, and stay owned by one person until it is closed. (claim: issue-has-one-owner)" (moved to ['every-issue-has-one-owner', 'triaging-a-new-issue', 'a-build-must-establish']): ['every-issue-has-one-owner', 'triaging-a-new-issue', 'a-build-must-establish'] holds 79% of its content words; at least 80% needed

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `rules.md` (with `slots.md`, `a-build-must-establish.md`, `triaging-a-new-issue.md`): two rules leave a value to the team without declaring it as a slot. This breaks guideline-formatting `declare-values-left-to-implementer`: each value a guideline leaves to the team is declared in `## Slots` and named by the rule that uses it. It also breaks the routing's own pattern, where a practice whose value no source shares becomes a slot. Both instances:
    1. **close-unanswered-info-requests** ("did not answer within a wait the project sets"). research.md says the waits differ by source: none stated, 20 days, three months.
    2. **escalate-unresolved-after-time-limit** ("still open past an agreed point, such as the end of the release cycle or a time limit set by its priority"). The claims give only source-specific points: Mozilla's end of release cycle, GitLab's SLO and Linear's priority SLAs.
    Fix: declare two slots in `slots.md`, one item each, each saying what the value is and the values it takes. Suggested names are `info-request-wait` (a duration) and `severe-issue-review-point` (a point such as a release-cycle end, or a duration from filing). Make each rule require the team's `<slot>` in place of the open wording. Update the matching build-bar lines, how-to step 7 ("the project's wait") and the review-bar and reviewer bullets that mention "the agreed point".
- R1.2: `rules.md`: two rule names claim a wider scope than their text and claims. The name is what the build-bar line, the reviewer and other guidelines see first.
    1. **every-issue-has-one-owner** now says "Each defect SHOULD be assigned to exactly one person". It was narrowed to defects for task-breakdown's R1.2. Its name still says every issue, which is the very scope task-breakdown's **defer-assignment-until-work-starts** contradicts. Its build-bar line reads "`every-issue-has-one-owner`: every defect stays owned…".
    2. **communicate-resolution-to-stakeholders** says "the person who raised it MAY be told". research.md states that "the sources speak of the reporter, not of wider stakeholders" (`tell-reporter-the-outcome`, `only-opener-closes`).
    Fix: rename them to match their text, for example **every-defect-has-one-owner** and **tell-reporter-the-resolution**. Add each `"old-name": "new-name"` entry to `renames.json` and rename the build-bar lines to match.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none
