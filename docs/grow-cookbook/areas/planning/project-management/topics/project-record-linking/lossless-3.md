# Lossless failure after round 3

`cookr roles lossless` failed hard in stage 5.

## Findings

- Lossless failure: "**two-way-link-recorded-once-shown-both-ways**: A two-way relationship between two records SHOULD be one relationship that is shown from both records, each in its own reading, and removing it SHOULD remove it from both. (claims: ks-two-way-link-recorded-once, ks-github-autolink-backlink, ks-github-dependencies-both-directions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-adr-tools-reverse-link, ks-backlinks-computed, bp-bidirectional-traceability)" (moved to ['two-way-link-recorded-once-shown-both-ways']): the matched clause drops the number(s) 1x (in 'A two-way relationship between two records SHOULD be one relationship that is shown from both records')
- Lossless failure: "**link-instead-of-copy**: A record SHOULD link to the record that holds a piece of information rather than copy that information, so the project keeps a single source of truth. (claim: pg-github-single-source-and-blockers)" (moved to ['link-instead-of-copy', 'a-complete-review-must-establish']): the matched clause drops the word(s) 'instead' (in '`link-instead-of-copy`')
- Lossless failure: "**close-or-supersede-never-delete**: A record that is no longer current SHOULD be closed or marked superseded rather than deleted, so the links to it keep leading to it. (claims: pg-deleted-record-breaks-links, ks-linear-relations, bp-supersede-and-link-both)" (moved to ['close-or-supersede-never-delete']): the matched clause drops its negation (in 'marked superseded rather than deleted')
