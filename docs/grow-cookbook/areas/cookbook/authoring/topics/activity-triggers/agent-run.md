I wrote both research files for `activity-triggers`, and the cookr check prints `Research passed.`

Files:
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/activity-triggers/research/research.md

The check also printed 7 `prior-rule-kept` warnings. They are about the existing rules.md, which still cites the old text for the 7 rules that are now unsupported or slot (pre-commit-checklist, trigger-index-location, regenerate-index-after-change, trigger-index-not-hand-edited, order-specific-to-general, triggers-guideline-only, triggers-empty-until-classified). The author step clears them when it rewrites or returns those rules.

Claims per question (131 in all):
- best-practices: 42
- known-solutions: 30
- platform-guidelines: 34
- experts-view: 25

Verdicts (65: the 59 rules in the brief plus 6 new). There are no splits, so open_questions is [].
- load-by-activity-not-all | supported | cc-rules-path-scoped-save-context, cc-skills-body-on-use, codex-skills-progressive-disclosure, ctx-eng-smallest-high-signal, ctx-eng-finite-resource, lost-middle-position-degrades, chroma-context-rot-nonuniform
- filter-only-when-corpus-outgrows-context | supported | contextual-retrieval-whole-kb-under-200k, lost-middle-more-documents-marginal, contextual-retrieval-20-chunks
- guideline-declares-activities | supported | cc-rules-paths-frontmatter, copilot-applyto, cursor-description-decides, skills-bp-description-critical, skill-creator-description-primary
- triggers-field-in-meta | supported | cc-rules-paths-frontmatter, copilot-applyto
- query-union-of-triggers | supported | pinecone-in-filter, copilot-both-files-used
- principles-always-loaded | supported | cc-memory-every-session-facts, cc-rules-no-paths-at-launch, ctx-eng-hybrid-strategy
- keep-always-loaded-core-small | supported | cc-memory-every-session-facts, cc-memory-size-200, cc-skills-every-turn, cc-skills-listing-budget, codex-agents-md-size-limit, codex-skills-catalog-budget
- trigger-filtered-on-demand | supported | cc-rules-skills-for-task-specific, skills-bp-metadata-preloaded, codex-skills-progressive-disclosure, ctx-eng-just-in-time
- fallback-when-tags-miss | supported | cursor-rule-types, cursor-description-decides, soler-monreal-consistency, furnas-vocabulary-problem, skill-creator-undertrigger
- log-loaded-guidelines | supported | cc-instructionsloaded-log, cc-hooks-instructionsloaded-observability
- escalating-checkpoint-pattern | supported | fowler-two-stage-pipeline, git-pre-commit-aborts, git-pre-push-prevents
- pre-commit-checklist | slot (pre-commit-set-size) | git-pre-commit-aborts, fowler-keep-build-fast, fowler-two-stage-pipeline, pre-commit-checklist-prior
- pre-pr-audit | supported | fowler-two-stage-pipeline, git-pre-push-prevents, github-required-status-checks, precommit-pre-push-stage
- check-cost-proportional-to-stakes | supported | asvs-levels-increasing-depth, asvs-risk-reduction-vs-effort
- trigger-index-location | unsupported | trigger-index-location-prior
- regenerate-index-after-change | unsupported | regenerate-index-after-change-prior
- trigger-index-not-hand-edited | unsupported | trigger-index-not-hand-edited-prior
- canonical-values-only | contradicted (sources support SHOULD) | canonical-values-only-prior, z3919-nominate-candidate-term, z3919-candidates-not-admitted
- triggers-from-canonical-taxonomy | contradicted (sources support SHOULD) | triggers-from-canonical-taxonomy-prior, z3919-nominate-candidate-term, z3919-candidates-not-admitted, z3919-editor-reviews-candidates
- one-to-five-triggers | slot (triggers-per-guideline) | so-five-tags-max, cursor-focused-scoped, one-to-five-triggers-prior
- order-specific-to-general | unsupported | order-specific-to-general-prior
- triggers-guideline-only | unsupported | triggers-guideline-only-prior
- triggers-empty-until-classified | unsupported | triggers-empty-until-classified-prior
- favour-existing-trigger-values | supported | z3919-editor-reviews-candidates, z3919-nominate-candidate-term, so-internal-synonyms-prevent-overlap
- add-trigger-to-guide-first | supported | z3919-nominate-candidate-term
- editor-reviews-candidate-values | supported | z3919-editor-reviews-candidates
- canonical-trigger-vocabulary | supported | niso-iso25964-retrieval-thesauri, niso-iso25964-skos-compatible, z3919-unambiguous-definition, z3919-scope-note-uses, z3919-single-preferred-term, z3919-cv-improves-precision-recall
- trigger-one-meaning-one-label | supported | z3919-one-meaning
- trigger-single-canonical-label | supported | z3919-single-preferred-term, skos-s14-one-preflabel, skos-primer-one-preferred-label
- trigger-values-not-redundant | supported | z3919-unambiguous-definition
- trigger-scope-note-per-value | supported | skos-primer-scopenote, skos-primer-definition, z3919-scope-note-uses
- overlapping-values-say-which-applies | supported | z3919-scope-note-uses
- trigger-values-carry-key-terms | supported | z3919-literary-warrant, z3919-user-warrant, z3919-organizational-warrant, skills-bp-key-terms, cc-skills-description-keywords, codex-skills-front-load-trigger-words, codex-skills-catalog-budget
- trigger-change-history | supported | z3919-history-note-date-of-entry, z3919-history-note-date-added
- trigger-change-dated-with-person | supported | z3919-change-date-and-person
- significant-changes-in-history-note | supported | skos-primer-historynote, z3919-scope-changes-history-notes
- administrative-changes-in-change-note | supported | skos-primer-changenote
- history-note-records-succession | supported | z3919-history-note-succession
- rename-dated-in-history-note | supported | z3919-modified-term-history-and-use-reference
- rename-keeps-old-value-as-alias | supported | z3919-modified-term-history-and-use-reference, skos-primer-altlabel
- old-value-matched-not-shown | supported | skos-primer-hiddenlabel
- one-for-one-retag-automatically | supported | z3919-one-for-one-automatic, so-tag-synonyms-remap, so-internal-merge-retags
- retire-assesses-impact-and-migrates | supported | z3919-impact-must-be-considered
- retired-value-marked-retrieval-only | supported | z3919-retained-term-marked
- retired-value-points-to-successor | supported | z3919-retained-term-marked, z3919-history-note-succession
- no-delete-without-replacement | supported | z3919-delete-without-replacement
- vocabulary-periodic-review | supported | z3919-review-policies, z3919-continuing-maintenance, niso-iso25964-five-year-review
- review-tests-the-vocabulary | supported | z3919-periodic-tests, z3919-testing-reasons
- review-flags-overused-and-rare-values | supported | z3919-overused-rare-terms, so-cull-single-use-tags
- validate-trigger-values-mechanically | supported | skos-few-integrity-conditions, skos-concept-any-number-of-schemes, cc-rules-unknown-fields-ignored, z3919-candidates-not-admitted, z3919-detect-duplicates
- reject-unparseable-frontmatter | supported | cc-rules-unparseable-frontmatter, cc-skills-malformed-frontmatter
- measure-trigger-selection-with-labelled-tasks | supported | manning-test-collection-three-parts, manning-relevance-to-need, skill-creator-20-queries, z3919-little-research-on-testing
- task-set-size-reference-point | supported | manning-50-information-needs, skill-creator-20-queries
- evaluation-before-trigger-text | supported | skills-bp-evaluations-first
- evaluation-is-source-of-truth | supported | skills-bp-evaluations-source-of-truth
- hold-out-part-of-task-set | supported | manning-wrong-to-report-tuned, manning-development-collection, skill-creator-split-and-repeat, skill-creator-test-score
- repeat-runs-for-a-rate | supported | skill-creator-split-and-repeat
- report-recall-and-precision | supported | manning-precision-defined, manning-recall-defined, z3919-recall-precision-measures, contextual-retrieval-one-minus-recall
- tune-recall-first | unsupported | tune-recall-first-prior, manning-precision-recall-trade-off
- near-miss-negative-tasks | new (SHOULD) | skill-creator-near-misses, codex-skills-should-and-should-not
- candidate-values-marked-until-approved | new (SHOULD) | z3919-candidate-marked, z3919-candidates-not-admitted
- indexing-experiments-expose-vocabulary-problems | new (MAY) | z3919-indexing-experiments, soler-monreal-range
- aliases-from-observed-usage | new (SHOULD) | so-synonyms-from-observed-usage, furnas-unlimited-aliasing, furnas-vocabulary-problem
- rerun-evaluation-after-trigger-text-change | new (SHOULD) | cc-skills-plugin-eval, skill-creator-split-and-repeat
- split-large-instruction-files | new (SHOULD) | cursor-under-500-lines, cursor-split-large-rules, cc-memory-size-200

Every claim is `single`, except the 11 prior claims, which are `uncorroborated`. No quote appeared word for word on two independent publishers' pages, so none is `multi-independent`.

Limitations, recorded in research.json:
- ISO 25964 is paywalled, so it is cited only through NISO's page about it.
- The Manning IR book was read from Wayback Machine copies, because the Stanford site refused connections.
- The Cursor docs redirect to Grok Build documentation, which is cited where it is served.
- The Furnas 1987 paper is quoted from its abstract only (OpenAlex record), because the ACM returned 403.
- No source covers the trigger index, its location or its regeneration, which encode cookr's own behaviour.
- No source covers trigger ordering, a rule count for the pre-commit set, or tuning recall before precision.

Nothing was committed: the task allowed only writing these two files.
