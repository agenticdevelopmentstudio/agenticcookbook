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
