
### Identifying records

- **record-has-unique-stable-id**: Each project record SHOULD have an identifier that is unique among the project's records, so it can be tracked and referenced. (claims: bp-unique-id-to-reference, pg-prince2-unique-ids, ks-jira-key-names-target)
- **id-never-reused-or-renamed**: A record's identifier SHOULD NOT be reused for another record, and SHOULD keep naming the same record when the record moves; where a move gives the record a new identifier, the old one SHOULD still lead to the record. (claims: bp-ids-never-reused, bp-identifier-does-not-change, pg-moved-records-keep-old-names, ev-stable-id-survives-key-change)
- **identifier-carries-no-status**: A record's identifier SHOULD NOT encode anything that changes over the record's life, such as its status. (claim: bp-identifier-carries-no-status)

### Writing links

- **link-names-target-by-id**: A link from one record to another SHOULD name its target by the target's identifier. (claims: ks-github-autolink-backlink, ks-jira-key-names-target, ks-github-duplicate-of, ks-doorstop-child-links-parent)
- **link-across-projects-qualifies-target**: A link to a record in another project SHOULD name that project as well as the target's identifier within it. (claims: ks-github-cross-repo-reference, ks-jira-key-names-target)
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
- **check-links-for-dangling-targets**: The project's links SHOULD be checked for any link whose identifier names no existing record, and each such link SHOULD be reported. (claims: ks-dangling-link-checks, ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links, pg-deleted-record-breaks-links)
- **dangling-link-report-level**: A link check SHOULD report a link whose identifier names no existing record at the level the team sets in `dangling-link-severity`. (claims: ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links)
- **mark-changed-links-suspect**: A link check MAY mark a link suspect when the record at either end changes, or when the link is new, so the link is checked again before it is trusted. (claim: ks-suspect-links)
- **report-unlinked-records**: A link check MAY report a record that has no links to or from any other record. (claims: ks-unlinked-items-reported, ks-traceability-matrix, ev-missing-links-impede)

