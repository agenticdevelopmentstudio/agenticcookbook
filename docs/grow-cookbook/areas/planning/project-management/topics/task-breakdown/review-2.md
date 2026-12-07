# Review: task-breakdown

## Findings

- rationale.md, the merge paragraph ("Rules that required the same practice are merged …") and the "Three rules came word for word …" paragraph (cross-recipe-consistency; completeness: the text says something false): the draft's prose is correct, but the guideline folder does not carry it. Turning the draft into the folder rewrote every backticked rule name that `rule_aliases` maps, so the shipped rationale names each merged-away or replaced rule by its survivor and contradicts itself. There are three instances. (1) "`task-sized-hours-to-a-few-days` absorbs `task-sized-hours-to-a-few-days` and `task-sized-hours-to-a-few-days`": the draft has `break-down-assign-and-prioritize-tasks` and `split-large-estimates`. (2) "`blocked-task-references-blocker` absorbs `blocked-task-references-blocker`": the draft has `blocker-states-reason`. (3) "Three rules came word for word from the projectteam's checks, at MUST: `defer-assignment-until-work-starts`, …" and then "… so `defer-assignment-until-work-starts` replaces it": the draft has `task-has-assignee-and-priority`, so the shipped text says that a rule replaces itself. These two paragraphs are the only lines of the folder that differ from draft.md. Fix: name each retired rule in the rationale so the alias rewrite does not touch it. For example, write it without code formatting ("the former break-down-assign-and-prioritize-tasks rule"), or in quotes, or in whatever form cookr leaves alone. Then confirm that the folder's rationale.md reads as draft.md does: `break-down-assign-and-prioritize-tasks`, `split-large-estimates`, `blocker-states-reason` and `task-has-assignee-and-priority` must each appear under its own name.

## Checked

- R1.1: rules.md now has the single rule `task-sized-hours-to-a-few-days` at SHOULD. It covers backlog items and tasks too big for hours to a couple of days, including anything estimated at a week or more. It cites the union of the three old rules' claims (refinement-breaks-down-and-sizes, decompose-to-one-day-or-less, github-break-large-issues, github-sub-issues-break-down-work, linear-break-up-large-estimates, small-tasks-hours-to-days, not-small-enough-is-the-pitfall, dora-small-batches) in one citation. `break-down-assign-and-prioritize-tasks` and `split-large-estimates` map to it in both renames.json and artifact.json `rule_aliases`. The build bar has one line for it, and the reviewer-focus and review-bar parts were updated to match.
- R1.2: `blocker-states-reason` is merged into `blocked-task-references-blocker` at SHOULD. The merged rule asks for a brief note on the item that names the cause and whom or what it waits on, and it cites the union of the claims. The alias is in renames.json and `rule_aliases`. The build-bar line is gone, and the reviewer-focus and review-bar parts are merged. `blocker-links-the-blocking-item` stays its own rule as the narrower carve-out.
- R1.3: artifact.json `related` now adds milestone-scheduling (023d4c91-…), project-record-linking (23e55c7c-…) and dependency-tracking (3f978ba7-…). intro.md links each of them as `[rdid](cookbook:<uuid>)` in its "covered elsewhere" sentence.
- R1.4: breaking-work-into-tasks.md step 6 now reads "A task still waiting in the backlog". No "todo" is left in the how-to. In the rationale, "a check on every todo" describes the old team check and is not a how-to step.
- Every claim that rules.md cites (30 rules) exists in research.json, a verdict names it, and none is a `-prior` claim. I checked this with a script.
- The rationale's revised list of rules citing the partly supported claim `decompose-to-one-day-or-less` (`task-sized-hours-to-a-few-days` and `doers-size-their-tasks`) matches rules.md. Neither rule is MUST.
- The merged rules sit at SHOULD, the lowest strength of what they merge. Neither is stronger than the weakest rule it absorbed.
- Frontmatter: the summary is 155 characters and describes the new text. Tags and platforms fit the guideline.
- `cookr roles check` is ok: 30 rules, no findings, and all four role skills are produced.
- Every other part of the folder (rules, intro, how-tos, reviewer-focus, review bar, build bar, examples, references) matches draft.md line for line.

## Rulings

- R1.1: fixed — the three rules are merged into `task-sized-hours-to-a-few-days` at SHOULD with the union of their claims, the aliases are recorded, and the bars are collapsed. (The rationale prose describing the merge is garbled in the folder; that is the new finding above.)
- R1.2: fixed — `blocker-states-reason` is merged into `blocked-task-references-blocker` at SHOULD with the union of the claims and an alias, and the bars are merged.
- R1.3: fixed — the three sibling UUIDs are in `related`, and each is named in the intro by a cookbook link.
- R1.4: fixed — step 6 says "task".

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/task-breakdown` (cookr run as prescribed):

- PASS: FM-01 to FM-13 (frontmatter, UUID, index entry, H1, links resolve, Change History, no placeholders); gf-summary-statement, summary-complete-in-itself, guideline-defines-scope, scope-at-beginning, scope-holds-no-requirements, gf-structured-guidance, gf-rfc-keywords, gf-named-rules, gf-rule-cites-research (all 69 cited claim ids exist), gf-research-folder, gf-roled-parts, informative-part-says-so, references-marked-normative-or-informative, retired-rule-marked-not-dropped, stable-rule-identifiers.
- FAIL: conformance-statement. The linter searched the folder for "onform", found nothing, and reported the statement missing.
- WARN: test-assertion-per-rule (the build-bar part restates each rule as a bar, but no rule has its own test assertion).
- WARN: the rationale is garbled ("`task-sized-hours-to-a-few-days` absorbs `task-sized-hours-to-a-few-days` and `task-sized-hours-to-a-few-days`"). This is the finding above.
- WARN: the rationale names `task-milestone-must-exist`, which is neither a rule nor an alias. The rationale names it on purpose, as the team check that went back to the projectteam, so it is not a defect.
- WARN: check-guidelines-automatically / declare-values-left-to-implementer (no `## Slots` part). The routing made no slots for this topic.
- Lint summary: Pass 17, Warn 4, Fail 1. `cookr lint` Phase A (deterministic) passed for all 401 artifacts. `cookr roles check` is ok.

Ruling on the one FAIL: it is a false positive. The rule asks for "a conformance statement that says what following it requires", and intro.md has one: "A team following this guideline meets the rules below; each rule's keyword says how strictly." The linter's search for the word "conformance" missed it. No lint error stands.

lint: clean
verdict: fail
