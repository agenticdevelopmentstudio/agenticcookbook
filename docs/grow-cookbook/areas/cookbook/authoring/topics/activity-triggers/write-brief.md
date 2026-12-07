# Write brief: activity-triggers

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers (existing topic, its current text in docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/activity-triggers/routing.md (what the rules settled; below).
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

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, unmerged overlaps (criteria 5: two or more rules requiring the same practice left as separate rules). Every instance: (1) `load-by-activity-not-all` ("load the guidelines its current activity selects, not every guideline") and `trigger-filtered-on-demand` ("loaded just in time when the current activity's trigger selects them") require the same practice, both SHOULD; their build lines say the same thing twice. (2) `escalating-checkpoint-pattern` ("a fast check before each commit and a broader one at a later checkpoint") restates the whole of `pre-commit-checklist` (a small, fast set checked before every commit) and `pre-pr-audit` (a broader set checked before a change merges), all SHOULD. (3) `canonical-values-only` ("`triggers` SHOULD hold only values admitted to the trigger vocabulary … the candidate kept out of the vocabulary until its editors have reviewed and approved it"), `triggers-from-canonical-taxonomy` ("take its values from one trigger vocabulary … deciding first whether an existing value already covers it … with a nominated value used nowhere until then") and `candidate-values-marked-until-approved` ("held apart from the admitted values until the vocabulary's editors approve it") each require values only from the admitted vocabulary and/or the candidate held apart until approval; `favour-existing-trigger-values` repeats the "existing value already covers it" check that `triggers-from-canonical-taxonomy` gives the editor. All SHOULD. (4) `trigger-values-not-redundant` ("Two trigger values MUST NOT share a meaning") is the same constraint as `trigger-single-canonical-label` ("Each activity … MUST be represented by a single canonical value"), and `trigger-one-meaning-one-label` carries "one label" in its name while its body requires only one meaning, the label half being `trigger-single-canonical-label`'s. (5) `canonical-trigger-vocabulary` (SHOULD) restates, inside itself, "a single preferred value with an unambiguous, non-redundant definition and a scope note", which is the practice of the MUST rules `trigger-single-canonical-label` and `trigger-values-not-redundant` and of the SHOULD rule `trigger-scope-note-per-value`, so the same practice stands at SHOULD and at MUST. Fix: give each rule one distinct practice and record every merged-away name in renames.json: merge `trigger-filtered-on-demand` into `load-by-activity-not-all` (or the reverse); cut `escalating-checkpoint-pattern` down to the staging itself (checks escalate in breadth from checkpoint to checkpoint) or merge the two set rules into it at SHOULD; leave "only admitted values; nominate a candidate when none fits" to `canonical-values-only`, "one editor-kept vocabulary; the editor reviews each nomination, first for whether an existing value covers it" to `triggers-from-canonical-taxonomy`, "marked and held apart until approved" to `candidate-values-marked-until-approved`, and "use an existing value whenever one covers the activity" to `favour-existing-trigger-values`, deleting the repeats; reword `trigger-values-not-redundant` to what its claim says (every value has an unambiguous, non-redundant definition) so it no longer duplicates `trigger-single-canonical-label`, and rename `trigger-one-meaning-one-label` to a name that promises only one meaning (old name to renames.json and `rule_aliases`); strip the single-preferred-value, definition and scope-note clauses from `canonical-trigger-vocabulary`, leaving it the practice of keeping a controlled vocabulary as ISO 25964-1 recommends, cited to the claims that support that alone. Update the build lines, the review bar, the review focus and the rationale to match.
- R1.2: `rules.md` `retired-value-points-to-successor`, a rule above the strength of its weakest cited claim (criteria 3). It is SHOULD but cites `z3919-history-note-succession`, a permission ("the history note may also include … the term that succeeded the term"), which carries MAY. This is the only rule whose stated strength outruns a cited claim: every other rule was checked against its claims' wording. Fix: cite `z3919-retained-term-marked` alone ("a cross-reference to the new term should be provided"), which supports the SHOULD (claim: z3919-retained-term-marked), and move the succession claim to `history-note-records-succession`, which already cites it.
- R1.3: `rules.md`, rules below the strength their research supports. Every instance: (1) `repeat-runs-for-a-rate` is MAY, yet its one claim `skill-creator-split-and-repeat` (a tool convention: "running each query 3 times to get a reliable trigger rate") carries SHOULD in `hold-out-part-of-task-set` and `rerun-evaluation-after-trigger-text-change`, and a tool convention gives SHOULD under rule-ownership-and-strength's `strength-follows-evidence`. (2) `log-loaded-guidelines` is MAY, yet `cc-instructionsloaded-log` is an imperative recommendation from the host ("Use the `InstructionsLoaded` hook to log which … files are loaded, when they load, and why. This is useful for debugging"), trust basis "a recommendation for debugging". Fix: raise `repeat-runs-for-a-rate` to SHOULD, kept conditional ("where selection is not deterministic, each task SHOULD be run several times"), and `log-loaded-guidelines` to SHOULD scoped to its claim ("a loader SHOULD be able to log which guidelines it loaded, when and why, for debugging selection"), or state in the rationale why each stays below what its claim supports; move both names from the MAY line to the SHOULD line of `## A complete review must establish`. The other MAY rules were checked and sit at their claims' strength: `filter-only-when-corpus-outgrows-context` ("you can"), `query-union-of-triggers` and `old-value-matched-not-shown` and `administrative-changes-in-change-note` (descriptions of a mechanism, not advice), `check-cost-proportional-to-stakes` (a security-verification analogue), `history-note-records-succession` and `one-for-one-retag-automatically` (Z39.19 "may"), `indexing-experiments-expose-vocabulary-problems` (research.md: new at MAY).
- R1.4: `rules.md` `favour-existing-trigger-values`, a requirement its claims do not state (source-fidelity `must-not-invent-requirements`, criteria 2). "propose a new one only when the nomination states why no existing value covers it" puts on the nominator a stated justification no cited claim asks for: `z3919-editor-reviews-candidates` has the editor decide whether an existing term covers the new one, `z3919-nominate-candidate-term` asks only that a candidate be nominated when no term fits, and `so-internal-synonyms-prevent-overlap` is about synonyms. Every instance of the invented requirement: the rule, its build line ("every new value's nomination states why no existing value covers the activity"), `what-a-reviewer-looks-for.md` ("A new value proposed with no stated reason why no existing value covers the activity") and `adding-triggers-to-a-guideline.md` step 2 ("and why no existing value covers it"). Fix: write the rule as its claims give it (an author SHOULD use an existing value whenever one covers the activity and nominate a new one only when none does) and drop the stated-reason requirement from the build line, the review focus and the how-to (keeping, if wanted, the editor's own first decision, which is `triggers-from-canonical-taxonomy`'s).
- R1.5: `rules.md` `few-focused-triggers` and its build line, the rule names only the maximum of a slot that declares a range. `slots.md` defines `triggers-per-guideline` as "the most triggers a classified guideline carries, and the fewest", and `what-a-reviewer-looks-for.md` flags a classified guideline with "more triggers than the team's `triggers-per-guideline` allows, or none", but the rule says only "no more than the team's `triggers-per-guideline` allows" and the build line only "no more triggers than". Fix: have the rule and its build line require a count within the range `triggers-per-guideline` sets (no more than its most and no fewer than its fewest), so rule, slot, build bar and review focus agree.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lossless failure: "`triggers-field-in-meta`: the triggers sit in the guideline's `triggers` frontmatter field, after `approved-date`." (moved to ['rationale', 'adding-triggers-to-a-guideline']): judged fail by independent judge (opus): Lost: the placement after `approved-date` now sits only in the informative how-to step 3 of adding-triggers-to-a-guideline and in rationale, not in any rule or the build bar, so the old SHOULD-level placement is weakened; the `triggers` frontmatter field itself is kept by triggers-field-in-meta and a-build-must-establish.
- L2.2: Lossless failure: "`trigger-filtered-on-demand`: guidelines load only when an activity's trigger selects them." (moved to ['rationale', 'canonical-values-only']): judged fail by independent judge (opus): Lost from the targets: rationale says hosts load the rest on demand but not that guidelines load when an activity's trigger selects them, and canonical-values-only is unrelated. load-by-activity-not-all and its build-bar line carry it.
- L2.3: Lossless failure: "`escalating-checkpoint-pattern`: light checks run during work and broader ones at checkpoints." (moved to ['rationale', 'escalating-checkpoint-pattern', 'keep-always-loaded-core-small']): judged fail by independent judge (opus): Lost: light checks during active work; the targets keep only escalation from checkpoint to checkpoint (rationale says the rule holds only the escalation in breadth). No rule or part of the artifact carries checks during work.
- L2.4: Lossless failure: "`pre-pr-audit`: the broader `pre-pr` set is checked once before the pull request is opened." (moved to ['pre-pr-audit', 'rationale', 'query-union-of-triggers']): the matched clause drops the number(s) 1x (in 'The `pre-pr` set SHOULD be checked before a change merges')
- L2.5: Lossless failure: "`favour-existing-trigger-values`: every new value's nomination states why no existing value covers the activity." (moved to ['a-complete-review-must-establish', 'triggers-from-canonical-taxonomy', 'canonical-values-only']): judged fail by independent judge (opus): Lost: every new value's nomination stating why no existing value covers the activity. None carries it; triggers-from-canonical-taxonomy has the editor decide instead.
- L2.6: Lossless failure: "`canonical-trigger-vocabulary`: every value in the table has a definition, a "when it fires" scope note and example guidelines." (moved to ['a-build-must-establish', 'near-miss-negative-tasks']): judged fail by independent judge (opus): Lost: example guidelines for every value; nothing in the artifact still requires examples. The definition (trigger-values-not-redundant) and the scope note stating the chosen meaning (trigger-scope-note-per-value) are carried; near-miss-negative-tasks is unrelated.
- L2.7: Lossless failure: "`trigger-values-not-redundant`: no two values share a meaning." (moved to ['trigger-values-not-redundant', 'rationale']): ['trigger-values-not-redundant', 'rationale'] holds 78% of its content words; at least 80% needed
- L2.8: Lossless failure: "Every `triggers` value of every changed guideline is a value of the canonical table in `guide/introduction/trigger-guide.md`." (moved to ['adding-triggers-to-a-guideline', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Weakened: the old review bar required every `triggers` value to be in the canonical table without exception (canonical-values-only was MUST); the new review bar lists canonical-values-only as SHOULD, kept or excused. canonical-values-only and adding-triggers-to-a-guideline carry the content only at SHOULD/informative; none at MUST.
- L2.9: Lossless failure: "Every new value was nominated with the reason no existing value covers it, and reviewed by the editor before it was admitted." (moved to ['triggers-from-canonical-taxonomy', 'favour-existing-trigger-values']): ['triggers-from-canonical-taxonomy', 'favour-existing-trigger-values'] holds 69% of its content words; at least 80% needed
- L2.10: Lossless failure: "Every value added or changed in the vocabulary has one meaning, one canonical label, a non-redundant definition, a scope note, an example, task words in its description, and a history note with its date of entry; overlapping values say which applies." (moved to ['rationale', 'intro', 'trigger-values-carry-key-terms']): judged fail by independent judge (opus): Lost: an example for every value; none carries it. The rest is carried by trigger-one-meaning, trigger-single-canonical-label, trigger-values-not-redundant, trigger-scope-note-per-value, trigger-values-carry-key-terms, trigger-change-history and overlapping-values-say-which-applies, few of them among the targets.
- L2.11: Lossless failure: "Every rename is dated and keeps the old value as an alternative label; every change or retirement considered the tagged guidelines; every kept retired value is marked for retrieval only with its dated status change; no value was deleted while guidelines still carried it without retagging them." (moved to a-build-must-establish): 'a-build-must-establish' holds 48% of its content words; at least 80% needed
- L2.12: Lossless failure: "Nominate a candidate value with a definition, a scope note, examples, the task words it should match and why no existing value covers it; it reaches a guideline only after the editor has reviewed it and it is in the table." (moved to adding-triggers-to-a-guideline): the matched clause drops its negation (in 'a scope note and the task words it should match.')
- L2.13: Lossless failure: "Write the values in the guideline's `triggers` field, after `approved-date`, most specific first." (moved to ['adding-triggers-to-a-guideline', 'trigger-values-carry-key-terms']): judged fail by independent judge (opus): Lost: 'most specific first'; step 3 keeps the `triggers` field after `approved-date` but no ordering. None carries it (rationale says specific-to-general ordering returned to the team).
- L2.14: Lossless failure: "A guideline whose triggers are not chosen yet carries `[]`." (moved to ['validate-trigger-values-mechanically', 'intro']): judged fail by independent judge (opus): Lost: an unclassified guideline carrying `[]`; neither target mentions it, and rationale only says the empty list before classification returned to the team. None carries it.
- L2.15: Lossless failure: "A guideline's triggers, in its meta, most specific first (`schema-design` is a part of `database-operations`, and `performance-optimization` also covers rendering):" (moved to ['examples', 'rationale']): ['examples', 'rationale'] holds 55% of its content words; at least 80% needed
- L2.16: Lossless failure: "Tag each guideline with the activities it serves, using only values from the cookbook's closed trigger vocabulary, so an agent loads the guidelines its current activity needs on top of a small always-loaded core." (moved to ['fallback-when-tags-miss', 'load-by-activity-not-all', 'slots']): judged fail by independent judge (opus): Lost from the targets: tagging each guideline with its activities from the controlled vocabulary and the small always-loaded core. intro carries the whole sentence; guideline-declares-activities, canonical-values-only and keep-always-loaded-core-small carry its parts.
- L2.17: Lossless failure: "Govern that vocabulary as a thesaurus is governed (one meaning per value, a scope note, a dated history, an alias on rename, an impact check on retirement), reject unlisted values with tooling, and measure trigger selection against labelled tasks by recall and precision." (moved to intro): judged fail by independent judge (opus): Weakened in the target: intro now says tooling 'checks' trigger values, not that it rejects unlisted ones. validate-trigger-values-mechanically carries the rejection; the rest of the sentence is kept by intro.
- L2.18: Lossless failure: "Tune for recall first, then precision." (moved to rationale): judged fail by independent judge (opus): Lost: tuning for recall first, then precision; rationale says only that it returned to the team as its own policy. None carries the instruction.
- L2.19: Lossless failure: "Every agent host now loads context selectively." (moved to load-by-activity-not-all): 'load-by-activity-not-all' holds 57% of its content words; at least 80% needed
- L2.20: Lossless failure: "Cursor has four rule activation modes." (moved to guideline-declares-activities): 'guideline-declares-activities' holds 20% of its content words; at least 80% needed
- L2.21: Lossless failure: "Copilot has `applyTo`, and OpenAI file search and Pinecone filter by metadata." (moved to ['rationale', 'references']): judged fail by independent judge (opus): Lost: OpenAI file search filtering by metadata; Copilot's `applyTo` and Pinecone's metadata filter are kept in rationale and references. None carries OpenAI file search.
- L2.22: Lossless failure: "The published evaluations (Lost in the Middle, IFScale, Chroma's context-rot report, RAG-MCP) all find that more context and more simultaneous instructions make models less reliable." (moved to ['rationale', 'references']): ['rationale', 'references'] holds 43% of its content words; at least 80% needed
- L2.23: Lossless failure: "They give a closed list with one meaning and one preferred label per value, a scope note, examples, a dated history, aliases for old forms, and retirement with an impact check." (moved to rationale): 'rationale' holds 48% of its content words; at least 80% needed
- L2.24: Lossless failure: "No source supports any count in the prior text (10-20 per query, ~12 for `writing-tests`, ~10 pre-commit rules); its totals of 240 guidelines and 27 principles were stale (the cookbook has 284 and 44) and are dropped, since a total in a rule goes stale with every topic added." (moved to ['rationale', 'a-build-must-establish']): ['rationale', 'a-build-must-establish'] holds 29% of its content words; at least 80% needed
- L2.25: Lossless failure: "No study backs "most effective" for graduated checkpoints, and no source states the proportional-cost rule." (moved to rationale): 'rationale' holds 38% of its content words; at least 80% needed
- L2.26: Lossless failure: "Those rules keep their prior text for the owner, as do the open questions research raised: the uncatalogued `refactor` and `research` values, the counts, whether pre-commit stays mandatory, the fallback and its recall trade, the size of the evaluation set, and the cap of five." (moved to ['rationale', 'a-build-must-establish']): ['rationale', 'a-build-must-establish'] holds 33% of its content words; at least 80% needed
- L2.27: Lossless failure: "ANSI/NISO, [Z39.19 Guidelines for the Construction, Format, and Management of Monolingual Controlled Vocabularies](https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf)" (moved to references): 'references' holds 66% of its content words; at least 80% needed
- L2.28: Lossless failure: "Anthropic, [skill-creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md), [Introducing advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use) and [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)" (moved to references): 'references' holds 51% of its content words; at least 80% needed
- L2.29: Lossless failure: "OpenAI, [File search](https://platform.openai.com/docs/guides/tools-file-search); Pinecone, [Filter by metadata](https://docs.pinecone.io/guides/search/filter-by-metadata)" (moved to ['references', 'query-union-of-triggers', 'reject-unparseable-frontmatter']): judged fail by independent judge (opus): Lost: OpenAI's File search reference; Pinecone's Filter by metadata is kept. None carries it.
- L2.30: Lossless failure: "Stack Overflow, [tagging](https://stackoverflow.com/help/tagging), [create new tags](https://stackoverflow.com/help/privileges/create-tags) and [tag synonyms](https://stackoverflow.com/help/privileges/suggest-tag-synonyms)" (moved to ['references', 'rationale']): judged fail by independent judge (opus): Lost: Stack Overflow's 'create new tags' privilege page; tagging is kept and tag synonyms is cited through the Stack Overflow blog. None carries the create-tags page.
- L2.31: Lossless failure: "Liu et al., [Lost in the Middle](https://arxiv.org/abs/2307.03172); [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538); Chroma, [Context Rot](https://research.trychroma.com/context-rot); [RAG-MCP](https://arxiv.org/abs/2505.03275)" (moved to ['references', 'rationale']): ['references', 'rationale'] holds 62% of its content words; at least 80% needed
- L2.32: Lossless failure: "Manning, Raghavan and Schütze, [Introduction to Information Retrieval, chapter 8](https://wiki.eecs.yorku.ca/course_archive/2013-14/W/6339/_media/08eval.pdf)" (moved to references): 'references' holds 39% of its content words; at least 80% needed
- L2.33: Lossless failure: "The agent hosts' own documentation on memory, skills, skill authoring, tool search and AGENTS.md, which this guideline's `references` lists in full." (moved to ['references', 'rationale', 'guideline-declares-activities']): ['references', 'rationale', 'guideline-declares-activities'] holds 53% of its content words; at least 80% needed
- L2.34: Lossless failure: "**load-by-activity-not-all**: An agent SHOULD load guidelines by activity, not all of them: Instead of loading every guideline into context, agents query by activity to get the 10-20 that matter right now." (moved to ['load-by-activity-not-all', 'a-build-must-establish', 'rationale']): ['load-by-activity-not-all', 'a-build-must-establish', 'rationale'] holds 68% of its content words; at least 80% needed
- L2.35: Lossless failure: "Guidelines are the opposite: numerous, specific, and most are irrelevant to any given task." (moved to ['trigger-filtered-on-demand', 'measure-trigger-selection-with-labelled-tasks']): ['trigger-filtered-on-demand', 'measure-trigger-selection-with-labelled-tasks'] holds 44% of its content words; at least 80% needed
- L2.36: Lossless failure: "Loading all of them wastes context and dilutes signal. (claim: load-by-activity-not-all-prior)" (moved to rationale): 'rationale' holds 50% of its content words; at least 80% needed
- L2.37: Lossless failure: "**filter-only-when-corpus-outgrows-context**: A corpus of guidelines small enough to fit in the prompt (Anthropic puts the line at about 200,000 tokens) MAY be loaded whole instead of filtered by trigger, since past a point more loaded documents buy little: 50 retrieved documents instead of 20 improved accuracy only marginally. (claims: ev-contextual-retrieval-small-kb-in-prompt, ev-more-docs-marginal)" (moved to ['filter-only-when-corpus-outgrows-context', 'references']): the matched clause drops the number(s) 50; the word(s) 'instead' (in 'more than 20 retrieved documents improved accuracy only about 1.5% and 1% for the two models tested')
- L2.38: Lossless failure: "An agent about to write tests queries `writing-tests` and gets ~12 guidelines instead of all of them. (claim: guideline-declares-activities-prior)" (moved to ['a-build-must-establish', 'rationale', 'examples']): ['a-build-must-establish', 'rationale', 'examples'] holds 60% of its content words; at least 80% needed
- L2.39: Lossless failure: "**triggers-field-in-meta**: A guideline SHOULD declare its triggers in a `triggers` field of its own frontmatter, after `approved-date`, the way one agent host's rules declare their scope in a `paths` frontmatter field and Copilot instruction files in an `applyTo` frontmatter block. (claims: ks-claude-path-scoped-rules, ks-copilot-applyto-frontmatter)" (moved to ['triggers-field-in-meta', 'rationale']): the matched clause drops the number(s) 1 (in 'the way Claude Code rules declare their scope in a `paths` frontmatter field and Copilot instruction files in an `applyTo` frontmatter block.')
- L2.40: Lossless failure: "Few, universal, load-bearing." (moved to a-complete-review-must-establish): 'a-complete-review-must-establish' holds 0% of its content words; at least 80% needed
- L2.41: Lossless failure: "These are the foundation that applies to every task. (claim: principles-always-loaded-prior)" (moved to rationale): 'rationale' holds 50% of its content words; at least 80% needed
- L2.42: Lossless failure: "**keep-always-loaded-core-small**: The always-loaded tier SHOULD hold only what every task needs, with anything that applies only to some work moved to the on-demand tier, because whatever is always loaded adds to the context on every turn, a longer always-loaded file reduces adherence, and hosts cap or cut that tier: one host stops adding AGENTS.md files at 32 KiB by default, and another drops skill descriptions past its listing budget, removing the keywords used to match them. (claims: pg-claude-md-size-adherence, pg-cursor-rules-focused, ks-keep-few-tools-non-deferred, ks-codex-size-limit, ks-skill-listing-costs-every-turn, ks-skill-listing-budget-drops-descriptions)" (moved to ['keep-always-loaded-core-small', 'rationale']): the matched clause drops the number(s) 1 (in 'Codex stops adding AGENTS.md files at 32 KiB by default and caps its skill list at 2% of the context window')
- L2.43: Lossless failure: "When an agent is about to write tests, it queries `writing-tests` and gets ~12 specific testing guidelines." (moved to ['examples', 'rationale']): ['examples', 'rationale'] holds 64% of its content words; at least 80% needed
- L2.44: Lossless failure: "When it's about to call an API, it queries `api-integration` and gets the relevant networking and security guidelines. (claim: trigger-filtered-on-demand-prior)" (moved to rationale): 'rationale' holds 36% of its content words; at least 80% needed
- L2.45: Lossless failure: "**log-loaded-guidelines**: A loader MAY log which guidelines it loaded for a task, when and why, as an agent host's hook can log which instruction files load, when they load and why. (claim: pg-instructions-loaded-hook)" (moved to ['rationale', 'query-union-of-triggers']): judged fail by independent judge (opus): Lost from the targets: rationale speaks of hosts logging instruction files, not a loader logging guidelines, and query-union-of-triggers is unrelated. log-loaded-guidelines carries it, strengthened to SHOULD.
- L2.46: Lossless failure: "**escalating-checkpoint-pattern**: Checks SHOULD be staged by checkpoint: The most effective usage is graduated — lightweight guardrails during active work, thorough review at natural checkpoints, the pre-commit checklist and the pre-PR audit below. (claim: escalating-checkpoint-pattern-prior)" (moved to ['escalating-checkpoint-pattern', 'rationale']): ['escalating-checkpoint-pattern', 'rationale'] holds 41% of its content words; at least 80% needed
- L2.47: Lossless failure: "**pre-pr-audit**: A broader set, triggered by `pre-pr`, SHOULD be checked once before a pull request is opened, more thorough than the commit check and covering testing completeness, accessibility and security headers: a slower second stage after the fast commit stage, run at a later checkpoint such as git's pre-push hook, which can block a push, or as a status check GitHub requires to pass before changes reach a protected branch. (claims: bp-second-stage-build, pg-githooks-pre-push, pg-github-required-status-checks)" (moved to ['pre-pr-audit', 'examples', 'rationale']): ['pre-pr-audit', 'examples', 'rationale'] holds 78% of its content words; at least 80% needed
- L2.48: Lossless failure: "**favour-existing-trigger-values**: An author SHOULD use an existing trigger value whenever one covers the activity, and propose a new one only when the nomination states why no existing value covers it. (claims: ks-so-favor-existing-tags, bp-editor-reviews-new-terms)" (moved to ['favour-existing-trigger-values', 'review-flags-overused-and-rare-values']): judged fail by independent judge (opus): Lost: a new value proposed only when the nomination states why no existing value covers it; favour-existing-trigger-values keeps nominating only when none does. None carries the stated reason (triggers-from-canonical-taxonomy has the editor decide instead).
- L2.49: Lossless failure: "**add-trigger-to-guide-first**: When no existing trigger value fits, an author SHOULD nominate a new value as a candidate for the canonical table rather than write an unlisted value into a guideline. (claim: bp-nominate-candidate-term)" (moved to ['canonical-values-only', 'adding-triggers-to-a-guideline', 'rationale']): ['canonical-values-only', 'adding-triggers-to-a-guideline', 'rationale'] holds 74% of its content words; at least 80% needed
- L2.50: Lossless failure: "**editor-reviews-candidate-values**: A candidate trigger value SHOULD be reviewed by the vocabulary's editor, preferably an editorial board, including whether an existing value already covers it, before it is admitted to the table. (claim: bp-editor-reviews-new-terms)" (moved to ['triggers-from-canonical-taxonomy', 'overlapping-values-say-which-applies', 'adding-triggers-to-a-guideline']): the matched clause drops the word(s) 'before' (in 'It is marked as a candidate and reaches a guideline only after the editor has reviewed and admitted it.')
- L2.51: Lossless failure: "**canonical-trigger-vocabulary**: The cookbook SHOULD keep its trigger values as a controlled vocabulary built and maintained as ISO 25964-1 recommends for retrieval thesauri (a standard kept compatible with SKOS): an explicit list in which every value has an unambiguous, non-redundant definition, a scope note stating the meaning chosen for it (when it fires), and examples of its use (example guidelines), controlled by defining each value's scope, linking synonyms to one preferred value and telling homographs apart, because a controlled vocabulary improves both precision and recall in searching, as Z39.19 states without citing a study. (claims: bp-controlled-vocabulary-defined, bp-vocab-control-three-methods, bp-scope-note-states-meaning, bp-controlled-vocab-improves-precision-recall, pg-skos-scope-note, pg-skos-example, pg-iso25964-maintenance, pg-iso25964-skos-compatible)" (moved to ['rationale', 'canonical-trigger-vocabulary', 'trigger-scope-note-per-value']): judged fail by independent judge (opus): Lost: examples of each value's use (example guidelines); none carries them. ISO 25964-1, SKOS compatibility, definitions, the scope note's chosen meaning, the single preferred value and the precision/recall reason are kept across canonical-trigger-vocabulary, trigger-scope-note-per-value, trigger-single-canonical-label and trigger-values-not-redundant.
- L2.52: Lossless failure: "**trigger-single-canonical-label**: Each trigger value MUST have no more than one canonical label. (claim: pg-skos-one-preflabel)" (moved to ['trigger-single-canonical-label', 'trigger-one-meaning-one-label']): the matched clause drops its MUST (in 'with no more than one canonical label for any value.')
- L2.53: Lossless failure: "**trigger-values-not-redundant**: Two trigger values MUST NOT share a meaning: every value's definition is non-redundant. (claim: bp-controlled-vocabulary-defined)" (moved to ['trigger-values-not-redundant', 'fallback-when-tags-miss']): the matched clause drops its negation; its MUST NOT; the number(s) 2 (in 'Every trigger value MUST have an unambiguous')
- L2.54: Lossless failure: "**overlapping-values-say-which-applies**: Trigger values whose scopes overlap SHOULD each say in their scope notes which one applies, because when a person cannot say which of two options fits a situation, an agent cannot be expected to do better. (claims: bp-scope-note-states-meaning, ev-human-cant-pick-tool)" (moved to ['overlapping-values-say-which-applies', 'a-build-must-establish', 'rationale']): ['overlapping-values-say-which-applies', 'a-build-must-establish', 'rationale'] holds 59% of its content words; at least 80% needed
- L2.55: Lossless failure: "**trigger-values-carry-key-terms**: Each trigger value's name and description SHOULD say when it applies in the words of the tasks it serves, chosen on warrant (the language of the guidelines, of the agents and people who use them, and the cookbook's own needs), because until a guideline loads, only that text stands for it in matching. (claims: pg-skills-description-key-terms, pg-skills-metadata-only-until-triggered, bp-warrant)" (moved to ['trigger-values-carry-key-terms', 'rationale']): the matched clause drops the word(s) 'until' (in 'the language of the guidelines') | the word(s) 'only' (in 'because hosts match an instruction by that text and shorten')
- L2.56: Lossless failure: "**retired-value-marked-retrieval-only**: A retired trigger value that is kept MUST be marked as kept for retrieval only, and the date of that change in its status MUST be recorded in its history note. (claim: bp-retained-term-marked)" (moved to retired-value-marked-retrieval-only): the matched clause drops its MUST (in 'with the date of its change in status recorded in its history note.')
- L2.57: Lossless failure: "**vocabulary-periodic-review**: The trigger vocabulary SHOULD be maintained under set policies for periodic review, for adding values and for replacing obsolete ones, since a vocabulary is never finished. (claims: bp-vocabulary-needs-maintenance, bp-maintenance-policies)" (moved to vocabulary-periodic-review): the matched clause drops its negation (in 'since a vocabulary needs continuing maintenance after it is built.')
- L2.58: Lossless failure: "**repeat-runs-for-a-rate**: Each task MAY be run several times to get a selection rate. (claims: ks-skill-trigger-train-test-split, ks-plugin-eval-trigger-rate)" (moved to ['repeat-runs-for-a-rate', 'rerun-evaluation-after-trigger-text-change', 'review-tests-the-vocabulary']): the matched clause drops its MAY (in 'each task SHOULD be run several times to get a selection rate.')
- L2.59: Lossless failure: "A `triggers` value that is not in the canonical table in `guide/introduction/trigger-guide.md`." (moved to adding-triggers-to-a-guideline): the matched clause drops its negation (in 'the canonical trigger table in `guide/introduction/trigger-guide.md`')
- L2.60: Lossless failure: "A new value proposed with no stated reason why no existing value covers the activity, or admitted with no editor's review." (moved to what-a-reviewer-looks-for): 'what-a-reviewer-looks-for' holds 76% of its content words; at least 80% needed
- L2.61: Lossless failure: "A classified guideline with more than five triggers or none." (moved to ['few-focused-triggers', 'what-a-reviewer-looks-for']): the matched clause drops its negation; the number(s) 5; the word(s) 'more than' (in "A classified guideline whose trigger count falls outside the range the team's `triggers-per-guideline` sets")
- L2.62: Lossless failure: "A `triggers` field on an artifact that is not a guideline." (moved to validate-trigger-values-mechanically): judged fail by independent judge (opus): Lost: flagging a `triggers` field on an artifact that is not a guideline; validate-trigger-values-mechanically does not say it. None carries it (triggers-guideline-only returned to the team).
- L2.63: Lossless failure: "A vocabulary value with no definition, no scope note or no example; a value with two meanings or two canonical labels; two values with one meaning; overlapping values whose scope notes do not say which applies." (moved to what-a-reviewer-looks-for): the matched clause drops the number(s) 1 (in 'a value with two meanings')
- L2.64: Lossless failure: "No review policy for the vocabulary, or a review that did not count each value's guidelines against the policy's thresholds." (moved to what-a-reviewer-looks-for): the matched clause drops its negation (in "count each value's guidelines against the policy's thresholds.")

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `rules.md` and `a-build-must-establish.md`: this round's lossless edits bring back overlaps that round 1 fixed (R1.1(2) and R1.1(3); review-2 recorded both repeats as removed). Criteria 5 says two rules requiring the same practice are a finding. Every instance: (1) `pre-pr-audit` now says "as a slower second stage after the fast commit build", and its build line says "as a second stage after the commit check". Both repeat `escalating-checkpoint-pattern`, which holds the escalation ("each later checkpoint running a broader, slower set ... the way a two-stage pipeline puts a slower second stage after its fast first stage"), and that rule's build line ("each later checkpoint runs a broader, slower set of checks than the one before it"). The added clause also rests only on `fowler-two-stage-pipeline`, which the second check refuted because its quote does not hold the slower second stage. (2) `triggers-from-canonical-taxonomy` now says the editor "reviews every new or nominated value before it is admitted to the vocabulary", and its build line says "every new value was reviewed by the editor before it was admitted". Both repeat the hold-until-approved practice that R1.1(3) gave to `candidate-values-marked-until-approved` ("held apart from the admitted values until the vocabulary's editors approve it", claim z3919-candidates-not-admitted). Fix: remove "as a slower second stage after the fast commit build" from `pre-pr-audit` and "as a second stage after the commit check" from its build line; `escalating-checkpoint-pattern` already carries L2.47's second stage. Remove "before it is admitted to the vocabulary" from `triggers-from-canonical-taxonomy` and "before it was admitted" from its build line; `candidate-values-marked-until-approved` already carries L2.50's hold until approval.
- R3.2: `a-build-must-establish.md`, the `load-by-activity-not-all` line now reads "guidelines load only when an activity's trigger selects them". That says more than the rule: the rule says an agent loads the guidelines its triggers select "not every guideline", and it has no "only". The line also contradicts two other rules of this guideline. `fallback-when-tags-miss` (SHOULD) requires selection by description over all guidelines when the triggers miss. `filter-only-when-corpus-outgrows-context` (MAY) lets a corpus that fits the prompt load whole. A build that keeps either rule would fail this line. The line also repeats itself ("... and the agent loads the guidelines its activity's triggers select"). Fix: scope the "only" to those two rules, for example "apart from the fallback of `fallback-when-tags-miss` and a whole corpus under `filter-only-when-corpus-outgrows-context`, guidelines load only when an activity's trigger selects them, not every guideline", and drop the repeated clause.
- R3.3: `rationale.md`, the new text in the `load-by-activity-not-all`, `principles-always-loaded`, `log-loaded-guidelines` entry says more than its claims. Every instance: (1) "the published evaluations the research draws on, Lost in the Middle and Chroma's context-rot report, both find models less reliable as input grows longer". Claim `lost-middle-position-degrades` says only that performance degrades with the *position* of relevant information in long inputs, and the same entry says exactly that one sentence earlier. `lost-middle-more-documents-marginal` reports small gains, not a loss. Only `chroma-context-rot-nonuniform` finds a decline as input grows. (2) "Claude Code finds that a longer instruction file reduces adherence". Claim `cc-memory-size-200` says files over 200 lines "may reduce adherence", and its trust basis says the effect is "stated without a published measurement", so "finds" turns an unmeasured "may" into a finding. Fix: make (1) say that Chroma's report finds performance falling as input grows and that Lost in the Middle finds it sensitive to where the relevant information sits; make (2) say "Claude Code warns that a file over 200 lines may reduce adherence".

Disputes so far (disputes.md):

- L2.1: The placement "after `approved-date`" has no claim: cc-rules-paths-frontmatter and copilot-applyto give only a frontmatter field, and the slot in the frontmatter is the cookbook's own convention, which the routing left out with trigger-index-location. The `triggers` field itself is kept by triggers-field-in-meta and its build line.
- L2.3: No claim covers light checks "during work". fowler-two-stage-pipeline gives a fast commit build and a slower second stage, and git-pre-commit-aborts and git-pre-push-prevents are checkpoints. escalating-checkpoint-pattern keeps the escalation between checkpoints (R1.1(2) cut it down to that).
- L2.4: "once" and "before the pull request is opened" have no claim. github-required-status-checks says "before changes merge into a protected branch", which is what pre-pr-audit and its build line now say. "Broader" rests only on fowler-two-stage-pipeline, which the second check refuted (trust 46).
- L2.5: R1.4 removed "the nomination states why no existing value covers the activity" as a requirement no claim states. z3919-editor-reviews-candidates gives that decision to the editor, in triggers-from-canonical-taxonomy.
- L2.6: No claim covers "example guidelines" for every value. The SKOS primer claims in research.json are scopenote, definition, historynote, changenote, altlabel and hiddenlabel, and none is an example claim. The definition (trigger-values-not-redundant) and the "when it fires" scope note (trigger-scope-note-per-value and its build line) are carried.
- L2.7: R1.1(4) found "no two values share a meaning" to be the same constraint as trigger-single-canonical-label. It reworded trigger-values-not-redundant to its claim alone (z3919-unambiguous-definition: an unambiguous, non-redundant definition). Putting the sentence back would reopen that overlap.
- L2.8: The routing replaced canonical-values-only: its MUST was contradicted, and the replacement claims (z3919-nominate-candidate-term, z3919-candidates-not-admitted) support SHOULD. The review bar therefore lists it at SHOULD, and the old "without exception" bar cannot return.
- L2.9: "nominated with the reason no existing value covers it" is the requirement R1.4 removed. The editor's review before admission is carried in the build line of triggers-from-canonical-taxonomy (z3919-editor-reviews-candidates, z3919-candidates-not-admitted).
- L2.10: "an example" for every value has no claim (see L2.6). The judge confirms that every other item is carried by trigger-one-meaning, trigger-single-canonical-label, trigger-values-not-redundant, trigger-scope-note-per-value, trigger-values-carry-key-terms, trigger-change-history and overlapping-values-say-which-applies.
- L2.12: "examples" has no claim (see L2.6), and "why no existing value covers it" was removed by R1.4. The rest, "reaches a guideline only after the editor has reviewed it and it is in the table", is carried in the how-to step.
- L2.13: The routing returned order-specific-to-general as unsupported: no claim orders triggers "most specific first".
- L2.14: The routing returned triggers-empty-until-classified as unsupported: no claim covers an unclassified guideline carrying `[]`.
- L2.15: "most specific first" is order-specific-to-general, which was returned as unsupported (see L2.13). The example list stays without the ordering claim.
- L2.18: The routing returned tune-recall-first as unsupported. report-recall-and-precision keeps both measures, but no claim orders them.
- L2.21: Copilot's `applyTo` and Pinecone's metadata filter are carried in the rationale. OpenAI file search is not a source in research.json, and no claim cites it.
- L2.22: Lost in the Middle and Chroma's context-rot report are carried in the rationale (lost-middle-position-degrades, chroma-context-rot-nonuniform). IFScale ("How Many Instructions Can LLMs Follow at Once?") and RAG-MCP are not sources in research.json, so no claim can carry them or the "more simultaneous instructions" finding.
- L2.23: The closed list, one meaning, one preferred label, scope note, dated history, aliases and impact-checked retirement are carried in the rationale. "examples" has no claim (see L2.6).
- L2.24: The routing dropped every one of these counts, which no source supports: 10-20 per query, ~12 for `writing-tests` and ~10 pre-commit rules. The 240 and 27 totals were stale, and a total in a rule goes stale with every topic added. pre-commit-set-size and triggers-per-guideline are slots instead.
- L2.25: "Most effective" for graduated checkpoints comes only from escalating-checkpoint-pattern-prior, and `-prior` claims are never evidence. fowler-two-stage-pipeline was refuted (trust 46). The rationale already says that escalating-checkpoint-pattern holds only the escalation and that no source states a proportional-cost rule.
- L2.26: This sentence described the prior text kept "for the owner" and the open questions. The routing has since settled those questions: returned rules, slots for the counts and the cap of five, and replaced rules. The sentence describes the routing, not the guideline, and no claim covers it.
- L2.27: research.json holds Z39.19 at download/12591/z39-19-2005r2010.pdf, and the draft's reference uses that source, under the same title. The download/6484 URL is not a source in research.json, so no claim cites it.
- L2.28: research.json holds skill-creator at its github.com blob URL, which the references use. The raw.githubusercontent URL and "Introducing advanced tool use" are not sources in research.json, so no claim cites them. Contextual Retrieval is kept.
- L2.29: OpenAI "File search" is not a source in research.json (see L2.21). The Pinecone "Filter by metadata" reference is kept (pinecone-in-filter).
- L2.30: The Stack Overflow "create new tags" privilege page is not a source in research.json, so no claim cites it. The tagging and tag-synonym sources are kept.
- L2.31: IFScale and RAG-MCP are not sources in research.json (see L2.22). Lost in the Middle and Chroma's Context Rot are kept in the references.
- L2.32: The IIR chapter 8 PDF at wiki.eecs.yorku.ca is not a source in research.json. The references keep the IIR chapter 8 pages that research.json holds and its claims cite.
- L2.33: "tool search" documentation is not a source in research.json. The frontmatter references already list every host document research.json holds (memory, rules, skills, hooks, skill authoring, AGENTS.md), and a sentence saying so would add no source.
- L2.34: "10-20" is a count that no source supports, dropped by the routing (see L2.24). Loading by activity rather than all guidelines is carried by load-by-activity-not-all, its build line and the rationale.
- L2.35: This sentence cites only load-by-activity-not-all-prior, and `-prior` claims are never evidence. No claim says guidelines are "numerous" or "most are irrelevant to any given task". Its supported part, that task-specific instructions stay out of context until a task needs them (cc-rules-skills-for-task-specific), is carried in the rationale.
- L2.37: lost-middle-more-documents-marginal says "more than 20 retrieved documents". Its quote names no 50, so "50 instead of 20" would invent a number.
- L2.38: "~12 guidelines" is a count that no source supports (see L2.24), and the sentence cited only guideline-declares-activities-prior. The query for `writing-tests` returning the testing guidelines "instead of all of them" is carried in the examples.
- L2.39: "after `approved-date`" has no claim (see L2.1). "one agent host's rules" is carried in triggers-field-in-meta, which cites the research ids that replaced ks-claude-path-scoped-rules and ks-copilot-applyto-frontmatter (cc-rules-paths-frontmatter, copilot-applyto).
- L2.40: "Few, universal, load-bearing" stood on principles-always-loaded-prior alone, and no research claim says principles are few or load-bearing. That a principle applies to every task is carried by principles-always-loaded.
- L2.43: "~12" is a count that no source supports (see L2.24). The rest is carried in the examples.
- L2.45: R1.3(2) raised log-loaded-guidelines to SHOULD, because cc-instructionsloaded-log is an imperative recommendation. Restoring "MAY" would put the rule below the strength its research supports.
- L2.46: "The most effective usage" and "lightweight guardrails during active work" come only from escalating-checkpoint-pattern-prior (see L2.3 and L2.25). The staging, the pre-commit checklist and the pre-PR audit are kept in escalating-checkpoint-pattern, pre-commit-checklist and pre-pr-audit.
- L2.47: The slower second stage after the fast commit build, the pre-push hook, the required status check and the merge into a protected branch are carried in pre-pr-audit. "once" and "before a pull request is opened" have no claim (see L2.4). "More thorough" rests only on the refuted fowler-two-stage-pipeline. "Testing completeness, accessibility and security headers" has no claim, so it stays an example of a `pre-pr` set.
- L2.48: R1.4 removed "propose a new one only when the nomination states why no existing value covers it". favour-existing-trigger-values keeps what its claims give.
- L2.51: "examples of its use (example guidelines)" has no claim, and research.json has no SKOS example claim. The judge confirms that the rest is carried. "(when it fires)" is carried in trigger-scope-note-per-value.
- L2.53: R1.1(4) ruled that "Two trigger values MUST NOT share a meaning" duplicates trigger-single-canonical-label, and reworded trigger-values-not-redundant to its claim (z3919-unambiguous-definition). That MUST NOT would reopen the overlap.
- L2.54: ev-human-cant-pick-tool is not a claim in research.json, and no claim says that when a person cannot tell two options apart, an agent cannot either. overlapping-values-say-which-applies keeps its supported practice (z3919-scope-note-uses).
- L2.58: R1.3(1) raised repeat-runs-for-a-rate to SHOULD (skill-creator-split-and-repeat, a tool convention). Restoring "MAY" would put the rule below its research.
- L2.60: R1.4 removed "no stated reason why no existing value covers the activity". The review focus keeps a value admitted without the editor's review.
- L2.61: The cap of five is the slot triggers-per-guideline, and R1.5 had the rule, build line and review focus name its range. so-five-tags-max is Stack Overflow's site cap, not a cookbook count.
- L2.62: The routing returned triggers-guideline-only as unsupported: no claim limits the `triggers` field to guidelines.
- L2.63: "no example" has no claim (see L2.6). "two values with one meaning" is the constraint R1.1(4) folded into trigger-single-canonical-label, which the review focus already flags as "an activity with two canonical values". The flagged "1" is a matcher artifact, since the text keeps "a value with two meanings".
