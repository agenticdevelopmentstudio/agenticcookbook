# Review: task-breakdown

## Findings

- rules.md, `break-down-assign-and-prioritize-tasks`, `task-sized-hours-to-a-few-days` and `split-large-estimates` (criterion 5, unmerged overlap): all three require the same practice. Work bigger than hours to a couple of days, or estimated at a week or more, is split into smaller tasks. `break-down-assign-and-prioritize-tasks` says to "break each backlog item too big to finish in hours to a couple of days into smaller tasks". `task-sized-hours-to-a-few-days` says that "a task of a week or more has not been broken down enough". `split-large-estimates` says that "a task estimated at a week or more SHOULD be broken into smaller tasks". All three are SHOULD and cite overlapping claims (`small-tasks-hours-to-days`, `not-small-enough-is-the-pitfall`, `linear-break-up-large-estimates`, `decompose-to-one-day-or-less`). The name `break-down-assign-and-prioritize-tasks` also promises assigning and prioritising, and the rule requires neither (rule-ownership-and-strength `overpromising-name-renamed-with-alias`). Fix: merge the three into one SHOULD rule, for example `task-sized-hours-to-a-few-days`. It should say that work too big to finish in hours to a couple of days, including anything estimated at a week or more, is broken into smaller tasks. It should cite the union of the three rules' claims in one citation. Map `break-down-assign-and-prioritize-tasks` and `split-large-estimates` to the survivor in renames.json and in artifact.json `rule_aliases`. Then collapse their lines in `## A build must establish` into the survivor's one line, and update `## What a reviewer looks for` and `## A complete review must establish` to match.
- rules.md, `blocked-task-references-blocker` and `blocker-states-reason` (criterion 5, unmerged overlap): both require the same practice, a brief statement on the blocked task of what blocks it. `blocked-task-references-blocker` says it "SHOULD clearly define what blocks it: the someone or something else it is waiting on", citing `blocker-note-states-reason` and `jira-flag-with-reason`. `blocker-states-reason` says it "SHOULD carry, on the item itself, a brief note with enough text to name the cause of the block", citing the same two claims. The how-to (`handling-a-blocked-task` step 4, "Add a brief note on the task naming the cause and whom or what it waits on") already treats them as one step. `blocker-links-the-blocking-item` is the narrower carve-out (the blocker is a tracked item, so it is recorded as a "blocked by" link), and it stays as its own rule. Fix: merge `blocker-states-reason` into `blocked-task-references-blocker` at SHOULD. The merged rule requires a brief note on the task that names the cause and whom or what it waits on, and it cites the union of their claims. Map `blocker-states-reason` to `blocked-task-references-blocker` in renames.json and in `rule_aliases`. Then drop its build-bar line, and merge its wording in the reviewer-focus and review-bar parts.
- artifact.json `related` and intro.md (criterion 6; cross-recipe-consistency): the intro says that "milestones themselves and the general record-linking convention are covered elsewhere", but `related` lists only `steel-thread-first` and `spec-driven-development`. The sibling topics the text defers to, and those whose rules the blocker rules parallel, are missing. They are `milestone-scheduling` (023d4c91-d797-4e82-880c-a4ad7906a54a), `project-record-linking` (23e55c7c-c16e-40d1-88a0-4b51148d2660; its `blocked-record-names-its-blocker` matches `blocker-links-the-blocking-item`) and `dependency-tracking` (3f978ba7-c8c1-4b53-8fda-12e5a6966b75; its `record-blocker-reason` and `keep-resolved-dependency-blockers` parallel `blocker-states-reason` and `keep-resolved-blockers`). Fix: add the three UUIDs to `related`, and name each in the intro's "covered elsewhere" sentence as a `[rdid](cookbook:<uuid>)` link (rule-ownership-and-strength `one-home-per-concept`).
- breaking-work-into-tasks.md step 6 (cross-recipe-consistency, `same-wording-same-provision`): "A todo still waiting in the backlog" uses "todo", a word from the old team text. The rest of the guideline, including the rule this step implements (`defer-assignment-until-work-starts`), says "task". Fix: write "A task still waiting in the backlog".

## Checked

- Every rule ends with exactly one citation and nothing after it. Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim.
- Every claim named by a `supported` or `new` verdict is cited by at least one rule.
- Strength rule: every rule is SHOULD, SHOULD NOT or MAY, and none is MUST. The refuted claim `pre-assigning-undermines-self-management` is cited only by `defer-assignment-until-work-starts`, at SHOULD.
- `blocker-records-dates` is MAY, matching its single claim's "some teams" option. `kanban-review-active-items` ("common practice") supports `identify-blocked-tasks-and-blockers` at SHOULD alongside the Scrum Guide claim.
- Replace: `task-has-assignee-and-priority` is rewritten afresh as `defer-assignment-until-work-starts` from the five routed claims, at SHOULD, not in its prior words. renames.json maps it.
- Replace: `blocked-task-references-blocker` is rewritten from `github-define-blocked-by`, `jira-flag-with-reason` and `blocker-note-states-reason` at SHOULD, not at the prior MUST. The new rule `blocker-names-whom-or-what-it-waits-on` is merged into it at SHOULD and mapped in renames.json.
- Leave out: `task-milestone-must-exist` (unsupported) is absent, as routed.
- No slots and no real splits are routed. The text declares no slot and fixes no value the routing made a slot.
- Each `new` verdict has a rule: `tasks-do-not-overlap`, `defer-assignment-until-work-starts`, and `blocker-names-whom-or-what-it-waits-on` (merged as above).
- The rules follow their claims. Examples: `started-task-has-one-owner` from Linear's single assignee and GitHub's multiple assignees, `work-package-within-eighty-hours` from the 80-hour and 8/80 heuristics, `done-test-is-pass-fail` from the pass/fail and measurable-criteria claims, and `link-tasks-to-milestones` from the GitHub, Linear, NASA and Sprint Goal claims.
- `cookr roles check`: ok, 33 rules, no findings. `## A build must establish` has one line per named rule and none naming anything else.
- The parts are roled in the required order: intro, Rules, two how-to parts, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References, Change History. The informative parts say so.
- `summary` is 155 characters and describes the new text. `tags` fit the topic, and `platforms` is empty, matching research.md ("Apple, Android and Windows have no bearing").
- The `rule_aliases` in artifact.json match renames.json.
- The examples are consistent with the rules: the started task has one assignee, the done test is pass/fail, the slices are vertical, and the blocked task has a "blocked by" link, a note and dates.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/task-breakdown` (cookr run as instructed; `cookr validate --research` on the folder passed):

```
Type: guideline | Compliance: cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md
[PASS] FM-01 .. FM-13 (frontmatter, id, index entry, type, version, fields, license, copyright, dates, summary, H1, related links resolve, Change History, no placeholders)
[PASS] GF-01 / gf-summary-statement
[PASS] GF-02 / gf-structured-guidance
[PASS] GF-03 / gf-rfc-keywords
[PASS] gf-named-rules, gf-rule-cites-research, gf-research-folder, gf-change-history
[PASS] gf-roled-parts
[PASS] single-h1, no-skipped-heading-levels
[WARN] conformance-statement: the conformance sentence reads as scope and does not say what following the guideline requires
[WARN] GF-04: no "## Compliance" section; replaced by the reviewer-focus, review-bar and build-bar parts

=== LINT SUMMARY ===
Artifact: task-breakdown
Type: guideline
Pass: 28 | Warn: 2 | Fail: 0
RESULT: CLEAN
```

lint: clean

verdict: fail
