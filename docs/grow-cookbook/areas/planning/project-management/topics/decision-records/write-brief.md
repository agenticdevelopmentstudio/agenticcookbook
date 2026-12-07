# Write brief: decision-records

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `intro.md`, second paragraph ("Linking between project records in general belongs to adc.guideline.planning.project-management.project-record-linking; only the links between a decision and the decisions it supersedes are this guideline's"): the scope statement contradicts the guideline's own rule `decision-links-to-its-work`. That rule requires links from a decision record to the issues that carry it out and to the code review that checks changes against it. Those are links between project records other than supersession links, so by the intro they belong to the sibling guideline. This is the only instance: the other rules that touch links (`superseded-record-links-to-replacement`, `acknowledge-contradicted-decisions` and `keep-superseded-records-in-log`) are all supersession links. Fix: reword the scope sentence so this guideline also claims a decision record's links to the work that carries it out and to the code review that checks it (`decision-links-to-its-work`). Linking between project records in general stays with project-record-linking.
- R1.2: `rationale.md` and `writing-a-decision-record.md`: the informative text states some things more strongly than the research does. There are three instances:
    1. `rationale.md`, paragraph 1: "Keeping the earlier decision visible is the strongest consensus in the research: AWS, Microsoft, Google Cloud, Nygard, Fowler and PEP 1 all keep it". The research doesn't rank this as the strongest consensus. research.md ("Where he differs") also records that Zimmermann allows outdated records to be deleted from the log (`zimmermann-supersede-or-delete`), and it calls that aside "the exception". The rationale drops the dissent and presents the point as unanimous. Fix: remove "the strongest consensus in the research" and name Zimmermann's deletion aside as the exception, as research.md does.
    2. `rationale.md`, paragraph 1: "Brevity matters most to Fowler, who keeps a record to a single page". Fowler says "typically a single page" (`fowler-brevity-single-page`) and elsewhere "just a couple of pages" (`fowler-short-couple-of-pages`), so "keeps a record to a single page" overstates him. Fix: "who keeps a record short, typically a single page".
    3. `writing-a-decision-record.md`, step 2: "A Y-statement … is leaner than Nygard's five sections" is stated as fact. research.md attributes it to the format's author: "Their author argues they are leaner" (`y-statements-leaner`, trust 52). Fix: attribute it, e.g. "and its author, Zimmermann, argues it is leaner than Nygard's five sections".
- R1.3: `references.md`: two references give titles that don't match the cited sources' titles in research.json.
    1. The Microsoft entry reads "*Architecture decision record*". The research citation title is "Maintain an architecture decision record (ADR)".
    2. The Zimmermann 2023 entry reads "*ADR creation*". The research citation title is "How to create Architectural Decision Records (ADRs) — and how not to".
    Fix: use the research titles.

## Lost sentences in the draft before round 2

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json in this same turn (a `moved` entry, with `follows` when it left with a rule the routing returned or replaced, or with `revised` naming the claim ids for a research-backed partial change; a `follows` entry; or, for a deliberate drop, a `dropped` entry whose reason names its evidence), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "Microsoft Azure Well-Architected, *Architecture decision record*: https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record"
- "Olaf Zimmermann, *ADR creation*: https://ozimmer.ch/practices/2023/04/03/ADRCreation.html"

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- lost-microsoft-reference: not lost but retitled for R1.3; the references line keeps the same URL under the source's own title, "Maintain an architecture decision record (ADR)", from the research.json citations of azure-append-only-supersede, azure-stored-openly, azure-justification-keeps-value and azure-start-at-onset; recorded in lossless.json as `moved` to references with `revised`.
- lost-zimmermann-2023-reference: not lost but retitled for R1.3; the references line keeps the same URL under the source's own title, "How to create Architectural Decision Records (ADRs) — and how not to", from the research.json citations of zimmermann-single-template, zimmermann-detail-in-separate-documents, zimmermann-dummy-alternative and zimmermann-do-not-defer; recorded in lossless.json as `moved` to references with `revised`.
