# Routing: decision-records

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **acknowledge-contradicted-decisions** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: An accepted ADR is immutable; a different decision is a new ADR that, once accepted, supersedes the old one. (AWS Prescriptive Guidance; claim `aws-accepted-immutable-supersede`)
  - from: ADRs are treated as immutable once accepted or rejected; a change is a new reviewed ADR, and on its approval the old one's state becomes Superseded. (AWS Prescriptive Guidance; claim `aws-immutable-after-accept-or-reject`)
  - from: The decision record is an append-only log: accepted records are not edited, and a changed decision is a new record that supersedes the original, the two linked together. (Microsoft Learn (Azure Well-Architected Framework); claim `azure-append-only-supersede`)
  - from: The decision log is stored openly with the workload's documentation; an unrecorded decision is forgotten and later contradicted unknowingly. (Microsoft Learn (Azure Well-Architected Framework); claim `azure-stored-openly`)
  - from: When an ADR supersedes another, the change is documented and the superseded record links to the new one. (AWS Architecture Blog; claim `aws-blog-link-superseded`)
  - from: An adjusted decision includes the previous decision and why it changed. (Google Cloud Architecture Center; claim `gcp-include-previous-decision`)
  - from: A record carries a status, proposed or accepted, and a later record that changes it marks it deprecated or superseded with a reference to its replacement. (Cognitect; claim `nygard-status-values`)
  - from: Each ADR has a status, proposed, accepted or superseded with a link to the superseding ADR, and an accepted ADR is never reopened or changed but superseded. (martinfowler.com; claim `fowler-status-lifecycle`)
  - from: A superseded PEP carries a Superseded-By header naming its replacement, and the replacing PEP must carry a Replaces header naming the PEP it made obsolete. (Python Software Foundation (peps.python.org); claim `pep1-superseded-by-replaces`)

## Leave out

none

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
