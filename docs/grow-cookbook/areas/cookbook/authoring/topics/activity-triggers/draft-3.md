---
id: 1b7b83f9-3b8a-46f7-81b7-9a55291a23a2
title: "Activity Triggers"
type: guideline
version: 1.0.1
status: draft
language: en
created: 2026-11-21
modified: 2026-11-21
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Guidelines declare activity triggers from a governed vocabulary, agents load what an activity needs, and selection is measured by recall and precision."
platforms: []
tags:
  - triggers
  - controlled-vocabulary
  - context-loading
  - guidelines
  - selection-evaluation
depends-on: []
related:
  - 0f999db4-956a-4124-a142-367b1a570983
  - 456f23bd-4523-47e8-9541-073ac046f2ad
  - 0eab597e-13c6-4678-ac9f-4384d1aec25d
references:
  - https://groups.niso.org/higherlogic/ws/public/download/12591/z39-19-2005r2010.pdf
  - https://www.niso.org/schemas/iso25964
  - https://www.w3.org/TR/skos-reference/
  - https://www.w3.org/TR/skos-primer/
  - https://code.claude.com/docs/en/memory
  - https://code.claude.com/docs/en/skills
  - https://code.claude.com/docs/en/hooks
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
  - https://learn.chatgpt.com/docs/agent-configuration/agents-md
  - https://learn.chatgpt.com/docs/build-skills
  - https://docs.grok.com/build/agents-window/rules
  - https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
  - https://git-scm.com/docs/githooks
  - https://pre-commit.com/
  - https://raw.githubusercontent.com/OWASP/ASVS/master/5.0/en/0x03-What-is-the-ASVS.md
  - https://martinfowler.com/articles/continuousIntegration.html
  - https://web.archive.org/web/2026id_/https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html
  - https://web.archive.org/web/2026id_/https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html
  - https://arxiv.org/abs/2307.03172
  - https://research.trychroma.com/context-rot
  - https://www.anthropic.com/news/contextual-retrieval
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - https://webs.um.es/isgil/resources/Evaluation%20controlled%20vocabularies%20Gil-Leiva%20Soler%20Monreal.pdf
  - https://api.openalex.org/works/doi:10.1145/32206.32212
  - https://stackoverflow.com/help/tagging
  - https://stackoverflow.blog/2010/08/01/tag-folksonomy-and-tag-synonyms/
  - https://stackoverflow.co/internal/resources/tagging-best-practices-strategy-and-maintenance/
  - https://docs.pinecone.io/guides/search/filter-by-metadata
  - https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
approved-by: "approve-artifact v2.0.0"
approved-date: "2026-11-21"
triggers:
  - recipe-authoring
  - artifact-authoring
  - skill-authoring
---

# Activity Triggers

Tag each guideline with the activities it serves, using only values admitted to the cookbook's closed trigger vocabulary, so an agent loads the guidelines its current activity needs on top of a small always-loaded core. Govern that vocabulary as a thesaurus is governed (one meaning and one label per value, a scope note, a dated history, an alias on rename, an impact check on retirement), reject unlisted trigger values with tooling, stage checks by checkpoint, and measure trigger selection against labelled tasks by recall and precision.

This guideline covers how guidelines are loaded by activity, how a guideline declares its triggers, how the trigger vocabulary is defined, changed, reviewed and validated, how checks are staged at the commit, push and pull-request checkpoints, and how trigger selection is measured. General context loading, the keywords' meanings, and what earns a rule its strength belong to other topics. The keywords MUST, MUST NOT, SHOULD, SHOULD NOT and MAY in this guideline carry the meanings RFC 2119 defines. Following this guideline means keeping every MUST rule below and addressing every SHOULD rule.

## Rules

### Loading by activity

- **load-by-activity-not-all**: Guidelines SHOULD be the on-demand tier, loaded on top of a small always-loaded core: with each guideline tagged with the activities it serves, using only values from the cookbook's closed trigger vocabulary (as `guideline-declares-activities` and `canonical-values-only` require), an agent loads, just in time, the guidelines its current activity's triggers select, not every guideline, keeping what it loads to the smallest high-signal set the task needs, because loading all of them wastes context and dilutes signal: context is a finite resource with diminishing returns and model performance degrades as input grows, non-uniformly and with where the relevant information sits; Claude Code keeps only what every session needs in its always-loaded tier, loads unscoped rules at launch, declares a rule's scope in its frontmatter, scopes rules to paths so they load only for matching files and sends task-specific instructions to skills, Claude Code, ChatGPT and Codex preload only a skill's metadata and read its body when it is used or judged relevant, and Z39.19 has a term nominated as a candidate rather than one used from outside the vocabulary, not admitted until reviewed and approved. (claims: cc-rules-path-scoped-save-context, cc-skills-body-on-use, codex-skills-progressive-disclosure, ctx-eng-smallest-high-signal, ctx-eng-finite-resource, lost-middle-position-degrades, chroma-context-rot-nonuniform, cc-rules-skills-for-task-specific, skills-bp-metadata-preloaded, ctx-eng-just-in-time, cc-memory-every-session-facts, cc-rules-no-paths-at-launch, cc-rules-paths-frontmatter, z3919-nominate-candidate-term, z3919-candidates-not-admitted)
- **filter-only-when-corpus-outgrows-context**: A corpus of guidelines small enough to fit in the prompt (Anthropic puts the line at about 200,000 tokens) MAY be loaded whole instead of filtered by trigger, since past a point more loaded documents buy little: in Lost in the Middle, more than 20 retrieved documents improved accuracy only about 1.5% and 1% for the two models tested, and Anthropic found 20 chunks the best of 5, 10 and 20. (claims: contextual-retrieval-whole-kb-under-200k, lost-middle-more-documents-marginal, contextual-retrieval-20-chunks)
- **guideline-declares-activities**: Each guideline SHOULD declare the activities it serves as its triggers, in a `triggers` field of its own frontmatter, since that declaration is what selects it: Claude Code's rules declare their scope in a `paths` frontmatter field and Copilot instruction files in an `applyTo` frontmatter block, and a rule or skill that is not always loaded is chosen by its description. (claims: cc-rules-paths-frontmatter, copilot-applyto, cursor-description-decides, skills-bp-description-critical, skill-creator-description-primary)
- **query-union-of-triggers**: An agent MAY query several triggers at once and load the union of the guidelines they return, the same operation as a metadata filter's `$in` over a list of values, and as Copilot using both a matching path-specific instruction file and the repository-wide one. (claims: pinecone-in-filter, copilot-both-files-used)
- **principles-always-loaded**: Principles SHOULD be the always-loaded tier, the foundation that applies to every task, loaded into every task's context because they apply to every task, with further guidance retrieved as the task needs it. (claims: cc-memory-every-session-facts, cc-rules-no-paths-at-launch, ctx-eng-hybrid-strategy)
- **keep-always-loaded-core-small**: The always-loaded tier SHOULD hold only what every task needs, with anything that applies only to some work moved to the on-demand tier, because whatever is always loaded adds to the context on every turn, a longer always-loaded file reduces adherence, and hosts cap or cut that tier: Codex is one host that stops adding AGENTS.md files at 32 KiB by default and caps its skill list at 2% of the context window, and Claude Code is another that drops skill descriptions past a listing budget of 1% of the context window, removing the keywords used to match them. (claims: cc-memory-every-session-facts, cc-memory-size-200, cc-skills-every-turn, cc-skills-listing-budget, codex-agents-md-size-limit, codex-skills-catalog-budget)
- **split-large-instruction-files**: An instruction file SHOULD be kept short and split into smaller, composable files when it grows large, as Cursor/Grok Build advises keeping rules under 500 lines and splitting large ones, and Claude Code targets under 200 lines per CLAUDE.md. (claims: cursor-under-500-lines, cursor-split-large-rules, cc-memory-size-200)
- **fallback-when-tags-miss**: Trigger-filtered loading SHOULD have a fallback for a task whose triggers miss a guideline it needs, a selection by description over all guidelines, as Cursor/Grok Build, which has four rule activation modes (always, by description, by file pattern and by mention), offers a rule that is not always applied to the agent by its description, because tags miss: indexers using a controlled vocabulary agreed with each other only 27.5-39.5% of the time in one study, and two people favoured the same term with probability below 0.20; selection by description under-triggers too, so neither replaces the other. (claims: cursor-rule-types, cursor-description-decides, soler-monreal-consistency, furnas-vocabulary-problem, skill-creator-undertrigger)
- **log-loaded-guidelines**: A loader SHOULD be able to log which guidelines it loaded for a task, when they loaded and why, covering eager loads and lazy ones alike, path-matched loads included, as a record for observability and debugging selection, never a gate that blocks or decides a load: Claude Code advises using its InstructionsLoaded hook to log which instruction files load, when and why, for debugging path-scoped and lazily loaded files, and that hook fires on eager and lazy loads, path-matched rules included, and runs for observability only, with no blocking or decision control. (claims: cc-instructionsloaded-log, cc-hooks-instructionsloaded-observability)

### Checkpoints

- **escalating-checkpoint-pattern**: Checks SHOULD escalate in breadth from checkpoint to checkpoint, each later checkpoint running a broader, slower set than the one before it, the way a two-stage pipeline puts a slower second stage after its fast first stage; git gives each checkpoint its own gate, a pre-commit hook that aborts a commit and a pre-push hook that can prevent a push. (claims: fowler-two-stage-pipeline, git-pre-commit-aborts, git-pre-push-prevents)
- **pre-commit-checklist**: Each commit SHOULD be checked against the `pre-commit` set before it is made, a set kept small and fast enough to run at every commit, of the size the team's `pre-commit-set-size` sets: git's pre-commit hook runs before a commit is made and a failing check aborts it, and a fast commit stage keeps within a build of about ten minutes, which Fowler holds reasonable for most projects. (claims: git-pre-commit-aborts, fowler-keep-build-fast, fowler-two-stage-pipeline)
- **pre-pr-audit**: The `pre-pr` set SHOULD be checked before a change merges, at a checkpoint such as git's pre-push hook, which can prevent a push and at which the pre-commit framework can also run hooks, or as a status check GitHub requires to pass before changes merge into a protected branch. (claims: fowler-two-stage-pipeline, git-pre-push-prevents, github-required-status-checks, precommit-pre-push-stage)
- **check-cost-proportional-to-stakes**: A checkpoint MAY spend on checking in step with what is at stake, starting at the lightest level of checks and moving up as the action's needs require, weighing the risk each check reduces against the effort it costs, as OWASP ASVS sets verification levels of increasing depth and assigns requirements to them. (claims: asvs-levels-increasing-depth, asvs-risk-reduction-vs-effort)

### A guideline's triggers

- **canonical-values-only**: A guideline's `triggers` SHOULD hold only values admitted to the trigger vocabulary; when no existing trigger value fits, an author SHOULD nominate a new value as a candidate for the trigger vocabulary rather than write an unlisted value into a guideline. (claims: z3919-nominate-candidate-term, z3919-candidates-not-admitted)
- **triggers-from-canonical-taxonomy**: The trigger vocabulary SHOULD be one vocabulary kept by its editor, preferably an editorial board, who reviews every new or nominated value and decides first whether an existing value or combination of values already covers it. (claims: z3919-nominate-candidate-term, z3919-candidates-not-admitted, z3919-editor-reviews-candidates)
- **few-focused-triggers**: A classified guideline SHOULD carry a small, focused set of triggers, a count within the range the team's `triggers-per-guideline` sets, no more than its most and no fewer than its fewest, as Stack Overflow caps a question at five tags and Cursor/Grok Build holds that good rules are focused and scoped. (claims: so-five-tags-max, cursor-focused-scoped)
- **favour-existing-trigger-values**: An author SHOULD use an existing trigger value whenever one covers the activity and nominate a new one only when none does, as Stack Overflow Internal uses synonyms to prevent overlapping tags. (claims: z3919-editor-reviews-candidates, z3919-nominate-candidate-term, so-internal-synonyms-prevent-overlap)
- **candidate-values-marked-until-approved**: A candidate trigger value SHOULD be marked as a candidate in its record and, before it is admitted to the vocabulary, held apart from the admitted values until the vocabulary's editors approve it. (claims: z3919-candidate-marked, z3919-candidates-not-admitted)

### Defining the vocabulary

- **canonical-trigger-vocabulary**: The cookbook SHOULD keep its trigger values as a controlled vocabulary developed and maintained as ISO 25964-1 recommends for thesauri meant for retrieval, a standard kept compatible with SKOS, since a controlled vocabulary improves both precision and recall in searching, as Z39.19 states without citing a study. (claims: niso-iso25964-retrieval-thesauri, niso-iso25964-skos-compatible, z3919-cv-improves-precision-recall)
- **trigger-one-meaning**: Each trigger value MUST have one and only one meaning. (claim: z3919-one-meaning)
- **trigger-single-canonical-label**: Each activity the vocabulary covers MUST be represented by a single canonical value, and each trigger value MUST have no more than one canonical label. (claims: z3919-single-preferred-term, skos-s14-one-preflabel, skos-primer-one-preferred-label)
- **trigger-values-not-redundant**: Every trigger value MUST have an unambiguous, non-redundant definition. (claim: z3919-unambiguous-definition)
- **trigger-scope-note-per-value**: Each trigger value SHOULD carry a scope note, kept apart from its definition, saying how its use is limited (when it fires) and stating the meaning chosen for it. (claims: skos-primer-scopenote, skos-primer-definition, z3919-scope-note-uses)
- **overlapping-values-say-which-applies**: Trigger values whose scopes overlap SHOULD each say in their scope notes which one applies, as scope notes tell apart terms with overlapping meanings. (claim: z3919-scope-note-uses)
- **trigger-values-carry-key-terms**: Each trigger value's name and description SHOULD say when it applies in the words of the tasks it serves, with the key use case and trigger words first, chosen on warrant (the language of the guidelines, the words agents and people ask and search with, and the cookbook's own context), because until a guideline loads, only that text stands for it in matching: hosts preload only that text, match an instruction by it, and shorten or drop descriptions when their listing runs over its budget. (claims: z3919-literary-warrant, z3919-user-warrant, z3919-organizational-warrant, skills-bp-key-terms, cc-skills-description-keywords, codex-skills-front-load-trigger-words, codex-skills-catalog-budget, skills-bp-metadata-preloaded)
- **aliases-from-observed-usage**: A trigger value SHOULD carry alternative labels drawn from the words authors and agents are observed to use for its activity, because two people rarely choose the same term and generous aliasing improves access several-fold. (claims: so-synonyms-from-observed-usage, furnas-unlimited-aliasing, furnas-vocabulary-problem)

### Recording changes

- **trigger-change-history**: Each trigger value SHOULD have a history note recording the date it entered the vocabulary and each later significant change to its meaning, form or scope, a rename included, with the date of each rename or other modification of the value. (claims: z3919-history-note-date-of-entry, z3919-history-note-date-added, skos-primer-historynote, z3919-scope-changes-history-notes, z3919-modified-term-history-and-use-reference)
- **trigger-change-dated-with-person**: Each addition, modification or deletion of a trigger value SHOULD be recorded with its date and the person responsible for it. (claim: z3919-change-date-and-person)
- **administrative-changes-in-change-note**: A fine-grained administrative change to a trigger value MAY be recorded in a change note, apart from its history note. (claim: skos-primer-changenote)
- **history-note-records-succession**: A trigger value's history note MAY give the date the value was discontinued and name the values that preceded or succeeded it. (claim: z3919-history-note-succession)

### Renaming and retiring values

- **rename-keeps-old-value-as-alias**: A renamed trigger value's old form SHOULD be kept as an alternative label with a USE reference to the new one, so the old value still resolves. (claims: z3919-modified-term-history-and-use-reference, skos-primer-altlabel)
- **old-value-matched-not-shown**: A renamed value's old form MAY be kept as a hidden label, which search and validation still match without the vocabulary displaying it. (claim: skos-primer-hiddenlabel)
- **one-for-one-retag-automatically**: When a trigger value is renamed or replaced one for one, the guidelines carrying the old value MAY be retagged automatically instead of by hand, as Stack Overflow remaps a synonym tag to its master tag and retags a merged tag's questions. (claims: z3919-one-for-one-automatic, so-tag-synonyms-remap, so-internal-merge-retags)
- **retire-assesses-impact**: Before a trigger value is modified or retired, the impact of the change on finding the guidelines already tagged with it MUST be considered, unless no guideline was ever tagged with it. (claim: z3919-impact-must-be-considered)
- **retired-value-marked-retrieval-only**: A retired or modified trigger value that is kept MUST be marked as kept for retrieval only, and the date of that change in its status MUST be recorded in its history note. (claim: z3919-retained-term-marked)
- **retired-value-points-to-successor**: A kept trigger value superseded by a newer value SHOULD carry a cross-reference to its successor. (claim: z3919-retained-term-marked)
- **no-delete-without-replacement**: A trigger value SHOULD NOT be deleted while guidelines still carry it without first retagging them under a replacement, since deleting a value without replacement indexing can seriously reduce access to those guidelines over time. (claim: z3919-delete-without-replacement)

### Reviewing and validating the vocabulary

- **vocabulary-periodic-review**: The trigger vocabulary SHOULD be maintained under set policies for periodic review, for adding values and for replacing obsolete ones, since a vocabulary is never finished: it needs continuing maintenance after it is built. (claims: z3919-review-policies, z3919-continuing-maintenance, niso-iso25964-five-year-review)
- **review-tests-the-vocabulary**: Each periodic review of the trigger vocabulary SHOULD test and evaluate it, first for whether it gives adequate selection, with high relevance and recall, for most tasks. (claims: z3919-periodic-tests, z3919-testing-reasons)
- **review-flags-overused-and-rare-values**: Each periodic review SHOULD count the guidelines carrying each trigger value and treat as a candidate for change or removal every value that the review policy's thresholds mark as overused or as assigned very rarely, since both retrieve poorly. (claims: z3919-overused-rare-terms, z3919-review-policies, so-cull-single-use-tags)
- **indexing-experiments-expose-vocabulary-problems**: A review MAY have several people assign triggers to the same guidelines and treat their disagreements as pointers to problems in the vocabulary. (claims: z3919-indexing-experiments, soler-monreal-range)
- **validate-trigger-values-mechanically**: Tooling SHOULD reject a guideline whose `triggers` holds a value outside the admitted vocabulary, a candidate not yet approved included, and flag duplicate values, because nothing else will: SKOS has deliberately few integrity conditions and cannot by itself close a vocabulary's boundary, and Claude Code ignores a frontmatter field it does not know without an error. (claims: skos-few-integrity-conditions, skos-concept-any-number-of-schemes, cc-rules-unknown-fields-ignored, z3919-candidates-not-admitted, z3919-detect-duplicates)
- **reject-unparseable-frontmatter**: Tooling SHOULD reject a guideline whose frontmatter does not parse, because Claude Code loads a rule whose frontmatter does not parse as if it had no scope, and loads a skill with malformed frontmatter with empty metadata that cannot match its description. (claims: cc-rules-unparseable-frontmatter, cc-skills-malformed-frontmatter)

### Measuring selection

- **measure-trigger-selection-with-labelled-tasks**: Trigger selection SHOULD be measured against a test collection of three parts: the guidelines, a set of tasks (a mix that should and should not load a given guideline), and for each task the guidelines it needs, judged against the task and not against the trigger word, since loading needs a measurement as well as a fallback: people tagging from a controlled vocabulary agreed only 27.5-39.5% of the time in one study, and selection by description under-triggers; little published work tests controlled vocabularies, so the cookbook builds its own set. (claims: manning-test-collection-three-parts, manning-relevance-to-need, skill-creator-20-queries, z3919-little-research-on-testing, soler-monreal-consistency, skill-creator-undertrigger)
- **near-miss-negative-tasks**: The tasks that should not load a guideline SHOULD include near misses, tasks that share a value's keywords but need something else, matched by descriptions that say when a value should and should not fire. (claims: skill-creator-near-misses, codex-skills-should-and-should-not)
- **task-set-size-reference-point**: The labelled task set's size SHOULD be weighed against the IR rule of thumb that 50 information needs has usually been a sufficient minimum, and against skill-creator's 20 queries. (claims: manning-50-information-needs, skill-creator-20-queries)
- **evaluation-before-trigger-text**: The selection evaluation SHOULD be built before the trigger values and scope notes it tests are written. (claim: skills-bp-evaluations-first)
- **evaluation-is-source-of-truth**: Whether trigger selection works SHOULD be judged by the selection evaluation, as its source of truth. (claim: skills-bp-evaluations-source-of-truth)
- **hold-out-part-of-task-set**: Part of the labelled task set SHOULD be held out from any tuning of trigger values or scope notes, with results reported and the best wording chosen on that held-out part, never on the part they were tuned on. (claims: manning-wrong-to-report-tuned, manning-development-collection, skill-creator-split-and-repeat, skill-creator-test-score)
- **repeat-runs-for-a-rate**: Where selection is not deterministic, each task SHOULD be run several times to get a selection rate. (claim: skill-creator-split-and-repeat)
- **rerun-evaluation-after-trigger-text-change**: The selection evaluation SHOULD be re-run after each change to a trigger value's name, description or scope note, with its failures used to propose the next change. (claims: cc-skills-plugin-eval, skill-creator-split-and-repeat)
- **report-recall-and-precision**: A selection evaluation SHOULD report recall (whether every guideline a task needs was loaded) and precision (whether only guidelines it needs were loaded), which trade off, or the failure rate 1 minus recall@k in place of recall. (claims: manning-precision-defined, manning-recall-defined, z3919-recall-precision-measures, contextual-retrieval-one-minus-recall, manning-precision-recall-trade-off)

## Slots

- `triggers-per-guideline`: the most triggers a classified guideline carries, and the fewest; any small range that keeps each guideline focused. Stack Overflow's cap of five tags per question is one working value, and the cookbook team sets one to five.
- `pre-commit-set-size`: how many rules the `pre-commit` set holds; any count small enough that the check stays fast at every commit. No source fixes a count, and the cookbook team sets about ten.

## Adding triggers to a guideline

This part is informative.

1. Read the trigger vocabulary, the canonical trigger table in `guide/introduction/trigger-guide.md`, and each value's scope note. Pick the values whose scope covers the activities the guideline serves, within the range the team's `triggers-per-guideline` sets.
2. If no value fits, do not invent one in the guideline. Nominate a candidate value with a definition, a scope note and the task words it should match. The editor decides first whether an existing value already covers it. It is marked as a candidate and reaches a guideline only after the editor has reviewed it and it is in the table.
3. Write the values in the guideline's `triggers` field, after `approved-date`, where the conventions place it.

## Changing the vocabulary

This part is informative.

- **Add**: nominate the value, mark it as a candidate, have the editor review it, record its date of entry and the person responsible in its history note, then admit it to the table.
- **Rename**: record the rename's date in the history note, keep the old value as an alternative label referring to the new one (a hidden label if it should not show in the table), and retag the guidelines that carry it, automatically where tooling allows.
- **Retire**: list the guidelines tagged with the value and judge what retiring it does to finding them. Retag them under the successor (automatically for a one-for-one replacement), or keep the old value marked "for retrieval only", record the date of that change in its history note, and cross-reference its successor. Do not delete a value that guidelines still carry until they are retagged under a replacement.
- **Review**: on the review policy's schedule, count how many guidelines carry each value, treat each value the policy's thresholds mark as overused or rarely assigned as a candidate for change or removal, add aliases from the words authors and agents were seen to use, and re-run the selection evaluation. Where several people tagged the same guidelines, read their disagreements as pointers to problems in the vocabulary.

## Measuring selection

This part is informative.

1. Build the test collection before writing the trigger values and scope notes it tests: the guidelines, a set of tasks, and for each task the guidelines it needs, judged by reading the task, not the trigger word. Include tasks that should not load a given guideline, near misses among them. IIR's rule of thumb is a minimum of 50 information needs; skill-creator uses 20 queries. The size used is the team's to set.
2. Hold part of the set out from any tuning of values or scope notes (skill-creator splits 60/40 into train and held-out test).
3. Run each task's selection (several times where selection is not deterministic; skill-creator runs each query three times) and compare the guidelines loaded with the guidelines needed.
4. Report recall and precision per task and overall. The two trade off: loading every guideline gives recall 1 at very low precision.
5. Re-run the evaluation after every change to a value's name, description or scope note.

## Examples

This part is informative.

A guideline's triggers, in its meta:

```yaml
triggers:
  - schema-design
  - database-operations
  - performance-optimization
```

When an agent is about to write tests, it queries `writing-tests` and gets the specific testing guidelines tagged with it, instead of all of them. When it is about to call an API, it queries `api-integration` and gets the relevant networking and security guidelines.

An agent that is about to write tests for an API client queries two triggers at once and loads the union:

```text
writing-tests ∪ api-integration  →  every guideline tagged with either value
```

A rename kept resolvable (a sketch, in SKOS terms):

```text
prefLabel:   ui-implementation
altLabel:    ui-work            (old value; still resolves to the new one)
historyNote: 2026-11-21 renamed from ui-work
```

A `pre-pr` set might cover testing completeness, accessibility and security headers, checks too slow or too broad for every commit.

## What a reviewer looks for

- A `triggers` value that is not admitted to the trigger vocabulary (not in the canonical table in `guide/introduction/trigger-guide.md`), or a candidate value used before the editor approved it.
- A new value nominated for an activity an existing value already covers, admitted with no editor's review of whether an existing value covers it, or not marked as a candidate while it waited.
- A classified guideline whose trigger count falls outside the range the team's `triggers-per-guideline` sets: more than its most, or fewer than its fewest.
- A vocabulary value with no scope note, or with no definition or an ambiguous or redundant one; a value with two meanings or two canonical labels; an activity with two canonical values; overlapping values whose scope notes do not say which applies.
- A value's description that does not use the words of the tasks it serves, or a value with no aliases from observed usage.
- A value with no history note giving its date of entry, or a change recorded with no date or no person responsible.
- A rename with no date in the history note, or one that drops the old value instead of keeping it as an alternative label.
- A change or retirement made with no look at the guidelines tagged with the value; a kept retired value not marked for retrieval only, or with no dated status change; a superseded value with no cross-reference to its successor; a value deleted while guidelines still carry it and no replacement was applied.
- No review policy for the vocabulary, or a review that did not count each value's guidelines against the policy's thresholds, or one that did not test the vocabulary.
- Tooling that accepts an unadmitted trigger value, misses a duplicate, or accepts a guideline whose frontmatter does not parse.
- An always-loaded tier holding material that only some tasks need, or an instruction file grown large instead of split.
- Trigger-filtered loading with no fallback for a task whose triggers miss.
- A commit check too slow or too large for the team's `pre-commit-set-size`, or no broader check before a change merges.
- A selection evaluation with no labelled task set, no tasks that should not load a guideline, no near misses, no held-out part, no re-run after a trigger text change, or no recall and precision reported.

## A complete review must establish

- Every MUST rule is kept, with no exception: `trigger-one-meaning`, `trigger-single-canonical-label`, `trigger-values-not-redundant`, `retire-assesses-impact`, `retired-value-marked-retrieval-only`
- Every SHOULD rule was checked, and is kept or the change says why not: `load-by-activity-not-all`, `guideline-declares-activities`, `principles-always-loaded`, `keep-always-loaded-core-small`, `split-large-instruction-files`, `fallback-when-tags-miss`, `log-loaded-guidelines`, `escalating-checkpoint-pattern`, `pre-commit-checklist`, `pre-pr-audit`, `canonical-values-only`, `triggers-from-canonical-taxonomy`, `few-focused-triggers`, `favour-existing-trigger-values`, `candidate-values-marked-until-approved`, `canonical-trigger-vocabulary`, `trigger-scope-note-per-value`, `overlapping-values-say-which-applies`, `trigger-values-carry-key-terms`, `aliases-from-observed-usage`, `trigger-change-history`, `trigger-change-dated-with-person`, `rename-keeps-old-value-as-alias`, `retired-value-points-to-successor`, `no-delete-without-replacement`, `vocabulary-periodic-review`, `review-tests-the-vocabulary`, `review-flags-overused-and-rare-values`, `validate-trigger-values-mechanically`, `reject-unparseable-frontmatter`, `measure-trigger-selection-with-labelled-tasks`, `near-miss-negative-tasks`, `task-set-size-reference-point`, `evaluation-before-trigger-text`, `evaluation-is-source-of-truth`, `hold-out-part-of-task-set`, `repeat-runs-for-a-rate`, `rerun-evaluation-after-trigger-text-change`, `report-recall-and-precision`
- Every MAY rule, where the change takes it up, is applied as it states: `filter-only-when-corpus-outgrows-context`, `query-union-of-triggers`, `check-cost-proportional-to-stakes`, `administrative-changes-in-change-note`, `history-note-records-succession`, `old-value-matched-not-shown`, `one-for-one-retag-automatically`, `indexing-experiments-expose-vocabulary-problems`

A review passes when it establishes every item above.

## A build must establish

- `load-by-activity-not-all`: guidelines are the on-demand tier: apart from the fallback of `fallback-when-tags-miss` and a whole corpus under `filter-only-when-corpus-outgrows-context`, guidelines load only when an activity's trigger selects them, not every guideline.
- `filter-only-when-corpus-outgrows-context`: loading the whole corpus instead of filtering is done only when it fits in the prompt.
- `guideline-declares-activities`: every guideline built declares the activities it serves as its triggers, in its `triggers` frontmatter field.
- `query-union-of-triggers`: a query for several triggers loads the union of the guidelines each returns.
- `principles-always-loaded`: principles are loaded into every task's context.
- `keep-always-loaded-core-small`: the always-loaded tier holds only what every task needs.
- `split-large-instruction-files`: a large instruction file is split into smaller, composable files.
- `fallback-when-tags-miss`: a description-based selection covers tasks whose triggers miss a guideline.
- `log-loaded-guidelines`: the loader can log which guidelines it loaded, when and why, eager and lazy loads alike, and the log gates no load.
- `escalating-checkpoint-pattern`: each later checkpoint runs a broader, slower set of checks than the one before it.
- `pre-commit-checklist`: the `pre-commit` set is checked before every commit, stays fast, and holds no more rules than `pre-commit-set-size` sets.
- `pre-pr-audit`: the `pre-pr` set is checked before a change merges.
- `check-cost-proportional-to-stakes`: where adopted, a checkpoint's checking grows with the stakes of the action it guards.
- `canonical-values-only`: every `triggers` value is admitted to the vocabulary, and a missing value was nominated as a candidate, not written unlisted into a guideline.
- `triggers-from-canonical-taxonomy`: one vocabulary is kept by its editor; every new value was reviewed by the editor, first for whether an existing value covers it.
- `few-focused-triggers`: every classified guideline carries a count of triggers within the range `triggers-per-guideline` sets, no more than its most and no fewer than its fewest.
- `favour-existing-trigger-values`: every activity an existing value covers is tagged with that value, and a new value was nominated only where none covers it.
- `candidate-values-marked-until-approved`: every candidate value is marked as one and held apart until approved.
- `canonical-trigger-vocabulary`: the trigger values are kept as a controlled vocabulary, developed and maintained as ISO 25964-1 recommends.
- `trigger-one-meaning`: no value has more than one meaning.
- `trigger-single-canonical-label`: no activity has more than one canonical value, and no value has more than one canonical label.
- `trigger-values-not-redundant`: every value has an unambiguous, non-redundant definition.
- `trigger-scope-note-per-value`: every value in the table has a scope note, apart from its definition, saying how its use is limited: when it fires.
- `overlapping-values-say-which-applies`: values whose scopes overlap each say which one applies.
- `trigger-values-carry-key-terms`: every value's description names when it applies in the tasks' own words, key words first.
- `aliases-from-observed-usage`: every value carries alternative labels drawn from the words observed in use.
- `trigger-change-history`: every value has a history note giving its date of entry and each later significant change to its meaning, form or scope, every rename dated in it.
- `trigger-change-dated-with-person`: every addition, modification and deletion records its date and the person responsible.
- `administrative-changes-in-change-note`: where change notes are kept, they hold the fine-grained administrative changes.
- `history-note-records-succession`: where succession is recorded, the history note names the values that preceded or succeeded the value.
- `rename-keeps-old-value-as-alias`: every rename keeps the old value as an alternative label that still resolves to the new one.
- `old-value-matched-not-shown`: where an old form is a hidden label, search and validation match it and the vocabulary does not show it.
- `one-for-one-retag-automatically`: where retagging is automated, a one-for-one change retags every guideline carrying the old value.
- `retire-assesses-impact`: every change or retirement considered the guidelines tagged with the value before it was made.
- `retired-value-marked-retrieval-only`: every kept retired value is marked for retrieval only, with its dated status change in its history note.
- `retired-value-points-to-successor`: every superseded value cross-references its successor.
- `no-delete-without-replacement`: no value was deleted while guidelines still carry it unless they are first retagged under a replacement.
- `vocabulary-periodic-review`: a policy sets the periodic review, the adding of values and the replacing of obsolete ones, since the vocabulary is never finished.
- `review-tests-the-vocabulary`: each periodic review tested and evaluated the vocabulary.
- `review-flags-overused-and-rare-values`: each periodic review counted the guidelines per value and listed the values outside the policy's thresholds as candidates.
- `indexing-experiments-expose-vocabulary-problems`: where several people tag the same guidelines, their disagreements are reviewed as vocabulary problems.
- `validate-trigger-values-mechanically`: tooling fails on a value outside the admitted vocabulary and flags duplicate values.
- `reject-unparseable-frontmatter`: tooling fails on a guideline whose frontmatter does not parse.
- `measure-trigger-selection-with-labelled-tasks`: selection is measured on a labelled task set of guidelines, tasks that should and should not load them, and the guidelines each task needs.
- `near-miss-negative-tasks`: the tasks that should not load a guideline include near misses.
- `task-set-size-reference-point`: the task set's size was weighed against the IR rule of thumb of a minimum of 50 information needs.
- `evaluation-before-trigger-text`: the selection evaluation existed before the trigger values and scope notes it tests were written.
- `evaluation-is-source-of-truth`: claims that selection works rest on the evaluation's results.
- `hold-out-part-of-task-set`: part of the task set was held out from tuning, and results are reported on it.
- `repeat-runs-for-a-rate`: where selection is not deterministic, each task's rate comes from several runs.
- `rerun-evaluation-after-trigger-text-change`: the evaluation was re-run after every change to trigger text.
- `report-recall-and-precision`: the measurement reports recall and precision.

## Rationale

This part is informative.

- `load-by-activity-not-all`, `principles-always-loaded`, `log-loaded-guidelines`: Every agent host the research covers (Claude Code, Codex, Cursor/Grok Build and Copilot) now loads context selectively: a small tier holds what every session needs, and task-specific instructions stay out of context until a task needs them. Claude Code scopes rules to paths and sends task-specific instructions to skills, Claude Code, ChatGPT and Codex load only a skill's metadata until it is used, and Claude Code loads unscoped rules at launch, so every host keeps a small always-loaded tier and loads the rest on demand. Anthropic's context engineering guidance treats context as a finite resource with diminishing returns, asks for the smallest set of high-signal tokens, and describes a hybrid of context retrieved up front and further exploration. Lost in the Middle finds performance can degrade with the position of relevant information in long inputs, and Chroma's 18-model report found performance non-uniform and degrading as input grows, and Claude Code warns that a file over 200 lines may reduce adherence. No study measures tag-filtered guideline loading for coding agents. Claude Code advises logging which instruction files load, when and why, for debugging; its InstructionsLoaded hook fires on eager and lazy loads alike and is for observability only, so the log is a debugging aid, never a gate.
- `filter-only-when-corpus-outgrows-context`: Anthropic says a knowledge base under about 200,000 tokens can go whole into the prompt with no retrieval, and in Lost in the Middle more than 20 retrieved documents added only about 1.5% and 1% accuracy while raising length, latency and cost.
- `keep-always-loaded-core-small`, `split-large-instruction-files`: Claude Code keeps in CLAUDE.md only what every session needs and targets under 200 lines, every listed skill costs context on every turn, and descriptions past the listing budget are dropped; Codex stops adding AGENTS.md at 32 KiB and caps its skill list; Cursor/Grok Build keeps rules under 500 lines and splits large ones.
- `guideline-declares-activities`, `query-union-of-triggers`: every host declares an artifact's scope in its own frontmatter, through `paths`, `applyTo` or a description, and a description is what decides whether a skill or rule not always loaded is used. The field's name, `triggers`, and its place after `approved-date` are the cookbook's own choices. Copilot has `applyTo`, and Pinecone filters by metadata; Pinecone's `$in` filter and Copilot's use of every matching instruction file are the union a several-trigger query takes.
- `fallback-when-tags-miss`, `aliases-from-observed-usage`, `indexing-experiments-expose-vocabulary-problems`: tags miss. Indexers using a controlled vocabulary agreed only 27.5-39.5% of the time in Soler Monreal and Gil-Leiva's study, published consistency ranges from about 10% to 60%, and Furnas et al. found two people favoured the same term with probability below 0.20. Furnas et al. derive unlimited aliasing as the remedy, and Stack Overflow bases its synonyms on the tags users create. Skill-creator notes that selection by description under-triggers, so the fallback complements tags rather than replacing them. Z39.19 finds experiments where several people index the same items useful because their disagreements point to vocabulary problems.
- `escalating-checkpoint-pattern`, `pre-commit-checklist`, `pre-pr-audit`, `check-cost-proportional-to-stakes`: git's pre-commit hook aborts a failing commit, its pre-push hook can prevent a push, the pre-commit framework runs hooks at both stages, and GitHub can require status checks before a merge into a protected branch: the commit, push and pull-request checkpoints. `escalating-checkpoint-pattern` holds only the escalation in breadth; the two sets it escalates between are `pre-commit-checklist` and `pre-pr-audit`. Fowler describes a fast commit stage, within a ten-minute build, followed by a slower stage; he gives a time budget, not a rule count, so the commit set's size is the slot `pre-commit-set-size`. OWASP ASVS sets verification levels of increasing depth, started at the first and raised by need, and assigns requirements to them by weighing risk reduction against effort.
- `canonical-values-only`, `triggers-from-canonical-taxonomy`, `favour-existing-trigger-values`, `candidate-values-marked-until-approved`: Z39.19 recommends nominating a candidate term when no term fits, rather than using one outside the vocabulary, has the editor, preferably an editorial board, review it first for whether an existing term covers it, and wants candidates marked and held apart until approved. Each of these is a should in Z39.19, so the rules are SHOULD, and each rule holds one of these practices: admitted values only, the editor's review, reuse of an existing value, and the candidate's mark. Stack Overflow Internal uses synonyms to prevent overlapping tags.
- `few-focused-triggers`: Stack Overflow caps a question at five tags and Cursor/Grok Build calls good rules focused and scoped; five is one product's cap, so the range is the slot `triggers-per-guideline`, its most and its fewest both the team's.
- `canonical-trigger-vocabulary`, `trigger-one-meaning`, `trigger-single-canonical-label`, `trigger-values-not-redundant`, `trigger-scope-note-per-value`, `overlapping-values-say-which-applies`: Z39.19 requires one meaning per term, one preferred term per concept and an unambiguous, non-redundant definition for every term, and SKOS allows no more than one preferred label per language; those requirements are MUST here. ISO 25964-1 gives recommendations for retrieval thesauri and is kept compatible with SKOS; `canonical-trigger-vocabulary` keeps only that practice, and the single preferred value, the definition and the scope note stand as their own rules. Z39.19 uses scope notes to state a term's chosen meaning and to tell overlapping terms apart, and SKOS separates a scope note from a definition. Z39.19 states that controlled vocabularies improve precision and recall, citing no study. Together Z39.19 and SKOS give a closed list with one meaning and one preferred label per value, a scope note, a dated history, aliases for old forms, and retirement with an impact check.
- `trigger-values-carry-key-terms`: Z39.19 justifies a term by literary, user and organizational warrant; Anthropic, Claude Code and Codex advise descriptions that hold the key terms users would say, with the trigger words first, since Codex shortens descriptions first when its skill list runs over budget.
- `trigger-change-history`, `trigger-change-dated-with-person`, `administrative-changes-in-change-note`, `history-note-records-succession`: Z39.19 recommends a history note with the date of entry and records each change's date and person, scope changes, a modified term's date and, optionally, succession; SKOS separates history notes for significant changes from change notes for administrative ones. `trigger-change-history` holds the history note's contents in one rule: the date of entry, significant changes and renames.
- `rename-keeps-old-value-as-alias`, `old-value-matched-not-shown`, `one-for-one-retag-automatically`: Z39.19 dates a modified term in its history note with a USE reference from the old form and allows one-for-one changes to be applied automatically; SKOS gives alternative and hidden labels; Stack Overflow remaps synonym tags and retags merged ones automatically.
- `retire-assesses-impact`, `retired-value-marked-retrieval-only`, `retired-value-points-to-successor`, `no-delete-without-replacement`: Z39.19 requires the impact of a change on searching indexed records to be considered and a retained term to be marked for retrieval only with its status change dated, which are MUST here; it recommends a cross-reference to the newer term, a should, so `retired-value-points-to-successor` is SHOULD, while naming a successor in the history note is only a may there and stays with `history-note-records-succession`; it warns that deletion without replacement indexing can seriously reduce access.
- `vocabulary-periodic-review`, `review-tests-the-vocabulary`, `review-flags-overused-and-rare-values`: Z39.19 holds that a vocabulary needs continuing maintenance, recommends review policies, calls periodic tests vital, and treats overused and rarely assigned terms as candidates for change, setting no threshold; ISO 25964 is itself reviewed five years after publication, and Stack Overflow culls single-use tags older than six months.
- `validate-trigger-values-mechanically`, `reject-unparseable-frontmatter`: SKOS has deliberately few integrity conditions and cannot by itself close a vocabulary, so closing it is the publisher's own check; Z39.19 wants software to hold candidates apart and detect duplicates; Claude Code ignores unknown fields silently, loads a rule with unparseable frontmatter unscoped, and loads a skill with malformed frontmatter unable to match its description.
- `measure-trigger-selection-with-labelled-tasks`, `near-miss-negative-tasks`, `task-set-size-reference-point`, `evaluation-before-trigger-text`, `evaluation-is-source-of-truth`, `hold-out-part-of-task-set`, `repeat-runs-for-a-rate`, `rerun-evaluation-after-trigger-text-change`, `report-recall-and-precision`: Tags and descriptions both miss (see `fallback-when-tags-miss`), so selection is measured as well as backed by a fallback. Manning, Raghavan and Schütze define the test collection, relevance to the need, the rule of thumb of 50 information needs, tuning on a development collection, precision, recall and their trade-off. Skill-creator builds 20 queries, prizes near misses, splits 60/40, runs each query three times for a reliable trigger rate and picks by held-out score; Codex asks a description to say when a skill should and should not trigger; Claude Code advises an eval run after each description change; Anthropic advises evaluations first and treats them as the source of truth, and reports 1 minus recall@20. Z39.19 names recall and precision as the traditional measures and notes how little research tests vocabularies.
- No source fixes a count of guidelines per query, of guidelines per trigger, or of rules in the commit set, so this guideline states none. The trigger index's location, its regeneration, the ban on hand edits, specific-to-general ordering, the guideline-only scope, the empty list before classification and tuning for recall first have no outside source; they return to the team as its own policy.

General context loading (retrieving just in time, not front-loading) belongs to [adc.guideline.implementing.skills-and-agents.context-and-memory-management](cookbook:0f999db4-956a-4124-a142-367b1a570983). RFC 2119 keyword case and lint severity belong to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad), and what earns a rule its strength and how a slot is filled to [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d).

## References

This part is informative; ANSI/NISO Z39.19 and the W3C SKOS Reference are the normative references, and every other reference is informative.

- Normative: ANSI/NISO, [Z39.19-2005 (R2010) Guidelines for the Construction, Format, and Management of Monolingual Controlled Vocabularies](https://groups.niso.org/higherlogic/ws/public/download/12591/z39-19-2005r2010.pdf)
- Normative: W3C, [SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/)
- Informative: NISO, [ISO 25964 – the international standard for thesauri and interoperability with other vocabularies](https://www.niso.org/schemas/iso25964)
- Informative: W3C, [SKOS Simple Knowledge Organization System Primer](https://www.w3.org/TR/skos-primer/)
- Informative: Claude Code, [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- Informative: Claude Code, [Extend Claude with skills](https://code.claude.com/docs/en/skills)
- Informative: Claude Code, [Hooks reference](https://code.claude.com/docs/en/hooks)
- Informative: Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Informative: Codex, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- Informative: Codex, [Build skills](https://learn.chatgpt.com/docs/build-skills)
- Informative: Grok Build, [Rules](https://docs.grok.com/build/agents-window/rules)
- Informative: GitHub, [Adding repository custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- Informative: GitHub, [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- Informative: Git, [githooks Documentation](https://git-scm.com/docs/githooks)
- Informative: [pre-commit](https://pre-commit.com/)
- Informative: OWASP, [ASVS 5.0: What is the ASVS?](https://raw.githubusercontent.com/OWASP/ASVS/master/5.0/en/0x03-What-is-the-ASVS.md)
- Informative: Martin Fowler, [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html)
- Informative: Manning, Raghavan and Schütze, [Introduction to Information Retrieval: Information retrieval system evaluation](https://web.archive.org/web/2026id_/https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html)
- Informative: Manning, Raghavan and Schütze, [Introduction to Information Retrieval: Evaluation of unranked retrieval sets](https://web.archive.org/web/2026id_/https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html)
- Informative: Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
- Informative: Chroma, [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot)
- Informative: Anthropic, [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- Informative: Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Informative: Gil-Leiva and Soler Monreal, [Evaluation of controlled vocabularies by inter-indexer consistency](https://webs.um.es/isgil/resources/Evaluation%20controlled%20vocabularies%20Gil-Leiva%20Soler%20Monreal.pdf)
- Informative: Furnas et al., [The vocabulary problem in human-system communication](https://api.openalex.org/works/doi:10.1145/32206.32212)
- Informative: Stack Overflow, [What are tags, and how should I use them?](https://stackoverflow.com/help/tagging)
- Informative: Stack Overflow Blog, [Tag Folksonomy and Tag Synonyms](https://stackoverflow.blog/2010/08/01/tag-folksonomy-and-tag-synonyms/)
- Informative: Stack Overflow Internal, [Best practices for tag lifecycle management: Tag strategy and maintenance](https://stackoverflow.co/internal/resources/tagging-best-practices-strategy-and-maintenance/)
- Informative: Pinecone, [Filter by metadata](https://docs.pinecone.io/guides/search/filter-by-metadata)
- Informative: Anthropic, [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2026-11-21 | Mike Fullerton | Written from research on the four questions; every rule cites its research |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation, written from research |
