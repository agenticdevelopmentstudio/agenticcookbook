# Write brief: activity-triggers

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers (existing)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/renames.json,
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
- load-by-activity-not-all: supported (claims: cc-rules-path-scoped-save-context, cc-skills-body-on-use, codex-skills-progressive-disclosure, ctx-eng-smallest-high-signal, ctx-eng-finite-resource, lost-middle-position-degrades, chroma-context-rot-nonuniform)
- filter-only-when-corpus-outgrows-context: supported (claims: contextual-retrieval-whole-kb-under-200k, lost-middle-more-documents-marginal, contextual-retrieval-20-chunks)
- guideline-declares-activities: supported (claims: cc-rules-paths-frontmatter, copilot-applyto, cursor-description-decides, skills-bp-description-critical, skill-creator-description-primary)
- triggers-field-in-meta: supported (claims: cc-rules-paths-frontmatter, copilot-applyto)
- query-union-of-triggers: supported (claims: pinecone-in-filter, copilot-both-files-used)
- principles-always-loaded: supported (claims: cc-memory-every-session-facts, cc-rules-no-paths-at-launch, ctx-eng-hybrid-strategy)
- keep-always-loaded-core-small: supported (claims: cc-memory-every-session-facts, cc-memory-size-200, cc-skills-every-turn, cc-skills-listing-budget, codex-agents-md-size-limit, codex-skills-catalog-budget)
- trigger-filtered-on-demand: supported (claims: cc-rules-skills-for-task-specific, skills-bp-metadata-preloaded, codex-skills-progressive-disclosure, ctx-eng-just-in-time)
- fallback-when-tags-miss: supported (claims: cursor-rule-types, cursor-description-decides, soler-monreal-consistency, furnas-vocabulary-problem, skill-creator-undertrigger)
- log-loaded-guidelines: supported (claims: cc-instructionsloaded-log, cc-hooks-instructionsloaded-observability)
- escalating-checkpoint-pattern: supported (claims: fowler-two-stage-pipeline, git-pre-commit-aborts, git-pre-push-prevents)
- pre-commit-checklist: slot (claims: git-pre-commit-aborts, fowler-keep-build-fast, fowler-two-stage-pipeline, pre-commit-checklist-prior)
- pre-pr-audit: supported (claims: fowler-two-stage-pipeline, git-pre-push-prevents, github-required-status-checks, precommit-pre-push-stage)
- check-cost-proportional-to-stakes: supported (claims: asvs-levels-increasing-depth, asvs-risk-reduction-vs-effort)
- trigger-index-location: unsupported (claims: trigger-index-location-prior)
- regenerate-index-after-change: unsupported (claims: regenerate-index-after-change-prior)
- trigger-index-not-hand-edited: unsupported (claims: trigger-index-not-hand-edited-prior)
- canonical-values-only: contradicted (claims: canonical-values-only-prior, z3919-nominate-candidate-term, z3919-candidates-not-admitted)
- triggers-from-canonical-taxonomy: contradicted (claims: triggers-from-canonical-taxonomy-prior, z3919-nominate-candidate-term, z3919-candidates-not-admitted, z3919-editor-reviews-candidates)
- one-to-five-triggers: slot (claims: so-five-tags-max, cursor-focused-scoped, one-to-five-triggers-prior)
- order-specific-to-general: unsupported (claims: order-specific-to-general-prior)
- triggers-guideline-only: unsupported (claims: triggers-guideline-only-prior)
- triggers-empty-until-classified: unsupported (claims: triggers-empty-until-classified-prior)
- favour-existing-trigger-values: supported (claims: z3919-editor-reviews-candidates, z3919-nominate-candidate-term, so-internal-synonyms-prevent-overlap)
- add-trigger-to-guide-first: supported (claims: z3919-nominate-candidate-term)
- editor-reviews-candidate-values: supported (claims: z3919-editor-reviews-candidates)
- canonical-trigger-vocabulary: supported (claims: niso-iso25964-retrieval-thesauri, niso-iso25964-skos-compatible, z3919-unambiguous-definition, z3919-scope-note-uses, z3919-single-preferred-term, z3919-cv-improves-precision-recall)
- trigger-one-meaning-one-label: supported (claims: z3919-one-meaning)
- trigger-single-canonical-label: supported (claims: z3919-single-preferred-term, skos-s14-one-preflabel, skos-primer-one-preferred-label)
- trigger-values-not-redundant: supported (claims: z3919-unambiguous-definition)
- trigger-scope-note-per-value: supported (claims: skos-primer-scopenote, skos-primer-definition, z3919-scope-note-uses)
- overlapping-values-say-which-applies: supported (claims: z3919-scope-note-uses)
- trigger-values-carry-key-terms: supported (claims: z3919-literary-warrant, z3919-user-warrant, z3919-organizational-warrant, skills-bp-key-terms, cc-skills-description-keywords, codex-skills-front-load-trigger-words, codex-skills-catalog-budget)
- trigger-change-history: supported (claims: z3919-history-note-date-of-entry, z3919-history-note-date-added)
- trigger-change-dated-with-person: supported (claims: z3919-change-date-and-person)
- significant-changes-in-history-note: supported (claims: skos-primer-historynote, z3919-scope-changes-history-notes)
- administrative-changes-in-change-note: supported (claims: skos-primer-changenote)
- history-note-records-succession: supported (claims: z3919-history-note-succession)
- rename-dated-in-history-note: supported (claims: z3919-modified-term-history-and-use-reference)
- rename-keeps-old-value-as-alias: supported (claims: z3919-modified-term-history-and-use-reference, skos-primer-altlabel)
- old-value-matched-not-shown: supported (claims: skos-primer-hiddenlabel)
- one-for-one-retag-automatically: supported (claims: z3919-one-for-one-automatic, so-tag-synonyms-remap, so-internal-merge-retags)
- retire-assesses-impact-and-migrates: supported (claims: z3919-impact-must-be-considered)
- retired-value-marked-retrieval-only: supported (claims: z3919-retained-term-marked)
- retired-value-points-to-successor: supported (claims: z3919-retained-term-marked, z3919-history-note-succession)
- no-delete-without-replacement: supported (claims: z3919-delete-without-replacement)
- vocabulary-periodic-review: supported (claims: z3919-review-policies, z3919-continuing-maintenance, niso-iso25964-five-year-review)
- review-tests-the-vocabulary: supported (claims: z3919-periodic-tests, z3919-testing-reasons)
- review-flags-overused-and-rare-values: supported (claims: z3919-overused-rare-terms, so-cull-single-use-tags)
- validate-trigger-values-mechanically: supported (claims: skos-few-integrity-conditions, skos-concept-any-number-of-schemes, cc-rules-unknown-fields-ignored, z3919-candidates-not-admitted, z3919-detect-duplicates)
- reject-unparseable-frontmatter: supported (claims: cc-rules-unparseable-frontmatter, cc-skills-malformed-frontmatter)
- measure-trigger-selection-with-labelled-tasks: supported (claims: manning-test-collection-three-parts, manning-relevance-to-need, skill-creator-20-queries, z3919-little-research-on-testing)
- task-set-size-reference-point: supported (claims: manning-50-information-needs, skill-creator-20-queries)
- evaluation-before-trigger-text: supported (claims: skills-bp-evaluations-first)
- evaluation-is-source-of-truth: supported (claims: skills-bp-evaluations-source-of-truth)
- hold-out-part-of-task-set: supported (claims: manning-wrong-to-report-tuned, manning-development-collection, skill-creator-split-and-repeat, skill-creator-test-score)
- repeat-runs-for-a-rate: supported (claims: skill-creator-split-and-repeat)
- report-recall-and-precision: supported (claims: manning-precision-defined, manning-recall-defined, z3919-recall-precision-measures, contextual-retrieval-one-minus-recall)
- tune-recall-first: unsupported (claims: tune-recall-first-prior, manning-precision-recall-trade-off)
- near-miss-negative-tasks: new (claims: skill-creator-near-misses, codex-skills-should-and-should-not)
- candidate-values-marked-until-approved: new (claims: z3919-candidate-marked, z3919-candidates-not-admitted)
- indexing-experiments-expose-vocabulary-problems: new (claims: z3919-indexing-experiments, soler-monreal-range)
- aliases-from-observed-usage: new (claims: so-synonyms-from-observed-usage, furnas-unlimited-aliasing, furnas-vocabulary-problem)
- rerun-evaluation-after-trigger-text-change: new (claims: cc-skills-plugin-eval, skill-creator-split-and-repeat)
- split-large-instruction-files: new (claims: cursor-under-500-lines, cursor-split-large-rules, cc-memory-size-200)

Second-check corrections, refuted (criteria 3 applies to these claims):
- fowler-two-stage-pipeline: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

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

- **canonical-values-only** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Z39.19 recommends that when no term fits, the indexer or searcher nominate a new candidate term rather than use one outside the vocabulary. (NISO; claim `z3919-nominate-candidate-term`)
  - from: Z39.19 wants management software to hold candidate terms apart, not admitted to the vocabulary until editors review and approve them. (NISO; claim `z3919-candidates-not-admitted`)
- **triggers-from-canonical-taxonomy** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Z39.19 recommends that when no term fits, the indexer or searcher nominate a new candidate term rather than use one outside the vocabulary. (NISO; claim `z3919-nominate-candidate-term`)
  - from: Z39.19 wants management software to hold candidate terms apart, not admitted to the vocabulary until editors review and approve them. (NISO; claim `z3919-candidates-not-admitted`)
  - from: Z39.19 has new and nominated terms reviewed by the vocabulary's editor, preferably an editorial board, deciding first whether an existing term already covers them. (NISO; claim `z3919-editor-reviews-candidates`)

## Leave out

- **trigger-index-location** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "An agent SHOULD query this one index: The trigger index lives at `cookbook/index/triggers.yaml` (generated by `cookr update`). It lists each guideline by its source folder, relative to `cookbook/`, under each trigger value it declares."
- **regenerate-index-after-change** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The trigger index MUST be regenerated after any trigger change: After adding or modifying guideline triggers, regenerate it with `cookr update`."
- **trigger-index-not-hand-edited** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The trigger index MUST NOT be edited by hand: The index is a generated artifact — do not edit it manually."
- **order-specific-to-general** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A guideline SHOULD list its triggers in this order: Order triggers from most specific to least specific."
- **triggers-guideline-only** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "The `triggers` field MUST be carried by guidelines only, as this row of the conventions' field table says: | `triggers` | Guideline only | Activity or context tags that make this guideline relevant to an AI agent."
- **triggers-empty-until-classified** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "A guideline whose triggers are not yet chosen MAY carry an empty list: Empty list `[]` if not yet classified."
- **tune-recall-first** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "Tuning trigger selection SHOULD raise recall first and then improve precision, because the two usually move in opposite directions."

## Slots

- **pre-commit-checklist** (slot `pre-commit-set-size`): declare `pre-commit-set-size` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: git's pre-commit hook runs before a commit is made and a non-zero exit aborts the commit. (git-scm.com; claim `git-pre-commit-aborts`)
  - from: Fowler holds the XP ten-minute build as reasonable for most projects' commit build. (martinfowler.com; claim `fowler-keep-build-fast`)
  - from: Fowler describes a two-stage pipeline: a fast commit build with localized tests, then a slower second stage with end-to-end tests. (martinfowler.com; claim `fowler-two-stage-pipeline`)
  - the old value, which returns as the team's setting: "Each commit SHOULD be checked against this set: **Pre-commit checklist** — a small mandatory set (~10 rules) triggered by `pre-commit`. Checked before every commit. Fast, focused, catches common issues."
- **one-to-five-triggers** (slot `triggers-per-guideline`): declare `triggers-per-guideline` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Stack Overflow caps a question at five tags. (Stack Overflow; claim `so-five-tags-max`)
  - from: Cursor/Grok Build says good rules are focused, actionable and scoped. (Grok Build documentation (docs.grok.com); claim `cursor-focused-scoped`)
  - the old value, which returns as the team's setting: "A classified guideline SHOULD carry from one to five triggers, the cap Stack Overflow puts on a question's tags."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Lost sentences in the draft before round 1

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json (a `moved` or `follows` entry, or, for a deliberate drop, a `dropped` entry whose reason names its evidence).

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is a `dropped` entry whose reason names the claims that refute it or leave it unsupported, never added uncovered.

- "`no-delete-without-replacement`: no value was deleted while guidelines still carried it without retagging them under a replacement."

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `cookbook/guidelines/cookbook/authoring/activity-triggers/rules.md`, rule `log-loaded-guidelines` (the only instance): no rule cites a claim that a `supported` verdict names. The `log-loaded-guidelines` verdict names `cc-hooks-instructionsloaded-observability` ("The InstructionsLoaded hook fires on eager and lazy loads, including path-matched rules, and exists for observability only", trust 78). No rule in the guideline cites it; only `rationale.md` uses it ("fires on eager and lazy loads alike and is for observability only, so the log is a debugging aid, never a gate"), and nothing in Rules carries that point. A check of every claim named by a `supported`, `new`, `slot` or `contradicted` verdict against every rule's citations found no other uncited claim. Fix: cite it in `log-loaded-guidelines`, which becomes `(claims: cc-instructionsloaded-log, cc-hooks-instructionsloaded-observability)`, and state what it covers in the rule, at SHOULD: the log covers eager loads and lazy ones (path-matched rules included), and it is for observability, not a gate on loading.
- R1.2: `rules.md`, unmerged overlaps: some rules require a practice that another rule already requires, and they are still separate rules (criteria 5, and `same-wording-same-provision` in rule-ownership-and-strength). Every instance:
    - `trigger-change-history` already requires a history note recording "the date it entered the vocabulary and any later changes" (from `z3919-history-note-date-added`: "the record of changes, if any"). `significant-changes-in-history-note` ("A significant change … SHOULD be recorded in its history note") repeats that practice for one kind of change. `rename-dated-in-history-note` ("the date of the rename SHOULD be recorded in its history note") repeats it for a rename, and `trigger-change-dated-with-person` already requires every change to be dated. All three are SHOULD.
    - `triggers-field-in-meta` ("A guideline SHOULD declare its triggers in a `triggers` field of its own frontmatter") already requires everything `guideline-declares-activities` ("Each guideline SHOULD declare the activities it serves") requires, since a guideline's triggers are the activities it serves. The second rule adds only its reasons. Both are SHOULD, and `triggers-field-in-meta` cites a subset of the other rule's claims.
    Fix: merge each group into one rule at SHOULD (the lowest strength in each group), keeping the narrower terms, and carry every claim the merged rules cited. For the first group, `trigger-change-history` would require a history note with the date of entry and each later significant change to the value's meaning, form or scope, a rename included, dated. For the second, the survivor would require a guideline to declare the activities it serves in a `triggers` field of its frontmatter, with the selection reasons and description claims kept. Add each merged-away name to `renames.json` and to `artifact.json` `rule_aliases`. Remove its lines from `a-build-must-establish.md` and `a-complete-review-must-establish.md`, and update the `rationale.md` and `changing-the-vocabulary.md` references to it.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "Never edit `cookbook/index/triggers.yaml` by hand.": judged fail by independent judge (opus): The prior quote of trigger-index-not-hand-edited bans hand edits to "the trigger index" but names no file; the path `cookbook/index/triggers.yaml` is in trigger-index-location's prior, which this entry does not follow.
- L2.2: Lossless failure: "Tag each guideline with the activities it serves, using only values from the cookbook's closed trigger vocabulary, so an agent loads the guidelines its current activity needs on top of a small always-loaded core." (moved to ['fallback-when-tags-miss', 'load-by-activity-not-all', 'slots']): judged fail by independent judge (opus): The targets carry loading by activity on a small core and the fallback, but none says to tag each guideline with the activities it serves using only values of the closed vocabulary; intro carries the whole sentence, and guideline-declares-activities, canonical-values-only and keep-always-loaded-core-small carry its parts.
- L2.3: Lossless failure: "Every agent host now loads context selectively." (moved to ['rationale']): judged fail by independent judge (opus): rationale narrows the claim to every agent host the research covers (four named hosts); the unqualified claim about every agent host is lost, and no rule or part carries it.
- L2.4: Lossless failure: "People tagging from a controlled vocabulary agree only 27.5-39.5% of the time, and selection by description under-triggers, so loading needs a fallback and a measurement." (moved to ['measure-trigger-selection-with-labelled-tasks', 'fallback-when-tags-miss']): judged fail by independent judge (opus): fallback-when-tags-miss keeps the 27.5-39.5% agreement and description under-triggering as the reason for a fallback, but no target ties them to the need for a measurement; measure-trigger-selection-with-labelled-tasks gives only the lack of published vocabulary tests, and no rule or part carries that reason for measuring.
- L2.5: Lossless failure: "No study backs "most effective" for graduated checkpoints, and no source states the proportional-cost rule.": judged fail by independent judge (opus): The reason's evidence is not true: the rationale does not say no source states a proportional-cost rule, and asvs-levels-increasing-depth and asvs-risk-reduction-vs-effort now support check-cost-proportional-to-stakes; the "most effective" half is rightly unsupported, but the reason names no true evidence for dropping the second half.
- L2.6: Lossless failure: "A hand edit to `cookbook/index/triggers.yaml`, or a trigger change committed without the index regenerated.": judged fail by independent judge (opus): The two prior quotes give regeneration and the hand-edit ban for "the trigger index" but no path; `cookbook/index/triggers.yaml` is in trigger-index-location's prior, which this entry does not follow.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.3: "Every agent host now loads context selectively." cannot be restored as written, because no claim covers it unqualified. research.json describes four hosts' own loading: Claude Code (cc-rules-path-scoped-save-context, cc-rules-no-paths-at-launch, cc-skills-body-on-use), Codex (codex-skills-progressive-disclosure), Cursor/Grok Build (cursor-rule-types) and Copilot (copilot-applyto, copilot-both-files-used). research.md names the same four as the hosts whose documentation "covers loading by activity". No claim speaks of every agent host. The draft's rationale keeps the sentence at the scope the claims support: "Every agent host the research covers (Claude Code, Codex, Cursor/Grok Build and Copilot) now loads context selectively". Dropping that qualifier would make the rationale say more than any research claim does, which source fidelity (rule follows from its claims) forbids. The unqualified universal is a claim the research leaves unsupported (the claims named above cover four hosts only), so the sentence should be recorded as a `dropped` entry with this evidence, not carried as written.
