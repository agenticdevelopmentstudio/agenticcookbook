# Write brief: decision-records

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/decision-records/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- record-decisions-with-full-context: supported (claims: aws-minimum-context-decision-consequences, aws-faq-solutions-considered, nygard-context-forces, adr-templates-nygard-structure, gds-template-fields, zimmermann-context-underspecified)
- capture-rationale-alternatives-and-decider: supported (claims: azure-justification-keeps-value, aws-focus-on-reason, aws-intro-unjustified-decision, fowler-brief-rationale, madr-chosen-option-justified, gcp-decision-and-reasons, adr-org-single-decision)
- decision-has-rationale-and-decider: supported (claims: madr-decision-makers-field, pep1-delegate-records-decider, daci-single-approver, zimmermann-identify-decision-makers, gcp-authors-and-team, aws-accept-timestamp-stakeholders, gds-template-fields)
- alternatives-are-recorded: supported (claims: azure-alternatives-ruled-out, fowler-list-serious-alternatives, madr-considered-options, adr-templates-options-pros-cons, aws-faq-solutions-considered, pep1-alternate-designs, rust-rfc-alternatives-rationale, gcp-key-options, ghblog-alternatives-considered, y-statement-neglected-alternatives, zimmermann-alternatives-not-recorded, zimmermann-rejection-justified, zimmermann-sprint-one-option)
- no-dummy-alternatives: supported (claims: zimmermann-dummy-alternative, zimmermann-criteria-reverse-engineered)
- record-consequences-good-and-bad: supported (claims: nygard-all-consequences, azure-avoid-hiding-consequences, aws-faq-all-trade-offs, madr-good-and-bad-consequences, rust-rfc-drawbacks, zimmermann-fairy-tale, zimmermann-free-lunch-coupon, zimmermann-no-negative-consequences)
- record-decision-date: supported (claims: madr-date-field, gds-template-fields, gcp-timestamp, aws-accept-timestamp-stakeholders, pep1-created-date, rust-rfc-start-date)
- record-status-lifecycle: supported (claims: nygard-status-values, fowler-status-lifecycle, madr-status-values, azure-status-tracking, aws-faq-all-trade-offs, aws-reject-with-reason, gds-template-fields, adr-tooling-pyadr-lifecycle)
- one-decision-per-short-record: supported (claims: nygard-single-decision, nygard-one-or-two-pages, nygard-large-documents-not-kept-up, fowler-short-couple-of-pages, fowler-brevity-single-page, aws-blog-single-decision, adr-org-single-decision, madr-single-decision-and-rationale, azure-pithy-records, azure-split-phases, zimmermann-mega-adr)
- record-significant-decisions-only: supported (claims: azure-only-significant-choices, aws-adr-per-significant-decision, nygard-significant-decisions, gds-ad-definition, spotify-team-defines-significant)
- record-rejected-proposals: supported (claims: aws-reject-with-reason, pep1-rejected-recorded, pep1-rejected-ideas-reasoning, madr-status-values)
- record-confidence-level: supported (claims: azure-confidence-level, fowler-confidence-level, madr-confidence-and-revisit, zimmermann-disclose-confidence)
- decisions-findable-and-linked: supported (claims: azure-stored-openly, aws-central-location, aws-intro-not-captured, gds-share-accessible, nygard-repository-visible, fowler-keep-in-source-repo, gcp-version-control, gcp-wiki-for-access, aws-preserve-history, aws-faq-all-trade-offs, pep1-revision-history, scrum-decisions-visible-in-artifacts, prince2-issue-register-decisions)
- decision-links-to-its-work: supported (claims: aws-reference-in-reviews, aws-code-review-links-adr, madr-confirmation, madr-links-to-issue-systems, ghblog-adr-before-pull-request, github-docs-link-pr-to-issue, jira-link-work-items)
- acknowledge-contradicted-decisions: contradicted (claims: acknowledge-contradicted-decisions-prior, aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, azure-stored-openly, aws-blog-link-superseded, gcp-include-previous-decision, nygard-status-values, fowler-status-lifecycle, pep1-superseded-by-replaces)
- supersede-never-edit-accepted-records: supported (claims: aws-accepted-immutable-supersede, aws-immutable-after-accept-or-reject, azure-append-only-supersede, fowler-status-lifecycle, fowler-short-couple-of-pages, log4brains-immutable-status-changes, pep1-historical-document, adr-tools-supersede-command)
- supersession-links-both-ways: supported (claims: nygard-status-values, fowler-status-lifecycle, madr-status-values, aws-blog-link-superseded, azure-append-only-supersede, adr-tools-supersede-command, adr-tools-reverse-link, pep1-superseded-by-replaces)
- backfill-undocumented-decisions: supported (claims: azure-backfill-brownfield, spotify-undocumented-decisions, spotify-peer-review-finds-undocumented, zimmermann-backfill-alternatives-light)
- decision-record-has-an-owner: new (claims: aws-adr-ownership, aws-blog-author-owns, aws-preserve-history, daci-driver)
- review-record-before-acceptance: new (claims: aws-faq-review-before-accepting, gds-submit-for-review, aws-blog-author-owns, log4brains-pull-request-process)
- record-states-decision-drivers: new (claims: madr-decision-drivers, gcp-key-options, zimmermann-criteria-explicit, nygard-context-forces)
- record-decision-when-made: new (claims: ghblog-capture-at-time, zimmermann-do-not-defer, azure-start-at-onset)
- use-one-agreed-template: new (claims: gds-template-fields, zimmermann-single-template, zimmermann-template-inconsistent, adr-templates-many-formats, y-statements-leaner)
- decision-log-has-an-index: new (claims: confluence-decision-log-index, aws-central-location, adr-org-decision-log, madr-finding-records-hard, log4brains-searchable, adr-tooling-backstage-search)
- keep-design-detail-out-of-decision-records: new (claims: aws-blog-separate-design, azure-not-design-guides, zimmermann-detail-in-separate-documents)
- keep-superseded-records-in-log: new (claims: nygard-keep-superseded, aws-preserve-history, pep1-historical-document, pep1-resolution-link, log4brains-immutable-status-changes, zimmermann-supersede-or-delete)
- match-decision-level-to-scope: new (claims: gds-decision-level, daci-single-approver)
- review-decision-log-regularly: new (claims: aws-schedule-reviews, zimmermann-regular-reviews, gds-regular-review)

Second-check corrections, refuted (criteria 3 applies to these claims):
- zimmermann-do-not-defer: refuted (quote-found yes, supports-claim partly); trust 58 -> 38; a rule citing it cannot carry MUST
- gds-template-fields: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- log4brains-searchable: refuted (quote-found yes, supports-claim partly); trust 58 -> 38; a rule citing it cannot carry MUST
- zimmermann-supersede-or-delete: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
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

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, **acknowledge-contradicted-decisions**: the contradicted rule is still in its prior words (criteria 5, contradicted rule replaced from its claims). The prior text was "A decision that changes or reverses an earlier recorded decision MUST acknowledge the change: it is written as a new record that names the earlier decision, and the earlier record is marked superseded, so no decision contradicts an earlier one unknowingly." The new text keeps that sentence nearly word for word: "A decision that changes or reverses an earlier recorded decision SHOULD be written as a new record that names the earlier decision and states why it changed, with the earlier record marked superseded, so that no decision contradicts an earlier one unknowingly." The only changes are MUST to SHOULD and the added "states why it changed". The same prior wording carries into `a-build-must-establish.md` ("no decision changes an earlier one without a new record naming it … and the earlier record marked superseded") and into the second bullet of `a-complete-review-must-establish.md`. That second bullet is left over from the prior MUST and only repeats the first bullet's SHOULD line. Fix: write the rule afresh from the routing's claims. What the claims support that the other supersession rules do not already require is `gcp-include-previous-decision` (an adjusted decision includes the previous decision and why it changed) and `azure-stored-openly` (an unrecorded change contradicts an earlier decision unknowingly). Write it from those at SHOULD, in new words. Rewrite its build line to match, and delete the extra review-bar bullet.
- R1.2: `rules.md`, the supersession rules overlap and are not merged (criteria 5, merge; overlapping-rules-merge-at-lower-strength). Three rules require the same practice: **acknowledge-contradicted-decisions**, **supersede-never-edit-accepted-records** and **supersession-links-both-ways**. Each instance:
    - (a) "a changed decision is a new record, not an edit". acknowledge says "SHOULD be written as a new record"; supersede-never-edit says "a changed decision is proposed as a new record that, once accepted, supersedes the old one".
    - (b) "the old record is marked superseded and points to its replacement". acknowledge says "with the earlier record marked superseded"; supersede-never-edit says "whose status alone is updated to point to it"; supersession-links-both-ways says "the superseded record's status SHOULD link to the record that replaces it".
    - (c) "the new record names the old one". acknowledge says "a new record that names the earlier decision"; supersession-links-both-ways says "the new record SHOULD name the one it supersedes".
    All three are SHOULD, so a merge changes no strength, but the practice is stated two or three times and is checked twice in `a-build-must-establish.md`. Fix: give each practice exactly one rule.
    - Keep (a) only in supersede-never-edit-accepted-records, and drop its "whose status alone is updated to point to it" clause.
    - Keep (b) and (c) only in supersession-links-both-ways.
    - Narrow acknowledge-contradicted-decisions to what remains: the new record says why the decision changed, as in the finding above. Alternatively, merge it into one of the other two and list the merged-away name in `renames.json`.
    Update the three build lines and the intro sentence that restates them.
- R1.3: `rules.md`, rule names that promise what the rule does not require (overpromising-name-renamed-with-alias; gf-named-rules). Each instance:
    - **capture-rationale-alternatives-and-decider** now requires only the reason for the decision. Alternatives are in alternatives-are-recorded and the decider is in decision-has-rationale-and-decider.
    - **decision-has-rationale-and-decider** now requires only naming who decided. The rationale is in capture-rationale-alternatives-and-decider.
      These two names both say "rationale … and decider" while each requires a different half. A reader cannot tell them apart by name, and they look like an unmerged overlap.
    - **decisions-findable-and-linked** requires only open storage with a history. Linking is decision-links-to-its-work.
    Fix: rename each to what it requires, for example `record-states-rationale`, `record-names-decider` and `decision-log-stored-openly-with-history`. Record each as `"old-name": "new-name"` in `renames.json`, which does not exist yet, and rename the matching lines in `a-build-must-establish.md` and `a-complete-review-must-establish.md`.
- R1.4: Informative parts and references carry old-text content that this topic's research does not hold (source fidelity: write from research.md and research.json alone; old-text-is-input-not-evidence). Fix: delete each statement, or reword it to what a cited claim says. Remove the references that no claim or research source uses from `references.md` and from `meta.references` in `artifact.json`. Each instance:
    - `rationale.md`, paragraph 1: "a later team either accepts a decision blindly or reverses it blindly" and "Writing the record also clarifies a group's thinking". No claim holds either.
    - `rationale.md`, paragraph 1: "the GDS Way" is listed among the sources that keep the earlier decision visible. The GDS Way is not a source of this research.
    - `rationale.md`, paragraph 2: "the GDS Way allows a clarification to update a record during implementation", "Henderson's teams find amending records works better for them" and "MADR marks its decision-makers field optional". The research has no GDS Way or Henderson source, and `madr-decision-makers-field` says nothing about the field being optional.
    - `rationale.md`, paragraph 3 contradicts paragraph 2. It says "A clarification does not edit an accepted record in place: every vendor source supersedes instead" after paragraph 2 said a clarification may update a record. It also says "A superseded record is kept and is not ever deleted", an absolute that **keep-superseded-records-in-log** states only at SHOULD.
    - `rationale.md`, paragraph 3: "The questions an earlier version left open for the owner are settled by the research". The research settles no earlier owner questions; it has `open_questions: []` and no record of the old ones.
    - `rationale.md`, paragraph 4: "One mining study of GitHub repositories found adoption of decision records low but growing" (no such source in the research) and "the Kanban Guide defines none either" (research.json `limitations` says the Kanban Guide was not read).
    - `writing-a-decision-record.md`:
      - step 1, "Spotify's teams reach such decisions through RFCs or engineering meetings": no claim holds it.
      - step 2, "MADR adds … optional decision-makers, consulted and informed metadata": consulted, informed and optional are not in the research.
      - step 6, "across repositories" (GitHub), "Jira's link types are configurable and none of its defaults expresses supersession" and "Linear relates issues as related, blocking or blocked": the research holds none of these, and its `limitations` says Linear's documentation was not read.
      - closing paragraph, "log4brains … searchable static site with a timeline": this rests on `log4brains-searchable`, which the second check refuted because its quote holds neither search nor a timeline.
      - closing paragraph, "uses MADR by default and needs no sequential file numbers": no claim holds it.
    - `references.md` and `artifact.json` `meta.references` list six sources that appear in no claim citation and no research source:
      - The GDS Way (`https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html`)
      - The Design Practice Repository Y-statement template (`https://github.com/socadk/design-practice-repository/...`)
      - The Thoughtworks Technology Radar (`https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records`)
      - Joel Parker Henderson's README (`https://raw.githubusercontent.com/joelparkerhenderson/...`)
      - RFC 7322 (`https://www.rfc-editor.org/rfc/rfc7322.txt`)
      - Atlassian's DACI decision template (`https://www.atlassian.com/software/confluence/templates/decision`)

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`acknowledge-contradicted-decisions`: no decision changes an earlier one without a new record naming it and the earlier record marked superseded." (moved to ['what-a-reviewer-looks-for']): the matched clause drops its negation; the number(s) 1; the word(s) 'without' (in 'that a record adjusting an earlier decision includes the previous decision and why it changed')
- L2.2: Lossless failure: "The MUST rule is kept, with no exception: `acknowledge-contradicted-decisions`: every decision that changes or reverses an earlier one is a new record that names it, and the earlier record is marked superseded." (moved to ['rationale', 'what-a-reviewer-looks-for', 'writing-a-decision-record']): judged fail by independent judge (opus): The MUST level and 'with no exception' are lost: the rule is now SHOULD and the guideline says it has no MUST rule. The practice itself is carried at SHOULD by rules acknowledge-contradicted-decisions, supersede-never-edit-accepted-records and supersession-links-both-ways and by a-complete-review-must-establish; no part keeps it at MUST.
- L2.3: Lossless failure: "Without a recorded motivation, a later team either accepts a decision blindly or reverses it blindly, and a decision that is never recorded is likely to be forgotten, debated again or contradicted without anyone knowing." (moved to ['rationale']): 'rationale' holds 68% of its content words; at least 80% needed
- L2.4: Lossless failure: "Writing the record also clarifies a group's thinking, and brevity matters most." (moved to ['rationale']): 'rationale' holds 50% of its content words; at least 80% needed
- L2.5: Lossless failure: "That is why the minimum is context, decision and consequences, why the rationale and the losing options go in, and why the one firm rule is that a changed decision acknowledges the one it changes." (moved to ['rationale', 'intro']): judged fail by independent judge (opus): Rationale keeps the minimum, the rationale and losing options, and the acknowledgement, but drops 'the one firm rule': it now calls the acknowledgement a recommendation. Rule acknowledge-contradicted-decisions carries it only at SHOULD; no part keeps it as a firm rule.
- L2.6: Lossless failure: "The acknowledgement is the strongest consensus in the research: AWS, Microsoft, Google Cloud, Nygard, Fowler, the GDS Way and PEP 1 all keep the earlier decision visible." (moved to ['rationale']): the matched clause drops the number(s) 1 (in 'Keeping the earlier decision visible is the strongest consensus in the research')
- L2.7: Lossless failure: "Nygard's original record and the GOV.UK template have no alternatives section, and MADR marks its decision-makers field optional, so the research supports naming the decider and recording alternatives as recommendations." (moved to ['rationale', 'record-names-decider', 'what-a-reviewer-looks-for']): the matched clause drops its negation (in 'and the UK government template lists its fields without an alternatives section')
- L2.8: Lossless failure: "Immutability is a recommendation too: the GDS Way allows a clarification to update a record during implementation, and Henderson's teams find amending records works better for them, while Microsoft, AWS and Fowler keep accepted records unchanged." (moved to ['rationale']): 'rationale' holds 59% of its content words; at least 80% needed
- L2.9: Lossless failure: "One mining study of GitHub repositories found adoption of decision records low but growing, which is context, not support." (moved to ['rationale']): 'rationale' holds 43% of its content words; at least 80% needed
- L2.10: Lossless failure: "The Scrum and Kanban Guides define no decision record, and the primary texts of PMBOK, ISO 21502, PRINCE2, SAFe and LeSS were not reachable." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps that the Scrum Guide defines no decision record and that PMBOK, ISO 21502, PRINCE2, SAFe and LeSS were not reachable, but no longer says the Kanban Guide defines no decision record: it is now 'not read or not reachable'. No rule or part carries the Kanban claim.
- L2.11: Lossless failure: "The GDS Way, *Architecture decisions*: https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html" (moved to ['references']): 'references' holds 38% of its content words; at least 80% needed
- L2.12: Lossless failure: "Design Practice Repository, *Y-statement ADR template*: https://github.com/socadk/design-practice-repository/blob/master/artifact-templates/DPR-ArchitecturalDecisionRecordYForm.md" (moved to ['references']): 'references' holds 38% of its content words; at least 80% needed
- L2.13: Lossless failure: "Thoughtworks Technology Radar, *Lightweight Architecture Decision Records*: https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records" (moved to ['references']): 'references' holds 47% of its content words; at least 80% needed
- L2.14: Lossless failure: "Joel Parker Henderson, *Architecture decision record*: https://raw.githubusercontent.com/joelparkerhenderson/architecture-decision-record/main/README.md" (moved to ['references']): 'references' holds 47% of its content words; at least 80% needed
- L2.15: Lossless failure: "RFC 7322, *RFC Style Guide*: https://www.rfc-editor.org/rfc/rfc7322.txt" (moved to ['references']): 'references' holds 38% of its content words; at least 80% needed
- L2.16: Lossless failure: "Atlassian, DACI decision template and Decisions blueprint: https://www.atlassian.com/software/confluence/templates/decision, https://confluence.atlassian.com/doc/decisions-blueprint-339739406.html" (moved to ['references']): judged fail by independent judge (opus): references keeps the Decisions blueprint URL but replaces the DACI decision template URL (atlassian.com/software/confluence/templates/decision) with the DACI play page; no rule or part carries the template URL.
- L2.17: Lossless failure: "**supersede-never-edit-accepted-records**: An accepted decision record SHOULD NOT be edited to change its decision; a changed decision is proposed as a new record that, once accepted, supersedes the old one, whose status alone is updated to point to it. (claims: accepted-records-immutable, adr-tools-supersede-command, clarifications-may-amend)" (moved to ['supersede-never-edit-accepted-records', 'intro']): judged fail by independent judge (opus): The rule keeps no edit of an accepted record and supersession by a new record, but drops that the old record's status alone is updated to point to the new one; intro does not say so either. supersession-links-both-ways carries the status pointing to the replacement, and writing-a-decision-record says log4brains changes only a record's status (informative); no rule keeps 'status alone'.
- L2.18: Lossless failure: "Above all, checks that no decision contradicts an earlier one without a new record that names it, that no accepted record was edited to change its decision, and that each superseded record's status links to its replacement." (moved to ['intro', 'rationale']): the matched clause drops the word(s) 'without' (in 'A later decision that changes an earlier one never silently contradicts it') | its negation (in 'Microsoft and Fowler supersede an accepted record rather than edit it')
- L2.19: Lossless failure: "Spotify's teams reach such decisions through RFCs or engineering meetings and write the record of the outcome." (moved to ['record-significant-decisions-only']): 'record-significant-decisions-only' holds 46% of its content words; at least 80% needed
- L2.20: Lossless failure: "MADR adds Decision Drivers, Considered Options with pros and cons, and optional decision-makers, consulted and informed metadata." (moved to ['writing-a-decision-record']): 'writing-a-decision-record' holds 71% of its content words; at least 80% needed
- L2.21: Lossless failure: "On GitHub a pull request links to its issues by a keyword in its description or a commit message, across repositories." (moved to ['writing-a-decision-record']): judged fail by independent judge (opus): writing-a-decision-record keeps that a pull request links to its issues by a keyword in its description or a commit message, but drops 'across repositories'; no rule or part carries it.
- L2.22: Lossless failure: "Jira's link types are configurable and none of its defaults expresses supersession; Linear relates issues as related, blocking or blocked." (moved to ['writing-a-decision-record']): 'writing-a-decision-record' holds 40% of its content words; at least 80% needed
- L2.23: Lossless failure: "Tools that keep a log: adr-tools creates numbered records in the repository; log4brains publishes repository records as a searchable static site with a timeline, uses MADR by default and needs no sequential file numbers; Confluence's Decisions blueprint indexes a space's decisions as a decision log." (moved to ['writing-a-decision-record', 'rationale']): judged fail by independent judge (opus): writing-a-decision-record keeps adr-tools, log4brains publishing a static website and Confluence's blueprint, but loses that log4brains' site is searchable with a timeline, uses MADR by default and needs no sequential file numbers; rationale says only that the research fixes no numbering scheme. No rule or part carries the rest.

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `rationale.md` and `writing-a-decision-record.md`: the round restores old-text statements that no claim of this research holds, written as "the earlier text said …" quotations. This brings back content that round 1 (R1.4) had removed and round 2 confirmed gone, and no claim is cited to justify bringing it back. Old text is an input, never evidence (routing.md). The guideline now also describes its own earlier version, which a builder or reviewer reading the compiled part cannot use. The write brief says to dispute a lost sentence that no claim can cover in disputes.md, not to add it back uncovered. disputes.md does not exist. Each instance:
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
- R3.2: `references.md` and `artifact.json` `meta.references`: the round re-adds six sources that no claim cites and that are in no research source, reversing R1.4: the GDS Way (`https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html`), the Design Practice Repository Y-statement template (`https://github.com/socadk/design-practice-repository/...`), the Thoughtworks Technology Radar (`https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records`), Joel Parker Henderson's README (`https://raw.githubusercontent.com/joelparkerhenderson/...`), RFC 7322 (`https://www.rfc-editor.org/rfc/rfc7322.txt`) and Atlassian's DACI decision template (`https://www.atlassian.com/software/confluence/templates/decision`, in the merged Atlassian bullet). research.json contains none of these URLs. `rationale.md` itself calls the GDS Way "a source this research did not read", which contradicts listing it as a reference. Fix: remove all six from both lists (restore the Atlassian bullet to the DACI play and the Decisions blueprint), and dispute L2.11–L2.16 in disputes.md as references no claim uses.
- R3.3: `rules.md` **supersede-never-edit-accepted-records** and its build line in `a-build-must-establish.md`: the restored clause "whose status alone is updated to point to it" (rule) and "only the old record's status was updated to point to it" (build line) bring back the overlap R1.2 removed. "The old record's status points to its replacement" is the practice **supersession-links-both-ways** requires ("the superseded record's status SHOULD mark it superseded and link to the record that replaces it"). Two rules requiring the same practice is an unmerged overlap (criteria 5). The "status alone" part is not an overlap: it is the immutability practice, held by `log4brains-immutable-status-changes` ("Only its status can change") and `aws-immutable-after-accept-or-reject`, which the rule cites. Fix: in the rule write "…supersedes the old one, of which only the status is then updated", and in the build line "…and only the old record's status was updated". Drop "to point to it" from both, so the pointing lives only in **supersession-links-both-ways**. That rule still carries the pointing, so L2.17 is met without the overlap.
