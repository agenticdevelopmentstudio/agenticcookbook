---
id: 23e55c7c-c16e-40d1-88a0-4b51148d2660
title: "Project Record Linking"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-24
modified: 2026-11-24
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How project records link: unique, unchanging identifiers; typed links by identifier, shown on both ends; records closed, not deleted; dangling links reported."
platforms: []
tags:
  - project-management
  - traceability
  - identifiers
  - links
  - project-records
depends-on: []
related:
  - 2b7a1593-48e0-4bbe-8e14-0df7a863628d
  - 3f978ba7-c8c1-4b53-8fda-12e5a6966b75
  - f77eeffe-2699-4028-9195-4bfc23c75e91
  - 023d4c91-d797-4e82-880c-a4ad7906a54a
  - a55182ef-3144-407c-b64a-6377f37f5c63
  - f264cc0b-45d3-4593-a437-7371610c5a8a
references:
  - https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/autolinked-references-and-urls
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
  - https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue
  - https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/deleting-an-issue
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/transferring-an-issue-to-another-repository
  - https://confluence.atlassian.com/adminjiraserver/configuring-issue-linking-938847862.html
  - https://confluence.atlassian.com/jirasoftware/referencing-issues-in-your-development-work-1688898766.html
  - https://support.atlassian.com/jira/kb/moved-issues-no-longer-redirect-from-previous-issue-key-or-url-in-jira/
  - https://support.atlassian.com/jira/kb/how-to-mass-delete-issues-in-jira/
  - https://support.atlassian.com/jira-software-cloud/docs/delete-a-work-item-from-your-list/
  - https://linear.app/docs/issue-property
  - https://docs.gitlab.com/user/work_items/linked_items/
  - https://raw.githubusercontent.com/npryce/adr-tools/master/src/adr-new
  - https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
  - https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
  - https://raw.githubusercontent.com/joelparkerhenderson/architecture-decision-record/main/README.md
  - https://www.w3.org/Provider/Style/URI
  - https://www.stakeholdermap.com/project-templates/Issue%20Register.pdf
  - https://prince2.wiki/management-products/issue-register/
  - https://prince2.wiki/management-products/risk-register/
  - https://asana.com/resources/raid-log
  - https://scrumguides.org/scrum-guide.html
  - https://framework.scaledagile.com/pi-planning
  - https://doorstop.readthedocs.io/en/v3.1/cli/validation.html
  - https://sphinx-needs.readthedocs.io/en/stable/configuration.html
  - https://www.ibm.com/docs/SSYMRC_7.0.3/com.ibm.jazz.vvc.doc/topics/c_linkval.html
  - https://help2.jamasoftware.com/ah/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html
  - https://au.mathworks.com/help/slrequirements/gs/identify-and-address-traceability-gaps.html
  - https://en.wikipedia.org/wiki/Requirements_traceability
  - https://arxiv.org/abs/2206.04462
  - https://docs.trunk.io/changelog/2026-04-15-flaky-tests-linked-tickets-survive-moves
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-24"
triggers: []
---

# Project Record Linking

Give every project record an identifier that is unique, never reused and free of anything that changes, such as status, and make every link name its target by that identifier. Give each link a type that reads correctly from both ends, show a two-way relationship on both records, and close or supersede a record instead of deleting it, linking a superseding record and the one it replaces to each other. Check the links for targets that do not exist. Report each one found at the level the team sets.

This guideline covers the linking convention shared by a delivery team's project records: risks, decisions, dependencies, issues, milestones and tasks. It covers how a record is identified, how a link names its target, what type a link carries, which record carries which link, and how the links are checked. It also covers how a link names a record in another project, how a record links to the comment or finding it was raised from, and how a duplicate links to its original. The fields that belong to one kind of record stay with that record's own guideline: decision supersession with [adc.guideline.planning.project-management.decision-records](cookbook:2b7a1593-48e0-4bbe-8e14-0df7a863628d), issue resolution with [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91), blocked milestones with [adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a), task blockers with [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a), and the risk and dependency fields with [adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63) and [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75). Some of those guidelines cover the same links for their own kind of record, each at SHOULD: the `supersession-links-both-ways` and `keep-superseded-records-in-log` rules of [adc.guideline.planning.project-management.decision-records](cookbook:2b7a1593-48e0-4bbe-8e14-0df7a863628d) for superseded decisions, and, for blockers, the `blocked-task-references-blocker` rule of [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a), the `blocked-dependency-linked-to-affected-work` rule of [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75) and the `blocked-milestone-has-issue-or-concern` rule of [adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a). Where such a sibling rule is narrower than the rule here, the narrower sibling rule binds for its kind of record, and this guideline covers the other kinds. Requirements traceability for safety-critical work is outside it.

Following this guideline means keeping each SHOULD rule below, or stating why a record departs from it; a MAY rule is an option the team can take or leave. No rule here is a MUST.

## Rules

### Identifying records

- **record-has-unique-stable-id**: Each project record SHOULD have an identifier that is unique among the project's records, so it can be tracked and referenced. (claims: bp-unique-id-to-reference, pg-prince2-unique-ids, ks-jira-key-names-target)
- **id-never-reused-or-renamed**: A record's identifier SHOULD NOT be reused for another record, and SHOULD keep naming the same record when the record moves; where a move gives the record a new identifier, the old one SHOULD still lead to the record. (claims: bp-ids-never-reused, bp-identifier-does-not-change, pg-moved-records-keep-old-names, ev-stable-id-survives-key-change)
- **identifier-carries-no-status**: A record's identifier SHOULD NOT encode anything that changes over the record's life, such as its status. (claim: bp-identifier-carries-no-status)

### Writing links

- **link-names-target-by-id**: A link from one record to another SHOULD name its target by the target's identifier. (claims: ks-github-autolink-backlink, ks-jira-key-names-target, ks-github-duplicate-of, ks-doorstop-child-links-parent)
- **link-across-projects-qualifies-target**: A link to a record in another project SHOULD name that project as well as the target's identifier within it. (claim: ks-github-cross-repo-reference)
- **typed-links-with-both-readings**: A link SHOULD carry a type, such as relates to, blocks or duplicates, with a reading for each direction, such as "blocks" from one record and "is blocked by" from the other. (claims: ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-sphinx-needs-incoming-outgoing, ks-adr-tools-reverse-link)
- **two-way-link-recorded-once-shown-both-ways**: A two-way relationship between two records SHOULD be one relationship that is shown from both records, each in its own reading, and removing it SHOULD remove it from both. (claims: ks-two-way-link-shown-both-ways, ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-github-autolink-backlink, ks-sphinx-needs-incoming-outgoing, bp-bidirectional-traceability)
- **link-instead-of-copy**: A record SHOULD link to the record that holds a piece of information rather than copy that information, so the project keeps a single source of truth. (claim: pg-github-single-source-and-links)

### Which record carries which link

- **blocked-record-names-its-blocker**: A record whose work is blocked SHOULD state which record blocks it, by a blocked-by link to that record. (claims: pg-github-define-blockers, ks-github-dependencies, ks-linear-relations, ks-gitlab-bidirectional-links, ks-jira-typed-links-two-descriptions)
- **child-record-carries-parent-link**: Where a record is part of a larger one, such as a sub-issue under its parent issue, work under a milestone, or the change that resolves an issue, the link between them MAY be carried on the smaller record. (claims: ks-github-sub-issues, ks-github-milestones, ks-github-closing-keywords, ks-doorstop-child-links-parent)
- **superseding-record-links-both-ways**: A record that supersedes another SHOULD link to the record it replaces, and the replaced record SHOULD be marked superseded, with a link to its replacement. (claims: bp-supersede-and-link-both, ks-adr-tools-reverse-link, bp-keep-old-record-mark-superseded)
- **realised-risk-links-to-its-issue**: When a risk materialises and becomes an issue, the issue and the risk it came from MAY be linked, so the connection between them is kept. (claims: bp-risk-becomes-issue-linked, pg-prince2-risk-transfer-annotated, pg-prince2-integrated-register)
- **record-links-to-the-finding-that-raised-it**: A record raised from another item, such as a comment, a finding or a piece of code, SHOULD link to the item it was raised from. (claims: ks-github-issue-from-comment, bp-bidirectional-traceability, pg-prince2-unique-ids)
- **duplicate-closed-with-link-to-original**: A record that duplicates another SHOULD be marked as a duplicate, with a link to the record it duplicates, rather than deleted. (claims: ks-github-duplicate-of, ks-linear-duplicate-status, ks-jira-typed-links-two-descriptions)

### Keeping links valid

- **close-or-supersede-never-delete**: A record that is no longer current SHOULD be closed or marked superseded rather than deleted, so the links to it keep leading to it. (claims: pg-deleted-record-breaks-links, bp-keep-old-record-mark-superseded, pg-prince2-closed-not-removed, ks-linear-relations, ks-linear-duplicate-status)
- **check-links-for-dangling-targets**: The project's links SHOULD be checked for any link whose identifier names no existing record, and each such link SHOULD be reported, at the level the team sets in `dangling-link-severity`. (claims: ks-dangling-link-checks, ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links, pg-deleted-record-breaks-links)
- **mark-changed-links-suspect**: A link check MAY mark a link suspect when the record at either end changes, or when the link is new, so the link is checked again before it is trusted. (claim: ks-suspect-links)
- **report-unlinked-records**: A link check MAY report a record that has no links to or from any other record. (claims: ks-unlinked-items-reported, ks-traceability-matrix, ev-missing-links-impede)

## Slots

- `dangling-link-severity`: the level at which a link check reports a link whose identifier names no existing record, named by `check-links-for-dangling-targets`; it takes an error, as Doorstop's validation reports one, or a warning, as Sphinx-Needs gives by default.

## Linking project records

This section is informative: it shows one way to keep the rules, not a required method.

1. Give each record its identifier when it is created, and never hand that identifier to another record. Decision logs number records sequentially and never reuse a number (Nygard). A Jira key is two or more uppercase letters, a hyphen and the issue number, such as ABC-123, and a commit links to the issue by quoting its key. Which scheme the project's records use, one prefix per record type or one sequence for all, is left open here: the sources ask only that identifiers be unique and not reused.
2. Keep status, owner and other changing facts in the record's fields, never in its identifier. W3C's advice for web addresses is the model: documents change status, so an address that names a status breaks. An integration that keys its links on a display key that changes when a record moves loses the record; one tracker integration now stores the tracker's internal ID beside the key, so the link survives the move.
3. Write each link with its type and the target's identifier: "D-4 supersedes D-2", "T-12 is blocked by DEP-3". A tracker turns a reference by number or key into a link: GitHub converts #26, and Jira links a commit whose message holds the key. A link to a record in another project names that project too, as GitHub writes `owner/repo#26`.
4. Make a two-way relationship visible from both records. GitLab's linked items are bi-directional and are removed from both items together; Jira stores one link with an outward and an inward description; GitHub writes a backlink by default and exposes blocked-by and blocking from both ends; Sphinx-Needs stores the link on the source item and computes the back link; adr-tools writes the reverse link into the existing record. For records kept as files, whether both files hold the link or one file holds it and a checker computes the reverse is left open here.
5. When a record is finished with, close it or mark it superseded; do not delete it. A deleted GitHub issue's address shows a page that can't be found, and a deleted Jira item can't be recovered, though Jira offers Archive at the point of deletion; Linear keeps a resolved blocker linked as Related, and PRINCE2 closes a resolved register entry. Whether an accepted decision record may still take dated amendments is a question for [adc.guideline.planning.project-management.decision-records](cookbook:2b7a1593-48e0-4bbe-8e14-0df7a863628d), and is not settled here.
6. When a record turns out to duplicate another, mark it as a duplicate with a link to the original and keep it: GitHub marks a duplicate by a comment naming the original's number, Linear moves it to a reserved Duplicate status, and Jira ships a duplicates link type. When a record is raised from a comment, a finding or a piece of code, link it back to where it was raised, as GitHub keeps a snippet of the comment or code an issue was opened from.
7. Run a link check, by tool or by hand, whenever records are added, moved or closed. Doorstop and Sphinx-Needs both flag a link to an unknown identifier: Doorstop reports it as an error, as it does a parent link to an inactive item, and warns of an item with no links; Sphinx-Needs warns unless dead links are allowed for that link type. Report each link to an unknown identifier at the level the team sets in `dangling-link-severity`. A team that allows dead links for a link type, as Sphinx-Needs permits, departs from `check-links-for-dangling-targets` for that link type and states why. IBM's lifecycle tools mark a link suspect when either end changes or the link is new, and Doorstop and Jama Connect mark suspect links too. This guideline does not say whether a link to a closed or superseded record is reported, or which records must have at least one link.
8. To see every link at once, a traceability matrix lists records of one kind against records of another, and a row or column with no links shows a missing link, which MathWorks highlights; a check such as Doorstop's validation lists only the problems.

How the tools compare:

- **GitHub** links by number with an automatic backlink, records blocked-by and blocking dependencies with a Blocked icon, nests sub-issues under a parent, and closes an issue when a change that names it with a closing keyword is merged. A transferred issue's old address redirects; a deleted one is gone. It names an issue in another repository as `owner/repo#n`, marks a duplicate by naming the original's number, and keeps a snippet of the comment or code an issue was opened from.
- **Jira** names each item by its key, gives each link type an outward and an inward description (relates to, duplicates, blocks, clones by default), and redirects a moved issue's previous key and URL. A deleted Jira item can't be recovered.
- **Linear** shows Blocked by on one issue and Blocks on the other, turns a mention into a related link, and moves the relation to Related once the blocker is resolved. It moves a duplicate to a reserved Duplicate status rather than deleting it.
- **GitLab** keeps linked items as bi-directional relationships (relates to, blocks, is blocked by), and removing a link removes it from both items.
- **Doorstop and Sphinx-Needs** keep items as files, check their links by default, and, in Sphinx-Needs, compute back links with separate incoming and outgoing wording. Doorstop reports an unknown identifier as an error; Sphinx-Needs warns, and lets a team allow dead links for a link type.
- **IBM, Doorstop and Jama Connect** mark a link suspect when an end changes, and IBM also when the link is new.

## Examples

This section is informative; the records below are illustrations, not a format the guideline requires. Their identifier prefixes are one possible scheme, not a choice the guideline makes.

A superseded decision and its replacement:

```markdown
# D-2: Store attachments in the database
Status: superseded by D-4

# D-4: Store attachments in object storage
Status: accepted
Supersedes: D-2
```

A blocked task, shown from both ends of the link:

| Record | Link type, as read from this record | Target |
|---|---|---|
| T-12 Offline sign-in | is blocked by | DEP-3 |
| DEP-3 Token-refresh endpoint | blocks | T-12 |

A realised risk and the issue it became:

| Record | Status | Link |
|---|---|---|
| R-7 Vendor API rate limits | realised | see I-01 |
| I-01 Sync fails under vendor rate limits | open | came from R-7 |

A duplicate, a record raised from a review finding, and a link to another project:

| Record | Status | Link |
|---|---|---|
| I-09 Sync fails on large files | duplicate | duplicates I-03 |
| T-20 Escape user input in search | open | raised from review finding F-14 |
| T-21 Adopt the shared token client | blocked | is blocked by platform/DEP-2 |

A link check's report:

```text
T-15 is blocked by DEP-9: no record DEP-9
I-04: no links to or from any record
```


## What a reviewer looks for

Checks that every project record has an identifier unique in the project, that no identifier has been reused or carries a status, and that a moved record's old identifier still leads to it. Checks that every link names its target by identifier, carries a type that reads correctly from each end, and that a two-way relationship shows on both records and was removed from both when it was removed. Checks that a link to a record in another project names that project. Checks that blocked work names its blocker, that a superseding record and the one it replaces link to each other with the old one marked superseded, that no record has been deleted where it could have been closed or superseded, and that information is linked rather than copied between records. Checks that a record raised from a comment, a finding or a piece of code links to where it was raised, and that a duplicate is marked as one with a link to its original rather than deleted. Checks that the links have been checked for identifiers that name no record, and that every dangling link found was reported, at the level the team set in `dangling-link-severity`.

## A complete review must establish

- Each SHOULD rule is kept or its departure is stated: `record-has-unique-stable-id`, `id-never-reused-or-renamed`, `identifier-carries-no-status`, `link-names-target-by-id`, `typed-links-with-both-readings`, `two-way-link-recorded-once-shown-both-ways`, `link-instead-of-copy`, `blocked-record-names-its-blocker`, `superseding-record-links-both-ways`, `close-or-supersede-never-delete`, `check-links-for-dangling-targets`.
- Each SHOULD rule on cross-project links, on the item a record was raised from and on duplicates is kept or its departure is stated: `link-across-projects-qualifies-target`, `record-links-to-the-finding-that-raised-it`, `duplicate-closed-with-link-to-original`.
- Each MAY rule is noted where it was used: `child-record-carries-parent-link`, `realised-risk-links-to-its-issue`, `mark-changed-links-suspect`, `report-unlinked-records`.

## A build must establish

- `record-has-unique-stable-id`: every project record has an identifier unique among the project's records.
- `id-never-reused-or-renamed`: no identifier names more than one record, and each moved record's old identifier still leads to it.
- `identifier-carries-no-status`: no identifier encodes the record's status or another fact that changes.
- `link-names-target-by-id`: every link names its target by the target's identifier.
- `link-across-projects-qualifies-target`: every link to a record in another project names that project as well as the target's identifier.
- `typed-links-with-both-readings`: every link has a type with a reading for each direction.
- `two-way-link-recorded-once-shown-both-ways`: each two-way relationship shows on both records, and removing it removes it from both.
- `link-instead-of-copy`: information held in one record is linked from the others, not copied into them.
- `blocked-record-names-its-blocker`: every blocked record has a blocked-by link to the record that blocks it.
- `child-record-carries-parent-link`: where used, the link between a part record and the record it is part of is carried on the part record.
- `superseding-record-links-both-ways`: each superseding record links to the one it replaces, and the replaced one is marked superseded with a link back.
- `realised-risk-links-to-its-issue`: where used, each issue that came from a realised risk is linked to that risk.
- `record-links-to-the-finding-that-raised-it`: every record raised from a comment, a finding or another item links to the item it was raised from.
- `duplicate-closed-with-link-to-original`: every duplicate is marked as a duplicate with a link to the record it duplicates, and none has been deleted.
- `close-or-supersede-never-delete`: no record that others link to has been deleted; it was closed or marked superseded.
- `check-links-for-dangling-targets`: the links have been checked, and each link whose identifier names no record has been reported, at the level set in `dangling-link-severity`.
- `mark-changed-links-suspect`: where used, links whose ends changed, or that are new, were marked suspect and checked again.
- `report-unlinked-records`: where used, the check reports records with no links.

## Rationale

This section is informative.

A link is only as good as the name it uses for its target. The sources agree on what keeps that name working: a unique reference for each register entry (PRINCE2's 2009 issue register template, prince2.wiki and Asana's RAID log guide), a number that is never reused (Nygard), an identifier that holds nothing that changes (W3C, "Cool URIs don't change"), and old names that keep resolving when a record moves (Jira's redirect of a moved issue's previous key and URL, GitHub's redirect for a transferred issue). A tracker integration that keyed its links on a display key had to start storing the tracker's immutable internal ID beside it once a moved record's key changed (Trunk), which is the failure `id-never-reused-or-renamed` prevents. Deletion is the one move no tracker repairs: a deleted GitHub issue's address shows a page that can't be found, and a deleted Jira item can't be recovered, so every link to it dangles. That is why records are closed or superseded instead. PRINCE2 closes a resolved register entry, and Linear moves a duplicate to its Duplicate status. A decision that is not recorded where later work can find it gets argued again or contradicted without anyone knowing (Microsoft Learn), which is why a superseding record and the one it replaces link to each other.

Typed links with a reading for each direction, shown on both records, are what every tracker researched does: Jira's outward and inward descriptions, GitLab's bi-directional linked items, GitHub's backlinks and its blocked-by and blocking dependencies, Linear's Blocked by and Blocks, adr-tools' reverse link and Sphinx-Needs' incoming text for each link type. Traceability, as Gotel and Finkelstein define it for requirements, means following an item both forwards and backwards. Following an item backwards to its origin is why a record raised from a comment or a finding links to it, as GitHub keeps a snippet of where an issue was raised. Checking the links is what the traceability tools do by default (Doorstop, Sphinx-Needs, IBM's lifecycle tools), and one industrial experience report found that links assumed to exist were missing and that the gap blocked the fix when the links were needed. IBM, Doorstop and Jama Connect each mark a link suspect when an end changes, and Doorstop and MathWorks report items with no links.

A link to a record in another project names that project, as GitHub qualifies an issue number with its owner and repository (`owner/repo#n`); `link-across-projects-qualifies-target` rests on that syntax alone. The research also offered Jira's key for this rule, but the second check found that Jira's page defines a key only as two or more uppercase letters, a hyphen and the issue number, and never says the letters are the project key, so the rule does not cite it. A duplicate is kept and linked to its original: GitHub marks it by naming the original, Linear moves it to a reserved Duplicate status rather than deleting it, and Jira ships a duplicates link type. The sources agree that a link naming no record is reported, but not how severely: Doorstop reports it as an error, while Sphinx-Needs warns by default and lets a team allow dead links for a link type. No source fixes the level, so it is the team's `dangling-link-severity`, which `check-links-for-dangling-targets` names. Checking and reporting are one rule because they are one practice: a check that reports nothing keeps no link valid. A team that allows dead links for a link type, as Sphinx-Needs permits, departs from that rule for the link type and states why.

Every rule is a recommendation or an option because the sources are: none makes any of these practices mandatory for project records, and several are stated for one kind of record, such as decision records, and applied here to the others by analogy. Most tracker sources describe their own features rather than recommend a practice, and a convention shared across independent tools supports SHOULD. This research's second check refuted two claims in part and weakened no other claim, so no rule citing either refuted claim carries a MUST: that Jira names an issue by its project key and number and that work links to an issue by quoting the key (`ks-jira-key-names-target`), whose project-key part goes beyond its source; and that traceability runs both forwards and backwards for any item (`bp-bidirectional-traceability`), which Wikipedia defines for requirements only. Four rules are options rather than recommendations, each as its sources offer it: carrying the link on the child record, which GitHub and Doorstop show without recommending it; linking a realised risk to its issue, which prince2.wiki gives as a tip; marking changed links suspect, which IBM, Doorstop and Jama Connect each offer as an option; and reporting unlinked records, which Doorstop gives as a warning and MathWorks as a highlight in its matrix.

The Scrum Guide does not prescribe links between backlog items and leaves their attributes to the team. This research could not read PMI's PMBOK Guide, ISO 21502, ISO 31000 or AXELOS's current PRINCE2 manual, which are paywalled, so no rule rests on them, and it knows PRINCE2 through its 2009 issue register template and prince2.wiki. It found nothing on linking in the Kanban Guide or LeSS, found that SAFe's PI Planning makes dependencies visible on a planning board without fixing a linking convention, and found no metric. The topic's owner list has no real splits and no open questions: the research settles every rule, and makes the level for a link to an unknown identifier the team's `dangling-link-severity`. On amendments, it finds practitioners advising that a decision record be superseded rather than altered, with one reporting that dated amendments in place have worked better for his teams; that concerns editing a record's content, and leaves linking a superseding record both ways and keeping it rather than deleting it as they are.

The earlier text of this guideline, written from earlier research, said the following, which this research does not support or corrects. Each earlier sentence is quoted word for word, and what this research found instead is named after it.

- The earlier intro: "Where a kind of record's own guideline requires one of these links at a stronger level, that guideline governs for that kind, and this guideline is the baseline for the others: the `acknowledge-contradicted-decisions` rule of [adc.guideline.planning.project-management.decision-records](cookbook:2b7a1593-48e0-4bbe-8e14-0df7a863628d) makes the supersession link a MUST for decisions, and the `blocked-task-references-blocker` rule of [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a), the `blocked-dependency-linked-to-affected-work` rule of [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75) and the `blocked-milestone-has-issue-or-concern` rule of [adc.guideline.planning.project-management.milestone-scheduling](cookbook:023d4c91-d797-4e82-880c-a4ad7906a54a) make the blocker link a MUST for tasks, dependencies and milestones." Each of those sibling rules is a SHOULD in its guideline, and decision-records' supersession link is its `supersession-links-both-ways` rule, with `keep-superseded-records-in-log` for keeping the superseded record; the intro now says so, and the narrower sibling rule binds for its kind of record.
- The earlier how-to, on numbering: "Decision logs number records sequentially and never reuse a number (Nygard, MADR); Jira keys are a project prefix, a hyphen and a number, such as ABC-123." This research cites Nygard alone for the numbering (`bp-ids-never-reused`) and does not cite MADR; Jira's page defines a key as two or more uppercase letters, a hyphen and the issue number, and the second check refuted the reading that the letters are the project's prefix (`ks-jira-key-names-target`).
- The earlier how-to, on deletion: "A deleted GitHub issue's address shows page-not-found and nobody is notified, while Linear keeps a resolved blocker linked as Related." This research finds that a deleted GitHub issue's address shows a page that can't be found, that Jira's deletions can't be recovered and that Jira offers Archive at the point of deletion (`pg-deleted-record-breaks-links`), and that Linear keeps a resolved blocker as a related link (`ks-linear-relations`); no claim of this research says whether anyone is notified.
- The earlier how-to, on link checks: "Doorstop and Sphinx-Needs check links by default: both flag a link to an unknown identifier, and Doorstop also reports links to inactive items, items with no links, and cycles." This research finds Doorstop's error for a link to an unknown identifier and for a parent link to an inactive item (`ks-doorstop-unknown-uid-error`), its warning for an item with no links (`ks-unlinked-items-reported`), and Sphinx-Needs' dead-link warning (`ks-sphinx-needs-dead-links`); no claim of this research holds that Doorstop reports cycles.
- The earlier how-to, on what the checks leave open: "Whether a link to an unknown identifier fails the check or only warns, whether a link to a closed or superseded record is reported at all, and which records must have at least one link, are left open here." This research makes the first the team's `dangling-link-severity` (`ks-doorstop-unknown-uid-error`, `ks-sphinx-needs-dead-links`), and holds no claim on the other two.
- The earlier how-to, on the matrix: "To see every link at once, a traceability matrix lists records against records; it becomes large and confusing as the project grows, so a check that lists only the problems scales better." This research finds that a traceability matrix maps artifacts of one type to artifacts of another, with a missing trace showing as an empty row or column (`ks-traceability-matrix`), which MathWorks highlights (`ks-unlinked-items-reported`); no claim of this research says the matrix becomes large and confusing.
- The earlier tool comparison, on Jira: "Jira names each item by its key, gives each link type an outward and an inward description (relates to, duplicates, blocks, clones by default), and reserves and redirects a moved item's old keys." This research finds that Jira redirects a moved issue's previous key and URL (`pg-moved-records-keep-old-names`); no claim of this research says Jira reserves the old keys.
- The earlier tool comparison, on GitLab: "GitLab keeps linked items as bi-directional relationships (relates to, blocks, is blocked by) and asks for confirmation before a blocked item is closed." This research finds that GitLab's linked items are bi-directional and that removing one removes it from both items (`ks-gitlab-bidirectional-links`); no claim of this research holds the confirmation before closing.
- The earlier rationale, on names: "The sources agree on what keeps that name working: a unique reference for each register entry (PRINCE2, as its accredited trainers summarise it), a number that is never reused (Nygard, MADR), an identifier that holds nothing that changes (W3C, "Cool URIs don't change"), and old names that keep resolving when a record moves (Jira's reserved historical keys, GitHub's redirect for a transferred issue)." This research holds the unique reference through PRINCE2's 2009 issue register template, prince2.wiki and Asana's RAID log guide (`bp-unique-id-to-reference`, `pg-prince2-unique-ids`), the never-reused number through Nygard alone (`bp-ids-never-reused`), and the moved record's old name through Jira's redirect of a moved issue's previous key and GitHub's redirect for a transferred issue (`pg-moved-records-keep-old-names`); it does not cite the trainers' summary, MADR or the reserved historical keys.
- The earlier rationale, on deletion: "Deletion is the one move no tracker repairs: a deleted GitHub issue shows page-not-found and nobody is told, so every link to it dangles." This research finds that the page can't be found and that Jira's deletions can't be recovered (`pg-deleted-record-breaks-links`); no claim of this research says whether anyone is told.
- The earlier rationale, on typed links: "Typed links with a reading for each direction, shown on both records, are what every tracker researched does: Jira's outward and inward descriptions, GitLab's bi-directional linked items, GitHub's backlinks and its blocked-by and blocking API, Linear's Blocked by and Blocks, adr-tools' reverse link and Sphinx-Needs' computed back links." This research cites GitHub's dependencies page rather than its API page (`ks-github-dependencies`), and Sphinx-Needs' incoming text for each link type (`ks-sphinx-needs-incoming-outgoing`).
- The earlier rationale, on the second check: "Three claims were weakened by the second check and carry no MUST: that trackers record a two-way relationship once, which is this research's reading of their behaviour rather than anything they say; that traceability runs both ways for any item, which the source defines for requirements only; and that links are often missing, which rests on one case." This research's second check refuted two claims in part, `ks-jira-key-names-target` and `bp-bidirectional-traceability`, and weakened none; `ks-two-way-link-shown-both-ways` and `ev-missing-links-impede` stand as stage 2 recorded them.
- The earlier rationale, on the options: "Three rules are options rather than recommendations: carrying the link on the child record (only GitHub documents which end carries it), linking a realised risk to its issue (secondary sources only), and reporting unlinked records (Doorstop treats this as a warning, not an error)." This research gives four MAY rules: Doorstop as well as GitHub shows the child carrying the link (`ks-doorstop-child-links-parent`), PRINCE2's own 2009 template keeps the connection between a risk and its issue (`pg-prince2-risk-transfer-annotated`, `pg-prince2-integrated-register`) beside prince2.wiki's tip (`bp-risk-becomes-issue-linked`), and Doorstop's warning for unlinked items is joined by MathWorks' highlight (`ks-unlinked-items-reported`).
- The earlier rationale, on suspect links: "Marking changed links suspect rests on one vendor's documentation." This research finds the practice in three publishers' documentation, IBM's, Doorstop's and Jama Connect's (`ks-suspect-links`).
- The earlier rationale, on unread sources: "PMBOK, ISO 21502, ISO 31000 and the PRINCE2 manual are paywalled and could not be read, so no rule rests on them; the Kanban Guide, SAFe and LeSS were not researched; and no study measured how often project-record links dangle." This research also could not read PMBOK, ISO 21502, ISO 31000 or the current PRINCE2 manual, but it did research SAFe (`pg-safe-planning-board-dependencies`), found nothing on linking in the Kanban Guide or LeSS, and found no metric.
- The earlier rationale, on the owner's questions: "Several questions are the owner's and are left open: whether a two-way link is written in both records' files or once with its reverse computed; whether identifiers use one prefix per record type or one sequence; whether a link to an unknown identifier fails the check or only warns; whether a link to a closed or superseded record is reported, and at what level; whether every record must have a link or only the kinds whose own guidelines require one; whether accepted decision records are immutable or may take dated amendments; and whether a realised risk keeps its record and links forward to the issue or moves to the issue register." This topic's owner list has no open questions: the research makes the level for a link to an unknown identifier the team's `dangling-link-severity`, holds no claim on the others, and on amendments finds the debate of `ev-supersede-not-edit-debated`.

The wording of the rule quoted next is unchanged, and only its citations moved to this research's claims; the earlier text, citing the earlier research's claims, read word for word as follows, and the claim ids in its parentheses are the earlier research's, not this research's. **two-way-link-recorded-once-shown-both-ways**: A two-way relationship between two records SHOULD be one relationship that is shown from both records, each in its own reading, and removing it SHOULD remove it from both. (claims: ks-two-way-link-recorded-once, ks-github-autolink-backlink, ks-github-dependencies-both-directions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-adr-tools-reverse-link, ks-backlinks-computed, bp-bidirectional-traceability)

The wording of the rule quoted next is unchanged, and only its citations moved to this research's claims; the earlier text, citing the earlier research's claims, read word for word as follows, and the claim ids in its parentheses are the earlier research's, not this research's. **link-instead-of-copy**: A record SHOULD link to the record that holds a piece of information rather than copy that information, so the project keeps a single source of truth. (claim: pg-github-single-source-and-blockers)

The wording of the rule quoted next is unchanged, and only its citations moved to this research's claims; the earlier text, citing the earlier research's claims, read word for word as follows, and the claim ids in its parentheses are the earlier research's, not this research's. **close-or-supersede-never-delete**: A record that is no longer current SHOULD be closed or marked superseded rather than deleted, so the links to it keep leading to it. (claims: pg-deleted-record-breaks-links, ks-linear-relations, bp-supersede-and-link-both)

## References

This section is informative; every reference below is informative, and none is normative. The first list is the sources this research cites. The second list keeps the earlier text's entries word for word, and each one holds at least one address this research does not cite. Two of them also hold an address this research cites, which is in the first list as well: the PRINCE2 Wiki's *Risk register* page and GitHub Docs' *Creating issue dependencies*.

- Michael Nygard, *Documenting Architecture Decisions* (Cognitect): https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- Tim Berners-Lee, *Cool URIs don't change* (W3C): https://www.w3.org/Provider/Style/URI
- Microsoft Learn, *Maintain an architecture decision record (ADR)*: https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
- Joel Parker Henderson, *Architecture decision record* (README): https://raw.githubusercontent.com/joelparkerhenderson/architecture-decision-record/main/README.md
- Nat Pryce, *adr-tools* (`src/adr-new`): https://raw.githubusercontent.com/npryce/adr-tools/master/src/adr-new
- Wikipedia, *Requirements traceability*: https://en.wikipedia.org/wiki/Requirements_traceability
- PRINCE2 Wiki, *Issue register* and *Risk register*: https://prince2.wiki/management-products/issue-register/, https://prince2.wiki/management-products/risk-register/
- *PRINCE2 Issue Register*, official 2009 template (Crown copyright, hosted by stakeholdermap.com): https://www.stakeholdermap.com/project-templates/Issue%20Register.pdf
- Asana, *RAID log: Track risks, assumptions, issues & decisions*: https://asana.com/resources/raid-log
- GitHub Docs, *Autolinked references and URLs*: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/autolinked-references-and-urls
- GitHub Docs, *Creating issue dependencies*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies
- GitHub Docs, *Adding sub-issues* and *About milestones*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues, https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones
- GitHub Docs, *Linking a pull request to an issue*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
- GitHub Docs, *Marking issues or pull requests as a duplicate* and *Creating an issue*: https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate, https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue
- GitHub Docs, *Best practices for Projects*: https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects
- GitHub Docs, *Transferring an issue to another repository* and *Deleting an issue*: https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/transferring-an-issue-to-another-repository, https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/deleting-an-issue
- Atlassian Documentation, *Configuring issue linking* and *Referencing issues in your development work*: https://confluence.atlassian.com/adminjiraserver/configuring-issue-linking-938847862.html, https://confluence.atlassian.com/jirasoftware/referencing-issues-in-your-development-work-1688898766.html
- Atlassian Support, *Moved Issues no longer redirect from previous Issue key or URL in Jira*: https://support.atlassian.com/jira/kb/moved-issues-no-longer-redirect-from-previous-issue-key-or-url-in-jira/
- Atlassian Support, *Bulk delete work items in Jira* and *Delete a work item from your list*: https://support.atlassian.com/jira/kb/how-to-mass-delete-issues-in-jira/, https://support.atlassian.com/jira-software-cloud/docs/delete-a-work-item-from-your-list/
- Linear Docs, *Issue properties*: https://linear.app/docs/issue-property
- GitLab Docs, *Linked items*: https://docs.gitlab.com/user/work_items/linked_items/
- Doorstop, *Integrity checks*: https://doorstop.readthedocs.io/en/v3.1/cli/validation.html
- Sphinx-Needs, *Configuration* (stable): https://sphinx-needs.readthedocs.io/en/stable/configuration.html
- IBM Documentation, *Link validity in projects that are enabled for configurations*: https://www.ibm.com/docs/SSYMRC_7.0.3/com.ibm.jazz.vvc.doc/topics/c_linkval.html
- Jama Connect Help, *Clear suspect links*: https://help2.jamasoftware.com/ah/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html
- MathWorks, *Identify and Address Traceability Gaps*: https://au.mathworks.com/help/slrequirements/gs/identify-and-address-traceability-gaps.html
- Schwaber and Sutherland, *The Scrum Guide*: https://scrumguides.org/scrum-guide.html
- Scaled Agile, *PI Planning*: https://framework.scaledagile.com/pi-planning
- Trunk, *Flaky tests: linked tickets survive moves* (changelog): https://docs.trunk.io/changelog/2026-04-15-flaky-tests-linked-tickets-survive-moves
- Fucci, Alégroth and Axelsson, *When Traceability Goes Awry: an Industrial Experience Report*: https://arxiv.org/abs/2206.04462

The earlier text's entries, kept word for word; each holds at least one address this research does not cite:

- *MADR: Markdown Architectural Decision Records*: https://adr.github.io/madr/
- Joel Parker Henderson, *Architecture decision record*: https://github.com/joelparkerhenderson/architecture-decision-record
- Nat Pryce, *adr-tools* (`src/adr-new`): https://github.com/npryce/adr-tools/blob/master/src/adr-new
- PRINCE2 Wiki, *Issue register* and *Risk register*: https://prince2.wiki/management-products/issue-register, https://prince2.wiki/management-products/risk-register/
- ILX Group, *The risk register: what to include (and what to avoid)*: https://www.prince2.com/uk/blog/the-risk-register-what-to-include-and-what-to-avoid
- *Risk & Issue Management* (course page): https://ferdinebi.github.io/software-engineering-with-ai/delivery/project-management/risk-issue-management/
- GitHub Docs, *Creating issue dependencies* and *REST API endpoints for issue dependencies*: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies, https://docs.github.com/en/rest/issues/issue-dependencies
- Atlassian Support, *Handling of historical key conflicts in Jira Cloud migrations*: https://support.atlassian.com/migration/kb/migration-of-jiras-historical-keys-for-issues-and-projects/
- Sphinx-Needs, *Configuration*: https://sphinx-needs.readthedocs.io/en/latest/configuration.html

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-24 | Mike Fullerton | New guideline: project-record-linking rules written from cited research, reviewed in 2 rounds |
| 1.0.0 | 2026-11-24 | Mike Fullerton | Initial creation, written from research |
