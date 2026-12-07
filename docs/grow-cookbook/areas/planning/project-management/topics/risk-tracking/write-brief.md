# Write brief: risk-tracking

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/risk-tracking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/risk-tracking/routing.md (what the rules settled; below).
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

- R1.1: `slots.md`, `rules.md`, `a-build-must-establish.md`, `a-complete-review-must-establish.md`, `what-a-reviewer-looks-for.md`, `renames.json` and `artifact.json` `rule_aliases`: the three slots are not declared under the names the routing gave them. routing.md says to declare `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` in `## Slots` and have a rule name each one. The guideline instead declares slots called `risk-review-cadence`, `response-from-team-vocabulary` and `escalate-risks-beyond-tolerance`, which are the names of the rules that use them. It also lists the three routed slot ids in renames.json and in `rule_aliases` as if they were rules merged into those rules. This breaks the guideline in three ways. First, the routed slots are not declared (criterion 5). Second, each slot id collides with a rule name, so it does not identify the slot on its own (`slot-has-identifier`, `declare-values-left-to-implementer`); this is why the review bar reads "`risk-review-cadence` against `risk-review-cadence`". Third, renames.json and `rule_aliases` map names that were never rules: none of the three appears as a rule in current.md, and their verdict is `slot`. That turns slot ids into rule aliases. The sibling guidelines keep the routed slot name, separate from the rule's name: guideline-formatting has `required-meta-fields`, and requirement-keywords has `keyword-case-convention` used by the rule `keyword-case-follows-convention`. Fix: in slots.md, rename the items to `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold`. Change the slot reference in each rule that names one: `risk-review-cadence` ("at its `risk-review-interval`"), `response-from-team-vocabulary` ("from its `risk-response-vocabulary`") and `escalate-risks-beyond-tolerance` ("the team's `risk-tolerance-threshold`"). Make the same change in their lines in a-build-must-establish.md, in the slot line of a-complete-review-must-establish.md, and in the Escalation bullet of what-a-reviewer-looks-for.md. Then remove the `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` entries from renames.json and from `rule_aliases` in artifact.json. Keep the real renames, such as `risk-response-triage` → `response-from-team-vocabulary`.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- R1.1 (renames.json part only): removing `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold` from renames.json would break the routing check. research.json's slot verdicts name those three as their `rule`. owner_list.py `_status` looks each one up as a rule in `## Rules` through `resolve` (renames.json, then `rule_aliases`), and fails with `dropped` when the lookup finds nothing. These entries are how each slot verdict reaches the rule that names its slot (`risk-review-cadence`, `response-from-team-vocabulary`, `escalate-risks-beyond-tolerance`), so they stay. Giving those rules the slot names instead would bring back the slot/rule name collision that R1.1 itself objects to (`declare-values-left-to-implementer`). From this round on, placement no longer passes slot names to `cookr roles rename` or `rule_aliases`, so these entries never become rule aliases. The rest of R1.1 is already met in draft.md: `## Slots` declares the three routed names, and the three rules, their build-bar lines, the review-bar slot line and the Escalation bullet name them. The `rule_aliases` entries are in the published artifact.json, which the orchestrator's placement writes, not the author.

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "It does not cover issues: a risk that has happened is raised as an issue under [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91), which covers issue severity and triage." (moved to ['intro']): the matched clause drops its negation (in 'which also covers issue severity and triage.')
- L2.2: Lossless failure: "A small team can define a Risk issue type in GitHub (which ships task, bug and feature and allows up to 25 organisation types) or Jira, with fields for impact, probability, proximity, owner and actionee." (moved to ['keeping-a-risk-register']): 'keeping-a-risk-register' holds 52% of its content words; at least 80% needed
- L2.3: Lossless failure: "Linear's project health indicator marks a project, not a single risk." (moved to ['flag-project-at-risk', 'a-complete-review-must-establish']): the matched clause drops its negation; the number(s) 1 (in 'at risk')
- L2.4: Lossless failure: "Then choose a response, weighing its benefit against its cost: reduce it now, prepare a contingent plan that waits for its trigger, avoid, share or retain it, or escalate it if its exposure exceeds tolerance under the team's escalation criteria." (moved to ['keeping-a-risk-register', 'distinguish-immediate-action-from-monitoring', 'a-complete-review-must-establish']): the matched clause drops the word(s) 'avoid' (in "Evaluate it against the team's criteria.")
- L2.5: Lossless failure: "A risk with one owner, a clear description and a planned review is one somebody will act on; a risk with none of these is a line in a document." (moved to ['rationale', 'risk-has-single-named-owner']): the matched clause drops its negation (in 'A risk with one owner')
- L2.6: Lossless failure: "The rules are recommendations, not requirements, because the sources state them that way: ISO 31000 uses "should", PRINCE2 "recommends" and lists the register's fields under what "should be recorded", and the Orange Book and NAO give guidance rather than mandates." (moved to ['rationale']): the matched clause drops its negation (in 'Strength.') | its SHOULD (in 'PRINCE2 "recommends" and lists the register\'s fields as what is typically recorded')
- L2.7: Lossless failure: "Scoring and keeping the register in a tracker are options: the scoring rule rests on a vendor guide and a training provider's view with no study behind it, and the trackers offer custom types and fields rather than a risk record." (moved to ['rationale']): the matched clause drops its negation (in 'the scoring rule rests on a vendor guide and practitioner views')
- L2.8: Lossless failure: "Several questions are the owner's and are left open here: which review cadence the rule names, or whether the team sets its own; which response vocabulary the cookbook adopts, ISO 31000's, PRINCE2's, PMBOK 8's or ROAM's; whether opportunities, positive risks, are in this topic's scope; whether a separate actionee is required beside the owner; and which tracker mapping a small team is recommended." (moved to ['rationale']): 'rationale' holds 46% of its content words; at least 80% needed
- L2.9: Lossless failure: "The research found no study measuring how review cadence or scoring affects register outcomes; the support is standards and practitioner consensus." (moved to ['rationale']): 'rationale' holds 44% of its content words; at least 80% needed
- L2.10: Lossless failure: "**no-duplicate-risk-entries**: Each risk entry SHOULD be specific and distinct from every other entry, not repeated in slightly different forms. (claim: ilx-vague-or-duplicated-risks)" (moved to ['no-duplicate-risk-entries']): the matched clause drops its negation (in 'Each risk entry SHOULD be specific and distinct from every other entry') | its negation (in 'with a risk recorded in slightly different forms merged into one entry')
- L2.11: Lossless failure: "**risk-response-triage**: A team SHOULD choose each risk's response from a defined set of response options, such as avoiding, reducing, sharing or retaining the risk, preparing a contingent plan, or escalating it. (claims: iso-treatment-options, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-threat-responses-include-escalation, roam-four-categories)" (moved to ['response-from-team-vocabulary', 'distinguish-immediate-action-from-monitoring']): the matched clause drops the word(s) 'avoid' (in "A team SHOULD choose each risk's response from its `risk-response-vocabulary`")
- L2.12: Lossless failure: "Checks that each risk was evaluated to act now or watch, that its response was chosen from the team's options by weighing cost against benefit, that escalation criteria exist, and that no risk beyond tolerance was accepted instead of escalated." (moved to ['a-complete-review-must-establish', 'keeping-a-risk-register']): the matched clause drops its negation; the word(s) 'instead' (in '`escalate-risks-beyond-tolerance`')

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "Identify a project's risks early, from anyone, and record each one in a register as soon as it is seen: described as cause, event and effect, with its raiser, its status, the product it concerns and one named owner." (moved to ['intro']): judged fail by independent judge (opus): The new intro drops 'the product it concerns', 'early' and 'from anyone', and narrows 'each one' to 'each significant one'. The product is carried by risk-names-what-it-concerns, 'from anyone' and 'each risk' by record-risk-when-identified, and nothing in the artifact carries 'early' (surface-new-risks-continually says only 'throughout the work, not only at planning').
- L3.2: Lossless failure: "This guideline covers how a delivery team identifies, records, owns, reviews, responds to and closes project risks and open concerns, in a risk register, a RAID log or the team's tracker." (moved to ['intro']): judged fail by independent judge (opus): The intro's scope drops 'and open concerns', which the research scope still names; no rule or part carries it, and keep-register-to-significant-risks with the reviewer part now exclude a worry without an event from the register.
- L3.3: Lossless failure: "PRINCE2 also allows a separate register, a tool entry, or one part of an integrated register of risks, actions, decisions, assumptions, issues and lessons, the shape a RAID log takes." (moved to ['keeping-a-risk-register']): judged fail by independent judge (opus): Step 1 drops 'lessons' from PRINCE2's integrated register of risks, actions, decisions, assumptions, issues and lessons; no rule or part carries it (track-risks-in-the-team-tracker also omits lessons).
- L3.4: Lossless failure: "The Scrum Guide prescribes no register at all and controls risk through short iterations, which is why a team using it may keep a lighter register than PRINCE2 describes." (moved to ['rationale']): judged fail by independent judge (opus): The rationale keeps that the Scrum Guide prescribes no register and controls risk through short iterations, but drops the conclusion that a Scrum team may keep a lighter register than PRINCE2 describes; no rule or part carries it.
- L3.5: Lossless failure: "### Recording a risk" (moved to ['keep-risk-status-history']): judged fail by independent judge (opus): The heading grouped the identification and recording rules; keep-risk-status-history does not carry that grouping. The rules part carries it under '### Identifying risks' and '### Describing a risk', and record-risk-when-identified carries recording a risk.
- L3.6: Lossless failure: "### Response and escalation" (moved to ['record-opportunities-as-well-as-threats']): judged fail by independent judge (opus): The heading grouped the response and escalation rules; record-opportunities-as-well-as-threats does not carry that grouping. The rules part carries it under '### Response' and '### Escalation'.
- L3.7: Lossless failure: "**escalate-risks-beyond-tolerance**: A risk whose exposure exceeds or threatens the agreed tolerance SHOULD be escalated in good time rather than accepted. (claims: orange-book-timely-escalation, nao-escalation-criteria-immediate-action, prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, nao-monthly-review-example)" (moved to ['escalate-risks-beyond-tolerance']): judged fail by independent judge (opus): The rule keeps escalation rather than acceptance beyond the team's threshold but drops 'in good time'. escalate-early-without-blame (escalate as early as it can) and keeping-a-risk-register step 8 carry the timing.
- L3.8: Lossless failure: "Checks that each risk has one named owner who is the person most capable of managing it, that no one holds too many risks, and that each response names its actionee." (moved to ['risk-response-has-an-actionee', 'no-owner-holds-too-many-risks', 'rationale']): judged fail by independent judge (opus): The targets keep the load and actionee checks but not that each risk has one named owner who is the person most capable of managing it (rationale only says 'one owner' as an argument). risk-has-single-named-owner, owner-most-capable-of-managing, the build and complete-review bars, and the reviewer part's Ownership bullet carry it.
