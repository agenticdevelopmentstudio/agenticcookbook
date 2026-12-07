---
id: 2b7a1593-48e0-4bbe-8e14-0df7a863628d
title: "Decision Records"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Recording significant decisions when made: context, drivers, options, decider, date, status, consequences; owned, reviewed, indexed and superseded openly."
platforms: []
tags:
  - decision-records
  - adr
  - project-management
  - supersession
  - decision-log
depends-on: []
related:
  - 6a653107-929d-418e-865d-636373a27b02
  - 23e55c7c-c16e-40d1-88a0-4b51148d2660
references:
  - https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
  - https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/introduction.html
  - https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html
  - https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html
  - https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/faq.html
  - https://aws.amazon.com/blogs/architecture/master-architecture-decision-records-adrs-best-practices-for-effective-decision-making/
  - https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
  - https://cloud.google.com/architecture/architecture-decision-records
  - https://www.gov.uk/government/publications/architectural-decision-record-framework/architectural-decision-record-framework
  - https://adr.github.io/
  - https://adr.github.io/madr/
  - https://adr.github.io/adr-templates/
  - https://adr.github.io/adr-tooling/
  - https://raw.githubusercontent.com/npryce/adr-tools/master/README.md
  - https://raw.githubusercontent.com/npryce/adr-tools/master/src/adr-new
  - https://github.com/thomvaill/log4brains
  - https://martinfowler.com/bliki/ArchitectureDecisionRecord.html
  - https://ozimmer.ch/practices/2020/04/27/ArchitectureDecisionMaking.html
  - https://ozimmer.ch/practices/2023/04/03/ADRCreation.html
  - https://ozimmer.ch/practices/2026/09/12/ADRMistakes.html
  - https://engineering.atspotify.com/2020/4/when-should-i-write-an-architecture-decision-record
  - https://github.blog/engineering/architecture-optimization/why-write-adrs
  - https://peps.python.org/pep-0001/
  - https://github.com/rust-lang/rfcs/blob/master/0000-template.md
  - https://www.atlassian.com/team-playbook/plays/daci
  - https://confluence.atlassian.com/doc/decisions-blueprint-339739406.html
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
  - https://support.atlassian.com/jira-software-cloud/docs/link-issues/
  - https://scrumguides.org/scrum-guide.html
  - https://prince2.wiki/management-products/issue-register
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Decision Records

Record each significant decision once, in a short record that states its context, the decision, why it was made, the options that lost, who decided, when, its status and all its consequences, and keep the record where everyone it affects can find it. A later decision that changes an earlier one does not silently contradict it: it is a new record rather than an edit, it names the earlier decision and why it changed, it marks the old one superseded and keeps it in the log, and the old record's status links to its replacement. Each record has an owner, is reviewed before it is accepted, is written when the decision is made on one agreed template, and is listed in an index of a decision log that is started with the work and that the team reviews regularly.

This guideline covers how any delivery team writes, stores, links and supersedes a project or architecture decision record. It does not cover which technical option to choose: a guideline that requires one decision to be recorded, such as [adc.guideline.planning.data.datastore-selection](cookbook:6a653107-929d-418e-865d-636373a27b02), says what to record, and this one says how. Linking between project records in general belongs to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660); this guideline's links are a decision record's links to the decisions it supersedes, to the issues that carry it out and to the code review that checks changes against it.

Each requirement of this guideline is a named rule under `## Rules`, stated with SHOULD, SHOULD NOT or MAY in capitals; no other text of it is a requirement. Following it means keeping each SHOULD rule below or stating why a record departs from it, and noting where a MAY rule is used.

## Rules

### What a record holds

- **record-decisions-with-full-context**: A decision record SHOULD state the context that forced the decision, the forces at play, alongside the decision itself and its consequences; these three are the minimum a record holds. (claims: aws-minimum-context-decision-consequences, aws-faq-solutions-considered, nygard-context-forces, adr-templates-nygard-structure, gds-template-fields, zimmermann-context-underspecified)
- **record-gives-rationale**: A decision record SHOULD give the reason for the decision, not only the decision, since a record without its justification loses its value when circumstances change. (claims: azure-justification-keeps-value, aws-focus-on-reason, aws-intro-unjustified-decision, fowler-brief-rationale, madr-chosen-option-justified, gcp-decision-and-reasons, adr-org-single-decision)
- **record-names-decider**: A decision record SHOULD name who made the decision, as MADR's decision-makers field, the PEP-Delegate header and DACI's Approver do, so the decision-makers are accountable for enforcing it. (claims: madr-decision-makers-field, pep1-delegate-records-decider, daci-single-approver, zimmermann-identify-decision-makers, gcp-authors-and-team, aws-accept-timestamp-stakeholders, gds-template-fields)
- **record-states-decision-drivers**: A decision record SHOULD state its decision drivers explicitly: the requirements, forces and concerns the options were weighed against. (claims: madr-decision-drivers, gcp-key-options, zimmermann-criteria-explicit, nygard-context-forces)
- **alternatives-are-recorded**: A decision record SHOULD list the options that were considered and ruled out, with why each was not chosen. (claims: azure-alternatives-ruled-out, fowler-list-serious-alternatives, madr-considered-options, adr-templates-options-pros-cons, aws-faq-solutions-considered, pep1-alternate-designs, rust-rfc-alternatives-rationale, gcp-key-options, ghblog-alternatives-considered, y-statement-neglected-alternatives, zimmermann-alternatives-not-recorded, zimmermann-rejection-justified, zimmermann-sprint-one-option)
- **no-dummy-alternatives**: A decision record SHOULD NOT list a made-up option that does not work in the given context, presented to make the preferred option shine and to give the impression that several alternatives were evaluated. (claims: zimmermann-dummy-alternative, zimmermann-criteria-reverse-engineered)
- **record-consequences-good-and-bad**: A decision record SHOULD list all the decision's consequences, the costs as well as the benefits, and SHOULD NOT hide them or justify the decision with pros only. (claims: nygard-all-consequences, azure-avoid-hiding-consequences, aws-faq-all-trade-offs, madr-good-and-bad-consequences, rust-rfc-drawbacks, zimmermann-fairy-tale, zimmermann-free-lunch-coupon, zimmermann-no-negative-consequences)

### Form and metadata

- **record-decision-date**: A decision record SHOULD carry the date the decision was made or last updated. (claims: madr-date-field, gds-template-fields, gcp-timestamp, aws-accept-timestamp-stakeholders, pep1-created-date, rust-rfc-start-date)
- **record-status-lifecycle**: A decision record SHOULD carry a status, such as proposed while under discussion, accepted once the team accepts it, or superseded once it is replaced; MADR adds rejected and deprecated. (claims: nygard-status-values, fowler-status-lifecycle, madr-status-values, azure-status-tracking, aws-faq-all-trade-offs, aws-reject-with-reason, gds-template-fields, adr-tooling-pyadr-lifecycle)
- **record-confidence-level**: A decision record MAY state the confidence level of the decision and the changes in context that would trigger the team to re-evaluate it. (claims: azure-confidence-level, fowler-confidence-level, madr-confidence-and-revisit, zimmermann-disclose-confidence)
- **one-decision-per-short-record**: A decision record SHOULD hold one decision and be kept short, a couple of pages at most, rather than growing into multi-page architecture documentation. (claims: nygard-single-decision, nygard-one-or-two-pages, nygard-large-documents-not-kept-up, fowler-short-couple-of-pages, fowler-brevity-single-page, aws-blog-single-decision, adr-org-single-decision, madr-single-decision-and-rationale, azure-pithy-records, azure-split-phases, zimmermann-mega-adr)
- **keep-design-detail-out-of-decision-records**: A decision record SHOULD NOT hold design exploration or detailed design; that belongs in a separate design document or in models and documents made for that purpose. (claims: aws-blog-separate-design, azure-not-design-guides, zimmermann-detail-in-separate-documents)
- **use-one-agreed-template**: A team SHOULD agree on one decision record template and apply it consistently to every record in its log. (claims: gds-template-fields, zimmermann-single-template, zimmermann-template-inconsistent, adr-templates-many-formats, y-statements-leaner)

### When to record and who decides

- **record-significant-decisions-only**: A team SHOULD write a record for each decision of significant impact, a choice that affects the system's structure or key quality attributes or is difficult to reverse, and not for every choice; each team agrees what counts as significant. (claims: azure-only-significant-choices, aws-adr-per-significant-decision, nygard-significant-decisions, gds-ad-definition, spotify-team-defines-significant)
- **record-decision-when-made**: A decision SHOULD be recorded at the time it is made. (claims: ghblog-capture-at-time, zimmermann-do-not-defer)
- **start-decision-log-with-the-work**: A decision log SHOULD be started when the work it covers starts and kept up for that work's lifespan. (claim: azure-start-at-onset)
- **record-rejected-proposals**: A proposal that is rejected SHOULD still be recorded, with the reason for the rejection, so the same question is not reopened. (claims: aws-reject-with-reason, pep1-rejected-recorded, pep1-rejected-ideas-reasoning, madr-status-values)
- **backfill-undocumented-decisions**: When a decision log is started for an existing system, decisions already made but never written down MAY be recorded retroactively, where the data on them is available. (claims: azure-backfill-brownfield, spotify-undocumented-decisions, spotify-peer-review-finds-undocumented, zimmermann-backfill-alternatives-light)
- **match-decision-level-to-scope**: A team SHOULD determine each decision's scope and have the decision made at the decision-making level that scope calls for. (claims: gds-decision-level, daci-single-approver)
- **decision-record-has-an-owner**: A team SHOULD define who owns a decision record: the person who gathers the information and feedback from the people it affects, gets the decision made, and records each later change to it. (claims: aws-adr-ownership, aws-blog-author-owns, aws-preserve-history, daci-driver)
- **review-record-before-acceptance**: A decision record SHOULD be reviewed by the team, or the body that decides it, at least once before it is accepted. (claims: aws-faq-review-before-accepting, gds-submit-for-review, aws-blog-author-owns, log4brains-pull-request-process)

### Where records live

- **store-decision-log-openly-with-history**: A decision log SHOULD be stored openly, where everyone the decisions affect can find it, and in a store that keeps a history of what was changed, who by and when. (claims: azure-stored-openly, aws-central-location, aws-intro-not-captured, gds-share-accessible, nygard-repository-visible, fowler-keep-in-source-repo, gcp-version-control, gcp-wiki-for-access, aws-preserve-history, aws-faq-all-trade-offs, pep1-revision-history, scrum-decisions-visible-in-artifacts, prince2-issue-register-decisions)
- **decision-log-has-an-index**: A decision log SHOULD have an index that lists every decision record in it, reachable from the main page of the project's documentation, so a record can be found as the log grows. (claims: confluence-decision-log-index, aws-central-location, adr-org-decision-log, madr-finding-records-hard, log4brains-searchable, adr-tooling-backstage-search)
- **decision-links-to-its-work**: A decision record SHOULD be linked to the work it affects: the issues that carry it out and the code review that checks changes against it. (claims: aws-reference-in-reviews, aws-code-review-links-adr, madr-confirmation, madr-links-to-issue-systems, ghblog-adr-before-pull-request, github-docs-link-pr-to-issue, jira-link-work-items)
- **review-decision-log-regularly**: A team SHOULD review its decision records regularly, against changes in the context and consequences of each decision. (claims: aws-schedule-reviews, zimmermann-regular-reviews, gds-regular-review)

### Changing a decision

- **acknowledge-contradicted-decisions**: When a team changes or reverses a recorded decision, it SHOULD propose the change as a new record that names the earlier decision and the reason it changed and that, once accepted, supersedes the old one, so the earlier one is not contradicted unknowingly. (claims: gcp-include-previous-decision, aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, azure-stored-openly, pep1-superseded-by-replaces)
- **supersede-never-edit-accepted-records**: An accepted decision record SHOULD NOT be edited to change its decision; only its status is updated. (claims: aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, fowler-status-lifecycle, fowler-short-couple-of-pages, log4brains-immutable-status-changes, pep1-historical-document, adr-tools-supersede-command)
- **superseded-record-links-to-replacement**: When one record supersedes another, the superseded record's status SHOULD link to its replacement. (claims: nygard-status-values, fowler-status-lifecycle, madr-status-values, aws-blog-link-superseded, azure-append-only-supersede, adr-tools-supersede-command, adr-tools-reverse-link, pep1-superseded-by-replaces)
- **keep-superseded-records-in-log**: A superseded decision record SHOULD be kept in the decision log, marked superseded, rather than deleted. (claims: nygard-keep-superseded, aws-preserve-history, pep1-historical-document, pep1-resolution-link, log4brains-immutable-status-changes)

## Writing a decision record

This section is informative: it shows one way to keep the rules, not a required method.

1. Start the decision log when the work starts, and record each decision when it is made. Decide whether the choice is significant: it shapes the system's structure or key quality attributes, or it would be hard to reverse. Spotify leaves each team to agree what counts as significant. Determine the decision's scope and who decides at that level, and name the record's owner.
2. Pick one template and keep to it. Nygard's has Title, Status, Context, Decision and Consequences. MADR adds decision drivers, the considered options with their good and bad consequences, the chosen option with its justification, and a decision-makers field. A Y-statement puts the context, the concern, the chosen option, the rejected options, the quality achieved and the accepted downside in one sentence, and its author, Zimmermann, argues it is leaner than Nygard's five sections.
3. Fill in the context, the decision, the rationale, the options that lost and why, the decision-makers, the date, the status and every consequence, good and bad. Add a confidence level and what would trigger a revisit where it helps. State the decision drivers the options were weighed against.
4. Keep the record to one decision and a page or two. Explore the design in a separate document and link to it.
5. Store it with the log, openly, and link it to the issues that carry it out. On GitHub a pull request links to an issue by a supported keyword in the pull request's description or in a commit message. Jira links work items to connect work and surface dependencies across teams and spaces. List the record in the log's index.
6. Have the team review the record at least once before it is accepted; log4brains runs the review as a pull request. Share the record once it is reviewed, so the people it affects hear of it.
7. When a decision changes, write a new record. Name the old record in the new one, say why the decision changed, mark the old one superseded with a link to the new record, and keep it in the log. adr-tools creates the new record flagged as superseding the old one and changes the old one's status to say it is superseded by the new one; PEPs carry the same pair as the `Superseded-By` and `Replaces` headers.
8. Review the log regularly, and supersede any record whose context or consequences have changed.

Tools that keep a log: adr-tools creates and links records in the repository; log4brains publishes them as a static website, where only a record's status changes; Confluence's Decisions blueprint creates an index page that lists all the decisions in a space as its decision log; a Backstage plugin explores and searches records in a developer portal.

## Examples

This section is informative; its records are illustrations, not templates the guideline requires.

A superseded record, marked under its heading:

```markdown
# 7. Keep session data in the database

Status: superseded by [12. Keep session data in a shared cache](0012-session-cache.md)
Date: 2026-03-02
```

The record that replaces it:

```markdown
# 12. Keep session data in a shared cache

Status: accepted
Date: 2026-11-10
Owner: platform architect
Decision-makers: platform team lead
Supersedes: [7. Keep session data in the database](0007-session-database.md)
Reviewed: platform team review, 2026-11-08
Links: issue #482, pull request #497

## Context
Session reads now dominate database load at peak traffic.
Record 7 kept sessions in the database; that load is why the decision changes.

## Decision drivers
- Read-after-write consistency for sessions.
- Database load at peak traffic.

## Considered options
- Shared cache: chosen; adds an operated component.
- Database with read replicas: rejected; replication lag breaks read-after-write for sessions.

## Decision
Session data moves to a shared cache.
It is the only option that keeps read-after-write consistency while taking session reads off the database.

## Consequences
- Good: database load at peak falls.
- Bad: the team now runs and monitors a cache cluster.
```

A Y-statement of the same decision: "In the context of the web shop service, facing the need to keep user session data consistent and current across instances, we decided for a shared cache and against database replicas, to achieve read-after-write consistency, accepting that the team operates one more component."

## What a reviewer looks for

Checks that every significant decision has a record, and that each record states its context, the decision, its rationale and all its consequences, the costs included. Checks that a record names its decider, carries a date and a status, lists the options that lost with why, and lists no made-up option. Checks that each record holds one decision and stays short, that rejected proposals are recorded with their reason, and that the log is stored openly with history and linked to the work. Checks that no decision contradicts an earlier one without a new record that names it and why it changed, that no accepted record was edited to change its decision, and that each superseded record's status links to its replacement and the record stays in the log. Checks that each record states its decision drivers, keeps design detail out, follows the team's one template, has an owner, was reviewed before acceptance and was written when the decision was made by the level its scope calls for, and that the log was started with the work it covers, has an index and is reviewed regularly.

## A complete review must establish

- Each SHOULD rule is kept or its departure is stated: `record-decisions-with-full-context`, `record-gives-rationale`, `record-names-decider`, `record-states-decision-drivers`, `alternatives-are-recorded`, `no-dummy-alternatives`, `record-consequences-good-and-bad`, `record-decision-date`, `record-status-lifecycle`, `one-decision-per-short-record`, `keep-design-detail-out-of-decision-records`, `use-one-agreed-template`, `record-significant-decisions-only`, `record-decision-when-made`, `start-decision-log-with-the-work`, `record-rejected-proposals`, `match-decision-level-to-scope`, `decision-record-has-an-owner`, `review-record-before-acceptance`, `store-decision-log-openly-with-history`, `decision-log-has-an-index`, `decision-links-to-its-work`, `review-decision-log-regularly`, `acknowledge-contradicted-decisions`, `supersede-never-edit-accepted-records`, `superseded-record-links-to-replacement`, `keep-superseded-records-in-log`.
- Each MAY rule is noted where it was used: `record-confidence-level`, `backfill-undocumented-decisions`.

## A build must establish

- `record-decisions-with-full-context`: each record states the context, the decision and its consequences.
- `record-gives-rationale`: each record gives the reason for its decision.
- `record-names-decider`: each record names who made the decision.
- `record-states-decision-drivers`: each record states the drivers its options were weighed against.
- `alternatives-are-recorded`: each record lists the options ruled out, with why each lost.
- `no-dummy-alternatives`: no record lists a made-up option that does not work in its context.
- `record-consequences-good-and-bad`: each record lists its costs as well as its benefits.
- `record-decision-date`: each record carries the date it was made or last updated.
- `record-status-lifecycle`: each record carries a status.
- `record-confidence-level`: where used, the record states its confidence and what would trigger a revisit.
- `one-decision-per-short-record`: each record holds one decision and is a couple of pages at most.
- `keep-design-detail-out-of-decision-records`: no record holds design exploration or detailed design.
- `use-one-agreed-template`: every record in the log follows the one template the team agreed.
- `record-significant-decisions-only`: a record exists for each significant decision, and the team's meaning of significant is agreed.
- `record-decision-when-made`: each record was written when its decision was made.
- `start-decision-log-with-the-work`: the log was started when the work it covers started and has been kept up since.
- `record-rejected-proposals`: each rejected proposal is recorded with its reason.
- `backfill-undocumented-decisions`: where used, past decisions recorded retroactively are ones whose data was available.
- `match-decision-level-to-scope`: each record's decision-makers are the decision-making level that the scope of its decision, as its context describes it, calls for.
- `decision-record-has-an-owner`: each record has an owner.
- `review-record-before-acceptance`: each accepted record was reviewed at least once before it was accepted.
- `store-decision-log-openly-with-history`: the log is stored openly, in a store that keeps its history.
- `decision-log-has-an-index`: the log has an index listing every record, reachable from the project documentation's main page.
- `decision-links-to-its-work`: each record links to the issues and code review that carry it out.
- `review-decision-log-regularly`: the log is reviewed on a regular schedule.
- `acknowledge-contradicted-decisions`: each changed or reversed decision is a new record that supersedes the earlier one once accepted and names the earlier decision and why it changed.
- `supersede-never-edit-accepted-records`: no accepted record was edited to change its decision; only its status was updated.
- `superseded-record-links-to-replacement`: each superseded record's status links to its replacement.
- `keep-superseded-records-in-log`: each superseded record is still in the log, marked superseded.

## Rationale

This section is informative.

A decision made without a recorded justification leaves people unsure why it was made, so the same topic is discussed again, and a decision that is never recorded is likely to be forgotten, debated again or changed later in a way that unknowingly contradicts it. That is why a record keeps the context, the decision and its consequences, and why the rationale, the drivers and the losing options go in: each is what a later reader needs to understand why the decision was made. It is also why a changed decision names the one it changes and the reason. Brevity matters most to Fowler, who keeps a record short, typically a single page, so a record holds one decision and leaves design detail to other documents. AWS, Microsoft, Google Cloud, Nygard, Fowler and PEP 1 all keep the earlier decision visible, and PEP 1 alone states its supersession header as a must, within its own process. The exception is Zimmermann, who allows outdated records to be marked superseded or even deleted from the log.

The rules are recommendations because the sources that state these practices state them as recommendations. AWS and Fowler write "should" (`aws-immutable-after-accept-or-reject`, `fowler-status-lifecycle`), Microsoft writes plain imperatives inside advisory guidance (`azure-append-only-supersede`), and Nygard writes that a reversed record "may be marked" superseded (`nygard-status-values`); only PEP 1 says "must", for its Replaces header and only inside its own process (`pep1-superseded-by-replaces`). The templates differ as well: Nygard's original record and the GOV.UK template have no alternatives section. Immutability is a recommendation too: PEP 1 says only that a resolved PEP is in general no longer substantially modified, while Microsoft, AWS and Fowler keep accepted records unchanged.

The sources fix no interval for reviewing the log: AWS schedules regular review meetings, and GOV.UK and Zimmermann say only that reviews are regular. The PMBOK Guide, ISO 21502, ISO 31000, the official PRINCE2 text, SAFe, LeSS, the Kanban Guide and Linear's documentation were not read for this topic; the Scrum Guide and a secondary PRINCE2 source speak to decisions being visible and registered, not to decision records.

## References

This section is informative; every reference below is informative, and none is normative.

- Michael Nygard, *Documenting Architecture Decisions* (Cognitect, 2011): https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- AWS Prescriptive Guidance, *Introduction*: https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/introduction.html
- AWS Prescriptive Guidance, *ADR process*: https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html
- AWS Prescriptive Guidance, *Best practices*: https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html
- AWS Prescriptive Guidance, *FAQ*: https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/faq.html
- AWS Architecture Blog, *Master architecture decision records (ADRs)* (2025): https://aws.amazon.com/blogs/architecture/master-architecture-decision-records-adrs-best-practices-for-effective-decision-making/
- Microsoft Azure Well-Architected, *Maintain an architecture decision record (ADR)*: https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
- Google Cloud, *Architecture decision records overview* (2024): https://cloud.google.com/architecture/architecture-decision-records
- GOV.UK, *Architectural Decision Record Framework*: https://www.gov.uk/government/publications/architectural-decision-record-framework/architectural-decision-record-framework
- ADR GitHub organization, *Architectural Decision Records*, *ADR Templates* and *Decision Capturing Tools*: https://adr.github.io/, https://adr.github.io/adr-templates/, https://adr.github.io/adr-tooling/
- MADR, *Markdown Architectural Decision Records*: https://adr.github.io/madr/
- Nat Pryce, adr-tools README and `adr-new`: https://raw.githubusercontent.com/npryce/adr-tools/master/README.md, https://raw.githubusercontent.com/npryce/adr-tools/master/src/adr-new
- log4brains: https://github.com/thomvaill/log4brains
- Martin Fowler, *Architecture Decision Record*: https://martinfowler.com/bliki/ArchitectureDecisionRecord.html
- Olaf Zimmermann, *Architectural Decisions — The Making Of* (2020): https://ozimmer.ch/practices/2020/04/27/ArchitectureDecisionMaking.html
- Olaf Zimmermann, *How to create Architectural Decision Records (ADRs) — and how not to* (2023): https://ozimmer.ch/practices/2023/04/03/ADRCreation.html
- Olaf Zimmermann, *Ten Common Mistakes in Architectural Decision Records (ADRs)* (2026): https://ozimmer.ch/practices/2026/09/12/ADRMistakes.html
- Spotify Engineering, *When Should I Write an Architecture Decision Record* (2020): https://engineering.atspotify.com/2020/4/when-should-i-write-an-architecture-decision-record
- Eli Perkins, *Why Write ADRs* (The GitHub Blog, 2020): https://github.blog/engineering/architecture-optimization/why-write-adrs
- PEP 1, *PEP Purpose and Guidelines*: https://peps.python.org/pep-0001/
- Rust RFC template: https://github.com/rust-lang/rfcs/blob/master/0000-template.md
- Atlassian Team Playbook, *DACI: a decision-making framework*: https://www.atlassian.com/team-playbook/plays/daci
- Atlassian Confluence, *Decisions Blueprint*: https://confluence.atlassian.com/doc/decisions-blueprint-339739406.html
- GitHub Docs, *Linking a pull request to an issue*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
- Atlassian Support, *Link work items*: https://support.atlassian.com/jira-software-cloud/docs/link-issues/
- Ken Schwaber and Jeff Sutherland, *The Scrum Guide* (2020): https://scrumguides.org/scrum-guide.html
- Frank Turley, *Issue register* (prince2.wiki): https://prince2.wiki/management-products/issue-register

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: decision-records rules written from cited research, reviewed in 2 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
