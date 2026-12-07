---
id: a55182ef-3144-407c-b64a-6377f37f5c63
title: "Risk Tracking"
type: guideline
version: 1.0.2
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Keep a risk register: record threats and opportunities as found, one owner and response each, review at a set interval, escalate in time, close into issues."
platforms: []
tags:
  - risk-tracking
  - risk-register
  - project-management
  - escalation
  - raid-log
depends-on: []
related:
  - f77eeffe-2699-4028-9195-4bfc23c75e91
  - 3f978ba7-c8c1-4b53-8fda-12e5a6966b75
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
references:
  - https://fenix.tecnico.ulisboa.pt/downloadFile/1970943312401590/Norma_ISO_31000_EN.pdf
  - https://assets.publishing.service.gov.uk/media/6453acadc33b460012f5e6b8/HMT_Orange_Book_May_2023.pdf
  - https://pm.hse.ru/mirror/pubs/share/562398363.pdf
  - https://www.pmi.org/-/media/pmi/documents/public/pdf/pmbok-standards/pg8-errata---second-printing.pdf
  - https://projectmanagementcompass.substack.com/p/inside-pmbok-8-risk-performance-domain
  - https://openpracticelibrary.com/practice/roam-boards/
  - https://www.ptc.com/en/blogs/alm/roam-risk-management
  - https://scrumguides.org/scrum-guide.html
  - https://kanbanguides.org/english/
  - https://linear.app/docs/initiative-and-project-updates
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/configuring-issues/managing-issue-types-in-an-organization
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields-in-your-organization
  - https://confluence.atlassian.com/jirasoftwarecloud/set-up-issue-types-in-team-managed-projects-949233753.html
  - https://www.atlassian.com/work-management/project-management/risk-register
  - https://www.atlassian.com/agile/project-management/raid-log
  - https://www.nao.org.uk/wp-content/uploads/2023/12/overcoming-challenges-to-managing-risks-in-government.pdf
  - https://www.prince2.com/uk/blog/the-risk-register-what-to-include-and-what-to-avoid
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Risk Tracking

Identify a project's risks early, from anyone, and record each one in a register as soon as it is seen: described as cause, event and effect, with its raiser, its status, the product it concerns and one named owner. Decide for each risk whether it needs action now or is watched, choose its response by weighing cost against benefit, review the register on a planned cadence so no open risk goes stale, escalate what exceeds tolerance, and close a risk that has happened into an issue. Record opportunities as well as threats, keep the register to the significant risks and visible to everyone it concerns, and treat escalation in good time as good practice, not failure.

This guideline covers how a delivery team identifies, records, owns, reviews, responds to and closes project risks and open concerns, in a risk register, a RAID log or the team's tracker. It does not cover issues: a risk that has happened is raised as an issue under [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91), which covers issue severity and triage. A dependency at risk reaches this register from [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75). How a risk record links to milestones, tasks and other project records belongs to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660); only what a risk record itself carries is this guideline's. Technical risks of one practice, such as backup and recovery or feature flags, belong to their own guidelines. Three values are the team's to set, and are declared under Slots: how often risks are reviewed, the set of responses a risk is chosen from, and the tolerance above which a risk is escalated. Following it means keeping each SHOULD rule below or stating why a register departs from it; the MAY rules are options.

## Rules

### Recording a risk

- **identify-risks-from-any-source**: A team SHOULD identify the risks to its objectives, whether or not their sources are under its control. (claims: iso-identify-risks-whatever-their-source, prince2-capture-risks-when-identified)
- **surface-new-risks-continually**: A team SHOULD keep looking for new risks and impediments throughout the project, such as at its daily meeting. (claims: scrum-daily-identifies-impediments, pmbok8-monitoring-never-stops, ptc-continuous-roam, atlassian-review-register-every-status-meeting)
- **record-risk-when-identified**: Each risk SHOULD be entered in the register as soon as it is identified, whoever on the project or among its stakeholders raised it. (claims: prince2-capture-risks-when-identified, prince2-entries-made-when-identified, atlassian-raid-document-as-they-occur)
- **record-opportunities-as-well-as-threats**: A team SHOULD record in its register the opportunities to its objectives, uncertain events whose effect would be positive, as well as its threats. (claims: prince2-response-categories, prince2-risk-description-cause-event-effect, iso-treatment-options, ilx-ignoring-opportunities, pmbok8-threat-responses-include-escalation)
- **keep-register-to-significant-risks**: The register SHOULD hold the risks that matter most to the objectives, each a specific event that might happen, and SHOULD NOT hold every small question, day-to-day task or worry with no specific event. (claims: nao-registers-up-to-date, nao-living-documents, atlassian-raid-information-overload, pmbok8-separate-risks-from-concerns)
- **describe-risk-as-cause-event-effect**: Each risk SHOULD be described in terms of its cause, the event that may happen and its effect. (claims: prince2-risk-description-cause-event-effect, ilx-vague-or-duplicated-risks)
- **no-duplicate-risk-entries**: Each risk entry SHOULD be specific and distinct from every other entry, not repeated in slightly different forms. (claims: ilx-vague-or-duplicated-risks, roam-eliminate-duplicates)
- **risk-uniquely-identified**: Each risk record SHOULD carry an identifier unique in the register. (claims: prince2-risk-identifier-unique, prince2-risk-refers-to-product, atlassian-risk-register-components)
- **risk-names-what-it-concerns**: Each risk record SHOULD name the product or business process it concerns. (claims: prince2-risk-refers-to-product, orange-book-register-holds-owners-and-links)

### Status and history

- **risk-names-its-raiser**: Each risk record SHOULD name its author, the person who raised it. (claims: prince2-risk-author-field, prince2-capture-risks-when-identified)
- **risk-has-active-or-closed-status**: Each risk record SHOULD carry a status that shows whether the risk is active or closed. (claims: prince2-risk-status-field, atlassian-raid-columns, ptc-resolved-no-longer-a-concern)
- **status-shows-response-progress**: Each risk's status SHOULD show whether its response actions are complete, ongoing or pending. (claims: prince2-risk-refers-to-product, ilx-current-status)
- **keep-risk-status-history**: The register SHOULD keep the history of each risk's status. (claims: prince2-register-records-status-and-history, linear-update-history)
- **record-risk-proximity**: Each risk record SHOULD state how soon its event is expected to happen, such as imminent, within the stage, within the project or beyond it. (claim: prince2-proximity-field)

### Ownership

- **risk-has-single-named-owner**: Each risk SHOULD have exactly one named owner, responsible for its management and escalation, a complex risk that spans parts of the organisation or delivery partners included. (claims: prince2-single-risk-owner, roam-single-owner, atlassian-risk-ownership, atlassian-raid-owner-per-entry, nao-clear-ownership, nao-lack-of-ownership, nao-clarity-of-ownership-complex-risks, ilx-lack-of-accountability, orange-book-first-line-ownership)
- **owner-most-capable-of-managing**: A risk's owner SHOULD be the person most capable of managing it. (claims: prince2-owner-and-actionee-agreed, atlassian-risk-ownership)
- **no-owner-holds-too-many-risks**: A team SHOULD NOT allocate too many risks to any one person. (claim: prince2-owner-and-actionee-agreed)
- **risk-response-has-an-actionee**: Each risk response SHOULD name its actionee, the person or people who will carry it out. (claims: prince2-risk-actionee, iso-treatment-plan-names-responsible-and-timing, ilx-owner-and-actionee, pmbok8-unassigned-response-is-a-wish)
- **owned-risk-still-needs-a-response**: A risk that has an owner SHOULD still have a response that is assigned and carried out, since naming its owner is not itself a response. (claims: ptc-owned-not-final, pmbok8-unassigned-response-is-a-wish)

### Review

- **no-open-risk-without-review**: Each open risk, a risk that no treatment can sufficiently reduce included, SHOULD be kept under ongoing review and revised as it changes. (claims: iso-untreatable-risk-kept-under-review, orange-book-regularly-reviewed, orange-book-continuous-monitoring, pmbok8-monitoring-never-stops, kanban-items-managed-actively)
- **keep-register-up-to-date**: The risk register SHOULD be kept up to date. (claims: nao-registers-up-to-date, nao-living-documents, atlassian-register-kept-current, atlassian-raid-stale-log)
- **risk-review-cadence**: A team SHOULD formally review its risks at its `risk-review-interval`, with responsibility for the review clearly defined and the review built into its normal management flow, such as stage boundaries, progress reviews or team reviews. (claims: prince2-risk-timing-set-in-approach, iso-monitoring-planned-with-responsibilities, orange-book-risk-integral-to-decisions, atlassian-regular-risk-meeting, atlassian-raid-document-as-they-occur, ilx-static-records, kanban-review-active-items, nao-monthly-review-example, roam-weekly-or-biweekly, atlassian-review-register-every-status-meeting)
- **check-register-at-each-review**: At each planned review, a team SHOULD check the register for new or revised risks. (claims: prince2-review-register-at-progress-reviews, atlassian-review-register-every-status-meeting)
- **keep-register-visible-and-shared**: The register SHOULD be visible to and shared with the team and its stakeholders, and discussed between reviews, not filed away until the next one. (claims: ilx-register-visible-and-discussed, atlassian-register-transparent-record, atlassian-raid-in-jira)
- **flag-overdue-risk-reviews**: A tracker MAY mark a record that is overdue for its update, so a stale entry is visible. (claim: linear-overdue-updates-flagged)

### Response

- **distinguish-immediate-action-from-monitoring**: A team SHOULD evaluate each risk against its agreed risk criteria to decide whether it needs definite action now or is watched, with any plan for a watched risk prepared now and carried out only if its trigger condition occurs. (claims: iso-evaluation-decides-action, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-contingent-responses-on-trigger)
- **response-from-team-vocabulary**: A team SHOULD choose each risk's response from a defined set of response options, its `risk-response-vocabulary`. (claims: iso-treatment-options, prince2-response-categories, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-threat-responses-include-escalation, roam-four-categories)
- **weigh-response-cost-against-benefit**: A team SHOULD choose a risk's response by weighing what it gains toward the objectives against its cost, effort and disadvantages. (claims: iso-select-treatment-by-cost-benefit, orange-book-treatment-cost-benefit)
- **record-why-a-risk-is-accepted**: Each risk the team accepts SHOULD record the reason it is accepted. (claims: roam-record-acceptance-reason, iso-treatment-plan-names-responsible-and-timing)
- **risk-becomes-issue-when-it-happens**: A risk whose event has happened SHOULD be closed in the risk register and raised as an issue, which needs management action now. (claims: prince2-issue-is-event-that-happened, atlassian-raid-issues-need-immediate-attention, pmbok8-issue-already-happened, prince2-risk-status-field, orange-book-contingency-if-risks-crystallise)

### Escalation

- **agree-escalation-criteria**: A team SHOULD agree clear criteria for when a risk is escalated. (claims: orange-book-timely-escalation, orange-book-agreed-triggers, nao-escalation-criteria)
- **escalate-risks-beyond-tolerance**: A risk whose exposure exceeds or threatens the team's `risk-tolerance-threshold` SHOULD be escalated in good time rather than accepted. (claims: prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, nao-escalation-criteria, nao-monthly-review-example, orange-book-timely-escalation, prince2-probability-impact-grid-example)
- **escalate-early-without-blame**: A team SHOULD escalate a risk in good time, a risk that affects several teams escalated to the level that manages them all, and treat the escalation as good practice rather than failure. (claims: prince2-escalation-not-failure, orange-book-timely-escalation, ptc-escalate-multi-team-risks)

### Tooling

- **keep-risk-scoring-simple**: A team MAY score each risk simply, as its probability multiplied by its impact, rather than with a scoring model that needs excessive interpretation. (claims: atlassian-probability-times-impact, ilx-overly-complex-scoring, pmbok8-quantitative-not-always-needed)
- **track-risks-in-the-team-tracker**: A team MAY keep its risk register in the tracker it already works in, as a custom issue type with structured fields such as impact or priority, or as part of an integrated log of risks, actions, decisions, assumptions and issues. (claims: prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, jira-work-types-customizable, atlassian-raid-in-jira, iso-record-and-report-outcomes, scrum-controls-risk-by-iteration)
- **flag-project-at-risk**: A team MAY mark a project its risks threaten with a health indicator such as on track, at risk or off track. (claim: linear-health-at-risk)

## Slots

- `risk-review-interval`: how often, or at which points in its work, the team formally reviews its risks; it takes a fixed interval such as weekly, fortnightly or monthly, a set of events such as every status meeting, sprint planning or each stage end, continuous review, or a combination of these, and the team states it in its risk management approach.
- `risk-response-vocabulary`: the set of response options the team chooses each risk's response from, with one set for threats and one for opportunities; it takes a named set, such as ISO 31000's options of avoiding, taking on, removing the source of, changing the likelihood or consequences of, sharing or retaining a risk, PRINCE2's categories of avoid, reduce, transfer, share, accept or prepare contingent plans, PMBOK 8's threat and opportunity responses, which include escalation, or ROAM's resolved, owned, accepted and mitigated, or the team's own list, and the team states it in its risk management approach.
- `risk-tolerance-threshold`: the exposure above which a risk is escalated rather than accepted; it takes a value on the team's own scoring scale, such as a probability-times-impact score, or a stated limit on cost, time or scope, set by those the team escalates to, such as a project board.

## Keeping a risk register

This section is informative: it shows one way to keep the rules, not a required method.

1. Choose where the register lives. A small team can define a Risk issue type in GitHub (which ships task, bug and feature and allows up to 25 organisation types) or Jira, with fields for impact, probability, proximity, owner and actionee. PRINCE2 also allows a separate register, a tool entry, or one part of an integrated register of risks, actions, decisions, assumptions, issues and lessons, the shape a RAID log takes. Linear's project health indicator marks a project, not a single risk. Wherever it lives, the whole team and its stakeholders can open it.
2. When anyone spots a risk, at a Daily Scrum, a review or in passing, add it at once with its own identifier. Write the description as cause, event and effect, check that it is not an existing entry in other words, and record the raiser, the product it concerns and how soon the event is expected (imminent, within the stage, within the project or beyond it). An opportunity is entered the same way; a worry with no specific event is not entered at all.
3. Agree its owner, the one person most capable of managing it, checking that person does not already hold too many risks, and name the actionee who will carry out the response.
4. Evaluate it against the team's criteria. Score it simply if the team scores at all; Atlassian's register uses probability times impact. Then choose a response, weighing its benefit against its cost: reduce it now, prepare a contingent plan that waits for its trigger, avoid, share or retain it, or escalate it if its exposure exceeds tolerance under the team's escalation criteria. The response comes from the team's `risk-response-vocabulary`, and an accepted risk records why it was accepted.
5. Set the status: active or closed, and whether the response actions are complete, ongoing or pending. Keep earlier statuses as the risk's history.
6. At each planned review, a stage end, a progress review, a regular risk meeting or a fixed interval the team has set, walk every open risk, update its status and exposure, add new risks, escalate those beyond tolerance, and close what no longer applies. The team's `risk-review-interval` says when these reviews fall, and its `risk-tolerance-threshold` says which risks are beyond tolerance.
7. When a risk's event happens, close the risk and raise an issue for it, carrying its owner and its contingency plan across.

## Examples

This section is informative; the entry below is an illustration, not a template the guideline requires.

A risk entry kept as a tracker issue:

```markdown
Title: R-014 Payment provider API deprecation may break checkout

Description: Because the payment provider is retiring its v2 API (cause),
checkout calls may start failing after the cut-off (event), stopping all
online sales until we migrate (effect).
Concerns: checkout service
Raised by: Priya (2026-11-03)
Owner: Sam
Actionee: Lee
Proximity: within the stage
Probability: 3  Impact: 5  Score: 15
Response: reduce: migrate to the v3 API this sprint
Status: active; response ongoing
Status history: 2026-11-03 active, response pending; 2026-11-10 active, response ongoing
Next review: sprint review, 2026-11-28
```

An opportunity the team has accepted, in the same register:

```markdown
Title: R-021 New CDN pricing tier may cut hosting cost

Description: Because our CDN is launching a cheaper tier for static assets
(cause), we may move our assets to it next quarter (event), lowering hosting
cost by about a tenth (effect).
Concerns: web hosting
Raised by: Lee (2026-11-12)
Owner: Sam
Actionee: Sam
Proximity: within the project
Probability: 2  Impact: 2  Score: 4
Response: accept: the saving is below the effort of migrating now; revisit at the next stage end
Status: active; response complete
Status history: 2026-11-12 active, response complete
Next review: stage end, 2027-01-15
```

## What a reviewer looks for

This section is informative.

Checks that the team looks for risks beyond its own control and keeps surfacing new ones, and that every known risk is in the register, entered as soon as it was seen. Checks that each entry has its own identifier, a cause, event and effect description distinct from every other entry, the product it concerns, its raiser, a status that shows whether it is active or closed and how far its response has got, a kept status history and its proximity. Checks that each risk has one named owner who is the person most capable of managing it, that no one holds too many risks, and that each response names its actionee. Checks that each risk was evaluated to act now or watch, that its response was chosen from the team's options by weighing cost against benefit, that escalation criteria exist, and that no risk beyond tolerance was accepted instead of escalated. Checks that the team has a planned review cadence with a named responsibility, that the register is checked for new or revised risks at each review, that no open risk has gone unreviewed and the register is current, and that a risk whose event happened was closed and raised as an issue. Notes whether the team scores risks simply, keeps the register in its tracker, and flags project health or overdue updates.

Checks too that the register holds opportunities as well as threats and only risks that name a specific event, that it is open to the team and its stakeholders, that every owned risk has a response beyond its owner, that each accepted risk says why, and that risks were escalated in good time rather than held back. Checks that the team has stated its `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold`, and that its reviews, responses and escalations follow them.

## A complete review must establish

- Each SHOULD rule is kept or its departure is stated: `identify-risks-from-any-source`, `surface-new-risks-continually`, `record-risk-when-identified`, `record-opportunities-as-well-as-threats`, `keep-register-to-significant-risks`, `describe-risk-as-cause-event-effect`, `no-duplicate-risk-entries`, `risk-uniquely-identified`, `risk-names-what-it-concerns`, `risk-names-its-raiser`, `risk-has-active-or-closed-status`, `status-shows-response-progress`, `keep-risk-status-history`, `record-risk-proximity`, `risk-has-single-named-owner`, `owner-most-capable-of-managing`, `no-owner-holds-too-many-risks`, `risk-response-has-an-actionee`, `owned-risk-still-needs-a-response`, `no-open-risk-without-review`, `keep-register-up-to-date`, `risk-review-cadence`, `check-register-at-each-review`, `keep-register-visible-and-shared`, `distinguish-immediate-action-from-monitoring`, `response-from-team-vocabulary`, `weigh-response-cost-against-benefit`, `record-why-a-risk-is-accepted`, `risk-becomes-issue-when-it-happens`, `agree-escalation-criteria`, `escalate-risks-beyond-tolerance`, `escalate-early-without-blame`.
- Each MAY rule is noted where it was used: `flag-overdue-risk-reviews`, `keep-risk-scoring-simple`, `track-risks-in-the-team-tracker`, `flag-project-at-risk`.
- Each slot the rules name has a value the team has stated: `risk-review-interval`, `risk-response-vocabulary`, `risk-tolerance-threshold`.

## A build must establish

- `identify-risks-from-any-source`: risk identification covered sources outside the team's control as well as those within it.
- `surface-new-risks-continually`: the team has a recurring point, such as its daily meeting, where new risks and impediments are raised.
- `record-risk-when-identified`: each identified risk is in the register, added when it was identified.
- `record-opportunities-as-well-as-threats`: the register holds the opportunities the team identified as well as its threats.
- `keep-register-to-significant-risks`: each entry names a specific event that matters to the objectives, and no entry is a small question, a day-to-day task or a worry with no event.
- `describe-risk-as-cause-event-effect`: each description states cause, event and effect.
- `no-duplicate-risk-entries`: no entry repeats another in different words.
- `risk-uniquely-identified`: each risk record has an identifier unique in the register.
- `risk-names-what-it-concerns`: each risk record names the product or process it concerns.
- `risk-names-its-raiser`: each risk record names its raiser.
- `risk-has-active-or-closed-status`: each risk record carries an active or closed status.
- `status-shows-response-progress`: each status shows whether the response actions are complete, ongoing or pending.
- `keep-risk-status-history`: each risk's earlier statuses are kept.
- `record-risk-proximity`: each risk record states how soon its event is expected.
- `risk-has-single-named-owner`: each risk names exactly one owner.
- `owner-most-capable-of-managing`: each owner is the person most capable of managing the risk.
- `no-owner-holds-too-many-risks`: no one person holds too many risks.
- `risk-response-has-an-actionee`: each response names its actionee.
- `owned-risk-still-needs-a-response`: each owned risk has a response assigned beyond its owner's name.
- `no-open-risk-without-review`: every open risk has been reviewed and revised as it changed.
- `keep-register-up-to-date`: the register is current.
- `risk-review-cadence`: the team reviews its risks at its stated `risk-review-interval`, with responsibility defined, built into its normal management flow.
- `check-register-at-each-review`: each review checked the register for new or revised risks.
- `keep-register-visible-and-shared`: the team and its stakeholders can open the register.
- `flag-overdue-risk-reviews`: where used, a record overdue for update is marked as such.
- `distinguish-immediate-action-from-monitoring`: each risk is marked as needing action now or watched.
- `response-from-team-vocabulary`: each risk's response comes from the team's defined options, its stated `risk-response-vocabulary`.
- `weigh-response-cost-against-benefit`: each response was chosen by weighing its benefit against its cost.
- `record-why-a-risk-is-accepted`: each accepted risk records why it was accepted.
- `risk-becomes-issue-when-it-happens`: each risk whose event happened is closed and raised as an issue.
- `agree-escalation-criteria`: clear escalation criteria are agreed.
- `escalate-risks-beyond-tolerance`: every risk beyond the team's `risk-tolerance-threshold` was escalated, not accepted.
- `escalate-early-without-blame`: each escalated risk was escalated in good time, not held back, a risk affecting several teams to the level that manages them all.
- `keep-risk-scoring-simple`: where used, scores are probability times impact.
- `track-risks-in-the-team-tracker`: where used, the register is a custom issue type with fields, or part of an integrated log.
- `flag-project-at-risk`: where used, a threatened project carries a health indicator.

## Rationale

This section is informative.

A register is only as useful as it is current. The National Audit Office names stale registers and missing ownership among the reasons government risks go unmanaged, and practitioner guidance lists static records, vague or duplicated entries, unclear accountability and over-complex scoring as the common failures. A risk with one owner, a clear description and a planned review is one somebody will act on; a risk with none of these is a line in a document.

The rules are recommendations, not requirements, because the sources state them that way: ISO 31000 uses "should", PRINCE2 "recommends" and lists the register's fields under what "should be recorded", and the Orange Book and NAO give guidance rather than mandates. Several rules rest on PRINCE2 alone, such as the raiser and proximity fields, and four claims were only partly supported by their quotes on a second check, so none carries more than SHOULD. Scoring and keeping the register in a tracker are options: the scoring rule rests on a vendor guide and a training provider's view with no study behind it, and the trackers offer custom types and fields rather than a risk record. The Scrum Guide prescribes no register at all and controls risk through short iterations, which is why a team using it may keep a lighter register than PRINCE2 describes.

PRINCE2, ISO 31000 and PMBOK 8 each give opportunities their own responses, and practitioner guidance names a threats-only register as a common failure, so opportunities belong in the register. The NAO, Atlassian and PMBOK 8 commentary agree that a register crowded with tasks and worries hides the risks that matter. Ownership alone is not a response: ROAM's practitioners note that an owned risk has no plan yet, and PMBOK 8 commentary calls an unassigned response a wish. Escalation works only if it is timely and carries no stigma: the Orange Book asks for escalation in good time, and PRINCE2 says escalating is not a failure.

No source fixes how often risks are reviewed, which response set a team uses, or the score at which a risk is escalated: PRINCE2 leaves timing to each project's approach, the NAO's monthly review and ROAM's weekly or fortnightly cadence are single examples, the four response sets differ, and PRINCE2's tolerance figures are an illustration set by one project board. Each is therefore a slot the team fills.

The research found no study measuring how review cadence or scoring affects register outcomes; the support is standards and practitioner consensus. ISO 31000 and PRINCE2 were read from third-party copies, and PMBOK 8 only through its public errata and a secondary summary.

## References

This section is informative; every reference below is informative, and none is normative.

- ISO/TC 262, *ISO 31000:2018 Risk management — Guidelines* (copy hosted by Universidade de Lisboa): https://fenix.tecnico.ulisboa.pt/downloadFile/1970943312401590/Norma_ISO_31000_EN.pdf
- HM Treasury, *The Orange Book: Management of Risk – Principles and Concepts* (2023): https://assets.publishing.service.gov.uk/media/6453acadc33b460012f5e6b8/HMT_Orange_Book_May_2023.pdf
- AXELOS, *Managing Successful Projects with PRINCE2* (2017; copy hosted by HSE University): https://pm.hse.ru/mirror/pubs/share/562398363.pdf
- Project Management Institute, *PMBOK Guide Eighth Edition errata*: https://www.pmi.org/-/media/pmi/documents/public/pdf/pmbok-standards/pg8-errata---second-printing.pdf
- William Meller, *Inside PMBOK 8: Risk Performance Domain*: https://projectmanagementcompass.substack.com/p/inside-pmbok-8-risk-performance-domain
- Open Practice Library, *ROAM Boards*: https://openpracticelibrary.com/practice/roam-boards/
- PTC, *ROAM & Risk Management Under SAFe* (2024): https://www.ptc.com/en/blogs/alm/roam-risk-management
- Ken Schwaber and Jeff Sutherland, *The Scrum Guide* (2020): https://scrumguides.org/scrum-guide.html
- *The Kanban Guide* (2025): https://kanbanguides.org/english/
- Linear, *Initiative and project updates*: https://linear.app/docs/initiative-and-project-updates
- GitHub Docs, *Managing issue types in an organization*: https://docs.github.com/en/issues/tracking-your-work-with-issues/configuring-issues/managing-issue-types-in-an-organization
- GitHub Docs, *Managing issue fields in your organization*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields-in-your-organization
- Atlassian Support, *Set up work types in team-managed projects*: https://confluence.atlassian.com/jirasoftwarecloud/set-up-issue-types-in-team-managed-projects-949233753.html
- Atlassian, *Risk register*: https://www.atlassian.com/work-management/project-management/risk-register
- Atlassian, *How to create a RAID log*: https://www.atlassian.com/agile/project-management/raid-log
- National Audit Office, *Overcoming challenges to managing risks in government* (2023): https://www.nao.org.uk/wp-content/uploads/2023/12/overcoming-challenges-to-managing-risks-in-government.pdf
- ILX Group, *The risk register: What to include (and what to avoid)* (2025): https://www.prince2.com/uk/blog/the-risk-register-what-to-include-and-what-to-avoid

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | Sibling guideline project-record-linking cross-referenced by UUID link |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: risk-tracking rules written from cited research (30 rules, reviewed in 3 rounds) |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
