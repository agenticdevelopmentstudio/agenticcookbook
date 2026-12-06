# activity-triggers: research

Researched 2026-12-06 (base commit b4b0dac67452d9cbce20f757133c7d0043293b2a). The trigger vocabulary is a controlled vocabulary; ANSI/NISO Z39.19 and W3C SKOS are the primary sources for governing it. The agent hosts' own documentation (Claude Code, Codex, Cursor/Grok Build, GitHub Copilot) covers loading by activity. Manning, Raghavan and Schuetze's evaluation chapter and Anthropic's skill-creator cover measuring selection. git, GitHub, Fowler and OWASP ASVS cover the checkpoints. The claims, scores and verdicts are in `research.json`.

## Best practices

**The vocabulary is controlled, with one meaning and one label per value.** Z39.19 requires each term to have one and only one meaning (`z3919-one-meaning`), each concept one preferred term (`z3919-single-preferred-term`), and every term an unambiguous, non-redundant definition (`z3919-unambiguous-definition`). All three are worded as requirements (must). Z39.19 says controlled vocabularies improve both precision and recall: precision by defining scope, recall by gathering different terms for one concept (`z3919-cv-improves-precision-recall`). It cites no study for this. It names recall and precision as the traditional measures (`z3919-recall-precision-measures`). ISO 25964-1, the international standard for retrieval thesauri, is kept compatible with SKOS (`niso-iso25964-retrieval-thesauri`, `niso-iso25964-skos-compatible`).

**Each value carries a scope note.** A scope note restricts or expands a term, tells apart terms that overlap in natural language, and states the chosen meaning (`z3919-scope-note-uses`).

**Values are chosen for the words people use.** Z39.19 justifies a preferred term by three kinds of warrant:
- literary warrant: how often it occurs in the literature (`z3919-literary-warrant`);
- user warrant: what users ask for and search with (`z3919-user-warrant`);
- organizational warrant: the organization's own context (`z3919-organizational-warrant`).

**New values are nominated, reviewed, and held apart until approved.** When no term fits, the indexer or searcher should nominate a candidate term (`z3919-nominate-candidate-term`). The editor, preferably an editorial board, reviews it. The first decision is whether an existing term already covers it (`z3919-editor-reviews-candidates`). Candidates are marked in the term record (`z3919-candidate-marked`), and the system keeps them out of the vocabulary until editors approve them (`z3919-candidates-not-admitted`). These are all should, not must. The two rules that require values from the canonical table at MUST are therefore supported at SHOULD, not at MUST. They are recorded as contradicted, and the author writes them at SHOULD. The system should also detect duplicate terms (`z3919-detect-duplicates`).

**Every change is recorded.**
- Each term should have a history note recording its date of entry (`z3919-history-note-date-of-entry`). The term record holds at least the date added and any changes (`z3919-history-note-date-added`).
- Each change is dated and its person named (`z3919-change-date-and-person`).
- Changes in scope go in history notes (`z3919-scope-changes-history-notes`).
- A history note may give the date a term was discontinued and the terms that succeeded or preceded it (`z3919-history-note-succession`).

**Renames, retirements and deletions migrate the indexed items.**
- A modified term has its change dated in the history note, with a USE reference from the old form to the new (`z3919-modified-term-history-and-use-reference`).
- One-for-one changes may be applied to the database automatically (`z3919-one-for-one-automatic`).
- The impact of a change on searching already-indexed records must be considered, unless the term was never assigned (`z3919-impact-must-be-considered`).
- A retained retired term must be marked for retrieval only, with its change of status dated. A cross-reference to any newer term should be given (`z3919-retained-term-marked`).
- Deleting a term without replacement indexing can seriously reduce access over time (`z3919-delete-without-replacement`).

**The vocabulary is reviewed and tested periodically.**
- A vocabulary needs continuing maintenance (`z3919-continuing-maintenance`).
- Policies should set periodic review, new terms, and replacement of obsolete ones (`z3919-review-policies`). Each part of ISO 25964 is itself reviewed five years after publication (`niso-iso25964-five-year-review`).
- Periodic tests with follow-on evaluation are vital (`z3919-periodic-tests`). Their first purpose is to see whether the vocabulary gives adequate results for most users (`z3919-testing-reasons`).
- Overused terms and very rarely assigned terms are candidates for change or deletion (`z3919-overused-rare-terms`). Z39.19 sets no threshold for either.
- Experiments where several people index the same items are useful, because their disagreements point to problems in the vocabulary (`z3919-indexing-experiments`). This is a practice no listed rule covers, recorded as new at MAY.
- Z39.19 notes how little research exists on testing vocabularies (`z3919-little-research-on-testing`).

**Checks escalate in depth with what is at stake.** OWASP ASVS defines three levels of increasing depth, started at the first and raised according to need (`asvs-levels-increasing-depth`). It assigns requirements to levels by weighing risk reduction against effort (`asvs-risk-reduction-vs-effort`).

**Evaluate before writing the selection text, and treat the evaluation as the truth.** Anthropic's skill guidance says to create evaluations before writing extensive documentation (`skills-bp-evaluations-first`). Evaluations are the source of truth for whether a skill works (`skills-bp-evaluations-source-of-truth`).

**No source found.** No source speaks to these listed rules: the size of the commit-stage set (about 10 rules), ordering a guideline's triggers from specific to general, or how the pre-commit checklist is sized. Each is recorded as a `-prior` claim. Ordering is unsupported. The pre-commit set's size becomes the slot `pre-commit-set-size`: git and Fowler support a fast check at commit but fix no rule count (`git-pre-commit-aborts`, `fowler-keep-build-fast`).

## Known solutions

**SKOS gives the labels and notes a value needs.**
- No more than one preferred label per language (`skos-s14-one-preflabel`, `skos-primer-one-preferred-label`).
- Alternative labels for synonyms (`skos-primer-altlabel`).
- Hidden labels that search matches but does not display, which suits a renamed value kept for matching (`skos-primer-hiddenlabel`).
- A scope note for how a concept's use is limited in indexing (`skos-primer-scopenote`).
- A definition for its complete meaning (`skos-primer-definition`).
- A history note for significant changes (`skos-primer-historynote`).
- A change note for fine-grained administrative changes (`skos-primer-changenote`).

SKOS has deliberately few integrity conditions (`skos-few-integrity-conditions`). Nothing stops a concept belonging to no scheme (`skos-concept-any-number-of-schemes`). Closing the vocabulary is the publisher's own check, not something SKOS does.

**Stack Overflow's tags are the nearest working tag system.**
- A question may carry at most 5 tags (`so-five-tags-max`). That is one product's chosen cap, so the triggers per guideline becomes the slot `triggers-per-guideline`, with the old value of one to five as its setting.
- Synonym tags are remapped to the master tag automatically (`so-tag-synonyms-remap`).
- Synonyms are based on what users actually create (`so-synonyms-from-observed-usage`).
- Single-use tags older than six months are culled (`so-cull-single-use-tags`).
- Stack Overflow Internal merges a tag into its target, retagging its questions (`so-internal-merge-retags`), and uses synonyms to prevent overlap (`so-internal-synonyms-prevent-overlap`).

**A query over several activities is a set-membership filter.** Pinecone's `$in` matches records whose value is in a given list (`pinecone-in-filter`): the union of the activities a task touches.

**Staged hooks.** The pre-commit framework runs hooks at the pre-push stage as well as at commit (`precommit-pre-push-stage`).

**Measuring selection.** Anthropic's skill-creator has these settings:
- The description is the main thing that decides whether a skill is used (`skill-creator-description-primary`), and Claude tends to under-trigger (`skill-creator-undertrigger`).
- It builds 20 queries mixing should-trigger and should-not-trigger cases (`skill-creator-20-queries`).
- It splits them 60/40 into train and held-out test, and runs each query three times for a rate (`skill-creator-split-and-repeat`).
- It picks the best description by test score, not train score (`skill-creator-test-score`).
- The most valuable negatives are near misses that share keywords but need something else (`skill-creator-near-misses`). This is a practice no listed rule covers, recorded as new.

**No source found.** No source speaks to these listed rules, which encode the cookbook's own conventions and cookr's behaviour:
- a generated trigger index, its location and its regeneration;
- the index not being edited by hand;
- `triggers` being carried by guidelines only;
- an empty list until classified.

Each is unsupported, with its `-prior` claim.

## Platform guidelines

Apple, Android and Windows publish nothing on agent instruction selection. The platforms the topic touches are the agent hosts, git and GitHub.

**Claude Code.**
- CLAUDE.md keeps only what every session needs. Procedures and material for one part of the code go to skills or path-scoped rules (`cc-memory-every-session-facts`).
- Files over 200 lines use more context and may reduce adherence (`cc-memory-size-200`).
- Rules can be scoped by a `paths` frontmatter field, so they load only for matching files, saving context (`cc-rules-paths-frontmatter`, `cc-rules-path-scoped-save-context`). Unscoped rules load at launch (`cc-rules-no-paths-at-launch`).
- Task-specific instructions go to skills, which load only when invoked or judged relevant (`cc-rules-skills-for-task-specific`). A skill's body loads only when used (`cc-skills-body-on-use`), but every listed skill costs context on every turn (`cc-skills-every-turn`). Past a listing budget of 1% of context, descriptions are dropped, and with them the keywords matching relies on (`cc-skills-listing-budget`).
- Descriptions should hold the words users would naturally say (`cc-skills-description-keywords`).
- Claude Code reads only `paths` from a rule and ignores other fields silently (`cc-rules-unknown-fields-ignored`).
- When frontmatter does not parse, a rule loads unscoped (`cc-rules-unparseable-frontmatter`) and a skill loses its description match (`cc-skills-malformed-frontmatter`). Both failures are silent, which is why trigger values and frontmatter are worth checking mechanically.
- The `InstructionsLoaded` hook logs which instruction files load, when and why, on eager and lazy loads alike, for observability only (`cc-instructionsloaded-log`, `cc-hooks-instructionsloaded-observability`).
- Trigger rates across realistic prompts can be measured with an eval run after each description change (`cc-skills-plugin-eval`). This is recorded as a new practice.

**Anthropic's skill guidance.** The description is how Claude chooses among potentially 100+ skills (`skills-bp-description-critical`). It should hold key terms and say both what the skill does and when to use it (`skills-bp-key-terms`). Only metadata is preloaded, and the body is read when relevant (`skills-bp-metadata-preloaded`).

**Codex.**
- AGENTS.md files stop being added at 32 KiB combined by default (`codex-agents-md-size-limit`).
- Skills start as name and description, and SKILL.md loads only when used (`codex-skills-progressive-disclosure`). This is a second vendor describing the same two-tier loading.
- The skill list is capped at 2% of context, and descriptions are shortened first (`codex-skills-catalog-budget`). So the key use case and trigger words go first (`codex-skills-front-load-trigger-words`).
- The description says when a skill should and should not trigger (`codex-skills-should-and-should-not`).

**Cursor / Grok Build.** Rules load always, by the agent's reading of the description, by file pattern, or by mention (`cursor-rule-types`). A rule not always applied is offered by its description for the agent to decide (`cursor-description-decides`). Rules are kept under 500 lines (`cursor-under-500-lines`), split into composable rules when large (`cursor-split-large-rules`), and focused, actionable and scoped (`cursor-focused-scoped`). With Claude Code's 200-line guidance, these make "split large instruction files" a new practice.

**GitHub Copilot.** Path-specific instruction files declare scope in an `applyTo` frontmatter block (`copilot-applyto`). A matching path-specific file and the repository-wide file are both used (`copilot-both-files-used`).

**Every host declares an artifact's scope in its own frontmatter**, through `paths`, `applyTo` or `description`. This supports a guideline declaring its activities in its meta. The field's name, `triggers`, and its place in the meta are the cookbook's own choices.

**git and GitHub checkpoints.** A non-zero exit from the pre-commit hook aborts the commit (`git-pre-commit-aborts`). The pre-push hook can prevent a push (`git-pre-push-prevents`). GitHub can require status checks to pass before a merge into a protected branch (`github-required-status-checks`). These are the commit, push and pull-request checkpoints.

## The expert's view

**Load the smallest high-signal set.**
- Anthropic's context engineering guidance is to find the smallest set of high-signal tokens that maximize the outcome (`ctx-eng-smallest-high-signal`). It treats context as a finite resource with diminishing returns (`ctx-eng-finite-resource`).
- It recommends a hybrid of context retrieved up front and further exploration (`ctx-eng-hybrid-strategy`), and observes teams adding just-in-time context strategies (`ctx-eng-just-in-time`).
- In Lost in the Middle, more than 20 retrieved documents added about 1.5% and 1% accuracy for the two models while raising length, latency and cost (`lost-middle-more-documents-marginal`). Performance also degraded with the position of the relevant information (`lost-middle-position-degrades`).
- Chroma's 18-model study found performance non-uniform and degrading as input grows (`chroma-context-rot-nonuniform`).
- Below about 200,000 tokens, Anthropic says a whole knowledge base can go in the prompt with no retrieval (`contextual-retrieval-whole-kb-under-200k`). It found 20 chunks the best of 5, 10 and 20 (`contextual-retrieval-20-chunks`).

**Tags alone miss, so keep a fallback.**
- Indexers using controlled vocabularies agreed only 27.5-39.5% of the time in Soler Monreal and Gil-Leiva's study (`soler-monreal-consistency`). Published consistency ranges from about 10% to 60% (`soler-monreal-range`).
- Furnas et al. found two people chose the same term with probability below 0.20, and access through one designer's single word fails 80-90% of the time in many common situations (`furnas-vocabulary-problem`).
- Their remedy is unlimited aliasing (`furnas-unlimited-aliasing`). With Stack Overflow's practice, it supports drawing aliases from observed usage, a new practice.

**Measure selection like retrieval.**
- A test collection has documents, information needs as queries, and relevance judgments (`manning-test-collection-three-parts`). Relevance is judged against the need, not the words (`manning-relevance-to-need`).
- About 50 information needs is the usual sufficient minimum (`manning-50-information-needs`). That is a reference point, not a fixed size.
- It is wrong to report results on the collection the parameters were tuned on (`manning-wrong-to-report-tuned`). Tune on a development collection (`manning-development-collection`).
- Precision is the fraction retrieved that is relevant (`manning-precision-defined`), and recall the fraction relevant that is retrieved (`manning-recall-defined`). Anthropic reports 1 minus recall@20 (`contextual-retrieval-one-minus-recall`).
- The two trade off: retrieving everything gives recall 1 at very low precision (`manning-precision-recall-trade-off`). No source says to tune recall first, so that rule is unsupported, with its `-prior` claim.

**Stage the checks.**
- Fowler describes a two-stage pipeline: a fast commit build with localized tests, then a slower stage with end-to-end tests (`fowler-two-stage-pipeline`).
- He holds the ten-minute commit build reasonable for most projects (`fowler-keep-build-fast`).
- This is the pattern of a small, fast check at commit and a fuller audit before merging. Fowler gives it as a time budget, not a rule count.
