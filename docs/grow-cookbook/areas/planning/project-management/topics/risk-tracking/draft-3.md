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
summary: "Keep a risk register: record risks as found, one owner and response each, review at a set interval, escalate early, close into issues."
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

Identify a project's risks, threats and opportunities alike, from any source and at any time, and record each significant one in a shared register as soon as it is seen: described as cause, event and effect, with its raiser, its status and one named owner. Choose each risk's response from the team's response vocabulary by weighing cost against benefit, review the register at the team's interval so no open risk goes stale, escalate early what threatens the team's tolerance, and close a risk that has happened into an issue.

Following this guideline means keeping each SHOULD rule in `## Rules` or recording why a register departs from it; the MAY rules are options. `## Rules` is the normative part and `## Slots` declares the three values its rules leave to the team; the reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers how a delivery team identifies, records, owns, reviews, responds to, escalates and closes project risks, in a risk register, a RAID log or the team's tracker. This guideline does not cover issues: a risk whose event has happened is raised as an issue under [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91), the guideline that covers issue severity and triage. A dependency at risk reaches this register from [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75). How a risk record links to milestones, tasks and other project records belongs to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660); only what a risk record itself carries is this guideline's. The technical risks of one practice, such as backup and recovery or feature flags, belong to that practice's own guidelines.

## Rules

### Identifying risks

- **identify-risks-from-any-source**: A team SHOULD identify the risks to its objectives from every source, whether or not the source is under its control (claims: iso-identify-risks-whatever-their-source, prince2-capture-risks-when-identified)
- **surface-new-risks-continually**: A team SHOULD keep looking for new risks and impediments throughout the work, not only at planning, such as at its daily meeting and its status meetings (claims: scrum-daily-identifies-impediments, pmbok8-monitoring-never-stops, ptc-continuous-roam, atlassian-review-register-every-status-meeting)
- **record-risk-when-identified**: Each risk SHOULD be entered in the register as soon as it is identified, whoever on the project or among its stakeholders raised it (claims: prince2-capture-risks-when-identified, prince2-entries-made-when-identified, atlassian-raid-document-as-they-occur)
- **record-opportunities-as-well-as-threats**: The register SHOULD record opportunities, uncertain events that would help the objectives, as well as threats (claims: prince2-response-categories, prince2-risk-description-cause-event-effect, iso-treatment-options, ilx-ignoring-opportunities, pmbok8-threat-responses-include-escalation)
- **keep-register-to-significant-risks**: The register SHOULD hold the significant risks, each naming a specific event that might happen, and not every small question, day-to-day task or worry without an event (claims: nao-registers-up-to-date, nao-living-documents, atlassian-raid-information-overload, pmbok8-separate-risks-from-concerns)

### Describing a risk

- **describe-risk-as-cause-event-effect**: Each risk SHOULD be described in terms of its cause, the event that may happen and its effect (claims: prince2-risk-description-cause-event-effect, ilx-vague-or-duplicated-risks)
- **no-duplicate-risk-entries**: Each risk entry SHOULD be specific and distinct from every other entry, not repeated in slightly different forms, so the register holds no duplicate risk entries (claims: ilx-vague-or-duplicated-risks, roam-eliminate-duplicates)
- **risk-uniquely-identified**: Each risk record SHOULD carry an identifier unique in the register (claims: prince2-risk-identifier-unique, prince2-risk-refers-to-product, atlassian-risk-register-components)
- **risk-names-what-it-concerns**: Each risk record SHOULD name the product or business process it concerns (claims: prince2-risk-refers-to-product, orange-book-register-holds-owners-and-links)
- **risk-names-its-raiser**: Each risk record SHOULD name the person who raised it (claims: prince2-risk-author-field, prince2-capture-risks-when-identified)

### Status and history

- **risk-has-active-or-closed-status**: Each risk record SHOULD carry a status that shows whether the risk is active or closed, a risk the team agrees is no longer a concern being closed (claims: prince2-risk-status-field, atlassian-raid-columns, ptc-resolved-no-longer-a-concern)
- **status-shows-response-progress**: Each risk's status SHOULD show whether its response actions are complete, ongoing or pending (claims: prince2-risk-refers-to-product, ilx-current-status)
- **keep-risk-status-history**: The register SHOULD keep the history of each risk's status (claims: prince2-register-records-status-and-history, linear-update-history)
- **record-risk-proximity**: Each risk record SHOULD state how soon its event is expected to happen, such as imminent, within the stage, within the project or beyond it (claim: prince2-proximity-field)

### Ownership

- **risk-has-single-named-owner**: Each risk SHOULD have exactly one named owner, responsible for its management and escalation, a complex risk that spans parts of the organisation or delivery partners included (claims: prince2-single-risk-owner, roam-single-owner, atlassian-risk-ownership, atlassian-raid-owner-per-entry, nao-clear-ownership, nao-lack-of-ownership, nao-clarity-of-ownership-complex-risks, ilx-lack-of-accountability, orange-book-first-line-ownership)
- **owner-most-capable-of-managing**: A risk's owner SHOULD be the person most capable of managing it (claims: prince2-owner-and-actionee-agreed, atlassian-risk-ownership)
- **no-owner-holds-too-many-risks**: A team SHOULD NOT allocate too many risks to any one person (claim: prince2-owner-and-actionee-agreed)
- **risk-response-has-an-actionee**: Each risk response SHOULD name its actionee, the person or people who will carry it out, who may or may not be the owner (claims: prince2-risk-actionee, iso-treatment-plan-names-responsible-and-timing, ilx-owner-and-actionee, pmbok8-unassigned-response-is-a-wish)
- **owned-risk-still-needs-a-response**: A risk that has an owner SHOULD NOT be treated as handled until a response for it is chosen and assigned (claims: ptc-owned-not-final, pmbok8-unassigned-response-is-a-wish)

### Review

- **no-open-risk-without-review**: Each open risk, a risk that no treatment can sufficiently reduce included, SHOULD stay under ongoing monitoring until it is closed, never dropped from review while it is open (claims: iso-untreatable-risk-kept-under-review, orange-book-regularly-reviewed, orange-book-continuous-monitoring, pmbok8-monitoring-never-stops, kanban-items-managed-actively)
- **keep-register-up-to-date**: The register SHOULD be updated when a risk changes, between reviews as well as at them, so it reflects the latest information on each (claims: nao-registers-up-to-date, nao-living-documents, atlassian-register-kept-current, atlassian-raid-stale-log)
- **risk-review-cadence**: A team SHOULD formally review its risks at its `risk-review-interval`, with responsibility for each review clearly defined and the review built into its normal management flow, such as stage ends, progress reviews, status meetings or team reviews (claims: prince2-risk-timing-set-in-approach, iso-monitoring-planned-with-responsibilities, orange-book-risk-integral-to-decisions, atlassian-regular-risk-meeting, atlassian-raid-document-as-they-occur, ilx-static-records, kanban-review-active-items, nao-monthly-review-example, roam-weekly-or-biweekly, atlassian-review-register-every-status-meeting)
- **check-register-at-each-review**: Each planned review SHOULD include a check of the register for risks that are new or have changed since the previous review (claims: prince2-review-register-at-progress-reviews, atlassian-review-register-every-status-meeting)
- **keep-register-visible-and-shared**: The register SHOULD be visible and shared with the team and its stakeholders, where they work from it between reviews (claims: ilx-register-visible-and-discussed, atlassian-register-transparent-record, atlassian-raid-in-jira)
- **flag-overdue-risk-reviews**: A tracker MAY mark a record that is overdue for its update, so a stale entry is visible (claim: linear-overdue-updates-flagged)

### Response

- **distinguish-immediate-action-from-monitoring**: A team SHOULD evaluate each risk against its agreed risk criteria to decide whether it needs definite action now or is watched, with any plan for a watched risk prepared now and carried out only if its trigger condition occurs (claims: iso-evaluation-decides-action, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-contingent-responses-on-trigger)
- **response-from-team-vocabulary**: A team SHOULD choose each risk's response from its `risk-response-vocabulary`, a defined set of response options, such as avoiding, reducing, sharing or retaining the risk, preparing a contingent plan, or escalating it (claims: iso-treatment-options, prince2-response-categories, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-threat-responses-include-escalation, roam-four-categories)
- **weigh-response-cost-against-benefit**: A team SHOULD choose a risk's response by weighing what it gains toward the objectives against its cost, effort and disadvantages (claims: iso-select-treatment-by-cost-benefit, orange-book-treatment-cost-benefit)
- **record-why-a-risk-is-accepted**: A risk the team accepts SHOULD carry the recorded reason it is accepted (claims: roam-record-acceptance-reason, iso-treatment-plan-names-responsible-and-timing)
- **risk-becomes-issue-when-it-happens**: A risk whose event has happened SHOULD be closed in the risk register and raised as an issue, which needs management action now (claims: prince2-issue-is-event-that-happened, atlassian-raid-issues-need-immediate-attention, pmbok8-issue-already-happened, prince2-risk-status-field, orange-book-contingency-if-risks-crystallise)

### Escalation

- **agree-escalation-criteria**: A team SHOULD agree in advance clear criteria and triggers for when a risk is escalated (claims: orange-book-timely-escalation, orange-book-agreed-triggers, nao-escalation-criteria)
- **escalate-risks-beyond-tolerance**: A risk whose exposure exceeds or threatens the team's `risk-tolerance-threshold` SHOULD be escalated rather than accepted (claims: prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, prince2-probability-impact-grid-example, nao-escalation-criteria, nao-monthly-review-example, orange-book-timely-escalation)
- **escalate-early-without-blame**: A team SHOULD escalate a risk that meets its escalation criteria as early as it can, treating the escalation as good practice and not as failure (claims: prince2-escalation-not-failure, prince2-escalate-when-tolerance-threatened, orange-book-timely-escalation, ptc-escalate-multi-team-risks)

### Tooling

- **keep-risk-scoring-simple**: A team MAY score each risk simply, as its probability multiplied by its impact, rather than with a scoring model that needs excessive interpretation (claims: atlassian-probability-times-impact, ilx-overly-complex-scoring, pmbok8-quantitative-not-always-needed)
- **track-risks-in-the-team-tracker**: A team MAY keep its risk register in the tracker it already works in, as a custom issue type or work type with structured fields such as impact or priority, or as part of an integrated log of risks, actions, decisions, assumptions and issues (claims: prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, jira-work-types-customizable, atlassian-raid-in-jira, iso-record-and-report-outcomes, scrum-controls-risk-by-iteration)
- **flag-project-at-risk**: A team MAY mark a project its risks threaten with a health indicator, such as Linear's on track, at risk or off track, the project health indicator marking the project as a whole and not a single risk (claim: linear-health-at-risk)

## Slots

- `risk-review-interval`: how often, or at which points in its work, the team formally reviews its open risks; it takes a fixed interval such as weekly, fortnightly or monthly, a set of events such as every status meeting, sprint planning or each stage end, continuous review, or a combination of these.
- `risk-response-vocabulary`: the set of response options the team chooses each risk's response from, for threats and for opportunities; it takes a named set such as ISO 31000's treatment options, PRINCE2's response categories, PMBOK 8's threat and opportunity responses or ROAM's resolved, owned, accepted and mitigated, or the team's own list.
- `risk-tolerance-threshold`: the exposure above which a risk is escalated rather than accepted; it takes a value on the team's own scoring scale, such as a probability-times-impact score, or a stated condition such as a cost, time or scope limit, set by those the team escalates to, such as a project board.

## Keeping a risk register

This section is informative: it shows one way to keep the rules, not a required method.

1. Choose where the register lives. A small team can define a Risk issue type in GitHub, which ships task, bug and feature types and allows up to 25 organisation issue types, or a Risk work type in Jira, with structured fields for what the record holds, such as impact, probability, proximity, owner and actionee. PRINCE2 also allows a spreadsheet, a stand-alone register, a tool entry, or one part of an integrated register of risks, actions, decisions, assumptions and issues, the shape a RAID log takes. Put it where the team and its stakeholders already work, so it is seen between reviews.
2. Settle the team's three slot values once: its review interval, its response vocabulary and its tolerance threshold.
3. When anyone spots a risk, at a daily meeting, a status meeting or in passing, add it at once with its own identifier. Write the description as cause, event and effect, check that it is not an existing entry in other words, and record the raiser, the product it concerns and how soon the event is expected. Record an opportunity the same way. Leave out a worry that names no event, and a small task that belongs on the board.
4. Agree its owner, the one person most capable of managing it, checking that person does not already hold too many risks.
5. Evaluate it against the team's criteria. Score it simply if the team scores at all; Atlassian's register multiplies probability by impact. Decide whether it needs action now or is watched with a contingent plan for its trigger, then choose a response from the team's vocabulary by weighing its benefit against its cost: reducing it now, preparing a contingent plan that waits for its trigger, avoiding, sharing or retaining it, or escalating it if its exposure exceeds tolerance under the team's escalation criteria. Accept no risk beyond tolerance instead of escalating it. Name the actionee who will carry the response out. A risk with an owner but no response is not yet handled. When the response is to accept the risk, write down why.
6. Set the status: active or closed, and whether the response actions are complete, ongoing or pending. Keep earlier statuses as the risk's history.
7. At each review the team's interval sets, walk every open risk, update its status and exposure, add new risks, and close what the team agrees is no longer a concern.
8. Escalate a risk as soon as its exposure threatens the tolerance threshold or meets the agreed criteria, without waiting for the next review. A risk that touches several teams is escalated to the level that spans them.
9. When a risk's event happens, close the risk and raise an issue for it, carrying its owner and any contingency plan across.

## Examples

This section is informative; the entries below are illustrations, not a template the guideline requires.

A risk entry kept as a tracker issue, in a team whose response vocabulary is PRINCE2's and whose tolerance threshold is a score above 16:

```markdown
Title: R-014 Payment provider API deprecation may break checkout

Description: Because the payment provider is retiring its v2 API (cause),
checkout calls may start failing after the cut-off (event), stopping all
online sales until we migrate (effect).
Kind: threat
Concerns: checkout service
Raised by: Priya (2026-11-03)
Owner: Sam
Actionee: Lee
Proximity: within the stage
Action: now
Probability: 3  Impact: 5  Score: 15
Response: reduce: migrate to the v3 API this sprint
Status: active; response ongoing
Status history: 2026-11-03 active, response pending; 2026-11-10 active, response ongoing
Next review: sprint review, 2026-11-28, run by Sam
```

An accepted threat in the same register:

```markdown
Title: R-021 Office move may cost one sprint's velocity

Description: Because the team moves office in March (cause), a sprint
may lose two working days (event), slipping one minor feature by a week
(effect).
Kind: threat
Concerns: release plan
Raised by: Omar (2026-11-12)
Owner: Ana
Actionee: Ana
Proximity: within the project
Action: watch (trigger: move date confirmed inside a sprint)
Probability: 4  Impact: 1  Score: 4
Response: accept
Reason accepted: the slip is inside the plan's slack; any mitigation costs more than the delay
Status: active; response complete
Status history: 2026-11-12 active, response pending; 2026-11-14 active, response complete
Next review: sprint review, 2026-11-28, run by Sam
```

An opportunity in the same register, recorded the same way:

```markdown
Title: R-022 Vendor volume discount may cut hosting cost

Description: Because our usage will pass the vendor's next tier (cause),
we may qualify for its volume discount (event), lowering hosting cost by
about a tenth (effect).
Kind: opportunity
Concerns: hosting budget
Raised by: Omar (2026-11-12)
Owner: Ana
Actionee: Ana
Proximity: within the project
Action: now
Response: exploit: move the staging environment to the same account this sprint
Status: active; response ongoing
Status history: 2026-11-12 active, response pending; 2026-11-14 active, response ongoing
Next review: sprint review, 2026-11-28, run by Sam
```

## What a reviewer looks for

This section is informative; the two bars below hold the checklist, and this part covers the rules that take judgement.

- **Significance:** an entry that names no event that might happen, or that is a day-to-day task, falls outside `keep-register-to-significant-risks`; a worry with a clear cause and effect but no event is a concern, not a risk.
- **Ownership:** for `owner-most-capable-of-managing` and `no-owner-holds-too-many-risks`, look at who holds which risks: an owner picked by default, such as the project manager for every entry, or one person holding a large share of the register, is the pattern these rules guard against.
- **Response choice:** for `weigh-response-cost-against-benefit`, look for a response whose cost plainly exceeds the harm it prevents, or a cheap response passed over.
- **Staleness:** an open risk whose status and exposure have not moved across several reviews while the work around it has changed is a sign that `keep-register-up-to-date` and `no-open-risk-without-review` are lapsing.
- **Escalation:** compare each accepted risk's score with the team's `risk-tolerance-threshold`, and look for risks escalated only at a scheduled review after they met the criteria.

## A complete review must establish

- Each SHOULD rule is kept or its departure is recorded: `identify-risks-from-any-source`, `surface-new-risks-continually`, `record-risk-when-identified`, `record-opportunities-as-well-as-threats`, `keep-register-to-significant-risks`, `describe-risk-as-cause-event-effect`, `no-duplicate-risk-entries`, `risk-uniquely-identified`, `risk-names-what-it-concerns`, `risk-names-its-raiser`, `risk-has-active-or-closed-status`, `status-shows-response-progress`, `keep-risk-status-history`, `record-risk-proximity`, `risk-has-single-named-owner`, `owner-most-capable-of-managing`, `no-owner-holds-too-many-risks`, `risk-response-has-an-actionee`, `owned-risk-still-needs-a-response`, `no-open-risk-without-review`, `keep-register-up-to-date`, `risk-review-cadence`, `check-register-at-each-review`, `keep-register-visible-and-shared`, `distinguish-immediate-action-from-monitoring`, `response-from-team-vocabulary`, `weigh-response-cost-against-benefit`, `record-why-a-risk-is-accepted`, `risk-becomes-issue-when-it-happens`, `agree-escalation-criteria`, `escalate-risks-beyond-tolerance`, `escalate-early-without-blame`.
- Each rule that names a slot was checked against the team's setting of it: `risk-review-cadence` against `risk-review-interval`, `response-from-team-vocabulary` against `risk-response-vocabulary`, and `escalate-risks-beyond-tolerance` against `risk-tolerance-threshold`.
- Each MAY rule is noted where it was used: `flag-overdue-risk-reviews`, `keep-risk-scoring-simple`, `track-risks-in-the-team-tracker`, `flag-project-at-risk`.

## A build must establish

- `identify-risks-from-any-source`: risk identification covered sources outside the team's control as well as those within it.
- `surface-new-risks-continually`: the team has recurring points during the work, such as its daily or status meetings, where new risks and impediments are raised.
- `record-risk-when-identified`: each identified risk is in the register, added when it was identified.
- `record-opportunities-as-well-as-threats`: the register can hold opportunities, and an identified opportunity is in it.
- `keep-register-to-significant-risks`: each entry names a specific event that might happen, and no entry is a day-to-day task or a worry with no event.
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
- `owner-most-capable-of-managing`: each owner is the person the team judged most capable of managing the risk.
- `no-owner-holds-too-many-risks`: no owner was allocated more risks than the team judges that person can manage.
- `risk-response-has-an-actionee`: each response names its actionee.
- `owned-risk-still-needs-a-response`: no risk is marked handled on the strength of its owner alone; each handled risk has a chosen, assigned response.
- `no-open-risk-without-review`: every open risk, including one no treatment can reduce, was covered at the latest review, and no risk left review while it was still open.
- `keep-register-up-to-date`: each entry reflects the latest information on its risk, including changes made between reviews.
- `risk-review-cadence`: the team's reviews happen at its `risk-review-interval`, with responsibility defined, inside its normal management flow.
- `check-register-at-each-review`: each review included a check of the register for risks new or changed since the previous review.
- `keep-register-visible-and-shared`: the team and its stakeholders can see the register where they work.
- `flag-overdue-risk-reviews`: where used, a record overdue for update is marked as such.
- `distinguish-immediate-action-from-monitoring`: each risk is marked as needing action now or watched, and a watched risk's plan names its trigger.
- `response-from-team-vocabulary`: each risk's response comes from the team's `risk-response-vocabulary`.
- `weigh-response-cost-against-benefit`: each response was chosen by weighing its benefit against its cost.
- `record-why-a-risk-is-accepted`: each accepted risk records the reason it was accepted.
- `risk-becomes-issue-when-it-happens`: each risk whose event happened is closed and raised as an issue.
- `agree-escalation-criteria`: clear escalation criteria and triggers were agreed before they were needed.
- `escalate-risks-beyond-tolerance`: every risk beyond the team's `risk-tolerance-threshold` was escalated, not accepted.
- `escalate-early-without-blame`: each risk that met the escalation criteria was escalated when it met them, not held for a later review, and no escalation was recorded as a failure.
- `keep-risk-scoring-simple`: where used, scores are probability times impact.
- `track-risks-in-the-team-tracker`: where used, the register is a custom issue or work type with fields, or part of an integrated log.
- `flag-project-at-risk`: where used, a threatened project carries a health indicator.

## Rationale

This section is informative.

A register is only as useful as it is current and owned. The National Audit Office finds that registers need to be up to date and reflect the risks that matter most, and that a lack of accountability leaves no one owning the action; practitioner guidance lists static records, vague or duplicated entries, ignored opportunities, unclear accountability and over-complex scoring as the common failures, and Atlassian warns that a log not kept up has to be rebuilt before it is useful and that logging every small task buries what matters. A risk with one owner, a clear description, a chosen response and a planned review is one somebody will act on; a risk with none of these is just a line in a document.

**Strength.** The rules are recommendations, not requirements, because their sources state them that way: ISO 31000 uses "should", PRINCE2 "recommends" capturing risks in the register and lists the register's fields as recommended content, what is "typically" recorded, and the Orange Book and the NAO give guidance rather than mandates. Several rules rest on PRINCE2 alone, such as the raiser, proximity and owner-load rules. A second check found four claims only partly supported by their quotes: PRINCE2's timing of risk activities, its example tolerance thresholds and its no-blame escalation, and the Open Practice Library's weekly or fortnightly ROAM cadence. None of the rules citing them carries more than SHOULD. Scoring, the tracker and the health and overdue flags are options: the scoring rule rests on a vendor guide and a training provider's view with no study behind either, and the trackers offer custom types and fields rather than a risk record.

**Slots.** No source fixes three values, so each is left to the team. Review intervals vary across the sources: stage ends in PRINCE2, monthly in one NAO-audited programme, weekly or fortnightly for a ROAM board, every status meeting for Atlassian, and continuous or fixed intervals in Kanban. ISO 31000, PRINCE2, PMBOK 8 and ROAM each name a different response set. PRINCE2 shows tolerance thresholds only as numbers a project board may set, and the NAO and the Orange Book ask for agreed criteria without giving any.

**Settled questions.** Several questions earlier left open here for the owner are now settled by the research: which review cadence the rule names, or whether the team sets its own, is the team's own setting of `risk-review-interval`; which response vocabulary the cookbook adopts, ISO 31000's, PRINCE2's, PMBOK 8's or ROAM's, is the team's own setting of `risk-response-vocabulary`; whether opportunities, positive risks, are in this topic's scope is answered by `record-opportunities-as-well-as-threats`; whether a separate actionee is required beside the owner is answered by `risk-response-has-an-actionee`, whose actionee may or may not be the owner; and which tracker mapping a small team is recommended is answered by `track-risks-in-the-team-tracker`, which leaves the mapping an option.

**New practices.** Recording opportunities follows PRINCE2's and PMBOK 8's opportunity responses, ISO 31000's option of taking a risk for an opportunity, and the practitioner warning against registers that hold only threats. That ownership is not a response comes from PTC's account of ROAM, where "owned" is not a final state, and from the PMBOK 8 commentary that an unassigned response is only a wish. Recording why a risk is accepted follows the Open Practice Library's ROAM practice and ISO 31000's treatment plan, which records why an option was chosen. Keeping the register to significant risks follows the NAO, Atlassian's warning about information overload, and the advice to separate risks from mere concerns. Keeping it visible and shared follows the practitioner advice against a register hidden in a folder and Atlassian's transparent record kept in the shared tracker. Escalating early without blame follows PRINCE2's statement that escalation is good practice, not failure, the Orange Book's timely escalation and PTC's escalation of multi-team risks.

**Gaps.** The research found no study measuring how review cadence or scoring, or any other register practice, affects register outcomes; the support is standards and practitioner consensus. No source says in so many words that the risk record is closed at the moment its event becomes an issue; that rule rests on PRINCE2's active-or-closed status and its definition of an issue. ISO 31000 and PRINCE2 were read from third-party copies, PMBOK 8 only through its public errata and a secondary summary, and ROAM through the Open Practice Library and PTC because SAFe's own text was not fetchable. The Scrum Guide prescribes no register and controls risk through short iterations, which is why a Scrum team may keep its register inside its normal tracker.

## References

This section is informative; every reference below is informative, and none is normative.

- ISO/TC 262, *ISO 31000:2018 Risk management — Guidelines* (copy hosted by Universidade de Lisboa): https://fenix.tecnico.ulisboa.pt/downloadFile/1970943312401590/Norma_ISO_31000_EN.pdf
- HM Treasury, *The Orange Book: Management of Risk – Principles and Concepts* (2023): https://assets.publishing.service.gov.uk/media/6453acadc33b460012f5e6b8/HMT_Orange_Book_May_2023.pdf
- AXELOS, *Managing Successful Projects with PRINCE2* (2017; copy hosted by HSE University): https://pm.hse.ru/mirror/pubs/share/562398363.pdf
- Project Management Institute, *PMBOK Guide Eighth Edition errata (second printing)*: https://www.pmi.org/-/media/pmi/documents/public/pdf/pmbok-standards/pg8-errata---second-printing.pdf
- William Meller, *Inside PMBOK 8: Risk Performance Domain* (2026): https://projectmanagementcompass.substack.com/p/inside-pmbok-8-risk-performance-domain
- Will McKinley and Matt Napiorkowski, *ROAM Boards*, Open Practice Library (2021): https://openpracticelibrary.com/practice/roam-boards/
- PTC, *ROAM & Risk Management Under SAFe* (2024): https://www.ptc.com/en/blogs/alm/roam-risk-management
- Ken Schwaber and Jeff Sutherland, *The Scrum Guide* (2020): https://scrumguides.org/scrum-guide.html
- John Coleman and Daniel Vacanti, *The Kanban Guide* (2025): https://kanbanguides.org/english/
- Linear, *Updates*: https://linear.app/docs/initiative-and-project-updates
- GitHub Docs, *Managing issue types in an organization*: https://docs.github.com/en/issues/tracking-your-work-with-issues/configuring-issues/managing-issue-types-in-an-organization
- GitHub Docs, *Managing issue fields in your organization*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields-in-your-organization
- Atlassian Support, *Set up work types in team-managed projects*: https://confluence.atlassian.com/jirasoftwarecloud/set-up-issue-types-in-team-managed-projects-949233753.html
- Atlassian, *What is a Risk Register?*: https://www.atlassian.com/work-management/project-management/risk-register
- Atlassian, *RAID Log Explained*: https://www.atlassian.com/agile/project-management/raid-log
- National Audit Office, *Good practice guide: Overcoming challenges to managing risks in government* (2023): https://www.nao.org.uk/wp-content/uploads/2023/12/overcoming-challenges-to-managing-risks-in-government.pdf
- ILX Group, *The risk register: What to include (and what to avoid)* (2025): https://www.prince2.com/uk/blog/the-risk-register-what-to-include-and-what-to-avoid

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2026-11-24 | Mike Fullerton | Sibling guideline project-record-linking cross-referenced by UUID link |
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: risk-tracking rules written from cited research (30 rules, reviewed in 3 rounds) |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
