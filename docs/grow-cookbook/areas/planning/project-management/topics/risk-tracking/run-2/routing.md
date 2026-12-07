# Routing: risk-tracking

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
