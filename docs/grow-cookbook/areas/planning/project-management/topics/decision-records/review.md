# Review: decision-records

## Findings

- `rationale.md` and `writing-a-decision-record.md`: the round restores old-text statements that no claim of this research holds, written as "the earlier text said …" quotations. This brings back content that round 1 (R1.4) had removed and round 2 confirmed gone, and no claim is cited to justify bringing it back. Old text is an input, never evidence (routing.md). The guideline now also describes its own earlier version, which a builder or reviewer reading the compiled part cannot use. The write brief says to dispute a lost sentence that no claim can cover in disputes.md, not to add it back uncovered. disputes.md does not exist. Each instance:
  - `rationale.md` ¶1: "without a recorded motivation, a later team either accepts a decision blindly or reverses it blindly …" and "Writing the record also clarifies a group's thinking" (no claim; `azure-stored-openly` covers only the forgotten/debated/contradicted half).
  - `rationale.md` ¶2: the whole quoted prior MUST ("The MUST rule is kept, with no exception: …") and "the one firm rule". routing.md replaced this contradicted rule at SHOULD from `gcp-include-previous-decision` and `azure-stored-openly`.
  - `rationale.md` ¶2: "the earlier text counted the GDS Way among them too" (the GDS Way is no source of the research).
  - `rationale.md` ¶3: "MADR marks its decision-makers field optional" (`madr-decision-makers-field` does not say optional); "the GDS Way allows a clarification to update a record during implementation, and Henderson's teams find amending records works better for them" (neither is a source).
  - `rationale.md` ¶5: "one mining study of GitHub repositories found adoption of decision records low but growing" (no such source); "the Scrum and Kanban Guides define no decision record" (research.json `limitations`: the Kanban Guide was not read).
  - `writing-a-decision-record.md` step 1: "Spotify's teams reach such decisions through RFCs or engineering meetings and write the record of the outcome" (no claim; `spotify-team-defines-significant` does not hold it).
  - `writing-a-decision-record.md` step 2: "optional decision-makers, consulted and informed metadata" (not in `madr-decision-makers-field` or any MADR claim).
  - `writing-a-decision-record.md` step 6: "across repositories" is now stated as plain fact, with no "earlier text" label. `github-docs-link-pr-to-issue` does not hold it, so this is a factual statement against the cited claim. "Jira's link types are configurable and none of its defaults expresses supersession; Linear relates issues as related, blocking or blocked": no claim holds this, and `limitations` says Linear's documentation was not read.
  - `writing-a-decision-record.md`, closing tools paragraph: "log4brains publishes repository records as a searchable static site with a timeline" restates `log4brains-searchable`, which the second check refuted (its quote holds neither search nor a timeline). "uses MADR by default and needs no sequential file numbers" has no claim.

  Fix: delete every instance above. Put each corresponding lossless finding (L2.2–L2.10, L2.19–L2.23) in disputes.md, naming the missing or refuted claim (or the routing's SHOULD replacement for L2.2/L2.5), so the next round can rule each `disputed-accepted`.
- `references.md` and `artifact.json` `meta.references`: the round re-adds six sources that no claim cites and that are in no research source, reversing R1.4: the GDS Way (`https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html`), the Design Practice Repository Y-statement template (`https://github.com/socadk/design-practice-repository/...`), the Thoughtworks Technology Radar (`https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records`), Joel Parker Henderson's README (`https://raw.githubusercontent.com/joelparkerhenderson/...`), RFC 7322 (`https://www.rfc-editor.org/rfc/rfc7322.txt`) and Atlassian's DACI decision template (`https://www.atlassian.com/software/confluence/templates/decision`, in the merged Atlassian bullet). research.json contains none of these URLs. `rationale.md` itself calls the GDS Way "a source this research did not read", which contradicts listing it as a reference. Fix: remove all six from both lists (restore the Atlassian bullet to the DACI play and the Decisions blueprint), and dispute L2.11–L2.16 in disputes.md as references no claim uses.
- `rules.md` **supersede-never-edit-accepted-records** and its build line in `a-build-must-establish.md`: the restored clause "whose status alone is updated to point to it" (rule) and "only the old record's status was updated to point to it" (build line) bring back the overlap R1.2 removed. "The old record's status points to its replacement" is the practice **supersession-links-both-ways** requires ("the superseded record's status SHOULD mark it superseded and link to the record that replaces it"). Two rules requiring the same practice is an unmerged overlap (criteria 5). The "status alone" part is not an overlap: it is the immutability practice, held by `log4brains-immutable-status-changes` ("Only its status can change") and `aws-immutable-after-accept-or-reject`, which the rule cites. Fix: in the rule write "…supersedes the old one, of which only the status is then updated", and in the build line "…and only the old record's status was updated". Drop "to point to it" from both, so the pointing lives only in **supersession-links-both-ways**. That rule still carries the pointing, so L2.17 is met without the overlap.

## Checked

- The diff against draft-2 touches only `artifact.json` `meta.references`, `rules.md` (**supersede-never-edit-accepted-records**), `writing-a-decision-record.md` (steps 1, 2, 6, 8 and the tools paragraph), `what-a-reviewer-looks-for.md`, `a-build-must-establish.md` (one line), `rationale.md` and `references.md`. The part files on disk match `draft.md`.
- `what-a-reviewer-looks-for.md`: the rewritten "Above all" sentence restores "no decision contradicts an earlier one without a new record that names it" and "no decision changes an earlier one without a new record naming it and the earlier record marked superseded". It adds no requirement beyond **acknowledge-contradicted-decisions**, **supersede-never-edit-accepted-records**, **supersession-links-both-ways** and **keep-superseded-records-in-log**, all at SHOULD.
- `writing-a-decision-record.md` step 8: "leave the old record's text as it was: its status alone is updated" is informative and is held by `log4brains-immutable-status-changes` and `aws-immutable-after-accept-or-reject`.
- `rationale.md`: what it says of the current research is right. The acknowledgement is SHOULD. AWS, Microsoft, Google Cloud, Nygard, Fowler and PEP 1 keep the earlier decision visible. Only PEP 1 says "must", within its own process. The Kanban Guide was not read, as research.json `limitations` says.
- No rule in `rules.md` cites a `-prior` claim, and every cited claim of the changed rule exists in research.json.
- `renames.json` is unchanged, and no old rule name appears in any part.
- `intro.md` is unchanged and still says the guideline has no MUST rule, which matches routing.md (acknowledge-contradicted-decisions replaced at SHOULD).
- Frontmatter: `summary` is 156 characters and describes the text. `tags` and `related` are unchanged and fit. `meta.references` is the subject of the second finding.
- routing.md has no Leave out, no Slots and no Deduped questions, and owner-list.md has no splits, so no split or slot issue arises.
- `cookr roles check` on the folder passes.

## Rulings

- L2.1: fixed — `what-a-reviewer-looks-for.md` now checks that no decision changes an earlier one without a new record naming it and the earlier record marked superseded, carried at SHOULD by the supersession rules.
- L2.2: open — the MUST cannot be kept: routing.md replaces the contradicted rule at SHOULD. The author quoted the old MUST sentence into `rationale.md` instead of disputing the finding (new finding 1). Dispute it in disputes.md, citing the routing.
- L2.3: open — "accepts … blindly or reverses … blindly" has no claim. It was restored as a quotation of old text instead of disputed (new finding 1).
- L2.4: open — "clarifies a group's thinking" has no claim. It was restored as a quotation instead of disputed (new finding 1).
- L2.5: open — "the one firm rule" contradicts the routing's SHOULD replacement. It was restored as a quotation instead of disputed (new finding 1).
- L2.6: open — the GDS Way is no source of the research. It was restored as "the earlier text counted the GDS Way" instead of disputed (new finding 1).
- L2.7: open — "MADR marks its decision-makers field optional" is not in `madr-decision-makers-field`. It was restored as a quotation instead of disputed (new finding 1).
- L2.8: open — the GDS Way and Henderson are not sources of the research. They were restored as quotations instead of disputed (new finding 1).
- L2.9: open — the mining study is not a source. It was restored as a quotation instead of disputed (new finding 1).
- L2.10: open — `limitations` says the Kanban Guide was not read, so "the Kanban Guide defines no decision record" cannot be carried. It was restored as a quotation instead of disputed (new finding 1).
- L2.11: open — the GDS Way reference was re-added though no claim cites it (new finding 2). Dispute it instead.
- L2.12: open — the DPR Y-statement template reference was re-added though no claim cites it (new finding 2). Dispute it instead.
- L2.13: open — the Thoughtworks Radar reference was re-added though no claim cites it (new finding 2). Dispute it instead.
- L2.14: open — Henderson's README was re-added though no claim cites it (new finding 2). Dispute it instead.
- L2.15: open — RFC 7322 was re-added though no claim cites it (new finding 2). Dispute it instead.
- L2.16: open — the Atlassian DACI decision template URL was re-added though no claim cites it (new finding 2). Dispute it instead.
- L2.17: open — "status alone" is now carried, but "to point to it" reintroduces the overlap with **supersession-links-both-ways** (new finding 3). Keep "status alone" and drop "to point to it".
- L2.18: fixed — `what-a-reviewer-looks-for.md` restores "no decision contradicts an earlier one without a new record that names it", the no-edit check and "each superseded record's status links to its replacement", each held by a SHOULD rule.
- L2.19: open — no claim holds Spotify's RFCs and engineering meetings. It was restored as a quotation instead of disputed (new finding 1).
- L2.20: open — optional, consulted and informed are in no MADR claim. They were restored as a quotation instead of disputed (new finding 1).
- L2.21: open — "across repositories" is restored as plain fact, but `github-docs-link-pr-to-issue` does not hold it (new finding 1). Dispute it instead.
- L2.22: open — no claim holds the Jira and Linear facts, and `limitations` says Linear was not read. They were restored instead of disputed (new finding 1).
- L2.23: open — search and timeline rest on the refuted `log4brains-searchable`, and the MADR default and numbering have no claim. They were restored instead of disputed (new finding 1).

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/decision-records` (guideline, v1.0.1; compiled with cookr as instructed): Pass 22 | Warn 1 | Fail 0. RESULT: CLEAN.

- FM-01 to FM-13 (with FM-11a), GF-01 to GF-03, gf-named-rules, gf-rule-cites-research, informative-part-says-so, references-marked-normative-or-informative and gf-change-history pass.
- [WARN] GF-04: there is no `## Compliance` section. The review-focus and build-bar parts take its place.
- The repo-wide `cookr validate` failures are unknown-claim errors in other guidelines. None names this artifact.

lint: clean

verdict: fail
