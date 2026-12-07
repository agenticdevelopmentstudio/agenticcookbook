# Write brief: decision-records

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/decision-records/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/decision-records/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/decision-records/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: `rules.md`: four rule names promise practices their text does not require, so two names read as duplicates and two point at other rules' practices (recipe-quality cross-recipe-consistency, must-name-differing-concepts-distinctly). Every instance: (1) `capture-rationale-alternatives-and-decider` requires only the reason for the decision; alternatives are `alternatives-are-recorded` and the decider is `decision-has-rationale-and-decider`. (2) `decision-has-rationale-and-decider` requires only naming who decided; the rationale is the rule above, so the two names both say "rationale and decider". (3) `decisions-findable-and-linked` requires an open store that keeps history; linking is `decision-links-to-its-work`. (4) `supersession-links-both-ways` requires only the superseded record's status to link to its replacement, one way; the new record naming the old is `acknowledge-contradicted-decisions`. Fix: rename each to what it requires (for example `record-gives-rationale`, `record-names-decider`, `store-decision-log-openly-with-history`, `superseded-record-links-to-replacement`), carry the new names into `a-build-must-establish.md` and `a-complete-review-must-establish.md`, and write `renames.json` with one `"old-name": "new-name"` entry each.
- R1.2: `rules.md`, "Changing a decision": the same practice is required by more than one rule, left as separate rules (criteria 5, merge). Every instance: (1) "a changed decision is written as a new record that supersedes the old one" is required by both `acknowledge-contradicted-decisions` ("write the change as a new record") and `supersede-never-edit-accepted-records` ("a changed decision is proposed as a new record that, once accepted, supersedes the old one"), on the shared claims `aws-accepted-immutable-supersede`, `aws-immutable-after-accept-or-reject` and `azure-append-only-supersede`. (2) "the old record's status points to its replacement" is required by both `supersede-never-edit-accepted-records` ("whose status alone is updated to point to it") and `supersession-links-both-ways`. All are SHOULD, so no strength is at stake. Fix: give each practice one rule: narrow `supersede-never-edit-accepted-records` to "An accepted decision record SHOULD NOT be edited to change its decision; only its status changes", leaving the new record to `acknowledge-contradicted-decisions` and the link to `supersession-links-both-ways` (or merge them and list the merged-away names in `renames.json`).
- R1.3: `a-build-must-establish.md`, line `record-decision-when-made`: the line checks what its rule does not say and contradicts a sibling rule. "each record's date is the date its decision was made, not a later one" contradicts `record-decision-date`, which allows the date the decision was "made or last updated" (`madr-date-field`: "when the decision was last updated"); "the log's first record dates from the start of the work, unless the log was started on an existing system and its earlier records are marked as backfilled" adds a backfill-marking condition no rule states. It is the only build line that goes beyond its rule. Fix: "each record was written when its decision was made, and the log was started when the work it covers started and has been kept up since."
- R1.4: `rules.md`, `record-decision-when-made`: one rule bundles two independent practices under two SHOULDs, recording each decision when it is made (`ghblog-capture-at-time`, `zimmermann-do-not-defer`) and starting the log when the work starts and keeping it for the work's lifespan (`azure-start-at-onset`); a record can pass one and fail the other (recipe-quality behavioral-requirements, must-not-bundle-behaviors-into-one-requirement). It is the only rule with two separately testable practices. Fix: split it into two named rules, `record-decision-when-made` (timing of each record) and a new rule for starting and keeping the log with the work (for example `start-decision-log-with-the-work`, claim `azure-start-at-onset`), each with its own build-bar and review-bar line.
- R1.5: `rationale.md`, second paragraph: "Most rules are recommendations because the sources disagree on the template … so the research supports naming the decider and recording alternatives as recommendations" gives a reason the research does not. research.md puts the strength on the sources' own wording: AWS and Fowler state the practices at "should", Azure as an imperative inside advisory guidance, Nygard at "may", and only PEP 1 says "must", inside its own process (recipe-quality source-fidelity). Fix: say the rules are SHOULD because the sources that state them state them as recommendations, and cite that instead of template disagreement.
- R1.6: `intro.md`, first paragraph: "the old record's status should link to its replacement" uses a lowercase "should" for a requirement, in an intro that otherwise states the rules in plain present tense (recipe-quality behavioral-requirements, must-write-rfc-keywords-in-all-caps / must-not-treat-lowercase-keywords-as-normative). It is the only lowercase keyword in the guideline. Fix: "and the old record's status links to its replacement."

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "Following it means keeping every MUST rule below and keeping each SHOULD rule or stating why a record departs from it.": judged fail by independent judge (opus): Beyond the prior MUST rule, the sentence states the general bar of keeping each SHOULD rule or stating the departure, which the prior quote lacks; the intro carries that clause, so the sentence is a moved entry to intro that also follows acknowledge-contradicted-decisions.
- L2.2: Lossless failure: "Above all, checks that no decision contradicts an earlier one without a new record that names it, that no accepted record was edited to change its decision, and that each superseded record's status links to its replacement." (moved to ['what-a-reviewer-looks-for']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps all three checks (now adding the reason and keeping the record in the log), but loses "Above all": no rule or part of this artifact ranks these checks first; that priority came from the MUST acknowledge-contradicted-decisions the routing replaced, so the sentence also follows that rule.
- L2.3: Lossless failure: "A Y-statement puts the context, the requirement, the chosen option, the rejected options and the accepted downside in one sentence.": judged fail by independent judge (opus): The evidence is not true: y-statement-neglected-alternatives itself claims the one-sentence form with context, concern, chosen option, neglected alternatives, quality and accepted downside; no rule or part states that structure (examples.md only shows one), and its supported practice is lost.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.1: the judge's remedy, a `moved` entry to intro, is refused by `cookr roles lossless` ("the matched clause drops its MUST (in 'Following it means keeping each SHOULD rule below')"): the sentence's MUST clause restated acknowledge-contradicted-decisions, the only MUST rule, which the routing replaced at SHOULD from aws-immutable-after-accept-or-reject, fowler-status-lifecycle and azure-append-only-supersede, so no MUST rule is left for the intro to name truthfully; the entry stays a `follows` entry of acknowledge-contradicted-decisions, its reason now naming the intro sentence that carries the SHOULD clause reworded.

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "Following it means keeping every MUST rule below and keeping each SHOULD rule or stating why a record departs from it.": judged fail by independent judge (opus): It says more than the prior MUST rule: keeping each SHOULD rule or stating why a record departs from it is not in the prior quote, though the intro's last sentence carries it.
- L3.2: Lossless failure: "Above all, checks that no decision contradicts an earlier one without a new record that names it, that no accepted record was edited to change its decision, and that each superseded record's status links to its replacement.": judged fail by independent judge (opus): It says more than the prior MUST rule: the checks that no accepted record was edited to change its decision and that each superseded record's status links to its replacement are not in the prior quote, though what-a-reviewer-looks-for, supersede-never-edit-accepted-records and superseded-record-links-to-replacement carry them; only the 'above all' emphasis is carried by none.
