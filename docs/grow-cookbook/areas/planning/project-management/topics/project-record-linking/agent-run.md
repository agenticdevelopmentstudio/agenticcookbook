I wrote both research files for project-record-linking, and the validate line prints "Research passed." All 15 listed rules come out supported at their stated strength, so no `-prior` claims were needed. I added three `new` verdicts and one slot. There are no splits, so `open_questions` is [].

Files:
- cookbook/guidelines/planning/project-management/project-record-linking/research/research.json
- cookbook/guidelines/planning/project-management/project-record-linking/research/research.md

Claims per question (45 in all):
- best-practices: 8
- known-solutions: 23
- platform-guidelines: 10
- experts-view: 4

Verdicts:
- record-has-unique-stable-id: supported. Claims: bp-unique-id-to-reference, pg-prince2-unique-ids, ks-jira-key-names-target
- id-never-reused-or-renamed: supported. Claims: bp-ids-never-reused, bp-identifier-does-not-change, pg-moved-records-keep-old-names, ev-stable-id-survives-key-change
- identifier-carries-no-status: supported. Claims: bp-identifier-carries-no-status
- link-names-target-by-id: supported. Claims: ks-github-autolink-backlink, ks-jira-key-names-target, ks-github-duplicate-of, ks-doorstop-child-links-parent
- typed-links-with-both-readings: supported. Claims: ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-sphinx-needs-incoming-outgoing, ks-adr-tools-reverse-link
- two-way-link-recorded-once-shown-both-ways: supported. Claims: ks-two-way-link-shown-both-ways, ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-github-autolink-backlink, ks-sphinx-needs-incoming-outgoing, bp-bidirectional-traceability
- link-instead-of-copy: supported. Claims: pg-github-single-source-and-links
- blocked-record-names-its-blocker: supported. Claims: pg-github-define-blockers, ks-github-dependencies, ks-linear-relations, ks-gitlab-bidirectional-links, ks-jira-typed-links-two-descriptions
- child-record-carries-parent-link (MAY): supported. Claims: ks-github-sub-issues, ks-github-milestones, ks-github-closing-keywords, ks-doorstop-child-links-parent
- superseding-record-links-both-ways: supported. Claims: bp-supersede-and-link-both, ks-adr-tools-reverse-link, bp-keep-old-record-mark-superseded
- realised-risk-links-to-its-issue (MAY): supported. Claims: bp-risk-becomes-issue-linked, pg-prince2-risk-transfer-annotated, pg-prince2-integrated-register
- close-or-supersede-never-delete: supported. Claims: pg-deleted-record-breaks-links, bp-keep-old-record-mark-superseded, pg-prince2-closed-not-removed, ks-linear-relations, ks-linear-duplicate-status
- check-links-for-dangling-targets: supported. Claims: ks-dangling-link-checks, ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links, pg-deleted-record-breaks-links
- mark-changed-links-suspect (MAY): supported. Claims: ks-suspect-links
- report-unlinked-records (MAY): supported. Claims: ks-unlinked-items-reported, ks-traceability-matrix, ev-missing-links-impede
- link-across-projects-qualifies-target: new (SHOULD). Claims: ks-github-cross-repo-reference, ks-jira-key-names-target
- record-links-to-the-finding-that-raised-it: new (SHOULD). This is the one owed for the Cross-artifact linking subject. Claims: ks-github-issue-from-comment, bp-bidirectional-traceability, pg-prince2-unique-ids
- duplicate-closed-with-link-to-original: new (SHOULD). Claims: ks-github-duplicate-of, ks-linear-duplicate-status, ks-jira-typed-links-two-descriptions
- dangling-link-report-level: slot `dangling-link-severity`. Doorstop reports a dangling link as an error, while Sphinx-Needs warns and lets a team switch that off. Claims: ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links

Notes:
- Fixed after the first validate pass. A re-check against the live pages found two quotes that didn't match. I removed a Sphinx-Needs `links` sentence the page doesn't contain and took extra spaces out of the Jira key-format quote.
- Coverage gaps (in limitations). PMI, ISO 21502/31000 and the NASA handbook returned 403 or are paywalled, so no claim rests on them. PRINCE2 is covered only through the 2009 official template, hosted by a third party, and prince2.wiki. The Kanban Guide and LeSS gave nothing on linking. The IBM and MathWorks quotes come only through WebFetch.
- Weaker supports. `identifier-carries-no-status` rests on W3C alone, applied from web addresses to record identifiers by analogy. Several other SHOULD verdicts rest on tracker features rather than stated recommendations. The rule-strength doc counts a convention shared across tools as support for SHOULD, and research.md states the supported strength wherever that applies.

Nothing was committed, and no other files were touched.
