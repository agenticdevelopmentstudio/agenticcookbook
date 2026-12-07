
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

