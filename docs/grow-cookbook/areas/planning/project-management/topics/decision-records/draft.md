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
summary: "Record each significant decision once, owned and reviewed: context, drivers, options, rationale, decider, date, status, consequences; supersede, never edit."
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
  - https://docs.cloud.google.com/architecture/architecture-decision-records
  - https://www.gov.uk/government/publications/architectural-decision-record-framework/architectural-decision-record-framework
  - https://raw.githubusercontent.com/adr/madr/main/template/adr-template.md
  - https://raw.githubusercontent.com/adr/madr/main/template/adr-template-minimal.md
  - https://adr.github.io/madr/
  - https://adr.github.io/
  - https://adr.github.io/adr-templates/
  - https://adr.github.io/adr-tooling/
  - https://github.com/npryce/adr-tools
  - https://github.com/thomvaill/log4brains
  - https://martinfowler.com/bliki/ArchitectureDecisionRecord.html
  - https://ozimmer.ch/practices/2023/04/03/ADRCreation.html
  - https://ozimmer.ch/practices/2026/09/12/ADRMistakes.html
  - https://ozimmer.ch/practices/2020/04/27/ArchitectureDecisionMaking.html
  - https://engineering.atspotify.com/2020/04/when-should-i-write-an-architecture-decision-record
  - https://github.blog/engineering/architecture-optimization/why-write-adrs
  - https://peps.python.org/pep-0001/
  - https://github.com/rust-lang/rfcs/blob/master/0000-template.md
  - https://www.atlassian.com/team-playbook/plays/daci
  - https://confluence.atlassian.com/doc/decisions-blueprint-339739406.html
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
  - https://support.atlassian.com/jira-software-cloud/docs/link-issues/
  - https://scrumguides.org/scrum-guide.html
  - https://prince2.wiki/management-products/issue-register
  - https://www.atlassian.com/software/confluence/templates/decision
  - https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html
  - https://github.com/socadk/design-practice-repository/blob/master/artifact-templates/DPR-ArchitecturalDecisionRecordYForm.md
  - https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records
  - https://raw.githubusercontent.com/joelparkerhenderson/architecture-decision-record/main/README.md
  - https://www.rfc-editor.org/rfc/rfc7322.txt
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Decision Records

Record each significant decision once, at the time it is made, in a short record that states its context, its decision drivers, the decision, why it was made, the options that lost, who decided, when, its status and all its consequences, and keep the record where everyone it affects can find it. Give each record an owner, review it before it is accepted, keep the log indexed and review it regularly. A later decision that changes an earlier one never silently contradicts it: it is a new record rather than an edit, it includes the previous decision and why it changed, the two records link to each other with the old one marked superseded, and the old record stays in the log.

This guideline covers how any delivery team writes, stores, links and supersedes a project or architecture decision record. It does not cover which technical option to choose: a guideline that requires one decision to be recorded, such as [adc.guideline.planning.data.datastore-selection](cookbook:6a653107-929d-418e-865d-636373a27b02), says what to record, and this one says how. Linking between project records in general belongs to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660); only the links between a decision and the decisions it supersedes are this guideline's. Following it means keeping every MUST rule below and keeping each SHOULD rule or stating why a record departs from it. This version has no MUST rule, and its MAY rules are options. `## Rules` is the normative part; the reviewer and build parts restate the rules as checks, and every other part is informative.

## Rules

### What a record holds

- **record-decisions-with-full-context**: A decision record SHOULD state the context that forced the decision, the forces at play, alongside the decision itself and its consequences; these three are the minimum a record holds. (claims: aws-minimum-context-decision-consequences, nygard-context-forces, adr-templates-nygard-structure, gds-template-fields, zimmermann-context-underspecified)
- **record-states-rationale**: A decision record SHOULD give the reason for the decision, not only the decision, since a record without its justification loses its value when circumstances change. (claims: azure-justification-keeps-value, aws-focus-on-reason, aws-intro-unjustified-decision, fowler-brief-rationale, madr-chosen-option-justified, gcp-decision-and-reasons, adr-org-single-decision)
- **record-names-decider**: A decision record SHOULD name who made the decision, as MADR's decision-makers field, the PEP-Delegate header and DACI's Approver do, so the decision-makers are accountable for enforcing it. (claims: madr-decision-makers-field, pep1-delegate-records-decider, daci-single-approver, zimmermann-identify-decision-makers, gcp-authors-and-team, aws-accept-timestamp-stakeholders)
- **record-states-decision-drivers**: A decision record SHOULD state its decision drivers, the main requirements and concerns its options are weighed against, as explicit criteria rather than criteria reverse-engineered solely from the properties of the preferred option. (claims: madr-decision-drivers, gcp-key-options, zimmermann-criteria-explicit, zimmermann-criteria-reverse-engineered, nygard-context-forces)
- **record-decision-date**: A decision record SHOULD carry the date the decision was made or last updated. (claims: madr-date-field, gcp-timestamp, aws-accept-timestamp-stakeholders, pep1-created-date, rust-rfc-start-date)
- **record-status-lifecycle**: A decision record SHOULD carry a status, such as proposed while under discussion, accepted once the team accepts it, or superseded once it is replaced; MADR adds rejected and deprecated. (claims: fowler-status-lifecycle, nygard-status-values, madr-status-values, azure-status-tracking, aws-faq-all-trade-offs, adr-tooling-pyadr-lifecycle)
- **record-confidence-level**: A decision record MAY state the confidence level of the decision and the changes in context that would trigger the team to re-evaluate it. (claims: fowler-confidence-level, azure-confidence-level, madr-confidence-and-revisit, zimmermann-disclose-confidence)

### Options and consequences

- **alternatives-are-recorded**: A decision record SHOULD list the options that were considered and ruled out, with why each was not chosen. (claims: azure-alternatives-ruled-out, fowler-list-serious-alternatives, madr-considered-options, adr-templates-options-pros-cons, aws-faq-solutions-considered, pep1-alternate-designs, rust-rfc-alternatives-rationale, gcp-key-options, ghblog-alternatives-considered, y-statement-neglected-alternatives, zimmermann-alternatives-not-recorded, zimmermann-rejection-justified, zimmermann-sprint-one-option)
- **no-dummy-alternatives**: A decision record SHOULD NOT list a made-up option that does not work in the given context, presented to make the preferred option shine and to give the impression that several alternatives were evaluated. (claim: zimmermann-dummy-alternative)
- **record-consequences-good-and-bad**: A decision record SHOULD list all the decision's consequences, the costs as well as the benefits, and SHOULD NOT hide them or justify the decision with pros only. (claims: nygard-all-consequences, azure-avoid-hiding-consequences, aws-faq-all-trade-offs, madr-good-and-bad-consequences, rust-rfc-drawbacks, zimmermann-fairy-tale, zimmermann-free-lunch-coupon, zimmermann-no-negative-consequences)

### Shape and scope of a record

- **one-decision-per-short-record**: A decision record SHOULD hold one decision and be kept short, a couple of pages at most, rather than growing into multi-page architecture documentation. (claims: nygard-single-decision, nygard-one-or-two-pages, nygard-large-documents-not-kept-up, fowler-short-couple-of-pages, fowler-brevity-single-page, aws-blog-single-decision, adr-org-single-decision, madr-single-decision-and-rationale, azure-pithy-records, azure-split-phases, zimmermann-mega-adr)
- **keep-design-detail-out-of-decision-records**: A decision record SHOULD NOT hold detailed design or the exploration of design options, which belong in a separate design document or model made for that purpose. (claims: aws-blog-separate-design, azure-not-design-guides, zimmermann-detail-in-separate-documents)
- **use-one-agreed-template**: A team SHOULD agree one decision-record template, such as MADR, Nygard's or a Y-statement, and apply it consistently to every record. (claims: gds-template-fields, zimmermann-single-template, zimmermann-template-inconsistent, adr-templates-many-formats)

### Which decisions, and when

- **record-significant-decisions-only**: A team SHOULD write a record only for a decision of significant impact, a choice that affects the system's structure or key quality attributes or is difficult to reverse, and not for every choice; each team agrees what counts as significant. (claims: azure-only-significant-choices, aws-adr-per-significant-decision, nygard-significant-decisions, gds-ad-definition, spotify-team-defines-significant)
- **record-decision-when-made**: A decision SHOULD be recorded at the time it is being made, not deferred until after it. (claims: ghblog-capture-at-time, zimmermann-do-not-defer, azure-start-at-onset)
- **record-rejected-proposals**: A proposal that is rejected SHOULD still be recorded, with the reason for the rejection, so the same question is not reopened. (claims: aws-reject-with-reason, pep1-rejected-recorded, pep1-rejected-ideas-reasoning, madr-status-values)
- **backfill-undocumented-decisions**: When a decision log is started for an existing system, decisions already made but never written down MAY be recorded retroactively, where the data on them is available. (claims: azure-backfill-brownfield, spotify-undocumented-decisions, spotify-peer-review-finds-undocumented, zimmermann-backfill-alternatives-light)

### Owning, deciding and reviewing

- **decision-record-has-an-owner**: Each decision record SHOULD have one owner, as the team defines ownership, who gets the decision made and keeps the record's status and change history current. (claims: aws-adr-ownership, aws-blog-author-owns, aws-preserve-history, daci-driver)
- **match-decision-level-to-scope**: A team SHOULD determine each decision's scope and have the decision made at the decision-making level that scope calls for. (claims: gds-decision-level, daci-single-approver)
- **review-record-before-acceptance**: A decision record SHOULD be reviewed at least once before it is accepted, by the appropriate decision-making body and with feedback from the teams it affects. (claims: aws-faq-review-before-accepting, gds-submit-for-review, aws-blog-author-owns, log4brains-pull-request-process)
- **review-decision-log-regularly**: A team SHOULD review its decision records in scheduled, regular reviews, checking each against changes in its context or consequences. (claims: aws-schedule-reviews, zimmermann-regular-reviews, gds-regular-review)

### Keeping the log

- **decision-log-stored-openly-with-history**: A decision log SHOULD be stored openly, where everyone the decisions affect can find it, and in a store that keeps a history of what was changed, who by and when. (claims: azure-stored-openly, aws-central-location, aws-intro-not-captured, gds-share-accessible, nygard-repository-visible, fowler-keep-in-source-repo, gcp-version-control, gcp-wiki-for-access, aws-preserve-history, aws-faq-all-trade-offs, pep1-revision-history, scrum-decisions-visible-in-artifacts, prince2-issue-register-decisions)
- **decision-log-has-an-index**: A decision log SHOULD have an index that lists every decision in it, referenced from the main page of the project's documentation, so records stay findable as they accumulate. (claims: confluence-decision-log-index, aws-central-location, adr-org-decision-log, madr-finding-records-hard, adr-tooling-backstage-search)
- **decision-links-to-its-work**: A decision record SHOULD be linked to the work it affects: the issues that carry it out and the code review that checks changes against it. (claims: aws-reference-in-reviews, aws-code-review-links-adr, madr-confirmation, madr-links-to-issue-systems, ghblog-adr-before-pull-request, github-docs-link-pr-to-issue, jira-link-work-items)

### Changing a decision

- **acknowledge-contradicted-decisions**: A record that adjusts an earlier decision SHOULD include that previous decision and the reason for the change, so the earlier decision is not contradicted without anyone knowing. (claims: gcp-include-previous-decision, azure-stored-openly)
- **supersede-never-edit-accepted-records**: An accepted decision record SHOULD NOT be edited to change its decision; a changed decision is proposed as a new record that, once accepted, supersedes the old one, whose status alone is updated to point to it. (claims: aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, fowler-status-lifecycle, fowler-short-couple-of-pages, log4brains-immutable-status-changes, pep1-historical-document, adr-tools-supersede-command)
- **supersession-links-both-ways**: When one record supersedes another, the superseded record's status SHOULD mark it superseded and link to the record that replaces it, and the new record SHOULD name the one it supersedes, as PEP 1's Superseded-By and Replaces header fields do for supersession. (claims: nygard-status-values, fowler-status-lifecycle, madr-status-values, aws-blog-link-superseded, azure-append-only-supersede, adr-tools-supersede-command, adr-tools-reverse-link, pep1-superseded-by-replaces)
- **keep-superseded-records-in-log**: A superseded decision record SHOULD be kept in the decision log, marked superseded, rather than deleted. (claims: nygard-keep-superseded, aws-preserve-history, pep1-historical-document, pep1-resolution-link, log4brains-immutable-status-changes)

## Writing a decision record

This section is informative: it shows one way to keep the rules, not a required method.

1. Decide whether the choice is significant: it shapes the system's structure or key quality attributes, or it would be hard to reverse. Spotify writes a record whenever a decision of significant impact is made, and each team agrees what counts as significant; the earlier text of this guideline added that Spotify's teams reach such decisions through RFCs or engineering meetings and write the record of the outcome, a detail this research did not record. Decide, too, the level at which the decision is made: the scope of the decision sets it, and in DACI one person, the Approver, makes the decision while a Driver gets it made by the agreed date.
2. Pick one template and keep to it. Nygard's has Title, Status, Context, Decision and Consequences. MADR adds Decision Drivers, Considered Options with pros and cons, and a decision-makers field that lists everyone involved in the decision; the earlier text described this as MADR adding Decision Drivers, Considered Options with pros and cons, and optional decision-makers, consulted and informed metadata. A Y-statement puts the context, the requirement, the chosen option, the rejected options and the accepted downside in one sentence; its author argues it is leaner than Nygard's five sections, which can grow long.
3. Write the record while the decision is being made, and before the pull requests that carry it out, so their review can check against it. Fill in the context, the decision drivers, the decision, the rationale, the options that lost and why, the decision-makers, the owner, the date, the status and every consequence, good and bad. Add a confidence level and what would trigger a revisit where it helps.
4. Keep the record to one decision and a page or two. A decision with several phases, such as short-term, mid-term and long-term approaches, is logged as one record per phase, and design exploration goes in a separate design document.
5. Have the record reviewed before it is accepted: log4brains runs the decision through a pull request, and the UK government framework submits it to the appropriate decision-making body. On acceptance, add the date and the stakeholders and set the status to accepted; a rejected proposal keeps its reason and the status rejected.
6. Store it with the log, openly, list it in the log's index, and link it to the issues that carry it out. On GitHub a pull request links to its issues by a keyword in its description or a commit message, across repositories, and merging it closes them. Jira links work items to surface dependencies and related work. The earlier text added two tool facts this research did not check: Jira's link types are configurable and none of its defaults expresses supersession; Linear relates issues as related, blocking or blocked.
7. Share the record once it is reviewed, so the people it affects hear of it.
8. When a decision changes, write a new record, and leave the old record's text as it was: its status alone is updated to point to the new one. Mark the old one superseded, with a "Status: superseded" line directly under its heading and a link to the new record, and name the old record in the new one. adr-tools does both with `adr new -s <number>`; PEPs carry the same pair as the `Superseded-By` and `Replaces` headers. The new record also includes the previous decision and why it changed, and the old record stays in the log.
9. Review the log at the regular reviews the team schedules, against changes in each decision's context or consequences; the sources fix no interval. When the log is started for an existing system, record the decisions already made where the data on them is available; such a record need not discuss its alternatives in depth.

Tools that keep a log: adr-tools creates numbered records in the repository; log4brains publishes repository records as a static website, runs each decision through a pull request and, once a record is written, changes only its status, and by its own feature list (which the second check could not confirm from the quoted text) log4brains publishes repository records as a searchable static site with a timeline, uses MADR by default and needs no sequential file numbers; pyadr manages the lifecycle from proposal through acceptance and rejection to deprecation and superseding; a developer-portal plugin searches a log of records; Confluence's Decisions blueprint indexes a space's decisions as a decision log.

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
Decision-makers: platform team lead
Owner: platform engineer on call for sessions
Supersedes: [7. Keep session data in the database](0007-session-database.md)

## Context
Session reads now dominate database load at peak traffic. Record 7 kept sessions in the database; that choice changed because of this load.

## Decision drivers
- Read-after-write consistency for sessions.
- Database load at peak traffic.

## Considered options
- Shared cache: chosen; adds an operated component.
- Database with read replicas: rejected; replication lag breaks read-after-write for sessions.

## Decision
Session data moves to a shared cache.

## Consequences
- Good: database load at peak falls.
- Bad: the team now runs and monitors a cache cluster.
```

A Y-statement of the same decision: "In the context of the web shop service, facing the need to keep user session data consistent and current across instances, we decided for a shared cache and against database replicas, to achieve read-after-write consistency, accepting that the team operates one more component."

## What a reviewer looks for

Checks that every significant decision has a record, written when the decision was made, and that each record states its context, its decision drivers, the decision, its rationale and all its consequences, the costs included. Checks that a record names its decider and its owner, carries a date and a status, lists the options that lost with why, and lists no made-up option. Checks that each record holds one decision, stays short, keeps detailed design out and follows the team's one template, that rejected proposals are recorded with their reason, that the record was reviewed before acceptance and decided at the level its scope calls for, and that the log is stored openly with history, indexed, reviewed regularly and linked to the work. Above all, checks that no decision contradicts an earlier one without a new record that names it, so that no decision changes an earlier one without a new record naming it and the earlier record marked superseded; that no accepted record was edited to change its decision; that a record adjusting an earlier decision includes the previous decision and why it changed; that each superseded record's status links to its replacement, and the replacement names it; and that superseded records stay in the log.

## A complete review must establish

- Each SHOULD rule is kept or its departure is stated: `record-decisions-with-full-context`, `record-states-rationale`, `record-names-decider`, `record-states-decision-drivers`, `record-decision-date`, `record-status-lifecycle`, `alternatives-are-recorded`, `no-dummy-alternatives`, `record-consequences-good-and-bad`, `one-decision-per-short-record`, `keep-design-detail-out-of-decision-records`, `use-one-agreed-template`, `record-significant-decisions-only`, `record-decision-when-made`, `record-rejected-proposals`, `decision-record-has-an-owner`, `match-decision-level-to-scope`, `review-record-before-acceptance`, `review-decision-log-regularly`, `decision-log-stored-openly-with-history`, `decision-log-has-an-index`, `decision-links-to-its-work`, `acknowledge-contradicted-decisions`, `supersede-never-edit-accepted-records`, `supersession-links-both-ways`, `keep-superseded-records-in-log`.
- Each MAY rule is noted where it was used: `record-confidence-level`, `backfill-undocumented-decisions`.

## A build must establish

- `record-decisions-with-full-context`: each record states the context, the decision and its consequences.
- `record-states-rationale`: each record gives the reason for its decision.
- `record-names-decider`: each record names who made the decision.
- `record-states-decision-drivers`: each record states its decision drivers as explicit criteria, not criteria drawn only from the preferred option.
- `record-decision-date`: each record carries the date it was made or last updated.
- `record-status-lifecycle`: each record carries a status.
- `record-confidence-level`: where used, the record states its confidence and what would trigger a revisit.
- `alternatives-are-recorded`: each record lists the options ruled out, with why each lost.
- `no-dummy-alternatives`: no record lists a made-up option that does not work in its context.
- `record-consequences-good-and-bad`: each record lists its costs as well as its benefits.
- `one-decision-per-short-record`: each record holds one decision and is a couple of pages at most.
- `keep-design-detail-out-of-decision-records`: no record holds detailed design or design exploration.
- `use-one-agreed-template`: every record follows the one template the team agreed.
- `record-significant-decisions-only`: a record exists for each significant decision, and the team's meaning of significant is agreed.
- `record-decision-when-made`: each record was written when its decision was being made.
- `record-rejected-proposals`: each rejected proposal is recorded with its reason.
- `backfill-undocumented-decisions`: where used, past decisions recorded retroactively are ones whose data was available.
- `decision-record-has-an-owner`: each record has one owner.
- `match-decision-level-to-scope`: each decision was made at the level its scope calls for.
- `review-record-before-acceptance`: each accepted record was reviewed at least once before acceptance.
- `review-decision-log-regularly`: the team holds scheduled reviews of its decision records.
- `decision-log-stored-openly-with-history`: the log is stored openly, in a store that keeps its history.
- `decision-log-has-an-index`: the log has an index listing every decision, referenced from the documentation's main page.
- `decision-links-to-its-work`: each record links to the issues and code review that carry it out.
- `acknowledge-contradicted-decisions`: each record that adjusts an earlier decision includes the previous decision and the reason for the change.
- `supersede-never-edit-accepted-records`: no accepted record was edited to change its decision; each changed decision is a new record, and only the old record's status was updated to point to it.
- `supersession-links-both-ways`: each superseded record's status marks it superseded and links to its replacement, and each replacement names the record it supersedes.
- `keep-superseded-records-in-log`: every superseded record is still in the log, marked superseded.

## Rationale

This section is informative.

A decision made without justification is not understood, and its topic is discussed again and again; a decision that is never recorded is forgotten or unknown to the team, and later contradicted without anyone knowing. The earlier text of this guideline put the same point as: without a recorded motivation, a later team either accepts a decision blindly or reverses it blindly, and a decision that is never recorded is likely to be forgotten, debated again or contradicted without anyone knowing. It also held: "Writing the record also clarifies a group's thinking, and brevity matters most." No claim of this research states the first half; the research supports the second, since an ADR is typically a single page, and large documents are not kept up to date, while small, modular records are. That is why the minimum is context, decision and consequences, why the rationale and the losing options go in, and why a record that adjusts an earlier decision includes the previous decision and why it changed.

The earlier text held that acknowledgement as its one firm rule, a MUST rule kept with no exception: it read "The MUST rule is kept, with no exception: `acknowledge-contradicted-decisions`: every decision that changes or reverses an earlier one is a new record that names it, and the earlier record is marked superseded", and it explained the minimum, the rationale and the losing options, and why the one firm rule is that a changed decision acknowledges the one it changes. The research now supports that acknowledgement as its strongest recommendation, a SHOULD rather than a MUST. The acknowledgement is the strongest consensus in the research: AWS, Microsoft, Google Cloud, Nygard, Fowler and PEP 1 all keep the earlier decision visible, and the earlier text counted the GDS Way among them too, a source this research did not read. It is still a recommendation, not a requirement: AWS and Fowler state it at "should", Nygard says a reversed record "may be marked" superseded, Azure writes it as a plain imperative inside advisory guidance, and only PEP 1 says "must", for its Replaces header and within its own process.

Most rules are recommendations because the sources state them as advice and disagree on the template. Nygard's record holds title, status, context, decision and consequences, and the UK government template lists its fields without an alternatives section, so the research supports recording alternatives, like naming the decider, as a recommendation. The earlier text said it thus: Nygard's original record and the GOV.UK template have no alternatives section, and MADR marks its decision-makers field optional, so the research supports naming the decider and recording alternatives as recommendations; this research records MADR's decision-makers field but not that it is optional. Immutability is a recommendation too: the UK government framework asks teams to "update the ADR" when they review it, and Zimmermann notes that some practitioners delete outdated records from the log, while Microsoft, AWS, Fowler and log4brains keep accepted records unchanged. The earlier text gave two further sources this research did not read: the GDS Way allows a clarification to update a record during implementation, and Henderson's teams find amending records works better for them, while Microsoft, AWS and Fowler keep accepted records unchanged. The rules added in this version, an owner per record, review before acceptance, explicit decision drivers, recording when the decision is made, one agreed template, an index over the log, design detail kept out, superseded records kept, the deciding level matched to scope and regular reviews of the log, each rest on two or more sources stated as advice, so each is a recommendation.

The research leaves no question open for the owner, and it answers the ones a reader is likely to ask. Naming the decider is recommended but not required. Alternatives belong on every record, not only where two or more options were real, since Zimmermann holds that a record that identifies no alternatives is not a decision, though a decision uncovered in an existing system need not discuss them in depth. The sources do not set a clarification apart from a change: AWS, Microsoft and Fowler supersede an accepted record rather than edit it, and PEP 1 no longer substantially modifies a resolved proposal. Records live in the code repository, near the code in version control, or in both the repository and a wiki: key decisions may be mirrored into a wiki readable by business owners and other non-developers. The template to standardise on is the one the team agrees, MADR, Nygard's and Y-statements being the common ones. Deprecated is a status distinct from superseded in MADR and in Nygard. A superseded record is kept in the log, marked superseded, rather than deleted, though some practitioners delete outdated records. The research fixes no numbering scheme, so whether records are numbered sequentially is left to the team's template and tools.

The research found no study that measures whether recording alternatives or deciders improves outcomes; the support is consensus guidance, and no metric claims were used. The earlier text noted that one mining study of GitHub repositories found adoption of decision records low but growing, which is context, not support; that study is not a source of this research. The earlier text also held that the Scrum and Kanban Guides define no decision record, and the primary texts of PMBOK, ISO 21502, PRINCE2, SAFe and LeSS were not reachable; this research confirms it for the Scrum Guide and did not read the Kanban Guide. The Scrum Guide makes the Product Owner's decisions visible through the Product Backlog and the Increment but defines no decision record; the Kanban Guide and the primary texts of PMBOK, ISO 21502, PRINCE2, SAFe and LeSS were not read or not reachable, and PRINCE2 appears only through a secondary wiki, whose issue register captures issues that need a decision. The sources come almost entirely from software architecture practice, so a record of a non-technical project decision rests on them by analogy. An imperfect log that is accurate and current is still better than none.

## References

This section is informative; every reference below is informative, and none is normative.

- Michael Nygard, *Documenting Architecture Decisions* (Cognitect, 2011): https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- AWS Prescriptive Guidance, *ADR process*, introduction, best practices and FAQ: https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html, https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/introduction.html, https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html, https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/faq.html
- AWS Architecture Blog, *Master architecture decision records (ADRs): best practices for effective decision-making*: https://aws.amazon.com/blogs/architecture/master-architecture-decision-records-adrs-best-practices-for-effective-decision-making/
- Microsoft Azure Well-Architected, *Architecture decision record*: https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
- Google Cloud, *Architecture decision records overview*: https://docs.cloud.google.com/architecture/architecture-decision-records
- GOV.UK, *Architectural Decision Record Framework*: https://www.gov.uk/government/publications/architectural-decision-record-framework/architectural-decision-record-framework
- MADR template and minimal template: https://raw.githubusercontent.com/adr/madr/main/template/adr-template.md, https://raw.githubusercontent.com/adr/madr/main/template/adr-template-minimal.md, https://adr.github.io/madr/
- adr.github.io, the ADR community's definitions, templates and tooling: https://adr.github.io/, https://adr.github.io/adr-templates/, https://adr.github.io/adr-tooling/
- adr-tools: https://github.com/npryce/adr-tools
- log4brains: https://github.com/thomvaill/log4brains
- Martin Fowler, *Architecture Decision Record*: https://martinfowler.com/bliki/ArchitectureDecisionRecord.html
- Olaf Zimmermann, *ADR creation*: https://ozimmer.ch/practices/2023/04/03/ADRCreation.html
- Olaf Zimmermann, *ADR mistakes* and *Architectural decision making* (Y-statements): https://ozimmer.ch/practices/2026/09/12/ADRMistakes.html, https://ozimmer.ch/practices/2020/04/27/ArchitectureDecisionMaking.html
- Spotify Engineering, *When should I write an Architecture Decision Record*: https://engineering.atspotify.com/2020/04/when-should-i-write-an-architecture-decision-record
- The GitHub Blog, *Why write ADRs*: https://github.blog/engineering/architecture-optimization/why-write-adrs
- PEP 1, *PEP Purpose and Guidelines*: https://peps.python.org/pep-0001/
- Rust RFC template: https://github.com/rust-lang/rfcs/blob/master/0000-template.md
- Atlassian, DACI decision template and Decisions blueprint: https://www.atlassian.com/software/confluence/templates/decision, https://confluence.atlassian.com/doc/decisions-blueprint-339739406.html
- Atlassian, the DACI play: https://www.atlassian.com/team-playbook/plays/daci
- The GDS Way, *Architecture decisions*: https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html
- Design Practice Repository, *Y-statement ADR template*: https://github.com/socadk/design-practice-repository/blob/master/artifact-templates/DPR-ArchitecturalDecisionRecordYForm.md
- Thoughtworks Technology Radar, *Lightweight Architecture Decision Records*: https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records
- Joel Parker Henderson, *Architecture decision record*: https://raw.githubusercontent.com/joelparkerhenderson/architecture-decision-record/main/README.md
- RFC 7322, *RFC Style Guide*: https://www.rfc-editor.org/rfc/rfc7322.txt
- GitHub Docs, *Linking a pull request to an issue*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
- Atlassian Support, *Link work items* (Jira): https://support.atlassian.com/jira-software-cloud/docs/link-issues/
- *The Scrum Guide*: https://scrumguides.org/scrum-guide.html
- PRINCE2 wiki, *Issue register*: https://prince2.wiki/management-products/issue-register

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: decision-records rules written from cited research, reviewed in 2 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
