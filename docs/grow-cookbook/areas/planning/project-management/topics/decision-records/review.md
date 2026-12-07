# Review: decision-records

## Findings

none

## Checked

- `rules.md`, **acknowledge-contradicted-decisions**: it is rewritten in new words from `gcp-include-previous-decision` and `azure-stored-openly` at SHOULD. It requires only that a record adjusting an earlier decision include that decision and the reason for the change. Neither cited claim carries MUST, and neither is a `-prior` claim.
- The three supersession rules no longer overlap.
  - (a) "a changed decision is a new record" is only in **supersede-never-edit-accepted-records**, and its "status alone is updated" clause is gone.
  - (b) "the old record is marked superseded and links to its replacement" and (c) "the new record names the old one" are only in **supersession-links-both-ways**.
  - **acknowledge-contradicted-decisions** keeps only the previous decision and why it changed, which neither of the other two rules requires.
  - The three build lines, the intro sentence and the reviewer summary match. The leftover review-bar bullet is deleted.
- The renames are complete.
  - `renames.json` maps `capture-rationale-alternatives-and-decider` to `record-states-rationale`, `decision-has-rationale-and-decider` to `record-names-decider` and `decisions-findable-and-linked` to `decision-log-stored-openly-with-history`.
  - Each new name says what its rule requires.
  - `a-build-must-establish.md` and `a-complete-review-must-establish.md` use the new names, and no old name remains.
- `rationale.md` now holds only what the research holds.
  - Removed: "blindly", "clarifies thinking", the GDS Way, Henderson, MADR's "optional", the paragraph 2/3 contradiction, the absolute "not ever deleted", the "earlier version" questions and the mining study.
  - The Kanban Guide is now stated as not read, which matches `limitations`.
  - The new statements match their claims:
    - "not understood … discussed again and again": `aws-intro-unjustified-decision`
    - "forgotten or unknown": `aws-intro-not-captured`
    - "typically a single page": `fowler-brevity-single-page`
    - small records kept current: `nygard-large-documents-not-kept-up`
    - "update the ADR": `gds-regular-review`
    - some practitioners delete outdated records: `zimmermann-supersede-or-delete`
    - PEP 1 no longer substantially modifies a resolved proposal: `pep1-historical-document`
- `writing-a-decision-record.md` now holds only what the research holds.
  - Removed: Spotify's RFCs and meetings, MADR's consulted, informed and optional, "across repositories", Jira's configurable link types, Linear, log4brains' search and timeline, and the MADR default and numbering claim.
  - The rewritten text matches its claims:
    - step 1: `spotify-team-defines-significant`, `daci-single-approver`, `daci-driver`
    - step 2: `adr-templates-nygard-structure`, `madr-decision-makers-field`
    - step 6: `github-docs-link-pr-to-issue`, `jira-link-work-items`
    - step 8: `adr-tools-supersede-command`, `adr-tools-reverse-link`, `pep1-superseded-by-replaces`, `gcp-include-previous-decision`
    - closing tools paragraph: `log4brains-immutable-status-changes`, `log4brains-pull-request-process`, `adr-tooling-pyadr-lifecycle`, `adr-tooling-backstage-search`, `confluence-decision-log-index`
  - Step 8's "directly under its heading" is a layout illustration in an informative how-to section and is attributed to no source, so it makes no claim the research must hold.
- `references.md` and `artifact.json` `meta.references` no longer list the six sources (the GDS Way, the DPR Y-statement template, the Thoughtworks Radar, Henderson's README, RFC 7322 and Atlassian's DACI decision template), and the two lists match.
- Changed rules recheck:
  - **record-states-rationale**, **record-names-decider** and **decision-log-stored-openly-with-history** each follow from their cited claims at SHOULD. Their accountability wording comes from `zimmermann-identify-decision-makers`.
  - Every cited claim exists in research.json, and no rule cites a `-prior` claim.
- Frontmatter: `summary` is 157 characters and describes the new text. `tags` and `related` fit the guideline.

## Rulings

- R1.1: fixed: **acknowledge-contradicted-decisions** is rewritten in new words from `gcp-include-previous-decision` and `azure-stored-openly` at SHOULD. Its build line matches, and the extra review-bar bullet is deleted.
- R1.2: fixed: practice (a) is only in **supersede-never-edit-accepted-records** and (b) and (c) are only in **supersession-links-both-ways**. **acknowledge-contradicted-decisions** is narrowed to the previous decision and why it changed. The build lines and the intro match.
- R1.3: fixed: the three rules are renamed to `record-states-rationale`, `record-names-decider` and `decision-log-stored-openly-with-history`. `renames.json` records each rename, and the build and review parts use the new names.
- R1.4: fixed: every listed statement in `rationale.md` and `writing-a-decision-record.md` is deleted or reworded to a cited claim. The six unused references are removed from `references.md` and from `meta.references`.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/decision-records` (guideline, v1.0.1): Pass 17 | Warn 1 | Fail 0. RESULT: CLEAN.

- FM-01 to FM-13 and GF-01 to GF-03 pass.
- [WARN] GF-04: there is no `## Compliance` section. The roled reviewer and build parts take its place under the current standard.
- The H1 lines inside the fenced example in `examples.md` are not real headings.
- The repo-wide `cookr validate` failures are `unknown-claim` rows in other guidelines, not this one.

lint: clean

verdict: pass
