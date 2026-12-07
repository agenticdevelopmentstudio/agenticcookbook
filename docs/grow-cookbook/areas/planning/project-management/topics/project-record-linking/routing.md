# Routing: project-record-linking

The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **dangling-link-report-level** (slot `dangling-link-severity`): declare `dangling-link-severity` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Doorstop's validation reports, at error level, a link whose identifier names no known item. (Read the Docs (Doorstop documentation, v3.1); claim `ks-doorstop-unknown-uid-error`)
  - from: Sphinx-Needs flags a link to a need that is referenced but not found, warning by default unless dead links are allowed for that link type. (Read the Docs (Sphinx-Needs 9.3.0 documentation); claim `ks-sphinx-needs-dead-links`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
