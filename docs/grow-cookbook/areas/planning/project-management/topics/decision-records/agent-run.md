I replaced both research files for decision-records. The required validation line prints "✓ Research passed."

Before validating, I checked every quote against the saved source text with an inline python one-liner. All of them match verbatim. I fixed the curly quotes and apostrophes to match each source exactly, and kept the markdown emphasis in the Rust quote (`*not*`).

Files:
- cookbook/guidelines/planning/project-management/decision-records/research/research.json
- cookbook/guidelines/planning/project-management/decision-records/research/research.md

Claims per question (136 in total):
- best-practices: 23. This includes acknowledge-contradicted-decisions-prior.
- known-solutions: 40
- platform-guidelines: 53
- experts-view: 20

Verdicts:
- record-decisions-with-full-context, supported: aws-minimum-context-decision-consequences, aws-faq-solutions-considered, nygard-context-forces, adr-templates-nygard-structure, gds-template-fields, zimmermann-context-underspecified
- capture-rationale-alternatives-and-decider, supported: azure-justification-keeps-value, aws-focus-on-reason, aws-intro-unjustified-decision, fowler-brief-rationale, madr-chosen-option-justified, gcp-decision-and-reasons, adr-org-single-decision
- decision-has-rationale-and-decider, supported: madr-decision-makers-field, pep1-delegate-records-decider, daci-single-approver, zimmermann-identify-decision-makers, gcp-authors-and-team, aws-accept-timestamp-stakeholders, gds-template-fields
- alternatives-are-recorded, supported: azure-alternatives-ruled-out, fowler-list-serious-alternatives, madr-considered-options, adr-templates-options-pros-cons, aws-faq-solutions-considered, pep1-alternate-designs, rust-rfc-alternatives-rationale, gcp-key-options, ghblog-alternatives-considered, y-statement-neglected-alternatives, zimmermann-alternatives-not-recorded, zimmermann-rejection-justified, zimmermann-sprint-one-option
- no-dummy-alternatives, supported: zimmermann-dummy-alternative, zimmermann-criteria-reverse-engineered. Both are from one expert.
- record-consequences-good-and-bad, supported: nygard-all-consequences, azure-avoid-hiding-consequences, aws-faq-all-trade-offs, madr-good-and-bad-consequences, rust-rfc-drawbacks, zimmermann-fairy-tale, zimmermann-free-lunch-coupon, zimmermann-no-negative-consequences
- record-decision-date, supported: madr-date-field, gds-template-fields, gcp-timestamp, aws-accept-timestamp-stakeholders, pep1-created-date, rust-rfc-start-date
- record-status-lifecycle, supported: nygard-status-values, fowler-status-lifecycle, madr-status-values, azure-status-tracking, aws-faq-all-trade-offs, aws-reject-with-reason, gds-template-fields, adr-tooling-pyadr-lifecycle
- one-decision-per-short-record, supported: nygard-single-decision, nygard-one-or-two-pages, nygard-large-documents-not-kept-up, fowler-short-couple-of-pages, fowler-brevity-single-page, aws-blog-single-decision, adr-org-single-decision, madr-single-decision-and-rationale, azure-pithy-records, azure-split-phases, zimmermann-mega-adr
- record-significant-decisions-only, supported: azure-only-significant-choices, aws-adr-per-significant-decision, nygard-significant-decisions, gds-ad-definition, spotify-team-defines-significant
- record-rejected-proposals, supported: aws-reject-with-reason, pep1-rejected-recorded, pep1-rejected-ideas-reasoning, madr-status-values
- record-confidence-level, supported at MAY: azure-confidence-level, fowler-confidence-level, madr-confidence-and-revisit, zimmermann-disclose-confidence
- decisions-findable-and-linked, supported: azure-stored-openly, aws-central-location, aws-intro-not-captured, gds-share-accessible, nygard-repository-visible, fowler-keep-in-source-repo, gcp-version-control, gcp-wiki-for-access, aws-preserve-history, aws-faq-all-trade-offs, pep1-revision-history, scrum-decisions-visible-in-artifacts, prince2-issue-register-decisions
- decision-links-to-its-work, supported: aws-reference-in-reviews, aws-code-review-links-adr, madr-confirmation, madr-links-to-issue-systems, ghblog-adr-before-pull-request, github-docs-link-pr-to-issue, jira-link-work-items
- acknowledge-contradicted-decisions, contradicted. The rule says MUST and the sources support SHOULD: acknowledge-contradicted-decisions-prior, aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, azure-stored-openly, aws-blog-link-superseded, gcp-include-previous-decision, nygard-status-values, fowler-status-lifecycle, pep1-superseded-by-replaces
- supersede-never-edit-accepted-records, supported: aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, fowler-status-lifecycle, fowler-short-couple-of-pages, log4brains-immutable-status-changes, pep1-historical-document, adr-tools-supersede-command
- supersession-links-both-ways, supported: nygard-status-values, fowler-status-lifecycle, madr-status-values, aws-blog-link-superseded, azure-append-only-supersede, adr-tools-supersede-command, adr-tools-reverse-link, pep1-superseded-by-replaces
- backfill-undocumented-decisions, supported at MAY: azure-backfill-brownfield, spotify-undocumented-decisions, spotify-peer-review-finds-undocumented, zimmermann-backfill-alternatives-light
- decision-record-has-an-owner, new (SHOULD): aws-adr-ownership, aws-blog-author-owns, aws-preserve-history, daci-driver
- review-record-before-acceptance, new (SHOULD): aws-faq-review-before-accepting, gds-submit-for-review, aws-blog-author-owns, log4brains-pull-request-process
- record-states-decision-drivers, new (SHOULD): madr-decision-drivers, gcp-key-options, zimmermann-criteria-explicit, nygard-context-forces
- record-decision-when-made, new (SHOULD): ghblog-capture-at-time, zimmermann-do-not-defer, azure-start-at-onset
- use-one-agreed-template, new (SHOULD): gds-template-fields, zimmermann-single-template, zimmermann-template-inconsistent, adr-templates-many-formats, y-statements-leaner
- decision-log-has-an-index, new (SHOULD): confluence-decision-log-index, aws-central-location, adr-org-decision-log, madr-finding-records-hard, log4brains-searchable, adr-tooling-backstage-search
- keep-design-detail-out-of-decision-records, new (SHOULD): aws-blog-separate-design, azure-not-design-guides, zimmermann-detail-in-separate-documents
- keep-superseded-records-in-log, new (SHOULD): nygard-keep-superseded, aws-preserve-history, pep1-historical-document, pep1-resolution-link, log4brains-immutable-status-changes, zimmermann-supersede-or-delete. Zimmermann's "or even delete" aside is the one source against it, and research.md says so.
- match-decision-level-to-scope, new (SHOULD): gds-decision-level, daci-single-approver
- review-decision-log-regularly, new (SHOULD): aws-schedule-reviews, zimmermann-regular-reviews, gds-regular-review. The sources fix no interval.

Other points:
- There are no slots and no splits, so `open_questions` is `[]`.
- Neither file names a team or a specialist.
- research.md ends with a `## Verdicts` section after the four required headings.
- Nothing was committed, as the task did not ask for it.
