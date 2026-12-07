# Write brief: dependency-tracking

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/dependency-tracking/renames.json,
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
- identify-dependencies-during-planning: supported (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)
- map-internal-and-external-dependencies: supported (claims: internal-and-external-dependency-classes, dependency-examples-team-approval-vendor, support-functions-and-external-entities-main-delay)
- dependency-has-type-and-status: contradicted (claims: dependency-has-type-and-status-prior, document-dependency-type-source-timeline, raid-entry-owner-due-date-status, internal-and-external-dependency-classes)
- dependency-owner-agreed-on-both-sides: supported (claims: dependency-has-agreed-owner, raid-entry-owner-due-date-status, apm-common-difficulties)
- dependency-confirmed-by-other-side: supported (claims: other-side-confirms-dependency)
- dependency-has-need-by-date: supported (claims: dependency-statement-with-need-by-date, raid-entry-owner-due-date-status, apm-common-difficulties)
- need-by-date-agreed-with-source: supported (claims: agree-need-by-date-with-source)
- dependency-status-values: supported (claims: tracker-health-on-track-at-risk-off-track, raid-entry-owner-due-date-status, jira-flag-impediment, linear-blocked-by-flags, github-issue-dependencies-blocked-icon)
- track-dependency-availability-and-status: supported (claims: manage-dependencies-throughout-lifecycle, raid-entry-owner-due-date-status, tracker-health-on-track-at-risk-off-track)
- review-dependencies-at-regular-points: supported (claims: review-dependencies-regularly, kanban-guide-unblock-and-review)
- stale-status-is-a-signal: supported (claims: linear-update-reminders-and-staleness)
- include-dependencies-in-status-reports: supported (claims: communicate-dependency-changes)
- report-dependency-changes: supported (claims: communicate-dependency-changes)
- flag-at-risk-or-blocked-dependencies: supported (claims: github-issue-dependencies-blocked-icon, linear-blocked-by-flags, jira-flag-impediment, jira-plans-off-track-dependencies, azure-delivery-plans-dependency-conflicts, leopold-red-blocker-sticker-days-blocked)
- blocked-dependency-linked-to-affected-work: contradicted (claims: blocked-dependency-linked-to-affected-work-prior, github-projects-define-blockers, github-issue-dependencies-blocked-icon, linear-blocked-by-flags, azure-delivery-plans-dependency-conflicts, threats-reviewed-against-milestones)
- record-blocker-reason: supported (claims: leopold-red-blocker-sticker-days-blocked, jira-flag-impediment)
- count-days-dependency-blocked: supported (claims: leopold-red-blocker-sticker-days-blocked)
- keep-resolved-dependency-blockers: supported (claims: leopold-red-blocker-sticker-days-blocked)
- analyse-resolved-blockers: supported (claims: cluster-blockers-internal-external)
- at-risk-dependency-logged-as-risk: supported (claims: at-risk-dependency-entered-as-risk)
- at-risk-dependency-reviewed-against-milestones: supported (claims: threats-reviewed-against-milestones)
- escalate-unresolved-blocked-dependency: supported (claims: safe-art-sync-escalation-point, prince2-manage-by-exception, scrum-guide-impediments, kanban-guide-unblock-and-review)
- coordinate-directly-with-the-other-team: supported (claims: less-just-talk-and-scouts, gunnerson-plan-for-late-dependency)
- reduce-dependencies-before-tracking: supported (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)
- rescope-to-remove-difficult-dependency: supported (claims: rescope-to-remove-dependencies)
- escalate-when-forecast-to-miss-need-by-date: new (claims: prince2-manage-by-exception, azure-delivery-plans-dependency-conflicts, jira-plans-off-track-dependencies, linear-project-dependency-violated)
- test-assumed-dependency: new (claims: test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows)
- plan-for-late-dependency-delivery: new (claims: gunnerson-plan-for-late-dependency)
- dependency-type-vocabulary: slot (claims: dependency-type-taxonomies-vary, internal-and-external-dependency-classes)
- dependency-status-vocabulary: slot (claims: status-vocabularies-vary, tracker-health-on-track-at-risk-off-track)
- dependency-review-cadence: slot (claims: review-dependencies-regularly, kanban-guide-unblock-and-review, linear-update-reminders-and-staleness)
- blocked-dependency-escalation-threshold: slot (claims: prince2-tolerances-set-per-project, safe-art-sync-escalation-point)

Second-check corrections, refuted (criteria 3 applies to these claims):
- raid-entry-owner-due-date-status: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST
- internal-and-external-dependency-classes: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- azure-delivery-plans-dependency-conflicts: refuted (quote-found yes, supports-claim partly); trust 76 -> 56; a rule citing it cannot carry MUST
- jira-plans-off-track-dependencies: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- test-assumed-dependency: refuted (quote-found yes, supports-claim partly); trust 68 -> 48; a rule citing it cannot carry MUST
- gunnerson-plan-for-late-dependency: refuted (quote-found yes, supports-claim partly); trust 46 -> 26; a rule citing it cannot carry MUST
- review-dependencies-regularly: refuted (quote-found yes, supports-claim partly); trust 82 -> 62; a rule citing it cannot carry MUST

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

- **dependency-has-type-and-status** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Each dependency is documented with its type, source, specification and timeline. (Association for Project Management; claim `document-dependency-type-source-timeline`)
  - from: A RAID log tracks dependencies alongside risks, assumptions and issues, each entry with a description, an owner, a due date and a status, one example status being Blocked. (Atlassian; claim `raid-entry-owner-due-date-status`)
  - from: Delivery dependencies are classified by whether they are under the team's control: internal ones inside the project and external ones beyond it, such as another project's product or a decision from above, with some guidance adding an intermediate class between projects of one organisation. (Association for Project Management; IEEE Computer Society; University of Essex; claim `internal-and-external-dependency-classes`)
- **blocked-dependency-linked-to-affected-work** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitHub's own project guidance recommends clearly defining which issues are blocked by, or blocking, other issues. (GitHub Docs; claim `github-projects-define-blockers`)
  - from: GitHub Issues records blocked-by and blocking links between issues and marks blocked issues with a Blocked icon on project boards and the Issues page. (GitHub Docs; claim `github-issue-dependencies-blocked-icon`)
  - from: Linear marks issues as blocked by or blocking other issues, shows them with an orange or red flag, and moves the relation under Related once the blocker is resolved. (Linear Docs; claim `linear-blocked-by-flags`)
  - from: Azure Boards Delivery Plans link dependent work with predecessor / successor links across teams, mark scheduling conflicts red, and recommend addressing red indicators promptly. (Microsoft Learn; claim `azure-delivery-plans-dependency-conflicts`)
  - from: A threat to a dependency, such as lateness, is fed into risk management and reviewed for its effect on milestones and on the deliverables that wait on it. (Association for Project Management; University of Essex; claim `threats-reviewed-against-milestones`)

## Leave out

none

## Slots

- **dependency-type-vocabulary** (slot `dependency-type-vocabulary`): declare `dependency-type-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Sources classify dependencies by different type schemes (internal / intra / external, inward / outward, mandatory / discretionary, finish-to-start and the other sequencing types), so no one type vocabulary is standard. (Association for Project Management; IEEE Computer Society; Atlassian; claim `dependency-type-taxonomies-vary`)
  - from: Delivery dependencies are classified by whether they are under the team's control: internal ones inside the project and external ones beyond it, such as another project's product or a decision from above, with some guidance adding an intermediate class between projects of one organisation. (Association for Project Management; IEEE Computer Society; University of Essex; claim `internal-and-external-dependency-classes`)
- **dependency-status-vocabulary** (slot `dependency-status-vocabulary`): declare `dependency-status-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Tools and practice articles use different status vocabularies for tracked items (a RAID log's Monitoring / In review / In progress / Blocked, a health set, Jira's single Impediment flag), so no one vocabulary is standard. (Atlassian; GitHub Docs; Atlassian Support; claim `status-vocabularies-vary`)
  - from: Trackers give project-level status updates a health value from a short set such as On track, At risk and Off track. (GitHub Docs; Linear Docs; claim `tracker-health-on-track-at-risk-off-track`)
- **dependency-review-cadence** (slot `dependency-review-cadence`): declare `dependency-review-cadence` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Dependencies are reviewed at regular points such as status meetings, steering reviews, sprint planning and reviews, and again when a change is proposed. (University of Essex; Atlassian; Microsoft Learn; claim `review-dependencies-regularly`)
  - from: The Kanban Guide makes unblocking blocked work and keeping items from ageing part of actively managing the workflow, with active items reviewed continuously, at regular intervals, or both. (Kanban Guides; claim `kanban-guide-unblock-and-review`)
  - from: Linear reminds owners to post updates on a configurable cadence and marks a project whose update is overdue, turning its health icon grey when it stays overdue; a RAID log not updated regularly must have its outdated statuses reconciled before it is useful again. (Linear Docs; Atlassian; claim `linear-update-reminders-and-staleness`)
- **blocked-dependency-escalation-threshold** (slot `blocked-dependency-escalation-threshold`): declare `blocked-dependency-escalation-threshold` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: PRINCE2 sets the tolerance that triggers escalation per project and per level, giving only examples, not a fixed value. (prince2.wiki; claim `prince2-tolerances-set-per-project`)
  - from: SAFe's ART Sync is the escalation point for cross-team impediments that teams cannot resolve locally. (Scaled Agile Framework; claim `safe-art-sync-escalation-point`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `a-build-must-establish.md`, the line for `reduce-dependencies-before-tracking`: the build bar asks for more than the rule. The rule (`rules.md`, "Reducing dependencies") requires only that teams and their technical architecture be organised to minimise the dependencies between teams. The build line adds "and each dependency that could be removed was removed or the reason for keeping it is recorded". That is a per-dependency removal requirement that neither the rule nor its claims (reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance) contain. This is the only build line that outruns its rule; the other 27 match theirs. Fix: cut the line back to the rule, for example "the teams and their architecture are organised to minimise inter-team dependencies".
- R1.2: `recording-and-tracking-a-dependency.md` and the references (`references.md` and `artifact.json` `meta.references`): content carried over from the prior text that the research does not hold. The brief says to write from the research alone. Every instance:
    - (1) Step 5: "GitHub recommends automating updates so the project stays current". No claim or source in research.json says this.
    - (2) The Jira bullet: "Jira Plans treats work-item links as Blocks dependencies", "calculating off-track from the schedule" and "can show only the off-track ones". jira-plans-off-track-dependencies holds only the red arrow or chain icon for an off-track dependency.
    - (3) The RAID-log bullet: "but links nothing". No claim says this.
    - (4) The last tool bullet: "No tracker gives a dependency its own owner, need-by date or status". No claim says this. The research says only that the health set applies to projects (the trust basis of tracker-health-on-track-at-risk-off-track).
    - (5) Four reference URLs that are not research sources and that no claim cites: https://framework.scaledagile.com/pi-objectives/, https://kanbanguides.org/english/, https://prince2.wiki/Manage_by_exception and https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/. They appear both in `meta.references` and in the matching `references.md` entries (Scaled Agile *PI Objectives*, the Kanban Guide's `english/` link, the first PRINCE2 Wiki link, and the Jira Plans configure page).
    - Fix: remove (1), (3) and (4). Cut (2) down to what jira-plans-off-track-dependencies holds: "Jira Plans and its Program board turn a dependency's arrow or chain icon red when it is off track". Drop the four URLs from both `meta.references` and `references.md`, or replace each with the research source it stands for: the research's own spellings of the LeSS and InfoQ URLs (https://less.works/less/framework/coordination-and-integration and https://www.infoq.com/articles/blockers-defects-process-improvement/), which `meta.references` now spells differently.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- R1.2: every item it lists (the step-5 automation sentence, the Jira Plans, RAID-log and "No tracker" sentences, and the four reference URLs) is a sentence or reference line of the current guideline itself (current.md lines 37-47, 110, 118-120, 199-204), kept only in informative parts (the how-to and the references) and carried by no rule; stage 5's lossless gate (`cookr roles lossless`) refuses to let a sentence of the topic's own base be dropped as obsolete, so removing them fails the topic, and since they set no requirement every rule is still written from the research alone (the one fix taken: `meta.references` now also spells the LeSS and InfoQ URLs as research.json does).

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`reduce-dependencies-before-tracking`: the team structure was considered for dependencies it could remove." (moved to ['a-complete-review-must-establish']): 'a-complete-review-must-establish' holds 0% of its content words; at least 80% needed
- L2.2: Lossless failure: "Each MUST rule is kept, with no exception: `dependency-has-type-and-status`: every dependency has a type and a status; `blocked-dependency-linked-to-affected-work`: every blocked or at-risk dependency is linked to the milestones or todos it affects." (moved to ['rationale', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The two rules' content (type and status on every dependency; blocked or at-risk ones linked to affected work) is kept, but the requirement that they are MUST rules kept with no exception is weakened to SHOULD, kept or departure stated. Only a-complete-review-must-establish (first bullet) and the rules dependency-has-type-and-status and blocked-dependency-linked-to-affected-work carry it, at SHOULD; none carries it at MUST (the demotion is the recorded replacement of both rules).
- L2.3: Lossless failure: "| Dependency | Identity team delivers the token-refresh endpoint | External | Priya (mobile) | Sam (identity), in the identity team's log | 2026-12-15 | Blocked: waiting on security review, 4 days |" (moved to ['examples']): the matched clause drops the number(s) 4d (in "in the identity team's log | 2026-12-15 | Blocked | Waiting on security review | 4 |")
- L2.4: Lossless failure: "The two MUST rules are the prior text kept for the owner: the research supports a type and status on each dependency, and a link from a blocked dependency to the work it affects, only at SHOULD, and whether they stay must-hold checks is the owner's decision." (moved to ['rationale']): the matched clause drops its MUST; the number(s) 2 (in 'the prior text kept for the owner')
- L2.5: Lossless failure: "### Finding and recording dependencies" (moved to ['identify-dependencies-during-planning', 'recording-and-tracking-a-dependency']): ['identify-dependencies-during-planning', 'recording-and-tracking-a-dependency'] holds 67% of its content words; at least 80% needed
- L2.6: Lossless failure: "**reduce-dependencies-before-tracking**: Teams SHOULD be organised to minimise the dependencies between them, so that each can complete its work without waiting on another. (claims: rescope-to-remove-dependencies, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)" (moved to ['reduce-dependencies-before-tracking']): the matched clause drops the word(s) 'before' (in 'Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams')

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `rules.md` line 48, `reduce-dependencies-before-tracking`: this round added the clause "before the dependencies that remain are tracked". None of the rule's cited claims holds it. reduce-dependencies-by-team-design and less-minimise-dependencies-feature-teams say teams and architecture minimise dependencies between teams. each-dependency-halves-on-time-chance says each dependency halves the chance of finishing on time. None of them orders reducing before tracking, so the clause fails source fidelity (criterion 2: every word added to a rule must be covered by a claim it cites). It is the only instance in the changed text. It also leaves the rule out of step with its build line (`a-build-must-establish.md` line 28), which R1.1 matched to the rule word for word and which does not carry the clause. Fix: remove the clause so the rule reads as it did in round 2. Dispute L2.6 in disputes.md instead: the only word the tripwire finds missing, "before", is still in the rule's own name `reduce-dependencies-before-tracking`, and no cited claim can cover adding it to the rule's text.
