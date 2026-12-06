I wrote both research files for `risk-tracking`, and cookr validate --research prints "Research passed." Every rule gets a verdict, and none needed a `-prior` claim. Nothing is committed.

Files:
- cookbook/guidelines/planning/project-management/risk-tracking/research/research.json
- cookbook/guidelines/planning/project-management/risk-tracking/research/research.md

Claims per question (95 in all):
- best-practices: 17
- known-solutions: 20
- platform-guidelines: 33
- experts-view: 25

I checked every quote against the text of the page I fetched, except the two GitHub Docs quotes; those were fetched with WebFetch and no copy was saved to check against.

Verdicts

Rules 1 to 30, all `supported` at their stated strength:
- risk-identification-and-attention-flagging: supported. iso-identify-risks-whatever-their-source, prince2-capture-risks-when-identified
- surface-new-risks-continually: supported. scrum-daily-identifies-impediments, pmbok8-monitoring-never-stops, ptc-continuous-roam, atlassian-review-register-every-status-meeting
- record-risk-when-identified: supported. prince2-capture-risks-when-identified, prince2-entries-made-when-identified, atlassian-raid-document-as-they-occur
- describe-risk-as-cause-event-effect: supported. prince2-risk-description-cause-event-effect, ilx-vague-or-duplicated-risks
- no-duplicate-risk-entries: supported. ilx-vague-or-duplicated-risks, roam-eliminate-duplicates
- risk-uniquely-identified: supported. prince2-risk-identifier-unique, prince2-risk-refers-to-product, atlassian-risk-register-components
- link-concerns-to-related-elements: supported. prince2-risk-refers-to-product, orange-book-register-holds-owners-and-links
- concern-has-status-and-raiser: supported. prince2-risk-author-field, prince2-capture-risks-when-identified
- risk-has-active-or-closed-status: supported. prince2-risk-status-field, atlassian-raid-columns, ptc-resolved-no-longer-a-concern
- status-shows-response-progress: supported. prince2-risk-refers-to-product, ilx-current-status
- keep-risk-status-history: supported. prince2-register-records-status-and-history, linear-update-history
- record-risk-proximity: supported. prince2-proximity-field
- risk-has-single-named-owner: supported. prince2-single-risk-owner, roam-single-owner, atlassian-risk-ownership, atlassian-raid-owner-per-entry, nao-clear-ownership, nao-lack-of-ownership, nao-clarity-of-ownership-complex-risks, ilx-lack-of-accountability, orange-book-first-line-ownership
- owner-most-capable-of-managing: supported. prince2-owner-and-actionee-agreed, atlassian-risk-ownership
- no-owner-holds-too-many-risks: supported. prince2-owner-and-actionee-agreed
- risk-response-has-an-actionee: supported. prince2-risk-actionee, iso-treatment-plan-names-responsible-and-timing, ilx-owner-and-actionee, pmbok8-unassigned-response-is-a-wish
- no-concern-open-without-review: supported. iso-untreatable-risk-kept-under-review, orange-book-regularly-reviewed, orange-book-continuous-monitoring, pmbok8-monitoring-never-stops, kanban-items-managed-actively
- keep-register-up-to-date: supported. nao-registers-up-to-date, nao-living-documents, atlassian-register-kept-current, atlassian-raid-stale-log
- risk-review-cadence: supported. prince2-risk-timing-set-in-approach, iso-monitoring-planned-with-responsibilities, orange-book-risk-integral-to-decisions, atlassian-regular-risk-meeting, atlassian-raid-document-as-they-occur, ilx-static-records, kanban-review-active-items, nao-monthly-review-example
- check-register-at-each-review: supported. prince2-review-register-at-progress-reviews, atlassian-review-register-every-status-meeting
- flag-overdue-risk-reviews: supported. linear-overdue-updates-flagged
- distinguish-immediate-action-from-monitoring: supported. iso-evaluation-decides-action, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-contingent-responses-on-trigger
- risk-response-triage: supported. iso-treatment-options, prince2-response-categories, prince2-reduce-is-action-now, prince2-contingent-plans-wait, pmbok8-threat-responses-include-escalation, roam-four-categories
- weigh-response-cost-against-benefit: supported. iso-select-treatment-by-cost-benefit, orange-book-treatment-cost-benefit
- agree-escalation-criteria: supported. orange-book-timely-escalation, orange-book-agreed-triggers, nao-escalation-criteria
- escalate-risks-beyond-tolerance: supported. prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, nao-escalation-criteria, nao-monthly-review-example, orange-book-timely-escalation
- risk-becomes-issue-when-it-happens: supported. prince2-issue-is-event-that-happened, atlassian-raid-issues-need-immediate-attention, pmbok8-issue-already-happened, prince2-risk-status-field, orange-book-contingency-if-risks-crystallise
  - No source says in so many words to close the risk record at that point; that step rests on PRINCE2's active-or-closed status. This is noted in limitations.
- keep-risk-scoring-simple: supported. atlassian-probability-times-impact, ilx-overly-complex-scoring, pmbok8-quantitative-not-always-needed
- track-risks-in-the-team-tracker: supported. prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, jira-work-types-customizable, atlassian-raid-in-jira, iso-record-and-report-outcomes, scrum-controls-risk-by-iteration
- flag-project-at-risk: supported. linear-health-at-risk

New practices no rule covers, all at SHOULD:
- record-opportunities-as-well-as-threats: new. prince2-response-categories, prince2-risk-description-cause-event-effect, iso-treatment-options, ilx-ignoring-opportunities, pmbok8-threat-responses-include-escalation
- escalate-early-without-blame: new. prince2-escalation-not-failure, orange-book-timely-escalation, ptc-escalate-multi-team-risks
- owned-risk-still-needs-a-response: new. ptc-owned-not-final, pmbok8-unassigned-response-is-a-wish
- record-why-a-risk-is-accepted: new. roam-record-acceptance-reason, iso-treatment-plan-names-responsible-and-timing
- keep-register-to-significant-risks: new. nao-registers-up-to-date, nao-living-documents, atlassian-raid-information-overload, pmbok8-separate-risks-from-concerns
- keep-register-visible-and-shared: new. ilx-register-visible-and-discussed, atlassian-register-transparent-record, atlassian-raid-in-jira

Values no source fixes, recorded as slots:
- risk-review-interval: slot. prince2-risk-timing-set-in-approach, nao-monthly-review-example, roam-weekly-or-biweekly, kanban-review-active-items, atlassian-review-register-every-status-meeting
- risk-response-vocabulary: slot. iso-treatment-options, prince2-response-categories, pmbok8-threat-responses-include-escalation, roam-four-categories
- risk-tolerance-threshold: slot. prince2-probability-impact-grid-example, nao-escalation-criteria, orange-book-timely-escalation

There are no splits, so `open_questions` is empty.

Limitations recorded in research.json:
- ISO 31000 and PRINCE2 were read from copies hosted by universities, not from iso.org or AXELOS.
- The PMBOK 8 core text is paywalled. PMI's published errata and a Substack summary stand in for it, and the summary is flagged as secondary.
- ROAM is cited from the Open Practice Library and PTC, because SAFe's own ROAM text was not publicly fetchable.
