# Write brief: risk-tracking

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/renames.json,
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
- risk-identification-and-attention-flagging: supported (claims: iso-identify-risks-whatever-their-source, prince2-capture-risks-when-identified)
- surface-new-risks-continually: supported (claims: scrum-daily-identifies-impediments, pmbok8-monitoring-never-stops, ptc-continuous-roam, atlassian-review-register-every-status-meeting)
- record-risk-when-identified: supported (claims: prince2-capture-risks-when-identified, prince2-entries-made-when-identified, atlassian-raid-document-as-they-occur)
- describe-risk-as-cause-event-effect: supported (claims: prince2-risk-description-cause-event-effect, ilx-vague-or-duplicated-risks)
- no-duplicate-risk-entries: supported (claims: ilx-vague-or-duplicated-risks, roam-eliminate-duplicates)
- risk-uniquely-identified: supported (claims: prince2-risk-identifier-unique, prince2-risk-refers-to-product, atlassian-risk-register-components)
- link-concerns-to-related-elements: supported (claims: prince2-risk-refers-to-product, orange-book-register-holds-owners-and-links)
- concern-has-status-and-raiser: supported (claims: prince2-risk-author-field, prince2-capture-risks-when-identified)
- risk-has-active-or-closed-status: supported (claims: prince2-risk-status-field, atlassian-raid-columns, ptc-resolved-no-longer-a-concern)
- status-shows-response-progress: supported (claims: prince2-risk-refers-to-product, ilx-current-status)
- keep-risk-status-history: supported (claims: prince2-register-records-status-and-history, linear-update-history)
- record-risk-proximity: supported (claims: prince2-proximity-field)
- risk-has-single-named-owner: supported (claims: prince2-single-risk-owner, roam-single-owner, atlassian-risk-ownership, atlassian-raid-owner-per-entry, nao-clear-ownership, nao-lack-of-ownership, nao-clarity-of-ownership-complex-risks, ilx-lack-of-accountability, orange-book-first-line-ownership)
- owner-most-capable-of-managing: supported (claims: prince2-owner-and-actionee-agreed, atlassian-risk-ownership)
- no-owner-holds-too-many-risks: supported (claims: prince2-owner-and-actionee-agreed)
- risk-response-has-an-actionee: supported (claims: prince2-risk-actionee, iso-treatment-plan-names-responsible-and-timing, ilx-owner-and-actionee, pmbok8-unassigned-response-is-a-wish)
- no-concern-open-without-review: supported (claims: iso-untreatable-risk-kept-under-review, orange-book-regularly-reviewed, orange-book-continuous-monitoring, pmbok8-monitoring-never-stops, kanban-items-managed-actively)
- keep-register-up-to-date: supported (claims: nao-registers-up-to-date, nao-living-documents, atlassian-register-kept-current, atlassian-raid-stale-log)
- risk-review-cadence: supported (claims: prince2-risk-timing-set-in-approach, iso-monitoring-planned-with-responsibilities, orange-book-risk-integral-to-decisions, atlassian-regular-risk-meeting, atlassian-raid-document-as-they-occur, ilx-static-records, kanban-review-active-items, nao-monthly-review-example)
- check-register-at-each-review: supported (claims: prince2-review-register-at-progress-reviews, atlassian-review-register-every-status-meeting)
- flag-overdue-risk-reviews: supported (claims: linear-overdue-updates-flagged)
- distinguish-immediate-action-from-monitoring: supported (claims: iso-evaluation-decides-action, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-contingent-responses-on-trigger)
- risk-response-triage: supported (claims: iso-treatment-options, prince2-response-categories, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-threat-responses-include-escalation, roam-four-categories)
- weigh-response-cost-against-benefit: supported (claims: iso-select-treatment-by-cost-benefit, orange-book-treatment-cost-benefit)
- agree-escalation-criteria: supported (claims: orange-book-timely-escalation, orange-book-agreed-triggers, nao-escalation-criteria)
- escalate-risks-beyond-tolerance: supported (claims: prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, nao-escalation-criteria, nao-monthly-review-example, orange-book-timely-escalation)
- risk-becomes-issue-when-it-happens: supported (claims: prince2-issue-is-event-that-happened, atlassian-raid-issues-need-immediate-attention, pmbok8-issue-already-happened, prince2-risk-status-field, orange-book-contingency-if-risks-crystallise)
- keep-risk-scoring-simple: supported (claims: atlassian-probability-times-impact, ilx-overly-complex-scoring, pmbok8-quantitative-not-always-needed)
- track-risks-in-the-team-tracker: supported (claims: prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, jira-work-types-customizable, atlassian-raid-in-jira, iso-record-and-report-outcomes, scrum-controls-risk-by-iteration)
- flag-project-at-risk: supported (claims: linear-health-at-risk)
- record-opportunities-as-well-as-threats: new (claims: prince2-response-categories, prince2-risk-description-cause-event-effect, iso-treatment-options, ilx-ignoring-opportunities, pmbok8-threat-responses-include-escalation)
- escalate-early-without-blame: new (claims: prince2-escalation-not-failure, orange-book-timely-escalation, ptc-escalate-multi-team-risks)
- owned-risk-still-needs-a-response: new (claims: ptc-owned-not-final, pmbok8-unassigned-response-is-a-wish)
- record-why-a-risk-is-accepted: new (claims: roam-record-acceptance-reason, iso-treatment-plan-names-responsible-and-timing)
- keep-register-to-significant-risks: new (claims: nao-registers-up-to-date, nao-living-documents, atlassian-raid-information-overload, pmbok8-separate-risks-from-concerns)
- keep-register-visible-and-shared: new (claims: ilx-register-visible-and-discussed, atlassian-register-transparent-record, atlassian-raid-in-jira)
- risk-review-interval: slot (claims: prince2-risk-timing-set-in-approach, nao-monthly-review-example, roam-weekly-or-biweekly, kanban-review-active-items, atlassian-review-register-every-status-meeting)
- risk-response-vocabulary: slot (claims: iso-treatment-options, prince2-response-categories, pmbok8-threat-responses-include-escalation, roam-four-categories)
- risk-tolerance-threshold: slot (claims: prince2-probability-impact-grid-example, nao-escalation-criteria, orange-book-timely-escalation)

Second-check corrections, refuted (criteria 3 applies to these claims):
- prince2-escalation-not-failure: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST
- prince2-risk-timing-set-in-approach: refuted (quote-found yes, supports-claim partly); trust 76 -> 56; a rule citing it cannot carry MUST
- roam-weekly-or-biweekly: refuted (quote-found yes, supports-claim partly); trust 42 -> 22; a rule citing it cannot carry MUST
- prince2-probability-impact-grid-example: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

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

none

## Leave out

none

## Slots

- **risk-review-interval** (slot `risk-review-interval`): declare `risk-review-interval` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: The risk management approach states when formal risk activities happen, such as at the end of each stage, and who is responsible for them. (TSO (The Stationery Office) for AXELOS Limited (copy hosted by HSE University); claim `prince2-risk-timing-set-in-approach`)
  - from: In one audited programme the register is updated monthly after reviews with each workstream lead, and risks over tolerance are flagged for escalation. (National Audit Office (UK); claim `nao-monthly-review-example`)
  - from: A ROAM board is kept up on a weekly or fortnightly cadence, such as at sprint planning or backlog refinement. (Open Practice Library; claim `roam-weekly-or-biweekly`)
  - from: Kanban teams review their active items regularly, continuously, at fixed intervals or both, without fixing the interval. (kanbanguides.org; claim `kanban-review-active-items`)
  - from: Atlassian advises reviewing the register at every status meeting so new risks are captured and existing ones addressed. (Atlassian; claim `atlassian-review-register-every-status-meeting`)
- **risk-response-vocabulary** (slot `risk-response-vocabulary`): declare `risk-response-vocabulary` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: ISO 31000 lists the options for treating a risk: avoid it, take it on for an opportunity, remove its source, change its likelihood or consequences, share it, or retain it by informed decision. (International Organization for Standardization (copy hosted by Instituto Superior Técnico, Universidade de Lisboa); claim `iso-treatment-options`)
  - from: PRINCE2 records each risk's response category from the project's chosen set, with separate sets for threats and for opportunities. (TSO (The Stationery Office) for AXELOS Limited (copy hosted by HSE University); claim `prince2-response-categories`)
  - from: PMBOK 8 names mitigate, avoid, transfer, accept and escalate as threat responses, and enhance, exploit, share, accept and escalate for opportunities. (Project Management Compass (Substack); claim `pmbok8-threat-responses-include-escalation`)
  - from: ROAM boards sort project risks into four categories: resolved, owned, accepted and mitigated. (Open Practice Library; claim `roam-four-categories`)
- **risk-tolerance-threshold** (slot `risk-tolerance-threshold`): declare `risk-tolerance-threshold` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: PRINCE2 shows a probability-times-impact score with tolerance and proactive-response thresholds set by the project board, as an example rather than a fixed value. (TSO (The Stationery Office) for AXELOS Limited (copy hosted by HSE University); claim `prince2-probability-impact-grid-example`)
  - from: Good practice is clear criteria for escalating risks that fall outside appetite or tolerance. (National Audit Office (UK); claim `nao-escalation-criteria`)
  - from: Risk management information should support escalating risks in good time against criteria agreed beforehand. (GOV.UK; claim `orange-book-timely-escalation`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: slots.md, rules.md, a-build-must-establish.md, a-complete-review-must-establish.md, keeping-a-risk-register.md, what-a-reviewer-looks-for.md (and artifact.json `rule_aliases`): the three slots are not under the names routing.md gives them. Routing says to declare `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` in `## Slots`. The guideline instead declares `risk-review-cadence`, `response-from-team-vocabulary` and `escalate-risks-beyond-tolerance`, which are the names of the rules that use the slots. So each slot's identifier is also a rule name, and a rule ends up naming itself ("its `response-from-team-vocabulary`"). Every instance: slots.md, all three items; rules.md, `risk-review-cadence` ("at its `risk-review-cadence`"), `response-from-team-vocabulary` ("its `response-from-team-vocabulary`") and `escalate-risks-beyond-tolerance` ("the team's `escalate-risks-beyond-tolerance`"); a-build-must-establish.md, the lines for those same three rules; a-complete-review-must-establish.md, the slot line; keeping-a-risk-register.md, step 4 (`response-from-team-vocabulary`) and step 6 (`risk-review-cadence`, `escalate-risks-beyond-tolerance`); what-a-reviewer-looks-for.md, the last sentence. draft.md uses the correct routing names everywhere. The split into parts rewrote them, because renames.json and artifact.json `rule_aliases` map the three slot names to rule names and the alias rewrite was applied to the slot identifiers too. Fix: restore `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` as the slot identifiers and in every slot reference listed above, and remove those three slot names from artifact.json `rule_aliases` so the next split does not rewrite them again (see the next finding).
- R1.2: docs/.../risk-tracking/renames.json: the file has the wrong entries. It lists the three slot names (`risk-review-interval`, `risk-response-vocabulary`, `risk-tolerance-threshold`). current.md had no rule by any of those names, so nothing was renamed or merged away, and these entries are what made the alias rewrite above clobber the slot identifiers. It also leaves out five verdict rules that the guideline really does carry under new names: `risk-identification-and-attention-flagging` → `identify-risks-from-any-source`, `link-concerns-to-related-elements` → `risk-names-what-it-concerns`, `concern-has-status-and-raiser` → `risk-names-its-raiser`, `no-concern-open-without-review` → `no-open-risk-without-review`, and `risk-response-triage` → `response-from-team-vocabulary`. Criterion 4 requires each of these in renames.json; artifact.json `rule_aliases` already has all five. Fix: add the five rule renames to renames.json and drop the three slot-name entries.
- R1.3: rules.md `escalate-early-without-blame` and its a-build-must-establish.md line: the timing part goes beyond the claims the rule cites. The rule says a team SHOULD escalate a risk "as early as it can", and the build line goes further, saying each escalated risk was escalated "when its exposure was first seen". The rule's only "earlier is better" support is prince2-escalation-not-failure, which the second check refuted on exactly this point: its "the earlier ... the more time" sentence is about issues, not risks. orange-book-timely-escalation says only "timely", and ptc-escalate-multi-team-risks covers only which level a risk goes to. No other rule has this problem. `escalate-risks-beyond-tolerance` says "in good time", which its cited claims support, and prince2-escalate-when-tolerance-threatened ("alerted as early as possible", which applies to risks) is cited only there. Fix: either cite prince2-escalate-when-tolerance-threatened on `escalate-early-without-blame`, or reword the timing to "in good time". Either way, change the build line to match the rule (for example "escalated in good time, not held back"), not "when its exposure was first seen".
- R1.4: rules.md `track-risks-in-the-team-tracker` (criterion 2): no rule cites the claim scrum-controls-risk-by-iteration, although a `supported` verdict (`track-risks-in-the-team-tracker`) names it. rationale.md relies on it ("The Scrum Guide prescribes no register at all and controls risk through short iterations"), but no rule cites it, so a supported claim is left without a rule. Fix: add scrum-controls-risk-by-iteration to the citation of `track-risks-in-the-team-tracker`. The rule stays MAY, and its trust basis ("supports tracking risks inside the team's normal flow only indirectly") fits an option.

Lint failed (`lint: fail 1`): fix each lint error in the draft. The review's `## Lint` section:

````
/lint-artifact on cookbook/guidelines/planning/project-management/risk-tracking: NOT CLEAN, 1 failing check.

- FAIL: FM-11a / `undeclared-slot` (`cookr validate`, 3 findings). The slot verdicts name the slots `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold`, and the artifact's `slots` part does not declare any of them: it declares `risk-review-cadence`, `response-from-team-vocabulary` and `escalate-risks-beyond-tolerance`. I re-ran `cookr validate` myself and it reports these same three undeclared-slot rows and "Validation failed". This is the same defect as the first finding above, and the fix there clears it.
- PASS: FM-01 to FM-13 apart from FM-11a, which covers frontmatter, UUID, type, version, the index entry, required fields, license, copyright, dates, summary length, H1, Change History and the absence of placeholders. Also GF-01 to GF-04 (summary statement, named kebab-case rules, RFC 2119 keywords, reviewer parts), and every reference is marked informative.
- WARN: the compiled summary text drifts from the slots and rules. Change History has no entry for the renames, which stage 5's `cookr bump` writes, so it is not a finding.

Pass ~13, Warn 2, Fail 1.

lint: fail 1
````

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none
